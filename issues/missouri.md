# Missouri: validation notes

Checked: 2026-11-10 · File: [legislation/missouri.md](../legislation/missouri.md)

## Corrections applied

- **All three bill headings**: "SECOND REGULAR SESSION / [PERFECTED] / 103RD GENERAL ASSEMBLY" -> "FIRST REGULAR SESSION / 104TH GENERAL ASSEMBLY"; fiscal analysis "(103rd General Assembly)" -> "(104th General Assembly)". The 103rd General Assembly sat in 2025-2026; the next regular session is the first of the 104th. "[PERFECTED]" was removed because an unfiled draft has not been perfected. Source (2025 and 2026 sessions belong to the same General Assembly): https://ballotpedia.org/2026_Missouri_legislative_session
- **All three bills, Section B**: effective date "August 28, 2026" (past) -> "August 28, 2027", the standard effective date for laws passed in a 2027 regular session.
- **Executive order, item 3**: "exempt from Certificate of Need requirements under Section 197.312 RSMo" -> "under sections 197.300 to 197.366, RSMo". The order cited the section Bill II would create (and whose number is in fact occupied; see Open issue 1). Source: https://revisor.mo.gov/main/OneSection.aspx?section=197.312
- **Executive order**: number "26-XX" and date "1st day of November, 2026" replaced with blanks.
- **Section-by-section table, Bill I § 2**: "identical accreditation standards" -> "substantially equivalent licensing standards" (matches the bill text).
- **Strategy**: scope-of-practice talking point now points at section 197.312 of Bill II instead of "Section 1 of the Health Act"; committee list carries a caveat that names must be confirmed for the 104th General Assembly.
- **Editorial**: removed "engineered to clear ... without ... contested floor debate", "triggers immediate resistance", "align with the Missouri Hospital Association", "aligns with the Missouri State Medical Association", "the Governor's administration's prime governing priorities", "Governor's Floor Leaders", and the consent-calendar "without recorded division" claim; re-nested the strategy list.

## Open issues (suggested pull requests)

### 1. Two of the new section numbers are already in use

- **Severity:** blocking
- **Where:** Bill II (sections 197.312 and 208.150); Section 1; memo pillar 2; table; strategy
- **Problem:** Section 197.312 exists ("Certificate of need not required for St. Louis residential care facilities and assisted living facilities, and certain other facilities"). Section 208.150 exists ("Monthly benefits, how determined"), and every number from 208.140 to 208.160 is occupied. Sources: https://revisor.mo.gov/main/OneSection.aspx?section=197.312 , https://revisor.mo.gov/main/OneChapter.aspx?chapter=208
- **Suggested PR:** Choose unused numbers after checking the full chapter 197 and chapter 208 section lists on revisor.mo.gov (the Medicaid covered-services list is section 208.152, so a nearby unused decimal such as a new 208.15x-series number, or an amendment to 208.152 itself, is the natural home). Update every reference in the file.

### 2. Missouri already has a general licensure-reciprocity statute

- **Severity:** substantive
- **Where:** Bill I (new section 324.011); Section 1 "Reciprocity Modernization" bullet; memo pillar 1
- **Problem:** Section 324.009 ("Licensure reciprocity") already lets a person who has held a valid license in another state, territory, D.C. or the military for at least one year obtain a Missouri license in the same occupation at the same level. The oversight body must act within six months (30 days for military and law-enforcement spouses). It has been amended in 2020, 2021, 2025 and 2026; the current version took effect August 28, 2026. Sections 324.005-324.007 cover military applicants. The draft creates a parallel section with different criteria ("substantially equivalent licensing standards", which Missouri dropped in favor of the one-year rule) and does not mention 324.009. Section 324.009 also excludes electrical contractors and certain other occupations, which the draft would silently override. Source: https://revisor.mo.gov/main/OneSection.aspx?section=324.009
- **Suggested PR:** Replace new section 324.011 with an amendment to section 324.009 that changes "six months" to 30 days (reproducing the section as amended, in Missouri bracket-and-bold form), and rewrite the context and memo to describe 324.009 as the baseline.

### 3. The CON exemption is legally unnecessary

- **Severity:** substantive
- **Where:** Bill II (new CON section); Section 1 CON bullet; Executive Order item 3
- **Problem:** Under section 197.305, acquiring major medical equipment is a "new institutional health service" only when the cost exceeds the "expenditure minimum", which is \$1,000,000 for medical equipment outside long-term care (\$400,000 for chapter 198 facilities). Point-of-care screening devices are far below that, so no certificate is required today. Source: https://revisor.mo.gov/main/OneSection.aspx?section=197.305
- **Suggested PR:** Drop the CON section and present Bill II as a MO HealthNet coverage bill, or keep it expressly as declaratory and say so in the context section and memo.

### 4. Bill titles combine unrelated subjects

- **Severity:** substantive
- **Where:** Bill I (chapters 536 and 324); Bill III (chapters 34 and 37)
- **Problem:** Mo. Const. art. III, § 23 limits a bill to one subject clearly expressed in its title. Bill I's title names two subjects ("administrative permitting timeframes" and "professional licensing reciprocity"). Missouri titles also normally take the form "To amend chapters 324 and 536, RSMo, by adding thereto two new sections relating to [single subject]". The phrase "with an effective date" is not needed for the default August 28 date.
- **Suggested PR:** Split Bill I into two bills or find an honest single-subject title; restyle all three titles; delete Section B from each bill unless a non-default date is wanted.

### 5. Shot-clock placement and environmental carve-out

- **Severity:** substantive
- **Where:** Bill I (new section 536.045)
- **Problem:** The number 536.045 is free, but it sits among the rulemaking sections of chapter 536 (536.041 petitions, 536.046 rulemaking docket). The carve-out names only chapters 640 and 644; the context section says those chapters cover the Air Conservation Commission and hazardous waste, but air permitting is chapter 643 and hazardous waste is chapter 260, so air permits would not be excluded as drafted. Source: https://revisor.mo.gov/main/OneChapter.aspx?chapter=536
- **Suggested PR:** Move the section to the contested-case/licensing part of chapter 536 or to chapter 621, add chapters 260 and 643 to the exclusion (or exclude all department of natural resources permits), and correct the context bullet. Reconcile "60-day" in the prose with "sixty business days" in the bill.

### 6. Existing surplus-property provisions are not addressed

- **Severity:** substantive
- **Where:** Bill III (new sections 34.145 and 37.035)
- **Problem:** Chapter 34 already has section 34.140 (transfer of supplies between departments and disposal of surplus) and chapter 37 has sections 37.075-37.090 on the surplus property agency, fees and sale proceeds. The draft adds a zero-cost priority program without amending or cross-referencing them, and imposes duties on "public institution[s] of higher education", which chapter 536 does not even treat as state agencies (section 536.018). Sources: https://revisor.mo.gov/main/OneChapter.aspx?chapter=34 , https://revisor.mo.gov/main/OneChapter.aspx?chapter=37
- **Suggested PR:** Read sections 34.140 and 37.075-37.090 in full and draft Bill III as amendments to them; limit the duty to state departments.

### 7. Committee and division names need updating

- **Severity:** minor
- **Where:** Section 7; Section 1; Bill III; Executive Order
- **Problem:** "Senate Health and Pensions Committee" and "House Healthcare Policy Committee" appear to be names from earlier General Assemblies (2025-2026 sources show Senate "Families, Seniors and Health" and House "Health and Mental Health" committees), and licensing bills have their own committees ("Emerging Issues and Professional Registration" in the Senate; "Professional Registration and Licensing" in the House). The Office of Administration's "Division of Purchasing and Materials Management" is believed to have been renamed the Division of Purchasing; chapter 34 itself refers only to the commissioner of administration. None of this could be confirmed from an official page in this pass.
- **Suggested PR:** Confirm against senate.mo.gov, house.mo.gov and oa.mo.gov after the 104th General Assembly organizes, and update the names (including in the text of new section 34.145).

## Verified

- Sections 197.300 to 197.366 are the certificate of need law; definitions and expenditure minimums are in section 197.305 - confirmed. Source: https://revisor.mo.gov/main/OneSection.aspx?section=197.305
- Section 324.011 is not in use (324.010 is followed by 324.012) - confirmed. Source: https://revisor.mo.gov/main/OneChapter.aspx?chapter=324
- Section 536.045 is not in use - confirmed. Source: https://revisor.mo.gov/main/OneChapter.aspx?chapter=536
- Sections 34.145 and 37.035 are not in use; chapter 34 is "State Purchasing and Printing"; section 37.110 establishes the information technology services division - confirmed. Sources: https://revisor.mo.gov/main/OneChapter.aspx?chapter=34 , https://revisor.mo.gov/main/OneChapter.aspx?chapter=37
- Senate Commerce, Consumer Protection, Energy and the Environment Committee exists - confirmed (secondary). Source: https://ballotpedia.org/Commerce,_Consumer_Protection,_Energy_and_the_Environment_Committee,_Missouri_Senate

## Not verified

- Mo. Const. art. X, §§ 16-24 (Hancock Amendment) and § 21; art. IV, § 27 (Governor's control of expenditure rate); art. III, § 37 (state debt); art. IV, § 2 - consistent with general knowledge; constitutional text not fetched.
- Chapter assignments: 640/644 (DNR, clean water), 444 (mining), 320 (fire protection), 334 (physicians), Title XVII (agriculture), Title XXII (occupations) - believed correct, not individually fetched.
- That the Division of Professional Registration sits in the Department of Commerce and Insurance and that MO HealthNet Division sits in the Department of Social Services.
- State Technical College of Missouri, community college names, Lincoln University's 1890 status, Missouri Community College Association, County Commissioners Association of Missouri.
- The consent-calendar procedures of each chamber (the strategy text now refers to them only generally).
- Executive order numbering and attestation format.
