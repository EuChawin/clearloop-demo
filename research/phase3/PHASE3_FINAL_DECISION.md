We recommend building BridgeDose, which solves Thai-only medication label incomprehension and unsafe machine-translation dosing errors for Burmese-speaking migrant outpatients and their dispensing pharmacists/MHWs in Thailand through a zero-PII, offline-capable audio-pictogram medication instruction bridge.

---

# Phase 3 Final Decision Memo (Harvard HSIL Hackathon 2027)

**Document:** `research/phase3/PHASE3_FINAL_DECISION.md`  
**Status:** Committed Strategy *(pending 2-week pre-build validation gate in `25_VALIDATION_AND_SUCCESS_METRICS.md`; no code or pitch deck started)*  
**Supporting Phase 3 Files:** [`22_FINAL_OPPORTUNITY_DECISION.md`](file:///c:/Users/annon/Desktop/CareFlow/research/phase3/22_FINAL_OPPORTUNITY_DECISION.md) · [`23_SELECTED_SOLUTION_CONCEPT.md`](file:///c:/Users/annon/Desktop/CareFlow/research/phase3/23_SELECTED_SOLUTION_CONCEPT.md) · [`24_MVP_SCOPE_AND_ARCHITECTURE.md`](file:///c:/Users/annon/Desktop/CareFlow/research/phase3/24_MVP_SCOPE_AND_ARCHITECTURE.md) · [`25_VALIDATION_AND_SUCCESS_METRICS.md`](file:///c:/Users/annon/Desktop/CareFlow/research/phase3/25_VALIDATION_AND_SUCCESS_METRICS.md)

---

## 1. Why `BridgeDose` Over the Other 7 Candidates

Across Phases 1 and 2, we systematically dismantled our initial assumptions—rejecting the 6-module *CareFlow AI* hospital OS (blocked by `HOSxP`/CII firewalls and `QueQ`/`MorProm` saturation) and refusing to blindly accept Phase 1's *KinCue* pivot (`43/65`) once Phase 2 exposed live Thai LINE + AI pill-bag competitors (**`OonJai` `@oonj.ai`**, **`CareCircle Thailand`**, **`RDU รู้เรื่องยา`**), high Thai RDU basic comprehension (`70%–100%`), `45.1%` non-reading, intentional renal-fear skipping (`ยาทำลายไต`), `35.5%` solo/spouse-only elders, and `3.3%` 30-day app retention.

We also refused to blindly pick the highest raw Phase 2 desk scores (`Opp B: 46/65`, `Opp C5: 46/65`):
* **Why not `Opp B` (Pre-Visit Prep & High-Risk IPD Discharge)?** Combines two unrelated journeys; routine Thai OPD fasting/med-hold error rates have **zero peer-reviewed Thai baseline**, while post-discharge IM follow-up failed a 2025 RCT (`p = 0.776`, [`PMID 41428784`](https://pubmed.ncbi.nlm.nih.gov/41428784/)).
* **Why not `Opp C5` (Vernacular Home Fall Audit)?** Blocked by an unbridged **action–funding chasm** (`64.2%` of Thai elders earn `<5,000 THB/mo`, NHSO LTC excludes home repairs) and grab-bar wall-load liability.
* **Why not `Opp C2` (CKD), `Opp C4` (VHV), `Opp C3` (Stroke), or `Opp C1` (*Yaa Chud*)?** Blocked respectively by rural รพ.สต. lab-budget ceilings + SaMD (`Opp C2`), *Smart อสม. Plus* closed API + `2,000 THB/mo` `ค่าป่วยการ` double-entry (`Opp C4`), physical injury/aspiration + `A-MED` overlap (`Opp C3`), and acute adrenal crisis / loose-pill CV false-negatives (`Opp C1`).

**Why narrowed `Opp C6` (`BridgeDose`) wins:**
* `[Actual Research Finding]` **5.3M–6M non-Thai nationals** live in Thailand (**3–4M+ migrant workers**, ~70%–73% Myanmar; IOM/ILO *Thailand Migration Report 2024/2025*).
* `[Actual Research Finding]` Fewer than **10%** of Myanmar migrant workers have functional Thai reading literacy (`15`, `16`); **Google Translate fails `<80%` word accuracy** in Thai–Myanmar pharmacy domains (`Phosri & Lertnattee 2018/2019`, [ResearchGate](https://www.researchgate.net/publication/326261545_An_Evaluation_of_Google_Translate_in_Pharmacy_Domain_Between_Thai_and_Myanmar)); Migrant Health Workers (MHWs) face erratic funding and high turnover (`Kosiyaporn et al. 2020`, [`PMC7722309`](https://doi.org/10.1186/s41256-020-00181-0)); and culturally adapted **pictograms** significantly improve low-literacy medication comprehension (`Phimarn et al. 2019`, [`PMC6505786`](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6505786/)).
* **Surgical De-Risking:** By **excluding** clinical symptom triage (eliminating Thai FDA SaMD risk) and **excluding** passport/ID storage or SSS billing reform (eliminating immigration/PDPA surveillance fear), `BridgeDose` becomes a crisp, buildable, zero-HIS-integration intervention with an undeniable Harvard HSIL health-equity narrative.

---

## 2. Target Users & End-to-End Flow

* **Primary End-Receiver:** **Burmese-speaking Myanmar migrant outpatients** in Thailand (starting in industrial/border hubs such as Samut Sakhon, Tak, or peri-urban Bangkok; modular architecture ready for Karen/Shan/Khmer audio packs later).
* **Point-of-Care Activator:** **Dispensing pharmacists, clinic nurses, and MHWs** at migrant-serving clinics, NGOs, and pharmacies.
* **4-Step Flow:**
  1. Staff taps **1-tap Thai regimen presets** (or scans existing `RDU` QR / optional cropped label) for 1–5 dispensed bags + marks `1 / 2 / 3` on bags.
  2. Staff taps **`ยืนยันถูกต้อง` (Confirm Accurate)** on a plain-Thai verification strip.
  3. Counter screen generates a **stateless QR code** encoding only short regimen codes (`?b=AMX500:1:TID:PC:7:FIN...` — **zero name, zero HN, zero ID/passport**).
  4. Migrant scans QR with their phone camera → opens an **offline-capable PWA** showing numbered bags, **Morning/Noon/Evening/Bedtime + meal pictograms**, and **human-recorded, MHW-verified Burmese audio** (`🔊`) explaining exact dosing and RDU warnings (usable in Airplane Mode at home).

---

## 3. MVP Scope, Exclusions & Honest AI Role

* **Must Build (v1):** Thai 1-tap top-20/25 regimen preset board + mandatory Thai verification gate + stateless QR encoder + offline Service Worker PWA + Burmese human-recorded audio & SVG pictograms + numbered bag matching (`1/2/3`).
* **Explicitly Excluded:** Symptom triage/chatbots, drug-interaction CDS, free-form LLM/MT translation, user logins/passwords/phone numbers/IDs, GPS tracking, HIS integration, App Store binaries, and push notifications.
* **Honest AI Verdict:** **AI is NOT essential to `BridgeDose` v1.** Free-form AI translation is explicitly **forbidden** (`<80%` MT error risk + hallucination hazard). Constrained Thai RDU OCR is kept strictly as an optional experimental accelerator—and will be **removed permanently** if counter tests show it pushes dispensing past `35–45 seconds` or misses PII (`83.2%` baseline recall).

---

## 4. Honest Weaknesses & Top 3 Risks (Nothing Hidden)

Independent self-critique (`25_VALIDATION_AND_SUCCESS_METRICS.md`) surfaced three real risks that could invalidate `BridgeDose`:
1. **Low-Tech & Commercial Substitutes:** Pharmacies already use `0.50 THB` Burmese zip-lock bags, Sharpie sun/moon marks (`1/2/3`), *Hygeia* Burmese labels, or hospital `ฉลากยาพูดได้` QR audio—and conversational Thai fluency or 2026 English-pivoted LLMs may reduce the comprehension gap.
2. **Rush-Hour Counter Time (`<20 sec` Reality):** Multi-step digital entry + two-phone QR scanning can easily drift to `45–90+ sec`, triggering pharmacist rejection.
3. **Uninsured Financial Barrier & Dialect Split:** `>50%–75%+` of informal migrants face cost/SSS-evasion/deportation barriers before reaching a pharmacy counter, and "Myanmar migrants" include Karen/Shan/Mon speakers beyond Burmese. *(In Samut Sakhon Hospital, foreign patients were `7.8%` of pharmacy counseling visits with `53.7%` DRPs—led by ADRs `41.05%` ahead of non-adherence `37.90%`, `Angkoonsit 2015`.)*

---

## 5. Measurable Success Indicators & Immediate Next Steps (Before Coding)

**No coding or pitch deck yet.** First, execute the **2-week validation gate** (`25_VALIDATION_AND_SUCCESS_METRICS.md`) using neutral Guide 4 & Guide 9 fieldwork:
1. **Partner Lock:** Secure `≥1` migrant NGO, clinic, or migrant-serving pharmacy + `2` native Burmese reviewers.
2. **5 Core Metrics & Go/No-Go Thresholds:**
   * **Dosing & RDU Warning Back-Translation Accuracy (`n = 15–20`, 3-arm test):** Must hit `≥90%` and beat both pre-printed Burmese bags/Sharpie marks AND 2026 LLM translation by **`≥+20 percentage points`**.
   * **Counter Card-Generation Time (`n = 5–8` pharmacists):** Median **`≤35–45 seconds`** for a 3-bag patient.
   * **Zero-Login QR & Offline Playback Rate:** **`≥85%`** of tested migrant phones succeed.
   * **Pharmacist/MHW Preference:** **`≥60%`** confirm real-world utility for high-warning/complex regimens.
   * **Abandonment Trigger:** If `0` partners commit in 14 days, comprehension edge `<20 pp`, or counter time exceeds `45 sec`, **abandon `BridgeDose` immediately** and pivot cleanly to fallback `Opp B` or `Opp C5` per [`20_MVP_EXPERIMENT_OPTIONS.md`](file:///c:/Users/annon/Desktop/CareFlow/research/phase2/20_MVP_EXPERIMENT_OPTIONS.md).
