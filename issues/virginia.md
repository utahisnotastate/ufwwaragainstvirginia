# Virginia: validation notes

Checked: 2026-11-10 · File: [legislation/virginia.md](../legislation/virginia.md)

## Corrections applied

- **All three bills, heading**: "VIRGINIA ACTS OF ASSEMBLY -- 2026 SESSION" -> "GENERAL ASSEMBLY OF VIRGINIA -- 2027 SESSION", and title line "An Act to amend ..." -> "A BILL to amend ...". The 2026 regular session adjourned in March 2026; the next regular session convenes on the second Wednesday of January 2027 (Va. Const. art. IV, § 6: https://law.lis.virginia.gov/constitution/article4/section6/). "Acts of Assembly" and "An Act" are the style of an enrolled chapter, not an introduced bill; this format point rests on Legislative Information System convention and was not confirmed against a fetched bill in this pass (see Not verified).
- **Bills I and II, final enactment clause; fiscal analysis subtitle**: "July 1, 2026" -> "July 1, 2027"; "2026 Session" -> "2027 Session". July 1 following adjournment is the constitutional default effective date for regular-session laws. Source: https://law.lis.virginia.gov/constitution/article4/section13/
- **Bill I, title, enactment 2, and table**: new section "§ 54.1-119" -> "§ 54.1-120". § 54.1-119 is occupied ("Expediting the issuance of licenses, etc., to spouses of military service members; issuance of temporary licenses, etc.") and is the last section of Chapter 1 of Title 54.1. Source: https://law.lis.virginia.gov/vacode/title54.1/chapter1/
- **Bill II, title, enactment 1, § 32.1-330.6 cross-reference, context, memo, and table**: new section "§ 32.1-102.2:1" -> "§ 32.1-102.1:4". § 32.1-102.2:1 is occupied ("State Health Services Plan; Task Force"). § 32.1-102.1:4 is unused and directly follows § 32.1-102.1:3, the section that lists the projects requiring a certificate. Sources: https://law.lis.virginia.gov/vacode/title32.1/chapter4/section32.1-102.2:1/ , https://law.lis.virginia.gov/vacodefull/title32.1/chapter4/article1.1/
- **Bill III, title, enactment 2, and table**: new section "§ 2.2-2012.1" -> "§ 2.2-2012.2". § 2.2-2012.1 is occupied ("Major information technology project procurement; terms and conditions"). Source: https://law.lis.virginia.gov/vacode/title2.2/chapter20.1/
- **Bill III, title and enactment 1; memo pillar 3**: "Article 4 of Chapter 11 of Title 2.2" -> "Article 3". § 2.2-1124 and the Division of Purchases and Supply are in Article 3 (§§ 2.2-1109 to 2.2-1128); Article 4 is the Division of Engineering and Buildings. Source: https://law.lis.virginia.gov/vacode/title2.2/chapter11/
- **Context (constitutional bullet)**: rewrote the descriptions of Va. Const. art. X, §§ 7, 9, and 10. § 7 does not refer to "certified biennial revenue estimates" or DPB; it requires the Governor to ensure expenses do not exceed revenues on hand and anticipated. § 9 does not offer "a two-thirds vote or a referendum" as alternatives: § 9(b) general obligation debt needs a majority of members elected to each house and voter approval; § 9(c) needs two-thirds of members elected. § 10 wording conformed to the text ("regional government", "any person, association, or corporation"). Sources: https://law.lis.virginia.gov/constitution/article10/section7/ , https://law.lis.virginia.gov/constitution/article10/section9/ , https://law.lis.virginia.gov/constitution/article10/section10/
- **Context (Dillon Rule bullet) and fiscal analysis part III**: "Code of Virginia § 15.2-2903" as the source of a local fiscal impact requirement -> "§ 30-19.03". § 15.2-2903 lists the general powers of the Commission on Local Government (including the mandates catalog); the duty to prepare local fiscal impact estimates on bills is in § 30-19.03. Sources: https://law.lis.virginia.gov/vacode/title15.2/chapter29/section15.2-2903/ , https://law.lis.virginia.gov/vacode/title30/chapter1/section30-19.03/
- **Context (licensing bullet)**: DPOR boards "under Code of Virginia Title 54.1, Chapter 11" -> "Subtitle II of Title 54.1". Chapter 11 is only the contractors chapter. Also repaired broken bold markup around "(§ 54.1-2900 et seq.)". Source: https://law.lis.virginia.gov/vacode/title54.1/chapter2/section54.1-205/ (Chapter 2 general provisions for DPOR boards)
- **Transmittal memo, addressees**: "Executive Mansion, Office of the Governor" and "State Capitol, 3rd Floor" -> "Office of the Governor of Virginia" at the Patrick Henry Building, 1111 East Broad Street. Source: https://www.virginia.gov/agencies/office-of-the-governor (mailing address is P.O. Box 1475, Richmond, VA 23218)
- **Executive order lead-in**: session lengths restated as maximums ("up to 60 days", "up to 30 days", each extendable by up to 30 days). Source: https://law.lis.virginia.gov/constitution/article4/section6/
- **Executive order**: number "26-XX" -> "NUMBER [NUMBER] (20__)"; signing date and regnal-year line blanked; "[NAME]" placeholders added to both signature blocks; "authorized and encouraged under Section 2.2-1124" -> "authorized in specified circumstances under" (see open issue 5).
- **Headings**: "### bill II", "### bill III", and "## section IV:" (which also carried invisible private-use characters) -> "### Bill II", "### Bill III", "## 4."; sections renumbered 4 to 7; stray private-use characters removed from seven lines.
- **Section-by-section table, Bill I § 2**: "identical accreditation standards" -> "substantially equivalent credentialing standards", to match the bill text.
- **Tone (context, memo, table, strategy)**: removed "engineered to", "aligns with the Medical Society of Virginia ... and VHHA", "Precludes bureaucratic delays", "complies strictly", "to clear both chambers without recorded division or contested debate", and "Executive Leadership Priority Measure introduced by the House and Senate Floor Leaders"; strategy section re-nested and reworded as ordinary advocacy planning; "23 community college districts" -> "23 community colleges".

## Open issues (suggested pull requests)

### 1. The COPN exemption addresses equipment and settings that the COPN law does not reach

- **Severity:** substantive
- **Where:** Bill II, enactment 1 (§ 32.1-102.1:4 as renumbered); context bullet on COPN; memo pillar 2; executive order para. 3
- **Problem:** Under § 32.1-102.1:3, a certificate is required only for listed "medical care facilities" (hospitals, nursing homes, certain DBHDS-licensed facilities, and specialized centers or the portion of a physician's office developed for outpatient surgery or listed imaging, radiation, and cardiac services) and for listed "projects". The only equipment trigger is new equipment for cardiac catheterization, CT, MRI, open heart surgery, PET, radiation therapy, stereotactic radiotherapy, or proton beam therapy; the residual capital-expenditure trigger is \$15 million or more (inflation-adjusted) for facilities other than general hospitals (https://law.lis.virginia.gov/vacode/title32.1/chapter4/section32.1-102.1:3/). Federally qualified health centers, rural health clinics, local health department clinics, and free clinics are not listed facilities, and bioimpedance, optical, and metabolic screening devices are not listed equipment. The draft's premise that such devices could "constitute a project" is therefore unsupported; the context section's statement that capital restrictions under COPN limit point-of-care diagnostics is not shown.
- **Suggested PR:** Either delete enactment 1 (and executive order para. 3) and rewrite the context/memo to say COPN is not a barrier, or relabel the provision in the bill title, memo, and table as a declaratory clarification "for the avoidance of doubt" and cite § 32.1-102.1:3 instead of § 32.1-102.1 in subsection B. Drop subsection C unless a specific licensing barrier under § 32.1-123 et seq. can be identified.

### 2. Bill I, enactment 2 overlaps existing recognition statutes and would override them

- **Severity:** substantive
- **Where:** Bill I, enactment 2 (§ 54.1-120 as renumbered); context bullet on DPOR/DHP; memo pillar 1
- **Problem:** Virginia already has (a) § 54.1-205, "Universal License Recognition", for all DPOR boards: recognition of an out-of-state license held at least one year in good standing, with no "substantially equivalent" test, plus work-experience recognition and immediate recognition of neighboring-state licenses for four boards; it excludes "professional services" as defined in § 2.2-4301 (https://law.lis.virginia.gov/vacode/title54.1/chapter2/section54.1-205/); (b) § 54.1-119, expedited licensing and 20-day temporary licenses for military spouses (https://law.lis.virginia.gov/vacode/title54.1/chapter1/section54.1-119/); and (c) § 54.1-2408.4, a 90-day temporary authorization to practice for out-of-state health practitioners hired by listed Virginia facilities, with a duty on the board to expedite the application (https://law.lis.virginia.gov/vacode/title54.1/chapter24/section54.1-2408.4/). The draft's "Notwithstanding any other provision of law" and its "substantially equivalent credentialing standards" condition would sit on top of, and in the DPOR case be stricter than, § 54.1-205. The context section describes the proposal as new reciprocity, which is inaccurate for DPOR boards.
- **Suggested PR:** Recast enactment 2 as (i) an amendment to § 54.1-205 adding a 30-day decision deadline, and (ii) a parallel new section in Chapter 24 of Title 54.1 for health regulatory boards, drafted to coexist with § 54.1-2408.4 and the licensure compacts. Remove the "Notwithstanding" clause. Update the context bullet and memo to acknowledge §§ 54.1-205, 54.1-119, and 54.1-2408.4.

### 3. Placement and overlap of the permit shot-clock within the Administrative Process Act

- **Severity:** substantive
- **Where:** Bill I, enactment 1 (§ 2.2-4033)
- **Problem:** § 2.2-4033 is unused, but the number falls at the end of Article 6 ("Virginia Register of Regulations", §§ 2.2-4031 and repealed 2.2-4032), which is the wrong article for a permit-decision rule (https://law.lis.virginia.gov/vacode/title2.2/chapter40/). Article 3 (Case Decisions) already has § 2.2-4021, under which an agency must decide within 90 days of a proceeding and, after written notice and a further 30 days, the decision is deemed to be in favor of the named party, with federal-law carve-outs for water and air programs (https://law.lis.virginia.gov/vacode/title2.2/chapter40/section2.2-4021/). The draft does not say how its 60-business-day rule relates to § 2.2-4021, and § 2.2-4002 exempts numerous agencies and actions from the chapter altogether (https://law.lis.virginia.gov/vacode/title2.2/chapter40/section2.2-4002/). The bill says "60 business days" while the memo, table, and executive order say "60-day".
- **Suggested PR:** Move the new section into Article 3 (for example § 2.2-4021.1), add a sentence coordinating it with § 2.2-4021, state whether it applies to agencies exempted by § 2.2-4002, and use one time period consistently across the file.

### 4. Emergency clause in Bill III requires a four-fifths vote

- **Severity:** substantive
- **Where:** Bill III, enactment 3 ("That an emergency exists and this act is in force from its passage.")
- **Problem:** Va. Const. art. IV, § 13 allows an earlier effective date only "by a vote of four-fifths of the members voting in each house", with the emergency expressed in the bill (https://law.lis.virginia.gov/constitution/article4/section13/). Nothing in the package explains why a surplus-hardware program is an emergency, and the clause raises the passage threshold for the least contested bill. The strategy section now notes the threshold.
- **Suggested PR:** Delete enactment 3 so the act takes effect July 1, 2027 by default, or keep it and add a short justification to the memo. The explicit "effective on July 1, 2027" clauses in Bills I and II restate the constitutional default and can also be removed.

### 5. Bill III should amend § 2.2-1124 rather than add a parallel section

- **Severity:** substantive
- **Where:** Bill III, enactment 1 (§ 2.2-1124.1); executive order para. 2
- **Problem:** § 2.2-1124.1 is unused, but § 2.2-1124 already governs every step the new section touches: transfers to state entities, donation of surplus computers and related equipment to public schools (B 12 a), donations to political subdivisions, recycling and buy-back of computers and IT assets with disposition policies consistent with VITA security policies (B 16), an annual donation plan, and limits on donations (subsection D) (https://law.lis.virginia.gov/vacode/title2.2/chapter11/section2.2-1124/). Proceeds of surplus sales are addressed in § 2.2-1125. A separate section that imposes a mandatory zero-cost priority order "prior to any public auction ... under § 2.2-1124" without amending § 2.2-1124 leaves the two in tension (for example the \$500 public-purpose donation limit and the agency's share of sale proceeds). The executive order's instruction to "immediately halt" sales may also conflict with existing surplus contracts and with § 2.2-1124's procedures.
- **Suggested PR:** Redraft enactment 1 as amendments to § 2.2-1124 (adding community colleges, public institutions of higher education, and the priority order to subdivision B 12 or a new subdivision, and addressing subsection D), and soften executive order para. 2 to direct DGS to prioritize such transfers "to the extent permitted by § 2.2-1124".

### 6. Bill III, enactment 2 is placed in the VITA chapter and its scope is unclear

- **Severity:** minor
- **Where:** Bill III, enactment 2 (§ 2.2-2012.2 as renumbered)
- **Problem:** An exemption from "state administrative environmental review requirements under Title 10.1" has nothing to do with Chapter 20.1 of Title 2.2 (VITA). The main review it could mean is the environmental impact report for major state projects, which applies only to land acquisition or construction or expansion of a facility costing \$500,000 or more (https://law.lis.virginia.gov/vacode/title10.1/chapter11.1/section10.1-1188/); an interior retrofit would rarely qualify, so the exemption may do nothing.
- **Suggested PR:** Either delete enactment 2 or relocate it to Article 2 of Chapter 11.1 of Title 10.1 as an express exclusion from "major state project", citing § 10.1-1188.

### 7. Single-object rule

- **Severity:** minor
- **Where:** Bill I (permit timelines plus licensing); Bill II (COPN plus Medicaid reimbursement)
- **Problem:** Va. Const. art. IV, § 12 limits a law to one object expressed in its title. Each of Bills I and II joins two loosely related subjects. The constitutional text was not opened in this pass.
- **Suggested PR:** Split Bill I into two bills (APA; Title 54.1) and consider the same for Bill II.

### 8. 2027 is a short session

- **Severity:** minor
- **Where:** Legislative Strategy and Committee Roadmap; executive order lead-in
- **Problem:** Odd-year regular sessions are limited to 30 days unless extended by two-thirds of the members elected to each house (https://law.lis.virginia.gov/constitution/article4/section6/). The strategy section does not mention prefiling or the compressed calendar. Health-profession licensing changes in Bill I would probably also be of interest to House Health and Human Services and Senate Education and Health, not only the General Laws committees.
- **Suggested PR:** Add one sentence on the short session and on likely dual referral of the licensing provisions once the 2027 procedural resolution is published.

## Verified

- § 2.2-4033 does not currently exist (Chapter 40 ends at § 2.2-4032, repealed) - confirmed. Source: https://law.lis.virginia.gov/vacode/title2.2/chapter40/
- § 32.1-330.6 does not currently exist (highest is § 32.1-330.5) and Chapter 10 of Title 32.1 is the DMAS/medical assistance chapter - confirmed. Source: https://law.lis.virginia.gov/vacode/title32.1/chapter10/
- § 2.2-1124.1 does not currently exist; § 2.2-1124 is "Disposition of surplus materials" - confirmed. Source: https://law.lis.virginia.gov/vacode/title2.2/chapter11/
- Chapter 20.1 of Title 2.2 (§ 2.2-2005 et seq.) is the VITA chapter - confirmed. Source: https://law.lis.virginia.gov/vacode/title2.2/chapter20.1/
- Article 1.1 of Chapter 4 of Title 32.1 (§ 32.1-102.1 et seq.) is the Medical Care Facilities Certificate of Public Need article - confirmed. Source: https://law.lis.virginia.gov/vacodefull/title32.1/chapter4/article1.1/
- Chapter 40 of Title 2.2 is the Administrative Process Act - confirmed. Source: https://law.lis.virginia.gov/vacode/title2.2/chapter40/
- § 36-97 et seq. is the Uniform Statewide Building Code (Title 36, Chapter 6) - confirmed. Source: https://law.lis.virginia.gov/vacode/title36/chapter6/section36-97/
- § 27-94 et seq. is the Statewide Fire Prevention Code Act (Title 27, Chapter 9) - confirmed. Source: https://law.lis.virginia.gov/vacode/title27/chapter9/section27-94/
- Chapter 29 of Title 23.1 (§ 23.1-2900 et seq.) is "State Board for Community Colleges and Virginia Community College System" - confirmed. Source: https://law.lis.virginia.gov/vacode/title23.1/chapter29/section23.1-2900/
- The Virginia Community College System has 23 colleges - confirmed. Source: https://www.vccs.edu/about/
- Va. Const. art. V, § 7 is the Governor's executive and administrative powers - confirmed. Source: https://law.lis.virginia.gov/constitution/article5/section7/
- Emergency clause wording and four-fifths threshold; July 1 default effective date - confirmed. Source: https://law.lis.virginia.gov/constitution/article4/section13/
- General Assembly meets the second Wednesday in January; 60 days in even years, 30 in odd years, extendable by up to 30 days - confirmed. Source: https://law.lis.virginia.gov/constitution/article4/section6/
- House committees on General Laws, Health and Human Services, and Appropriations exist (2026 session) - confirmed. Source: https://house.vga.virginia.gov/committees
- Senate committees on General Laws and Technology, Education and Health, and Finance and Appropriations exist (2026 session) - confirmed via secondary source. Source: https://ballotpedia.org/General_Laws_and_Technology_Committee,_Virginia_Senate
- The State Fire Marshal's Office sits within the Department of Fire Programs (§ 9.1-206) - confirmed via the Administrative Code preface. Source: https://law.lis.virginia.gov/admincode/title19/agency15/preface/

## Not verified

- Introduced-bill heading format ("GENERAL ASSEMBLY OF VIRGINIA -- 2027 SESSION", "A BILL to amend ...") - applied from known Legislative Information System convention; no introduced bill could be fetched to confirm the exact header lines.
- "40 campuses" for the Virginia Community College System - the system's page confirmed 23 colleges but did not state a campus count.
- 95 counties and 38 independent cities - not opened in this pass.
- Title 45.2 as the Department of Energy title, Title 28.2 for the Virginia Marine Resources Commission, the three DEQ laws named in Titles 10.1 and 62.1, and Chapter 29 of Title 54.1 (§ 54.1-2900 et seq.) for the Board of Medicine - believed correct, not individually opened.
- Whether the Virginia Marine Resources Commission and other named agencies are subject to the Administrative Process Act at all (which affects whether the Bill I exclusions are needed) - § 2.2-4002 does not list VMRC, but other Code provisions may.
- "Lesser Seal of the Commonwealth" as the customary seal reference in executive orders, and the executive order numbering style - not checked against a current order.
- Committee names and jurisdictions for the 2027 session - set by each house's rules at the start of the session.
- Whether any 2026 legislation (for example the 2026 amendment to § 54.1-205, 2026 c. 448) changed the recognition rules described in open issue 2 beyond what the current Code text shows.
- Stakeholder positions (Medical Society of Virginia, Virginia Hospital & Healthcare Association, VACo, VML, Virginia Chamber, NVTC) - none were checked; the file now states only that they should be briefed.
