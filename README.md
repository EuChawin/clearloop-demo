# ClearLoop — Radiology Follow-Up Coordination Platform

[![Live Demo](https://img.shields.io/badge/Demo-clearloop--demo.vercel.app-3B5BDB?style=flat-square&logo=vercel&logoColor=white)](https://clearloop-demo.vercel.app)
[![Case Study](https://img.shields.io/badge/Case_Study-Portfolio-1A1917?style=flat-square)](https://euchawin.vercel.app/projects/clearloop)
[![Next.js](https://img.shields.io/badge/Next.js-15-000000?style=flat-square&logo=nextdotjs&logoColor=white)](https://nextjs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Python%203.13-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](./LICENSE)

**Target Milestone:** Harvard Health Systems Innovation Lab (HSIL) Hackathon 2027 — Theme: *"Building High-Value Health Systems: Leveraging Artificial Intelligence"*  
**Research Philosophy:** Blank-slate, evidence-first selection separating `[Verified Research / Official Data]`, `[Competitor / Market Fact]`, `[Analytical Inference]`, and `[Assumption]`. Zero fabricated interviews, pilots, or partnerships.

```text
Signed Radiology Report (Synthetic / Non-PHI)
        │
        ▼
  [ FastAPI Extraction & Grounding Layer ]
   ├── Mandatory verbatim character-span grounding
   └── Low confidence ──► ABSTAINED_MANUAL_REVIEW
        │
        ▼
  [ Deterministic protocol_rules Engine ]
   └── Priority tier + follow-up due date
        │
        ▼
  [ Next.js 15 Coordination Queue Dashboard ]
```

---

## Development Quick Start (Phase 7.1 Foundation)

> **Safety Notice:** Local development operates strictly on **synthetic or non-PHI data only** (`SYNTHETIC_DEV_ONLY=true`), with zero live HIS integration and zero clinical use. See [`docs/architecture.md`](./docs/architecture.md) for safety and regulatory boundaries.

### Prerequisites
- **Python 3.13+** with [`uv`](https://docs.astral.sh/uv/)
- **Node.js 24+** and **npm 12+**
- *(Optional)* **Docker** if running local PostgreSQL 16 via `docker-compose.yml` (**SQLite is the default** zero-dependency local DB)

### 1. Backend (`apps/api` — FastAPI + SQLAlchemy + Alembic)

```powershell
cd apps/api
uv sync
uv run alembic upgrade head
uv run python scripts/seed_dev.py
uv run uvicorn app.main:app --reload --port 8000
```

- Health check: `http://localhost:8000/api/v1/health`
- API docs: `http://localhost:8000/api/v1/docs`
- Run backend tests: `uv run pytest -q` *(isolated temp SQLite file migrated via Alembic)*

### 2. Frontend (`apps/web` — Next.js 15 + TypeScript + Tailwind + shadcn/ui)

```powershell
cd apps/web
npm install
npm run dev
```

- Open `http://localhost:3000` (redirects to `/dashboard`)
- Lint & production build check: `npm run lint` and `npm run build`
- Optional API override: copy `apps/web/.env.local.example` to `apps/web/.env.local` (defaults to `http://localhost:8000/api/v1`).

### 3. Optional PostgreSQL 16

```powershell
docker compose up -d postgres
# Then set DATABASE_URL=postgresql+psycopg://clearloop:clearloop@localhost:5432/clearloop in apps/api/.env
# and run: cd apps/api; uv run alembic upgrade head; uv run python scripts/seed_dev.py
```

---

## Current Phase: Phase 6 — ClearLoop Build-Ready Specification & Validation Kit (`research/phase6/`)

> **Phase 6 Outcome (`SPECIFICATION LOCKED — READY FOR DISCOVERY INTERVIEWS & MILESTONE 1`):** Refines **ClearLoop** from a blank-slate concept into a constrained, build-ready clinical workflow specification. Phase 6 **separates Use Case A vs. Use Case B**—locking the initial MVP strictly onto **Use Case A (conventional signed radiology reports with clinician-documented follow-up recommendations)** while deferring raw NHSO `Inspectra CXR` screening to post-clinician sign-off in Phase 2—treats nurse-coordinator ownership as a field hypothesis tested via a **5-group neutral interview kit**, enforces **mandatory verbatim character-span grounding + `ABSTAINED_MANUAL_REVIEW`**, computes priority tiers and due dates solely via **deterministic `protocol_rules`**, explicitly rejects claiming automatic Thai FDA SaMD exemption merely from omitting DICOM pixels, and specifies a complete Next.js + FastAPI + PostgreSQL/Ollama architecture and 5-stage Go/No-Go validation plan. *(Zero application code generated yet; zero fabricated interviews or clinical outcomes.)*

| # | Deliverable | Focus |
| --- | --- | --- |
| **Exec** | [PHASE6_EXECUTIVE_REPORT.md](./research/phase6/PHASE6_EXECUTIVE_REPORT.md) | Executive synthesis of Phase 6 assumption corrections + the **7 final project commitments** (Problem, Target User, Core Workflow, Scoped MVP, Architecture, Validation Plan, Milestone 1) |
| 10 | [10_CURRENT_AND_FUTURE_HOSPITAL_WORKFLOW.md](./research/phase6/10_CURRENT_AND_FUTURE_HOSPITAL_WORKFLOW.md) | 10-step current vs. future workflow across Thai hospital tiers (`รพช.`, `รพท.`, `รพศ.`, Private), Mermaid entry/exit boundary, and detection vs. coordination separation |
| 11 | [11_INITIAL_USE_CASE_AND_USER_DEFINITION.md](./research/phase6/11_INITIAL_USE_CASE_AND_USER_DEFINITION.md) | Use Case A vs. Use Case B decision, 7 operational Q&As, and 7×7 stakeholder ownership/buyer matrix (with field-validation flags) |
| 12 | [12_STAKEHOLDER_INTERVIEW_KIT.md](./research/phase6/12_STAKEHOLDER_INTERVIEW_KIT.md) | 5 neutral bilingual interview guides (Radiologists, Referral/Quality Nurses, Administrators, Referring Physicians, Patients), Thai student outreach plan, PDPA zero-PHI consent, and coding method |
| 13 | [13_MVP_PRODUCT_REQUIREMENTS.md](./research/phase6/13_MVP_PRODUCT_REQUIREMENTS.md) | Exact 8-step closed-loop MVP spec, per-feature user-need/input/processing/output/oversight/failure matrix, exclusions, and clinical guardrails |
| 14 | [14_AI_PIPELINE_AND_EVALUATION.md](./research/phase6/14_AI_PIPELINE_AND_EVALUATION.md) | Bilingual Thai/English pipeline (`Typhoon-2`/`Qwen2.5-7B` local `Ollama`/`vLLM`), `ClearLoopExtractionV1` JSON schema, deterministic span grounder, abstention gate, deduplicator, and rules engine |
| 15 | [15_DATA_PRIVACY_AND_SAFETY.md](./research/phase6/15_DATA_PRIVACY_AND_SAFETY.md) | Open dataset audit (`MIMIC-IV-Note`, `RadGraph-XL`, `Open-i`, `INSPECT` vs. English-to-Thai gap), safe dev rules, PDPA B.E. 2562, Cybersecurity Act Sec. 49, and honest Thai FDA SaMD review path |
| 16 | [16_UI_UX_AND_DATABASE_SPECIFICATION.md](./research/phase6/16_UI_UX_AND_DATABASE_SPECIFICATION.md) | Low-friction wireframes for Views A–D + Admin drawers, 6-role configurable RBAC, Mermaid ER diagram, and complete PostgreSQL/SQLite DDL with append-only audit triggers |
| 17 | [17_BUILD_ROADMAP_AND_TECH_STACK.md](./research/phase6/17_BUILD_ROADMAP_AND_TECH_STACK.md) | Recommended stack, monorepo blueprint, `/api/v1` REST contracts, AI/backend module map, 19-case test matrix, and Week 1–5 Milestones 1–3 |
| 18 | [18_VALIDATION_AND_SUCCESS_CRITERIA.md](./research/phase6/18_VALIDATION_AND_SUCCESS_CRITERIA.md) | Stratified EN/TH-EN/TH AI metrics, workflow/impact formulas, 5-stage Go/No-Go gates (Synthetic → Expert Annotation → Usability → Conditional Silent Mode → Conditional Pilot), and pivot triggers |

---

## Final Committed Direction: **`ClearLoop`** (`research/final_direction/`)

> **Committed Project:** **`ClearLoop`** — An **above-the-HIS, PDPA-compliant closed-loop radiology & NHSO AI-CXR follow-up safety net** owned by hospital **Quality/Referral Nurse Coordinators (`ศูนย์ประสานงานส่งต่อ`) and TB/NCD Clinic Nurses**, combining citation-grounded bilingual Thai/English clinical NLP with deterministic 3-tier noise suppression, CSV order reconciliation, and consented Village Health Volunteer (`อสม.`) outreach. Selected from **21 blank-slate problems** (`57/60` screening; `18.5/20` HSIL rubric) after hostile Red-Team testing eliminated prior concepts (`CareFlow`, `KinCue`, `BridgeDose`, `SafeStep`) and hospital alternatives (`CDI/TDRG`, `Health Link Synthesis`, `OR/Endoscopy DOSC`).

| # | Deliverable | Focus |
| --- | --- | --- |
| **Exec** | [FINAL_EXECUTIVE_RECOMMENDATION.md](./research/final_direction/FINAL_EXECUTIVE_RECOMMENDATION.md) | Decisive team-ready executive brief covering Sections A–H for **`ClearLoop`** |
| 01 | [01_HEALTHCARE_PROBLEM_LANDSCAPE.md](./research/final_direction/01_HEALTHCARE_PROBLEM_LANDSCAPE.md) | 21 blank-slate healthcare delivery problems across 5 categories & First-Pass Filter to Top 9 |
| 02 | [02_RESEARCH_AND_EVIDENCE_BASE.md](./research/final_direction/02_RESEARCH_AND_EVIDENCE_BASE.md) | Thailand & global primary research dossier across the Top 9 shortlisted problem spaces |
| 03 | [03_EXISTING_SOLUTIONS_AND_COMPETITORS.md](./research/final_direction/03_EXISTING_SOLUTIONS_AND_COMPETITORS.md) | Thai & global competitors (`Inspectra CXR`, `Looloo PresScribe`, `Health Link`), `Olive AI`/`Epic Sepsis` failure lessons, & whitespace |
| 04 | [04_AI_OPPORTUNITY_ANALYSIS.md](./research/final_direction/04_AI_OPPORTUNITY_ANALYSIS.md) | 9 AI applications audited across datasets, accuracy, PDPA/CII & Thai/US FDA SaMD boundaries |
| 05 | [05_OPPORTUNITY_SCREENING_AND_DECISION.md](./research/final_direction/05_OPPORTUNITY_SCREENING_AND_DECISION.md) | 21 → 9 → 4 → 1 funnel, 12-criteria & HSIL `/20` rubric matrices, & full `F4` Red-Team interrogation log |
| 06 | [06_FINAL_PROBLEM_AND_SOLUTION.md](./research/final_direction/06_FINAL_PROBLEM_AND_SOLUTION.md) | Complete `ClearLoop` problem statement, workflow (5 `F4` mitigations), healthcare impact & competitive moat |
| 07 | [07_MVP_AND_TECHNICAL_ARCHITECTURE.md](./research/final_direction/07_MVP_AND_TECHNICAL_ARCHITECTURE.md) | Zero-HIS-write MVP, exclusions, Mermaid architecture, `MIMIC-IV-Note`/`RadGraph-XL` datasets, Thai-VPC models & 90s demo |
| 08 | [08_VALIDATION_AND_ADOPTION_STRATEGY.md](./research/final_direction/08_VALIDATION_AND_ADOPTION_STRATEGY.md) | Who uses/benefits/pays/approves, 4-stage non-fabricated validation plan, risk register & 6 falsifiable kill criteria |
| 09 | [09_HACKATHON_PITCH_AND_JUDGE_PREPARATION.md](./research/final_direction/09_HACKATHON_PITCH_AND_JUDGE_PREPARATION.md) | Official HSIL `/20` mapping, demo blueprint, 407-word timed 3-minute pitch script & 10 toughest judge Q&As |

---

## Earlier Exploratory Archives (Phases 1–5 — Superseded by Blank-Slate `final_direction/`)

### Phase 5: SafeStep Real-World Feasibility & Validation (`research/phase5/`)

> **Phase 5 Outcome: `CONDITIONAL GO (Constrained Hybrid MVP)`** — Audits Thailand's DOP elderly housing programme (**updated to `up to 60,000 THB` in FY2570**, strictly means-tested for poor 60+, `39,403` homes in 7 yrs, mandatory `ประชาคม` & `กองช่าง` `ปร.4/ปร.5` inspection—**not** auto-submission), defines hard smartphone CV limits & a 5-stage Hybrid Visual-Evidence + User-Gate + Deterministic Rule architecture, replaces Phase 4's underpowered `n=15–20` thresholds with a 4-tier validation protocol, and identifies **urban/suburban Thai adult-child caregivers (`25–50 yrs`)** starting with zero-drilling `<300–1,500 THB` Tier-1 micro-fixes as the most defensible first user segment.

| # | Deliverable | Focus |
| --- | --- | --- |
| **Exec** | [PHASE5_EXECUTIVE_REPORT.md](./research/phase5/PHASE5_EXECUTIVE_REPORT.md) | Leadership synthesis of all Phase 5 reality corrections, redefined MVP, direct answers to all 6 Final Decision Questions, and Verified Facts vs. Assumptions vs. Recommendations |
| 30 | [30_GOVERNMENT_WORKFLOW_VERIFICATION.md](./research/phase5/30_GOVERNMENT_WORKFLOW_VERIFICATION.md) | Official MSDHS/DOP audit (`60,000 THB` FY2570 ceiling vs. `40,000 THB` DEP disability fund), office responsibilities (`Khet`/`อบต.`/`พมจ.`/`ศพส.`), and verified Mermaid workflow map |
| 31 | [31_COMPUTER_VISION_FEASIBILITY.md](./research/phase5/31_COMPUTER_VISION_FEASIBILITY.md) | Physics/sensor limits (monocular depth, Night-Mode brightening, invisible wet DCOF & hidden wall substrates), 12-hazard A/B/C/D classification, and false-negative analysis |
| 32 | [32_AI_ARCHITECTURE_AND_SAFETY.md](./research/phase5/32_AI_ARCHITECTURE_AND_SAFETY.md) | 5-approach comparison (*HomeSafe-Bench* `34.7%` F1 vs. `98.0%` human), safe Hybrid VLM+User Gate+Rule architecture, and clinical safety metrics (Sensitivity, FNR, FPR, $\kappa_w$, $\kappa_F$) |
| 33 | [33_VALIDATION_PROTOCOL.md](./research/phase5/33_VALIDATION_PROTOCOL.md) | Clopper-Pearson statistical critique of Phase 4 (`17/20` CI `62.1%–96.8%`), redesigned 4-tier validation protocol, and 6-stakeholder User/Beneficiary/Payer/Approver analysis |
| 34 | [34_MVP_SCOPE_AND_FINAL_GO_NO_GO.md](./research/phase5/34_MVP_SCOPE_AND_FINAL_GO_NO_GO.md) | Verified Thai & international alternatives (`SCG`, `HomePro`, `Thai-FRAT`, `STEADI`, `HomeFit`, `HomeFAST`, `Jukebox`, `SmartPeep`/`Kepler`/`Kubo`), redefined smallest credible MVP + exclusions, and 6 Final Decision answers |

---

## Phase 4: Final MVP Challenge & Opportunity Comparison (`research/phase4/`)

> **Phase 4 Outcome: `PIVOT` (`BridgeDose` → `Opp C5: SafeStep`)** — Stress-testing `BridgeDose` against the official HSIL 2027 AI rubric, real substitutes (`0.50 THB` Burmese bags, *Hygeia*, `ฉลากยาพูดได้`, 2026 LLMs), and grant-only sustainability exposed a `2.60/5.00` fit, while uncovering Thailand's **MSDHS/DOP `40,000 THB` home-modification grant (which requires hazard photos)** elevated **`Opp C5: SafeStep` (`4.10/5.00`)** as our strongest AI-justified project, gated on a 14-day Top-2 validation sprint (`Opp C5` vs. `Opp B`).

| # | Deliverable | Focus |
| --- | --- | --- |
| **Exec** | [PHASE4_EXECUTIVE_REPORT.md](./research/phase4/PHASE4_EXECUTIVE_REPORT.md) | Executive synthesis of the `BridgeDose` stress test, HSIL 2027 rubric evaluation, MSDHS/DOP discovery, and 14-day Top-2 validation roadmap |
| 26 | [26_BRIDGEDOSE_STRESS_TEST.md](./research/phase4/26_BRIDGEDOSE_STRESS_TEST.md) | 9-question critical stress test of `BridgeDose`, 7 Phase 3 risk vectors, and Harvard HSIL 2027 AI-theme paradox audit |
| 27 | [27_FINAL_OPPORTUNITY_COMPARISON.md](./research/phase4/27_FINAL_OPPORTUNITY_COMPARISON.md) | Weighted comparison (`Opp C5`, `Opp B`, `Opp C2`, `BridgeDose`, `Opp A`) mapped to the 10 official HSIL criteria (`20-pt` rubric) |
| 28 | [28_TOP_TWO_VALIDATION_PLAN.md](./research/phase4/28_TOP_TWO_VALIDATION_PLAN.md) | Practical 14-day student field & prototype validation plan for #1 `Opp C5` (`SafeStep`) and #2 `Opp B` with strict Go/Abandon gates |
| 29 | [29_FINAL_PROJECT_RECOMMENDATION.md](./research/phase4/29_FINAL_PROJECT_RECOMMENDATION.md) | Explicit `PIVOT` recommendation (`SafeStep` problem, users, Vision-AI MVP, safety tiers, dual business model, unknowns & fallback) |

---

## Phase 3: Final Problem & Solution Selection (`research/phase3/`) — *Superseded by Phase 4 Pivot*

> **Committed Direction:** Narrowed **Opp C6 — `BridgeDose`**: A zero-PII, offline-capable audio-pictogram medication instruction bridge solving Thai-only drug-bag incomprehension and unsafe machine translation (`<80%` accuracy) for Burmese-speaking migrant outpatients and their dispensing pharmacists/MHWs *(pending 2-week pre-build Go/No-Go field validation)*.

| # | Deliverable | Focus |
| --- | --- | --- |
| **Final** | [PHASE3_FINAL_DECISION.md](./research/phase3/PHASE3_FINAL_DECISION.md) | Team-ready decision brief starting with the committed problem, target users, MVP, risks, and Go/No-Go triggers |
| 22 | [22_FINAL_OPPORTUNITY_DECISION.md](./research/phase3/22_FINAL_OPPORTUNITY_DECISION.md) | 6-dimension evaluation of all 8 candidates and explicit reasons for rejecting the other 7 |
| 23 | [23_SELECTED_SOLUTION_CONCEPT.md](./research/phase3/23_SELECTED_SOLUTION_CONCEPT.md) | `BridgeDose` problem statement, target users, value proposition, user journey, competitive differentiation, and honest AI justification |
| 24 | [24_MVP_SCOPE_AND_ARCHITECTURE.md](./research/phase3/24_MVP_SCOPE_AND_ARCHITECTURE.md) | Exact MVP scope, exclusions, stateless zero-PII PWA architecture, PDPA/non-SaMD boundaries, and 3-minute demo scenario |
| 25 | [25_VALIDATION_AND_SUCCESS_METRICS.md](./research/phase3/25_VALIDATION_AND_SUCCESS_METRICS.md) | Independent 6-question self-critique, 3 biggest failure risks, 2-week validation plan, 5 measurable KPIs, and abandonment criteria |

---

## Phase 2: Independent Real-World Research & Validation (`research/phase2/`)

> **Important Note:** Phase 2 does **not** assume Phase 1 or its proposed **KinCue** pivot is correct. It audits Phase 1 claims against original primary sources, actively investigates disconfirming evidence, explores 6 alternative healthcare opportunities, prepares neutral 7-group field interview guides, and compares 8 opportunities across 13 criteria without forcing a premature winner.

| # | Deliverable | Focus |
| --- | --- | --- |
| **Exec** | [PHASE2_EXECUTIVE_REPORT.md](./research/phase2/PHASE2_EXECUTIVE_REPORT.md) | 8-section synthesis (what we believed, Phase 1 vs. Phase 2 evidence reset, KinCue assessment, alternatives, next interview plan, decision tree) + *"WHAT WE KNOW, WHAT WE THINK, AND WHAT WE STILL NEED TO VERIFY"* |
| 13 | [13_REAL_WORLD_EVIDENCE_AUDIT.md](./research/phase2/13_REAL_WORLD_EVIDENCE_AUDIT.md) | Re-verification of 15 headline Phase 1 claims against original sources (flagging Western ED/inpatient extrapolations, Thai RDU findings, and outdated/nuanced stats) |
| 14 | [14_CAREFLOW_PROBLEM_REVALIDATION.md](./research/phase2/14_CAREFLOW_PROBLEM_REVALIDATION.md) | Thailand-first reassessment of all 7 original CareFlow problem domains (frequency, affected groups, solutions, sufficiency, student hackathon fit) |
| 15 | [15_KINCUE_HYPOTHESIS_VALIDATION.md](./research/phase2/15_KINCUE_HYPOTHESIS_VALIDATION.md) | Supporting AND disconfirming investigation of KinCue (Thai RDU standards, Thai OCR limits, `3.3%` app retention, `35.5%` solo/spouse elders, PDPA/SaMD) |
| 16 | [16_ALTERNATIVE_HEALTHCARE_OPPORTUNITIES.md](./research/phase2/16_ALTERNATIVE_HEALTHCARE_OPPORTUNITIES.md) | 6 alternative Thailand-first opportunities (*Yaa Chud*/PIMs, Rural Early CKD, Post-Stroke Home Rehab, VHV/อสม. Workflow, Home Fall-Hazard Audit, Migrant Language/Rights Nav) |
| 17 | [17_COMPETITOR_AND_SOLUTION_LANDSCAPE.md](./research/phase2/17_COMPETITOR_AND_SOLUTION_LANDSCAPE.md) | Thai & international solutions across 6 categories (including live Thai LINE OCR apps `OonJai`, `CareCircle Thailand`, and `RDU รู้เรื่องยา`) |
| 18 | [18_REAL_USER_INTERVIEW_KIT.md](./research/phase2/18_REAL_USER_INTERVIEW_KIT.md) | PDPA Zero-PHI consent protocol, 7 neutral non-leading bilingual interview guides, note-taking template, and thematic coding method *(see `21` & Executive Report for 2 added guides & probes needed)* |
| 19 | [19_OPPORTUNITY_COMPARISON.md](./research/phase2/19_OPPORTUNITY_COMPARISON.md) | Transparent 13-criteria side-by-side scoring of all 8 opportunities with confidence ratings and no forced winner |
| 20 | [20_MVP_EXPERIMENT_OPTIONS.md](./research/phase2/20_MVP_EXPERIMENT_OPTIONS.md) | 4 lightweight, zero-HIS-integration falsifiable MVP experiments with quantitative Go vs. Kill/Pivot criteria |
| 21 | [21_OPEN_QUESTIONS_AND_RESEARCH_GAPS.md](./research/phase2/21_OPEN_QUESTIONS_AND_RESEARCH_GAPS.md) | Independent Wave 2 cross-agent audit, contradictions/corrections, clinical/IT unknowns, and decision-changing empirical triggers |

---

## Phase 1: Initial Exploration & Simulations (`research/`)

| # | Deliverable | Primary Agent | Focus |
|---|---|---|---|
| 01 | [Executive Summary](./research/01_Executive_Summary.md) | Agent 8 | Phase 1 verdict (`NARROW & PIVOT` to KinCue — later audited and challenged in Phase 2) |
| 02 | [Healthcare Problem Research](./research/02_Healthcare_Problem_Research.md) | Agent 1 | Literature synthesis across 5 outpatient domains |
| 03 | [Evidence and Statistics](./research/03_Evidence_and_Statistics.md) | Agent 1 | Structured statistics matrix and initial evidence gaps |
| 04 | [Hospital Workflow Analysis](./research/04_Hospital_Workflow_Analysis.md) | Agent 2 | End-to-end Thai & international OPD workflows, `HOSxP`/EHR constraints, PDPA/HIPAA/SaMD |
| 05 | [Patient Persona Simulations](./research/05_Patient_Persona_Simulations.md) | Agent 3 | 5 synthetic patient/caregiver simulations *([AI Simulation — Phase 1])* |
| 06 | [Healthcare Worker Simulations](./research/06_Healthcare_Worker_Simulations.md) | Agent 4 | 4 synthetic staff role simulations *([AI Simulation — Phase 1])* |
| 07 | [Competitor Analysis](./research/07_Competitor_Analysis.md) | Agent 6 | Initial competitor terrain across wayfinding, queues, portals, and care navigation |
| 08 | [Patient Journey Map](./research/08_Patient_Journey_Map.md) | Agent 5 | 6-stage outpatient journey map, failure loops, and WCAG 2.2 accessibility specs |
| 09 | [Critical Review and Risks](./research/09_Critical_Review_and_Risks.md) | Agent 7 | Phase 1 Red-Team critique across 8 Harvard HSIL judge/CIO challenges |
| 10 | [Problem Prioritization](./research/10_Problem_Prioritization.md) | Agent 8 | Phase 1 prioritization rubric & Top 5 ranking |
| 11 | [CareFlow Recommendation](./research/11_CareFlow_Recommendation.md) | Agent 8 | Phase 1 KinCue recommendation & 9 product naming alternatives |
| 12 | [Real User Interview Guide](./research/12_Real_User_Interview_Guide.md) | Agent 8 | Phase 1 field validation guide (superseded by Phase 2 `18_REAL_USER_INTERVIEW_KIT.md`) |
