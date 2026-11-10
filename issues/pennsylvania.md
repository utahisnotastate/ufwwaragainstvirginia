# Pennsylvania: validation notes

Checked: 2026-11-10 · File: [legislation/pennsylvania.md](../legislation/pennsylvania.md)

## Corrections applied

- **Context (balanced budget cite)**: "Pa. Const. art. VIII, § 12" as the rule that appropriations may not exceed revenues -> art. VIII, § 13 (appropriations may not exceed actual and estimated revenues and surplus); § 12 is the Governor's budget and financial plan. Source: https://www.palegis.us/statutes/consolidated/view-statute?txtType=HTM&ttl=00
- **Bill II § 1, § 2 cross-reference, section table**: new subsection "806(h)" -> "806(j)". Section 806 of the Health Care Facilities Act already has subsection (h) (abortion facilities) and (i) (hospitals). Source: https://www.legis.state.pa.us/WU01/LI/LI/US/HTM/1979/0/0048..HTM
- **Bill II § 2, section table**: new "Section 443.14" -> "Section 443.17". The Human Services Code already has sections 443.14 (donor human milk), 443.15 (doula services) and 443.16. Source: https://www.legis.state.pa.us/WU01/LI/LI/US/HTM/1967/0/0021..HTM
- **Bill III § 1, section table**: new "62 Pa.C.S. § 1521" -> "§ 1505". Chapter 15 (Supply Management) of Title 62 contains only §§ 1501-1504; 1521 was out of sequence. Source: https://www.palegis.us/statutes/consolidated/view-statute?txtType=HTM&ttl=62
- **All three bill headings**: "SESSION OF 2026" -> "SESSION OF 2027" (the 2025-2026 session ends November 30, 2026).
- **Context, fiscal analysis, strategy (fiscal notes)**: fiscal notes attributed to the Independent Fiscal Office -> House and Senate Appropriations Committees; IFO letterhead removed from the unofficial fiscal analysis.
- **Fiscal analysis part II**: heading "LOCAL GOVERNMENT MANDATE DETERMINATION (PA. CONST. ART. III)" and its "Legal Standard" sentence removed; no constitutional or statutory unfunded-mandate rule matching that description was found.
- **Context (Executive Order 2023-07)**: now described by its title and actual content (recommended processing times and fee refunds through PAyback) rather than "permit review deadlines and fee-refund guarantees" established by a named actor; "codifies and expands" -> "would build on". Source: https://www.oa.pa.gov/Policies/eo/Documents/2023-07.pdf
- **Memo**: "Public Welfare Code" -> "Human Services Code" (the name the bill itself uses).
- **Executive order**: "EXECUTIVE ORDER 2026-XX" and "this 1st day of November, 2026" -> blanks.
- **Tone**: "engineered to clear ... without procedural delays or contested floor debate", "the Governor's administration's prime governing priorities", "Preempts energy and environmental friction", "aligns with the Pennsylvania Medical Society", "sponsored by the Governor's Floor Leaders", and "Uncontested Consent Calendars ... without recorded division" replaced with measured wording.

## Open issues (suggested pull requests)

### 1. Bill I § 2 amends "Purdon's", which is not law, and duplicates 63 Pa.C.S. § 3111

- **Severity:** blocking
- **Where:** Bill I title and § 2 ("Title 63 of Purdon's Pennsylvania Statutes is amended by adding ... § 815.1"); memo pillar 1; section table
- **Problem:** Purdon's Statutes is an unofficial compilation; a bill must amend a named act or the Pennsylvania Consolidated Statutes. More importantly, licensure by endorsement already exists in the consolidated statutes: 63 Pa.C.S. § 3111 requires every licensing board and commission under the Bureau of Professional and Occupational Affairs to license applicants holding a substantially equivalent out-of-state (or foreign) credential who show competency and good standing, and authorizes provisional endorsement licenses. It has no processing deadline. 63 Pa.C.S. ch. 33 covers military applicants. Source: https://www.palegis.us/statutes/consolidated/view-statute?txtType=HTM&ttl=63
- **Suggested PR:** Replace § 2 with an amendment to 63 Pa.C.S. § 3111 adding a 30-day decision deadline (and any other intended change), retitle the bill "Amending Titles 63 ... and 71 ... of the Pennsylvania Consolidated Statutes", and describe existing § 3111 in the context section and memo.

### 2. Bill I § 1 places a section in a part of Title 71 that does not exist

- **Severity:** blocking
- **Where:** Bill I § 1 ("71 Pa.C.S. § 1716"); section table
- **Problem:** Title 71 Pa.C.S. currently contains Part II (Chapter 11, repealed), Part III (Chapters 21-33, civil service), Part V (Chapter 41, repealed) and Part XXV (Chapters 51-59, retirement). There is no Chapter 17, so "§ 1716" has no chapter to sit in, and the bill does not create one. Source: https://www.palegis.us/statutes/consolidated/view-statute?txtType=HTM&ttl=71
- **Suggested PR:** Add the provision as a new chapter (with a chapter heading, scope and definitions sections) in an appropriate part of Title 71 or in 2 Pa.C.S. (Administrative Law and Procedure), using Legislative Reference Bureau form ("Title 71 is amended by adding a chapter to read:").

### 3. Existing permitting statutes and the executive order are not reconciled

- **Severity:** substantive
- **Where:** Bill I § 1; context bullet 2; executive order paragraph 1
- **Problem:** Besides Executive Order 2023-07, the General Assembly has already legislated in this area. The 2024-25 budget legislation created the SPEED program (third-party review of certain DEP permits), and Act 45 of 2025 (Fiscal Code amendments signed November 12, 2025) expanded it and added statutory review deadlines with deemed approval for certain DEP general permits. The draft excludes all Clean Streams Law and Air Pollution Control Act permits from its shot-clock without mentioning that some of those permits now have their own deemed-approval rules, and presents deemed approval as new to Pennsylvania. Sources (secondary summaries; the enacted text was not retrieved): https://www.klgates.com/Pennsylvania-Budget-Institutes-New-Permitting-Reforms-Abrogates-Pennsylvania-RGGI-Rule-11-17-2025 and https://www.mcneeslaw.com/pennsylvania-budget-advances-environmental-permitting-reforms/
- **Suggested PR:** Add a context paragraph describing SPEED and the Act 45 of 2025 deadlines with primary citations, and add a savings clause stating that the new section does not displace permit-specific deadlines set by other statutes.

### 4. Health-facility licensure exemption: check that it exempts from a real requirement

- **Severity:** substantive
- **Where:** Bill II § 1; context bullet 3; executive order paragraph 3
- **Problem:** Pennsylvania has had no certificate of need program since the 1990s, so this bill is purely about licensure. Section 806 requires a license to operate a "health care facility" as defined in section 802.1; whether an FQHC, rural health clinic or health department using a screening device would otherwise need a facility license was not established, and the draft does not say which requirement it relieves. The Clinical Laboratory Act reference is the part most likely to have real effect, and it is a different act from the one being amended. No federally recognized Indian tribe is located in Pennsylvania, so the tribal-clinic clause in (j)(1)(iii) has no present application.
- **Suggested PR:** State in the memo which licensing requirement currently applies; if the real target is clinical laboratory permitting, amend The Clinical Laboratory Act directly rather than section 806; drop or justify the tribal-clinic clause.

### 5. Surplus property: existing Procurement Code rules

- **Severity:** substantive
- **Where:** Bill III § 1; executive order paragraph 2
- **Problem:** 62 Pa.C.S. §§ 1502-1504 already direct the Department of General Services to regulate the sale, transfer and disposal of surplus supplies and govern the proceeds. The draft adds a mandatory zero-cost priority without amending § 1503 (proceeds) or § 1504 (exception), and applies to "state-affiliated entit[ies]" and "constitutional office[s]" that may not be subject to DGS supply management. Source: https://www.palegis.us/statutes/consolidated/view-statute?txtType=HTM&ttl=62
- **Suggested PR:** Cross-reference §§ 1502-1504, use the Procurement Code's defined terms for covered agencies, and confirm whether State System universities are "Commonwealth agencies" for this purpose.

### 6. Executive order form and committee routing

- **Severity:** minor
- **Where:** Executive order signature block; strategy section
- **Problem:** The draft order carries an "ATTEST: Secretary of the Commonwealth" block; it was not confirmed that Pennsylvania executive orders are attested. Licensing bills are normally handled by the professional licensure committees rather than State Government; current committee names for the 2027-2028 session were not confirmed.
- **Suggested PR:** Compare the block against a recent executive order and remove the attestation if it is not used; add the Senate and House professional licensure committees to the routing after checking their current names.

## Verified

- Pa. Const. art. VIII, § 7 (Commonwealth indebtedness), § 12, § 13; art. IV, § 2 (duties of Governor); art. I, § 27 (natural resources) - section numbers and headings confirmed. Source: https://www.palegis.us/statutes/consolidated/view-statute?txtType=HTM&ttl=00
- Health Care Facilities Act is the act of July 19, 1979 (P.L.130, No.48); section 806 is "Licensure" - confirmed. Source: https://www.legis.state.pa.us/WU01/LI/LI/US/HTM/1979/0/0048..HTM
- Human Services Code is the act of June 13, 1967 (P.L.31, No.21) - confirmed. Source: https://www.legis.state.pa.us/WU01/LI/LI/US/HTM/1967/0/0021..HTM
- 62 Pa.C.S. ch. 15 is "Supply Management" and covers surplus supplies - confirmed. Source: https://www.palegis.us/statutes/consolidated/view-statute?txtType=HTM&ttl=62
- Executive Order 2023-07 (January 31, 2023) and the PAyback refund system exist - confirmed. Source: https://www.pa.gov/agencies/oa/newsroom/governor-shapiro-launches-first-in-the-nation-online-money-back-guarantee-system-to-bring-increased-accountability--transparency-to-commonwealth-permitting-licensing-and-certification-processes

## Not verified

- Certificate of need sunset "in 1996" - not checked against a primary source.
- Act citations for The Clean Streams Law (June 22, 1937, P.L.1987, No.394), Air Pollution Control Act (January 8, 1960, 1959 P.L.2119, No.787), Pennsylvania Construction Code Act (November 10, 1999, P.L.491, No.45), The Clinical Laboratory Act (September 26, 1951, P.L.1539, No.389), and the Purdon's cites 35 P.S. §§ 448.101, 691.1, 4001, 7210.101 - believed correct, not fetched.
- 58 Pa.C.S. as the oil and gas title; "Title 58" as covering mining (it does not appear to; the bill text itself refers separately to coal mining statutes).
- PASSHE having 10 universities; Thaddeus Stevens College of Technology's status; DGS "Bureau of Supplies and Surplus Operations" as a current bureau name.
- Committee names (Senate State Government, Health and Human Services, Appropriations; House State Government, Health, Appropriations) - only "State Government" was seen on the Senate committee page.
- Association names (Pennsylvania Chamber of Business and Industry, PAMED, HAP, CCAP, Pennsylvania Municipal League, Commission for Community Colleges).
- The exact content of Act 45 of 2025 and the 2024 SPEED legislation (secondary sources only).
