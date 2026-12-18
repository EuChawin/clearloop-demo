# Phase 4 Real-World Validation Plan: Top Two Opportunities (`Opp C5` vs. `Opp B`)

**Document:** `research/phase4/28_TOP_TWO_VALIDATION_PLAN.md`  
**Scope:** Practical, zero-HIS-integration 14-day student validation sprint for **#1 `Opp C5` (`SafeStep` — Vernacular Home Fall-Hazard Vision AI & Subsidy/Micro-Fix Copilot)** and **#2 `Opp B` (Pre-Procedure Readiness & High-Risk IPD Discharge Transition)**.  
**Epistemic Rule:** **Zero real-world interviews, DOP disbursements, PT/OT concordance scores, or hospital audits have been performed yet.** Do not treat any assumption below as validated until real data is collected.

---

## 1. Validation Plan for #1: `Opp C5` (`SafeStep`) — Weighted Score `4.10 / 5.00`

### 1.1 Most Dangerous Assumptions That Could Invalidate `Opp C5`
1. **MSDHS/DOP `40,000 THB` Grant Bottleneck:** `[Unvalidated Hypothesis]` Although the MSDHS/DOP `40,000 THB` home-modification subsidy legally exists (`dop.go.th`), local Bangkok `Khet` / `อบต.` offices may be severely backlogged, out of FY budget, or reject third-party smartphone photo packets—reopening the "action–funding chasm" for `<5,000 THB/mo` households (`64.2%`, `PMC13096040`).
2. **Low Family Action Rate on Micro-Fixes:** `[Unvalidated Hypothesis]` Even when shown a `<500 THB` shopping list (motion nightlights, anti-slip mats, threshold contrast tape), families or stubborn elders (`Pantong 2024`) may take zero physical action within 14 days.
3. **Vision-AI Accuracy & Liability on Real Thai Homes:** `[Unvalidated Hypothesis]` Dim rural/urban Thai bathrooms, glossy wet tiles, and clutter may cause Vision AI to miss key hazards or misclassify wall structures for grab-bar recommendations.
4. **Commercial Willingness-to-Pay (WTP):** `[Unvalidated Hypothesis]` Adult children or private clinics/insurers may view home audits as a "nice-to-have" rather than something worth paying for or bundling into safety kits.

### 1.2 Who to Speak To & Where to Reach Them (Student-Realistic Channels)
| Target Stakeholder | Sample Target | Where a Student Team Can Reach Them in Thailand (2 Weeks) |
| :--- | :---: | :--- |
| **Bangkok `Khet` / Provincial `อบต.` Social Welfare & LAO Care Managers (`CM`)** | `4–6` | Walk-in / scheduled visits to 2–3 local Bangkok District Social Welfare Offices (`ฝ่ายพัฒนาชุมชนและสวัสดิการสังคม สำนักงานเขต`) or nearby suburban `อบต.` / `รพ.สต.` LTC Care Manager desks. |
| **Thai Physical / Occupational Therapists (PT/OT) & Geriatric Nurses** | `3–4` | University PT/OT departments (e.g., Mahidol, Chulalongkorn, Thammasat faculty/senior clinicians) or community rehabilitation clinics. |
| **Elderly Households (`≥60`) & Adult-Child Caregivers** | `12–15` dyads | Team members' extended families, neighborhood senior clubs (`ชมรมผู้สูงอายุ`), temple community mornings, and university alumni/parent networks (covering both urban condos/townhouses and older wooden/tiled homes). |

### 1.3 Neutral, Non-Leading Interview Questions
* **For `Khet` / `อบต.` Social Welfare Officers & Care Managers:**
  1. *"In the past 12 months, roughly how many elderly households applied for the MSDHS/DOP housing modification subsidy (`งบปรับสภาพบ้านผู้สูงอายุ 40,000 บาท`) in this district, and how many were actually completed?"*
  2. *"Walk me through the last application that got delayed or rejected—what part of the survey, photo evidence, landlord consent, or contractor step slowed it down?"*
  3. *"When a low-income elder does not qualify or is waiting for the `40,000 THB` grant, what happens in the meantime?"*
* **For Elders (`60+`) & Adult-Child Caregivers:**
  1. *"Think back to the last time you or your parent slipped, stumbled, or felt unsteady at home—where exactly did it happen, and what was the floor/lighting like?"*
  2. *"What changes, if any, have you tried making in the bathroom or stairs so far? What stopped you from fixing other areas?"*
  3. *"Have you ever heard of or applied for the district `40,000 THB` home-repair subsidy for seniors? If yes, what happened?"*
  4. *(For urban caregivers)* *"How did you decide what anti-slip mat, nightlight, or grab bar to buy last time—and who installed it?"*
* **For PT / OT Clinicians:**
  1. *"When you inspect a patient's home photos vs. an in-person home visit, what hazards are consistently visible in photos versus what can only be verified physically?"*
  2. *"Which bathroom or bedroom changes actually reduce falls safely when done by family members vs. requiring a trained technician?"*

### 1.4 Simple MVP / Prototype Test (Zero Hospital Integration)
* **Step 1 — Real Thai Room Photo Benchmark (`n = 15–20` Real Homes):** Ask `15–20` consenting households (zero faces/IDs) to submit 4 guided photos (bathroom floor/threshold, toilet access, night path, stairs). Run a constrained Vision-AI prototype (prompted strictly with `Thai-FRAT` + environmental hazard definitions) to flag hazards, then score outputs blindly against **2–3 Thai PT/OT reviewers** as gold standard.
* **Step 2 — 14-Day Micro-Fix Action & DOP Packet Test (`n = 8–10` Households + `2` `Khet`/`อบต.` Officers):** Hand `8–10` audited families a simple prioritized **Tier-1 `<500 THB` Micro-Fix Guide** (motion nightlight, contrast tape, mat/clutter removal; strictly excluding DIY wall-drilled grab bars) and hand `2` `Khet`/`อบต.` officers a sample **DOP `40,000 THB` Photo-Evidence PDF** generated from real hazardous-room photos (redacted) to test administrative acceptance.

### 1.5 Success vs. Failure Thresholds (`Opp C5`)
| Validation Metric | **GO Threshold (Lock `Opp C5`)** | **ABANDON / PIVOT TO `Opp B` Trigger** |
| :--- | :--- | :--- |
| **PT/OT Hazard Concordance** | **≥85%** concordance on top-3 environmental hazards across `15–20` real homes AND **100%** compliance separating Tier-1 DIY vs. Tier-2 technician-verified grab bars. | **<70%** concordance in dim Thai bathrooms (Vision AI unreliable on real room lighting). |
| **DOP / LAO or Commercial Channel Pull** | `≥2` `Khet`/`อบต.` officers confirm the auto-generated photo-evidence packet cuts intake/documentation friction **OR** `≥40%` of urban caregivers express clear WTP/purchase intent for a vetted safety-kit/clinic referral. | **0** `Khet`/`อบต.` offices accept external photo packets (funds frozen/inaccessible) **AND** `<20%` urban caregiver interest. |
| **14-Day Micro-Fix Action Rate** | **≥50%** of audited households complete `≥1` Tier-1 physical action (lighting, threshold tape, mat, clutter removal) within 14 days. | **<20%** take any action even on `<300 THB` fixes (pure elder refusal). |

---

## 2. Validation Plan for #2: `Opp B` (Pre-Procedure Readiness & High-Risk IPD Discharge) — Weighted Score `3.30 / 5.00`

### 2.1 Most Dangerous Assumptions That Could Invalidate `Opp B`
1. **Unproven Routine Thai OPD Prep Failure Rate:** `[Unvalidated Hypothesis]` OutsideThammasat's 2014 colonoscopy study (`52%` inadequate/fair prep, `PMID 25605172`), routine OPD lab fasting (`งดน้ำงดอาหาร`) or medication-hold cancellations may be rare (`<10%`) or already handled by existing hospital LINE OA / phone calls.
2. **Non-HIS Distribution Lockout:** `[Unvalidated Hypothesis]` Public and private hospitals may refuse to let nurses hand out an external patient-facing QR/LINE checklist without formal IT/CII security sign-off.
3. **Med-Hold Clinical Liability:** `[Unvalidated Hypothesis]` Parsing anticoagulant/diabetes-drug hold rules carries severe bleeding/DKA risk if OCR misreads a `ใบนัด` date.

### 2.2 Who to Speak To & Where to Reach Them
* **Endoscopy / Diagnostic OPD Nurses & Ward Discharge Nurses (`5–8`):** University hospital nursing networks, private GI/endoscopy centers, or alumni nurses working in outpatient/medical wards.
* **Hospital Operations / Private OPD Coordinators (`2–3`):** Private hospital quality/patient-experience staff or MOPH hospital OPD supervisors tracking the March 2027 2-hour OPD KPI.
* **Recent Elective Procedure (`Endoscopy/CT/Lab`) or Discharged Chronic Patients/Caregivers (`10–15`):** Outpatient clinic waiting areas (strictly non-PHI, off-duty/public areas with verbal PDPA consent) or personal/community networks.

### 2.3 Neutral, Non-Leading Interview Questions
* **For Endoscopy / OPD & Discharge Nurses:**
  1. *"In an average week, how many scheduled procedures or morning lab draws are cancelled or delayed because a patient ate, drank, or took a medication they were supposed to hold?"*
  2. *"What reminder or instruction format does your unit already use today (`ใบนัด`, phone call, LINE OA, `MorProm`)—and which types of patients still show up unprepared?"*
  3. *"If a third-party student or clinic checklist tool had zero connection to HOSxP/TrakCare, could nurses hand out a printed QR sheet, or do hospital rules prohibit unapproved handouts?"*
* **For Procedure / Discharged Patients & Caregivers:**
  1. *"Walk me through the last appointment where you had to fast or stop a pill beforehand—where did you check the instructions at home, and was anything confusing?"*
  2. *"After leaving the hospital, how did you keep track of which old home pills to stop vs. continue?"*

### 2.4 Simple MVP / Prototype Test & Thresholds (`Opp B`)
* **Test:** Collect `15–20` physically redacted `ใบนัด`/prep sheets (zero PHI) to test extraction accuracy; run a `n = 10–12` simulated 72-hour prep recall test comparing standard paper `ใบนัด` vs. 1-scan LINE checklist (`T+24h` recall of fasting window + hold-check prompt + 2 ER red flags).
* **GO Threshold (Only if `Opp C5` fails OR `Opp B` dominates):** `≥2` clinics confirm frequent same-day NPO/med-hold cancellations **AND** `≥30%` of surveyed patients report prep errors **AND** `≥2` clinics confirm non-HIS QR handout feasibility **AND** `≥85%` `T+24h` recall (`≥+20 pp` over paper `ใบนัด`).
* **ABANDON Trigger:** `<15%` prep error rate reported by clinics/patients OR `0/3` clinics allow non-HIS QR handouts.

---

## 3. Two-Week Execution Sequence

* **Days 1–5:** Execute `Opp C5` interviews (`Khet`/`อบต.` officers + PT/OTs + households) AND `Opp B` nurse/clinic interviews in parallel.
* **Days 6–10:** Run the `15–20` real Thai home Vision-AI vs. PT/OT concordance benchmark (`Opp C5`) and redacted `ใบนัด` extraction + recall test (`Opp B`).
* **Days 11–14:** Measure `Opp C5` 14-day micro-fix action check & DOP packet feedback; evaluate Go/Pivot criteria cleanly before writing production hackathon code.
