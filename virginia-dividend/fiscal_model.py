"""Fiscal model for the Commonwealth Dividend Act working draft.

Run with:  python fiscal_model.py
Test with: python -m unittest test_fiscal_model -v
Prints Markdown tables. Standard library only. Every input is declared below
with its source or labelled as an assumption; change them and re-run.

The model follows section 2.2-2384 of the draft:
    distributable = draw_rate * average(market value, first five of the
                    preceding six fiscal years, or all full years so far)
                  + pass_through * dedicated revenue of the preceding year
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

# ---- Inputs with sources ---------------------------------------------------
POPULATION = 8_880_107            # Census Bureau QuickFacts, Virginia, July 1, 2025 (V2025)
HOUSEHOLDS = 3_365_732            # Census Bureau QuickFacts, Virginia, households 2020-2024
PERSONS_PER_HOUSEHOLD = 2.52      # Census Bureau QuickFacts, Virginia, 2020-2024
TAX_CAP = 600_000_000             # Item 3-5.24, HB 30 (2026 Sp. Sess. I): general-fund cap per fiscal year
EXEMPTION_FY2025 = 1_941_400_000  # Joint Subcommittee on Tax Policy, Aug. 19, 2026, slide 7
                                  # (includes local and regional sales tax add-ons, so it overstates the state share)

# ---- Assumptions (not facts) -----------------------------------------------
DRAW_RATE = 0.05                  # draft section 2.2-2384(A)(1); same percentage as AS 37.13.140(b)
PASS_THROUGH = 0.50               # draft section 2.2-2384(A)(2); a policy choice
TAKE_UP = 0.85                    # share of residents who apply and qualify; assumption
RETURNS = (0.03, 0.05, 0.07)      # nominal annual investment return scenarios; assumptions
HOLD_HARMLESS_RESERVE = 0.03      # draft section 2.2-2387(C) cap, assumed fully used (worst case)
YEARS = 20


@dataclass(frozen=True)
class Year:
    """One fiscal year of the fund. All money amounts are nominal dollars."""

    n: int
    opening_value: float
    revenue: float              # dedicated revenue deposited during the year
    distributable: float        # section 2.2-2384 amount, paid out of the fund
    reserve: float              # hold-harmless reserve, section 2.2-2387(C)
    dividends_total: float      # distributable minus reserve
    per_recipient: float
    earnings: float             # investment return for the year
    closing_value: float


def distributable_amount(closing_values: Sequence[float], prior_revenue: float,
                         draw_rate: float = DRAW_RATE, pass_through: float = PASS_THROUGH) -> float:
    """Section 2.2-2384(A): percent-of-market-value draw plus pass-through of last year's revenue.

    closing_values holds the fund's value at the end of every completed fiscal year, oldest first.
    """
    if not closing_values:
        return 0.0
    window = closing_values[-6:-1] if len(closing_values) >= 6 else closing_values
    return draw_rate * sum(window) / len(window) + pass_through * prior_revenue


def project(annual_revenue: float | Sequence[float], rate_of_return: float, years: int = YEARS,
            *, draw_rate: float = DRAW_RATE, pass_through: float = PASS_THROUGH,
            take_up: float = TAKE_UP, reserve_rate: float = HOLD_HARMLESS_RESERVE,
            population: int = POPULATION) -> list[Year]:
    """Project the fund. annual_revenue is one flat figure or a sequence, one entry per year.

    Timing: the payout for a year leaves the fund at the start of that year; revenue arrives evenly
    through the year and earns half a year's return. The first payout follows the first full year.
    """
    if isinstance(annual_revenue, (int, float)):
        revenues = [float(annual_revenue)] * years
    else:
        revenues = [float(x) for x in annual_revenue]
        if len(revenues) != years:
            raise ValueError("revenue sequence must have one entry per year")
    if any(x < 0 for x in revenues):
        raise ValueError("revenue must be non-negative")
    if not -1 < rate_of_return < 1:
        raise ValueError("rate of return must be between -1 and 1")
    if not (0 <= draw_rate <= 1 and 0 <= pass_through <= 1 and 0 <= reserve_rate < 1):
        raise ValueError("rates must be between 0 and 1")
    if not 0 < take_up <= 1 or population <= 0:
        raise ValueError("take-up must be in (0, 1] and population positive")

    recipients = population * take_up
    closing: list[float] = []
    out: list[Year] = []
    value = 0.0
    prior_revenue = 0.0
    for n, revenue in enumerate(revenues, start=1):
        opening = value
        payout = min(distributable_amount(closing, prior_revenue, draw_rate, pass_through), opening)
        payout = max(payout, 0.0)
        reserve = payout * reserve_rate
        dividends = payout - reserve
        earnings = (opening - payout) * rate_of_return + revenue * rate_of_return / 2
        value = opening - payout + revenue + earnings
        closing.append(value)
        out.append(Year(n, opening, revenue, payout, reserve, dividends, dividends / recipients, earnings, value))
        prior_revenue = revenue
    return out


def money(x: float) -> str:
    return f"${x / 1e9:,.2f}B" if abs(x) >= 1e9 else f"${x / 1e6:,.0f}M"


def table(title: str, annual_revenue: float) -> None:
    print(f"### {title}\n")
    print(f"Dedicated revenue: {money(annual_revenue)} a year, held flat. "
          f"Recipients: {POPULATION * TAKE_UP:,.0f} ({TAKE_UP:.0%} of {POPULATION:,}).\n")
    header = "| Year | " + " | ".join(f"Dividend at {r:.0%} return" for r in RETURNS) + " | " + \
             " | ".join(f"Fund at {r:.0%}" for r in RETURNS) + " |"
    print(header)
    print("| ---: |" + " ---: |" * (2 * len(RETURNS)))
    runs = [project(annual_revenue, r) for r in RETURNS]
    for n in (1, 2, 3, 5, 10, 15, 20):
        row = [f"${run[n - 1].per_recipient:,.0f}" for run in runs] + [money(run[n - 1].closing_value) for run in runs]
        print(f"| {n} | " + " | ".join(row) + " |")
    print()


def design_comparison() -> None:
    """The same $600M used three ways. Year 2 is the first paying year."""
    print("## The same revenue, three designs\n")
    print("| Design | Per person, first paying year | Per household of 2.52 | Per person, year 20 | Fund after 20 years |")
    print("| --- | ---: | ---: | ---: | ---: |")
    rows = (("Pay it all out each year (no fund)", 1.0, 0.0),
            ("Working draft: keep half, 5% draw", PASS_THROUGH, DRAW_RATE),
            ("Keep everything, 5% draw only", 0.0, DRAW_RATE))
    for label, pt, dr in rows:
        run = project(TAX_CAP, 0.05, pass_through=pt, draw_rate=dr)
        first, last = run[1], run[-1]
        print(f"| {label} | ${first.per_recipient:,.0f} | ${first.per_recipient * PERSONS_PER_HOUSEHOLD:,.0f} | "
              f"${last.per_recipient:,.0f} | {money(last.closing_value)} |")
    print()
    print(f"For comparison, $600M divided across {HOUSEHOLDS:,} households with no reserve and full take-up is "
          f"${TAX_CAP / HOUSEHOLDS:,.0f} a household.\n")


def cap_sensitivity() -> None:
    """What the dividend would be if the cap were lifted and collections were higher. Hypothetical."""
    print("## If the cap were lifted (hypothetical collections)\n")
    print("| Annual collections | Dividend, first paying year | Dividend, year 10 | Dividend, year 20 |")
    print("| ---: | ---: | ---: | ---: |")
    for revenue in (600e6, 800e6, 1_000e6, 1_200e6):
        run = project(revenue, 0.05)
        print(f"| {money(revenue)} | ${run[1].per_recipient:,.0f} | ${run[9].per_recipient:,.0f} | ${run[19].per_recipient:,.0f} |")
    print()


def stress_test() -> None:
    """How far the dividend moves when revenue or markets move."""
    print("## Stress test\n")
    print("| Shock | Dividend the year before | Dividend the year after | Change |")
    print("| --- | ---: | ---: | ---: |")
    base = [float(TAX_CAP)] * YEARS
    cases = (
        ("Revenue falls 30% in year 6 and stays down", [TAX_CAP if n < 6 else TAX_CAP * 0.7 for n in range(1, YEARS + 1)], 0.05, 6),
        ("Revenue stops entirely after year 6 (tax expires)", [TAX_CAP if n <= 6 else 0.0 for n in range(1, YEARS + 1)], 0.05, 7),
    )
    for label, revenues, r, shock_year in cases:
        run = project(revenues, r)
        before, after = run[shock_year - 1].per_recipient, run[shock_year].per_recipient
        print(f"| {label} | ${before:,.0f} | ${after:,.0f} | {(after - before) / before:+.0%} |")
    # A one-year market loss of 30% in year 10: run nine normal years, then apply the loss by hand.
    first = project(base[:9], 0.05, years=9)
    closing = [y.closing_value for y in first]
    opening = closing[-1]
    payout_10 = min(distributable_amount(closing, TAX_CAP), opening)
    value_10 = (opening - payout_10) * 0.70 + TAX_CAP * 0.85
    closing.append(value_10)
    payout_11 = min(distributable_amount(closing, TAX_CAP), value_10)
    recipients = POPULATION * TAKE_UP
    d10 = payout_10 * (1 - HOLD_HARMLESS_RESERVE) / recipients
    d11 = payout_11 * (1 - HOLD_HARMLESS_RESERVE) / recipients
    print(f"| Markets fall 30% in year 10 | ${d10:,.0f} | ${d11:,.0f} | {(d11 - d10) / d10:+.0%} |")
    print()


def main() -> None:
    print("## Per-resident arithmetic (no model)\n")
    print("| Amount | Per resident | Per household | Per recipient at assumed take-up |")
    print("| --- | ---: | ---: | ---: |")
    for label, amount in (("Electricity tax at its cap", TAX_CAP),
                          ("Sales tax exemption, FY2025 (state and local)", EXEMPTION_FY2025)):
        print(f"| {label}: {money(amount)} | ${amount / POPULATION:,.0f} | ${amount / HOUSEHOLDS:,.0f} | "
              f"${amount / (POPULATION * TAKE_UP):,.0f} |")
    need = 1000 * POPULATION
    print(f"| A $1,000 dividend to every resident | needs {money(need)} a year | | "
          f"fund of {money(need / DRAW_RATE)} at a {DRAW_RATE:.0%} draw |")
    print()
    design_comparison()
    print("## Projections under the draft formula\n")
    table("Scenario A: electricity tax only", TAX_CAP)
    table("Scenario B: electricity tax plus half of the FY2025 exemption value", TAX_CAP + EXEMPTION_FY2025 / 2)
    cap_sensitivity()
    stress_test()


if __name__ == "__main__":
    main()
