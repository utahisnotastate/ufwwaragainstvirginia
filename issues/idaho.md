# Idaho: validation notes

Checked: 2026-11-10 · File: [legislation/idaho.md](../legislation/idaho.md)

## Corrections applied

- **All three bill headers, memo, fiscal note**: "Sixty-eighth Legislature, Second Regular Session – 2026" -> "Sixty-ninth Legislature, First Regular Session – 2027" (the 2026 session was the second regular session of the Sixty-eighth; bills are numbered "from the first through the second regular sessions" of each legislature). Source: https://legislature.idaho.gov/statutesrules/jointrules/
- **Bills I and II, effective date**: "July 1, 2026" (past) -> "July 1, 2027"; bill titles changed from "PROVIDING AN EFFECTIVE DATE" to "DECLARING AN EMERGENCY AND PROVIDING AN EFFECTIVE DATE" so the title matches the emergency clause in SECTION 3. Source: https://legislature.idaho.gov/statutesrules/idconst/ArtIII/Sect22/
- **Bill II § 2, new section number (title, text, table)**: "56-267" -> "56-277". Section 56-267 is already "Medicaid eligibility expansion"; chapter 2 of title 56 currently ends at 56-276. Source: https://legislature.idaho.gov/statutesrules/idstat/Title56/T56CH2/
- **Bill III § 1, new section number (title, text, cross-reference, table)**: "67-5732B" -> "67-5732C". Section 67-5732B is already "Governor's housing committee personal property exempt from act". Source: https://legislature.idaho.gov/statutesrules/idstat/Title67/T67CH57/
- **Bill III § 2, new section number (title, text, table)**: "67-834" -> "67-838". Section 67-834 is already "Definitions" (integrated property records system); chapter 8 of title 67 currently ends at 67-837. Source: https://legislature.idaho.gov/statutesrules/idstat/Title67/T67CH8/
- **Context bullet 4, memo, fiscal note headings, strategy**: "I.C. § 67-458" cited as a local-mandate fiscal-impact requirement -> "Joint Rule 18". Section 67-458 is the definitions section for the Joint Legislative Oversight Committee and has nothing to do with fiscal notes; the fiscal-note requirement (including local-government impact, prepared by the bill's proponent) is Joint Rule 18. Sources: https://legislature.idaho.gov/statutesrules/idstat/Title67/T67CH4/ ; https://legislature.idaho.gov/statutesrules/jointrules/
- **Context bullet 1**: "triggers an immediate adverse fiscal note from the Legislative Services Office" -> fiscal notes are the sponsor's responsibility under Joint Rule 18; reworded. Source: https://legislature.idaho.gov/statutesrules/jointrules/
- **Bill I § 1(3)(c), context bullet 3, memo, table**: Department of Lands dredge-mining and reclamation permits cited to title 58 only -> "title 47 or title 58" (dredge mining is title 47, chapter 13; mined land reclamation is title 47, chapter 15). Source: https://legislature.idaho.gov/statutesrules/idstat/Title47/
- **Memo pillar 2**: I.C. Title 39, Chapter 13 "(Hospital Licenses and Inspection)" -> "(Hospitals)", the current chapter heading. Source: https://legislature.idaho.gov/statutesrules/idstat/Title39/T39CH13/
- **Section-by-section table, Bill I § 2**: "identical accreditation standards" -> "substantially equivalent licensing standards" (what the bill text says).
- **Strategy**: JFAC removed as a "referral" committee for policy bills; the non-existent "Governor's Floor Leaders" and "Uncontested Consent Calendars" removed; "Idaho Farm Bureau" -> "Idaho Farm Bureau Federation"; list nesting repaired.
- **Editorial**: executive order number "2026-XX" and date "2nd day of November, 2026" replaced with blanks; overclaims toned down ("engineered to clear ... without ... contested floor debate", "complies strictly", "eliminates", "aligns with the Idaho Medical Association" as an implied endorsement, "without recorded division").

## Open issues (suggested pull requests)

### 1. Bill I § 2 amends the Barber and Cosmetology Services Act, and § 54-5809 already exists

- **Severity:** blocking
- **Where:** Bill I, title and SECTION 2; memo pillar 1; table row 2
- **Problem:** Title 54, chapter 58, Idaho Code, is the "Barber and Cosmetology Services Act", and § 54-5809 is its existing "Examinations" section. A general reciprocity rule for every board under the Division of Occupational and Professional Licenses cannot be placed there, and the section number is taken. Source: https://legislature.idaho.gov/statutesrules/idstat/Title54/T54CH58/
- **Suggested PR:** Move the provision to title 67, chapter 94 (Occupational Licensing Reform Act), as an amendment to § 67-9409 (see issue 2), and correct the bill title, the table, and the memo's "Statutory Targets" line accordingly.

### 2. Idaho already has a universal licensure statute

- **Severity:** substantive
- **Where:** Bill I, SECTION 2; context; memo pillar 1
- **Problem:** I.C. § 67-9409 ("Universal licensure", added 2020, amended 2023) already requires every licensing authority to establish a procedure to license a person who "possesses current, valid, and unrestricted licensure in another state, district, or territory of the United States" and demonstrates competency. The draft presents out-of-state recognition as new. What the draft actually adds is a 30-day deadline, a "substantially equivalent" test (which is narrower than existing law), and a fingerprint check for all applicants. Source: https://legislature.idaho.gov/statutesrules/idstat/Title67/T67CH94/SECT67-9409/
- **Suggested PR:** Rewrite SECTION 2 as an amendment to § 67-9409 that adds only a processing deadline (and, if wanted, the pending-discipline condition), drop the "substantially equivalent" requirement so the bill does not cut back existing law, and revise the context section and memo to describe the bill as tightening timelines under the existing act.

### 3. Bill II § 1 exempts clinics from a licensing chapter that does not apply to them

- **Severity:** substantive
- **Where:** Bill II, SECTION 1; context bullet 2; executive order paragraph 3
- **Problem:** Idaho has no certificate-of-need program (the draft acknowledges this), so the bill was recast as a facility-licensing exemption. But title 39, chapter 13 was rewritten in 2025 (S.L. 2025, ch. 122): § 39-1303 now applies licensing standards only to Medicare- or Medicaid-certified hospitals, nursing facilities, and intermediate care facilities, and states that hospice and home health agencies need no license. FQHCs, rural health clinics, public health district clinics, and tribal clinics are not licensed under the chapter, and the draft identifies no Idaho statute imposing "specialized clinical laboratory licensure" or "ambulatory surgical facility classification" on a clinic that buys a screening device. The exemption therefore has nothing to operate on, and the executive order's paragraph 3 asks the department to declare an exemption from a requirement that does not exist. Source: https://legislature.idaho.gov/statutesrules/idstat/Title39/T39CH13/SECT39-1303/
- **Suggested PR:** Either delete SECTION 1 and keep Bill II as a Medicaid reimbursement bill (rewriting § 56-277 so it does not depend on a cross-reference to chapter 13), or identify the specific Idaho statute or IDAPA rule that actually restricts this equipment and amend that. Rewrite context bullet 2 and executive order paragraph 3 to match. If a chapter 13 section is kept, use the code's upper-case suffix style ("39-1303A") and note that the § 39-1301 definitions apply to "this section through section 39-1309".

### 4. Fiscal analysis is in a form Idaho does not use

- **Severity:** minor
- **Where:** Section 5, fiscal analysis block
- **Problem:** The block is styled as a Legislative Services Office / JFAC fiscal note. Under Joint Rule 18 the fiscal note is part of the sponsor's "Statement of Purpose", is written by the proponent, and must carry a notice that it is "a mere attachment to this bill". LSO does not issue per-bill fiscal notes in this form. Source: https://legislature.idaho.gov/statutesrules/jointrules/
- **Suggested PR:** Reformat the block as a draft Statement of Purpose / Fiscal Note (RS number blank, contact line blank) for each bill, and remove the LSO/JFAC letterhead lines.

### 5. Bill III § 2 exempts retrofits from unspecified reviews

- **Severity:** minor
- **Where:** Bill III, SECTION 2
- **Problem:** "Supplementary state administrative and environmental reviews" names no statute. Idaho has no general state environmental-review act, so it is unclear what is being waived; read broadly it could be argued to waive building, electrical, or fire-code plan review, which Bill I expressly preserves.
- **Suggested PR:** Name the reviews being waived or delete the section; add "Nothing in this section affects building, electrical, or fire code requirements."

### 6. Committee routing for the licensing provisions

- **Severity:** minor
- **Where:** Strategy, committee routing; "BY STATE AFFAIRS COMMITTEE" lines
- **Problem:** The House Business Committee's stated jurisdiction includes "Occupational Licenses unrelated to healthcare", and the Senate has a Commerce and Human Resources Committee. The licensing half of Bill I is more likely to be heard there than in State Affairs. Sources: https://legislature.idaho.gov/committees/housecommittees/ ; https://legislature.idaho.gov/committees/senatecommittees/
- **Suggested PR:** Add those committees to the roadmap, or split Bill I into a permitting bill and a licensing bill.

## Verified

- Idaho Const. art. VII, § 11 ("Expenditure not to exceed appropriation") - confirmed. Source: https://legislature.idaho.gov/statutesrules/idconst/ArtVII/Sect11/
- Idaho Const. art. VIII, § 1 ("Limitation on public indebtedness") and § 2 ("Loan of state's credit prohibited") - confirmed. Sources: https://legislature.idaho.gov/statutesrules/idconst/ArtVIII/Sect1/ ; https://legislature.idaho.gov/statutesrules/idconst/ArtVIII/Sect2/
- Idaho Const. art. IV, § 5 (supreme executive power vested in the governor) - confirmed. Source: https://legislature.idaho.gov/statutesrules/idconst/ArtIV/Sect5/
- Idaho Const. art. III, § 22 (acts take effect sixty days after the session except in case of declared emergency), supporting the emergency-clause form used - confirmed. Source: https://legislature.idaho.gov/statutesrules/idconst/ArtIII/Sect22/
- New § 67-5256 is unoccupied (chapter 52 runs 67-5255, then 67-5270) - confirmed. Source: https://legislature.idaho.gov/statutesrules/idstat/Title67/T67CH52/
- No § 39-1303A/39-1303b currently exists in title 39, chapter 13 - confirmed. Source: https://legislature.idaho.gov/statutesrules/idstat/Title39/T39CH13/
- I.C. § 67-5732A is the existing surplus personal property disposal section (title 67, chapter 57, Department of Administration); it contains no priority for schools or colleges, so Bill III is not duplicative - confirmed. Source: https://legislature.idaho.gov/statutesrules/idstat/Title67/T67CH57/SECT67-5732A/
- Office of Information Technology Services sections are I.C. §§ 67-827 to 67-833 in title 67, chapter 8 - confirmed. Source: https://legislature.idaho.gov/statutesrules/idstat/Title67/T67CH8/
- State Fire Marshal is appointed by the Director of the Department of Insurance under I.C. § 41-254 (title 41, chapter 2) - confirmed. Source: https://legislature.idaho.gov/statutesrules/idstat/Title41/T41CH2/SECT41-254/
- Senate State Affairs, Senate Health and Welfare, Senate Commerce and Human Resources committees exist - confirmed. Source: https://legislature.idaho.gov/committees/senatecommittees/

## Not verified

- The \$2,000,000 figure in art. VIII, § 1 - the section was opened and its heading confirmed, but the dollar figure was not extracted from the page in this pass.
- "Division of Building Safety" in Bill I § 1(3)(d) - the former division is understood to have been merged into the Division of Occupational and Professional Licenses, and building-code authority is not in title 41, chapter 2; not confirmed against the code. A contributor should check and probably delete the reference or cite title 39, chapter 41.
- That Idaho repealed its certificate-of-need law "decades ago" - consistent with general knowledge (early 1980s); no primary source opened.
- Citations to title 39, chapter 1 (IDEQ), title 42 (IDWR), title 22 (ISDA), title 39, chapter 4 (public health districts), title 54, chapter 18 (Medical Practice Act), and title 56, chapter 2 as "Public Assistance Law" - not individually opened.
- Institutional lists (four community colleges, seven public health districts, named tribes, IDHW division names, Division of Purchasing as the surplus-property unit) - not checked against agency sites.
- Idaho executive order numbering format ("2027-NN") - not checked; left blank.
- House State Affairs and House Health and Welfare committee names - the House committee page was opened only for the Business Committee entry.
