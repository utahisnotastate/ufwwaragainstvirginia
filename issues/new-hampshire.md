# New Hampshire: validation notes

Checked: 2026-11-10 · File: [legislation/new-hampshire.md](../legislation/new-hampshire.md)

## Corrections applied

- **Bill I Sec. 1, table**: new section "541-A:29-a" (inserted "after section 541-A:29") -> "541-A:29-b" (inserted after 541-A:29-a). RSA 541-A:29-a already exists ("Failure of Agency to Act"); see open issue 1. Source: https://www.gencourt.state.nh.us/rsa/html/LV/541-A/541-A-mrg.htm
- **Bill II Sec. 1, Bill II Sec. 2 cross-reference, context, memo, table**: new section "151:2-h" -> "151:2-j". RSA 151:2-h (involuntary admission hearing compliance) and 151:2-i (hospital dementia operational plan) already exist. Source: https://www.gencourt.state.nh.us/rsa/html/XI/151/151-mrg.htm
- **Bill II Sec. 2, table**: new section "167:4-f" -> "167:4-h". RSA 167:4-f (financial eligibility) and 167:4-g (Medicare Savings Program) already exist. Source: https://www.gencourt.state.nh.us/rsa/html/XII/167/167-mrg.htm
- **Bill III Sec. 1 and Sec. 2 cross-reference, table**: new section "21-I:14-d" -> "21-I:14-e". RSA 21-I:14-d is the Advisory Committee on State Procurement. Source: https://www.gencourt.state.nh.us/rsa/html/I/21-I/21-I-mrg.htm
- **Bill III Sec. 2, table**: new section "21-R:9" (after 21-R:8) -> "21-R:17" (after 21-R:16). RSA 21-R:9 is a repealed section number and 21-R:8-a through 21-R:16 are in use. Source: https://www.gencourt.state.nh.us/rsa/html/I/21-R/21-R-mrg.htm
- **Context, memo, Bill I Sec. 1 III(a)**: RSA 125-C described as part of "RSA Title L" -> stated separately. RSA 125-C (Air Pollution Control) is in Title X; Title L is Water Management and Protection. Source: https://www.gencourt.state.nh.us/rsa/html/X/125-C/125-C-mrg.htm
- **Bill headers**: "In the Year of Our Lord Two Thousand Twenty-Six" -> "Two Thousand Twenty-Seven"; memo and fiscal note "169th General Court" / "2026 Session" -> "170th General Court" / "2027 Session" (the 169th General Court is the 2025-2026 biennium). Source: https://gc.nh.gov/senate/calendars_journals/Journals/2026/SJ%2001%20January%207%2C%202026.PDF
- **Bills I and II, Sec. 3**: "take effect July 1, 2026" (past) -> "July 1, 2027".
- **Executive order**: "2026-XX" and "this 2nd day of November ... two thousand twenty-six" -> "2027-XX" and a blank 2027 date. Fourth recital no longer says disposition to educational entities is "authorized and encouraged" by RSA 21-I (the chapter provides for a surplus distribution section that charges recipients; see open issue 5).
- **Context bullet 1 heading**: "Constitutional Balanced Budget ..." -> "Constitutional Appropriations Framework ...". Part II, arts. 5 and 56 concern legislative power and treasury warrants; neither is a balanced-budget clause.
- **Headings**: "bill II", "bill III", "section IV:" (each preceded by a stray private-use character) and the unnumbered or misnumbered Fiscal / Executive Order / Strategy headings -> standard "### Bill II", "### Bill III", "## 4." through "## 7.". Blank first lines inside code blocks removed.
- **Table**: "identical accreditation standards" -> "substantially equivalent licensing standards" (matches bill); removed "aligns with the New Hampshire Medical Society (NHMS)" (implied endorsement); "engineered to" -> "intended to".
- **Memo, context, strategy**: "engineered to clear both [chambers] without procedural delays or contested floor debate", "complies strictly", "rapidly mitigating", "100% voluntary", "Secure early endorsements", "Mobilize", "budget neutrality certification" toned down; "your administration's core governing priorities" made neutral; "Executive Request / Bipartisan Leadership Measure sponsored by the House and Senate Floor Leaders" replaced with ordinary bipartisan sponsorship and a committee consent-calendar recommendation. Strategy bullets re-nested.

## Open issues (suggested pull requests)

### 1. New Hampshire already has a 60-day decision deadline with deemed approval

- **Severity:** substantive
- **Where:** Bill I, Sec. 1; memo Pillar 1; executive order item 1
- **Problem:** RSA 541-A:29 already requires an agency to notify an applicant of deficiencies within 30 days and to approve, deny, or start an adjudicative proceeding within 60 days; RSA 541-A:29-a (2018, amended 2022 and 2023) already provides that if the agency misses the deadline the application "shall be deemed approved", with written confirmation on request, "except as provided in RSA 310". The draft's new section largely restates existing law, uses a longer period (60 business days), and makes the approval only "conditional", so it could weaken the current rule. Source: https://www.gencourt.state.nh.us/rsa/html/LV/541-A/541-A-mrg.htm
- **Suggested PR:** Delete Bill I Sec. 1 or rewrite it as targeted amendments to RSA 541-A:29 and 541-A:29-a (for example the listed exclusions, if they are wanted), and rewrite the memo, table, and executive order item 1 to say that the deadline and default approval already exist.

### 2. License reciprocity already exists at RSA 310:17

- **Severity:** substantive
- **Where:** Bill I, Sec. 2 (new RSA 310:16-a); context bullet 5
- **Problem:** RSA 310:17 (2023) already directs the Office of Professional Licensure and Certification to license professionals holding an active license in good standing from a jurisdiction with substantially similar requirements, with a criminal records check where otherwise required; RSA 310:16 covers military members and spouses. The draft adds a parallel section and assigns issuance to "boards or commissions", whereas under current RSA 310 the office issues licenses. Section 310:16-a is unused, so the number itself is free. Source: https://www.gencourt.state.nh.us/rsa/html/XXX/310/310-mrg.htm
- **Suggested PR:** Replace Sec. 2 with an amendment to RSA 310:17 adding the 30-day issuance deadline, and correct the context and memo to describe reciprocity as existing law.

### 3. Bill II's premise: no certificate of need, and the licensing statute licenses facilities, not devices

- **Severity:** substantive
- **Where:** Bill II, Sec. 1; context bullet 3; executive order item 3
- **Problem:** RSA 151-C (certificate of need) was repealed effective June 30, 2016, so no CON exemption is needed. RSA 151:2 requires licences for listed facility types (hospitals, laboratories performing tests on human samples, ambulatory surgical centers, walk-in care centers and similar); nothing found requires a separate facility licence because an existing clinic adds a non-invasive screening device. The one provision the bill might actually affect is laboratory licensure under RSA 151:2, I(c), which the draft only mentions in passing. "A health clinic operated by a recognized Indian tribe" has no clear application in New Hampshire. Sources: https://www.gencourt.state.nh.us/rsa/html/XI/151-C/151-C-mrg.htm ; https://www.gencourt.state.nh.us/rsa/html/XI/151/151-mrg.htm
- **Suggested PR:** State which RSA 151:2 category the exemption is aimed at (most plausibly I(c), laboratories) and draft it as an exception there; drop "ambulatory surgical facility classification" and the tribal-clinic clause unless a concrete application is identified; retitle the context bullet so it does not suggest a CON hurdle remains.

### 4. Bill form

- **Severity:** minor
- **Where:** All three bills
- **Problem:** New Hampshire bills number sections "1 New Section; ..." and amend by "inserting after section 29-a the following new section:" (section number without the chapter prefix); the drafts use "1." and repeat the chapter. The header "HOUSE/SENATE BILL NO." must become HB or SB, and a bill with a fiscal impact carries an LBA fiscal note request.
- **Suggested PR:** Conform amending clauses to Office of Legislative Services style before filing.

### 5. Bill III and the executive order versus the existing surplus distribution section

- **Severity:** substantive
- **Where:** Bill III, Sec. 1; executive order item 2
- **Problem:** RSA 21-I:11 already establishes a surplus distribution section in the Division of Procurement and Support Services and requires "fair and equitable charges" on recipients of donated surpluses sufficient to cover its costs, deposited in a dedicated fund. A "zero asset-transfer cost" priority conflicts with that funding rule unless 21-I:11 is amended, and an executive order cannot waive it. The University System and Community College System are separately governed bodies, so requiring them to surrender retired equipment through DAS may need different wording. Source: https://www.gencourt.state.nh.us/rsa/html/I/21-I/21-I-mrg.htm
- **Suggested PR:** Amend RSA 21-I:11 to add the education priority and an express fee exception (or keep the handling charge and say so); make executive order item 2 a direction to prioritise eligible institutions within existing law.

### 6. Bill III, Sec. 2 placement

- **Severity:** minor
- **Where:** Bill III, Sec. 2 (RSA 21-R:17)
- **Problem:** RSA 21-R governs the Department of Information Technology; an exemption for building retrofits from "environmental reviews under RSA Title L" (water law) is out of place there and it is unclear which Title L review an indoor server installation would trigger. Source: https://www.gencourt.state.nh.us/rsa/html/I/21-R/21-R-mrg.htm
- **Suggested PR:** Delete Sec. 2 or identify the specific review it removes and place it with the new RSA 21-I section.

## Verified

- RSA 14:31 (Office of Legislative Budget Assistant; general duties) - confirmed. Source: https://www.gencourt.state.nh.us/rsa/html/I/14/14-mrg.htm
- RSA 6-A (State Bonds) - confirmed. Source: https://www.gencourt.state.nh.us/rsa/html/I/6-A/6-A-mrg.htm
- RSA 151-C repealed by 2013, 144:84, effective June 30, 2016 - confirmed. Source: https://www.gencourt.state.nh.us/rsa/html/XI/151-C/151-C-mrg.htm
- RSA 541-A is the Administrative Procedure Act; RSA 310 is the Office of Professional Licensure and Certification chapter; RSA 21-I:11 establishes the Division of Procurement and Support Services; RSA 21-R establishes the Department of Information Technology - confirmed. Sources as above.
- 169th General Court = 2025-2026 biennium, so the session convening January 2027 is the first-year session of the 170th - confirmed. Source: https://gc.nh.gov/senate/calendars_journals/Journals/2026/SJ%2001%20January%207%2C%202026.PDF
- Enacting clause "Be it Enacted by the Senate and House of Representatives in General Court convened:" - consistent with New Hampshire bill form.

## Not verified

- N.H. Const. pt. I, art. 28-a; pt. II, arts. 5, 41 and 56 - text not retrieved in this pass; descriptions are consistent with general knowledge.
- RSA 482-A, 485-A, 482, 485 (Title L), Title XL (agriculture), RSA 153 (fire marshal), RSA 329 (Board of Medicine), Title XXX, RSA 188-F (CCSNH), RSA 187-A (USNH), RSA 161 - not individually opened.
- "Division of Medicaid Services", "Health Facilities Administration", and "Granite Advantage Health Care Program" as current DHHS names (Granite Advantage is codified in RSA 126-AA, not RSA 161/167) - not checked against DHHS.
- "County public health networks" / "community health network clinic" - New Hampshire's public health networks are regional rather than county bodies; the term in the bill has no statutory definition that was found.
- CCSNH seven-college list, USNH institution list, association names (BIA, NHMS, NHHA, NHMA, NHAC), House and Senate committee names for the 2027 session, and each chamber's consent-calendar rules.
- Effective-date convention: July 1, 2027 was chosen as a plausible date; sponsors may prefer 60 days after passage or January 1, 2028.
