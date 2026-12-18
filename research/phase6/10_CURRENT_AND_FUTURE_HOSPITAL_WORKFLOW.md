# Current-State vs. Future-State Hospital Workflow: ClearLoop (Phase 6)

**Document:** `research/phase6/10_CURRENT_AND_FUTURE_HOSPITAL_WORKFLOW.md`  
**Role:** P6-1 — Clinical Workflow & Initial Use-Case Architect (Phase 6, ClearLoop — Harvard HSIL Hackathon 2027)  
**Scope:** End-to-end 10-step radiology follow-up workflow across Thai hospital tiers (`รพช.`, `รพท.`, `รพศ.`, and private hospitals), defining ClearLoop's strict post-sign-off entry and closure boundaries for **Use Case A** (conventional signed radiology reports with clinician-documented follow-up recommendations).

> **Epistemic Integrity Standard:**
> - `[Verified Research / Official Data]` — Directly observed in peer-reviewed studies, official ministry/agency documents (`NHSO`, `MOPH`, `Thai FDA`, `US FDA`, `PDPC`, `NCSA`), or verified primary sources in `02`–`08` and Phase 6 literature checks.
> - `[Competitor / Market Fact]` — Directly verified product capabilities and footprints (`HOSxP`, `SSB`, `TrakCare`, `Inspectra CXR`, `MOPH Imaging Hub`, `MOPH Refer`, `NTIP`, `Aidoc`, `Rad AI`).
> - `[Analytical Inference]` — Workflow mapping, failure-mode synthesis, and boundary design derived from verified health-system evidence.
> - `[Assumption — Field-Validation Target]` — Unvalidated operational hypothesis regarding staff roles, handoff timing, or local hospital ownership. **Zero hospital interviews, signed MOUs, or live hospital pilots have been conducted to date.**

---

## 1. Executive Workflow Architecture & Scope Commitment

`[Analytical Inference]` ClearLoop is not a diagnostic system, an image-reading AI, or a replacement for existing hospital core infrastructure (`HIS`, `RIS/PACS`, `MOPH Imaging Hub`, `MOPH Refer`, or `NTIP`). In **Phase 6**, ClearLoop narrows its initial MVP launch strictly to **Use Case A**: **managing follow-up recommendations already documented inside signed radiology reports** (e.g., incidental pulmonary nodules, suspicious lung/mediastinal/abdominal masses, or explicit repeat CT/CXR/ultrasound recommendations). Screening-only unreviewed `Inspectra CXR` AI outputs (**Use Case B**) are explicitly deferred to Phase 2 (see [`11_INITIAL_USE_CASE_AND_USER_DEFINITION.md`](file:///c:/Users/annon/Desktop/CareFlow/research/phase6/11_INITIAL_USE_CASE_AND_USER_DEFINITION.md)).

This workflow design anchors two foundational realities of the Thai healthcare system:
1. **Severe Radiologist Maldistribution (`[Verified Research / Official Data]`):** Thailand has only **~1,400–1,600 radiologists** serving ~66 million citizens (**~1 per 44,000**), heavily concentrated in Bangkok and tertiary centers ([kjronline.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGqtKNdRjuuizDVu7rqlpIoX5WqIO2R6a3heNxSHmqnO5BCoEiAe3QwHuHy5H8SvwGqDpIp32I5tMRQyc2pMLlPpXgbWEysctgmKaSVa42nce469BN8JJFVakbyeVxPlPX2XD_jh3M5CZiDic8=)). Consequently, community hospitals (`รพช.`) rely heavily on general practitioners (GPs) or cross-hospital teleradiology from provincial/regional hospitals (`รพท.`/`รพศ.`), whereas `รพศ.` and private hospitals maintain in-house radiologists and dedicated `RIS/PACS` workflows.
2. **Fragmented Post-Report Ownership (`[Verified Research / Official Data]` + `[Analytical Inference]`):** Globally, incidental findings appear in **15%–30% of all diagnostic imaging** and **20%–40% of CT scans**, yet **23% to >70%** fail timely follow-up ([hcahealthcare.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH550d22YK7T-RewkeCkhOXj16uZV-qboIUNzisWhLOR3g2JWmL_wcLw0iDgntSTCQSHXrqTWrUiVTDsHa7-1uNniJyQO9q5-L-UxuccA1gOf0qZ2udGrLuzmfZ_h68YjotYeGgEs_5CM1OQ-M3-lv6S1zhizlAkw8IrEccfDE69-BR1l2VAhAiTytd_BjfZSmf3hHhd3scdQ==); [inflohealth.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFBgpRg_-H_z1O3UkRHJRDn_E4X2H6yvFjjbB1ud3QkQcizrTDgV02V74XFaN1qFk2qXr3ZoH-hw7z9UN94uJbff46dFuBkeaSdGw-f2xu-BjNQyEdaGP-DY3Pn20YjtwnpdoP8ylHUpjgGxrcQxWeecXId7RhYGtAg00y4xQn9fDHtNxFJPvHQ)). In emergency departments, only **29% (28/96)** of incidental pulmonary nodules completed follow-up—dropping to **0% (0/12)** when documented solely in body text rather than the impression (Blagev et al., *JACR* 2014, [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG7Y3aBtuOfolZZGUKftejO9bkOuvi3tOTh5IwIVyVnfx-LC-39-D9rOBDhyYU2mnRM91Ihm1gVOJZp1Oeqln3Q3-deoCRn8ELdAxjaxKzlGfzaXCaZY7OTT4mtgslYCA==)). Across 1.68M+ exams at UW and Lahey, overall non-mammography adherence averaged **51.9%–52.0%** (Mabotuwana et al., *AJR* 2019 / *JACR* 2018, [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE0LPWZudQDsgkY5kxNEOyebZyiQXHb6-bKm7dfY3UJatqlYK-YNn5XXdOMJL-PNR76GgxUv-ucGHncjZ7aMFcVQf2XuKg9dB-_Gkula4KUZTM0OC9IojBI1mfHgaFOAQ==)).

---

## 2. End-to-End 10-Step Workflow Diagram (Entry & Stop Boundaries)

`[Analytical Inference]` The diagram below traces the complete 10-step clinical and administrative trajectory. ClearLoop **never touches Steps 1–2** (image acquisition, pixel analysis, or report authoring) and **stops once loop closure or clinical dismissal is confirmed (Step 9) or overdue escalation reaches its designated clinical/administrative recipient (Step 10)**.

```mermaid
flowchart TD
    subgraph UPSTREAM["Upstream Clinical Domain (Outside ClearLoop Scope)"]
        S1["Step 1: Radiology Examination (CXR, CT, US, MRI in HIS / RIS / PACS)"]
        S2["Step 2: Report Generation & Sign-Off (Signed Radiology Report in RIS / HIS)"]
        S1 --> S2
    end

    S2 -->|"Signed Report Text Export (CSV / HL7 ORU) — STRICT ENTRY BOUNDARY"| ENTRY

    subgraph CLEARLOOP_SCOPE["ClearLoop Post-Sign-Off Operational Layer (Use Case A)"]
        ENTRY["ClearLoop Ingestion & Pseudonymization (Text Only, Zero DICOM)"]
        S3["Step 3: Clinician Review (GP / Specialist Reads Report; Weekly Exception Digest)"]
        S4["Step 4: Identification of Actionable Findings (NLP + Verbatim Quote + Tier 1/2/3 Filter)"]
        S5["Step 5: Follow-Up Recommendation Capture (Explicit Action + Timeframe Extracted)"]
        S6["Step 6: Assignment of Responsibility (Named Hospital Owner Queue — Field-Validated Role)"]
        S7["Step 7: Patient Communication (Consented Thai LINE OA / SMS / Clinic Call Script)"]
        S8["Step 8: Referral or Further Investigation (Tracks HIS Order / MOPH Refer / NTIP Link)"]
        S9["Step 9: Confirmation of Completion (CSV Reconciliation + 1-Click Closure / Dismissal)"]
        S10["Step 10: Escalation of Overdue Cases (Deterministic T+7d SLA -> Clinical Digest & Min-Necessary VHV)"]

        ENTRY --> S4
        S2 --> S3
        S3 -.->|"Clinical Ownership / Dismissal Input"| S6
        S4 --> S5
        S5 --> S6
        S6 --> S7
        S7 --> S8
        S8 -->|"Order / Exam Found or Manually Verified"| S9
        S8 -->|"Window Elapsed Without Completion"| S10
        S10 -->|"Re-Engaged Patient / Clinical Escalation"| S8
        S10 -->|"Clinician Documents Valid Refusal / Palliative / Non-Actionable"| S9
    end

    S9 -->|"STOP BOUNDARY: Immutable Audit Log (Closed / Dismissed) — Clinical Care Continues in HIS"| DOWNSTREAM["Downstream Treatment, Oncology / TB Management (HIS / NTIP — Outside ClearLoop)"]
```

---

## 3. Master 10-Step Current-State vs. Future-State Comparison Matrix

`[Analytical Inference]` Summarized below is the operational delta across all 10 steps before and after deploying ClearLoop above existing Thai hospital systems (`HOSxP` ~65% public footprint / `900+` hospitals, `SSB`, `TrakCare`, `RIS/PACS`, `MOPH Imaging Hub`, `MOPH Refer`, and `NTIP`).

| Step | Current-State Reality (Status Quo) | Future-State with ClearLoop (Use Case A) |
|---|---|---|
| **1. Radiology examination** | Ordered in `HIS`, performed in radiology (`RIS/PACS`), with `Inspectra CXR` running on pixels at NHSO rollout sites (`167 → 445 → 887` hospitals). | **Unchanged.** ClearLoop performs zero image acquisition, modality scheduling, or pixel analysis. |
| **2. Report generation (and sign-off)** | Radiologist (in-house or teleradiology) or GP signs prose report in `RIS/HIS`. Follow-up advice is often buried in `Findings` rather than `Impression` (`0%` adherence in Blagev et al. when buried). | **Unchanged authoring; ClearLoop enters immediately post-sign-off.** Read-only `CSV`/`HL7 ORU` text export feeds ClearLoop without altering radiologist dictation templates or `HOSxP` schemas. |
| **3. Clinician review** | Ordering GP/specialist checks `HIS` manually during busy 3–5 min OPD slots or after ED discharge; shifted-off or cross-shift reports go unread. | Ordering clinician workflow in `HIS` stays unchanged (zero intrusive pop-ups); clinician receives only a **weekly batched digest** of unresolved/disputed Tier 1 exceptions. |
| **4. Identification of actionable findings** | Relies on human memory or ad-hoc reading of unstructured Thai/English prose; benign stable granulomas clutter manual review alongside urgent nodules. | Constrained bilingual NLP (`BioClinical-ModernBERT` + local `Typhoon-2`/`Qwen2.5`) parses signed reports, attaches **100% verbatim quotes + character offsets**, and suppresses stable Tier 3 noise. |
| **5. Follow-up recommendation** | Vague or implicit timeframes (*"repeat CT in 3 mo"*) remain trapped in free text; Mabotuwana et al. showed explicit timeframe wording triples compliance odds. | ClearLoop extracts the clinician's already-stated modality and timeframe into structured fields (`recommended_action`, `timeframe_days`) without inventing new clinical recommendations. |
| **6. Assignment of responsibility** | Diffused ownership ("someone else's job"): GP assumes clinic nurse/specialist tracks it; nurse assumes GP told the patient; no unified accountable queue exists. | Every Tier 1/2 case enters a **single named accountable owner queue** (role configured per hospital tier during onboarding—e.g., Referral Center, Radiology Nurse, or OPD/TB Clinic Nurse). |
| **7. Patient communication** | Ad-hoc phone calls, hurried verbal warnings at discharge, or informal hospital `LINE` group messages risking **PDPA Section 26** exposure; rural patients miss calls or cannot travel. | Standardized, PDPA-consented Thai `LINE OA`/SMS appointment prompts and clear staff call scripts; tracks contact confirmation without exposing scans or unencrypted HN in consumer group chats. |
| **8. Referral or further investigation** | Staff issue paper/electronic `MOPH Refer` slips (`ใบส่งตัว`), `HOSxP` CT orders, or `NTIP` TB registrations, but **no system verifies whether the patient actually showed up**. | ClearLoop leaves ordering/referral inside `HIS`/`MOPH Refer`/`NTIP` untouched, while passively monitoring whether matching downstream orders/referrals appear within the SLA window. |
| **9. Confirmation of completion** | Staff manually cross-check Excel spreadsheets, paper logbooks, and `HIS` charts weeks/months later—or never confirm outside `รพศ.` CTs. | **Dual loop closure:** (a) periodic CSV order/visit reconciliation (`HOSxP`, `MOPH Refer`, `NTIP`) + (b) 1-click coordinator verification for external scans or valid clinical dismissal, written to an immutable audit log. |
| **10. Escalation of overdue cases** | Overdue repeat CTs and missed biopsies remain invisible until the patient re-presents months later with advanced symptoms. | **Deterministic SLA clock** (`T-7d`, `Due Date`, `T+7d Overdue`) escalates unclosed cases to: (1) supervisor/clinician weekly exception digest, and (2) **minimum-necessary** `อสม.` / referral-center navigation (logistics only) if consent is verified. |

---

## 4. Detailed Step-by-Step Breakdown Across Thai Hospital Tiers (Steps 1–10)

`[Analytical Inference]` + `[Assumption — Field-Validation Target]` Because Thai healthcare delivery spans markedly different staffing ratios across **Community Hospitals (`รพช.` — 10–120 beds, typically zero on-site radiologists)**, **General/Provincial Hospitals (`รพท.` — 150–500 beds, partial/small radiology departments)**, **Regional/Tertiary & University Hospitals (`รพศ.` / Medical Schools — 500–2,000+ beds, full subspecialty radiology & `RIS/PACS`)**, and **Private Hospitals (e.g., `BDMS`, `Thonburi`, `Bumrungrad` — `TrakCare`/`SSB` + dedicated check-up centers)**, the tables below explicitly map institutional variations rather than assuming a single universal nurse owner.

---

### Step 1: Radiology Examination

| Dimension | Specification |
|---|---|
| **Responsible Person (Thai Tier Variations)** | - **`รพช.` (Community):** Ordering GP/OPD doctor initiates exam; **Radiologic Technologist (`นักรังสีการแพทย์`)** or trained X-ray technician acquires CXR (and CT where equipped).<br>- **`รพท.` / `รพศ.` (Provincial / Regional):** Ordering specialist/ED/OPD doctor; Radiology Technologist performs CXR, CT, MRI, or assists radiologist on US.<br>- **Private Hospitals:** Attending physician or Health Check-up GP orders; Radiology Technologist acquires study in `RIS/PACS`. |
| **Information Available** | Patient demographic/HN, clinical indication (often terse Thai/English shorthand in `HIS`), modality type, prior study availability in local `PACS` or `MOPH Imaging Hub`. |
| **Existing Tools or Systems** | `HOSxP` / `SSB` / `TrakCare` (`HIS` order entry), `RIS/PACS` (or `Mini-PACS` in `รพช.`), `MOPH Imaging Hub` (DICOM sharing across health zones), `Inspectra CXR` (pixel screening at NHSO sites). |
| **Current Failure Points** | `[Verified Research / Official Data]` Clinical indication entered at order time is often minimal or omitted, limiting radiologist context; rural `รพช.` patients lack prior CTs unless pulled via `MOPH Imaging Hub`. |
| **What ClearLoop Changes** | **Nothing.** ClearLoop has no presence at order placement or image acquisition. |
| **What ClearLoop Must NOT Change** | Must **never** alter `HIS` order entry, `RIS` worklists, DICOM acquisition, or `Inspectra CXR` pixel routing. |

---

### Step 2: Report Generation (and Sign-Off)

| Dimension | Specification |
|---|---|
| **Responsible Person (Thai Tier Variations)** | - **`รพช.`:** Often **no on-site radiologist** (`~1:44,000` nationally); CXRs are interpreted by the **ordering GP**, or complex CXR/CTs are sent via **Teleradiology** to a `รพท.`/`รพศ.` or contracted teleradiology radiologist (`[Verified Research / Official Data]`).<br>- **`รพท.` / `รพศ.`:** **Board-certified Radiologist** (or radiology resident + attending co-sign at university hospitals) dictates and electronically signs off reports in `RIS`/`HIS`.<br>- **Private Hospitals:** In-house or teleradiology **Radiologist** signs structured/semi-structured Thai-English reports in `RIS/PACS`/`TrakCare`. |
| **Information Available** | DICOM images, clinical order indication, prior studies in `PACS`/`MOPH Imaging Hub`, and (at NHSO sites) `Inspectra CXR` heatmaps/scores (`0–1` probability across 8 findings). |
| **Existing Tools or Systems** | `RIS/PACS` reporting workstation, `HOSxP` radiology module, `SSB`/`TrakCare` reporting, cloud teleradiology portals, `Looloo PresScribe` (voice-to-note in 35–40+ `HOSxP` sites). |
| **Current Failure Points** | `[Verified Research / Official Data]` High backlog from radiologist scarcity; recommendations placed in body prose instead of `Impression` (`0%` adherence in Blagev et al.); vague timeframes (*"correlate clinically"*, *"follow up as needed"*); copy-pasted historical impressions. |
| **What ClearLoop Changes** | **Nothing during authoring.** ClearLoop's **Entry Boundary** begins *strictly after* the report is signed/finalized, ingesting read-only `CSV`/`HL7 ORU` report text exports (`Findings` + `Impression`). |
| **What ClearLoop Must NOT Change** | Must **never** draft, edit, overwrite, or inject AI scores into a radiologist's unsigned or signed report; must **never** analyze raw DICOM pixels (pixel diagnostics clearly trigger **Thai FDA Class 2/3 SaMD**—though text-only tracking still requires formal Thai FDA scope verification before deployment). |

---

### Step 3: Clinician Review

| Dimension | Specification |
|---|---|
| **Responsible Person (Thai Tier Variations)** | - **`รพช.`:** **Ordering GP** (OPD/ED) reviews report or film before or during follow-up visit; high turnover among newly graduated intern/extern GPs.<br>- **`รพท.` / `รพศ.`:** **Ordering Specialist, Resident, or OPD/ED Physician**.<br>- **Private Hospitals:** **Attending Specialist or Check-up Center Physician** reviewing check-up summary packets. |
| **Information Available** | Signed radiology report text inside `HIS`/`RIS`, patient clinical history, active complaint, vital signs, and lab results. |
| **Existing Tools or Systems** | `HOSxP`, `SSB`, `TrakCare` results viewer; phone calls or informal `LINE` alerts from radiology for acute critical findings (e.g., tension pneumothorax). |
| **Current Failure Points** | `[Verified Research / Official Data]` In high-volume Thai OPD/ED clinics (3–5 min/patient), GPs focus on acute symptoms; reports signed **post-ED discharge** or via delayed teleradiology go unread; rotating interns leave without handing off pending results. |
| **What ClearLoop Changes** | Leaves acute `HIS` viewing untouched (zero disruptive pop-up alerts), and delivers a **single batched weekly exception digest** to the ordering clinician *only* for unacknowledged or clinically disputed Tier 1 cases (`[Assumption] <= 5%` of total scans). |
| **What ClearLoop Must NOT Change** | Must **never** replace acute critical-value phone calls (e.g., pneumothorax/aortic dissection), **never** spam GPs with real-time EHR pop-ups (proven to fail in `F4`), and **never** override clinician judgment. |

---

### Step 4: Identification of Actionable Findings

| Dimension | Specification |
|---|---|
| **Responsible Person (Thai Tier Variations)** | - **`รพช.`:** Ordering **GP** during visit, or **TB/NCD Clinic Nurse** manually scanning clinic X-ray logs (`[Assumption — Field-Validation Target]`).<br>- **`รพท.` / `รพศ.`:** Ordering **Physician**, **Radiology Nurse/Coordinator** (for critical results), or **Subspecialty Clinic Nurse** (Pulmonary/Oncology/TB).<br>- **Private Hospitals:** **Check-up Center Nurse/Doctor** or **Quality/Risk Coordinator** auditing check-up abnormal results. |
| **Information Available** | Signed bilingual Thai/English report text (`Findings` + `Impression`), prior report history (if accessible in `HIS`). |
| **Existing Tools or Systems** | Manual eye-balling of `HIS` text, paper critical-result logbooks, ad-hoc Excel exports, or keyword filtering (which fails on negation and hedging). |
| **Current Failure Points** | `[Verified Research / Official Data]` Incidental nodules buried in `Findings` are missed (`0%` follow-up in Blagev et al.); regex fails on double negation (*"cannot rule out neoplasm"*), Thai/English code-switching (*"สงสัย RUL nodule"*), and stable prior comparisons (*"unchanged since 2023"*). |
| **What ClearLoop Changes** | Runs **two-stage bilingual NLP** (`BioClinical-ModernBERT` + constrained local `Typhoon-2`/`Qwen2.5`) inside a Thai-region VPC/on-prem server to flag actionable findings with **mandatory verbatim character-offset quotes**, while deterministically suppressing **Tier 3** stable/benign findings. |
| **What ClearLoop Must NOT Change** | Must **never** invent a finding absent from the signed report, **never** display ungrounded AI paraphrases (quarantined if character offsets fail), and **never** perform independent pixel screening in Use Case A. |

---

### Step 5: Follow-Up Recommendation

| Dimension | Specification |
|---|---|
| **Responsible Person (Thai Tier Variations)** | - **All Tiers:** **Clinically determined solely by the Radiologist and/or Ordering/Attending Physician** (`รพช.` GP or teleradiologist; `รพท.`/`รพศ.` radiologist/specialist; Private attending/check-up physician). |
| **Information Available** | Report impression/recommendation phrasing (e.g., *"recommend 3-month LDCT"*, *"correlate with sputum AFB"*, *"clinical correlation"*), patient age/comorbidities in `HIS`. |
| **Existing Tools or Systems** | Free-text narrative inside `HIS`/`RIS` report; `HOSxP` appointment/order entry screen. |
| **Current Failure Points** | `[Verified Research / Official Data]` Ambiguous recommendations without explicit timeframes cut adherence dramatically (Mabotuwana et al. showed explicit timeframe wording tripled compliance odds); busy clinicians overlook conditional advice (*"consider CT if symptoms persist"*). |
| **What ClearLoop Changes** | **Extracts** the clinician's existing documented recommendation (`recommended_action`, `recommended_timeframe_days`) into a structured SLA rule (Tier 1 = 7d urgent; Tier 2 = 30/90d surveillance) and flags ambiguous/missing timeframes to the human reviewer. |
| **What ClearLoop Must NOT Change** | Must **never** prescribe a new diagnostic test, alter a radiologist's recommended interval, or generate autonomous clinical guidelines directly to patients (designed to align with administrative workflow support and US FDA 520(o)(1)(E) principles, subject to formal Thai FDA pre-submission review). |

---

### Step 6: Assignment of Responsibility

| Dimension | Specification |
|---|---|
| **Responsible Person (Thai Tier Variations)** | `[Assumption — Field-Validation Target]` **Ownership is NOT uniform across Thailand:**<br>- **`รพช.`:** Often **no dedicated full-time referral nurse** exclusively for radiology; tasks split across **OPD Head Nurse**, **TB/NCD Clinic Nurse**, or **General Referral Desk (`ศูนย์ประสานงานส่งต่อ`)**.<br>- **`รพท.` / `รพศ.`:** Dedicated **Referral Center (`ศูนย์ประสานงานส่งต่อ`)**, **Radiology Department Nurse/Admin**, or **Cancer/TB Case Manager Nurse**.<br>- **Private Hospitals:** **Check-up Center Nurse Coordinator**, **Patient Navigator**, or **Hospital Quality/Risk Management Nurse**. |
| **Information Available** | Patient HN, phone number, clinic origin (`ED`, `OPD`, `Check-up`), assigned Tier & verbatim quote, existing `HIS` orders. |
| **Existing Tools or Systems** | Verbal handoffs, paper logbooks, shared Excel/Google Sheets, informal **hospital `LINE` groups** (e.g., *"กลุ่มส่งต่อ CT"*). |
| **Current Failure Points** | `[Verified Research / Official Data]` + `[Analytical Inference]` **The "No-Owner" Gap:** When responsibility is not explicitly assigned to a named operational role, ED doctors assume OPD/GP follows up, GPs assume radiology/nurses track it, and consumer `LINE` groups leak PHI in violation of **PDPA Section 26**. |
| **What ClearLoop Changes** | Routes every confirmed Tier 1/2 ticket into a **role-based, auditable worklist** with explicit `Owner_Role`, `Assigned_Date`, and `Status` (`Open → Ordered → Referred → Closed`), replacing spreadsheets and consumer `LINE` chats. |
| **What ClearLoop Must NOT Change** | Must **never** force a single rigid job title onto every hospital tier; role mapping must be **configurable per hospital** during onboarding and confirmed via field validation (`11_INITIAL_USE_CASE_AND_USER_DEFINITION.md`). |

---

### Step 7: Patient Communication

| Dimension | Specification |
|---|---|
| **Responsible Person (Thai Tier Variations)** | - **`รพช.`:** **OPD/TB/NCD Nurse** or **Referral Clerk** calls patient/family; for hard-to-reach rural elders, coordinates with **`รพ.สต.` (Subdistrict Health Promoting Hospital)** and **Village Health Volunteers (`อสม.`)**.<br>- **`รพท.` / `รพศ.`:** **Clinic Nurse** or **Hospital Call Center / Patient Relation Desk**.<br>- **Private Hospitals:** **Check-up Nurse / International Coordinator / Concierge Call Center** via phone, `LINE OA`, or email. |
| **Information Available** | Patient phone number, address/`รพ.สต.` catchment, preferred language, PDPA outreach consent status, appointment date/clinic. |
| **Existing Tools or Systems** | Hospital landline phone, personal/departmental mobile phones, hospital `LINE OA` or SMS gateways (e.g., `MorProm` / hospital apps at tertiary sites), paper appointment slips (`ใบนัด`). |
| **Current Failure Points** | `[Analytical Inference]` Unconsented or ad-hoc `LINE` messages violate **PDPA Section 26**; disconnected phone numbers; rural/working-class UCS patients ignore generic SMS due to bus fare, lost agricultural daily wages, fear, or caregiver absence (`06`). |
| **What ClearLoop Changes** | Generates **consent-gated (`patient_outreach_consent == true`)**, plain-Thai `LINE OA`/SMS appointment reminders and structured nurse phone-call scripts—**never** sending raw radiology jargon or cancer/TB labels over unencrypted channels. |
| **What ClearLoop Must NOT Change** | Must **never** disclose raw medical diagnoses/cancer/TB labels to non-clinical volunteers (`อสม.`) or send unconsented automated blasts; **clinical result explanation remains strictly with licensed clinicians/nurses**. |

---

### Step 8: Referral or Further Investigation

| Dimension | Specification |
|---|---|
| **Responsible Person (Thai Tier Variations)** | - **`รพช.`:** **GP** orders sputum AFB/GeneXpert locally or initiates referral (`ใบส่งตัว`) via **Referral Desk (`ศูนย์ประสานงานส่งต่อ`)** to `รพท.`/`รพศ.` for CT/bronchoscopy/oncology.<br>- **`รพท.` / `รพศ.`:** **Specialist/OPD Nurse** schedules in-house CT, biopsy, or specialist clinic; Referral Center manages inter-hospital `MOPH Refer` incoming/outgoing queues.<br>- **Private Hospitals:** **Attending Physician / Check-up Center** orders in-house CT/PET/biopsy or coordinates insurance GOP / external referral. |
| **Information Available** | `HIS` lab/imaging orders (`CT Chest`, `GeneXpert`), `MOPH Refer` e-referral status, `MOPH Imaging Hub` DICOM transfer status, `NTIP` registration (if confirmed TB). |
| **Existing Tools or Systems** | `HOSxP`/`SSB`/`TrakCare` order modules, **`MOPH Refer`** (`moph-refer.moph.go.th`), **`MOPH Imaging Hub`**, **`NTIP`** (for confirmed TB cases), paper `ใบส่งตัว` (where e-referral is incomplete). |
| **Current Failure Points** | `[Verified Research / Official Data]` `MOPH Refer` tracks *whether a referral slip was issued*, and `MOPH Imaging Hub` stores *completed DICOMs*, **not** whether a patient whose repeat CT was scheduled 90 days out actually attended or completed the test. Confirmed TB enters `NTIP`, leaving **non-TB lung nodules/masses completely untracked**. |
| **What ClearLoop Changes** | Passively **links and tracks** the pending follow-up obligation across `HOSxP` orders, `MOPH Refer` transfers, and `NTIP` registrations via periodic read-only CSV exports—providing cross-silo visibility without modifying those systems. |
| **What ClearLoop Must NOT Change** | Must **never** auto-place orders in `HOSxP`, auto-generate `MOPH Refer` authorizations, or duplicate `NTIP` national TB case reporting. |

---

### Step 9: Confirmation of Completion

| Dimension | Specification |
|---|---|
| **Responsible Person (Thai Tier Variations)** | - **`รพช.`:** **Referral Coordinator / Clinic Nurse** (must verify whether patient completed CT at the provincial `รพท.`/`รพศ.` hospital).<br>- **`รพท.` / `รพศ.`:** **Clinic Nurse / Radiology Coordinator / Quality Nurse**.<br>- **Private Hospitals:** **Check-up Nurse / Quality Coordinator** verifying external or in-house diagnostic completion. |
| **Information Available** | `HOSxP` completed imaging/lab CSV logs, `MOPH Refer` feedback/completion logs, `NTIP` registration confirmation, external CD/report brought by patient, or clinician dismissal note. |
| **Existing Tools or Systems** | Manual chart lookup in `HOSxP`, checking `MOPH Imaging Hub` for external scans, manual spreadsheet strikethroughs, or unrecorded verbal confirmation. |
| **Current Failure Points** | `[Analytical Inference]` Without automated reconciliation, coordinators spend hours manually checking HNs one by one; external CTs done at another hospital never feed back to the originating `รพช.` clinic; valid patient refusals or palliative decisions aren't audited. |
| **What ClearLoop Changes** | Enforces **Two-Path Loop Closure**: **(1) Automated CSV Reconciliation** matching `HN + Modality + Window` from periodic `HOSxP`/`MOPH Refer`/`NTIP` exports, and **(2) 1-Click Coordinator Check-Off** (`Completed Internally`, `Completed Externally`, `Clinically Dismissed + Reason`), logged immutably with user and timestamp. |
| **What ClearLoop Must NOT Change** | Must **never** auto-close a case solely because an *order* was placed or a *referral slip* was printed—closure requires evidence of **exam/visit completion** or **documented clinician dismissal**. |

---

### Step 10: Escalation of Overdue Cases

| Dimension | Specification |
|---|---|
| **Responsible Person (Thai Tier Variations)** | - **`รพช.`:** **Referral/Clinic Nurse** escalates to **Ordering GP / Medical Director** and coordinates **`รพ.สต.` Nurse / `อสม.`** for community home visit.<br>- **`รพท.` / `รพศ.`:** **Coordinator/Quality Nurse** escalates to **Department Head / Attending Specialist** and hospital social work / provincial `รพ.สต.` network.<br>- **Private Hospitals:** **Check-up/Quality Nurse** escalates to **Attending Physician / Medical Director / Risk Management** (no `อสม.` role). |
| **Information Available** | Elapsed SLA days (`T+7d` overdue on Tier 1; `Due Date + 14d` on Tier 2), prior patient outreach attempts, transport/rural vulnerability flags, consent status. |
| **Existing Tools or Systems** | Ad-hoc supervisor `LINE` messages, Risk/Incident reporting systems (e.g., HAI incident logs), phone calls to `รพ.สต.` health workers. |
| **Current Failure Points** | `[Analytical Inference]` Zero deterministic countdown clocks exist in Excel/LINE tracking; high-risk overdue patients vanish silently; rural patients unable to afford transport or miss work shifts are labeled "non-compliant" rather than navigated. |
| **What ClearLoop Changes** | Runs a **100% deterministic SLA escalation state machine** (zero black-box AI scoring): pushes unresolved clinical exceptions to the **Weekly GP/Radiologist Digest**, and—for consented rural UCS patients—generates a **minimum-necessary `อสม.` / `รพ.สต.` navigation slip** (patient contact, clinic date, transport-need flag—*zero diagnostic labels*). |
| **What ClearLoop Must NOT Change** | Must **never** send raw diagnostic details (`"suspected lung cancer"`, `"TB"`) to `อสม.` volunteers (**PDPA Section 26**), **never** autonomously contact patients without hospital consent, and **never** use ML to predict patient "non-compliance scores." |

---

## 5. Dedicated Regulatory & Clinical Boundary: Detecting an Abnormality vs. Managing an Existing Follow-Up Recommendation

`[Verified Research / Official Data]` + `[Analytical Inference]` ClearLoop's technical safety, clinical adoption, and regulatory posture depend on maintaining a **strict architectural boundary** between **Diagnostic Detection** (upstream pixel/diagnostic domain) and **Follow-Up Recommendation Management** (downstream care-coordination domain). Note: omitting DICOM images lowers regulatory risk, **but does not automatically exempt ClearLoop from Thai FDA SaMD classification or legal governance**—formal Thai FDA pre-submission review remains required prior to prospective hospital deployment.

| Boundary Dimension | Detecting an Abnormality (Upstream Clinical / SaMD Domain) | Managing an Existing Clinician Recommendation (ClearLoop Use Case A Domain) |
|---|---|---|
| **Core Question Answered** | *"Does this X-ray or CT scan show a nodule, mass, or TB?"* | *"A qualified clinician already wrote 'recommend 3-month LDCT' in a signed report—was it scheduled, communicated, and completed on time?"* |
| **Primary Inputs** | Raw DICOM pixel arrays, CT slices, or unreviewed patient vital waveforms. | **Signed, finalized text reports** (`Findings` + `Impression`) plus administrative order/referral export logs (`CSV`/`HL7`). |
| **Role of AI** | Computer Vision / Pixel AI (`Inspectra CXR`, `RAMAAI`) or autonomous diagnostic triage classifying pathology. | **Text-only Information Extraction (NLP):** Extracts explicit/hedged recommendations, timeframes, negation, and stability *strictly anchored to verbatim character offsets*—paired with a **100% deterministic SLA clock**. |
| **Clinical Authority & Liability** | Creates **new clinical facts** or diagnostic probability scores; errors directly misdiagnose disease (`Epic Sepsis Model` failure: `AUROC 0.63`, `67%` missed cases). | Creates **zero new diagnoses**; surfaces the **clinician's own signed instruction** with exact source text so staff verify provenance in seconds. |
| **Thai FDA SaMD Status** (*Medical Device Act B.E. 2551 & Amendment No. 2 B.E. 2562*) | **Regulated Class 2/3 Software as a Medical Device (SaMD)** requiring Thai FDA establishment licensing, ASEAN CSDT dossiers, and locked-version clinical validation ([Thai FDA SaMD Risk Classification](https://medical.fda.moph.go.th/samd-head/riskclass_samd/)). | **Lower-Risk Administrative Care-Coordination Posture (Not Automatically Exempt):** Avoids image/signal analysis, diagnosis, and prescription, *but text-only processing does NOT confer automatic legal or Thai FDA SaMD exemption*—priority/urgency categorization still requires formal Thai FDA pre-submission classification review before real clinical deployment. |
| **US FDA Non-Device CDS Status** (*21st Century Cures Act Sec. 520(o)(1)(E)*) | **Fails Criterion 1** (processes medical images/signals) and often **Fails Criterion 4** (opaque pixel/risk scoring) ([FDA CDS Guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-software)). | **Satisfies All 4 Non-Device CDS Criteria Simultaneously:** (1) Zero image/signal processing; (2) Analyzes written medical report text; (3) Exclusively HCP/coordinator-facing; (4) Displays **100% verbatim source quotes** for independent clinician review. |
| **Operational Consequence for ClearLoop** | Already served in Thailand by `Inspectra CXR` (NHSO-reimbursed across 167 → 887 hospitals). Building another pixel detector is redundant and high-risk. | **Unaddressed nationwide gap.** Even when radiologists or `Inspectra CXR` detect an abnormality, **23%–70%** of recommended follow-ups drop *after* sign-off due to unstructured text and missing accountability. |

### Hard Architectural Invariants Protecting This Boundary
1. **No Unsigned Reports:** ClearLoop rejects or holds any report without a `finalized / signed` status flag in Use Case A.
2. **No DICOM Ingestion:** The ingestion gateway schema accepts **UTF-8 text and structured metadata only**—binary DICOM attachments are stripped/blocked at the boundary.
3. **Mandatory Verbatim Grounding Gate:** Every extracted actionable ticket must pass deterministic byte-for-byte character-offset verification against the source report; any mismatch quarantines the ticket to manual nurse inspection rather than displaying synthetic prose.
4. **Deterministic Timing Only:** Tier escalation (`7d` / `30d` / `90d`) and overdue alerts execute via fixed rule logic derived from the radiologist's stated interval—never opaque ML risk prediction.
