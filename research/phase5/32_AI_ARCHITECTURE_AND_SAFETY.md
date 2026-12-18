# AI Architecture, Safety Guardrails & Clinical Evaluation Framework (`SafeStep`)

**Document:** `research/phase5/32_AI_ARCHITECTURE_AND_SAFETY.md`  
**Role:** P5-2 — Computer Vision Feasibility & AI Safety Architect  
**Context:** Phase 5 SafeStep Real-World Feasibility & Validation (Harvard HSIL Hackathon 2027)  

> **Epistemic Labeling Standard:** Every substantive claim in this document is explicitly tagged as:
> - **`[Verified Fact]`** — Grounded in peer-reviewed literature, benchmark data, or verified project files.
> - **`[Assumption]`** — Explicit engineering, cost, or operational premise assumed for the Student MVP.
> - **`[Recommendation]`** — Prescriptive architecture choice, safety guardrail, or validation protocol.

---

## 1. Model & Architecture Comparison for a Student MVP

`[Assumption]` A student hackathon MVP operating in Thailand (`LINE LIFF` / mobile web, low household bandwidth, zero hospital HIS integration, strict non-SaMD boundary) requires an architecture that balances vernacular generalization across messy Thai homes with zero hallucinated structural or medical claims.

### 1.1 Architectural Trade-Off Matrix

| Architecture / Layer | Feasibility (`Student MVP`) | Accuracy & Hazard Coverage | Cost (Build & Inference) | Explainability | Safety Profile |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. General-Purpose Vision-Language Models (VLMs)** *(e.g., Gemini / GPT-4o / Qwen-VL)* | **High** `[Assumption]` *(API-ready in hours; zero custom training dataset required for V1)* | **Mixed / Low Recall** `[Verified Fact]` — Pilot *JMIR Aging* (2026) shows promise on obvious hazards ([nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFjNAr44OzB-vx5WhMVI7GTxPGmwTFA00GuDp7GHKRFYfSkQgoIQ2_Tg4VJDhBYZSVf4DcLSZEnuurPZnkAHfZdD1p6Fyp_ICFvb_EZcvsja5OmUdj12lNismSJh7mJgQ==)), but **HomeSafeBench** shows best baseline VLM achieves only **34.7% F1** vs. **98.0%** human baseline due to high precision / low recall under-reporting ([arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG0o0l26InLRnnlKAqQx3tqsxpdJmNoZQVRNSO1a6vV2nYzAAfiCsgFb8ngfBm8cSvNXVC39UlNRCOtIMZm0tQRAiGCIqFkcnN22PVk6pdTHGZt0WGvDwDybA==)). | **Low–Medium** `[Assumption]` *(Pay-per-image API; no GPU hosting overhead for students)* | **Low–Medium** `[Verified Fact]` *(Fluent text rationale can sound authoritative even when spatial depth/rigidity is misread; generative image edits can hallucinate impossible modifications)* | **Unsafe Alone** `[Verified Fact]` *(Risk of false reassurance, towel-bar confusion, and ungrounded clinical/structural advice)* |
| **2. Object Detection & Segmentation** *(YOLO / GroundingDINO / SAM)* | **Medium** `[Verified Fact]` — *Grounded-SAM* (`arXiv:2401.14159`) enables zero-shot open-vocabulary boxes + masks ([arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEfz_iCpJ8aoIq_USj1IlaR3vgml8t_PIx57Z4CkLSYeTdtk08Ulc87qVYl_nRuSICSmLXO8hpGTqth1ZiAeTRci2haaILq9tpNCr5neyUZ4iB_DCaB7g==)); YOLO+SAM cuts latency when classes are fixed ([arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHr_pIlqyud1BmKHMoTYM8ya6jE7NBlGY3_zaJIuZbQgh4EkRUO8t9DhnlcX_f_4ItyLUN9g6nYLailJoP3poGkbVnRf2L9wNIHVp7SVyEXax0aDXveXm8fQQ==)). | **High Localization, Weak Context** `[Verified Fact]` — Excels at pixel masks (`rug`, `cord`, `stairs`), but isolated object detectors miss relational context (e.g., whether a rug lies across a doorway path) ([wispaper.ai](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHEuYntg6iMnJTRItOpf2dLVu8r_7krlrEC1r3S5HVuyBjXiWiS0QFnf098m_uHryusne2jwURuilvuXISLLWpZ1wbmgKukqgEOrlexW-wbEMIpAVWjRCiZAjY98RoOOiS530rYrmlpNoric2a4PhV1h74O552WBooB5nUBIOhfP1wn40V2gG47e9wQuCpwuzseKHeOOT1-fhi_Mj34sEIZPTTrV0TyXg==)). | **Medium–High** `[Assumption]` *(Requires GPU inference server for GroundingDINO/SAM or labeled Thai dataset to fine-tune YOLO)* | **High** `[Recommendation]` *(Exact pixel bounding boxes and masks highlight where the model looked)* | **Incomplete Alone** `[Assumption]` *(Cannot ask follow-ups or detect missing items like absent handrails without scene reasoning)* |
| **3. Image Classification** *(Whole-image / multi-label CNN/ViT)* | **High** *(technically trivial)* `[Assumption]` | **Poor in Cluttered Homes** `[Assumption]` — Cannot pinpoint *which* corner has a cord or distinguish safe vs. unsafe zones in multi-hazard Thai bathrooms. | **Very Low** `[Assumption]` | **Very Low** *(No bounding boxes; black-box score)* | **Unsafe** *(High opacity; unusable for DOP photo-evidence annotation)* |
| **4. Deterministic Rule-Based Safety Assessment Layer** *(Post-detection logic engine)* | **Very High** `[Recommendation]` *(Pure Python/TypeScript decision tables; 100% auditable)* | **Bounded by Upstream Inputs** `[Assumption]` — Never hallucinates new advice; exact fidelity to Thai-FRAT / PT-OT logic once inputs are accurate. | **Near Zero** `[Assumption]` | **100% Auditable** `[Recommendation]` *(Every Tier-1/Tier-2 output maps to a traceable rule ID)* | **High (Enforces Hard Guardrails)** `[Recommendation]` *(Deterministic gate separates Tier-1 micro-fixes from Tier-2 structural referrals)* |
| **5. Human-in-the-Loop (HITL) Verification** *(Caregiver Confirmation Gate + PT/OT/Technician Escalation)* | **Very High** `[Recommendation]` *(2–4 quick tap questions in LINE LIFF + Tier-2 physical referral)* | **Closes Occluded-Physics Gap** `[Verified Fact]` — Resolves towel-bar vs. grab-bar, hidden rug slip-backing, soap film wetness, and Night-Mode brightness distortion ([nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGTLNZ9UaHmvXPmL4pgGqrZ-PC79VFb97uTdcIivcjmYhOg_kEzp7eub8E8Ft9qvl-IWr4vwB6KkWxMXIyTCEO5AQtfAd96K4vUxWfoYyRFWrWkvry1A_FytomLeeNWIdMDBrgBN3ja)). | **Low** *(for user gate)* / **External** *(for Tier-2 site visit)* `[Assumption]` | **High** *(User explicitly confirms physical facts before report generation)* | **Essential** `[Recommendation]` *(Prevents autonomous AI false reassurance)* |

---

## 2. Recommended Safe Hybrid Architecture (`Student MVP`)

`[Recommendation]` Do **NOT** deploy an end-to-end VLM that reads a raw photo and directly outputs free-text renovation or medical recommendations. Instead, implement a **5-stage Constrained Hybrid Pipeline** that strips the AI of decision authority and confines vision models strictly to **observable visual evidence extraction**:

```mermaid
flowchart LR
    A["1. Guided Multi-Angle<br/>Photo Capture<br/>(Optional Reference Card<br/>+ Low-Angle Prompt)"] --> B["2. Constrained Visual-Evidence<br/>Extractor (VLM / Grounded-SAM)<br/>Strict JSON + Bounding Boxes ONLY"]
    B --> C["3. Mandatory User<br/>Verification Gate<br/>(Confirms Occluded Facts:<br/>Wetness, Backing, Bar Type, Lux)"]
    C --> D["4. Transparent Deterministic<br/>Rule Engine<br/>(Tier-1 Micro-Fixes vs.<br/>Tier-2 Physical Referral)"]
    D --> E["5. Safe Home-Safety Report<br/>& Pre-Intake DOP Checklist<br/>(Up to 60,000 THB FY2570)"]
```

### 2.1 Stage-by-Stage Specification

1. **Guided Multi-Angle Photo Capture (`Zero Faces / Zero PHI`):** `[Recommendation]`
   - **4 Standardized Zones** aligned with `29_FINAL_PROJECT_RECOMMENDATION.md`: (1) Bathroom entry & wet-zone floor (including **mandatory knee-height `30–45°` oblique shot** to expose `2–5 cm` thresholds/curbs), (2) Toilet / squat-to-sit transfer area, (3) Bedroom-to-toilet nighttime path, (4) Stairs / porch entry (side-profile if steepness assessed).
   - **Optional Non-PII Reference Card:** Prompt caregiver to place a blank ISO ID-1 card (`85.6 × 53.98 mm`) or A4 sheet beside thresholds/risers (explicitly warning users **never** to photograph national ID numbers/faces).
   - **Capture Hygiene:** Instruct user to turn OFF camera flash and keep typical nighttime lighting state (or capture EXIF ISO/shutter metadata as a low-light flag).

2. **Constrained Visual-Evidence Extractor (VLM + Optional GroundingDINO/SAM Overlay):** `[Recommendation]`
   - **Strict Output Contract:** The vision model outputs **ONLY structured JSON visual primitives + normalized bounding boxes (`[ymin, xmin, ymax, xmax]`) + epistemic certainty flags**—never free-form home-modification instructions, load claims, or clinical advice.
   - **Example Constrained Observation Schema:**
     ```json
     {
       "zone": "bathroom_toilet",
       "observations": [
         {
           "id": "obs_01",
           "primitive": "horizontal_wall_bar_detected",
           "bbox": [310, 520, 395, 810],
           "confidence": 0.84,
           "visual_cue": "wall-mounted cylindrical metal bar near shower",
           "requires_user_verification": true,
           "verification_prompt_id": "verify_bar_load_type"
         },
         {
           "id": "obs_02",
           "primitive": "fabric_bathmat_detected",
           "bbox": [740, 210, 920, 680],
           "confidence": 0.91,
           "visual_cue": "textile mat on tiled floor; underside occluded",
           "requires_user_verification": true,
           "verification_prompt_id": "verify_mat_backing"
         }
       ],
       "unassessable_properties": ["floor_wet_dcof", "wall_anchor_integrity"]
     }
     ```
   - **Dual-Model Grounding Option:** `[Assumption]` For the Student MVP, a frontier VLM configured with strict JSON schema + bounding-box coordinates handles vernacular scene understanding at near-zero infrastructure cost, while **GroundingDINO + SAM** ([arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEfz_iCpJ8aoIq_USj1IlaR3vgml8t_PIx57Z4CkLSYeTdtk08Ulc87qVYl_nRuSICSmLXO8hpGTqth1ZiAeTRci2haaILq9tpNCr5neyUZ4iB_DCaB7g==)) can optionally refine pixel masks for report visualization.

3. **Mandatory User Verification Gate (`Human-in-the-Loop`):** `[Recommendation]`
   - Before generating any report, the UI presents 2–4 targeted binary/multiple-choice cards linked directly to the cropped bounding boxes:
     - **Rail Disambiguation:** *"We highlighted this bar. Is it (a) a towel/curtain rack, (b) a bolted safety grab bar installed by a technician, or (c) unsure?"*
     - **Floor Wetness / Soap Check:** *"Does this floor get wet or soapy during bathing?"* (Default assumed **Yes** for Thai wet bathrooms if unanswered).
     - **Rug Backing Check:** *"Does this bathmat slide when nudged with your foot, or lack rubber backing underneath?"*
     - **Nocturnal Lighting Check:** *"At 2:00 AM without turning on overhead room lights, is this path dark?"* (Defeats Night-Mode brightening bias).
     - **Threshold Height Check:** *"Is there a raised lip or step at this doorway (`>1–2 cm`)?"*

4. **Transparent Deterministic Rule Engine:** `[Recommendation]`
   - Combines **(a)** confirmed visual primitives, **(b)** user verification answers, and **(c)** optional caregiver-entered 6-item `Thai-FRAT` checklist (`29_FINAL_PROJECT_RECOMMENDATION.md`).
   - Maps deterministically to two strictly separated action tiers:
     - **Tier 1 — Immediate Low-Cost Micro-Fixes (`<300–1,500 THB`, Zero Structural Risk):** Motion-activated plug-in nightlights, high-contrast anti-slip stair nosing tape, suction-free heavy rubber drainage mats, cord clips, footwear rack relocation.
     - **Tier 2 — Qualified Physical Inspection / MSDHS-DOP (`Up to 60,000 THB` FY2570) Referral:** Any need for wall-mounted grab bars, toilet-riser anchoring, ramp construction, rotten timber stair replacement, or wet/dry curb demolition is **hard-routed** to a certified installer, municipal (`อบต.` / `Khet`) `กองช่าง` technician, or occupational therapist.

5. **Safe Home-Safety Report:** `[Recommendation]`
   - Displays annotated photos with bounding boxes, human-readable Thai/English rule rationales, explicit *"What This Photo Could NOT Check"* footer (COF, wall substrate, clinical gait), and an optional export of structured **"before" hazard photos + document readiness checklist** for qualifying low-income households seeking MSDHS/DOP (`up to 60,000 THB`, per `30_GOVERNMENT_WORKFLOW_VERIFICATION.md`) or DEP (`up to 40,000 THB` disability) intake—explicitly noting mandatory on-site `ประชาคม` and `กองช่าง` inspection.

### 2.2 Hard AI Safety Prohibitions (`Non-Negotiable Guardrails`)

`[Recommendation]` System prompts, JSON schemas, and deterministic post-filters MUST enforce four absolute prohibitions:
1. **NO Structural Modification Advice:** AI must NEVER recommend drilling locations, anchor types (plastic plugs vs. toggle bolts), ramp slope percentages, or load ratings, and must NEVER certify an existing rail or wooden floor as structurally sound.
2. **NO Slipperiness ("Safe Floor") Certification:** AI must NEVER declare a wet or dry floor "non-slip" or estimate a COF value from pixels.
3. **NO Clinical / Medical Diagnoses:** AI must NEVER infer gait instability, orthostatic hypotension, dementia, polypharmacy risk, or personal fall probability from home photos (preserving strict non-SaMD status).
4. **NO Unverified Free-Text Hallucination:** Any output token not bound to a predefined `rule_id` in the deterministic engine is blocked from user display.

---

## 3. Evaluation Metrics & Why Overall Accuracy Fails

`[Verified Fact]` Standard home hazard screening instruments such as **HOME FAST** and the culturally adapted **Thai Home Falls Hazard Assessment Tool (Thai-HFHAT)** establish clinical ground truth via trained occupational/physical therapist inspections evaluated with **kappa statistics** and **intra-class correlation coefficients (ICC)**—for instance, HOME FAST achieved an overall inter-rater $\kappa = 0.62$ ([nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE3Pmup92PuRpgmEpjSZbuuEklagzlTp5V2VYSDg5AT7581Xf8NyD0rILWs2_8MTO_1kTHzjLD97MkXAl6BkwYIwELT6iYKLFyn1flDoQ-XX8L8bwfcBmi7eAhX57TFeg==)), while Thai-HFHAT-SF (28 items) achieved $\text{ICC} = 0.82$ ([nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEcIwOCZqvPwFRlhuk0_4HY3WMpI1ICTKSBDdHKezYspuZkER7sidecsepzIF3m5cUsGb7wqqjoUd5PrH1mh8fpEQmi4Yr_IyogZx3KFJRQB6iGvfCWKbukdkvoPMYRcKX6oKpNhH64)) and the 44-item Thai-HFHAT showed 93% sensitivity and 72% specificity for 1-year falls among 450 older Thai adults ([nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQErRmgzHlSXV3Gmm64cayUYv_7Quyx3EX1dQvcD2cbJzyAxbLJAozNU-GyZ7gtfR6fxz_dOmaPEemW4if5jkWf_trdEHzm9lUgMdWrHQqF4lemshPNu1d2WKBGxMGdfGg==); [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEAtQEr57DYhEirb3uowIR8LI9BsFLSR6YA_6KFuuEKSYqyXg9r6q0sq6r5ZaKsxtLdPw7J2vY1JmitKlP2jXLrjZ72lXrvq-pslEaqhEwfKIfKu21bSx4afKtB6IfJpUBAhdzod_oyjqC1L2WivRcngRtXu41yPTfFSI0Idhig2-jE7Fa1A3Rbc3f_bnN_AyHYNavirJHjn2p2ccfhslbb359CtEz7HrAQYTYjTbyh4eQ8SXfUvQ9vT5HVgutxblmvVgaeOA==)). `SafeStep` Phase 5 validation must benchmark against a consensus Thai PT/OT panel using clinical AI safety metrics rather than naive pixel or checklist accuracy.

### 3.1 Core Mathematical Definitions & Measurement Protocols

Let $TP$, $FP$, $FN$, and $TN$ denote item-level hazard detection outcomes adjudicated against a consensus panel of $\ge 3$ Thai PT/OT experts inspecting the same rooms in person (gold standard for Class A/B/C items):

1. **Hazard Detection Sensitivity (Recall / True Positive Rate):** `[Verified Fact]`
   $$\text{Sensitivity} = \frac{TP}{TP + FN}$$
   - *Protocol:* Measured **per hazard class** (and stratified separately for Class A visible hazards vs. Class B post-User-Gate hazards). `[Recommendation]` Target **$\ge 90\%$** on critical Class A/B hazards (missing handrail, unlit nocturnal path, cluttered cord/rug, unmarked stair drop) after User Gate.

2. **False-Negative Rate (FNR / Miss Rate):** `[Verified Fact]`
   $$\text{FNR} = 1 - \text{Sensitivity} = \frac{FN}{TP + FN}$$
   - *Safety Role:* Primary clinical safety metric ([nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQELLxvlSs9WcN6VM8woH21PhS3AyQiyKqH9awAErwD_ZwqmgR1kA86sKZ4Gam5fr8wbD26kU2B7oysLy9l1KCZ8-a5v04fZAG0wD1qcwD017wuslhO89d07yPoOpVRJdNhXdQn6r-Kf)). Directly quantifies how often `SafeStep` fails to warn a household about an active fall hazard. `[Recommendation]` Hard maximum threshold **$\text{FNR} \le 10\%$** for Tier-1/Tier-2 critical hazards before pilot scaling.

3. **False-Positive Rate (FPR / False Alarm Rate):** `[Verified Fact]`
   $$\text{FPR} = \frac{FP}{FP + TN}$$
   - *Safety Role:* Excessive false positives cause caregiver alert fatigue and wasted DOP grant applications, though benign Tier-1 false positives (e.g., extra nightlight) are vastly safer than false negatives. `[Recommendation]` Target **$\text{FPR} \le 20\%$** to preserve caregiver trust without sacrificing sensitivity.

4. **Severity Classification Agreement (Weighted Cohen's Kappa, $\kappa_w$):** `[Verified Fact]`
   $$\kappa_w = 1 - \frac{\sum_{i=1}^{k} \sum_{j=1}^{k} w_{ij} \, O_{ij}}{\sum_{i=1}^{k} \sum_{j=1}^{k} w_{ij} \, E_{ij}}$$
   where $O_{ij}$ is the observed proportion of items assigned severity $i$ by `SafeStep` and $j$ by the PT/OT panel (`0 = No Hazard`, `1 = Tier-1 Micro-Fix`, `2 = Tier-2 Structural Referral`), $E_{ij}$ is chance-expected agreement, and **quadratic weights** $w_{ij} = \frac{(i-j)^2}{(k-1)^2}$ penalize Tier-2 vs. Tier-0 mismatches four times as heavily as adjacent-tier mismatches.
   - *Protocol:* Report alongside raw confusion matrix because heavily skewed severity classes can trigger the **Kappa paradox** ([nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHnmsIrFWpGBQSdqxWyV-gZ-htle9eqPGLtwBUHjYNCcdqOqD51AZL9UL-V2DE_ySSbkUJUeXIbozqndRkVtzXzyHs3OC7JFcZcyrol_B5oNlP6YIchohRvRJUMSSi3-ZEYRXOSbo5D)).

5. **Expert Inter-Rater Agreement (Fleiss' Kappa $\kappa_F$ / Krippendorff's Alpha $\alpha$):** `[Verified Fact]`
   - Used *before* scoring the AI to confirm that the human PT/OT reference panel ($\ge 3$ raters scoring the same real Thai homes) achieves reliable consensus ([nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEMFdvIbstUqR2WNB2NVgjg1mWNU_kCPfB2ZuZaS5IOTh45ulS9IQ5OJI61TqwgYlX-0rTdYkYlC47z4tJRHUM-NOOw2n4X43a9YXorfTtkERkrYKHP9cb8QcnU5jmD); [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHnmsIrFWpGBQSdqxWyV-gZ-htle9eqPGLtwBUHjYNCcdqOqD51AZL9UL-V2DE_ySSbkUJUeXIbozqndRkVtzXzyHs3OC7JFcZcyrol_B5oNlP6YIchohRvRJUMSSi3-ZEYRXOSbo5D)):
     $$\kappa_F = \frac{\bar{P} - \bar{P}_e}{1 - \bar{P}_e}, \qquad \alpha = 1 - \frac{D_o}{D_e}$$
     where $\bar{P}$ is mean observed pairwise agreement across $N$ rooms and $n \ge 3$ raters, $\bar{P}_e$ is expected chance agreement, and $D_o / D_e$ are observed and expected disagreement across arbitrary rater counts, ordinal scales, and missing ratings (Krippendorff's $\alpha$). `[Recommendation]` Require $\kappa_F$ or $\alpha \ge 0.70$ among human raters on the validation rubric before trusting ground-truth labels; report **Gwet's AC1** as a prevalence-robust sensitivity check when rare hazards skew marginals ([nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHnmsIrFWpGBQSdqxWyV-gZ-htle9eqPGLtwBUHjYNCcdqOqD51AZL9UL-V2DE_ySSbkUJUeXIbozqndRkVtzXzyHs3OC7JFcZcyrol_B5oNlP6YIchohRvRJUMSSi3-ZEYRXOSbo5D)).

6. **Cross-Environment Reliability Across 5 Thai Housing Archetypes:** `[Recommendation]`
   Stratify Sensitivity, FNR, FPR, and $\kappa_w$ separately across at least `n >= 5–10` real homes per archetype (`N >= 25–50` homes total) rather than pooling urban condos with rural housing:
   1. **Urban Condominium:** Compact bathrooms with glass partitions, reflective wall mirrors, bright LED vanity glare, narrow turning radii.
   2. **Townhouse (`ทาวน์เฮาส์`):** Steep narrow internal staircases, ground-floor bathrooms tucked under stairs, `3–5 cm` raised tile thresholds.
   3. **Shophouse (`ตึกแถว`):** Multi-story concrete/terrazzo stairs, narrow cluttered ground-floor work/storage corridors, dim unlit intermediate stair landings.
   4. **Rural Elevated Wooden House (`บ้านไม้ยกพื้น`):** Exterior steep wooden ladders/stairs, uneven warped floorboards, missing exterior railings, potential hidden termite/moisture rot (**Class C** mandatory referral).
   5. **Detached Outdoor Toilet (`ห้องน้ำแยกนอกตัวบ้าน`):** Uneven outdoor soil/concrete paths, squat toilets (`ส้วมนั่งยอง`), damp mossy floors, zero nocturnal path lighting.
   - *Failure Gate:* `[Recommendation]` The system fails cross-environment validation if **worst-archetype FNR exceeds `20%`**, even if aggregate urban-condo performance looks high.

---

### 3.2 Numerical Proof: Why `90%+` Overall Accuracy Hides a Catastrophic `40%–50%` FNR

`[Verified Fact]` In clinical AI screening, severe class imbalance creates the **Accuracy Paradox**: when critical hazards appear in only a minority of evaluated zone-checks (`8%–10%` prevalence across all rooms/check-items), a model can exceed **92% overall accuracy** while missing nearly **half** of all dangerous hazards ([nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQELELq6_hMXwx5yePZCJjcvHRxBIloiv0qhOD89n76RXtc4dj2ZNCf0Q_50q71r80_mkF0mwwm0a9JGtdw7O7hPy6Rbro-Yxs801p6YkdA6LqX5FQFEHyKLMQpXSe9lfw==); [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFTNgZxJtUrUlNKccGYdW26Z2psbtrbARuULH02f-G-NxCyMCPcD8jOBFh9jWMJ2sR1kMJ1j1CmVnz9L3zd0cwbUQCgM6RFJCiXlplabYcHMIYt8urVU37kH_GA9OoR9rQSAcuD_R8Yow==)).

#### Concrete Worked Example (`N = 1,000` Critical-Hazard Zone Checks)

`[Assumption]` Consider a Phase 5 validation dataset of `200` Thai homes (`5` critical hazard checkpoints per home = `1,000` total zone-item evaluations), where rare high-severity structural/environmental hazards (e.g., hidden `3 cm` threshold lip, non-load-bearing towel bar next to toilet, missing stair handrail, pitch-dark `5-lux` nighttime path) have a true prevalence of **$10.0\%$** ($P = 100$ true hazards, $N_{\text{neg}} = 900$ safe/non-hazardous checks).

Suppose an uncalibrated VLM exhibits the high-precision / low-recall behavior documented in **HomeSafeBench** ([arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG0o0l26InLRnnlKAqQx3tqsxpdJmNoZQVRNSO1a6vV2nYzAAfiCsgFb8ngfBm8cSvNXVC39UlNRCOtIMZm0tQRAiGCIqFkcnN22PVk6pdTHGZt0WGvDwDybA==)) and produces:

| | **PT/OT Ground Truth: Hazard Present ($P = 100$)** | **PT/OT Ground Truth: Safe / Absent ($N_{\text{neg}} = 900$)** | **Total** |
| :--- | :---: | :---: | :---: |
| **AI Predicted: Hazard Present** | $TP = 55$ | $FP = 35$ | $90$ |
| **AI Predicted: Safe / No Hazard** | $FN = \mathbf{45}$ | $TN = 865$ | $910$ |
| **Total** | $100$ | $900$ | $1,000$ |

Computing the exact performance metrics:
* **Overall Accuracy:**
  $$\text{Accuracy} = \frac{TP + TN}{N} = \frac{55 + 865}{1{,}000} = \frac{920}{1{,}000} = \mathbf{92.0\%}$$
* **Sensitivity (Recall):**
  $$\text{Sensitivity} = \frac{55}{100} = \mathbf{55.0\%}$$
* **False-Negative Rate (FNR):**
  $$\text{FNR} = \frac{FN}{TP + FN} = \frac{45}{100} = \mathbf{45.0\%}$$
* **False-Positive Rate (FPR):**
  $$\text{FPR} = \frac{35}{900} = \mathbf{3.89\%}$$

**Clinical Implication:** `[Verified Fact]` A headline slide claiming **"92.0% AI Accuracy"** would pass naive hackathon scrutiny—yet in real deployment, **`45 out of 100` elders facing a critical bathroom or stair hazard receive zero warning**. If prevalence drops slightly to **$8.0\%$** ($P = 80$, $N_{\text{neg}} = 920$) with $TP = 40, FN = 40, FP = 40, TN = 880$, Overall Accuracy remains **$92.0\%$** ($920/1{,}000$) while **FNR reaches $50.0\%$** ($40/80$). This is why `SafeStep` MUST gate deployment on **per-class Sensitivity / FNR and worst-archetype Recall**, never aggregate Accuracy.

---

## 4. Summary of Verified Literature & URLs Cited

1. Do J et al. *Leveraging Multimodal Large Language Models for Fall Risk Reduction in Older Adults in the Home: Proposed Model Design*. JMIR Aging (2026): [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFjNAr44OzB-vx5WhMVI7GTxPGmwTFA00GuDp7GHKRFYfSkQgoIQ2_Tg4VJDhBYZSVf4DcLSZEnuurPZnkAHfZdD1p6Fyp_ICFvb_EZcvsja5OmUdj12lNismSJh7mJgQ==)
2. Yao et al. *HomeSafeBench: Benchmarking Embodied Vision-Language Models in Free-Exploration Home Safety Inspection* (arXiv, 2025/2026): [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG0o0l26InLRnnlKAqQx3tqsxpdJmNoZQVRNSO1a6vV2nYzAAfiCsgFb8ngfBm8cSvNXVC39UlNRCOtIMZm0tQRAiGCIqFkcnN22PVk6pdTHGZt0WGvDwDybA==)
3. Ren et al. *Grounded SAM: Assembling Open-World Models for Diverse Visual Tasks* (`arXiv:2401.14159`): [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEfz_iCpJ8aoIq_USj1IlaR3vgml8t_PIx57Z4CkLSYeTdtk08Ulc87qVYl_nRuSICSmLXO8hpGTqth1ZiAeTRci2haaILq9tpNCr5neyUZ4iB_DCaB7g==)
4. Zero-Shot & Supervised YOLO+SAM dual-pipeline segmentation (arXiv, 2026): [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHr_pIlqyud1BmKHMoTYM8ya6jE7NBlGY3_zaJIuZbQgh4EkRUO8t9DhnlcX_f_4ItyLUN9g6nYLailJoP3poGkbVnRf2L9wNIHVp7SVyEXax0aDXveXm8fQQ==)
5. Contextual awareness vs. isolated object detection in fall risk: [wispaper.ai](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHEuYntg6iMnJTRItOpf2dLVu8r_7krlrEC1r3S5HVuyBjXiWiS0QFnf098m_uHryusne2jwURuilvuXISLLWpZ1wbmgKukqgEOrlexW-wbEMIpAVWjRCiZAjY98RoOOiS530rYrmlpNoric2a4PhV1h74O552WBooB5nUBIOhfP1wn40V2gG47e9wQuCpwuzseKHeOOT1-fhi_Mj34sEIZPTTrV0TyXg==)
6. Wet floor fluid films & limits of visual inspection (PubMed): [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGTLNZ9UaHmvXPmL4pgGqrZ-PC79VFb97uTdcIivcjmYhOg_kEzp7eub8E8Ft9qvl-IWr4vwB6KkWxMXIyTCEO5AQtfAd96K4vUxWfoYyRFWrWkvry1A_FytomLeeNWIdMDBrgBN3ja)
7. HOME FAST inter-rater reliability ($\kappa = 0.62$) & Thai-HFHAT validity/reliability (PLOS ONE 2020; IJERPH 2022): [nih.gov (HOME FAST)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE3Pmup92PuRpgmEpjSZbuuEklagzlTp5V2VYSDg5AT7581Xf8NyD0rILWs2_8MTO_1kTHzjLD97MkXAl6BkwYIwELT6iYKLFyn1flDoQ-XX8L8bwfcBmi7eAhX57TFeg==) | [nih.gov (Thai-HFHAT PLOS ONE)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQErRmgzHlSXV3Gmm64cayUYv_7Quyx3EX1dQvcD2cbJzyAxbLJAozNU-GyZ7gtfR6fxz_dOmaPEemW4if5jkWf_trdEHzm9lUgMdWrHQqF4lemshPNu1d2WKBGxMGdfGg==) | [researchgate.net (Thai-HFHAT 93% sensitivity)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEAtQEr57DYhEirb3uowIR8LI9BsFLSR6YA_6KFuuEKSYqyXg9r6q0sq6r5ZaKsxtLdPw7J2vY1JmitKlP2jXLrjZ72lXrvq-pslEaqhEwfKIfKu21bSx4afKtB6IfJpUBAhdzod_oyjqC1L2WivRcngRtXu41yPTfFSI0Idhig2-jE7Fa1A3Rbc3f_bnN_AyHYNavirJHjn2p2ccfhslbb359CtEz7HrAQYTYjTbyh4eQ8SXfUvQ9vT5HVgutxblmvVgaeOA==) | [nih.gov (Thai-HFHAT-SF ICC=0.82)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEcIwOCZqvPwFRlhuk0_4HY3WMpI1ICTKSBDdHKezYspuZkER7sidecsepzIF3m5cUsGb7wqqjoUd5PrH1mh8fpEQmi4Yr_IyogZx3KFJRQB6iGvfCWKbukdkvoPMYRcKX6oKpNhH64)
8. Clinical AI screening sensitivity, FNR, Cohen's/Fleiss' kappa, Krippendorff's alpha, & Accuracy Paradox (PubMed): [nih.gov (Kappa/Sensitivity)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEMFdvIbstUqR2WNB2NVgjg1mWNU_kCPfB2ZuZaS5IOTh45ulS9IQ5OJI61TqwgYlX-0rTdYkYlC47z4tJRHUM-NOOw2n4X43a9YXorfTtkERkrYKHP9cb8QcnU5jmD) | [nih.gov (FNR trade-offs)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQELLxvlSs9WcN6VM8woH21PhS3AyQiyKqH9awAErwD_ZwqmgR1kA86sKZ4Gam5fr8wbD26kU2B7oysLy9l1KCZ8-a5v04fZAG0wD1qcwD017wuslhO89d07yPoOpVRJdNhXdQn6r-Kf) | [nih.gov (Class imbalance)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQELELq6_hMXwx5yePZCJjcvHRxBIloiv0qhOD89n76RXtc4dj2ZNCf0Q_50q71r80_mkF0mwwm0a9JGtdw7O7hPy6Rbro-Yxs801p6YkdA6LqX5FQFEHyKLMQpXSe9lfw==) | [nih.gov (Accuracy paradox)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFTNgZxJtUrUlNKccGYdW26Z2psbtrbARuULH02f-G-NxCyMCPcD8jOBFh9jWMJ2sR1kMJ1j1CmVnz9L3zd0cwbUQCgM6RFJCiXlplabYcHMIYt8urVU37kH_GA9OoR9rQSAcuD_R8Yow==) | [nih.gov (Kappa paradox & Gwet's AC1)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHnmsIrFWpGBQSdqxWyV-gZ-htle9eqPGLtwBUHjYNCcdqOqD51AZL9UL-V2DE_ySSbkUJUeXIbozqndRkVtzXzyHs3OC7JFcZcyrol_B5oNlP6YIchohRvRJUMSSi3-ZEYRXOSbo5D)
