# Maine: validation notes

Checked: 2026-11-10 · File: [legislation/maine.md](../legislation/maine.md)

## Corrections applied

- **Bill I, Sec. 2 and section-by-section table**: enacted "10 MRS §8003, sub-§5-A, ¶G" -> now ¶H. Paragraph G already exists (rules for licensing out-of-state licensees through agreements, compacts or other recognition); H is the next free letter. Source: https://legislature.maine.gov/statutes/10/title10sec8003.html
- **Bill II, Sec. 2 and table**: enacted "22 MRS §3174-GGG" -> now §3174-QQQ. §3174-GGG is occupied ("Palliative care reimbursement"); the series currently runs through §3174-PPP. Source: https://legislature.maine.gov/statutes/22/title22ch855sec0.html
- **Section 1, CON bullet**: removed "and § 334-A" as a location for the safe harbor. §334-A is "Nursing facility projects" and no bill in the package touches it. Source: https://legislature.maine.gov/statutes/22/title22ch103-Asec0.html
- **Section 1, first bullet heading**: "Constitutional Balanced Budget" -> "Constitutional Debt Limit". Art. IX, §14 is the debt limit; the draft's own body text describes it that way. (Constitution text not re-fetched; see Not verified.)
- **Memo, fiscal analysis header**: "132nd Maine Legislature" -> "133rd Maine Legislature". The 132nd sat 2024-2026; its committees are documented as 132nd-Legislature bodies, e.g. https://www.mainesenate.org/sen-curry-to-chair-the-newly-formed-housing-and-economic-development-committee-for-the-132nd-maine-state-legislature/
- **All three bill headings**: "TWO THOUSAND TWENTY-SIX" -> "TWO THOUSAND TWENTY-SEVEN" (the 133rd's First Regular Session runs in 2027).
- **Bill amending clauses**: "MRS" -> "MRSA" in the "Sec. X. __ MRSA §__ is enacted/amended" lines, the form Maine LDs use. (Convention applied from knowledge of printed LDs; not re-fetched.)
- **Strategy section**: "Joint Standing Committee on Innovation, Development, Economic Advancement and Business (IDEA)" -> "Housing and Economic Development (HED)". IDEA was merged into HED for the 132nd Legislature. Source: https://www.mainesenate.org/sen-curry-to-chair-the-newly-formed-housing-and-economic-development-committee-for-the-132nd-maine-state-legislature/
- **Strategy section**: Maine Medical Association talking point pointed at "Section 1 of the Health Act" for scope of practice; the clause is in Sec. 2 (new §3174-QQQ, sub-§3). Corrected.
- **Section-by-section table, Bill I §2**: "identical accreditation standards" -> "substantially equivalent licensing standards" (matches the bill text).
- **Executive order**: number "26-XX" and date "1st day of November, 2026" replaced with blanks.
- **Editorial**: removed "engineered to clear ... without ... contested floor debate", "Preempts environmental and forestry disputes", "aligns with the Maine Medical Association", "the Governor's administration's core governing priorities", and the "Uncontested Consent Calendars of both the Senate and House" claim; re-nested the strategy list; re-wrapped one over-long line in Bill II.

## Open issues (suggested pull requests)

### 1. Licensure by endorsement already exists (10 M.R.S. §8003-H and §8003(5-A)(G))

- **Severity:** substantive
- **Where:** Bill I, Sec. 2; Section 1 "Professional Licensing Reciprocity" bullet; memo pillar 1
- **Problem:** 10 M.R.S. §8003-H (PL 2021, c. 167 and c. 289, amended c. 642) already requires the Office of Professional and Occupational Regulation and its boards to issue licenses by endorsement to applicants licensed in another U.S. jurisdiction with substantially equivalent requirements, in good standing, with no cause for denial. §8003(5-A)(G) separately authorizes rules for recognizing out-of-state licensees. The draft presents reciprocity as new. https://legislature.maine.gov/statutes/10/title10sec8003-H.html
- **Suggested PR:** Recast Sec. 2 as an amendment to §8003-H that adds only what is new (the 30-calendar-day decision deadline), drop the duplicated eligibility criteria, and rewrite the context/memo to say the bill adds a deadline to the existing endorsement pathway. Note that §8003-H reaches only OPOR boards; affiliated boards (e.g. Board of Licensure in Medicine, Board of Nursing) are not covered by either the existing section or, clearly, by the draft.

### 2. The CON exemption is legally unnecessary as drafted

- **Severity:** substantive
- **Where:** Bill II, Sec. 1; Section 1 CON bullet; Executive Order item 3
- **Problem:** "Major medical equipment" under 22 M.R.S. §328(16) means a unit or system costing \$3,200,000 or more (indexed annually). Point-of-care screening devices are far below that. In addition, the CON chapter applies to "health care facilities" as defined in §328(8) (hospitals, nursing facilities, dialysis, rehabilitation, ambulatory surgical, independent radiology, cardiac catheterization and cancer treatment centers); FQHCs, rural health clinics, tribal clinics and municipal health departments are not on the list. The exemption therefore exempts something that is not regulated. https://legislature.maine.gov/statutes/22/title22sec328.html and https://legislature.maine.gov/statutes/22/title22sec329.html
- **Suggested PR:** Either delete Sec. 1 and retitle Bill II as a MaineCare reimbursement bill, or keep it expressly as a "for the avoidance of doubt" clarification and say so in the context section and memo. If kept, re-verify the verbatim current text of §329(2-A)(B) (the draft paraphrases subparagraphs (1) and (2) and omits the sentence that replaced equipment must be removed from service).

### 3. Existing surplus-property statute already serves educational institutions

- **Severity:** substantive
- **Where:** Bill III (new 5 M.R.S. §1829-A)
- **Problem:** 5 M.R.S. §1828 already directs DAFS, through the Bureau of General Services, to allow private sales of surplus property to educational institutions, homeless-shelter sponsors and 501(c) nonprofits. The draft creates a parallel zero-cost priority program without amending or cross-referencing §1828, and adds municipalities, which §1828 does not cover. https://legislature.maine.gov/statutes/5/title5sec1828.html
- **Suggested PR:** Add a "Notwithstanding section 1828" clause or amend §1828 directly to add the priority tier and zero-cost transfer for computing equipment; state how the new program orders against existing §1828 purchasers.

### 4. Bill III sweeps in institutions that are not state agencies and waives Title 38 review

- **Severity:** substantive
- **Where:** Bill III, sub-§2 and sub-§4
- **Problem:** Sub-§2 imposes duties on "public higher education institution[s]" (the University of Maine System, MCCS and Maine Maritime Academy are separate public instrumentalities, not executive departments, and are also the intended recipients). Sub-§4 exempts retrofits from "environmental reviews under Title 38", which sits awkwardly beside Bill I's blanket preservation of DEP authority under Title 38.
- **Suggested PR:** Limit sub-§2 to executive branch agencies; narrow or delete sub-§4, or specify which Title 38 review is meant.

### 5. Fire Marshal cross-reference is too narrow

- **Severity:** minor
- **Where:** Bill I, new §10006(3)(D); Section 1 third bullet
- **Problem:** 25 M.R.S. chapter 315 is "Investigation of Fire Hazards and Causes"; it establishes the Office of State Fire Marshal (§2396) and inspection authority (§2392), but construction plan review and permits are located elsewhere in Title 25, Part 6. https://legislature.maine.gov/statutes/25/title25ch315sec0.html
- **Suggested PR:** Change the exclusion to "pursuant to Title 25, Part 6" after confirming the plan-review sections.

### 6. Effective-date sections are unnecessary

- **Severity:** minor
- **Where:** Final section of each bill
- **Problem:** Non-emergency Maine acts take effect 90 days after adjournment of the session by default under the Constitution; Maine bills do not normally carry a section saying so, and "adjournment of the legislature" is imprecise.
- **Suggested PR:** Delete the effective-date sections (or replace with an emergency preamble and clause if earlier effect is wanted, which needs a two-thirds vote of all members elected to each chamber).

### 7. Committee referral for Bill I is uncertain

- **Severity:** minor
- **Where:** Section 7
- **Problem:** The 133rd Legislature's committee structure is not yet set, and it could not be confirmed that occupational-licensing or Administrative Procedure Act bills go to Housing and Economic Development (APA bills have historically gone to State and Local Government or Judiciary; health-profession licensing to Health Coverage, Insurance and Financial Services).
- **Suggested PR:** After Joint Rules are adopted in December 2026, confirm the committee names and jurisdictions and update Section 7.

## Verified

- 22 M.R.S. chapter 103-A (§§326-350-C) is the Maine Certificate of Need Act; §329 is "Certificate of need required"; sub-§2-A covers major medical equipment and ¶B was amended by PL 2011, c. 424, Pt. A, §3 - confirmed. Source: https://legislature.maine.gov/statutes/22/title22sec329.html
- 5 M.R.S. chapter 375 subchapter 5 (Licensing) ends at §10005; §10006 is unoccupied - confirmed. Source: https://legislature.maine.gov/statutes/5/title5ch375sec0.html
- 5 M.R.S. chapter 155-A is "Central Fleet Management and Central Services" (§§1827-1830); §1829 is "Federal surplus property" and §1830 "Central Fleet Management Division"; §1829-A is unoccupied - confirmed. Source: https://legislature.maine.gov/statutes/5/title5ch155-Asec0.html
- 5 M.R.S. chapter 163 is "Office of Information Technology" - confirmed. Source: https://legislature.maine.gov/statutes/5/title5ch163sec0.html
- 12 M.R.S. chapter 206-A covers the Maine Land Use Planning Commission - confirmed. Source: https://legislature.maine.gov/statutes/12/title12ch206-Asec0.html
- 22 M.R.S. chapter 855 ("Aid to Needy Persons") contains the MaineCare §3174 series - confirmed. Source: https://legislature.maine.gov/statutes/22/title22ch855sec0.html
- 10 M.R.S. §8003 governs OPOR and sub-§5-A is the office/board authority subsection - confirmed. Source: https://legislature.maine.gov/statutes/10/title10sec8003.html

## Not verified

- Me. Const. art. IX, §14 (debt limit) and §21 (state mandates: 90% funding or two-thirds vote), art. V, Pt. 1 (executive power), and the convening date of the 133rd Legislature - the Legislature's constitution page returned an error; the descriptions match general knowledge but were not re-read against the text.
- Statutory adjournment dates (June / April) - not checked against 3 M.R.S. §2.
- That DHHS's Division of Licensing and Certification administers CON, and that surplus property sits in a "Central Services" unit of the Bureau of General Services - current organizational charts not checked.
- MCCS "7 campuses" and UMS "7 universities" - not checked against the systems' own sites.
- Verbatim current wording of 22 M.R.S. §329(2-A)(B) as reproduced in Bill II - only a summary of the section could be retrieved.
- Whether a "Governor's bill" in Maine can be placed on a consent calendar in the Senate; the strategy text now refers only to the House Consent Calendar, from general knowledge of House practice.
