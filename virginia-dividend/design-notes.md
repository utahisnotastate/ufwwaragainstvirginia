# Design notes: proposals reviewed, December 2026

A set of proposed upgrades to this folder was reviewed on 2026-12-07. This file records what was adopted,
what was not, and why, so that the same ideas are not re-argued from scratch. The test applied to each was
the project's own: does it make the bill more correct, more honest, or more likely to survive review by a
practising drafter?

## Adopted

| Proposal | What was done |
| --- | --- |
| Every rule in the rule check should be an executable assertion | [`test_fiscal_model.py`](test_fiscal_model.py): 17 tests, each tied to a section of the bill. The accounting tests recompute the fund balance from deposits, earnings and payouts independently, so they can actually fail |
| Check that money in equals money out | Same test file. The model now records every flow so the check is not circular |
| Test how the payout behaves under shocks | A stress test in the model: revenue falls 30%, the tax expires, markets fall 30% |
| Model the tax without its \$600 million cap | A sensitivity table using round hypothetical collections. No estimate of uncapped collections is asserted, because no official one was found |
| Give per-household figures | Added, using the Census household count and average household size |
| Account for the 2027 session proposals on the same revenue | The bill-credit proposal announced December 1, 2026 is compared side by side in [fiscal-model.md](fiscal-model.md) and added to the roadmap |
| Record the state's return on the sales tax exemption | Added to the inputs as a reported figure (22 cents per dollar), pending a reading of the JLARC document |

## Not adopted

| Proposal | Why not |
| --- | --- |
| A statutory "Title II" writing a payout-smoothing formula, a statistical floor, an alarm threshold and an error-correcting ledger into the bill as equations | A statute a court, a treasurer and a legislator cannot read will not be enacted or administered. The bill already smooths its draw by averaging five years of fund value, which is the same idea in plain words and is how Alaska does it. Nothing was lost by leaving the equations out |
| Replace the payout rule with a damped update that converges to paying out all revenue each year | It contradicts the purpose of the bill. With steady revenue that rule distributes everything and accumulates nothing beyond a 10% reserve, so no permanent fund is built |
| A guaranteed payout floor computed from forecast residuals | The guarantee holds only if past and future errors are exchangeable, which revenue series are not, and there is no history to compute it from: the tax was first collected in September 2026. The proposed code demonstrated the method on invented data. A floor that cannot be honoured is worse than none; § 2.2-2384(D) instead says plainly what happens when money is short |
| Robust trend-fitting and a sequential shortfall alarm on quarterly collections | Sound techniques with nothing to run on yet. Worth revisiting once the State Corporation Commission has published two or more years of monthly collections |
| A 22-node public ledger that splits each monthly total into coded shares | Error-correcting codes repair accidental corruption; they do not establish who published a figure or that it is true. One monthly total does not need sharding. The bill already requires machine-readable publication (§ 2.2-2381) and an annual audit by the Auditor of Public Accounts (§ 2.2-2390). If tamper-evidence is wanted later, publishing a signed hash of each report is the standard tool |
| A script appending a standard "verified invariants" block to all 54 legislation files | Those files are the legacy three-bill drafts and contain no dividend, so the block would describe something that is not there, and "verified" would be untrue. It would also undo the first release's removal of invented terminology |
| Auto-generate drafts for Connecticut and Kansas from a template | A one-paragraph stub is not a draft. The roadmap's position is that each state needs its own funding analysis before any text is written |
| Map Virginia's fiscal structure onto every other state automatically | Whether a state can fund a dividend depends on what revenue it has and what its constitution allows. That is research per state, not a computation |
| Pay per household through a utility-bill credit instead of per person | It is a different policy, and a legitimate one: see the comparison in [fiscal-model.md](fiscal-model.md). This draft stays per person because a bill credit misses people with no account in their name and because equal individual shares are the simplest design to defend |
| Remove the cap, repeal the sunset, and condition the sales tax exemption on a minimum return, all inside this bill | Each is a separate tax-policy fight with its own opponents. Loading them onto the dividend bill gives every one of those opponents a reason to kill it. They belong in the roadmap as later rungs. The specific figure offered for uncapped collections had no source |
| A local web dashboard, and a paid software product built from the model | Out of scope for a public-domain policy repository at this stage. The model is 200 lines and prints its own tables |
| Framing drawn from fiction | Excluded from this repository since its first release |

## A correction this review produced

Checking the proposals against the model showed something the earlier draft of the fiscal analysis did not
say: for about twenty years, building a fund pays residents **less** than simply passing the tax through.
That is now stated at the top of [fiscal-model.md](fiscal-model.md). The case for the fund is permanence, and
the case has to be made on those terms.

## Second review, 2026-12-16

A further set of proposals arrived as an "audit" of the repository written from its file list and byte
counts, without the files being read, plus two scripts. Each claim was checked against the files.

| Claim or proposal | Finding | Outcome |
| --- | --- | --- |
| Connecticut and Kansas are missing | True, and already documented as deliberate in README.md, CONTRIBUTING.md and ISSUES.md | No stubs written, for the reason in the first review. The new checker now fails if either file appears without the docs being updated |
| Files differ in size, so depth is uneven | True of byte counts (8 KB to 20 KB notes, 17 KB to 40 KB drafts), but size measures length, not correctness. The legacy drafts are not being repaired one by one | Rejected as a gate. A minimum file size would reward padding |
| Only Virginia has executable checks | True, and by design: the roadmap gives each state its own funding analysis | No change |
| There is no CI | True | Adopted: `.github/workflows/checks.yml` runs the 17 fiscal-model tests and a new consistency checker on every pull request |
| A completeness and citation-hygiene script | The coverage idea is sound. Byte floors and a rule that every file containing "§" must carry a bracketed tag would fail most of the repository without finding a single wrong citation | Adopted in a different form: [`scripts/check_repo.py`](../scripts/check_repo.py) checks coverage against the documented gaps, status banners, the ISSUES.md counts against the notes, the published fiscal tables against the model's real output, test counts and names quoted in the docs, and relative links |
| Replace the equal dividend with an income-tested curve that phases down smoothly from \$1,200 to \$200 | It contradicts the bill: § 2.2-2385(C) says the amount "shall not vary with ... income". An income test would also need income verification the bill deliberately avoids | Rejected |
| A 2,000-path Monte Carlo of reserve solvency, with a "conformal" payout floor | The simulated revenue averaged \$4.5 billion a year against an actual cap of \$600 million, and the floor was computed from the same invented draws. The first review rejected the same method for the same reason | Rejected. The existing stress test uses the bill's own formula and real inputs |
| Shapley-Shubik and Banzhaf power indices, a spatial-voting check and a "Colonel Blotto" media-spending optimizer, over six invented voting blocs | Every input was made up, so every output was too. CONTRIBUTING.md forbids predicting votes, ISSUES.md P-3 already flags the legacy drafts for doing so, and campaign spending is out of scope in the roadmap | Rejected |
| Self-amending sunset triggers, an interstate reciprocity compact | Ideas, not defects. Both raise legal questions (delegation, the Compact Clause) that would need a primary source before entering the bill | Not adopted now; either can be proposed as an issue under "Changing the policy itself" |

The second script in the proposal was cut off mid-line and could not have run as delivered.

## Third review, 2026-12-16: the "zero politician" pack

A pack of 13 files followed: two rulemaking petitions, a private "covenant", Connecticut and Kansas files, a
press kit, JSON specs, a script and tests.

| Item | Finding | Outcome |
| --- | --- | --- |
| Virginia petition asking the Department of Taxation to publish its credit formulas and a cliff table | A real, low-cost channel: Va. Code § 2.2-4007 lets any person petition an agency, which must take comment and answer in writing. The citations to § 2.2-4007, § 58.1-203, 23VAC10-11 and the reserved Chapter 30 check out | Adopted as a side proposal in [`proposals/formula-transparency/`](../proposals/formula-transparency/), rewritten: personal contact details removed, the unrelated constitutional citation dropped, the first request limited to individual income tax, and the penalty "safe harbor" turned into an open question because a regulation may not be able to waive a statutory penalty |
| Formula spec and cliff-detection test | Useful format. The original test only compared the spec's sample points, so it could miss a cliff between them | Adopted: `cliff_check.py` evaluates each formula and scans every dollar, with its own test file |
| Federal petition to the FTC | A different subject (private-sector fee schedules) aimed at a federal agency. Out of this repository's scope | Not added. It could be filed personally |
| A private "covenant" said to bind signatories and every beneficiary in all 56 jurisdictions with "zero legislative approval" | A contract binds those who sign it; it cannot create a public dividend or bind people who never agreed. The headline claim is false, and it reuses the income-tested curve already rejected | Rejected |
| Connecticut and Kansas "drop-in" files | Four one-line section summaries each, built on the covenant and the unverified citations; no bill text | Rejected, for the reason in the first review |
| Press kit with debate "pivots" | Claims of "math-verified" solvency rest on invented numbers, and the slogans break the editorial standards in CONTRIBUTING.md | Rejected |
| Script estimating each channel's chance of success and a legislator "adoption cascade" | Every probability and utility weight was typed in by hand; the tests assert the outcomes those numbers were chosen to produce. The trust "solvency" test cannot fail, because its payout rule never lets the balance go below the floor | Rejected |
| Extra CC0 "credit waiver" | The repository is already CC0 and the README already says "put your own name on it" | Not needed |

