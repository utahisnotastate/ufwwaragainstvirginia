# Rhode Island: validation notes

Checked: 2026-11-10 · File: [legislation/rhode-island.md](../legislation/rhode-island.md)

## Corrections applied

- **Whole file (session label and dates)**: "January Session, A.D. 2026", "January 2026 Session", and July 1, 2026 effective dates (already past) -> January Session, A.D. 2027 and July 1, 2027. The executive order number and signing date are now blanks. Source: https://rilegislature.gov/riconstitution/Constitution/C06.aspx (art. VI, § 3, annual January sessions)
- **Context, fiscal analysis, section table (two-thirds rule)**: cited R.I. Const. art. VI, § 14 for the two-thirds vote on local or private appropriations -> art. VI, § 11. Section 14 is "General corporation laws." Source: https://rilegislature.gov/riconstitution/Constitution/C06.aspx
- **Context, memo (budget clause)**: said art. IX, § 15 requires a balanced budget -> § 15 (Governor prepares and presents the budget) and § 16 (limitation on state spending) are now both cited and described as such. Source: https://rilegislature.gov/riconstitution/Constitution/C09.aspx
- **Context (bonding chapter)**: "state bonding under Chapter 35-12" -> Chapter 35-8 (Bonded Indebtedness of State). Chapter 35-12 is the University of Rhode Island Research Corporation. The Revenue Estimating Conference cite (Chapter 35-16) was added. Source: http://webserver.rilegislature.gov/Statutes/TITLE35/INDEX.HTM
- **Context (state name)**: "State of Rhode Island and Providence Plantations" -> "State of Rhode Island" (name changed by constitutional amendment approved November 2020). Source: https://ballotpedia.org/Rhode_Island_Question_1,_Name_Change_Amendment_(2020)
- **Context, memo, Bill II (CON chapter name)**: "Determination of Need for New Health Care Equipment and New Institutional Health Services Act" -> chapter title spelled "Healthcare"; short title is "Health Care Certificate of Need Act of Rhode Island". Sources: http://webserver.rilegislature.gov/Statutes/TITLE23/23-15/INDEX.htm and http://webserver.rilegislature.gov/Statutes/TITLE23/23-15/23-15-1.htm
- **Context (hospital system)**: "Lifespan" -> "Brown University Health" (renamed 2024). Source: https://www.brownhealth.org/
- **Context (environmental statutes)**: placed the Freshwater Wetlands Act in Title 46 and called Chapter 23-23 the "Clean Air Act" -> Freshwater Wetlands Act is in Title 2, Chapter 1; Chapter 23-23 is "Air Pollution". Sources: http://webserver.rilegislature.gov/Statutes/TITLE2/2-1/INDEX.htm and http://webserver.rilegislature.gov/Statutes/TITLE23/INDEX.HTM
- **Context, fiscal analysis (mandates)**: said § 45-13-7 itself requires reimbursement "or an explicit disclaimer and waiver" -> §§ 45-13-7 through 45-13-9 (definition, reports, reimbursement). Source: http://webserver.rilegislature.gov/Statutes/TITLE45/45-13/INDEX.htm
- **Bill I § 2, section table**: new "Chapter 5-94" / § 5-94-1 -> Chapter 5-97 / § 5-97-1. Chapter 5-94 is the Facilitating Business Rapid Response to State Declared Disaster Act of 2024; the highest existing chapter is 5-96. Source: http://webserver.rilegislature.gov/Statutes/TITLE5/INDEX.HTM
- **Bill III § 2, section table**: new § 42-11-2.9 -> § 42-11-2.10. Section 42-11-2.9 is "Division of capital asset management and maintenance established." Source: http://webserver.rilegislature.gov/Statutes/TITLE42/42-11/INDEX.htm
- **Whole file (IT agency)**: "Division of Information Technology (DoIT)" under Chapter 42-11 -> "Division of Enterprise Technology Strategy and Services (ETSS)", § 42-11-2.8. Source: http://webserver.rilegislature.gov/Statutes/TITLE42/42-11/INDEX.htm
- **Fiscal analysis header**: "Office of the Legislative Fiscal Advisor / House Fiscal Advisory Staff" -> a neutral "format modeled on a State Budget Office fiscal note" line; under Chapter 22-12 fiscal notes are prepared by the state budget officer, and no "Office of the Legislative Fiscal Advisor" exists. Source: https://webserver.rilegislature.gov/Statutes/TITLE22/22-12/22-12-3.htm
- **Editorial**: removed the named Governor (salutation, executive-order preface) and the named CCRI president; removed stray private-use Unicode characters; fixed "bill II/III" and "SECTION IV: SECTION-by-SECTION" headings and numbered sections 4-7; softened "engineered to clear ... without ... debate", "eliminate resistance", and the consent-calendar strategy language.

## Open issues (suggested pull requests)

### 1. Bill II's CON exemption is probably unnecessary

- **Severity:** substantive
- **Where:** Bill II § 1 (new § 23-15-4.5); context bullet 2; executive order item 3
- **Problem:** Under § 23-15-2, "new healthcare equipment" is a single piece of equipment whose capital cost exceeds \$2,250,000 (CPI-adjusted), and the "healthcare facility" definition is a closed list (hospitals, nursing facilities, certain ambulatory surgery centers, etc.). Point-of-care screening devices in FQHCs do not appear to trigger review today. Subsection (c) also exempts the equipment from "freestanding ambulatory surgical facility licensing," which a screening device would never trigger. Source: http://webserver.rilegislature.gov/Statutes/TITLE23/23-15/23-15-2.htm
- **Suggested PR:** Either recast § 1 as a short clarifying sentence in § 23-15-2 (or drop it) and present Bill II as a Medicaid-coverage bill, or cite a specific RIDOH determination showing that review has actually been required for this equipment class. Confirm with RIDOH's CON regulations before filing.

### 2. Bill I's exclusion list does not match where the cited programs are codified

- **Severity:** substantive
- **Where:** Bill I § 1, subsection (c)
- **Problem:** The exclusions reach DEM permits only under "Title 46 or Chapter 23 of Title 23". Freshwater wetlands permits are under Title 2, Chapter 1, and hazardous waste facility permits are under Chapter 23-19.1 (not Title 46, as subsection (c)(3) says). The State Fire Marshal and the Fire Safety Code Board of Appeal and Review are in Chapters 23-28.2 and 23-28.3, and the State Building Code is Chapter 23-27.3; the bill cites only 23-28.1. Sources: http://webserver.rilegislature.gov/Statutes/TITLE23/INDEX.HTM, http://webserver.rilegislature.gov/Statutes/TITLE2/2-1/INDEX.htm
- **Suggested PR:** Redraft subsection (c) to exclude "any permit issued by the Department of Environmental Management or the Coastal Resources Management Council" by agency rather than by title, and cite Chapters 23-27.3 and 23-28.1 through 23-28.3 for building and fire review.

### 3. New § 42-35-2.14 sits among the rulemaking sections

- **Severity:** minor
- **Where:** Bill I § 1
- **Problem:** §§ 42-35-2.1 through 2.12 all concern rulemaking; licensing is § 42-35-14, and § 42-35-3.5 already addresses simultaneous regulatory, licensing, and permitting processes. The number 2.14 is unoccupied (it skips 2.13) but is in the wrong neighborhood. Source: http://webserver.rilegislature.gov/Statutes/TITLE42/42-35/INDEX.htm
- **Suggested PR:** Renumber as § 42-35-14.1 (unoccupied) and add a cross-reference to § 42-35-3.5; update the section table.

### 4. Two-thirds vote question for transfers to municipalities

- **Severity:** substantive
- **Where:** Bill III § 1(c)(4); fiscal analysis part II; context bullet 1
- **Problem:** The draft asserts that an ordinary majority suffices because transfers are between public bodies. Art. VI, § 11 applies to bills appropriating public "money or property for local or private purposes"; a free transfer of state property to municipal police, fire, and water agencies is arguably a local purpose. The draft cites no authority. Source: https://rilegislature.gov/riconstitution/Constitution/C06.aspx
- **Suggested PR:** Have counsel review; either soften the fiscal analysis to say the question is open, or plan for a two-thirds vote.

### 5. Bill II skips section numbers in Chapter 40-8

- **Severity:** minor
- **Where:** Bill II § 2 (new § 40-8-35)
- **Problem:** The last existing section is § 40-8-32; the draft skips 33 and 34. Source: http://webserver.rilegislature.gov/Statutes/TITLE40/40-8/INDEX.htm
- **Suggested PR:** Renumber to § 40-8-33 unless a pending bill claims it.

### 6. Reciprocity chapter does not coordinate with existing recognition chapters and compacts

- **Severity:** minor
- **Where:** Bill I § 2 (new Chapter 5-97)
- **Problem:** Title 5 already has Chapter 5-87 (Service Member Licensure), 5-88 (Military Member and Spouse License Issuance), 5-91 (Interstate Medical Licensure Compact), and 5-96 (Occupational Therapy Licensure Compact). The new chapter says "notwithstanding any other provision of law" without saying how it interacts with them, and many health boards sit in RIDOH rather than DBR. Source: http://webserver.rilegislature.gov/Statutes/TITLE5/INDEX.HTM
- **Suggested PR:** Add a subsection stating that the chapter supplements, and does not displace, Chapters 5-87, 5-88 and any licensure compact, and name the Department of Health alongside DBR.

## Verified

- R.I. Const. art. VI, § 16 (state debt over \$50,000 requires consent of the people) - confirmed. Source: https://rilegislature.gov/riconstitution/Constitution/C06.aspx
- R.I. Const. art. IX, § 1 (chief executive power vested in the Governor) - confirmed. Source: https://rilegislature.gov/riconstitution/Constitution/C09.aspx
- Chapter 42-35 "Administrative Procedures"; § 42-35-2.14 unoccupied - confirmed. Source: http://webserver.rilegislature.gov/Statutes/TITLE42/42-35/INDEX.htm
- Chapter 23-15; § 23-15-4.5 unoccupied (existing 4.1, 4.2, 4.4); Health Services Council at § 23-15-7 - confirmed. Source: http://webserver.rilegislature.gov/Statutes/TITLE23/23-15/INDEX.htm
- Chapter 37-2 "State Purchases"; § 37-2-45 "Supply disposition process" governs surplus disposal; § 37-2-45.1 unoccupied - confirmed. Sources: http://webserver.rilegislature.gov/Statutes/TITLE37/37-2/INDEX.htm, http://webserver.rilegislature.gov/Statutes/TITLE37/37-2/37-2-45.htm
- Chapter 40-8 "Medical Assistance"; § 40-8-35 unoccupied - confirmed. Source: http://webserver.rilegislature.gov/Statutes/TITLE40/40-8/INDEX.htm
- Chapter 23-17 "Licensing of Healthcare Facilities"; Chapter 23-28.1 "Fire Safety Code - General Provisions" - confirmed. Source: http://webserver.rilegislature.gov/Statutes/TITLE23/INDEX.HTM
- Chapters 16-33.1 (Community College of Rhode Island), 16-32 (URI), 16-33 (RIC) - confirmed. Source: http://webserver.rilegislature.gov/Statutes/TITLE16/INDEX.HTM
- Senate Committee on Commerce, Senate Committee on Health and Human Services, House Committee on Corporations exist - confirmed. Source: https://ballotpedia.org/2026_Rhode_Island_legislative_session

## Not verified

- Whether Rhode Island has enacted a general (non-military) universal license recognition law - bills were introduced ("Freedom to Travel and Work Act", 2024 H 7608), but enactment could not be confirmed either way; check before filing Bill I § 2.
- House Committee on Health and Human Services and the two Finance committees - names not confirmed against the General Assembly's own committee list.
- "organized ambulatory health clinic licensed under Chapter 17" - the exact licensure category name in § 23-17-2 was not checked.
- Governor's office room number (State House Room 115) and the list of named FQHCs - not checked.
- CCRI campus count and names; Rhode Island Department of Attorney General as the fingerprint-check channel; existence of consent calendars in both chambers - not checked against primary sources.
- Chapter 5-37 as the Board of Medical Licensure and Discipline chapter and Chapter 46-23 as the CRMC chapter - not individually fetched.
