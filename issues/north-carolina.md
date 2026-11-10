# North Carolina: validation notes

Checked: 2026-11-10 · File: [legislation/north-carolina.md](../legislation/north-carolina.md)

## Corrections applied

- **Context, memo, fiscal analysis, strategy (local mandate cite)**: "G.S. 120-157" (a section number that is "Reserved for future codification purposes") and "certified local fiscal note" -> G.S. 120-30.45 (Local Government Fiscal Information Act; fiscal note prepared by the Fiscal Research Division). Sources: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_120/GS_120-157.html and https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_120/GS_120-30.45.html
- **Bill II § 1, Bill II § 2 cross-reference, section table**: new subsection "G.S. 131E-184(h)" -> "G.S. 131E-184(i)". Subsection (h) is already occupied (Legacy Medical Care Facility exemption); (h) is the last existing subsection. Source: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_131E/GS_131E-184.html
- **Bill III § 1, section table**: new section "§ 143-64.06" -> "§ 143-64.07". G.S. 143-64.06 already exists ("North Carolina State University may sell timber"); 143-64.07 returns no section. Source: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/ByArticle/Chapter_143/Article_3A.html
- **All three bill headings**: "SESSION 2026" -> "SESSION 2027" (the next regular session convenes the second Wednesday of January 2027 under G.S. 120-11.1). Source: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_120/GS_120-11.1.html
- **All three bills, effective date**: "July 1, 2026" (past) -> "July 1, 2027".
- **Bill III "Referred to" line and strategy section**: "House State Government Committee" -> "House State and Local Government Committee" (current House standing committee name). Source: https://www.ncleg.gov/Committees
- **Context (compute bullet)**: surplus property and NCDIT both attributed to "G.S. Chapter 143B" -> surplus property under G.S. Chapter 143, Article 3A; NCDIT under G.S. Chapter 143B, Article 15. Source: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/ByArticle/Chapter_143/Article_3A.html
- **Context**: "NCCCS - 58 campuses" -> "58 colleges" (58 colleges, many with multiple campuses).
- **Context (budget bullet)**: claim that proposals trigger "immediate referral to a study committee by the Fiscal Research Division ... and OSBM" removed (neither office refers bills to committees); now "draws close scrutiny from".
- **Fiscal analysis**: "under the statutory state debt ceiling" deleted; no fixed statutory debt ceiling was identified.
- **Executive order**: "EXECUTIVE ORDER NO. 3XX" -> "NO. ___" (numbering restarts with each Governor); "October, 2026" -> blank date; "[NAME]" placeholder added over the Governor line; "FRONTIER HEALTH" -> "RURAL HEALTH".
- **Bills**: "Sponsors: (Joint Bipartisan Leadership Sponsorship)" -> "Sponsors: [To be determined]".
- **Strategy**: "NCCCS State Board" -> "State Board of Community Colleges (NCCCS)"; request for placement on "Senate and House Uncontested Calendars" removed (no calendar of that name was found for either chamber); over-promising language ("engineered to clear ... with zero political or procedural friction", "eliminate pushback", "Neutralizes opposition", "aligns with the North Carolina Medical Society") replaced with measured wording.

## Open issues (suggested pull requests)

### 1. Bill I § 1 uses an occupied section number in the wrong Article

- **Severity:** blocking
- **Where:** Bill I, Section 1 ("§ 150B-19.4" in "Article 2A of Chapter 150B"); section table row 1
- **Problem:** G.S. 150B-19.4 already exists ("Limitation on rules with substantial financial costs", S.L. 2025-82, s. 3). Article 2A is titled "Rules" and governs rulemaking, not permit processing. Source: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/ByArticle/Chapter_150B/Article_2A.html. The existing licensing provision in the APA is G.S. 150B-3 ("Special provisions on licensing"), in Article 1, which sets no decision deadline: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_150B/GS_150B-3.html
- **Suggested PR:** Move the shot-clock out of Article 2A, for example as a new section in Article 1 next to G.S. 150B-3 (after confirming the chosen number is unassigned), and update the section table. Also reconcile the definition with the Chapter 150B definitions of "agency" and "license", and with the Chapter 150B exemptions in G.S. 150B-1.

### 2. Bill II § 2 uses an occupied section number

- **Severity:** blocking
- **Where:** Bill II, Section 2 ("§ 108A-55.5"); section table row 4
- **Problem:** G.S. 108A-55.5 ("Eligibility monitoring for medical assistance"), 108A-55.6, 108A-55.7 (effective January 1, 2027) and 108A-55.8 (S.L. 2026-1) all exist. Sources: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_108A/GS_108A-55.5.html and the corresponding pages for 55.6, 55.7, 55.8. The next free number was not established, so the draft was left unchanged.
- **Suggested PR:** Renumber to the first unassigned number in Part 6 of Article 2 of Chapter 108A (check 108A-55.9 and anything added in the 2026 session), and update the section table.

### 3. The certificate of need exemption is probably legally unnecessary

- **Severity:** substantive
- **Where:** Context bullet 2; Bill II § 1; executive order paragraph 3
- **Problem:** CON review applies only to a "new institutional health service". After the 2023 amendments (S.L. 2023-7), equipment is covered only if it is one of the listed technologies (MRI, PET, linear accelerator, cardiac catheterization, etc.), is "major medical equipment" costing more than \$2,000,000, or pushes a facility over the \$3,000,000 "diagnostic center" threshold (counting items of \$10,000 or more). FQHCs, rural health clinics and local health departments are not listed "health service facilities". Low-cost point-of-care screening devices are therefore not subject to CON today. Source: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_131E/GS_131E-176.html. The executive order also directs NCDHHS to describe the equipment as "exempt ... under G.S. 131E-184", which contains no such exemption until the bill passes.
- **Suggested PR:** Either recast Bill II § 1 as a clarifying provision (for example, excluding this equipment from the diagnostic-center cost aggregation in G.S. 131E-176(7a)) and say so in the context section, or drop the CON section and keep only the Medicaid section. In the executive order, cite G.S. 131E-176 definitions rather than G.S. 131E-184.

### 4. Existing neighboring-state license recognition law overlaps Bill I § 2

- **Severity:** substantive
- **Where:** Bill I, Section 2 (new § 93B-15.2)
- **Problem:** G.S. 93B-15.3 (S.L. 2025-61) already requires boards to license applicants licensed for at least one year in Georgia, South Carolina, Tennessee, Virginia or West Virginia, with a long list of excluded professions (Chapter 90 health care practitioners, architects, CPAs, engineers, veterinarians, attorneys and others) and no processing deadline. G.S. 93B-15.1 covers military-trained applicants and spouses. The draft does not mention either, applies to all states and all boards "notwithstanding any other provision of law", and would silently override the 2025 exclusions. Source: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_93B/GS_93B-15.3.html
- **Suggested PR:** Redraft Section 2 as an amendment to G.S. 93B-15.3 (extend to all states and add the 30-day deadline), state expressly which of the 2025 exclusions are kept, and describe the existing law in the context section and memo. Section number 93B-15.2 itself appears to be unassigned.

### 5. Existing surplus-computer priority points elsewhere

- **Severity:** substantive
- **Where:** Bill III § 1; executive order paragraph 2
- **Problem:** G.S. 143-64.03(b) already directs the State Surplus Property Agency to give priority for surplus computer equipment to nonprofits that refurbish computers for low-income students and households, and G.S. 143-64.03(b1) lets UNC convey its surplus computer equipment to those nonprofits. Bill III creates a different priority order without amending or referencing these provisions. Source: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/ByArticle/Chapter_143/Article_3A.html
- **Suggested PR:** Amend G.S. 143-64.03(b)/(b1) directly or add a subsection stating how the new priority order ranks against the existing refurbisher priority; narrow the executive order's "immediately halt" language to match.

### 6. Building code citation

- **Severity:** minor
- **Where:** Context bullet 3
- **Problem:** The context places the State Building Code and the Office of State Fire Marshal together "under G.S. Chapter 58". The Building Code Council and code are established in Chapter 143, Article 9; only the OSFM provisions were confirmed generally as Chapter 58 material and were not checked section by section.
- **Suggested PR:** Cite G.S. Chapter 143, Article 9 for the State Building Code and the specific Chapter 58 article for OSFM.

## Verified

- G.S. Chapter 131E, Article 9 / G.S. 131E-175 et seq. is the Certificate of Need law; G.S. 131E-184 is "Exemptions from review" - confirmed. Source: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_131E/GS_131E-184.html
- Article 3A of Chapter 143 is "Surplus Property", administered by the Department of Administration as State Surplus Property Agency - confirmed. Source: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/ByArticle/Chapter_143/Article_3A.html
- Chapter 93B covers occupational licensing boards; 93B-15.2 is not an existing section (404 on the code site) - confirmed. Source: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/ByChapter/Chapter_93B.html
- Article 2 of Chapter 108A is "Programs of Public Assistance" - confirmed. Source: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/ByArticle/Chapter_108A/Article_2.html
- Committee names: Senate "Rules and Operations of the Senate", "Health Care", "State and Local Government"; House "Rules, Calendar, and Operations of the House", "Health" - confirmed. Source: https://www.ncleg.gov/Committees
- Regular sessions convene biennially on the second Wednesday in January after the election (G.S. 120-11.1) - confirmed. Source: https://www.ncleg.gov/EnactedLegislation/Statutes/HTML/BySection/Chapter_120/GS_120-11.1.html

## Not verified

- N.C. Const. art. III, § 5(3) (balanced budget) and art. III, § 1 (executive power) - believed correct but the constitutional text was not fetched in this pass.
- G.S. Chapter 143B, Article 15 as the Department of Information Technology article, and "Division of Health Benefits" as the Medicaid agency - not fetched in this pass.
- Bill heading conventions ("Short Title", "(Public)", "DRB" draft number format) - not compared against a current introduced bill.
- Whether executive orders are attested by the Secretary of State - not checked.
- Association names (NCHA, NCMS, NCACC, NCLM, NC Chamber) and the HBCU list - not checked.
