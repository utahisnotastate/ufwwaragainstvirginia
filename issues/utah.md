# Utah: validation notes

Checked: 2026-11-10 · File: [legislation/utah.md](../legislation/utah.md)

## Corrections applied

- **Whole file (session label and dates)**: "66th Legislature / 2026 General Session" and July 1, 2026 effective dates (already past) -> 67th Legislature, 2027 General Session, and July 1, 2027; executive order number and signing date ("1st day of November, 2026") are now blanks.
- **Bill III § 2, section table, context, memo (technology code)**: new "§ 63F-1-209", "Division of Technology Services created in Section 63F-1-103", and "Title 63F (Utah Technology Governance Act)" -> § 63A-16-111, Section 63A-16-103, and Title 63A, Chapter 16 (Governance of Technology). Title 63F was renumbered into Title 63A, Chapter 16 in 2021; Part 1 currently ends at § 63A-16-110. Sources: https://le.utah.gov/xcode/Title63A/Chapter16/63A-16.html, https://le.utah.gov/xcode/Title63A/Chapter16/63A-16-P1.html, https://le.utah.gov/xcode/Title63A/Chapter16/63A-16-S103.html
- **Bill III long title**: "Utah Administrative Services Code and the Utah Technology Governance Act" -> "Utah Government Operations Code" (current name of Title 63A). Source: https://le.utah.gov/xcode/Title63A/Chapter2/63A-2-P4.html
- **Bill III special clauses**: "immediate effective date upon constitutional majority" -> "if approved by two-thirds of all members elected to each house", matching the bill's own effective-date section.
- **Context (constitution)**: "Article XIII, Section 5(6)" and "strict statutory state debt ceiling" -> Article XIII, Section 5(1) and (2) (subsection (6) concerns motor-vehicle revenues) and a constitutional debt limit under Article XIV, Section 1. Sources: https://le.utah.gov/xcode/ArticleXIII/Article_XIII,_Section_5.html, https://le.utah.gov/xcode/ArticleXIV/Article_XIV,_Section_1.html
- **Context, fiscal analysis (local mandates)**: cited "Title 63I, Chapter 5" and a "Utah Fiscal Security Act" -> removed; § 36-12-13 (LFA fiscal estimates must include local government expenditure changes) is the only authority now cited. Title 63I, Chapter 5 is the Utah Internal Audit Act, and no "Utah Fiscal Security Act" was found. Sources: https://le.utah.gov/xcode/Title63I/63I.html, https://le.utah.gov/xcode/Title36/Chapter12/36-12-S13.html
- **Context, memo (health code names)**: "Title 26B, Chapter 2 (Licensing and Inspection)" covering "clinical laboratories, and specialized outpatient clinics" and "Chapter 3 (Health Care - Medical Assistance / Medicaid)" -> Chapter 2 (Licensing and Certifications), Part 2 (Health Care Facility Licensing and Inspection), and Chapter 3 (Health Care - Administration and Assistance). Sources: https://le.utah.gov/xcode/Title26B/Chapter2/26B-2.html, https://le.utah.gov/xcode/Title26B/Chapter3/26B-3-P1.html
- **Strategy (committees)**: "Senate Executive Appropriations Committee" and "House Executive Appropriations Committee" -> the joint Executive Appropriations Committee (§ 36-12-13 refers to "the Legislature's Executive Appropriations Committee"). Source: https://le.utah.gov/xcode/Title36/Chapter12/36-12-S13.html
- **Editorial**: softened "broad conservative-led support", "Inviolability", "engineered to clear ... without ... debate", "strictly isolates", "Precludes bureaucratic delays", and the floor-strategy language ("Governor's Floor Leaders ... without recorded division"); "Determination" in the fiscal analysis -> "Analysis".

## Open issues (suggested pull requests)

### 1. Bill I § 2 duplicates Utah's existing license-by-endorsement statute

- **Severity:** substantive
- **Where:** Bill I § 2 (new § 58-1-302.5); memo pillar 1; section table
- **Problem:** Section 58-1-302 ("License by endorsement") already requires the Division of Professional Licensing to issue a license to an applicant licensed in another state when the license has a similar scope of practice, the applicant has at least one year of experience, and the license is in good standing, with a discretionary path for others. That standard is broader than the draft's "substantially equivalent licensing standards" test, so the new section would add a narrower, overlapping route. Source: https://le.utah.gov/xcode/Title58/Chapter1/C58-1-S302_2026050620260701.html
- **Suggested PR:** Delete new § 58-1-302.5 and instead amend § 58-1-302 to add the only new element, a 30-day decision deadline after a complete application. Rewrite the memo, table, and strategy text so they do not present reciprocity as new.

### 2. Bill II § 1 cites the wrong part for laboratory licensure and exempts clinics that are not licensed facilities

- **Severity:** substantive
- **Where:** Bill II § 1 (new § 26B-2-201.5); context bullet 2; executive order item 3
- **Problem:** The section exempts equipment from "specialized clinical laboratory licensure under Part 5". Part 5 of Chapter 26B-2 is "Certifications" and concerns community health workers, not laboratories. Under § 26B-2-201 a "health care facility" is a listed institution type (hospitals, home health agencies, hospices, nursing care facilities, birthing centers, ambulatory surgical facilities, and similar) and excludes physician offices; § 26B-2-205 separately exempts physician, physician assistant, and dentist offices and federally operated facilities. Utah has no CON program. Acquiring a screening device does not make an FQHC or rural health clinic a licensed facility type today. Sources: https://le.utah.gov/xcode/Title26B/Chapter2/26B-2-P5.html, https://le.utah.gov/xcode/Title26B/Chapter2/26B-2-S501.html, https://le.utah.gov/xcode/Title26B/Chapter2/26B-2-S201.html, https://le.utah.gov/xcode/Title26B/Chapter2/26B-2-S205.html
- **Suggested PR:** Remove the Part 5 reference (here and in context bullet 2). Either drop § 1 or recast it as an added item in § 26B-2-205 ("Exempt facilities"), and present Bill II chiefly as a Medicaid-coverage bill.

### 3. Section numbering conventions

- **Severity:** minor
- **Where:** Bill I § 1 (63G-4-106.5); Bill II (26B-2-201.5, 26B-3-145); Bill III § 1 (63A-2-405)
- **Problem:** All four numbers are unoccupied, but 63G-4-106.5 would sit between two unrelated sections on website access to agency records (§§ 63G-4-106 to 108), and 26B-2-201.5 would follow the definitions section. Final numbers are assigned by the Office of Legislative Research and General Counsel. Sources: https://le.utah.gov/xcode/Title63G/Chapter4/63G-4-P1.html, https://le.utah.gov/xcode/Title26B/Chapter2/26B-2-P2.html
- **Suggested PR:** Renumber the deemed-approval section as § 63G-4-109 (or place it in Part 2, Adjudicative Proceedings) and leave a note that numbers are provisional.

### 4. Bill III does not connect to the existing surplus property program

- **Severity:** minor
- **Where:** Bill III § 1 (new § 63A-2-405)
- **Problem:** Under § 63A-2-401 the division "shall determine the appropriate method for disposing of state surplus property" and may return sale proceeds to the selling agency; § 63A-2-409 lets the legislative branch set its own policy for information technology equipment. The new section mandates zero-cost transfers without addressing those provisions or the forgone proceeds. Sources: https://le.utah.gov/xcode/Title63A/Chapter2/63A-2-S401.html, https://le.utah.gov/xcode/Title63A/Chapter2/63A-2-S409.html
- **Suggested PR:** Add "notwithstanding Subsections 63A-2-401(3) through (5)" language or amend § 63A-2-401 directly, and mention forgone sale proceeds in the fiscal analysis.

## Verified

- Utah Const. art. VII, § 5 (executive power vested in the Governor) - confirmed. Source: https://le.utah.gov/xcode/ArticleVII/Article_VII,_Section_5.html
- Title 63G, Chapter 4 is the Administrative Procedures Act; § 63G-4-106.5 unoccupied - confirmed. Source: https://le.utah.gov/xcode/Title63G/Chapter4/63G-4-P1.html
- Title 58, Chapter 1 is the Division of Professional Licensing Act; § 58-1-302.5 unoccupied; § 58-1-301.5 covers Bureau of Criminal Identification background checks - confirmed. Source: https://le.utah.gov/xcode/Title58/Chapter1/58-1-P3.html
- Title 26B, Chapter 2, Part 2 section list; § 26B-2-201.5 unoccupied - confirmed. Source: https://le.utah.gov/xcode/Title26B/Chapter2/26B-2-P2.html
- Division of Integrated Healthcare administers Medicaid (§ 26B-3-102); § 26B-3-145 unoccupied (Part 1 ends at 144) - confirmed. Sources: https://le.utah.gov/xcode/Title26B/Chapter3/26B-3-S102.html, https://le.utah.gov/xcode/Title26B/Chapter3/26B-3-P1.html
- Title 63A, Chapter 2 is the Division of Purchasing and General Services; Part 4 is "Surplus Property Service"; § 63A-2-405 unoccupied - confirmed. Source: https://le.utah.gov/xcode/Title63A/Chapter2/63A-2-P4.html
- Office of the Legislative Fiscal Analyst prepares fiscal estimates on all bills (§ 36-12-13) - confirmed. Source: https://le.utah.gov/xcode/Title36/Chapter12/36-12-S13.html

## Not verified

- 1984 as the year Utah repealed its CON program - not fetched.
- Titles 19 (DEQ), 73 (water rights), 40 (oil, gas and mining), and Title 53, Chapter 7 (State Fire Marshal) as described; Title 58, Chapter 67 as the Utah Medical Practice Act; Title 63B as the bonding title - not individually fetched.
- 45-day general session length and the two-thirds rule for immediate effect - not fetched.
- Names of the technical colleges listed (Davis, Mountainland, Ogden-Weber, Dixie); association names; Senate and House standing committee names; existence of consent calendars in both chambers - not checked against primary sources.
- Governor's office address (Suite 200) - not checked.
