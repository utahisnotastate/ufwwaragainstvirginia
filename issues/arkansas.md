# Arkansas: validation notes

Checked: 2026-11-10 · File: [legislation/arkansas.md](../legislation/arkansas.md)

## Corrections applied

- **All bill headings, memo, fiscal note**: "95th General Assembly, Regular Session, 2026" -> "96th General Assembly, Regular Session, 2027". 2026 was a fiscal session of the 95th General Assembly; the next regular session is the 96th in 2027. Source: https://www.arkleg.state.ar.us/
- **Bills I and II, Section 3**: effective date "July 1, 2026" (past) -> "January 1, 2028" (a fixed date later than the default effective date for a 2027 act without an emergency clause).
- **Context, memo, Bill II, fiscal note, table**: "Revenue Stabilization Act, A.C.A. § 19-5-101 et seq." -> "Revenue Stabilization Law, A.C.A. § 19-20-101 et seq." Title 19 was recodified; the Revenue Stabilization Law is now Subtitle 2, Chapter 20. Source: https://law.justia.com/codes/arkansas/title-19/subtitle-2/chapter-20/
- **Bill III and all references**: "Title 19, Chapter 11, Subchapter 2, § 19-11-245" -> "Title 19, Chapter 61, Subchapter 6, § 19-61-604"; existing-law reference "§ 19-11-242" -> "§ 19-61-602" (Commodity management rules). Old Chapter 11 no longer exists; the Arkansas Procurement Law is Chapter 61 and commodity management is Subchapter 6 (§§ 19-61-601 to 19-61-603). Source: https://law.justia.com/codes/arkansas/title-19/subtitle-4/chapter-61/subchapter-6/
- **Context, memo, Bill III, table, fiscal note, executive order**: "Department of Finance and Administration (DFA) Marketing and Redistribution" -> "Department of Shared Administrative Services (SAS) ... Marketing and Redistribution"; "Department of Transformation and Shared Services (TSS), Division of Information Systems (DIS)" -> "Department of Shared Administrative Services, Office of State Technology (OST)". Act 205 of 2025 renamed the department; § 25-4-104 is now "Office of State Technology"; § 19-61-602 places surplus-commodity rules with the State Procurement Director and refers to SAS employees. Sources: https://law.justia.com/codes/arkansas/title-25/chapter-4/ and https://law.justia.com/codes/arkansas/title-19/subtitle-4/chapter-61/subchapter-6/section-19-61-602/ and https://sas.arkansas.gov/news/bill-to-rename-state-department-gets-ok/
- **Bill I, Section 1 and table**: new "§ 25-15-220" -> "§ 25-15-222". §§ 25-15-220 (Rulemaking power to be narrowly interpreted) and 25-15-221 (Electronic filing system) already exist. Source: https://law.justia.com/codes/arkansas/title-25/chapter-15/subchapter-2/
- **Bill I, Section 2 and table**: new "§ 17-1-110" -> "§ 17-1-111", and "Title 17, Chapter 1, Subchapter 1" -> "Title 17, Chapter 1". § 17-1-110 (Licensing of certain individuals) already exists and Chapter 1 has no subchapters. Source: https://law.justia.com/codes/arkansas/title-17/subtitle-1/chapter-1/
- **Bill II, Section 1, context, memo, table**: new "§ 20-8-108" -> "§ 20-8-114". § 20-8-108 is "Fees and fines"; the subchapter runs to § 20-8-113. Source: https://law.justia.com/codes/arkansas/title-20/subtitle-2/chapter-8/subchapter-1/
- **Bill II, Section 2 and table**: new "§ 20-77-145" -> "§ 20-77-160". § 20-77-145 is "Vagus nerve stimulation therapy system device reimbursement rates"; the subchapter runs to § 20-77-159. Source: https://law.justia.com/codes/arkansas/title-20/subtitle-5/chapter-77/subchapter-1/
- **Bill III, Section 2 and table**: new "§ 25-4-130" -> "§ 25-4-133". § 25-4-130 is "Statewide data integration and exchange"; the chapter runs to § 25-4-132. Source: https://law.justia.com/codes/arkansas/title-25/chapter-4/
- **Context, fiscal note, strategy**: local-mandate authority "Ark. Const. amend. 7" -> "A.C.A. § 10-2-114" (Bills imposing new or additional costs on municipality or county - Fiscal impact statements). Amendment 7 is the initiative and referendum amendment and says nothing about local mandates. Source: https://law.justia.com/codes/arkansas/title-10/chapter-2/subchapter-1/
- **Context**: POA regime described as covering "health care facility expansion ... and specialized health technology" -> "long-term care facility and home health expansion", per the definition of "health facility" in § 20-8-101. Source: https://law.justia.com/codes/arkansas/title-20/subtitle-2/chapter-8/subchapter-1/section-20-8-101/
- **Context**: fire-safety citation "Title 12, Chapter 8" -> "Title 12, Chapters 8 and 13" (Chapter 13, Subchapter 1 is the Fire Prevention Act; Chapter 8 is the State Police). Source: https://law.justia.com/codes/arkansas/title-12/subtitle-2/chapter-13/
- **Throughout**: "ADEQ" -> "DEQ" (Division of Environmental Quality of the Department of Energy and Environment).
- **Bill II title**: "TO AMEND THE ARKANSAS MEDICAID ACT" -> "TO AMEND THE LAW CONCERNING THE ARKANSAS MEDICAID PROGRAM" (no act by that short title was found in Title 20, Chapter 77).
- **Memo, table**: "60-day deemed approved" -> "60-business-day deemed conditionally approved"; "identical accreditation standards" -> "substantially equivalent licensing standards" (both to match the bill text).
- **Executive order**: "PROCLAMATION / EXECUTIVE ORDER NO. 26-XX", dated November 1, 2026 -> "EXECUTIVE ORDER NO. 27-XX" with a blank 2027 date.
- **Strategy and tone**: removed "Governor's Floor Leaders" (not an Arkansas institution), "Administration Priority Measure", "Revenue Stabilization Act compliance certification", promised passage "without recorded division or contested debate", "engineered to", "align with the Arkansas Hospital Association" and "aligns with the Arkansas Medical Society" (implied endorsements). Bills are no longer described as "referred" to the Joint Budget Committee.

## Open issues (suggested pull requests)

### 1. Bill II exempts equipment from a permit regime that does not cover it

- **Severity:** blocking
- **Where:** Bill II, Section 1 (new § 20-8-114); context bullet 2; executive order item 3
- **Problem:** Under § 20-8-101(3), a "health facility" subject to a Permit of Approval is only a long-term care facility or a home healthcare services agency. Hospitals, offices of private physicians, and outpatient surgery or imaging centers are expressly excluded, and the subchapter has no "major medical equipment", "new institutional health service", or capital-expenditure trigger for clinics. FQHCs, rural health clinics and county health units therefore need no POA to buy screening devices today, and the bill's "Notwithstanding § 20-8-104" language exempts them from a requirement that does not exist. Source: https://law.justia.com/codes/arkansas/title-20/subtitle-2/chapter-8/subchapter-1/section-20-8-101/
- **Suggested PR:** Delete Section 1 (and executive order item 3), or replace it with a provision aimed at a requirement that actually applies to these sites (for example a specific Department of Health facility-licensure rule under Title 20, Chapter 9, if one can be identified). Rewrite the context bullet, memo pillar 2, table row and strategy talking points so they no longer describe a POA exemption. Retitle the bill accordingly. Section 2 (Medicaid reimbursement) would then need its own definition of the covered screenings.

### 2. Arkansas already has automatic out-of-state licensure (A.C.A. § 17-7-101 et seq.)

- **Severity:** substantive
- **Where:** Bill I, Section 2 (new § 17-1-111); memo pillar 1; table
- **Problem:** The Automatic Occupational Licensure for Out-of-State Licensure Act (Acts 2023, No. 457) already requires licensing entities to grant licensure to a new Arkansas resident who has held a license in good standing for one year in another state with a similar scope of practice, or who worked three years in a state that does not license the occupation, subject to background checks. The draft duplicates it, applies a different ("substantially equivalent licensing standards") test, and overrides it with "Notwithstanding any other provision of law" without repealing or reconciling it. Chapter 4 (uniformed service members and spouses) and § 17-1-108 (expedited temporary licensure) also overlap. Sources: https://law.justia.com/codes/arkansas/title-17/subtitle-1/chapter-7/section-17-7-104/ and https://law.justia.com/codes/arkansas/title-17/subtitle-1/chapter-7/section-17-7-103/
- **Suggested PR:** Replace Section 2 with an amendment to § 17-7-105 (responsibilities of occupational licensing entities) adding a 30-day decision deadline, and describe the bill in the memo and table as adding a deadline to the existing automatic-licensure act.

### 3. Emergency clause on Bill III requires a two-thirds vote

- **Severity:** substantive
- **Where:** Bill III, Section 3; strategy section
- **Problem:** An emergency clause must be adopted by two-thirds of the members elected to each house on a separate roll call (Ark. Const. art. 5, § 1). The package presents itself as needing no supermajority, and the stated emergency (surplus hardware for classrooms) is thin. The clause was not checked against the constitutional text in this pass.
- **Suggested PR:** Drop the emergency clause and let the act take effect on the default date (the ninety-first day after sine die adjournment), or flag the two-thirds vote in the strategy section.

### 4. Bill III program duplicates rule-making authority already held by the State Procurement Director

- **Severity:** minor
- **Where:** Bill III, Section 1 (new § 19-61-604)
- **Problem:** § 19-61-602 already directs the State Procurement Director to make rules for the transfer of excess commodities within the state and for sale or disposal of surplus commodities, and § 19-61-603 governs proceeds. The draft assigns duties to the "Marketing and Redistribution Section", which the statute does not name, and gives priority to "Institutions within the Arkansas Community Colleges organization", a private membership association rather than a statutory class. Source: https://law.justia.com/codes/arkansas/title-19/subtitle-4/chapter-61/subchapter-6/section-19-61-602/
- **Suggested PR:** Assign the duty to the State Procurement Director, define recipients by statutory category (e.g. two-year institutions of higher education as defined in Title 6), and state how the priority interacts with § 19-61-603.

### 5. Facility retrofit exemption sits in the Office of State Technology chapter and has no defined object

- **Severity:** minor
- **Where:** Bill III, Section 2 (new § 25-4-133)
- **Problem:** Title 25, Chapter 4 governs state information technology planning and services, not building or environmental review, and the draft does not name the "supplementary state administrative and environmental reviews" being waived. Source: https://law.justia.com/codes/arkansas/title-25/chapter-4/
- **Suggested PR:** Identify the specific reviews (for example Division of Building Authority review or Fire Prevention Code plan review) and place the exemption with them, or delete the section.

### 6. ARHOME may not exist under that name when the bill would take effect

- **Severity:** minor
- **Where:** Bill II, Section 2; memo; table; fiscal note
- **Problem:** The ARHOME demonstration was approved through December 31, 2026. Press reports from mid-2026 say CMS declined the renewal as submitted and the state sought a temporary extension while designing a replacement; the outcome was not confirmed. Source: https://arkansasadvocate.com/2026/07/31/feds-reject-arkansas-request-to-renew-medicaid-expansion-program/
- **Suggested PR:** Replace "Arkansas Health and Opportunity for Me (ARHOME) program" with "the Arkansas Medicaid Program, including any Medicaid expansion demonstration", after confirming current status with DHS.

### 7. Executive order item 3 directs the wrong agency

- **Severity:** minor
- **Where:** Executive order item 3
- **Problem:** The item tells the Department of Human Services to issue guidance about Permit of Approval requirements, which are administered by the Health Services Permit Agency and Commission, not DHS (§§ 20-8-102 to 20-8-104), and guidance cannot create an exemption. See also issue 1.
- **Suggested PR:** Delete the item or redirect it to the Health Services Permit Agency as a request to confirm in writing that no POA is required.

## Verified

- A.C.A. Title 25, Chapter 15, Subchapter 2 is the Arkansas Administrative Procedure Act (§§ 25-15-201 to 25-15-221) - confirmed. Source: https://law.justia.com/codes/arkansas/title-25/chapter-15/subchapter-2/
- A.C.A. Title 20, Chapter 8, Subchapter 1: Health Services Permit Agency and Commission, permits of approval (§§ 20-8-101 to 20-8-113) - confirmed. Source: https://law.justia.com/codes/arkansas/title-20/subtitle-2/chapter-8/subchapter-1/
- A.C.A. Title 20, Chapter 77 is Medical Assistance; Subchapter 1 runs to § 20-77-159 - confirmed. Source: https://law.justia.com/codes/arkansas/title-20/subtitle-5/chapter-77/subchapter-1/
- A.C.A. Title 25, Chapter 4 governs the Office of State Technology (formerly Division of Information Systems) - confirmed. Source: https://law.justia.com/codes/arkansas/title-25/chapter-4/
- A.C.A. Title 20, Chapter 22 covers fire prevention and protection; Title 12, Chapter 8 covers the Division of Arkansas State Police - confirmed. Sources: https://law.justia.com/codes/arkansas/title-20/subtitle-2/chapter-22/ and https://law.justia.com/codes/arkansas/title-12/subtitle-2/chapter-8/
- Arkansas Community Colleges is an association of 22 public two-year colleges - confirmed. Source: https://arkansascc.org/about-us

## Not verified

- Ark. Const. amend. 20 (voter approval for state bonds) and art. 6, § 2 (executive power vested in the Governor) - believed correct; constitutional text not fetched.
- Session facts (60-day regular session in odd years, fiscal session in even years; default effective date; two-thirds vote for emergency clause) - believed correct; not checked against Ark. Const. art. 5 and amend. 86.
- Committee names (State Agencies and Governmental Affairs; Public Health, Welfare, and Labor; Joint Budget Committee) - not checked against the current committee lists.
- A.C.A. Title 17, Chapter 95 as the Arkansas Medical Practices Act; Title 8 (environmental law), Title 15 (Oil and Gas Commission), Title 2 (agriculture) - title-level references not individually fetched.
- That the Marketing and Redistribution Section sits organisationally inside the Office of State Procurement at SAS - inferred from § 19-61-602 and the 2025 renaming act; not confirmed on the agency's own page.
- That the "next free" numbers used above (§§ 25-15-222, 17-1-111, 20-8-114, 20-77-160, 25-4-133, 19-61-604) remain free after the 2026 fiscal session - checked against the 2025 code only.
- Whether either chamber has a consent or non-controversial calendar of the kind the strategy section assumes.
- Fire Marshal's office name ("State Fire Marshal Enforcement Section" of the Arkansas State Police, Department of Public Safety).
