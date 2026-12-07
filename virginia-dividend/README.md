# Virginia dividend: working files

Phase 2 of the [roadmap](../ROADMAP.md). Everything here is a working draft, first published 2026-11-22 and revised 2026-12-07, written
with AI assistance and **not yet read by a lawyer**. Phase 3 (outside review by a Virginia drafter or
state-finance lawyer) has not happened. Do not send these files to a legislator's office yet.

| File | What it is |
| --- | --- |
| [bill.md](bill.md) | The Commonwealth Dividend Act: a new Article 13 in Chapter 22 of Title 2.2, plus drafting requests for the parts that need existing law amended |
| [fiscal-model.md](fiscal-model.md) | What the bill would pay, with every input sourced or labelled as an assumption |
| [fiscal_model.py](fiscal_model.py) | The model. Standard-library Python; `python fiscal_model.py` reproduces the tables |
| [test_fiscal_model.py](test_fiscal_model.py) | 17 checks that the model obeys the bill's rules. `python -m unittest test_fiscal_model -v` |
| [rule-check.md](rule-check.md) | The bill tested for outcomes that cannot happen, loops, and uncapped payments, with a table of which rules are machine-checked |
| [design-notes.md](design-notes.md) | Proposals reviewed in December 2026: what was adopted, what was not, and why |

## The short version

- The bill creates a permanent fund and pays equal dividends from it to every resident who applies.
- Funded by the data-centre electricity tax alone, that is **about \$43 a person at first and about \$75 after
  twenty years.**
- It costs the general fund **\$600 million a year** that the 2026 budget currently relies on.
- For about twenty years it pays residents **less than simply passing the tax through** would. What the fund
  buys is a payment that continues after the tax ends.
- A bill announced for the 2027 session would return the same revenue as electricity-bill credits instead.
  The two are compared in [fiscal-model.md](fiscal-model.md).
- It cannot pay anyone without an appropriation in each budget, and it cannot protect the fund from a later
  General Assembly. Both limits come from the Constitution of Virginia.

## Open questions

As of 2026-11-22. Each needs a primary source or a practitioner before the bill relies on it.

| # | Question | What is known | Still needed |
| ---: | --- | --- | --- |
| 1 | Can a tax be dedicated to a dividend? | Va. Const. art. X, § 8 bars levying revenue beyond what is needed for necessary government expenses or debt. | Whether a per-resident dividend is a "necessary expense of the government"; any case law |
| 2 | How is the tax moved into the fund? | It is Appropriation Act language (Item 3-5.24), applies this biennium only, is collected by the State Corporation Commission, and ends before July 1, 2028. | The correct vehicle: budget amendment, Code section, or both |
| 3 | Does the one-year domicile rule survive challenge? | Scaling by length of residency is unconstitutional (*Zobel*). Alaska requires residency for the whole qualifying year. | Post-*Zobel* authority on a flat one-year requirement |
| 4 | How do SNAP and Medicaid count the payment? | SSI counts Alaska's dividend as income in the month received. Alaska's statute replaces lost Medicaid and cash aid for up to four months. | 7 CFR 273.9 and 42 CFR 435.603 read against a lump-sum annual payment |
| 5 | Is the dividend federally taxable? | Alaska's is, and is reported on Schedule 1. | Whether anything distinguishes a Virginia payment; whether Virginia should subtract it from state taxable income |
| 6 | Who is eligible? | Alaska limits eligibility by immigration status and by certain incarceration. | A policy decision for this bill, then the legal limits on it |
| 7 | Is an independent authority the right vehicle? | The Opioid Abatement Authority is the structural model. | A drafter's view; whether the Administrative Process Act should apply in full |
| 8 | Are §§ 2.2-2378 to 2.2-2392 really free? | The chapter listing ends at § 2.2-2377. | A direct check of the Code, and of bills pending for 2027 |
| 9 | Is § 6.2-302 the right interest-rate cite? | Not checked. | Check it |
| 10 | Is the contingent-appropriation clause worded correctly? | Written from memory of the standard form. | Copy from a recent enacted bill |
| 11 | How does this bill relate to the bill-credit proposal? | Both would take the same \$600 million from the general fund; the Senate Majority Leader has said the revenue is committed. | The bill-credit text once filed; whether the two could be combined (credits now, a fund share later) |
| 12 | What did the Joint Subcommittee on Tax Policy recommend? | Its recommendations on data-centre taxation are due December 15, 2026. | Read them when published and re-run the model |

## Limits that drafting cannot fix

The four structural defects found in [rule-check.md](rule-check.md) are fixed in version 0.1 of the text.
What remains is not a drafting problem: a later budget can override any statute, so nothing here stops a
future General Assembly from spending the fund. Only the constitutional amendment in Phase 4 of the roadmap
does that.

## How to help

Pick one open question or one defect. Fix it against a source anyone can open, update the tables here, and
send a pull request. Corrections from people who work with Virginia's budget, the Code, or benefits
administration are worth more than anything else this project can receive.
