# Wisconsin: validation notes

Checked: 2026-11-10 · File: [legislation/wisconsin.md](../legislation/wisconsin.md)

## Corrections applied

- **All three bills, heading; fiscal analysis subtitle**: "2025 - 2026 LEGISLATURE" -> "2027 - 2028 LEGISLATURE"; "(107th Wisconsin Legislature)" -> "(108th Wisconsin Legislature, 2027-2028)". The 2025-2026 session's last floor period has passed; the next Legislature convenes in January 2027. The ordinal is inferred from the 2025-2026 session being the 107th (see Not verified).
- **Bill II, title, Section 2, and table**: new subsection "49.45 (30m)" -> "49.45 (30p)". Subsection (30m) is occupied ("Certain services for developmentally disabled"); (30j), (30r), and (30x) also exist, and a direct lookup of (30p) returned no such subsection. Source: https://docs.legis.wisconsin.gov/statutes/statutes/49/iv/45/30m
- **Context (local mandate bullet), memo, fiscal analysis part II, strategy**: "Wis. Stat. § 13.099" as a local-mandate / local impact statement law prepared by the Legislative Fiscal Bureau -> "Wis. Stat. § 13.093 (2)" (fiscal estimates, generally prepared by the administering agency). § 13.099 is "Review of bills affecting housing". Also removed the garbled phrase "physical and fiscal impact note". Sources: https://docs.legis.wisconsin.gov/statutes/statutes/13/i/099 , https://docs.legis.wisconsin.gov/statutes/statutes/13/i/093
- **Strategy section**: "Senate Committee on Economic Development and Technical Colleges" -> "Senate Committee on Licensing, Regulatory Reform, State and Federal Affairs"; no committee with the former name exists in the 2025 Senate. A note was added that committee names are those of the 2025-2026 session. Source: https://docs.legis.wisconsin.gov/2025/committees/senate
- **Section-by-section table, Bill I § 2**: "identical accreditation standards" -> "substantially equivalent licensing standards", to match the bill text.
- **Executive order**: signing date blanked; lead-in reworded ("could issue ... between floor periods").
- **Tone (context, memo, table, strategy)**: removed "minimal legislative friction", "engineered to clear both ... without procedural delays or contested floor debate", "avoiding local government opposition", "aligns with the Wisconsin Medical Society", "Precludes bureaucratic delays", "Bipartisan Consensus Proposal co-sponsored by legislative leadership", and the request for "Consent Calendars ... without recorded division or contested debate"; restored nested bullets in the strategy section.

## Open issues (suggested pull requests)

### 1. New section 227.113 collides with an existing section, and s. 227.116 already governs permit time periods

- **Severity:** blocking
- **Where:** Bill I, Section 1 (s. 227.113); table row "Bill I: § 1"
- **Problem:** Section 227.113 already exists ("Incorporation of local, comprehensive planning goals") (https://docs.legis.wisconsin.gov/statutes/statutes/227/ii/113). More importantly, s. 227.116 ("Rules to include time period") already requires every rule that makes a business obtain a permit to state the number of business days within which the agency will decide, requires a report to the Department of Safety and Professional Services for each missed deadline, and provides in sub. (6) that a missed deadline does not relieve anyone of the need to obtain the permit or limit the agency's authority to grant or deny it (https://docs.legis.wisconsin.gov/statutes/statutes/227/ii/116). The draft's deemed-approval rule directly contradicts s. 227.116 (6) without amending it. The number was not changed in this pass because the correct fix is a redraft, not a renumbering. The bill also says "60 business days" while the memo, table, and executive order say "60-day".
- **Suggested PR:** Redraft Section 1 as amendments to s. 227.116: add a default 60-day period and a conditional-approval consequence, amend sub. (6) accordingly, and carry over the exclusions. Update the title ("To amend 227.116 ..."), memo, table, and context to acknowledge the existing statute.

### 2. Bill II exempts clinics from requirements that do not apply to them, and purports to waive federal laboratory certification

- **Severity:** substantive
- **Where:** Bill II, Section 1 (s. 50.365); context bullet on health facility regulation; memo pillar 2; executive order para. 3
- **Problem:** Wisconsin has no certificate of need program for hospitals or clinics (the draft itself says so), and subchapter II of chapter 50 regulates hospitals: s. 50.35 is the hospital certificate of approval (https://docs.legis.wisconsin.gov/statutes/statutes/50/ii/36). A federally qualified health center, rural health clinic, local health department, or tribal clinic using a screening device is not thereby a hospital or an ambulatory surgery center, so there is no state facility-licensing barrier for the section to remove. The reference to "clinical laboratory certification under ch. 252" could not be matched to a current provision (chapter 252 is the communicable disease chapter), and laboratory certification under the federal Clinical Laboratory Improvement Amendments cannot be waived by state statute. The context section's statement that chapter 150 involves "health planning approvals" relevant to clinics was not confirmed; chapter 150 is understood to be limited to long-term care resource allocation.
- **Suggested PR:** Either drop Section 1 and keep only the Medical Assistance provision, or restate Section 1 as a one-sentence clarification that use of such equipment does not make a clinic a "hospital" under s. 50.33; delete the chapter 252 and laboratory-certification language; rewrite the context bullet and memo to say plainly that Wisconsin has no CON or licensure barrier for this equipment.

### 3. Existing reciprocity provisions are not acknowledged

- **Severity:** substantive
- **Where:** Bill I, Section 2 (s. 440.095); memo pillar 1
- **Problem:** Chapter 440 already contains s. 440.09 (reciprocal credentials, with expedited issuance, for service members, former service members, and spouses) and s. 440.094 (out-of-state health care providers may begin practising under a temporary credential while the permanent application is pending) (https://docs.legis.wisconsin.gov/statutes/statutes/440/i/09). The new section's "Notwithstanding any other provision of law" clause would override both and the profession-specific reciprocity provisions in chs. 441 to 480, and its "substantially equivalent" test is narrower than s. 440.09. Many skilled trades (electricians, plumbers) are credentialed under ch. 101 or ch. 145, not chs. 440 to 480, so "trade" workers may not be covered as the memo implies.
- **Suggested PR:** Redraft s. 440.095 to apply "except as provided in ss. 440.09 and 440.094", remove the blanket "Notwithstanding" clause, state which credential chapters are covered, and mention the existing provisions in the context section.

### 4. Surplus property: proceeds and recipients

- **Severity:** minor
- **Where:** Bill III, Section 1 (s. 16.725); context bullet on surplus compute
- **Problem:** Section 16.72 (4) (b) directs the Department of Administration to adopt rules for declaring property surplus and transferring it to other agencies or selling it, with net proceeds going to the budget stabilization fund (https://docs.legis.wisconsin.gov/statutes/statutes/16/iv/72). The section names no priority recipients. The draft cites s. 16.72 generally and does not address the proceeds rule; diverting saleable equipment at zero cost reduces deposits to the budget stabilization fund, which is a fiscal effect the fiscal analysis does not mention. Tribal colleges are not state or local public bodies, so the legal basis for free transfers to them should be stated.
- **Suggested PR:** Cite s. 16.72 (4) (b) specifically, add a "notwithstanding s. 16.72 (4) (b)" clause as to proceeds, and note the budget stabilization fund effect in the fiscal analysis.

### 5. Facility retrofit exemption is unbounded

- **Severity:** minor
- **Where:** Bill III, Section 2 (s. 16.9735)
- **Problem:** The exemption from "supplementary state administrative and environmental reviews" names no review and could be read to reach Department of Safety and Professional Services plan review under ch. 101, which Bill I expressly preserves.
- **Suggested PR:** Name the reviews intended (for example the Wisconsin Environmental Policy Act, s. 1.11) and add a saving clause for ch. 101, or delete the section.

### 6. Fiscal analysis is attributed to the wrong office

- **Severity:** minor
- **Where:** Fiscal Analysis header ("LEGISLATIVE FISCAL BUREAU (LFB)")
- **Problem:** Under s. 13.093 (2), fiscal estimates are prepared by the agency that administers the affected appropriation or program, not by the Legislative Fiscal Bureau (https://docs.legis.wisconsin.gov/statutes/statutes/13/i/093).
- **Suggested PR:** Retitle the block as a contributor-prepared draft in fiscal-estimate format without an office letterhead, or name the administering agencies.

## Verified

- Enacting clause "The people of the state of Wisconsin, represented in senate and assembly, do enact as follows:" and "AN ACT to create ...; relating to:" title form - consistent with Wisconsin drafting practice; not separately fetched.
- s. 227.116 exists and governs permit time periods - confirmed. Source: https://docs.legis.wisconsin.gov/statutes/statutes/227/ii/116
- ss. 440.09 and 440.094 exist; no s. 440.095 appears between s. 440.094 and s. 440.11 - confirmed. Source: https://docs.legis.wisconsin.gov/statutes/statutes/440/i/09
- s. 50.35 is the hospital "Application and approval" section; no s. 50.365 appears between s. 50.36 and s. 50.37 - confirmed. Source: https://docs.legis.wisconsin.gov/statutes/statutes/50/ii/36
- s. 16.72 (4) (b) covers surplus property; no s. 16.725 appears between s. 16.72 and s. 16.73 - confirmed. Source: https://docs.legis.wisconsin.gov/statutes/statutes/16/iv/72
- ss. 16.971 to 16.973 are the Department of Administration information technology sections - confirmed. Source: https://docs.legis.wisconsin.gov/statutes/statutes/16/vii/973
- Senate Committee on Health exists (2025) - confirmed. Source: https://docs.legis.wisconsin.gov/2025/committees/senate

## Not verified

- Whether s. 16.9735 is unused - the page fetched did not show sections after s. 16.973.
- Wis. Const. art. VIII, §§ 5 and 7, and art. V, § 4 - believed correctly cited; text not opened. The context section's description of § 7 ("strictly curtails public debt issuance without designated revenue backing") is loose and should be checked.
- "Wis. Stat. Title XII" for the Department of Agriculture, Trade and Consumer Protection - current statutes are cited by chapter (chs. 91 to 100 are understood to be the agriculture chapters); not confirmed.
- Chapters 281, 283, 285, 293, 295, 101, 448, and 38 as described - not individually opened.
- Chapter 150 and "clinical laboratory certification under ch. 252" - see open issue 2.
- Assembly committee names (Regulatory Licensing Reform; Health, Aging and Long-Term Care) - the Assembly committee page could not be retrieved (rate-limited).
- "107th"/"108th" Legislature ordinals.
- "16 regional colleges" in the Wisconsin Technical College System; current names of the two tribal colleges.
- Governor's office address in the memo.
