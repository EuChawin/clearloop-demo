# Phase 4 Final Project Recommendation

**Document:** `research/phase4/29_FINAL_PROJECT_RECOMMENDATION.md`  
**Decision Outcome:** **2. PIVOT** *(Replace `BridgeDose` with **`Opp C5: SafeStep`** — Vernacular Home Fall-Hazard Vision AI & Subsidy/Micro-Fix Copilot)*  
**Status:** Recommended Final Hackathon Direction *(subject to the 14-day pre-build validation gate in [`28_TOP_TWO_VALIDATION_PLAN.md`](file:///c:/Users/annon/Desktop/CareFlow/research/phase4/28_TOP_TWO_VALIDATION_PLAN.md))*

---

## 1. Strategic Verdict: **PIVOT (`BridgeDose` → `SafeStep` / `Opp C5`)**

We **do NOT keep `BridgeDose`** solely because we spent Phase 3 designing it. Applying the official **Harvard HSIL Hackathon 2027 rubric** and its explicit theme—**"Building High-Value Health Systems: Leveraging Artificial Intelligence"**—exposes fatal strategic gaps in `BridgeDose` (`2.60 / 5.00` [52.0%]) while elevating **`Opp C5` (`SafeStep`, `4.10 / 5.00` [82.0%])** as our demonstrably strongest, most AI-justified, and most commercially/socially sustainable project:

1. **Why We Pivot Away from `BridgeDose` (`26_BRIDGEDOSE_STRESS_TEST.md`):**
   * **AI-Theme Mismatch:** Phase 3 proved AI translation/TTS risks dosing errors (`<80%` MT accuracy) and AI OCR adds rush-hour latency (`45–90+ sec` vs `<20 sec` labeling norm) and PDPA PII leakage (`83.2%` recall). Stripping AI out left `BridgeDose` as a static preset QR/MP3 lookup table—misaligned with an AI Health Systems Hackathon.
   * **Weak Business Model:** Relies on unstable NGO grants (`PMC7722309`), low migrant WTP (`>50%–75%+` uninsured), and retail pharmacies with low software WTP (`17`).
   * **Compressed Differentiation & Access Friction:** Challenged by `0.50 THB` pre-printed Burmese bags + Sharpie `1/2/3` marks, commercial *Hygeia* Burmese labels, hospital `ฉลากยาพูดได้` QR labels, 2026 English-pivoted LLMs, and high student difficulty reaching Samut Sakhon/Tak migrant clinics.

2. **Why `Opp C5` (`SafeStep`) Wins on Evidence, AI Fit, Policy & Sustainability (`27_FINAL_OPPORTUNITY_COMPARISON.md`):**
   * **Genuine, Safe Vision-AI Role:** Inspecting messy, non-uniform Thai bathrooms, elevated wooden stairs, and wet-tile glare from smartphone photos *requires* multimodal computer vision—yet inspecting **room pixels rather than patient physiology** keeps `SafeStep` **cleanly outside Thai FDA SaMD regulation**.
   * **New Phase 4 Policy Breakthrough (`MSDHS / DOP 40,000 THB Grant`):** Thailand's Ministry of Social Development and Human Security (DOP/DEP) *already funds* up to **`40,000 THB/household`** for elderly bathroom/ramp/grab-bar modifications via Bangkok `Khet` and provincial `พมจ.`/`อบต.`—and **explicitly requires photographs of hazardous areas as application proof** ([dop.go.th](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGHsLkV97HJfjPCXjQU1jA5YyoQtEXqIvwC7ad-PvtLB6ZLDidFU7QhtXlUbSEhWsWnhz6mJ-uC242XkmDgKcLP4TGyVh_BKkNSpRGi26xqvCf7pEDM0l5vmssP5N3xoTnzRd8bVL-V7BSvLxNZsfVF2bHgx4hz7w==); [ProudlyCare Guide](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGgguJeKlJtSGWPNDz1Eo089aAmTfRuWWpcqRLRt5F85wBuZwgbxAYEKznxZpUc3XHoKwRkGqk2HlfZwxLnPWRjEextukymaa0BkQgnsG1q_vQvVBSt3_tG47PfFigDJYMBkd-0tR2-yylJnHbEwyam1eWnM9yZwwZmHb-5T29Tmxkv14_ijQbiSx8ib2c=)).
   * **Superior Student Validation Access:** Every team member can test real Thai bathrooms, family elders, neighborhood senior clubs, university PT/OT clinicians, and local Bangkok `Khet`/`อบต.` offices within 14 days without hospital HIS integration or IRB lockouts.

---

## 2. Exact Problem Statement, Target Users & Proposed Solution (`SafeStep`)

### Problem Statement
> **Between 12.1% and 25.2% of Thailand's 14.29 million older adults experience home falls—concentrated in wet bathrooms, outdoor toilets, and vernacular Thai-style stairs—yet clinic paper fall screens never inspect actual living spaces, while families either miss the government's 40,000 THB housing-modification subsidy or risk unsafe DIY hardware installations.**

### Target Users
* **Primary End-Users (Operators):** Adult-child caregivers ("sandwich generation"), municipal/LAO (`อบต.`) Care Managers, and Village Health Volunteers (`อสม.`) conducting home checks on behalf of older adults.
* **Primary Beneficiaries:** Community-dwelling Thai elders (`≥60`, **14.29M / 21.71%** in 2025; especially semi-dependent seniors and prior fallers with **21%–35%** Fear of Falling).
* **Secondary Clinical/Institutional Users:** Private orthopedic/geriatric Fracture Liaison Services (FLS), health insurers, and Bangkok `Khet`/`อบต.` social welfare desks.

### Proposed MVP (`SafeStep` — Zero-HIS-Write Smartphone Web / LINE LIFF App)
1. **Guided 4-Room Capture (`Zero Faces / Zero PHI`):** Operator captures 4 standardized photos—(1) bathroom floor & shower/toilet entry, (2) toilet/squat transition, (3) bedroom-to-toilet nighttime path, (4) porch/stairs—plus a 6-item validated `Thai-FRAT` checklist (`PMID 19133516`).
2. **Vernacular Vision-AI Hazard Detector:** Multimodal Vision AI analyzes the room images against Thai vernacular risk rules (wet-tile glare, unmarked step/curb drops, dark/unlit paths, loose mats/cords, missing handrails) and renders **explainable bounding-box overlays** showing *why* each zone is dangerous.
3. **Strict Two-Tier Safety Action Engine (Non-SaMD):**
   * **Tier 1 — Immediate Zero-Risk Micro-Fixes (`<300–1,500 THB`):** Motion-sensor nightlights, fluorescent step-edge contrast tape, high-traction drainage mats, cord/slipper removal—safe for any family to apply immediately.
   * **Tier 2 — Technician-Verified Structural Hardware:** Flags grab bars, toilet risers, and ramps as **requiring on-site wall/wood-load verification** by a certified installer or municipal technician—explicitly prohibiting blind DIY drilling into rotting wood or hollow brick (`21`).
4. **Dual Funding & Fulfillment Outputs (Credible Business Model):**
   * **Equity / Public Grant Track:** One-tap generation of the **Thai MSDHS/DOP `40,000 THB` Home-Modification Application & Photo-Evidence PDF** pre-formatted for `Khet` / `พมจ.` / `อบต.` submission (removing paperwork friction for `<5,000 THB/mo` households).
   * **Commercial / Scale Track:** Curated `<500–2,000 THB` **Tier-1 Safety Kit checkout** & certified installer lead-gen via home-improvement retail partners (e.g., HomePro/SCG Eldercare models), plus B2B licensing to private geriatric/orthopedic clinics and health insurers reducing costly hip-fracture readmissions.

---

## 3. Honest Unknowns & Fallback Pivot Condition (`Opp B`)

Because **zero primary fieldwork has been completed yet**, three critical unknowns must be tested in the next 14 days (`28_TOP_TWO_VALIDATION_PLAN.md`):
1. **DOP `40,000 THB` Real Disbursement Friction:** Are Bangkok `Khet`/`อบต.` budgets actively disbursing, and will officers accept structured external photo packets?
2. **Vision-AI PT/OT Concordance:** Does Vision AI reach `≥85%` agreement with Thai PT/OT reviewers on dim, cramped Thai bathrooms without hallucinating hazards?
3. **14-Day Household Action Rate:** Do at least `≥50%` of audited households actually implement Tier-1 `<500 THB` micro-fixes within 14 days?

**Structured Fallback Rule:** If 14-day validation shows *both* that `Khet`/`อบต.` DOP pathways are frozen/unusable *and* `<20%` of households take micro-fix action (or PT/OT Vision-AI concordance falls `<70%`), we **pivot cleanly to #2 (`Opp B`: Pre-Procedure Readiness & High-Risk IPD Discharge Transition)** only if `Opp B` simultaneously clears its clinic cancellation (`≥30%`) and non-HIS QR handout (`≥2` clinics) validation gates.
