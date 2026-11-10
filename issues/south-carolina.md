# South Carolina: validation notes

Checked: 2026-11-10 · File: [legislation/south-carolina.md](../legislation/south-carolina.md)

## Corrections applied

- **Bills I-III (effective dates), executive order**: "takes effect July 1, 2026" (already past) -> July 1, 2027, for introduction in the session convening January 2027; executive order number and date ("October, 2026") are now blanks.
- **Whole file (unfunded-mandate cite)**: S.C. Code Ann. § 6-1-315 -> §§ 4-9-55 (counties) and 5-7-310 (municipalities). Section 6-1-315 is a limit on local business license taxes and real estate/auctioneer fees, not a mandate statute. Sources: https://www.scstatehouse.gov/code/t06c001.php, https://law.justia.com/codes/south-carolina/2021/title-4/chapter-9/section-4-9-55/, https://law.counselstack.com/statute/sc/7/5-7-310
- **Context (state debt clause)**: "Section 14 restricts general obligation state debt" -> Section 13. Art. X, § 14 governs debt of political subdivisions; § 13 governs state bonded debt. The § 7 description now tracks its text (budget process so expenditures do not exceed revenue). Sources: https://law.counselstack.com/constitution/sc/X/7, https://law.counselstack.com/constitution/sc/X/14
- **Bill I § 2, section table**: new Section 40-1-115 -> Section 40-1-78. Section 40-1-115 already exists ("Term of board jurisdiction"). 40-1-78 is unoccupied and follows § 40-1-77 ("Initial license"). Source: https://www.scstatehouse.gov/code/t40c001.php
- **Bill III § 1, title, section table**: new Section 11-35-3850 in "Subarticle 3, Article 13" -> Section 11-35-3860 in Subarticle 3, Article 15. Section 11-35-3850 already exists ("Sale of unserviceable supplies"), and surplus disposal is Article 15 (Supply Management); Article 13 is "Cost Principles". Source: https://www.scstatehouse.gov/code/t11c035.php
- **Whole file (IT agency)**: "Division of Technology Operations (DTO)" -> "Office of Technology and Information Services (OTIS)", the Department of Administration's current technology office. Source: https://www.admin.sc.gov/services/technology-services/forms-forums
- **Fiscal analysis**: surplus "warehouse storage charges under SFAA" -> "at the Department of Administration"; § 11-35-3820 puts surplus sales under the Department of Administration. Source: https://www.scstatehouse.gov/code/t11c035.php
- **Executive order title**: "FRONTIER HEALTH" -> "RURAL HEALTH" (template residue from another state).
- **Editorial**: removed the named Governor; softened "engineered to clear ... without ... debate", "strictly isolates", "triggers ... an adverse fiscal rating", and the floor-strategy language; "Determination" in the fiscal analysis -> "Analysis".

## Open issues (suggested pull requests)

### 1. Bill II § 2 collides with an existing section and amends the wrong act

- **Severity:** blocking
- **Where:** Bill II § 2 (new Section 43-5-1185); memo pillar 2 ("Title 43, Chapter 5 (Public Aid/Medicaid)"); section table
- **Problem:** Section 43-5-1185 already exists ("Family skills training program"). Article 9 of Chapter 5, Title 43 is the South Carolina Family Independence Act of 1995, a Department of Social Services welfare statute, not the Medicaid statute. Source: https://www.scstatehouse.gov/code/t43c005.php
- **Suggested PR:** Move the reimbursement section to Title 44, Chapter 6 (Department of Health and Human Services), choose an unoccupied section number there after checking https://www.scstatehouse.gov/code/t44c006.php, and update the bill title, memo, and section table.

### 2. Bill II § 1 exempts equipment from licensure that does not appear to be required

- **Severity:** substantive
- **Where:** Bill II § 1 (new Section 44-7-175); context bullet 2; executive order item 3
- **Problem:** Section 44-7-260(A) lists the facility types that need a license (hospitals, nursing homes, ambulatory surgical facilities, dialysis units, freestanding or mobile technology, etc.). FQHCs, rural health clinics, county health departments, and clinical laboratories are not on the list, and buying a screening device does not turn a clinic into a "hospital outpatient facility" or "ambulatory surgical facility". Certificate of Need now applies only to nursing homes and, until § 44-7-160(B) is repealed on January 1, 2027, to hospitals. The new section also sits at 44-7-175, between the remaining CON sections (44-7-170, 44-7-180). Source: https://www.scstatehouse.gov/code/t44c007.php
- **Suggested PR:** Either identify the specific licensure trigger the bill is meant to remove (for example "freestanding or mobile technology" under § 44-7-265 and its regulations) and exempt that by name, or drop § 1 and present Bill II as a Medicaid-coverage bill. If kept, consider placing it next to § 44-7-263 ("Exemption from provisions of chapter"). Update the context bullet to state that hospital CON ends January 1, 2027.

### 3. Agency roles in Bill III do not match the surplus statute

- **Severity:** minor
- **Where:** Bill III § 1(A); context bullet 5; executive order item 2
- **Problem:** The draft has the technology office administer the program "in coordination with the State Fiscal Accountability Authority". Under Article 15, the SFAA adopts surplus regulations (§ 11-35-3810) while sales are "conducted and directed by the Department of Administration" (§ 11-35-3820) through its Surplus Property Office. The context bullet also places SFAA "within the Department of Administration"; they are separate. Sources: https://www.scstatehouse.gov/code/t11c035.php, https://www.admin.sc.gov/services/surplus-property
- **Suggested PR:** Name the Department of Administration's Surplus Property Office as administrator, keep OTIS for data sanitization, and limit SFAA to regulation-making.

### 4. Check Section 40-1-78 placement and overlap with military-spouse licensing

- **Severity:** minor
- **Where:** Bill I § 2
- **Problem:** The colliding number was moved to 40-1-78, but the Code Commissioner may prefer a different number. Article 3 of Chapter 1 (§§ 40-1-610 to 40-1-640) already provides temporary licenses for military spouses; the new section does not say how the two interact. Source: https://www.scstatehouse.gov/code/t40c001.php
- **Suggested PR:** Confirm the number with Legislative Council conventions and add a sentence that the section supplements Article 3 and any licensure compact.

## Verified

- Article 3, Chapter 23, Title 1 (Administrative Procedures, §§ 1-23-310 to 1-23-400); Section 1-23-325 unoccupied; § 1-23-370 covers licenses and sets no decision deadline - confirmed. Source: https://www.scstatehouse.gov/code/t01c023.php
- Article 3, Chapter 7, Title 44 is the "State Health Facility Licensure Act"; § 44-7-260 is "Requirements for licensure"; Section 44-7-175 unoccupied; hospital CON (§ 44-7-160(B)) repealed effective January 1, 2027 - confirmed. Source: https://www.scstatehouse.gov/code/t44c007.php
- Department of Public Health and Department of Environmental Services replaced DHEC on July 1, 2024 - confirmed. Source: https://dph.sc.gov/index.php/about/dhec-restructuring
- No general universal license recognition statute in Title 40, Chapter 1 (only military provisions in Article 3) - confirmed as of the current code page. Source: https://www.scstatehouse.gov/code/t40c001.php
- Surplus Property Office is part of the Department of Administration - confirmed. Source: https://www.admin.sc.gov/services/surplus-property

## Not verified

- "Act 20 (2023)" as the act number of the CON repeal - the code confirms the repeal, but the act number was not checked.
- S.C. Const. art. X, § 13 text and art. IV, § 1 - section headings confirmed only through secondary mirrors; the official PDF could not be parsed.
- Title 48, Chapter 39 (coastal), Title 50 (DNR), Title 23, Chapter 9 (State Fire Marshal), Title 40, Chapter 47 (physicians) - not individually fetched.
- 16 technical colleges; committee names (Senate LCI, Medical Affairs, Finance; House LCI, 3M, Ways and Means); existence of "uncontested calendars" in both chambers - not checked against primary sources.
- Whether the State Law Enforcement Division is the correct channel for the background checks described in the section table - not checked.
- Governor's office street address (1100 Gervais St.) - not checked.
