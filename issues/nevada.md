# Nevada: validation notes

Checked: 2026-11-10 · File: [legislation/nevada.md](../legislation/nevada.md)

## Corrections applied

- **Context, memo, Bill II title and Sec. 2, table, fiscal note, executive order item 3**: "Division of Public and Behavioral Health (DPBH) of the Department of Health and Human Services" as the facility-licensing agency, and "Division of Health Care Financing and Policy (DHCFP)" as the Medicaid agency -> "Health Care Purchasing and Compliance Division of the Nevada Health Authority" and "Medicaid Division of the Nevada Health Authority". The 2025 reorganization changed the definitions of "Division" in NRS chapters 449, 652 and 422 (and DHHS is now the Department of Human Services). Sources: https://www.leg.state.nv.us/NRS/NRS-449.html ; https://www.leg.state.nv.us/NRS/NRS-422.html ; https://www.leg.state.nv.us/NRS/NRS-652.html ; https://www.leg.state.nv.us/NRS/NRS-232.html
- **Context, memo, Bill III Sec. 1, table, executive order item 2**: "Enterprise Information Technology Services (EITS) Division" of the Department of Administration -> "Governor's Technology Office" within the Office of the Governor; chapter 242 title "Enterprise Information Technology Services" -> "Information Services". The Division and Department definitions in NRS 242 were repealed in 2023; "Office" now means the Governor's Technology Office. Source: https://www.leg.state.nv.us/NRS/NRS-242.html
- **Context bullet 2**: "Nevada eliminated its comprehensive Certificate of Need (CON) statutory structure ... decades ago" under a "Post-CON" heading -> now states that a narrow approval requirement survives in NRS 439A.100 (new health facility construction over \$2,000,000 in counties under 100,000 population and certain small communities). Source: https://www.leg.state.nv.us/NRS/NRS-439A.html
- **Context bullet 4, fiscal note part II**: NRS 354.599 described as requiring "state-provided funding" and "an explicit local fiscal note" -> restated to match the section (a specified source of additional revenue must be authorized by statute when the expense to each local government is \$5,000 or more). Source: https://www.leg.state.nv.us/NRS/NRS-354.html
- **Bills I and II, Sec. 3**: "effective on July 1, 2026" (past) -> "July 1, 2027" (after the 120-day 2027 session that begins the first Monday of February). Source: https://www.leg.state.nv.us/const/nvconst.html (art. 4, § 2)
- **Bill headers and fiscal note**: "Eighty-Fourth (2027) Session / 2026 Prefile" -> "EIGHTY-FOURTH SESSION (2027)".
- **Table, NRS Target column**: invented section numbers "NRS 233B.085", "NRS 622.095", "NRS 422.394", "NRS 333.468", "NRS 242.145" -> "NRS Chapter ___ (new section; number assigned on codification)". NRS 622.095 already exists (online resource for immigrants); the others are currently unused, but Nevada bills add "a new section" and the Legislative Counsel assigns the number, as the bill text itself does. Source: https://www.leg.state.nv.us/NRS/NRS-622.html
- **Executive order, fourth recital**: "authorized and encouraged under NRS Chapter 333" for "public educational entities" -> cites what NRS 333.220 actually authorizes (transfer of excess property to another governmental agency). Source: https://www.leg.state.nv.us/NRS/NRS-333.html
- **Executive order**: "2026-XX" and "this 1st day of November, 2026" -> "2027-XX" and a blank 2027 date.
- **Context and memo**: unescaped `$` outside code blocks -> `\$`.
- **Bill II heading**: "DPBH Licensing Exemption" -> "Facility Licensing Exemption".
- **Memo**: "Nevada State Board of Medical Examiners" -> "Board of Medical Examiners" (name used in NRS chapter 630).
- **Table**: "identical accreditation standards" -> "substantially equivalent licensing standards" (matches bill); removed "aligns with the Nevada State Medical Association (NSMA)" (implied endorsement); "engineered to" -> "intended to".
- **Fiscal note**: "Completely exempt from the two-thirds legislative vote mandate" -> "Not expected to require the two-thirds legislative vote".
- **Memo, context, strategy**: "engineered to clear both [houses] without procedural delays or contested floor debate", "avoiding opposition", "Secure early endorsements", "Mobilize", "ensuring zero interference" toned down; "your administration's core governing priorities" made neutral. "Executive Leadership Priority Measure sponsored by the Governor's Floor Leaders" (no such mechanism in Nevada) replaced with introduction through a legislator, committee, or a Governor's bill draft request. "Nevada League of Cities" -> "Nevada League of Cities and Municipalities" (consistent with the context section).
- **Strategy**: flattened bullet list re-nested.

## Open issues (suggested pull requests)

### 1. Bill II, Sec. 1 misquotes NRS 449.030 and adds subsections to a section that has none

- **Severity:** blocking
- **Where:** Bill II, Sec. 1; table row "Bill II: § 1"; Bill II Sec. 2 cross-reference to "subsection 7 of NRS 449.030"
- **Problem:** NRS 449.030 is a single unnumbered paragraph ("Except as otherwise provided in NRS 449.03013, no person, state or local government or agency thereof may operate or maintain in this State any medical facility or facility for the dependent without first obtaining a license therefor as provided in NRS 449.029 to 449.2428, inclusive"). The draft reproduces different wording, ends it with an ellipsis, and then adds "7." through "10." as if subsections 1 to 6 existed. A Nevada amendatory section must set out the whole existing section with changes marked. Source: https://www.leg.state.nv.us/NRS/NRS-449.html
- **Suggested PR:** Replace Sec. 1 with "Chapter 449 of NRS is hereby amended by adding thereto a new section" containing the definition and exemption, and change the Bill II Sec. 2 and table cross-references to "section 1 of this act".

### 2. The facility-licensing exemption may be unnecessary, and "provisions of this chapter do not apply" is over-broad

- **Severity:** substantive
- **Where:** Bill II, Sec. 1 (subsections 7 and 9); context bullet 2; executive order item 3
- **Problem:** Chapter 449 licenses medical facilities, not individual devices; no provision was found requiring a separate facility license or surgical-center classification because an already-operating clinic adds a non-invasive screening device. Read literally, subsection 7 exempts the equipment from all of chapter 449 (including patient-safety provisions). Chapter 652 has its own applicability and exemption sections (NRS 652.071 to 652.0735), which is where a laboratory-licensing exemption would belong. The remaining CON-type review (NRS 439A.100) reaches only construction above \$2,000,000 and already excludes most equipment-type spending, so it is not an obstacle either. Sources: https://www.leg.state.nv.us/NRS/NRS-652.html ; https://www.leg.state.nv.us/NRS/NRS-439A.html
- **Suggested PR:** Identify the specific Nevada requirement the bill removes; if it is laboratory licensure for waived or point-of-care tests, move the exemption to chapter 652 and narrow the chapter 449 language to "does not by itself require licensure as a medical facility".

### 3. License by endorsement already exists across Title 54

- **Severity:** substantive
- **Where:** Bill I, Sec. 2; memo Pillar 1
- **Problem:** NRS 622.530 already requires each regulatory body to adopt regulations for licensure by endorsement of holders of a corresponding unrestricted license from another state, and NRS 622.510 and 622.520 cover military families and reciprocal agreements; NRS 622.540 requires health care boards to prioritise certain applications. Many individual chapters also have their own endorsement sections. The draft adds a parallel section "notwithstanding any other provision of law" without amending or reconciling these. Source: https://www.leg.state.nv.us/NRS/NRS-622.html
- **Suggested PR:** Recast Sec. 2 as an amendment to NRS 622.530 that adds the 30-day decision deadline, and say in the memo that endorsement already exists and the new element is the deadline.

### 4. Bill III overlaps NRS 333.220 and its executive-order counterpart goes beyond it

- **Severity:** substantive
- **Where:** Bill III, Sec. 1; executive order item 2
- **Problem:** NRS 333.220(3) already lets the Administrator of the Purchasing Division transfer excess property to another governmental agency in the State or to an entity eligible for federal donable surplus property, and subsection 5 governs condemnation and public auction by regulation. The draft's new section does not amend 333.220, so the two disposal paths would coexist. The executive order tells the Purchasing Division to "immediately halt" sales, which the Governor can direct only within the discretion 333.220 gives the Administrator. The Nevada System of Higher Education is governed by the Board of Regents under the Constitution, so a mandate on NSHE institutions to surrender retired equipment may need different wording. Source: https://www.leg.state.nv.us/NRS/NRS-333.html
- **Suggested PR:** Draft Sec. 1 as an amendment to NRS 333.220 that adds an education-first priority for functional computing equipment; make NSHE participation as a donor permissive; soften executive order item 2 to a preference exercised under 333.220(3).

### 5. Bill III, Sec. 2 placement and scope

- **Severity:** minor
- **Where:** Bill III, Sec. 2
- **Problem:** Chapter 242 governs the Governor's Technology Office and state information services; an exemption for school and municipal building retrofits from "supplementary state administrative and environmental reviews" does not belong there and has no carve-out for State Fire Marshal or building-code review, unlike Bill I. Source: https://www.leg.state.nv.us/NRS/NRS-242.html
- **Suggested PR:** Move the provision into the new chapter 333 section and add the Bill I life-safety carve-outs.

### 6. Committee routing, BDR prefix, and two-thirds risk

- **Severity:** minor
- **Where:** Bill I header; strategy; Bill I Sec. 2
- **Problem:** Occupational licensing bills (Title 54) are normally heard by the Commerce and Labor committees, and the bill mixes a chapter 233B change (BDR 18) with a Title 54 change (BDR 54). Bill I Sec. 2 also refers to a "verification fee"; if any new fee is created, art. 4, § 18(2) (two-thirds vote) is engaged. Source: https://www.leg.state.nv.us/const/nvconst.html
- **Suggested PR:** Split Bill I into an APA bill and a licensing bill, or note the likely joint interest of Commerce and Labor; reword "verification fee" to "any fee already required by law".

## Verified

- Nev. Const. art. 4, § 18(2) (two-thirds vote for bills that create, generate or increase public revenue) - confirmed. Source: https://www.leg.state.nv.us/const/nvconst.html
- Nev. Const. art. 9, § 3 (state debt limited to 2 percent of assessed valuation) and art. 9, § 2 (annual tax sufficient to defray state expenses) - confirmed. Source: https://www.leg.state.nv.us/const/nvconst.html
- Nev. Const. art. 4, § 2 (biennial sessions beginning the first Monday of February; next regular session is 2027) - confirmed. Source: https://www.leg.state.nv.us/const/nvconst.html
- NRS 354.599 (local government mandates need a specified revenue source) - confirmed. Source: https://www.leg.state.nv.us/NRS/NRS-354.html
- NRS chapter 233B (Administrative Procedure Act), chapter 622 (general provisions for regulatory bodies), chapter 333 (State Purchasing; Purchasing Division is a division of the Department of Administration under NRS 232.213), chapter 422 (Medicaid), chapter 449 (medical facilities), chapter 652 (medical laboratories) - confirmed. Sources: https://www.leg.state.nv.us/NRS/NRS-233B.html ; https://www.leg.state.nv.us/NRS/NRS-232.html
- Bill form (SUMMARY line, FISCAL NOTE lines, "AN ACT relating to ...; and providing other matters properly relating thereto", enacting clause "THE PEOPLE OF THE STATE OF NEVADA, REPRESENTED IN SENATE AND ASSEMBLY, DO ENACT AS FOLLOWS:") - consistent with Nevada bill form.

## Not verified

- Nev. Const. art. 5, § 1 as the source of executive authority - the constitution page was retrieved but the section text was not located by search; believed correct.
- "Question 11 / the Gibbons Tax Restraint Initiative" as the origin of art. 4, § 18(2) - not checked.
- NRS chapters 445A, 445B, 459 (NDEP), 533 and 534 (State Engineer), Title 46 and the Division of Minerals, chapter 477 (State Fire Marshal Division), chapter 349, chapter 630 - chapter subjects not individually opened; agency names not rechecked for post-2025 changes.
- Committee names in each house for the 2027 session (committees are set by each session's standing rules), and the availability and rules of consent calendars.
- NSHE institution list (four community colleges: CSN, TMCC, WNC, GBC) and association names (Vegas Chamber, Reno-Sparks Chamber of Commerce, NVMA, NSMA, NHA, NACO) - not checked against their own sites.
- Governor's office address and "Governor's Finance Office" name used in the fiscal note.
