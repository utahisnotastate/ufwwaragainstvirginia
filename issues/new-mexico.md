# New Mexico: validation notes

Checked: 2026-11-10 · File: [legislation/new-mexico.md](../legislation/new-mexico.md)

## Corrections applied

- **Memo salutation, memo first paragraph, executive order introduction**: named the sitting Governor three times (including the garbled "the Lujan the Governor's administration's prime governing priorities") -> "Governor" / "the Governor" / neutral wording. The office changes hands on January 1, 2027.
- **Bill headers, memo, fiscal note**: "Fifty-Seventh Legislature, Second Regular Session, 2026" (adjourned) -> "Fifty-Eighth Legislature, First Session, 2027" (60-day session). Bills I and II effective date "July 1, 2026" -> "July 1, 2027".
- **Context, memo, Bill II title and Sec. 1, table, executive order item 3**: health facility licensing cited to "§ 24-1-5" of the "Public Health Act" and attributed to the Department of Health -> "§ 24A-1-5" of the "Health Care Code", administered by the Health Care Authority. Licensing provisions were recompiled into Chapter 24A, where "authority" means the health care authority; executive order item 3 now directs HCA (in consultation with DOH) rather than DOH. Sources: https://law.justia.com/codes/new-mexico/chapter-24a/article-1/section-24a-1-5/ ; https://law.justia.com/codes/new-mexico/chapter-24a/article-1/section-24a-1-2/
- **Everywhere**: "Health Care Authority Department" -> "Health Care Authority" (current statutory name). Source: https://law.justia.com/codes/new-mexico/chapter-24a/article-1/section-24a-1-2/
- **Bill II Sec. 1 and cross-references, context, memo, table**: new section "24-1-5.11" -> "24A-1-21". Section 24-1-5.11 is occupied (medication-assisted treatment program fund); the Health Care Code currently ends at 24A-1-20. Sources: https://law.justia.com/codes/new-mexico/chapter-24/article-1/section-24-1-5-11/ ; https://law.justia.com/codes/new-mexico/chapter-24a/article-1/
- **Bill II Sec. 2, table**: new section "27-2-12.33" -> "27-2-12.38". Sections 27-2-12.33 through 27-2-12.37 are occupied. Source: https://law.justia.com/codes/new-mexico/chapter-27/article-2/
- **Bill I Sec. 2, table**: new section "61-1-37" -> "61-1-38". Section 61-1-37 is occupied (residency not a requirement for licensure). Source: https://law.justia.com/codes/new-mexico/chapter-61/article-1/
- **Bill III Sec. 2, table**: new section "9-27-14" -> "9-27-28". Section 9-27-14 is occupied (radio communications); the article currently ends at 9-27-27. Source: https://law.justia.com/codes/new-mexico/chapter-9/article-27/
- **Context, memo, Bill III Sec. 1 A**: "General Services Department State Purchasing Division / Property Control Division" -> "surplus property bureau of the transportation services division of the general services department", the unit that §§ 13-6-1, 13-6-2 and 13-6-6 designate for state surplus property. Sources: https://law.justia.com/codes/new-mexico/chapter-13/article-6/section-13-6-6/ ; https://law.justia.com/codes/new-mexico/chapter-13/article-6/section-13-6-2/
- **Context, memo, table, fiscal note, executive order**: § 13-6-2 given an invented heading ("Sale or Disposition of Property by State Agencies to Other State Agencies, Higher Education Institutions, or School Districts") and cited alone -> actual subject, citing §§ 13-6-1 and 13-6-2 together (13-6-1 is the section that governs obsolete tangible personal property). Source: https://law.justia.com/codes/new-mexico/chapter-13/article-6/section-13-6-1/
- **Context bullet 4, fiscal note part III**: local-mandate rule cited to "NMSA 1978, § 6-4-1 et seq." (which concerns capital programs) -> N.M. Const. art. X, § 8, described as what it is (unfunded state rules or regulations imposed on counties and cities). Sources: https://law.justia.com/codes/new-mexico/chapter-6/article-4/section-6-4-1/ ; https://law.justia.com/constitution/new-mexico/article-x/section-8/
- **Context bullet 1 heading**: "Balanced Budget Inviolability" -> "Appropriations Framework" (art. IV, § 30 requires payments from the treasury to rest on appropriations; it is not a balanced-budget clause). Source: https://law.justia.com/constitution/new-mexico/article-iv/section-30/
- **Context, Bill I Sec. 1 C(4), executive order item 4**: "State Fire Marshal Division of the Department of Homeland Security and Emergency Management" -> "state fire marshal's office" of the "homeland security and emergency management department". Source: https://law.justia.com/codes/new-mexico/chapter-59a/article-52/section-59a-52-1/
- **Strategy**: "Senate Corporations and Transportation Committee" -> "Senate Tax, Business and Transportation Committee". Source: https://www.nmlegis.gov/committee/standing_committee?committeeCode=stbtc
- **Strategy**: "Association of Commerce and Industry (ACI) & New Mexico Chamber of Commerce" (one organization listed as two) -> "New Mexico Chamber of Commerce (formerly the Association of Commerce and Industry)". Source: https://www.abqjournal.com/business/new-mexico-chamber-of-commerce-ceo-to-step-down/3140532 (rename confirmed only through secondary sources)
- **Executive order**: "2026-XXX" and "THIS 1ST DAY OF NOVEMBER, 2026" -> "2027-XXX" and a blank 2027 date; "TESTIFY UNDER MY HAND" -> "WITNESS MY HAND"; "sovereign tribal colleges" -> "tribal colleges".
- **Context, memo, table, fiscal note, strategy**: "Inviolability", "engineered to clear both [chambers] without procedural delays or contested floor debate", "complies strictly/fully", "establishing full constitutional validity", "Preempts ... litigation", "ensuring zero interference", "100% voluntary", "Secure early endorsements", "Mobilize" toned down; table no longer says the bill "aligns with" the New Mexico Medical Society; "identical accreditation standards" -> "substantially equivalent licensing standards"; "Executive Leadership Proposal sponsored by the Governor's Floor Leaders" replaced with ordinary sponsorship and a note on the two-thirds emergency-clause vote. Strategy bullets re-nested.

## Open issues (suggested pull requests)

### 1. Bill I, Sec. 1 is placed in the wrong act

- **Severity:** blocking
- **Where:** Bill I, Sec. 1 (new § 14-4-12); memo Pillar 1
- **Problem:** The State Rules Act (Chapter 14, Article 4) governs the filing and publication of agency rules, the New Mexico Register, and the Administrative Code. It has no licensing or adjudication provisions, so "standard revocation proceedings under the State Rules Act" refers to something that does not exist, and a permit shot clock has no connection to the act's subject. The number 14-4-12 is unused. Source: https://law.justia.com/codes/new-mexico/chapter-14/article-4/
- **Suggested PR:** Enact Sec. 1 as a free-standing act with its own short title and definitions (or within the Administrative Procedures Act, Chapter 12, Article 8, noting its limited coverage), and refer to revocation "pursuant to the law governing the permit". Drop the pre-assigned section numbers in all three bills: New Mexico bills enact "a new section of the ___ Act" and leave compilation numbers to the compilation commission.

### 2. Expedited licensure within 30 days is already law

- **Severity:** substantive
- **Where:** Bill I, Sec. 2; memo Pillar 1
- **Problem:** Section 61-1-31.1 of the Uniform Licensing Act already requires a board to process a complete application and issue an expedited licence to a qualified out-of-state licensee "as soon as practicable but no later than thirty days", with background-check provisions and a board-maintained list of disapproved jurisdictions; § 61-1-34 covers military families. The draft section duplicates this with different conditions "notwithstanding any other provision of law". Source: https://law.justia.com/codes/new-mexico/chapter-61/article-1/section-61-1-31-1/
- **Suggested PR:** Delete Sec. 2, or replace it with a narrow amendment to § 61-1-31.1 identifying what is actually new (for example, boards outside the Uniform Licensing Act), and correct the memo.

### 3. No certificate of need, and the licensing exemption may be unnecessary

- **Severity:** substantive
- **Where:** Bill II, Sec. 1; context bullet 2; executive order item 3
- **Problem:** New Mexico has no CON program, so the package's "CON exemption" pillar reduces here to a facility-licensing clarification. Section 24A-1-5 licenses health facilities, not devices; nothing found requires a separate facility licence, a state clinical-laboratory licence, or ambulatory surgical center classification because a licensed or licence-exempt clinic adds a non-invasive screening device. Tribal and federally operated clinics are generally outside state facility licensing in any case. Source: https://law.justia.com/codes/new-mexico/chapter-24a/article-1/section-24a-1-5/
- **Suggested PR:** Identify the specific rule or licence category the exemption removes, or recast Sec. 1 expressly as a clarification and trim the tribal-clinic clause to a non-interference statement.

### 4. Bill III overlaps §§ 13-6-1, 13-6-2 and 13-6-6 and raises an Anti-Donation question for some recipients

- **Severity:** substantive
- **Where:** Bill III, Sec. 1; executive order item 2; fiscal note part II
- **Problem:** Existing law already (a) allows negotiated sale or donation of obsolete property to other state agencies, local public bodies, school districts and municipalities, (b) gives the surplus property bureau a right of first refusal on state agency property, and (c) sets findings, committee approval, notice to the State Auditor, and a \$30,000 resale-value ceiling for § 13-6-1 dispositions. The draft adds a parallel program without amending those sections or their approval steps. Existing § 13-6-1(D) authorises only negotiated sale, not donation, to tribal governmental units, and the listed colleges (SIPI is federally operated; Navajo Technical University and the Institute of American Indian Arts are tribally or federally chartered) are not state agencies, local public bodies or school districts, so a zero-cost transfer to them is not covered by the cited statutes and needs its own Anti-Donation Clause analysis. "State educational institution" recipients are named in N.M. Const. art. XII, § 11, which the draft does not cite. Sources: https://law.justia.com/codes/new-mexico/chapter-13/article-6/section-13-6-1/ ; https://law.justia.com/codes/new-mexico/chapter-13/article-6/section-13-6-2/
- **Suggested PR:** Redraft Sec. 1 as amendments to §§ 13-6-1 and 13-6-2 (education-first priority for functional computing equipment; express authority for the tribal-college transfers with a stated constitutional basis), and soften the fiscal note and executive order, which cannot waive the statutory approval steps.

### 5. Bill III, Sec. 2 placement and scope

- **Severity:** minor
- **Where:** Bill III, Sec. 2 (new § 9-27-28)
- **Problem:** The Department of Information Technology Act is an odd home for an exemption of school, municipal and "tribal facilities" from "supplementary state administrative and environmental reviews"; the State has limited review authority over tribal facilities to begin with, and the clause has none of Bill I's life-safety carve-outs.
- **Suggested PR:** Delete Sec. 2 or move a narrowed version into the surplus-property section with the State Fire Marshal and construction-code carve-outs.

### 6. Bill form

- **Severity:** minor
- **Where:** All three bills
- **Problem:** New Mexico bill headers read "SENATE BILL / 58TH LEGISLATURE - STATE OF NEW MEXICO - FIRST SESSION, 2027 / INTRODUCED BY"; new material is marked "[NEW MATERIAL]" and section headings are not pre-numbered. Committee routing for licensing bills may differ from that shown (the House Commerce and Economic Development Committee and the Senate Tax, Business and Transportation Committee are plausible but assigned by leadership).
- **Suggested PR:** Conform to Legislative Council Service drafting style before filing.

## Verified

- N.M. Const. art. X, § 8 (unfunded mandates by state rule or regulation) and art. IV, § 30 (payments from the treasury on appropriation and warrant) - confirmed. Sources: https://law.justia.com/constitution/new-mexico/article-x/section-8/ ; https://law.justia.com/constitution/new-mexico/article-iv/section-30/
- §§ 13-6-1 and 13-6-2 (disposition of public property, including donation to other state agencies, local public bodies and school districts) - confirmed. Sources above.
- Chapter 27, Article 2 is the Public Assistance Act; Chapter 61, Article 1 is the Uniform Licensing Act; Chapter 9, Article 27 is the Department of Information Technology Act; Chapter 14, Article 4 is the State Rules Act; § 13-6-2.3 and § 14-4-12 are unused - confirmed. Sources: https://law.justia.com/codes/new-mexico/chapter-27/article-2/ ; https://law.justia.com/codes/new-mexico/chapter-61/article-1/ ; https://law.justia.com/codes/new-mexico/chapter-9/article-27/ ; https://law.justia.com/codes/new-mexico/chapter-13/article-6/
- State fire marshal's office in Chapter 59A, Article 52, under the homeland security and emergency management department - confirmed. Source: https://law.justia.com/codes/new-mexico/chapter-59a/article-52/section-59a-52-1/
- Enacting clause "BE IT ENACTED BY THE LEGISLATURE OF THE STATE OF NEW MEXICO:" and emergency-clause wording - consistent with New Mexico bill form.

## Not verified

- Repeal of the certificate-of-need statute "in 1983" - widely reported, but no primary source was retrieved.
- N.M. Const. art. IX, § 14 (Anti-Donation Clause), art. IX, § 8 (state debt), art. V, § 4 (executive power), and session lengths (60 days odd years, 30 days even years) - text not retrieved in this pass; consistent with general knowledge.
- Whether a stale copy of § 24-1-5 remains compiled alongside § 24A-1-5 (the secondary source still shows both); the Health Care Code version is the one that names the authority.
- Environmental Improvement Act (74-1-1), Air Quality Control Act (74-2-1), Water Quality Act (74-6-1), Oil and Gas Act (70-2-1), Chapter 72 (State Engineer), Chapter 61, Article 6 (Medical Practice Act) - not individually opened.
- "Turquoise Care" as the current Medicaid managed-care name; the community college, university and tribal college lists; association names (NMOGA, NMMS, NMHA, New Mexico Association of Counties / New Mexico Counties, NMML, NMICC, Council of University Presidents); House committee names for 2027.
- Governor's office address.
