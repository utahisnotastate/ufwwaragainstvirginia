# U.S. Virgin Islands: validation notes

Checked: 2026-11-10 · File: [legislation/u-s-virgin-islands.md](../legislation/u-s-virgin-islands.md)

The Virgin Islands Code was read through the 2019 edition on Justia, the only freely readable copy found; the official code is published by a commercial publisher and could not be opened. Section numbers below must be re-checked against the current official code.

## Corrections applied

- **Bill headers, memo, fiscal analysis, short titles**: "Thirty-Sixth Legislature ... 2026 ... Bill No. 36-" and "Act of 2026" -> "Thirty-Seventh Legislature ... 2027 ... Bill No. 37-" and "Act of 2027". The 36th Legislature sat in 2025-2026 (its committees held hearings in February and October 2025). Source: https://stthomassource.com/content/2025/02/03/senate-schedule/
- **Bills I and II, effective date**: "July 1, 2026" (already past) -> "October 1, 2027".
- **Context, pillar 2, Bill II title and Sec. 2, draft order item 3**: certificate of need cited as "19 V.I.C. Chapter 16" -> "Chapter 15". Chapter 15 is "Licensing, Inspection and Regulation of Health Facilities and Health Services" (§ 223 is "Certificate of need"); Chapter 16 is the Government Hospitals and Health Facilities Corporation. Source: https://law.justia.com/codes/virgin-islands/2019/title-19/part-ii/chapter-15/
- **Bill I, Sec. 2 and table**: new "§ 940" of 3 V.I.C. Chapter 35 -> "§ 944". § 940 is already "Regulations of federal agency"; subchapter II runs §§ 931-943. Pillar 1's label for Chapter 35, "Administrative Procedures Act", was corrected to its actual title, "Filing and Publication of Regulations" (see open issue 1). Source: https://law.justia.com/codes/virgin-islands/2019/title-3/chapter-35/
- **Context, pillar 1, Bill I Sec. 2(c)(4), table**: fire-safety authority cited as "23 V.I.C. Chapter 5" -> "Chapters 7 and 9". Chapter 5 is "Control of Firearms and Ammunition"; Chapter 7 is "Fire Service" and Chapter 9 is "Fire Prevention Code". Source: https://law.justia.com/codes/virgin-islands/2019/title-23/
- **Context, pillar 3, Bill III Sec. 2(a)**: Bureau of Information Technology cited to "3 V.I.C. § 10f" -> "§ 10". § 10 establishes the Bureau; § 10f is the Information Technology Task Force. Source: https://law.justia.com/codes/virgin-islands/2019/title-3/chapter-1/
- **Bill III, Sec. 3 and table**: new "§ 10g" -> "§ 10k". § 10g is already "Agencies using data processing centers"; the series runs § 10 to § 10j. Source: same.
- **Bill III, Sec. 2, Sec. 3 cross-reference, table**: new "§ 250" of 31 V.I.C. Chapter 23 -> "§ 252". § 250 is already "Delegation of duties; bond"; the chapter ends at § 251. Chapter 23's title corrected to "Procurement and Sale". Source: https://law.justia.com/codes/virgin-islands/2019/title-31/part-ii/chapter-23/
- **Pillar 1**: 27 V.I.C. Chapter 1 described as "Professions and Occupations / DLCA" -> its actual title, "Medicine, Surgery, Dentistry, Pharmacy, Nursing and Nurse-Midwifery". Source: https://law.justia.com/codes/virgin-islands/2019/title-27/chapter-1/
- **Context bullet 1, memo, fiscal analysis**: "balanced budget mandate" attributed to Sections 8(b) and 9 of the Revised Organic Act -> removed. 48 U.S.C. § 1574 (Section 8) grants legislative power and sets the debt limit; it contains no balanced-budget rule. The debt base was corrected from "aggregate tax valuation" to "aggregate assessed valuation of taxable real property". Source: https://www.law.cornell.edu/uscode/text/48/1574
- **Draft order**: "constitutional organic authority" -> Section 11 of the Revised Organic Act (48 U.S.C. § 1591); "____-2026" and "3rd day of November, 2026" -> 2027 with blank date. Source: https://www.law.cornell.edu/uscode/text/48/1591
- **Fiscal analysis part II**: the invented "Virgin Islands legislative drafting standards" rule on unfunded mandates was replaced with a neutral statement.
- **Strategy section**: committee list hedged for the 37th Legislature; "passage ... by unanimous consent" removed.
- **Throughout**: removed "engineered to clear ... without committee friction or contested floor debate", "Preempts infrastructure and coastal litigation", "aligns with the Virgin Islands Medical Society, JFL, and SRMC"; fixed headings (including "SECTION IV: SECTION-by-SECTION") and numbering; removed stray private-use Unicode characters.

## Open issues (suggested pull requests)

### 1. Bill I's shot-clock is placed in a chapter about filing regulations

- **Severity:** blocking
- **Where:** Bill I, Section 2 (new 3 V.I.C. § 944); draft order item 1
- **Problem:** 3 V.I.C. Chapter 35 governs the filing and publication of agency regulations (§§ 911-1031). It has no adjudication or licensing provisions, so the new section's reference to "standard enforcement proceedings under this chapter" points at nothing, and a permit deadline does not belong there. No general administrative procedure act for permits was located. Source: https://law.justia.com/codes/virgin-islands/2019/title-3/chapter-35/
- **Suggested PR:** Identify where the Code handles licence and permit adjudication (for business licences, 27 V.I.C. Chapter 9 administered by DLCA is the likely home) and move the section there, or enact it as a free-standing chapter of Title 3 with its own revocation procedure.

### 2. Bill II's Medicaid section cites the wrong chapter and probably the wrong title

- **Severity:** blocking
- **Where:** Bill II, title and Section 3 (new 19 V.I.C. § 276 in "chapter 15"); context bullet 2 ("19 V.I.C. § 271 et seq.")
- **Problem:** Title 19, Chapter 15 is the health facility licensing and CON chapter and ends at § 239; § 276 would fall in the hospital chapters that follow (16 Hospitals Corporation, 17 fees, 18 treatment of minors). No medical assistance chapter was found in Title 19, Part II. The Medicaid program is administered by the Department of Human Services, whose statutes are in Title 34. The existence and content of "19 V.I.C. § 271 et seq." could not be confirmed. Source: https://law.justia.com/codes/virgin-islands/2019/title-19/part-ii/
- **Suggested PR:** Locate the medical assistance statute (start with Title 34) and re-target Section 3 and the context citation to it.

### 3. The CON exemption should be drafted against §§ 221 and 223, and may be unnecessary for small equipment

- **Severity:** substantive
- **Where:** Bill II, Section 2 (new § 224b); draft order item 3
- **Problem:** § 223 requires a CON to establish a health facility or service or to "acquire major medical equipment", with terms defined in § 221. Whether inexpensive point-of-care devices at an existing licensed clinic meet the "major medical equipment" definition or its dollar threshold was not checked; if they do not, the exemption does nothing. A new "§ 224b" also follows § 224 ("Application for license; fee"), which is not the CON section, and there is no § 224a. An executive order cannot create a CON exemption by guidance. Source: https://law.justia.com/codes/virgin-islands/2019/title-19/part-ii/chapter-15/
- **Suggested PR:** Read § 221's definition and the Department of Health CON rules (19 V.I.R.R. § 225), then draft the exemption as a subsection of § 223 or drop it and say so in the context section.

### 4. Bill III overlaps existing surplus and inter-governmental transfer sections

- **Severity:** substantive
- **Where:** Bill III, Section 2 (new 31 V.I.C. § 252)
- **Problem:** Chapter 23 already contains § 242 ("Surplus stock") and § 243 ("Inter-governmental transactions"), and Chapter 25 ("Surplus Property", §§ 281-283) covers acquisition and disposition of surplus property. The draft creates a parallel program without amending or citing them. Sources: https://law.justia.com/codes/virgin-islands/2019/title-31/part-ii/chapter-23/ and https://law.justia.com/codes/virgin-islands/2019/title-31/part-ii/chapter-25/
- **Suggested PR:** Redraft as an amendment to § 242 that inserts an education priority before sale, with a conforming reference to § 243.

### 5. Reciprocity section covers only the health chapter; retrofit exemption is misplaced

- **Severity:** substantive
- **Where:** Bill I, Section 3 (new 27 V.I.C. § 46); Bill III, Section 3 (new 3 V.I.C. § 10k)
- **Problem:** § 46 would sit in Chapter 1 between Subchapter II (medicine, §§ 31-42) and Subchapter IIa (telemedicine, §§ 45a-45d), yet it purports to bind every board under DLCA, including trades regulated in other chapters of Title 27. Chapter 1 already has § 38c ("Temporary and special licenses"). Separately, an exemption from "environmental reviews under Title 12" does not belong among the Bureau of Information Technology's sections, and no Title 12 review triggered by interior equipment installation is identified. Sources: https://law.justia.com/codes/virgin-islands/2019/title-27/chapter-1/ and https://law.justia.com/codes/virgin-islands/2019/title-3/chapter-1/
- **Suggested PR:** Split Section 3 of Bill I into a health-professions amendment and a general DLCA amendment in the correct chapters; move or delete the retrofit exemption after naming the permit it waives (for example a minor coastal zone permit under 12 V.I.C. Chapter 21).

### 6. Budget authority claims need a real citation

- **Severity:** minor
- **Where:** Context bullet 1; fiscal analysis
- **Problem:** With the Organic Act attribution removed, the draft no longer cites any authority for a balanced-budget requirement. The reference to "bonded indebtedness ceilings under Title 33 V.I.C." was not checked.
- **Suggested PR:** Cite the territorial statute that governs the executive budget, or delete the balanced-budget framing.

## Verified

- Revised Organic Act § 8, 48 U.S.C. § 1574(b): general obligation debt limited to 10% of aggregate assessed valuation of taxable real property - confirmed. Source: https://www.law.cornell.edu/uscode/text/48/1574
- Revised Organic Act § 11, 48 U.S.C. § 1591: executive power vested in the Governor, with authority to issue executive orders and regulations - confirmed. Source: https://www.law.cornell.edu/uscode/text/48/1591
- 19 V.I.C. § 221 et seq. (definitions, § 223 certificate of need, § 225 issuance, § 228 licenses) - confirmed in the 2019 edition. Source: https://law.justia.com/codes/virgin-islands/2019/title-19/part-ii/chapter-15/
- 27 V.I.C. Chapter 1, Subchapter I, Board of Medical Examiners (§§ 1-19) - confirmed. Source: https://law.justia.com/codes/virgin-islands/2019/title-27/chapter-1/
- 31 V.I.C. § 232 (duties of the Commissioner of Property and Procurement) - confirmed. Source: https://law.justia.com/codes/virgin-islands/2019/title-31/part-ii/chapter-23/
- Committee on Health, Hospitals and Human Services exists in the 36th Legislature; Post Audit Division prepares budget analyses - confirmed. Source: https://legvi.org/committeemeetings/Health,%20Hospitals%20and%20Human%20Services/Hearing/02-13-2025/Committee%20Notice/Committee%20Notice-02-13-2025.pdf

## Not verified

- Everything in the Code after 2019: sections added since then may occupy § 944 of Title 3, § 10k of Title 3, § 252 of Title 31, or § 46 of Title 27.
- 12 V.I.C. Chapter 21 (Coastal Zone Management Act of 1978), Chapters 7 and 9 (water and air pollution); 30 V.I.C. Chapter 5 (WAPA); 17 V.I.C. Chapter 33 (UVI) and the Department of Agriculture's place in Title 17; "68 Stat. 497" - not opened.
- The agency name "Virgin Islands Fire and Emergency Services (VIFEMS)": the 2019 code still says "Virgin Islands Fire Service" (3 V.I.C. § 9); the current statutory name after the merger with emergency medical services was not confirmed and may be "Fire and Emergency Medical Services".
- "Health Planning and Resources Development / Certificate of Need Board" as an existing body - not found; the Department of Health's CON page was not opened.
- The other 36th Legislature committee names, the bill heading format ("PROPOSED BY: SENATOR ... AT THE REQUEST OF THE GOVERNOR"), and the default effective date of Virgin Islands acts - not checked.
- FQHC names (Frederiksted Health Care, Inc.; St. Thomas East End Medical Center Corporation), hospital names, and the Virgin Islands Medical Society - not checked.
- Whether the Lieutenant Governor attests executive orders - not checked.
