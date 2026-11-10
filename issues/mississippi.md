# Mississippi: validation notes

Checked: 2026-11-10 · File: [legislation/mississippi.md](../legislation/mississippi.md)

The Mississippi Code is not freely hosted by the Legislature; statutory text was checked against FindLaw mirrors, bill texts on billstatus.ls.state.ms.us, and agency copies. Several mirrors refused automated access, so more items than usual are listed under "Not verified".

## Corrections applied

- **Section 1, memo, fiscal analysis, strategy**: removed every citation of "Miss. Code Ann. § 27-104-203" as a local-government mandate protection. That section is part of the Budget Transparency and Simplification Act of 2016 and prohibits state agencies from charging other state agencies fees; it has nothing to do with local mandates. The surrounding sentences now make the (weaker) factual claim without a citation. Sources: https://codes.findlaw.com/ms/title-27-taxation-and-finance/ms-code-sect-27-104-203/ , https://billstatus.ls.state.ms.us/documents/2016/html/SB/2300-2399/SB2362SG.htm
- **Section 1, first bullet**: heading "Constitutional Balanced Budget" -> "Budget and Debt Limits"; the text now describes art. IV, § 115 as the limit on bonded indebtedness (one and one-half times the highest revenue of the preceding four fiscal years), which is what it is. Removed "triggers immediate referral to a study order". Source: https://www.dfa.ms.gov/sites/default/files/Bond%20Advisory%20Home/Other%20Reports/Constitutional%20Debt%20Limit/Constitutional%20Debt%20Limit%202013-2024.pdf
- **All three bills**: "REGULAR SESSION 2026" -> "REGULAR SESSION 2027"; effective date "July 1, 2026" (past) -> "July 1, 2027".
- **Executive order**: number "16XX" and date "31st day of October, 2026" replaced with blanks.
- **Memo, executive order, table**: "Mississippi Community College System (MCCB)" / "MCCB campuses" -> "Mississippi's community colleges". MCCB is the coordinating board; the colleges are separately governed.
- **Section-by-section table, Bill I § 2**: "identical accreditation standards" -> "substantially equivalent licensing standards" (matches the bill text).
- **Editorial**: removed "engineered to clear ... without ... contested floor debate", "align with the Mississippi Hospital Association", "aligns with the Mississippi State Medical Association", "100% voluntary", "the Governor's administration's prime governing priorities", "Governor's Legislative Floor Leaders", and the "Uncontested Consent Calendars" claim; re-nested the strategy list.

## Open issues (suggested pull requests)

### 1. Mississippi already has a universal license recognition statute

- **Severity:** substantive
- **Where:** Bill I, Section 2 (new § 73-1-45); Section 1; memo pillar 1
- **Problem:** The Universal Recognition of Occupational Licenses Act, Miss. Code Ann. § 73-50-2 (2021 HB 1263; amended as recently as 2026 HB 479), already requires occupational licensing boards to license applicants who hold a license in good standing in another state, with a decision deadline (120 days in the versions found) and a temporary practice permit within 30 days when processing takes longer than two weeks. Section 73-50-1 (Military Family Freedom Act) covers military families. The draft presents reciprocity as new and creates a parallel section. In addition, "Section 73-1-45" would sit in Chapter 1 of Title 73, which is the architects' chapter, not a general-provisions chapter. Sources: https://www.pepls.ms.gov/sites/pepls/files/PEPLS%202020/Licensure%20Law/Miss%20Universal%20Licensure%20Law%20-%20HB1263SG.pdf , https://legiscan.com/MS/text/HB479/2026 , https://codes.findlaw.com/ms/title-73-professions-and-vocations/ms-code-sect-73-50-1/
- **Suggested PR:** Replace Section 2 with an amendment to § 73-50-2 that shortens the existing decision deadline to 30 days (setting out the full current section as amended), and rewrite the context section and memo to describe the 2021 act as the baseline.

### 2. Bill III: Section 25-53-125 is occupied, and the amendment to § 29-9-9 is not real text

- **Severity:** blocking
- **Where:** Bill III, Sections 1 and 2; table
- **Problem:** (a) Section 25-53-125 already exists; it contains general provisions for telecommunications procurements under §§ 25-53-101 through 25-53-125 (https://law.justia.com/codes/mississippi/2016/title-25/chapter-53/acquisition-operation-and-maintenance-of-telecommunication-systems/). (b) Section 2 purports to set out § 29-9-9 "as amended" but gives one invented sentence ending in an ellipsis. The real section begins "Whenever any vehicle, equipment, office furniture, office fixture or any other personal property ..." and runs to eight subsections; Mississippi amendatory bills must set out the amended section in full (Miss. Const. § 61). (c) Current § 29-9-9 already allows surplus personal property to be sold, traded, transferred or donated to other state entities and to political subdivisions and local governing authorities, with prior approvals, so part of Bill III's purpose is existing law. Source: https://codes.findlaw.com/ms/title-29-public-lands-buildings-and-property/ms-code-sect-29-9-9/
- **Suggested PR:** Pick an unused section number in Chapter 53 of Title 25 (confirm against the current code), reproduce the complete current text of § 29-9-9 with the new exception inserted, and state in the context section what § 29-9-9 already permits. Also confirm which office approves disposals today (the mirror text refers to the Office of General Services and the State Auditor; the draft refers to a "DFA Office of Surplus Property").

### 3. The CON exemption is legally unnecessary

- **Severity:** substantive
- **Where:** Bill II, Section 1; Section 1 CON bullet; Executive Order item 3
- **Problem:** Under § 41-7-173, "major medical equipment" means equipment costing more than \$1,500,000, and a reviewable "capital expenditure" exceeds \$1,500,000 (major medical equipment), \$5,000,000 (clinical) or \$10,000,000 (nonclinical), adjusted for inflation. "Health care facility" is a closed list (hospitals, nursing facilities, ESRD facilities, ambulatory surgical facilities, home health agencies and similar) that does not include FQHCs, rural health clinics or county health departments and expressly excludes private practice offices. Point-of-care screening devices at those sites are not CON-reviewable now. Source: https://codes.findlaw.com/ms/title-41-public-health/ms-code-sect-41-7-173/
- **Suggested PR:** Drop Section 1 and present Bill II as a Medicaid coverage bill, or keep it expressly as declaratory and say so. If kept, note that decimal section numbers are not used in Chapter 7 of Title 41 (a 2026 bill proposing §§ 41-7-191.1 to 41-7-191.9, SB 2547, failed), so the number is free but unconventional.

### 4. Shot-clock is placed in the rulemaking article and may collide with an existing section

- **Severity:** substantive
- **Where:** Bill I, Section 1 (new § 25-43-3.115)
- **Problem:** Article 3 of the Mississippi Administrative Procedures Law (§ 25-43-3.101 et seq.) governs rulemaking, not permit decisions, and secondary sources describe the article as running through § 25-43-3.119, which means § 25-43-3.115 is probably already in use. The full section list could not be retrieved to confirm. Source for the rulemaking scope: https://www.sos.ms.gov/content/documents/reg_enf/admin/Administrative%20Procedures%20Act.pdf
- **Suggested PR:** Confirm the Article 3 section list; place the shot-clock in a new article or a stand-alone chapter with an unused number.

### 5. Medicaid amendment uses a placeholder subsection

- **Severity:** blocking
- **Where:** Bill II, Section 2
- **Problem:** "43-13-117. (XX)" is a placeholder. Section 43-13-117 is a very long section listing covered services as numbered paragraphs under subsection (A); an amendment must reproduce the section and give the new item a real number.
- **Suggested PR:** Reproduce current § 43-13-117 in full and add the screening benefit as the next numbered paragraph of subsection (A), or draft it as a new free-standing section in Chapter 13 of Title 43.

### 6. No statutory basis identified for the "local mandate" claims

- **Severity:** minor
- **Where:** Section 1 "Local Government Mandates" bullet; fiscal analysis part II
- **Problem:** After the wrong citation was removed, no Mississippi statute or constitutional provision restricting unfunded local mandates was identified. The remaining text is a general statement.
- **Suggested PR:** Either cite a real provision or delete the bullet and part II of the fiscal analysis.

## Verified

- Miss. Const. art. IV, § 115 limits state bonded indebtedness - confirmed. Source: https://www.dfa.ms.gov/sites/default/files/Bond%20Advisory%20Home/Other%20Reports/Constitutional%20Debt%20Limit/Constitutional%20Debt%20Limit%202013-2024.pdf
- CON law definitions are in § 41-7-173 and CON-required activities in § 41-7-191, administered by the State Department of Health - confirmed. Sources: https://codes.findlaw.com/ms/title-41-public-health/ms-code-sect-41-7-173/ , https://billstatus.ls.state.ms.us/documents/2025/pdf/HB/0500-0599/HB0569SG.pdf
- § 41-7-191.1 is not in use (SB 2547 of 2026, which would have created it, failed) - confirmed via bill tracker. Source: https://legilist.com/states/mississippi/bill/2026/sb-2547
- Chapter 53 of Title 25 governs the Department of Information Technology Services; Chapter 9 of Title 29 contains § 29-9-9 on surplus personal property - confirmed. Sources above.
- Senate Public Health and Welfare Committee exists (2026 referral of SB 2547) - confirmed. Source: https://legiscan.com/MS/text/SB2547/2026

## Not verified

- Miss. Code Ann. § 27-104-1 and § 27-103-125 (the 98 percent appropriation limit) - mirrors blocked; believed correct.
- Whether § 73-1-45 is already in use in the architects' chapter.
- Title assignments for MDEQ (Title 49), MDAC (Title 69), Oil and Gas Board (Title 53), State Fire Marshal (Title 45, Chapter 11), Board of Medical Licensure (Title 73, Chapter 25) - consistent with general knowledge; not fetched.
- "15 regional community college districts"; the name "DFA Office of Surplus Property"; AccelerateMS as the workforce office.
- Session length (90 days; 125 in the first year of a term) and that 2027 is a 90-day session - consistent with general knowledge of Miss. Const. § 36; not fetched.
- Senate Business and Financial Institutions, House Business and Commerce, House Public Health and Human Services committee names.
- Current decision deadline in § 73-50-2 after the 2026 amendment (120 days in the versions found).
- Executive order numbering and attestation format.
