# Montana: validation notes

Checked: 2026-11-10 · File: [legislation/montana.md](../legislation/montana.md)

## Corrections applied

- **Section 1, CON bullet**: "Montana regulates institutional healthcare facility construction, capital expenditures, and major medical equipment" -> now states that since 2021 the certificate of need requirement applies only to long-term care facilities and services. Section 50-5-301 as amended by Ch. 477, L. 2021 covers long-term care beds, services and facilities only and does not mention major medical equipment. Source: https://mca.legmt.gov/bills/mca/title_0500/chapter_0050/part_0030/section_0010/0500-0050-0030-0010.html
- **Section 1, first bullet; fiscal analysis header**: fiscal notes were attributed to the Legislative Fiscal Division. Under MCA 5-4-203 the budget director prepares fiscal notes; the text and the header now say so, and the analysis is no longer headed with the LFD's name. Source: https://mca.legmt.gov/bills/mca/title_0050/chapter_0040/part_0020/section_0030/0050-0040-0020-0030.html
- **Section 1 and fiscal analysis, local mandates**: MCA 1-2-112 was described as requiring "a dedicated state appropriation or an explicit statutory local impact disclaimer". It actually provides that a law imposing new local duties is not effective until the Legislature provides a specific means of financing other than a mill levy, with listed exceptions. Reworded. Source: https://mca.legmt.gov/bills/mca/title_0010/chapter_0020/part_0010/section_0120/0010-0020-0010-0120.html
- **Bill headings, fiscal analysis**: "69th/70th Legislature, 2026/2027 Session" -> "70th Legislature, 2027 Regular Session" (the current code is "Montana Code Annotated 2025", i.e. after the 69th Legislature's 2025 session; Montana meets in odd years).
- **Bills I and II, effective date**: "July 1, 2026" (past) -> "July 1, 2027".
- **Bills II and III, new sections**: "Section 2. ... [NEW SECTION]" -> "NEW SECTION. Section 2. ...", the Montana bill form.
- **Executive order**: "authorized and encouraged under MCA Title 18, Chapter 5" -> "consistent with MCA Title 18, Chapter 6, Part 1". Title 18, chapter 5, part 2 concerns acquiring federal surplus property; sale and interagency transfer of state property are in 18-6-101 to 18-6-103. Number "26-XX" and date replaced with blanks. Sources: https://mca.legmt.gov/bills/mca/title_0180/chapter_0050/part_0020/sections_index.html , https://mca.legmt.gov/bills/mca/title_0180/chapter_0060/part_0010/sections_index.html
- **Strategy**: "tribal college leadership across all seven tribal nations" -> "the leadership of the seven tribal colleges" (seven colleges are named in Section 1; the number of tribal nations is different).
- **Section-by-section table, Bill I § 2**: "identical accreditation standards" -> "substantially equivalent licensing standards" (matches the bill text).
- **Editorial**: removed "engineered to clear ... without ... contested floor debate", "triggers immediate unfavorable fiscal scoring", "align with the Montana Hospital Association", "aligns with the Montana Medical Association", "your administration's core governing priorities", "100% voluntary", "Preempts natural resource and industrial litigation", "Governor's Floor Leaders", the consent-calendar claim, and "sovereign" used as an intensifier before "tribal" (including in Bill III's text); re-wrapped one over-long line in Bill II; re-nested the strategy list.

## Open issues (suggested pull requests)

### 1. Bill II's CON premise is wrong: Montana's CON covers only long-term care

- **Severity:** substantive
- **Where:** Bill II, Section 1 (new 50-5-301(5)); memo pillar 2; table; Executive Order item 3
- **Problem:** Since Ch. 477, L. 2021, section 50-5-301 requires a certificate of need only for long-term care facility beds, new long-term care services, acquisitions and construction of long-term care facilities, and hospital long-term care/swing-bed use. There is no "major medical equipment" trigger. FQHCs, rural health clinics, tribal clinics and health departments placing screening devices are entirely outside the statute, so the exemption has nothing to exempt. (Subsection number (5) is free; the section has subsections (1)-(4).) Source: https://mca.legmt.gov/bills/mca/title_0500/chapter_0050/part_0030/section_0010/0500-0050-0030-0010.html
- **Suggested PR:** Delete Section 1 and retitle Bill II as a Medicaid coverage bill ("Frontier Health Preventive Diagnostics Act"); remove "CON Modernization" from the memo and table; delete Executive Order item 3 or reduce it to Medicaid guidance. Section 2's cross-reference to 50-5-301(5) would then need its own definition of the screening equipment.

### 2. The amending sections are not in fileable form and target the wrong sections

- **Severity:** blocking
- **Where:** Bill I, Sections 1 and 2; Bill III, Section 1
- **Problem:** Montana bills amend a section by reproducing the whole section with new text underlined; "is amended by adding the following new subsections: ( ) (a)" with blank subsection numbers is not a usable instruction. The targets are also wrong:
  - 2-4-603 is "Informal disposition and hearings -- waiver of administrative proceedings -- recording and use of settlement proceeds" in the contested-case part of MAPA, not a permitting section. https://mca.legmt.gov/bills/mca/title_0020/chapter_0040/part_0060/section_0030/0020-0040-0060-0030.html
  - 37-1-145 is "Military training or experience to satisfy licensing or certification requirements". The general provision is 37-1-304, "Licensure by endorsement -- reciprocity". https://mca.legmt.gov/bills/mca/title_0370/chapter_0010/part_0010/sections_index.html
  - 18-5-202 is "Authority and duties of the state agency for surplus property" in the part on acquiring federal surplus property. Disposal of state property is 18-6-101 (power to sell) and 18-6-102 (interagency transfers). https://mca.legmt.gov/bills/mca/title_0180/chapter_0050/part_0020/sections_index.html
- **Suggested PR:** Draft the shot-clock and the hardware program as NEW SECTIONs with codification instructions (Title 2, chapter 4 or chapter 15 for the former; Title 18, chapter 6, part 1 for the latter), and draft the licensing change as a full-text amendment of 37-1-304. Update the titles' "AMENDING SECTIONS ..." clauses, the memo's statutory targets and the table.

### 3. Montana already has licensure by endorsement

- **Severity:** substantive
- **Where:** Bill I, Section 2; Section 1; memo pillar 1
- **Problem:** Section 37-1-304 (last amended by Ch. 76, L. 2025, and before that Ch. 713, L. 2023) already provides licensure by endorsement for an applicant with an active license in good standing from a jurisdiction with substantially equivalent qualifications, and lets the board or department cure shortfalls through experience. Section 37-1-147 covers military members, spouses and veterans. The existing section has no decision deadline, so the 30-day clock is the only new element. The draft presents reciprocity as new. Source: https://mca.legmt.gov/bills/mca/title_0370/chapter_0010/part_0030/section_0040/0370-0010-0030-0040.html
- **Suggested PR:** Reduce Section 2 to a 30-day deadline added to 37-1-304 and rewrite the context section and memo accordingly. Note that not every Title 37 license requires a fingerprint background check, so the draft's blanket "criminal background check" condition would add a requirement for some professions.

### 4. Bill III reaches entities the State cannot direct and waives Title 75 review

- **Severity:** substantive
- **Where:** Bill III, Section 1(b) and Section 2
- **Problem:** The duty falls on "public postsecondary educational institution[s]"; the Montana University System is governed by the Board of Regents under Mont. Const. art. X, § 9, and is also the first-priority recipient. Section 2 exempts retrofits of "tribal facilities" from state review (the State generally does not regulate them) and waives Title 75 reviews, which sits awkwardly beside Bill I's blanket preservation of Title 75. Section 2 also has no codification instruction even though the title says it is enacted in Title 2, chapter 17.
- **Suggested PR:** Limit the duty to executive branch agencies, drop "tribal facilities" from Section 2 or delete Section 2, and add codification instructions.

### 5. Agency unit names not confirmed

- **Severity:** minor
- **Where:** Section 1; memo; Bill III; Executive Order
- **Problem:** "State Procurement Bureau / Surplus Property Program" (Department of Administration), "Health Resources Division" (DPHHS Medicaid), and "Division of Criminal Investigation, State Fire Marshal Section" (the Department of Justice site calls it the Fire Prevention and Investigation program / State Fire Marshal's Office: https://dojmt.gov/dci-home/investigations-bureau/fire-prevention-and-investigations/) could not all be confirmed against current organization charts. Naming a bureau in statute (Bill III) is also unusual; Montana statutes normally name only the department.
- **Suggested PR:** Confirm current unit names; in Bill III say "the department of administration" only.

## Verified

- MCA 50-5-301 is in Title 50, chapter 5, part 3 (certificate of need), administered by DPHHS - confirmed. Source above.
- MCA 1-2-112 is "Statutes imposing new local government duties" - confirmed. Source above.
- Title 2, chapter 4 is the Montana Administrative Procedure Act; part 6 is "Contested Cases" - confirmed. Source: https://mca.legmt.gov/bills/mca/title_0020/chapter_0040/part_0060/section_0030/0020-0040-0060-0030.html
- The State Fire Marshal function is in the Department of Justice, Division of Criminal Investigation, under Title 50, chapter 3 - confirmed. Source: https://dojmt.gov/dci-home/investigations-bureau/fire-prevention-and-investigations/
- Title 18, chapter 5 is "Special Purchasing Conditions" with part 2 "Surplus Property Procurement" - confirmed. Source: https://mca.legmt.gov/bills/mca/title_0180/chapter_0050/parts_index.html

## Not verified

- Mont. Const. art. VIII, § 9 (balanced budget), § 8 (state debt: two-thirds of each house or a majority of electors), § 14; art. VI, § 4 - consistent with general knowledge; constitutional text not fetched.
- Title 2, chapter 17, part 5 as the Montana Information Technology Act and the name "State Information Technology Services Division".
- Title assignments: 75 (environment; ch. 2 air, ch. 5 water quality), 82 (minerals), 85 (water use), 80 (agriculture), 37 ch. 3 (medicine), 53 ch. 6 (Medicaid) - believed correct, not individually fetched.
- Names and accreditation of the seven tribal colleges; MUS two-year college names.
- Committee names (Senate Business, Labor, and Economic Affairs; Senate Public Health, Welfare, and Safety; Senate Finance and Claims; House Business and Labor; House Human Services; House Appropriations) - match recent sessions from general knowledge; the 2027 Legislature adopts its own rules.
- The 90-legislative-day limit and January 2027 convening date; the default October 1 effective date.
- Executive order numbering and attestation format.
