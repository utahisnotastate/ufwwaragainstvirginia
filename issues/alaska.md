# Alaska: validation notes

Checked: 2026-11-10 · File: [legislation/alaska.md](../legislation/alaska.md)

## Corrections applied

- **All three bill headers**: "THE LEGISLATURE OF THE STATE OF ALASKA / IN THE THIRTY-FOURTH LEGISLATURE — FIRST SESSION" -> "IN THE LEGISLATURE OF THE STATE OF ALASKA / THIRTY-FIFTH LEGISLATURE - FIRST SESSION". The 34th Legislature sat 2025-2026; the next regular session (January 2027) is the first session of the 35th. Source: https://ballotpedia.org/2026_Alaska_legislative_session ; https://en.wikipedia.org/wiki/Alaska_State_Legislature
- **Bill I, Sec. 3**: effective date "July 1, 2026" (past) -> "July 1, 2027".
- **Bills II and III, effective-date sections**: "takes effect immediately upon passage and approval by the Governor" -> "takes effect immediately under AS 01.10.070(c)" (the standard Alaska immediate-effect clause; under Alaska Const. art. II, § 18 any effective date other than 90 days after enactment needs a two-thirds vote of each house). Source: https://policyrisk.com/states/alaska/constitution?article=II
- **Bill III, Sec. 44.21.049(b)(3)**: "disposal under AS 44.62" (the Administrative Procedure Act) -> "disposal under AS 44.68.110" (disposition of obsolete or surplus state property). Source: https://codes.findlaw.com/ak/title-44-state-government/ak-st-sect-44-68-110/
- **Bill III and administrative order ¶ 2**: "Department of Administration, Division of General Services" -> "Department of Administration, Office of Procurement and Property Management", which now houses the Property Management Office and the state surplus property program. Source: https://oppm.doa.alaska.gov/property/state-surplus-property-program/
- **Fiscal analysis header**: "LEGISLATIVE BUDGET AND AUDIT COMMITTEE / DIVISION OF LEGISLATIVE FINANCE" -> "LEGISLATIVE FINANCE DIVISION"; added the missing unofficial-draft banner. Source: https://www.legfin.akleg.gov/
- **Administrative order**: "ADMINISTRATIVE ORDER NO. 3XX" and "October, 2026" -> blank number and blank date (current orders are numbered in the 360s and a new Governor takes office in December 2026). Source: https://gov.alaska.gov/administrative-orders/
- **Editorial**: deleted the ASCII diagram and the science-fiction context paragraph and replaced them with a plain summary of what the bills amend; renamed Bill I ("Administrative Permitting Timelines and Occupational Licensing Reciprocity Act"), Bill II ("Rural Preventive Diagnostics Certificate of Need Exemption Act"), Bill III ("Surplus Computing Hardware Redistribution Act") and the program ("Alaska Educational and Municipal Surplus Computing Hardware Redistribution Program"); removed "micro-vascular ... neuro-systemic dysfunctions" and "cryptographic sanitization" from bill text; renamed the table column "Safeguards & Resistance Bypass" to "Safeguards" and softened "prevents pushback" / "neutralizes" wording. The original file had no transmittal memorandum or strategy section, so none was added.

## Open issues (suggested pull requests)

### 1. The certificate of need exemption is legally unnecessary for this equipment

- **Severity:** substantive
- **Where:** Bill II, Sec. 18.07.034; administrative order ¶ 3; context section
- **Problem:** AS 18.07.031(a) requires a certificate of need only for an expenditure of \$1,000,000 or more (raised by \$50,000 a year through July 1, 2014, i.e. \$1,500,000 today) for construction of a health care facility, alteration of bed capacity, or addition of a category of health services. Buying or leasing point-of-care screening devices is far below that threshold and is not one of the three triggers. The bill's premise that these devices face a CON barrier is therefore wrong for Alaska. Source: https://health.alaska.gov/media/emnn4xnz/certificate-of-need-statutes.pdf
- **Suggested PR:** Either drop Sec. 18.07.034 and keep only the Medicaid reimbursement section, or redraft it as an express clarification that screening services at the listed clinic types are not "a category of health services" under AS 18.07.031(a)(3), and say so in the context section and table.

### 2. Surplus-property program sits in the wrong chapter and overlaps existing AS 44.68.110

- **Severity:** substantive
- **Where:** Bill III, Sec. 44.21.049
- **Problem:** Disposition of surplus state property is already governed by AS 44.68.110 (Department of Administration takes possession and disposes of it under the State Procurement Code; search-and-rescue groups have a right of first refusal; school property is excluded from the department's custody). The draft adds a parallel program in AS 44.21 without amending or cross-referencing AS 44.68.110 beyond the disposal reference, and its priority list would compete with the existing search-and-rescue right of first refusal in AS 44.68.110(c). Source: https://codes.findlaw.com/ak/title-44-state-government/ak-st-sect-44-68-110/
- **Suggested PR:** Recast the bill as an amendment to AS 44.68.110 (new subsections) or a new AS 44.68.115, state how the new priority interacts with subsection (c), and keep the Office of Information Technology consultation.

### 3. Deemed-approval section is placed in the APA adjudication article

- **Severity:** substantive
- **Where:** Bill I, Sec. 44.62.338
- **Problem:** AS 44.62.330 - 44.62.630 is the administrative adjudication article and applies only to the agencies listed in AS 44.62.330. A government-wide permit timeline numbered 44.62.338 would be read as limited to those agencies' adjudications, and subsection (b)'s reference to "revocation proceedings under AS 44.62.330 - 44.62.630" would not reach agencies outside that list. The section list could not be opened on the official site, so the number's availability is also unconfirmed.
- **Suggested PR:** Place the timeline in a new article or a general-provisions section of AS 44.62 (ask Legislative Legal Services for the number) and add an applicability clause that does not depend on AS 44.62.330.

### 4. Overlap with pending universal temporary licensure legislation

- **Severity:** substantive
- **Where:** Bill I, Sec. 08.01.068
- **Problem:** The Department of Commerce, Community, and Economic Development's own universal temporary licensure bills (SB 145 / HB 158, 34th Legislature) would add AS 08.01.061 to let the division issue temporary licenses to out-of-state licensees. No enactment was found as of this check; if reintroduced in 2027 they would cover the same ground. Alaska also already has military courtesy licensing in AS 08.01. Source: https://app.legiplex.com/ak/legislature/2025/2025-r/bills/hb158 ; https://www.akleg.gov/pdf/34/M/HMLV2025-05-011017.pdf
- **Suggested PR:** Check the final status of SB 145 / HB 158 on akleg.gov; align Sec. 08.01.068 with that bill's structure (temporary license pending full licensure) or state how it differs. Replace "promulgate emergency regulations" with "adopt regulations" (Alaska usage) and drop "emergency" unless an AS 44.62.250 finding is intended.

### 5. Fiscal analysis contains an unexplained \$4.2 million line under the wrong fund class

- **Severity:** substantive
- **Where:** Fiscal analysis, part I
- **Problem:** The block reports UGF impact of \$0.00 but then lists "Designated General Fund (DGF): 4,200,000 (Title XIX Medicaid Preventive Diversion)" and an "18%" backlog reduction with no source. Title XIX receipts are federal receipts, not DGF, and Alaska fiscal notes are prepared by the affected agency through the Office of Management and Budget, not by the Legislative Finance Division.
- **Suggested PR:** Delete the 4,200,000 and 18% figures or replace them with sourced estimates, label Medicaid match correctly (federal receipts / UGF match), and retitle the block as a contributor estimate in agency fiscal-note format.

### 6. "Environmental review under AS 46" exemption has no clear target

- **Severity:** minor
- **Where:** Bill III, Sec. 44.21.049(d)
- **Problem:** Alaska has no general state environmental-review statute comparable to NEPA; Title 46 contains specific permit programs (AS 46.03 etc.). An exemption from "environmental review under AS 46" does not identify any requirement that would otherwise apply to an interior retrofit, and read broadly could be taken to waive DEC permits.
- **Suggested PR:** Delete subsection (d) or name the specific AS 46 requirement intended.

### 7. Missing sections of the standard package

- **Severity:** minor
- **Where:** Whole file
- **Problem:** Unlike other jurisdictions, the Alaska file has no transmittal memorandum and no legislative strategy / committee roadmap.
- **Suggested PR:** Add both, using current committee names from akleg.gov after the 35th Legislature organizes in January 2027.

## Verified

- AS 18.07.031 (certificate of need required; \$1,000,000 threshold with escalator) and AS 18.07.035 (application and fees) exist as cited; there is no existing AS 18.07.034 - confirmed. Source: https://health.alaska.gov/media/emnn4xnz/certificate-of-need-statutes.pdf
- AS 44.68.110 governs disposition of obsolete or surplus state property by the Department of Administration - confirmed. Source: https://codes.findlaw.com/ak/title-44-state-government/ak-st-sect-44-68-110/
- AS 44.21 is the Department of Administration chapter; AS 44.21.045 exists and AS 44.21.050 is repealed, so 44.21.049 falls between them - confirmed from the Justia index summary. Source: https://law.justia.com/codes/alaska/title-44/chapter-21/article-1/
- Alaska Const. art. II, § 18: laws take effect 90 days after enactment unless two-thirds of each house sets another date - confirmed. Source: https://policyrisk.com/states/alaska/constitution?article=II
- Department of Health is the current name of the agency administering CON and Medicaid (the application is filed with "the department" under AS 18.07) - confirmed. Source: https://health.alaska.gov/media/emnn4xnz/certificate-of-need-statutes.pdf
- Administrative orders are the Governor's numbered directive series - confirmed. Source: https://gov.alaska.gov/administrative-orders/

## Not verified

- Whether AS 44.62.338, AS 08.01.068, and AS 47.07.049 are unused numbers - akleg.gov statute pages returned HTTP 403 and the mirror tried had an expired certificate.
- Alaska Const. art. IX, § 7 (dedicated funds), §§ 8 and 11 (state debt), art. III, §§ 1 and 24 (executive power; supervision of departments) - consistent with general knowledge of the constitution but the text was not opened.
- AS 31.05 (AOGCC), AS 38.05 (state land), AS 46.03 (environmental conservation), AS 18.70 (fire protection), AS 08.64 (medicine), AS 08.68 (nursing), AS 29.10 (municipal government) - chapter subjects not individually opened.
- Exact convening date of the 35th Legislature (expected the third Tuesday of January 2027, January 19) - calculated, not sourced.
- Final 2026 status of SB 145 / HB 158.
- "Office of Information Technology" and "State Chief Information Officer" as current titles within the Department of Administration.
