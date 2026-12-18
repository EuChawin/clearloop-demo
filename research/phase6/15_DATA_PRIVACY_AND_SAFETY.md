# Data Governance, Privacy, Cybersecurity & Regulatory Safety Specification: ClearLoop (Phase 6)

**Document:** `research/phase6/15_DATA_PRIVACY_AND_SAFETY.md`  
**Role:** P6-3 — Product, AI Pipeline & Privacy/Safety Architect  
**Scope:** Open Clinical Dataset Audit Matrix, Safe Student Development & Testing Protocol, RBAC & Audit Logging, and Honest Thailand PDPA / Cybersecurity Act / Thai FDA SaMD & US FDA CDS Assessment.

---

## 1. Open Clinical Dataset Audit Matrix

Because authentic Thai hospital radiology reports constitute sensitive health data under Thailand's PDPA B.E. 2562 (Section 26), ClearLoop's student MVP relies strictly on credentialed/open de-identified research benchmarks and carefully constructed synthetic Thai/bilingual data—with **explicit epistemic boundaries** on what each source can and cannot prove.

| Dataset / Corpus | Verified URL / DOI | Access Requirements & Governance | Scale & Content | What It CAN Validate | What It CANNOT Validate |
|---|---|---|---|---|---|
| **`MIMIC-IV-Note`** *(MIT-LCP / PhysioNet)* | [physionet.org/content/mimic-iv-note/](https://physionet.org/content/mimic-iv-note/) | **Credentialed Access:** Verified PhysioNet account, institutional/reference verification, completed **CITI Program "Data or Specimens Only Research"** training, and signed **PhysioNet Credentialed Health Data Use Agreement (DUA)** (forbids re-identification and unauthorized third-party redistribution/API uploads). | `2.3M+` de-identified English radiology reports (`CXR`, `CT`, `MRI`, `US`) and `331,000+` discharge summaries from Beth Israel Deaconess Medical Center. | English clinical extraction recall/F1, JSON schema reliability, long-tail incidental findings, hedged timeframe extraction, and Stage 3 verbatim span grounding stability across messy real-style English prose. | **Does NOT validate Thai-language or Thai-English code-switched performance**, Thai medical shorthand (`นัด F/U`, `ใบส่งตัว`), or MOPH community hospital reporting norms. |
| **`RadGraph` / `RadGraph2` / `RadGraph-XL`** *(Stanford AIMI / PhysioNet)* | [physionet.org/content/radgraph/](https://physionet.org/content/radgraph/) ; [RadGraph2 (doi.org/10.13026/q65y-9688)](https://doi.org/10.13026/q65y-9688) ; [RadGraph-XL (doi.org/10.13026/j8e7-pr22)](https://doi.org/10.13026/j8e7-pr22) ; [Stanford-AIMI/radgraph](https://github.com/Stanford-AIMI/radgraph) | **Credentialed Access** on PhysioNet (CITI "Data or Specimens Only Research" + PhysioNet credentialing + DUA, as reports derive from MIMIC-CXR / CheXpert clinical corpora). | Entity-relation graphs for radiology findings, anatomical locations, uncertainty (`definitely present`, `uncertain`, `definitely absent`), and (`RadGraph2`) longitudinal comparison (`new`, `stable`, `resolved`). | **Negation, epistemic hedging, anatomical site grounding, and longitudinal prior-comparison logic** (`stable` vs. `new`/`worsening` findings). | **Does NOT prove Thai-language accuracy**, cross-modality Thai CT/US phrasing, or clinical follow-up completion outcomes in Thai UCS workflows. |
| **`Open-i` IU X-Ray** *(Indiana Univ. / NLM)* | [openi.nlm.nih.gov](https://openi.nlm.nih.gov/) *(archives `NLMCXR_reports.tgz` & `NLMCXR_png.tgz`)* | **Open Access (Public De-Identified):** No CITI credentialing required for public NLM Open-i report text/XML archives (subject to NLM terms/citation: Demner-Fushman et al., *JAMIA* 2016). | `3,955` anonymized English CXR diagnostic reports (`Comparison`, `Indication`, `Findings`, `Impression`) paired with `7,470` images. | Immediate zero-barrier hackathon smoke tests on Stage 0–3 extraction, whitespace/section normalization, and verbatim quote/span verification on English CXR text (ignoring pixel files in Use Case A). | **Does NOT prove Thai-language performance**, non-CXR modalities (CT/MRI/US), or complex tertiary multi-lesion reporting. |
| **`INSPECT`** *(Stanford Shah Lab)* | [som-shahlab.github.io/inspect-website/](https://som-shahlab.github.io/inspect-website/) ; [Redivis (doi:10.57761/ak51-d519)](https://redivis.com/datasets/ak51-d519) ; [INSPECT_public](https://github.com/som-shahlab/INSPECT_public) | **Restricted / Academic DUA:** Structured OMOP EHR data on Stanford Redivis requires verified academic, government, or research-lab email affiliation and signed DUA; CTPA volumes/impressions via Stanford AIMI repository. | Longitudinal CT pulmonary angiogram (CTPA) radiology impressions linked to structured EHR timelines and clinical outcomes. | **Follow-up urgency tiering logic** and longitudinal outcome correlation on English CTPA impressions via deterministic protocol rules. | **Does NOT prove Thai-language performance**, non-CTPA general incidentaloma coverage, or Thailand referral-system compliance. |
| **Synthetic Thai & Bilingual Reports (`ClearLoop-TH-Synth`)** | Internal Project Synthetic Corpus *(built inside `ClearLoop` test fixtures; zero real patient origin)* | **100% Open / Synthetic (Zero PHI):** Authored from scratch using synthetic templates, mock pseudo-IDs (`PT-SYNTH-*`), and Thai clinician-advised phrasing patterns; never derived from real hospital charts. | Curated benchmark covering pure Thai, English, and Thai-English code-switched CXR/CT/US reports (negation, hedging, stable priors, explicit vs. missing timeframes, addenda/duplicates, and adversarial PHI-guard test cases). | **Bilingual pipeline engineering correctness**: Thai Unicode/span indexing, code-switched JSON extraction, abstention triggers, duplicate detection, and deterministic protocol rules end-to-end. | **Does NOT prove real-world clinical sensitivity/specificity** across live Thai hospital radiologists (`HOSxP` free-text variability, local typos, or unseen disease prevalence). |

> **Explicit Epistemic Disclosure:** **English open clinical datasets (`MIMIC-IV-Note`, `RadGraph`, `RadGraph2`, `RadGraph-XL`, `Open-i`, `INSPECT`) do NOT prove Thai-language or Thai-English code-switched NLP performance.** Any claim of Thai-language extraction accuracy must be grounded exclusively in clinician-verified Thai/bilingual evaluations and, later, DPO/IRB-approved silent hospital validation.

---

## 2. Safe Student Development & Testing Protocol

### 2.1 Hard Prohibitions for Student Team Execution
1. **Zero Real PHI in Student / Dev Environments:** Students and contributors must **never** store, import, paste, screenshot, or commit real patient reports, hospital numbers (`HN`), Thai National IDs (`เลขประจำตัวประชาชน`), phone numbers, or clinical scans onto personal laptops, Google Drive, GitHub, or hackathon demo servers.
2. **Zero Uploads of Real Reports (or Credentialed DUA Data) to Public LLM APIs:**
   - Sending real hospital reports to public third-party LLM APIs violates Thailand PDPA and hospital governance.
   - Sending **credentialed PhysioNet (`MIMIC-IV-Note`, `RadGraph`) or Redivis (`INSPECT`) text** to third-party commercial LLM APIs is **also prohibited** unless explicitly permitted under a signed DUA/zero-data-retention institutional agreement—run local open-weight models (`Ollama` / `vLLM`) on `MIMIC`/`RadGraph`!
   - Commercial cloud LLM APIs may only be called as benchmark comparators on **100% synthetic (`ClearLoop-TH-Synth`) or open public (`Open-i`) text**.
3. **Zero Live HIS Integration:** The student MVP operates strictly via local/sandboxed file or JSON batch import (`CSV`, `JSON`, synthetic `HL7 ORU` text payloads) with **zero network connections or write hooks** into `HOSxP`, `JHCIS`, `SSB`, `TrakCare`, `MOPH Refer`, or `MOPH Imaging Hub`.

### 2.2 Clean Architectural Separation: `Synthetic Dev Mode` vs. `Hospital / Local-Only Inference Mode`

ClearLoop enforces environment isolation via an explicit runtime configuration flag (`CLEARLOOP_ENV_MODE=synthetic_dev | hospital_local`):

| Architectural Layer | `synthetic_dev` Mode *(Student / Hackathon Build)* | `hospital_local` Mode *(Future Approved Clinical Pilot)* |
|---|---|---|
| **UI & API Branding** | Persistent non-dismissible banner: **`SYNTHETIC / DEMO MODE — NO REAL PATIENT DATA`**. | Hospital site identifier + DPO approval reference ID; synthetic test fixtures disabled. |
| **Stage 0 PHI Guard** | **Hard Quarantine Block:** Any regex match for Thai 13-digit CID, Thai phone, or real identifier header blocks execution immediately (`QUARANTINED_PHI_WARNING`). | **Pseudonymization Vault:** Strips direct identifiers into ephemeral `patient_pseudo_id` before NLP inference; re-links only inside RBAC-protected coordinator UI. |
| **LLM Inference Endpoint** | Local `Ollama` / `vLLM` (default); optional external benchmark API allowed **only** when `ALLOW_SYNTHETIC_BENCHMARK_API=true` AND payload is tagged `origin=synthetic_or_open_public`. | **Strict Network Egress Block:** External LLM URLs fail startup validation (`fail-closed`); allows **only** `localhost` / LAN `vLLM` / sovereign Thai-region VPC inside hospital security perimeter. |
| **Database & Storage** | Ephemeral/local SQLite or encrypted Postgres seeded with synthetic fixtures (`PT-SYNTH-*`). | AES-256 encrypted PostgreSQL + TLS 1.3 transport; hospital-managed keys; automated retention purge schedule. |
| **Application Logging** | Redacts `report_text` from stdout/application logs; logs metadata and span hashes only. | Zero raw report text or PII in stdout/APM/crash logs; immutable append-only audit store only. |

### 2.3 Role-Based Access Control (RBAC) & Immutable Audit Logging

#### RBAC Matrix (Least-Privilege Enforcement)
| Resource / Action | `NURSE_COORDINATOR` | `CLINICIAN_REVIEWER` | `PROTOCOL_ADMIN` | `PRIVACY_AUDITOR` |
|---|---|---|---|---|
| Import synthetic / approved report batches | Allow | Deny | Deny | Deny |
| View full report text & highlighted spans | Allow (assigned unit) | Allow (escalated/own cases) | Deny (metadata only) | Deny (metadata/hashes only) |
| Verify / Correct / Reject AI extractions | Allow | Allow | Deny | Deny |
| Resolve Duplicate Warnings | Allow | Allow | Deny | Deny |
| Update Case Follow-Up Status + Reason Code | Allow | Allow (clinical cancel) | Deny | Deny |
| Edit & Publish `protocol_rules.yaml` | Deny | Deny | Allow (dual-logged) | Deny |
| View / Export Immutable Audit Log | Read own actions | Read own actions | Read rule changes | **Full Read-Only** |
| Modify or Delete Audit Events | **Deny (All Roles)** | **Deny (All Roles)** | **Deny (All Roles)** | **Deny (All Roles)** |

#### Immutable Audit Logging Requirements
Every security- and safety-relevant event writes synchronously (**fail-closed**: if audit insert fails, the business state change rolls back) to an append-only `audit_events` store with DB-level `REVOKE UPDATE, DELETE`:
- **Required Fields:** `event_id` (UUIDv7), `timestamp_utc`, `actor_id`, `actor_role`, `env_mode`, `event_type` (`INGESTED`, `PHI_QUARANTINED`, `EXTRACTED`, `ABSTAINED`, `DUPLICATE_FLAGGED`, `DUPLICATE_RESOLVED`, `HUMAN_VERIFIED`, `HUMAN_CORRECTED`, `HUMAN_REJECTED`, `PROTOCOL_APPLIED`, `PROTOCOL_MISSING`, `STATUS_UPDATED`), `report_id`, `case_id`, `patient_pseudo_id`, `model_id_and_version`, `protocol_version`, `reason_code`, `quote_sha256`, and `prev_event_hash` (tamper-evident hash chain).
- **Privacy Rule:** Audit logs **never** dump full raw radiology text or real patient names into unencrypted plain-text server logs.

---

## 3. Thailand Legal, PDPA, Cybersecurity & Medical Device Governance

### 3.1 Thailand Personal Data Protection Act B.E. 2562 (2019) — PDPA
Official references: Office of the Personal Data Protection Commission ([pdpc.or.th](https://www.pdpc.or.th)) and Thai Government Law Information System ([law.go.th](https://www.law.go.th)).

1. **Section 26 (Sensitive Personal Data — Health Data):**
   - Radiology reports and clinical follow-up status constitute **Sensitive Personal Data** under Section 26, which **prohibits collection, use, or disclosure without explicit consent** unless a narrow statutory exception applies (such as preventing/suppressing danger to life/health where the individual cannot consent, or necessity for preventive medicine, medical diagnosis, provision of health care, or management of health systems by/under responsibility of licensed practitioners or statutory safeguards).
   - **ClearLoop Operational Implication:** Outside synthetic dev testing, any hospital pilot requires formal **Data Controller (Hospital) DPO approval**, clear patient privacy notices covering care-coordination tracking, and—if any future patient/VHV (`อสม.`) outreach is added post-MVP—explicit documented consent and strict minimum-necessary field disclosure.
2. **Sections 28–29 (Cross-Border Data Transfers):**
   - Section 28 restricts transferring personal data outside Thailand unless the destination country/organization has adequate data protection standards prescribed by the PDPC, or falls under specific statutory exemptions/safeguards (e.g., Binding Corporate Rules, Standard Contractual Clauses, or explicit informed consent after informing the data subject of inadequate destination standards).
   - **ClearLoop Operational Implication:** Real Thai hospital reports **must never** be routed to foreign commercial LLM APIs. Clinical inference must remain **on-premise within the hospital or inside a PDPA-compliant Thai-region VPC**.
3. **Data Minimization & Retention:**
   - Ingest only report text, `patient_pseudo_id`, `study_date`, and `modality` needed for follow-up tracking—never national IDs, addresses, or unrelated clinical encounters.
   - Define hospital-configurable retention/archival windows (e.g., active tracking until loop closure + statutory medical-record retention alignment, with automatic purge of transient raw-text LLM buffers immediately after extraction).

### 3.2 Thailand Cybersecurity Act B.E. 2562 (2019) — Section 49 & NCSA CII Standards
- Under **Section 49 of the Cybersecurity Act B.E. 2562**, **Public Health** is designated as one of Thailand's eight **Critical Information Infrastructure (CII)** sectors regulated by the **National Cyber Security Agency (NCSA)**.
- **Hospital Deployment Requirements:** Any software interfacing with public/private hospital infrastructure must align with NCSA minimum cybersecurity baselines: TLS 1.3 in transit, AES-256 encryption at rest, strict RBAC and MFA for staff, zero inbound ports into hospital HIS networks, annual cybersecurity risk assessment/audits, and formal cyber-incident reporting workflows coordinated with the hospital IT/CII officer.

### 3.3 Honest Thai FDA SaMD & US FDA CDS Regulatory Assessment

> **Critical Regulatory Stance — NO "Text-Only" Exemption Claim:**  
> **ClearLoop explicitly does NOT claim exemption from Thai FDA Software as a Medical Device (SaMD) regulation or legal liability merely because the MVP processes radiology report text rather than DICOM pixels.**

1. **Thai FDA SaMD Framework (Medical Device Act B.E. 2551 & Amendment No. 2 B.E. 2562):**
   - Reference: Thai FDA Medical Device Control Division — SaMD Risk Classification ([medical.fda.moph.go.th/samd-head/riskclass_samd/](https://medical.fda.moph.go.th/samd-head/riskclass_samd/)).
   - Under IMDRF-aligned Thai FDA criteria, software classification depends on **intended medical purpose**, **significance of the healthcare situation** (non-serious, serious, critical), and **information role** (informing clinical management, driving clinical management, or diagnosing/treating).
   - **Why Text-Only Does Not Automatically Exempt ClearLoop:** Even without touching DICOM pixels, software that parses clinical findings, assigns urgency categories, or drives timely diagnostic follow-up for serious conditions (lung malignancy, tuberculosis) can still be evaluated as SaMD depending on intended-use claims, level of automation, and clinical impact.
   - **Required Pre-Deployment Path:** Before any real clinical deployment or hospital pilot beyond retrospective IRB-approved non-interventional research, ClearLoop **must** undergo **formal Thai FDA regulatory classification review and pre-submission consultation** (and, if classified as SaMD Class I–IV, complete version-locked ASEAN CSDT registration through a licensed Thai establishment).

2. **US FDA Section 520(o)(1)(E) Non-Device CDS Criteria (21st Century Cures Act):**
   - Reference: US FDA Guidance — *Clinical Decision Support Software* ([fda.gov/.../clinical-decision-support-software](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-software)).
   - Software qualifies as **Non-Device CDS** in the US **only if it meets ALL FOUR statutory criteria simultaneously**:
     1. *Not* intended to acquire, process, or analyze a medical image or signal from an IVD/signal acquisition system (ClearLoop MVP avoids pixel/signal ingestion).
     2. Intended only to display, analyze, or print medical information about a patient or clinical guidelines.
     3. Intended to support or provide recommendations to a **Healthcare Professional (HCP)**—never direct patient/caregiver clinical directives.
     4. Enables the HCP to **independently review the basis** for every recommendation (which ClearLoop enforces via mandatory verbatim quote spans + deterministic protocol rule IDs—though time-critical directive overrides or opaque scoring would fail Criterion 4).
   - **Honest Boundary:** Meeting US FDA Non-Device CDS design principles is good engineering hygiene (transparency, HCP-only review, no black-box risk scores), **but US FDA CDS criteria do not legally bind the Thai FDA**. Formal Thailand legal/regulatory verification remains mandatory prior to live clinical use.
