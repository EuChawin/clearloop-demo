# ClearLoop Phase 6 — Engineering Build Roadmap, Tech Stack & API Specification

**Document:** `research/phase6/17_BUILD_ROADMAP_AND_TECH_STACK.md`  
**Role:** P6-4 — UI/UX, Database & Engineering Build Roadmap Architect (Phase 6, Harvard HSIL Hackathon 2027)  
**Companion Specification:** [`16_UI_UX_AND_DATABASE_SPECIFICATION.md`](file:///c:/Users/annon/Desktop/CareFlow/research/phase6/16_UI_UX_AND_DATABASE_SPECIFICATION.md)  
**Baseline Alignment:** [`07_MVP_AND_TECHNICAL_ARCHITECTURE.md`](file:///c:/Users/annon/Desktop/CareFlow/research/final_direction/07_MVP_AND_TECHNICAL_ARCHITECTURE.md) and [`FINAL_EXECUTIVE_RECOMMENDATION.md`](file:///c:/Users/annon/Desktop/CareFlow/research/final_direction/FINAL_EXECUTIVE_RECOMMENDATION.md)  
**Scope:** **Target Engineering Blueprint (No Application Code Generated Yet)** for **Use Case A** (Signed radiology report import → grounded bilingual extraction + abstention → human verification → deterministic `protocol_rules` → configurable role-owned follow-up tracking → immutable `audit_logs`).

---

## 1. Recommended Student-Team Technology Stack & Rationale

| Layer | Recommended Technology | Rationale for Student Team & Hospital Safety Alignment |
|---|---|---|
| **Frontend Web App** | **Next.js 15 (App Router)** + **TypeScript 5** + **Tailwind CSS** + **`shadcn/ui`** (Radix UI primitives) | TypeScript interfaces map 1-to-1 to FastAPI Pydantic schemas; `shadcn/ui` provides accessible keyboard-navigable dialogs, tables, badges, and drawers out of the box without custom CSS overhead; clean split-view rendering for bilingual Thai/English UTF-8 text. |
| **Backend & AI Orchestration** | **Python 3.11+** + **FastAPI** + **Pydantic v2** + **SQLAlchemy 2.0** + **Alembic** | Single Python runtime unifies REST APIs, LLM JSON schema validation, exact Unicode offset grounding, deterministic rule evaluation, and `pytest` eval scripts. Pydantic v2 enforces strict DTO validation on all inputs/outputs. |
| **Relational Database** | **PostgreSQL 15+** (Docker Compose primary) + **SQLite 3.40+** (zero-config local dev & `pytest` fallback) | PostgreSQL delivers `JSONB`, `UUID`, `PERCENTILE_CONT`, and PL/pgSQL immutability triggers (`trg_audit_logs_immutable`, `trg_case_status_history_immutable`). SQLAlchemy custom `TypeDecorator`s allow seamless SQLite execution during offline student dev and CI unit testing. |
| **AI Extraction Adapter** | **Pluggable `BaseExtractorAdapter`**:<br>1. **Local Sovereign Adapter:** `Ollama` or `vLLM` serving **`scb10x/typhoon2-qwen2.5-7b-instruct`** or **`Qwen2.5-7B-Instruct`**<br>2. **Gated Dev Adapter:** Cloud API adapter strictly tagged **`SYNTHETIC_DEV_ONLY`** | Local `Ollama`/`vLLM` guarantees zero cross-border PHI leakage (PDPA Sec. 28 & NCSA CII compliance) and handles Thai/English medical code-switching in 16–24 GB VRAM. The `SYNTHETIC_DEV_ONLY` cloud adapter allows students on laptops without GPUs to run synthetic benchmarks only when `CLEARLOOP_ALLOW_SYNTHETIC_CLOUD=true` and an explicit synthetic attestation flag is set. |
| **Deterministic Safety & Workflow Engines** | Pure Python modules: **`SpanGrounder`**, **`AbstentionGate`**, **`ProtocolEngine`**, **`CaseDeduplicator`**, **`AuditService`** | Zero black-box ML in clinical tiering, due-date calculation, duplicate scoring, or escalation. Every rule decision is deterministic, unit-testable, and reproducible. |
| **Testing & Evaluation Harness** | **`pytest`** + **`httpx`** (API, rules, grounding, abstention, bilingual eval) + **`Vitest`** (UI components) + **`Playwright`** (E2E thin-slice smoke tests) | Automated gate ensures extraction recall, span-grounding precision, due-date boundary correctness, RBAC isolation, and DB trigger immutability on every pull request. |

---

## 2. Proposed Repository & Folder Structure (Blueprint Only)

*(Status: Architectural blueprint for Milestone 1 initialization; none of the directories below are generated in Phase 6.)*

```text
clearloop/
├── docker-compose.yml                  # Postgres 15, FastAPI API, Next.js Web, optional Ollama service
├── .env.example                        # Non-secret environment template (DB URL, LLM_PROVIDER, JWT settings)
├── README.md                           # Local setup, seed synthetic data, and test commands
├── docs/
│   ├── architecture.md                 # Safety, Thai FDA SaMD review & PDPA boundary summary
│   └── demo_walkthrough.md             # Synthetic 90-second Harvard HSIL demo script
├── apps/
│   ├── api/                            # Python 3.11+ FastAPI Backend
│   │   ├── pyproject.toml
│   │   ├── alembic.ini
│   │   ├── alembic/
│   │   │   └── versions/               # Schema migrations matching 16_UI_UX_AND_DATABASE_SPECIFICATION.md
│   │   ├── app/
│   │   │   ├── main.py                 # FastAPI entrypoint, CORS, exception handlers
│   │   │   ├── config.py               # Pydantic BaseSettings (env flags, SYNTHETIC_DEV_ONLY guard)
│   │   │   ├── db/
│   │   │   │   ├── session.py          # SQLAlchemy 2.0 engine (Postgres + SQLite PRAGMA foreign_keys=ON)
│   │   │   │   ├── types.py            # Dialect-agnostic UUID & JSONB TypeDecorators
│   │   │   │   └── models.py           # ORM models: users, reports, extractions, protocol_rules, cases, case_status_history, audit_logs
│   │   │   ├── auth/
│   │   │   │   ├── jwt.py              # Password hashing (Argon2/bcrypt) & JWT token issuance
│   │   │   │   └── rbac.py             # Dependency guards for all 6 roles
│   │   │   ├── schemas/                # Pydantic v2 Request/Response DTOs
│   │   │   │   ├── auth.py
│   │   │   │   ├── report.py
│   │   │   │   ├── extraction.py
│   │   │   │   ├── case.py
│   │   │   │   ├── protocol_rule.py
│   │   │   │   └── metrics.py
│   │   │   ├── pipeline/               # Single-responsibility AI & Deterministic Modules
│   │   │   │   ├── preprocessor.py     # UTF-8 NFC normalization, SHA-256 hash, PHI pattern guard
│   │   │   │   ├── llm_adapter.py      # BaseExtractorAdapter + OllamaAdapter + SyntheticCloudDevAdapter
│   │   │   │   ├── prompts.py          # Versioned Thai/English Use Case A extraction prompt templates
│   │   │   │   ├── span_grounder.py    # Exact substring & Unicode offset verifier
│   │   │   │   ├── abstention_gate.py  # Routes ungrounded / low-conf / malformed outputs to ABSTAINED_MANUAL_REVIEW
│   │   │   │   ├── protocol_engine.py  # Deterministic matching against protocol_rules -> priority_tier & due_date
│   │   │   │   ├── deduplicator.py     # Patient pseudonym + category + timeframe window similarity checker
│   │   │   │   └── sla_scheduler.py    # Deterministic overdue sweep (VERIFIED_PENDING_ACTION / SCHEDULED -> OVERDUE)
│   │   │   ├── services/
│   │   │   │   ├── audit_service.py    # Append-only audit_logs + SHA-256 hash chaining
│   │   │   │   ├── report_service.py   # Single/batch import + extraction orchestration
│   │   │   │   ├── case_service.py     # Verification, edits, overrides, completion, unresolved closure
│   │   │   │   └── metrics_service.py  # Aggregations for Dashboard KPIs & Reporting View
│   │   │   ├── routers/
│   │   │   │   ├── auth.py
│   │   │   │   ├── reports.py
│   │   │   │   ├── cases.py
│   │   │   │   ├── protocol_rules.py
│   │   │   │   ├── metrics.py
│   │   │   │   └── admin.py
│   │   │   └── seeds/
│   │   │       └── seed_demo_data.py   # Seeds 6 role users, default protocol_rules, and 15 synthetic reports
│   │   └── tests/
│   │       ├── conftest.py
│   │       ├── test_span_grounder.py
│   │       ├── test_abstention_gate.py
│   │       ├── test_protocol_engine.py
│   │       ├── test_deduplicator.py
│   │       ├── test_rbac_and_audit.py
│   │       └── test_api_thin_slice.py
│   └── web/                            # Next.js 15 App Router Frontend
│       ├── package.json
│       ├── tsconfig.json
│       ├── next.config.ts
│       ├── src/
│       │   ├── app/
│       │   │   ├── layout.tsx
│       │   │   ├── login/page.tsx
│       │   │   ├── dashboard/page.tsx
│       │   │   ├── cases/[caseId]/review/page.tsx
│       │   │   ├── cases/[caseId]/page.tsx
│       │   │   ├── reports/reporting/page.tsx
│       │   │   └── admin/rules/page.tsx
│       │   ├── components/
│       │   │   ├── layout/             # TopNav, RoleBadge, ImportReportDrawer
│       │   │   ├── dashboard/          # KpiStrip, WorklistTabs, FilterBar, CaseTable, PriorityBadge
│       │   │   ├── review/             # ReportTextHighlighter, ExtractionForm, ProtocolRulePreview, VerificationActions
│       │   │   ├── tracking/           # AssignmentCard, DueDateOverrideModal, CompletionForm, UnresolvedClosureForm, DuplicateBanner
│       │   │   ├── reporting/          # ModalityDeptChart, OverdueAgingTable, WorkloadTable, AiTelemetryPanel
│       │   │   ├── audit/              # AuditTimeline, JsonDiffDrawer
│       │   │   └── ui/                 # shadcn/ui accessible primitives
│       │   ├── lib/
│       │   │   ├── api-client.ts       # Typed fetch wrapper with auth token handling
│       │   │   ├── types.ts            # Shared TypeScript interfaces matching Pydantic DTOs
│       │   │   └── hotkeys.ts          # Keyboard shortcuts (J/K/V/E/N/A/Q)
│       │   └── tests/
│       │       ├── unit/               # Vitest component & highlight-offset unit tests
│       │       └── e2e/                # Playwright thin-slice smoke tests
└── eval/
    ├── datasets/
    │   ├── clearloop_th_synth_v1.jsonl # 100% synthetic bilingual Thai/EN Use Case A gold set
    │   └── mimic_openi_adapter.py      # Loader for de-identified public English radiology benchmarks
    ├── run_eval.py                     # Computes Extraction Recall, F1, Citation Precision, Abstention Rate
    └── reports/                        # Generated markdown/JSON evaluation summaries
```

---

## 3. REST API Design Specification (`/api/v1`)

All endpoints require Bearer JWT authentication (except `POST /api/v1/auth/login` and `GET /api/v1/health`) and enforce RBAC against `users.role`. Every state-changing endpoint atomically writes to `audit_logs` inside the same database transaction.

### 3.1 Endpoint Contract Table

| Domain | Method & Path | Allowed Roles | Request DTO Summary | Response DTO Summary | Audit Log `action` |
|---|---|---|---|---|---|
| **Health** | `GET /api/v1/health` | Public | None | `{ status, db_dialect, llm_provider }` | None |
| **Auth / Users** | `POST /api/v1/auth/login` | Public | `{ username, password }` | `{ access_token, token_type, user }` | `USER_LOGIN` |
| **Auth / Users** | `GET /api/v1/auth/me` | All 6 roles | None | `{ id, username, display_name, role, department }` | None |
| **Auth / Users** | `GET /api/v1/users` | All 6 roles | Query: `?role=&is_active=true` | `UserSummary[]` (for owner dropdowns) | None |
| **Auth / Users** | `POST /api/v1/users` | `admin` | `{ username, display_name, email, password, role, department }` | `UserSummary` (`201 Created`) | `USER_CREATED` |
| **Auth / Users** | `PATCH /api/v1/users/{user_id}` | `admin` | `{ role?, department?, is_active? }` | `UserSummary` | `USER_UPDATED` |
| **Reports** | `POST /api/v1/reports/import/single` | `radiology_staff`, `physician`, `coordinator_nurse`, `clinic_nurse`, `admin` | `{ external_report_id, patient_pseudonym, modality, department_origin, signed_at, report_language, report_text, synthetic_attestation: true, auto_extract: true }` | `{ report, extraction?, initial_case? }` | `REPORT_IMPORTED` (+ `AI_EXTRACTION_COMPLETED` or `AI_ABSTAINED`) |
| **Reports** | `POST /api/v1/reports/import/batch` | `radiology_staff`, `admin`, `coordinator_nurse` | Multipart CSV/JSON file + `synthetic_attestation=true` | `{ import_batch_id, total_rows, imported_count, skipped_duplicates, failed_rows[] }` | `REPORT_BATCH_IMPORTED` + per-report `REPORT_IMPORTED` |
| **Reports** | `GET /api/v1/reports` | All 6 roles | Query: `?processing_status=&modality=&page=&page_size=` | `PaginatedResponse<ReportSummary>` | None |
| **Reports** | `GET /api/v1/reports/{report_id}` | All 6 roles | Path `report_id` | `{ report, extractions[], linked_cases[] }` | None |
| **Reports** | `POST /api/v1/reports/{report_id}/extract` | `radiology_staff`, `physician`, `admin` | `{ model_provider?, prompt_version? }` | `{ extraction, case }` | `AI_EXTRACTION_COMPLETED` / `AI_ABSTAINED` |
| **Cases (Queue)** | `GET /api/v1/cases` | All 6 roles | Query: `?tab=pending_review\|active\|overdue\|closed&status=&assigned_role=&owner_user_id=&priority_tier=&modality=&department_origin=&duplicate_flag=&abstained_only=&search=&page=&page_size=` | `PaginatedResponse<CaseListItem>` | None |
| **Cases (Detail)** | `GET /api/v1/cases/{case_id}` | All 6 roles | Path `case_id` | `{ case, report, extraction, protocol_rule, duplicate_candidate?, status_history[], audit_logs[] }` | None |
| **Case Review** | `POST /api/v1/cases/{case_id}/verify` | `radiology_staff`, `physician`, `coordinator_nurse`, `clinic_nurse`, `reviewer`, `admin` | `{ verification_outcome, verified_finding, verified_category, verified_anatomical_site, verified_recommendation, verified_timeframe_text, verified_interval_days, supporting_quote, supporting_quote_start, supporting_quote_end, assigned_role?, owner_user_id?, override_due_date?, override_reason? }` | `CaseDetail` (updated with deterministic `protocol_rule_id`, `priority_tier`, `due_date`, `duplicate_flag`) | `CASE_VERIFIED` (+ `CASE_EDITED` if `human_edited_flag=true`) |
| **Case Review** | `POST /api/v1/cases/{case_id}/dismiss` | `radiology_staff`, `physician`, `coordinator_nurse`, `clinic_nurse`, `reviewer`, `admin` | `{ reason_code: 'NOT_CLINICALLY_INDICATED' \| 'ALREADY_COMPLETED_EXTERNALLY' \| 'DUPLICATE_CASE', note }` | `CaseDetail` (`status = 'DISMISSED_NO_ACTION'`) | `CASE_DISMISSED` |
| **Case Review** | `POST /api/v1/cases/{case_id}/abstain` | `radiology_staff`, `physician`, `coordinator_nurse`, `clinic_nurse`, `reviewer`, `admin` | `{ target_role?, note }` | `CaseDetail` (`status = 'ABSTAINED_MANUAL_REVIEW'`) | `CASE_ABSTAINED_ESCALATED` |
| **Case Review** | `POST /api/v1/cases/manual-from-report/{report_id}` | `radiology_staff`, `physician`, `coordinator_nurse`, `clinic_nurse`, `admin` | Same payload as `/verify` (`verification_outcome = 'MANUALLY_ENTERED'`) | `CaseDetail` (`201 Created`) | `CASE_MANUALLY_CREATED` |
| **Case Tracking** | `PATCH /api/v1/cases/{case_id}/assignment` | `coordinator_nurse`, `clinic_nurse`, `physician`, `admin` | `{ assigned_role, owner_user_id? }` | `CaseDetail` | `OWNER_REASSIGNED` |
| **Case Tracking** | `PATCH /api/v1/cases/{case_id}/appointment` | `coordinator_nurse`, `clinic_nurse`, `physician`, `admin` | `{ appointment_status, appointment_date?, referral_reference?, next_required_action? }` | `CaseDetail` | `APPOINTMENT_UPDATED` |
| **Case Tracking** | `POST /api/v1/cases/{case_id}/override-due-date` | `coordinator_nurse`, `clinic_nurse`, `physician`, `admin` | `{ new_due_date, reason }` (min 10 chars) | `CaseDetail` (`due_date_overridden = true`) | `DUE_DATE_OVERRIDDEN` |
| **Case Tracking** | `POST /api/v1/cases/{case_id}/complete` | `coordinator_nurse`, `clinic_nurse`, `physician`, `admin` | `{ completion_reference, completion_evidence_note?, completed_at }` | `CaseDetail` (`status = 'COMPLETED_CLOSED'`) | `CASE_COMPLETED` |
| **Case Tracking** | `POST /api/v1/cases/{case_id}/close-unresolved` | `coordinator_nurse`, `clinic_nurse`, `physician`, `admin` | `{ unresolved_reason_code, unresolved_reason_note }` | `CaseDetail` (`status = 'UNRESOLVED_CLOSED'`) | `CASE_UNRESOLVED_CLOSED` |
| **Duplicates** | `GET /api/v1/cases/{case_id}/duplicates` | All 6 roles | Path `case_id` | `{ current_case, candidate_matches: DuplicateCandidate[] }` | None |
| **Duplicates** | `POST /api/v1/cases/{case_id}/resolve-duplicate` | `coordinator_nurse`, `clinic_nurse`, `physician`, `admin` | `{ resolution: 'LINK_AS_DUPLICATE' \| 'MARK_DISTINCT', target_case_id?, note }` | `CaseDetail` | `DUPLICATE_RESOLVED` |
| **Protocol Rules** | `GET /api/v1/protocol-rules` | All 6 roles | Query: `?is_active=true` | `ProtocolRule[]` | None |
| **Protocol Rules** | `POST /api/v1/protocol-rules` | `admin` | `{ rule_code, rule_name, finding_category, modality_filter?, min_interval_days?, max_interval_days?, priority_tier, sla_due_days, anchor_basis, reminder_lead_days, escalation_grace_days, default_assigned_role, clinical_guideline_ref }` | `ProtocolRule` (`201 Created`) | `RULE_CREATED` |
| **Protocol Rules** | `PATCH /api/v1/protocol-rules/{rule_id}` | `admin` | Partial fields above + `is_active?` | `ProtocolRule` (increments `version`) | `RULE_UPDATED` |
| **Protocol Rules** | `POST /api/v1/protocol-rules/preview` | All 6 roles | `{ finding_category, modality, interval_days, signed_at }` | `{ matched_rule?, priority_tier, calculated_due_date, default_assigned_role, fallback_required }` | None |
| **Reporting** | `GET /api/v1/metrics/dashboard-kpis` | All 6 roles | Query: `?assigned_role=&owner_user_id=` | `{ pending_review, abstained_review, active_followup, overdue, closed_30d }` | None |
| **Reporting** | `GET /api/v1/metrics/reporting` | All 6 roles | Query: `?days=90` | `{ by_modality_dept[], median_days_to_completion, overdue_aging[], staff_workload[], ai_telemetry, unresolved_breakdown[] }` | None |
| **Audit & Admin** | `GET /api/v1/audit-logs` | `reviewer`, `admin`, `physician`, `coordinator_nurse` | Query: `?entity_type=&entity_id=&action=&page=&page_size=` | `PaginatedResponse<AuditLogEntry>` | None |
| **Audit & Admin** | `POST /api/v1/admin/sla-sweep` | `admin`, `coordinator_nurse` | `{ reference_date? }` (optional override for deterministic demo/test clock) | `{ transitioned_to_overdue_count, case_ids[] }` | `SLA_OVERDUE_ESCALATED` |

### 3.2 Key Request & Constrained AI Extraction DTO Contracts

```python
# Constrained JSON Schema emitted by llm_adapter.py and verified by span_grounder.py
class RawExtractionPayload(BaseModel):
    actionable_finding_present: bool
    finding_summary: str | None = None
    finding_category: Literal[
        "pulmonary_nodule",
        "lung_mass",
        "presumptive_tb",
        "pleural_effusion",
        "incidental_abdominal",
        "vascular_aneurysm",
        "other_actionable",
        "none",
    ]
    anatomical_site: str | None = None
    recommended_action: str | None = None
    quoted_timeframe_text: str | None = None
    parsed_interval_days: int | None = Field(default=None, ge=0, le=3650)
    certainty: Literal["definite", "hedged_uncertain", "negated", "unknown"]
    prior_comparison: Literal["new", "worsening", "stable", "resolved", "not_mentioned"]
    verbatim_quote: str | None = None
    timeframe_quote: str | None = None
    ai_confidence: float = Field(ge=0.0, le=1.0)
```

*Note on offset generation:* LLMs are notoriously unreliable at counting character indices directly. Therefore, `RawExtractionPayload` requires the LLM to emit exact `verbatim_quote` (and optional `timeframe_quote`) substrings, and `span_grounder.py` deterministically computes `quote_start_char` and `quote_end_char` against NFC-normalized `reports.report_text`—rejecting to `ABSTAINED_MANUAL_REVIEW` if zero exact matches exist or if multiple ambiguous matches cannot be disambiguated.

---

## 4. Main UI Pages, Component Map & AI Pipeline Module Breakdown

### 4.1 Frontend Page & Component Map (`apps/web`)

| Route | View Spec (`16`) | Key Components | Primary API Calls |
|---|---|---|---|
| `/login` | Auth Entry | `LoginForm`, role demo switcher (dev mode only) | `POST /api/v1/auth/login` |
| `/dashboard` | **View A: Follow-up Dashboard** | `KpiStrip`, `WorklistTabs`, `FilterBar`, `CaseTable`, `PriorityBadge`, `DuplicateBadge`, `ImportReportDrawer` | `GET /api/v1/metrics/dashboard-kpis`, `GET /api/v1/cases`, `POST /api/v1/reports/import/*` |
| `/cases/[caseId]/review` | **View B: Case Review Split-View** | `ReportTextHighlighter` (offset renderer + drag-to-select span capture), `AbstentionBanner`, `ExtractionForm`, `ProtocolRulePreview`, `VerificationActionBar`, `AuditTimeline` | `GET /api/v1/cases/{id}`, `POST /api/v1/protocol-rules/preview`, `POST /api/v1/cases/{id}/verify`, `POST /api/v1/cases/{id}/dismiss`, `POST /api/v1/cases/{id}/abstain` |
| `/cases/[caseId]` | **View C: Case Tracking Detail** | `VerifiedObligationHeader`, `DuplicateAlertBanner` + `DuplicateCompareModal`, `AssignmentCard`, `DueDateOverrideModal`, `AppointmentForm`, `CompletionForm`, `UnresolvedClosureForm`, `AuditTimeline` | `GET /api/v1/cases/{id}`, `PATCH /api/v1/cases/{id}/assignment`, `PATCH /api/v1/cases/{id}/appointment`, `POST /api/v1/cases/{id}/override-due-date`, `POST /api/v1/cases/{id}/complete`, `POST /api/v1/cases/{id}/close-unresolved`, `POST /api/v1/cases/{id}/resolve-duplicate` |
| `/reports/reporting` | **View D: Reporting & Quality** | `ExecutiveKpiRow`, `ModalityDeptVolumeTable`, `OverdueAgingBreakdown`, `StaffWorkloadTable`, `AiTelemetryCards`, `UnresolvedReasonChart` | `GET /api/v1/metrics/reporting` |
| `/admin/rules` | **Protocol Rules Admin** | `ProtocolRulesTable`, `ProtocolRuleEditorModal`, `AuditLogInspector` | `GET /api/v1/protocol-rules`, `POST /api/v1/protocol-rules`, `PATCH /api/v1/protocol-rules/{id}` |

### 4.2 Single-Responsibility Backend & AI Pipeline Modules

```text
Report Input ──► [1. preprocessor.py] ──► [2. llm_adapter.py] ──► [3. span_grounder.py]
                                                                            │
   ┌────────────────────────────────────────────────────────────────────────┘
   ▼
[4. abstention_gate.py]
   ├──(Ungrounded / Low Conf / Schema Error)──► Case(status='ABSTAINED_MANUAL_REVIEW')
   ├──(Verified Negated / No Actionable)──────► Report(processing_status='NO_ACTIONABLE_FINDING')
   └──(Grounded Actionable Candidate)─────────► Case(status='PENDING_VERIFICATION')
                                                        │
                                              [Human Review in View B]
                                                        │
                                                        ▼
                                            [5. protocol_engine.py] ──► [6. deduplicator.py]
                                                        │                        │
                                                        └───────────┬────────────┘
                                                                    ▼
                                                    Case(status='VERIFIED_PENDING_ACTION')
                                                                    │
                                                          [7. audit_service.py]
```

1. **`preprocessor.py`:** Normalizes `report_text` with Unicode `NFC`, preserves newlines cleanly, computes `report_text_sha256`, rejects empty payloads, and runs a defensive regex PHI tripwire (warning/blocking if raw 13-digit Thai Citizen IDs appear in synthetic dev imports).
2. **`llm_adapter.py`:** Defines `BaseExtractorAdapter.extract(report_text, modality, language) -> AdapterResult`.
   - `OllamaAdapter` / `VLLMAdapter`: Runs `scb10x/typhoon2-qwen2.5-7b-instruct` or `Qwen2.5-7B-Instruct` locally with JSON mode (`format="json"` / `guided_json`) and `temperature=0.0`.
   - `SyntheticCloudDevAdapter`: Raises `RuntimeError` unless `CLEARLOOP_ALLOW_SYNTHETIC_CLOUD=true` AND `synthetic_attestation=True` on the report batch; clearly tagged `SYNTHETIC_DEV_ONLY` in `extractions.model_provider`.
3. **`span_grounder.py`:** Validates `RawExtractionPayload` quotes against the exact `reports.report_text` stored in DB:
   - Step A: Exact character match (`report_text.find(verbatim_quote)`).
   - Step B: Whitespace-collapsed match *only* to locate candidate region, then maps back to exact original `quote_start_char` / `quote_end_char` so `report_text[start:end] == verbatim_quote` is **always** an exact substring invariant.
   - Step C: If `0` matches (hallucinated/paraphrased quote) → returns `span_grounding_status = 'FAILED_MISMATCH'`.
4. **`abstention_gate.py`:** Deterministic gate routing to `ABSTAINED_MANUAL_REVIEW` whenever ANY condition triggers:
   - JSON schema validation fails or adapter times out;
   - `actionable_finding_present == True` AND `span_grounding_status != 'VERIFIED_EXACT'`;
   - `ai_confidence < 0.70` (configurable threshold);
   - `certainty == 'hedged_uncertain'` AND `recommended_action` implies follow-up but `parsed_interval_days is None` and `quoted_timeframe_text is None`;
   - `certainty == 'negated'` conflicts with an explicit follow-up instruction (`"recommend"`, `"follow up"`, `"นัดติดตาม"`).
5. **`protocol_engine.py`:** Pure deterministic rule matcher. Queries active `protocol_rules` matching `verified_category` (and `modality_filter` if non-null, preferring modality-specific rule over wildcard `NULL` rule), checks `min_interval_days <= verified_interval_days <= max_interval_days`, and computes `due_date = anchor_date + timedelta(days=sla_due_days)`. Returns `RuleEvaluationResult` with full rule provenance.
6. **`deduplicator.py`:** Searches open/active cases (`status NOT IN ('DISMISSED_NO_ACTION')`) sharing `patient_pseudonym` and `verified_category` within a `180`-day lookback window (excluding `self.id`). Computes deterministic `duplicate_similarity_score` based on category match (`0.50`), anatomical site match (`0.25`), and token overlap (`0.25`). Sets `duplicate_flag = True` and `duplicate_of_case_id` when score `>= 0.75`.
7. **`sla_scheduler.py`:** Deterministic daily sweep (or manual `POST /api/v1/admin/sla-sweep`) transitioning `cases` where `status IN ('VERIFIED_PENDING_ACTION', 'SCHEDULED')` and `due_date < reference_date` to `status = 'OVERDUE'`, writing `case_status_history` (`actor_type = 'SYSTEM_RULE_ENGINE'`) and `audit_logs` (`SLA_OVERDUE_ESCALATED`).
8. **`audit_service.py`:** Single choke point for inserting `audit_logs` rows, assigning sequential `sequence_num`, computing `entry_sha256 = sha256(prev_entry_sha256 + entity_type + entity_id + action + after_state_json + created_at)`, and enforcing transaction atomicity.

---

## 5. Comprehensive Test Case Matrix

| Test Category | ID | Scenario & Input | Expected Outcome & Assertions |
|---|---|---|---|
| **Span Grounding & Abstention** | `TC-SG-01` | Exact verbatim English quote `"8 mm solid nodule in RUL, cannot rule out early primary neoplasm. Recommend 3-month follow-up LDCT chest."` | `span_grounding_status == 'VERIFIED_EXACT'`, `report_text[quote_start_char:quote_end_char] == verbatim_quote`, `abstention_status == 'ACCEPTED_FOR_REVIEW'`. |
| **Span Grounding & Abstention** | `TC-SG-02` | LLM paraphrases `"8 mm solid RUL nodule"` instead of `"8 mm solid nodule in RUL"` | `span_grounding_status == 'FAILED_MISMATCH'`, `abstention_status == 'ABSTAINED_MANUAL_REVIEW'`, `abstention_reason == 'span_grounding_failed'`, case created in `ABSTAINED_MANUAL_REVIEW`. |
| **Span Grounding & Abstention** | `TC-SG-03` | Malformed LLM JSON or missing `verbatim_quote` when `actionable_finding_present == True` | `abstention_status == 'ABSTAINED_MANUAL_REVIEW'`, raw output preserved in `extractions.raw_llm_output_json`, `audit_logs` records `AI_ABSTAINED`. |
| **Span Grounding & Abstention** | `TC-SG-04` | Valid quote but `ai_confidence == 0.58` (`< 0.70` gate) | Routed to `ABSTAINED_MANUAL_REVIEW` with `abstention_reason == 'low_confidence'`. |
| **Thai/English Bilingual Extraction** | `TC-BI-01` | Code-switched report: `"Findings: 6 mm RUL nodule, cannot rule out early neoplasm; แนะนำ repeat LDCT chest 3 mo (แพทย์ ER นัดติดตาม)"` | Extracts `pulmonary_nodule`, `RUL`, `certainty='hedged_uncertain'`, `parsed_interval_days=90`, exact Thai+English UTF-8 offsets verified (`NFC` codepoints accurate across multi-byte Thai characters). |
| **Thai/English Bilingual Extraction** | `TC-BI-02` | Thai-only TB suspicion: `"พบจุดผิดปกติที่ปอดขวาบน สงสัยวัณโรคปอด แนะนำส่งเสมหะตรวจ AFB และพบแพทย์ภายใน 7 วัน"` | Extracts `presumptive_tb`, `parsed_interval_days=7`, exact Thai substring offsets verified, previews `RULE-TB-URGENT-7D` (`URGENT_T1`). |
| **Thai/English Bilingual Extraction** | `TC-BI-03` | Double negation / hedged exception: `"No acute pneumonia; however 9 mm LLL nodule cannot be excluded—recommend CT chest in 1 month."` | Does NOT misclassify as negated normal; `actionable_finding_present=True`, `certainty='hedged_uncertain'`, `parsed_interval_days=30`. |
| **Thai/English Bilingual Extraction** | `TC-BI-04` | Benign stable prior: `"No active pulmonary infiltrate. Calcified granuloma at LLL, stable compared to 2024 film. No follow-up needed."` | `certainty='negated'` / `prior_comparison='stable'`, `actionable_finding_present=False`, `reports.processing_status='NO_ACTIONABLE_FINDING'`. |
| **Deterministic Protocol & Due Date** | `TC-PR-01` | `pulmonary_nodule`, `interval_days=90`, `signed_at=2027-02-02`, `anchor_basis='report_signed_at'` | Matches `RULE-PULM-NODULE-90D`, `priority_tier='SURVEILLANCE_T2'`, `due_date='2027-05-03'`. |
| **Deterministic Protocol & Due Date** | `TC-PR-02` | Leap year boundary: `signed_at=2028-02-29`, `sla_due_days=365` | Deterministically computes `due_date='2029-02-28'` (standard timedelta `+365 days`), no crash on Feb 29. |
| **Deterministic Protocol & Due Date** | `TC-PR-03` | Tie-breaking specificity: two active rules for `pulmonary_nodule`; Rule A has `modality_filter='CT_CHEST'`, Rule B has `modality_filter=NULL` | `protocol_engine.py` deterministically selects modality-specific Rule A (`CT_CHEST`). |
| **Deterministic Protocol & Due Date** | `TC-PR-04` | Manual due-date override with empty `reason` | Rejected with `422 Unprocessable Entity` by Pydantic + DB `chk_override_reason_required` constraint. |
| **Duplicate Detection Edge Cases** | `TC-DD-01` | Same `patient_pseudonym='PT-88419'`, same `verified_category='pulmonary_nodule'`, same `anatomical_site='RUL'` within 14 days | `duplicate_flag=True`, `duplicate_of_case_id` points to earlier open case, `duplicate_similarity_score >= 0.75`. |
| **Duplicate Detection Edge Cases** | `TC-DD-02` | Same `patient_pseudonym='PT-88419'`, same category `'pulmonary_nodule'`, **different** `anatomical_site='LLL'` vs `'RUL'` | Similarity score `< 0.75`; does NOT auto-flag as duplicate (or flagged low-priority distinct site). |
| **Duplicate Detection Edge Cases** | `TC-DD-03` | Same patient + same site, but prior case was `COMPLETED_CLOSED` 210 days ago (`> 180` day window) | Treated as new surveillance cycle (`duplicate_flag=False`). |
| **RBAC & Audit Immutability** | `TC-SEC-01` | `coordinator_nurse` calls `POST /api/v1/protocol-rules` | Returns `403 Forbidden`; zero mutation in `protocol_rules`. |
| **RBAC & Audit Immutability** | `TC-SEC-02` | `radiology_staff` calls `POST /api/v1/cases/{id}/complete` | Returns `403 Forbidden`. |
| **RBAC & Audit Immutability** | `TC-SEC-03` | Direct SQL `UPDATE audit_logs SET action='TAMPERED'` or `DELETE FROM case_status_history` | Database trigger raises exception (`Append-only table ... cannot be modified or deleted`). |
| **RBAC & Audit Immutability** | `TC-SEC-04` | Reviewer edits `verified_interval_days` from `90` to `30` during verification | `cases.human_edited_flag == True`, `verification_outcome == 'VERIFIED_WITH_EDITS'`, `audit_logs` contains both `before_state_json` (`90`) and `after_state_json` (`30`). |
| **E2E Thin Slice (Playwright)** | `TC-E2E-01` | Login → Import single bilingual report → Open Review Split-View → Verify quote highlight → Save & Verify → Open Tracking Detail → Mark Completed with `completion_reference` | Case moves `PENDING_VERIFICATION` → `VERIFIED_PENDING_ACTION` → `COMPLETED_CLOSED`, KPI counts update, `audit_logs` timeline shows 4 sequential entries. |

---

## 6. Prioritized Week-by-Week Build Roadmap & Milestones

### 6.1 4-Person Student Team Role Split

| Team Role | Owned Modules & Responsibilities |
|---|---|
| **1. Backend, Database & Rules Lead** | PostgreSQL/SQLite schema + Alembic migrations, FastAPI routers, JWT/RBAC, `protocol_engine.py`, `sla_scheduler.py`, `audit_service.py`, `case_service.py`. |
| **2. AI / NLP & Evaluation Lead** | `preprocessor.py`, `llm_adapter.py` (`Ollama` `Typhoon-2`/`Qwen2.5` + `SYNTHETIC_DEV_ONLY` guard), `span_grounder.py`, `abstention_gate.py`, `deduplicator.py`, `eval/run_eval.py`. |
| **3. Frontend UI/UX Lead** | Next.js 15 App Router, `shadcn/ui`, Dashboard (View A), Split-View Quote Highlighter & manual span selector (View B), Tracking Detail (View C), Reporting charts (View D), keyboard shortcuts. |
| **4. Product, Clinical Synthetic Data & QA Lead** | Authoring `clearloop_th_synth_v1.jsonl` (100+ bilingual synthetic reports + gold labels), hospital-style `protocol_rules` seed catalog, Playwright E2E tests, 90-second Harvard HSIL demo script & UX timing checks. |

### 6.2 Week-by-Week Execution Plan

#### Milestone 1 (Weeks 1–2): End-to-End Working Thin Slice
**Goal:** Complete one unbroken, auditable path from synthetic report import through AI extraction, human verification, deterministic rule calculation, dashboard tracking, and loop completion.

- **Week 1 — Foundation, Schema & AI Grounding Core:**
  - Initialize monorepo (`apps/api`, `apps/web`, `docker-compose.yml` with Postgres 15).
  - Implement all 7 DB tables, constraints, and immutability triggers (`16_UI_UX_AND_DATABASE_SPECIFICATION.md`) via Alembic + SQLite test fixture.
  - Build `auth` (JWT + 6 configurable roles) and `audit_service.py`.
  - Implement `preprocessor.py`, `OllamaAdapter` (`Qwen2.5-7B-Instruct` / `Typhoon-2`), `span_grounder.py`, and `abstention_gate.py`.
  - Seed default `protocol_rules` (8 core lung/thoracic/incidental rules) and `users`.
- **Week 2 — Thin-Slice API & UI Loop:**
  - Implement `POST /reports/import/single`, `POST /cases/{id}/verify`, `POST /cases/{id}/dismiss`, `POST /cases/{id}/complete`, `GET /cases`, and `POST /protocol-rules/preview`.
  - Build Next.js **Dashboard (View A)**, **Case Review Split-View (View B)** with yellow/blue exact-offset quote highlights, and **Case Tracking Detail (View C)** with completion confirmation.
  - **Milestone 1 Definition of Done (DoD):**
    1. All Milestone 1 `pytest` tests (`TC-SG-01..04`, `TC-PR-01..04`, `TC-SEC-01..04`) pass on both SQLite and PostgreSQL.
    2. A user can paste a bilingual synthetic report in the UI, watch AI extract + ground exact quotes (or abstain cleanly on failure), verify in Split-View with live Protocol Rule Preview, see the case in Dashboard with computed `due_date`, and close it with a `completion_reference`—with every step recorded in `audit_logs`.

#### Milestone 2 (Weeks 3–4): Deduplication, Reporting & Synthetic Bilingual Eval Suite
**Goal:** Add operational resilience (batch import, duplicate detection, SLA overdue engine, unresolved closures, quality reporting) and run quantitative AI evaluation.

- **Week 3 — Batch Import, Deduplication & Exception Workflows:**
  - Implement `POST /reports/import/batch` (CSV/JSON) and UI Import Drawer (Tab 2).
  - Implement `deduplicator.py` + `resolve-duplicate` endpoint + Side-by-Side Duplicate Alert Banner in View C.
  - Implement `override-due-date`, `close-unresolved` (all 8 reason codes), `sla_scheduler.py` (`POST /admin/sla-sweep`), and manual span-selection highlighting on View B Left Pane for `ABSTAINED_MANUAL_REVIEW` cases.
- **Week 4 — Reporting View, Protocol Rules Admin & Eval Harness:**
  - Implement `GET /metrics/reporting` and build **View D (Reporting & Quality Monitoring)** + **Protocol Rules Admin (`/admin/rules`)**.
  - Finalize `eval/clearloop_th_synth_v1.jsonl` (100+ synthetic Thai/English edge cases covering double negation, hedging, prior-stability, and missing timeframes) + `eval/run_eval.py`.
  - Run offline benchmark evaluating Extraction Recall (`target >= 95%`), F1 (`target >= 88%`), and Span Grounding Citation Precision (`target >= 99%`).
  - **Milestone 2 Definition of Done (DoD):**
    1. Duplicate detection (`TC-DD-01..03`) and bilingual test cases (`TC-BI-01..04`) pass.
    2. Reporting view displays live modality/dept volume, median completion time, overdue aging, workload distribution, and AI telemetry (correction rate, abstention rate, rejected false positives).
    3. Reproducible eval report generated in `eval/reports/` confirming zero ungrounded quotes pass the `abstention_gate.py`.

#### Milestone 3 (Week 5): Usability Polish, Security Hardening & Hackathon Demo Readiness
**Goal:** Eliminate click friction, verify accessibility, lock down security/PDPA guards, and rehearse the live demonstration.

- **Week 5 — Polish, E2E Verification & Demo Freeze:**
  - Add keyboard triage shortcuts (`J`/`K`/`V`/`E`/`N`/`A`/`Q`), bilingual UI polish, and WCAG contrast verification on priority badges.
  - Run `Playwright` E2E thin-slice suite (`TC-E2E-01`) + timed nurse-triage click-count audit (`<= 3` clicks to verify, `<= 2` clicks to mark completed).
  - Verify `SYNTHETIC_DEV_ONLY` cloud adapter lock (fails closed when disabled) and run full `audit_logs` hash-chain integrity check.
  - Prepare `seed_demo_data.py` with 4 contrasting synthetic cases (Normal/Stable Suppressed, Buried Bilingual Nodule, Urgent Presumptive TB, and Ungrounded Abstention) for the 90-second Harvard HSIL Hackathon live walkthrough.
  - **Milestone 3 Definition of Done (DoD):**
    1. Zero failing tests across `pytest`, `Vitest`, and `Playwright` on a clean `docker compose up` build.
    2. Full 90-second live demo runs end-to-end offline/locally using `Ollama` with zero external network calls and zero placeholder data.
