# MVP Product Requirements Specification: ClearLoop (Phase 6 — Use Case A)

**Document:** `research/phase6/13_MVP_PRODUCT_REQUIREMENTS.md`  
**Role:** P6-3 — Product, AI Pipeline & Privacy/Safety Architect  
**Project:** ClearLoop (*Closed-Loop Radiology Follow-Up Tracking System*) — Harvard HSIL Hackathon 2027  
**Scope Lock:** **Use Case A (Initial MVP)** — Conventional signed radiology reports containing clinician-documented findings and recommended next steps.

> **Governance & Safety Framing:**
> - ClearLoop is a **human-in-the-loop care-coordination and follow-up tracking system**, not a diagnostic engine.
> - Every AI-extracted finding and recommendation **must** link to an **exact verbatim quote and character span** in the source report; if unverified, the system **must abstain** (`ABSTAINED_MANUAL_REVIEW`).
> - Priority tiers and follow-up due dates are assigned **exclusively by a deterministic protocol rules engine** after human verification—never invented by an LLM.
> - Student MVP execution uses **zero real PHI**, **zero live HIS integration**, and **zero public API uploads of real clinical reports**.

---

## 1. Initial MVP Scope Lock: Use Case A

### 1.1 Why Use Case A Is the First Build Wedge
Prior Phase 5 evidence ([`02_RESEARCH_AND_EVIDENCE_BASE.md`](file:///c:/Users/annon/Desktop/CareFlow/research/final_direction/02_RESEARCH_AND_EVIDENCE_BASE.md), [`06_FINAL_PROBLEM_AND_SOLUTION.md`](file:///c:/Users/annon/Desktop/CareFlow/research/final_direction/06_FINAL_PROBLEM_AND_SOLUTION.md)) established that **23% to over 70%** of recommended imaging follow-ups fail to close—and in ED CT pulmonary angiograms, adherence to incidental pulmonary nodule follow-up was **29% (28/96)** overall and **0% (0/12)** when documented only in the findings text rather than the summary impression (Blagev et al., *JACR* 2014). Across `1.68M+` exams at UW and Lahey, overall follow-up adherence averaged **51.9%–52.0%** (Mabotuwana et al., *AJR* 2019 / *JACR* 2018).

Rather than attempting raw pixel analysis, multi-system HIS write-back, or autonomous screening discordance triage on Day 1, the **initial ClearLoop MVP locks strictly onto Use Case A**:
- **Input:** Conventional **signed radiology text reports** (synthetic or appropriately de-identified English, Thai, or Thai-English code-switched reports) where a radiologist or interpreting clinician has already documented a clinical finding and/or recommended a follow-up next step.
- **Core Operational Owner:** Hospital **Quality / Referral Nurse Coordinators** (`ศูนย์ประสานงานส่งต่อ`) and **Clinic Follow-Up Nurses** (e.g., TB/Pulmonary/NCD clinics), avoiding GP EHR pop-up alert fatigue.
- **Deferred Beyond Initial MVP:** Use Case B (autonomous reconciliation of raw NHSO AI-CXR screening probability flags against unverified GP notes) and live hospital HIS/PACS bidirectional integration remain explicitly deferred until Use Case A achieves validated traceability and human-workflow fit.

### 1.2 Target Users & Roles in MVP
| Role | Primary Responsibility in MVP | Permissions Boundary |
|---|---|---|
| **Nurse Coordinator / Reviewer** *(Primary User)* | Imports report batches, reviews AI extractions against verbatim source spans, verifies/corrects/rejects findings, resolves duplicate warnings, and updates case closure status with reason codes. | Full read/verify/status-update on assigned tracking queue; cannot edit hospital protocol YAML rules or delete audit logs. |
| **Clinic / Ordering Physician** *(Secondary Reviewer)* | Reviews escalated `ABSTAINED_MANUAL_REVIEW` or clinically ambiguous cases when routed by the coordinator. | Read-only + clinical clarification/dismissal note; no automated pop-up interruptions. |
| **Protocol Administrator** *(Quality Lead)* | Configures and approves hospital-specific follow-up protocol rules (category, timeframe mapping, priority tier, SLA thresholds). | Manages versioned deterministic protocol rules; changes require approval logging. |
| **System / Privacy Auditor** | Inspects immutable audit trails, abstention rates, and PHI guard warnings. | Read-only access to audit and telemetry tables; no clinical edit rights. |

---

## 2. Exact 8-Step MVP Core Workflow

The MVP implements a strict, linear-with-safety-gates **8-step closed-loop workflow**:

```mermaid
flowchart TD
    S1["1. Import synthetic or de-identified radiology report"] --> S0_GUARD["PHI Sanity Guard & Duplicate Check"]
    S0_GUARD --> S2["2. AI extracts documented finding & recommended next step"]
    S2 --> S3["3. Grounding Gate verifies exact verbatim quote & char span"]
    S3 -->|"Quote missing or unverified"| ABSTAIN["ABSTAINED_MANUAL_REVIEW (Bypass auto-structuring)"]
    S3 -->|"Exact span verified"| S4["4. Human reviewer verifies, corrects, or rejects extraction"]
    ABSTAIN --> S4
    S4 -->|"Rejected / No follow-up needed"| CLOSED_NP["Closed: No Follow-Up Required (Audited)"]
    S4 -->|"Verified actionable"| S5["5. Deterministic rules engine assigns category & due-date status"]
    S5 --> S6["6. Case enters follow-up tracking dashboard"]
    S6 --> S7["7. Authorized staff manually update status with reason code"]
    S7 --> S8["8. Dashboard surfaces pending, overdue, and completed cases"]
```

### Detailed Step-by-Step Operational Definition

1. **Step 1 — Import Synthetic or Appropriately De-Identified Radiology Report**
   - Staff or automated batch runner imports one or more signed radiology reports (`CSV`, `JSON`, or plain-text `.txt` / structured `HL7 ORU` text payload in Synthetic Dev Mode) containing `report_id`, `patient_pseudo_id`, `study_date`, `modality`, and `report_text`.
   - Before any NLP runs, the **Input Normalization & PHI Sanity Screen** normalizes encoding/line breaks and checks for accidental unredacted identifiers (e.g., Thai 13-digit citizen IDs, phone numbers, unmasked names/real HN patterns in dev mode). If suspected real PHI is detected in Synthetic Dev Mode, ingestion halts or quarantines with a hard warning.
2. **Step 2 — AI Extracts Explicitly Documented Finding and Recommended Next Step**
   - The constrained bilingual extraction pipeline reads the normalized report text and outputs a strict JSON payload containing: whether an actionable finding is present, finding description/category, anatomical site, certainty/negation/hedging markers, prior-comparison status (`new`, `worsening`, `stable`, `not_mentioned`), documented recommended next step, and explicit timeframe text (if stated).
   - **Strict Negative Rule:** The model is prompted and schema-constrained *never* to invent a clinical diagnosis, assign clinical urgency, or invent a deadline not supported by the text.
3. **Step 3 — System Provides Exact Supporting Quote & Span from the Original Report**
   - Every claimed finding and follow-up recommendation must carry `verbatim_quote`, `quote_char_start`, and `quote_char_end`.
   - A **deterministic span-verification gate** confirms that slicing the original report text at `[quote_char_start:quote_char_end]` reproduces the verbatim quote exactly (with logged deterministic whitespace-alignment fallback only if exact character span is re-computed and verified on the original string).
   - If the quote is absent, ambiguous, or fails verification, the system **abstains** (`ABSTAINED_MANUAL_REVIEW`) and flags the report for direct human reading—never displaying ungrounded AI claims as verified.
4. **Step 4 — Human Reviewer Verifies / Corrects / Rejects Extracted Information**
   - The Nurse Coordinator opens the verification workbench showing the full original report on the left with **highlighted verbatim spans** and the structured AI extraction card on the right.
   - If a potential duplicate case is detected (matching `patient_pseudo_id`, modality, anatomical site/finding, and date window), a **Duplicate Warning Banner** requires explicit human choice (`Link to Existing Case`, `Create New Case`, or `Skip Duplicate`)—never silently dropping a report.
   - The reviewer executes one of three explicit actions:
     - **Verify as Extracted:** Confirms finding, recommendation, and timeframe metadata.
     - **Correct & Verify:** Edits fields (e.g., fixes timeframe or site) while linking to a selected span in the report; edits are logged as human overrides.
     - **Reject / Dismiss:** Marks as non-actionable (e.g., negated/benign/already addressed) with a mandatory structured reason code (`NEGATED_FINDING`, `STABLE_PRIOR`, `BENIGN_NO_FOLLOWUP`, `ALREADY_ADDRESSED`, `EXTRACTION_ERROR`).
5. **Step 5 — Deterministic Rules Engine Assigns Configurable Follow-Up Category and Due-Date Status Based on Approved Workflow Rules**
   - **Only after Step 4 human verification** does the case pass into the deterministic protocol rules engine (YAML/DB rule table approved by the hospital quality lead).
   - Rules match `(verified_finding_category, verified_modality, verified_prior_status, verified_timeframe_days)` against hospital-approved protocols to assign:
     - `follow_up_category` (e.g., `URGENT_SUSPECTED_MALIGNANCY_OR_TB`, `NODULE_SURVEILLANCE`, `INCIDENTAL_NON_URGENT`, `CLINICAL_CORRELATION_ONLY`)
     - `priority_tier` (`Tier 1`, `Tier 2`, `Tier 3`)
     - `due_date` (`study_date + protocol_window_days`, or verified clinician-documented interval)
     - Initial tracking status (`PENDING_ACTION`, or `CLOSED_NO_FOLLOWUP` if Tier 3 benign/stable).
   - If no approved rule matches, the engine **does not guess**; it assigns `PENDING_PROTOCOL_ASSIGNMENT` and prompts an authorized reviewer/admin to select a protocol category manually.
6. **Step 6 — Case Enters Follow-Up Tracking Dashboard**
   - Verified actionable cases appear in the role-based Coordinator Dashboard sorted by `priority_tier` and `due_date`, displaying `patient_pseudo_id`, `study_date`, `modality`, `follow_up_category`, `verbatim_quote` badge, `due_date`, and current status.
7. **Step 7 — Authorized Staff Manually Update Case Status (With Reason Codes)**
   - As coordinators confirm scheduling, external referrals, or completed tests (or clinical cancellations), authorized staff manually transition case status:
     - `PENDING_ACTION` → `ORDER_SCHEDULED` / `REFERRED_EXTERNAL` → `COMPLETED_CLOSED`
     - Or `PENDING_ACTION` / `OVERDUE` → `DISMISSED_CLOSED` / `UNABLE_TO_CONTACT_CLOSED`
   - Every transition **requires** a structured reason code (e.g., `CT_SCHEDULED_IN_HIS`, `TEST_COMPLETED_ON_SITE`, `COMPLETED_EXTERNAL_HOSPITAL`, `PATIENT_DECLINED_AFTER_COUNSELING`, `CLINICIAN_CANCELLED_NOT_INDICATED`, `LOST_TO_FOLLOWUP_AFTER_3_ATTEMPTS`), optional note, actor ID, and immutable UTC timestamp.
8. **Step 8 — Dashboard Identifies Pending, Overdue, and Completed Cases**
   - A deterministic daily clock compares `current_date` against `due_date` and SLA warning thresholds (e.g., `T - 7 days` approaching due):
     - **Pending:** `PENDING_ACTION`, `ORDER_SCHEDULED`, or `REFERRED_EXTERNAL` where `current_date <= due_date` (sub-badged `APPROACHING_DUE` within warning window).
     - **Overdue:** Any non-closed case where `current_date > due_date`, surfaced prominently in the **Overdue Queue** with days overdue (`+N days`).
     - **Completed:** `COMPLETED_CLOSED` or `DISMISSED_CLOSED` with closure reason code and cycle-time audit metrics (days from report to closure).

---

## 3. Per-Feature Specification Matrix

| Core Feature | User Need | Input | Processing | Output | Human Oversight | Failure Behavior |
|---|---|---|---|---|---|---|
| **F1. Report Ingestion & PHI Sanity Guard** | Coordinators need a low-friction way to load signed reports without live HIS integration, while preventing accidental real PHI leaks in dev/student testing. | Batch `CSV`/`JSON` or single pasted text (`report_id`, `patient_pseudo_id`, `study_date`, `modality`, `report_text`). | Schema validation; UTF-8/NFC text normalization preserving index fidelity; regex PHI screen (Thai 13-digit CID, phone numbers, real HN/name headers in Dev Mode). | Normalized `ReportRecord` assigned `ingestion_status` (`READY` or `QUARANTINED_PHI_WARNING`), plus unique ingestion receipt. | Operator selects dataset/batch and reviews any quarantine alerts before proceeding. | **Parser/Schema Failure:** Rejects malformed row with exact line/column error report; valid rows proceed cleanly.<br>**PHI Warning (Dev Mode):** Hard-blocks batch from external/dev AI paths and displays redacted pattern match type (`THAI_CID_PATTERN` / `PHONE_PATTERN`). |
| **F2. Bilingual Clinical NLP Extractor** | Coordinators cannot manually read 100+ mixed Thai-English reports daily to hunt for buried findings and recommendations. | Normalized `report_text` (`Thai`, `English`, or mixed code-switched). | Constrained JSON LLM prompt (`Typhoon 2 / 2.1` or `Qwen2.5-7B-Instruct` via local `Ollama`/`vLLM`) extracting finding, site, certainty, prior stability, recommended action, and timeframe text. | Strict JSON object adhering to Extraction Schema (`v1.0`), including candidate `verbatim_quote` strings. | **Advisory draft only:** Never enters tracking dashboard without passing Gate F3 and Human Gate F5. | **LLM Timeout / Malformed JSON:** Retries once with deterministic seed/repair check; if still invalid, transitions report to `ABSTAINED_MANUAL_REVIEW` (`reason: PARSER_SCHEMA_ERROR`) so zero reports are silently dropped. |
| **F3. Verbatim Quote & Span Grounding Gate** | Clinicians and regulators require proof that extracted claims actually exist in the source text with zero hallucination. | Original normalized `report_text` + Stage-2 JSON (`verbatim_quote`, `char_start`, `char_end`). | Deterministic string verification: checks `report_text[start:end] == verbatim_quote`; if offset shifted slightly, searches exact/whitespace-normalized contiguous match and recomputes exact `[start:end]`. | `GROUNDING_VERIFIED` (with verified highlight spans) OR `ABSTAINED_MANUAL_REVIEW`. | Highlights exact span in UI for one-glance verification; abstained cases surface full raw report text for manual entry. | **Abstention Failure Mode:** If any claimed actionable finding or recommendation lacks a verifiable contiguous span, the gate **strips/quarantines the unverified JSON claim** and routes the case to `ABSTAINED_MANUAL_REVIEW` (`reason: UNGROUNDED_QUOTE`). |
| **F4. Duplicate Case Detector** | Repeat reads, addenda, or overlapping batch exports must not create duplicate tracking tickets—nor silently discard new worsening findings. | Verified/extracted `(patient_pseudo_id, modality, normalized_site, normalized_finding, study_date)`. | Deterministic fuzzy/exact lookup against existing non-closed (or recent 90-day) cases for the same `patient_pseudo_id` and modality/site. | `NO_DUPLICATE` OR `DUPLICATE_WARNING` payload listing candidate matching `case_id`s and side-by-side verbatim quotes. | **Mandatory Human Resolution:** Reviewer clicks `Merge/Update Addendum`, `Create Separate Case`, or `Skip as Re-Import`. | **Never Silent Auto-Drop:** If comparison service fails or confidence is ambiguous, defaults to flagging `DUPLICATE_WARNING` rather than dropping a potentially new finding. |
| **F5. Human Verification Workbench** | A named reviewer must verify AI extractions and retain clinical accountability before any follow-up obligation is scheduled. | `ReportRecord`, grounding status (`VERIFIED` or `ABSTAINED_MANUAL_REVIEW`), optional `DUPLICATE_WARNING`. | Split-pane view: full report text with colored verbatim highlights on left; editable structured form + `Verify`, `Correct & Verify`, `Reject` controls on right. | `VerifiedExtractionRecord` with `reviewer_id`, `review_action`, `override_diff`, `reason_code`, and `verified_at`. | **Hard Gate:** Human sign-off is mandatory before a case can enter the rules engine and active dashboard. | **Reviewer Session Timeout / Unsaved Edit:** Preserves draft state or keeps ticket in `AWAITING_VERIFICATION` queue; never auto-promotes unverified drafts. |
| **F6. Deterministic Protocol Rules Engine** | Hospitals need consistent, auditable priority tiers and deadlines driven by approved institutional guidelines—not opaque AI guesses. | `VerifiedExtractionRecord` + versioned `protocol_rules.yaml` (approved by Protocol Admin). | Pure deterministic rule evaluation mapping `(finding_category, modality, prior_comparison, explicit_timeframe_days)` to hospital-approved protocol tier and SLA days. | `AssignedFollowUpCase` (`protocol_rule_id`, `protocol_version`, `follow_up_category`, `priority_tier`, `due_date`, `initial_status`). | Protocol Admin configures and signs off on YAML rules; reviewer sees exact rule ID applied (`RULE-PULM-90D`). | **Missing Protocol Rule:** Never falls back to AI deadline invention. Assigns `PENDING_PROTOCOL_ASSIGNMENT`, alerts reviewer to pick an approved category/due date manually, and logs rule gap for Admin review. |
| **F7. Follow-Up Dashboard & Status Updater** | Coordinators need one clear operational board showing what is pending, approaching due, overdue, and completed. | Active `AssignedFollowUpCase` records + `current_date` clock + authorized staff status updates. | Deterministic date-delta calculation (`PENDING`, `APPROACHING_DUE`, `OVERDUE`, `COMPLETED`, `DISMISSED`); enforces mandatory reason code on every state transition. | Filterable worklist by Status, Tier, Modality, Overdue Days, and Cohort summary counts. | Staff manually update status (`ORDER_SCHEDULED`, `COMPLETED_CLOSED`, `DISMISSED_CLOSED`) with reason codes. | **Invalid Transition / Missing Reason Code:** API/UI rejects update with `422 Validation Error`; stale concurrent updates blocked via optimistic version check (`etag/version`). |
| **F8. Immutable Audit Trail** | Quality leads, DPOs, and accreditation auditors require tamper-evident proof of who verified, modified, or closed each case. | Every ingestion, AI extraction outcome, abstention, human edit, rule execution, and status update event. | Append-only write to `audit_events` table with actor ID, role, UTC timestamp, `event_type`, `case_id`, `rule_version`, `reason_code`, and SHA-256 payload digest. | Searchable, read-only audit timeline per case and exportable compliance CSV/JSON log. | Privacy/System Auditor reviews logs; no UI or API endpoint permits `UPDATE` or `DELETE` on audit records. | **Audit Write Failure:** Blocks the state-changing clinical action (`fail-closed` transaction) so no unlogged verification or closure can occur. |

---

## 4. Strictly Excluded from MVP

To preserve clinical safety, regulatory integrity, and student-team buildability, the following capabilities are **strictly out of scope** for the initial Use Case A MVP:

| Strictly Excluded Capability | Reason for Exclusion | Where / When Considered Post-MVP |
|---|---|---|
| **Live HL7 / FHIR / HIS Write-Back (`HOSxP`, `SSB`, `TrakCare`)** | Student teams lack production HIS write credentials; live write-back introduces unacceptable operational/cybersecurity risk under Thailand's Cybersecurity Act B.E. 2562 (Section 49 CII). | Phase 2+ hospital pilot via IT-approved read-only batch exports first, then standards-based HL7/FHIR interface after DPO/NCSA review. |
| **DICOM Viewing or Raw Pixel Ingestion** | ClearLoop is strictly a text-report follow-up tracker; viewing or analyzing medical images triggers higher-risk Medical Device / SaMD requirements (Thai FDA Class II–IV; fails US FDA Section 520(o)(1)(E) Criterion 1). | Permanently excluded from ClearLoop core; relies on signed clinician reports (and structured vendor flags only in future Use Case B). |
| **Raw AI-CXR Pixel Ingestion or Autonomous AI-CXR Triage** | ClearLoop never decides whether an AI-CXR flag is clinically true and never performs pixel inference (Use Case A operates exclusively on signed radiology reports). | Use Case B (post-MVP) may ingest *structured vendor-exported JSON scores* alongside signed notes—still under human verification. |
| **Automated SMS / LINE Patient Blasts** | Direct unverified patient messaging risks PDPA Section 26 breaches, diagnostic anxiety from unverified extractions, and loss of clinical context. | Post-MVP only via hospital-approved consent flags (`patient_outreach_consent == true`) and minimum-necessary administrative templates approved by staff. |
| **Autonomous AI Deadline or Priority Assignment** | LLMs hallucinate urgency and cannot own institutional SLA accountability; due dates must come from transparent, hospital-approved deterministic protocols. | Permanently excluded (core architectural invariant). |
| **Clinical Diagnosis or Treatment / Management Advice** | ClearLoop must never generate new diagnoses, differential lists, medication changes, or clinical management recommendations not documented in the signed report. | Permanently excluded (core architectural invariant). |
| **Real-Time GP EHR Pop-Up Alerts** | Phase 5 Red-Team evidence showed ordering-GP EHR pop-ups fail via alert fatigue and diffused ownership ("someone else's job"). | Replaced by Coordinator Queue + optional post-MVP weekly exception digest. |
| **Multi-Hospital Real-Time Data Sync / Cloud PHI Hosting** | Unapproved cloud hosting or cross-hospital PHI transfer violates student zero-PHI rules and triggers PDPA Section 28–29 / Section 26 constraints. | Post-MVP strictly inside hospital on-premise infrastructure or PDPA/NCSA-compliant Thai-region VPC with formal DPO/IRB approval. |

---

## 5. Hard Clinical Safety Guardrails (Non-Negotiable System Invariants)

1. **Traceability Invariant (`No Span, No Claim`):** Every extracted finding and follow-up recommendation presented to a user **must** map to a verified verbatim quote and exact `[char_start, char_end)` character span in the original report.
2. **Abstention Invariant (`Fail Safe to Human`):** Any extraction failure, JSON schema violation, or ungrounded span **must** trigger `ABSTAINED_MANUAL_REVIEW`. The UI must never silently interpolate, guess, or auto-fill missing clinical text.
3. **Human Verification Gate Invariant:** No AI output may directly enter the active follow-up tracking dashboard or trigger a follow-up workflow rule without an explicit recorded human verification action (`Verify` or `Correct & Verify`) or explicit administrator-audited policy override (disabled by default in MVP).
4. **Deterministic Protocol Invariant:** Follow-up category, priority tier, and due-date calculation are **100% deterministic** from versioned, hospital-approved protocol rules (`protocol_rules.yaml`). If no rule matches, the system stops and requests manual human protocol assignment.
5. **Zero Diagnostic / Prescriptive Authority Invariant:** System prompts, JSON schemas, and UI copy strictly forbid ClearLoop from diagnosing disease, overriding a radiologist's conclusion, grading pixel AI accuracy, or inventing clinical management advice.
6. **Zero Real PHI in Student MVP Invariant:** Development, testing, and hackathon demonstrations run exclusively on synthetic reports (`ClearLoop-TH-Synth`) or properly credentialed, de-identified open corpora (`MIMIC-IV-Note`, `RadGraph`, `Open-i`, `INSPECT`) under local/approved execution—with zero real hospital patient records and zero transmission of real reports to public LLM APIs.
