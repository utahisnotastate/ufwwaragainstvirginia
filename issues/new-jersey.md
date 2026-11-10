# New Jersey: validation notes

Checked: 2026-11-10 · File: [legislation/new-jersey.md](../legislation/new-jersey.md)

## Corrections applied

- **Context, memo (Pillar 3), Bill III Sec. 1**: New Jersey Office of Information Technology cited to "N.J.S.A. 52:17C-1 et seq." -> "52:18A-224 et seq." (bill: "P.L.2007, c.56 (C.52:18A-224 et al.)"). 52:17C-1 is the definitions section of the 9-1-1 emergency telephone law; the Office of Information Technology Reorganization Act is C.52:18A-224 through 52:18A-234. Sources: https://law.justia.com/codes/new-jersey/title-52/section-52-18a-224/ ; https://law.justia.com/codes/new-jersey/title-52/section-52-17c-1/
- **Bill I Sec. 1 c.(1)**: "Freshwater Wetlands Protection Act," P.L.1987, c.156 cited as "C.58:10A-1 et seq." (which is the Water Pollution Control Act) -> "C.13:9B-1 et seq." Source: https://law.justia.com/codes/new-jersey/title-13/section-13-9b-1/
- **Context, memo (Pillar 2)**: safe harbor said to be "under N.J.S.A. 26:2H-7.2" -> "by amending N.J.S.A. 26:2H-7", matching the bill. 26:2H-7.2 is an existing exemption for small nursing-home bed increases. Source: https://law.justia.com/codes/new-jersey/title-26/section-26-2h-7-2/
- **Table, N.J.S.A. Target column**: "52:14B-4.10 (new)", "45:1-15.6 (new)", "30:4D-7v (new)", "52:27B-67.1 (new)", "52:17C-20.1 (new)" -> "New section supplementing Title __ (C. number assigned on compilation)". The first four numbers are all occupied by existing sections (rule-change procedure; licence charge prohibition; a Medicaid fee provision; distribution of surplus computer equipment) and the fifth is in the 9-1-1 law. New Jersey supplementary sections receive their compiled number after enactment. Sources: https://law.justia.com/codes/new-jersey/title-52/section-52-14b-4-10/ ; https://law.justia.com/codes/new-jersey/title-45/section-45-1-15-6/ ; https://law.justia.com/codes/new-jersey/title-30/section-30-4d-7v/ ; https://law.justia.com/codes/new-jersey/title-52/section-52-27b-67-1/
- **Bill III Sec. 1 b.(3)**: "R.S.52:27B-67" -> "section 15 of article 6 of P.L.1944, c.112 (C.52:27B-67)" (the section is a compiled 1944 law, not part of the Revised Statutes). Source: https://law.justia.com/codes/new-jersey/title-52/section-52-27b-67/
- **Executive order, fourth recital; context bullet 3**: now cite N.J.S.A. 52:27B-67 and 52:27B-67.1 for what they provide, instead of saying educational transfers are "authorized and encouraged under R.S.52:27B-67 and the Uniform Shared Services and Consolidation Act". Source: https://law.justia.com/codes/new-jersey/title-52/section-52-27b-67-1/
- **Bill headers**: "222ND LEGISLATURE / REGULAR SESSION, 2026" -> "222nd LEGISLATURE / INTRODUCED __________, 2027" (the 222nd Legislature sits for 2026-2027; New Jersey bills carry an introduction date rather than a "regular session" line).
- **Bills I and II, Sec. 3**: "take effect on July 1, 2026" (past) -> "July 1, 2027".
- **Executive order**: "NO. 2026-XX" -> "NO. ___" (New Jersey orders are numbered consecutively within an administration); signing date of 4 November 2026 -> blank 2027 date; `[NAME]` placeholder added to the attestation block.
- **Bill I Sec. 1**: missing subsection label; "As used in this section: 'Administrative permit' means" -> "a. As used in this section, 'administrative permit' means" so that subsections b. and c. follow.
- **Bill III Sec. 1 a.**: "New Jersey Sovereign Technical Education and Municipal Hardware Redistribution Program" -> "New Jersey Technical Education and Municipal Hardware Redistribution Program" (matches title and summary).
- **Context bullet 6 heading**: dropped the abbreviation "(DCA)" for the Division of Consumer Affairs, which collided with "DCA" for the Department of Community Affairs used elsewhere in the file.
- **Memo addressees and salutation paragraph**: "Executive Chamber" (a New York term) -> "Office of the Governor" / "Governor's Office"; "your administration's core governing priorities" made neutral.
- **Headings**: "bill II", "bill III", "section IV:" (with stray private-use characters) and unnumbered Fiscal / Executive Order / Strategy headings normalised to "### Bill II", "### Bill III", "## 4." to "## 7."; blank first lines inside code blocks removed.
- **Context, memo, table, fiscal note, strategy**: "Inviolability", "completely precluding adverse rulings", "securing immediate support", "engineered to clear both [houses] without procedural friction or fiscal controversy", "complies strictly/fully", "Preempts regulatory litigation", "fully immune from invalidation", "establishing complete constitutional compliance", "Secure early endorsements", "Mobilize" toned down; table no longer says the bill "aligns with" the Medical Society of New Jersey and the New Jersey Hospital Association; "identical accreditation standards" -> "substantially equivalent credentialing standards". Floor strategy no longer refers to "Administration Priority Measure" or "Consent Lists"; strategy bullets re-nested.

## Open issues (suggested pull requests)

### 1. Bill II, Sec. 1 does not reproduce N.J.S.A. 26:2H-7 and the exemption belongs elsewhere

- **Severity:** blocking
- **Where:** Bill II, Sec. 1; Bill II Sec. 2 cross-reference to "subsection b. of section 7"
- **Problem:** A New Jersey amendatory section must set out the full current text of the section with deletions bracketed and additions underlined. The draft paraphrases the first sentence, uses ellipses, and adds an unlettered "(New subsection)"; section 7 already has subsections a. through e., so the later reference to "subsection b." points at existing text about health planning regulations. The Legislature's own practice is to place exemptions in section 19 of P.L.1992, c.160 (C.26:2H-7a), which 26:2H-7 expressly cross-references. Sources: https://law.justia.com/codes/new-jersey/title-26/section-26-2h-7/ ; https://law.justia.com/codes/new-jersey/title-26/section-26-2h-7a/
- **Suggested PR:** Redraft Sec. 1 as an amendment to C.26:2H-7a adding the equipment category to the exemption list (with full current text), or as a free-standing "(New section)", and fix the Sec. 2 cross-reference accordingly. Add the required sponsor's STATEMENT at the end of each bill.

### 2. Certificate of need does not appear to reach this equipment under current law

- **Severity:** substantive
- **Where:** Bill II, Sec. 1; context bullet 4; memo Pillar 2; executive order item 3
- **Problem:** Under 26:2H-7, CN applies to listed services, services subject to a health planning regulation, and "major moveable equipment whose total cost is over \$2 million". C.26:2H-7a already exempts, among others, community-based primary care centers, ambulatory care facilities, replacement of major moveable equipment, and "new technology" under C.26:2H-7d. A point-of-care screening device in an FQHC or ambulatory care facility is therefore very unlikely to need a CN today, so the bill's main premise is doubtful; the provisions with real effect would be the facility-licensure and clinical-laboratory-licensure clauses, which the title and memo barely mention. Sources: same as issue 1.
- **Suggested PR:** Recast Bill II as (a) a clarification, and (b) if intended, an express amendment to the New Jersey Clinical Laboratory Improvement Act (C.45:9-42.26 et seq.) for waived/point-of-care screening, and rewrite the context, memo, and executive order to match. Remove "a clinic operated by a recognized Indian tribe within the State" unless a concrete application is identified.

### 3. Out-of-state licence recognition already exists at N.J.S.A. 45:1-7.5

- **Severity:** substantive
- **Where:** Bill I, Sec. 2; context bullet 6; memo Pillar 1
- **Problem:** Section 3 of P.L.2013, c.182 (C.45:1-7.5), as amended by P.L.2018, c.78, already requires a board to issue a licence to a holder of a corresponding licence in good standing from another state with substantially equivalent requirements who has practised within the past five years, with a criminal history check where applicable and detailed definitions of "good standing". The draft adds a parallel "(New section)" with different conditions "notwithstanding any provision of law", which would leave two inconsistent reciprocity rules. Source: https://law.justia.com/codes/new-jersey/title-45/section-45-1-7-5/
- **Suggested PR:** Replace Sec. 2 with an amendment to C.45:1-7.5 adding the 30-day decision deadline, and correct the memo and context to say reciprocity exists and the deadline is the new element.

### 4. Surplus computer distribution already exists at N.J.S.A. 52:27B-67.1 and 52:27B-67.2

- **Severity:** substantive
- **Where:** Bill III, Sec. 1; executive order item 2; context bullets 3 and 7
- **Problem:** C.52:27B-67.1 already lets the Director of the Division of Purchase and Property distribute surplus State computers, computer equipment, and portable communication devices to local units, boards of education, nonpublic schools, and nonprofit charitable corporations after other State entities have had the chance to claim them, with a designated secure storage facility and a certification that data storage devices have been removed under C.52:27B-67.2 (P.L.2011, c.225). Bill III creates a second program with a different priority order (county colleges first), a different data rule (NIST 800-88 sanitisation rather than removal of storage devices), and no reference to the existing sections. Existing law also includes nonpublic schools and nonprofits, which the draft's Donation Clause discussion treats as impermissible. Source: https://law.justia.com/codes/new-jersey/title-52/section-52-27b-67-1/
- **Suggested PR:** Redraft Bill III as amendments to C.52:27B-67.1 and 67.2 (add county colleges, county vocational schools and public universities to the eligible recipients and set the priority order; reconcile the data-sanitisation rule), and revise the Donation Clause paragraph and fiscal note part III.

### 5. Existing permit-timing law and scope of the deemed-approval section

- **Severity:** substantive
- **Where:** Bill I, Sec. 1; memo Pillar 1
- **Problem:** New Jersey already has a deemed-approval statute for Department of Environmental Protection construction permits, P.L.1975, c.232 (C.13:1D-29 et seq.), under which an application not acted on within the statutory period is deemed approved (C.13:1D-32). The draft exempts all DEP permits from its own shot clock without mentioning that law, and the memo presents deemed approval as new to New Jersey. The Air Pollution Control Act is also listed as an example of a "Title 13 or Title 58" statute although it is compiled in Title 26 (C.26:2C-1 et seq.). Source: https://law.justia.com/codes/new-jersey/title-13/section-13-1d-32/
- **Suggested PR:** Add a sentence to the context and memo acknowledging C.13:1D-29 et seq.; add "nothing in this section shall affect P.L.1975, c.232" to subsection c.; reword c.(1) to "pursuant to Title 13 or Title 58 of the Revised Statutes or the Air Pollution Control Act (1954)".

### 6. Bill III, Sec. 2 and committee routing

- **Severity:** minor
- **Where:** Bill III, Sec. 2; strategy
- **Problem:** The retrofit exemption from "environmental permitting reviews under Title 13 and Title 58" sits oddly with Bill I's insistence that DEP authority is untouched, and it is unclear which review an indoor installation triggers. Professional-licensing bills are usually referred to the Senate Commerce Committee and the Assembly Regulated Professions Committee rather than the State Government committees.
- **Suggested PR:** Delete Sec. 2 or name the specific review; split Bill I or adjust the routing notes.

## Verified

- N.J.S.A. 26:2H-7 (certificate of need requirement; section 7 of P.L.1971, c.136) and 26:2H-7a (exemptions) - confirmed. Sources: https://law.justia.com/codes/new-jersey/title-26/section-26-2h-7/ ; https://law.justia.com/codes/new-jersey/title-26/section-26-2h-7a/
- N.J.S.A. 52:27B-67 (transfer and disposal of surplus State personal property by the director; L.1944, c.112, art. 6, s.15) - confirmed. Source: https://law.justia.com/codes/new-jersey/title-52/section-52-27b-67/
- N.J.S.A. 52:13H-1 (State-imposed mandates; Council on Local Mandates act) and 52:11-54 (Legislative Services Law short title) - sections exist with those subjects. Sources: https://law.justia.com/codes/new-jersey/title-52/section-52-13h-1/ ; https://law.justia.com/codes/new-jersey/title-52/section-52-11-54/
- N.J.S.A. 45:9-42.26 (short title of the New Jersey Clinical Laboratory Improvement Act) - confirmed. Source: https://law.justia.com/codes/new-jersey/title-45/section-45-9-42-26/
- Enacting clause "BE IT ENACTED by the Senate and General Assembly of the State of New Jersey:" and "(New section)" convention - consistent with New Jersey bill form.

## Not verified

- N.J. Const. art. VIII, § 2, paras. 2, 3 and 5; art. VIII, § 3, paras. 2 and 3; art. V, § 1, para. 11 - constitutional text not retrieved in this pass; descriptions match general knowledge.
- 222nd Legislature = 2026-2027 - inferred from the two-year numbering (the 221st sat 2024-2025); not checked on njleg.gov.
- P.L. citations for the Air Pollution Control Act (1954), Water Pollution Control Act, CAFRA, Pinelands Protection Act, Highlands Act, State Uniform Construction Code Act, Uniform Fire Safety Act, and Administrative Procedure Act as given in Bill I - believed correct, not individually opened.
- N.J.S.A. 30:4D-1 et seq. / DMAHS / NJ FamilyCare; 18A:64A-1 et seq. and the count of 18 county colleges; 40A:11-1 and 40A:65-1; the list of public research universities; State Health Planning Board's current role.
- Standing committee names for the 2026-2027 session and association names (NJBIA, Chamber of Commerce Southern New Jersey, MSNJ, NJHA, NJSLOM, NJAC, NJCCC).
- Whether any 2025-2026 enactment created a general permit-deadline rule for State agencies beyond C.13:1D-29 et seq.
