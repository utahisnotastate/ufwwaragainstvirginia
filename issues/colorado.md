# Colorado: validation notes

Checked: 2026-11-10 · File: [legislation/colorado.md](../legislation/colorado.md)

## Corrections applied

- **All bill headings, memo, fiscal note**: "Second Regular Session, Seventy-fifth General Assembly", "BILL 26-____" -> "First Regular Session, Seventy-sixth General Assembly", "BILL 27-____". The Seventy-fifth General Assembly sat in 2025-2026; the session convening in January 2027 is the first regular session of the Seventy-sixth.
- **All three bills, Section 3**: "This act takes effect July 1, 2026" (past) -> "January 1, 2028" (a date after the 90-day petition period following a 2027 session). See open issue 6 on the petition-clause wording.
- **Bill I, Section 1 and table**: new "24-4-104.5" -> "24-4-104.7". § 24-4-104.5 (Permits - rules in effect at time of submission of application for a permit control) and § 24-4-104.6 already exist. Source: https://law.justia.com/codes/colorado/title-24/administration/article-4/part-1/
- **Bill II, Section 1, context, memo, table, cross-reference in Section 2**: new "25-3-130" -> "25-3-135". § 25-3-130 is "Intimate examination of sedated or unconscious patient"; Part 1 currently runs to § 25-3-134. Source: https://law.justia.com/codes/colorado/title-25/hospitals/article-3/part-1/
- **Bill II, Section 2 and table**: new "25.5-5-335" -> "25.5-5-341". § 25.5-5-335 is the continuous-coverage feasibility study; Part 3 runs to § 25.5-5-340. Source: https://law.justia.com/codes/colorado/title-25-5/colorado-medical-assistance-act/article-5/part-3/
- **Bill III, Section 2 and table**: new "24-37.5-125" -> "24-37.5-128". § 24-37.5-125 is the statewide longitudinal data system; Part 1 runs to § 24-37.5-127. Source: https://law.justia.com/codes/colorado/title-24/governor-s-office/article-37-5/part-1/
- **Context, memo, Bill III title and § (1), table, fiscal note, executive order**: "Department of Personnel and Administration (DPA) State Surplus Property Program" -> "Colorado state agency for surplus property (Division of Correctional Industries, Department of Corrections)". § 24-82-401 creates the agency in the division of correctional industries in the department of corrections, not in DPA. Source: https://law.justia.com/codes/colorado/title-24/state-property/article-82/part-4/section-24-82-401/
- **Context, fiscal note, strategy**: local-mandate authority "Senate Bill 91-217" and the statement that TABOR § 20(9) "prohibits" unfunded mandates -> "C.R.S. § 29-1-304.5" (a new unfunded state mandate is optional for the local government) and an accurate paraphrase of § 20(9) (a local district may reduce or end its subsidy to a delegated program). Source: https://law.justia.com/codes/colorado/title-29/general-provisions/article-1/part-3/section-29-1-304-5/
- **Context**: CDPHE "heavily regulates health facility construction ... and clinical laboratory operations under Title 25, Article 3" -> "licenses hospitals, community clinics, ambulatory surgical centers, and other health facilities" (what § 25-3-101 actually covers). Source: https://law.justia.com/codes/colorado/title-25/hospitals/article-3/part-1/section-25-3-101/
- **Bill II definition**: removed "PHASE-CONJUGATE" from "CELLULAR PHASE-CONJUGATE IMAGING ANALYZERS" (editorial rule).
- **Memo, table**: "60-day deemed approved" -> "60-business-day deemed conditionally approved"; "identical accreditation standards" -> "substantially equivalent licensing standards" (to match bill text).
- **Executive order**: "D 2026-XX", dated November 1, 2026 -> "D 2027 XXX" with a blank 2027 date.
- **Strategy and tone**: removed "Governor's Legislative Floor Leaders" (not a Colorado institution), "Administration Priority Measure", "engineered to clear ... without ... contested floor debate", "Preempts environmental and energy litigation", "aligns with the Colorado Medical Society" (implied endorsement), "TABOR Compliance Determination", "100% voluntary".

## Open issues (suggested pull requests)

### 1. Colorado already has an occupational credential portability program

- **Severity:** substantive
- **Where:** Bill I, Section 2 (new § 12-20-202.5); memo pillar 1; table
- **Problem:** C.R.S. § 12-20-202 (3) already establishes the "occupational credential portability program" for Title 12 regulators (added by HB 20-1326, the Red Tape Reduction Act, and amended by SB 22-116 and HB 24-1097), with its own eligibility tests and listed exceptions. The draft adds a parallel section that applies "notwithstanding any other provision of law", uses a different eligibility test, and requires a fingerprint check that many Title 12 practice acts do not require. Source: https://law.justia.com/codes/colorado/title-12/division-of-professions-and-occupations/article-20/part-2/section-12-20-202/
- **Suggested PR:** Replace Section 2 with an amendment to § 12-20-202 (3) adding a 30-day decision deadline for complete portability applications; drop the blanket fingerprint requirement; restate the memo and table accordingly. Also fix "THIS TITLE 12 OR ARTICLE 240 OF THIS TITLE 12" (redundant).

### 2. Bill II exempts equipment from a licensing scheme that licenses facilities, in a state with no CON

- **Severity:** substantive
- **Where:** Bill II, Section 1 (new § 25-3-135); context bullet 2; executive order item 3
- **Problem:** Colorado has no certificate-of-need program (the Part 5 "Certificate of Public Necessity" heading in Article 3 has no current sections). § 25-3-101 licenses facility types (hospitals, community clinics, ambulatory surgical centers, etc.), not devices, and already excludes facilities "wholly owned and operated by any governmental unit or agency", which covers county and district public health agency clinics. Article 3 contains no "clinical laboratory certification" requirement to waive. The draft does not identify any current CDPHE requirement that adding a non-invasive screening device triggers. Source: https://law.justia.com/codes/colorado/title-25/hospitals/article-3/part-1/section-25-3-101/
- **Suggested PR:** Identify the specific CDPHE rule (6 CCR 1011-1) that would otherwise apply, or delete Section 1 and keep only the Medicaid section with its own definition. Revise executive order item 3, since guidance cannot create a statutory exemption.

### 3. Surplus-property statute cited governs federal surplus, and the agency is in Corrections

- **Severity:** substantive
- **Where:** Bill III, Section 1 (new § 24-82-403.5)
- **Problem:** Title 24, Article 82, Part 4 creates the state agency for surplus property inside Correctional Industries, and § 24-82-403 authorizes it to acquire and distribute federal surplus property; the former state-surplus section § 24-82-410 is repealed. The draft's reference to "PUBLIC AUCTION ... OR SURPLUS SCRAP DISPOSAL UNDER THIS PART 4" therefore points at provisions that do not exist. State-owned surplus disposition should be traced to the Correctional Industries statutes (Title 17, Article 24) and the fiscal rules before this section is placed. Sources: https://law.justia.com/codes/colorado/title-24/state-property/article-82/part-4/ and https://law.justia.com/codes/colorado/title-24/state-property/article-82/part-4/section-24-82-403/
- **Suggested PR:** Locate the current authority for disposing of state-owned surplus (not verified here), move the new program there or cross-reference it, and correct the "under this part 4" language. Confirm whether "zero asset-transfer cost" conflicts with § 24-82-405 (transfer charges) and the agency's revolving fund (§ 24-82-409).

### 4. Shot-clock does not address existing APA licensing and permit sections

- **Severity:** minor
- **Where:** Bill I, Section 1 (new § 24-4-104.7)
- **Problem:** § 24-4-104 (licenses - issuance, suspension or revocation, renewal) and § 24-4-104.5 (permit applications governed by rules in effect at submission) already regulate agency licensing. The draft defines a new term "administrative permit" instead of using the APA's "license" and does not say how conditional approval interacts with § 24-4-104 hearing rights. Source: https://law.justia.com/codes/colorado/title-24/administration/article-4/part-1/
- **Suggested PR:** Use the APA definition of "license" and add a sentence reconciling the new section with § 24-4-104.

### 5. Facility retrofit exemption is misplaced and undefined

- **Severity:** minor
- **Where:** Bill III, Section 2 (new § 24-37.5-128)
- **Problem:** Article 37.5 governs the Office of Information Technology; it has no building or environmental review function, and the draft does not name the reviews being waived. Source: https://law.justia.com/codes/colorado/title-24/governor-s-office/article-37-5/part-1/
- **Suggested PR:** Name the specific reviews (for example Division of Fire Prevention and Control school construction review under Title 24, Article 33.5, Part 12 - which Bill I expressly preserves) or delete the section.

### 6. Bill format: petition clause and title

- **Severity:** minor
- **Where:** All three bills, Section 3 and bill headings
- **Problem:** Colorado's petition clause is a standard multi-sentence paragraph (effective date following the ninety-day period after final adjournment, with a referendum contingency), not the one-line form used here. Introduced bills also carry "A BILL FOR AN ACT" above the "CONCERNING ..." title, and Bill III's title uses semicolons instead of the "and, in connection therewith" form. The standard wording was not fetched in this pass.
- **Suggested PR:** Replace Section 3 in each bill with the Office of Legislative Legal Services standard petition clause and add the "A BILL FOR AN ACT" heading.

## Verified

- C.R.S. Title 24, Article 4 is the State Administrative Procedure Act (§ 24-4-101 short title) - confirmed. Source: https://law.justia.com/codes/colorado/title-24/administration/article-4/part-1/
- C.R.S. Title 12, Article 20 (Division of Professions and Occupations); Part 2 is §§ 12-20-201 to 12-20-206, so § 12-20-202.5 is free - confirmed. Source: https://law.justia.com/codes/colorado/title-12/division-of-professions-and-occupations/article-20/part-2/
- C.R.S. Title 25, Article 3, Part 1 (Hospitals) and § 25-3-101 licensing - confirmed. Source: https://law.justia.com/codes/colorado/title-25/hospitals/article-3/part-1/
- C.R.S. Title 25.5, Article 5 is within the Colorado Medical Assistance Act - confirmed. Source: https://law.justia.com/codes/colorado/title-25-5/colorado-medical-assistance-act/article-5/
- C.R.S. Title 24, Article 82, Part 4 "State Agency for Surplus Property" (§§ 24-82-400.3 to 24-82-410); § 24-82-403.5 is free - confirmed. Source: https://law.justia.com/codes/colorado/title-24/state-property/article-82/part-4/
- C.R.S. Title 24, Article 37.5 (Office of Information Technology, in the Governor's Office) - confirmed. Source: https://law.justia.com/codes/colorado/title-24/governor-s-office/article-37-5/
- C.R.S. § 29-1-304.5 (state mandates on local governments) - confirmed. Source: https://law.justia.com/codes/colorado/title-29/general-provisions/article-1/part-3/section-29-1-304-5/

## Not verified

- Colo. Const. art. X, § 20 (TABOR voter-approval and spending-limit rules), art. X, § 16 (balanced budget), art. XI (debt), art. IV, § 2 (executive power), and the 120-day session limit (art. V, § 7) - believed correct; constitutional text not fetched.
- Year of CON repeal (1987) - not checked against a primary source.
- Title-level references for ECMC (Title 34), State Engineer (Title 37), Division of Fire Prevention and Control (Title 24, Article 33.5, Part 12), and Title 12, Article 240 (Medical Practice Act) - not individually fetched.
- "Statutory 15% reserve" in the fiscal note - the General Fund reserve percentage has been changed by recent budget legislation and was not checked.
- Colorado Community College System having 13 colleges; "Accountable Care Collaborative" as the current name of the Medicaid delivery system - not checked.
- Committee names (Senate Business, Labor, & Technology; Senate Health & Human Services; House Business Affairs & Labor; House Health & Human Services; Appropriations) - current for the Seventy-fifth General Assembly to the best of our knowledge; not checked, and may change in 2027.
- Executive order numbering format ("D 2027 XXX") and the attestation block - not checked against a recent order.
- That the new section numbers remain free after the 2026 session - checked against Justia's current compilation only.
