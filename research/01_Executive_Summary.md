# CareFlow AI Validation Program — Executive Summary

> **Target:** Harvard Health Systems Innovation Lab (HSIL) Hackathon 2027 (3-minute pitch + 5-minute Q&A)  
> **Program Scope:** Evidence-first synthesis of `11` research, workflow, competitor, simulation, red-team, prioritization, and field-validation deliverables (`02`–`12`).

---

## 1. Headline Strategic Verdict: **NARROW & PIVOT**

The original 6-module **"CareFlow AI"** outpatient hospital OS concept is **rejected** as over-scoped, AI-washed, commercially mis-targeted, and unbuildable without multi-year HIS integration.

We recommend a decisive pivot to **ONE narrow, high-severity, zero-HIS-write wedge**:
> **An above-the-HIS, caregiver-synced post-visit medication, red-flag, and next-visit-prep translator**—converting bilingual hospital pill stickers, discharge notes, and paper appointment slips (`ใบนัด`) into verified, large-print, audio-assisted daily schedules shared between elderly/chronic outpatients and their family caregivers via **LINE Official Account + printable cards**.

---

## 2. Why the Original 6-Module Concept Fails Red-Team Scrutiny

Rigorous cross-checking (`09`, `10`) against peer-reviewed literature, Thai MOPH/HIS realities, and market incumbents eliminates 4–5 of the original 6 modules:

1. **Red-Ocean Competition:** Single-queue ticketing, LINE OA check-in, and portals are already live in **QueQ** ([queq.me](https://www.queq.me)), hospital LINE OA + National ID kiosks, **MorProm** ([mohpromt.moph.go.th](https://mohpromt.moph.go.th)), **Siriraj Connect** ([si.mahidol.ac.th](https://www.si.mahidol.ac.th)), **Rama App** ([rama.mahidol.ac.th](https://www.rama.mahidol.ac.th)), **Chula Care** ([chulahospital.org](https://chulahospital.org)), and **Epic MyChart** ([mychart.org](https://www.mychart.org)).
2. **Severe AI-Washing & Null Clinical Evidence:**
   * **ML No-Show Prediction:** Only **2 of 50** studies beat baseline show rates ([Entropy, Jun 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7517206/)); tuned XGBoost on `>1.5M` telemedicine encounters achieved **0.115–0.123 precision** ([Telemed Rep, 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12235123/)); a *JAMIA* review found insufficient proof ML outreach beats universal SMS ([JAMIA, Feb 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9933067/)), whereas simple SMS improves attendance (**RR 1.14**, 55%–65% cheaper than calls in [Cochrane Database Syst Rev, Dec 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC6485985/)).
   * **Open-Ended Follow-Up Chatbots:** A 2025 post-discharge RCT (`n = 278`) found weekly instant messaging yielded **zero improvement** in attendance or 30-day rehospitalization (`p = 0.776`) with **4× higher non-response** ([Rev Fac Cien Med Cordoba, Dec 2025](https://pubmed.ncbi.nlm.nih.gov/41428784/)), and patient-facing symptom triage triggers **US FDA / Thai FDA SaMD** classification (`09`).
   * **BLE Indoor Wayfinding:** Zero peer-reviewed proof of missed-appointment reduction or financial ROI (`03`); a VR clinic study found **no correlation between wayfinding performance and stress** ([HERD, Oct 2022](https://pubmed.ncbi.nlm.nih.gov/35761774/)); beacon drift and renovation upkeep create permanent IT/facilities overhead (`06`, `09`).
3. **HIS Write-API Lockout & Buyer Mismatch:** Over **50%** of Thai public hospitals run on-premise `HOSxP` behind MOPH CII firewalls (`04`), while public hospitals face NHSO capitation/DRG deficits and `e-GP` procurement hurdles—meaning wait-time software yields **zero incremental public hospital revenue** (`04`, `09`).
4. **Digital Divide Exclusion:** At Siriraj Hospital (`n = 400`), **74.0%** of older adults (`≥60`) had inadequate eHealth literacy ([JMIR, Jul 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12237077/)); across `1,461` rural northeastern Thai seniors, only **14.0%** had smartphone health proficiency ([Global Health Action, Dec 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12529737/)); and chronic illness *lowered* mHealth intention (`aOR 0.63`, [JMIR Hum Factors, Mar 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC11908770/)).

---

## 3. Top 5 Ranked Problems Summary

| Rank | Problem | Freq | Sev | Unmet | Tech Feas | Adoption | Total (/25) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **Post-Visit Medication & Care Instruction Comprehension Breakdown (Elderly / Chronic / Caregiver Dyad)** | 5 | 5 | 5 | 5 | 4 | **24 / 25** |
| **2** | **Pre-Visit Readiness Failure (Fasting / Med Holds / Docs) & Missed High-Risk Post-Discharge Follow-Up** | 4 | 4 | 4 | 5 | 4 | **21 / 25** |
| **3** | **Caregiver Proxy Exclusion & Dual-User Accessibility / Consent Friction** | 4 | 4 | 4 | 3 | 4 | **19 / 25** |
| **4** | **Patient-Side Multi-Department Sequencing & "Wait-then-Rejected" Dependency Opacity** | 4 | 3 | 4 | 3 | 3 | **17 / 25** |
| **5** | **Perceived Wait-Time Opacity & Audio/Visual Queue-Call Exclusion** | 5 | 3 | 2 | 3 | 2 | **15 / 25** |

---

## 4. Recommended Wedge, MVP Scope & "What NOT to Build"

### The #1 Wedge & Hackathon MVP (`11_CareFlow_Recommendation.md`)
* **Channel:** Zero-install **LINE Official Account + WCAG 2.2 LIFF/mobile web** (reaching **56.0M Thai MAUs / 78.2% of population**, [DataReportal Digital 2025: Thailand](https://datareportal.com/reports/digital-2025-thailand)) paired with **1-click printable large-print PDF/QR cards** for non-smartphone elders.
* **Core Workflow (100% Zero-HIS-Write):**
  1. **Capture:** Caregiver or patient snaps 1–3 photos of printed hospital pill bags (`ซองยา`) and `ใบนัด` slips in LINE.
  2. **Constrained AI + Human Verification:** Multimodal OCR extracts structured fields (`drug, strength, meal timing, duration, next visit`) and renders a **side-by-side crop + extracted table** for 1-tap caregiver confirmation before scheduling.
  3. **Accessible Multi-Modal Output:** 4-slot daily visual schedule (`Morning / Noon / Evening / Bedtime` with Sun/Moon/Meal icons, `18–24px+` high-contrast text), **1-tap Thai/multilingual audio readout (`ฟังเสียง`)**, and **shared sibling/caregiver LINE cards**.
  4. **Deterministic Guardrails:** Rule-based T-72h/T-24h appointment & fasting reminders + static clinician-approved red-flag cards (*"Call 1669 / go to ER if..."*)—staying strictly outside SaMD device regulation (`09`).

### What NOT to Build
* **NO** ML no-show prediction or automated clinic overbooking.
* **NO** standalone native iOS/Android apps, single-queue check-in, or BLE indoor blue-dot wayfinding.
* **NO** exact minute-by-minute wait countdowns or live LIS triggers without real HIS contracts.
* **NO** open-ended medical Q&A chatbots, autonomous dosing advice, or nurse escalation inboxes.
* **NO** staff second-screen dashboards or HIS write-back dependencies.

---

## 5. Honest Evidence Accounting: Proven vs. Simulated vs. Unknown

| Epistemic Tier | Verified Summary |
| :--- | :--- |
| **`[Measured Evidence]` Proven Externally & Regionally** | • **41%** older-adult ED medication comprehension ([Acad Emerg Med, Nov 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11560540/)) & **47%** verbal-only recall ([Ann Emerg Med, 2020 / PMID 31439363](https://pubmed.ncbi.nlm.nih.gov/31439363/)).<br>• **53%** post-discharge med errors & **19%** ADEs across 54 studies ([Drug Saf, Jun 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7235049/)).<br>• **3.7%** causal OPD MRPs across 11 Thai hospitals (**71.4%** preventable in non-elective visits, [J Patient Saf, Jan 2021](https://pubmed.ncbi.nlm.nih.gov/28230579/)).<br>• **51.0%** older outpatient non-adherence in Malaysia, caregiver management `AOR 8.436` ([BMC Geriatr, May 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11110348/)).<br>• **36.8%** unscheduled discharge follow-up & **10.3% vs. 6.0%** 30-day readmission when missed ([J Gen Intern Med, May 2021](https://pubmed.ncbi.nlm.nih.gov/33469750/)); follow-up readmission RRR **0.68** in `≥65` HF/AMI/stroke/COPD ([JAMA Netw Open, Nov 2025](https://pubmed.ncbi.nlm.nih.gov/41186947/)).<br>• Thai senior digital divide: **74.0%** inadequate eHealth literacy at Siriraj (`PMC12237077`), **14.0%** rural smartphone proficiency (`PMC12529737`), **29.9%** fraud fear (`PMC13096040`). |
| **`[Simulated Insight — Unvalidated]`** | • Specific Thai OPD multi-department ping-pong sequences (e.g., Cashier-before-Lab, eye-dilation timing) in `05` and `08`.<br>• Specific staff sabotage behaviors, nurse/clerk interrupt frequencies, and doctor 3-bullet preferences in `06`.<br>• Exact caregiver LINE handoff workflows across escorting vs. home-care relatives in `05` and `08`. |
| **Critical Unknowns (Evidence Gaps)** | • Real-world Thai OPD discharge comprehension baseline % (`03` Gap #7).<br>• Real OCR accuracy on faded/abbreviated Thai hospital thermal pill stickers.<br>• Willingness-to-pay (WTP) across private hospitals, insurers, community pharmacies, and caregivers (`09`).<br>• Real caregiver willingness to photograph 4–8 pill bags at pharmacy exit (`12`). |

---

## 6. Product Naming Recommendation (Replacing `"CareFlow AI"`)

`"CareFlow AI"` signals generic hospital-operations SaaS and triggers AI-washing skepticism (`11`). Below is our **Top 3 Shortlist** *(pending formal trademark & domain clearance)*:
1. **`KinCue`** *(Top Pick — Global / Harvard HSIL)*: Combines **Kin** (family caregiver dyad) + **Cue** (clear medication/prep timing); warm, concise, zero AI hype.
2. **`ClearDose`** *(Runner-Up — Clinical Credibility)*: Directly names the `41%` comprehension / `53%` error problem in two unambiguous words.
3. **`KuuCare (คู่แคร์)`** *(Top Bilingual / Thailand-Native)*: Encodes *"Kuu"* (คู่ = pair/dyad) to highlight the patient–caregiver architecture for Thai families and international judges alike.

---

## 7. Immediate Next 4 Weeks Action Plan

| Week | Core Objective | Concrete Deliverables & Exit Gate |
| :---: | :--- | :--- |
| **Week 1** | **Non-PHI Primary Discovery (Patients & Caregivers)** | Execute `12_Real_User_Interview_Guide.md` with `8–12` elderly/chronic patients & `8–12` caregivers + `2` passive OPD lobby/pharmacy observations; collect `15–30` fully redacted pill-bag/slip samples. |
| **Week 2** | **Clinician, Pharmacist & Buyer Validation + OCR Test** | Interview `5–8` pharmacists/OPD nurses/clerks, `3–5` physicians, and `3–4` IT/private-OPD/insurer decision-makers. Benchmark multimodal OCR on `30` redacted Thai drug stickers. Run **Go/Pivot/Kill Gate** (`H1–H4` in `12`). |
| **Week 3** | **Constrained MVP Prototype Build** | If Gate = **GO**, build LINE OA + WCAG 2.2 LIFF prototype: photo capture → side-by-side verification card → 4-slot large-print visual/audio schedule + printable PDF + caregiver share card + deterministic prep checklist. |
| **Week 4** | **Usability Testing & Harvard HSIL 2027 Pitch Lock** | Run `5–8` think-aloud usability tests with real caregiver–elder pairs; lock validated metrics (real interview `n`, OCR accuracy %, time-to-verify), trademark/domain check on `KinCue` / `ClearDose` / `KuuCare`, and rehearse the strict **3-minute pitch + 5-minute Q&A**. |

---

## 8. Research Program Directory

* [02_Healthcare_Problem_Research.md](./02_Healthcare_Problem_Research.md) — Peer-reviewed & institutional evidence across 5 outpatient problem domains.
* [03_Evidence_and_Statistics.md](./03_Evidence_and_Statistics.md) — Verified statistics matrix and 8 explicit evidence gaps.
* [04_Hospital_Workflow_Analysis.md](./04_Hospital_Workflow_Analysis.md) — 12-stage Thai/US/SG OPD workflows, HOSxP/EHR interoperability, PDPA/SaMD constraints.
* [05_Patient_Persona_Simulations.md](./05_Patient_Persona_Simulations.md) — 5 synthetic patient & caregiver stress-test simulations (`[Simulated Insight — Unvalidated]`).
* [06_Healthcare_Worker_Simulations.md](./06_Healthcare_Worker_Simulations.md) — 4 synthetic staff burden & sabotage simulations (`[Simulated Insight — Unvalidated]`).
* [07_Competitor_Analysis.md](./07_Competitor_Analysis.md) — Competitive terrain matrix across wayfinding, queue, portals, and referral/post-visit platforms.
* [08_Patient_Journey_Map.md](./08_Patient_Journey_Map.md) — 6-stage journey map, Moments That Matter, and WCAG 2.2 / COGA / MOLD-US accessibility specs.
* [09_Critical_Review_and_Risks.md](./09_Critical_Review_and_Risks.md) — Red-team audit, 8 judge/CIO challenges, pre-mortem, and feature kill/pivot table.
* [10_Problem_Prioritization.md](./10_Problem_Prioritization.md) — Cross-agent contradictions, 1–5 scoring rubric, and ranked Top 5 problems.
* [11_CareFlow_Recommendation.md](./11_CareFlow_Recommendation.md) — Narrow & Pivot verdict, 8 decision answers, MVP spec, and 9 replacement product names.
* [12_Real_User_Interview_Guide.md](./12_Real_User_Interview_Guide.md) — PDPA-safe field interview scripts, observation tally, artifact audit, and Go/Pivot/Kill gates.
