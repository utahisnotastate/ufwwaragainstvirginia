# Delaware: validation notes

Checked: 2026-11-10 · File: [legislation/delaware.md](../legislation/delaware.md)

## Corrections applied

- **All bill headings, memo, fiscal note**: "153rd General Assembly" -> "154th General Assembly". The 153rd General Assembly (2025-2026) has adjourned sine die; the session convening in January 2027 is the 154th. Source: https://legiscan.com/DE
- **Bills I and II, Section 3**: effective date "July 1, 2026" (past) -> "January 1, 2028".
- **Context bullet 1, memo, fiscal note**: the draft said Article VIII, §§ 10-11 require three-fifths to "incur state-guaranteed bonded indebtedness" and that DEFAC "formally determines" the 98% base -> §§ 10-11 (three-fifths) cover new or increased taxes and license fees only; borrowing requires three-fourths under § 3; the 98% limit in § 6(b) runs off the revenue estimate adopted by joint resolution. Source: https://delcode.delaware.gov/constitution/constitution-09.html
- **Context bullet 2**: CPR described as covering "major medical technology" -> establishment of health-care facilities, capital expenditures above the statutory threshold, and bed-capacity increases, per current § 9304(a) (the former equipment paragraph is repealed). Source: https://delcode.delaware.gov/title16/c093/index.html
- **Bill III, Section 1 and all references**: "Chapter 69 ... § 6988" -> "Chapter 70 ... § 7003"; bill title conformed. § 6988 already exists ("Purchases using federal contracts", in the professional-services subchapter), and Chapter 69 has no surplus-property provisions; disposal of state-owned materiel is Chapter 70 (§§ 7001-7002). Sources: https://delcode.delaware.gov/title29/c069/sc06/index.html and https://delcode.delaware.gov/title29/c070/index.html
- **Bill III, Section 2 and table**: new "§ 9021C" -> "§ 9016H". § 9021C already exists ("Exceptions", in the Internet Privacy subchapter); Subchapter I (General Provisions) currently ends at § 9016G. Sources: https://delcode.delaware.gov/title29/c090c/sc02/index.html and https://delcode.delaware.gov/title29/c090c/sc01/index.html
- **Bill II, Section 2 and table**: new "§ 533" -> "§ 544". § 533 is "Medicaid reimbursement for school-based services"; Chapter 5 of Title 31 currently runs to § 543. Source: https://delcode.delaware.gov/title31/c005/index.html
- **Bill III, § (a)**: "Delaware Sovereign Technical Education and Municipal Hardware Redistribution Program" -> "Delaware Technical Education and Municipal Hardware Redistribution Program" (matches the section heading; editorial rule).
- **Executive order recital**: "authorized and encouraged under ... Title 29, Chapter 69" -> "provided for under ... Title 29, Chapter 70", describing what § 7002 actually does. Date "2nd day of November, 2026" -> blank 2027 date. Source: https://delcode.delaware.gov/title29/c070/index.html
- **Strategy**: removed the named Delaware Tech president; removed "Governor's Floor Leaders" (not a Delaware institution), "Executive Leadership Priority Measure", and promised passage "without recorded division or contested debate"; bills are no longer described as "referred" to the Joint Finance Committee; removed the "29 Del. C. § 9130 compliance" talking point (see open issue 5).
- **Memo, table, tone**: "60-day deemed approved" -> "60-business-day deemed conditionally approved"; "identical accreditation standards" -> "substantially equivalent licensing standards"; removed "engineered to", "bypassing the three-fifths supermajority", "align with the Delaware Healthcare Association", "aligns with the Medical Society of Delaware", "complies with Del. Const. art. VIII via intergovernmental property transfer", "DEFAC caps".

## Open issues (suggested pull requests)

### 1. Bill I, Section 2 adds "§ 115" to Title 24, which is an existing Board of Accountancy section

- **Severity:** blocking
- **Where:** Bill I, Section 2; table row "24 Del. C. § 115"
- **Problem:** Title 24 has no general-provisions chapter; it is organized board by board, and § 115 is "Prohibited acts; limitation of services" in Chapter 1 (Board of Accountancy). "Amend Title 24 ... by adding a new section ... § 115" is not a workable instruction. General powers of the Division of Professional Regulation sit in Title 29 (the Department of State chapter; the draft's own context section says so). Source: https://delcode.delaware.gov/title24/c001/index.html
- **Suggested PR:** Move the reciprocity section to the Division of Professional Regulation statute in 29 Del. C. Chapter 87 (confirm the exact section, believed to be § 8735, before drafting) as a new subsection or a new section with a free number, and update the bill title ("Titles 24 and 29"), memo and table.

### 2. Executive Order 27 (August 2026) already has licensing reform under study

- **Severity:** substantive
- **Where:** Bill I, Section 2; context bullet 4; draft executive order
- **Problem:** A gubernatorial executive order signed August 20, 2026 directs a review of occupational licensing and recommendations that may include universal license recognition and expanded reciprocity. The package does not mention it, and many Title 24 chapters already have their own reciprocity sections (for example 24 Del. C. § 1409), which the draft overrides with "Notwithstanding any other provision of this title" without amending them. Source: https://governor.delaware.gov/?p=25952
- **Suggested PR:** Reference the executive order's process in the memo and strategy sections, and add conforming language saying how the new section interacts with chapter-specific reciprocity provisions.

### 3. The CPR exemption covers sites and purchases that are not subject to CPR

- **Severity:** substantive
- **Where:** Bill II, Section 1 (new § 9304(c)); context bullet 2; executive order item 3
- **Problem:** Under § 9304(a), review is triggered only by establishing a "health-care facility", a capital expenditure above \$5.8 million by or on behalf of one, or a bed increase. § 9302 excludes physician and other practitioner offices from "health-care facility", and the list of covered facility types (hospitals, nursing homes, freestanding surgical, birthing, emergency and rehabilitation centers) does not include FQHCs, rural health clinics or public health clinics. The draft's "acquisition of major medical equipment" and "new institutional health service" are not triggers in the current statute. Point-of-care screening devices at these sites therefore need no CPR today. Delaware also has no federally recognized Indian tribe, so the tribal-clinic clause has no object. Source: https://delcode.delaware.gov/title16/c093/index.html
- **Suggested PR:** Either delete Section 1 (keeping the Medicaid section with its own definition) or recast it as a clarifying provision that uses the statute's actual terms; delete or reword "federally recognized Indian tribe within this State"; revise executive order item 3, since guidance cannot create an exemption.

### 4. Chapter 70 already sets a disposal priority, including for computer equipment

- **Severity:** substantive
- **Where:** Bill III, Section 1 (new § 7003)
- **Problem:** 29 Del. C. § 7002 already requires Government Support Services to offer excess materiel to agencies (expressly including schools) and volunteer fire and ambulance services on two weeks' notice, to offer computer technology first to the Department of Education's Partners in Technology group, and only then to make it available to political subdivisions, nonprofits and the public. The draft's priority list (Delaware Tech first, then DSU, school districts, UD, local governments) conflicts with that order and does not amend it. Source: https://delcode.delaware.gov/title29/c070/index.html
- **Suggested PR:** Redraft as an amendment to § 7002 that inserts the enterprise-computing priority into the existing sequence and says how it relates to the Partners in Technology first offer.

### 5. Local-mandate citation "29 Del. C. § 9130" could not be matched to any mandate provision

- **Severity:** minor
- **Where:** Fiscal note, part II heading
- **Problem:** Chapter 91 of Title 29 is "State Planning" (Delaware Planning Act, impact fees, real property acquisition, geospatial data, population consortium). Nothing on the chapter page concerns unfunded local mandates, and no Delaware statute or constitutional provision of that kind was found. Source: https://delcode.delaware.gov/title29/c091/index.html
- **Suggested PR:** Delete the citation and the "Legal Standard" sentence unless a contributor can supply the correct authority; keep the factual statement that the bills impose no local duties.

### 6. Facility retrofit exemption is misplaced and broad

- **Severity:** minor
- **Where:** Bill III, Section 2 (new § 9016H)
- **Problem:** The section waives "environmental permitting reviews under Title 7" for retrofits, while Bill I and the executive order promise that DNREC authority under Title 7 is untouched. Chapter 90C governs DTI, not building or environmental review. Source: https://delcode.delaware.gov/title29/c090c/sc01/index.html
- **Suggested PR:** Name the specific reviews intended (if any) or delete the section; remove the Title 7 reference.

### 7. Bill format

- **Severity:** minor
- **Where:** All three bills
- **Problem:** Current Delaware bills show amendments "by making deletions as shown by strike through and insertions as shown by underline" and carry a synopsis; the drafts use an older "by adding a new section thereto" style with quoted text. Not checked against the Legislative Drafting Manual in this pass.
- **Suggested PR:** Reformat to the current Delaware Legislative Drafting Manual style and add a synopsis to each bill.

## Verified

- Del. Const. art. VIII, § 6(b) (98% appropriation limit), §§ 10(a) and 11(a) (three-fifths for tax and license-fee increases and new taxes or fees), § 3 (three-fourths for borrowing) - confirmed. Source: https://delcode.delaware.gov/constitution/constitution-09.html
- 29 Del. C. Chapter 101 "Administrative Procedures" has Subchapters I-VII ending at § 10161, so a new Subchapter VIII with § 10171 is free - confirmed. Sources: https://delcode.delaware.gov/title29/c101/index.html and https://delcode.delaware.gov/title29/c101/sc07/index.html
- 16 Del. C. Chapter 93: Delaware Health Resources Board (§ 9303) and Certificate of Public Review (§ 9304, which has subsections (a) and (b), so a new (c) is free) - confirmed. Source: https://delcode.delaware.gov/title16/c093/index.html
- 31 Del. C. Chapter 5 is the State Public Assistance Code and carries the Medicaid coverage sections - confirmed. Source: https://delcode.delaware.gov/title31/c005/index.html
- 29 Del. C. Chapter 90C is the Department of Technology and Information - confirmed. Source: https://delcode.delaware.gov/title29/c090c/index.html
- Government Support Services within OMB administers disposal of state-owned materiel - confirmed. Source: https://delcode.delaware.gov/title29/c070/index.html

## Not verified

- Del. Const. art. III, § 1 (executive power) and the session calendar (second Tuesday of January to June 30) - believed correct; not fetched.
- 29 Del. C. Chapter 74 as the state bond statute; 7 Del. C. Chapter 70 as the Coastal Zone Act; 16 Del. C. Chapter 66 as the State Fire Prevention Commission / Fire Marshal chapter; 24 Del. C. Chapter 17 as the Medical Practice Act; 16 Del. C. Chapter 10 as health facility licensing (cited in new § 9304(c)(3)) - not individually fetched.
- Committee names (Senate Executive; Senate Health & Social Services; House Administration; House Health & Human Development) - the first three appear in 153rd General Assembly material; the House Health & Human Development name was not confirmed, and all may change for the 154th.
- Whether either chamber uses a consent calendar in the way the strategy section assumes.
- Delaware Tech having four campuses; the names "Delaware Association of Counties" and "Delaware League of Local Governments" - not checked.
- That §§ 7003, 9016H and 31 Del. C. § 544 remain free - the online code was checked on 2026-11-10, but the end of the Title 31, Chapter 5 page was only partly readable.
