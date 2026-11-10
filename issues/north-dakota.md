# North Dakota: validation notes

Checked: 2026-11-10 · File: [legislation/north-dakota.md](../legislation/north-dakota.md)

## Corrections applied

- **Memo, fiscal analysis, strategy (local mandate cite)**: "N.D.C.C. § 54-03-25" -> "Joint Rule 502". Section 54-03-25 is "Bills and amendments affecting workforce safety and insurance fund - Actuarial impact statement"; fiscal notes for counties, cities and school districts are governed by Joint Rule 502. Sources: https://ndlegis.gov/cencode/t54c03.pdf and https://ndlegis.gov/legislative-bill-drafting-manual/preparationoffiscalnotes.pdf
- **Context (Legacy Fund bullet)**: "principal ... is constitutionally protected from depletion" / "Inviolability" -> accurate description of N.D. Const. art. X, § 26 (principal may be spent by a two-thirds vote of each house, capped at five percent of principal per biennium). Source: https://ndlegis.gov/constit/a10.pdf
- **Context (clinical licensing bullet)**: "phased out Certificate of Need (CON) requirements for general acute beds" and "clinical diagnostic deployment remain[s] heavily regulated ... under Title 23 and Chapter 23-16" -> North Dakota no longer operates a general CON program (chapter 23-17.2 repealed in 1995) but keeps a moratorium on long-term care bed capacity in N.D.C.C. § 23-16-01.1; chapter 23-16 licenses hospitals. Sources: https://ndlegis.gov/cencode/t23c16.pdf and https://law.justia.com/codes/north-dakota/2009/t23/pdf/t23c172.pdf
- **All three bills, effective date**: "August 1, 2026" (past) -> "August 1, 2027" (the next regular session convenes January 2027; August 1 is the usual effective date for non-emergency, non-appropriation measures).
- **Executive order**: "EXECUTIVE ORDER 2026-XX" and "2026" signing year -> blanks; "[NAME]" placeholders added.
- **Strategy (Senate routing)**: "Senate Industry, Business and Labor Committee" -> "Senate Industry and Business Committee" (the Senate committee is now "Industry and Business"; a separate "Workforce Development" committee exists). Source: https://ndlegis.gov/sites/default/files/resource/69-2025/miscellaneous/2025-ndla-senate-standing-committees.pdf
- **Context (tribal colleges)**: "Turtle Mountain Community College" -> "Turtle Mountain College" (renamed). Source: https://tm.edu/wp-content/uploads/2025/02/Prospectus-2025.pdf
- **Memo**: "Chapter 54-44.4 (State Purchasing)" -> "(State Purchasing Practices)". Source: https://ndlegis.gov/cencode/t54c44-4.pdf
- **Section 3 heading**: "NORTH DAKOTA Century Code Format" -> "North Dakota Century Code Format".
- **Section table**: chapter references written as sections ("N.D.C.C. § 28-32", "§ 23-16", "§ 50-24.1", "§ 54-44.4", "§ 54-59") -> "N.D.C.C. ch. ..."; "identical accreditation standards" -> "substantially equivalent credentialing standards" to match the bill text.
- **Tone**: "engineered to navigate ... without friction or committee delays", "Prevents energy sector and agricultural friction", "aligns with the North Dakota Medical Association", "Secure early endorsements", "Mobilize", and the request to clear both chambers "without roll-call division or contested debate" replaced with measured wording.

## Open issues (suggested pull requests)

### 1. Bill II has no certificate-of-need or facility-licensing barrier to remove

- **Severity:** substantive
- **Where:** Bill II § 1; context bullet 2; memo pillar 2; executive order paragraph 3
- **Problem:** North Dakota repealed its hospital CON chapter (23-17.2) in 1995. Chapter 23-16 licenses medical hospitals as institutions; nothing in it requires a separate license, "specialized laboratory facility licensure" or "ambulatory surgical center classification" for acquiring or using a screening device, and the chapter does not mention clinical laboratories at all. The exemption in Bill II § 1 therefore exempts equipment from requirements that the cited chapter does not impose. Source: https://ndlegis.gov/cencode/t23c16.pdf
- **Suggested PR:** Either drop Section 1 and keep only the medical assistance section (re-pointing its cross-reference), or identify the specific North Dakota statute or rule that actually restricts these devices and amend that. Rewrite the memo and executive order paragraph 3 accordingly.

### 2. Bill III amends the purchasing chapter, not the surplus property statute, and conflicts with it

- **Severity:** substantive
- **Where:** Bill III § 1; memo pillar 3; section table
- **Problem:** Chapter 54-44.4 is "State Purchasing Practices". Disposition of state surplus property is governed by N.D.C.C. § 54-44-04.6, which requires surplus property to be transferred "at fair market value" to state agencies, political subdivisions and eligible nonprofits before sale, and directs proceeds to the surplus property operating fund. A zero-cost priority transfer placed in chapter 54-44.4 would conflict with that section without amending it. Source: https://ndlegis.gov/cencode/t54c44.pdf
- **Suggested PR:** Redraft Section 1 as an amendment and reenactment of section 54-44-04.6 (or a new section to chapter 54-44 that expressly applies "notwithstanding section 54-44-04.6"), and address the effect on the surplus property operating fund in the fiscal analysis. Confirm whether tribal colleges are eligible transferees under subsection 3.

### 3. Bill I § 2 ignores chapter 43-51 and is not assigned to a chapter

- **Severity:** substantive
- **Where:** Bill I § 2
- **Problem:** Chapter 43-51 ("Professional and Occupational Licensing") already authorizes boards to license out-of-state ("foreign") practitioners without examination after two years of practice (§ 43-51-06, permissive), to recognize licenses by rule (§ 43-51-07), and requires expedited treatment of military members and spouses (§§ 43-51-11.1, 43-51-11.2). Its definition of "board" excludes the board of accountancy, electrical board, real estate bodies, contractor licensing, the board of medicine and the board of dental examiners. The draft creates "a new section to title 43" with no chapter, does not say whether those exclusions apply, and does not reference the existing sections. Source: https://ndlegis.gov/cencode/t43c51.pdf
- **Suggested PR:** Draft Section 2 as a new section to chapter 43-51 (or an amendment to § 43-51-06 changing "may" to "shall" with a thirty-day deadline), state which boards are covered, and describe the existing law in the context section.

### 4. State Fire Marshal exclusion may not match who reviews building plans

- **Severity:** minor
- **Where:** Bill I § 1(3)(d); context bullet 3
- **Problem:** The exclusion covers "structural plan reviews and life-safety building inspections conducted by the state fire marshal under title 18". It was not confirmed that the State Fire Marshal performs structural plan review, or where the office and the state building code now sit in the Century Code.
- **Suggested PR:** Confirm the current chapters for the State Fire Marshal and the state building code and cite them precisely; widen the exclusion to building-code plan review by whichever entity performs it.

## Verified

- N.D.C.C. chapter 23-16 is "Licensing Medical Hospitals", administered by the department of health and human services - confirmed. Source: https://ndlegis.gov/cencode/t23c16.pdf
- N.D.C.C. chapter 54-44.4 is "State Purchasing Practices" (office of management and budget) - confirmed. Source: https://ndlegis.gov/cencode/t54c44-4.pdf
- N.D. Const. art. X, § 13 (state debt and bonds) and § 26 (legacy fund) - confirmed. Source: https://ndlegis.gov/constit/a10.pdf
- Chapter 43-51 exists within Title 43 and covers out-of-state practitioners - confirmed. Source: https://ndlegis.gov/cencode/t43c51.pdf
- Senate standing committees include Human Services, Industry and Business, State and Local Government, Workforce Development - confirmed. Source: https://ndlegis.gov/sites/default/files/resource/69-2025/miscellaneous/2025-ndla-senate-standing-committees.pdf
- The 2025 session was the 69th Legislative Assembly, so the January 2027 session is the 70th; the draft bills carry no session label, so nothing needed changing.

## Not verified

- House committee names ("Industry, Business and Labor", "Human Services") - consistent with secondary sources (Ballotpedia) but the official 2025 House roster was not retrieved.
- Chapter 28-32 title ("Administrative Agencies Practice Act"), chapter 50-24.1 ("Medical Assistance"), chapter 54-59 ("Information Technology Department"), Titles 23.1, 38, 61 and 18 subject matter - not fetched in this pass.
- The 80-day session limit and N.D. Const. art. V as the source of executive authority - not fetched.
- Existence and rules of House and Senate consent calendars - not checked; the strategy text was softened rather than verified.
- Whether any existing North Dakota statute already sets a general permit decision deadline for agencies - no search was completed.
- Bill-heading conventions and the default effective date rule (August 1) - stated from general knowledge, not checked against the bill drafting manual.
- Association names (GNDC, NDMA, NDHA, NDACo, League of Cities, Petroleum Council, Lignite Energy Council) and the list of North Dakota University System institutions - not checked.
