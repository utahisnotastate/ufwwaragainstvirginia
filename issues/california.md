# California: validation notes

Checked: 2026-11-10 · File: [legislation/california.md](../legislation/california.md)

## Corrections applied

- **All three bill headers, context section, Governor's message**: "2025–2026 Regular Session" (ends 2026-11-30) -> "2027–2028 Regular Session", which convenes on the first Monday in December 2026 under Cal. Const. art. IV, § 3(a). Source: https://ballotpedia.org/2026_California_legislative_session
- **Context section and Governor's message, CalAIM citation**: "Welf. & Inst. Code § 14184 et seq." -> "§ 14184.100 et seq." The CalAIM Act is Article 5.51 (§§ 14184.100 - 14184.800). Source: https://california.public.law/codes/welfare_and_institutions_code_section_14184.100
- **Governor's message, Bill I parenthetical**: "Gov. Code § 11340 et seq." (APA rulemaking) -> "Gov. Code § 65920 et seq." (Permit Streamlining Act), which is the chapter Bill I actually adds § 65922.5 to. Source: bill text itself.
- **Context section, Executive Order N-12-23**: described as covering "Generative Artificial Intelligence and public computational infrastructure" -> "the 2023 executive order on state government use of generative artificial intelligence" (the order does not address public compute). Source: https://www.gov.ca.gov/wp-content/uploads/2023/09/AI-EO-No.12-_-GGN-Signed.pdf
- **Strategy, Assembly committee**: "Assembly Committee on Jobs, Economic Development, and the Economy (JEDE)" -> "Assembly Committee on Economic Development, Growth, and Household Impact" (renamed for 2025-26). Source: https://aedghi.assembly.ca.gov/
- **Executive order**: "EXECUTIVE ORDER N-XX-26", "2026", and "his direct constitutional authority" -> blank number, "20__", gender-neutral wording (the "N-" series belongs to the outgoing administration; a new Governor takes office in January 2027).
- **Strategy, trailer-bill paragraph**: added the constitutional condition that a majority-vote, immediately effective trailer bill must contain an appropriation and be identified in the budget bill (Cal. Const. art. IV, § 12(e)); removed "bypassing the Suspense File" framing.
- **Editorial**: restructured to the standard `## N.` order; removed the Governor's name from the heading; fixed "Liciprocity" -> "Reciprocity"; "Proposal I/II/III" -> "Bill I/II/III" to match the table; moved the civil-service clause under Draft Bills as an optional amendment; replaced "Labor Neutralization", "Neutralizing Opposition", "zero opposition", "guarantee", "uncontested consent calendar", "confidential briefing copies" with measured wording; merged the two strategy sections and the delivery roadmap into section 7. No stray "Plaintext" lines or unfenced bill text were found.

## Open issues (suggested pull requests)

### 1. Three "is amended to read" sections would wipe out unrelated existing law

- **Severity:** blocking
- **Where:** Bill I SEC. 2 (Bus. & Prof. Code § 115.6); Bill II SEC. 2 (Welf. & Inst. Code § 14184.102); Bill III SEC. 2 (Gov. Code § 14670)
- **Problem:** In California drafting, "Section X is amended to read:" replaces the whole section. (a) § 115.6 is the existing temporary-license program for spouses and partners of active-duty military members; the draft text would delete it (https://california.public.law/codes/business_and_professions_code_section_115.6). (b) § 14184.102 is the core CalAIM section directing DHCS to seek federal approval for and implement CalAIM; the draft would replace it with two sentences about screening (https://california.public.law/codes/welfare_and_institutions_code_section_14184.102). (c) § 14670 is the Director of General Services' authority to lease and sublet state property; it has nothing to do with surplus hardware and would be repealed by substitution (https://california.public.law/codes/government_code_section_14670).
- **Suggested PR:** Convert each to "Section ____ is added to ..., to read:" with a new, unused section number: a new section after § 115.6 in the Business and Professions Code; a new section in Article 5.51 of the Welfare and Institutions Code; and, for surplus hardware, a new section next to Public Contract Code § 10389.1 (see issue 3). Update the bill titles, digests, table, and Governor's message accordingly.

### 2. New Gov. Code § 11546.7 collides with an existing section

- **Severity:** blocking
- **Where:** Bill III SECTION 1; table; fiscal analysis part III; optional § 65922.6(c); stakeholder table
- **Problem:** Gov. Code § 11546.7 already exists (state agency website accessibility certification, added by AB 434 of 2017). §§ 11546.8 and 11546.9 are also occupied. Source: https://california.public.law/codes/government_code_section_11546.7
- **Suggested PR:** Pick an unused number in Chapter 5.6 (commencing with § 11545) after checking leginfo.legislature.ca.gov, and replace "11546.7" everywhere in the file.

### 3. Existing law already gives school districts first offer of state surplus personal property

- **Severity:** substantive
- **Where:** Bill III SEC. 2; digest ("Existing law gives the Department of General Services jurisdiction ..."); executive order ¶ 2
- **Problem:** Public Contract Code § 10389.1 already requires DGS, where feasible, to offer state surplus personal property to school districts before the public, and allows transfer below fair market value. The draft neither cites it nor explains what it adds (community colleges, a public registry, zero fee). Source: https://california.public.law/codes/public_contract_code_section_10389.1 ; https://www.dgs.ca.gov/OFAM/Surplus-Property-and-Reutilization/Services/Page-Content/Surplus-Property-Services-List-Folder/Buy-State-Federal-Surplus-Property-for-Schools
- **Suggested PR:** Redraft SEC. 2 as an amendment to (or new section beside) Pub. Contract Code § 10389.1 that extends the existing priority to community college districts and county offices of education and adds the registry; describe § 10389.1 in the digest.

### 4. Bill I is placed in the Permit Streamlining Act, which already has its own deemed-approval rule for development projects

- **Severity:** substantive
- **Where:** Bill I SECTION 1 (Gov. Code § 65922.5); optional § 65922.6 ("Nothing in this chapter")
- **Problem:** The Permit Streamlining Act (Gov. Code § 65920 et seq.) is in the Planning and Land Use title and governs "development projects"; it already deems projects approved when agencies miss its deadlines. A rule for all state licenses and operational permits does not fit that chapter's definitions, and "this chapter" in § 65922.6 would reach only the PSA. The digest mentions the PSA but not its existing deemed-approval mechanism.
- **Suggested PR:** Move the new section to Division 3 of Title 2 of the Government Code (state agencies), define its relationship to the PSA, and have the digest describe the PSA's existing deemed-approval provision.

### 5. Digest and table claim exclusions the bill text does not contain

- **Severity:** substantive
- **Where:** Bill I digest; section-by-section table row "Bill I: § 1"; stakeholder table
- **Problem:** The digest says Clean Air Act emissions permits are excluded, and the table says Coastal Commission authority, CEQA compliance, CARB rules, and hazardous waste codes are preserved. § 65922.5(c) excludes only toxic discharge permits, hazardous waste (H&S Code div. 20, ch. 6.5), the Coastal Act (Pub. Res. Code div. 20), and structural fire and seismic codes. Air permits and CEQA are not mentioned in the operative text.
- **Suggested PR:** Either add air-quality permits (Health & Saf. Code div. 26) and a CEQA savings clause to subdivision (c), or correct the digest and table.

### 6. "California Technology Commission" does not appear to exist

- **Severity:** minor
- **Where:** Bill III digest
- **Problem:** No state body by this name was found; Chapter 5.6 establishes the Department of Technology under the Director/State Chief Information Officer. The operative text does not mention the commission either.
- **Suggested PR:** Delete the reference from the digest.

### 7. Executive order ¶ 2 tells DGS to transfer at "zero cost" ahead of the statute

- **Severity:** minor
- **Where:** Companion executive order ¶ 2
- **Problem:** Under Pub. Contract Code § 10389.1 a below-market transfer to school districts requires a finding by the Director of General Services, and the section covers school districts, not community college districts. An executive order cannot waive that.
- **Suggested PR:** Reword ¶ 2 to direct DGS to use § 10389.1 to the fullest extent and to make the required finding where appropriate.

### 8. CalAIM federal authorities expire at the end of 2026

- **Severity:** minor
- **Where:** Bill II; fiscal analysis; executive order ¶ 3
- **Problem:** The draft leans on "the existing CalAIM Section 1115 demonstration waiver framework". The current CalAIM 1115 demonstration approval period runs through December 31, 2026; whatever replaces it should be named.
- **Suggested PR:** Confirm the status of the renewal on dhcs.ca.gov and refer to the successor authority.

## Verified

- Welf. & Inst. Code § 14184.100 et seq. is the CalAIM Act; § 14184.102 exists - confirmed. Source: https://california.public.law/codes/welfare_and_institutions_code_section_14184.102
- Bus. & Prof. Code § 115.6 exists (military spouse temporary license) - confirmed. Source: https://california.public.law/codes/business_and_professions_code_section_115.6
- Gov. Code § 11545 et seq. is the Department of Technology chapter - confirmed. Source: https://california.public.law/codes/government_code_section_11546.7
- Executive Order N-12-23 (Sept. 6, 2023) concerns generative AI in state government - confirmed. Source: https://www.genai.ca.gov/ca-action/executive-order
- Gov. Code § 65922.5 and Health & Saf. Code § 1204.6 appear to be unused numbers (the code mirror returns "not found" for both) - confirmed on the mirror only; recheck on leginfo. Source: https://california.public.law/codes/government_code_section_65922.5
- Assembly Committee on Economic Development, Growth, and Household Impact is the current name - confirmed. Source: https://aedghi.assembly.ca.gov/

## Not verified

- "California has no Certificate of Need law (repealed in the 1980s)" - consistent with general knowledge (the program ended in 1987) but no primary source was opened.
- Cal. Const. art. XIII B, § 6; art. IV, § 12(e); art. V, § 1; Gov. Code § 19130; Health & Saf. Code § 1204(a); Health & Saf. Code div. 20, ch. 6.5 (§ 25100); Pub. Res. Code div. 20 (§ 30000) and div. 13 (§ 21000) - believed correct, text not opened in this pass.
- Senate committee names (Governmental Organization; Business, Professions and Economic Development) and Assembly Health for 2027-28 - committees are reconstituted after the December 2026 organizational session.
- Current name of the California Primary Care Association.
- Whether Assembly and Senate consent calendars are available to bills with fiscal effect (generally they are not; all three bills would likely be keyed fiscal).
