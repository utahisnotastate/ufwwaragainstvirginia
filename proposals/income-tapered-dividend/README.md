# Income-Tapered Dividend — Alternative Design (Rules-as-Code v2.0)

> **This is not the Commonwealth Dividend Act.** The working draft in [`virginia-dividend/`](../../virginia-dividend/) pays equal shares to every eligible resident, with no income test, from a permanent fund (5% of average market value plus 50% of new dedicated revenue). This folder is a different design: a dividend that phases down with income, paid from annual revenue. It is kept here so the two can be compared, not as a mirror of the bill.

`bill.spec.json` is a machine-readable version of this alternative design. `bill.schema.json` locks the key policy choices (no borrowing, phase-out never steeper than 5 cents per dollar, agency can't change parameters), so a future edit that weakens them fails CI. `test_bill_spec_conformance.py` checks the formulas against the test cases.

```bash
pip install jsonschema pytest
pytest -q proposals/income-tapered-dividend/test_bill_spec_conformance.py
```

## What the formula does

- $1,200 per household up to $120,000 AGI, falling smoothly to a $200 floor at $220,000 and above.
- The steepest point removes about 1.6 cents per extra dollar of income, well under the 5-cent cap.
- Each year's payout is 65–85% of that year's dedicated revenue, depending on how full the reserve is. The target reserve is 33% of three-year average revenue.

## Known issue: the reserve never cushions a downturn

Because the payout ratio is always below 100% of the year's revenue, the fund never spends more than it takes in, so **the reserve only grows and is never drawn**. In a bad year, revenue falls and the payout falls with it, so the dividend shrinks exactly when households need it most. The `hard_reserve_draw_cap_fraction` (50%) never comes into play. The test `test_v2_clamp_never_draws_reserve` records this behavior so it can't change silently.

**Counter-cyclical option for v2.1:** when revenue falls below the three-year average, allow a draw from the reserve to top the payout up toward 85% of average revenue, capped at 50% of the opening reserve. With the spec's second test case (revenue $3.0B, reserve $742.5M), the payout would rise from $2.25B to about $2.62B, and the reserve would end at about $1.12B instead of $1.49B. Say the word and I'll add it with its own test vectors.

## Still open

- **Funding source:** the spec assumes "dedicated revenue" but doesn't say where it comes from. That choice drives the politics far more than the formula does.
- **Audit body:** JLARC (Joint Legislative Audit and Review Commission) is the natural Virginia reviewer. The four-year cycle is a proposal.
