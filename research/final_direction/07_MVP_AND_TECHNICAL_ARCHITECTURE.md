# MVP Specification & Technical Architecture: ClearLoop

**Document:** `research/final_direction/07_MVP_AND_TECHNICAL_ARCHITECTURE.md`  
**Role:** F6 — MVP, Architecture & Adoption Strategist (Final Research Mission, Harvard HSIL Hackathon 2027)  
**Product Name:** **`ClearLoop`** (*Closed-Loop Follow-Up of Actionable Radiology & NHSO AI-CXR Findings*)  
**Scope:** Prompt **Section 10 Part C (The MVP)** — enforcing all 5 `F4` Red-Team design commitments from [`05_OPPORTUNITY_SCREENING_AND_DECISION.md`](file:///c:/Users/annon/Desktop/CareFlow/research/final_direction/05_OPPORTUNITY_SCREENING_AND_DECISION.md) and [`06_FINAL_PROBLEM_AND_SOLUTION.md`](file:///c:/Users/annon/Desktop/CareFlow/research/final_direction/06_FINAL_PROBLEM_AND_SOLUTION.md).

> **Epistemic Tagging Legend:**
> - `[Verified Research / Official Data]` — Directly observed in peer-reviewed studies, official ministry/agency releases (`NHSO`, `MOPH`, `Thai FDA`, `US FDA`, `NCSA`, `PDPC`), dataset publications (`MIMIC-IV-Note`, `RadGraph-XL`, `INSPECT`, `Open-i`), or verified model cards.
> - `[Competitor / Market Fact]` — Directly verified capabilities or deployments of existing Thai/global systems (`Inspectra CXR`, `MOPH Imaging Hub`, `MOPH Refer`, `HOSxP`, `NTIP`).
> - `[Analytical Inference]` — Architectural, safety, or workflow design derived directly from verified constraints and `F4` Red-Team commitments.
> - `[Assumption]` — Explicit engineering target, latency estimate, or operational parameter requiring primary clinician or pilot validation.

---

## 1. Core MVP Scope & Explicit v1 Exclusions

`[Analytical Inference]` The `ClearLoop` MVP is engineered around one non-negotiable constraint: **zero Day-1 hospital HIS write-access prerequisite** (`04`, `05`, `06`). Every component works end-to-end in a controlled test environment on CSV/HL7/text batch exports and open/synthetic benchmarks, while enforcing all five `F4` Red-Team safety commitments.

### 1.1 Five Core MVP Capabilities (In-Scope for v1)

| # | Core Module | Exact MVP Functionality | `F4` Red-Team Commitment Enforced |
|:-:|:---|:---|:---|
| **1** | **Bilingual Thai/English Radiology & AI-CXR Batch Ingester** | Accepts scheduled or manual drops of completed radiology text reports (`CSV`, `JSON`, or `HL7 v2 ORU^R01 / MDM^T02` text payloads) alongside structured `Inspectra CXR`-style screening export flags (`finding_label`, `probability_score`, `study_date`, `hn_pseudonym`). Performs zero HIS database writes and zero raw pixel ingestion. | **Commitment #3 & #4:** Zero Day-1 HIS write APIs; zero raw DICOM pixel processing. |
| **2** | **Constrained NLP/LLM Recommendation & Uncertainty Extractor** | Two-stage text pipeline extracts structured metadata (`finding_category`, `anatomical_site`, `polarity_negation`, `epistemic_hedging`, `prior_stability`, `recommended_action`, `timeframe_days`, `ai_cxr_discordance`) under strict JSON schema validation—requiring **100% verbatim sentence quotes + character offsets** from the source report. | **Commitment #4:** Mandatory verbatim provenance (`US FDA Section 520(o)(1)(E)` Criterion 4) & zero diagnostic overrides. |
| **3** | **Deterministic 3-Tier Urgency & Persistence Classifier** | Pure rule engine (zero black-box ML risk scoring) maps extracted metadata + longitudinal prior checks into **Tier 1 (7-day urgent SLA)**, **Tier 2 (30/90-day surveillance SLA)**, or **Tier 3 (Routine/low-specificity check-up noise — suppressed)**. Tier 3 flags escalate *only* if recurrent across consecutive exams. | **Commitment #2:** Eliminates low-specificity routine check-up AI-CXR false-positive floods (`tci-thaijo.org`). |
| **4** | **Named Nurse Coordinator Worklist & Loop Reconciliation Engine** | Role-based queue (`Open → Ordered → Referred → Completed / Overdue / Clinically Dismissed`) owned by **Quality/Referral Nurse Coordinators (`ศูนย์ประสานงานส่งต่อ`) and TB/NCD Clinic Nurses**. Closes loops via **(a)** periodic CSV/HL7 follow-up order/visit reconciliation (`HOSxP` CT/sputum/OPD exports, `MOPH Refer`, `NTIP` batch exports) and **(b)** **1-click manual check-off** with structured reason codes and immutable audit logs. | **Commitment #1 & #3:** Stops GP EHR pop-up fatigue; closes loops pragmatically without live HIS write hooks. |
| **5** | **Consented Bilingual Thai / VHV (`อสม.`) Outreach Template Generator** | Deterministic SLA clock (`T-7d`, `Due Date`, `T+7d Overdue`) generates **(a)** hospital-consented Thai `LINE OA` / SMS reminder drafts for patients and **(b)** **minimum-necessary** VHV (`อสม.`) / referral-center navigation cards (contact info, appointment clinic/date, transport/wage barrier flag—*never* raw radiology text or cancer/TB labels) when reminders go unconfirmed or rural flags are set. | **Commitment #5 & #4:** Addresses rural bus-fare/wage barriers via `อสม.` while protecting sensitive health data (`PDPA Section 26`). |

### 1.2 Explicit v1 Exclusions (What `ClearLoop` Intentionally Does NOT Do)

| Excluded Feature | Why It Is Strictly Excluded in v1 (`[Verified Research / Official Data]` / `[Analytical Inference]`) |
|---|---|
| **1. Raw DICOM Pixel Viewing or Re-Interpretation** | `Inspectra CXR` already holds Thai FDA SaMD clearance for pixel detection (`perceptra.tech`); analyzing pixels triggers **Thai FDA Class 2/3 SaMD** licensing ([Thai FDA SaMD Risk Classification](https://medical.fda.moph.go.th/samd-head/riskclass_samd/)) and fails **US FDA Section 520(o)(1)(E)** Criterion 1 ([FDA CDS Guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-software)). |
| **2. Real-Time GP EHR Pop-Up / In-Basket Alerts** | `F4` proved GP pop-ups suffer **diffused accountability ("someone else's job")** and severe alert fatigue (`epicshare.org`, `azra-ai.com`). GPs receive *only* a batched weekly exception digest of unresolved/disputed Tier 1 cases. |
| **3. Autonomous Test Ordering or Diagnostic Overrides** | `ClearLoop` never writes orders into `HOSxP`, never alters radiologist text, and never invents a diagnosis or prognosis not stated in the report or screening score. |
| **4. Unconsented Direct Patient LINE Spamming / Consumer Chat Sync** | Using informal consumer LINE groups exposes HN/scans in violation of **PDPA Section 26** (`03`); v1 generates consented, minimum-necessary templates routed through hospital-approved channels or `อสม.` desks only after patient consent verification. |
| **5. Foreign Public LLM API Calls on Real Patient PHI** | Sending identifiable Thai hospital reports to US/foreign commercial LLM endpoints violates **PDPA Section 28** cross-border transfer rules and **NCSA Cybersecurity Act B.E. 2562 Section 49** Critical Information Infrastructure (CII) public-health governance. |

---

## 2. End-to-End User Journey

`[Analytical Inference]` Below is the concrete daily operational workflow for a community (`รพช.`) or provincial (`รพท.`) hospital running `ClearLoop` **above `HOSxP`** without HIS write integration:

1. **Step 1 — Morning Batch Export (07:30, Hospital IT / Automated Cron or 1-Click Export):**
   - A scheduled `HOSxP` read-only report query (or manual morning drop in MVP) exports the prior 24 hours of completed CXR/CT/ultrasound reports (`CSV` / `HL7 ORU`) plus the `Inspectra CXR` daily screening summary (`CSV/JSON`) into `ClearLoop`'s local/Thai-VPC dropbox.
   - The ingestion gateway strips direct non-essential identifiers from the LLM payload (`HN` is pseudonymized to an internal `case_token` before NLP inference and re-linked strictly inside the RBAC-gated coordinator database).
2. **Step 2 — Automated NLP Extraction & 3-Tier Noise Suppression (07:31–07:33):**
   - `ClearLoop` parses 120 daily scans (e.g., 100 routine check-up CXRs + 20 ED/OPD CT/CXR studies).
   - **Noise Filtering:** 104 normal or benign/stable reports (e.g., *"no active pulmonary infiltrate"*, *"stable calcified granuloma since 2023"*, or isolated low-confidence check-up AI-CXR opacity flag with negative clinical note) are logged as **Tier 3 (Suppressed)**—keeping them out of the nurse's active queue unless persistent on a future visit.
   - **Actionable Queueing:** 16 genuine action items route to the **TB/NCD Clinic Nurse** or **Referral/Quality Nurse Coordinator** worklist (e.g., 3 **Tier 1** urgent mass/presumptive TB flags; 13 **Tier 2** pulmonary nodules or *"recommend 3-month repeat LDCT"* instructions).
3. **Step 3 — Nurse Coordinator Morning Triage (08:30–08:45, `<= 15 min` target `[Assumption]`):**
   - Nurse Coordinator (`พยาบาลประสานงานส่งต่อ`) opens the `ClearLoop` worklist sorted by **Tier & SLA Due Date**.
   - For each ticket, the coordinator sees **the highlighted verbatim sentence** from the radiologist/AI-CXR report (zero black-box summaries), clicks **`Confirm & Assign SLA`** (or **`Clinically Dismiss`** if already addressed in OPD notes, selecting a structured reason code), and checks whether an order already exists.
4. **Step 4 — Follow-Up Order Reconciliation & Patient/VHV Navigation (Day 1 to Day 90):**
   - **Periodic CSV Reconciliation:** Every night (or weekly), `HOSxP` follow-up order exports (`CT chest`, `Sputum AFB/GeneXpert`, `OPD Pulmo/Surgery visit`) and `MOPH Refer` / `NTIP` status CSVs are dropped into `ClearLoop`. Matching `HN + modality window` automatically transitions tickets from `Open` → `Ordered` → `Completed — Loop Closed`.
   - **1-Click Manual Check-Off:** When a patient completes CT externally (e.g., at a regional `รพศ.` hospital) or presents a referral slip, the coordinator clicks **`Mark Completed`** (recording date & facility) to close the loop.
   - **Overdue & Rural Navigation Escalation:** If a Tier 1 case remains `Open` at `T+7d` (or Tier 2 approaches `Due Date - 7d`), the deterministic SLA engine triggers: (a) a **consented Thai LINE OA / SMS reminder** to the patient, and (b) if unconfirmed or flagged as rural/elderly/transport-constrained, a **minimum-necessary `อสม.` / Referral-Center outreach task** so a local Village Health Volunteer or social desk helps arrange transport/rescheduling around agricultural work shifts.
5. **Step 5 — Weekly GP / Radiologist Exception Digest (Fridays, 16:00):**
   - Only unresolved or clinically disputed Tier 1 exceptions (`<= 5%` of volume `[Assumption]`) appear in a **single weekly summary table** for the ordering GP or head radiologist—preserving acute clinic flow and eliminating pop-up fatigue.

---

## 3. Technical Architecture (Above-the-HIS, Non-SaMD Stack)

`[Analytical Inference]` The architecture enforces strict separation between **probabilistic text extraction** (AI-scoped solely to structured metadata + verbatim quotes) and **deterministic clinical workflow state** (tiering rules, SLA clocks, CSV reconciliation, RBAC, and outreach gating).

```mermaid
flowchart TD
    subgraph HOSP["Hospital Boundary (Zero HIS Write-Access Required)"]
        HIS["HOSxP / SSB / TrakCare Reports (CSV / HL7 ORU)"]
        AICXR["NHSO AI-CXR Flags (Inspectra CXR CSV / JSON)"]
        RECON["Follow-Up Order & Visit Exports (HOSxP / MOPH Refer / NTIP CSV)"]
    end

    subgraph INGEST["1. Ingestion & PDPA Privacy Gateway"]
        PARSE["Schema Validator & Thai/EN Normalizer"]
        PSEUDO["PHI Pseudonymizer (HN -> Ephemeral Token Vault)"]
    end

    subgraph NLP["2. Two-Stage Bilingual NLP Pipeline (Thai VPC / Local Only)"]
        STAGE1["Stage 1: Fast Pre-Filter (Thai/EN Regex + BioClinical-ModernBERT / Encoder)"]
        STAGE2["Stage 2: Constrained Local LLM Extractor (Typhoon-2 / Qwen2.5-7B-14B JSON Schema)"]
        GROUND["Mandatory Verbatim Span & Offset Verifier (Rejects Unquoted Claims)"]
    end

    subgraph ENGINE["3. 100% Deterministic Rule, SLA & Reconciliation Engine"]
        TIER["3-Tier Severity & Prior-Persistence Classifier (Tier 1 / 2 / 3 Suppress)"]
        MATCH["Order & Visit CSV Reconciler (HN + Modality + Window Match)"]
        SLA["SLA Countdown State Machine (Open / Ordered / Referred / Overdue / Closed)"]
    end

    subgraph UI["4. Role-Based Operations & Consented Outreach"]
        COORD["Nurse Coordinator & TB/NCD Queue UI (1-Click Check-Off + Verbatim Quote)"]
        DIGEST["Weekly GP / Radiologist Exception Digest (No Pop-Up Alerts)"]
        VHV["Consented LINE OA / SMS & Min-Necessary VHV (อสม.) Outreach Generator"]
        AUDIT["Immutable PDPA Audit Log (RBAC, Consent State, Timestamps)"]
    end

    HIS --> PARSE
    AICXR --> PARSE
    PARSE --> PSEUDO
    PSEUDO --> STAGE1
    STAGE1 -->|"Candidate Findings & Hedged Text"| STAGE2
    STAGE1 -->|"Clean Normal / Explicit Negation Fast-Path"| TIER
    STAGE2 --> GROUND
    GROUND -->|"Verified JSON + Verbatim Offsets"| TIER
    TIER -->|"Tier 3 Benign/Stable (Logged, Suppressed)"| AUDIT
    TIER -->|"Tier 1 & Tier 2 Actionable Cases"| SLA
    RECON --> MATCH
    MATCH --> SLA
    SLA --> COORD
    SLA -->|"Weekly Unresolved Tier 1 Only"| DIGEST
    SLA -->|"Overdue + Consent Verified"| VHV
    COORD -->|"1-Click Closure / Dismissal"| SLA
    COORD --> AUDIT
    VHV --> AUDIT
```

### Key Architectural Guarantees (`[Analytical Inference]`)
1. **Fail-Safe Grounding Gate (`GROUND`):** Any LLM output whose `verbatim_quote` does not match an exact substring (verified via character start/end offsets) in the original report is **rejected automatically**, triggering fallback escalation to manual nurse review rather than displaying a hallucinated summary.
2. **Stage-1 Fast-Path + High-Recall Fallback:** Routine unambiguous negatives (e.g., structured `"Normal chest X-ray"` templates with AI-CXR all-clear) resolve rapidly, while *any* hedged cue (`"cannot rule out"`, `"อาจเป็น"`, `"suspect"`, `"recommend"`, `"ติดตาม"`, `"repeat"`) or discordant AI-CXR flag (`score >= threshold`) routes unconditionally to Stage 2 extraction.
3. **Prior-Persistence Longitudinal Memory:** Stored pseudonymized case vectors/summaries compare current study findings against prior imported reports for the same `case_token`, allowing the deterministic classifier to suppress *stable* calcified granulomas (Tier 3) while escalating *persistent or new* nodules across visits (Tier 2).

---

## 4. Data Requirements & Open / Synthetic Datasets for Student Build

`[Verified Research / Official Data]` Because authentic Thai hospital radiology notes are protected under PDPA Section 26, `ClearLoop` uses a **two-track validation dataset strategy** requiring zero live hospital PHI during hackathon and pre-pilot development:

### 4.1 Verified Open Clinical Benchmarks (English & Multimodal Ground Truth)

| Dataset | Scale & Content | Exact Role in `ClearLoop` Build & Eval | Verified URL |
|---|---|---|---|
| **`MIMIC-IV-Note`** *(PhysioNet)* | `2.3M+` de-identified radiology reports (CXR, CT, MRI, US) paired with discharge summaries. | Primary benchmark for long-tail incidental finding extraction, hedged timeframe parsing, and Tier 1/2/3 classification. | [physionet.org/content/mimic-iv-note/](https://physionet.org/content/mimic-iv-note/) |
| **`RadGraph` / `RadGraph2` / `RadGraph-XL`** | Entity-relation graphs across radiology reports, including **`RadGraph2`** longitudinal comparison across prior studies (`new` vs. `stable` vs. `resolved`). | Directly benchmarks **negation, uncertainty (`uncertain` vs. `definitely present`), anatomical grounding, and prior-stability Tier 3 suppression**. | [physionet.org/content/radgraph/](https://physionet.org/content/radgraph/) ; [RadGraph2 (doi.org/10.13026/q65y-9688)](https://doi.org/10.13026/q65y-9688) ; [RadGraph-XL (doi.org/10.13026/j8e7-pr22)](https://doi.org/10.13026/j8e7-pr22) ; [Stanford-AIMI/radgraph](https://github.com/Stanford-AIMI/radgraph) |
| **`INSPECT`** *(Stanford Shah Lab)* | Longitudinal CT pulmonary angiogram (CTPA) impressions linked to structured EHR outcomes. | Validates downstream follow-up urgency stratification and clinical outcome linkage. | [som-shahlab.github.io/inspect-website/](https://som-shahlab.github.io/inspect-website/) ; [Redivis](https://redivis.com/datasets/ak51-d519) |
| **`Open-i IU X-Ray` & `MIMIC-CXR`** | Public chest X-ray reports (`Findings` + `Impression`) & structured abnormality labels. | Simulates CXR report inputs paired with synthetic `Inspectra CXR`-style abnormality probability flags. | [openi.nlm.nih.gov](https://openi.nlm.nih.gov/) ; [physionet.org/content/mimic-cxr/](https://physionet.org/content/mimic-cxr/) |
| **AIF Benchmark Literature** | Published radiology incidental-finding LLM extraction protocols & precision/recall baselines. | Reference prompt schemas and error-taxonomy benchmarks for actionable pulmonary/incidental findings. | [Frontiers in Medicine 2025](https://www.frontiersin.org/articles/10.3389/fmed.2025.1702082/full) ; [PMC9234857](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9234857/) |

### 4.2 Synthetic Bilingual Thai/English & `Inspectra CXR`-Style Mock Export Schema

`[Analytical Inference]` To test Thailand-specific code-switching (`Thai clinical context + English anatomical/radiological terms`, e.g., *"ไอเรื้อรัง 3 wks; CXR: RUL nodule 7 mm, cannot r/o TB/CA lung, แนะนำ repeat CT chest 3 mo"*), the student build generates a **100% synthetic bilingual benchmark (`ClearLoop-TH-Synth`, 200+ curated cases)** plus mock `HOSxP` and `Inspectra CXR` CSV export templates:

```csv
study_id,patient_token,visit_date,clinic_origin,modality,report_text_bilingual,ai_cxr_top_flag,ai_cxr_score,prior_study_ref
STH-001,PT-88412,2026-11-02,OPD_Checkup,CXR,"AP/PA chest: No active pulmonary infiltrate. Calcified granuloma at LLL, unchanged since 2024.",Lung_Nodule,0.28,STH-2024-119
STH-002,PT-88419,2026-11-02,ED,CT_Chest,"Findings: 8 mm solid nodule in RUL, cannot rule out early primary neoplasm. Recommend 3-month follow-up LDCT chest. (แพทย์ ER นัดติดตาม)",N/A,N/A,NONE
STH-003,PT-88425,2026-11-02,OPD_Med,CXR,"Reticulonodular opacity at RUL; clinical correlation for pulmonary TB advised. (ไม่มีประวัติไข้ในใบส่งตรวจ)",Tuberculosis,0.89,NONE
```

And a matching **Follow-Up Order Reconciliation CSV** (`hosxp_orders_export.csv` / `moph_refer_export.csv`):

```csv
order_id,patient_token,order_date,order_type,order_status,target_facility
ORD-9012,PT-88425,2026-11-04,Sputum_GeneXpert_MTB,Completed,RPH_Community_Hospital
ORD-9015,PT-88419,2026-11-05,LDCT_Chest,Scheduled_2027_02_01,Provincial_Hospital_MOPH_Refer
```

---

## 5. Suggested AI Models & Services

`[Verified Research / Official Data]` + `[Analytical Inference]` Model selection follows two strict deployment rules: **(1) production/hospital data must never touch foreign public LLM APIs**, and **(2) models must support Thai-English clinical code-switching and constrained JSON schema output**.

| Pipeline Role | Recommended Open-Weight / Local Stack (Hospital / Thai-VPC) | Hackathon Demo / Synthetic Benchmark Option | Why This Choice (`[Verified Research / Official Data]` / `[Analytical Inference]`) |
|---|---|---|---|
| **Stage 1: Clinical Encoder / Fast Pre-Filter & Span Classifier** | **`BioClinical-ModernBERT-base` / `-large`** (`150M` / `396M` params, long-context clinical encoder) ([arXiv:2506.10896](https://arxiv.org/abs/2506.10896); [HF Base](https://huggingface.co/thomas-sounack/BioClinical-ModernBERT-base); [HF Large](https://huggingface.co/thomas-sounack/BioClinical-ModernBERT-large)) + lightweight Thai/EN regex cue detector. | Same (`BioClinical-ModernBERT` runs on single consumer GPU / CPU batch in milliseconds). | Long-context (`8192` token) biomedical encoder excels at rapid English radiology report triage and uncertainty/negation screening with tiny compute footprint. |
| **Stage 2: Bilingual Thai/English Structured Extractor (Constrained JSON)** | **`scb10x/typhoon2-qwen2.5-7b-instruct`** ([Hugging Face](https://huggingface.co/scb10x/typhoon2-qwen2.5-7b-instruct)) or **`Qwen/Qwen2.5-7B-Instruct` / `14B-Instruct`** ([HF 7B](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct); [HF 14B](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct)) served via `vLLM` / `Ollama` (GGUF/AWQ) inside **Thai-region VPC or hospital on-prem GPU**, with JSON grammar constraint (`Outlines` / `vLLM guided_json`). | For **100% synthetic/de-identified open benchmarks only** (`MIMIC-IV-Note`, `Open-i`, synthetic Thai cases): quantized local `Qwen2.5-7B` / `Typhoon-2` or cloud Thai-region inference endpoints with zero-retention enabled. | `Typhoon 2` (`scb10x`) + `Qwen2.5` provide native Thai-English bilingual fluency and reliable structured JSON generation (`128K` context) while fitting on a single `16–24 GB` VRAM server (quantized) inside Thai hospital/regional infrastructure. |
| **Fallback / Academic Thai Medical Benchmark Reference** | **NECTEC `Pathumma`** / **`typhoon-si-med`** research previews (`03`, `04`) for sovereign Thai clinical terminology calibration. | Used as optional Thai-language ablation baseline during offline evaluation. | Grounds Thai medical abbreviation understanding (e.g., `F/U`, `R/O`, `CXR`, `วัณโรค`, `นัดติดตาม`). |

### Mandatory Constrained Output Schema (`[Analytical Inference]`)
```json
{
  "finding_present": true,
  "finding_category": "pulmonary_nodule | lung_mass | presumptive_tb | pleural_effusion | other_actionable | normal_or_benign",
  "anatomical_site": "RUL",
  "certainty": "definite | hedged_uncertain | negated",
  "prior_comparison": "new | worsening | stable | not_mentioned",
  "recommended_action": "Repeat LDCT chest",
  "recommended_timeframe_days": 90,
  "ai_cxr_discordance_flag": false,
  "verbatim_quote": "8 mm solid nodule in RUL, cannot rule out early primary neoplasm. Recommend 3-month follow-up LDCT chest.",
  "quote_char_start": 10,
  "quote_char_end": 118
}
```
*Deterministic post-check:* If `quote_char_start`/`end` does not reconstruct `verbatim_quote` byte-for-byte from the input report, the record is quarantined to `Needs Manual Review`—preventing fabricated quotes from reaching any clinician.

---

## 6. Safety, PDPA B.E. 2562, NCSA CII & Thai FDA Non-SaMD Safeguards

| Regulatory / Legal Framework | Verified Requirement (`[Verified Research / Official Data]`) | Concrete `ClearLoop` Architectural Safeguard (`[Analytical Inference]`) |
|---|---|---|
| **Thai FDA SaMD** (*Medical Device Act B.E. 2551 & Amendment No. 2 B.E. 2562*) | Software analyzing medical images/signals or diagnosing/prescribing triggers Class 1–4 SaMD registration ([medical.fda.moph.go.th/samd-head/riskclass_samd/](https://medical.fda.moph.go.th/samd-head/riskclass_samd/)). | **Strict Text-Only & Tracking Boundary:** Zero DICOM pixel ingestion, zero diagnostic probability scoring, zero treatment selection. `ClearLoop` tracks documented radiologist/AI-CXR follow-up obligations as an administrative care-coordination workflow. |
| **US FDA Non-Device CDS** (*21st Century Cures Act Section 520(o)(1)(E)*) | Must satisfy all 4 criteria simultaneously ([FDA CDS Guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-software)). | **(1)** No pixel/signal processing; **(2)** Parses written report text & structured scores; **(3)** Exclusively HCP/Nurse-Coordinator facing (patients receive only appointment logistics); **(4)** Displays **mandatory verbatim source quote** so clinicians independently verify every flag. |
| **Thailand PDPA B.E. 2562** (*Section 26 & Sections 28–29*) | Health data is **Sensitive Personal Data** requiring explicit consent or narrow public-health/medical statutory basis (Sec. 26); cross-border transfer requires adequacy/consent/SCCs (Sec. 28–29). | **(a)** Ephemeral `HN` pseudonymization before NLP inference; **(b)** Zero data leaves Thailand (on-prem / Thai-region VPC); **(c)** Patient `LINE OA`/SMS and `อสม.` outreach blocked unless `patient_outreach_consent == true`; **(d)** `อสม.` cards contain **zero diagnostic labels or images** (minimum-necessary logistics only). |
| **Thailand Cybersecurity Act B.E. 2562** (*Section 49 CII & NCSA*) | Public Health is one of 8 Critical Information Infrastructure (CII) sectors governed by NCSA cybersecurity, audit, and incident-reporting rules. | Zero external inbound ports into hospital HIS (`pull/drop CSV` only); TLS 1.3 + AES-256 at rest; strict RBAC (`Coordinator`, `TB_Nurse`, `GP_Digest`, `Admin_Audit`); immutable audit trails ready for annual NCSA/hospital DPO review. |

---

## 7. Controlled-Environment Prototype Demonstration Scenario (90-Second Live Walkthrough)

`[Analytical Inference]` Designed for the **Harvard HSIL Hackathon 2027 `3-minute pitch + 5-minute Q&A`** live prototype demonstration using **100% synthetic bilingual Thai/English reports** (inspired by `MIMIC-IV-Note` + `Inspectra CXR` outputs—zero real patient data):

- **0:00–0:20 — Batch Drop (Zero HIS Write):** User drops a 10-report synthetic daily hospital batch (`thai_cxr_ct_batch.csv` + `inspectra_flags.csv`) into `ClearLoop`.
- **0:20–0:45 — Linguistic & Noise-Suppression Proof:** Show 3 contrasting synthetic reports processed live:
  1. *Report A (Benign/Negated — Suppressed to Tier 3):* `"AP CXR: No active pulmonary infiltrate. Stable calcified granuloma LLL since 2024"` + low check-up AI-CXR score (`0.24`) → **Suppressed from Nurse Queue** (logged in audit tab, proving zero check-up alert flood).
  2. *Report B (Hedged Buried Nodule — Escalated to Tier 2, 90d SLA):* `"Findings: ...6 mm RUL nodule, cannot rule out early neoplasm; recommend 3-month repeat LDCT. (แพทย์ OPD นัดติดตาม)"` → **Extracted with highlighted verbatim quote** (`character offsets 41–128`) and `Due Date = +90d`.
  3. *Report C (Discordant AI-CXR / Presumptive TB — Escalated to Tier 1, 7d SLA):* `Inspectra CXR` TB score `0.91` + rapid OPD note `"ไอเรื้อรัง 3 wks, CXR pending formal read"` → **Tier 1 Urgent TB Clinic Queue**.
- **0:45–1:10 — Overdue SLA & Rural `อสม.` Navigation:** Toggle simulated clock forward (`+7 days`) on an unscheduled Tier 1 rural patient (`PT-88425`). Dashboard flashes `OVERDUE`, verifies `Consent = Verified`, and generates a **minimum-necessary `อสม.` outreach slip** in Thai showing clinic date, pickup window, and transport-support checkbox—with **zero diagnosis/scan leakage**.
- **1:10–1:30 — Pragmatic Loop Closure:** Drop `hosxp_orders_followup.csv` showing `Sputum_GeneXpert_MTB = Completed` for `PT-88425` (auto-reconciled to `Closed`) and click **`1-Click Mark Referred (MOPH Refer #MR-409)`** on `PT-88419`—recording user, timestamp, and closed status in the immutable PDPA audit log.
