"""Fiscal model for the Commonwealth Dividend Act working draft.

Run with:  python fiscal_model.py
Prints Markdown tables. Standard library only. Every input is declared below
with its source or labelled as an assumption; change them and re-run.

The model follows section 2.2-2384 of the draft:
    distributable = draw_rate * average(market value, first five of the
                    preceding six fiscal years, or all full years so far)
                  + pass_through * dedicated revenue of the preceding year
"""

from __future__ import annotations

from dataclasses import dataclass

# ---- Inputs with sources ---------------------------------------------------
POPULATION = 8_880_107          # Census Bureau QuickFacts, Virginia, July 1, 2025 (V2025)
TAX_CAP = 600_000_000           # Item 3-5.24, HB 30 (2026 Sp. Sess. I): general-fund cap per fiscal year
EXEMPTION_FY2025 = 1_941_400_000  # Joint Subcommittee on Tax Policy, Aug. 19, 2026, slide 7
                                  # (includes local and regional sales tax add-ons, so it overstates the state share)

# ---- Assumptions (not facts) -----------------------------------------------
DRAW_RATE = 0.05                # draft section 2.2-2384(A)(1); same percentage as AS 37.13.140(b)
PASS_THROUGH = 0.50             # draft section 2.2-2384(A)(2); a policy choice
TAKE_UP = 0.85                  # share of residents who apply and qualify; assumption
                                # (Alaska paid 618,863 of 665,327 applications in 2025; its population share is not modelled)
RETURNS = (0.03, 0.05, 0.07)    # nominal annual investment return scenarios; assumptions
HOLD_HARMLESS_RESERVE = 0.03    # draft section 2.2-2387(C) cap, assumed fully used (worst case)
YEARS = 20


@dataclass(frozen=True)
class Year:
    n: int
    deposit: float
    distributable: float
    per_recipient: float
    market_value_end: float


def project(annual_revenue: float, rate_of_return: float, years: int = YEARS) -> list[Year]:
    """Deposits arrive during a fiscal year; the first payout follows the first full year."""
    if annual_revenue < 0 or not 0 <= rate_of_return < 1:
        raise ValueError("revenue must be non-negative and return between 0 and 1")
    recipients = POPULATION * TAKE_UP
    market_values: list[float] = []   # end-of-year values, oldest first
    out: list[Year] = []
    value = 0.0
    prior_revenue = 0.0
    for n in range(1, years + 1):
        if market_values:
            window = market_values[-6:-1] if len(market_values) >= 6 else market_values
            draw = DRAW_RATE * sum(window) / len(window)
        else:
            draw = 0.0
        distributable = draw + PASS_THROUGH * prior_revenue
        distributable = min(distributable, value)          # cannot pay out more than the fund holds
        dividends = distributable * (1 - HOLD_HARMLESS_RESERVE)
        value = (value - distributable) * (1 + rate_of_return) + annual_revenue * (1 + rate_of_return / 2)
        market_values.append(value)
        out.append(Year(n, annual_revenue, distributable, dividends / recipients, value))
        prior_revenue = annual_revenue
    return out


def money(x: float) -> str:
    return f"${x / 1e9:,.2f}B" if x >= 1e9 else f"${x / 1e6:,.0f}M"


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
        row = [f"${run[n - 1].per_recipient:,.0f}" for run in runs] + [money(run[n - 1].market_value_end) for run in runs]
        print(f"| {n} | " + " | ".join(row) + " |")
    print()


def main() -> None:
    print("## Per-resident arithmetic (no model)\n")
    print("| Amount | Per resident | Per recipient at assumed take-up |")
    print("| --- | ---: | ---: |")
    for label, amount in (("Electricity tax at its cap", TAX_CAP),
                          ("Sales tax exemption, FY2025 (state and local)", EXEMPTION_FY2025)):
        print(f"| {label}: {money(amount)} | ${amount / POPULATION:,.0f} | ${amount / (POPULATION * TAKE_UP):,.0f} |")
    need = 1000 * POPULATION
    print(f"| A $1,000 dividend to every resident | needs {money(need)} a year | "
          f"fund of {money(need / DRAW_RATE)} at a {DRAW_RATE:.0%} draw |")
    print()
    print("## Projections under the draft formula\n")
    table("Scenario A: electricity tax only", TAX_CAP)
    table("Scenario B: electricity tax plus half of the FY2025 exemption value", TAX_CAP + EXEMPTION_FY2025 / 2)


if __name__ == "__main__":
    main()
