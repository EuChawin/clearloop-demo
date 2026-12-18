# Phase 3 MVP Scope & Architecture: `BridgeDose`

**Document:** `research/phase3/24_MVP_SCOPE_AND_ARCHITECTURE.md`  
**Product:** `BridgeDose` — Zero-PII, Offline-Capable Thai-to-Burmese Audio-Pictogram Medication Bridge  
**Design Principle:** Prioritize counter speed (`≤20 seconds`), zero patient-data liability (PDPA/non-SaMD), and offline reliability over technical bloat.

---

## 1. Single Core Problem the MVP Solves

Enable a Thai-speaking pharmacist, clinic nurse, or Migrant Health Worker (MHW) to convert **1–5 standard Thai medication bags (`ซองยา`)** into a **verified, offline-capable Burmese audio + visual pictogram dosing card** for a Myanmar migrant outpatient—with **zero hospital HIS integration**, **zero personal data stored**, and a **realistic counter target of ≤30–45 seconds** (built around 1-tap presets first, avoiding multi-step OCR delays where possible).

---

## 2. Exact MVP Features (Strictly Scoped)

1. **Fast Counter Intake (Pharmacist / Nurse / MHW View — Thai UI, Zero-AI Default):**
   * **Primary Mode — 1-Tap Quick Preset Tiles (Non-AI Core):** Curated board of the **top 20–25 high-frequency OPD/pharmacy drug & regimen templates** (antibiotics, diabetes, hypertension, NSAIDs/gastritis, antihistamines, TB/cough, pediatric/adult syrups) + existing `RDU` QR decode support so staff can build a 3-bag card in **3–6 taps without camera cropping or API latency**.
   * **Optional Experimental Mode — Constrained Thai RDU Label OCR:** Available strictly as a secondary input accelerator for non-preset multi-drug bags (using a header-excluding crop frame to strip names/HNs); **scheduled for removal if counter-timing tests (`25`) show OCR pushes total workflow past 45 seconds**.
2. **Mandatory Thai Human Verification Gate:**
   * Displays the selected/parsed schedule in crisp Thai (*"แอมม็อกซีซิลลิน 500 มก. — ครั้งละ 1 แคปซูล วันละ 3 ครั้ง หลังอาหาร — กินยาติดต่อกันจนหมด"*) with fast pill-qty/meal toggles and a mandatory **`ยืนยันถูกต้อง` (Confirm Accurate)** button. No card or QR can be generated without staff confirmation.
3. **Deterministic Slot-to-Audio + Pictogram Card Generator:**
   * Maps confirmed slot codes strictly onto **pre-approved, human-recorded Burmese audio clips** and **culturally validated dosing pictograms** (Sunrise / Noon / Sunset / Moon + Rice-Bowl meal timing + visual pill icons + color/number Bag #1 / #2 / #3 badges + RDU key warning icon).
   * Supports **modular language packs** (`Burmese` fully populated for v1; architecture ready to drop in `Karen` / `Shan` / `Khmer` JSON+MP3 bundles).
4. **Stateless QR Transfer & Offline-First Migrant PWA (`Patient Card View`):**
   * Generates a compact URL + QR code encoding **only** short regimen codes (e.g., `?v=1&lang=my&b=AMX500:1:TID:PC:7:FIN,IBU400:1:TID:PC:3:STOM`).
   * Patient scans with any native phone camera or browser—no app download, no account, no OTP. *(Zero-phone/no-QR fallback: counter device can also play audio aloud or print/screenshot a numbered pictogram slip.)*
   * **Service Worker Pre-Caching:** Once the ultra-lightweight PWA shell (`<1.5 MB` target using compressed Opus/MP3 clips) caches on first open or clinic Wi-Fi, all audio playback and pictograms work **100% offline in Airplane Mode** at home or in factory dormitories.
5. **Low-Cost Bag Matching (`1 / 2 / 3` Marker Sync):**
   * Each generated card displays a bold **`1`, `2`, `3` badge** matching a quick Sharpie number (or colored dot) written directly on the physical drug bag by the pharmacist—eliminating sticker-supply dependency.

---

## 3. Features Explicitly Excluded (Out of Scope for MVP & Hackathon)

To protect safety, speed, PDPA compliance, and hackathon realism, the MVP explicitly **EXCLUDES**:
* **NO** symptom checker, illness intake, or diagnostic triage *(avoids Thai FDA SaMD classification and dialect mis-triage errors)*.
* **NO** free-form LLM / Google Translate translation of arbitrary doctor notes *(prevents `<80%` MT errors and hallucinated dosing)*.
* **NO** automated drug-drug interaction engine or cross-hospital deprescribing recommendations *(requires full clinical history and crosses into SaMD CDS)*.
* **NO** user accounts, passwords, phone numbers, Thai ID / passport / work-permit fields, HN fields, or GPS location logging *(eliminates undocumented-worker surveillance fear and PDPA Sec. 26/28 database liability)*.
* **NO** hospital HIS/LIS/HOSxP read or write API integration *(zero IT/CII bottleneck)*.
* **NO** push-notification reminder engine or LINE OA subscription billing *(avoids 3.3% app churn and LINE lock-screen stigma)*.
* **NO** native iOS/Android App Store binaries *(zero storage/Play Store password barriers)*.

---

## 4. Technology Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│ COUNTER DEVICE (Pharmacist / Nurse / MHW Browser — Thai UI)             │
│  1. Intake: [1-Tap Preset Tile] OR [Cropped Label Photo (No Name/HN)]   │
│  2. Optional Constrained OCR Adapter -> Structured Slot JSON Only       │
│  3. Mandatory Thai Human Verification Gate ("ยืนยันถูกต้อง")             │
│  4. Stateless Encoder -> Compact URL + QR (?b=AMX500:1:TID:PC:7:FIN...) │
└───────────────────────────────────┬─────────────────────────────────────┘
                                    │ (Camera QR Scan — Zero Login / Zero DB)
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ PATIENT DEVICE (Offline-First PWA + Service Worker — Burmese UI/Audio)  │
│  1. Decodes stateless URL parameters locally in browser memory          │
│  2. Deterministic JSON Lookup -> Pictogram SVG Grid + Pre-Recorded MP3  │
│  3. Zero PII stored on server; Optional IndexedDB local card cache      │
└─────────────────────────────────────────────────────────────────────────┘
```

### Key Architectural Decisions
* **Frontend:** Lightweight static React / Vite or Next.js static export + PWA Service Worker (`Workbox`) caching all SVG pictograms and compressed Opus/MP3 Burmese audio clips (`~64 kbps`, ~15–25 KB per phrase).
* **Stateless Regimen Payload:** All dosing state lives inside the URL query string encoded in the QR code (`≤300` bytes for 4–5 bags, easily scannable by cheap Android cameras). **There is no patient database.**
* **Optional OCR Microservice (Strictly Stateless & Cropped):** If OCR mode is used, the client crops strictly to the drug/instruction zone before sending an image to a stateless Thailand/regional-compliant OCR/vision endpoint, discards the image immediately in RAM (zero disk retention), and returns structured enum codes to the Thai verification screen. If offline or slow, staff switches to Mode B (1-tap presets) instantly.

---

## 5. Minimum Data Required

Zero real patient data is required to build or run `BridgeDose`:
1. **Curated Top-20 Thai RDU Regimen Dictionary:** Verified against Thailand MOPH Rational Drug Use (RDU) Hospital *"PLEASE"* standard label phrasing (`15`), covering core antibiotic, diabetes, hypertension, analgesic/NSAID, GI, and allergy instructions plus the 6–8 highest-risk RDU warnings (e.g., *finish full course*, *take immediately after food / GI risk*, *hypoglycemia awareness*, *stop for severe rash/muscle pain*, *drowsiness/avoid machinery*).
2. **MHW / Native-Speaker Verified Burmese Audio Clips:** Short, clear spoken recordings (~3–8 seconds each) for each drug-class action, timing slot, and warning—checked via back-translation by at least 2 independent bilingual Myanmar speakers / MHWs before bundling.
3. **Culturally Validated Pictogram SVGs:** Standard open-licensed or custom high-contrast icons aligned with proven Thai pharmaceutical pictogram semantics (`Phimarn et al. 2019`, `PMC6505786`).
4. **Synthetic / Physically Redacted Evaluation Dataset:** `30+` anonymized/redacted Thai drug-bag photos (including non-RDU clinics and thermal print) strictly for offline OCR benchmarking (`25_VALIDATION_AND_SUCCESS_METRICS.md`).

---

## 6. AI Components (Scoped Strictly)

* **AI Component (`Optional Input Accelerator Only`):** Multimodal OCR / structured slot parser mapping a cropped Thai medication label image to fixed enum tokens (`drug_key`, `qty`, `frequency`, `meal_timing`, `duration`, `warning_code`).
* **Non-AI Deterministic Core:**
  * **100% deterministic mapping** from verified enum tokens → pre-recorded human Burmese audio + SVG pictograms.
  * **Zero generative LLM text** shown to the patient.
  * **Zero clinical inference.**
* **Fallback Parity:** Because Mode B (1-tap preset tiles) produces the *exact same* stateless QR payload, the product remains 100% functional even with OCR disabled.

---

## 7. Safety, PDPA B.E. 2562 & Thai FDA SaMD Considerations

| Risk Vector | Mitigation Built Into MVP Architecture |
| :--- | :--- |
| **Thai FDA SaMD (Medical Device Act B.E. 2551 / 2562)** | `[Expert/Institutional Opinion]` `BridgeDose` performs **zero** diagnosis, symptom triage, risk scoring, or dosing calculation. It purely translates and replays **already-dispensed, pharmacist-confirmed** label instructions in audio/visual form—sitting cleanly outside SaMD regulation (`15`, `21`). |
| **PDPA B.E. 2562 (Sections 26 & 28)** | **Zero-Database / Zero-PHI Architecture:** No patient name, HN, national ID, passport, phone number, or GPS coordinate is ever entered, transmitted, or stored. Even in optional OCR mode, the capture frame crops out the patient header, and images are never persisted. |
| **Migrant Surveillance / Deportation Fear** | Undocumented workers (`>50%–75%+` uninsured in border/informal zones, `16`) fear digital registration. A stateless QR + offline PWA requiring **no login, no phone number, and no server account** eliminates institutional tracking risk. |
| **OCR Misread / Wrong Timing Harm** | Mandatory **Thai Human Verification Gate** prevents unverified OCR output from ever encoding into a QR code, and color/number bag badges (`Bag 1, 2, 3`) prevent swapping bags at home. |

---

## 8. Prototype Demonstration Scenario (3-Minute Harvard HSIL Live Demo)

* **Setup:** Two phones side-by-side (Phone A = Pharmacist/Clinic Tablet; Phone B = Migrant Patient's Android phone **switched to Airplane Mode after initial PWA cache** to prove offline capability). Three **synthetic, zero-PHI** Thai hospital/pharmacy drug bags marked with colored dot stickers (`1 Red`, `2 Blue`, `3 Yellow`):
  * **Bag 1 (`Red`):** *Amoxicillin 500 mg* — 1 cap 3x/day after meals × 7 days + RDU warning *"Finish full course"*.
  * **Bag 2 (`Blue`):** *Ibuprofen 400 mg* — 1 tab 3x/day **immediately after meals** + RDU warning *"Stomach irritation; stop if black stool or severe pain"*.
  * **Bag 3 (`Yellow`):** *Glipizide 5 mg* — 1 tab before breakfast + RDU warning *"Hypoglycemia risk; do not skip breakfast"*.
* **Live 60-Second Flow:**
  1. Demonstrator snaps Bag 1 + taps Bags 2–3 presets on Phone A → Thai verification strip highlights exact doses & warnings → taps **`ยืนยัน (Confirm)`** (`<15 sec` total).
  2. Phone A displays a single stateless QR code (noting **zero patient name/ID** inside the QR string).
  3. Phone B (in **Airplane Mode**) scans the QR → instantly opens 3 color/number-coded visual cards (`Red 1`, `Blue 2`, `Yellow 3`) organized into **Morning / Noon / Evening** slots with Rice-Bowl meal pictograms.
  4. Demonstrator taps the **`🔊` Play button** on **Bag 2 (Blue)** and **Bag 3 (Yellow)**: judges hear clear, natural native Burmese audio explaining *immediately after food* and *never skip breakfast after taking Glipizide*—contrasted on-screen with an actual Google Translate mis-phrasing example (`Phosri & Lertnattee 2018` `<80%` pharmacy accuracy).

---

## 9. Evaluation Method (Before Final Pitch)

1. **Counter Efficiency Test:** Time `n = 5–8` pharmacists/pharmacy students generating a 3-bag `BridgeDose` QR card using OCR vs. 1-tap presets against Thailand's `~20-second` labeling reality (`15`).
2. **Redacted Label OCR Stress Test:** Benchmark OCR slot extraction & header-exclusion accuracy on `30+` physically redacted Thai drug bags (RDU + non-RDU clinics + faded thermal print + handwritten edits).
3. **3-Arm Back-Translation Comprehension Benchmark (`n = 15–20` Burmese-speaking migrant participants, zero PHI):** Randomize participants across:
   * *Arm 1:* Standard Thai RDU bags alone
   * *Arm 2:* Standard Thai bags + Google Translate
   * *Arm 3:* `BridgeDose` Audio-Pictogram QR Card
   Measure exact % comprehension of **dose quantity, meal timing, duration, and key RDU warning** via structured teach-back.
