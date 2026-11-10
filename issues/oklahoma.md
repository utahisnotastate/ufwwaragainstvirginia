# Oklahoma: validation notes

Checked: 2026-11-10 · File: [legislation/oklahoma.md](../legislation/oklahoma.md)

## Corrections applied

- **Bill I § 2, section table**: new "Section 4001 of Title 59" -> "Section 4150.2 of Title 59". 59 O.S. § 4001 already exists ("No Action Against License for Participating in Execution of Judgment of Death"); § 4150.2 is unassigned and follows the Universal Licensing Recognition Act (§§ 4150, 4150.1). Source: https://www.oscn.net/applications/oscn/index.asp?ftdb=STOKST59&level=1
- **Bill III § 1 and § 2 cross-reference, section table**: new "Section 62.9 of Title 74" -> "Section 62.10 of Title 74". 74 O.S. § 62.9 already exists ("OSBI Purchasing Equipment and Providing Training"). Source: https://www.oscn.net/applications/oscn/index.asp?ftdb=STOKST74&level=1
- **Bill II § 2, section table**: new "Section 5009.6 of Title 63" -> "Section 5009.9 of Title 63". § 5009.6 is in use ("Feasibility of State Plan for Diabetes Self-Management Training"), as are 5009.7 and 5009.8. Source: https://www.oscn.net/applications/oscn/index.asp?ftdb=STOKST63&level=1
- **All bill headings, memo, fiscal analysis**: "2nd Session of the 60th Legislature (2026)" / "60th Oklahoma Legislature" -> "1st Session of the 61st Legislature (2027)" / "61st".
- **Bills I and II, effective date**: "November 1, 2026" (past) -> "November 1, 2027".
- **Context (CON bullet)**: CON "for nursing homes and psychiatric facilities under 63 O.S. § 1-851 et seq." -> long-term care only, under the Long-Term Care Certificate of Need Act, 63 O.S. § 1-850 et seq.; the psychiatric and chemical dependency CON sections (§ 1-880.1 et seq.) are shown as repealed. Source: https://www.oscn.net/applications/oscn/index.asp?ftdb=STOKST63&level=1
- **Fiscal analysis part III**: citation "62 O.S. § 41.5" removed. That section was renumbered as 62 O.S. § 34.11 in 2009 and is not a local-mandate statute; the unsupported "Legal Standard" sentence about LSB fiscal notes was removed with it. Source: https://www.oscn.net/applications/oscn/index.asp?ftdb=STOKST62&level=1
- **Context, Bill III § 1(C)(3), fiscal analysis**: "Bacone College" removed from the list of accredited tribal colleges; the Higher Learning Commission withdrew its accreditation effective July 17, 2024. Source: https://www.hlcommission.org/?p=6604
- **Context**: CareerTech "58 campuses" -> "62 campuses". Source: https://oklahoma.gov/careertech/technology-centers.html
- **Memo**: "Title 75 O.S. (Administrative Procedures Act)" -> "75 O.S. § 250 et seq." (Title 75 is "Statutes and Reports"; the APA begins at § 250). Source: https://www.oscn.net/applications/oscn/index.asp?ftdb=STOKST75&level=1
- **Strategy (committees)**: "Senate Business and Commerce Committee" -> "Senate Business and Insurance Committee"; "House Business and Commerce Committee" -> "House Business Committee". Sources: https://www.okhouse.gov/committees (House); Senate name from 2026 committee reports, e.g. https://app.azure.legiplex.com/ok/legislature/2026/2026-r/bills/hb3048/actions
- **Strategy**: "Oklahoma Petroleum Alliance (The Alliance)" -> "The Petroleum Alliance of Oklahoma".
- **Context / fiscal header**: claim that OMES and the "Legislative Service Bureau" issue "an immediate adverse fiscal note" removed; LSB/OMES letterhead removed from the unofficial fiscal analysis (neither was confirmed as the author of legislative fiscal notes).
- **Context (SQ 640)**: "new taxes, tax rate increases, or expanded fee structures" -> "any bill intended to raise revenue" (the constitutional text; fees are not automatically revenue bills).
- **Bill III title and heading, Bill II title, memo, order**: "SOVEREIGN" removed from the program name ("Oklahoma Sovereign CareerTech ...") and from "sovereign tribal ..." phrases used as a modifier; the program name is now consistent with the body of Bill III.
- **Memo, executive order**: "Top Ten State" slogan removed; "J. [NAME]" (residue of an officeholder's initial) -> "[NAME]"; order number and date blanked.
- **Tone**: "engineered to clear ... without procedural delays or contested floor debate", "bypassing", "Preempts energy and industrial litigation", "aligns with the Oklahoma State Medical Association", "Governor's Floor Leaders", "Consent Dockets ... without recorded division" replaced with measured wording.

## Open issues (suggested pull requests)

### 1. Bill titles recite amendments that the bills do not make

- **Severity:** blocking
- **Where:** Titles of Bills I, II and III
- **Problem:** Each title says it is "AMENDING" an existing section (75 O.S. § 314; 59 O.S. § 4000.1; 63 O.S. §§ 1-702 and 5009; 74 O.S. § 62.1; 62 O.S. § 34.11.1), but every operative section is "NEW LAW" and no existing section is set out and amended. 59 O.S. § 4000.1 is about initial determinations on criminal history, not reciprocity. Oklahoma titles must accurately describe the bill's contents.
- **Suggested PR:** Rewrite each title to describe only new law ("... CREATING ...; PROVIDING FOR CODIFICATION; ..."), or convert the sections into true amendatory sections with the existing text shown.

### 2. Oklahoma already has a Universal Licensing Recognition Act

- **Severity:** substantive
- **Where:** Bill I § 2; context bullet 4; memo pillar 1
- **Problem:** 59 O.S. §§ 4150-4150.1 (Laws 2021) already provide license recognition for applicants who move to Oklahoma with a substantially similar out-of-state license held in good standing for at least one year, with residency proof, discipline and compact carve-outs, and no fixed processing deadline. The Military Service Occupation, Education and Credentialing Act (59 O.S. § 4100 et seq.) covers military members and spouses. The draft creates a parallel pathway "notwithstanding any other provision of law" without amending or mentioning either. Source: https://www.oscn.net/applications/oscn/DeliverDocument.asp?CiteID=489987
- **Suggested PR:** Redraft Section 2 as an amendment to 59 O.S. § 4150.1 adding the 30-day decision deadline (and any intended loosening of the one-year and residency conditions), and describe the existing Act in the context section and memo.

### 3. Remaining numbering collisions

- **Severity:** minor
- **Where:** Bill II § 1 ("Section 1-702B of Title 63"); Bill III § 2 ("Section 34.35 of Title 62")
- **Problem:** 63 O.S. § 1-702b exists as a repealed section, and § 1-702a through § 1-702g are all taken. 62 O.S. § 34.35 exists ("State Agencies to Furnish Requested Information") in the budget sections of Title 62. The codification clauses say "unless there is created a duplication in numbering", so these are not fatal, but the cross-references in Bill II § 2, the memo, the table and the executive order all rely on "1-702B". Sources: https://www.oscn.net/applications/oscn/index.asp?ftdb=STOKST63&level=1 and https://www.oscn.net/applications/oscn/index.asp?ftdb=STOKST62&level=1
- **Suggested PR:** Choose unassigned numbers (for example 63 O.S. § 1-702h, and a number adjacent to the information technology sections at 62 O.S. § 34.11.1 et seq. or, better, a second new section in Title 74 after § 62.10) and update every cross-reference.

### 4. Facility-licensing exemption may be unnecessary

- **Severity:** substantive
- **Where:** Bill II § 1; context bullet 2; executive order paragraph 3
- **Problem:** Oklahoma's remaining CON program covers only long-term care. Article 7 of Title 63 (§ 1-701 et seq.) licenses hospitals; no provision was found that requires a clinic to obtain "hospital outpatient facility licensure", "specialized clinical laboratory licensure" or "ambulatory surgical center classification" because it uses a non-invasive screening device. The draft does not identify the requirement it is exempting from. Source: https://www.oscn.net/applications/oscn/index.asp?ftdb=STOKST63&level=1
- **Suggested PR:** Identify the specific statute or OSDH rule that would otherwise apply and cite it, or reduce Section 1 to a definition supporting the SoonerCare coverage section.

### 5. Surplus Property Act scope and administering division

- **Severity:** substantive
- **Where:** Bill III § 1; context bullet 5; memo pillar 3; executive order paragraph 2
- **Problem:** Under 74 O.S. § 62.3, the Oklahoma Surplus Property Act already makes surplus property available to state agencies, political subdivisions, school districts and nonprofits, and it "shall not apply to institutions of higher education". Bill III places duties on "public postsecondary educational institution[s]" inside that Act without changing the exclusion. The draft also assigns the program to the "Central Purchasing Division"; the statute refers only to the Office of Management and Enterprise Services, and the division that runs state surplus was not confirmed. A separate statute, 62 O.S. § 41.5a-4, already governs destruction or disposal of electronic storage media. Source: https://www.oscn.net/applications/oscn/DeliverDocument.asp?CiteID=101129
- **Suggested PR:** Assign the program to "the Office of Management and Enterprise Services" without naming a division, reconcile the higher-education exclusion in § 62.3(D), and cross-reference 62 O.S. § 41.5a-4 for media sanitization.

### 6. Emergency clause on Bill III

- **Severity:** minor
- **Where:** Bill III § 3
- **Problem:** Bill III declares an emergency while Bills I and II use November 1 effective dates. An emergency clause requires a two-thirds vote of each house; the draft gives no reason this bill needs immediate effect.
- **Suggested PR:** Replace the emergency clause with "This act shall become effective November 1, 2027", or explain the need in the memo.

## Verified

- 75 O.S. § 314 ("Issuance or Denial of New License ...") and § 314.1 exist; § 314.2 is unassigned - confirmed. Source: https://www.oscn.net/applications/oscn/index.asp?ftdb=STOKST75&level=1
- 74 O.S. § 62.1 et seq. is the Oklahoma Surplus Property Act - confirmed. Source: https://www.oscn.net/applications/oscn/index.asp?ftdb=STOKST74&level=1
- 74 O.S. § 324.1 et seq. covers the State Fire Marshal Commission and Fire Marshal - confirmed. Source: https://www.oscn.net/applications/oscn/index.asp?ftdb=STOKST74&level=1
- 62 O.S. § 34.11.1 is "Chief Information Officer" - confirmed. Source: https://www.oscn.net/applications/oscn/index.asp?ftdb=STOKST62&level=1
- 63 O.S. § 1-701 et seq. (hospital licensing) and § 5009 ("Administration of Oklahoma Medicaid Program") exist - confirmed. Source: https://www.oscn.net/applications/oscn/index.asp?ftdb=STOKST63&level=1
- House committees "Public Health" and "Appropriations and Budget" - confirmed. Source: https://www.okhouse.gov/committees
- CareerTech has 29 technology center districts - confirmed. Source: https://oklahoma.gov/careertech/technology-centers.html

## Not verified

- Okla. Const. art. V, § 33 (three-fourths vote for revenue bills), art. X, § 23 (95% of certified estimate), art. X, §§ 23-25, art. VI, § 2, and the session calendar (first Monday in February to last Friday in May) - believed correct; constitutional text not fetched.
- "Oklahoma repealed its broad Certificate of Need ... for general acute-care hospitals in 1989" - year not confirmed.
- Senate committee names "Health and Human Services" and "Appropriations" - the official Senate committee page could not be retrieved.
- Whether any Oklahoma statute or legislative rule requires a local-government fiscal note (the draft's former citation was wrong and no replacement was found).
- Names of tribal health systems (Cherokee Nation Health Services, Choctaw Nation Health Services, Chickasaw Nation Medical Center, "Muscogee Creek Nation Health Division"), the Inter-Tribal Council name, and association names - not checked.
- 59 O.S. § 480 et seq., § 620 et seq., § 1000.1 et seq., 70 O.S. § 3201 et seq. - not individually checked.
- Titles 17, 52, 27A and 2 as the correct homes for the excluded Corporation Commission, DEQ and agriculture permits - not checked.
- Whether Oklahoma executive orders are attested by the Secretary of State.
