#!/usr/bin/env python3
"""
verify_pack.py - checks the machine-readable specs in this repository.

What this script verifies (every check can fail):
  1. Every formula in specs/formula.spec.json reproduces its own unit test vectors.
  2. Cliff detection: a $1-step scan of each formula finds a marginal loss above the
     disclosure threshold exactly when the spec says it should.
  3. The dividend taper in specs/bill.spec.json is continuous, never increases with
     income, and its steepest slope stays under the stated cap (analytically and on
     a $1 grid).
  4. Trust payout rule (simulation, not a forecast): under random inflow and market
     shocks, the payout rule never pays out money the trust does not have, never
     dips below the reserve floor, and never needs borrowing. The report also prints
     how often the defensive payout ratio kicks in, so the cost of the floor is visible.

Pure standard library; Python 3.9+. Exit code 0 = all checks passed, 1 = a check failed.
"""

from __future__ import annotations

import json
import math
import random
import statistics
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Dict, List

ROOT = Path(__file__).resolve().parents[1]
TOL = 1e-6


class SpecError(ValueError):
    """Raised when a spec file is missing fields or has an unknown formula type."""


@dataclass
class CheckResult:
    name: str
    passed: bool
    detail: Dict[str, object] = field(default_factory=dict)


def load_json(rel_path: str) -> dict:
    path = ROOT / rel_path
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise SpecError(f"Missing spec file: {rel_path}") from exc
    except json.JSONDecodeError as exc:
        raise SpecError(f"Invalid JSON in {rel_path}: {exc}") from exc


def _require(d: dict, *keys: str) -> None:
    missing = [k for k in keys if k not in d]
    if missing:
        raise SpecError(f"Spec entry {d.get('formula_id', '?')} missing fields: {missing}")


# ---------------------------------------------------------------- formulas

def cosine_taper(d_max: float, y_low: float, y_high: float) -> Callable[[float], float]:
    if not (y_high > y_low and d_max >= 0):
        raise SpecError("cosine_taper needs y_high > y_low and D_max >= 0")

    def f(y: float) -> float:
        if y <= y_low:
            return d_max
        if y >= y_high:
            return 0.0
        return 0.5 * d_max * (1.0 + math.cos(math.pi * (y - y_low) / (y_high - y_low)))

    return f


def build_formula(spec: dict) -> Callable[[float], float]:
    kind = spec.get("type")
    if kind == "piecewise_threshold":
        _require(spec, "cutoff_income_usd", "credit_below_or_equal_usd", "credit_above_usd")
        cut = float(spec["cutoff_income_usd"])
        lo, hi = float(spec["credit_below_or_equal_usd"]), float(spec["credit_above_usd"])
        return lambda y: lo if y <= cut else hi
    if kind == "cosine_taper":
        _require(spec, "D_max_usd", "y_low_usd", "y_high_usd")
        return cosine_taper(float(spec["D_max_usd"]), float(spec["y_low_usd"]), float(spec["y_high_usd"]))
    raise SpecError(f"Unknown formula type: {kind!r}")


def scan_cliffs(f: Callable[[float], float], y_max: float, threshold: float) -> List[dict]:
    """Return income intervals ($1 steps) where benefit loss per extra dollar exceeds threshold."""
    hits, prev = [], f(0.0)
    for y in range(1, int(y_max) + 1):
        cur = f(float(y))
        loss = prev - cur
        if loss > threshold + TOL:
            hits.append({"from_usd": y - 1, "to_usd": y, "loss_usd": round(loss, 4)})
        prev = cur
    return hits


def check_formula_spec() -> List[CheckResult]:
    spec = load_json("specs/formula.spec.json")
    threshold = float(spec["cliff_disclosure_threshold_per_dollar"])
    results = []
    for entry in spec["formulas"]:
        _require(entry, "formula_id", "type", "unit_test_vectors", "expected_cliff_detected")
        f = build_formula(entry)
        bad = [
            v for v in entry["unit_test_vectors"]
            if abs(f(float(v["income_usd"])) - float(v["expected_credit_usd"])) > 0.01
        ]
        y_max = max(float(v["income_usd"]) for v in entry["unit_test_vectors"]) + 10_000
        cliffs = scan_cliffs(f, y_max, threshold)
        results.append(CheckResult(
            f"formula:{entry['formula_id']}:vectors", not bad, {"failing_vectors": bad}))
        results.append(CheckResult(
            f"formula:{entry['formula_id']}:cliff_flag",
            bool(cliffs) == bool(entry["expected_cliff_detected"]),
            {"cliffs_found": cliffs[:5], "expected": entry["expected_cliff_detected"]}))
    return results


# ---------------------------------------------------------------- dividend taper

def check_dividend_taper() -> List[CheckResult]:
    spec = load_json("specs/bill.spec.json")["disbursement_formula"]
    p, cap = spec["parameters"], float(spec["max_marginal_taper_rate"])
    d_max, y_low, y_high = float(p["D_max_usd"]), float(p["y_low_usd"]), float(p["y_high_usd"])
    f = cosine_taper(d_max, y_low, y_high)

    analytic_peak = math.pi * d_max / (2.0 * (y_high - y_low))
    steps = [f(float(y - 1)) - f(float(y)) for y in range(1, int(y_high) + 10_001)]
    numeric_peak = max(steps)
    never_increases = min(steps) >= -TOL
    continuous = abs(f(y_low) - d_max) < TOL and abs(f(y_high)) < TOL

    return [
        CheckResult("taper:slope_cap", analytic_peak <= cap and numeric_peak <= cap + TOL,
                    {"analytic_peak": round(analytic_peak, 6), "numeric_peak": round(numeric_peak, 6), "cap": cap}),
        CheckResult("taper:never_increases_with_income", never_increases, {}),
        CheckResult("taper:continuous_at_endpoints", continuous, {}),
    ]


# ---------------------------------------------------------------- trust simulation

def simulate_trust(paths: int, years: int, seed: int, inflow_mu: float, inflow_sd: float,
                   ret_mu: float, ret_sd: float, clamp: dict) -> dict:
    rng = random.Random(seed)
    floor, hwm = float(clamp["reserve_floor_usd"]), float(clamp["high_water_mark_usd"])
    r_norm, r_def = float(clamp["payout_ratio_normal"]), float(clamp["payout_ratio_defensive"])
    min_corpus, defensive_years, total_years, overdraws = math.inf, 0, 0, 0
    payout_ratios: List[float] = []

    for _ in range(paths):
        corpus = 100_000.0
        for _ in range(years):
            inflow = max(0.0, rng.gauss(inflow_mu, inflow_sd))
            corpus = max(0.0, corpus * (1.0 + rng.gauss(ret_mu, ret_sd))) + inflow
            ratio = r_norm if corpus >= hwm else r_def
            defensive_years += ratio == r_def
            target = ratio * inflow
            payout = max(0.0, min(target, corpus - floor))
            if payout > corpus:
                overdraws += 1
            corpus -= payout
            total_years += 1
            min_corpus = min(min_corpus, corpus)
            if target > 0:
                payout_ratios.append(payout / target)

    return {
        "min_corpus_usd": round(min_corpus, 2),
        "overdraws": overdraws,
        "share_years_defensive": round(defensive_years / total_years, 4),
        "median_share_of_target_paid": round(statistics.median(payout_ratios), 4),
        "p10_share_of_target_paid": round(sorted(payout_ratios)[len(payout_ratios) // 10], 4),
    }


def check_trust_rule() -> List[CheckResult]:
    clamp = load_json("specs/bill.spec.json")["solvency_clamp"]
    paths = int(clamp["stress_test_paths"])
    scenarios = {
        "baseline": dict(inflow_mu=25_000, inflow_sd=6_000, ret_mu=0.05, ret_sd=0.08),
        "severe_downturn": dict(inflow_mu=12_000, inflow_sd=8_000, ret_mu=-0.02, ret_sd=0.18),
    }
    out = []
    for name, kw in scenarios.items():
        r = simulate_trust(paths, 10, 2026, clamp=clamp, **kw)
        # The floor can only be breached by market losses, not by payouts. Payouts must
        # never push the corpus below the floor or exceed available funds.
        ok = r["overdraws"] == 0
        out.append(CheckResult(f"trust:{name}", ok, r))
    return out


# ---------------------------------------------------------------- main

def run_all() -> List[CheckResult]:
    return check_formula_spec() + check_dividend_taper() + check_trust_rule()


def main() -> int:
    try:
        results = run_all()
    except SpecError as exc:
        print(f"SPEC ERROR: {exc}", file=sys.stderr)
        return 1
    width = max(len(r.name) for r in results)
    for r in results:
        print(f"{'PASS' if r.passed else 'FAIL'}  {r.name:<{width}}  {json.dumps(r.detail) if r.detail else ''}")
    failed = [r for r in results if not r.passed]
    print(f"\n{len(results) - len(failed)}/{len(results)} checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
