#!/usr/bin/env python3
"""
Conformance suite for proposals/income-tapered-dividend/bill.spec.json.

Run:  pytest -q proposals/income-tapered-dividend/test_bill_spec_conformance.py
  or: python3 proposals/income-tapered-dividend/test_bill_spec_conformance.py

Checks:
  1. JSON Schema validation. jsonschema is required: a missing schema library is a
     failure, not a silent pass as in the Batch 3 draft.
  2. Locks across fields that JSON Schema can't express (d_max > d_min, analytic slope cap).
  3. Exact benefit and solvency vectors, plus a $1-grid slope scan.
  4. A documented property of the v2.0 clamp: with max payout ratio < 1, disbursement
     never exceeds that year's revenue, so the reserve never falls. The reserve is never
     drawn and hard_reserve_draw_cap_fraction never binds. The payout is pro-cyclical.
     See README.md for the counter-cyclical alternative.
Standard library + jsonschema. No numpy.
"""

from __future__ import annotations

import json
import math
import random
import sys
from pathlib import Path
from typing import Tuple

HERE = Path(__file__).resolve().parent
SPEC_PATH, SCHEMA_PATH = HERE / "bill.spec.json", HERE / "bill.schema.json"
TOL_USD = 1e-3


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def compute_dividend(agi: float, cfg: dict) -> float:
    u = min(1.0, max(0.0, (agi - cfg["y_start_usd"]) / cfg["taper_width_usd"]))
    return cfg["d_min_usd"] + (cfg["d_max_usd"] - cfg["d_min_usd"]) * 0.5 * (1.0 + math.cos(math.pi * u))


def compute_solvency_step(avg_3yr_rev: float, opening_reserve: float, dedicated_rev: float, cfg: dict) -> Tuple[float, float]:
    if min(avg_3yr_rev, opening_reserve, dedicated_rev) < 0:
        raise ValueError("revenues and reserves must be non-negative")
    target = cfg["target_reserve_ratio_of_3yr_avg_rev"] * avg_3yr_rev
    fill = 1.0 if target <= 0.0 else min(1.0, max(0.0, opening_reserve / target))
    ratio = cfg["min_payout_ratio_at_zero_reserve"] + (cfg["max_payout_ratio_at_target"] - cfg["min_payout_ratio_at_zero_reserve"]) * fill
    hard_cap = dedicated_rev + cfg["hard_reserve_draw_cap_fraction"] * opening_reserve
    disbursement = min(ratio * dedicated_rev, hard_cap)
    return disbursement, opening_reserve + dedicated_rev - disbursement


def test_schema_validation():
    try:
        import jsonschema
    except ImportError as exc:
        raise AssertionError("jsonschema is required: pip install jsonschema") from exc
    jsonschema.Draft202012Validator(load(SCHEMA_PATH)).validate(load(SPEC_PATH))


def test_schema_rejects_weakened_spec():
    import jsonschema
    validator = jsonschema.Draft202012Validator(load(SCHEMA_PATH))
    for path, bad in [(("solvency_clamp", "no_deficit_authority"), False),
                      (("benefit_formula", "anti_cliff_max_marginal_clawback"), 0.10),
                      (("bounded_rulemaking", "agency_may_modify_formula_parameters"), True)]:
        spec = load(SPEC_PATH)
        spec[path[0]][path[1]] = bad
        assert not validator.is_valid(spec), f"schema accepted weakened {path}"
    spec = load(SPEC_PATH)
    spec["solvency_clamp"]["borrowing_allowed"] = True
    assert not validator.is_valid(spec), "schema accepted an unknown field"


def test_cross_field_locks():
    cfg = load(SPEC_PATH)["benefit_formula"]
    assert cfg["d_max_usd"] > cfg["d_min_usd"] >= 0.0
    peak = (cfg["d_max_usd"] - cfg["d_min_usd"]) * math.pi / (2.0 * cfg["taper_width_usd"])
    assert peak <= cfg["anti_cliff_max_marginal_clawback"] <= 0.05, f"analytic peak slope {peak:.5f} too steep"


def test_benefit_vectors_and_slope_scan():
    cfg = load(SPEC_PATH)["benefit_formula"]
    for vec in load(SPEC_PATH)["benefit_test_vectors"]:
        got = compute_dividend(vec["agi_usd"], cfg)
        assert abs(got - vec["expected_dividend_usd"]) < 1e-5, f"{vec['label']}: {got:.6f}"
    end = int(cfg["y_start_usd"] + 1.5 * cfg["taper_width_usd"])
    prev, worst = compute_dividend(0.0, cfg), 0.0
    for y in range(1, end + 1):
        cur = compute_dividend(float(y), cfg)
        assert cur <= prev + 1e-9, f"dividend rises at ${y}"
        worst, prev = max(worst, prev - cur), cur
    assert worst <= cfg["anti_cliff_max_marginal_clawback"] + 1e-9


def test_solvency_vectors():
    spec = load(SPEC_PATH)
    for vec in spec["solvency_test_vectors"]:
        d, r = compute_solvency_step(vec["avg_3yr_rev_usd"], vec["opening_reserve_usd"], vec["dedicated_rev_usd"], spec["solvency_clamp"])
        assert abs(d - vec["expected_disbursement_usd"]) < TOL_USD, vec["label"]
        assert abs(r - vec["expected_ending_reserve_usd"]) < TOL_USD, vec["label"]


def test_v2_clamp_never_draws_reserve():
    """Documents the pro-cyclical behavior. If this ever fails, the clamp changed and README.md needs updating."""
    cfg = load(SPEC_PATH)["solvency_clamp"]
    rng = random.Random(7)
    for _ in range(20_000):
        avg, res, rev = rng.uniform(0, 1e10), rng.uniform(0, 5e9), rng.uniform(0, 1e10)
        d, end = compute_solvency_step(avg, res, rev, cfg)
        assert 0 <= d <= rev + TOL_USD and end >= res - TOL_USD


if __name__ == "__main__":
    tests = [v for k, v in dict(globals()).items() if k.startswith("test_")]
    for t in tests:
        t()
    print(f"VERIFIED | {len(tests)}/{len(tests)} conformance tests passed")
    sys.exit(0)
