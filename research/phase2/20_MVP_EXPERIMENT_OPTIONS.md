# Phase 2 MVP Experiment Options: Lightweight, Falsifiable Validation Tests

**Document:** `research/phase2/20_MVP_EXPERIMENT_OPTIONS.md`  
**Prepared by:** P2-6 — Neutral Opportunity Evaluator & Phase 2 Report Synthesizer (Harvard HSIL Hackathon 2027)  
**Purpose:** Design **4 zero-hospital-integration, falsifiable MVP experiments** covering the strongest and most decision-informative candidate opportunities from [`19_OPPORTUNITY_COMPARISON.md`](file:///c:/Users/annon/Desktop/CareFlow/research/phase2/19_OPPORTUNITY_COMPARISON.md), directly testing the critical decision triggers in [`21_OPEN_QUESTIONS_AND_RESEARCH_GAPS.md`](file:///c:/Users/annon/Desktop/CareFlow/research/phase2/21_OPEN_QUESTIONS_AND_RESEARCH_GAPS.md).

> **Epistemic Tagging Legend:**
> - `[Actual Research Finding]` — Empirically measured baseline from Phase 1/2 verified literature.
> - `[Expert/Institutional Opinion]` — Regulatory/policy constraint (PDPA, Thai FDA SaMD, MOPH, NHSO) or verified live-product benchmark.
> - `[Assumption]` — Unverified behavioral/technical hypothesis that the experiment is explicitly designed to test or falsify.
>
> **Mandatory PDPA B.E. 2562 Safety Rule Across All 4 Experiments:** Every artifact tested by students (pill bags, `ใบนัด`, discharge slips, home photos, migrant clinic scenarios) must enforce **Zero-PHI physical masking** (tape/card covering HN, National ID, VN, full patient names, barcodes/QR codes) *before* capture, explicit Section 26 verbal/written consent, and zero offshore storage of identifiable images (`18` Sec. 2, `21` Sec. 4.1).

---

## Selection Rationale: Why These 4 Experiments?

Because six opportunities cluster tightly between `43` and `46 / 65` in [`19_OPPORTUNITY_COMPARISON.md`](file:///c:/Users/annon/Desktop/CareFlow/research/phase2/19_OPPORTUNITY_COMPARISON.md), running **cheap, 1–2 week falsification experiments** before full engineering prevents building a dead-end product:

1. **Experiment 1 — Refined KinCue (`Opp A` | Score `43/65`):** Directly tests the *Kill Triggers* (`21` Sec. 5.1)—whether warning/multi-clinic reconciliation beats `OonJai`, `CareCircle Thailand`, and `RDU รู้เรื่องยา`, and whether OCR + PII masking survives real thermal/handwritten Thai bags.
2. **Experiment 2 — Pre-Visit Readiness & High-Risk IPD Discharge Companion (`Opp B` | Score `46/65`):** Directly tests the *CareFlow Narrow-Wedge Revival Triggers* (`21` Sec. 5.2)—whether routine prep errors (`ใบนัด`/fasting/med-holds) and high-risk IPD discharge transitions justify a 1-scan-per-visit companion under MOPH's March 2027 2-hour OPD mandate.
3. **Experiment 3 — Cross-Border Migrant Audio-Pictogram Dosing & Anonymous Rights Navigator (`Opp C6` | Score `43/65`):** Directly tests `21` Sec. 5.3 (`Opp 6`)—whether MHW-verified Burmese/ethnic-dialect/Khmer audio dosing cards beat Thai RDU labels and Google Translate (`<80%`), and whether communication vs. cost/SSS evasion is the primary barrier.
4. **Experiment 4 — Vernacular Home Fall-Hazard Audit & LAO Micro-Fix Linkage (`Opp C5` | Score `46/65`):** Directly tests `21` Sec. 5.3 (`Opp 5`)—whether photo audits + `<500–2,000 THB` zero-risk micro-fixes can bridge the action–funding chasm via LAO (`อบต.`) / CSR / VHV channels without wall-anchor structural liability.

*(Note: For **Opp C4 [VHV]** and **Opp C2 [Rural CKD]**, desk analysis in `21` showed their primary blockers are **policy/institutional gates**—*Smart อสม. Plus* `ค่าป่วยการ` double-entry approval at รพ.สต. and district Cr/uACR lab budgets—rather than software UX. Those two prerequisites must be checked via Guide 8 / รพ.สต. admin interviews before any prototype build.)*

---

## Experiment 1: Refined KinCue — Warning Comprehension, Redacted-Bag OCR & Live Competitor Benchmark (`Opp A`)

### 1. Target Hypothesis & Decision Trigger Tested (`21` Sec. 5.1)
* **Target Hypothesis (`[Assumption]`):** Focusing KinCue specifically on **drug warnings/precautions (`23.5%` baseline comprehension, Phetchaburi `n = 400`)**, **caregiver side-effect/interaction gaps (`68.1%–72.3%`, Mahasarakham `n = 47`)**, and **multi-clinic pill-bag reconciliation** delivers clear incremental value over physical RDU bags, `RDU รู้เรื่องยา`, `OonJai` (`@oonj.ai`), and `CareCircle Thailand`—while achieving safe OCR and PII-masking accuracy on real-world Thai bags.
* **Linked `21` Triggers Tested:**
  * Kill Trigger 1: Real-world OCR accuracy `<90%` or PII-masking recall `<95%` on `≥30` diverse anonymized Thai drug bags (thermal fade, curved bottles, non-RDU clinics, `≥5` ballpoint edits).
  * Kill Trigger 2: `≥75%` of `≥12` real elder–caregiver dyads already extract dose timing *and* key warnings accurately from existing bags/notes, or rate scanning 4–8 bags as higher effort than family LINE/pillboxes.
  * Kill Trigger 3: Caregivers articulate zero compelling reason to prefer KinCue over `OonJai`, `CareCircle Thailand`, or `RDU รู้เรื่องยา`.

### 2. Zero-Hospital-Integration Experiment Design
* **Part A — Redacted Real-Artifact OCR & PII Benchmark (`n ≥ 30` bags):**
  1. Collect `30–40` physically masked drug bags/bottles donated by student households, consenting community pharmacy patrons, and non-RDU private clinics (including `≥5` faded thermal prints, `≥5` curved bottles, and `≥5` pharmacist ballpoint edits). Cover patient name/HN/QR with opaque tape before photographing under varied home lighting.
  2. Run a local/domestic-first PII-masking step + multimodal extraction pipeline against human pharmacist/pharmacy-student ground truth on `{drug_name, dose, frequency, meal_timing, key_warning}`.
* **Part B — Head-to-Head Concierge / Wizard-of-Oz Dyad Test (`n = 12–15` real elder + caregiver pairs):**
  1. Using a standardized 5-bag multi-clinic sample regimen (zero real patient PHI), run a counterbalanced comprehension test comparing: *(Arm 1)* Physical RDU bags alone vs. *(Arm 2)* `OonJai` (`@oonj.ai`) / `RDU รู้เรื่องยา` QR vs. *(Arm 3)* Prototype **KinCue Warning & Reconciliation Card** (LINE Flex/LIFF side-by-side verification gate → 4-slot large-print schedule + plain-Thai warning/interaction callouts + printable card, assembled via human-in-the-loop Wizard-of-Oz if needed).
  2. Measure unprompted caregiver time-to-verify, elder + caregiver comprehension of **drug warnings & stopped/duplicate meds** (not just tablet counts), and 7-day follow-up check on whether they kept using the printed/LINE summary vs. reverted to old habits.

### 3. What Can Realistically Be Demonstrated in a Student Hackathon Timeline (Harvard HSIL 2027)
* A live **LINE OA + WCAG 2.2 LIFF demo** showing photo capture of 3–4 anonymized Thai bags → cropped side-by-side caregiver verification gate → plain-Thai **warning & duplicate-ingredient alert card** (strictly bounded to non-SaMD reference/pharmacist-check prompts) + 1-click large-print refrigerator PDF.
* Empirical slide proof from the `30+`-bag OCR/PII stress test (reporting exact failure rates on handwritten edits & thermal fade) plus `n = 12–15` head-to-head comprehension scores vs. `OonJai` and physical RDU bags.

### 4. Quantitative Evidence of Success vs. Failure
| Metric | **GO Threshold (Proceed / Refine)** | **KILL / PIVOT Trigger (Abandon Consumer Bag OCR)** |
| :--- | :--- | :--- |
| **OCR Critical-Field Accuracy** *(name, dose, freq, warning)* | **≥90%** post-1-tap verification UI; **≥80%** raw pre-verify on non-handwritten thermal bags | **<90%** post-verify or **<70%** raw on real clinic/faded bags |
| **Local PII Masking Recall** *(before external API)* | **≥95%** masking of HN/name/ID across `30+` bags (improving on `83.2%` literature baseline) | **<95%** (leaves PDPA Sec. 26/28 leak exposure) |
| **Warning & Duplicate Comprehension Gain** | **≥80%** dyad accuracy on warnings/duplicates vs. `<40%` on RDU bags alone (`≥+30 pp` gain) | **≥75%** already understand warnings on physical bags, OR `<15 pp` gain |
| **Caregiver Effort & Competitor Preference** | **≥70%** complete capture `<3 min` AND **≥60%** state concrete advantage over `OonJai` / `CareCircle` / pillboxes | Caregivers rate effort worse than pillboxes/LINE chat OR see **zero edge over `OonJai`/`CareCircle`** |

---

## Experiment 2: Pre-Visit Readiness (`ใบนัด`) & High-Risk IPD Discharge Transition Companion (`Opp B`)

### 1. Target Hypothesis & Decision Trigger Tested (`21` Sec. 5.2)
* **Target Hypothesis (`[Assumption]`):** Replacing daily multi-bag scanning with a **1-scan-per-episode** companion for **(a) pre-procedure/lab fasting & medication holds** (`ใบนัด`) and **(b) high-risk inpatient discharges** (HF, cirrhosis, COPD, newly started insulin/warfarin—where Thai 30-day readmissions reach `14.1%–25.3%` and absent caregiver engagement predicts `aHR = 3.68` ED risk) resolves higher-urgency, less-crowded institutional pain aligned with Thailand MOPH's **March 2027 2-hour OPD mandate**.
* **Linked `21` Triggers Tested:**
  * Revival Trigger 1: `≥2` hospitals' OPD nurses/admins and `≥30%` of surveyed procedure/chronic patients confirm frequent same-day cancellations from missed NPO (`งดน้ำงดอาหาร`) or med-holds (anticoagulants/SGLT2i/metformin).
  * Revival Trigger 2: Ward/OPD nurses confirm high-risk IPD discharges return due to misunderstood *stopped/changed meds* and *red flags*, AND confirm a zero-PHI template-locked LINE/QR card can be handed out without IT/CII integration.
  * Revival Trigger 3: Caregivers prefer 1-scan visit/discharge cards over daily multi-bag logging.

### 2. Zero-Hospital-Integration Experiment Design
* **Part A — Clinical & Admin Prep-Failure Audit + Channel Feasibility (`n = 6–8` nurses/admins/pharmacists + `n = 15–20` procedure/discharge patients):**
  1. Execute targeted probes from `18` Guides 1, 2, 5, 7 to quantify past-12-month NPO/med-hold cancellation rates and check whether hospitals' existing *MorProm* / LINE OA reminders already cover pre-procedure holds.
  2. Collect `15–20` physically redacted `ใบนัด` and generic discharge instruction templates (zero PHI) to audit prep-instruction clarity and test `ใบนัด` extraction accuracy.
* **Part B — Concierge / Wizard-of-Oz 72-Hour Prep & Discharge Card Trial (`n = 10–12` upcoming lab/procedure or simulated discharge dyads):**
  1. Using a lightweight **LINE OA + static LIFF checklist**, participant/caregiver snaps 1 photo of a redacted `ใบนัด` (or selects procedure/clinic type from hospital-approved static templates—no autonomous AI dosing).
  2. Prototype triggers **3 deterministic countdown checkpoints** (`T-72h` med-hold prompt *"Check with clinic if taking blood thinners/diabetes pills"*, `T-24h` diet/fasting rule, `Morning-Of` ID/document checklist) plus a **1-page Caregiver "What Changed & When to Call 1669" Card** shared into the family LINE chat.
  3. Run simulated recall & usability check at `T+24h` / post-mock-discharge comparing static paper `ใบนัด` vs. Prototype LINE/PDF card.

### 3. What Can Realistically Be Demonstrated in a Student Hackathon Timeline (Harvard HSIL 2027)
* A live **1-Scan `ใบนัด` & High-Risk Discharge Card Prototype** in LINE OA: photo/template selection → human-verified date & prep checklist (`T-72h / T-24h / Morning-Of`) → 1-tap Family Caregiver Share Card + printable large-print red-flag & med-change summary (strictly non-SaMD hospital template).
* Empirical data from hospital nurse/admin interviews proving routine NPO/med-hold disruption rates, plus `T-24h` prep comprehension comparison (`n = 10–12`) and redacted `ใบนัด` parsing benchmark.

### 4. Quantitative Evidence of Success vs. Failure
| Metric | **GO Threshold (Elevate Opp B to #1)** | **KILL / PIVOT Trigger** |
| :--- | :--- | :--- |
| **Verified Clinical Prep Disruption** | `≥2` clinics/hospitals report NPO/med-hold disruption as a recurring bottleneck **AND `≥30%`** of surveyed patients report ≥1 prep error/near-miss in past 12 months | `<15%` patient prep confusion AND nurses state paper `ใบนัด` / `MorProm` already suffices |
| **Non-HIS Distribution Feasibility** | `≥2` ward/OPD nurses or private-clinic leads confirm printed QR / patient-initiated LINE handoff is usable without CII/HIS approval | Hospitals prohibit external QR/LINE handouts completely (`0/3` sites open) |
| **Dyad Prep & Red-Flag Recall** | **≥85%** correctly state fasting window, hold-check rule, and 2 ER red flags at `T+24h` (vs. baseline paper slip) | No measurable gain over standard paper `ใบนัด` (`<15 pp` difference) |
| **Caregiver Friction vs. Multi-Bag OCR** | **≥75%** complete 1-slip onboarding in `<90 sec` and rate burden `≤2/5` (low effort) | Caregivers ignore `T-72h/T-24h` LINE reminders or block bot during 3-day test |

---

## Experiment 3: Cross-Border Migrant Audio-Pictogram Dosing & Anonymous Rights Navigator (`Opp C6`)

### 1. Target Hypothesis & Decision Trigger Tested (`21` Sec. 5.3 Opp 6)
* **Target Hypothesis (`[Assumption]`):** Pre-validated, native-speaker **Burmese / ethnic-dialect (e.g., Karen or Shan) / Khmer audio + visual dosing cards** and an **anonymous, zero-PII clinic & SSS/MHI eligibility navigator** dramatically outperform standard Thai RDU bag labels (`<10%` migrant Thai reading literacy) and Google Translate (`<80%` pharmacy word accuracy) during real pharmacy/clinic interactions—and migrant NGOs/MHWs see active daily pull for it.
* **Linked `21` Triggers Tested:**
  * At least `1` migrant-health NGO, border/industrial-zone clinic (e.g., Samut Sakhon/Tak), or MOPH MHW team commits to co-designing and testing verified templates.
  * Interviews with `≥8` migrant workers/MHWs confirm dosing/navigation comprehension failure is a primary actionable barrier (not exclusively employer SSS evasion/cost/deportation fear).
  * Verified back-translation comprehension exceeds `>90%` vs. Google Translate and Thai bags.

### 2. Zero-Hospital-Integration Experiment Design
* **Part A — NGO / MHW Co-Design & Barrier Audit (`n = 3–5` MHWs/NGO staff + `n = 8–12` migrant workers via Guide 9):**
  1. Partner with an established migrant health NGO or community clinic to audit the top `10–15` high-risk OPD/pharmacy instructions (e.g., TB/antibiotic full-course completion, twice-daily vs. meals, paracetamol vs. NSAID stomach warning, fasting, SSS vs. MHI card clinic steps) and identify exact ethnic-language gaps (Burmese vs. Karen/Shan/Khmer).
  2. Validate via Guide 9 whether workers face acute dosing/clinic-navigation confusion *separately* from financial/legal insurance refusal.
* **Part B — Zero-PII Static Web/Offline Audio-Pictogram Comprehension Test (`n = 15–20` migrant participants):**
  1. Build a **zero-login, zero-GPS-history, zero-ID-collection** Progressive Web App (PWA) / static mobile audio-card deck containing **MHW-verified native voice recordings** (pre-recorded, zero free-form LLM translation) paired with culturally tested dosing pictograms (`sun/moon/rice bowl`, tablet count, "finish all pills" icon) and an anonymous audio guide to migrant-friendly clinics & MHI/SSS rights.
  2. Test `n = 15–20` migrant workers on 4 standard pharmacy regimens using a **3-arm randomized/crossover back-translation comprehension task**: *(1)* Thai RDU bag alone vs. *(2)* Google Translate voice/text vs. *(3)* Verified Audio-Pictogram Card. Ask participants to demonstrate exact pill count, timing, duration, and 1 red-flag action.

### 3. What Can Realistically Be Demonstrated in a Student Hackathon Timeline (Harvard HSIL 2027)
* A live **Offline-Ready, Zero-PII Migrant Audio-Pictogram Dosing & Clinic Rights PWA** (pharmacist/MHW selects preset regimen card in Thai → instantly plays pre-verified Burmese/Karen/Khmer audio + visual pill schedule + QR card for worker's phone with zero data stored, plus anonymous clinic/SSS/MHI audio explainer).
* Controlled comprehension benchmark (`n = 15–20`) directly proving `% correct dosing & warning comprehension` across Thai RDU bags vs. Google Translate vs. Verified Audio Cards, backed by NGO/MHW letter/feedback.

### 4. Quantitative Evidence of Success vs. Failure
| Metric | **GO Threshold (Elevate Opp C6)** | **KILL / PIVOT Trigger** |
| :--- | :--- | :--- |
| **Verified Back-Translation Comprehension** | **≥90%** exact dose/timing/duration/warning accuracy with Audio-Pictogram Cards (vs. `<50%` Thai label / `<80%` Google Translate) | **<80%** accuracy (e.g., dialect mismatch or pictogram misinterpretation) |
| **Partner Channel Commitment** | **≥1** migrant NGO, community clinic, or MHW group commits to a post-hackathon field pilot | **0** NGO/MHW partners willing to co-validate audio or distribute tool |
| **Actionability vs. Cost/Legal Blocker** | `≥60%` of interviewed workers/MHWs confirm dosing/clinic-navigation confusion occurs even when care is accessed/affordable | `≥80%` state communication tools are irrelevant unless out-of-pocket fees / SSS evasion are solved first |
| **Zero-PII Trust Acceptance** | `≥85%` of tested migrant participants report zero hesitation opening the browser/QR tool (no login/ID) | Workers refuse smartphone scan/QR due to surveillance/employer confiscation fears |

---

## Experiment 4: Vernacular Home Fall-Hazard Audit & Micro-Fix Funding Linkage (`Opp C5`)

### 1. Target Hypothesis & Decision Trigger Tested (`21` Sec. 5.3 Opp 5)
* **Target Hypothesis (`[Assumption]`):** A guided smartphone photo-audit + Thai-FRAT checklist designed for vernacular Thai homes (wet bathrooms, outdoor toilets, elevated wooden stairs) can accurately prioritize **`<500–2,000 THB` zero-risk micro-fixes** (anti-slip mats, motion-sensor nightlights, threshold contrast tape, clutter/footwear rules) safely separated from technician-installed grab bars—**AND** an active local funding/volunteer mechanism (LAO/`อบต.`, temple/CSR, subdistrict handymen) exists so low-income elders (`64.2% < 5,000 THB/mo`) actually complete fixes.
* **Linked `21` Triggers Tested:**
  * Interviews with LAO (`อบต.`) Care Managers/VHVs and rural elders identify a real **local funding/installation mechanism** for `<500–2,000 THB` fixes, resolving `21`'s action–funding chasm.
  * Safety separation between zero-risk DIY fixes and wall-load-checked grab-bar hardware passes PT/OT expert review.

### 2. Zero-Hospital-Integration Experiment Design
* **Part A — Action–Funding & Installation Feasibility Check (`n = 4–6` LAO Care Managers/VHVs + `n = 10` elder households):**
  1. Interview subdistrict LAO (`อบต.`) Care Managers, LTC Caregivers, and elders (`60+`) to map whether existing LAO disability/elder funds, subdistrict health security funds (`กองทุนหลักประกันสุขภาพตำบล`), or village volunteer technicians can reimburse/install `<500–2,000 THB` anti-slip mats, motion lights, and grab bars.
* **Part B — Real Thai Home Photo-Audit & PT/OT Concordance Benchmark (`n = 15–20` real Thai homes/bathrooms):**
  1. Using a lightweight **LINE OA / Mobile Web Guided Photo Audit** (4 standardized shots: bathroom floor/threshold, toilet access, bedroom-to-toilet nighttime path, stairs/porch + 6-item Thai-FRAT screen), family members or students audit `15–20` real Thai bathrooms/elder living spaces (strictly excluding faces/identifiers).
  2. Have **2–3 Thai PT/OT clinicians or senior PT/OT students** independently audit the same photos/spaces as gold standard, measuring hazard-detection concordance and verifying strict separation between **Tier-1 Zero-Risk Micro-Fixes** (lights, mats, cord removal) vs. **Tier-2 Technician-Verified Hardware** (wall-anchored grab bars).
  3. Provide `8–10` test households with the prioritized `<500 THB` micro-fix sheet (or small subsidized sensor-light/anti-slip test kit) and track **14-day physical fix completion rate** and elder acceptance.

### 3. What Can Realistically Be Demonstrated in a Student Hackathon Timeline (Harvard HSIL 2027)
* A live **Thai Vernacular Home Fall-Audit Tool** (4-photo guided intake + Thai-FRAT risk flags → tiered `<500–2,000 THB` shopping/fix plan with Thai visual cards + auto-populated LAO/`กองทุนตำบล` assistive-equipment request summary, cleanly non-SaMD).
* Empirical data from `15–20` real Thai home audits showing PT/OT concordance `%`, documented safety separation of wall-load hazards, and real 14-day micro-fix adoption + LAO Care Manager funding confirmation.

### 4. Quantitative Evidence of Success vs. Failure
| Metric | **GO Threshold (Elevate Opp C5)** | **KILL / PIVOT Trigger** |
| :--- | :--- | :--- |
| **Local Funding / Installation Pathway** | `≥2` LAO (`อบต.`) Care Managers or community health funds confirm an active reimbursement/volunteer mechanism for `<500–2,000 THB` fixes | **0** funding/installation paths confirmed (`64.2% < 5,000 THB/mo` households cannot buy BOMs) |
| **PT/OT Hazard Concordance** | **≥85%** agreement with PT/OT gold standard on top-3 home hazards & **100%** compliance flagging wall-load verification before grab bars | **<70%** concordance OR missed high-risk bathroom/stair hazards |
| **14-Day Household Micro-Fix Action Rate** | **≥50%** of audited households execute ≥1 zero-risk fix (lighting/mat/clutter) within 14 days when cost/materials are guided | **<20%** take any physical action even on `<300 THB` lighting/clutter fixes due to elder resistance |
| **Non-SaMD / Privacy Cleanliness** | Zero diagnostic claims; zero faces/PHI captured in home photos | Requires clinical patient diagnosis or PHI storage |

---

## 5. Cross-Experiment Execution Summary (2-Week Field Gate)

Running **Experiments 1 and 2 in parallel** (with shared OPD patient/caregiver/nurse recruitment) and **Experiment 3 or 4** via a targeted NGO/LAO partner sprint resolves the `43–46 / 65` tie in [`19_OPPORTUNITY_COMPARISON.md`](file:///c:/Users/annon/Desktop/CareFlow/research/phase2/19_OPPORTUNITY_COMPARISON.md) with real empirical denominators before writing final Harvard HSIL Hackathon 2027 code.
