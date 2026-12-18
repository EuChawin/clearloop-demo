# CareFlow AI — Strategic Recommendation, MVP Definition & Product Naming

> **Epistemic Standard:** Every empirical statistic, regulatory boundary, and competitor detail below cites exact verified URLs from `02`–`09`. Synthetic persona and staff findings (`05`, `06`) are explicitly tagged **`[Simulated Insight — Unvalidated]`** and never presented as empirical field proof.

---

## Strategic Verdict: **NARROW & PIVOT**

We **reject** the original 6-module "CareFlow AI Hospital Outpatient OS" concept (no-show ML prediction, standalone check-in/queue, BLE indoor wayfinding, B2B referral orchestration, exact ML wait-time prediction, and open-ended patient chatbot). As established in `09` and `10`, four of those modules are red-ocean commodities or technically blocked by legacy HIS/payer realities (`HOSxP`, `e-GP`, `NHSO` capitation, `MOPH Refer`), and pitching all six guarantees collapse in a 3-minute Harvard HSIL Hackathon pitch + 5-minute Q&A.

### The ONE Recommended Primary Problem to Solve
**Post-Visit Medication & Care-Plan Comprehension Breakdown for Elderly/Chronic Outpatients and Their Family Caregivers** (scoring **24/25** in `10_Problem_Prioritization.md`).

Specifically, we pivot from *"hospital queue optimization SaaS"* to an **above-the-HIS, caregiver-synced post-visit medication, red-flag, and next-visit-prep translator**: converting messy bilingual drug stickers, crumpled paper appointment slips (`ใบนัด`), and rushed verbal discharge instructions into verified, plain-language, audio-assisted, large-print visual schedules shared seamlessly between the patient and their family caregiver.

---

## Answering the 8 Core Decision Questions

### 1. Who Experiences the Problem?
* **Primary Dyad (Patient + Caregiver):**
  * **The Patient:** Older adults (`≥60–65` years) and chronic non-communicable disease (NCD) outpatients managing polypharmacy across multiple clinics or hospitals—particularly those with presbyopia, mild cognitive decline, low health/eHealth literacy, or limited smartphone proficiency.
  * **The Operational Caregiver:** Adult children or family caregivers who either accompany the parent to the hospital *or* manage daily home medications remotely after another relative escorts the patient (`05`, `08`).
* **Measured Population Context (Thailand/SEA & Global):**
  * `[Institutional/Policy Report]` Thailand has already entered a Complete-Aged Society with **~20% of the population aged 60+** ([UN World Population Prospects](https://population.un.org/wpp/); [NESDC](https://www.nesdc.go.th)).
  * `[Measured Evidence]` At Siriraj Hospital (`n = 400` outpatients), **74.0%** of older adults (`≥60`) had inadequate eHealth literacy vs. **22.7%** of younger adults ([JMIR, Jul 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12237077/)). Across `1,461` older adults in 20 northeastern Thai provinces, **only 14.0%** were proficient in accessing health information via smartphone ([Global Health Action, Dec 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12529737/)).
  * `[Measured Evidence]` Among `1,100` Thai adults `≥45`, having an underlying chronic disease **lowered intention to use mHealth** (`aOR 0.63`, `p = 0.034`, [JMIR Hum Factors, Mar 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC11908770/)). Among `2,005` Thai elders, **64.2%** earned `<5,000 THB/month`, **29.9%** feared online fraud, and **15.8%** lacked digital equipment ([Front Digit Health, 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13096040/)).
  * `[Measured Evidence]` Globally, older adults view clinical portals as **"not for us, but for them"** ([Innov Aging, Dec 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12763363/)), and in Malaysia (`n = 429` older outpatients), **51.0%** were non-adherent, with **full caregiver medication management carrying `AOR 8.436`** (`p = 0.004`) when regimen complexity and confusion overwhelm families ([BMC Geriatr, May 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11110348/)).
  * `[Simulated Insight — Unvalidated]` Personas 1, 3, 4, and 5 (`05`) illustrate distinct failure variants of this dyad: rural elders with presbyopia (*Somchai*), multi-clinic NCD patients with dilated eyes (*Pranee*), working daughters juggling dementia care and sibling handoffs (*Nida*), and low-data informal workers nodding politely through mixed Thai-English jargon (*Boonmee*).
* **Secondary Economic Stakeholders (Potential Pilots/Payers):** Private hospital outpatient pharmacies/clinics competing on patient experience and medication safety, community pharmacies participating in chronic refill networks (`PMC11834770`), health insurers/employers bearing preventable ER/readmission costs, and MOPH health-promotion/NGO chronic-care programs.

### 2. What Exactly Happens?
1. **Exit Under Peak Cognitive Depletion:** `[Measured Evidence]` Thai OPD visits routinely span **91.9 to 177 minutes** (`PMC7475617`, `JIT 2025`, `JTMI 2024`), ending at the central pharmacy queue (`04`). `[Simulated Insight — Unvalidated]` At hour 3–5, hungry and exhausted patients receive 4–9 medication bags with tiny `8–9 pt` bilingual Thai/English labels and rapid 30-second verbal counseling (`05`, `08`).
2. **Immediate Verbal Recall Collapse:** `[Measured Evidence]` Pooled correct recall of verbal-only discharge instructions is just **47%** (`95% CI 32.2%–61.7%`, [Ann Emerg Med, 2020 / PMID 31439363](https://pubmed.ncbi.nlm.nih.gov/31439363/)). In older ED adults, medication instruction comprehension drops to **41%** (`95% CI 31%–50%`, [Acad Emerg Med, Nov 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11560540/)).
3. **Home Reconciliation & Caregiver Handoff Failure:** `[Measured Evidence]` Across 54 transition-of-care studies, median rates reached **53%** post-discharge medication errors and **50%** unintentional discrepancies ([Drug Saf, Jun 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7235049/)). `[Simulated Insight — Unvalidated]` The relative who drove the elder to the hospital texts blurry photos of pill bags to a sibling who manages daily dosing at home; nobody is sure whether an old blood pressure or diabetes tablet was stopped or titrated, or which warning signs require an ER return (`05`, `08`).
4. **Silent Prep & Follow-Up Breakdown:** `[Measured Evidence]` Among `50,772` hospitalized patients, **36.8%** had no follow-up scheduled at discharge, and missed follow-ups raised 30-day readmissions from **6.0%** to **10.3%** ([J Gen Intern Med, May 2021](https://pubmed.ncbi.nlm.nih.gov/33469750/)). `[Simulated Insight — Unvalidated]` Even when a paper slip (`ใบนัด`) is handed out, patients misread pre-visit fasting or medication-hold rules before the next appointment (`05`, `08`).

### 3. Why Do Existing Solutions Fail?
* **National & Hospital Portals (`MorProm`, `Health Link`, `Siriraj Connect`, `Rama App`, `Chula Care`, `Bumrungrad`, `Well by Samitivej`, `HealthHub SG`, `NHS App`, `Epic MyChart`):**
  * `[Institutional/Policy Report]` (`07`) All are institutionally siloed (chronic patients visiting multiple hospitals juggle 3–4 apps) and deliver **raw clinical data dumps** (PDF lab tables, generic drug names, bureaucratic Thai/English codes) rather than plain-language daily comprehension ([https://mohpromt.moph.go.th](https://mohpromt.moph.go.th), [https://healthlink.bdi.or.th](https://healthlink.bdi.or.th), [https://www.si.mahidol.ac.th](https://www.si.mahidol.ac.th), [https://www.rama.mahidol.ac.th](https://www.rama.mahidol.ac.th), [https://chulahospital.org](https://chulahospital.org), [https://www.mychart.org](https://www.mychart.org)).
  * `[Measured Evidence]` National portals suffer sharp elderly drop-off (`HealthHub` adoption falls significantly at age `≥70`, [PLOS ONE, 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12270099/)), and caregiver proxy setup (*Care Circle*, *Care Giver*, *NHS App* 2FA) breaks when the elder lacks OTP fluency or has cognitive decline (`07`, `08`).
* **US Enterprise Post-Visit Platforms (`SeamlessMD`, `Memora Health / Commure`, `Notable`, `Hyro`):**
  * `[Institutional/Policy Report]` (`07`) Require deep Epic/Oracle Health integration and enterprise health-system contracts (e.g., Hyro estimated floor `~US$10,000/month`, [https://www.hyro.ai](https://www.hyro.ai); [https://www.seamless.md](https://www.seamless.md); [https://memorahealth.com](https://memorahealth.com)). None serve Thai/SEA multi-hospital families above the HIS in Thai/Burmese/Khmer via LINE.
* **Generic LLMs & Instant-Messaging Reminders:**
  * `[Measured Evidence]` A 2025 post-discharge RCT (`n = 278`) showed generic educational instant messages achieved **zero improvement** in follow-up (`84.03%`) or 30-day rehospitalization (`p = 0.776`) with **4× higher non-response** (`20.97% vs. 5.19%`, [Rev Fac Cien Med Cordoba, Dec 2025](https://pubmed.ncbi.nlm.nih.gov/41428784/)). Unconstrained chatbots also hallucinate dosing and fail SaMD safety boundaries (`09`).

### 4. What Evidence Supports the Problem?
* **Strictly Verified Empirical Foundation (`[Measured Evidence]`):**
  * **41%** pooled older-adult ED comprehension of medication instructions ([Acad Emerg Med, Nov 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11560540/)).
  * **47%** verbal-only discharge recall vs. **58%** written and **67%** video-assisted ([Ann Emerg Med, 2020 / PMID 31439363](https://pubmed.ncbi.nlm.nih.gov/31439363/)).
  * **53%** post-discharge medication errors, **50%** unintentional discrepancies, **27%** ADRs, **19%** ADEs ([Drug Saf, Jun 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7235049/)).
  * **3.7%** causal medication-related problems across `3,069` OPD visits in **11 Thai hospitals** (**43.4%** preventable overall; **71.4%** preventable in non-elective visits, [J Patient Saf, Jan 2021](https://pubmed.ncbi.nlm.nih.gov/28230579/)).
  * **51.0%** medication non-adherence in Malaysian older outpatients (`n = 429`), with caregiver management `AOR 8.436` ([BMC Geriatr, May 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11110348/)).
  * **84.5%** inappropriate non-consulted medication use and **14.0%** smartphone health proficiency in rural northeastern Thai elders (`n = 1,461`, [Global Health Action, Dec 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12529737/)); **74.0%** inadequate eHealth literacy in Siriraj seniors (`n = 400`, [JMIR, Jul 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12237077/)).
  * **36.8%** unscheduled discharge follow-up and **10.3% vs. 6.0%** 30-day readmission when follow-up is missed ([J Gen Intern Med, May 2021](https://pubmed.ncbi.nlm.nih.gov/33469750/)); **RRR 0.68** readmission reduction for follow-up concentrated in age `≥65` HF/AMI/stroke/COPD ([JAMA Netw Open, Nov 2025](https://pubmed.ncbi.nlm.nih.gov/41186947/)).
  * **56.0M MAUs (78.2% of Thai population)** on LINE ([DataReportal Digital 2025: Thailand](https://datareportal.com/reports/digital-2025-thailand)).
* **What Remains Unvalidated (`[Simulated Insight — Unvalidated]` & Evidence Gaps):**
  * Exact Thai public/private OPD comprehension baseline % (`03` Gap #7).
  * Real-world caregiver behavior, photo-capture willingness, and willingness-to-pay (`05`, `09`).
  * OCR accuracy on real Thai hospital thermal/dot-matrix drug stickers and handwritten doctor slips.

### 5. What Should the Minimum Viable Product (MVP) Do?
For Harvard HSIL Hackathon 2027, the MVP must be a **focused, zero-HIS-write, demoable Caregiver-First Post-Visit Companion** running inside **LINE OA + lightweight WCAG 2.2 LIFF/mobile web** (plus **1-click printable large-print PDF/paper card** for no-phone elders):

1. **Zero-Install Photo Capture (Patient or Caregiver):**
   * User opens an existing **LINE Official Account** (zero app download, leveraging **56.0M** Thai MAUs) and snaps 1–3 photos of their **hospital medication bags/stickers**, **discharge summary**, or **paper appointment slip (`ใบนัด`)**.
2. **Constrained Multimodal OCR + Human Verification Gate (Legitimate AI Role):**
   * Extracts structured fields only: `{drug_name, strength, dose_qty, timing_relation_to_meals, duration, next_visit_date, clinic_name, fasting_note}`.
   * **Mandatory Verification Card:** Displays the cropped original label photo side-by-side with the extracted schedule so the caregiver (or pharmacist/volunteer during teach-back) confirms *"Yes, looks right"* before activating reminders—eliminating silent OCR hallucination risk (`09`).
3. **Deterministic Visual + Audio + Large-Print Schedule (Zero Generative Medical Advice):**
   * Maps confirmed dosing into a **4-slot daily visual timeline** (Morning / Noon / Evening / Bedtime with Sun/Moon/Meal icons, `18–24px+` high-contrast `#111827` text meeting WCAG 2.2 AAA targets from `08`).
   * **One-Tap Audio Readout (`ฟังเสียง`):** Plain-language Thai (plus template-verified Burmese/Khmer/English options for migrant caregivers, `08` Sec. 3.3) spoken aloud for elders with presbyopia or low literacy.
   * **Offline-Proof Printable Card:** Generates a 1-page large-print PDF / QR card for the refrigerator or wallet so non-smartphone elders (`14%` rural proficiency) still benefit.
4. **Caregiver-Dyad Sync & Deterministic Pre-Visit Prep Countdown:**
   * One-tap **Family Caregiver Share Card** in LINE so the accompanying adult child and home caregiver see the exact same pill schedule and upcoming appointment date.
   * Deterministic rule engine converts confirmed `ใบนัด` dates/test types into **T-72h / T-24h / Morning-Of** readiness checklists (*"Fast after midnight; bring ID card + Referral Letter"*).
5. **Static Clinician-Approved Red-Flag Guardrails (Non-SaMD Boundary):**
   * Displays **static, hospital/guideline-approved** warning-sign cards linked to drug class or clinic type (e.g., *"If severe dizziness, black stool, or chest pain occurs, call 1669 or go to ER immediately"*). **Strictly zero** open-ended AI diagnosis, symptom triage, or dose-adjustment recommendations so it stays outside Thai FDA / US FDA SaMD regulation (`09`).
6. **Zero-HIS-Write Architecture & PDPA Consent:**
   * Works on **Day 1** at any Thai public, university, or private hospital with **zero** HOSxP/TrakCare/Epic integration. All processing is patient/caregiver-initiated with explicit PDPA Section 26 consent, PII-minimized ephemeral image retention (auto-purge raw images or process in Thailand-region VPC), and zero nurse/doctor second-screen burden (`06`, `09`).

### 6. What Should We NOT Build?
Explicitly **kill or defer** all anti-patterns and red-ocean modules identified in `09` and `10`:
* **NO ML No-Show Prediction or Automated Overbooking** (fails `48/50` baseline checks in `PMC7517206`; triggers doctor overtime revolts in `06`).
* **NO Standalone Native iOS/Android App** (blocked by storage, Play Store passwords, and `74%` senior eHealth illiteracy).
* **NO Digital Check-In / Single-Queue Ticketing** (saturated by QueQ, LINE OA kiosks, Siriraj/Rama/Chula, `07`).
* **NO BLE-Beacon Indoor Blue-Dot Wayfinding** (zero ROI proof in `03`; high hardware/renovation drift in `06`, `09`).
* **NO Exact Minute-by-Minute Wait Countdowns or "Safe to Step Away" Timers** (breaks in stochastic clinics; causes nurse abuse and empty exam rooms, `06`, `09`).
* **NO Open-Ended Autonomous Medical Chatbot or "Escalate-to-Nurse" Inbox** (fails RCTs in `PMID 41428784`, dumps unbilled triage on nurses in `06`, triggers FDA/Thai FDA SaMD classification in `09`).
* **NO Staff Dual-Entry Web Dashboards or Unrequested HIS Write APIs** (guaranteed Week 1 staff sabotage and CII firewall rejection, `04`, `06`).

### 7. What Needs Real-World Validation?
Before committing engineering effort to the Hackathon 2027 build, the team must run the field protocol in `12_Real_User_Interview_Guide.md` against falsifiable **Go / Pivot / Kill** gates:

| Hypothesis to Validate | Measurement Metric | Go Threshold | Pivot / Kill Trigger |
| :--- | :--- | :--- | :--- |
| **H1 (Pain Frequency & Severity):** Elderly/chronic OPD patients & caregivers actually struggle to decode real Thai pill bags & discharge slips at home. | % of interviewed patient-caregiver dyads reporting ≥1 medication/prep confusion incident in past 3 months. | **≥60%** of dyads report concrete confusion, wrong timing, or sibling handoff friction. | **<30%** report confusion (e.g., Thai pharmacy stickers are already clear enough) → **Pivot/Kill**. |
| **H2 (Caregiver Channel & Willingness):** Family caregivers will photograph 4–8 drug bags in LINE OA at home or pharmacy exit. | % of caregivers completing a 3-bag photo-capture simulation without help + rating usefulness ≥4/5. | **≥70%** complete capture in <3 min and express repeat-use intent. | Caregivers refuse due to PDPA/privacy fear or time burden → **Pivot** to pharmacist-printed QR at discharge. |
| **H3 (OCR Technical Accuracy):** Multimodal OCR accurately parses real anonymized Thai thermal drug stickers (bilingual Thai/English + abbreviations). | Exact field accuracy (drug name + dose + meal timing) on `30+` real anonymized Thai drug bags. | **≥90%** extraction accuracy *after* simple 1-tap caregiver confirmation UI. | **<75%** accuracy even on printed stickers → **Pivot** to standardized 2D QR pharmacy template partnership. |
| **H4 (Economic Buyer / Sustainability):** At least one credible payer (private hospital pharmacy/OPD, community pharmacy chain, health insurer, or B2C caregiver premium/CSR) sees measurable value. | Confirmed interest from ≥2 decision-makers (private OPD/pharmacy director, insurer, or ≥30% caregiver WTP in interviews). | **≥2** institutional pilot sponsors or clear insurer/private-clinic ROI case. | Zero buyer interest across private hospitals, insurers, and caregivers → **Reframe** as MOPH/NGO public-health grant model. |

### 8. What Would Make This Project Genuinely Innovative?
Harvard HSIL Hackathon judges reward **health-system equity, operational realism, and architectural cleverness**, not LLM buzzwords. Our innovation rests on four defensible pillars:
1. **"Zero-HIS-Write" Above-the-HIS Sidecar Architecture:** While competitors wait 24 months for HOSxP/Epic API approvals (`04`, `09`), we unlock immediate multi-hospital value from the **universal paper artifact layer** (pill bags + `ใบนัด` slips) patients already carry out the door.
2. **Caregiver-Dyad-First Accessibility (Inverting the "Digital Inverse Care Law"):** Instead of forcing a 72-year-old with presbyopia and no data plan (`PMC12529737`, `PMC12237077`) to operate an app, the **caregiver operates capture via LINE**, while the **elder receives zero-literacy audio + 24px visual/printed pill cards**—solving the exact failure mode of MorProm, HealthHub, and NHS App (`07`, `08`).
3. **Safety-By-Construction "Verify-Before-Schedule" AI Pattern:** Instead of black-box medical chat, constrained AI acts strictly as a *structured parser with mandatory photo-cropped human confirmation and deterministic clinical templates*—staying legally safe outside SaMD boundaries (`09`).
4. **Cross-Hospital Polypharmacy Consolidation:** Because Thai chronic patients often visit both a local primary unit and a tertiary specialist hospital (`04`, `07`), an EHR-agnostic patient-held companion is the **only layer** that merges medications from Hospital A and Hospital B into one daily schedule without waiting for full national HIE onboarding.

---

## Product Naming Exploration & Recommendations

### Honest Critique of `"CareFlow AI"`
* **Why `"CareFlow AI"` hurts us:**
  1. **Buzzword Fatigue & AI-Washing Signal:** Combining `"Care"` + `"Flow"` + `"AI"` sounds like hundreds of generic B2B hospital operations SaaS pitches. Dropping `"AI"` is critical because our chosen wedge relies on deterministic schedules, caregiver UX, and constrained OCR—calling it `"CareFlow AI"` invites immediate Harvard HSIL judge skepticism (`09` Challenge 3).
  2. **Wrong Mental Model:** `"Flow"` implies hospital patient-throughput, queue routing, and ER/OPD capacity management—which we explicitly **killed** in favor of **post-visit medication & care comprehension for elderly/caregiver dyads**.
  3. **Cold & Corporate:** Older Thai adults (`74%` inadequate eHealth literacy, `29.9%` fraud fears) and exhausted family caregivers want *"technology with warmth"* (`PMC12763363`), not an enterprise logistics brand.

### 9 Alternative Names Across 3 Positioning Buckets

*(Note: Formal USPTO/Thai DIP trademark searches and `.com`/`.th`/LINE OA handle availability checks have **not** yet been run and must be verified before final brand lock.)*

| Name | Positioning Bucket | Why It Fits the #1 Wedge | Potential Risks / Collision Check Note |
| :--- | :--- | :--- | :--- |
| **1. KinCue** | Patient & Caregiver Warmth / Clarity | *"Kin"* (family/caregiver) + *"Cue"* (clear, gentle timing cue for pills and next visits). Warm, short, 2 syllables, memorable in a 3-minute pitch. | Check collision with consumer/senior-care apps or HR platforms using "Kin". |
| **2. PillBridge** *(or **MedBridge**)* | Patient & Caregiver Warmth / Clarity | Directly names the bridge from confusing hospital pill bags to safe home execution by caregivers. | "MedBridge" has heavy existing collision in US healthcare education (MedBridge Inc.); "PillBridge" is more distinct—needs trademark check. |
| **3. DoseLoom** | Patient & Caregiver Warmth / Clarity | Evokes weaving fragmented multi-clinic prescriptions into one clear daily routine; sounds crafted and human. | Slightly abstract for non-native English speakers in Thailand; needs pronunciation testing. |
| **4. ClearDose** | Clinical & Harvard-HSIL Credibility | Crystal-clear, judge-proof name signaling medication comprehension (`41%` gap), safety, and zero AI fluff. Easy to understand in 2 seconds. | Generic descriptive words may face trademark crowding or existing pharmacy/SaaS overlaps. |
| **5. AnchorCare** | Clinical & Harvard-HSIL Credibility | Positions the tool as the reliable post-visit anchor connecting patient, family caregiver, and care plan across hospitals. | "Anchor" is common across US behavioral/home health agencies; verify trademark class 9/42/44. |
| **6. CareBrief** | Clinical & Harvard-HSIL Credibility | Signals concise, structured, plain-language visit & medication summaries—contrasting directly with 10-page raw EHR portals. | Could sound clinician-facing (like a clinical handoff tool) unless visually framed for families. |
| **7. YaDee (ยาดี)** *(or **YaClarity / YaPair**)* | Bilingual / Thailand-to-Global Friendly | *"Ya"* = medicine in Thai; *"Dee"* = good/clear; easy for Thai elders, pharmacists, and caregivers to remember while still pronounceable by Harvard judges (*"Ya-Dee"*). | Strictly Thai-rooted; if pitching a multi-country ASEAN/global scale story at Harvard, needs an English subtitle (e.g., *YaDee by ...* or *KinCue*). |
| **8. SabaiMed (สบายเมด)** | Bilingual / Thailand-to-Global Friendly | *"Sabai"* (ease/peace of mind in Thai) + *"Med"* (medication). Immediately conveys warmth and senior relief in Thailand. | "Sabai" is heavily used across Thai wellness/spa/telehealth brands; check Thai FDA/DBD business registry collisions. |
| **9. KuuCare (คู่แคร์ / คู่ดูแล)** | Bilingual / Thailand-to-Global Friendly | *"Kuu"* (คู่ = pair/dyad in Thai, honoring the patient–caregiver dyad) + *"Care"*. Works phonetically in English and Thai, spotlighting the core dyad insight. | Phonetic spelling ("Kuu" vs "Koo") may need explanation once on Slide 1 for international judges. |

### Top 3 Recommended Shortlist
1. **Top Pick (Global / Harvard HSIL + Caregiver Dyad): `KinCue`** — Crisp, warm, completely free of AI-washing, and explicitly centers the **family caregiver ("Kin")** and **actionable medication/prep timing ("Cue")**.
2. **Runner-Up (Clinical Safety & Zero-Ambiguity): `ClearDose`** — Immediately communicates the verified `41%` medication comprehension / `53%` error problem to Harvard clinicians and hospital pharmacy directors in two words (subject to trademark clearance).
3. **Top Bilingual / Thailand-Native Option: `KuuCare` (คู่แคร์)** — Directly encodes our unique **patient–caregiver dyad** innovation (*"Kuu"* = pair) for Thai users while remaining pronounceable for international judges.
