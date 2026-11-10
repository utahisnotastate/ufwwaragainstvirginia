# Michigan: validation notes

Checked: 2026-11-10 · File: [legislation/michigan.md](../legislation/michigan.md)

## Corrections applied

- **Bill II (title, section, cross-references) and table**: new Social Welfare Act "section 109o" (MCL 400.109o) -> section 109u (MCL 400.109u). 400.109o is occupied ("Medical assistance coverage; blood pressure monitor"); 400.109p and 400.109t also exist, so 109u is the first letter after the highest one in use. Source: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-280-1939-COUNTY-DEPARTMENT-OF-SOCIAL-SERVICES
- **Bill III (title, sections, cross-reference) and table**: new "sections 267b and 267c" -> sections 267a and 267b. No section 267a exists, so the draft skipped a letter. Source: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-431-1984-2
- **Bill I, Sec. 46a(3)(d)**: Fire Prevention Code range "MCL 29.1 to 29.35" -> "MCL 29.1 to 29.33". The act ends at 29.34, which is repealed; there is no 29.35. Source: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Act-207-of-1941
- **Bill headings**: "2026 REGULAR SESSION" -> "2027 REGULAR SESSION"; fiscal analysis "(103rd Michigan Legislature)" -> "(104th Michigan Legislature)". The 103rd Legislature is the 2025-2026 Legislature. Source: https://www.senate.michigan.gov/information/committees/all-committees/2025-2026
- **Memo pillar 2 and fiscal analysis**: "Medical Services Administration" removed; text now refers to MDHHS and its Medicaid program. The Medical Services Administration was abolished by Executive Order 2021-14 and its successor was renamed again in March 2022. Sources: https://www.michigan.gov/whitmer/news/state-orders-and-directives/2021/10/14/executive-order-no--2021-14-department-of-health-and-human-services-executive-reorganization and https://www.michigan.gov/mdhhs/inside-mdhhs/newsroom/2022/03/03/mdhhs-realigns-to-improve-coordination-of-behavioral-health-services
- **Section 1, memo, fiscal analysis, executive order**: hardware was said to go "to the Michigan Community College Association" and to a "Michigan Community College System". MCCA is a membership association and Michigan has no community college system; the text now says "Michigan's community colleges".
- **Section-by-section table, Bill I**: "identical accreditation standards" -> "substantially equivalent licensing standards" (matches the bill text).
- **Strategy section**: scope-of-practice talking point pointed at "Section 1 of the Health Act"; now cites section 22210a(4) of Bill II.
- **Executive order**: number "2026-XX" and date "1st day of November, 2026" replaced with blanks.
- **Editorial**: removed "minimal legislative friction", "align with the Michigan Health & Hospital Association", "aligns with the Michigan State Medical Society", "the Governor's administration's prime governing priorities", "Governor's Floor Leaders", and the "Uncontested Consent Calendars ... without recorded division or contested debate" claim; re-nested the strategy list.

## Open issues (suggested pull requests)

### 1. Bills I and II each amend more than one act

- **Severity:** blocking
- **Where:** Bill I (amends 1969 PA 306, 1980 PA 299 and 1978 PA 368); Bill II (amends 1978 PA 368 and 1939 PA 280)
- **Problem:** Michigan bills are drafted one act per bill, with related bills tie-barred, consistent with the title-object clause (Const 1963, art IV, § 24). A single bill "to amend" three acts would not be drafted that way by the Legislative Service Bureau. (Stated from knowledge of Michigan drafting practice; confirm with LSB.) Bill I also omits the "(MCL ... to ...)" range that Michigan titles carry after each act name.
- **Suggested PR:** Split Bill I into three bills and Bill II into two, add tie-bar enacting sections, and add the MCL ranges to each title. Update the memo, table and strategy section to match.

### 2. The CON exemption is legally unnecessary

- **Severity:** substantive
- **Where:** Bill II, Sec. 22210a; Section 1 CON bullet; Executive Order item 3
- **Problem:** Part 222 requires a certificate only for the activities in MCL 333.22209. "Covered clinical service" (MCL 333.22203(10)) is a closed list (NICU, open heart surgery, transplants, lithotripsy, megavoltage radiation, PET, surgical services, cardiac catheterization, MRI, CT, air ambulance, child/adolescent psychiatric programs, plus anything the Commission designates), and a "covered capital expenditure" is \$2,500,000 or more (indexed) by a health facility in a clinical service area, excluding nonfixed medical equipment. Point-of-care screening devices in FQHCs, rural health clinics and health departments fall under none of these. The context section's phrase "does not constitute a 'covered clinical service' or capital expenditure requiring a CON" describes current law, not a change. Source: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-333-22203
- **Suggested PR:** Either drop Sec. 22210a and present Bill II as a Medicaid reimbursement bill, or keep it expressly as a prospective limit on the Commission's power to designate these devices under section 22215(1)(a) and say so. Also remove subsection (3) ("hospital outpatient facility licensing or ambulatory surgical facility classification"), which refers to licensing categories outside Part 222.

### 3. Existing reciprocity law is not acknowledged

- **Severity:** substantive
- **Where:** Bill I, Sec. 215 and Sec. 16187; Section 1 LARA bullet
- **Problem:** Health professions already have a general reciprocity section, MCL 333.16186 (last amended by 2020 PA 329), plus MCL 333.16186a (armed forces, veterans, dependents) and several licensure compacts at 333.16187a-16190. The Occupational Code has MCL 339.217 (licensure without examination for service members, veterans and dependents, added by 2021 PA 26), and individual articles have their own reciprocity provisions. The draft adds parallel sections "notwithstanding" these without amending or cross-referencing them. Sources: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-333-16186 and https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-339-217
- **Suggested PR:** For health professions, amend section 16186 to add the 30-day deadline instead of adding 16187. For the Occupational Code, state how the new section relates to section 217 and the article-specific reciprocity provisions. Rewrite the context bullet to say Michigan has profession-by-profession reciprocity and that the bill adds a uniform deadline.

### 4. Shot-clock is placed in the rulemaking chapter and ignores existing deadlines

- **Severity:** substantive
- **Where:** Bill I, Sec. 46a (MCL 24.246a)
- **Problem:** Section 46 of the Administrative Procedures Act (MCL 24.246) is in Chapter 3, "Procedures for Processing and Publishing Rules". Licensing is Chapter 5 (MCL 24.291-24.292). The number 24.246a is free, but the placement is wrong for the subject. Separately, Michigan enacted a large package in 2004 (e.g. 2004 PA 267, 277-285, 325) that put processing deadlines, with fee-refund remedies, into individual licensing and permitting statutes; the draft does not say how a general 60-business-day deemed approval interacts with those. Sources: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-306-1969-3 , https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-306-1969-5 , https://www.legislature.mi.gov/documents/2003-2004/publicact/pdf/2004-PA-0282.pdf
- **Suggested PR:** Renumber as section 92a or 93 in Chapter 5 after confirming the number is free, and add a clause stating whether the new section supersedes or yields to act-specific processing deadlines. Also reconcile the label "60-day" with the bill's "60 business days".

### 5. Section 215 reuses a repealed Occupational Code section number

- **Severity:** minor
- **Where:** Bill I, Sec. 215 (MCL 339.215), and the cross-reference in Sec. 16187
- **Problem:** MCL 339.215 and 339.216 were repealed by 1994 PA 257. Michigan drafting normally avoids reusing a repealed number. Article 2 currently ends at 339.217. Source: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-299-1980-2
- **Suggested PR:** Renumber to section 217a or 218 after confirming with the current code, and update the cross-reference in the Public Health Code section.

### 6. Existing surplus-property section is bypassed

- **Severity:** substantive
- **Where:** Bill III, Sec. 267a
- **Problem:** MCL 18.1267 already authorizes the department to donate surplus property to nonprofit entities, sell it to units of local government, or sell it publicly, and to recover handling costs. It has no school or college priority, so the policy is new, but the draft adds a zero-cost priority tier without amending section 267 or addressing its cost-recovery language. It also puts duties on "public postsecondary educational institution[s]", although section 267 covers state agencies, and Michigan's public universities are constitutionally autonomous (Const 1963, art VIII, §§ 5-6). Source: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-18-1267
- **Suggested PR:** Amend section 267 directly (or add "Notwithstanding section 267"), limit the duty to state agencies, and make university and college participation voluntary as recipients only.

### 7. Committee names are from the 2025-2026 Legislature

- **Severity:** minor
- **Where:** Section 7
- **Problem:** The Senate Committee on Economic and Community Development is confirmed for 2025-2026 (https://www.senate.michigan.gov/information/committees/all-committees/2025-2026). House committee names and all 2027-2028 committees could not be confirmed; committee structures are reset each Legislature.
- **Suggested PR:** Update Section 7 once both chambers adopt 2027-2028 committee structures in January 2027.

## Verified

- Part 222 of the Public Health Code begins at MCL 333.22201; the Certificate of Need Commission is created by MCL 333.22211; 333.22210a is unoccupied - confirmed. Source: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-368-1978-17-222
- MCL 333.16187 is unoccupied (16187a and 16187d exist) - confirmed. Source: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-368-1978-15-161
- MCL 24.246a is unoccupied - confirmed. Source: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-306-1969-3
- MCL 18.1267 governs disposition of surplus state personal property under the Management and Budget Act, 1984 PA 431 - confirmed. Source: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-18-1267
- Occupational Code is 1980 PA 299; Fire Prevention Code is 1941 PA 207 beginning at MCL 29.1 - confirmed. Sources: https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-299-1980-2 and https://www.legislature.mi.gov/Laws/MCL?objectName=mcl-Act-207-of-1941

## Not verified

- Const 1963, art IX, §§ 25-34 (Headlee), § 29 (state mandates), § 15 (borrowing), art V, § 20 (expenditure reductions), art V, § 1 - consistent with general knowledge; constitutional text not fetched this pass.
- "28 community colleges" - not checked against MCCA or state sources.
- NREPA range "MCL 324.101 to 324.90106" and Community College Act range "MCL 389.1 to 389.195" - standard citation forms, not re-fetched.
- "MCL 400.105 et seq." as the Medicaid portion of the Social Welfare Act - not fetched.
- That bill headings in Michigan carry a "REGULAR SESSION" line - printed Michigan bills normally show only the bill number, date and sponsors; left as a placeholder heading.
- The enacting-section wording "takes effect 90 days after the date it is enacted into law" and the two-thirds vote for immediate effect (art IV, § 27) - believed to match current practice; not fetched.
- Current name of the MDHHS administration that runs Medicaid in late 2026 - the draft now avoids naming it.
