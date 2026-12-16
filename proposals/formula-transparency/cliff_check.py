#!/usr/bin/env python3
"""Evaluate formulas written in formula.spec.json and report benefit or credit "cliffs".

Run with:  python cliff_check.py [path/to/formula.spec.json]
Test with: python -m unittest test_cliff_check -v

A cliff is an income interval where one more dollar of income loses more than the threshold
(by default 10 cents) of credit or benefit. This is the diagnostic the draft petition asks the
Department of Taxation to publish. Standard library only.

The formulas in the bundled spec are illustrations of the format. They are not Virginia's actual
credits; encoding a real one, with a citation to the Code section it implements, is a good
first pull request.
"""

from __future__ import annotations

import json
import math
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
TYPES = ("piecewise_threshold", "linear_phaseout", "cosine_taper")


def evaluate(formula: dict[str, Any], income: float) -> float:
    """Credit or benefit, in dollars, at a given income."""
    kind = formula["type"]
    if kind == "piecewise_threshold":
        return formula["credit_below_or_equal_usd"] if income <= formula["cutoff_income_usd"] \
            else formula["credit_above_usd"]
    if kind == "linear_phaseout":
        top, lo, hi = formula["max_credit_usd"], formula["phaseout_start_usd"], formula["phaseout_end_usd"]
        if income <= lo:
            return top
        if income >= hi:
            return 0.0
        return top * (hi - income) / (hi - lo)
    if kind == "cosine_taper":
        top, lo, hi = formula["max_credit_usd"], formula["phaseout_start_usd"], formula["phaseout_end_usd"]
        if income <= lo:
            return top
        if income >= hi:
            return 0.0
        return 0.5 * top * (1.0 + math.cos(math.pi * (income - lo) / (hi - lo)))
    raise ValueError(f"unknown formula type {kind!r}; expected one of {TYPES}")


@dataclass(frozen=True)
class Cliff:
    start: float
    end: float
    worst_loss_per_dollar: float


def find_cliffs(formula: dict[str, Any], threshold: float, lo: float = 0.0, hi: float = 250_000.0,
                step: float = 1.0) -> list[Cliff]:
    """Scan income in steps of `step` dollars and merge adjacent steps that lose more than `threshold` per dollar."""
    if step <= 0 or hi <= lo:
        raise ValueError("need step > 0 and hi > lo")
    cliffs: list[Cliff] = []
    start: float | None = None
    worst = 0.0
    n = int(math.ceil((hi - lo) / step))
    prev = evaluate(formula, lo)
    for i in range(1, n + 1):
        y = min(lo + i * step, hi)
        cur = evaluate(formula, y)
        loss = (prev - cur) / step
        if loss > threshold:
            if start is None:
                start, worst = y - step, loss
            worst = max(worst, loss)
        elif start is not None:
            cliffs.append(Cliff(start, y - step, worst))
            start = None
        prev = cur
    if start is not None:
        cliffs.append(Cliff(start, hi, worst))
    return cliffs


def check_vectors(formula: dict[str, Any]) -> list[str]:
    """Every unit test vector in the spec must match the formula to the cent."""
    problems = []
    for v in formula.get("unit_test_vectors", []):
        got = evaluate(formula, v["income_usd"])
        if abs(got - v["expected_credit_usd"]) > 0.005:
            problems.append(f"{formula['formula_id']}: at ${v['income_usd']:,.0f} expected "
                            f"${v['expected_credit_usd']:,.2f}, formula gives ${got:,.2f}")
    return problems


def main(argv: list[str]) -> int:
    path = Path(argv[1]) if len(argv) > 1 else HERE / "formula.spec.json"
    spec = json.loads(path.read_text(encoding="utf-8"))
    threshold = spec["cliff_disclosure_threshold_per_dollar"]
    failures = 0
    print(f"| Formula | Type | Cliffs (loss over ${threshold:.2f} per extra dollar) | Expected cliff |")
    print("| --- | --- | --- | --- |")
    for f in spec["formulas"]:
        problems = check_vectors(f)
        cliffs = find_cliffs(f, threshold)
        found = ", ".join(f"${c.start:,.0f}-${c.end:,.0f} (worst ${c.worst_loss_per_dollar:,.2f}/$)"
                          for c in cliffs) or "none"
        if bool(cliffs) != f["expected_cliff_detected"]:
            problems.append(f"{f['formula_id']}: expected_cliff_detected is "
                            f"{f['expected_cliff_detected']} but the scan found {found}")
        print(f"| {f['formula_id']} | {f['type']} | {found} | {f['expected_cliff_detected']} |")
        for p in problems:
            print(f"  problem: {p}", file=sys.stderr)
        failures += len(problems)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
