# Hawaii: validation notes

Checked: 2026-11-10 · File: [legislation/hawaii.md](../legislation/hawaii.md)

## Corrections applied

- **All three bill headers, memo, fiscal note**: "Thirty-Third Legislature, 2026" -> "Thirty-Fourth Legislature, 2027" (the Thirty-Third Legislature sat in 2025-2026; the legislature's site is already recruiting for the "2027 session"). Source: https://www.capitol.hawaii.gov/legislature/committees.aspx?chamber=H
- **Bills I and II, effective date**: "July 1, 2026" (already past) -> "July 1, 2027".
- **Context, bullet 1**: cited Haw. Const. art. VII, § 5 as the Council on Revenues provision -> § 5 is the balanced-budget "expenditure controls" clause; the Council on Revenues is art. VII, § 7. Heading and text now cite §§ 5, 7, 9, 13 for the right things. Source: https://lrb.hawaii.gov/constitution/
- **Context bullet 2 and fiscal note part II**: described art. VII, § 4 as a ban on gifts/loans of credit to private parties with a "support of the needy" exception (language that is not in the Hawaii Constitution) -> now describes the actual text (public-purpose requirement; grants only pursuant to standards provided by law). "Establishing complete constitutional validity" softened. Source: https://lrb.hawaii.gov/constitution/
- **Fiscal note part III**: art. VIII, § 5 described as prohibiting county mandates "without full state funding" -> now tracks the text ("it shall provide that the State share in the cost"). Source: https://lrb.hawaii.gov/constitution/
- **Context bullet 4, executive order item 4**: "Department of Agriculture (HDOA)" -> "Department of Agriculture and Biosecurity (DAB)" (renamed by Act 236, SLH 2025). Source: https://data.capitol.hawaii.gov/sessions/sessionlaws/Years/SLH2025/SLH2025_Act236.pdf
- **Section-by-section table**: invented new section numbers removed. "§ 91-13.6", "§ 436B-14.7", "§ 346-45", "§ 103D-1301", "§ 27-45" -> "new § 91-___" etc., matching the bills' own "to be appropriately designated" wording. Four of the five numbers are already occupied: § 436B-14.7 (military-spouse licensure by endorsement), § 346-45 (confidentiality of court records), § 103D-1301 (short title, recycled-oil preference part), § 27-45 (broadband-related permits; automatic approval). Sources: https://www.capitol.hawaii.gov/hrscurrent/Vol10_Ch0436-0474/HRS0436B/HRS_0436B-.htm ; https://www.capitol.hawaii.gov/hrscurrent/Vol07_Ch0346-0398/HRS0346/HRS_0346-.htm ; https://www.capitol.hawaii.gov/hrscurrent/Vol02_Ch0046-0115/HRS0103D/HRS_0103D-.htm ; https://www.capitol.hawaii.gov/hrscurrent/Vol01_Ch0001-0042F/HRS0027/HRS_0027-.htm
- **Section-by-section table, Bill I § 2**: "identical accreditation standards" -> "substantially equivalent licensing standards" (what the bill text actually says).
- **Bill III § 1(c)(2)**: "Public school districts" -> "Department of education public schools" (Hawaii has a single statewide school system and no school districts).
- **Strategy**: "House Committee on Health and Homelessness (HLT)" -> "House Committee on Health (HLT)"; "Consumer Protection and Commerce" -> "Consumer Protection & Commerce"; added a note that committees may be reorganized in 2027. Source: https://www.capitol.hawaii.gov/legislature/committees.aspx?chamber=H
- **Executive order preface**: "60-day regular legislative session" -> "60 legislative days", convening the third Wednesday in January. Source: https://lrb.hawaii.gov/constitution/ (art. III, § 10)
- **Editorial**: removed "M.D." after the Governor's title in the memo and the order (it identified the incumbent); executive order number "26-XX" and date "2nd day of November, 2026" replaced with blanks; headings renumbered `## 4.`-`## 7.` and "bill II/III", "SECTION IV: SECTION-by-SECTION" case glitches fixed; hidden private-use Unicode characters (U+EC02/U+EC03 conversion residue) stripped; strategy list nesting repaired; overclaims toned down ("engineered to clear ... without ... contested floor debate", "Preempts environmental and water litigation", "without recorded division", "aligns with the Hawaii Medical Association" as an implied endorsement).

## Open issues (suggested pull requests)

### 1. Bill II § 1 does not match the structure of HRS § 323D-54 and would overwrite an existing exemption

- **Severity:** blocking
- **Where:** Bill II, SECTION 1; every reference to "§ 323D-54(a)(4)" (context, memo, Bill II § 2, table)
- **Problem:** HRS § 323D-54 has no subsections. It is a single sentence ("Nothing in this part ... applies to:") followed by numbered paragraphs, and paragraph (4) is already "Dispensaries or infirmaries in correctional or educational facilities". Act 49, SLH 2026 (HB 2319 CD1, effective July 1, 2026) amended the section again and it now runs to paragraph (17). The draft's "(a) ... (4) ... (b) ... (c) ... (d)" layout with an ellipsis is also not acceptable Ramseyer form: Hawaii bills that amend a section set out the whole section with new text underscored. Sources: https://www.capitol.hawaii.gov/hrscurrent/Vol06_Ch0321-0344/HRS0323D/HRS_0323D-0054.htm ; https://data.capitol.hawaii.gov/sessions/session2026/Bills/HB2319_CD1_.HTM
- **Suggested PR:** Redraft SECTION 1 against the post-Act 49 text: reproduce the full section, add the screening-equipment exemption as a new numbered paragraph before the final "Other facilities or services ..." paragraph (renumbering that one), and move the definition, the chapter 321 licensing carve-out, and the scope-of-practice clause either into that paragraph or into a new section "to be appropriately designated" in chapter 323D. Update the cross-reference in Bill II § 2 and all "(a)(4)" references in the file.

### 2. The CON exemption is largely unnecessary under existing thresholds and exemptions

- **Severity:** substantive
- **Where:** Bill II § 1; context bullet 3; memo pillar 2
- **Problem:** Under HRS § 323D-2 the "expenditure minimum" that triggers certificate-of-need review is \$4,000,000 for capital expenditures, \$1,000,000 for new or replacement medical equipment, and \$400,000 for used medical equipment. Point-of-care screening devices are far below those figures. In addition, § 323D-54 already exempts private practitioner offices and laboratories below the expenditure minimum (paragraphs (1)-(2)), "primary care clinics under the expenditure thresholds" (paragraph (12)), and, since Act 49 of 2026, health care facilities operated by the Department of Health. The claim that SHPDA review currently delays this equipment on the Neighbor Islands is not supported by the statute. Sources: https://www.capitol.hawaii.gov/hrscurrent/Vol06_Ch0321-0344/HRS0323D/HRS_0323D-0002.htm ; https://www.capitol.hawaii.gov/hrscurrent/Vol06_Ch0321-0344/HRS0323D/HRS_0323D-0054.htm ; https://www.capitol.hawaii.gov/session/measure_indiv.aspx?billtype=HB&billnumber=2319&year=2026
- **Suggested PR:** Either reframe Bill II § 1 as a clarifying amendment (and say so in the context section and memo), or drop it and keep only the Med-QUEST reimbursement section. Remove "department of health rural health center" from the list, since DOH-operated facilities are now exempt.

### 3. Bill I § 1 overlaps and partly contradicts existing HRS § 91-13.5

- **Severity:** substantive
- **Where:** Bill I, SECTION 1; memo pillar 1; table row 1
- **Problem:** HRS § 91-13.5 already requires every state and county agency to adopt by rule a maximum time period for "business or development-related" permits, licenses, and approvals, and provides that an application not acted on in that period "shall be deemed approved". Its definition expressly covers approvals under chapters 342B, 342D, and 342J, which the draft's new section excludes, and it excludes the Public Utilities Commission and federally delegated programs, which the draft does not. Adding a second, differently scoped deemed-approval section alongside it would leave two inconsistent rules in chapter 91. Source: https://www.capitol.hawaii.gov/hrscurrent/Vol02_Ch0046-0115/HRS0091/HRS_0091-0013_0005.htm
- **Suggested PR:** Convert SECTION 1 into an amendment of § 91-13.5 (for example, adding a 60-business-day default where an agency has not adopted a maximum period by rule), reconcile the exclusion lists, and keep the § 91-13.5(f) exclusions for the PUC and federally delegated programs.

### 4. Executive order item 3 asks agencies to declare a statutory exemption by "guidance"

- **Severity:** substantive
- **Where:** Companion Executive Order, paragraph 3
- **Problem:** Exemptions from certificate of need are fixed by HRS § 323D-54. The only administrative route to add one is the final paragraph of that section: exemption "by rules pursuant to section 323D-62", adopted by the agency through the statewide council under chapter 91 rulemaking. An executive order or informal guidance cannot create an exemption. Source: https://www.capitol.hawaii.gov/hrscurrent/Vol06_Ch0321-0344/HRS0323D/HRS_0323D-0054.htm
- **Suggested PR:** Rewrite paragraph 3 to request that SHPDA (a) publish guidance on how the existing expenditure minimums and exemptions apply to this equipment and (b) consider initiating rulemaking under § 323D-62.

### 5. Bill I § 2 does not account for the existing endorsement sections

- **Severity:** minor
- **Where:** Bill I, SECTION 2
- **Problem:** Chapter 436B already has §§ 436B-14.6 and 436B-14.7 on licensure by endorsement or reciprocity (limited to nonresident military spouses, with expedited processing and temporary licenses). The draft adds a general 30-day endorsement rule without referring to them. Hawaii has no general universal-recognition statute, so the bill is not duplicative, but the three sections should be read together. Source: https://www.capitol.hawaii.gov/hrscurrent/Vol10_Ch0436-0474/HRS0436B/HRS_0436B-.htm
- **Suggested PR:** Add "in addition to sections 436B-14.6 and 436B-14.7" (or fold the military-spouse provisions into the new section) and state how § 436B-3 ("prevailing provisions") applies when a board's own chapter sets different endorsement requirements.

### 6. Bill headings and closing sections do not follow Hawaii bill form

- **Severity:** minor
- **Where:** All three bills
- **Problem:** Hawaii bills are chamber-specific ("THE SENATE" with "S.B. NO." or "HOUSE OF REPRESENTATIVES" with "H.B. NO."), not "SENATE/HOUSE BILL NO.", and bills adding or amending statutory text carry a Ramseyer section such as "New statutory material is underscored." before the effective-date section (see any enrolled bill). Source: https://data.capitol.hawaii.gov/sessions/session2026/Bills/HB2319_CD1_.HTM
- **Suggested PR:** Produce separate Senate and House versions or a neutral placeholder heading, and add the Ramseyer section to each bill.

### 7. Bill III § 2 puts a chapter 343 exemption in chapter 27

- **Severity:** minor
- **Where:** Bill III, SECTION 2
- **Problem:** The section exempts retrofits from "supplementary state administrative and environmental reviews under chapter 343". "Supplementary state administrative ... reviews" is undefined, and exemptions from environmental review are normally found in chapter 343 and its exemption rules rather than in the ETS part of chapter 27, where a reader of chapter 343 would not find it.
- **Suggested PR:** Limit the text to chapter 343, and either move it to chapter 343 or add a cross-reference there; confirm with counsel whether interior alterations of existing buildings are already covered by the existing exemption classes.

## Verified

- HRS § 91-13.5 exists and is the automatic-approval statute for business or development-related permits - confirmed. Source: https://www.capitol.hawaii.gov/hrscurrent/Vol02_Ch0046-0115/HRS0091/HRS_0091-0013_0005.htm
- HRS chapter 436B is the "Uniform Professional and Vocational Licensing Act" - confirmed. Source: https://www.capitol.hawaii.gov/hrscurrent/Vol10_Ch0436-0474/HRS0436B/HRS_0436B-.htm
- HRS § 323D-54 is headed "Exemptions from certificate of need requirements" - confirmed. Source: https://www.capitol.hawaii.gov/hrscurrent/Vol06_Ch0321-0344/HRS0323D/HRS_0323D-0054.htm
- HRS chapter 103D contains Part XI (Federal and State Surplus Property) and Part XII (Inventory Management; State and County Property) - confirmed. Source: https://www.capitol.hawaii.gov/hrscurrent/Vol02_Ch0046-0115/HRS0103D/HRS_0103D-.htm
- HRS § 27-43 establishes the Office of Enterprise Technology Services - confirmed. Source: https://www.capitol.hawaii.gov/hrscurrent/Vol01_Ch0001-0042F/HRS0027/HRS_0027-.htm
- Haw. Const. art. VII, § 9 (expenditure ceiling), § 12 (definitions; issuance of indebtedness), § 13 (debt limit); art. V, §§ 1 and 5 (executive power); art. XI, §§ 1 and 7 (conservation; water resources); art. VIII, § 5 (transfer of mandated programs) - confirmed. Source: https://lrb.hawaii.gov/constitution/
- Senate committees CPN (Commerce and Consumer Protection) and HHS (Health and Human Services); House committees CPC, HLT, FIN - confirmed for the 2026 session. Sources: https://www.capitol.hawaii.gov/legislature/committees.aspx?chamber=S ; https://www.capitol.hawaii.gov/legislature/committees.aspx?chamber=H
- Enacting clause "BE IT ENACTED BY THE LEGISLATURE OF THE STATE OF HAWAII:" and the "A BILL FOR AN ACT" caption - confirmed against an enrolled 2026 bill. Source: https://data.capitol.hawaii.gov/sessions/session2026/Bills/HB2319_CD1_.HTM

## Not verified

- Chapter subjects cited in the context section and Bill I exclusions (HRS chapters 132, 171, 174C, 342B, 342D, 342J, 343, 37, 39, 453; "Title 11") - not individually opened; they match general knowledge of the HRS but were not checked against the code site in this pass.
- Seven University of Hawaii community colleges and the five named Native Hawaiian Health Care Systems - consistent with general knowledge, not checked against uh.edu or Papa Ola Lōkahi's site.
- Whether a fingerprint-based FBI check for every endorsement applicant (Bill I § 2(a)(2)) needs a matching amendment to HRS § 846-2.7 (the list of authorized criminal history record checks) - not checked; a contributor should confirm before filing.
- The fiscal note is styled as a joint Department of Budget and Finance / Legislative Reference Bureau "fiscal impact and expenditure ceiling statement". Whether either office issues documents of that kind for individual bills was not confirmed; Hawaii is generally understood not to have a routine fiscal-note process.
- Whether Hawaii executive orders are numbered "YY-NN" - not confirmed; the number was left blank.
- Consent-calendar practice in each chamber - not checked against the current Senate and House rules.
