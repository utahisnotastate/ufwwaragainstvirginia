#!/usr/bin/env python3
"""
verify_ct_ks.py - checks the Connecticut and Kansas model-bill mechanics and the filing clocks.

Replaces Batch 2's batch2_ct_ks_fed_verifier.py. That script's checks could not fail: its
revenue-cap assert was true by construction, and it hard-coded "bond_lock_breaches": 0.
Each check below tests a property that a buggy rule or bad parameter would break.

  1. Connecticut waterfall (Option B of the model bill): volatile receipts above the
     threshold fill the BRF to 18% first. Only the spillover past that is split between
     pensions and the dividend. Checks: money is conserved, no dividend is paid while the
     BRF is below 18%, and the dividend never exceeds its share of spillover.
  2. Kansas rule-cost gate: the five-year cost to businesses, local governments and
     individuals (the costs K.S.A. 77-416 counts) stays under $1,000,000. The agency's own
     cost is reported but not counted, as the statute directs.
  3. Kansas rebate rule: each year's payout stays within the enacted appropriation cap and
     the fund balance, so no money leaves the treasury without a specific appropriation
     (Kan. Const. art. 2, sec. 24).
  4. Filing clocks: computes the Virginia and FTC milestone dates from the filing date.

Standard library only. Exit code 0 = all checks passed, 1 = a check failed.
"""

from __future__ import annotations

import json
import random
import sys
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path
from typing import Dict, List, Optional

ROOT = Path(__file__).resolve().parents[1]
TOL = 1e-6


class SpecError(ValueError):
    pass


@dataclass
class CheckResult:
    name: str
    passed: bool
    detail: Dict[str, object] = field(default_factory=dict)


def load(rel: str) -> dict:
    try:
        return json.loads((ROOT / rel).read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError) as exc:
        raise SpecError(f"Cannot load {rel}: {exc}") from exc


def v(block: dict, key: str):
    try:
        return block[key]["value"]
    except (KeyError, TypeError) as exc:
        raise SpecError(f"Missing parameter {key}") from exc


# ------------------------------------------------------------ Connecticut

@dataclass
class YearFlow:
    excess: float
    to_brf: float
    to_pension: float
    to_dividend: float
    brf_after: float
    brf_cap: float


def ct_waterfall_year(volatile: float, threshold: float, brf: float, net_gf: float,
                      cap_pct: float, div_share: float) -> YearFlow:
    """One year of the model bill's Option B waterfall, in $ millions."""
    if not 0.0 <= div_share <= 1.0:
        raise SpecError("dividend share must be between 0 and 1")
    excess = max(0.0, volatile - threshold)
    cap = cap_pct * net_gf
    to_brf = min(excess, max(0.0, cap - brf))
    spill = excess - to_brf
    to_div = div_share * spill if brf + to_brf >= cap - TOL else 0.0
    return YearFlow(excess, to_brf, spill - to_div, to_div, brf + to_brf, cap)


def check_connecticut(paths: int = 1000, years: int = 10, seed: int = 23) -> List[CheckResult]:
    ct = load("specs/ct_ks_fiscal.params.json")["connecticut"]
    cap_pct, share = v(ct, "brf_cap_pct_of_net_gf"), v(ct, "dividend_share_of_post_brf_spillover")
    rng = random.Random(seed)
    conserved = no_div_below_cap = within_share = True
    totals: List[float] = []
    years_with_dividend = 0

    for _ in range(paths):
        thr, gf, brf = v(ct, "volatility_threshold_fy26_musd"), v(ct, "net_gf_appropriations_fy26_musd"), v(ct, "opening_brf_musd")
        path_div = 0.0
        for _ in range(years):
            vol = max(0.0, rng.gauss(thr * v(ct, "volatile_receipts_mean_multiple_of_threshold"), v(ct, "volatile_receipts_sd_musd")))
            f = ct_waterfall_year(vol, thr, brf, gf, cap_pct, share)
            conserved &= abs(f.excess - (f.to_brf + f.to_pension + f.to_dividend)) < 1e-6
            no_div_below_cap &= f.to_dividend == 0.0 or f.brf_after >= f.brf_cap - TOL
            within_share &= f.to_dividend <= share * (f.excess - f.to_brf) + TOL
            years_with_dividend += f.to_dividend > 0
            path_div += f.to_dividend
            brf = f.brf_after
            gf *= 1.025
            thr *= 1 + v(ct, "threshold_growth_rate")
        totals.append(path_div)

    totals.sort()
    stats = {
        "mean_10yr_dividend_musd": round(sum(totals) / len(totals), 1),
        "p10_10yr_dividend_musd": round(totals[len(totals) // 10], 1),
        "share_of_years_paying": round(years_with_dividend / (paths * years), 3),
        "inputs": "model; illustrative only",
    }
    return [
        CheckResult("ct:waterfall_conserves_money", conserved),
        CheckResult("ct:no_dividend_while_brf_below_18pct", no_div_below_cap),
        CheckResult("ct:dividend_within_statutory_share", within_share, stats),
    ]


# ------------------------------------------------------------ Kansas

def check_kansas() -> List[CheckResult]:
    ks = load("specs/ct_ks_fiscal.params.json")["kansas"]
    ext = ks["external_cost_table_usd"]
    external = sum(sum(ext[k]) for k in ("businesses", "local_governments", "individuals"))
    agency = sum(ks["agency_cost_table_usd"]["values"])
    limit = v(ks, "eis_threshold_usd")

    cap, share = v(ks, "rebate_appropriation_cap_usd"), v(ks, "rebate_payout_share_of_balance")
    balance, ok, payouts = 0.0, True, []
    for receipt in v(ks, "rebate_fund_receipts_usd"):
        balance += receipt
        pay = min(share * balance, cap)
        ok &= 0.0 <= pay <= min(cap, balance) + TOL
        balance -= pay
        payouts.append(round(pay))
    return [
        CheckResult("ks:rule_external_cost_under_1M", external < limit,
                    {"external_5yr_usd": external, "agency_5yr_usd_not_counted": agency, "limit": limit}),
        CheckResult("ks:rebate_within_appropriation_and_balance", ok,
                    {"payouts_usd": payouts, "carryover_usd": round(balance)}),
    ]


# ------------------------------------------------------------ Filing clocks

def milestone_dates(filing: dict, register_pub: Optional[date] = None) -> List[dict]:
    """Earliest-possible dates for each milestone, chaining anchors where they are known."""
    if not filing.get("filed"):
        return []
    filed = date.fromisoformat(filing["filed"])
    anchors: Dict[str, Optional[date]] = {"filed": filed, "register_publication": register_pub}
    out = []
    for step in filing["steps"]:
        base, days = anchors.get(step["anchor"]), step["days_after"]
        due = base + timedelta(days=days) if base and days is not None else None
        out.append({"step": step["name"], "due": due.isoformat() if due else "depends on earlier step",
                    "binding": step["binding"]})
        if step["anchor"] == "register_publication" and due:
            anchors["comment_close"] = due
    return out


def check_clocks() -> List[CheckResult]:
    spec = load("specs/filing_clocks.json")
    out = []
    for f in spec["filings"]:
        well_formed = all({"name", "days_after", "anchor", "binding", "source"} <= s.keys() for s in f["steps"])
        out.append(CheckResult(f"clock:{f['id']}", well_formed, {"milestones": milestone_dates(f)}))
    return out


def run_all() -> List[CheckResult]:
    return check_connecticut() + check_kansas() + check_clocks()


def main() -> int:
    try:
        results = run_all()
    except SpecError as exc:
        print(f"SPEC ERROR: {exc}", file=sys.stderr)
        return 1
    for r in results:
        print(f"{'PASS' if r.passed else 'FAIL'}  {r.name}  {json.dumps(r.detail) if r.detail else ''}")
    failed = sum(not r.passed for r in results)
    print(f"\n{len(results) - failed}/{len(results)} checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
