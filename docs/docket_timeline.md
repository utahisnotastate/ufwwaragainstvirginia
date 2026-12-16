# Docket Timeline (replaces Batch 3's "Docket Swarm")

Batch 3 proposed filing Connecticut, Virginia and the FTC in the same week, then using Connecticut's 30-day clock as the first news hook. Two problems:

- **Connecticut isn't yours to file.** Its courts limit § 4-174 petitions to people with a specific, legally protectable interest. A Virginia resident doesn't have one. A Connecticut taxpayer has to file it.
- **A denial is not a scandal.** Agencies deny most rulemaking petitions, usually for routine reasons such as staff time, other priorities, or "already available on our website." Treating each denial as proof the agency is "hiding its math" will cost credibility with exactly the staff and reporters you need.

## What's actually running

| Date | Event | Source of the date |
| --- | --- | --- |
| Dec 16, 2026 | Virginia and FTC petitions filed; FTC supplement filed | Sent emails |
| **Dec 30, 2026** | Virginia Tax must send notice to the *Virginia Register* | Va. Code § 2.2-4007(B), 14 days |
| Register date + 21 days | Virginia public comment closes | § 2.2-4007(C) |
| Comment close + 90 days | Virginia written decision due (no court review) | § 2.2-4007(C) |
| ~Feb 14, 2027 | Your own follow-up with the FTC if there's no docket number | No fixed deadline in 16 C.F.R. § 1.31 |

Run `python3 scripts/verify_ct_ks.py` for the computed dates. Once the Register date is known, add it to `specs/filing_clocks.json`.

## Adding states without overreaching

The verified routes with deadlines are Minnesota (60 days; file in person or by U.S. mail), New Hampshire (30 days), Utah (60 days; mandamus available if the agency doesn't act) and Connecticut (30 days). Each needs a petitioner who lives there and can truthfully state an interest. `scripts/generate_petition_scaffold.py` drafts the petition and won't run without that statement.

**Good uses of a response, granted or denied:** quote it in a Virginia Town Hall comment, give it to a legislator along with `STEAL_THIS_BILL.md`, and put it in the repo. Present a denial accurately: the agency said no, here are its reasons, and here is the one-page bill that would require the disclosure anyway.
