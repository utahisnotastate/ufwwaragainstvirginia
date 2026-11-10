# Ohio: validation notes

Checked: 2026-11-10 · File: [legislation/ohio.md](../legislation/ohio.md)

## Corrections applied

- **Bill II, context, memo, section table (new section number)**: "R.C. 3702.306" -> "R.C. 3702.3013". Section 3702.306 already exists ("Effective period for variances"); 3702.301 through 3702.3012 are occupied and 3702.3013 is unassigned. Source: https://codes.ohio.gov/ohio-revised-code/chapter-3702
- **Bill I, section table (new section number)**: "R.C. 4743.06" -> "R.C. 4743.12". Section 4743.06 already exists ("Electronic license applications"); the chapter currently ends at 4743.11. Source: https://codes.ohio.gov/ohio-revised-code/chapter-4743
- **Bill II, section table (new section number)**: "R.C. 5164.072" -> "R.C. 5164.073". Section 5164.072 already exists ("Coverage of donor breast milk and fortifiers"); 5164.073 is unassigned. Source: https://codes.ohio.gov/ohio-revised-code/chapter-5164
- **Bill III, section table (new section number)**: "R.C. 125.183" -> "R.C. 125.184". Section 125.183 already exists ("Applications prohibited on state networks and devices"); 125.184 is unassigned. Source: https://codes.ohio.gov/ohio-revised-code/section-125.183
- **All three bill headings and the fiscal analysis**: "136th General Assembly / 2025-2026" -> "137th General Assembly / 2027-2028" (the 136th General Assembly ends in December 2026).
- **Memo salutation and body**: "Dear Governor DeWine" and "the DeWine-Husted Administration's prime governing priorities" -> no officeholder named.
- **Executive order**: "EXECUTIVE ORDER 2026-XXD" (the suffix is the sitting Governor's initial) and "this 1st day of November, 2026" -> blanks.
- **Strategy (House routing)**: "House State and Local Government Committee" and "House Health Provider Services Committee" -> "House General Government Committee" and "House Health Committee" (neither former name is a 136th General Assembly standing committee). Source: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/committee_list/house
- **Context and fiscal analysis (R.C. 103.143)**: "any bill that mandates local ... expenditures on counties, townships, or municipal corporations" -> "could impose a net additional cost on school districts, counties, townships, or municipal corporations" (statutory wording; school districts were omitted). Source: https://codes.ohio.gov/ohio-revised-code/section-103.143
- **Context (R.C. 3702.30)**: "Ambulatory Care Facility (ACF) licensing" -> the list of "health care facility" types actually licensed under R.C. 3702.30. Source: https://codes.ohio.gov/ohio-revised-code/section-3702.30
- **Memo (chapter names)**: "Hospital and Health Care Facility Quality" -> "Health Care Facilities and Services"; "Medicaid" -> "Medicaid State Plan Services". Sources: https://codes.ohio.gov/ohio-revised-code/chapter-3702 and https://codes.ohio.gov/ohio-revised-code/chapter-5164
- **Section table**: "identical accreditation standards" -> "substantially equivalent licensing standards" to match the bill text.
- **Tone / strategy**: "align with the Ohio Hospital Association", "aligns with the Ohio State Medical Association", "Secure early endorsements", "Mobilize", "Administration Bill sponsored by the Governor's Floor Leaders", and placement on "Informal Consent Calendars ... without recorded division or contested debate" replaced with measured wording (no calendar of that name was found).

## Open issues (suggested pull requests)

### 1. Ohio already has universal occupational license recognition (R.C. Chapter 4796)

- **Severity:** substantive
- **Where:** Bill I, new section 4743.12; memo pillar 1; context; section table row 2
- **Problem:** R.C. Chapter 4796 ("Occupational Licenses for Out-of-State Applicants", core sections effective December 29, 2023) already requires licensing authorities to issue a license to an applicant holding a substantially similar out-of-state license in good standing (R.C. 4796.03), and requires a written decision within 60 days after a complete application (R.C. 4796.20). It has its own exemptions (R.C. 4796.25) and criminal-record and discipline rules. The draft does not mention it and would create a second, inconsistent pathway "notwithstanding any other provision of the Revised Code". Source: https://codes.ohio.gov/ohio-revised-code/chapter-4796
- **Suggested PR:** Replace new section 4743.12 with an amendment to R.C. 4796.20 shortening the decision period from 60 to 30 days (if that is the intended change), and rewrite the memo, context and table to describe the bill as a tightening of existing Chapter 4796 rather than new reciprocity.

### 2. The facility-licensing exemption addresses a requirement that does not apply

- **Severity:** substantive
- **Where:** Bill II, new section 3702.3013; context bullet 2; executive order paragraph 3
- **Problem:** R.C. 3702.30 licenses only six facility types: ambulatory surgical facilities, freestanding dialysis centers, freestanding inpatient rehabilitation facilities, freestanding birthing centers, freestanding radiation therapy centers, and freestanding or mobile diagnostic imaging centers. FQHCs, rural health clinics and health district clinics are not among them, and the section does not regulate clinical laboratories. Ohio's certificate of need law (R.C. 3702.51 et seq.) is limited to long-term care. Using a non-ionizing screening device in a clinic does not trigger any of these, so the exemption is likely unnecessary, and "specialized clinical laboratory certification" refers to nothing in Chapter 3702. Source: https://codes.ohio.gov/ohio-revised-code/section-3702.30
- **Suggested PR:** Either drop the section and keep only the Medicaid coverage section, or narrow it to a single clarifying sentence that such equipment does not make a clinic a "freestanding or mobile diagnostic imaging center", and place it next to that definition rather than among the ambulatory-surgical variance sections. Adjust executive order paragraph 3 to match.

### 3. Existing surplus law already reaches colleges and public schools

- **Severity:** substantive
- **Where:** Bill III, new section 125.131; executive order paragraph 2
- **Problem:** R.C. 125.13 (as amended effective September 30, 2025) already lets the director of administrative services dispose of surplus supplies to state agencies, state-supported colleges and universities, political subdivisions, chartered nonpublic schools and nonprofits before public sale, and separately allows surplus computers to go directly to accredited public schools for no more than a refurbishing service fee. The draft creates a different priority order in a separate section without amending 125.13. Source: https://codes.ohio.gov/ohio-revised-code/section-125.13
- **Suggested PR:** Redraft as an amendment to R.C. 125.13 that adds the enterprise-hardware priority and sanitization requirement to the existing disposal methods, and state how it interacts with the existing public-school computer provision.

### 4. Effective-date section is not Ohio drafting practice

- **Severity:** minor
- **Where:** Section 2 of each bill
- **Problem:** Ohio acts take effect on the ninety-first day after filing with the Secretary of State by operation of the constitution's referendum provision unless an emergency clause or a specific later date is used; bills normally do not recite this. The clause was left as drafted.
- **Suggested PR:** Delete Section 2 of each bill, or replace it with a specific delayed effective date if one is wanted.

### 5. Building plan review is not a State Fire Marshal function

- **Severity:** minor
- **Where:** Context bullet 3; memo "Statutory Safeguards"; Bill I 119.063(C)(4)
- **Problem:** The context and memo attribute building plan review to the Division of State Fire Marshal under R.C. Chapter 3737. The bill text also names the board of building standards, but cites no chapter for it. The building-code chapters were not checked in this pass.
- **Suggested PR:** Cite the building standards chapters of the Revised Code for plan examination and keep Chapter 3737 for fire code inspections.

## Verified

- R.C. 125.13 governs disposal of excess and surplus supplies by the director of administrative services; R.C. 125.18 is the office of information technology - confirmed. Source: https://codes.ohio.gov/ohio-revised-code/chapter-125
- R.C. 3702.51 is the certificate of need definitions section - confirmed. Source: https://codes.ohio.gov/ohio-revised-code/chapter-3702
- R.C. Chapter 119 is "Administrative Procedure"; 119.063 is unassigned - confirmed. Source: https://codes.ohio.gov/ohio-revised-code/chapter-119
- R.C. 125.131 is unassigned - confirmed. Source: https://codes.ohio.gov/ohio-revised-code/section-125.131
- R.C. 103.143 requires LSC local impact statements - confirmed. Source: https://codes.ohio.gov/ohio-revised-code/section-103.143
- Senate standing committees include General Government, Health, and Finance (136th General Assembly) - confirmed. Source: https://www.ohiosenate.gov/assets/organizations/senate/files/committee-membership-directory.pdf
- House standing committees include General Government, Health, and Local Government; a House Finance committee was confirmed from the House site listing reported in search results. Source: https://search-prod.lis.state.oh.us/api/v2/general_assembly_136/committee_list/house

## Not verified

- Ohio Const. art. II, § 22; art. VIII, §§ 1-3; art. III, § 5 - believed correct; constitutional text not fetched.
- "Ohio deregulated general hospital Certificate of Need in the 1990s" - not checked against a primary source.
- University System of Ohio counts (14 universities, 24 regional campuses, 23 community colleges) - not checked.
- R.C. Chapters 3704, 3734, 6111, 1509, 3737 subject matter and "R.C. Title 9" for the Department of Agriculture - not fetched.
- "Next Generation Medicaid" and "InnovateOhio Platform" as current program names - not checked.
- Whether Ohio executive orders are attested by the Secretary of State, and committee names for the 137th General Assembly (not yet organized).
- Whether any existing Ohio statute sets a general permit-decision deadline or deemed approval for state agencies.
