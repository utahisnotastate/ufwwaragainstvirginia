# Florida: validation notes

Checked: 2026-11-10 · File: [legislation/florida.md](../legislation/florida.md)

## Corrections applied

- **Memo salutation**: "Dear Governor DeSantis" -> "Dear Governor" (no officeholder names; the office turns over in January 2027).
- **All three bills, final section**: "take effect July 1, 2026" (past) -> "July 1, 2027" (the customary effective date for a bill passed in the 2027 Regular Session, which convenes in March under Fla. Const. art. III, § 3(b)). Source: http://www.leg.state.fl.us/statutes/index.cfm?Mode=Constitution&Submenu=3&Tab=statutes
- **Bill I, Section 3, title and table**: new "s. 456.0135" -> "s. 456.0146". Section 456.0135 already exists ("General background screening provisions"). Source: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0400-0499/0456/0456ContentsIndex.html
- **Bill II, Section 3, title and table**: new "s. 409.9082" -> "s. 409.9084". Section 409.9082 is the nursing home quality assessment; 409.9083 is also used. Source: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0400-0499/0409/0409PARTIIIContentsIndex.html
- **Bill II, Section 2 and table**: new paragraph "(r)" of s. 408.036(3) -> "(o)". Subsection (3) currently has paragraphs (a) through (n). Source: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0400-0499/0408/Sections/0408.036.html
- **Context bullet 1**: balanced-budget authority "Fla. Const. art. VII, § 5" -> "art. VII, §§ 1(d) and 5". Section 5 limits estate, inheritance and income taxes; the requirement to raise revenue sufficient for each fiscal period is § 1(d). Source: http://www.leg.state.fl.us/statutes/index.cfm?Mode=Constitution&Submenu=3&Tab=statutes
- **Context bullet 4 and fiscal note part II**: Article VII, § 18 was described as making any spending mandate "null and void unless enacted by a two-thirds vote" -> restated to match the text (local government not bound unless the Legislature finds an important state interest and one of several conditions, including a two-thirds vote, is met; two-thirds vote for laws reducing local revenue authority). Same source.
- **Context bullet 2**: removed the statement that AHCA regulates "clinical laboratories under F.S. Chapter 483". Chapter 483 now contains only Clinical Laboratory Personnel, Medical Physicists and Genetic Counseling; there is no clinical laboratory facility licensure part. Also stated what the remaining CON program covers. Sources: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0400-0499/0483/0483ContentsIndex.html and http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0400-0499/0408/Sections/0408.036.html
- **Bill II, s. 400.9906(1)(c)**: "a sovereign tribal nation" -> "a federally recognized Indian tribe" (plain statutory wording).
- **Executive order**: "26-XX", "October, 2026" -> "27-XX" and a blank 2027 date.
- **Memo, table**: "60-day deemed approved" -> "60-business-day deemed conditionally approved" (matches the bill text).
- **Strategy and tone**: removed "Governor's Executive Legislation", "zero political or procedural friction", "Neutralizes environmental and builder opposition", "completely bypassing Article VII, Section 18 hurdles", "aligns with the Florida Medical Association" (implied endorsement), "absolute", and passage "without recorded division or floor debate"; the fiscal attachment is described as an unofficial draft rather than an "REC/EDR statement".

## Open issues (suggested pull requests)

### 1. The health-practitioner reciprocity section is slower than existing law (MOBILE Act)

- **Severity:** substantive
- **Where:** Bill I, Section 3 (new s. 456.0146); memo pillar 1; table
- **Problem:** Section 456.0145, the Mobile Opportunity by Interstate Licensure Endorsement (MOBILE) Act, already requires the Department of Health or board to license qualified out-of-state health care practitioners by endorsement and to issue the license "within 7 days after receipt of all documentation required". The draft's 30-day deadline would be a step backwards, and its eligibility test differs from the MOBILE Act's. The draft also says a practitioner "licensed under this chapter" although practitioners are licensed under their own practice acts. Source: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0400-0499/0456/Sections/0456.0145.html
- **Suggested PR:** Delete Section 3 and the references to chapter 456 and DOH in the title, memo and table; say in the context section that health professions are already covered by s. 456.0145.

### 2. DBPR professions already have endorsement under s. 455.2135

- **Severity:** substantive
- **Where:** Bill I, Section 2 (new s. 455.2131)
- **Problem:** Section 455.2135 ("Interstate mobility", created by ch. 2024-274) already requires boards under chapter 455 to license by endorsement an applicant who has held an out-of-state license for at least five years and meets listed conditions, where the practice act has no endorsement path. It sets no decision deadline. The draft adds a parallel section with a different test ("substantially equivalent credentialing and examination requirements", no five-year requirement) and "Notwithstanding any other provision of law". Source: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0400-0499/0455/Sections/0455.2135.html
- **Suggested PR:** Replace Section 2 with an amendment to s. 455.2135 adding a 30-day decision deadline after a complete application (and, if intended, changing the five-year threshold), and describe it that way in the memo and table.

### 3. Florida's APA already has a 90-day deemed-approval rule

- **Severity:** substantive
- **Where:** Bill I, Section 1 (new s. 120.601); executive order item 1
- **Problem:** Section 120.60(1) already requires every license application to be approved or denied within 90 days after receipt of a completed application, and an application not acted on in time "is considered approved" (with a notice step and the exam and conditions provisos). "License" under chapter 120 already includes permits and certificates. The draft creates a second, 60-business-day (about 84 calendar days) "conditional approval" rule for a newly defined "administrative permit" without amending or reconciling s. 120.60, and limits it to agencies "under the authority of the Governor", which leaves out Cabinet agencies. Source: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0100-0199/0120/Sections/0120.60.html
- **Suggested PR:** Either drop Section 1 or recast it as an amendment to s. 120.60(1) shortening the 90-day period for a defined class of licenses, keeping that subsection's existing default-approval mechanics; correct the memo, which presents deemed approval as new.

### 4. Bill II exempts screening devices from three regimes that do not apply to them

- **Severity:** substantive
- **Where:** Bill II, Sections 1 and 2; context bullet 2; executive order item 3
- **Problem:** (a) Certificate of need under s. 408.036(1) now applies only to nursing home and ICF/DD beds, new health care facilities of the remaining regulated types, conversions, and hospices; the section does not use the concept of a "new institutional health service" and does not reach equipment, so new paragraph (3)(o) exempts nothing. (b) Chapter 483 no longer has clinical laboratory facility licensure, so "clinical laboratory licensure under chapter 483" has no object. (c) Part X of chapter 400 licenses clinics, not devices, and its definition section (s. 400.9905) already carries a long list of exempt entities; the draft does not show that the named sites are licensed clinics today. Sources: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0400-0499/0408/Sections/0408.036.html and http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0400-0499/0483/0483ContentsIndex.html and http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0400-0499/0400/0400PARTXContentsIndex.html
- **Suggested PR:** Delete Section 2 and the chapter 483 references; check the exemptions in s. 400.9905(4) for FQHCs, rural health clinics and county health departments and, if they are already exempt, delete Section 1 as well and move the equipment definition into the Medicaid section. Update the bill title, memo, table and executive order item 3.

### 5. Bill III, Section 2 adds a substantive exemption as a numbered definition in s. 282.0041

- **Severity:** blocking
- **Where:** Bill III, Section 2; table row "s. 282.0041(18)"
- **Problem:** Section 282.0041 is the definitions section of chapter 282 and already has subsections (1) through (38); subsection (18) defines "Event". "Subsection (18) is added" cannot be executed, and a permitting exemption does not belong in a definitions list. The exemption also purports to waive "state and regional environmental ... permitting reviews", which conflicts with the package's promise to leave DEP and water management district authority untouched. Source: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0200-0299/0282/Sections/0282.0041.html
- **Suggested PR:** Delete Section 2, or move a narrowed exemption (naming the specific reviews) into new s. 273.056 as a subsection; fix the title and table.

### 6. Chapter 273 puts surplus decisions with each agency custodian, not DMS

- **Severity:** minor
- **Where:** Bill III, Section 1 (new s. 273.056); executive order item 2
- **Problem:** Under ss. 273.05 and 273.055 each property custodian certifies and disposes of its own surplus (transfer to another governmental entity, sale or donation to a nonprofit, public sale), under its own rules; DMS approval is required only for vehicles, watercraft and aircraft. The draft assumes a central DMS disposal pipeline and directs "the public university system" as if it were a custodian. Current law already allows the transfers the bill wants; what is new is the mandatory first offer and priority order. Sources: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0200-0299/0273/Sections/0273.05.html and http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0200-0299/0273/Sections/0273.055.html
- **Suggested PR:** Redraft the duty as a requirement on each custodian (using the chapter 273 definitions) to list qualifying equipment on a DMS-hosted registry before disposing of it under s. 273.055(3), and soften executive order item 2 accordingly.

### 7. Status of the Florida Digital Service

- **Severity:** minor
- **Where:** Context bullet 5; memo; Bill III; table; executive order item 2
- **Problem:** Bills in the 2025 and 2026 sessions proposed replacing the Florida Digital Service with a new state technology agency. Whether any passed could not be confirmed; the current s. 282.0041 definitions page does not mention the Florida Digital Service. Source: https://www.flsenate.gov/Session/Bill/2025/7026
- **Suggested PR:** Confirm the current name and statutory home of the state's enterprise IT office in chapter 282 and replace "Florida Digital Service (FLDS)" throughout if it has changed.

## Verified

- Fla. Const. art. VII, § 5 (income tax limits), § 1(d) (revenue sufficient for expenses), § 11 (state bonds), § 18 (local mandates); art. III, § 3 (60-day regular session, convening in March in odd-numbered years); art. IV, § 1 (executive power) - confirmed. Source: http://www.leg.state.fl.us/statutes/index.cfm?Mode=Constitution&Submenu=3&Tab=statutes
- Chapter 120 has no s. 120.601 (index runs 120.60, 120.62), so the number is free - confirmed. Source: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0100-0199/0120/0120ContentsIndex.html
- Chapter 455 has no s. 455.2131 - confirmed. Source: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0400-0499/0455/0455ContentsIndex.html
- Chapter 400, Part X is the Health Care Clinic Act (ss. 400.990-400.995); s. 400.9906 is free - confirmed. Source: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0400-0499/0400/0400PARTXContentsIndex.html
- Chapter 273 is State-Owned Tangible Personal Property; ss. 273.05 and 273.055 are the surplus and disposition sections; s. 273.056 is free - confirmed. Source: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0200-0299/0273/0273ContentsIndex.html
- Most hospital CON was repealed; remaining CON covers nursing homes, hospices and ICF/DDs - consistent with current s. 408.036. Source: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0400-0499/0408/Sections/0408.036.html

## Not verified

- Chapter 2019-136, Laws of Florida, as the act that repealed hospital CON - not fetched.
- Chapter-level references: 403 (DEP), 373 (water management), 161 (coastal construction), 633 (State Fire Marshal), Title XXXV (agriculture), 458 and 459 (medical and osteopathic practice) - not individually fetched.
- Committee names for the 2026-2028 term (Senate Regulated Industries, Health Policy, Fiscal Policy; House Commerce, Health & Human Services, State Affairs) - they match recent terms, but each chamber reorganizes after the November 2026 election and the new structure was not available.
- Whether the Senate or House will use a consent calendar in 2027.
- The role of the Revenue Estimating Conference and EDR in bill fiscal analysis (bill analyses are normally prepared by committee staff) - the fiscal block's header was left as is under its unofficial-draft banner.
- Florida College System Council of Presidents; Associated Industries of Florida - names not checked.
- That ss. 456.0146 and 409.9084 are free - inferred from the chapter indexes, which list neither number.
