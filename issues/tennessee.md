# Tennessee: validation notes

Checked: 2026-11-10 · File: [legislation/tennessee.md](../legislation/tennessee.md)

## Corrections applied

- **Bills I-III (effective dates), executive order**: "July 1, 2026" (already past) -> July 1, 2027, for introduction when the next General Assembly convenes in January 2027; executive order number ("1XX") and date ("31st day of October, 2026") are now blanks.
- **Bill I § 1, section table**: new § 4-5-228 -> § 4-5-234. Section 4-5-228 already exists (agency statement on financial impact of new rules); Part 2 currently ends at § 4-5-233. Source: https://law.justia.com/codes/tennessee/title-4/chapter-5/part-2/
- **Bill I § 2, section table**: new § 62-1-126 in "Title 62, Chapter 1" -> § 62-76-110 in Title 62, Chapter 76, Part 1. Chapter 1 of Title 62 is the Tennessee Accountancy Act of 1998; the title-wide general provisions are Chapter 76, Part 1, which currently ends at § 62-76-109. Sources: https://law.justia.com/codes/tennessee/title-62/chapter-1/, https://law.justia.com/codes/tennessee/title-62/chapter-76/part-1/
- **Bill II § 2, section table**: new § 71-5-199 -> § 71-5-175. Section 71-5-199 already exists ("State preferred drug list"); §§ 71-5-175 to 71-5-180 are reserved and follow the most recent section (71-5-174). Source: https://law.justia.com/codes/tennessee/title-71/chapter-5/part-1/
- **Bill III §§ 1-2, section table**: new § 4-3-1020 -> § 4-3-1024. Section 4-3-1020 already exists ("Energy management program - Expenditure of federal funds"); Part 10 currently ends at § 4-3-1023. Source: https://law.justia.com/codes/tennessee/title-4/chapter-3/part-10/
- **Context, fiscal analysis (local mandate clause)**: said a law imposing local costs is not "effective unless the state provides funding" -> art. II, § 24 wording: the General Assembly must "provide that the state share in the cost". Source: https://law.justia.com/constitution/tennessee/article-ii/section-24/
- **Context (budget clause)**: cited art. II, § 24 for the income tax prohibition and said deficits trigger "immediate referral to a study order by the Fiscal Review Committee" -> cites art. II, § 28 for the income tax prohibition (not separately fetched; see Not verified), tracks § 24's "revenues and reserves" wording, and describes the fiscal-note process neutrally. Source: https://law.justia.com/constitution/tennessee/article-ii/section-24/
- **Editorial**: removed the named Board of Regents chancellor; softened "engineered to clear ... without ... debate", "strictly isolates", "Guarantees", and the floor-strategy language ("Governor's Legislative Floor Leaders ... without recorded division"); "Determination" in the fiscal analysis -> "Analysis".

## Open issues (suggested pull requests)

### 1. Bill II's CON exemption addresses triggers that Tennessee law no longer has

- **Severity:** substantive
- **Where:** Bill II § 1; context bullet 2; memo pillar 2; executive order item 3
- **Problem:** Section 68-11-1607(a) requires a certificate of need only for enumerated actions: establishing a listed healthcare institution, certain bed changes, and initiating listed services (burn unit, NICU, open heart surgery, organ transplantation, cardiac catheterization, linear accelerator, and similar). There is no general "major medical equipment", "new institutional health service", or "capital expenditure" trigger for the bill to exempt, so point-of-care screening devices in an FQHC do not need a CON today. The 2024 reform (Public Chapter 985) is phasing the program down further through 2029. Sources: https://law.justia.com/codes/tennessee/title-68/chapter-11/part-16/section-68-11-1607/, https://www.bassberry.com/news/tennessee-general-assembly-continues-chipping-away-at-tennessees-con-program/
- **Suggested PR:** Drop § 1 or reduce it to a declaratory sentence that uses the statute's own terms, and present Bill II as a TennCare coverage bill. Rewrite the context bullet ("Tennessee heavily regulates ...") to reflect the 2024 phase-down.

### 2. Section 68-11-1607 exists in several time-staged versions

- **Severity:** blocking
- **Where:** Bill II § 1 ("Section 68-11-1607 is amended by adding the following new subsection")
- **Problem:** The code carries multiple versions of § 68-11-1607 (and § 68-11-1602) with different effective periods (until December 1, 2025; December 1, 2025 to December 1, 2027; and later). A single amending clause with a blank subsection designation "( )" does not say which version it amends. Source: https://law.justia.com/codes/tennessee/title-68/chapter-11/part-16/
- **Suggested PR:** If § 1 is kept, amend each surviving version expressly (or add a free-standing new section in Part 16) and assign real subsection letters after checking the version in force on the effective date.

### 3. Bill I § 2 does not reach healthcare licensees, contrary to the memo

- **Severity:** substantive
- **Where:** Bill I § 2 (new § 62-76-110); memo pillar 1; section table
- **Problem:** The section binds boards "governed under this title [62], or within the Department of Commerce and Insurance". Health professions are licensed under Title 63 by boards attached to the Department of Health, so the memo's and table's claim of reciprocity for "healthcare professionals" is not delivered by the text. Separately, § 62-76-109 (Acts 2025, ch. 524) already authorizes regulatory authorities to enter reciprocal licensing agreements; the bill does not mention it. Source: https://law.justia.com/codes/tennessee/title-62/chapter-76/part-1/section-62-76-109/
- **Suggested PR:** Either add a parallel section in Title 63 (or Title 68, Chapter 1) for health-related boards, or remove healthcare from the memo, table, and strategy text. Add a cross-reference stating how the new section relates to § 62-76-109.

### 4. First-year appropriation rule for the TennCare mandate

- **Severity:** substantive
- **Where:** Bill II § 2; fiscal analysis
- **Problem:** Art. II, § 24 provides that a law requiring the expenditure of state funds is "null and void unless, during the session in which the act receives final passage, an appropriation is made for the estimated first year's funding." A new mandatory TennCare reimbursement category will be scored by Fiscal Review; if any first-year cost is found, the act needs funding in the appropriations act. Source: https://law.justia.com/constitution/tennessee/article-ii/section-24/
- **Suggested PR:** State in the fiscal analysis that the bill depends on a zero-cost fiscal note or a matching appropriation, and consider making § 2 permissive ("may") or contingent on appropriation.

### 5. Deemed-approval section is placed in the rulemaking part

- **Severity:** minor
- **Where:** Bill I § 1 (new § 4-5-234 in Part 2)
- **Problem:** Part 2 of the Uniform Administrative Procedures Act concerns rulemaking and publications; licensing proceedings are handled in Part 3 (contested cases). The number is now free but the placement is odd. Source: https://law.justia.com/codes/tennessee/title-4/chapter-5/part-2/
- **Suggested PR:** Move the section to Part 3 with an unoccupied number confirmed against the current code.

### 6. "Priority Educational Clearinghouse" is undefined and Bill III ignores existing transfer authority

- **Severity:** minor
- **Where:** Bill III § 2 (amendment to § 12-2-403)
- **Problem:** The new subsection routes property "through the Priority Educational Clearinghouse", a term defined nowhere; § 1 calls the program the "Tennessee Technical Education and Municipal Hardware Redistribution Program". The State Surplus Personal Property Act already covers sales to governmental entities (§ 12-2-407) and transfers among governmental entities (§ 12-2-420). Source: https://law.justia.com/codes/tennessee/title-12/chapter-2/part-4/
- **Suggested PR:** Replace "Priority Educational Clearinghouse" with the program name from § 1, assign a subsection letter, and cross-reference §§ 12-2-407 and 12-2-420.

## Verified

- Title 4, Chapter 3, Part 10 is the Department of Finance and Administration - confirmed. Source: https://law.justia.com/codes/tennessee/title-4/chapter-3/part-10/
- Title 71, Chapter 5, Part 1 is the Medical Assistance Act - confirmed. Source: https://law.justia.com/codes/tennessee/title-71/chapter-5/part-1/
- Title 12, Chapter 2, Part 4 is the State Surplus Personal Property Act of 1976; § 12-2-403 is "Methods of disposal" - confirmed. Source: https://law.justia.com/codes/tennessee/title-12/chapter-2/part-4/
- § 68-11-1601 et seq. is the certificate of need part, administered by the Health Facilities Commission; 2024 reform enacted as Public Chapter 985 - confirmed. Sources: https://law.justia.com/codes/tennessee/title-68/chapter-11/part-16/, https://www.bassberry.com/news/tennessee-general-assembly-continues-chipping-away-at-tennessees-con-program/
- Tenn. Const. art. II, § 24 (expenditures not to exceed revenues and reserves; local cost-sharing clause) - confirmed. Source: https://law.justia.com/constitution/tennessee/article-ii/section-24/

## Not verified

- Tenn. Const. art. II, § 28 as the location of the earned-income tax prohibition - not fetched.
- Whether Tennessee has a general universal license recognition statute beyond § 62-76-109 and board-specific rules - not found; a 2024 advocacy source says it did not then have one.
- Health Facilities Commission as the renamed Health Services and Development Agency; Strategic Technology Solutions within the Department of Finance and Administration; Division of TennCare - names not checked against agency sites.
- TDEC authority under Titles 68 and 69, Department of Agriculture under Title 43, State Fire Marshal under Title 68, Chapter 102 - not individually fetched.
- 24 TCATs and 13 community colleges under the Board of Regents; association names; committee names; consent calendars - not checked against primary sources.
- Whether any federally recognized Indian tribe operates a clinic in Tennessee (Bill II lists tribal clinics as an eligible site) - not checked.
