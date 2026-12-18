# AI Opportunity, Safety & Student-Feasibility Analysis Across 9 Healthcare Applications

**Document:** `research/final_direction/04_AI_OPPORTUNITY_ANALYSIS.md`  
**Role:** F3 — AI Opportunity, Safety & Student-Feasibility Architect  
**Context:** Final Research Mission — Harvard HSIL Hackathon 2027 (Thailand Health System & Cross-Market Applicability)

---

## Executive Methodological Principles

This analysis evaluates **9 candidate AI applications** across hospital, outpatient, payer, and community delivery under three non-negotiable engineering and regulatory constraints:

1. **No AI for AI's Sake:** Every application is ruthlessly tested against deterministic software, validated clinical equations (e.g., CKD-EPI, KDIGO, NEWS2/ESI), and structured relational rule engines. Where conventional software is safer, cheaper, or more accurate, this document explicitly recommends **against** AI.
2. **Zero HIS Write-Access Prerequisite for Prototyping:** Student teams cannot obtain Day-1 production write-access to Thai Ministry of Public Health (MOPH) or private hospital HIS databases (`HOSxP`, `JHCIS`, `SSB`, `TrakCare`). Prioritized concepts must build and benchmark cleanly on **verified open datasets, credentialed de-identified corpora, or synthetic FHIR/clinical schemas**.
3. **Verified Regulatory & Privacy Anchors:**
   - **Thailand PDPA B.E. 2562 (2019), Section 26:** Classifies health data and medical records as **Sensitive Personal Data**, requiring **explicit consent** unless narrow statutory exemptions apply (vital interests where incapable of consenting, public health / disease control, social security/legal obligations, or scientific/statistical research under strict safeguards).
   - **Thai FDA SaMD (Medical Device Act B.E. 2551 & Amendment No. 2 B.E. 2562):** Software intended for diagnosis, prevention, monitoring, treatment, or physiological support is regulated as a **Class 1–4 Medical Device** ([medical.fda.moph.go.th](https://medical.fda.moph.go.th); [SaMD Risk Classification](https://medical.fda.moph.go.th/samd-head/riskclass_samd/)). Basic administrative/EHR storage or pure data display without analytical medical interpretation is excluded, whereas AI triaging, diagnosing, or recommending treatment is SaMD requiring a licensed Thai establishment, ASEAN CSDT dossier, and "locked version" strategy.
   - **US FDA Non-Device CDS (21st Century Cures Act Section 3060(a) / FD&C Act Section 520(o)(1)(E)):** Software is excluded from medical device regulation **only if it satisfies ALL FOUR criteria simultaneously** ([FDA Final CDS Guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-software)):
     1. *Not* intended to acquire, process, or analyze medical images or IVD/signal waveforms.
     2. Intended only for displaying, analyzing, or printing medical information (patient history, labs, guidelines).
     3. Intended to support or provide recommendations to a **Healthcare Professional (HCP)** (never direct-to-patient/caregiver clinical directives).
     4. Enables the HCP to **independently review the basis** for each recommendation (no opaque "black box" outputs or time-critical directive overrides).

---

## Evaluation of the 9 AI Applications

---

### 1. Bilingual Thai/English Inpatient Discharge Summary & ICD-10-TM / TDRG Evidence-Gap Copilot
*(Pre-Audit Clinical Documentation Integrity [CDI] Assistant checking chart evidence against TDRG/SCAD rules before coder/NHSO submission)*

1. **What data it needs (exact inputs):**
   - Unstructured inpatient progress notes, admission H&P, operative/procedure notes, consultation notes, and discharge orders (typically code-switched Thai narrative + English clinical terms/abbreviations).
   - Structured lab trends (e.g., serum creatinine, electrolytes, cultures, troponin), vital signs, medication administration records (MAR), and imaging impressions.
   - Reference rulebases: **ICD-10-TM** (Thai Modification) tables ([thcc.or.th](http://thcc.or.th)), **TDRG** (e.g., V6.3.4) grouping definitions and Standard Coding Guidelines (*ICD-10-TM Volume 5*) ([tcmc.or.th](https://www.tcmc.or.th)), and NHSO **SCAD** (*Summary and Coding Audit Database*) common denial/audit triggers.
2. **What AI actually does (NLP/LLM/RAG/CV/ML task):**
   - **Cross-Lingual Entity & Evidence Extraction (LLM + Clinical NER):** Parses messy, code-switched Thai/English progress notes and labs to detect *clinically evidenced* diagnoses/complications (e.g., acute kidney injury via KDIGO creatinine delta, sepsis, malnutrition, respiratory failure) that physicians treated but omitted from the final discharge summary.
   - **Rule-Grounded RAG Verification:** Retrieves exact ICD-10-TM / TDRG Volume 5 documentation criteria and flags **evidence gaps** (e.g., physician wrote *"AKI"* or *"Sepsis"* without documenting baseline Cr or SOFA/infection source, or documented *"SCAD/ACS"* without linking angiogram evidence) prior to coder lock and NHSO E-Claim submission.
   - **Drafting Aid:** Generates a structured bilingual Thai-English discharge summary draft with inline links to supporting chart timestamps.
3. **Why conventional software is insufficient:**
   - Existing Thai hospital grouper software (e.g., TCMC *TGRP* / *TDRG Seeker*) is **100% deterministic**—and remains mandatory for final Adjusted Relative Weight (`AdjRW`) calculation—but it **only operates on codes already assigned by human coders**. Deterministic rules cannot read unstructured, bilingual physician free-text progress notes, resolve Thai/English medical abbreviations, or detect when a documented lab abnormality contradicts or lacks a matching physician diagnosis statement before NHSO post-payment audit.
4. **What level of accuracy is necessary:**
   - **Evidence Extraction Recall (Sensitivity) $\ge 90\%$** for major CC/MCC conditions driving TDRG weight shifts; **Citation Precision $\ge 95\%$** (zero fabricated lab values or unsupported diagnosis claims, as hallucinated diagnoses cause **DRG upcoding / fraud** during NHSO audits).
   - Deterministic TDRG grouping logic itself must remain **100% rule-based** (AI must never predict `AdjRW` weights directly).
5. **What happens when the AI makes a mistake:**
   - **False Positive (Hallucinated/Over-suggested diagnosis):** Triggers **upcoding / DRG creep**, causing NHSO eMA / SCAD audit clawbacks, financial penalties, and reputational/legal liability for the hospital.
   - **False Negative (Missed undocumented CC or missing evidence link):** Hospital loses legitimate TDRG reimbursement (`AdjRW` underpayment) or fails post-payment audit for insufficient chart justification.
   - **Clinical Risk (Patient-facing discharge errors):** If discharge medication reconciliation or follow-up instructions are hallucinated in the patient summary, post-discharge adverse drug events occur.
6. **How human oversight works:**
   - **Dual Human-in-the-Loop Gate:** (a) **Attending Physician Gate** reviews flagged *documentation gaps* before signing the discharge summary—every prompt requires a verbatim quote or lab timestamp from the chart (e.g., *"Cr rose 0.9 → 2.1 mg/dL on Day 3; confirm if AKI present and document etiology"*); (b) **Certified Medical Coder Gate** reviews suggested ICD-10-TM / ICD-9-CM mappings and runs the official deterministic TDRG grouper before NHSO submission. The AI never auto-commits codes to billing.
7. **Whether data can realistically be obtained by students:**
   - **Feasible via Open + Synthetic Hybrid (Zero HIS Write-Access Needed):**
     - *English/Structural EHR Baseline:* **MIMIC-IV** ([physionet.org/content/mimiciv/](https://physionet.org/content/mimiciv/)), **MIMIC-IV-Note** (331,000+ discharge summaries: [physionet.org/content/mimic-iv-note/](https://physionet.org/content/mimic-iv-note/)), **MIMIC-IV-Ext-BHC** (Brief Hospital Course benchmark: [physionet.org/content/mimic-iv-ext-bhc/](https://physionet.org/content/mimic-iv-ext-bhc/)), and **Asclepius Synthetic Clinical Notes** ([Hugging Face](https://huggingface.co/datasets/starmpcc/Asclepius-Synthetic-Clinical-Notes)).
     - *Thai Coding & Bilingual Gap:* Official **TCMC** manuals/groupers ([tcmc.or.th](https://www.tcmc.or.th)) and **THCC** code standards ([thcc.or.th](http://thcc.or.th)) are publicly accessible, and **Typhoon-Si-Med** ([Hugging Face](https://huggingface.co/typhoon-ai/typhoon-si-med-thinking-4b-research-preview)) / **thai-med-pack** ([Hugging Face](https://huggingface.co/datasets/Thaweewat/thai-med-pack)) provide Thai medical terminology. *Limitation:* No public Thai inpatient progress-note corpus exists due to PDPA; students must translate/synthesize bilingual code-switched Thai inpatient charts from MIMIC-IV/Synthea timelines and validate rubric accuracy with 1–2 Thai hospital coders.
8. **Privacy, PDPA B.E. 2562 & Thai FDA / US FDA SaMD regulatory risk:**
   - **Regulatory Classification: Non-SaMD Administrative / Documentation & Revenue-Cycle Tool (Low SaMD Risk).**
   - Under **Thai FDA**, medical documentation, coding audit, and hospital reimbursement administration are excluded from medical devices provided the tool does not diagnose patients or alter acute clinical therapy. Under **US FDA Section 520(o)(1)(E)**, if framed strictly for administrative coding/CDI—or as HCP documentation support with 100% transparent chart citations—it avoids device regulation.
   - **PDPA B.E. 2562:** Inpatient charts contain Section 26 sensitive health data. Must run on **on-premise hospital servers or PDPA-compliant local Thai cloud/VPC** with zero third-party LLM training retention, or de-identify PHI prior to external API inference.

---

### 2. Closed-Loop Radiology / Actionable Incidental Finding Extractor & Follow-Up Tracker
*(NLP parsing free-text CXR/CT/ultrasound impressions + MOPH AI-CXR outputs to flag missed follow-ups)*

1. **What data it needs (exact inputs):**
   - Free-text radiology report `Findings` and `Impression` sections (Thai/English CXR, CT, ultrasound reports).
   - Structured outputs/metadata from existing **MOPH AI-CXR** deployments (e.g., Thai-FDA-registered **Inspectra CXR** / **RAMAAI CXR** abnormality flags & probability scores across the 887 target public hospitals).
   - Follow-up action logs: whether an outpatient appointment, repeat CT/sputum AFB test, or specialist referral was ordered within the recommended window.
2. **What AI actually does (NLP/LLM/RAG/CV/ML task):**
   - **Clinical NLP / LLM Information Extraction:** Parses unstructured radiology text to detect: (a) **Actionable Incidental Findings (AIF)** (e.g., solitary pulmonary nodule, adrenal mass, suspicious liver lesion), (b) **epistemic hedging & negation** (*"cannot rule out neoplasm"*, *"no acute infiltrate, however 7 mm RUL nodule noted"*), (c) **explicit or implied follow-up timeframe** (*"recommend 3–6 month LDCT"*, *"correlate clinically / sputum AFB"*), and (d) **discordance** between an AI-CXR heatmap flag (e.g., high nodule/TB score) and a rapid GP/radiologist clearance note.
   - **Deterministic Escalation Engine (Non-AI):** Once structured into `{finding, urgency_tier, timeframe_days, recommendation_present}`, a pure relational state machine tracks whether a corresponding order/visit occurred and triggers closed-loop reminders.
3. **Why conventional software is insufficient:**
   - Regex and keyword search fail catastrophically on radiology prose due to **negation** (*"no pulmonary nodule seen"* vs. *"nodule cannot be excluded"*), **uncertainty qualifiers** (*"likely benign granuloma, though interval follow-up advised"*), **copy-paste historical priors** (*"stable 6 mm nodule since 2023"* vs. *"new 6 mm nodule"*), and **implicit non-standardized Thai/English phrasing** across busy radiologists and rural GPs.
4. **What level of accuracy is necessary:**
   - **Sensitivity (Recall) $\ge 95\%$ (FNR $\le 5\%$)** for high-severity actionable findings (suspicious masses, pneumothorax, pulmonary embolism, presumptive TB/lung cancer nodules requiring follow-up).
   - **Precision $\ge 80\%–85\%$** (false positives are tolerable if human-reviewed by a nurse coordinator, though high FP rates cause alert fatigue).
5. **What happens when the AI makes a mistake:**
   - **False Negative (Missed incidental finding):** A 6–12 month delay in diagnosing early lung cancer or infectious TB—precisely the preventable mortality gap MOPH's NHSO AI-CXR rollout targets.
   - **False Positive (Negated/stable finding flagged):** Nurse/GP spends 2 minutes verifying the report and dismisses the ticket (low clinical harm, manageable operational cost).
   - **Discordance Mis-escalation:** If framed as overriding a physician rather than flagging an unclosed loop, creates clinician friction.
6. **How human oversight works:**
   - **Evidence-Linked Closed-Loop Queue:** The tracker never contacts patients directly or auto-orders scans. A **nurse navigator / radiology coordinator** (or ordering GP) views a daily exception queue displaying the **exact highlighted sentence** from the radiology report alongside the MOPH AI-CXR flag and current HIS order status (`No follow-up scheduled`), clicking **Confirm & Route** or **Dismiss (Clinically Addressed)**.
7. **Whether data can realistically be obtained by students:**
   - **Very High Feasibility (Best-in-Class Open Datasets, Zero HIS Write-Access Needed):**
     - **MIMIC-IV-Note** (`2.3M+` radiology reports: [physionet.org/content/mimic-iv-note/](https://physionet.org/content/mimic-iv-note/)).
     - **RadGraph** ([physionet.org/content/radgraph/](https://physionet.org/content/radgraph/)), **RadGraph2** (longitudinal tracking across priors: [doi.org/10.13026/q65y-9688](https://doi.org/10.13026/q65y-9688)), **RadGraph-XL** ([doi.org/10.13026/j8e7-pr22](https://doi.org/10.13026/j8e7-pr22)), and `F1-RadGraph` evaluation scripts ([github.com/Stanford-AIMI/radgraph](https://github.com/Stanford-AIMI/radgraph)).
     - **INSPECT** (longitudinal CTPA impressions + EHR outcomes: [som-shahlab.github.io/inspect-website/](https://som-shahlab.github.io/inspect-website/) / [Redivis](https://redivis.com/datasets/ak51-d519)).
     - **Open-i IU X-Ray** ([openi.nlm.nih.gov](https://openi.nlm.nih.gov/)), **MIMIC-CXR** ([physionet.org/content/mimic-cxr/](https://physionet.org/content/mimic-cxr/)), and published AIF LLM extraction benchmarks ([Frontiers in Medicine 2025](https://www.frontiersin.org/articles/10.3389/fmed.2025.1702082/full); [PMC9234857](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9234857/)).
     - Standalone prototype runs purely on exported report text/JSON without touching hospital PACS or HIS write APIs.
8. **Privacy, PDPA B.E. 2562 & Thai FDA / US FDA SaMD regulatory risk:**
   - **Regulatory Classification: Non-Device Administrative Care-Coordination / CDS (Conditional — Low Risk if Scoped Strictly to Text & Tracking).**
   - **Critical Boundary:** Inspectra CXR / RAMAAI CXR already hold Thai FDA SaMD clearance for *pixel analysis*. This tool must **NEVER analyze raw DICOM/X-ray images**—it only parses *already-interpreted text reports* and *existing structured AI flags* to track administrative follow-up completion. Under **US FDA Section 520(o)(1)(E)**, parsing written reports for an HCP with verbatim source text satisfies all 4 criteria (Criterion 1: no image/signal processing; Criterion 2: medical info analysis; Criterion 3: HCP-facing; Criterion 4: transparent verbatim basis). Under **Thai FDA**, care-coordination follow-up tracking of documented radiologist recommendations avoids SaMD *provided* it does not generate new diagnostic labels or independently score disease probability.
   - **PDPA B.E. 2562:** Requires de-identification or hospital-hosted inference; patient outreach reminders require explicit patient contact consent under Section 26 / hospital treatment notices.

---

### 3. Emergency / Ward Nursing Shift Handoff (ISBAR) & Burnout-Reducing Chart Structurer

1. **What data it needs (exact inputs):**
   - Multi-shift free-text nursing progress notes, physician orders from the past 8–12 hours, vital signs/EWS flowsheets, I&O (intake/output) balances, active IV drips/MAR changes, pending lab/imaging tasks, and optional brief bedside nurse voice dictation.
2. **What AI actually does (NLP/LLM/RAG/CV/ML task):**
   - **Narrative Synthesis & ASR:** Transcribes brief Thai/English nurse voice notes (Whisper/ASR) and condenses 8–12 hours of fragmented narrative notes into a standardized **ISBAR** (*Identification, Situation, Background, Assessment, Recommendation*) template, highlighting unresolved shift tasks (e.g., pending repeat K+, NPO at midnight).
3. **Why conventional software is insufficient:**
   - **Half of ISBAR is BETTER served by conventional software!** Displaying current vital signs, active medications, allergies, pending lab orders, and I&O totals requires **zero AI**—a deterministic EHR shift-summary view is faster, cheaper, and 100% faithful. AI only adds genuine marginal value for **condensing unstructured narrative shift notes** or converting quick **Thai voice memos** into structured ISBAR bullet points.
4. **What level of accuracy is necessary:**
   - **Zero Hallucination Tolerance on Critical Safety Facts (`100% faithfulness` on allergies, code status, IV drip rates, NPO status, pending critical tasks)**; omission rate **$< 2\%$** on acute clinical changes during the shift.
5. **What happens when the AI makes a mistake:**
   - **Omission or Hallucination of Safety-Critical Handoff Data:** Missed allergy, wrong insulin/vasopressor rate, omitted NPO order before surgery, or fabricated stable status causing delayed escalation on the incoming shift (direct patient harm).
6. **How human oversight works:**
   - **Strict Separation of Deterministic vs. AI Fields:** Deterministic EHR pulls populate vitals, allergies, code status, and active meds directly (AI **forbidden** from rewriting numbers). AI-generated narrative bullets in `Situation`/`Background` include clickable source-note links and require **side-by-side nurse sign-off during live verbal ISBAR handoff** before archiving.
7. **Whether data can realistically be obtained by students:**
   - **Moderate Feasibility (High Synthetic/Dialogue Availability, Weak Real Ward-Nursing Fidelity):**
     - Students can prototype using **ACI-Bench** ([github.com/wyim/aci-bench](https://github.com/wyim/aci-bench)), **MTS-Dialog** ([github.com/abachaa/MTS-Dialog](https://github.com/abachaa/MTS-Dialog)), **MIMIC-IV-Note** ([physionet.org/content/mimic-iv-note/](https://physionet.org/content/mimic-iv-note/)), and **Synthea** ([github.com/synthetichealth/synthea](https://github.com/synthetichealth/synthea)) via synthetic multi-shift nursing narratives.
     - *Gap:* Real Thai ward nursing notes are terse, paper-hybrid, shift-specific, and absent from open repositories; without nursing unit access, students risk building a slick demo that fails real Thai ward workflows.
8. **Privacy, PDPA B.E. 2562 & Thai FDA / US FDA SaMD regulatory risk:**
   - **Regulatory Classification: Non-SaMD Administrative Documentation Tool (Low SaMD Risk).**
   - Strictly an electronic communication/documentation aid; excluded from Thai FDA SaMD and US FDA device oversight *as long as* it only reorganizes existing clinician-entered data without generating diagnostic interpretations or autonomous treatment recommendations (`Recommendation` field must reflect *existing documented physician/nurse plans*, not AI-invented orders).
   - **PDPA B.E. 2562:** Bedside voice recording creates high-risk audio PII/sensitive health data; requires zero-retention streaming ASR, immediate audio deletion, and hospital-controlled infrastructure.

---

### 4. Cross-Hospital Outpatient Referral & Pre-Visit Chart Synthesizer
*(Summarizing fragmented Health Link / paper referral packets for 5-min OPD consults)*

1. **What data it needs (exact inputs):**
   - Heterogeneous referral artifacts carried by Thai patients or exchanged via **Health Link** / **MOPH Refer**: scanned multi-page paper referral letters (`ใบส่งตัว`), PDF lab printouts, photographed medication bags/TMT drug lists, and partial **HL7 FHIR R4** JSON bundles (`Condition`, `Observation`, `MedicationStatement`, `ServiceRequest`, `Composition`).
2. **What AI actually does (NLP/LLM/RAG/CV/ML task):**
   - **Multimodal Document OCR + Extraction:** Reads skewed, handwritten/printed Thai-English referral PDFs and lab sheets via OCR/VLM.
   - **Cross-Encounter Synthesis & Reconciliation (LLM):** Merges fragmented cross-hospital encounters into a single **1-screen problem-oriented pre-visit brief** (e.g., *Primary referral reason, key abnormal lab trajectories over 6 months, current reconciled meds with duplicate/gap flags, key imaging impressions*), with clickable page/FHIR-resource citations.
3. **Why conventional software is insufficient:**
   - Even where Thailand's **Health Link** or **MOPH Refer** exchanges FHIR payloads, **real-world Thai referrals remain hybrid** (regional/private clinics send scanned PDFs, faxed/printed `ใบส่งตัว` packets, or unmapped free text). Deterministic HIE portals display raw chronological lists across dozens of unlinked PDFs and tables—impossible for an OPD physician to synthesize inside a **3–5 minute Thai public-hospital consultation**.
4. **What level of accuracy is necessary:**
   - **Numeric & Medication Extraction Fidelity $\ge 98\%$** (zero altered dosages, lab units, or drug names); **Source-Citation Rate $= 100\%$** (every synthesized claim linked to exact source page/document); **Omission Rate $< 5\%$** on abnormal labs or allergies.
5. **What happens when the AI makes a mistake:**
   - **OCR Digit/Unit Error or Medication Omission:** Misreading warfarin `3 mg` as `5 mg`, dropping a penicillin allergy, or omitting an elevated creatinine before prescribing nephrotoxic/contrast agents.
   - **Automation Bias:** Physician relies solely on the 1-screen summary during a 5-minute rush without checking the source PDF.
6. **How human oversight works:**
   - **Zero-Unverified-Text UI with Split-Pane Provenance:** Every extracted medication, allergy, lab, and clinical summary bullet displays a **bounding-box crop / source-document badge** (e.g., `[ใบส่งตัว p.2]` or `[Health Link Observation #41]`). Ambiguous OCR confidence (`<0.90`) highlights in amber (`Verify Original`), and the tool **never generates diagnoses or treatment plans**—it purely compresses existing records for the receiving doctor.
7. **Whether data can realistically be obtained by students:**
   - **High Feasibility (Strong Open FHIR + Synthetic + Case-Report Corpora, Zero HIS Write-Access Needed):**
     - **Synthea & Synthea Coherent Data Set** (FHIR R4 bundles + linked clinical notes/imaging metadata: [github.com/synthetichealth/synthea](https://github.com/synthetichealth/synthea)).
     - **PMC-Patients** (longitudinal patient case summaries: [huggingface.co/datasets/THUMedInfo/PMC-Patients](https://huggingface.co/datasets/THUMedInfo/PMC-Patients)) and **MIMIC-IV-Note** multi-admission longitudinal records ([physionet.org/content/mimic-iv-note/](https://physionet.org/content/mimic-iv-note/)).
     - Students can generate realistic bilingual Thai-English scanned referral PDFs (`ใบส่งตัว` templates) paired with FHIR R4 bundles and run end-to-end OCR + synthesis benchmarks locally with zero hospital HIS integration.
8. **Privacy, PDPA B.E. 2562 & Thai FDA / US FDA SaMD regulatory risk:**
   - **Regulatory Classification: Non-Device HIE Display/Summarization Tool / Non-Device CDS (Low SaMD Risk).**
   - Under **US FDA Section 520(o)(1)(E)**, displaying and summarizing existing medical records to an HCP with full provenance traceability meets all 4 criteria; under **Thai FDA**, pure HIE display/reformatting without diagnostic scoring or therapeutic recommendation is excluded from SaMD.
   - **PDPA B.E. 2562:** Aligns directly with **Health Link / ThaiID / Paotang** patient-centric consent models; requires explicit patient consent (Section 26) for cross-hospital packet upload/processing, encrypted ephemeral storage, and strict RBAC.

---

### 5. Hospital ED Triage & Dynamic Surge/Boarding Predictor

1. **What data it needs (exact inputs):**
   - *Patient Triage:* Chief complaint, age, arrival vitals (HR, BP, SpO2, RR, Temp, GCS), mode of arrival, pain score, comorbidities.
   - *Surge/Boarding Ops:* Real-time ED arrival velocity, timestamped bed occupancy across ED/ICU/general wards, pending lab/imaging turnaround times, inpatient discharge rate, day/hour seasonality, weather/festival calendar.
2. **What AI actually does (NLP/LLM/RAG/CV/ML task):**
   - *Triage:* Gradient-boosted trees / multimodal NLP+tabular classifier predicting ESI acuity level, ICU admission, or 72-hour mortality.
   - *Surge/Boarding:* Tabular time-series forecasting (XGBoost/LightGBM/Temporal Fusion Transformer) predicting ED crowding and inpatient boarding hours 4–12 hours ahead.
3. **Why conventional software is insufficient — RUTHLESS VERDICT:**
   - **For ED Triage: AI is largely unnecessary and high-risk!** Validated deterministic scoring rules (**MOPH 5-Level Triage / ESI / NEWS2**) combined with experienced triage nurse assessment are already transparent, fast, and clinically trusted. Black-box ML triage adds regulatory liability for marginal AUC gains over NEWS2 + nurse gestalt.
   - **For ED Surge/Boarding Forecasting:** Classical queueing models and simple tabular regression/GBM outperform LLMs cleanly—and **cannot function without live hospital-wide ADT/bed-management feeds** (real-time HIS integration).
4. **What level of accuracy is necessary:**
   - *Triage:* Under-triage (FNR on Level 1/2 resuscitation/emergent cases) must be **$< 1\%–2\%$**; sensitivity for critical illness **$\ge 95\%$**.
   - *Boarding:* Bed-demand MAE within **$\pm 2–3$ beds** at 4-hour horizon to trigger actionable surge staffing.
5. **What happens when the AI makes a mistake:**
   - **Under-Triage Mistake (Severe Clinical Blast Radius):** A patient with occult sepsis, ACS, or stroke is downgraded from ESI-2 to ESI-4 and waits 3 hours in a crowded Thai public ED, resulting in preventable morbidity or death.
   - **Boarding False Alarm:** Unnecessary diversion or premature elective surgery cancellation.
6. **How human oversight works:**
   - Triage nurse retains absolute override authority with mandatory vital-sign display; surge predictor feeds hospital bed-control huddles rather than automated ambulance diversion.
7. **Whether data can realistically be obtained by students:**
   - **Split Feasibility (High for US Open Benchmark, Near-Zero for Thai Hospital Ops):**
     - **MIMIC-IV-ED** provides **425,000–449,000 ED stays** with triage vitals and outcomes ([physionet.org/content/mimic-iv-ed/](https://physionet.org/content/mimic-iv-ed/)).
     - *Fatal Student Prototype Gap:* Boarding/surge prediction requires live multi-ward ADT bed-capacity logs, which do **not** exist in MIMIC-IV-ED or any open Thai dataset; without deep real-time HIS read-access, students can only simulate toy queueing curves.
8. **Privacy, PDPA B.E. 2562 & Thai FDA / US FDA SaMD regulatory risk:**
   - **Patient Triage AI = High SaMD Risk (Thai FDA Class 2/3 SaMD; Fails US FDA Non-Device CDS).**
   - Under **US FDA CDS Guidance**, software guiding *time-critical emergency triage* or relying on opaque ML weights fails Criterion 4 (HCP cannot independently verify time-critical black-box risk scores) and is regulated as a **Device**. Under **Thai FDA**, ED triage algorithms predicting adverse events explicitly qualify as **SaMD** ([qualtechs/Thai FDA guidelines](https://medical.fda.moph.go.th/samd-head/riskclass_samd/)).
   - *(Pure hospital-level bed-count forecasting without patient-level clinical decisions is operational/non-SaMD, but blocked by HIS integration).*

---

### 6. Antimicrobial Stewardship (AMR) & Empiric Regimen Audit Copilot

1. **What data it needs (exact inputs):**
   - Microbiology culture & susceptibility results (`organism`, `specimen`, `S/I/R` MICs), current antibiotic orders (drug, dose, route, start date/duration), renal function (`eGFR`/`CrCl`), allergy list, local hospital antibiogram matrix, and unstructured admission/progress notes (clinical syndrome, infection site, sepsis severity).
2. **What AI actually does (NLP/LLM/RAG/CV/ML task):**
   - **Rule Engine (Non-AI Core):** Deterministic SQL/logic checks `bug-drug mismatch` (cultured organism `R` to active empiric drug), `renal dose violations`, `IV-to-PO conversion eligibility`, and `excessive duration (>7 days)`.
   - **AI/NLP Scope (Narrow):** Extracts clinical indication/syndrome (e.g., *community-acquired pneumonia* vs *CAUTI* vs *asymptomatic bacteriuria*) and documented allergies from unstructured notes when structured indication fields are absent, and drafts structured stewardship pharmacist recommendations grounded in hospital guidelines.
3. **Why conventional software is insufficient — RUTHLESS VERDICT:**
   - **90% of high-value AMR stewardship is deterministic software, NOT AI!** Existing hospital rules engines (like TheraDoc/Epic Bug-Drug alerts) detect culture mismatches, `R` susceptibility flags, `CrCl` dosing thresholds, and broad-spectrum duration timers with **100% deterministic precision and zero hallucination**. AI is **only** justified for parsing unstructured clinical indications from free-text notes (e.g., distinguishing colonization from active pneumonia). Using an LLM to *choose empiric antibiotics* is dangerous and inferior to deterministic local antibiogram protocols.
4. **What level of accuracy is necessary:**
   - **Bug-Drug Mismatch & Allergy Checks: `100%` deterministic accuracy (`0%` tolerated error)**.
   - **NLP Indication Extraction:** Sensitivity **$\ge 90\%$**, Precision **$\ge 90\%$** before routing to an infectious disease (ID) pharmacist.
5. **What happens when the AI makes a mistake:**
   - **Catastrophic Clinical Blast Radius:** Suggesting an inappropriate de-escalation (e.g., dropping coverage when ESBL/CRE co-infection exists in another culture), missing a beta-lactam anaphylaxis history, or recommending nephrotoxic dosing in AKI causes septic shock, acute kidney failure, or death—while driving AMR resistance if over-prescribing carbapenems.
6. **How human oversight works:**
   - **ID Pharmacist / Physician Gate:** Every alert routes exclusively to the hospital Antimicrobial Stewardship (AMS) pharmacist/ID team showing raw microbiology susceptibilities, CrCl calculation, and exact guideline citation—never auto-modifying MAR/orders.
7. **Whether data can realistically be obtained by students:**
   - **High for US ICU Data, Low Epidemiological Transferability to Thailand:**
     - **MIMIC-IV** `microbiologyevents` + `prescriptions` + `labevents` ([physionet.org/content/mimiciv/](https://physionet.org/content/mimiciv/); [docs](https://mimic.mit.edu/docs/iv/modules/hosp/microbiologyevents/)) provide rich longitudinal culture/antibiotic pairs.
     - *Limitation:* US Boston ICU pathogens and susceptibilities differ sharply from Thai provincial hospital AMR profiles (e.g., high *Acinetobacter baumannii* CRAB, *Burkholderia pseudomallei* / melioidosis, local NARST antibiograms), and real-time deployment requires deep HIS pharmacy + lab integration.
8. **Privacy, PDPA B.E. 2562 & Thai FDA / US FDA SaMD regulatory risk:**
   - **High SaMD Risk (Thai FDA Class 2/3 SaMD; Likely US FDA Device if Prescribing/Dosing).**
   - Software recommending specific antibiotic regimens or sepsis escalation directly guides therapeutic treatment. Under **Thai FDA**, therapeutic prescribing CDS is SaMD; under **US FDA Section 520(o)(1)(E)**, a pure *rule-based guideline lookup* with transparent hospital protocol provenance *might* qualify as Non-Device CDS for non-urgent review, whereas any ML/LLM risk scoring or urgent sepsis regimen directive crosses into **Device SaMD**.

---

### 7. Private-Hospital Insurance GOP / Prior-Auth Evidence Assembler

1. **What data it needs (exact inputs):**
   - Attending physician admission summary, clinical justification notes, imaging impressions, lab results, proposed procedure/surgery codes (`ICD-9-CM` / `CPT`), and patient policy metadata (insurer plan tier, inception/waiting period dates, standard exclusions, medical necessity rules).
2. **What AI actually does (NLP/LLM/RAG/CV/ML task):**
   - **Policy-Grounded RAG + Gap Checker:** Parses unstructured physician admission narratives and diagnostic evidence against multi-page insurer Guarantee of Payment (GOP) / pre-authorization criteria (e.g., *"conservative therapy duration documented before orthopedic/spine surgery?"*, *"pre-existing condition timeline?"*, *"inpatient medical necessity criteria met?"*).
   - **Structured Packet Assembly:** Auto-drafts the structured GOP clinical justification form with verbatim chart excerpts and flags missing clinical documentation *before* the billing nurse submits to the insurer—cutting back-and-forth queries and delays.
3. **Why conventional software is insufficient:**
   - Insurer medical-necessity policies and exclusions live in **hundreds of pages of heterogeneous PDFs**, while physician clinical justifications live in **unstructured Thai/English progress notes**. Conventional form templates force hospital insurance coordinators to manually read every note and re-type justifications—and cannot detect subtle semantic gaps (e.g., physician wrote *"chronic back pain"* which triggers a pre-existing exclusion query unless acute neurological deficit/radiculopathy onset is explicitly linked).
4. **What level of accuracy is necessary:**
   - **Evidence Faithfulness $= 100\%$** (zero invented symptoms, onset dates, or failed conservative treatments—fabricating clinical facts constitutes **insurance fraud**).
   - **Gap-Detection Recall $\ge 85\%–90\%$** (catching missing justification criteria before submission).
5. **What happens when the AI makes a mistake:**
   - **Hallucinated Clinical Justification:** Legal/fraud liability and permanent insurer blacklisting/claim rejection if altered onset dates or false conservative-trial claims are submitted.
   - **Missed Policy Gap (False Negative):** Delayed GOP approval, causing patient discharge delays, surprise out-of-pocket bills (`สำรองจ่าย`), or hospital bad debt.
6. **How human oversight works:**
   - **Billing Coordinator + Attending Physician Sign-Off:** The AI **never transmits to an insurer directly** and **never alters clinical onset dates**. It generates a draft GOP evidence matrix with strict verbatim quotes from physician notes and explicitly asks the **attending physician** to confirm/supplement missing clinical facts before the **private-hospital insurance desk** submits the packet.
7. **Whether data can realistically be obtained by students:**
   - **Medium-High Feasibility (Zero HIS Write-Access Needed):**
     - **Synthea** supports `Coverage`, `Claim`, and `ExplanationOfBenefit` FHIR resources plus CPCDS claims schemas ([github.com/synthetichealth/synthea](https://github.com/synthetichealth/synthea)), combinable with **Synthea Coherent** notes, **Asclepius** ([Hugging Face](https://huggingface.co/datasets/starmpcc/Asclepius-Synthetic-Clinical-Notes)), or **PMC-Patients** ([Hugging Face](https://huggingface.co/datasets/THUMedInfo/PMC-Patients)).
     - *Gap:* Proprietary Thai private-insurer adjudication manuals (AIA, Allianz, Bupa/Aetna, Muang Thai) are confidential; students must construct synthetic payer rules modeled on public Thai OIC standard health insurance terms and public CMS Local Coverage Determinations (LCDs).
8. **Privacy, PDPA B.E. 2562 & Thai FDA / US FDA SaMD regulatory risk:**
   - **Regulatory Classification: Pure Administrative / Revenue-Cycle Tool (Zero SaMD Risk).**
   - Completely outside **Thai FDA SaMD** and **US FDA medical device** scope because it neither diagnoses nor recommends medical treatment—it strictly organizes administrative insurance documentation.
   - **PDPA B.E. 2562 (High Focus):** Sharing health records with third-party insurers falls strictly under **Section 26 sensitive data disclosure**, requiring **explicit, separate written/digital patient consent** for insurer transmission and zero unauthorized data retention.

---

### 8. Community / Rural Early CKD + Polypharmacy Risk Stratifier

1. **What data it needs (exact inputs):**
   - Structured primary-care / subdistrict health promoting hospital (`รพ.สต.`) screening data: age, sex, serum creatinine / eGFR, urine albumin-creatinine ratio (UACR) or dipstick protein, BP, HbA1c, and structured active medication list (TMT/24-digit drug codes, NSAIDs, metformin, ACEi/ARBs, diuretics, herbal supplements).
2. **What AI actually does (NLP/LLM/RAG/CV/ML task):**
   - Proposed ML risk model predicting 2–5 year CKD progression or adverse drug event (ADE) risk from lab + medication features (plus optional LLM patient counseling summary).
3. **Why conventional software is insufficient — RUTHLESS VERDICT:**
   - **CONVENTIONAL SOFTWARE IS STRICTLY SUPERIOR HERE! Do NOT use AI.**
   - CKD diagnosis, staging, and 2-year/5-year kidney failure risk already have internationally validated, deterministic, zero-hallucination equations: **CKD-EPI 2021 eGFR**, **KDIGO risk heatmaps (`eGFR × UACR`)**, and the **Kidney Failure Risk Equation (KFRE)**.
   - Similarly, polypharmacy and renal dosing conflicts (e.g., *metformin contraindicated at eGFR < 30*, *NSAIDs in CKD G3b–G5*, *Beers Criteria*, *STOPP/START*) are **100% deterministic relational table lookups**. Replacing transparent equations with ML/LLM prediction adds calibration drift, black-box risk, and regulatory burden for **zero clinical advantage**. (The only minor non-deterministic edge is OCR reading handwritten Thai `อสม.`/clinic drug envelopes—which is generic OCR, not risk stratification).
4. **What level of accuracy is necessary:**
   - **Drug-Interaction & Renal Contraindication Rules: `100%` deterministic fidelity** (missing a nephrotoxic NSAID or metformin lactic-acidosis threshold is unacceptable).
5. **What happens when the AI makes a mistake:**
   - **False Negative on Renal Dosing / CKD Progression:** Patient remains on high-dose NSAIDs or metformin at `eGFR 22`, precipitating acute-on-chronic kidney injury or lactic acidosis; or fails timely nephrology referral.
   - **False Positive:** Unnecessary discontinuation of protective RAAS inhibitors (ACEi/ARB) or SGLT2i.
6. **How human oversight works:**
   - Should operate strictly as a **deterministic KDIGO + KFRE + Renal Drug Table calculator** verified by a community pharmacist or `รพ.สต.` nurse/physician—with no black-box risk weights.
7. **Whether data can realistically be obtained by students:**
   - **High Open Data Availability (Despite Low AI Justification):**
     - **UCI Chronic Kidney Disease Dataset** (400 records: [archive.ics.uci.edu/dataset/336/chronic+kidney+disease](https://archive.ics.uci.edu/dataset/336/chronic+kidney+disease)).
     - **CDC NHANES** (population labs + prescription medications for polypharmacy: [cdc.gov/nchs/nhanes/index.htm](https://www.cdc.gov/nchs/nhanes/index.htm)).
     - **Stanford BioSNAP Polypharmacy Network** ([snap.stanford.edu/biodata/datasets/10000/10000-ChSe-Multi.html](http://snap.stanford.edu/biodata/datasets/10000/10000-ChSe-Multi.html)).
8. **Privacy, PDPA B.E. 2562 & Thai FDA / US FDA SaMD regulatory risk:**
   - **High SaMD Risk if AI Risk-Stratifies Patients.**
   - Under **Thai FDA**, software generating individualized disease-progression risk scores or altering medication regimens is **Class 2/3 SaMD**. Under **US FDA Section 520(o)(1)(E)**, an opaque ML risk score fails Criterion 4 (and fails Criterion 3 if used by village health volunteers `อสม.` or patients rather than licensed HCPs). Conversely, a **transparent deterministic KDIGO/KFRE calculator** built for HCPs has minimal friction—confirming again that deterministic software beats AI here.

---

### 9. Vernacular Home Fall-Hazard Vision AI (`SafeStep` Benchmarked Fairly)
*(Grounded in Phase 5 Feasibility & Safety Audits: `30_GOVERNMENT_WORKFLOW_VERIFICATION.md`, `31_COMPUTER_VISION_FEASIBILITY.md`, `32_AI_ARCHITECTURE_AND_SAFETY.md`)*

1. **What data it needs (exact inputs):**
   - Multi-angle 2D RGB smartphone photos of 4 standardized home zones (bathroom wet-zone/threshold via knee-height `30–45°` oblique angle, toilet transfer area, bedroom-to-toilet path, stairs/porch), optional physical scale reference card (blank ISO ID-1 card / A4 sheet—zero faces/national IDs), plus caregiver answers to mandatory verification prompts and optional 6-item **Thai-FRAT** checklist ([PMID 19133516](https://pubmed.ncbi.nlm.nih.gov/19133516/)).
2. **What AI actually does (NLP/LLM/RAG/CV/ML task):**
   - **Constrained Visual-Evidence Extraction (VLM / Grounded-SAM):** Detects *strictly observable* surface primitives with normalized bounding boxes (`horizontal_wall_bar_detected`, `fabric_bathmat_detected`, `squat_toilet_detected`, `cluttered_cord_or_footwear`, `missing_stair_handrail`)—and is **prohibited** from outputting free-text renovation/structural or clinical advice.
   - **Downstream Logic = 100% Deterministic Rule Engine + Mandatory User Gate:** Maps confirmed primitives + user answers to **Tier-1 micro-fixes** (`<300–1,500 THB`, e.g., motion nightlights, contrast stair tape) vs. **Tier-2 certified installer / MSDHS-DOP `60,000 THB` FY2570 pre-intake checklist** (explicitly noting mandatory on-site `ประชาคม` and municipal `กองช่าง` inspection).
3. **Why conventional software is insufficient — FAIR & HONEST ASSESSMENT:**
   - **Where AI adds real value:** Untrained Thai caregivers often miss latent environmental hazards in cluttered vernacular homes (`บ้านไม้ยกพื้น`, shophouse stairs, wet bathrooms), and long 44-item checklists (**Thai-HFHAT**, [PMID 33382812](https://pubmed.ncbi.nlm.nih.gov/33382812/)) have high friction without an OT/PT present. Constrained CV provides interactive visual guidance and pre-organizes "before" photos for DOP readiness.
   - **Hard Physical Limits where AI FAILS:** As proved in Phase 5 (`31_COMPUTER_VISION_FEASIBILITY.md`), 2D RGB smartphone photos **cannot** detect wet-floor Coefficient of Friction (DCOF), wall-anchor pull-out strength behind tile/hollow brick, termite rot in timber, true physical lux (`±27%` error due to Night Mode/AE), or millimeter step height without a physical reference object. Moreover, on **HomeSafeBench** ([Hugging Face](https://huggingface.co/datasets/Navinvue/HomeSafeBench)), SOTA VLMs score only **34.7% F1** vs. **98.0% F1** for human inspectors! Thus, AI is *only* defensible as a **constrained primitive extractor paired with mandatory HITL user gates**—never as an autonomous inspector.
4. **What level of accuracy is necessary:**
   - **Post-User-Gate Hazard Sensitivity $\ge 90\%$ ($\text{FNR} \le 10\%$)** on critical Class A/B hazards across all 5 Thai housing archetypes (worst-archetype $\text{FNR} \le 20\%$); **False-Positive Rate $\le 20\%$**; **Zero unverified "Safe Floor / Verified Grab Bar" certifications**.
5. **What happens when the AI makes a mistake:**
   - **False Reassurance (Catastrophic Safety Failure):** AI mislabels a hollow-wall **towel rack** as a weight-bearing grab bar, or clears a soap-filmed matte tile floor / Night-Mode-brightened 5-lux hallway as "safe." An elder pulls on the towel bar or slips in the dark, causing a **hip fracture**.
6. **How human oversight works:**
   - **Two-Layer Human Gate:** (1) **Mandatory Caregiver Verification Gate** resolves occluded physics on cropped bounding boxes (*"Is this bar a towel rack or a bolted grab bar?"*, *"Is this path dark at 2 AM without lights?"*, *"Does this mat slide?"*); (2) **Mandatory Tier-2 Physical Inspection Gate** hard-routes all structural modifications, grab-bar anchoring, and DOP grant applications to certified technicians / municipal `กองช่าง` / PT-OT professionals.
7. **Whether data can realistically be obtained by students:**
   - **High Access for Prototyping, Low Thai-Vernacular Ground Truth:**
     - Open indoor datasets exist: **HomeSafeBench** (~2 GB, [Hugging Face](https://huggingface.co/datasets/Navinvue/HomeSafeBench); [GitHub](https://github.com/BITHLP/HomeSafeBench)), **ADE20K** (~1.15–2.4 GB, [ade20k.csail.mit.edu](https://ade20k.csail.mit.edu/)), **SUN RGB-D** (~6.5+ GB, [rgbd.cs.princeton.edu](https://rgbd.cs.princeton.edu/)), **ScanNet** ([scan-net.org](http://www.scan-net.org/)), plus **Thai-FRAT** ([PMID 19133516](https://pubmed.ncbi.nlm.nih.gov/19133516/)) & **Thai-HFHAT** ([PMID 36636398](https://pubmed.ncbi.nlm.nih.gov/36636398/)) rubrics.
     - *Gap:* None of those open CV datasets depict Thai elevated wooden houses (`บ้านไม้ยกพื้น`), squat toilets, or Thai wet bathrooms—students must collect a small consented non-PHI Thai test set and recruit 2–3 Thai PT/OT raters ($\kappa_F \ge 0.70$) for fair validation.
8. **Privacy, PDPA B.E. 2562 & Thai FDA / US FDA SaMD regulatory risk:**
   - **Regulatory Classification: Non-SaMD Home-Safety & Pre-Intake Tool (IF Strictly Decoupled from Clinical Risk).**
   - Remains outside **Thai FDA SaMD** and **US FDA medical device** oversight *only if* it **strictly blocks** intrinsic physiological/clinical diagnosis (Class D hard block: never infer gait instability, orthostatic hypotension, polypharmacy, or medical fall probability from photos). If it merges clinical biometrics/meds to output medical fall diagnoses directly to consumers, it risks SaMD classification.
   - **PDPA B.E. 2562:** Home photos can capture faces, national ID cards, or GPS EXIF metadata; pipeline must enforce **EXIF stripping**, on-device/prompted face blurring, and explicit consent before cloud VLM inference.

---

## Cross-Application Comparison Matrix

| # | Application | Genuine AI Value vs. Rules | Regulatory / SaMD Risk | HIS Write-Access Needed for MVP? | Open/Synthetic Data Readiness | Top Safety / Operational Failure Mode |
| :-: | :--- | :---: | :---: | :---: | :---: | :--- |
| **1** | **Bilingual Discharge & ICD-10-TM / TDRG CDI Copilot** | **High** *(bilingual notes → missing CC evidence)* | **Low** *(Admin / CDI)* | **No** *(standalone chart text)* | **Medium-High** *(MIMIC-IV-Note/BHC + TCMC + synthetic TH)* | Hallucinated CC → NHSO DRG upcoding clawback |
| **2** | **Closed-Loop Radiology AIF Extractor & Tracker** | **High** *(hedging, negation, AI-CXR discordance)* | **Low** *(Text-only tracker / Non-Device CDS)* | **No** *(parses report text + scores)* | **Very High** *(MIMIC-IV-Note, RadGraph-XL, INSPECT, Open-i)* | False negative → missed lung cancer / TB follow-up |
| **3** | **Nursing ISBAR Handoff & Chart Structurer** | **Moderate** *(rules beat AI for vitals/MAR; AI for prose)* | **Low** *(Documentation aid)* | **Partial** *(needs flowsheet context)* | **Medium** *(ACI-Bench, MTS-Dialog; low Thai ward fidelity)* | Dropped allergy / wrong IV rate during handoff |
| **4** | **Cross-Hospital OPD Referral & Pre-Visit Synthesizer** | **High** *(OCR + messy Health Link/PDF compression)* | **Low** *(HIE display / Non-Device CDS)* | **No** *(standalone PDF/FHIR packet)* | **High** *(Synthea Coherent, PMC-Patients, MIMIC-IV-Note)* | OCR numeric/drug error + 5-min automation bias |
| **5** | **ED Triage & Dynamic Surge/Boarding Predictor** | **Low-Mod** *(ESI/NEWS2 rules safer; GBM for ops)* | **High** *(ED Triage = Class 2/3 SaMD)* | **Yes** *(live ADT/bed streams)* | **Split** *(MIMIC-IV-ED high; Thai boarding ops zero)* | Under-triage death in crowded ED |
| **6** | **AMR & Empiric Regimen Audit Copilot** | **Low-Mod** *(90% deterministic bug-drug/CrCl rules)* | **High** *(Therapeutic prescribing = SaMD)* | **Yes** *(live micro + MAR + pharmacy)* | **Medium** *(MIMIC-IV micro; poor Thai NARST match)* | Wrong de-escalation / allergy miss → septic death |
| **7** | **Private-Hospital Insurance GOP Evidence Assembler** | **High** *(notes vs. complex payer policy PDFs)* | **Very Low** *(Pure admin/billing)* | **No** *(standalone packet builder)* | **Medium** *(Synthea Claim/Coverage + mock OIC/LCD rules)* | Fabricated onset date → insurer fraud rejection |
| **8** | **Community Early CKD + Polypharmacy Stratifier** | **Very Low** *(KDIGO/KFRE + interaction tables beat AI)* | **High** *(Clinical risk scoring = SaMD)* | **No** *(standalone intake)* | **High** *(UCI CKD, NHANES, BioSNAP — but AI redundant)* | Black-box drift vs. validated KDIGO/renal cutoffs |
| **9** | **Vernacular Home Fall-Hazard Vision AI (`SafeStep`)** | **Moderate** *(Constrained CV + heavy HITL gates)* | **Low** *(IF non-clinical Tier-1/DOP only)* | **No** *(LINE LIFF + photos)* | **Low-Med** *(HomeSafeBench/ADE20K lack Thai homes)* | Towel-bar / Night-Mode false reassurance → hip fracture |

---

## AI Defensibility & Student-Buildability Ranking (Top Recommendations)

For a student hackathon team targeting **genuine non-trivial AI value**, **accessible open/synthetic benchmarks without Day-1 HIS write-access**, and **low Thai FDA / US FDA SaMD regulatory friction**, the **Top 4 Architectures** rank cleanly as follows:

### Rank 1: Closed-Loop Radiology Actionable Incidental Finding (AIF) Extractor & Follow-Up Tracker (#2)
* **Why #1:** Solves a lethal, documented clinical failure mode (unfollowed incidental pulmonary nodules and presumptive TB) where regex/conventional rules **genuinely fail** on hedged radiology language and discordant MOPH AI-CXR outputs.
* **Student Buildability:** **Best-in-class.** Teams can train and evaluate rigorously today on `MIMIC-IV-Note` (2.3M radiology reports), `RadGraph-XL`, `INSPECT`, and `Open-i`—then test zero-HIS-write deployment as a lightweight standalone report-text + AI-CXR JSON listener feeding a nurse navigator dashboard.
* **Regulatory Shield:** Strictly parses *already-interpreted text/scores* (zero raw DICOM pixel processing) with verbatim sentence citations to clinicians/coordinators, sitting cleanly within **US FDA Non-Device CDS** and **non-SaMD administrative follow-up tracking**.

### Rank 2: Cross-Hospital Outpatient Referral & Pre-Visit Chart Synthesizer (#4)
* **Why #2:** Directly targets Thailand's acute **3–5 minute OPD consult bottleneck** across fragmented `Health Link` / `MOPH Refer` FHIR fragments and scanned paper `ใบส่งตัว` packets. Conventional viewers dump raw chronological PDFs; multimodal OCR + clinical LLM synthesis provides unmistakable cognitive relief.
* **Student Buildability:** **High.** Runs completely standalone as an uploadable PDF + FHIR R4 bundle pre-visit brief generator, benchmarkable on `Synthea Coherent Data Set`, `PMC-Patients`, and synthetic bilingual Thai referral PDFs.
* **Regulatory Shield:** Pure record summarization with 100% page/FHIR provenance links and zero diagnostic or prescribing output—clean **Non-Device HIE Display / CDS**.

### Rank 3: Bilingual Thai/English Inpatient Discharge Summary & ICD-10-TM / TDRG Evidence-Gap Copilot (#1)
* **Why #3:** High hospital financial and coder-burnout ROI under NHSO's **TDRG / SCAD** audit pressure. Deterministic TDRG groupers (`TGRP`) cannot read messy bilingual progress notes to spot missing clinical documentation before coder sign-off.
* **Student Buildability:** **Medium-High.** Publicly verifiable TCMC TDRG / THCC ICD-10-TM rules combined with `MIMIC-IV-Note` / `MIMIC-IV-Ext-BHC` and bilingual synthetic Thai progress notes allow full offline validation without HIS write-access. *(Ranks #3 rather than #1 only because authentic Thai hospital progress notes are unavailable openly for evaluation).*
* **Regulatory Shield:** Pure **administrative CDI / revenue-cycle pre-audit** tool with mandatory physician + certified-coder sign-off gates (zero SaMD exposure).

### Rank 4: Private-Hospital Insurance GOP / Prior-Auth Evidence Assembler (#7)
* **Why #4:** High commercial willingness-to-pay in Thai/regional private hospitals where nurses manually reconcile unstructured clinical notes against complex payer medical-necessity PDFs.
* **Student Buildability:** **Medium.** Zero HIS write-access required for a standalone GOP workbench using `Synthea` FHIR (`Claim`/`Coverage`) + synthetic clinical notes + public insurance policy/LCD criteria, though private Thai insurer adjudication rules must be mocked.
* **Regulatory Shield:** **Lowest SaMD risk of all 9 concepts** (100% administrative/billing workflow), requiring only standard **PDPA Section 26** explicit patient consent for third-party insurer submission.

> **Explicit "Do Not Build as AI-First" Verdict:**
> - **Drop #8 (CKD + Polypharmacy AI)** and **#6 (AMR AI Regimen Selector)** as AI wedges—deterministic **KDIGO/KFRE equations, renal dosing tables, and bug-drug susceptibility rules** are safer, cheaper, and 100% auditable, while AI adds high Thai FDA Class 2/3 SaMD friction.
> - **Drop #5 (ED Triage / Boarding)** for student hackathons due to extreme under-triage SaMD liability and mandatory real-time HIS ADT stream dependencies.
> - **Scope #9 (`SafeStep` Home Fall Vision AI)** carefully if chosen for community impact: it is feasible without HIS and non-SaMD if clinically decoupled, *but* ranks **#5 behind #1/#2/#4/#7** on pure AI defensibility because 2D camera physics limits (wet DCOF, wall-anchor load, Night Mode) and `34.7% F1` VLM recall force heavy human verification gates to remain safe.
