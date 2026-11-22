# New Jersey: UHI Foundations Package

> **Status: unofficial public draft.** This is model legislation and supporting analysis prepared by open-source contributors. It has **not** been reviewed, endorsed, issued, or certified by any official, agency, or legislative office named below, and it is not legal advice. Statutory citations, fiscal claims, and procedural details must be independently verified before filing. Known problems are tracked in [ISSUES.md](../ISSUES.md); corrections are welcome via pull request (see [CONTRIBUTING.md](../CONTRIBUTING.md)).
>
> **Legacy package.** This three-bill draft is from the project's first release and is no longer its plan. The current plan, a state dividend fund starting in Virginia, is in [ROADMAP.md](../ROADMAP.md).

## 1. Legal and Institutional Context

To establish the groundwork for Universal High Income (UHI), public computational infrastructure, and administrative acceleration across the State of New Jersey in a form intended to be fiscally neutral, constitutionally sound, and capable of bipartisan passage through the New Jersey Senate and General Assembly, the statutory mechanisms are calibrated to the **New Jersey Statutes Annotated (N.J.S.A.)**, the **Constitution of the State of New Jersey of 1947**, and the institutional structure of Trenton:

- **Constitutional Balanced Budget & Debt Limitation (N.J. Const. art. VIII, § 2, paras. 2 & 3):** Under Article VIII, Section 2, Paragraph 2 of the New Jersey Constitution, no state budget or appropriation act may exceed estimated state revenues, and Paragraph 3 strictly prohibits the Legislature from creating state general obligation debt or long-term liabilities exceeding one percent (1%) of total annual general appropriations without direct voter approval at a general election. Any measure creating recurring General Fund costs will draw a fiscal estimate from the **Office of Legislative Services (OLS)** and the **Legislative Budget and Finance Officer (LBFO)** pursuant to **N.J.S.A. 52:11-54 et seq.** This legislative suite is designed to have a **\$0.00 net State General Fund appropriation impact**, imposes zero new taxes, levies no statutory fee expansions, and requires zero state bonding or borrowing under Title 52.
- **State Mandate, State Pay Constitutional Doctrine (N.J. Const. art. VIII, § 2, para. 5 & N.J.S.A. 52:13H-1 et seq.):** Under the 1995 "State Mandate, State Pay" constitutional amendment and the **Council on Local Mandates (N.J.S.A. 52:13H-1 et seq.**), any state law or rule that imposes an unfunded mandate on county boards of county commissioners, municipal governing bodies, or local boards of education is unconstitutional and unenforceable. This package is structured as a **voluntary, opt-in mechanism** delivering zero-cost surplus computing equipment and regulatory exemptions, which is intended to avoid any unfunded-mandate question before the Council on Local Mandates and to address the likely concerns of the New Jersey State League of Municipalities (NJSLOM) and the New Jersey Association of Counties (NJAC).
- **Donation Clause Compliance via Intergovernmental Public Property Transfer (N.J. Const. art. VIII, § 3, paras. 2 & 3):** Article VIII, Section 3, Paragraphs 2 and 3 of the New Jersey Constitution prohibit the state, counties, and municipalities from giving any money or property, or loaning their money or credit, to or in aid of any individual, private association, or corporation. Intergovernmental transfers between public entities are explicitly authorized under the **Local Public Contracts Law (N.J.S.A. 40A:11-1 et seq.**), the **Uniform Shared Services and Consolidation Act (N.J.S.A. 40A:65-1 et seq.**), and state surplus disposal rules under **N.J.S.A. 52:27B-67** and **52:27B-67.1** (distribution of surplus computer equipment). This statutory suite transfers decommissioned public computing hardware strictly to county colleges, public research universities, county vocational-technical schools, and local public school districts at zero asset-transfer cost, which is intended to satisfy the constitutional limits under the Donation Clauses.
- **Navigating the NJDOH Certificate of Need (CN) Structure & Safe Harbors (N.J.S.A. 26:2H-1 et seq. & N.J.S.A. 30:4D-1 et seq.):** New Jersey enforces healthcare facility construction, bed expansions, and specialized clinical offerings through the **Department of Health (NJDOH)** and the **State Health Planning Board** under the **Health Care Facilities Planning Act (N.J.S.A. 26:2H-1 et seq.**), while the **Department of Human Services, Division of Medical Assistance and Health Services (DMAHS)** administers **NJ FamilyCare (Medicaid)** under **N.J.S.A. 30:4D-1 et seq.** In medically underserved urban cores (Newark, Camden, Paterson, Trenton) and rural agricultural pockets (Cumberland, Salem, Sussex), clinical backlogs inflate emergency room overcrowding and state inpatient expenditures. This package creates an explicit statutory safe harbor by amending **N.J.S.A. 26:2H-7** clarifying that non-invasive, point-of-care cellular, bio-impedance, optical, and metabolic diagnostic screening instrumentation operated in Federally Qualified Health Centers (FQHCs), licensed ambulatory care facilities, and local/county health departments is exempt from Certificate of Need (CN) review and clinical laboratory licensing under the Clinical Laboratory Improvement Act (N.J.S.A. 45:9-42.26 et seq.), directing DMAHS to establish value-based outpatient reimbursement under NJ FamilyCare.
- **Preservation of NJDEP, Pinelands, Highlands, BPU, and Uniform Construction Code Authorities:** New Jersey’s dense urban-industrial corridors, coastal zones, and sensitive preservation basins require rigorous statutory boundaries. The administrative permitting shot-clock strictly isolates and preserves the regulatory authority of the **Department of Environmental Protection (NJDEP)** under **N.J.S.A. Title 13 and Title 58** (including the Air Pollution Control Act, Water Pollution Control Act, Freshwater Wetlands Protection Act, CAFRA, and Waterfront Development Act); the **Pinelands Commission** under the **Pinelands Protection Act (N.J.S.A. 13:18A-1 et seq.**); the **Highlands Water Protection and Planning Council** under the **Highlands Act (N.J.S.A. 13:20-1 et seq.**); the **New Jersey Board of Public Utilities (BPU)** under **N.J.S.A. Title 48**; and commercial building plan examinations and structural life-safety inspections conducted under the **State Uniform Construction Code Act (N.J.S.A. 52:27D-119 et seq.**) and the **Uniform Fire Safety Act (N.J.S.A. 52:27D-192 et seq.**) administered by the **Department of Community Affairs (DCA)**.
- **Division of Consumer Affairs Professional Licensing Reciprocity (N.J.S.A. Title 45):** The **Division of Consumer Affairs** within the **Department of Law and Public Safety** oversees professional examining boards under **N.J.S.A. Title 45**, while the **State Board of Medical Examiners** governs physicians under **N.J.S.A. 45:9-1 et seq.** This package establishes an expedited 30-day credentialing reciprocity pathway for licensed skilled trade, industrial, engineering, technical, and healthcare professionals moving into New Jersey who hold unrestricted licenses in good standing from other states or territories.
- **Surplus Educational Compute & County Colleges / Rutgers / NJOIT Integration:** Decommissioned enterprise server racks, high-density GPU processing arrays, and networking switches managed by the **Department of the Treasury, Division of Purchase and Property (Surplus Property Unit)** under **N.J.S.A. 52:27B-67** and the **New Jersey Office of Information Technology (NJOIT)** under **N.J.S.A. 52:18A-224 et seq.** are redirected directly to **New Jersey County Colleges (18 county colleges under the New Jersey Council of County Colleges, N.J.S.A. 18A:64A-1 et seq.**), public research universities (Rutgers, NJIT, Rowan, Montclair State), county vocational-technical school districts, and high-need Title I public school districts at zero asset-transfer cost prior to commercial liquidation or electronic waste disposal.

## 2. Transmittal Memorandum (Draft)

```text
MEMORANDUM FOR TRANSMISSION

TO:
  • Office of the Governor
  • Chief of Staff, Office of the Governor (State House, 125 W. State St., Trenton, NJ 08625)
  • Chief Counsel to the Governor & Director of Authorities Unit, Office of the Governor
  • State Treasurer, Department of the Treasury
  • Director, Office of Management and Budget (OMB)
  • Legislative Budget and Finance Officer, Office of Legislative Services (OLS)

FROM:
  UHI Open Legislation Project (public contributors)

DATE:
  November 4, 2026

SUBJECT:
  STATUTORY TRANSMITTAL: State of New Jersey Administrative Efficiency, Community Health Diagnostic Freedom,
  and Technical Workforce Compute Modernization Package (zero-fiscal-impact / N.J. Const. Compliant)
```

**Dear Governor and Senior Executive Advisors:**

Enclosed for the review of the Governor's Office and formal introduction in the 222nd New Jersey Legislature (2026-2027) is a budget-neutral, three-pillar statutory and executive package designed to advance three priorities: cutting bureaucratic red tape for New Jersey entrepreneurs, small businesses, and offshore-wind/life-sciences manufacturers, expanding point-of-care preventive health capabilities across underserved urban centers and rural agricultural communities, and equipping New Jersey’s 18 county colleges, public research universities, and vocational-technical schools with enterprise-grade computational infrastructure at zero acquisition cost.

This legislative package is designed to move through both the New Jersey Senate and General Assembly with as little procedural friction as possible. It requires **\$0.00 in new State General Fund appropriations**, is drafted to comply with the balanced budget and debt limits under Article VIII, Section 2 of the New Jersey Constitution, creates no unfunded local mandates under the "State Mandate, State Pay" doctrine, preserves all environmental standards enforced by the NJDEP under CAFRA, the Pinelands Protection Act, and the Highlands Act, and protects the clinical scope-of-practice standards established by the State Board of Medical Examiners under N.J.S.A. Title 45.

### The Three Legislative Pillars

#### 1. The New Jersey Administrative Modernization and Workforce Licensure Reciprocity Act

- **Statutory Targets:** N.J.S.A. Title 52:14B (Administrative Procedure Act) and N.J.S.A. Title 45 (Professions and Occupations).
- **Mechanism:** Enforces a binding 60-day "deemed approved" administrative review standard for commercial, operational, and non-environmental facility permits that face executive branch agency backlogs. Establishes an expedited 30-day credentialing reciprocity standard under the Division of Consumer Affairs for licensed skilled trade, engineering, technical, and healthcare professionals moving into New Jersey who hold unrestricted licenses in good standing from other states or territories.
- **Statutory Safeguards:** Explicitly exempts Department of Environmental Protection (NJDEP) environmental protection permits (Titles 13 and 58), Pinelands Commission approvals (N.J.S.A. 13:18A-1 et seq.), Highlands Water Protection determinations (N.J.S.A. 13:20-1 et seq.), Board of Public Utilities (BPU) orders under Title 48, and Department of Community Affairs Uniform Construction Code and fire safety inspections under Title 52:27D.

#### 2. The Community and Rural Health Preventive Diagnostics and Certificate of Need (CN) Modernization Act

- **Statutory Targets:** N.J.S.A. 26:2H-1 et seq. (Health Care Facilities Planning Act / Certificate of Need) and N.J.S.A. 30:4D-1 et seq. (New Jersey Medical Assistance and Health Services Act / NJ FamilyCare).
- **Mechanism:** Enacts an explicit statutory exemption in N.J.S.A. 26:2H-7 clarifying that non-invasive, point-of-care cellular, optical, and metabolic diagnostic screening instrumentation operated in Federally Qualified Health Centers (FQHCs), licensed ambulatory care facilities, and local/county health departments does not require a Certificate of Need (CN) from the Department of Health or the State Health Planning Board. Directs DMAHS to integrate preventive screenings into existing NJ FamilyCare value-based outpatient reimbursement models to curb long-term state expenditures on end-stage chronic cardiovascular, renal, and diabetic disease while reducing emergency room overcrowding.

#### 3. The New Jersey Technical Education Compute and Hardware Redistribution Act

- **Statutory Targets:** N.J.S.A. 52:27B-67 (State Surplus Personal Property) and N.J.S.A. 52:18A-224 et seq. (New Jersey Office of Information Technology - NJOIT).
- **Mechanism:** Mandates that the Department of the Treasury Division of Purchase and Property and NJOIT sanitize and divert decommissioned, functional state enterprise-class server racks, GPU processing arrays, and high-throughput networking switches to New Jersey county colleges, state research universities (Rutgers, NJIT, Rowan), county vocational-technical schools, and high-need public school districts at zero asset-transfer cost prior to commercial auction or electronic scrap disposal.

The complete statutory bills, section-by-section legal memoranda, draft OLS/LBFO-format fiscal impact statements, and companion Executive Order follow below.

## 3. Draft Bills (New Jersey Statutes Annotated Format)

### Bill I: Administrative Modernization and Workforce Reciprocity

```text
STATE OF NEW JERSEY
222nd LEGISLATURE
INTRODUCED __________, 2027

SENATE, NO. _____ / ASSEMBLY, NO. _____

Sponsored by: Senator / Assemblyperson ____________________

AN ACT concerning administrative permitting timeframes and occupational licensing
reciprocity, supplementing Title 52 of the Revised Statutes and Title 45 of the Revised Statutes.

BE IT ENACTED by the Senate and General Assembly of the State of New Jersey:

1. (New section) a. As used in this section, "administrative permit" means any license, permit, certificate, registration, or
operational authorization issued by a department, agency, board, commission, or
instrumentality of the Executive Branch of State Government necessary to engage in lawful
commercial enterprise, deploy standard commercial infrastructure, or operate municipal public facilities.
    b. Except as provided in subsection c. of this section, if a State regulatory or
licensing agency fails to issue a final written determination, conditional approval, or
formal written notice of application deficiency within 60 business days following receipt of
a completed application for an administrative permit, the permit shall be deemed conditionally
approved by operation of law, subject to subsequent post-issuance safety verification,
regulatory compliance audit, and standard revocation proceedings under the "Administrative
Procedure Act," P.L.1968, c.410 (C.52:14B-1 et seq.).
    c. The provisions of subsection b. of this section shall not apply to:
        (1) Permits, licenses, approvals, or certifications issued by the Department of
            Environmental Protection pursuant to Title 13 or Title 58 of the Revised Statutes,
            including the "Freshwater Wetlands Protection Act," P.L.1987, c.156 (C.13:9B-1 et seq.),
            the "Air Pollution Control Act (1954)," P.L.1954, c.212 (C.26:2C-1 et seq.), the
            "Water Pollution Control Act," P.L.1977, c.74 (C.58:10A-1 et seq.), and the "Coastal
            Area Facility Review Act," P.L.1973, c.185 (C.13:19-1 et seq.);
        (2) Authorizations, permits, or development approvals governed by the Pinelands
            Commission pursuant to the "Pinelands Protection Act," P.L.1979, c.111 (C.13:18A-1 et seq.);
        (3) Development approvals, waivers, or rules administered by the Highlands Water
            Protection and Planning Council pursuant to the "Highlands Water Protection and
            Planning Act," P.L.2004, c.120 (C.13:20-1 et seq.);
        (4) Utility service authorizations, tariff approvals, or orders of the Board of
            Public Utilities pursuant to Title 48 of the Revised Statutes; or
        (5) Plan examinations, permits, and life-safety building inspections conducted under
            the authority of the "State Uniform Construction Code Act," P.L.1975, c.217 (C.52:27D-119 et seq.)
            or the "Uniform Fire Safety Act," P.L.1983, c.383 (C.52:27D-192 et seq.).

2. (New section) a. Notwithstanding any provision of law, rule, or regulation to the contrary,
a professional or occupational licensing board within the Division of Consumer Affairs in the
Department of Law and Public Safety shall issue an expedited license, registration, or certificate
by endorsement within 30 calendar days following receipt of a complete application, fee, and criminal
history record background check from any applicant who:
        (1) Holds an active, unrestricted license, registration, or certificate in good standing
            issued by another state, territory, or the District of Columbia with substantially
            equivalent credentialing standards;
        (2) Successfully satisfies statutory fingerprint-based State and federal criminal history
            record checks through the Division of State Police and the Federal Bureau of Investigation; and
        (3) Has no pending disciplinary investigations, unresolved formal complaints, or
            unsatisfied adverse administrative orders against the credential in any jurisdiction.
    b. Nothing in this section shall be construed to alter or expand the statutory scope of
practice for any profession governed under Title 45 of the Revised Statutes, nor to modify the
disciplinary authority of the State Board of Medical Examiners pursuant to R.S.45:9-1 et seq.

3. This act shall take effect on July 1, 2027.
```

### Bill II: Rural Health Preventive Diagnostics and NJDOH CN Exemption

```text
STATE OF NEW JERSEY
222nd LEGISLATURE
INTRODUCED __________, 2027

SENATE, NO. _____ / ASSEMBLY, NO. _____

Sponsored by: Senator / Assemblyperson ____________________

AN ACT concerning certificate of need exemptions for certain noninvasive diagnostic equipment
and value-based Medicaid reimbursement, amending P.L.1971, c.136 and supplementing Title 30
of the Revised Statutes.

BE IT ENACTED by the Senate and General Assembly of the State of New Jersey:

1. Section 7 of P.L.1971, c.136 (C.26:2H-7) is amended to read as follows:
    7. No health care facility shall be constructed or expanded, and no new health care service
shall be instituted... except upon application for and receipt of a certificate of need issued
pursuant to this act...
    (New subsection) The purchase, lease, installation, or clinical utilization of point-of-care
noninvasive diagnostic screening equipment by a federally qualified health center, a licensed
ambulatory care facility, a local or county board of health, or a clinic operated by a recognized
Indian tribe within the State shall be exempt from the certificate of need requirements of this section.
    For the purposes of this subsection, "point-of-care noninvasive diagnostic screening equipment"
means bioimpedance sensors, optical imaging analyzers, and metabolic
diagnostic measurement devices that:
        (1) Are cleared, approved, or registered by the United States Food and Drug Administration
            or operated in accordance with certified Clinical Laboratory Improvement Amendments (CLIA) standards;
        (2) Perform diagnostic screening without ionizing radiation, surgical tissue incision,
            or invasive physical penetration; and
        (3) Are operated under the clinical supervision of a licensed physician or healthcare
            practitioner acting within their statutory scope of practice under Title 45 of the Revised Statutes.
    Deployment of equipment exempted pursuant to this subsection shall not require separate
health care facility licensure under P.L.1971, c.136, specialized clinical laboratory licensure
pursuant to P.L.1975, c.166 (C.45:9-42.26 et seq.), or ambulatory surgical center classification.
    Nothing in this subsection shall be construed to alter or expand the statutory scope of
practice of any healthcare professional licensed under Title 45 of the Revised Statutes.

2. (New section) a. The Division of Medical Assistance and Health Services in the Department
of Human Services shall establish value-based reimbursement standards under the State Medicaid
program (NJ FamilyCare) for noninvasive metabolic and cellular function clinical screenings
conducted pursuant to subsection b. of section 7 of P.L.1971, c.136 (C.26:2H-7).
    b. The reimbursement methodology established pursuant to this section shall be budget-neutral
and designed to reduce aggregate State Medicaid expenditures by identifying early-stage chronic
metabolic, cardiovascular, and renal degradation, thereby mitigating avoidable emergency department
visits, hospital medical transport costs, and acute inpatient hospital admissions.

3. This act shall take effect on July 1, 2027.
```

### Bill III: Technical Education Compute and Hardware Redistribution

```text
STATE OF NEW JERSEY
222nd LEGISLATURE
INTRODUCED __________, 2027

SENATE, NO. _____ / ASSEMBLY, NO. _____

Sponsored by: Senator / Assemblyperson ____________________

AN ACT establishing the New Jersey Technical Education and Municipal Hardware
Redistribution Program, supplementing Title 52 of the Revised Statutes.

BE IT ENACTED by the Senate and General Assembly of the State of New Jersey:

1. (New section) a. The Division of Purchase and Property in the Department of the Treasury,
in coordination with the New Jersey Office of Information Technology established pursuant to
P.L.2007, c.56 (C.52:18A-224 et al.), shall establish and administer the "New Jersey
Technical Education and Municipal Hardware Redistribution Program."
    b. Whenever a State department, agency, commission, constitutional office, public authority,
or public institution of higher education retires operational, functional enterprise-grade computing
architecture—including server racks, GPU processing arrays, high-density storage arrays, and network switches—the
entity shall:
        (1) Certify that all digital storage media has undergone cryptographic sanitization in
            conformance with National Institute of Standards and Technology (NIST) Special
            Publication 800-88 guidelines;
        (2) Inventory the operational hardware on an intra-State hardware redeployment registry; and
        (3) Make all listed assets available for priority intergovernmental acquisition at zero
            asset-transfer cost prior to any public auction, third-party commercial liquidation,
            or surplus property scrap disposal under section 15 of article 6 of P.L.1944, c.112
            (C.52:27B-67).
    c. Priority allocation under paragraph (3) of subsection b. of this section shall be awarded
in the following order:
        (1) County colleges established pursuant to chapter 64A of Title 18A of the New Jersey
            Statutes for technical workforce training, applied cybersecurity, artificial intelligence,
            advanced manufacturing simulation, and robotics laboratories;
        (2) County vocational-technical school districts and public school districts serving high
            concentrations of Title I public school students;
        (3) State research universities, including Rutgers, The State University of New Jersey,
            the New Jersey Institute of Technology, and Rowan University, for advanced scientific
            and computational research; and
        (4) Municipal corporations, county governments, and local emergency management authorities
            seeking computational resources for water utility automation, public infrastructure grid
            monitoring, and emergency management operations.

2. (New section) The internal physical installation, electrical hookup, or facility retrofitting
of existing public educational buildings, university structures, and municipal facilities to house
computing hardware acquired pursuant to section 1 of this act is exempt from supplementary State
administrative environmental permitting reviews under Title 13 and Title 58 of the Revised Statutes.

3. This act shall take effect immediately upon enactment.
```

## 4. Section-by-Section Legal and Policy Analysis

| Proposal & Section | N.J.S.A. Target | Operational Impact in New Jersey | Guardrails & Protections |
| --- | --- | --- | --- |
| Bill I: Sec. 1 | New section supplementing Title 52 (C. number assigned on compilation) | Establishes a 60-day deemed-approved administrative review shot-clock for commercial, operational, and non-environmental permits across state executive agencies. | Explicitly isolates and preserves NJDEP environmental permitting (Titles 13 and 58: Air, Water, CAFRA, Freshwater Wetlands), Pinelands Commission approvals (N.J.S.A. 13:18A-1), Highlands Council rules (N.J.S.A. 13:20-1), BPU utility orders (Title 48), and DCA Uniform Construction Code / Fire Safety checks (Title 52:27D). Intended to reduce the risk of regulatory litigation. |
| Bill I: Sec. 2 | New section supplementing Title 45 (C. number assigned on compilation) | Mandates 30-day professional licensing reciprocity under the Division of Consumer Affairs for qualified out-of-state trade, technical, and healthcare workers moving to NJ. | Requires verified good standing, NJ State Police/FBI fingerprint-based criminal history clearance, and substantially equivalent credentialing standards; leaves licensing board disciplinary powers and Medical Examiner oversight intact under Title 45. |
| Bill II: Sec. 1 | N.J.S.A. 26:2H-7 (amended) | Statutorily exempts point-of-care, non-invasive cellular and metabolic diagnostic screening in FQHCs, licensed ambulatory clinics, and local health boards from NJDOH CN review. | Restricted strictly to non-invasive devices (no incisions, no ionizing radiation); requires supervision by a licensed practitioner and leaves scope-of-practice statutes unchanged. |
| Bill II: Sec. 2 | New section supplementing Title 30 (C. number assigned on compilation) | Directs DMAHS to reimburse preventive cellular/metabolic screenings under value-based NJ FamilyCare Medicaid outpatient payment models. | Budget-neutral design intended to reduce emergency room diversion and avoidable acute inpatient hospital admissions, protecting State General Fund Medicaid allocations under constitutional revenue balance rules. |
| Bill III: Sec. 1 | New section supplementing Title 52 (C. number assigned on compilation) | Directs Treasury Division of Purchase and Property and NJOIT to route decommissioned enterprise servers to County Colleges, vocational schools, and Rutgers/NJIT before scrap liquidation. | Cuts hardware costs for technical college STEM pipelines; complies with N.J. Const. art. VIII, § 3 via authorized intergovernmental public property transfer; eliminates state surplus storage and e-waste disposal fees; enforces NIST 800-88 cryptographic sanitization. |
| Bill III: Sec. 2 | New section supplementing Title 52 (C. number assigned on compilation) | Statutorily exempts internal building and server-closet retrofits for educational compute installations from supplementary environmental reviews. | Precludes bureaucratic delays for county college campuses and school districts installing surplus server racks. |

## 5. Fiscal Analysis (Unofficial Draft)

```text
[UNOFFICIAL DRAFT ANALYSIS PREPARED BY PROJECT CONTRIBUTORS - NOT ISSUED, REVIEWED,
 OR CERTIFIED BY THE OFFICE(S) NAMED BELOW]

STATE OF NEW JERSEY
OFFICE OF LEGISLATIVE SERVICES (OLS) / LEGISLATIVE BUDGET AND FINANCE OFFICER
STATE HOUSE ANNEX, TRENTON, NEW JERSEY

FISCAL ESTIMATE & STATE MANDATE (N.J. CONST. ART. VIII, § 2, PARA. 5) DETERMINATION
(222nd New Jersey Legislature)

I. STATE FISCAL SUMMARY
  • State General Fund (GF) Impact: $0.00 (Net-Neutral).
      - Administrative 60-day permitting timelines reduce agency application processing
        backlog overhead within existing departmental operating allocations under Treasury guidelines.
      - Community preventive diagnostic screening reduces downstream acute inpatient hospital
        claims and emergency room diversion funded through the Division of Medical Assistance
        and Health Services (DMAHS) NJ FamilyCare budget, protecting General Fund reserves.
      - Designed to comply with the balanced budget provisions of Article VIII, Section 2, Paragraph 2
        of the New Jersey Constitution.
  • Higher Education & County College Relief: Net-Positive.
      - New Jersey's 18 County Colleges, county vocational-technical schools, public research
        universities (Rutgers, NJIT, Rowan), and public school districts receive operational
        enterprise computing hardware at zero acquisition cost, offsetting capital technology requests.
      - State server sanitization and internal redeployment eliminates third-party electronic
        waste processing fees and warehouse storage charges under the Department of the Treasury.
  • State Debt & Constitutional Borrowing Constraints (N.J. Const. art. VIII, § 2, para. 3):
      - Incurs zero state debt, authorizes no general obligation bonds, and incurs no debt
        service obligations under constitutional referendum debt limitations.

II. STATE MANDATE, STATE PAY DETERMINATION (N.J. CONST. ART. VIII, § 2, PARA. 5 & N.J.S.A. 52:13H-1)
  • Constitutional Standard: Under Article VIII, Section 2, Paragraph 5 of the New Jersey Constitution,
    any State law that mandates new or expanded activities upon county or municipal governments
    without full State funding is an unconstitutional unfunded mandate.
  • Determination: This legislation imposes NO mandatory operational duties, reporting
    quotas, or expenditures upon any board of county commissioners, municipal governing body,
    or local board of education. Participation in surplus hardware allocations and community
    clinical diagnostic screenings is strictly voluntary, opt-in, and provided at zero asset-transfer cost.
    Consequently, it should not present an unfunded mandate for the Council on Local Mandates.

III. DONATION CLAUSE DETERMINATION (N.J. CONST. ART. VIII, § 3, PARAS. 2 & 3)
  • Constitutional Standard: Prohibits the donation of public funds or property to private corporations.
  • Determination: Surplus computational hardware is transferred exclusively between public
    governmental units and accredited public educational entities, which is intended to
    satisfy the Donation Clauses.
```

## 6. Companion Executive Order (Draft)

Because the New Jersey Legislature operates on a continuous two-year legislative session, the Governor can implement executive branch directives immediately under constitutional executive authority (N.J. Const. art. V, § 1, para. 11):

```text
[DRAFT FOR CONSIDERATION - NOT AN ISSUED EXECUTIVE ORDER]

STATE OF NEW JERSEY
EXECUTIVE DEPARTMENT
TRENTON, NEW JERSEY

EXECUTIVE ORDER NO. ___

DIRECTIVE ON ADMINISTRATIVE EFFICIENCY, EXPEDITING COMMUNITY HEALTH DIAGNOSTIC ACCESS,
AND IMPLEMENTING COMPUTATIONAL ASSET REDISTRIBUTION FOR WORKFORCE DEVELOPMENT

WHEREAS, the economic competitiveness, innovation economy, advanced life-sciences leadership,
and individual prosperity of the people of New Jersey depend upon the continuous elimination
of bureaucratic delay, unnecessary red tape, and administrative stagnation; and

WHEREAS, residents across New Jersey's urban centers and rural agricultural communities face
critical barriers to advanced early diagnostic care, increasing the burden on hospital emergency
departments and long-term state Medicaid expenditures under NJ FamilyCare; and

WHEREAS, retired State of New Jersey enterprise computing infrastructure retains substantial value
for technical workforce training across New Jersey's 18 County Colleges, state research universities,
and public vocational-technical schools; and

WHEREAS, the transfer of surplus State property to other State agencies, and the distribution of
surplus State computer equipment to local units and boards of education, are authorized under
N.J.S.A. 52:27B-67 and N.J.S.A. 52:27B-67.1:

NOW, THEREFORE, I, [NAME], Governor of the State of New Jersey, by virtue of the authority
vested in me by the Constitution and laws of the State of New Jersey, do hereby order and direct as follows:

1. Every department, agency, board, commission, and authority within the Executive Branch that issues
   commercial, occupational, or operational permits shall conduct an internal operational review within
   60 days to adopt binding 60-day processing benchmarks for completed applications, consistent with
   the Administrative Procedure Act.
2. The Division of Purchase and Property in the Department of the Treasury, in coordination with the
   New Jersey Office of Information Technology (NJOIT), shall immediately halt the commercial scrap sale
   and third-party liquidation of all functional decommissioned enterprise server nodes, GPU processors,
   and networking switches. The Division shall establish an intra-State clearinghouse to transfer sanitized
   hardware directly to New Jersey County Colleges, state research universities, county vocational-technical
   schools, and public school districts at zero transfer cost.
3. The Department of Health (NJDOH), in consultation with the Division of Medical Assistance and Health
   Services (DMAHS) in the Department of Human Services, shall issue administrative guidance clarifying
   that point-of-care, non-invasive cellular and metabolic diagnostic screening instrumentation deployed by
   certified Federally Qualified Health Centers (FQHCs), licensed ambulatory care centers, and county/local
   health clinics constitutes routine outpatient preventive care exempt from Certificate of Need requirements
   under N.J.S.A. 26:2H-7.
4. Nothing in this Order shall be construed to alter, impair, or diminish the regulatory and enforcement
   authorities of the Department of Environmental Protection (NJDEP), the Pinelands Commission, the Highlands
   Water Protection and Planning Council, the Board of Public Utilities (BPU), or the Department of Community
   Affairs Division of Codes and Standards / Division of Fire Safety.

GIVEN, under my hand and seal this ____ day of __________, Two Thousand and Twenty-Seven,
and of the Independence of the United States, the Two Hundred and ______________.

______________________________________
[NAME]
Governor of New Jersey

ATTEST:

______________________________________
[NAME]
Chief Counsel to the Governor
```

## 7. Legislative Strategy and Committee Roadmap

- **Legislative Committee Routing & Standing Committee Path:**
  - **Senate (40 members):**
    - **Senate State Government, Wagering, Tourism & Historic Preservation Committee:** Likely referral for Bill I (administrative permitting 60-day shot-clock and licensing reciprocity under Title 45).
    - **Senate Health, Human Services and Senior Citizens Committee:** Likely referral for Bill II (NJDOH CN exemptions, FQHC diagnostic safe harbors, and NJ FamilyCare value-based reimbursement).
    - **Senate Budget and Appropriations Committee:** Likely referral for Bill III (Treasury/NJOIT surplus compute reallocation and fiscal review).
  - **General Assembly (80 members):**
    - **Assembly State and Local Government Committee:** Likely referral for Bill I (administrative efficiency and occupational reciprocity).
    - **Assembly Health Committee:** Likely referral for Bill II (NJDOH CN exemptions and Medicaid payment models).
    - **Assembly Appropriations Committee:** Fiscal review.
- **Key Institutional Stakeholders to Pre-Brief:**
  - **New Jersey Business & Industry Association (NJBIA) & Chamber of Commerce of Southern New Jersey:** Seek early support by highlighting the 60-day commercial permitting shot-clock and 30-day out-of-state trade licensing reciprocity to accelerate high-tech manufacturing, clean energy, and biopharmaceutical investments.
  - **Medical Society of New Jersey (MSNJ):** Pre-brief physician leadership that Section 2 of Bill I explicitly respects professional scope-of-practice statutes under N.J.S.A. Title 45:9 (Medicine and Surgery), preserving physician supervisory protocols.
  - **New Jersey Hospital Association (NJHA):** Confirm that the non-invasive screening carve-out is limited strictly to outpatient clinics and FQHCs, creating zero competing institutional inpatient beds or ambulatory surgery centers while actively diverting chronic non-emergent walk-in volume from emergency departments.
  - **New Jersey State League of Municipalities (NJSLOM) & New Jersey Association of Counties (NJAC):** Walk through the local mandate analysis under the "State Mandate, State Pay" constitutional doctrine and emphasize the zero-cost surplus hardware transfers for county emergency operations and public utility monitoring.
  - **New Jersey Council of County Colleges (NJCCC):** Engage executive leadership and college presidents across all 18 county college districts (Bergen, Camden, Middlesex, Essex, Ocean, Brookdale, etc.) to advocate for the enterprise compute transfer pipeline.
- **Floor Action Strategy:** Seek bipartisan prime sponsors in both houses and identical Senate and Assembly bills, share the unofficial draft fiscal analysis with the sponsors, and ask the Senate President and the Assembly Speaker, who control the board lists, to post the bills for floor votes once the reference committees have reported them.
