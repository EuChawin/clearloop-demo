# Phase 4 Final Opportunity Comparison (Harvard HSIL Hackathon 2027 Rubric)

**Document:** `research/phase4/27_FINAL_OPPORTUNITY_COMPARISON.md`  
**Theme Evaluated Against:** *"Building High-Value Health Systems: Leveraging Artificial Intelligence"* (**3-minute pitch + 5-minute Q&A**, 10 official criteria × 0–2 pts = **20 pts max**).  
**Mandate:** Fair, transparent, non-manipulated weighted comparison across `BridgeDose` and the strongest Phase 2 alternatives—explicitly separating verified evidence from unvalidated hypotheses and inferences.

> **Epistemic Tagging Legend:**
> - `[Verified Evidence]` — Primary epidemiological/statutory dataset or verified policy fact with direct URL.
> - `[Published Research]` — Peer-reviewed study cited across Phases 1–4.
> - `[Competitor Info]` — Verified active product, software, or government grant/program.
> - `[Unvalidated Hypothesis]` — Unproven user, operational, or adoption claim requiring fieldwork (`28_TOP_TWO_VALIDATION_PLAN.md`).
> - `[Analytical Inference]` — Evaluator judgment scoring rubric fit.

---

## 1. Major New Phase 4 Evidence Discovery (Materially Changing `Opp C5`)

In Phases 2–3 (`16`, `19`, `21`), **`Opp C5` (Vernacular Home Fall-Hazard Audit)** was penalized heavily for an assumed **"action–funding chasm"** because NHSO Long-Term Care (LTC) pays for Caregiver hours rather than home renovations (`16`). **Phase 4 verification overturned part of that assumption:**

* `[Verified Evidence]` Thailand's **Ministry of Social Development and Human Security (MSDHS)**, through the **Department of Older Persons (DOP)** ([dop.go.th](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGHsLkV97HJfjPCXjQU1jA5YyoQtEXqIvwC7ad-PvtLB6ZLDidFU7QhtXlUbSEhWsWnhz6mJ-uC242XkmDgKcLP4TGyVh_BKkNSpRGi26xqvCf7pEDM0l5vmssP5N3xoTnzRd8bVL-V7BSvLxNZsfVF2bHgx4hz7w==)) and **DEP**, operates a nationwide **Elderly Housing Modification Subsidy of up to `40,000 THB` per household** (up to `60,000 THB` in select vulnerable sub-projects) covering ramps, non-slip bathroom remodeling, grab bars, and uneven floor repairs—processed via Bangkok District Offices (`Khet`) and provincial `พมจ.` / `อบต.` (SAOs/municipalities) ([Thairath](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHtP6OM4784ZM6p47Ynt9cMSMdOoWWoy4Qbpx4pWfwmlItKTz9328fJHDIYrC7D3JORf4BunrHn_M-rYT4wYYqu-J3z4wiZFv3RGxP-GD2ETkr4_PnE11mMqQG05OTXVTjmuQ3X); [ProudlyCare Guide](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGgguJeKlJtSGWPNDz1Eo089aAmTfRuWWpcqRLRt5F85wBuZwgbxAYEKznxZpUc3XHoKwRkGqk2HlfZwxLnPWRjEextukymaa0BkQgnsG1q_vQvVBSt3_tG47PfFigDJYMBkd-0tR2-yylJnHbEwyam1eWnM9yZwwZmHb-5T29Tmxkv14_ijQbiSx8ib2c=)).
* **Crucial Workflow Link:** The MSDHS/DOP application **explicitly requires photographs of hazardous stairs, bathrooms, and floors** plus a local social-welfare/home condition survey.
* **Implication:** Rather than creating an "unread PDF" in a `64.2% < 5,000 THB/mo` household, a Vision-AI home audit can **directly generate the MSDHS/DOP `40,000 THB` photo-evidence & application packet** for low-income elders *and* prioritize `<300–1,500 THB` zero-risk micro-fixes (nightlights, non-slip mats, threshold contrast tape) for middle-income families and immediate relief!

---

## 2. Five Contenders Evaluated (Plus Documented Exclusions)

*(Note: Per Phase 2/3 evidence, three Phase 2 candidates remain **excluded** from final contention for clear safety/regulatory reasons: **`Opp C1` [*Yaa Chud* CV]** due to loose-pill false negatives, acute adrenal crisis hazard, and SaMD Class 2+; **`Opp C3` [Post-Stroke Rehab]** due to unsupervised fall/aspiration liability, SaMD Class 2+, and `A-MED` overlap; and **`Opp C4` [Aging VHV Companion]** due to *Smart อสม. Plus*'s closed API and `2,000 THB/mo` `ค่าป่วยการ` double-entry lock. These three are omitted from the 5-way finalist matrix below to avoid inflating clutter.)*

### Candidate 1: `Opp C5` — Vernacular Home Fall-Hazard Vision AI & Subsidy/Micro-Fix Copilot (`SafeStep`)
* **Exact Target User:** Community-dwelling Thai elders (`≥60` — **14.29M**, `21.71%` in 2025) and their adult-child caregivers / LAO (`อบต.`) Care Managers & VHVs (`อสม.`), plus urban sandwich-generation families and private orthopedic/geriatric clinics.
* **Specific Problem:** **12.1%–25.2%** of community-dwelling older Thais fall (`Pantong 2024`, `n = 12,130`, [DOI](https://doi.org/10.1111/jan.15945); suburban Bangkok `n = 210`), with wet bathrooms, outdoor toilets, and vernacular "Thai-style houses" (`Thai-FRAT`, `PMID 19133516`) as primary hazards—yet clinic paper screens miss home environments and families either miss the `40,000 THB` DOP repair subsidy or buy expensive/wrong hardware.
* **Proposed Solution & Core MVP Workflow:** Guided 4-photo room capture (bathroom floor/threshold, toilet, night path, stairs — zero faces/PHI) + 6-item `Thai-FRAT` screen → **Multimodal Vision AI** detects vernacular fall hazards (wet-tile glare, unmarked step/threshold drops, poor lighting, loose cords/slippers, missing handrail zones) with bounding-box explanations → **Safety-Tiered Output**: (1) **Tier-1 Zero-Risk Micro-Fixes (`<300–1,500 THB`)** (motion nightlights, anti-slip mats, contrast tape), (2) **Tier-2 Technician-Verified Hardware** (strictly prohibiting DIY wall drilling without structural checks), and (3) **1-Click MSDHS/DOP `40,000 THB` Home-Modification Photo Packet** (for eligible low-income elders) or vetted safety-kit bundle (for paying families).
* **Supporting Evidence:** `[Verified Evidence]` `14.29M` elders (DOP 2025), `12.1%` falls across `n = 12,130` (`Pantong 2024`), `25.2%` falls (`n = 210` Bangkok), `Thai-FRAT` (`PMID 19133516`), `21%–35%` Fear of Falling, MSDHS/DOP `40,000 THB` grant (`dop.go.th`).
* **Existing Alternatives & Competitors:** `[Competitor Info]` Reactive camera/radar startups (`SmartPeep`, `Kepler Vision`, `KamiHome`, `Kubo Care`, `Pratap AI`) detect falls *after* impact using costly ceiling/wall sensors with bathroom privacy resistance ([IEEE/MDPI Reviews](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGilg3MBeZpAvld_jaVsrIDcfzwC3GMHbOQJcqusBD2bzqBwHeWQfYElOzNr7oFZfHYzIDlJyum5NNci1x3r2l-LnyMoCLOlXEomgvbMSH9MSB8T_08oM9sZrmKA--BOU7pZn-0TdFKrxGmJa5I2u80-USTZVVl1RwTzqlTiM2O7YDcJv9OsaqkceSBfs8MFymY20VwYyQRGpPCpu7BUFxx4ssAFTfLtv1c11Oh)); paper `Thai-FRAT` relies on clinic recall; no zero-hardware Vision-AI tool pairs vernacular Thai room audits with MSDHS/DOP `40,000 THB` packet generation.
* **Main Implementation Barriers:** `[Unvalidated Hypothesis]` DOP `40,000 THB` local quota/waitlists (`พมจ.`/`อบต.`); dim bathroom photo false positives; elder reluctance to change home habits (`Pantong 2024`).
* **Benefit / User / Payer Triad:** Elders/families benefit via fewer falls; caregivers/VHVs/Care Managers use it; **Payers:** (1) B2B2C home-safety retail & certified contractor referral margin (HomePro/SCG Eldercare/local hardware), (2) private geriatric/orthopedic clinics & health insurers (preventing hip-fracture claims), and (3) municipal/`อบต.`/`Khet` LTC & DOP intake digitization.
* **Realistic Hackathon Demo:** Live upload/capture of 4 real Thai bathroom/stair photos → Vision AI draws bounding boxes on wet tiles, threshold drop, & dark path → outputs `<500 THB` Tier-1 micro-fix list + auto-filled Thai MSDHS/DOP `40,000 THB` photo-evidence PDF, backed by `n = 15–20` real Thai home PT/OT concordance scores.

### Candidate 2: `Opp B` — Pre-Procedure Readiness (`ใบนัด`/Endoscopy) & High-Risk IPD Discharge Transition
* **Exact Target User:** Adult/elderly elective endoscopy/procedure outpatients (`ใบนัด`) and high-risk inpatient discharges (HF, cirrhosis, COPD) + their family caregivers.
* **Specific Problem:** Suboptimal outpatient bowel prep reached `52%` (`9%` inadequate + `43%` fair, Thammasat `n = 200`, `PMID 25605172`), driving procedure cancellations/repeats, while Thai high-risk IPD 30-day readmissions hit `14.07%` (HF), `17%` (cirrhosis), and `24.3%–25.3%` (COPD) (`14`), with absent caregiver engagement predicting `aHR = 3.68` ED visits (`17`).
* **Proposed Solution & Core MVP Workflow:** 1-scan redacted `ใบนัด` / discharge summary → OCR extracts procedure/clinic + date → hospital-template-locked `T-72h / T-24h / Morning-Of` LINE prep countdown + caregiver "what changed + static red-flag" card.
* **Supporting Evidence:** `[Published Research]` Thammasat `PMID 25605172`; NHSO cirrhosis `17%` (`PMC7049670`), HF `14.07%`, COPD `24.3–25.3%`, Ramathibodi `aHR = 3.68`; MOPH March 2027 2-hr OPD KPI. **Major Gap:** Zero peer-reviewed Thai baseline for routine OPD fasting/med-hold errors (`15`, `21`); generic IM post-discharge chat failed (`p = 0.776`, `PMID 41428784`).
* **Existing Alternatives:** Nurse-led LINE/graphic bowel-prep interventions (`ThaiJO`, `14`), `MorProm` digital slips, `A-MED Care Home Ward` ([amed-care.com](https://amed-care.com/)).
* **Main Implementation Barriers:** `[Unvalidated Hypothesis]` Needs hospital clinic/ward counter permission to hand out QR/LINE links; anticoagulant/insulin med-hold misparsing carries bleeding/DKA risk; PDPA Sec. 26 PHI on discharge slips.
* **Benefit / User / Payer Triad:** Patients/hospitals benefit from fewer wasted endoscopy slots and DRG readmissions; patients/caregivers use it; private GI/endoscopy centers and hospitals pay (slot-utilization ROI).
* **Realistic Hackathon Demo:** Snap 1 redacted colonoscopy/endoscopy `ใบนัด` → AI parses prep type & date → verified 72-hr diet/fasting timeline + caregiver LINE card.

### Candidate 3: `Opp C2` — Rural Early CKD Risk Stratification & Nephrotoxin Interception
* **Exact Target User:** Rural Thai adults with undiagnosed HTN/DM/NSAID exposure + รพ.สต. nurses/VHVs.
* **Specific Problem:** **26.85%** rural Isan CKD (`3.5%` aware, `Cha'on 2022`, `n = 2,205`, [PMC9616930](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9616930/)) and **17.5%** national CKD (`Thai SEEK`), driven by uncontrolled HTN (`22.7%` control) and heavy OTC NSAID use.
* **Proposed Solution & Core MVP Workflow:** Risk questionnaire + NSAID/salt intake log → referral nudge for serum Cr/uACR + `ESCORT`-style behavioral coaching.
* **Supporting Evidence:** `[Published Research]` Strongest epidemiology in portfolio (`Cha'on 2022`, `Thai SEEK`, `NHES VI`, `ESCORT` RCT `HR = 0.59`, `PMC5335731`).
* **Existing Alternatives:** Urine dipsticks (miss microalbuminuria), NHSO HTN/DM clinics, `ESCORT` multidisciplinary clinics (`PMC5335731`).
* **Main Implementation Barriers:** Flagging 30%–50% of rural adults risks overwhelming รพ.สต. lab budgets (`21`); farmers take NSAIDs to protect daily wages; risk stratification triggers **Thai FDA SaMD**; zero commercial B2C payer.
* **Benefit / User / Payer Triad:** UCS/patients benefit from delayed dialysis; รพ.สต./patients use it; only MOPH/NHSO could pay.
* **Realistic Hackathon Demo:** Interactive risk calculator + coaching chatbot (thin technical differentiation without point-of-care diagnostics).

### Candidate 4: `BridgeDose` (Narrowed `Opp C6`) — Burmese Audio-Pictogram Medication Bridge
* *(Full breakdown in `23`, `24`, `26`: `3–4M+` migrants, `<10%` Thai reading, `<80%` 2018 GT, `Angkoonsit 2015` `53.7%` DRPs; challenged by `0.50 THB` Burmese bags, *Hygeia*, `ฉลากยาพูดได้`, 2026 LLMs, `45–90+ sec` counter delay, weak NGO grant business model, and **zero essential AI** in v1.)*

### Candidate 5: `Opp A` — Refined KinCue (Drug Warnings & Caregiver Sync)
* *(Full breakdown in `15`, `17`, `21`: `23.5%` warning comprehension, `68–72%` caregiver gaps; undercut by live **`OonJai` (`@oonj.ai`)**, **`CareCircle Thailand`**, **`RDU รู้เรื่องยา`**, `70–100%` RDU basic dosing literacy, `45.1%` non-reading, intentional `ยาทำลายไต` omission, `35.5%` solo/spouse elders, `3.3%` 30-day retention, and `83.2%` PII recall PDPA/SaMD risks.)*

---

## 3. Official Harvard HSIL Hackathon 2027 Rubric & AI-Theme Alignment

Evaluated directly against the **10 official HSIL criteria** (`20 pts` max) and the mandatory theme **"Building High-Value Health Systems: Leveraging Artificial Intelligence"**:

| Official HSIL Rubric Dimension | `Opp C5: SafeStep` *(Fall Vision AI + DOP/Micro-Fix)* | `Opp B` *(Pre-Proc Prep & IPD)* | `Opp C2` *(Rural CKD)* | `BridgeDose` *(Migrant Med QR)* | `Opp A: KinCue` *(Warnings + Sync)* |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Problem & Framing** | **2/2:** `12.1–25.2%` falls across `14.29M` elders; wet bathrooms/Thai houses. | **1/2:** Strong IPD readmissions; missing OPD prep baseline. | **2/2:** `26.85%` rural CKD, `3.5%` aware (`n=2,205`). | **1–2/2:** `<10%` reading; cost/oral Thai confounders. | **1/2:** `96.3%` zero-MRP OPD; `45.1%` non-reading. |
| **2. Value Prop & Innovation *(+ Responsible AI)*** | **2/2:** **Genuine Vision AI** converts raw room photos into safety-tiered fixes + DOP grant packet without bathroom-camera surveillance. | **1/2:** Useful 1-scan calendar, but AI OCR is secondary to static clinic prep templates. | **1/2:** Risk score works better as simple logistic rules than complex AI; SaMD friction. | **0–1/2:** **AI removed from v1 core** (static preset QR/MP3); fails AI theme or adds risk. | **1/2:** Multimodal OCR adds PDPA Sec. 28 PII leaks (`83.2%` recall) & SaMD risk. |
| **3. Opportunity & Validation Access** | **2/2:** `14.29M` elders + reachable family bathrooms & PT/OT students for 2-week testing. | **1–2/2:** Easy patient access; clinic counter permission moderate. | **1/2:** Rural Isan/รพ.สต. access slow for urban student teams. | **1/2:** Requires unverified Samut Sakhon/Tak NGO/pharmacy access. | **1–2/2:** Easy user access, *but* `3.3%` app retention reality. |
| **4. Competitive Differentiation** | **2/2:** Beats reactive ceiling cameras (`SmartPeep`/`Kepler`) & paper `Thai-FRAT`; integrates `40,000 THB` DOP grant. | **1/2:** Overlaps `MorProm`, `A-MED`, hospital LINE prep bots. | **1/2:** Dipsticks/NHSO exist; lab capacity is the real bottleneck. | **1/2:** Crowded by `0.50 THB` Burmese bags, *Hygeia*, `ฉลากยาพูดได้`, 2026 LLMs. | **0/2:** Directly duplicated by live **`OonJai`** & **`CareCircle Thailand`**. |
| **5. Business Model & Sustainability** | **1–2/2:** Clear B2B2C home-safety kit/contractor referral + private insurer/orthopedic FLS + municipal DOP digitization. | **1–2/2:** Private GI/OPD slot-utilization ROI plausible; public MOPH tough. | **0–1/2:** MOPH/NHSO public-payer only; zero consumer WTP. | **0–1/2:** Grant/NGO dependent (`PMC7722309` erratic funding); low WTP. | **0–1/2:** `99 THB/mo` rival (`OonJai`); `64.2%` elders `<5,000 THB/mo`. |
| **6. GTM, Implementation & Resources** | **1–2/2:** Zero HIS needed; distributes via caregivers, LAOs/`อบต.`, `Khet` DOP desks, & clinics. | **1/2:** Requires clinic QR handout buy-in & PDPA masking. | **1/2:** Overwhelms rural lab budgets & farmer NSAID wage reality. | **1/2:** `45–90s` counter friction vs `<20s` norm; dialect splits. | **1/2:** `45.1%` label apathy & pharmacy rush-hour bottleneck. |
| **7. Presentation & Q&A Defensibility** | **2/2:** Instant visual demo (before/after room bounding boxes + Thai DOP packet); non-SaMD safety tiers. | **1/2:** Q&A hit on missing OPD baseline & `PMID 41428784`. | **1/2:** Q&A hit on *"Where is the lab budget & AI necessity?"* | **1/2:** Q&A hit on *"Where is the AI?"* & *"Why not 0.50 THB bags?"* | **0–1/2:** Q&A hit on `OonJai`, `CareCircle`, `45.1%` non-readers. |

---

## 4. Transparent Weighted Comparison Matrix (1–5 Scale, 100% Weight)

### Why Each Criterion Matters
1. **Problem Severity & Evidence (`15%`):** Measures clinical harm and whether verified Thai primary research—not assumptions—proves the gap.
2. **Genuine, Safe & Defensible AI Value (`15%`):** Directly reflects the HSIL 2027 AI theme—rewarding AI only where computer vision/ML solves something deterministic forms cannot, *without* creating clinical dosing or SaMD hazards.
3. **Competitive Differentiation (`10%`):** Prevents building an uncompetitive clone of live Thai apps (`OonJai`, `CareCircle`, *Hygeia*, `MorProm`).
4. **Market Need & Student Validation Access (`10%`):** Ensures students can ethically test real users and artifacts within 14 days (without assuming big market = easy adoption).
5. **Business Model & Sustainability (`15%`):** HSIL prioritizes ventures that survive post-hackathon without relying purely on unstable charity grants.
6. **Go-to-Market & Real-World Implementation (`15%`):** Accounts for hospital HIS lockdowns, counter time ceilings (`<20s`), and policy/payer reality.
7. **Student MVP & Live Hackathon Demo (`10%`):** Evaluates whether a compelling, authentic, zero-HIS prototype can be demonstrated live in 3 minutes.
8. **Presentation & Q&A Defensibility (`10%`):** Tests resilience against skeptical Harvard clinician and VC interrogation during the 5-minute Q&A.

### Weighted Score Table

| Criterion | Weight | **Opp C5 (`SafeStep`)** | **Opp B (`Prep & IPD`)** | **Opp C2 (`Rural CKD`)** | **BridgeDose (`Opp C6`)** | **Opp A (`KinCue`)** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Problem Severity & Verified Evidence** | **15%** | **4** (`0.60`) | **3** (`0.45`) | **5** (`0.75`) | **4** (`0.60`) | **3** (`0.45`) |
| **2. Genuine, Safe & Defensible AI Value** | **15%** | **4** (`0.60`) | **3** (`0.45`) | **3** (`0.45`) | **1** (`0.15`) | **3** (`0.45`) |
| **3. Competitive Differentiation** | **10%** | **4** (`0.40`) | **4** (`0.40`) | **3** (`0.30`) | **3** (`0.30`) | **1** (`0.10`) |
| **4. Market Need & Validation Access** | **10%** | **5** (`0.50`) | **4** (`0.40`) | **3** (`0.30`) | **2** (`0.20`) | **4** (`0.40`) |
| **5. Business Model & Sustainability** | **15%** | **4** (`0.60`) | **3** (`0.45`) | **2** (`0.30`) | **2** (`0.30`) | **2** (`0.30`) |
| **6. GTM & Real-World Implementation** | **15%** | **4** (`0.60`) | **3** (`0.45`) | **2** (`0.30`) | **3** (`0.45`) | **2** (`0.30`) |
| **7. Student MVP & Hackathon Demo** | **10%** | **4** (`0.40`) | **4** (`0.40`) | **3** (`0.30`) | **4** (`0.40`) | **4** (`0.40`) |
| **8. Presentation & Q&A Defensibility** | **10%** | **4** (`0.40`) | **3** (`0.30`) | **3** (`0.30`) | **2** (`0.20`) | **2** (`0.20`) |
| **WEIGHTED TOTAL (/ 5.00)** | **100%** | **4.10** | **3.30** | **3.00** | **2.60** | **2.60** |
| **Percentage Equivalent** | — | **82.0%** | **66.0%** | **60.0%** | **52.0%** | **52.0%** |

---

## 5. Score Justification & Epistemic Audit (Evidence vs. Assumptions)

### Why `Opp C5` (`SafeStep`) Scores `4.10 / 5.00` (And What Still Rests on Assumptions)
* **Supported by `[Verified Evidence]` / `[Published Research]` / `[Competitor Info]`:**
  * *Problem (`4`):* `12.1%` falls (`n = 12,130`, `Pantong 2024`), `25.2%` (`n = 210` Bangkok), `Thai-FRAT` (`PMID 19133516`), `14.29M` elders (DOP 2025). Not `5` because structural wall-safety cannot be verified from photos alone (`21`).
  * *AI Value (`4`):* Spatial hazard detection from messy, non-uniform Thai bathroom/stair photographs is a **genuine computer-vision problem** deterministic checkboxes cannot inspect remotely—yet stays cleanly **non-SaMD** because it inspects *built environment pixels*, not human diagnostic symptoms (`[Analytical Inference]`). Not `5` until Vision AI achieves `≥85%` PT/OT concordance on dim Thai bathrooms (`[Unvalidated Hypothesis]`).
  * *Differentiation (`4`):* Reactive ceiling-camera startups (`SmartPeep`, `Kepler Vision`, `KamiHome`, `Kubo Care`) act *post-fall* with costly hardware and bathroom privacy resistance; `SafeStep` acts *pre-fall* with zero hardware and integrates the newly verified **MSDHS/DOP `40,000 THB` grant** (`[Verified Evidence]`).
  * *Access (`5`):* Real Thai bathrooms, elders, caregivers, and university PT/OT students are immediately accessible (`[Analytical Inference]`).
* **Scores Heavily Dependent on `[Unvalidated Hypothesis]` (Must Be Tested in `28`):**
  * *Business Model (`4`) & GTM (`4`):* Assumes **(a)** MSDHS/DOP `40,000 THB` subsidies are actively accessible via `Khet`/`อบต.` without 12-month freezes, and **(b)** urban families/insurers/retailers will purchase `<500–2,000 THB` micro-fix kits or clinic referrals. If `Khet`/`อบต.` funds are frozen AND families take zero action on micro-fixes, `Opp C5`'s score drops sharply.

### Why `Opp B` (`3.30`), `Opp C2` (`3.00`), `BridgeDose` (`2.60`), and `Opp A` (`2.60`) Trail
* **`Opp B` (`3.30`):** Grounded in `[Published Research]` on IPD readmissions (`14.07%–25.3%`) and colonoscopy prep (`52%` suboptimal, `PMID 25605172`), **but** penalized by missing Thai OPD fasting error rates (`[Verified Evidence]` gap) and failed IM chat RCT (`PMID 41428784`), plus moderate AI necessity (`3/5`).
* **`Opp C2` (`3.00`):** Highest epidemiological score (`5/5` via `Cha'on 2022` & `ESCORT`), **but** crippled by public-only payer dependence (`2/5`), รพ.สต. lab bottlenecks (`2/5`), and SaMD risk.
* **`BridgeDose` (`2.60`):** Penalized fairly on **AI Value (`1/5`)** because Phase 3 proved AI is non-essential/risky in v1, **Business Model (`2/5`)**, **Access (`2/5`)**, and **Q&A Defensibility (`2/5`)** against `0.50 THB` Burmese bags, *Hygeia*, `ฉลากยาพูดได้`, and 2026 LLMs.
* **`Opp A` (`2.60`):** Penalized on **Differentiation (`1/5`)** due to live `OonJai`, `CareCircle Thailand`, and `RDU รู้เรื่องยา`, plus `45.1%` non-reading and `3.3%` app retention.
