# District of Columbia: validation notes

Checked: 2026-11-10 · File: [legislation/district-of-columbia.md](../legislation/district-of-columbia.md)

## Corrections applied

- **Bills I-III headers, fiscal analysis, short titles**: "Council Period 26" and "Act of 2026" -> "Council Period 27" and "Act of 2027". Council Period 26 ends on January 1, 2027; unfinished bills lapse and must be reintroduced. Source: https://dccouncil.gov/wp-content/uploads/2026/02/Organizational-Chart-CP-26.pdf (period label); Council periods run two years from January 2 of odd-numbered years.
- **Bills I-III introduction line, strategy section**: named Council Chairman removed -> "Chairman [NAME]" / "the Chairman". Named UDC president removed. Editorial rule (no named officeholders).
- **Bill I, Sec. 3 and table**: new HORA "section 522" / "§ 3-1205.22" -> "section 526" / "§ 3-1205.26". § 3-1205.22 is already "Criminal background check"; the subchapter currently ends at § 3-1205.25. Source: https://code.dccouncil.gov/us/dc/council/code/titles/3/chapters/12/subchapters/V
- **Bill II, Sec. 2, Sec. 3 cross-reference and table**: new subsection "(b-2)" of § 44-407 -> "(b-3)". Subsection (b-2) already exists (United Medical Center ownership-change exemption). Source: https://code.dccouncil.gov/us/dc/council/code/sections/44-407
- **Bill II, Sec. 3; pillar 2**: "Chapter 7B of Title 7" -> "Chapter 7D of Title 7". The Department of Health Care Finance is Chapter 7D (§ 7-771.01 et seq.). Source: https://code.dccouncil.gov/us/dc/council/code/titles/7/chapters/7D
- **Bill III, Sec. 2, Sec. 3 cross-reference and table**: new PPRA "section 805" / "§ 2-358.05" -> "section 806" / "§ 2-358.06". § 2-358.05 is already "Surplus Property Sales Fund". Source: https://code.dccouncil.gov/us/dc/council/code/titles/2/chapters/3A/subchapters/VIII
- **Bill III, Sec. 3 and table**: new "paragraph (7)" of § 1-1403 -> "paragraph (14)". The section already has paragraphs (1) through (13). Source: https://code.dccouncil.gov/us/dc/council/code/sections/1-1403
- **Pillar 3**: PPRA Title VIII described as "Property Disposition" -> "Supply Management" (the actual subchapter title). Source: same PPRA link.
- **Context bullet 1, fiscal analysis**: "Home Rule Act 12% debt cap (D.C. Code § 1-206.03(b))" -> the Home Rule Act limit is 17% of District revenues (§ 1-206.03(b)); the 12% cap is a separate local statute (§ 47-335.02). Both are now cited. Sources: https://code.dccouncil.gov/us/dc/council/code/sections/1-206.03 and https://code.dccouncil.gov/us/dc/council/code/sections/47-335.02
- **Mayor's Order**: "constitutional executive authority" -> authority under section 422 of the Home Rule Act (the District has no constitution); order number "2026-XXX" -> "2027-XXX"; attestation "Secretary of the District of Columbia" -> "Secretary of State of the District of Columbia" (current title of the office). Source: https://dccouncil.gov/wp-content/uploads/2025/02/OS-2025-Secretary-Performance-Testimony.pdf. Added the DRAFT banner to the order block.
- **Strategy section**: "Committee on Business and Economic Development" and "Committee on Facilities and Procurement" replaced with jurisdiction-based descriptions. The former was eliminated by Council resolution in January 2026 and the latter is not a Council Period 26 committee; Period 27 committees will be set in January 2027. Source: https://chairmanmendelson.com/wp-content/uploads/2026/01/1.20.26-Rules-Jurisdiction-Approval.pdf
- **Strategy section**: "Community Health Center Network" (not a real organization name) -> "Community health centers (for example ...)".
- **Throughout**: removed "engineered to clear the Council without committee friction or contested debate", "pass by unanimous voice vote", "Preempts regulatory litigation", "without federal interference", and the claim that the bill "aligns with" the Medical Society; fixed headings and numbering; removed stray private-use Unicode characters left by the Word conversion.

## Open issues (suggested pull requests)

### 1. FQHCs are already outside the certificate-of-need law

- **Severity:** substantive
- **Where:** Bill II, Sec. 2; context bullet 2; Mayor's Order item 3
- **Problem:** D.C. Code § 44-401(10) excludes federally qualified health centers (and FQHC look-alikes) from the definition of "health care facility", and the "major medical equipment" thresholds start at \$350,000 for a single piece of equipment (\$2 million for non-hospital facilities) with a \$5 million capital expenditure threshold. Low-cost point-of-care screening devices at an FQHC do not appear to trigger CON review at all, so the exemption is largely unnecessary for the bill's lead example. Source: https://code.dccouncil.gov/us/dc/council/code/sections/44-401
- **Suggested PR:** Rewrite the context paragraph to say what the current law already excludes, and narrow Sec. 2 to the settings where a CON could actually be required (for example a non-FQHC clinic adding a new "health service"), or drop Sec. 2 and keep only the Medicaid section. Note that every exemption in § 44-407 still requires a letter of notice to SHPDA under subsection (a).

### 2. Bill I's reciprocity section overlaps existing HORA § 3-1205.07 and does not reach non-health trades

- **Severity:** substantive
- **Where:** Bill I, Sec. 3; context bullet 4; table row "Bill I: Sec. 3"
- **Problem:** HORA already requires boards to license by reciprocity an applicant in good standing from a state with substantially equivalent requirements, and permits licensure by endorsement (D.C. Code § 3-1205.07, last amended by D.C. Law 25-191 in 2024). The draft adds a 30-day deadline but does not say how it interacts with § 3-1205.07 or with the mandatory criminal background check in § 3-1205.22. Separately, the memo, table, and strategy text say the bill covers "skilled trade, engineering, technical" licensees regulated by DLCP, but Sec. 3 amends only HORA, which governs health occupations. Sources: https://code.dccouncil.gov/us/dc/council/code/sections/3-1205.07 and https://code.dccouncil.gov/us/dc/council/code/titles/3/chapters/12/subchapters/V
- **Suggested PR:** Redraft Sec. 3 as an amendment to § 3-1205.07 that adds a processing deadline, and either add a parallel amendment to the non-health occupations law (D.C. Code Title 47, Chapter 28) or delete the claims about trades and engineers from the memo and table.

### 3. Bill II, Sec. 3 and Bill III, Sec. 3 do not follow District amendment conventions

- **Severity:** blocking
- **Where:** Bill II, Sec. 3 ("Chapter 7D of Title 7 of the District of Columbia Official Code is amended by adding a new section 7-771.18"); Bill III, Sec. 3 (new paragraph in § 1-1403)
- **Problem:** District bills amend the underlying act by its section numbers, not unenacted Code titles; Bill II should amend the Department of Health Care Finance Establishment Act of 2007 (law number to be confirmed). The Code number "7-771.18" also skips from the current last section, § 7-771.11. In Bill III, § 1-1403 is a list of functions that the Office of the Chief Technology Officer "shall" perform; a free-standing environmental-review exemption cannot be added as a paragraph of that list. Environmental Policy Act exemptions live in D.C. Code § 8-109.06, which contains no interior-renovation exemption today. Sources: https://code.dccouncil.gov/us/dc/council/code/titles/7/chapters/7D , https://code.dccouncil.gov/us/dc/council/code/sections/1-1403 , https://code.dccouncil.gov/us/dc/council/code/sections/8-109.06
- **Suggested PR:** Recast Bill II, Sec. 3 as "The Department of Health Care Finance Establishment Act of 2007 ... is amended by adding a new section ___" (number to be confirmed with the Council's Office of the General Counsel). Move the Bill III exemption to a new paragraph of section 7(a) of the Environmental Policy Act (§ 8-109.06(a)), or delete it if interior equipment installation is not a "major action" in the first place.

### 4. Bill III assigns surplus property to the wrong agency and overlaps existing law

- **Severity:** substantive
- **Where:** Bill III, Sec. 2; Mayor's Order item 2; context bullet 5
- **Problem:** Under D.C. Code § 2-358.02 surplus goods are disposed of by the Chief Procurement Officer (Office of Contracting and Procurement), not the Department of General Services. That section already requires transfer within the agency and then between agencies before auction, and already requires the Chief Technology Officer to certify that IT assets are sanitized before sale or transfer. Public charter schools are nonprofit corporations, not District agencies, so they sit in the post-auction "tax-exempt organization" tier today. Source: https://code.dccouncil.gov/us/dc/council/code/sections/2-358.02
- **Suggested PR:** Make the Chief Procurement Officer the administering official, draft the program as an amendment to § 2-358.02 that inserts an education priority (UDC, DCPS, charter LEAs) ahead of auction, and remove the duplicate sanitization language.

### 5. Deemed approval is placed in the Administrative Procedure Act without a contested-case hook

- **Severity:** minor
- **Where:** Bill I, Sec. 2 ("new section 113"; table cites § 2-513)
- **Problem:** Title I of the D.C. APA runs from section 101 to section 111 (§ 2-501 to § 2-511, the last repealed), so the next free section is 112 (§ 2-512), not 113. The exclusion for public space permits cites "Title 9" of the Code; Title 9 is "Transportation Systems" and public space rental and use is in Title 10, Chapter 11, with DDOT's permitting authority in its establishment act. Sources: https://code.dccouncil.gov/us/dc/council/code/titles/2/chapters/5/subchapters/I , https://code.dccouncil.gov/us/dc/council/code/titles/9 , https://code.dccouncil.gov/us/dc/council/code/titles/10/chapters/11
- **Suggested PR:** Renumber to section 112 after confirming with the Code office, and replace the "Title 9" reference with the specific public-space statutes and 24 DCMR.

### 6. Mayor's Order cannot create a CON exemption by guidance

- **Severity:** substantive
- **Where:** Companion Mayor's Order, item 3
- **Problem:** Exemptions from CON review are fixed by statute (§ 44-407) and SHPDA rules; an order directing "guidance" that a class of equipment is exempt has no effect beyond restating existing law. Item 2 directs DGS to halt surplus sales that § 2-358.02 assigns to the Chief Procurement Officer. Sources as in issues 1 and 4.
- **Suggested PR:** Limit item 3 to directing SHPDA to publish a plain-language statement of when point-of-care screening equipment does and does not require CON review under current law; redirect item 2 to OCP.

## Verified

- Home Rule Act § 603(b), D.C. Code § 1-206.03(b) (17% debt-service limit) - confirmed. Source: https://code.dccouncil.gov/us/dc/council/code/sections/1-206.03
- Section 4a of the General Legislative Procedures Act of 1975 (120 Stat. 2038; § 1-301.47a), fiscal impact statements - confirmed. Source: https://code.dccouncil.gov/us/dc/council/code/sections/1-301.47a
- § 44-407 is section 8 of D.C. Law 11-191 (effective April 9, 1997), "Activities exempt from certificate of need review" - confirmed. Source: https://code.dccouncil.gov/us/dc/council/code/sections/44-407
- Environmental Policy Act of 1989, D.C. Law 8-36, October 18, 1989, § 8-109.01 et seq. - confirmed. Source: https://code.dccouncil.gov/us/dc/council/code/sections/8-109.01
- Historic Landmark and Historic District Protection Act of 1978, D.C. Law 2-144, March 3, 1979, § 6-1101 et seq. - confirmed. Source: https://code.dccouncil.gov/us/dc/council/code/sections/6-1101
- § 1-1403 is section 1814 of D.C. Law 12-175 (March 26, 1999) - confirmed. Source: https://code.dccouncil.gov/us/dc/council/code/sections/1-1403
- PPRA Title VIII is codified at § 2-358.01 et seq. - confirmed. Source: https://code.dccouncil.gov/us/dc/council/code/titles/2/chapters/3A/subchapters/VIII
- D.C. APA Title I is § 2-501 et seq. - confirmed. Source: https://code.dccouncil.gov/us/dc/council/code/titles/2/chapters/5/subchapters/I

## Not verified

- D.C. Code § 1-204.22 (section 422, Mayor's powers), § 1-204.42 and § 1-204.46 (budget), and § 1-206.02(c)(1) (30-day congressional review) - standard citations, not individually opened.
- Stat. page cites (82 Stat. 1204; 87 Stat. 774, 790, 813) and the D.C. Law numbers and effective dates for HORA (D.C. Law 6-99, March 25, 1986) and the PPRA (D.C. Law 18-371, April 8, 2011) - consistent with standard Council citation forms but not individually checked against the Statutes at Large or the D.C. Register.
- D.C. Code § 10-551.01 et seq. (DGS), § 38-1201.01 et seq. (UDC), § 47-355.01 et seq. (Anti-Deficiency Act), § 1-204.24a (CFO), § 7-771.01 as the Medicaid authority, and Title 47, Chapter 28 as the DLCP licensing authority - not individually opened.
- Committee names and agency assignments for Council Period 27 - not knowable until the January 2027 organizing resolution. The Council Period 26 committee chart PDFs could not be machine-read.
- "Health Regulation and Licensing Administration" as the current name of the DC Health licensing unit, and the named health centers' FQHC status - not checked.
- Existence of DC Health "wellness centers" and "certified community health centers" as defined facility categories - no statutory definition found.
