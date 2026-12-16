# Roadmap: from groundwork to an actual income

Last revised 2026-12-07. This file replaces the three-bill "foundations" package as the project's plan. It is a
plan, not a result: nothing below has been drafted as legislation yet, and nothing has been reviewed by a
lawyer.

## Why the plan changed

The first release of this repository contained three small bills per jurisdiction and called them the
groundwork for Universal High Income (UHI). Two things were wrong with that.

1. **None of the bills pays anyone anything.** The README said so, but the name promised more than the
   content delivered.
2. **The premises often failed on checking.** The validation pass recorded in [`issues/`](issues/) found
   that many states already have licence-recognition laws, permit deadlines, or surplus-computer programmes,
   and that certificate-of-need review rarely reaches the clinic devices the second bill exempts. Virginia
   is one of those states.

So the plan now starts from the income itself.

## The goal, stated honestly

**A state-owned permanent fund that pays every resident an equal annual dividend, starting small and growing
with the fund.** The model is the Alaska Permanent Fund, which paid \$1,200 per resident in 2026 from a fund
worth \$88.0 billion on September 30, 2026 (unaudited).

"High income" is the destination, not the first bill. The figure sometimes attached to UHI, \$250,000 per
person per year, is about 2.8 times total U.S. output per person (\$89,977 in 2025). No state law can pay
that. What a state can do is start a dividend, protect the fund behind it, and grow both.

### What the first rung looks like in Virginia

Virginia has no oil royalties. Its realistic revenue source is the data-centre industry.

| Source | Annual amount | Per resident (8,880,107 people) | Status |
| --- | ---: | ---: | --- |
| Data-centre electricity consumption tax | capped at \$600 million | about \$68 | Enacted in the 2026 budget; expires June 30, 2028 |
| Data-centre sales and use tax exemption | \$1.94 billion in FY2025 including local add-ons (press reports give \$1.6 billion) | up to about \$219 | Exemption preserved in 2026; recommendations due December 15, 2026 |
| A \$1,000 dividend, for scale | \$8.9 billion needed | \$1,000 | Would need a fund of roughly \$178 billion at a 5% annual draw |

These are arithmetic on published figures, not forecasts. Under the working draft's formula, which keeps half
of each year's revenue in the fund, the electricity tax alone pays **about \$43 a person at first and about
\$75 after twenty years** ([fiscal model](virginia-dividend/fiscal-model.md)). That is small. It is also
real, universal, and the start of a fund that compounds.

Two costs belong next to that number. The \$600 million a year currently supports the general fund, so
dedicating it leaves a gap the General Assembly would have to fill. And the tax is budget language that
applies to this biennium only; it has to be re-enacted to exist after June 30, 2028.

### What the fund costs residents in the short run

Passing the whole tax through each year would pay about \$77 a person immediately. The working draft keeps
half to build a fund, so it starts at \$43 and does not catch up for roughly twenty years. The fund's
advantage is that it keeps paying after the tax ends; a pass-through stops. The project should argue for the
fund on that ground and not pretend it pays more sooner.

### The 2027 session: someone else wants the same money

As of 2026-12-07:

- **A competing use.** On December 1, 2026, Delegate Mitchell Cornett announced a bill to return the
  electricity tax's proceeds to residential customers as bill credits run by the State Corporation
  Commission, about \$160 a household a year by his estimate, with a Senate companion expected. The text has
  not been released.
- **The budget's claim.** The Senate Majority Leader has said the revenue is already committed in the budget
  and that the bill is unlikely to pass. The same objection applies to this project's draft.
- **A pending report.** The Joint Subcommittee on Tax Policy's recommendations on data-centre taxation are
  due December 15, 2026.
- **The calendar.** The session convenes January 13, 2027. The working draft has not had outside review, so
  it is not ready for that session, and the roadmap does not pretend otherwise.

What this means for the plan: the idea of sending data-centre revenue to residents now has a sponsor, which
this project did not have to create. The realistic near-term contribution is analysis that legislators on
either side can use, starting with the side-by-side comparison in
[virginia-dividend/fiscal-model.md](virginia-dividend/fiscal-model.md), and a fund design that could be
attached to a bill-credit programme later (credits now, a fund share once the revenue is secure).

## Phases

### Phase 1: reframe (this release)

- This roadmap.
- README states the ladder and the numbers.
- The 54 three-bill drafts are marked as a legacy package. They stay in the repository with their validation
  notes, but they are no longer the plan, and their 49 blocking issues will not be repaired one by one.

### Phase 2: the Virginia dividend act (target: 2027 regular session)

**Status: working draft published 2026-11-22 and revised 2026-12-07 in
[`virginia-dividend/`](virginia-dividend/).** It now includes a tested fiscal model, a stress test, and a
record of design proposals considered. It has not been reviewed by a lawyer and will not be ready for the
2027 session. The list below is the original specification.

A single bill, drafted against the Code of Virginia from scratch, that:

1. Creates the fund and a board to run it, separating investment direction from administration (Virginia's
   directed-trust statutes are a possible governance model).
2. Dedicates the data-centre electricity consumption tax to the fund and continues it past 2028. The draft
   can only request this: the tax is in the Appropriation Act (Item 3-5.24), not the Code.
3. Pays an equal dividend to every resident. **Equal is a legal requirement, not a preference:** the U.S.
   Supreme Court struck down Alaska's attempt to scale dividends by years of residency in *Zobel v. Williams*
   (1982).
4. Addresses benefit cliffs. Alaska's dividend is federally taxable and counts in full as income for
   Supplemental Security Income in the month it is received. The bill must say how a Virginia dividend is
   treated for state-administered benefits and for child-support calculations.
5. Anticipates challenge. Virginia courts give no deference on pure questions of law, challenges to
   regulations run on a 30-day notice plus 30-day petition clock with no extension, and the fund will itself
   be a public body with a five-working-day duty to answer records requests.

Deliverables: the bill text; each section also written as a rule tuple (states, triggers, conditions,
exceptions, actions, failure modes) and checked for remedies that can never fire, loops that never end, and
payment paths with no cap; a fiscal model with every input sourced; and a page of open legal questions with
dates.

### Phase 3: outside review (before any outreach)

One practising Virginia legislative drafter or state-finance lawyer reads the bill. Their corrections are
merged before the draft is shown to any legislator's office.

### Phase 4: constitutional protection (first passage 2027; earliest ratification November 2028)

A fund created by ordinary statute can be emptied by any later General Assembly. Virginia's Literary Fund
shows the alternative: a permanent fund written into the constitution (Va. Const. art. VIII, § 8). An
amendment must pass two regular sessions with a House of Delegates election between them and then win a
referendum, so the earliest possible ratification is November 2028. The statute and the amendment run in
parallel.

### Phase 5: companion bills

- **Child accounts.** Federal "Trump accounts" (26 U.S.C. § 530A) carry a \$1,000 federal deposit for
  children born 2025-2028, and states may contribute for a defined class such as all children in the state.
  A state top-up rides on that system instead of building a new one.
- **Rent-setting algorithms.** New York, Maryland and Connecticut have legislated on algorithmic pricing of
  rents; Virginia has not. This is the cost-of-living companion.

### Phase 6: other states

Replicate where a revenue source already exists (resource royalties, an existing permanent fund, a large
tax expenditure under review). Each state gets its own funding analysis; nothing is copied across.

## Open legal questions

As of 2026-11-22. None of these has been resolved; each needs a primary source before the bill relies on it.

| Question | What is known | What is not |
| --- | --- | --- |
| Can the fund hold company stock? | Va. Const. art. X, § 10 bars the Commonwealth from becoming interested in a company's stock "for the purpose of aiding in the construction or maintenance of its work". The bar is purpose-limited, not total. | Whether equity taken in exchange for a state subsidy falls inside that purpose. |
| Can a fee on data centres be dedicated to a dividend? | The electricity consumption tax already exists as a tax. | Whether Va. Const. art. X, § 8 (no revenue beyond necessary expenses) constrains a tax dedicated to a dividend, and how fees imposed as land-use conditions are limited after *Sheetz v. County of El Dorado*. |
| How is the dividend taxed and counted? | Alaska's is federally taxable and counts for SSI. | Treatment under SNAP and Medicaid, how Alaska protects recipients, and whether Virginia child support (combined gross income) would count it. |
| What residency test is allowed? | Scaling by length of residency is unconstitutional (*Zobel*). | What minimum residency period and proof are permissible. |
| Does a false residency claim carry federal exposure? | A lead only, from secondary material. | Not checked. |

## Method

Borrowed from the working papers that prompted this revision, and applied to every new file:

- **Label every claim** as Verified (with a source link), Analysis, Rule of thumb, or Starting list.
- **Keep enacted law apart from proposals,** and keep a dated list of open questions on each page.
- **Use a federal / Virginia / in-practice table** wherever state law departs from the national rule.
- **State in advance what would show the plan is failing,** and check it at each phase.
- **Make rules executable where they are arithmetic.** The fiscal model's rules are unit-tested against the
  bill. Legal judgments are not pretended to be testable.
- **Record what was rejected.** Design proposals that were considered and not adopted are written down with
  reasons ([design notes](virginia-dividend/design-notes.md)).
- **Public data first.** The revenue figures are published by the legislature's audit commission and money
  committees. Records requests are a fallback, kept narrow, dated and factual.

### What would show this plan is failing

| Prediction | If it fails |
| --- | --- |
| A Virginia drafter can be found to review the bill by the end of Phase 3 | The draft is not credible enough to attract review; simplify it before going further |
| The dedicated revenue source survives the 2027 session's data-centre tax debate | Re-run the funding analysis on whatever replaces it |
| The fiscal model's inputs can all be sourced to official documents | Cut any dividend figure that rests on an unsourced input |
| At least one legislator's office will read the bill | Ask what would have to change, publish the answer, and revise |

## Out of scope

Lawsuits, pressure campaigns, and unsolicited mass e-mail are not part of this project. Contact with public
bodies goes through records requests, formal comment periods, and legislators' offices.

## Sources

- [Constitution of Virginia, art. X, § 10](https://law.lis.virginia.gov/constitution/article10/section10/)
- [Constitution of Virginia, art. X, § 8](https://law.lis.virginia.gov/constitution/article10/section8/)
- [Constitution of Virginia, art. VIII, § 8](https://law.lis.virginia.gov/constitution/article8/section8/)
- [Constitution of Virginia, art. XII, § 1](https://law.lis.virginia.gov/constitution/article12/section1/)
- [*Zobel v. Williams*, 457 U.S. 55 (1982)](https://supreme.justia.com/cases/federal/us/457/55/)
- [Alaska Permanent Fund Dividend Division](https://pfd.alaska.gov/) and its [tax information](https://pfd.alaska.gov/payments/tax-information)
- [Social Security Administration on the dividend and SSI](https://secure.ssa.gov/poms.nsf/lnx/0500830510SEA)
- [Trump Accounts, investor.gov](https://www.investor.gov/TrumpAccounts)
- [Holland & Knight, "Virginia Preserves Data Center Tax Incentive" (Aug. 20, 2026)](https://www.hklaw.com/en/insights/publications/2026/08/virginia-preserves-data-center-tax-incentive)
- [Virginia Mercury on the 2026 budget and data-centre tax](https://virginiamercury.com/2026/06/22/virginia-legislators-advance-205-billion-budget-including-new-tax-on-data-centers/)
- [JLARC Report 598, Data Centers in Virginia (2024)](https://jlarc.virginia.gov/pdfs/reports/Rpt598.pdf)
- [U.S. Census Bureau QuickFacts, Virginia](https://www.census.gov/quickfacts/fact/table/VA)
- [FRED, GDP per capita](https://fred.stlouisfed.org/series/A939RC0A052NBEA)

Figures for the electricity tax and the exemption come from law-firm and press summaries of the 2026 budget,
not from the budget bill itself. Replacing them with citations to the enacted text is a good first pull
request.

## Formula-transparency track (added 2026-12-16)

Runs alongside the dividend plan and doesn't change it. Petitions to the Virginia Department of Taxation and the
FTC were filed on December 16, 2026. Next steps:

1. Record the *Virginia Register* date when the notice is published (due to be sent by December 30, 2026), and add
   every agency response to `petitions/`, verbatim.
2. Verify more state petition routes one at a time, reading each statute ([directory/](directory/)).
3. Find in-state petitioners for Connecticut, Minnesota, New Hampshire and Utah. Each needs a resident with a
   real, stated interest.
4. Voluntary pricing specs: scan only what a seller publishes itself, give a correction window, and report
   results neutrally under the *proposed* standard.

See [docs/formula-transparency.md](docs/formula-transparency.md) and [docs/docket_timeline.md](docs/docket_timeline.md).

