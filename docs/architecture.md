# ClearLoop Technical Architecture Overview

**Status:** Phase 7.1 Repository Foundation (`Use Case A` Initial MVP)  
**Detailed Specs:** See [`research/phase6/`](../research/phase6/PHASE6_EXECUTIVE_REPORT.md)

## 1. Stack & Monorepo Structure

- **`apps/web/` (Frontend):** Next.js 15 (App Router), TypeScript, Tailwind CSS, shadcn/ui (`Dashboard`, `Case Review`, `Case Tracking` shell).
- **`apps/api/` (Backend):** Python 3.13, FastAPI, Pydantic v2, SQLAlchemy 2.0, Alembic migrations.
- **`docker-compose.yml`:** Optional PostgreSQL 16 service (`clearloop`). **SQLite (`clearloop_dev.db`)** is the default local development database so the stack runs without Docker.

## 2. Database Foundation

All 7 Phase 6 tables are defined in SQLAlchemy and migrated in `0001_initial_schema`:
- `users`, `reports`, `extractions`, `protocol_rules`, `cases`, `case_status_history`, `audit_logs`.
- Dialect-portable types (`GUID`, `JSONType`) and dialect-specific `BEFORE UPDATE` / `BEFORE DELETE` immutability triggers enforce append-only integrity on `audit_logs` and `case_status_history`.

## 3. Clinical Safety, Privacy & Regulatory Boundaries

- **Use Case A Scope:** Tracks follow-up recommendations already documented in signed conventional radiology reports; never reads DICOM pixels or ingests unverified AI-CXR screening flags.
- **Synthetic Dev Only (`SYNTHETIC_DEV_ONLY=true`):** Development uses strictly synthetic/non-PHI test data, zero live HIS integration, and zero uploads of real clinical reports to public LLM APIs.
- **Verbatim Grounding & Deterministic Rules (Milestone 1+):** AI extractions must pass exact character-span verification (`ABSTAINED_MANUAL_REVIEW` on failure) and human verification before deterministic `protocol_rules` compute priority or `due_date`.
- **Regulatory Honesty:** Text-only operation does **not** grant automatic Thai FDA SaMD or legal exemption; formal Thai FDA classification review is required before prospective clinical deployment (see [`15_DATA_PRIVACY_AND_SAFETY.md`](../research/phase6/15_DATA_PRIVACY_AND_SAFETY.md)).
