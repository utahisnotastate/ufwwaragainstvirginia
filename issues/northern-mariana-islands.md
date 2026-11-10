# Northern Mariana Islands: validation notes

Checked: 2026-11-10 · File: [legislation/northern-mariana-islands.md](../legislation/northern-mariana-islands.md)

## Corrections applied

- **Bill headers, enacting clauses, memo, fiscal analysis, short titles**: "Twenty-Fourth / Twenty-Fifth ... Regular Session, 2026", "Bill No. 24-____ / 25-____" and "Act of 2026" -> "Twenty-Fifth ... First Regular Session, 2027", "Bill No. 25-____" and "Act of 2027". The 24th Legislature was inaugurated January 13, 2025; the legislature organises on the second Monday of January after each general election (N.M.I. Const. art. II, § 13). Sources: https://www.mvariety.com/?p=17503 and https://cnmilaw.gov/legacy/page/cons.php
- **Context bullet 1, memo, fiscal analysis**: balanced budget attributed to "Covenant § 503" and "art. X, § 3" -> "art. III, § 9(a)". Article X, § 3 is "Public Debt Authorization"; the balanced-budget rule is in Article III, § 9(a). The Covenant citation was removed. Source: https://cnmilaw.gov/legacy/page/cons.php
- **Context bullet 2, pillar 2, Bill II title, Sec. 2, cross-reference, table**: CHCC cited as "3 CMC § 2801 et seq." in "Division 2, Chapter 8", new "§ 2838" -> "3 CMC § 2821 et seq." in "Division 2, Chapter 9", new "§ 2840". Chapter 8 is "Utility Assistance"; the CHCC chapter runs §§ 2821-2839 and § 2838 is "Duties and Responsibilities of the Health Network Program". Sources: https://cnmilaw.gov/commonwealth-code/2717 and https://cnmilaw.gov/commonwealth-code/3008
- **Bill I, Sec. 3 and table**: new "§ 2219" -> "§ 2237". § 2219 is "Application for Licensure"; Article 1 of the licensing chapter ends at § 2236 and the repealed Article 2 begins at § 2241. Sources: https://cnmilaw.gov/commonwealth-code/2804 and https://cnmilaw.gov/commonwealth-code/2841
- **Context bullet 5, pillar 1, Bill I title, Sec. 4 and table**: Board of Professional Licensing cited as "1 CMC § 2481 et seq." with new "§ 2489" in "1 CMC Division 2, Chapter 13" -> "4 CMC § 3101 et seq." with new "§ 3113" in "4 CMC Division 3, Chapter 1". 1 CMC Division 2, Chapter 13 is the Department of Lands and Natural Resources; the Board's chapter runs §§ 3101-3112. Sources: https://cnmilaw.gov/commonwealth-code/3689 and https://cnmilaw.gov/commonwealth-code/161
- **Context bullet 3, pillar 1, Bill I Sec. 2(c)(4), table**: DFEMS cited as "1 CMC § 2581 et seq." -> "1 CMC § 28001 et seq.". Source: https://cnmilaw.gov/commonwealth-code/621
- **Pillar 3, Bill III title, Sec. 2, Sec. 3 cross-reference, table**: new "§ 2556" in "1 CMC Division 2, Chapter 12" -> new "§ 25104" in "Chapter 11, Article 6 (Disposition of CNMI Government Property)". Chapter 12 is the Department of Public Health and Environmental Services; § 2556 is "Department of Finance: Bonding"; the existing property-disposition article runs §§ 25101-25103. Sources: https://cnmilaw.gov/commonwealth-code/432 and https://cnmilaw.gov/commonwealth-code/464
- **Table rows for Bill II Sec. 3 and Bill III Sec. 3**: code targets "3 CMC Div. 2 (Medicaid)" and "1 CMC § 2556 (new)" -> "Uncodified", because those bill sections do not amend the code.
- **Context bullet 4 and fiscal analysis part II**: the assertion that the Constitution bars unfunded mandates on mayors was reworded; Article VI sets out mayoral duties but contains no such rule. Source: https://cnmilaw.gov/legacy/page/cons.php
- **Draft order**: "Executive Order No. 2026-XX" and "3rd day of November, 2026" -> 2027 with blank date.
- **Strategy section**: committee names replaced with jurisdiction descriptions (not confirmed, and the 25th Legislature has not organised).
- **Throughout**: removed "engineered to clear ... without committee delays or floor friction", "100% voluntary ... completely precluding opposition", "certified Department of Finance/LFA" statements, "Preempts ... litigation", "aligns with ... CHCC clinical leadership", "without recorded division or contested debate"; fixed headings and numbering; removed stray private-use Unicode characters.

## Open issues (suggested pull requests)

### 1. The Commonwealth has no certificate-of-need or facility-licensing regime for Bill II to exempt from

- **Severity:** substantive
- **Where:** Bill II, Section 2; context bullet 2; pillar 2; draft order item 3
- **Problem:** No certificate-of-need chapter exists in 3 CMC Division 2. Chapter 4 ("Health Care Facilities") contains only § 2411 (Commonwealth Health Center) and § 2412 (fees). The clinics named are operated by CHCC itself or are federally funded health centers. The exemption "from separate institutional health facility licensing or certificate of need review" therefore appears to exempt the clinics from requirements that do not exist. Sources: https://cnmilaw.gov/commonwealth-code/2717 and https://cnmilaw.gov/commonwealth-code/2871
- **Suggested PR:** Delete "or certificate of need review" throughout. Identify any actual CHCC or Division of Public Health approval that applies; if none, replace Section 2 with a short authorization for CHCC clinics to deploy the equipment and keep the Medicaid section.

### 2. Bill I duplicates existing licensure by endorsement

- **Severity:** substantive
- **Where:** Bill I, Section 3 (new 3 CMC § 2237) and Section 4 (new 4 CMC § 3113)
- **Problem:** 3 CMC § 2216 is already "Licensure by Endorsement" and § 2218 covers temporary or limited licenses. The draft adds a parallel endorsement route with a 30-day deadline without amending or referring to § 2216. Section 4 for the Board of Professional Licensing has no background-check or discipline conditions, unlike Section 3, and does not address 4 CMC § 3109 (exceptions to license requirements). Sources: https://cnmilaw.gov/commonwealth-code/2804 and https://cnmilaw.gov/commonwealth-code/3689
- **Suggested PR:** Recast Section 3 as an amendment to § 2216 adding a processing deadline; give Section 4 the same conditions as Section 3; check 4 CMC Division 3, Chapter 2 ("Professional Licensing") for existing reciprocity language.

### 3. Bill III should build on the existing property-disposition article

- **Severity:** substantive
- **Where:** Bill III, Section 2 (new 1 CMC § 25104)
- **Problem:** 1 CMC §§ 25101-25103 already require inventory and auction of CNMI government property (§ 25102 "Inventory and Auction"). The draft program was written as if no statute existed and assigns the work to a "Division of Procurement and Supply", which is not named in the Department of Finance chapter's article list. A transfer-before-auction priority must be reconciled with § 25102. Source: https://cnmilaw.gov/commonwealth-code/464
- **Suggested PR:** Read § 25102 and draft the education priority as an amendment to it; confirm the current name and placement of the procurement office.

### 4. Bill II, Section 3 and Bill III, Section 3 are uncodified and vague

- **Severity:** minor
- **Where:** Bill II, Section 3; Bill III, Section 3
- **Problem:** Neither section is assigned to the code. Bill III, Section 3 exempts interior installation from "environmental and coastal review requirements under 2 CMC Division 3", but coastal resources management is cited elsewhere in the file at 2 CMC § 1501 et seq. (Division 1), and no specific permit is identified. No Medicaid chapter appears in 3 CMC Division 2, so the statutory basis of the "Commonwealth Medicaid Agency" was not found. Source: https://cnmilaw.gov/commonwealth-code/2717
- **Suggested PR:** Assign code sections, name the permit being waived (for example a coastal permit for minor interior work), and cite the authority establishing the Medicaid agency.

## Verified

- N.M.I. Const. art. X, § 1 (public purpose) and § 4 (debt limited to 10% of aggregate assessed valuation of real property); art. III, § 1 (executive power) and § 9(a) (balanced budget); art. VI (mayors) - confirmed. Source: https://cnmilaw.gov/legacy/page/cons.php
- 1 CMC Division 9, Chapter 1 is the Administrative Procedure Act, §§ 9101-9115, so § 9116 is free - confirmed. Source: https://cnmilaw.gov/commonwealth-code/1365
- 3 CMC Division 2, Chapter 2 is the Health Care Professions Licensing Board, beginning at § 2201 - confirmed. Source: https://cnmilaw.gov/commonwealth-code/2804
- 1 CMC Division 2 contains chapters for the Department of Finance (11), Lands and Natural Resources (13), Public Lands (14) and Fire and Emergency Medical Services (18) - confirmed. Source: https://cnmilaw.gov/commonwealth-code/161
- Department of Finance general sections begin at 1 CMC § 2551 - confirmed. Source: https://cnmilaw.gov/commonwealth-code/432

## Not verified

- 2 CMC § 3101 et seq. (environmental quality), 2 CMC § 1501 et seq. (coastal resources), 2 CMC Division 7, 4 CMC § 8111 et seq. (CUC), 1 CMC § 2651 (DLNR), 1 CMC § 2801 (DPL), 1 CMC § 5101 (mayors), 3 CMC § 1101 (PSS) and § 1301 (NMC) - the title trees were reached but these sections were not opened.
- 1 CMC § 20141 et seq. as the Medical Referral Program - not found in the parts of Title 1 that were opened.
- "NMIAC Title 70, Chapter 70-30.1" as the procurement regulations - not checked; the procurement regulations are commonly cited as NMIAC chapter 70-30.3, so this may be wrong.
- Public Law 16-51 as the CHCC enabling act, and Pub. L. 94-241 / 48 U.S.C. § 1801 note for the Covenant - not opened.
- Existence of a "Legislative Fiscal Analyst", the "Office of Information Technology" within the Office of the Governor, and the names Kagman Community Health Center, Rota Health Center, Tinian Health Center - not checked.
- Standing committee names in either house, bill-number format, and whether a default effective-date rule applies - not confirmed from the legislature's own site.
- The Law Revision Commission site carries a disclaimer that its content may be incomplete or out of date; new section numbers should be confirmed with the Commission.
