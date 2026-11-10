# Puerto Rico: validation notes

Checked: 2026-11-10 · File: [legislation/puerto-rico.md](../legislation/puerto-rico.md)

## Corrections applied

- **Bill headers**: "ESTADO LIBRE ASOCIADO DE PUERTO RICO ... 2da. Sesión Ordinaria ... INFORME / PRESENTADO POR" -> "GOBIERNO DE PUERTO RICO ... 5ta. Sesión Ordinaria ... Presentado por / Referido a la Comisión de". Current bills of the 20th Legislative Assembly use the "Gobierno de Puerto Rico" heading; a bill filed June 29, 2026 is in the 3rd Ordinary Session, so the session that opens in January 2027 is the 5th. Source: https://senado.pr.gov/document_vault/medidas_legislativas/ps1354-26.pdf
- **Short titles and effective dates**: "de 2026" -> "de 2027"; "1 de julio de 2026" (already past) -> "1 de julio de 2027".
- **Bill I, title, Art. 2 and table**: new "Sección 3.20" of Ley 38-2017 (and a stray reference to amending Sección 3.19) -> new "Sección 5.5". Section 3.20 already exists ("Payment of Interest", 3 L.P.R.A. § 9660), and Chapter III runs to Section 3.22. Chapter V ("Procedure for Issuing Licenses, Franchises, Permits ...") is the chapter on point and ends at Section 5.4. Source: https://bvirtualogp.pr.gov/ogp/Bvirtual/leyesreferencia/PDF/2-ingles/38-2017.pdf
- **Context, pillar 2, Bill II title, Art. 2, Art. 3 cross-reference, table**: "Sección 4 ... (24 L.P.R.A. § 334d)" of Ley 2-1975 -> "Artículo 4 ... (24 L.P.R.A. § 334c)". The act is divided into Artículos; Artículo 4 (exemptions) is § 334c and Artículo 5 is § 334d. The invented heading "Exclusiones y Exenciones" was removed and the act's name corrected to "Ley de Certificados de Necesidad y Conveniencia". Source: https://bvirtualogp.pr.gov/ogp/Bvirtual/leyesreferencia/PDF/Salud/2-1975.pdf
- **Bill II, Art. 2 definition**: "sensores ópticos de bioimpedancia, analizadores de imagen celular por conjugación de fase" -> "sensores de bioimpedancia, analizadores ópticos de imagen", matching the definition used in the other jurisdictions' drafts (leftover "phase-conjugate" wording).
- **Bill III title, short title, Art. 2; draft order title**: "Redistribución Soberana" -> "Redistribución" (buzzword); "VELOCIDAD ADMINISTRATIVA" -> "EFICIENCIA ADMINISTRATIVA".
- **Context bullet 1, memo, strategy**: the claim that the package would "secure immediate Section 204(a) certification" and the instruction to seek FOMB "concurrence within 15 days to allow immediate signing" were replaced with the actual sequence: submission to the Board within seven business days after enactment, with an estimate and certification by the appropriate government entity (48 U.S.C. § 2144(a)).
- **Fiscal analysis**: "JOINT CERTIFICATION ..." and "CONCLUSION: Certified fully consistent" -> draft estimate and draft conclusion; nothing in the block now claims to be a certification.
- **Context bullet 3**: Act 416-2004 described as "coastal zone protections" -> "environmental review" (it is the Environmental Public Policy Act).
- **Context bullet 4 and fiscal analysis part II**: the assertion that Act 107-2020 prohibits unfunded mandates on municipalities was reworded; no such rule was confirmed.
- **Draft order**: heading "ESTADO LIBRE ASOCIADO" -> "GOBIERNO DE PUERTO RICO"; "OE-2026-XX" and "3 de noviembre de 2026" -> 2027 with blank date; `[NAME]` added to the Secretary of State line.
- **Throughout**: removed "engineered to clear ... without procedural delay", "100% voluntary ... completely precluding opposition", "Preempts infrastructure litigation", "aligns with the Colegio de Médicos Cirujanos"; fixed headings and numbering; removed stray private-use Unicode characters.

## Open issues (suggested pull requests)

### 1. Puerto Rico already has a universal licence recognition law

- **Severity:** substantive
- **Where:** Bill I, Artículo 3; context bullet 5; pillar 1; table row 2
- **Problem:** Ley 102-2025, the "Ley de Reconocimiento Universal de Licencias Ocupacionales y Licencias Profesionales en Puerto Rico", was signed in August 2025. It lets holders of valid licences from other U.S. jurisdictions practise in Puerto Rico, contains a supremacy clause over other licensing legislation, and is being implemented by Department of Health regulation; amendments were announced and it remains contested (the Colegio de Médicos Cirujanos opposed it, and realtors asked the FOMB in May 2026 to exclude their licences). Bill I, Artículo 3 duplicates it and does not mention it. Artículo 3 is also unfileable as drafted: it adds "un nuevo Artículo" to unnamed "leyes orgánicas de las Juntas Examinadoras" with no act or article number. Sources: https://www.metro.pr/noticias/2025/08/03/gobernadora-convierte-en-ley-licencia-universal/ and https://www.dlapiper.com/insights/publications/2025/09/puerto-rico-law-to-streamline-licenses
- **Suggested PR:** Delete Artículo 3, or recast it as a targeted amendment to Ley 102-2025 (for example adding a 30-day processing deadline if the act lacks one). Rewrite the context paragraph and stakeholder notes to reflect the existing law and the opposition to it.

### 2. Bill II's CNC exemption does not fit the act and is probably unnecessary

- **Severity:** blocking
- **Where:** Bill II, Artículo 2
- **Problem:** Artículo 4 of Ley 2-1975 (§ 334c) is unlettered text directing the Secretary to exempt certain inpatient facilities under federal criteria; there are no incisos (a)-(e) for a new "(f)" to follow. Under Artículo 2 the equipment trigger is acquisition of "equipo médico altamente especializado" valued at \$1,000,000 or more, so low-cost point-of-care screening devices in an existing licensed facility do not appear to require a CNC at all. Source: https://bvirtualogp.pr.gov/ogp/Bvirtual/leyesreferencia/PDF/Salud/2-1975.pdf (consolidated text revised November 2020; later amendments not checked)
- **Suggested PR:** Check the current text and Reglamento 9084. If an exemption is still wanted, add it as a new paragraph of Artículo 2 (the list of covered transactions) or as a new Artículo 4A, and state in the context section that the existing \$1,000,000 threshold already excludes most such equipment.

### 3. The permit shot-clock overlaps LPAU Section 5.1 and the Permit Process Reform Act

- **Severity:** substantive
- **Where:** Bill I, Artículo 2 (new Sección 5.5)
- **Problem:** Section 5.1 of Ley 38-2017 already requires agencies to set processing times by regulation and suggests 30 days. Construction and use permits are governed by the separate permit reform statute (Ley 161-2009) administered by OGPe, which has its own deadlines; the draft does not say whether the new section displaces them. Source: https://bvirtualogp.pr.gov/ogp/Bvirtual/leyesreferencia/PDF/2-ingles/38-2017.pdf
- **Suggested PR:** Draft the deemed-approval rule as an amendment to Section 5.1 and add an express statement of how it relates to Ley 161-2009.

### 4. Bills lack an Exposición de Motivos and identifiable amendment targets

- **Severity:** blocking
- **Where:** All three bills; Bill II, Artículo 3; Bill III, Artículos 2 and 3
- **Problem:** Bills in the Legislative Assembly open with an "Exposición de Motivos" before the decree clause (see the cited 2026 bill); none of the drafts has one. Several amendments add "un nuevo Artículo" with a blank number to Ley 72-1993, Ley 73-2019 and Ley 75-2019, and Bill III's title says it amends those acts without naming articles. The "Certificación PROMESA" article in each bill directs OGP and AAFAF to certify a particular conclusion, which a statute cannot predetermine. Source: https://senado.pr.gov/document_vault/medidas_legislativas/ps1354-26.pdf
- **Suggested PR:** Add an Exposición de Motivos to each bill, assign article numbers after reading the current text of each act, and rewrite the PROMESA article to require submission of the estimate and certification rather than dictate its result.

### 5. Draft order cannot exempt equipment from the CNC statute

- **Severity:** substantive
- **Where:** Companion executive order, item 3
- **Problem:** An executive order directing "directrices" that a class of equipment is exempt from the CNC cannot change Ley 2-1975; at most it can restate the existing threshold. Item 2 orders ASG to stop disposals without reference to its existing surplus-property rules under Ley 73-2019, which were not reviewed.
- **Suggested PR:** Limit item 3 to publishing guidance on when the existing law does and does not require a CNC; tie item 2 to the specific ASG surplus-property provisions.

## Verified

- 20th Legislative Assembly; bill heading format; "DECRÉTASE POR LA ASAMBLEA LEGISLATIVA DE PUERTO RICO:" - confirmed. Source: https://senado.pr.gov/document_vault/medidas_legislativas/ps1354-26.pdf
- Ley 38-2017, "Ley de Procedimiento Administrativo Uniforme del Gobierno de Puerto Rico", codified from 3 L.P.R.A. § 9601 region (Section 3.1 is § 9641; Section 5.1 is § 9681) - confirmed. Source: https://bvirtualogp.pr.gov/ogp/Bvirtual/leyesreferencia/PDF/2-ingles/38-2017.pdf
- Ley Núm. 2 de 7 de noviembre de 1975, 24 L.P.R.A. § 334 et seq., administered by the Secretary of Health - confirmed. Source: https://bvirtualogp.pr.gov/ogp/Bvirtual/leyesreferencia/PDF/Salud/2-1975.pdf

## Not verified

- 48 U.S.C. § 2144 text (the seven-business-day rule is stated from general knowledge of PROMESA § 204(a)) and P.R. Const. art. VI, § 7 and art. IV, § 4 - not opened.
- Act and L.P.R.A. citations for Ley 101-1965 (24 L.P.R.A. § 331), Ley 72-1993, Ley 23-1972 (3 L.P.R.A. § 151), Ley 416-2004 (12 L.P.R.A. § 8001), Ley 57-2014, Ley 17-2019, Ley 20-2017 (25 L.P.R.A. § 3501), Ley 107-2020 (21 L.P.R.A. § 7001), Ley 139-2008 (20 L.P.R.A. § 131), Ley 73-2019 (3 L.P.R.A. § 9831), Ley 75-2019 (3 L.P.R.A. § 9901) - not opened. The official short title of Ley 75-2019 uses "Puerto Rico Innovation and Technology Service"; the Spanish name in the draft was not checked.
- The exact number and current text of the universal licence recognition law (most sources say Ley 102-2025; one opinion column says 105-2025) and whether amendments have passed.
- Whether Ley 2-1975 has been amended since the November 2020 consolidation.
- Current committee names in each chamber (only the Senate's Comisión de Gobierno was seen on a 2026 bill).
- "11 campuses" of the University of Puerto Rico, the Spanish name of the primary care association, and the existence of the listed trade associations - not checked.
- The Spanish drafting was not reviewed by a native legal drafter.
