# Fiscal model: Commonwealth Dividend Act (working draft)

Unofficial analysis by contributors, 2026-11-22. No budget office has scored this bill. The tables below are
the output of [`fiscal_model.py`](fiscal_model.py); change an input there and re-run with
`python fiscal_model.py`.

## The headline, stated plainly

**Funded by the data-centre electricity tax alone, the dividend is about \$43 a person in its first paying
year and reaches about \$75 after twenty years.** That is a real, universal payment and the start of a
permanent fund. It is nowhere near a high income, and the project should not describe it as one.

**The bill is not free.** The tax's \$600 million a year currently goes to the general fund, where the 2026
budget counts it toward structural balance. Dedicating it to the dividend fund leaves a \$600 million annual
gap that the General Assembly would have to fill or cut. Any honest fiscal note starts there.

## Inputs

| Input | Value | Source | Label |
| --- | ---: | --- | --- |
| Virginia population | 8,880,107 | [Census QuickFacts, July 1, 2025](https://www.census.gov/quickfacts/fact/table/VA) | Verified |
| Electricity tax to the general fund | capped at \$600 million a fiscal year | [Item 3-5.24, HB 30 (2026 Sp. Sess. I)](https://budget.lis.virginia.gov/item/2026/2/HB30/Chapter/3/3-5.24/) | Verified |
| Official estimate, FY2027 and FY2028 | \$600.0 million each | [Senate Finance conference briefing](https://sfac.virginia.gov/pdf/Documents/2026/06222026_SpSession_Conference%20Report%20Briefing.pdf) | Verified |
| Sales tax exemption value, FY2025 | \$1,941.4 million, including local and regional add-ons | [Joint Subcommittee on Tax Policy, Aug. 19, 2026, slide 7](https://sfac.virginia.gov/pdf/Tax%20Policy/2026/08192026_No2_Overview%20Jt.%20Tax%20Sub%20Data%20Center.pdf) | Verified; press reports give \$1.6 billion, possibly state-only, not reconciled |
| Draw rate | 5% of average market value | Draft § 2.2-2384(A)(1); same percentage as Alaska's AS 37.13.140(b) | Policy choice |
| Pass-through of new revenue | 50% | Draft § 2.2-2384(A)(2) | Policy choice |
| Share of residents paid | 85% | None. Alaska paid 618,863 of 665,327 applications in 2025, which is not the same measure | **Assumption** |
| Investment return | 3%, 5%, 7% nominal | None | **Assumption** |
| Hold-harmless reserve | 3% of the payout, fully used | Draft § 2.2-2387(C) cap | Worst case |
| Revenue growth | none; held flat | None | **Assumption** (conservative while the tax is capped) |

## Per-resident arithmetic (no model)

| Amount | Per resident | Per recipient at assumed take-up |
| --- | ---: | ---: |
| Electricity tax at its cap: \$600M | \$68 | \$79 |
| Sales tax exemption, FY2025 (state and local): \$1.94B | \$219 | \$257 |
| A \$1,000 dividend to every resident | needs \$8.88B a year | fund of \$177.60B at a 5% draw |

For scale, Alaska's fund was \$88.0 billion on September 30, 2026 (unaudited) and paid \$1,200 in 2026.

## Projections under the draft formula

### Scenario A: electricity tax only

Dedicated revenue: \$600M a year, held flat. Recipients: 7,548,091 (85% of 8,880,107).

| Year | Dividend at 3% return | Dividend at 5% return | Dividend at 7% return | Fund at 3% | Fund at 5% | Fund at 7% |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | \$0 | \$0 | \$0 | \$609M | \$615M | \$621M |
| 2 | \$42 | \$43 | \$43 | \$896M | \$913M | \$931M |
| 3 | \$43 | \$43 | \$44 | \$1.18B | \$1.22B | \$1.25B |
| 5 | \$45 | \$45 | \$46 | \$1.76B | \$1.85B | \$1.95B |
| 10 | \$52 | \$53 | \$54 | \$3.22B | \$3.56B | \$3.95B |
| 15 | \$61 | \$64 | \$67 | \$4.53B | \$5.28B | \$6.19B |
| 20 | \$69 | \$75 | \$81 | \$5.68B | \$6.97B | \$8.66B |

### Scenario B: electricity tax plus half of the FY2025 exemption value

Dedicated revenue: \$1.57B a year, held flat. Recipients: 7,548,091 (85% of 8,880,107). This scenario is
illustrative only: no bill here repeals or narrows the exemption, the FY2025 figure includes local taxes the
state would not receive, and operators would change behaviour if the exemption shrank.

| Year | Dividend at 3% return | Dividend at 5% return | Dividend at 7% return | Fund at 3% | Fund at 5% | Fund at 7% |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | \$0 | \$0 | \$0 | \$1.59B | \$1.61B | \$1.63B |
| 2 | \$111 | \$111 | \$111 | \$2.35B | \$2.39B | \$2.44B |
| 3 | \$114 | \$114 | \$114 | \$3.10B | \$3.19B | \$3.29B |
| 5 | \$118 | \$119 | \$119 | \$4.62B | \$4.85B | \$5.09B |
| 10 | \$136 | \$138 | \$140 | \$8.43B | \$9.33B | \$10.33B |
| 15 | \$160 | \$167 | \$175 | \$11.86B | \$13.82B | \$16.20B |
| 20 | \$181 | \$195 | \$213 | \$14.88B | \$18.26B | \$22.66B |

## What the model shows

- **The pass-through dominates for decades.** In Scenario A, year 2, about \$39 of the \$43 is this year's
  revenue passed straight through; only about \$4 comes from the fund's own earnings. The fund matters later.
- **Returns barely move the early dividend.** Between 3% and 7% the year-10 figure changes by \$2.
- **Only more revenue moves the number.** Getting from tens of dollars to hundreds requires a second and
  third source, which is why the roadmap treats this bill as a first rung.
- **Retaining more grows the fund faster and pays less now.** At a 0% pass-through the first decade's
  dividends would be a few dollars. The 50% figure is a judgment, not a finding.

## What the model leaves out

- Inflation. All figures are nominal; in real terms the later dividends are worth less than they look.
- Population growth, which lowers the per-person figure.
- The tax's cap-and-refund rule: collections above \$600 million are refunded to operators, so the fund's
  income cannot grow with data-centre demand unless the cap is changed.
- Administrative cost. Alaska's is not published in the documents found; the draft caps it in § 2.2-2382(C).
- Federal income tax on recipients, which reduces what people keep.
- The cost to the general fund of the lost \$600 million.
- Whether the tax survives. It expires before July 1, 2028, and the Joint Subcommittee on Tax Policy's
  recommendations on data-centre taxation are due December 15, 2026.
