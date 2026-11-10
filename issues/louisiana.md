# Louisiana: validation notes

Checked: 2026-11-10 · File: [legislation/louisiana.md](../legislation/louisiana.md)

Statute checks used a Justia mirror of the Louisiana Revised Statutes; the Legislature's own law search could not be read in this pass. This file has no section-by-section table and no strategy section; none was added.

## Corrections applied

- **All three bill headers, memo**: "Regular Session, 2026" (already held) -> "Regular Session, 2027".
- **Bill II (title, Section 1, cross-reference in Section 2)**: new "R.S. 40:2116.1" -> "R.S. 40:2116.3". R.S. 40:2116.1 already exists ("Nursing facilities; facility need review; moratorium; ...") and so does 40:2116.2 ("Nursing facilities; cost effective measures"); the next section in the title is 40:2116.31, so 40:2116.3 is the next free number in the Part. Source: https://law.justia.com/codes/louisiana/revised-statutes/title-40/
- **Bill I, Section 1(C)(1)**: "Department of Natural Resources" -> "Department of Conservation and Energy" (renamed by Act 458 of the 2025 Regular Session, effective October 1, 2025; it had been the Department of Energy and Natural Resources since 2024). Sources: https://dce.louisiana.gov/page/reorg ; https://legis.la.gov/LEGIS/BillInfo.aspx?i=249159
- **Context bullet 2**: "Louisiana heavily regulates healthcare capital via the Louisiana Department of Health" -> now states that facility need review under R.S. 40:2116 applies only to the provider types listed in that statute. Source: https://law.justia.com/codes/louisiana/revised-statutes/title-40/rs-40-2116/
- **Bill III**: program called "Louisiana Sovereign Educational Compute Redistribution Program" in subsection A but "Louisiana Educational Compute Redistribution Program" in the title and section heading -> "Sovereign" removed (buzzword, and inconsistent); bill heading "Compute and Surplus Asset Recovery Act" -> "Compute and Surplus Asset Redistribution" to match the memo.
- **Executive order**: "EXECUTIVE ORDER NUMBER JML 26-XX" -> blank number (the prefix was the current Governor's initials); year in the signature line left blank.
- **Editorial**: context section rewritten in plain terms ("To bypass all bureaucratic friction", "engineered to align flawlessly with the Governor's administration's prime directives", "bypasses the Revenue Estimating Conference", "we neutralize opposition from established hospital associations", "Parish Sovereignty" heading); memo no longer speaks of "your administration's core priorities" or "We urge the swift introduction"; "universal" dropped from the memo's description of Bill I; fiscal block "Determination ... imposes NO" -> "Analysis ... is drafted to impose no"; "Parish Police Juries" generalized to "parish governing authorities" in prose, since many parishes have councils.

## Open issues (suggested pull requests)

### 1. Bill I enacts two section numbers that already exist, in the wrong places

- **Severity:** blocking
- **Where:** Bill I, title and Sections 1 and 2
- **Problem:** R.S. 49:316 already exists ("Bank charges") and sits in the state treasury provisions of Title 49 (49:310 to 49:319 concern treasury payments, withdrawals, and warrants), not in the Administrative Procedure Act. R.S. 37:36 already exists ("Records; reports; exemptions") in the chapter on licensing of persons with criminal records (37:31 to 37:36). A bill "enacting" either number cannot be filed as drafted, and no adjacent free number would put the provisions in a sensible place. Sources: https://law.justia.com/codes/louisiana/revised-statutes/title-49/ ; https://law.justia.com/codes/louisiana/revised-statutes/title-37/
- **Suggested PR:** Place the permitting section in the Administrative Procedure Act (R.S. 49:950 et seq.) at a number confirmed free on legis.la.gov, and handle the licensing section as described in issue 2. Update the bill title and the memo's "Statutory Targets".

### 2. Louisiana already has universal license recognition (the Welcome Home Act)

- **Severity:** substantive
- **Where:** Bill I, Section 2; memo pillar 1
- **Problem:** Chapter 1-E of Title 37, the "Welcome Home Act" (R.S. 37:51 to 37:59), already provides that "notwithstanding any other law, a board shall issue an occupational license or certification to a person upon application" who holds a current license in another state in an occupation with a similar scope of practice, has held it at least one year, is in good standing, and meets the other listed conditions; it has its own sections on residency, decision, appeal, exceptions, and limitations. The draft's Section 2 duplicates this with different criteria ("substantially equivalent credentialing standards", no one-year requirement, mandatory State Police background check for all occupations) and would create two inconsistent recognition regimes. Sources: https://law.justia.com/codes/louisiana/revised-statutes/title-37/ ; https://law.justia.com/codes/louisiana/revised-statutes/title-37/rs-37-52/
- **Suggested PR:** Replace Section 2 with an amendment to R.S. 37:55 ("Decision") setting a 30-day deadline, if the Act does not already set one, and delete the duplicate criteria. Rewrite the memo so it does not present recognition as new.

### 3. Bill II's facility need review exemption has nothing to exempt

- **Severity:** substantive
- **Where:** Bill II, Section 1; context bullet 2; memo pillar 2; executive order Section 3
- **Problem:** R.S. 40:2116(A) says "no healthcare provider shall be subject to facility need review unless authorized by the legislature in Subsection B", and Subsection B lists home- and community-based service providers, hospice, pediatric day health care, certain behavioral health providers, opioid treatment programs, intermediate care facilities for people with developmental disabilities, and certain residential substance abuse providers (nursing facilities are handled in 40:2116.1). Federally qualified health centers, rural health clinics, parish health units, and equipment purchases are not on the list, and FNR is not a capital-expenditure review. The exemption therefore changes nothing, and the executive order asks LDH to announce an exemption from a requirement that does not apply. Source: https://law.justia.com/codes/louisiana/revised-statutes/title-40/rs-40-2116/
- **Suggested PR:** Drop Section 1 and keep the Medicaid reimbursement section (removing its dependence on "exempted under R.S. 40:2116.3"), or identify the actual LDH licensing rule that restricts this equipment and address that. Rewrite the context bullet, memo pillar 2, and executive order Section 3 to match.

### 4. 2027 is an odd-year session with subject-matter limits

- **Severity:** substantive
- **Where:** Bill headers ("Regular Session, 2027"); memo
- **Problem:** Regular sessions in odd-numbered years are, as generally understood under La. Const. art. III, § 2, limited mainly to fiscal matters, with each member allowed to prefile only a small number of non-fiscal bills, and they are shorter than even-year sessions. All three bills are non-fiscal by design. This was not verified against the constitutional text in this pass (see Not verified), but the package says nothing about it.
- **Suggested PR:** Confirm the rule and add a short note to the memo: either the bills must be prefiled within members' non-fiscal bill allowances for 2027, or the target should be the 2028 Regular Session.

### 5. Bill II Section 2 number and Bill III's fit with existing surplus law

- **Severity:** minor
- **Where:** Bill II, Section 2 (R.S. 46:977.20); Bill III (R.S. 39:330.4)
- **Problem:** R.S. 46:977.20 is unoccupied, but it falls between Part II (LaCHIP, 46:977.1 to 977.13) and Part III (TEFRA option, 46:977.21 on), so it would attach to a children's insurance part. R.S. 39:330.4 is free (the series ends at 39:330.3), but R.S. 39:330.1 authorizes the commissioner of administration to sell surplus movable property at public auction "notwithstanding any other provision of law", and 39:330.2 separately covers surplus telecommunications equipment; the new section does not say how its priority-transfer step relates to either. Sources: https://law.justia.com/codes/louisiana/revised-statutes/title-46/ ; https://law.justia.com/codes/louisiana/revised-statutes/title-39/ ; https://law.justia.com/codes/louisiana/revised-statutes/title-39/rs-39-330-1/
- **Suggested PR:** Pick a Medicaid location for the reimbursement section with legislative staff; in Bill III add "Notwithstanding R.S. 39:330.1" and check whether 39:330.2 or the Louisiana Property Assistance Agency rules already give schools a priority.

### 6. Draft fiscal block and effective dates

- **Severity:** minor
- **Where:** Section 4 fiscal block; Bills II and III
- **Problem:** The block is headed "Legislative Fiscal Office" although it is a contributor analysis (the banner says so, but the letterhead invites confusion), and one fiscal note is offered for three separate bills. Bill I has the standard "effective upon signature" clause while Bills II and III have none and would take the default effective date.
- **Suggested PR:** Remove the LFO letterhead lines or split into three clearly unofficial notes; decide deliberately whether each bill should take effect on signature or on the default date.

## Verified

- R.S. 40:2116 is "Facility need review" and is administered by the Louisiana Department of Health - confirmed. Source: https://law.justia.com/codes/louisiana/revised-statutes/title-40/rs-40-2116/
- Louisiana Property Assistance provisions are R.S. 39:321 to 39:332 in Title 39; 39:330.1 is "Sale of surplus property" - confirmed. Source: https://law.justia.com/codes/louisiana/revised-statutes/title-39/
- R.S. 46:977.20 and R.S. 39:330.4 are unoccupied - confirmed against the mirror. Sources: https://law.justia.com/codes/louisiana/revised-statutes/title-46/ ; https://law.justia.com/codes/louisiana/revised-statutes/title-39/
- Welcome Home Act at R.S. 37:51 to 37:59 - confirmed. Source: https://law.justia.com/codes/louisiana/revised-statutes/title-37/

## Not verified

- La. Const. art. VI, § 14 (unfunded mandates on political subdivisions), its exceptions, and whether it covers school boards - not opened.
- La. Const. art. VII and the Revenue Estimating Conference's role as described in the rewritten context bullet - from general knowledge, not opened.
- La. Const. art. III, § 2 odd-year session limits, convening date, and length (issue 4) - not opened.
- Whether any section was added at 40:2116.3, 46:977.20, or 39:330.4 in the 2026 Regular Session - the mirror may lag.
- Whether the Welcome Home Act already contains a decision deadline (R.S. 37:55 was not opened).
- Office of Technology Services and Louisiana Property Assistance Agency as units of the Division of Administration; Office of the State Fire Marshal's current departmental placement; LCTCS name - not checked.
- Executive order numbering format (Governor's initials plus year and sequence) - not checked; left blank.
- Standard form of the Louisiana enacting clause and effective-date clause - consistent with general knowledge, not checked against an enrolled bill.
