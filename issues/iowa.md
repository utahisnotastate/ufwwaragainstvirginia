# Iowa: validation notes

Checked: 2026-11-10 · File: [legislation/iowa.md](../legislation/iowa.md)

Statute checks used the Iowa Legislature's own Code 2026 section PDFs (legis.iowa.gov/docs/code/), plus a Justia mirror of Code 2025 for chapter listings.

## Corrections applied

- **Bill II Section 1, Sec. 2 cross-reference, context bullet 2, memo pillar 2, table**: certificate-of-need exclusions cited as "section 135.63" -> "section 135.62". In Code 2026, § 135.62 is "Certificate of need required - exclusions" and § 135.63 is "Criteria for evaluation of applications" (the subchapter was transferred back from chapter 10A and renumbered by 2025 Acts, ch 120). "Code 2026" -> "Code 2027" for a 2027 bill. Sources: https://www.legis.iowa.gov/docs/code/135.62.pdf ; https://www.legis.iowa.gov/docs/code/135.63.pdf ; https://www.legis.iowa.gov/docs/code/10A.713.pdf
- **Context bullet 2 heading**: "Iowa Code §§ 135.61-135.83" -> "§§ 135.61-135.78" (§ 135.78 is now the last section of the subchapter; § 135.83 was transferred in 2023). Sources: https://www.legis.iowa.gov/docs/code/135.78.pdf ; https://www.legis.iowa.gov/docs/code/135.83.pdf
- **Context bullet 2, memo pillar 2, table**: "State Health Facilities Council" -> the Department of Health and Human Services. The council's establishing section was repealed by 2025 Acts, ch 120, § 41, and § 135.62 now requires application "to the department". Sources: https://www.legis.iowa.gov/docs/code/10A.712.pdf ; https://www.legis.iowa.gov/docs/code/135.62.pdf
- **Bill I Sec. 2 (text, table)**: new "272C.16" -> "272C.17". § 272C.16 already exists ("Apprenticeships - licensure"); 272C.17 does not. Source: https://www.legis.iowa.gov/docs/code/272C.16.pdf
- **Bill II Sec. 2 (text, table)**: new "249A.58" -> "249A.59". § 249A.58 already exists ("Cooperation with child support services") and is the last section of the chapter. Source: https://law.justia.com/codes/iowa/title-vi/chapter-249a/
- **Bill III (text, cross-references, table)**: new "8A.329" and "8A.330" -> "8A.331" and "8A.332". § 8A.329 is "Wastepaper recycling program" and § 8A.330 is "Routine maintenance fund"; §§ 8A.331 and 8A.332 are shown as "Reserved". Sources: https://www.legis.iowa.gov/docs/code/8A.329.pdf ; https://www.legis.iowa.gov/docs/code/8A.331.pdf ; https://www.legis.iowa.gov/docs/code/8A.332.pdf
- **Bill III title and Section 1, context bullet 5, memo pillar 3, table, fiscal note, executive order paragraph 2**: surplus property and chapter 8A attributed to the "Department of Management, General Services Enterprise" -> Department of Administrative Services (chapter 8A is the DAS chapter and § 8A.324 gives its director the power to dispose of state personal property). Information technology is now in the Department of Management under chapter 8 (§ 8.76 et seq.), not "Chapter 8A, Subchapter II"; the context bullet now says so. Sources: https://www.legis.iowa.gov/docs/code/8A.324.pdf ; https://www.legis.iowa.gov/docs/code/8.77.pdf
- **Bill I Section 1(3)(d), context bullet 3, memo, table, executive order paragraph 4**: fire and life-safety plan review attributed solely to the "state fire marshal division of the department of public safety pursuant to chapter 100" -> the Department of Inspections, Appeals, and Licensing under chapter 10A (fire control duties, § 10A.511 et seq.), together with the State Fire Marshal under chapter 100. After the 2023 reorganization, chapter 100 leaves the fire marshal with arson and fire-investigation duties. Sources: https://www.legis.iowa.gov/docs/code/100.1.pdf ; https://www.legis.iowa.gov/docs/code/10A.511.pdf
- **Bill II heading**: "PROPOSED COMMITTEE ON HUMAN RESOURCES BILL" -> "HEALTH AND HUMAN SERVICES" (current committee name in both chambers). Source: https://www.legis.iowa.gov/committees
- **All bills**: effective date "July 1, 2026" (past) -> "July 1, 2027". **Fiscal note**: "91st General Assembly" -> "92nd General Assembly"; memo now names the 2027 session of the Ninety-second General Assembly.
- **Executive order preface**: "100-calendar-day regular session" -> about 110 days in odd-numbered years and 100 in even-numbered years.
- **Section-by-section table**: "identical accreditation standards" -> "substantially equivalent licensing standards" (what the bill says).
- **Editorial**: executive order date "1st day of November, 2026" replaced with blanks; overclaims toned down ("engineered to clear ... without procedural resistance", "triggers immediate unfavorable fiscal scoring", "eliminates", "aligns with the Iowa Medical Society" as an implied endorsement, "Governor's Floor Leaders", "Uncontested Noncontroversial Calendars ... without recorded division"); strategy list nesting repaired.

## Open issues (suggested pull requests)

### 1. Iowa already has universal license recognition; Bill I Sec. 2 would narrow or conflict with it

- **Severity:** substantive
- **Where:** Bill I, Sec. 2 (new § 272C.17); context; memo pillar 1
- **Problem:** Iowa Code § 272C.12 ("Licensure of persons licensed in other jurisdictions") already provides that, "notwithstanding any other provision of law", a license "shall be issued without an examination" to a person currently licensed in another jurisdiction "with a substantially similar scope of practice" and in good standing, subject to listed conditions. The draft does not mention it. The draft's test ("substantially equivalent licensing standards") is a different and arguably stricter test than existing law, and it adds a fingerprint check for every profession. The only clearly new element is the 30-day deadline. Source: https://law.justia.com/codes/iowa/title-vii/chapter-272c/section-272c-12/
- **Suggested PR:** Replace Sec. 2 with an amendment to § 272C.12 adding a 30-day issuance deadline after a complete application, and delete the duplicate eligibility criteria. Rewrite the context section and memo to describe the bill as adding a deadline to existing recognition law.

### 2. The CON exemption is unnecessary for low-cost equipment and is drafted as the wrong kind of amendment

- **Severity:** substantive
- **Where:** Bill II, Section 1; context bullet 2; memo pillar 2; executive order paragraph 3
- **Problem:** Under § 135.61 the equipment triggers for a "new institutional health service" are acquisitions of equipment "with a value in excess of one million five hundred thousand dollars", and § 135.62(2)(a) already excludes "private offices and private clinics" of practitioners or groups of providers except for those high-value acquisitions and listed services. Point-of-care screening devices do not reach the threshold, so no certificate of need is required today. In addition, § 135.62's exclusions are lettered paragraphs of subsection 2; adding a free-standing "subsection 5" with its own licensing carve-out for chapter 135B (hospital licensure) mixes two subjects in the CON section. Sources: https://www.legis.iowa.gov/docs/code/135.61.pdf ; https://www.legis.iowa.gov/docs/code/135.62.pdf
- **Suggested PR:** Either drop Section 1 and keep the Medicaid section (removing its cross-reference to § 135.62), or redraft the exemption as a new lettered paragraph in § 135.62(2), described in the context section as a clarification. Move the chapter 135B sentence to chapter 135B or delete it.

### 3. Executive order paragraph 3 asks HHS to declare an exemption by guidance

- **Severity:** minor
- **Where:** Companion Executive Order, paragraph 3
- **Problem:** CON coverage is fixed by §§ 135.61 and 135.62. HHS can explain that the equipment falls below the statutory thresholds (issue 2) but cannot create an exemption by guidance. Source: https://www.legis.iowa.gov/docs/code/135.62.pdf
- **Suggested PR:** Reword to request guidance on how the existing thresholds and exclusions apply.

### 4. Bill III overlaps the existing disposal power in § 8A.324

- **Severity:** minor
- **Where:** Bill III, Section 1 (new § 8A.331)
- **Problem:** § 8A.324 already authorizes the DAS director to dispose of personal property by sale or, where it has "little or no value", by agreement with "a not-for-profit organization or governmental agency". The new section creates a mandatory priority-transfer step but does not amend § 8A.324 or say how the two fit together (for example, sale proceeds currently go to the general fund). Regents institutions also manage their own property. Source: https://www.legis.iowa.gov/docs/code/8A.324.pdf
- **Suggested PR:** Add a conforming amendment to § 8A.324 ("subject to section 8A.331") and state whether the program binds Regents institutions or only invites them.

### 5. Bill III, Sec. 2 waives unspecified reviews

- **Severity:** minor
- **Where:** Bill III, Sec. 2 (new § 8A.332)
- **Problem:** "Supplementary state administrative and environmental reviews" names no statute and could be read to waive building, electrical, or fire-code review that Bill I preserves. The bill title calls it an "environmental review exemption", but Iowa has no general state environmental-review statute.
- **Suggested PR:** Name the reviews or delete the section; add a saving clause for building and fire codes.

### 6. Bill I, Section 1 numbering and placement

- **Severity:** minor
- **Where:** Bill I, Section 1 (new § 17A.10C)
- **Problem:** Chapter 17A has § 17A.10A but no § 17A.10B, so "17A.10C" skips a number; it also sits between informal-settlement and contested-case sections, while licensing is addressed in § 17A.18. Source: https://law.justia.com/codes/iowa/title-i/chapter-17a/
- **Suggested PR:** Leave numbering to the Code editor or use the next free number near § 17A.18; replace "revocation proceedings under this chapter" with a reference to § 17A.18 and the law governing the permit.

### 7. Explicit July 1 effective-date sections

- **Severity:** minor
- **Where:** All three bills, Sec. 3
- **Problem:** Iowa Acts passed at a regular session take effect July 1 by default, so the explicit effective-date sections add nothing; they matter only if a different date is intended. Not checked against the bill drafting guide (see Not verified).
- **Suggested PR:** Delete the sections or confirm the convention with the Legislative Services Agency drafting guide.

## Verified

- Iowa Code § 135.61 defines "department" as the department of health and human services and lists institutional health facility types - confirmed. Source: https://www.legis.iowa.gov/docs/code/135.61.pdf
- § 135.62 has subsections 1 to 4, so a new "subsection 5" does not collide - confirmed. Source: https://www.legis.iowa.gov/docs/code/135.62.pdf
- Chapter 272C is "Regulation of Licensed Professions and Occupations" - confirmed. Source: https://www.legis.iowa.gov/docs/code/272C.16.pdf
- Chapter 8A is "Department of Administrative Services"; § 8A.324 is "Disposal of personal property" - confirmed. Source: https://www.legis.iowa.gov/docs/code/8A.324.pdf
- The Department of Management's chief information officer and information technology services are in § 8.77 - confirmed. Source: https://www.legis.iowa.gov/docs/code/8.77.pdf
- Standing committees named "State Government" and "Health and Human Services" exist - confirmed. Source: https://www.legis.iowa.gov/committees
- § 17A.10C is unoccupied (only § 17A.10A exists between §§ 17A.10 and 17A.11) - confirmed against Code 2025. Source: https://law.justia.com/codes/iowa/title-i/chapter-17a/

## Not verified

- Iowa Code §§ 8.54 (99% expenditure limitation), 8.55, and 8.56 and their description - not opened; consistent with general knowledge.
- Chapter 25B (state mandates) and the draft's summary of it - not opened.
- Iowa Const. art. VII (debt) and art. IV, § 1 (executive power) - not opened.
- Chapters 455B, 459, 148, 260C, 262 and "Title V" as the agriculture title - not opened.
- That the 2027 session is the first session of the Ninety-second General Assembly, and the 110/100-day session lengths (which are per-diem limits rather than hard constitutional limits) - from general knowledge, not confirmed on legis.iowa.gov.
- Whether "Iowa Association of Community College Trustees (IACCT)" is still that organization's operating name - not checked; it is understood to use the name "Community Colleges for Iowa".
- "15 community college districts" and the association names (ABI, ISAC, Iowa League of Cities, Iowa Medical Society, Iowa Hospital Association) - not checked.
- Whether fire and building plan review is located entirely in chapter 10A after the 2023 reorganization, and the exact subchapter name - only §§ 10A.511 and 100.1 were opened; the bill text now cites both chapters.
- Whether the 2026 session enacted sections numbered 272C.17, 249A.59, or 17A.10B/10C (the official site returned "not found" for 272C.17, 249A.59, and 17A.10B on 2026-11-10, which reflects Code 2026).
- Senate and House Appropriations committee referral practice for bills with no appropriation; default effective-date rule; executive order numbering.
