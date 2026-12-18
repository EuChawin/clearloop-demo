# Final Problem & Solution Specification: ClearLoop

**Document:** `research/final_direction/06_FINAL_PROBLEM_AND_SOLUTION.md`  
**Role:** F5 — Screening & Final Decision Architect (Final Research Mission, Harvard HSIL Hackathon 2027)  
**Product Name:** **`ClearLoop`**  
**Scope:** Authoritative Problem & Solution Specification covering Section 10 **Parts A, B, D, and F** (incorporating all 5 `F4` Red-Team mitigations).

> **Epistemic Tagging Legend:**
> - `[Verified Research / Official Data]` — Directly observed in peer-reviewed studies, official ministry/agency releases (`NHSO`, `MOPH`, `WHO`, `Thai FDA`, `US FDA`), or verified primary sources in `01`–`04`.
> - `[Competitor / Market Fact]` — Directly verified product capabilities, deployments, or commercial status from `03` and `F4`.
> - `[Analytical Inference]` — Engineering, workflow, or strategic design conclusion derived from verified evidence.
> - `[Assumption]` — Explicit working hypothesis or pilot outcome target requiring primary hospital validation.

---

## Part A. The Problem: Actionable Radiology & NHSO AI-CXR Findings Dropped Before Loop Closure

### A.1 Exact Problem Statement
Across Thai public hospitals and global health systems, **clinically actionable radiology findings**—including incidental pulmonary nodules, mediastinal/lung masses, pleural effusions, and positive **NHSO AI-assisted chest X-ray (AI-CXR)** tuberculosis (TB) or cancer flags—frequently **fail to receive timely confirmatory follow-up** (repeat LDCT, sputum AFB/GeneXpert, or specialist referral). While pixel-reading AI (`Inspectra CXR`) and image-exchange infrastructure (`MOPH Imaging Hub`, `MOPH Refer`) now detect and transport abnormalities at national scale, **post-report loop closure remains broken**: recommendations stay buried inside unstructured prose, responsibility sits unowned between acute encounters and clinics, and hospital teams fall back on **PDPA-noncompliant Excel sheets and consumer LINE groups**—turning early-detectable lung cancer and infectious TB into late-stage mortality and transmission.

### A.2 Who Experiences the Problem (Explicitly Fixing F4's "No-Owner" Finding)
F4's Red-Team audit (`epicshare.org`, `azra-ai.com`) proved that sending generic EHR pop-ups to primary care or emergency **general practitioners (GPs)** fails due to **diffused accountability ("someone else's job") and severe alert fatigue**. `ClearLoop` anchors the problem around the real operational ecosystem inside Thai MOPH and regional hospitals:

1. **Hospital Quality / Referral Nurse Coordinators (`ศูนย์ประสานงานส่งต่อ / พยาบาลประสานงานคุณภาพ`) & TB/NCD Clinic Nurses (Primary Operational Owners):** Currently forced to manually track abnormal chest X-rays, outpatient referral slips (`ใบส่งตัว`), and pending sputum/CT workups in disconnected spreadsheets, paper logbooks, and informal LINE chats without automated overdue tracking or PDPA governance.
2. **Ordering ED & OPD General Practitioners (GPs):** High-volume Thai public hospital doctors seeing dozens of outpatients per session focus on the acute complaint; without structured handoff to a clinic coordinator, incidental nodules noted in radiologist prose—or discordant AI-CXR screening scores—slip past acute discharge.
3. **Off-Site / Scarce Radiologists (`~1:44,000` nationally):** Radiologists dictate findings into text reports but lack operational mechanisms to verify whether a recommended 3-month repeat CT or biopsy ever happened.
4. **Rural, Aging & Working-Class UCS Patients (and Subdistrict `รพ.สต.` / Village Health Volunteers `อสม.`):** `[Analytical Inference]` Even when a scan is flagged, low-income rural patients miss confirmatory CTs at provincial hospitals due to bus fare, lost agricultural daily wages, caregiver absence, and uncoordinated appointment scheduling.

### A.3 Verified Frequency, Clinical Severity & Thailand Policy Inflection

| Epistemic Tag | Metric / Empirical Finding | Source & Exact Verified URL |
|---|---|---|
| `[Verified Research / Official Data]` | Incidental findings appear in **15%–30% of all diagnostic imaging** and **20%–40% of CT scans**, while **failure rates for completing recommended follow-up reach 23% to over 70%** (**up to 45%–50%** in transitional tracking summaries). | [hcahealthcare.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH550d22YK7T-RewkeCkhOXj16uZV-qboIUNzisWhLOR3g2JWmL_wcLw0iDgntSTCQSHXrqTWrUiVTDsHa7-1uNniJyQO9q5-L-UxuccA1gOf0qZ2udGrLuzmfZ_h68YjotYeGgEs_5CM1OQ-M3-lv6S1zhizlAkw8IrEccfDE69-BR1l2VAhAiTytd_BjfZSmf3hHhd3scdQ==) / [inflohealth.com (02)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFBgpRg_-H_z1O3UkRHJRDn_E4X2H6yvFjjbB1ud3QkQcizrTDgV02V74XFaN1qFk2qXr3ZoH-hw7z9UN94uJbff46dFuBkeaSdGw-f2xu-BjNQyEdaGP-DY3Pn20YjtwnpdoP8ylHUpjgGxrcQxWeecXId7RhYGtAg00y4xQn9fDHtNxFJPvHQ) / [Inflo Health (03)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEDyMfmuRbxiVXsngI0JRhNZfKEd9E1dZ-iaZHdWzlSp2nOnr6Wdh2wKIvL-ZpJBMIeAYTAVAxtcSOX2a-Px5OZioHqM6lV2yIrvV6b3z45Sq6NPmZBFF-KaIs_BAAMV-1Zy85clA1vvm_nnv1xAZp9r31628KwKJxThCwdFGNdbASY0eh2__JJInWCOL5otWM2cwOvGYCiGfO2g8-wfBMAnq2jrlY20N4jCQ==) |
| `[Verified Research / Official Data]` | In **1,000 ED CT pulmonary angiograms** (Blagev et al., *JACR*, 2014), only **29% (28/96)** of patients with incidental pulmonary nodules completed guideline follow-up—dropping to **0% (0/12)** when nodules appeared only in the findings text rather than the impression/summary. | [nih.gov (Blagev et al.)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG7Y3aBtuOfolZZGUKftejO9bkOuvi3tOTh5IwIVyVnfx-LC-39-D9rOBDhyYU2mnRM91Ihm1gVOJZp1Oeqln3Q3-deoCRn8ELdAxjaxKzlGfzaXCaZY7OTT4mtgslYCA==) |
| `[Verified Research / Official Data]` | Across **923,885** (UW) and **763,059** (Lahey) imaging exams (Mabotuwana et al., *AJR*, 2019 / *JACR*, 2018), overall non-mammography follow-up adherence averaged only **51.9%–52.0%** (~48% incomplete). | [nih.gov (AJR 2019)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE0LPWZudQDsgkY5kxNEOyebZyiQXHb6-bKm7dfY3UJatqlYK-YNn5XXdOMJL-PNR76GgxUv-ucGHncjZ7aMFcVQf2XuKg9dB-_Gkula4KUZTM0OC9IojBI1mfHgaFOAQ==) / [nih.gov (JACR 2018)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEGaJplGH4HJPrSbsakyLfN54hxx7V08_v3tr2lezY7nmPasjngJkWfwmoraIewUyKxt8NpZPJxIJPftqiiLv570CeBS9cyPOdkyt-7hcMvxoW1ePsXWcznP0DPFO-PtA==) |
| `[Verified Research / Official Data]` | Ambulatory radiology follow-up failure ranged **1.0%–35.7%** across primary studies (Callen et al., *JGIM*, 2012). Globally, diagnostic errors drive ~**16% of preventable patient harm** (WHO, 2024) and ~**795,000 US deaths or permanent disabilities/year** (Newman-Toker et al., *BMJ Qual Saf*, 2024). | [nih.gov (Callen et al.)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFiyCeXeWkg-HSwlbVqwoBjdHbX1YuAEWxtV5ocZr0qB0YBs7KoG9W1y1AK-NJfnZfOU8J_tS7RKhi6ysrbdmFutY1T6Eg6PvWab8dZtb9iz516UPfHJcBhCcIYWsrmHw==) / [who.int](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHOZaX_MZ9_GCTjooqhfgDNyzGQUZltupG6LxGajvTZotTswbkbaistwkuA8yjiv39f72F_8UZOYYayj29Xpt-zohnRPvp8WaECbDWWCwPBOcZa7npYHo6NP8XulVnFYBWj2s-DalpxTFHB0wOczYu2u3m9-qgu8bi2IAJd9gRsezoB_Q-nABjP-SFrrSn42mLPRoczLVerK-4d0rs1WghudKu_6ZL_dJsoRfG5_kzaY5JZDRaX1u6h_4_QDCaKVgnzZN-4nGSIheIG0KQir143) / [bmj.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHe2WlWjqRWAnpgyrruJyOoTOstoOSDOb6tZDjkXuYHoCuTNjnEHwHrtpaI4lC7K9XlAa-jrBcpmMbkhXhXam7Mzb-ax2c4KbmAj-KksolPx2F7iiDr6Ea5SLUFIRcYFuW9Thxwx7iJwUpNMxjROnxJHQ==) |
| `[Verified Research / Official Data]` | **Thailand Radiologist Scarcity & TB Burden:** Only **~1,400–1,600 radiologists** serve ~66M citizens (**~1 per 44,000**, heavily Bangkok-concentrated), alongside **>100,000 new TB cases/year**. | [kjronline.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGqtKNdRjuuizDVu7rqlpIoX5WqIO2R6a3heNxSHmqnO5BCoEiAe3QwHuHy5H8SvwGqDpIp32I5tMRQyc2pMLlPpXgbWEysctgmKaSVa42nce469BN8JJFVakbyeVxPlPX2XD_jh3M5CZiDic8=) |
| `[Verified Research / Official Data]` | **Thailand 2025–2027 NHSO AI-CXR Scale-Up:** On **July 7, 2025**, NHSO approved AI-CXR under the UCS benefit package—starting at **167 public hospitals (FY2025, ~55M THB)**, scaling to **445 hospitals (FY2026, ~135M THB/yr)**, and targeting **887 MOPH hospitals by FY2027 (~225M THB/yr)**. | [NHSO Release PDF (7 Jul 2568)](https://www.nhso.go.th/files/import/releases/_บริการการอ่านภาพถ่ายรังสีเอกซเรย์ทรวงอกด้วยระบบปัญญาประดิษฐ์-7กค68.pdf) / [nhso.go.th](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHuyvBmYLiju2oMl0uUesqY718JaVXrfFmhVI23Ug8yAfief_I5peo9wm5-tOgbbjw0iFYcp5Hg9wceehKNhdmVSCXTrI2abgmUmRJGmzJXf3fQeGP6Ylpp_4yK7c_93EvYVcE3PHyaLkiZCm7vfy4ij_9R5TuZwR97Y0dvJHDPFGBVk105_7Le8PplBYi0-HNClzwtw9yGPMdn9Vwi-8oj95yaEo_oqHWlpA==) / [nationthailand.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHHshKCTNF2wwoNEhCDy62mK_BnrK13K0W31_gvgAA2e_Ddv563YZCXENfgBsL3nNN6lbX448WTL1gypKpqBxKxqqY2CBrWInXYSF9HHIscsKnxUW72jNghIhgmr5Pl3HqBzZRuaTRkOpiUPBlP) / [asean-journal-radiology.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE-AAEg96oG6fE3D7juXzJv0ogCFiN0MGyd0LkBbZHqNYHkz5XDF7xtbDFdFtLab32QlXc-QcM4dKmM9W1bzlybucC85R4hqZbUWMI1FvV6_F0o9bSvSJhjg1Y89CeuJdkZik2ZfK9IbjeaM6mj9meATc97T_MYW7BgB4pqv8EjZEIjTbDD6FIH_ult2mOUAMzCKws=) |
| `[Verified Research / Official Data]` | **Routine Check-Up Specificity Trap (`tci-thaijo.org` via F4):** Deploying CXR AI on routine health check-ups generates frequent low-specificity minor flags, risking alert overload if high-risk lesions are not separated from benign screening noise. | `[F4 Red-Team Verification: tci-thaijo.org]` |

### A.4 Why It Matters & Why Existing Tools Leave the Loop Open
- **Clinical & Fiscal Stakes:** Missing a 3-month repeat CT on an early pulmonary nodule shifts a curable Stage I lung cancer to Stage III/IV, and dropping a presumptive TB flag sustains household/community transmission—undermining NHSO's **225M THB/yr** AI-CXR investment.
- **Why Existing Tools Fail:**
  - **`Inspectra CXR` (`perceptra.tech`; `innovationreport.net` via F4):** Reads *pixels* at point of acquisition (`8` chest abnormalities), then stops—it does not parse multi-modality CT/US prose or track whether the patient completed a 90-day workup.
  - **`MOPH Imaging Hub` & `MOPH Refer` ([PRD Official Summary](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHIzxyKQls_mxaT2lrlMIuJYp5uogT145Ks9mBZLvz-7cLtyEeXhK1GbBP4kxfxrLAwtJ_oFZu6Puf-W70FA4kyn7gP2JZaZtcxOXHaXKgA2otG_Aydglz6nQOaPtKPvuUqi-ZXCRiPgntmuzi31ycG135og1qPf4Oal4Nckw==); [moph-refer.moph.go.th](https://moph-refer.moph.go.th)):** Transport DICOMs and electronic referral slips (`ใบส่งตัว`), but do not audit whether the receiving test actually occurred or extract buried recommendations from free-text reports.
  - **`NTIP` (National Tuberculosis Information Program):** Tracks confirmed TB case registration and treatment, leaving non-TB incidental lung nodules/masses and unconfirmed AI-CXR suspects unmonitored.
  - **Manual Excel + Hospital LINE Groups (`03`):** Expose sensitive patient HN/scans in consumer chat (**PDPA Section 26 violation**), lose threads inside group chatter, and have zero automated overdue escalation.

---

## Part B. The Solution: `ClearLoop`

### B.1 Product Name & Plain-Language Explanation
- **Product Name:** **`ClearLoop`**
- **Plain-Language Explanation:** `ClearLoop` is an **above-the-HIS closed-loop radiology and AI-CXR follow-up platform** for hospitals. It reads completed radiology report text and structured AI-CXR screening flags (never raw X-ray/CT images), identifies patients who need a follow-up scan, sputum test, or specialist visit, filters out low-risk check-up noise, assigns each open case to a hospital **Nurse Coordinator** (not an overloaded GP), checks whether the follow-up test happened using simple HIS/referral CSV/HL7 exports plus 1-click coordinator confirmation, and triggers consented **Village Health Volunteer (`อสม.`)** and referral-center outreach if a patient falls behind.

### B.2 Exact Target Users & Buyers
- **Primary Daily Users (Core Queue Owners):** Hospital **Quality / Referral Nurse Coordinators (`ศูนย์ประสานงานส่งต่อ`)** and **TB / Pulmonary / NCD Clinic Nurses** at MOPH community (`รพช.`), provincial (`รพท.`), and regional (`รพศ.`) hospitals.
- **Secondary Clinical Users (Weekly Exception Escalation Only):** Ordering ED/OPD general practitioners and radiologists (reviewing only disputed or overdue Tier 1 cases).
- **Community Outreach Partners:** Subdistrict `รพ.สต.` nurses and **Village Health Volunteers (`อสม.`)** receiving minimum-necessary follow-up navigation tasks.
- **Institutional Buyers:** MOPH Hospital Directors, Provincial Public Health Offices (`สสจ.`), NHSO regional quality/screening programs, and private hospital quality/radiology departments.

### B.3 Step-by-Step Closed-Loop Workflow (Embedding All 5 F4 Red-Team Mitigations)

1. **Step 1 — PDPA/CII-Safe Text & AI-CXR Ingestion (`Mitigation #4: Regulatory & Data Residency`):**
   - `ClearLoop` ingests **only completed radiology text reports** (`Findings` + `Impression` via CSV, HL7 ORU/MDM, or report export) and **structured AI-CXR JSON/CSV flags** (e.g., `Inspectra CXR` score/label)—**never raw DICOM pixel files**.
   - Inference runs strictly on **Thai-region VPC or hospital on-premise/local open-weights models** (complying with **NCSA CII Section 49** [`abb.com`, `infralab.co.th` via F4] and **PDPA Sections 26/28**), avoiding cross-border PHI transfer and staying cleanly inside **Thai FDA Non-SaMD** ([medical.fda.moph.go.th/samd-head/riskclass_samd/](https://medical.fda.moph.go.th/samd-head/riskclass_samd/); `qualtechs.com` via F4) and **US FDA Non-Device CDS Section 520(o)(1)(E)** ([FDA CDS Guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-software)).
2. **Step 2 — Bilingual NLP Extraction + Severity/Persistence Tiering (`Mitigation #2: Curbing Check-Up False-Positive Flood`):**
   - Clinical NLP parses Thai/English code-switched reports for actionable findings, negation, hedging, prior-comparison stability, and timeframe recommendations, attaching **mandatory verbatim source-sentence quotes** (zero diagnostic overrides).
   - A deterministic triage matrix assigns one of three tiers to curb routine check-up AI-CXR noise (`tci-thaijo.org` via F4):
     - **Tier 1 (Urgent — 7-day SLA):** Suspected mass, pneumothorax, large effusion, or high-probability presumptive TB / discordant high AI-CXR flag without clinical clearance.
     - **Tier 2 (Actionable Surveillance — 30/90-day SLA):** Indeterminate pulmonary nodule, adrenal/renal lesion, or explicit radiologist repeat-CT recommendation (`"3–6 month LDCT"`).
     - **Tier 3 (Routine/Low-Specificity Noise — Suppressed):** Stable prior granuloma, minor check-up scarring, or single low-confidence AI-CXR flag without clinical indication—logged passively and escalated **only** if persistent across sequential visits.
3. **Step 3 — Named Nurse Coordinator Queue (`Mitigation #1: Fixing "No-Owner" & GP Alert Fatigue`):**
   - Open Tier 1/2 cases route directly to the hospital's **Referral/Quality Nurse Coordinator** or **TB/NCD Clinic Nurse** dashboard—**never** as GP EHR pop-ups (`epicshare.org`, `azra-ai.com` via F4).
   - Each ticket shows: `Patient HN (RBAC-gated)`, `Tier & Due Date`, `Verbatim Radiologist/AI-CXR Quote`, and `Recommended Action`. GPs only receive a batched weekly digest for unacknowledged exceptions or clinical clarifications.
4. **Step 4 — Zero-Write-Access Order Reconciliation + Explicit Manual Check-Off (`Mitigation #3: Pragmatic MVP Loop Closure`):**
   - Because student/early deployments lack real-time `HOSxP` or `MOPH Refer` write hooks, `ClearLoop` closes loops via two practical mechanisms:
     - **(a) Periodic CSV / HL7 Order & Visit Export Reconciliation:** Matches open findings by HN/date against scheduled/completed `HOSxP` CT/lab orders, `MOPH Refer` e-referrals, or `NTIP` TB registrations.
     - **(b) 1-Click Coordinator Check-Off:** Coordinators mark `[Test Ordered]`, `[Completed — Loop Closed]`, `[Referred to Provincial Hospital]`, or `[Clinically Dismissed + Reason]` with full audit trail.
5. **Step 5 — Deterministic Escalation Clock + VHV (`อสม.`) Human Navigation (`Mitigation #5: Solving Rural Transport/Wage Barriers`):**
   - A **deterministic (non-AI) state machine** tracks countdown windows (`T-7d`, `Due Date`, `T+7d Overdue`).
   - Overdue cases first trigger a hospital-consented **LINE OA / SMS appointment nudge** (`PDPA Section 26` notice). If unconfirmed—or if the patient is flagged as rural/elderly/transport-constrained—`ClearLoop` generates a **minimum-necessary VHV (`อสม.`) / Referral-Center outreach task** (containing *only* patient contact, clinic date, and transport-assistance need—never raw diagnostic labels or scans) so local `อสม.` or hospital social/referral desks can coordinate community transport or reschedule around work shifts.

### B.4 What Makes `ClearLoop` Different
- **Above-the-HIS & Non-SaMD:** Requires zero `HOSxP` source-code modification and zero DICOM pixel processing.
- **Nurse-Coordinator Owned:** Built for Thailand's real hospital referral/TB nurses rather than creating another ignored doctor alert.
- **Rural Equity Built-In:** Pairs digital NLP triage with Thailand's 1-million-strong `อสม.` human navigation network.

### B.5 Why AI Is Genuinely Necessary (And Where Deterministic Rules Take Over)
`[Analytical Inference]` Verified in `04_AI_OPPORTUNITY_ANALYSIS.md`, regex and keyword scripts fail catastrophically on radiology reports across four linguistic phenomena:
1. **Complex Negation & Double Qualifiers:** Distinguishing *"no pulmonary nodule identified"* from *"6 mm RUL nodule cannot exclude early neoplasm"* or *"no acute infiltrate, however mild apical scarring—correlate clinically for TB."*
2. **Epistemic Hedging & Implicit Timeframes:** Extracting actionable intent from hedged phrasing (*"likely post-infectious, consider repeat CXR/CT in 3 months if clinically indicated"* vs. *"benign calcified granuloma, no follow-up needed"*).
3. **Longitudinal Prior-Stability Resolution:** Differentiating *"stable 5 mm RLL nodule since 2023"* (Tier 3 suppress) from *"new 7 mm nodule compared to 2024 film"* (Tier 2 escalate)—the core task benchmarked in **`RadGraph2`** ([doi.org/10.13026/q65y-9688](https://doi.org/10.13026/q65y-9688)) and **`RadGraph-XL`** ([doi.org/10.13026/j8e7-pr22](https://doi.org/10.13026/j8e7-pr22)).
4. **Bilingual Thai/English Code-Switching & `AI-CXR` Discordance:** Matching mixed Thai-English referral/clinical notes against structured `Inspectra CXR` probability flags.

**Hybrid Safety Rule:** AI *only* extracts structured metadata + verbatim quotes from text. All deadlines, SLA timers, tier escalation, and VHV triggers run on a **100% deterministic relational state machine**—zero black-box clinical risk scoring.

---

## Part D. The Healthcare Impact

### D.1 Multi-Stakeholder Value Across the Health System
- **Patients (Especially Rural & Elderly UCS Beneficiaries):** Catching early-stage lung nodules and presumptive TB months earlier when curable/treatable; eliminating silent lost results; overcoming rural bus-fare and wage barriers through `อสม.`/referral navigation.
- **Nurses, Coordinators & Clinicians:** Replaces fragmented, PDPA-risky Excel logs and hospital LINE groups with a single auditable worklist; protects GPs from pop-up alert fatigue; gives radiologists confidence that recommendations are executed.
- **Hospitals & NHSO National Delivery:** Prevents NHSO's **135M → 225M THB/yr** AI-CXR screening investment (`445 → 887` hospitals) from bottlenecking post-report; lowers catastrophic late-stage oncology and MDR-TB inpatient costs; strengthens Healthcare Accreditation Institute (HAI) diagnostic safety compliance.

### D.2 Concrete Measurable Outcome Metrics

| # | Metric | Baseline / Literature Anchor | `ClearLoop` Target (Status Tag) | Measurement Method |
|:-:|:---|:---|:---|:---|
| **1** | **Actionable Finding Extraction Recall & F1** | Keyword/regex misses buried/hedged nodules (`0%` buried follow-up in Blagev et al.) | **Recall $\ge 95\%$ ($\text{FNR} \le 5\%$)**, **F1 $\ge 88\%$**, **Citation Precision $\ge 99\%$** (`[Benchmark Target — Evaluable Pre-Pilot]`) | Evaluated on `MIMIC-IV-Note`, `RadGraph-XL`, `INSPECT`, `Open-i`, + Thai bilingual test set. |
| **2** | **Time-to-Confirmatory Order** *(days from report to CT/sputum/referral)* | `[Assumption]` Unstructured manual Excel/LINE queues delay workup by weeks | **$\ge 40\%–50\%$ reduction** in median days-to-order for Tier 1/2 findings (`[Assumption — Pilot Target]`) | Timestamp delta: report sign-off vs. CSV/HL7 order or coordinator check-off. |
| **3** | **30-Day & 90-Day Loop Closure Rate** | **29%** ED nodule completion (Blagev); **51.9%–52.0%** overall (Mabotuwana) | **$\ge 85\%$ closed within 30d** (Tier 1) and **$\ge 80\%$ within 90d** (Tier 2) (`[Assumption — Pilot Target]`) | % of Tier 1/2 findings with verified completed test or documented clinical dismissal. |
| **4** | **Check-Up False-Positive Suppression & Nurse Triage Time** | Low-specificity AI-CXR screening flags overload un-tiered queues (`tci-thaijo.org`) | **$\ge 70\%$** benign/stable Tier 3 noise suppressed; **$\le 15$ min/day** coordinator triage (`[Assumption — Pilot Target]`) | Tier 3 suppression ratio + timed nurse-coordinator usability audit. |
| **5** | **PDPA & Verbatim Traceability Compliance** | Informal LINE groups expose raw HN/scans without audit trails (`03`) | **100%** elimination of consumer LINE patient-data sharing; **100%** verbatim quote linkage (`[Design Requirement]`) | System audit log & zero-unquoted-ticket gate check. |

---

## Part F. The Competitive Advantage

### F.1 Competitive Landscape & Verified Limitations

| Alternative / Competitor | Role & Verified Footprint | Verified Limitations (`03` & `F4`) | How `ClearLoop` Differentiates |
|---|---|---|---|
| **Perceptra `Inspectra CXR`** ([perceptra.tech](https://perceptra.tech); `innovationreport.net`) | `[Competitor / Market Fact]` Thai FDA-cleared pixel AI detecting 8 CXR abnormalities across NHSO hospitals (**167 → 887** rollout). | Solves **pixel reading only**; does not parse CT/ultrasound prose, reconcile downstream orders, or track 30/90-day workup completion. | **Complementary downstream layer:** ingests `Inspectra CXR` flags + text reports to close the post-scan loop. |
| **`MOPH Imaging Hub` & `MOPH Refer`** ([PRD](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHIzxyKQls_mxaT2lrlMIuJYp5uogT145Ks9mBZLvz-7cLtyEeXhK1GbBP4kxfxrLAwtJ_oFZu6Puf-W70FA4kyn7gP2JZaZtcxOXHaXKgA2otG_Aydglz6nQOaPtKPvuUqi-ZXCRiPgntmuzi31ycG135og1qPf4Oal4Nckw==); [moph-refer.moph.go.th](https://moph-refer.moph.go.th)) | `[Verified Research / Official Data]` National cloud DICOM sharing + electronic referral (`ใบส่งตัว`) portal. | Handles **image transport & referral slips**; lacks NLP extraction of buried text recommendations or automated overdue workup tracking. | Extracts hidden follow-up obligations from text and reconciles `MOPH Refer` exports to verify completion. |
| **`NTIP`** *(National TB Info Program)* | `[Verified Research / Official Data]` National MOPH tuberculosis case registration and treatment surveillance portal. | Tracks **confirmed TB cases**; misses non-TB lung nodules/masses, incidental CT findings, and pre-confirmation AI-CXR dropouts. | Covers **all actionable radiology findings** (cancer, nodules, vascular, presumptive TB) *before* confirmed registration. |
| **`Aidoc` / `Rad AI Continuity` / `PowerScribe Follow-up`** ([aidoc.com](https://www.aidoc.com); [radai.com/continuity](https://www.radai.com/continuity); [PowerScribe Ref](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHJSi95R05ucmRHLitVOIkVvcdtUg_D0bi2DBfNFaCg7cdZq24q9-lRUMTrVaPUmIN-W7K-91PEuRAJmaHC4qKDe50ZkEz2k_H7pgljoMjyAnn7B-5lWfH-J5Q=)) | `[Competitor / Market Fact]` US enterprise PACS/NLP incidental-finding and follow-up platforms. | Require **English reporting norms, Epic/PowerScribe/HL7 write-back**, and US enterprise budgets incompatible with Thai `HOSxP` public hospitals. | **Bilingual Thai/English**, **non-Epic**, works **above `HOSxP`** via lightweight CSV/HL7 exports, and integrates `อสม.` navigation. |
| **Manual Excel + Hospital LINE Groups** (`03`) | `[Verified Research / Official Data]` De facto workaround used by Thai coordinators to log urgent scans. | **PDPA-noncompliant** (HN/scans in consumer chat), zero overdue escalation clock, zero prior-stability filtering, high manual effort. | **PDPA/NCSA-compliant** Thai-region registry with automated SLA clocks, verbatim quotes, and tiered noise suppression. |

### F.2 Why `ClearLoop` Is Uniquely Defensible — And Why *Now* (2025–2027)
1. **Above-the-HIS + Bilingual Thai/English Moat:** Rather than competing with `HOSxP` (65% Thai public footprint) or `Inspectra CXR` (pixel AI), `ClearLoop` sits as a lightweight bilingual orchestration layer above existing infrastructure—turning fragmented Thai/English reports and AI-CXR scores into nurse-owned closed loops without requiring Day-1 HIS write APIs.
2. **Why Now (The 2025–2027 NHSO Inflection):** NHSO's rapid expansion of AI-CXR from **167 hospitals (FY2025)** to **445 hospitals (FY2026)** and **887 MOPH hospitals (FY2027, ~225M THB/yr)** ([NHSO Official Release](https://www.nhso.go.th/files/import/releases/_บริการการอ่านภาพถ่ายรังสีเอกซเรย์ทรวงอกด้วยระบบปัญญาประดิษฐ์-7กค68.pdf)) is flooding community hospitals with AI-detected chest abnormalities faster than scarce radiologists (`~1:44,000`) or manual spreadsheets can track. Building `ClearLoop` now directly converts Thailand's national AI screening investment into verified, equitable diagnostic completion.
