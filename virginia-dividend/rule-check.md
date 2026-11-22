# Rule check: Commonwealth Dividend Act (working draft)

Version 0.1, 2026-11-22. This is the bill restated as a rule tuple and then tested for three structural
defects: outcomes that can never happen, loops that never end, and payment paths with no ceiling. It is a
contributor's analysis, not a legal opinion.

## The bill as a rule tuple

| Part | Content |
| --- | --- |
| **States** | `NO_FUND` -> `FUND_ESTABLISHED` -> `AMOUNT_CERTIFIED` -> `APPROPRIATED` (or `NOT_APPROPRIATED`) -> `APPLICATIONS_OPEN` -> `ELIGIBILITY_DECIDED` -> `PAID` -> `UNCLAIMED_RETURNED` |
| **Triggers** | Effective date (if Enactment 6 is met); end of each fiscal year (June 30); certification date [September 1]; passage of an appropriation act; application window January 1 to March 31; payment date [October 31]; two years unclaimed |
| **Conditions** | An appropriation exists (art. X, § 7; § 2.2-2383(B)); applicant domiciled all qualifying year and on application date; present [183] days or excused; no competing claim elsewhere; application in time |
| **Exceptions** | Federal law requires counting the dividend (§ 2.2-2387(A)); child or spousal support orders may reach it (§ 2.2-2387(E)); allowable absences (§ 2.2-2385(A)(2)) |
| **Actions** | Certify; pay equal dividends; reserve and pay hold-harmless assistance; recover wrongful payments; report; audit |
| **Failure modes** | No appropriation; revenue source expires; hold-harmless demand exceeds reserve; administrative cost growth; eligibility disputes; fund raided by later legislation |

## Check 1: outcomes that can never happen

| Finding | Where | Status |
| --- | --- | --- |
| **The whole act never takes effect unless the 2027 budget funds it.** Enactment 6 is deliberate, but it means the bill is inert without a matching budget amendment. | Enactment 6 | By design; stated at the top of the bill |
| **Dedication of the tax cannot happen through this bill.** The tax lives in the Appropriation Act, not the Code. Enactment 3 by itself moves nothing. | Enactments 3, 4 | Open. Marked as drafting requests |
| **The first dividend cannot be paid before the fund has a full year of deposits.** With deposits from July 1, 2027, a qualifying year of 2028 and payment by October 31, 2029 fit. An earlier first dividend year would certify an amount of zero. | § 2.2-2384; Enactment 7 | Fixed by Enactment 7's dates |
| **The amount per person depends on a count that is not known when the amount is certified.** Certification is in September; applications close the following March. | §§ 2.2-2384(C), 2.2-2386(B) | Fixed: the per-person amount is computed from approved applications, and the September figure is only an estimate |
| **Late-approved applicants are promised "the same amount" after the appropriation has been divided.** If many are approved late, the money may already be spent. | § 2.2-2386(C) | Fixed: a contingency for pending applications is set aside before the per-person amount is computed |
| **Investment by the Virginia Retirement System cannot happen** without a matching authorisation in Title 51.1. | § 2.2-2383(C); Enactment 5 | Open. Marked as a drafting request |

## Check 2: loops that never end

| Finding | Where | Status |
| --- | --- | --- |
| Reconsideration could be requested repeatedly. | § 2.2-2389 | Fixed: one request, 30 days, then judicial review |
| The Authority has no deadline consequence if it misses its 60-day decision. | § 2.2-2389(A) | Fixed: a request not decided in 60 days is deemed denied, which makes it reviewable |
| Unclaimed dividends could sit indefinitely. | § 2.2-2386(D) | Fixed: returned to the fund after two years |

## Check 3: payment paths with no ceiling

| Finding | Where | Status |
| --- | --- | --- |
| Total dividends in a year | § 2.2-2386(B) | Capped by the appropriation, which § 2.2-2384(D) ties to the certified amount |
| Hold-harmless assistance | § 2.2-2387(C) | Capped at [3]% of the payout, reduced pro rata. **Consequence:** in a bad year some people are not made whole. That is a policy cost, stated here so nobody is surprised |
| Administrative expenses | § 2.2-2382(C) | Capped, with a \$10 million floor. External manager and custodian fees have their own cap of [0.5]% of market value. The right percentage is a policy choice not yet researched |
| Interest on recoveries | § 2.2-2388(B) | Tied to a statutory rate; the section cited is not yet verified |
| Borrowing | § 2.2-2382(B) | Prohibited |
| The distributable amount when the General Assembly appropriates more than certified | § 2.2-2384(D) | Fixed in the text by § 2.2-2384(E). **Still open in substance:** a later budget can override a statute, which is the case for the amendment track |

## Other problems found while checking

1. **"Domiciled throughout the qualifying year" may be read as a durational residency requirement.** Alaska's
   equivalent has operated since *Zobel*, but this draft has not checked how Virginia or federal courts would
   treat it. Listed as an open question.
2. **Newborns.** § 2.2-2385(B) covers a child born to an eligible individual. A child born to parents who are
   not eligible (for example, who arrived mid-year) is not covered. Probably acceptable; say so explicitly or
   fix it.
3. **Subsection B of § 2.2-2387 reaches into Title 20 from Title 2.2.** It works as law but is poor drafting.
   Enactment 5 asks for a proper conforming amendment.
4. **Garnishment for "debts owed to the Commonwealth"** could let agencies intercept most low-income
   recipients' dividends. Bracketed as a policy choice; consider deleting.
5. **No severability or sunset clause.** Virginia has a general severability statute; not checked. No sunset
   is intended.
6. **Data sharing.** § 2.2-2382(A)(iv) authorises agreements with the tax, social-services and motor-vehicle
   agencies. Each has its own confidentiality statute (tax information especially). Not analysed.

## What would change this analysis

- A reading of the enacted text of Item 3-5.24 by someone who works with the Appropriation Act.
- Confirmation of how need-based federal programmes count the payment (7 CFR 273.9 for SNAP; 42 CFR 435.603
  for Medicaid). Neither has been read for this draft.
- A Virginia drafter's view on whether an independent authority in Chapter 22 is the right vehicle, as
  against a fund administered by the Department of the Treasury.
