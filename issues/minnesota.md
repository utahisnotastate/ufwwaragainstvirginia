# Minnesota: validation notes

Checked: 2026-11-10 · File: [legislation/minnesota.md](../legislation/minnesota.md)

## Corrections applied

- **Section 1, memo, fiscal analysis, strategy**: every reference to "Minn. Stat. § 3.982" as a local-mandate fiscal note and reimbursement requirement -> replaced with an accurate description of §§ 3.986-3.989 (local impact notes coordinated by the Legislative Budget Office on request of the tax, finance or ways and means chairs or ranking minority members). Section 3.982 was repealed in 1997, and current law has no general reimbursement requirement. Sources: https://www.revisor.mn.gov/statutes/cite/3.982 , https://www.revisor.mn.gov/statutes/cite/3.987 , https://www.revisor.mn.gov/statutes/cite/3.989
- **Section 1, memo, Bill III, table, executive order**: "Minn. Stat. § 16C.23" -> § 16B.2975; new section "[16C.235]" -> "[16B.2976]"; "chapters 16C; 16E" -> "chapters 16B; 16E". Section 16C.23 was renumbered 16B.2975 in 2012; 16B.2976 is not in use. Sources: https://www.revisor.mn.gov/statutes/cite/16C.23 , https://www.revisor.mn.gov/statutes/cite/16B.2975 , https://www.revisor.mn.gov/statutes/cite/16B
- **Bill II, Sec. 1, its cross-reference in Sec. 2, table, Section 1, memo**: new "section 144.551, subdivision 1a" -> subdivision 5. Subdivision 1a already exists ("Exception for increased mental health bed capacity"); the section currently has subdivisions 1, 1a, 2, 3 and 4. Source: https://www.revisor.mn.gov/statutes/cite/144.551
- **Section 1 and memo pillar 2**: removed "§ 144.556" as the home of the exemption. Section 144.556 exists and is "Right of first refusal; sale of hospital or hospital campus"; no bill in the package creates or amends it. Source: https://www.revisor.mn.gov/statutes/cite/144
- **Bill I, Sec. 2 and table**: new "section 214.075, subdivision 4" -> subdivision 9. Subdivision 4 exists ("Refusal to consent"); subdivisions 1-7 are in use and 8 is repealed. Source: https://www.revisor.mn.gov/statutes/cite/214.075
- **Section 1, first bullet**: the descriptions of Minn. Const. art. XI were attached to the wrong sections (purposes were attributed to § 6). Now: § 5 public debt purposes, § 6 certificates of indebtedness, § 7 bonds (20-year maturity, tax levy). Heading no longer says "Constitutional Balanced Budget". Source: https://www.revisor.mn.gov/constitution/
- **Memo, bill headings, fiscal analysis**: "94th/95th Minnesota Legislature" / "NINETY-FOURTH LEGISLATURE / NINETY-FIFTH LEGISLATURE" -> 95th / NINETY-FIFTH. The 94th Legislature is 2025-2026 (House pages for the 94th: https://www.house.mn.gov/committees/home/94020).
- **Bills I and II, effective date**: "July 1, 2026" (past) -> "August 1, 2027", the default effective date for non-appropriation acts passed in a 2027 session.
- **Section 1, strategy**: Minnesota State "30 two-year community and technical colleges" -> 26; "MnState" abbreviation removed. Source: https://minnstate.edu/Guide/docs/MN-State-Map-Poster-2022_Approved.pdf
- **Section 1, memo, Bill III, table, executive order**: "Materials Management Division (MMD)" removed; text now refers to the Department of Administration / Surplus Services. The procurement division is now the Office of State Procurement, and Surplus Services is a separate unit. Sources: https://mn.gov/admin/about/what-we-do , https://mn.gov/admin/government/surplus-property
- **Section 1**: MinnesotaCare was described as part of chapter 256B; now cited separately to chapter 256L (from general knowledge of the statutes; chapter 256L not re-fetched).
- **Fiscal analysis header**: no longer presented under the name of Minnesota Management and Budget. Fiscal notes are prepared by agencies under § 3.98 and local impact notes are coordinated by the Legislative Budget Office under § 3.987. Sources: https://www.revisor.mn.gov/statutes/cite/3.98 , https://www.revisor.mn.gov/statutes/cite/3.987
- **Strategy**: House "State and Local Government Finance and Policy Committee" -> "State Government Finance and Policy Committee" (2025-2026 name). Source: https://www.house.mn.gov/committees/home/94020
- **Executive order**: "EMERGENCY EXECUTIVE ORDER / EXECUTIVE ORDER 26-XX" -> "EXECUTIVE ORDER [NUMBER]" (nothing in it invokes emergency powers); date blanked; "authorized and encouraged under ... 16C.23" -> "authorized under ... 16B.2975".
- **Editorial**: fixed heading "HARDWARE"; removed "engineered to clear ... without ... contested floor debate", "Preempts natural resource and industrial litigation", "aligns with the Minnesota Medical Association", "100% voluntary", "Governor's Floor Leaders", "Emergency", and "sovereign" used as an intensifier before "tribal"; re-nested the strategy list; table "identical accreditation standards" -> "substantially equivalent licensing standards".

## Open issues (suggested pull requests)

### 1. Minnesota already has a 60-day deemed-granted licensing statute

- **Severity:** substantive
- **Where:** Bill I, Sec. 1 (new § 14.05, subd. 8); Section 1; memo pillar 1; Executive Order item 1
- **Problem:** Minn. Stat. § 15.992 already requires a state agency to act on a license application within 60 days of a complete application, failing which "the license is deemed granted", with exceptions for applications needing a public hearing, an EIS or an EAW, an extension mechanism, and preserved revocation authority. Section 15.99 separately imposes a 60-day approve-or-deny rule, with approval by default, on zoning, septic, watershed and related requests to state and local agencies. The draft presents the shot-clock as new and never mentions either. It is also placed in § 14.05, which is the "General Authority" section for rulemaking, not licensing. Sources: https://www.revisor.mn.gov/statutes/cite/15.992 , https://www.revisor.mn.gov/statutes/cite/15.99 , https://www.revisor.mn.gov/statutes/cite/14.05
- **Suggested PR:** Replace Sec. 1 with targeted amendments to § 15.992 (for example narrowing the extension grounds in subd. 2 or adding reporting), or drop it. Rewrite the context section and memo to describe §§ 15.99 and 15.992 as the baseline. Reconcile "60-day" in the prose with "60 business days" in the bill.

### 2. Bill II's facility-licensing premise does not hold

- **Severity:** substantive
- **Where:** Bill II, Sec. 1; Section 1 second bullet; Executive Order item 3
- **Problem:** The draft correctly says Minnesota has no certificate-of-need program, only the hospital construction moratorium in § 144.551. That section restricts construction or modification that increases or redistributes hospital beds and the establishment of new hospitals; it does not regulate diagnostic equipment, and the listed sites (FQHCs, rural health clinics, community health boards, tribal clinics) are not hospitals. Nothing in §§ 144.50-144.56 requires a license to place a screening device in a clinic. The new subdivision therefore exempts conduct that is not regulated, and it is placed in the moratorium section where it does not belong. Source: https://www.revisor.mn.gov/statutes/cite/144.551
- **Suggested PR:** Delete Sec. 1 and retitle Bill II as a Medical Assistance coverage bill; or, if a clarifying provision is wanted, draft it as a stand-alone section in chapter 144 and state in the context section that it is declaratory. Remove "specialized clinical laboratory licensure" (Minnesota does not separately license clinical laboratories) unless a specific statute is identified.

### 3. Proposed coding 256B.0626 is already in use

- **Severity:** blocking
- **Where:** Bill II, Sec. 2; table
- **Problem:** Section 256B.0626 exists ("Estimation of 50th percentile of prevailing charges"). The adjacent numbers 256B.0627-256B.0629 are also used or retired, so there is no obvious free neighbor. The section also purports to set MinnesotaCare coverage from chapter 256B, although MinnesotaCare is governed by chapter 256L. Source: https://www.revisor.mn.gov/statutes/cite/256B
- **Suggested PR:** Recast Sec. 2 as a new subdivision of § 256B.0625 (covered services), which is where Medical Assistance coverage items are normally added, and add a matching provision or cross-reference in chapter 256L for MinnesotaCare. Update the table.

### 4. Licensing reciprocity is placed in the criminal-background-check section and misses the trades

- **Severity:** substantive
- **Where:** Bill I, Sec. 2 (§ 214.075, new subd. 9)
- **Problem:** Section 214.075 is "Health-related licensing boards; criminal background checks". A general reciprocity mandate for both health-related and non-health-related boards does not belong there. In addition, the skilled trades the memo emphasizes (electricians, plumbers, and similar) are licensed by the Department of Labor and Industry under chapter 326B, not by chapter 214 boards, so the bill as drafted would not reach them. Source: https://www.revisor.mn.gov/statutes/cite/214.075
- **Suggested PR:** Propose coding for a new section in chapter 214 (confirm a free number with the Revisor's table) and add a parallel provision for chapter 326B licenses. Check for existing expedited-licensure provisions for military members and spouses and for interstate compacts before finalizing.

### 5. Existing surplus-property law already covers schools and governmental units

- **Severity:** substantive
- **Where:** Bill III, Sec. 1; Executive Order item 2
- **Problem:** Section 16B.2975 already lets the commissioner of administration transfer state surplus property to governmental units and nonprofits (including schools, colleges and tribal governments), and subd. 6a specifically authorizes transfer of surplus computers to Minnesota Computers for Schools. Subd. 5(b) requires non-state recipients to reimburse the surplus services revolving fund for cost and handling, which conflicts with the draft's "zero asset-transfer cost" without an express override. The executive order's instruction to "halt" sales would also cut off receipts that § 16B.2975, subd. 4 and 6 direct to the revolving fund and selling agencies. Source: https://www.revisor.mn.gov/statutes/cite/16B.2975
- **Suggested PR:** Draft Bill III as amendments to § 16B.2975 (priority order plus an express waiver of subd. 5(b) reimbursement for the listed recipients), address the revolving-fund revenue effect in the fiscal analysis, and soften the executive order to prioritization within existing authority.

### 6. Bill III imposes duties on institutions outside the executive branch

- **Severity:** minor
- **Where:** Bill III, Sec. 1, subd. 2; Sec. 2
- **Problem:** Subd. 2 puts duties on "public postsecondary educational institution[s]", which includes the University of Minnesota (constitutionally autonomous) and Minnesota State, both of which are also the intended recipients. Sec. 2 places a chapter 116D (environmental review) exemption in chapter 16E, the Department of Information Technology Services chapter.
- **Suggested PR:** Limit subd. 2 to executive branch agencies; move or delete Sec. 2 (interior equipment installation would rarely trigger environmental review).

### 7. Senate committee name not confirmed

- **Severity:** minor
- **Where:** Section 7
- **Problem:** "Senate State and Local Government and Veterans Committee" was the 2023-2024 name; the 2025-2026 name could not be confirmed, and the 95th Legislature will set its own structure in January 2027.
- **Suggested PR:** Update all committee names after the 2027 organizing sessions.

## Verified

- Minn. Stat. § 144.551 is the "Hospital construction moratorium"; § 144.552 is "Public interest review" - confirmed. Source: https://www.revisor.mn.gov/statutes/cite/144
- § 14.05 has subdivisions 1-7 only, so subdivision 8 is free - confirmed. Source: https://www.revisor.mn.gov/statutes/cite/14.05
- Chapter 16E is "Department of Information Technology Services"; 16E.0467 is not in use - confirmed. Source: https://www.revisor.mn.gov/statutes/cite/16E
- Minn. Const. art. V, § 3 (powers and duties of governor) - confirmed. Source: https://www.revisor.mn.gov/constitution/
- House Health Finance and Policy and House State Government Finance and Policy committees exist in 2025-2026 - confirmed. Source: https://www.house.mn.gov/committees/home/94020

## Not verified

- That Minnesota's certificate-of-need law was repealed in 1984 - consistent with general knowledge, not source-checked.
- Chapter assignments for MPCA (115, 116), DNR (84, 93, 103G), Agriculture (17 to 34A), State Fire Marshal (299F), State Building Code (326B), community health boards (145A), Board of Medical Practice (147), MEPA (116D) - believed correct, not individually fetched.
- The role of the Legislative Budget Office in ordinary fiscal notes (as opposed to local impact notes) - § 3.98 names agencies as preparers; the LBO's coordinating statute was not fetched.
- The August 1 default effective date (Minn. Stat. § 645.02) and the "Minnesota Statutes 2026" amending-clause form for a 2027 bill - from general knowledge of Minnesota drafting practice.
- Tribal college names and accreditation status; "Medical Alley Association" as that organization's current name.
- Senate committee names for 2025-2026 and all committee names for 2027-2028.
- Whether Minnesota executive orders are attested by the Secretary of State in the form shown.
