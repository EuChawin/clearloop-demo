# Phase 3 Validation Plan, Risk Self-Critique & Success Metrics: `BridgeDose`

**Document:** `research/phase3/25_VALIDATION_AND_SUCCESS_METRICS.md`  
**Product:** `BridgeDose` (Narrowed Opp C6 — Zero-PII Thai-to-Burmese Audio-Pictogram Medication Bridge)  
**Epistemic Integrity:** **Zero real-world interviews, clinic trials, or NGO partnerships have been conducted yet.** Every behavioral, operational, and technical claim below that is not tied to a cited Phase 1/2 source is explicitly tagged `[Assumption]` and treated as unvalidated until field testing clears the Go/No-Go gates.

---

## 1. Independent Self-Critique: 6 Challenges That Could Break `BridgeDose`

Before committing engineering hours, an independent critical review challenged `BridgeDose` across six existential questions. We document every weakness transparently here—nothing is hidden.

| Challenge Question | Honest Weakness / Counter-Evidence Found | Mitigable or Fatal? | How We Test It Before Full Build |
| :--- | :--- | :--- | :--- |
| **1. What if the problem is less common—or overshadowed by cost/oral Thai fluency?** | `[Actual Research Finding]` While `<10%` of Myanmar migrants read Thai script (`15`, `16`), long-term industrial workers in Samut Sakhon often acquire conversational Thai listening (`A1+`). Furthermore, `>50%–75%+` of informal migrants remain uninsured (`16`)—meaning OOP fees and deportation fear block clinic access *before* pharmacy labels matter. In Samut Sakhon Hospital's outpatient counseling audit (`Angkoonsit 2015`, [TJPP](https://he01.tci-thaijo.org/index.php/TJPP/article/view/241857)), foreign patients were `7.8%` (`177/2,269`) of counseling visits and `53.7%` had DRPs, led by ADRs (`41.05%`) ahead of non-adherence (`37.90%`). | **Partially Mitigable / Testable** *(becomes fatal if migrants already understand verbal Thai + warnings adequately)* | Interview `n ≥ 8–12` Myanmar migrants + `n ≥ 3–5` MHWs (`18` Guide 9) on **actual RDU warnings & last-visit dosing errors** even among conversational Thai speakers. |
| **2. What if users already have satisfactory low-tech workarounds?** | `[Expert/Institutional Opinion]` Border/industrial pharmacies already use **pre-printed Thai–English–Burmese zip-lock bags (`ซองยาภาษาพม่า`, ~0.50 THB)**, Sharpie sun/moon/tablet marks (`1/2/3`), bilingual factory supervisors, and MHW verbal explanations. We have **zero proof yet** that `BridgeDose` outperforms a Burmese zip-lock bag + pen marks on actual home execution. | **Testable** *(fatal if pre-printed bags + pen marks match comprehension)* | Include a **pre-printed Burmese bag + Sharpie `1/2/3` mark** control in our comprehension & preference test (`Sec. 3`). |
| **3. What if existing tools already solve it?** | `[Expert/Institutional Opinion]` Thai pharmacy software (e.g., *Hygeia*) prints Burmese labels + QRs ([Hygeia](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFJ012A76M0d59gSZwpBca9S4qvUN-V7jH2XHDZ71zzbWv_AZ5NgRakByxW8fSKszOpF4iKzxgLk6XlCAEUzzwLJjpPBDbB7lnenUtuEHVgf9bTk4uiQgB73NyejQpAuU4=)); Thai hospitals deploy QR **"Talking Labels" (`ฉลากยาพูดได้`)** like Sangkha Hospital ([Sangkha Smart Label](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHCA0ko_LBjQFlvOBo40XVjfl6uKBuiFACRK1uqVADc518uqPWBK5RgE7O1DgE1tHA6R0TLZJSK5cwJriIKu-G5QHhO7hcKM78JiO1qD1ejoS2qFiowW0DSaojUcM_PzQFZbASgySSMDFO7TkduxVOj4IFattvI996lXDdgxYrt7Y-JY4cBgtz1kXppxtDTd-KZN3SVL66tdQYm2AInECYlKyEWGMP4Lhv2feAsfGflrg==)); `Phosri & Lertnattee (2019)` ([JHR](https://he01.tci-thaijo.org/index.php/JHR/article/view/199973)) showed English-pivoted translation beat direct Thai–Myanmar GT; and 2024–2026 multimodal LLMs (GPT-4o/Gemini) perform well in Thai pharmacology ([PMC](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHuITlY9Uf3DSFUCH_H5KV-lmC9mmodLpVPePgbO885WK6dHDmTm8CJPFdSx7uynPvsAcOBZBnNU5nn0EVevdP6avrPa1n54Bosa8CAll9yOmTkrK6G86uDjy58MGfpfw==)), though Burmese remains low-resource ([arXiv](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEtrAJwxagEwnrSjQWKK_oyhwSBcmYQflu5a9nYKgYebxl07abPxRINh3DzOXWneQlZFRcBttOKcF_DXtd8T4PGbSK-JQhTLZl0DqFmbVvN_s-k1G0sr5xqyw==)). | **Testable** *(fatal if modern LLM voice/English-pivot or Burmese stickers already hit ≥85% accuracy & adoption)* | Benchmark `BridgeDose` directly against **2026 LLM voice translation + Burmese zip-lock bags**, and verify *Hygeia*/`ฉลากยาพูดได้` penetration in field interviews. |
| **4. What if implementation fails in real clinics/pharmacies?** | `[Actual Research Finding]` / `[Assumption]` Hospital technical dispensing averages `~5 min` (`<20 sec` labeling, `15`). Requiring device unlock + photo/presets + verify + QR scan + `1–2 MB` PWA load + bag numbering will likely take **45–90+ seconds**—too slow for rush hour. Plus, Myanmar workers include **Shan, Karen, Mon, and Rakhine** speakers (`21`), and a student team has **zero committed Samut Sakhon/Tak partner** yet. | **Critical Operational Risk** | Run timed counter simulations (`n ≥ 5` pharmacists) and secure `≥1` NGO/clinic partner **before** hackathon build lock. |
| **5. What if AI (OCR) adds unnecessary complexity?** | `[Actual Research Finding]` `15` & `21` showed curated Thai label OCR missed **16.8% of PII (`83.2%` recall)**, and 1-tap presets generate the exact same QR payload faster and with zero image transfer. Keeping OCR in v1 solely to look "AI-powered" is AI-washing. | **Mitigable Today** | **Default v1 to 100% deterministic 1-tap presets + RDU QR decoding**; drop OCR completely unless timed tests prove OCR beats presets on ≥5-item chronic bags without adding latency. |
| **6. What evidence forces us to ABANDON `BridgeDose`?** | See explicit **No-Go / Abandonment Gates** in Section 4 below. | **Governance Gate** | Enforce strict 2-week pre-build Go/No-Go review. |

---

## 2. Three Biggest Failure Risks & How We Will Test Them

1. **Counter Time-Budget Rejection (`>45 seconds`):** Pharmacists have `<20 seconds` for labeling (`15`); if generating a 3-bag QR takes `>45 sec` or demands an extra clinic tablet they don't keep unlocked, staff will revert to Sharpie `1/2/3` marks.
   * *Test:* Timed mock-dispensing trials with `n = 5–8` real community/OPD pharmacists in migrant-dense zones.
2. **Negligible Advantage Over Existing Workarounds:** Pre-printed `0.50 THB` Burmese bags, bilingual coworkers, or 2026 English-pivoted LLM voice translation may already cover routine acute prescriptions well enough that nobody scans QR cards.
   * *Test:* Controlled 3-arm comprehension & preference benchmark (`n = 15–20` Burmese-speaking migrants) comparing Thai RDU bags + Sharpie vs. pre-printed Burmese bags / 2026 LLM translation vs. `BridgeDose` (measuring **both** basic dose timing **and** RDU warnings like *"finish course"* / *"GI bleeding"* / *"do not skip breakfast"*).
3. **Lack of Partner & Dialect Fit (Burmese vs. Karen/Shan/Mon):** Without an active migrant-health NGO, border clinic, or Samut Sakhon/Bangkok pharmacy partner, students cannot recruit authentic users, verify Burmese audio nuances, or reach non-Burmese ethnic speakers (`21`).
   * *Test:* Secure **at least 1 formal pilot/co-design NGO, MHW group, or migrant-serving pharmacy** and native audio reviewers within Week 1 of fieldwork.

---

## 3. Remaining Hypotheses & Practical Real-World Validation Plan

Every hypothesis below is currently `[Assumption]` (unvalidated):

1. **H1 (Warning & Multi-Bag Comprehension Gap):** Burmese-speaking migrants with basic conversational Thai still misunderstand **≥35%** of critical RDU warnings, meal restrictions, or course-completion rules on Thai bags and `0.50 THB` Burmese bags.
2. **H2 (Counter Workflow Viability):** Using **1-tap presets (zero OCR)** + Sharpie `1/2/3` bag marks, pharmacists/MHWs can generate and verify a 3-bag QR card in **≤35 seconds** and prefer it for complex/high-warning regimens.
3. **H3 (Zero-PII QR Adoption & Audio Comprehension):** `≥85%` of Burmese-speaking migrants trust scanning a login-free QR card and achieve **≥90%** back-translation comprehension on dose + timing + warning (beating Thai RDU bags and machine translation by **≥20 percentage points**).
4. **H4 (Optional OCR Value — Only If Needed):** On `≥30` physically redacted Thai RDU bags, cropped OCR reaches `≥90%` slot accuracy and `≥95%` header-exclusion faster than manual preset selection on ≥5-item bags; otherwise **drop OCR**.

### Concrete 2-Week Field Validation Protocol (Using `18` Guide 4 + Guide 9 Additions from `21`)
* **Week 1 — Partner Lock & Qualitative Discovery (`Zero-PHI`):**
  * Reach out to `3–5` migrant health NGOs, Samut Sakhon/Tak/Bangkok migrant-serving pharmacies, or university MHW networks to secure `≥1` co-validation partner and `2` bilingual native Burmese reviewers.
  * Conduct `n = 8–12` neutral interviews with Burmese-speaking workers + `3–5` MHWs (`21` Guide 9: probe oral Thai fluency, Burmese script literacy, Shan/Karen dialect split, current bags/translators, QR/camera habits, and trust) + `n = 5–8` pharmacists (`18` Guide 4: probe current Burmese labels, *Hygeia*, Sharpie marks, and rush-hour time limits).
* **Week 2 — Pre-Build Audio Co-Design & 3-Arm Benchmark (`n = 15–20`):**
  * Record & double-back-translate the top `20` Thai RDU drug-class & warning audio clips in natural Burmese.
  * Run the `n = 15–20` **3-arm back-translation comprehension test** (Arm 1: Thai RDU bag + Sharpie marks / Burmese zip-lock bag; Arm 2: 2026 Google Translate / LLM camera/voice; Arm 3: `BridgeDose` Offline Audio-Pictogram Card) plus the `n = 5–8` timed counter trial (`seconds` per 3-bag patient).

---

## 4. Measurable Success Indicators & Strict Go / No-Go Criteria

### 5 Measurable Indicators for the Solution & Hackathon
1. **Dosing & RDU Warning Back-Translation Accuracy (%):** `%` of participants correctly stating pill count, meal timing, duration, and primary safety warning across 3 sample regimens (`target ≥90%`, and `≥+20 pp` above comparison arms).
2. **Counter Card-Generation Time (Seconds):** Median elapsed time for a pharmacist/MHW to generate, verify, and display a 3-bag QR card (`target ≤35 seconds`).
3. **Zero-Login QR Scan & Offline Playback Completion (%):** `%` of migrant participants' own smartphones successfully scanning the QR and playing Burmese audio in Airplane Mode (`target ≥85%`).
4. **Staff Preference / Usability Score:** `%` of tested migrant-serving pharmacists/MHWs stating `BridgeDose` is clear enough to use for high-warning or complex patients (`target ≥60%`).
5. **Constrained OCR Gate (Optional Add-On Only):** Slot accuracy (`≥90%`) and non-PII masking (`≥95%`) across `30+` redacted bags—**excluded from v1 if unmet or slower than presets**.

### Non-Negotiable Go / No-Go & Abandonment Gates
* **GO (Lock `BridgeDose` for Harvard HSIL 2027 Build):**
  * `≥1` NGO, clinic, or migrant-serving pharmacy confirms real partner access **AND**
  * 3-arm comprehension achieves `≥90%` (`≥+20 pp` over Thai bags + pen marks and machine translation) **AND**
  * Median 3-bag counter time `≤45 sec` with `≥85%` smartphone QR scan success.
* **ABANDON `BridgeDose` IMMEDIATELY (Pivot to `Opp B` or `Opp C5` per `19`/`20`) if ANY of the following occurs:**
  1. **Zero Partner Access:** After 10–14 days of outreach, `0` migrant clinics, NGOs, or migrant-serving pharmacies commit to user access/audio validation.
  2. **No Comprehension Edge:** `BridgeDose` fails to beat pre-printed Burmese bags + Sharpie marks OR 2026 English-pivoted LLM voice translation by `≥20 percentage points` (`n ≥ 15`).
  3. **Counter Time Rejection:** Median 3-bag generation exceeds `45 seconds` and `>50%` of interviewed pharmacists reject using it during clinic/pharmacy hours.
  4. **Oral Fluency / Cost Dominance:** `≥75%` of interviewed migrants report they already understand verbal pharmacist dosing in Thai/Burmese bags clearly and identify OOP cost/legal status as the sole barrier.
