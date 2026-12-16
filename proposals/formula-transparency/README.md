# Proposal: make Virginia's tax formulas public and flag the cliffs

**Status: proposal, added 2026-12-16. Not filed, not reviewed by a lawyer, not part of the dividend bill.**

This is a side project, separate from the [roadmap](../../ROADMAP.md). It does not need the General Assembly:
any person may petition a Virginia agency to adopt a regulation, and the agency must publish the petition,
take comment, and answer in writing. The request here is narrow. The Department of Taxation would publish
the formulas it already uses for credits and phase-outs, with worked examples, and a table of every income
range where an extra dollar of income costs more than ten cents of credit.

Why it fits this project: it is rules-as-code applied to existing law, it costs little, and the cliff table
would give the dividend work real data on how Virginia's credits interact with income.

| File | What it is |
| --- | --- |
| [petition-virginia.md](petition-virginia.md) | Draft petition under Va. Code § 2.2-4007, with the requested regulation text |
| [formula.spec.json](formula.spec.json) | The proposed machine-readable format, with four **illustrative** formulas (none is a real Virginia credit) |
| [cliff_check.py](cliff_check.py) | Checks each formula against its worked examples and scans every dollar of income for cliffs. `python cliff_check.py` |
| [test_cliff_check.py](test_cliff_check.py) | 7 tests. `python -m unittest test_cliff_check -v` |

## Citations

| Citation | Used for | Label |
| --- | --- | --- |
| [Va. Code § 2.2-4007](https://law.lis.virginia.gov/vacode/title2.2/chapter40/section2.2-4007/) | Right to petition; 14-day notice, 21-day comment, 90-day written decision | Verified 2026-12-16 |
| [Va. Code § 58.1-203](https://law.lis.virginia.gov/vacode/58.1-203/) | Tax Commissioner's power to issue regulations | Verified 2026-12-16 (title and first sentence) |
| [23VAC10, chapter list](https://law.lis.virginia.gov/admincode/title23/agency10/) | Chapter 30 is reserved; Chapter 11 is the public participation guidelines | Verified 2026-12-16 |
| Penalty relief for good-faith reliance (petition § 23VAC10-30-40(B)) | Whether the Department can treat reliance on its own published formula as reasonable cause | **Not verified.** Left as an open question in the text |
| Department mailing address and coordinator | Where to send it | **Not verified.** Look it up on the Regulatory Town Hall before filing |

## Open questions

1. Is publication "interpretation and enforcement" within § 58.1-203, or would the Department say it needs a
   statute? If the latter, the same text can go to a legislator as a bill.
2. Which individual income tax formulas actually phase out with income? Encoding one real credit, with its
   Code section, in `formula.spec.json` is the most useful next step and would show whether the cliff table
   finds anything.
3. Should the Department of Social Services get a parallel petition for benefit programmes? Benefit cliffs
   are usually much steeper than tax-credit phase-outs.

## Before anyone files it

Fill in the bracketed items on a private copy, not in this repository. Check the two "not verified" rows.
Read the Department's public participation guidelines (23VAC10-11). Filing is a public act: the petitioner's
name is published in the *Virginia Register*.
