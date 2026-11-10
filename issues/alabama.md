# Alabama: validation notes

Checked: 2026-11-10 · File: [legislation/alabama.md](../legislation/alabama.md)

## Corrections applied

- **Bill II, new CON section (title, § 1, table, strategy)**: new section was numbered § 22-21-265.1, which already exists (it is an existing CON provision on illegal actions/false information by applicants; §§ 22-21-265.2 and 22-21-265.3 also exist) -> renumbered to § 22-21-265.4, the next unused number. Source: https://law.onecle.com/alabama/title-22/22-21-265.html and https://law.counselstack.com/statute/al/22-21-265.1
- **Bill II title and section-by-section table**: said the bill would "amend Section 22-6-8" for Medicaid reimbursement. § 22-6-8 is about revoking a recipient's Medicaid eligibility for fraud or abuse, and the bill body never amended it (Section 2 is an uncodified directive) -> title now says the bill directs the Alabama Medicaid Agency to establish the framework; the table row now reads "Uncodified directive ... (Title 22, Chapter 6)". Source: https://law.onecle.com/alabama/title-22/22-6-8.html
- **Governor's message, Bill II parenthetical**: "Amending Title 22, Chapters 4 and 21" -> "Amending Title 22, Chapter 21" (the bill touches nothing in Chapter 4). Source: bill text itself.
- **Bill I title**: said "to amend Section 41-22-4 and add Section 41-22-6.1" but the body does not amend § 41-22-4 -> title now only says "to add Section 41-22-6.1". Source: bill text itself; § 41-22-6.1 is unused per https://law.onecle.com/alabama/title-41/41-22-6.html
- **Bill I effective date**: "October 1, 2026" (already past) -> "October 1, 2027". Governor's message now refers to "the 2027 Regular Session". Source: https://www.multistate.us/resources/2027-legislative-session-dates
- **Bill III, table, executive order**: "Department of Finance, Division of Purchasing" -> "Division of Procurement" (Act 2021-296, effective 2022-10-01, replaced the Division of Purchasing with the Division of Procurement headed by the Chief Procurement Officer, § 41-4-120). Source: https://law.counselstack.com/statute/al/41-4-120
- **Section-by-section table**: "Alabama Medical Association (MASA)" -> "Medical Association of the State of Alabama (MASA)"; "identical accreditation standards" -> "substantially equivalent licensing qualifications" (to match the bill text).
- **Executive order**: "EXECUTIVE ORDER NO. 7XX", "2026", and "her executive authority" -> blank number, "20__", and gender-neutral wording (a new Governor takes office in January 2027).
- **Editorial**: restructured to the standard `## N.` section order; removed the names of the Governor and the ACCS Chancellor; removed the description of the special order calendar as an "uncontested consent calendar" and the claim that the package would pass "without recorded division or debate"; softened "without opposition", "eliminate resistance", "absolute fiscal neutrality".

## Open issues (suggested pull requests)

### 1. Bill III puts the surplus-hardware program in the wrong chapter, under the wrong agency, at an occupied section number

- **Severity:** blocking
- **Where:** Bill III, Section 1 (§ 41-4-116); table; executive order ¶ 2
- **Problem:** (a) § 41-4-116 already exists in the State Procurement Code (Title 41, Chapter 4, Article 5, as rewritten by Act 2021-296); mirrors disagree on its heading but agree it is occupied (https://getpocketlaw.com/law/state_alabama/division-1-general-provisions_84117e024250). (b) State surplus personal property is not administered by the Department of Finance. Under § 41-16-120 the Alabama Department of Economic and Community Affairs (ADECA), through its Surplus Property Division, handles distribution, transfer and disposal of state surplus personal property (https://law.onecle.com/alabama/title-41/41-16-120.html; https://adeca.alabama.gov/surplus/). (c) § 41-16-120 already lets "eligible entities" (public agencies and nonprofit educational/public-health institutions) buy surplus property at fair market value before public sale, and § 41-16-123 only allows public sale after a 60-day listing period, so the bill's "zero asset cost" transfer conflicts with the existing fair-market-value rule and ADECA's self-funding service-charge model.
- **Suggested PR:** Recast Bill III as an amendment to Title 41, Chapter 16, Article 6 (§§ 41-16-120 to 41-16-125), naming the ADECA Surplus Property Division as administrator (in consultation with OIT), and add the priority/no-cost transfer for ACCS and school boards as a new subsection of § 41-16-120 or a new § 41-16-126 (confirm it is unused on ALISON). Update the Governor's message parenthetical, the table, and executive order ¶ 2 to match.

### 2. Bill I places the universal licensing-reciprocity section in the Public Accountancy chapter

- **Severity:** blocking
- **Where:** Bill I, Section 2 (§ 34-1-23); table
- **Problem:** Title 34, Chapter 1 is the Alabama State Board of Public Accountancy chapter (it ends at § 34-1-22, "Disposition of fees and charges"). A section there that says "any ... licensing board under this title" would be codified as an accountancy provision and "this chapter" references would not reach other boards. Source: https://law.onecle.com/alabama/title-34/34-1-22.html
- **Suggested PR:** Move the reciprocity provision to a place of general application, e.g. a new chapter at the end of Title 34 or a new section in Title 41 alongside the general licensing-board provisions; ask LSA for the placement. Also cross-reference the existing military-family recognition law (§ 31-1-6) so the two do not conflict.

### 3. Deemed-approval section is placed among the APA rulemaking sections, not the licensing section

- **Severity:** substantive
- **Where:** Bill I, Section 1 (§ 41-22-6.1)
- **Problem:** §§ 41-22-4 to 41-22-6 of the Alabama Administrative Procedure Act concern agency rules and the agency secretary's duties (§ 41-22-6 is "Designation and duties of agency secretaries; effective dates of rules"). Licensing procedure is in § 41-22-19. A permit shot-clock at § 41-22-6.1 would sit in the wrong part of the Act. Source: https://law.onecle.com/alabama/title-41/41-22-6.html
- **Suggested PR:** Renumber the new section to follow § 41-22-19 (e.g. § 41-22-19.1, after confirming on ALISON that it is unused) and conform the title, table and message.

### 4. The CON exemption may be legally unnecessary for most covered equipment

- **Severity:** substantive
- **Where:** Bill II, Section 1; context section bullet on CON
- **Problem:** Alabama CON review of equipment is triggered by "major medical equipment" above a statutory threshold of \$2,000,000 indexed annually (Ala. Admin. Code r. 410-1-4-.01; § 22-21-263). Point-of-care screening devices cost far less, so the acquisition would rarely be reviewable in the first place. The draft does not acknowledge this. Source: https://admincode.legislature.state.al.us/api/rule/410-1-4-.01
- **Suggested PR:** Reframe § 22-21-265.4 and the context paragraph as a clarifying safe harbor ("for the avoidance of doubt"), cite the § 22-21-263 thresholds, and state which trigger (new institutional health service vs. equipment threshold) the exemption is actually meant to remove.

### 5. Amendment 621 summary in the fiscal analysis is incomplete

- **Severity:** minor
- **Where:** Fiscal analysis, part II; context section
- **Problem:** The fiscal block says a bill requiring local expenditure is "null and void unless the Legislature provides funding or the affected local entity voluntarily adopts the measure." Amendment 621 (§ 111.05) also allows such a law to take effect if enacted by a two-thirds vote, and has listed exceptions (e.g. federal-mandate compliance); boards of education were added by a later amendment (Amendment 890), not by Amendment 621 itself. Sources: https://legiscan.com/AL/text/SB7/id/991708/Alabama-2014-SB7-Enrolled.pdf ; https://ballotpedia.org/Alabama_Unfunded_Mandate,_Amendment_7_(1998)
- **Suggested PR:** Restate the legal standard from the official text of § 111.05 and cite the school-board provision separately.

## Verified

- Ala. Code § 22-21-265 requires a certificate of need from SHPDA for new institutional health services - confirmed. Source: https://law.onecle.com/alabama/title-22/22-21-265.html
- § 41-22-6.1 is not an existing section of the Administrative Procedure Act - confirmed (older mirror; recheck on ALISON). Source: https://law.onecle.com/alabama/title-41/41-22-6.html
- § 34-1-23 is not an existing section - confirmed (but see open issue 2). Source: https://law.onecle.com/alabama/title-34/34-1-22.html
- §§ 41-16-120 et seq. govern disposition of state surplus personal property - confirmed (administered by ADECA). Source: https://law.onecle.com/alabama/title-41/41-16-120.html
- Amendment 621 now appears as Section 111.05 of the Constitution of Alabama of 2022 - confirmed from legislative bill drafts citing it. Source: https://alison.legislature.state.al.us/files/pdf/SearchableInstruments/2022RS/PrintFiles/218999-2.pdf
- Alabama has no universal occupational-license recognition statute (recognition exists for military families only), so Bill I § 2 is not duplicative - confirmed as of the sources found. Source: https://ij.org/legislative-advocacy/states-reforms-for-universal-recognition-of-occupational-licensing/ ; https://americafirstpolicy.com/issues/alabama-workers-need-universal-licensing-recognition
- Senate Fiscal Responsibility and Economic Development Committee and Senate Confirmations Committee exist; House State Government and House Commerce and Small Business committees appear on 2025-2026 bill referrals - confirmed. Source: https://ballotpedia.org/List_of_committees_in_Alabama_state_government ; https://beta.alaleg.gov/committees/senate
- The 2027 Regular Session is the next regular session - confirmed. Source: https://www.multistate.us/resources/2027-legislative-session-dates

## Not verified

- Exact 2027 convening date - the Legislature's site and MultiState list February 2, 2027, while the usual constitutional rule for the first year of a quadrennium points to the first Tuesday in March. The file does not state a date.
- "30 legislative days over 105 calendar days" - standard description of Ala. Const. session limits; not rechecked against the constitutional text.
- Current heading and text of § 41-4-116 - the official ALISON code viewer could not be read by the fetch tool; two mirrors give different headings.
- Committee names for the 2027-2030 quadrennium - committees are reconstituted at the January 2027 organizational session and may be renamed.
- 42 U.S.C. § 1395x(aa)(2) as the rural health clinic definition, State Fire Marshal under Title 36, ADEM under Title 22, Alabama Office of Information Technology name - not individually rechecked.
- Whether § 41-16-120 has been amended since the mirror's version to add any school-priority rule.
