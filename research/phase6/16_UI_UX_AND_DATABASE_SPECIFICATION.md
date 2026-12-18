# ClearLoop Phase 6 — UI/UX & Relational Database Specification

**Document:** `research/phase6/16_UI_UX_AND_DATABASE_SPECIFICATION.md`  
**Role:** P6-4 — UI/UX, Database & Engineering Build Roadmap Architect (Phase 6, Harvard HSIL Hackathon 2027)  
**Product:** **`ClearLoop`** — *Closed-Loop Follow-Up of Actionable Radiology Findings*  
**MVP Scope Alignment:** **Use Case A** (Conventional signed radiology reports with explicit clinician-documented follow-up recommendations; synthetic/de-identified single paste or CSV/JSON batch import), aligned with [`07_MVP_AND_TECHNICAL_ARCHITECTURE.md`](file:///c:/Users/annon/Desktop/CareFlow/research/final_direction/07_MVP_AND_TECHNICAL_ARCHITECTURE.md) and [`FINAL_EXECUTIVE_RECOMMENDATION.md`](file:///c:/Users/annon/Desktop/CareFlow/research/final_direction/FINAL_EXECUTIVE_RECOMMENDATION.md).

> **Non-Negotiable Architectural Commitments Enforced in UI & Schema:**
> 1. **Mandatory Traceability & Abstention:** Every AI-extracted finding/recommendation stores an exact verbatim quote plus 0-indexed Unicode character offsets (`quote_start_char`, `quote_end_char`) matched against immutable `reports.report_text`. Any ungrounded, schema-invalid, or low-confidence extraction routes to `ABSTAINED_MANUAL_REVIEW`.
> 2. **Configurable Ownership (No Hardcoded Single Role):** Cases support configurable `assigned_role` (`radiology_staff`, `physician`, `coordinator_nurse`, `clinic_nurse`, `admin`, `reviewer`) and nullable `owner_user_id`.
> 3. **Deterministic Protocol Rules:** `protocol_rules` deterministically computes `priority_tier`, `due_date`, and `default_assigned_role` *after* human verification—never via black-box AI risk scoring.
> 4. **Immutability & Auditability:** Every AI suggestion, span check, human edit, due-date override, reassignment, duplicate resolution, and status transition writes an append-only row to `audit_logs` (and lifecycle transitions to `case_status_history`), protected by database-level `UPDATE`/`DELETE` rejection triggers.
> 5. **Specification Only:** This document defines the build-ready UI/UX and database contract; application source code is not generated in this phase.

---

## Part 1: Product Experience & Low-Friction Hospital UI Specification

### 1.1 UX Guardrails to Minimize Staff Click Fatigue

Thai and global hospital staff drop follow-up tools when triage requires excessive clicks, modal hopping, or ambiguous summaries. Every view in `ClearLoop` adheres to six concrete UX guardrails:

1. **Single-Screen Verification (No Tab Switching):** The Case Review Screen (`View B`) places the original report text and the structured verification form side-by-side so staff verify a finding in **1 click** (`Verify as Extracted`) or **2 clicks** (`Edit & Verify`), without opening separate PDF/report viewers.
2. **Keyboard-First Triage Navigation:** Reviewers can navigate worklists and verify cases using hotkeys (`J`/`K` next/prev case, `V` Verify as Extracted, `E` Focus Edit, `N` Mark No Actionable Finding, `A` Abstain/Escalate, `Q` Scroll to Verbatim Quote).
3. **Noise-First Filtering by Default:** The Follow-up Dashboard (`View A`) defaults to actionable queues (`Pending Review` or `My Role's Active & Overdue Cases`), hiding `COMPLETED_CLOSED`, `UNRESOLVED_CLOSED`, and `DISMISSED_NO_ACTION` behind an explicit tab so coordinators never wade through closed noise.
4. **Zero Unverified AI Authority:** AI-extracted fields render with a clear `AI DRAFT — UNVERIFIED` badge and exact highlighted source span. The `Verify` button is disabled if `span_grounding_status != 'VERIFIED_EXACT'` unless the human selects a verbatim span or edits/confirms manually.
5. **Dual-Coded Urgency Signals:** Priority badges always combine high-contrast color, icon/shape, and text (`[T1 URGENT]`, `[T2 SURVEILLANCE]`, `[T3 ROUTINE]`) for color-vision accessibility and rapid scanning.
6. **Bilingual Thai/English Native Typography:** All report panes, quote highlighters, and form inputs render UTF-8 Thai + English mixed text with generous line height (`1.65`) and character-exact offset indexing (using Python/JS-consistent Unicode codepoint normalization `NFC`).

### 1.2 Role-Based Access & Configurable Ownership Model

| Role Enum (`users.role`) | Primary Operational Responsibility | Dashboard Default Tab | Can Verify / Edit AI Draft? | Can Override Due Date? | Can Edit `protocol_rules`? |
|---|---|---|---|---|---|
| `coordinator_nurse` | Default follow-up tracker (`ศูนย์ประสานงานส่งต่อ`); schedules, reconciles, closes loops | `Active Pending Follow-up` | Yes | Yes (reason required) | No |
| `clinic_nurse` | TB / Pulmo / NCD clinic follow-up nurse managing assigned specialty cases | `Active Pending Follow-up` | Yes | Yes (reason required) | No |
| `radiology_staff` | Imports signed reports, resolves `ABSTAINED_MANUAL_REVIEW` text/quote issues | `Pending Review` | Yes | No | No |
| `physician` | Reviews clinical escalations, cancels or confirms non-actionable findings | `Pending Review (Abstained)` | Yes | Yes (reason required) | View only |
| `reviewer` | Quality / safety auditor verifying AI accuracy and `Reporting & Quality` telemetry | `Reporting & Quality` | Yes | No | View only |
| `admin` | Manages users, configurable roles, and `protocol_rules` table | `Pending Review` | Yes | Yes (reason required) | Yes |

---

### 1.3 View A: Follow-up Dashboard (`/dashboard`)

#### Layout & ASCII Wireframe

```text
+---------------------------------------------------------------------------------------------------+
| ClearLoop  [Dashboard]  [Reporting & Quality]  [Admin: Protocol Rules]   [+ Import Report(s)] [U] |
+---------------------------------------------------------------------------------------------------+
| KPI STRIP (Live Counts - Clickable to Filter Active Tab)                                          |
| [ Pending Review: 14 (4 Abstained) ] [ Active Follow-Up: 38 ] [ Overdue: 6 ] [ Closed (30d): 92 ] |
+---------------------------------------------------------------------------------------------------+
| TABS: [1. Pending Review (14)]  [2. Active Pending Follow-up (38)]  [3. Overdue (6)]  [4. Closed] |
+---------------------------------------------------------------------------------------------------+
| FILTERS: [Role: All v] [Owner: My Cases ( ) | All (x)] [Priority: All v] [Modality: All v]        |
|          [Dept: All v] [Abstained Only: [ ]] [Duplicate Flagged: [ ]]  [Search ID / Token...    ] |
+---------------------------------------------------------------------------------------------------+
| Case ID     | Patient  | Mod/Dept | Priority      | Assigned Role /   | Due Date   | Days   | Dup |
|             | Token    |          |               | Owner             |            | Left   |     |
+-------------+----------+----------+---------------+-------------------+------------+--------+-----+
| CL-2027-041 | PT-88425 | CXR/OPD  | [T1 URGENT]   | clinic_nurse      | 2027-02-09 | -3d !  | [ ] |
|   Next Action: Confirm sputum AFB/GeneXpert order or book TB clinic visit             [Track ->]   |
+-------------+----------+----------+---------------+-------------------+------------+--------+-----+
| CL-2027-044 | PT-88419 | CT /ED   | [T2 SURVEIL]  | coordinator_nurse | 2027-05-03 | +81d   | [!] |
|   Next Action: Verify 3-month repeat LDCT order & resolve suspected duplicate         [Review ->]  |
+-------------+----------+----------+---------------+-------------------+------------+--------+-----+
| CL-2027-049 | PT-88451 | CT /OPD  | [ABSTAINED]   | radiology_staff   | --         | --     | [ ] |
|   Next Action: Manual span selection required (span_grounding_failed)                 [Review ->]  |
+---------------------------------------------------------------------------------------------------+
| Showing 1-25 of 38 cases                                                   [< Prev] Page 1 [Next >]|
+---------------------------------------------------------------------------------------------------+
```

#### Dashboard Tabs & Filter Logic

| Tab | Included `cases.status` Values | Default Sort Order | Purpose |
|---|---|---|---|
| **1. Pending Review** | `PENDING_VERIFICATION`, `ABSTAINED_MANUAL_REVIEW` | `ABSTAINED_MANUAL_REVIEW` first, then `created_at ASC` | Human verification gate before any case enters active tracking. Sub-pill toggle filters `All Pending`, `AI Extracted`, or `Abstained Only`. |
| **2. Active Pending Follow-up** | `VERIFIED_PENDING_ACTION`, `SCHEDULED` | `priority_tier ASC` (`URGENT_T1` first), then `due_date ASC` | Day-to-day operational worklist of verified open follow-ups. |
| **3. Overdue Cases** | `OVERDUE` | `due_date ASC` (oldest overdue at top) | Immediate escalation queue for cases past deterministic protocol `due_date`. |
| **4. Completed / Closed** | `COMPLETED_CLOSED`, `UNRESOLVED_CLOSED`, `DISMISSED_NO_ACTION` | `updated_at DESC` | Historical audit lookup and quality checks; excluded from default operational view. |

#### Dashboard Table Columns & Field Mapping

| Column | DB Source (`table.column`) | Display Format & UX Behavior |
|---|---|---|
| **Case ID** | `cases.case_number` | Monospace link (`CL-2027-044`). Clicking navigates to `View B` (if `PENDING_VERIFICATION` / `ABSTAINED_MANUAL_REVIEW`) or `View C` (if verified/active/closed). |
| **Patient Token** | `cases.patient_pseudonym` | Synthetic/de-identified token (`PT-88419`); copy-to-clipboard icon on hover. |
| **Modality / Dept** | `reports.modality`, `reports.department_origin` | Compact tag, e.g., `CT / ED` or `CXR / OPD_MED`. |
| **Priority Badge** | `cases.priority_tier` (or `cases.status` when abstained) | `URGENT_T1` (Red `[T1 URGENT]`), `SURVEILLANCE_T2` (Amber `[T2 SURVEIL]`), `ROUTINE_T3` (Slate `[T3 ROUTINE]`), or Purple `[ABSTAINED]` before verification. |
| **Assigned Staff / Role** | `cases.assigned_role`, `users.display_name` (via `owner_user_id`) | Shows role badge + named owner if assigned (e.g., `coordinator_nurse · S. Chaiyaporn` or `clinic_nurse · Unassigned`). Inline quick-assign popover available. |
| **Protocol Due Date** | `cases.due_date`, `cases.due_date_overridden` | `YYYY-MM-DD`; displays `*Override` indicator tooltip if `due_date_overridden = true`. `--` while unverified. |
| **Days Remaining / Overdue** | Computed: `cases.due_date - CURRENT_DATE` | `+81d` (neutral), `+5d` (amber warning when `<= reminder_lead_days`), `-3d OVERDUE` (red bold when `< 0`). |
| **Next Required Action** | `cases.next_required_action` | Concise 1-line deterministic instruction (e.g., `"Verify AI extraction & quote"`, `"Book 90-day LDCT follow-up"`, `"Confirm completion reference"`). |
| **Duplicate Flag** | `cases.duplicate_flag`, `cases.duplicate_of_case_id` | Amber `[DUP]` badge when `duplicate_flag = true`; clicking opens the Duplicate Resolution Drawer in `View C`. |

---

### 1.4 View B: Case Review Screen — Verification Split-View (`/cases/{caseId}/review`)

#### Layout & ASCII Wireframe

```text
+---------------------------------------------------------------------------------------------------+
| <- Back to Dashboard   Case CL-2027-044   Status: [PENDING_VERIFICATION]   [J Prev] [K Next]      |
+---------------------------------------------------+-----------------------------------------------+
| LEFT PANE: IMMUTABLE ORIGINAL REPORT              | RIGHT PANE: STRUCTURED EXTRACTION & VERIFY    |
|---------------------------------------------------|-----------------------------------------------|
| Report ID: SYNTH-RPT-0002 | Token: PT-88419       | AI Extraction Badge:                          |
| Modality: CT_CHEST        | Dept: ED              | [VERIFIED_EXACT] [Conf: 0.94] [Model: Qwen2.5]|
| Signed: 2027-02-02 14:15  | Lang: bilingual       |-----------------------------------------------|
|                                                   | Finding Summary *                             |
| [Jump to Finding Quote]  [Jump to Timeframe Quote]| [ 8 mm solid nodule in RUL                  ] |
|                                                   | Category *                  Site              |
| --- REPORT TEXT (Unicode Codepoints 0..412) ---   | [pulmonary_nodule     v]    [RUL            ] |
| CLINICAL HISTORY: Persistent cough 3 wks.         |                                               |
|                                                   | Recommended Action *                          |
| FINDINGS:                                         | [ Repeat LDCT chest                         ] |
| Heart size is normal. No pleural effusion.        | Quoted Timeframe Text       Interval (Days)   |
| >> [QUOTE 1: 118..226] =========================  | [ 3-month follow-up    ]    [ 90            ] |
| || "8 mm solid nodule in RUL, cannot rule out  || | Certainty                   Prior Comparison  |
| || early primary neoplasm. Recommend 3-month   || | [hedged_uncertain     v]    [not_mentioned v] |
| || follow-up LDCT chest."                      || |                                               |
| ================================================  | Verbatim Quote (Read-only unless re-selected) |
| (แพทย์ ER นัดติดตามผล)                            | "8 mm solid nodule in RUL, cannot rule out    |
|                                                   |  early primary neoplasm. Recommend 3-month    |
| IMPRESSION:                                       |  follow-up LDCT chest."  [chars 118-226]      |
| 1. 8 mm RUL pulmonary nodule as described.        | [Re-select Quote Span on Left Pane]           |
|                                                   |-----------------------------------------------|
| [TIP: Highlight text above to set manual quote]   | DETERMINISTIC PROTOCOL RULE PREVIEW           |
|                                                   | Rule: RULE-PULM-NODULE-90D (v1)               |
|                                                   | Tier: [T2 SURVEILLANCE] | SLA: +90d           |
|                                                   | Calc Due Date: 2027-05-03 (from signed_at)    |
|                                                   | Default Role: coordinator_nurse               |
|                                                   | Ref: Fleischner Society 2017 / Lung Prot v1   |
|---------------------------------------------------|-----------------------------------------------|
|                                                   | ACTIONS (Hotkeys: V / E / N / A)              |
|                                                   | [Verify as Extracted (V)] [Save Edits & Verify]|
|                                                   | [Mark No Actionable Finding (N)]              |
|                                                   | [Abstain / Escalate to Manual Review (A)]     |
|---------------------------------------------------|-----------------------------------------------|
| CASE AUDIT HISTORY TIMELINE (Append-Only)                                                         |
| 2027-02-02 14:16:02 | SYSTEM  | REPORT_IMPORTED      | Batch B-20270202-01 imported by R. Somsri |
| 2027-02-02 14:16:05 | AI_PIPE | AI_EXTRACTION_COMP   | Grounded chars 118-226, conf 0.94         |
+---------------------------------------------------------------------------------------------------+
```

#### Split-View Components, Controls & Validation Rules

| Pane / Section | Fields & Controls | Behavioral Guardrails |
|---|---|---|
| **Left Pane — Report Viewer** | Metadata header (`external_report_id`, `patient_pseudonym`, `modality`, `department_origin`, `signed_at`, `report_language`); read-only `report_text` with color-coded highlights (`#FEF08A` yellow for primary `verbatim_quote` [`quote_start_char`–`quote_end_char`]; `#BFDBFE` blue for optional `timeframe_quote`). | Clicking a quote chip in the right pane smoothly scrolls the left pane to the highlight. If the user clicks **`Re-select Quote Span on Left Pane`**, dragging across `report_text` captures exact `start_char` and `end_char` codepoints and updates `supporting_quote` without allowing free-text typing of a fake quote. |
| **Left Pane — Abstained State Banner** | Shown when `extractions.abstention_status == 'ABSTAINED_MANUAL_REVIEW'` or `cases.status == 'ABSTAINED_MANUAL_REVIEW'`. Displays `abstention_reason` (e.g., `span_grounding_failed`, `low_confidence`, `ambiguous_timeframe`). | Disables `Verify as Extracted`. Forces the reviewer either to highlight a valid quote span on the left pane + complete the structured fields, or to mark `No Actionable Finding`. |
| **Right Pane — AI Extraction Form** | `verified_finding`, `verified_category`, `verified_anatomical_site`, `verified_recommendation`, `verified_timeframe_text`, `verified_interval_days`, `certainty`, `prior_comparison`, `assigned_role`, `owner_user_id`. | Pre-populated from `extractions.*` when available. Any keystroke change from the AI-extracted value automatically flips `human_edited_flag = true` (stored on save for AI telemetry). |
| **Right Pane — Grounding & Confidence Badges** | `span_grounding_status` (`VERIFIED_EXACT`, `FAILED_MISMATCH`, `MISSING_QUOTE`), `ai_confidence` (`0.00–1.00`), `model_name`, `prompt_version`. | `VERIFIED_EXACT` = green shield; `FAILED_MISMATCH` = red warning (AI raw text shown as quarantined reference only, never auto-accepted). |
| **Right Pane — Deterministic Protocol Rule Preview** | Calls `POST /api/v1/protocol-rules/preview` whenever `verified_category`, `verified_interval_days`, or `modality` changes. Displays `rule_code`, `priority_tier`, `sla_due_days`, `anchor_basis`, calculated `due_date`, `default_assigned_role`, `clinical_guideline_ref`. | Pure deterministic preview; clearly displays `"No matching protocol rule — requires manual due date on verify"` if category/interval falls outside active rules (fallback safety). |
| **Right Pane — Verification Action Bar** | 1. **`Verify as Extracted`** (`VERIFIED_AS_EXTRACTED`)<br>2. **`Save Edits & Verify`** (`VERIFIED_WITH_EDITS` / `MANUALLY_ENTERED`)<br>3. **`Mark No Actionable Finding`** (`DISMISSED_NO_ACTION` + required reason)<br>4. **`Abstain / Escalate`** (`ABSTAINED_MANUAL_REVIEW` + note + target role) | All 4 actions atomically update `cases`, append `case_status_history`, and write an `audit_logs` record capturing `before_state_json` and `after_state_json`. Also triggers duplicate detection check on verification. |
| **Bottom Section — Audit History Timeline** | Chronological list combining `case_status_history` and `audit_logs` for the `case_id` and parent `report_id` / `extraction_id`. | Read-only. Expandable JSON diff drawer (`Before` vs `After`) for `reviewer` and `admin` inspection. |

---

### 1.5 View C: Case Tracking Detail (`/cases/{caseId}`)

Used once a case is verified (`VERIFIED_PENDING_ACTION`, `SCHEDULED`, `OVERDUE`, `COMPLETED_CLOSED`, `UNRESOLVED_CLOSED`, or `DISMISSED_NO_ACTION`).

#### Layout & ASCII Wireframe

```text
+---------------------------------------------------------------------------------------------------+
| <- Back to Dashboard   Case CL-2027-044   [T2 SURVEILLANCE]   Status: [VERIFIED_PENDING_ACTION]    |
+---------------------------------------------------------------------------------------------------+
| VERIFIED CLINICAL OBLIGATION & TRACEABILITY                                                       |
| Finding: 8 mm solid nodule in RUL (pulmonary_nodule) | Action: Repeat LDCT chest (3 months / 90d) |
| Verbatim Quote: "8 mm solid nodule in RUL, cannot rule out early primary neoplasm. Recommend      |
| 3-month follow-up LDCT chest." [Report SYNTH-RPT-0002, chars 118-226]   [View Full Report Split ->] |
+---------------------------------------------------------------------------------------------------+
| DUPLICATE ALERT BANNER (Shown only when duplicate_flag = true)                                    |
| [!] Possible Duplicate of Case CL-2027-019 (PT-88419, pulmonary_nodule, created 2027-01-28, 0.91)  |
|     [Compare Side-by-Side & Resolve Duplicate]                                                    |
+---------------------------------------------------------------------------------------------------+
| LEFT COLUMN: OWNERSHIP & PROTOCOL SLA             | RIGHT COLUMN: FOLLOW-UP TRACKING & CLOSURE    |
|---------------------------------------------------|-----------------------------------------------|
| Assigned Role: [coordinator_nurse            v]   | Appointment / Referral Status:                |
| Owner Staff:   [S. Chaiyaporn (Coord Nurse)  v]   | [ORDER_PLACED v]                              |
| [Update Assignment]                               | Appointment Date: [2027-04-28]                |
|                                                   | Referral / Order Ref: [REF-CT-2027-8812     ] |
| Applied Rule: RULE-PULM-NODULE-90D (v1)           | [Save Appointment / Referral Update]          |
| Protocol Due Date: 2027-05-03 (81d remaining)     |-----------------------------------------------|
| [Override Due Date...] (Logs reason to audit)     | CONFIRM INVESTIGATION COMPLETION              |
|                                                   | Completion Ref *: [ACC-CT-2027-99412        ] |
| Next Required Action:                             | Evidence Note:    [LDCT completed at Prov Hosp|
| [Confirm LDCT appointment booked before May 3   ] |                    on 2027-04-28; report ok.] |
|                                                   | Completed At *:   [2027-04-28 10:30         ] |
|                                                   | [Mark Investigation Completed & Close Loop]   |
|                                                   |-----------------------------------------------|
|                                                   | CLOSE AS UNRESOLVED (Exception Path)          |
|                                                   | Reason Code *: [Select reason code...      v] |
|                                                   |   - PATIENT_DECLINED                          |
|                                                   |   - TRANSFERRED_ELSEWHERE                     |
|                                                   |   - CLINICIAN_CANCELLED                       |
|                                                   |   - UNREACHABLE_AFTER_ATTEMPTS                |
|                                                   |   - APPOINTMENT_RESCHEDULED                   |
|                                                   |   - ALREADY_COMPLETED_EXTERNALLY              |
|                                                   |   - NOT_CLINICALLY_INDICATED                  |
|                                                   | Note *: [Detail required for audit trail... ] |
|                                                   | [Close Case as Unresolved]                    |
+---------------------------------------------------+-----------------------------------------------+
| CASE STATUS HISTORY & IMMUTABLE AUDIT LOG                                                         |
| 2027-02-02 14:21 | coordinator_nurse | CASE_VERIFIED  | Verified as extracted; RULE-PULM-NODULE.. |
| 2027-02-04 09:10 | coordinator_nurse | STATUS_CHANGED | -> SCHEDULED (ORDER_PLACED REF-CT-2027..) |
+---------------------------------------------------------------------------------------------------+
```

#### Structured State Transitions & Guardrails in View C

| Action | Preconditions / Required Fields | Target `cases.status` | Audit Log Action |
|---|---|---|---|
| **Reassign Role / Owner** | Valid `assigned_role`; optional `owner_user_id` belonging to active user | Unchanged | `OWNER_REASSIGNED` |
| **Override Due Date** | New `due_date` + non-empty `due_date_override_reason` (min 10 chars); restricted to `coordinator_nurse`, `clinic_nurse`, `physician`, `admin` | Recomputed (`OVERDUE` if new date `< TODAY` and not closed, else current) | `DUE_DATE_OVERRIDDEN` |
| **Update Appointment / Referral** | `appointment_status` (`ORDER_PLACED`, `APPOINTMENT_BOOKED`, `REFERRAL_SENT`, `CANCELLED`), optional `appointment_date` & `referral_reference` | Auto-transitions `VERIFIED_PENDING_ACTION` → `SCHEDULED` when `ORDER_PLACED` / `APPOINTMENT_BOOKED` / `REFERRAL_SENT` | `APPOINTMENT_UPDATED` |
| **Confirm Completion** | Required `completion_reference` (or non-empty `completion_evidence_note`) + `completed_at` | `COMPLETED_CLOSED` (`appointment_status = 'COMPLETED'`) | `CASE_COMPLETED` |
| **Close Unresolved** | Required `unresolved_reason_code` + mandatory `unresolved_reason_note` | `UNRESOLVED_CLOSED` (or `DISMISSED_NO_ACTION` if `NOT_CLINICALLY_INDICATED` / `DUPLICATE_CASE`) | `CASE_UNRESOLVED_CLOSED` |
| **Resolve Duplicate** | Choose `Link as Duplicate & Dismiss` (`duplicate_of_case_id` set, status → `DISMISSED_NO_ACTION`, `unresolved_reason_code = 'DUPLICATE_CASE'`) OR `Mark Distinct Finding` (`duplicate_flag = false`) | `DISMISSED_NO_ACTION` or unchanged | `DUPLICATE_RESOLVED` |

---

### 1.6 View D: Reporting & Quality Monitoring View (`/reports/reporting`)

#### Layout & ASCII Wireframe

```text
+---------------------------------------------------------------------------------------------------+
| ClearLoop  [Dashboard]  [Reporting & Quality]  [Admin: Protocol Rules]   Date Range: [Last 90d v] |
+---------------------------------------------------------------------------------------------------+
| EXECUTIVE QUALITY KPIs                                                                            |
| [Active Open: 44]  [Overdue Rate: 13.6%]  [Median Days to Close: 18.5d]  [Loop Closure: 81.2%]    |
+---------------------------------------------------------------------------------------------------+
| 1. PENDING VOLUME BY MODALITY & DEPT              | 2. OVERDUE CASE AGING BREAKDOWN               |
| Modality   | ED  | OPD_MED | CHECKUP | Total      | Aging Bucket      | T1 Urgent | T2 | Total    |
| CT         |  11 |      14 |       2 |    27      | 1 - 7 days past   |         2 |  1 |        3 |
| CXR        |   4 |       8 |       3 |    15      | 8 - 30 days past  |         0 |  2 |        2 |
| ULTRASOUND |   1 |       1 |       0 |     2      | 31 - 90 days past |         0 |  1 |        1 |
|                                                   | > 90 days past    |         0 |  0 |        0 |
+---------------------------------------------------+-----------------------------------------------+
| 3. STAFF & ROLE WORKLOAD DISTRIBUTION             | 4. AI PERFORMANCE & SAFETY TELEMETRY          |
| Role / Owner             | Open | Overdue | Med T | Metric                      | Value   | Target  |
| coordinator_nurse (2)    |   24 |       3 | 16.2d | Span Grounding Pass Rate    |  98.1%  | >=99.0% |
| clinic_nurse (2)         |   14 |       2 | 12.0d | Abstention Rate (Manual Rev)|   6.4%  |  <=10%  |
| radiology_staff (1)      |    4 |       1 |  1.2d | Human Correction Rate       |  11.8%  |  <=15%  |
| physician (2)            |    2 |       0 |  4.5d | Rejected False Positives    |   8.2%  |  <=15%  |
+---------------------------------------------------+-----------------------------------------------+
| 5. UNRESOLVED REASON BREAKDOWN (Closed Unresolved: 11 cases)                                      |
| PATIENT_DECLINED: 4 | TRANSFERRED_ELSEWHERE: 3 | UNREACHABLE_AFTER_ATTEMPTS: 3 | CANCELLED: 1     |
+---------------------------------------------------------------------------------------------------+
```

#### Exact Metric Definitions (Bound to Schema Columns)

| Metric | Exact Computation Formula |
|---|---|
| **Pending Volume by Modality / Dept** | `COUNT(cases.id)` grouped by `reports.modality`, `reports.department_origin` where `cases.status IN ('PENDING_VERIFICATION', 'ABSTAINED_MANUAL_REVIEW', 'VERIFIED_PENDING_ACTION', 'SCHEDULED', 'OVERDUE')`. |
| **Median Time to Completion (Days)** | `PERCENTILE_CONT(0.5)` of `EXTRACT(EPOCH FROM (cases.completed_at - reports.signed_at)) / 86400.0` where `cases.status = 'COMPLETED_CLOSED'` (also broken down by `cases.priority_tier`). |
| **Overdue Case Aging Breakdown** | `COUNT(cases.id)` where `cases.status = 'OVERDUE'` grouped by `(CURRENT_DATE - cases.due_date)` into buckets: `1–7d`, `8–30d`, `31–90d`, `>90d`. |
| **Staff / Role Workload Distribution** | `COUNT(cases.id)` grouped by `cases.assigned_role` and `cases.owner_user_id` across open vs. overdue states. |
| **Human Correction Rate** | `COUNT(*) FILTER (WHERE human_edited_flag = TRUE) / COUNT(*)` among verified cases (`verification_outcome IN ('VERIFIED_AS_EXTRACTED', 'VERIFIED_WITH_EDITS')`). |
| **AI Abstention Rate** | `COUNT(*) FILTER (WHERE abstention_status = 'ABSTAINED_MANUAL_REVIEW') / COUNT(*)` across `extractions`. |
| **Rejected False Positives Rate** | `COUNT(*) FILTER (WHERE verification_outcome = 'NO_ACTIONABLE_FINDING') / COUNT(*)` across cases created from AI extractions (`extraction_id IS NOT NULL`). |
| **Span Grounding Pass Rate** | `COUNT(*) FILTER (WHERE span_grounding_status = 'VERIFIED_EXACT') / COUNT(*)` across non-`NO_FINDING` extractions. |

---

### 1.7 Protocol Rules & Synthetic Report Import Drawers / Modals

#### A. Synthetic / De-Identified Report Import Drawer (`+ Import Report(s)`)

```text
+-----------------------------------------------------------------------+
| IMPORT SYNTHETIC / DE-IDENTIFIED RADIOLOGY REPORTS                [X] |
+-----------------------------------------------------------------------+
| [Tab 1: Single Report Paste]    [Tab 2: CSV / JSON Batch Upload]      |
|-----------------------------------------------------------------------|
| [x] Attestation (Required): I confirm all uploaded text & tokens are  |
|     synthetic or de-identified (zero real patient names/HN/IDs).      |
|-----------------------------------------------------------------------|
| External Report ID *: [SYNTH-RPT-0014          ]                      |
| Patient Pseudonym *:  [PT-99012                ]                      |
| Modality *:           [CT_CHEST              v ]                      |
| Department Origin *:  [ED                    v ]                      |
| Signed At (UTC) *:    [2027-02-05T11:20:00Z    ]  Lang: [bilingual v] |
| Signed Radiology Report Text *:                                       |
| +-------------------------------------------------------------------+ |
| | FINDINGS: 1.4 cm spiculated RUL nodule, suspicious for primary    | |
| | malignancy. Recommend urgent chest CT / pulmonology referral      | |
| | within 7 days. (ส่งต่อแพทย์โรคปอดภายใน 7 วัน)                    | |
| +-------------------------------------------------------------------+ |
|                               [Cancel]  [Import & Run AI Extraction]  |
+-----------------------------------------------------------------------+
```

- **Batch Upload Tab (CSV/JSON):** Validates required columns (`external_report_id`, `patient_pseudonym`, `modality`, `department_origin`, `signed_at`, `report_text`), flags duplicate `external_report_id` or `report_text_sha256` matches before submission, and enqueues extraction jobs immediately.

#### B. Protocol Rules Admin Drawer (`/admin/rules`)

```text
+---------------------------------------------------------------------------------------------------+
| DETERMINISTIC PROTOCOL RULES REGISTRY (Admin Editable | Versioned & Audited)     [+ New Rule]     |
+---------------------------------------------------------------------------------------------------+
| Rule Code              | Category         | Interval  | Tier          | SLA  | Default Role       |
+------------------------+------------------+-----------+---------------+------+--------------------+
| RULE-MASS-URGENT-7D    | lung_mass        | 0-14 d    | [T1 URGENT]   | +7d  | physician          |
| RULE-TB-URGENT-7D      | presumptive_tb   | 0-14 d    | [T1 URGENT]   | +7d  | clinic_nurse       |
| RULE-NODULE-SURV-30D   | pulmonary_nodule | 15-45 d   | [T2 SURVEIL]  | +30d | coordinator_nurse  |
| RULE-NODULE-SURV-90D   | pulmonary_nodule | 46-120 d  | [T2 SURVEIL]  | +90d | coordinator_nurse  |
| RULE-NODULE-SURV-180D  | pulmonary_nodule | 121-240 d | [T2 SURVEIL]  | +180d| coordinator_nurse  |
| RULE-NODULE-ANNUAL-365 | pulmonary_nodule | 241-400 d | [T2 SURVEILL] | +365d| coordinator_nurse  |
+---------------------------------------------------------------------------------------------------+
```

- Editing any rule increments `protocol_rules.version`, writes `RULE_UPDATED` to `audit_logs` with before/after JSON, and **never** silently mutates `due_date` of already-verified historical cases (preserving clinical audit integrity).

---

## Part 2: Complete Relational Database Schema

### 2.1 Entity-Relationship Diagram (Mermaid)

```mermaid
erDiagram
    users ||--o{ reports : imports
    users ||--o{ cases : owns_or_verifies
    users ||--o{ protocol_rules : updates
    users ||--o{ case_status_history : records
    users ||--o{ audit_logs : performs

    reports ||--o{ extractions : produces
    reports ||--o{ cases : originates

    extractions ||--o{ cases : drafts
    protocol_rules ||--o{ cases : governs

    cases ||--o{ cases : duplicates_of
    cases ||--o{ case_status_history : tracks
```

*(Note: `audit_logs` uses polymorphic `entity_type` + `entity_id` referencing `REPORT`, `EXTRACTION`, `CASE`, `PROTOCOL_RULE`, or `USER` so every table change is captured in one immutable stream without nullable FK proliferation.)*

---

### 2.2 PostgreSQL 15+ Primary DDL

```sql
-- ============================================================================
-- ClearLoop Phase 6 Relational Database Schema (PostgreSQL 15+ Primary)
-- ============================================================================

CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- ----------------------------------------------------------------------------
-- 1. USERS (Configurable RBAC & Ownership Directory)
-- ----------------------------------------------------------------------------
CREATE TABLE users (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    username        VARCHAR(64)  NOT NULL UNIQUE,
    display_name    VARCHAR(120) NOT NULL,
    email           VARCHAR(255) NOT NULL UNIQUE,
    password_hash   VARCHAR(255) NOT NULL,
    role            VARCHAR(32)  NOT NULL CHECK (role IN (
                        'radiology_staff',
                        'physician',
                        'coordinator_nurse',
                        'clinic_nurse',
                        'admin',
                        'reviewer'
                    )),
    department      VARCHAR(64),
    is_active       BOOLEAN      NOT NULL DEFAULT TRUE,
    created_at      TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_users_role_active ON users (role, is_active);

-- ----------------------------------------------------------------------------
-- 2. REPORTS (Immutable Signed Synthetic/De-Identified Radiology Reports)
-- ----------------------------------------------------------------------------
CREATE TABLE reports (
    id                      UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    external_report_id      VARCHAR(100) NOT NULL UNIQUE,
    patient_pseudonym       VARCHAR(64)  NOT NULL,
    modality                VARCHAR(32)  NOT NULL CHECK (modality IN (
                                'CXR', 'CT', 'CT_CHEST', 'MRI', 'ULTRASOUND', 'MAMMOGRAPHY', 'OTHER'
                            )),
    study_description       VARCHAR(200),
    department_origin       VARCHAR(64)  NOT NULL,
    ordering_clinician_ref  VARCHAR(120),
    report_language         VARCHAR(16)  NOT NULL DEFAULT 'bilingual' CHECK (report_language IN (
                                'en', 'th', 'bilingual'
                            )),
    report_text             TEXT         NOT NULL,
    report_text_sha256      CHAR(64)     NOT NULL,
    signed_at               TIMESTAMPTZ  NOT NULL,
    import_batch_id         VARCHAR(64),
    import_source           VARCHAR(32)  NOT NULL CHECK (import_source IN (
                                'single_paste', 'csv_batch', 'json_batch'
                            )),
    processing_status       VARCHAR(32)  NOT NULL DEFAULT 'PENDING_EXTRACTION' CHECK (processing_status IN (
                                'PENDING_EXTRACTION',
                                'EXTRACTED',
                                'ABSTAINED_MANUAL_REVIEW',
                                'NO_ACTIONABLE_FINDING',
                                'EXTRACTION_FAILED'
                            )),
    imported_by_user_id     UUID         NOT NULL REFERENCES users(id),
    created_at              TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_reports_patient_signed ON reports (patient_pseudonym, signed_at DESC);
CREATE INDEX idx_reports_status_created ON reports (processing_status, created_at DESC);
CREATE INDEX idx_reports_sha256         ON reports (report_text_sha256);

-- ----------------------------------------------------------------------------
-- 3. EXTRACTIONS (AI Structured Outputs + Mandatory Verbatim Quote Offsets)
-- ----------------------------------------------------------------------------
CREATE TABLE extractions (
    id                      UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    report_id               UUID          NOT NULL REFERENCES reports(id) ON DELETE CASCADE,
    extraction_version      INTEGER       NOT NULL DEFAULT 1,
    model_provider          VARCHAR(64)   NOT NULL,
    model_name              VARCHAR(128)  NOT NULL,
    prompt_version          VARCHAR(32)   NOT NULL,
    finding_summary         TEXT,
    finding_category        VARCHAR(64),
    anatomical_site         VARCHAR(120),
    recommended_action      TEXT,
    quoted_timeframe_text   VARCHAR(160),
    parsed_interval_days    INTEGER       CHECK (parsed_interval_days IS NULL OR parsed_interval_days >= 0),
    certainty               VARCHAR(32)   NOT NULL DEFAULT 'unknown' CHECK (certainty IN (
                                'definite', 'hedged_uncertain', 'negated', 'unknown'
                            )),
    prior_comparison        VARCHAR(32)   NOT NULL DEFAULT 'not_mentioned' CHECK (prior_comparison IN (
                                'new', 'worsening', 'stable', 'resolved', 'not_mentioned'
                            )),
    verbatim_quote          TEXT,
    quote_start_char        INTEGER,
    quote_end_char          INTEGER,
    timeframe_quote         TEXT,
    timeframe_start_char    INTEGER,
    timeframe_end_char      INTEGER,
    span_grounding_status   VARCHAR(32)   NOT NULL CHECK (span_grounding_status IN (
                                'VERIFIED_EXACT', 'FAILED_MISMATCH', 'MISSING_QUOTE', 'NOT_APPLICABLE'
                            )),
    ai_confidence           NUMERIC(4, 3) CHECK (ai_confidence IS NULL OR (ai_confidence >= 0.0 AND ai_confidence <= 1.0)),
    abstention_status       VARCHAR(32)   NOT NULL CHECK (abstention_status IN (
                                'ACCEPTED_FOR_REVIEW', 'ABSTAINED_MANUAL_REVIEW', 'NO_FINDING'
                            )),
    abstention_reason       VARCHAR(128),
    raw_llm_output_json     JSONB         NOT NULL,
    latency_ms              INTEGER,
    created_at              TIMESTAMPTZ   NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_verified_span_offsets CHECK (
        span_grounding_status <> 'VERIFIED_EXACT' OR (
            verbatim_quote IS NOT NULL
            AND quote_start_char IS NOT NULL
            AND quote_end_char IS NOT NULL
            AND quote_start_char >= 0
            AND quote_end_char > quote_start_char
        )
    )
);

CREATE INDEX idx_extractions_report_created ON extractions (report_id, created_at DESC);
CREATE INDEX idx_extractions_abstention     ON extractions (abstention_status);
CREATE INDEX idx_extractions_grounding      ON extractions (span_grounding_status);

-- ----------------------------------------------------------------------------
-- 4. PROTOCOL_RULES (Deterministic Hospital-Approved Tier & SLA Rules)
-- ----------------------------------------------------------------------------
CREATE TABLE protocol_rules (
    id                      UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    rule_code               VARCHAR(64)  NOT NULL UNIQUE,
    rule_name               VARCHAR(160) NOT NULL,
    finding_category        VARCHAR(64)  NOT NULL,
    modality_filter         VARCHAR(32),
    min_interval_days       INTEGER      CHECK (min_interval_days IS NULL OR min_interval_days >= 0),
    max_interval_days       INTEGER      CHECK (max_interval_days IS NULL OR max_interval_days >= 0),
    priority_tier           VARCHAR(16)  NOT NULL CHECK (priority_tier IN (
                                'URGENT_T1', 'SURVEILLANCE_T2', 'ROUTINE_T3'
                            )),
    sla_due_days            INTEGER      NOT NULL CHECK (sla_due_days >= 0),
    anchor_basis            VARCHAR(24)  NOT NULL DEFAULT 'report_signed_at' CHECK (anchor_basis IN (
                                'report_signed_at', 'case_verified_at'
                            )),
    reminder_lead_days      INTEGER      NOT NULL DEFAULT 7 CHECK (reminder_lead_days >= 0),
    escalation_grace_days   INTEGER      NOT NULL DEFAULT 7 CHECK (escalation_grace_days >= 0),
    default_assigned_role   VARCHAR(32)  NOT NULL CHECK (default_assigned_role IN (
                                'radiology_staff',
                                'physician',
                                'coordinator_nurse',
                                'clinic_nurse',
                                'admin',
                                'reviewer'
                            )),
    clinical_guideline_ref  VARCHAR(200) NOT NULL,
    version                 INTEGER      NOT NULL DEFAULT 1,
    is_active               BOOLEAN      NOT NULL DEFAULT TRUE,
    updated_by_user_id      UUID         REFERENCES users(id),
    created_at              TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at              TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_interval_bounds CHECK (
        min_interval_days IS NULL OR max_interval_days IS NULL OR min_interval_days <= max_interval_days
    )
);

CREATE INDEX idx_protocol_rules_lookup ON protocol_rules (finding_category, is_active);

-- ----------------------------------------------------------------------------
-- 5. CASES (Verified Follow-Up Tracking, Configurable Ownership & Closure)
-- ----------------------------------------------------------------------------
CREATE TABLE cases (
    id                          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    case_number                 VARCHAR(32)   NOT NULL UNIQUE,
    report_id                   UUID          NOT NULL REFERENCES reports(id),
    extraction_id               UUID          REFERENCES extractions(id),
    patient_pseudonym           VARCHAR(64)   NOT NULL,
    status                      VARCHAR(40)   NOT NULL CHECK (status IN (
                                    'PENDING_VERIFICATION',
                                    'ABSTAINED_MANUAL_REVIEW',
                                    'VERIFIED_PENDING_ACTION',
                                    'SCHEDULED',
                                    'OVERDUE',
                                    'COMPLETED_CLOSED',
                                    'UNRESOLVED_CLOSED',
                                    'DISMISSED_NO_ACTION'
                                )),
    verification_outcome        VARCHAR(32)   CHECK (verification_outcome IN (
                                    'VERIFIED_AS_EXTRACTED',
                                    'VERIFIED_WITH_EDITS',
                                    'MANUALLY_ENTERED',
                                    'NO_ACTIONABLE_FINDING',
                                    'ABSTAINED_ESCALATED'
                                )),
    verified_finding            TEXT,
    verified_category           VARCHAR(64),
    verified_anatomical_site    VARCHAR(120),
    verified_recommendation     TEXT,
    verified_timeframe_text     VARCHAR(160),
    verified_interval_days      INTEGER       CHECK (verified_interval_days IS NULL OR verified_interval_days >= 0),
    supporting_quote            TEXT,
    supporting_quote_start      INTEGER,
    supporting_quote_end        INTEGER,
    human_edited_flag           BOOLEAN       NOT NULL DEFAULT FALSE,
    protocol_rule_id            UUID          REFERENCES protocol_rules(id),
    priority_tier               VARCHAR(16)   CHECK (priority_tier IN (
                                    'URGENT_T1', 'SURVEILLANCE_T2', 'ROUTINE_T3'
                                )),
    due_date                    DATE,
    due_date_overridden         BOOLEAN       NOT NULL DEFAULT FALSE,
    due_date_override_reason    TEXT,
    assigned_role               VARCHAR(32)   NOT NULL DEFAULT 'coordinator_nurse' CHECK (assigned_role IN (
                                    'radiology_staff',
                                    'physician',
                                    'coordinator_nurse',
                                    'clinic_nurse',
                                    'admin',
                                    'reviewer'
                                )),
    owner_user_id               UUID          REFERENCES users(id),
    appointment_status          VARCHAR(32)   NOT NULL DEFAULT 'NOT_SCHEDULED' CHECK (appointment_status IN (
                                    'NOT_SCHEDULED',
                                    'ORDER_PLACED',
                                    'APPOINTMENT_BOOKED',
                                    'REFERRAL_SENT',
                                    'COMPLETED',
                                    'CANCELLED'
                                )),
    appointment_date            DATE,
    referral_reference          VARCHAR(120),
    completion_reference        VARCHAR(160),
    completion_evidence_note    TEXT,
    completed_at                TIMESTAMPTZ,
    unresolved_reason_code      VARCHAR(48)   CHECK (unresolved_reason_code IN (
                                    'PATIENT_DECLINED',
                                    'TRANSFERRED_ELSEWHERE',
                                    'CLINICIAN_CANCELLED',
                                    'UNREACHABLE_AFTER_ATTEMPTS',
                                    'APPOINTMENT_RESCHEDULED',
                                    'ALREADY_COMPLETED_EXTERNALLY',
                                    'DUPLICATE_CASE',
                                    'NOT_CLINICALLY_INDICATED'
                                )),
    unresolved_reason_note      TEXT,
    duplicate_flag              BOOLEAN       NOT NULL DEFAULT FALSE,
    duplicate_of_case_id        UUID          REFERENCES cases(id),
    duplicate_similarity_score  NUMERIC(4, 3) CHECK (
                                    duplicate_similarity_score IS NULL
                                    OR (duplicate_similarity_score >= 0.0 AND duplicate_similarity_score <= 1.0)
                                ),
    verified_by_user_id         UUID          REFERENCES users(id),
    verified_at                 TIMESTAMPTZ,
    next_required_action        VARCHAR(200),
    created_at                  TIMESTAMPTZ   NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at                  TIMESTAMPTZ   NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_override_reason_required CHECK (
        due_date_overridden = FALSE OR (due_date_override_reason IS NOT NULL AND LENGTH(TRIM(due_date_override_reason)) > 0)
    ),
    CONSTRAINT chk_unresolved_reason_required CHECK (
        status <> 'UNRESOLVED_CLOSED' OR unresolved_reason_code IS NOT NULL
    ),
    CONSTRAINT chk_completion_evidence_required CHECK (
        status <> 'COMPLETED_CLOSED' OR (completion_reference IS NOT NULL OR completion_evidence_note IS NOT NULL)
    )
);

CREATE INDEX idx_cases_worklist       ON cases (status, priority_tier, due_date);
CREATE INDEX idx_cases_role_status    ON cases (assigned_role, status);
CREATE INDEX idx_cases_owner_status   ON cases (owner_user_id, status);
CREATE INDEX idx_cases_dedup_lookup   ON cases (patient_pseudonym, verified_category, created_at DESC);
CREATE INDEX idx_cases_duplicate_flag ON cases (duplicate_flag, status);

-- ----------------------------------------------------------------------------
-- 6. CASE_STATUS_HISTORY (Append-Only Lifecycle Transition Log)
-- ----------------------------------------------------------------------------
CREATE TABLE case_status_history (
    id                  UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    case_id             UUID         NOT NULL REFERENCES cases(id) ON DELETE CASCADE,
    from_status         VARCHAR(40),
    to_status           VARCHAR(40)  NOT NULL,
    changed_by_user_id  UUID         REFERENCES users(id),
    actor_type          VARCHAR(24)  NOT NULL DEFAULT 'USER' CHECK (actor_type IN (
                            'USER', 'SYSTEM_RULE_ENGINE', 'AI_PIPELINE'
                        )),
    reason_code         VARCHAR(48),
    note                TEXT,
    metadata_json       JSONB,
    created_at          TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_case_status_history_case ON case_status_history (case_id, created_at ASC);

-- ----------------------------------------------------------------------------
-- 7. AUDIT_LOGS (Append-Only Immutable System Audit Trail)
-- ----------------------------------------------------------------------------
CREATE TABLE audit_logs (
    id                  UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    sequence_num        BIGSERIAL    NOT NULL UNIQUE,
    entity_type         VARCHAR(32)  NOT NULL CHECK (entity_type IN (
                            'REPORT', 'EXTRACTION', 'CASE', 'PROTOCOL_RULE', 'USER'
                        )),
    entity_id           UUID         NOT NULL,
    action              VARCHAR(64)  NOT NULL,
    actor_type          VARCHAR(24)  NOT NULL CHECK (actor_type IN (
                            'USER', 'AI_PIPELINE', 'SYSTEM_RULE_ENGINE'
                        )),
    actor_user_id       UUID         REFERENCES users(id),
    actor_role          VARCHAR(32),
    before_state_json   JSONB,
    after_state_json    JSONB,
    reason              TEXT,
    prev_entry_sha256   CHAR(64),
    entry_sha256        CHAR(64)     NOT NULL,
    created_at          TIMESTAMPTZ  NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_audit_logs_entity ON audit_logs (entity_type, entity_id, created_at ASC);
CREATE INDEX idx_audit_logs_action ON audit_logs (action, created_at DESC);
CREATE INDEX idx_audit_logs_actor  ON audit_logs (actor_user_id, created_at DESC);

-- ----------------------------------------------------------------------------
-- DATABASE-LEVEL IMMUTABILITY ENFORCEMENT (Blocks UPDATE / DELETE)
-- ----------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION prevent_append_only_mutation()
RETURNS TRIGGER AS $$
BEGIN
    RAISE EXCEPTION 'Append-only table % cannot be modified or deleted (operation: %)', TG_TABLE_NAME, TG_OP;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_audit_logs_immutable
    BEFORE UPDATE OR DELETE ON audit_logs
    FOR EACH ROW EXECUTE FUNCTION prevent_append_only_mutation();

CREATE TRIGGER trg_case_status_history_immutable
    BEFORE UPDATE OR DELETE ON case_status_history
    FOR EACH ROW EXECUTE FUNCTION prevent_append_only_mutation();
```

---

### 2.3 SQLite 3.40+ Local Student-Dev Compatibility Notes

For zero-Docker local student development and fast `pytest` execution, SQLAlchemy 2.0 + Alembic supports an automatic SQLite fallback (`sqlite+pysqlite:///./clearloop_dev.db`) using the exact same table and column names:

| PostgreSQL 15+ Type / Feature | SQLite Local Dev Equivalent (via SQLAlchemy `TypeDecorator`) |
|---|---|
| `UUID` (`gen_random_uuid()`) | `TEXT(36)` generated in Python via `uuid.uuid4()` |
| `JSONB` | `TEXT` serialized via `json.dumps(..., ensure_ascii=False)` (SQLite `JSON1` extension enabled by default in Python 3.11+) |
| `TIMESTAMPTZ` / `DATE` | ISO-8601 UTC `TEXT` (e.g., `2027-02-02T14:16:02+00:00` and `2027-05-03`) |
| `BIGSERIAL` (`audit_logs.sequence_num`) | `INTEGER` populated sequentially inside transaction or `AUTOINCREMENT` surrogate |
| `prevent_append_only_mutation()` trigger | Equivalent SQLite `BEFORE UPDATE` and `BEFORE DELETE` triggers calling `SELECT RAISE(ABORT, 'Append-only table cannot be modified or deleted');` |
| `PRAGMA foreign_keys = ON;` | Executed automatically on every SQLite SQLAlchemy engine `connect` event so FK constraints match PostgreSQL behavior |
