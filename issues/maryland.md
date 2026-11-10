# Maryland: validation notes

Checked: 2026-11-10 · File: [legislation/maryland.md](../legislation/maryland.md)

## Corrections applied

- **Context, Md. Const. Art. III, § 52**: said the General Assembly "may strike or reduce executive appropriations but cannot add funds" -> now states that since the fiscal 2024 budget the General Assembly may increase, reduce, or add Executive Branch items within the Governor's proposed total (2020 constitutional amendment, Question 1). Source: https://ballotpedia.org/Maryland_Legislative_Authority_over_State_Budget_Amendment_(2020) ; https://mgaleg.maryland.gov/2020RS/fnotes/bil_0008/sb1028.pdf
- **Context, Total Cost of Care bullet**: described the TCOC Model as current -> now notes that it was succeeded by the AHEAD Model on January 1, 2026 (bill text left unchanged; see open issue 3). Source: https://health.maryland.gov/mdpcp/Pages/AHEAD-Model.aspx
- **Bill I, § 10-227(D)(2)**: "procurement limitations under Title 12, Subtitle 1 of the State Personnel and Pensions Article" -> "Title 13, Subtitle 4" (the State service contracts subtitle, §§ 13-401 et seq., which sets the State-employee preference and Board of Public Works approval for service contracts). Table and context wording conformed. Source: https://law.counselstack.com/statute/md/gsp/13-401
- **Bill I, § 1-208(A)(1)**: "this Commonwealth" -> "this State".
- **Bill III § 3A-314(C) and executive order recital**: "Gateway municipalities" / "Gateway Cities" (a Massachusetts statutory designation, not a Maryland one) -> "municipalities".
- **All three bills**: no effective-date section -> added "SECTION 2. AND BE IT FURTHER ENACTED, That this Act shall take effect October 1, 2027." (standard Maryland form and customary date).
- **Fiscal analysis, part II heading**: "(MD. CODE ANN., ART. 24)" -> "(STATE GOVERNMENT ARTICLE, § 2-1501 ET SEQ.)", where "mandate" is defined and the local-mandate fiscal note requirement sits. "(Revised Package)" -> "(Draft Package)". Source: https://law.justia.com/codes/maryland/2019/state-government/title-2/subtitle-15/part-i/sect-2-1505/
- **Strategy, House committees**: "Health and Government Operations (HGO) Committee" -> House Health Committee plus the new government/labor committee (HGO was divided for the 2026 session). Source: https://marylandmatters.org/2025/12/29/pena-melnyk-unveils-house-leadership-shake-up-expands-standing-committees/
- **Executive order**: "01.01.2026.XX", "2026", "his constitutional authority" -> "01.01.20__.__", "20__", gender-neutral wording.
- **Editorial**: restructured to the standard `## N.` order; removed the administration slogan from the Governor's message; removed "uncontested consent calendar", "without opposition", "engineered for immediate passage", "guarantees zero displacement"; table "identical accreditation standards" -> "substantially equivalent licensing standards" (matches bill text). No stray "Plaintext" lines or unfenced bill text were present in the file as received.

## Open issues (suggested pull requests)

### 1. Bill III adds "§ 3A-314" to a title that no longer exists

- **Severity:** blocking
- **Where:** Bill III ("BY adding to ... Section 3A-314"); Governor's message; table
- **Problem:** Title 3A of the State Finance and Procurement Article (Department of Information Technology) was renumbered as Title 3.5 (§§ 3.5-101 to 3.5-702) in 2022. A section numbered 3A-314 cannot be added, and § 3.5-314 appears to be occupied (it was among the sections amended by the same 2022 act). Source: https://legiscan.com/MD/text/SB812/id/2586486/Maryland-2022-SB812-Chaptered.pdf ; https://law.counselstack.com/statute/md/gsf/3.5-307
- **Suggested PR:** Renumber to an unused section of Title 3.5, Subtitle 3 (or a new subtitle) after checking the current code on mgaleg.maryland.gov; replace "3A-314" throughout.

### 2. Bill I's reciprocity section collides with an existing section and cannot reach health boards from that article

- **Severity:** blocking
- **Where:** Bill I, Business Occupations and Professions § 1-208
- **Problem:** A § 1-208 already appears to exist in the Business Occupations and Professions Article (payment of license issuance/renewal fees). Separately, boards under the Maryland Department of Health are governed by the Health Occupations Article, and many Department of Labor licenses by the Business Regulation Article, so a section in Business Occupations and Professions would not bind them. Source: https://mgaleg.maryland.gov/2024RS/Statute_Web/gbo/gbo.pdf
- **Suggested PR:** Confirm the next unused number in Title 1 of the Business Occupations and Professions Article and add parallel sections to the Health Occupations Article (Title 1) and, if intended, the Business Regulation Article; or place one general provision in the State Government Article. Note existing occupation-specific reciprocity authority (e.g. real estate, § 17-3A-01 et seq.; several health boards) so the new text does not conflict with it. Source: https://mgaleg.maryland.gov/2024RS/fnotes/bil_0006/hb0146.pdf

### 3. Bill II and the fiscal analysis are built on the Total Cost of Care Model, which ended

- **Severity:** substantive
- **Where:** Bill II title, purpose paragraph, § 15-103.8(B); Governor's message; table; fiscal analysis; executive order recital; strategy
- **Problem:** Maryland moved from the TCOC Model to the AHEAD Model on January 1, 2026; CMS announced the end of the TCOC Model as of December 31, 2025. Statutory text referring to "Maryland's TCOC population health savings benchmarks" would be obsolete on enactment. Source: https://www.cms.gov/priorities/innovation/innovation-models/md-tccm ; https://hscrc.maryland.gov/Pages/ahead-model.aspx
- **Suggested PR:** Replace TCOC references with model-neutral wording ("the State's all-payer model agreement with the federal Centers for Medicare and Medicaid Services, or a successor agreement") in the bill, message, table, fiscal analysis, and order; retitle Bill II's heading accordingly.

### 4. The certificate of need exemption may not correspond to any existing requirement

- **Severity:** substantive
- **Where:** Bill II, § 19-120.2; executive order ¶ 3
- **Problem:** Health - General § 19-120 requires a certificate of need for listed "health care projects" (new or relocated health care facilities, bed changes, certain new services, hospital capital expenditures over a threshold). No provision was found requiring a CON for an FQHC or local health department to acquire diagnostic equipment, and those clinics are not "ambulatory surgical facilities". The exemption therefore appears to be declaratory, and "qualified community health center licensed under this title" is not an existing licensure category that was found. Source: https://law.justia.com/codes/maryland/2022/health-general/title-19/subtitle-1/part-ii/section-19-120/
- **Suggested PR:** Ask MHCC staff or check § 19-114 definitions; either reframe § 19-120.2 as "for the avoidance of doubt" and drop the ambulatory surgical facility language, or remove the section and keep only the Medicaid provision. Executive order ¶ 3 should direct MHCC (which administers CON), not MDH with HSCRC, to issue any clarifying guidance.

### 5. Surplus-hardware section should be reconciled with the existing excess/surplus property subtitle

- **Severity:** substantive
- **Where:** Bill III, § 4-509
- **Problem:** Title 4, Subtitle 5 (§§ 4-501 to 4-508) already has DGS offer "excess" property to other State units before it becomes "surplus", and § 4-504 allocates transfer costs to the receiving unit. The draft uses "surplus" for property that is still being offered to public bodies, promises "zero asset-transfer cost" contrary to § 4-504's cost rule (it does say "notwithstanding § 4-504"), and does not address Board of Public Works rules for disposal. Source: https://codes.findlaw.com/md/state-finance-and-procurement/md-code-state-fin-and-proc-sect-4-504/ ; https://dgs.maryland.gov/Documents/inventory/InventoryControlManual.pdf
- **Suggested PR:** Use the subtitle's defined terms, state who bears transport cost, and add a cross-reference to Board of Public Works disposal regulations.

### 6. Non-displacement clause cites Title 6 of the State Personnel and Pensions Article without a clear basis

- **Severity:** minor
- **Where:** Bill I, § 10-227(D)(1)
- **Problem:** "Permanent State employee subject to Title 6" could not be matched to the title that governs layoffs or classification; the subject of Title 6 was not confirmed.
- **Suggested PR:** Replace with "an employee in the State Personnel Management System" or the correct title after checking the article's table of contents.

## Verified

- Health - General § 19-120 is the certificate of need requirement administered by the Maryland Health Care Commission - confirmed. Source: https://law.justia.com/codes/maryland/2022/health-general/title-19/subtitle-1/part-ii/section-19-120/
- State Finance and Procurement Title 4, Subtitle 5 (§§ 4-501 to 4-508) is "Excess and Surplus Property" under DGS; § 4-504 covers disposal; § 4-509 is beyond the existing range - confirmed. Source: https://dgs.maryland.gov/Documents/inventory/InventoryControlManual.pdf
- State Personnel and Pensions Title 13, Subtitle 4 governs State service contracts - confirmed. Source: https://law.counselstack.com/statute/md/gsp/13-401
- HSCRC administers all-payer hospital rate setting under a CMMI agreement - confirmed. Source: https://hscrc.maryland.gov/Pages/ahead-model.aspx
- Maryland has no universal license recognition statute; reciprocity is occupation-specific - confirmed as far as sources found. Source: https://mgaleg.maryland.gov/2024RS/fnotes/bil_0006/hb0146.pdf
- Local-mandate statements in fiscal and policy notes are governed by State Government Article Title 2, Subtitle 15 - confirmed. Source: https://law.justia.com/codes/maryland/2019/state-government/title-2/subtitle-15/part-i/sect-2-1505/

## Not verified

- Whether State Government § 10-227, Health - General § 19-120.2, and Health - General § 15-103.8 are unused numbers - the section lists were not retrievable; § 19-120.1 exists, so check the next numbers carefully.
- Exact official name of the new House committee that took the government-operations half of HGO, and whether Economic Matters and the Senate committees keep their names for the 2027-2030 term.
- Md. Const. Art. II, § 1 as the executive-power clause; 90-day session length - consistent with general knowledge, text not opened.
- Title 9 of the Environment Article as the correct scope for MDE permits (air permits are in Title 2; the exclusion may be too narrow).
- "MPEC" (Maryland Professional Employees Council) as a current bargaining representative; TEDCO's role.
- Executive order numbering format 01.01.YYYY.NN - not rechecked.
