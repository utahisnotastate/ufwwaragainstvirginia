# Guam: validation notes

Checked: 2026-11-10 · File: [legislation/guam.md](../legislation/guam.md)

## Corrections applied

- **Bill headers, memo, fiscal analysis, short titles**: "I Mina'trentai Ocho na Liheslaturan Guåhan, 2026 (Second) Regular Session, Bill No. ____-38" and "Act of 2026" -> "I Mina'trentai Nuebi na Liheslaturan Guåhan, 2027 (First) Regular Session, Bill No. ____-39" and "Act of 2027". The 38th Guam Legislature convened January 6, 2025 and its term ends with 2026; the next legislature takes office on the first Monday of January 2027. Source: https://en.wikipedia.org/wiki/38th_Guam_Legislature (secondary) and https://guamlegislature.gov/38th_Guam_Legislature/Bills_Introduced_38th/Bill%20No.%20301-38%20(COR).pdf (heading format)
- **Bills I and II, effective date**: "July 1, 2026" (already past) -> "October 1, 2027".
- **Context bullet 1, memo, fiscal analysis**: "Section 19 of the Organic Act (48 U.S.C. § 1423j)" described as a balanced-budget mandate -> "Section 20"; the section is "Authorization of appropriations" and contains no balanced-budget rule. The text now attributes the budget process to local law (5 GCA Chapter 4, Program Budgeting and Financial Management). Sources: https://www.law.cornell.edu/uscode/text/48/1423j and https://col.guamcourts.gov/sites/default/files/05gc_TOC_Q.pdf
- **Bill I, Sec. 2, title and table**: new "§ 9112" of 5 GCA Chapter 9 -> "§ 9243" in Article 2. Chapter 9 is organised as Article 1 (§§ 9100-9108, definitions), Article 2 (§§ 9200-9242, general provisions) and Article 3 (§§ 9300-9312); § 9112 falls in no article. Source: https://col.guamcourts.gov/sites/default/files/05gc_TOC_Q.pdf
- **Bill II, Sec. 3, title and table**: new "§ 2916" of 10 GCA Chapter 2 -> "§ 2921". The Medically Indigent Program article already runs §§ 2901-2920. Source: https://col.guamcourts.gov/sites/default/files/10gc_TOC.pdf
- **Bill III, Sec. 2, title, cross-reference and table**: "new Article 13 ... § 5901" of 5 GCA Chapter 5 -> "new § 5405 in Article 8 (Supply Management)". Article 13 already exists (Wage and Benefit Determination, §§ 5801-5805) and §§ 5900-5906 are occupied by the Guam Procurement Advisory Council; Article 8 runs §§ 5401-5404. Source: https://col.guamcourts.gov/sites/default/files/05gc_TOC_Q.pdf
- **Context, pillar 3, Bill III Sec. 2 and Sec. 3, table**: Office of Technology cited to "5 GCA Chapter 20" and new "§ 20112" -> "5 GCA Chapter 1, Article 12.1" and new "§ 12.115". The Chapter 20 Office of Technology article was repealed and recodified as Chapter 1, Article 12.1 (§§ 12.101-12.114). Source: same Title 5 table of contents.
- **Bill III, Sec. 2(a)**: "Guam Sovereign Technical Education and Municipal Hardware Redistribution Program" -> "Guam Technical Education and Municipal Hardware Redistribution Program" (buzzword removed; now matches the section heading).
- **Memo, strategy, draft order**: named Governor and named GCC president removed. The order's gendered Chamorro title (I Maga'hågan Guåhan) was made neutral because the office changes hands in January 2027; the Lieutenant Governor's Chamorro title was dropped for the same reason.
- **Pillar 2**: typo "DPHHS" -> "DPHSS".
- **Fiscal analysis, part II**: the statement that 5 GCA Chapter 40 legally requires central funding of any mayoral mandate was reworded; Chapter 40 is "Mayors of Guam" and no unfunded-mandate rule was found in its table of contents. Source: same Title 5 table of contents.
- **Draft order**: "Executive Order No. 2026-XX" and "3rd day of November, 2026" -> 2027 with blank date; "constitutional organic authority" -> authority under the Organic Act.
- **Strategy section**: 38th Legislature committee names replaced with jurisdiction descriptions; UOG's governing body corrected from "Board of Trustees" to Board of Regents.
- **Throughout**: removed "engineered to clear ... without committee friction or contested floor debate", "100% voluntary ... completely precluding opposition", "Preempts ... litigation", "aligns with the Guam Medical Association and GMHA", "passage ... without contested division"; fixed headings and numbering; removed stray private-use Unicode characters.

## Open issues (suggested pull requests)

### 1. Bill II amends a section that is not part of any certificate-of-need law

- **Severity:** blocking
- **Where:** Bill II, Section 2 ("Section 9105 of Chapter 9, Title 10"); context bullet 2; pillar 2; table row 3; draft order item 3
- **Problem:** 10 GCA Chapter 9 is the "Consumer Health Protection Act" (articles at §§ 9101-9102, 9201-9202, 9301-9316, 9401-9402, 9501-9506, and the Health Care Prompt Payment Act at §§ 9901-9908). There is no § 9105 and no chapter titled Health Planning or Certificate of Need anywhere in the current Title 10 table of contents (updated through P.L. 38-131). The Guam Health Planning and Development Agency's CON rules survive only in the administrative rules (26 GAR Division 5, Chapter 31), with a compiler note that the agency was abolished. Bill II, Section 2(3) also cites "health care facility licensing under Chapter 10 of this Title"; Chapter 10 is the Medical Malpractice Mandatory Arbitration Act. Sources: https://col.guamcourts.gov/sites/default/files/10gc_TOC.pdf and https://guamcourts.gov/compileroflaws/GAR/026gar.html
- **Suggested PR:** Establish whether Guam currently enforces any CON requirement and under what authority. If none, delete Section 2 and every "CON" reference in the file and retitle the bill. If the GAR rules are still enforced, redraft Section 2 as a free-standing section directing that those rules not apply to the defined equipment, and correct the facility-licensing cross-reference.

### 2. Bill I's reciprocity section overlaps the licensure compacts Guam has already adopted and sits in the wrong article

- **Severity:** substantive
- **Where:** Bill I, Section 3 (new 10 GCA § 12117)
- **Problem:** 10 GCA Chapter 12 already contains the Interstate Medical Licensure Compact (§§ 122A01-122A24) and the Nurse Licensure Compact (§§ 123A01-123A11), which are the existing expedited routes for out-of-jurisdiction physicians and nurses. § 12117 would fall after Article 1 (Commission on the Healing Arts, §§ 12101-12107), not in any practice act. The section also purports to bind every "occupational, trade, or professional licensing board ... within the Government of Guam", but a section in the health professions chapter is the wrong vehicle for contractors, engineers and trades. The context paragraph's statement that trade boards operate under "22 GCA" was not confirmed. Source: https://col.guamcourts.gov/sites/default/files/10gc_TOC.pdf
- **Suggested PR:** State how the 30-day rule interacts with the compacts, move the health portion to the article for each board it is meant to bind, and draft separate amendments for non-health boards after identifying their statutes.

### 3. Organic Act "balanced budget mandate" does not exist

- **Severity:** substantive
- **Where:** Context bullet 1; memo; fiscal analysis heading
- **Problem:** Neither 48 U.S.C. § 1423j nor § 1423a requires a balanced budget; the only Organic Act fiscal limit cited correctly is the 10% debt ceiling in § 1423a. The text was corrected to cite local budget law generally, but the specific local provision that requires appropriations to stay within revenues was not identified. Source: https://www.law.cornell.edu/uscode/text/48/1423j
- **Suggested PR:** Cite the specific section of 5 GCA Chapter 4 (or the annual budget act) that imposes the balanced-budget rule, or drop the claim.

### 4. Retrofit exemption has no identified review to exempt from, and is in the Office of Technology article

- **Severity:** substantive
- **Where:** Bill III, Section 3 (new 5 GCA § 12.115)
- **Problem:** The section exempts interior installation work from "supplementary territorial administrative and environmental reviews under Division 2 of Title 10". Division 2 (Environmental Health) covers sanitation, GEPA, water and air pollution, pesticides and solid waste; none is an obvious review for installing servers in an existing room. Building permits are issued by the Department of Public Works under a different title. An exemption placed among the Office of Technology's organic provisions is also hard to find. Source: https://col.guamcourts.gov/sites/default/files/10gc_TOC.pdf
- **Suggested PR:** Name the permit actually at issue (probably a building or electrical permit) and amend that statute, or delete Section 3.

### 5. Surplus disposal already has a statutory home

- **Severity:** minor
- **Where:** Bill III, Section 2 (new § 5405); draft order item 2
- **Problem:** 5 GCA Chapter 5, Article 8 (§§ 5401-5404) already governs supply management and surplus disposition by the Chief Procurement Officer. The text of those sections could not be opened, so it is unknown whether a transfer-before-sale rule already exists. Guam Community College and the University of Guam have their own procurement authority, which the "whenever an ... institution retires" duty would also bind.
- **Suggested PR:** Read §§ 5401-5404 and redraft § 5405 as an addition to the existing disposal sequence, stating whether autonomous agencies are covered.

## Verified

- Organic Act § 11, 48 U.S.C. § 1423a: debt limit of 10% of aggregate tax valuation of property - confirmed. Source: https://www.law.cornell.edu/uscode/text/48/1423a
- 5 GCA Chapter 1, Article 3 (Bureau of Budget and Management Research); Chapter 4 (Program Budgeting and Financial Management); Chapter 5 (Guam Procurement Law); Chapter 9 (Administrative Adjudication Law); Chapter 40 (Mayors of Guam) - confirmed. Source: https://col.guamcourts.gov/sites/default/files/05gc_TOC_Q.pdf
- 10 GCA Chapter 2 (Division of Public Welfare; Medically Indigent Program at §§ 2901-2920); Chapter 12 (Medical Practices; Physicians Practice Act at §§ 12201-12231); Division 2 containing Chapter 45 (GEPA), 47 (Water Pollution Control), 49 (Air Pollution Control) and 51 (Solid Waste); Chapter 72 (Guam Fire Department) - confirmed. Source: https://col.guamcourts.gov/sites/default/files/10gc_TOC.pdf
- 15-member unicameral legislature - confirmed. Source: https://en.wikipedia.org/wiki/38th_Guam_Legislature (secondary)

## Not verified

- Section text of any GCA provision: the Compiler of Laws chapter PDFs could not be opened by the fetch tool, so only the tables of contents were read. Every new section number should be re-checked against the chapter text.
- 48 U.S.C. § 1422 as the Governor's executive-order authority and "64 Stat. 384" - not opened.
- 12 GCA Chapters 8 and 14 (GPA, GWA) and the Consolidated Commission on Utilities chapter; 21 GCA (land management, Chamorro Land Trust); 17 GCA Chapters 16 (UOG) and 30 (GCC) - not opened.
- The enacting clause "BE IT ENACTED BY THE PEOPLE OF GUAM" and the "(COR)" bill suffix - consistent with 38th Legislature bills seen in search results, not checked against the standing rules.
- The statement in the strategy section that each bill needs a public hearing and a fiscal note before floor action - from general knowledge of Title 2 GCA, not opened.
- Office of Finance and Budget as the legislature's fiscal office; the names Northern and Southern Region Community Health Centers; "19 villages"; the Guam Medical Association and Guam Contractors Association - not checked.
- Result of the November 3, 2026 election and the organisation of the 39th Legislature - not checked by design.
