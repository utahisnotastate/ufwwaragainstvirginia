# American Samoa: validation notes

Checked: 2026-11-10 · File: [legislation/american-samoa.md](../legislation/american-samoa.md)

The file was checked for duplicated or leftover material because it is longer than its siblings. Nothing is duplicated; the extra length comes from the communal-land clauses, the additional recitals in the draft order, and separate Senate and House routing lists.

## Corrections applied

- **Bill headers, memo, fiscal analysis, short titles**: "Thirty-Ninth Legislature, Second Regular Session, 2026", "Bill No. 39-" and "Act of 2026" -> "Fortieth Legislature, First Regular Session, 2027", "Bill No. 40-" and "Act of 2027". The 39th Legislature opened its first regular session on January 13, 2025 and its third on January 12, 2026; its term ends with 2026. Regular sessions begin on the second Monday of January and July (Rev. Const. art. II, § 8). Sources: https://www.samoanews.com/node/131282 and https://asbar.org/revised-constitution-of-american-samoa/
- **Bills I and II, effective date**: "July 1, 2026" (already past) -> "October 1, 2027". Under Rev. Const. art. II, § 19 an act cannot take effect sooner than 60 days after the end of the session in which it passed, absent a declared emergency. Source: https://asbar.org/revised-constitution-of-american-samoa/
- **Context bullet 1, memo, fiscal analysis**: balanced-budget authority cited as "art. II, § 9; art. IV, § 7" -> "art. II, § 1". Section 9 is "Enactment of law; vetoes" and art. IV, § 7 is "Supervision and control by Governor"; the appropriations-limited-to-revenues rule is in art. II, § 1. The constitution has no clause titled a balanced-budget requirement, so the heading now says "limit on appropriations". Source: https://asbar.org/revised-constitution-of-american-samoa/
- **Context bullet 1, memo, fiscal analysis**: "Executive Budget Act (ASCA Title 11, Chapter 01)" -> budget statutes in ASCA Title 10, Chapters 04 and 05. Title 11 is "Revenue"; Title 10 is "Public Planning, Budget, and Development". Source: https://asbar.org/legal-resources/code-annotated/code-annotated-by-title-and-chapter/
- **Context, pillar 1, Bill I Sec. 2(c)(2), table**: ASPA cited as "Title 15, Chapter 04" -> "Title 15, Chapter 01" (American Samoa Power Authority). Title 15 has no Chapter 04. Source: same title-and-chapter index.
- **Context, Bill I Sec. 3 and title, table**: Health Services Regulatory Board and the new reciprocity section placed in "Title 31, Chapter 01" as "§ 31.0116" -> "Title 31, Chapter 10" as "§ 31.1012". Chapter 01 is "Attorneys and Practitioners"; the Board is created in Chapter 10, which ends at § 31.1011. Source: https://asbar.org/section/title-31-professions/chapter-10-health-services/
- **Context, pillar 2, Bill II Sec. 2 and cross-reference, table**: new "§ 13.0115" -> "§ 13.0118". § 13.0115 is already "Re-allocation of existing debts and liabilities"; the chapter ends at § 13.0117. Source: https://asbar.org/section/title-13-health-and-economic-welfare-services/chapter-01-american-samoa-medical-center-act/
- **Context, pillar 2, Bill II title and Sec. 3, table**: Medicaid placed in "Title 13, Chapter 05" as new "§ 13.0512" -> "Title 13, Chapter 07" as new "§ 13.0704". Chapter 05 is "Vital Statistics"; Chapter 07 is "State Medicaid Program" and ends at § 13.0703. Source: https://asbar.org/section/title-13-health-and-economic-welfare-services/chapter-07-state-medicaid-program/
- **Context bullet 6, pillar 3**: surplus property cited to "ASCA Title 10 and Title 12" and ASTCA cited to "ASCA Title 13, Chapter 03" -> Title 12, Chapter 02 only; the ASTCA citation was removed because Title 13, Chapter 03 is the Emergency Health Powers Act. Source: title-and-chapter index above.
- **Memo, order introduction**: the named Governor was removed (two places); salutation repaired.
- **Draft order**: "Executive Order No. 2026-XX" and "3rd day of November, 2026" -> blank number and date in 2027; the introduction now cites art. IV, §§ 6-7 as executive authority rather than "constitutional executive authority" generally.
- **Strategy section**: House described as "21 popularly elected representatives, including Swains Island" -> 20 elected representatives plus a non-voting Swains Island delegate; Senate described as "Paramount Chiefs" -> registered matai chosen by county councils. Invented "Council of Paramount Chiefs" removed. Specific committee names replaced with jurisdiction descriptions because they could not be confirmed. Source: https://asbar.org/revised-constitution-of-american-samoa/
- **Throughout**: removed "engineered to clear ... without procedural delay or cultural division", "absolute" safeguards, "unanimous endorsement", "certified" fiscal evaluations, and claims that the bill "aligns with" LBJ and ASDOH leadership; fixed headings and numbering; removed stray private-use Unicode characters.

## Open issues (suggested pull requests)

### 1. Bill III takes effect "immediately upon enactment" without an emergency declaration

- **Severity:** blocking
- **Where:** Bill III, Section 4
- **Problem:** Rev. Const. art. II, § 19 delays every act until at least 60 days after the session ends unless an emergency is declared in both the preamble and the body of the act. Bill III has neither. Source: https://asbar.org/revised-constitution-of-american-samoa/
- **Suggested PR:** Replace Section 4 with the same dated effective clause as Bills I and II, or add an emergency declaration to the preamble and body.

### 2. No hospital or clinic licensing regime was found for Bill II to exempt anything from

- **Severity:** substantive
- **Where:** Bill II, Section 2; context bullet 3; draft order item 3
- **Problem:** ASCA Title 13, Chapter 01 only establishes the Medical Center (LBJ) as a government authority; it contains no facility licensing sections, and no certificate-of-need or health-facility licensing chapter appears in the Title 13 chapter list. The clinics named are government facilities operated by the Department of Health. An exemption from "institutional acute-care hospital licensing" may exempt the clinics from nothing. Federal CLIA requirements cannot be waived by territorial law in any case. Sources: https://asbar.org/section/title-13-health-and-economic-welfare-services/chapter-01-american-samoa-medical-center-act/ and https://asbar.org/legal-resources/code-annotated/code-annotated-by-title-and-chapter/
- **Suggested PR:** Have someone with access to the American Samoa Administrative Code identify the actual approval a Department of Health clinic needs before deploying a new device. If there is none, delete Section 2, drop "specialized clinical laboratory certification" from the text, and move any remaining authorizing language to Chapter 02 (Public Health Act), which governs the Department of Health, rather than the Medical Center Act.

### 3. Bill I's fire-safety exclusion cites a traffic chapter

- **Severity:** substantive
- **Where:** Bill I, Section 2(c)(4); context bullet 4; pillar 1; table row 1
- **Problem:** "Title 22, Chapter 04" is "Pedestrians and Bicyclists" in the Highways and Motor Vehicles title. The correct fire-safety authority was not located, so the text was left unchanged. Source: https://asbar.org/legal-resources/code-annotated/code-annotated-by-title-and-chapter/
- **Suggested PR:** Replace the citation with the actual fire prevention statute or rule, or describe the excluded function without a citation ("fire and life-safety inspections conducted by the Department of Public Safety").

### 4. Bill III, Section 3 amends the Office of Disaster Assistance chapter

- **Severity:** substantive
- **Where:** Bill III, Section 3 (new § 26.0108)
- **Problem:** Title 26, Chapter 01 is "Office of Disaster Assistance". The building code is Title 26, Chapter 10 and environmental review is Title 24, Chapter 01 (Environmental Quality Act) and Chapter 05 (Coastal Management Program). The exemption also refers to "supplementary territorial administrative environmental reviews under Title 24" without identifying any review that interior equipment installation triggers. Source: title-and-chapter index above.
- **Suggested PR:** Identify the specific permit being waived (most likely the coastal management land-use permit) and place the exemption in that chapter, or delete Section 3.

### 5. Bill I reciprocity section reaches only the health board

- **Severity:** substantive
- **Where:** Bill I, Section 3; context bullet 5
- **Problem:** After correction the new section sits in Title 31, Chapter 10 (Health Services), but its text and the memo claim it covers "skilled trade, industrial, engineering, technical" licences. Those are regulated in other chapters of Title 31 (05 Contractors, 06 Professional Surveyors, 07 Tradesmen, 02 Public Accountancy), each with its own board. The context paragraph's statement that the Department of Human Resources and the Treasury oversee trade credentials under Title 27 was not confirmed; Title 27, Chapter 02 concerns business licences. Source: title-and-chapter index above.
- **Suggested PR:** Either limit Bill I, Section 3 to health professions, or add parallel sections to Chapters 05, 06 and 07, and correct the context paragraph.

### 6. Procurement and Medicaid agency names do not match the code

- **Severity:** minor
- **Where:** Bill II, Section 3; Bill III, Section 2; draft order items 2 and 3
- **Problem:** ASCA § 12.0205 creates the "Office of the Chief Procurement Officer"; the draft calls it the "Department of Administrative Services, Office of Procurement". ASCA § 13.0701 designates the Department of Health as the state Medicaid agency; the draft assigns duties to an "American Samoa Medicaid Agency". New § 12.0225 also skips from the current last section, § 12.0219, and Chapter 02 as listed contains no surplus-property disposal section for the program to modify. Sources: https://asbar.org/section/title-12-public-works-and-contracts/chapter-02-procurement-of-construction-goods-and-services/ and https://asbar.org/section/title-13-health-and-economic-welfare-services/chapter-07-state-medicaid-program/
- **Suggested PR:** Use the statutory names (or confirm current names from executive orders), renumber the new section § 12.0220, and cite the procurement rule that governs surplus disposal.

### 7. Medicaid premise ignores the capped federal allotment and local-match structure

- **Severity:** substantive
- **Where:** Bill II, Section 3; fiscal analysis
- **Problem:** American Samoa's Medicaid programme is financed through a capped federal allotment under section 1108 of the Social Security Act and has operated without individual eligibility determinations, paying mainly for care at LBJ. A "value-based outpatient reimbursement" model for clinic screening presupposes a claims-based payment system; any new covered service competes for the same capped allotment and local match. This was not checked against the current state plan.
- **Suggested PR:** Rewrite Section 3 to direct the state Medicaid agency to evaluate coverage within the existing allotment and report to the Fono, rather than mandate a payment model.

## Verified

- Rev. Const. art. I, § 3 ("Policy protective legislation") - confirmed. Source: https://asbar.org/revised-constitution-of-american-samoa/
- Rev. Const. art. IV, § 6 (executive regulations) and § 7 (supervision and control) - confirmed. Same source.
- Enacting clause "Be it enacted by the Legislature of American Samoa" (art. II, § 9) - confirmed. Same source.
- Two 45-day regular sessions a year beginning the second Monday of January and July; Senate of 18 - confirmed. Same source.
- ASCA Title 4, Chapter 10 "Administrative Procedures", last section § 4.1044, so § 4.1045 is free - confirmed. Source: https://asbar.org/section/title-04-executive/chapter-10-administrative-procedures/
- ASCA Title 13, Chapter 01 (Medical Center Act) and Chapter 02 (Public Health Act); Title 24, Chapter 01 (Environmental Quality Act); Title 26, Chapter 10 (Uniform Building Code); Title 37, Chapter 02 (Alienation of Land); Title 11, Chapter 19 (Economic Development Financing); Title 16, Chapter 20 (ASCC Board of Higher Education); Title 12, Chapter 02 (Procurement) - chapter titles confirmed. Source: https://asbar.org/legal-resources/code-annotated/code-annotated-by-title-and-chapter/

## Not verified

- The asbar.org compilation is an unofficial copy described as current to about August 2021; later public laws may have added sections, so every "next free" section number should be re-checked with the Legislative Reference Bureau.
- 48 U.S.C. § 1661 et seq. as the federal baseline - not opened.
- Existence and names of the Legislative Financial Officer, the "Office of Financial Management", the "Territorial Fire Service", and the Department of Administrative Services as the parent of procurement - not confirmed.
- Statutory basis of the American Samoa Telecommunications Authority, the Off-Island Medical Referral Program, and TEMCO - not located in the online code.
- Names and locations of the community health centers (Tafuna, Amouli, Leone, Manu'a) - not checked.
- Standing committee names in either house of the Fono - not found online.
- Whether the Lieutenant Governor attests executive orders, and the numbering format of executive orders - not checked.
- The claim that American Samoa has no general obligation bonding authority, and the description of ASEDA - not checked.
