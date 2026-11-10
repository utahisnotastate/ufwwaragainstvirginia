# Kentucky: validation notes

Checked: 2026-11-10 · File: [legislation/kentucky.md](../legislation/kentucky.md)

Statute checks used the Legislative Research Commission's statute PDFs for KRS 216B.015 and 216B.020 and a Justia mirror of the 2025 KRS for chapter listings.

## Corrections applied

- **Context bullet 4, memo, fiscal note part II, strategy**: "KRS 6.350" cited as the local-mandate fiscal note requirement -> "KRS 6.955 to 6.975". KRS 6.350 is "Actuarial analysis required for bill ... to increase benefits or participation" in a public retirement system; the local government fiscal note statutes are KRS 6.950 to 6.975 ("Fiscal note required for bill or resolution ..."). Source: https://law.justia.com/codes/kentucky/chapter-6/
- **All bills, new sections**: invented section numbers removed from the bill text ("13A.340", "311.835", "205.5605", "42.745") and from the table, which now says "KRS Chapter __ (new section)". Kentucky bills create "A NEW SECTION OF KRS CHAPTER __" without a number; the reviser assigns it. Two of the numbers were unusable in any case: KRS 205.5605 exists ("Definitions for KRS 205.5605 to 205.5607") and KRS 13A.340 is a repealed number ("Repealed, 1990"). Sources: https://law.justia.com/codes/kentucky/chapter-205/ ; https://law.justia.com/codes/kentucky/chapter-13a/
- **All bills, effective date**: "August 1, 2026" (past) -> "July 1, 2027" (after the default effective date for a 30-day session that must end by March 30, 2027).
- **Context bullet 1**: reworded so that Sections 176 and 177 are described as what they are (no assumption of local or corporate debt; no lending of the Commonwealth's credit) and the debt limits are attributed to Sections 49 and 50.
- **Executive order preface**: "60-day ... and 30-day" -> "60 legislative days ... 30 legislative days".
- **Section 3 heading**: "KENTUCKY Revised Statutes Format" -> "Kentucky Revised Statutes Format".
- **Section-by-section table**: "identical accreditation standards" -> "substantially equivalent licensing standards" (what the bill says).
- **Editorial**: executive order number "2026-XXX" and date "31st day of October, 2026" replaced with blanks; overclaims and covert-playbook wording toned down ("engineered to clear ... without ... contested floor debate", "To neutralize resistance from regional hospital systems", "triggers immediate negative fiscal evaluation", "eliminates", "aligns with the Kentucky Medical Association" as an implied endorsement, "Governor's Floor Leaders", "without recorded division"); strategy list nesting repaired.

## Open issues (suggested pull requests)

### 1. Bill II Section 1 would replace all of KRS 216B.020 and repeal the existing exemptions

- **Severity:** blocking
- **Where:** Bill II, SECTION 1; Bill II SECTION 2 cross-reference; table row 3; executive order paragraph 3
- **Problem:** The bill says "KRS 216B.020 IS AMENDED TO READ AS FOLLOWS" and then sets out a subsection (1) containing only the new paragraph (a). Read literally, that deletes the whole existing section: the long list of CON-exempt entities in subsection (1), the private-office exclusion in subsection (2), the ambulance provisions in later subsections, and the requirement to obtain a certificate of need itself. The existing subsection (1) is also a single run-on list with no lettered paragraphs, so "paragraph (a) of subsection (1) of KRS 216B.020" (used in Bill II SECTION 2 and the table) does not fit the section's structure. The section heading in the draft is also not the current one ("Certificate of need -- Exemptions -- Categories of care not exempted -- Requirements for issuance of certificate of need"). Source: https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=56420
- **Suggested PR:** Redraft against the current text (last amended by 2025 Ky. Acts ch. 121 and ch. 150): reproduce the full section in Kentucky amendment form with the new language underlined, inserting the screening-equipment clause into the subsection (1) list, and put the definition in KRS 216B.015 or a new section of KRS Chapter 216B. Fix the cross-reference in SECTION 2 and the table.

### 2. The CON exemption largely duplicates existing exemptions

- **Severity:** substantive
- **Where:** Bill II, SECTION 1; context bullet 2; memo pillar 2
- **Problem:** KRS 216B.020(1) already exempts from certificate of need "primary care centers; rural health clinics; ... special clinics, including but not limited to wellness, ... and other clinics which only provide diagnostic services with equipment not exceeding the major medical equipment cost threshold", and subsection (2)(a) excludes private offices and clinics of physicians and other practitioners. "Major medical equipment" is equipment costing more than the medical equipment expenditure minimum (KRS 216B.015). Rural health clinics and primary care centers (the licensure category that covers community health centers) are therefore already outside CON for this kind of low-cost device. The context section's claim that the equipment currently risks being treated as an "acquisition of major medical equipment" is not supported. The context bullet also cites KRS 216B.040 as a place the safe harbor is created, but the bill does not amend that section (it is the cabinet's general functions section). Sources: https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=56420 ; https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=56419 ; https://apps.legislature.ky.gov/law/statutes/chapter.aspx?id=38238
- **Suggested PR:** Reframe SECTION 1 as a narrow clarification covering only what is not already exempt (local health departments, if they are not), or drop it and keep the Medicaid section. Remove the KRS 216B.040 reference from the context bullet and correct the "barrier" narrative.

### 3. Bill I Section 2 puts a rule for all occupations in the medical practice chapter

- **Severity:** blocking
- **Where:** Bill I, SECTION 2; table row 2
- **Problem:** KRS Chapter 311 governs physicians and related professions; the draft's number fell between the abortion provisions (311.800 to 311.830) and the physician assistant sections (311.840 on). A new section there that binds every "occupational, trade, or professional licensing board governed under this chapter or Title XXVI" would not be read as applying outside the chapter, and its own saving clause refers only to "this chapter". Kentucky's existing cross-board recognition provisions are in KRS Chapter 12 (KRS 12.245, 12.354, 12.357), which cover military members, veterans, and spouses. Sources: https://law.justia.com/codes/kentucky/chapter-311/ ; https://law.justia.com/codes/kentucky/chapter-12/
- **Suggested PR:** Create the section in KRS Chapter 12 (or as a new chapter-neutral section chosen by counsel), define "licensing board", and state how it relates to KRS 12.245, 12.354, and 12.357 and to the interstate compacts Kentucky has joined.

### 4. Bill I Section 1 is placed in the rulemaking chapter

- **Severity:** substantive
- **Where:** Bill I, SECTION 1
- **Problem:** KRS Chapter 13A governs the promulgation of administrative regulations; the section numbers around the draft's choice are legislative findings voiding particular regulations. A permit-application deadline is not rulemaking, and "standard revocation proceedings under this chapter" has no referent in Chapter 13A (hearings are KRS Chapter 13B). Source: https://law.justia.com/codes/kentucky/chapter-13a/
- **Suggested PR:** Move the section to KRS Chapter 13B or KRS Chapter 12, and replace "under this chapter" with "under KRS Chapter 13B and the statutes governing the permit". Define "completed application".

### 5. Bill III does not engage the existing surplus property statute

- **Severity:** minor
- **Where:** Bill III, SECTION 1; context bullet 5
- **Problem:** Surplus property is handled under KRS 45A.045 (Finance and Administration Cabinet authority, with the Division of Surplus Properties named in the text), while Commonwealth Office of Technology provisions are KRS 42.720 to 42.742, with definitions limited to that range. A new section elsewhere in Chapter 42 that puts COT in charge of a surplus program, without amending KRS 45A.045, leaves two authorities over the same property. The draft also uses both "Division of Surplus Property" and "Division of Surplus Properties". Sources: https://law.justia.com/codes/kentucky/chapter-45a/section-45a-045/ ; https://law.justia.com/codes/kentucky/chapter-42/
- **Suggested PR:** Add a conforming amendment to KRS 45A.045, use "Division of Surplus Properties" throughout, and bring the new section within the KRS 42.720 to 42.742 range or give it its own definitions.

### 6. Executive order paragraph 3 and subsection (4) of Bill III

- **Severity:** minor
- **Where:** Companion Executive Order, paragraph 3; Bill III, SECTION 1(4)
- **Problem:** The cabinet can explain that the equipment falls under existing KRS 216B.020 exemptions (issue 2) but cannot create an exemption by guidance. Separately, Bill III's exemption from "supplementary state administrative and environmental reviews" names no statute and could be read to waive building-code or fire-marshal review that Bill I preserves.
- **Suggested PR:** Reword paragraph 3 as a request for guidance on existing exemptions; in Bill III, name the reviews or delete subsection (4) and add a saving clause for KRS Chapters 198B and 227.

### 7. 2027 is a 30-day session

- **Severity:** minor
- **Where:** Strategy; Bill II
- **Problem:** Odd-year sessions are limited to 30 legislative days and, as generally understood, bills that appropriate funds or raise revenue need a three-fifths vote in such sessions. The strategy section does not mention either constraint. Bill II is drafted as budget-neutral, but any amendment adding an appropriation would trigger the higher threshold (not verified in this pass; see below).
- **Suggested PR:** Add a sentence on the 30-day calendar and the odd-year supermajority rule after confirming it against Ky. Const. § 36.

## Verified

- KRS Chapter 216B is "Licensure and Regulation of Health Facilities and Services"; KRS 216B.040 is "Functions of cabinet in administering chapter" - confirmed. Source: https://apps.legislature.ky.gov/law/statutes/chapter.aspx?id=38238
- KRS 216B.020 current text and effective date (June 27, 2025) - confirmed. Source: https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=56420
- KRS 216B.015 definitions of "major medical equipment" and "capital expenditure minimum" - confirmed. Source: https://apps.legislature.ky.gov/law/statutes/statute.aspx?id=56419
- Commonwealth Office of Technology provisions at KRS 42.720 to 42.742 - confirmed. Source: https://law.justia.com/codes/kentucky/chapter-42/
- KRS 12.245, 12.354, 12.357 (license recognition for military members, veterans, spouses) exist - confirmed. Source: https://law.justia.com/codes/kentucky/chapter-12/
- KRS 45A.045 refers to the "Division of Surplus Properties" within the Finance and Administration Cabinet - confirmed. Source: https://law.justia.com/codes/kentucky/chapter-45a/section-45a-045/

## Not verified

- Ky. Const. §§ 49, 50, 157, 158, 171, 176, 177 (finance and debt) and §§ 69, 81 (executive power) - not opened; descriptions follow general knowledge.
- Default effective date (90 days after adjournment) and the March 30 end date for odd-year sessions, on which the "July 1, 2027" date relies; the odd-year three-fifths rule for appropriation and revenue bills - not opened.
- That Kentucky has no general (non-military) universal license recognition statute - only KRS Chapter 12 headings were reviewed.
- Whether federally qualified health centers are in every case licensed as "primary care centers", and whether local health departments are already outside CON - not checked against 902 KAR.
- KRS Chapters 224, 227, 350 and Titles XXI and XXVI subject matter; Department of Housing, Buildings and Construction and State Fire Marshal placement - not opened.
- Committee names (Senate Licensing and Occupations, Senate Health Services, House Licensing, Occupations, and Administrative Regulations, House Health Services, both Appropriations and Revenue committees) - not checked on legislature.ky.gov.
- "16 regional colleges" in KCTCS; association names (KACo, KLC, KHA, KMA, Kentucky Chamber) - not checked.
- Executive order numbering format ("2027-NNN") and consent-calendar rules - not checked.
