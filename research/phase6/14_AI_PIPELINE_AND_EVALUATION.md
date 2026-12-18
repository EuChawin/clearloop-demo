# AI Pipeline, Bilingual Extraction & Evaluation Specification: ClearLoop (Phase 6)

**Document:** `research/phase6/14_AI_PIPELINE_AND_EVALUATION.md`  
**Role:** P6-3 — Product, AI Pipeline & Privacy/Safety Architect  
**Scope:** End-to-End Bilingual (Thai, English, Thai-English Code-Switched) Extraction Pipeline, Model Comparison, Grounding/Abstention Gate, Rules Engine & Component-by-Component Evaluation Plan (**Use Case A Initial MVP**).

---

## 1. End-to-End Bilingual AI + Deterministic Rules Architecture

ClearLoop separates **probabilistic clinical text extraction** (narrowly scoped to extracting explicitly documented facts + verbatim quotes) from **deterministic verification, duplicate detection, and protocol assignment**. The pipeline never diagnoses, never alters report prose, and never generates clinical urgency or deadlines via an LLM.

```mermaid
flowchart TD
    IN["Signed Radiology Report (Thai / EN / Mixed)"] --> S0["Stage 0: Deterministic Input Normalizer & Regex PHI Guard"]
    S0 -->|"PHI match in Dev Mode"| Q_PHI["QUARANTINED_PHI_WARNING (Blocked from LLM)"]
    S0 -->|"Clean / Pseudonymized"| S1["Stage 1: Optional Bilingual Cue & Sentence Router (Telemetry / Fast-Path Audit)"]
    S1 -->|"Default MVP Path: All Reports -> Stage 2"| S2["Stage 2: Constrained JSON Bilingual Extraction LLM (Ollama / vLLM)"]
    S2 -->|"JSON Parse Error"| ABST_JSON["ABSTAINED_MANUAL_REVIEW (PARSER_SCHEMA_ERROR)"]
    S2 -->|"Valid JSON Schema"| S3["Stage 3: Deterministic Verbatim Quote & Span Grounding + Abstention Gate"]
    S3 -->|"Quote missing or ungrounded"| ABST_SPAN["ABSTAINED_MANUAL_REVIEW (UNGROUNDED_QUOTE)"]
    S3 -->|"Exact Span Verified"| S4["Stage 4: Deterministic Duplicate Case Detector"]
    S4 -->|"Potential Match Found"| DUP_WARN["DUPLICATE_WARNING (Human Merge / Skip Decision)"]
    S4 -->|"No Match"| S5["Stage 5: Mandatory Human Verification Gate"]
    DUP_WARN --> S5
    ABST_JSON --> S5
    ABST_SPAN --> S5
    S5 -->|"Rejected / No Follow-Up"| ARCH["Closed: No Follow-Up Required (Audited)"]
    S5 -->|"Verified / Corrected Actionable"| S6["Stage 6: Deterministic Protocol Rules Engine (YAML / DB)"]
    S6 -->|"No Rule Match"| PEND_RULE["PENDING_PROTOCOL_ASSIGNMENT (Human Admin Fallback)"]
    S6 -->|"Approved Rule Matched"| DASH["Active Follow-Up Dashboard Queue"]
```

### 1.1 Stage-by-Stage Technical Design

#### Stage 0: Input Normalization & De-Identification Sanity Screen (100% Deterministic)
- **Unicode & Index-Preserving Normalization:** Converts input text to Unicode `NFC`, normalizes `\r\n` to `\n`, and removes invisible zero-width joiners/spaces (`\u200b`, `\ufeff`) while keeping a single canonical `normalized_report_text` string as the **authoritative character-index coordinate system** for all downstream span offsets.
- **Regex PHI Sanity Guard (Synthetic / Dev Mode):** Scans `report_text` and metadata fields before inference for high-confidence Thai and general PHI patterns:
  - Thai 13-digit National Citizen ID (`\b\d-\d{4}-\d{5}-\d{2}-\d\b` or checksum-validated 13-digit sequence)
  - Thai mobile/landline phone numbers (`\b0[689]\d{1}-?\d{3}-?\d{4}\b`)
  - Explicit patient identifier headers (`ชื่อ-สกุล:`, `HN:`, `เลขบัตรประชาชน:`, `DOB:`, email addresses) unless `patient_pseudo_id` matches the synthetic prefix (`PT-SYNTH-` / `MIMIC-`).
- **Action on Trigger:** In Synthetic Dev Mode, blocks the record (`QUARANTINED_PHI_WARNING`) and prevents transmission to any LLM endpoint.

#### Stage 1: Optional Lightweight Clinical Pre-Filter / Sentence Router — Honest MVP Evaluation
- **Candidate Designs Considered:**
  1. `thomas-sounack/BioClinical-ModernBERT-base` / `-large` ([arXiv:2506.10896](https://arxiv.org/abs/2506.10896); [HF Base](https://huggingface.co/thomas-sounack/BioClinical-ModernBERT-base)) — 150M / 396M encoder with 8,192-token context pretrained on 53.5B biomedical/clinical tokens.
  2. Deterministic bilingual regex cue + sentence segmenter (Thai `pythainlp` sentence/clause heuristics + English clinical cue list: `nodule`, `mass`, `recommend`, `follow-up`, `cannot rule out`, `ติดตาม`, `แนะนำ`, `สงสัย`, `นัด`, `วัณโรค`).
- **Honest Architectural Verdict for MVP:**
  - **Do NOT use `BioClinical-ModernBERT` as a hard drop filter in the bilingual MVP.** `BioClinical-ModernBERT` is pretrained predominantly on English biomedical/clinical corpora; feeding pure Thai or heavy Thai-English code-switched text into an English encoder risks **silent false negatives** (e.g., dropping `"พบจุดผิดปกติที่ปอดขวาบน แนะนำ CT ซ้ำ 3 เดือน"`).
  - **Recommended MVP Configuration:** Use **direct Stage 2 LLM extraction on all normalized reports** at hackathon/clinic-pilot batch volumes (10–120 reports/day takes only ~15–120 seconds on a single GPU or local quantized server), while retaining Stage 1 strictly in **two safe roles**:
    1. *English-only benchmark accelerator* (for bulk offline evaluation on `MIMIC-IV-Note` / `RadGraph-XL`), where `BioClinical-ModernBERT` safely filters obvious normal templates only after calibration.
    2. *Non-dropping section & cue telemetry* (highlighting `FINDINGS` / `IMPRESSION` boundaries and cue hints in logs without ever skipping Stage 2).

#### Stage 2: Constrained JSON Clinical Extraction LLM
- **Supported Local/Sovereign Models:**
  - `typhoon-ai/typhoon2-qwen2.5-7b-instruct` (Apache-2.0, 128K context, Thai/English bilingual) ([Hugging Face](https://huggingface.co/typhoon-ai/typhoon2-qwen2.5-7b-instruct))
  - `typhoon-ai/typhoon2.1-gemma3-4b` / `typhoon-ai/typhoon2.1-gemma3-12b` (128K context, GGUF/MLX/FP8 variants) ([HF 4B](https://huggingface.co/typhoon-ai/typhoon2.1-gemma3-4b); [HF 12B](https://huggingface.co/typhoon-ai/typhoon2.1-gemma3-12b))
  - `Qwen/Qwen2.5-7B-Instruct` / `14B-Instruct` ([HF 7B](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct))
- **Serving & Grammar Enforcement:** `vLLM` (`guided_json`) or `Ollama` (`format: <json_schema>`, `temperature: 0.0`) locally or on a Thai-region VPC. Cloud APIs may be used **exclusively** on 100% synthetic/open non-PHI benchmarks during student evaluation—never on real hospital data.
- **Extraction Principles:**
  - Must extract **explicitly documented** findings and next steps only.
  - Must separate **finding evidence** from **follow-up recommendation evidence** and **explicit timeframe wording**.
  - Must preserve **uncertainty / negation / prior-stability markers** verbatim.
  - Must return `null` / `not_documented` rather than guessing missing timeframes or diagnoses.

##### Exact Constrained Extraction JSON Schema (`ClearLoopExtractionV1`)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://clearloop.local/schemas/extraction-v1.json",
  "title": "ClearLoopExtractionV1",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "report_language",
    "actionable_finding_present",
    "follow_up_recommended",
    "finding",
    "recommendation",
    "uncertainty_markers",
    "evidence_quotes",
    "model_abstention_requested",
    "abstention_reason"
  ],
  "properties": {
    "schema_version": { "type": "string", "const": "1.0" },
    "report_language": {
      "type": "string",
      "enum": ["en", "th", "mixed_th_en"]
    },
    "actionable_finding_present": { "type": "boolean" },
    "follow_up_recommended": { "type": "boolean" },
    "finding": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "summary_label",
        "finding_category",
        "anatomical_site",
        "certainty",
        "prior_comparison",
        "size_or_measurement_text"
      ],
      "properties": {
        "summary_label": { "type": ["string", "null"], "maxLength": 200 },
        "finding_category": {
          "type": "string",
          "enum": [
            "pulmonary_nodule",
            "lung_mass_or_lesion",
            "presumptive_tb_or_infiltrate",
            "pleural_effusion",
            "mediastinal_or_hilar_adenopathy",
            "vascular_or_aortic",
            "extrapulmonary_incidental",
            "normal_or_benign_stable",
            "unclear_requires_review"
          ]
        },
        "anatomical_site": { "type": ["string", "null"], "maxLength": 100 },
        "certainty": {
          "type": "string",
          "enum": ["definite", "hedged_uncertain", "negated", "not_applicable"]
        },
        "prior_comparison": {
          "type": "string",
          "enum": ["new", "worsening", "stable", "resolved", "not_mentioned"]
        },
        "size_or_measurement_text": { "type": ["string", "null"], "maxLength": 80 }
      }
    },
    "recommendation": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "recommended_next_step",
        "recommended_modality",
        "timeframe_text",
        "timeframe_days_explicit"
      ],
      "properties": {
        "recommended_next_step": { "type": ["string", "null"], "maxLength": 250 },
        "recommended_modality": {
          "type": "string",
          "enum": [
            "ct_or_ldct",
            "repeat_cxr",
            "sputum_afb_or_genexpert",
            "ultrasound",
            "mri",
            "specialist_referral",
            "clinical_correlation",
            "other_documented",
            "none_documented"
          ]
        },
        "timeframe_text": { "type": ["string", "null"], "maxLength": 120 },
        "timeframe_days_explicit": { "type": ["integer", "null"], "minimum": 1, "maximum": 1825 }
      }
    },
    "uncertainty_markers": {
      "type": "array",
      "items": { "type": "string", "maxLength": 120 }
    },
    "evidence_quotes": {
      "type": "array",
      "minItems": 0,
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["role", "verbatim_quote", "char_start", "char_end"],
        "properties": {
          "role": {
            "type": "string",
            "enum": ["finding", "recommendation", "timeframe", "uncertainty", "normal_statement"]
          },
          "verbatim_quote": { "type": "string", "minLength": 1, "maxLength": 600 },
          "char_start": { "type": ["integer", "null"], "minimum": 0 },
          "char_end": { "type": ["integer", "null"], "minimum": 1 }
        }
      }
    },
    "model_abstention_requested": { "type": "boolean" },
    "abstention_reason": { "type": ["string", "null"], "maxLength": 200 }
  }
}
```

> **Note on `char_start` / `char_end`:** LLMs are notoriously imprecise at counting exact character offsets directly. Therefore, Stage 2 requires the LLM to emit `verbatim_quote` (and optionally approximate offsets), while **Stage 3 deterministically locates and verifies exact `[char_start, char_end)` indices** in `normalized_report_text` before approving any claim.

#### Stage 3: Deterministic Verbatim Quote & Character-Span Grounding + Abstention Gate
1. **Required Quote Coverage Check:**
   - If `actionable_finding_present == true`, there **must** be at least one verified `evidence_quotes` item with `role: "finding"`.
   - If `follow_up_recommended == true`, there **must** be at least one verified `evidence_quotes` item with `role: "recommendation"`.
   - If `timeframe_text != null`, `timeframe_text` **must** appear verbatim inside `normalized_report_text` or inside a verified `evidence_quotes` span.
2. **Deterministic Substring & Span Verification Algorithm:**
   - **Check A (Offset Match):** If `char_start` and `char_end` are provided, test `normalized_report_text[char_start:char_end] == verbatim_quote`.
   - **Check B (Exact Substring Search):** Search `normalized_report_text` for `verbatim_quote`. If a unique exact match exists, assign verified `[match_start, match_end)`. If multiple identical occurrences exist, select the nearest occurrence to any LLM offset hint or record all verified occurrences.
   - **Check C (Whitespace-Collapsed Exact Alignment):** Only if Check A/B fail due to newline/multi-space wrapping, align contiguous non-whitespace characters back to exact original `[orig_start, orig_end)` and overwrite `verbatim_quote` with the exact slice `normalized_report_text[orig_start:orig_end]`. **Never allow fuzzy/Levenshtein edit-distance matching on clinical numbers, units, or negation words** (e.g., `"6 mm"` vs `"16 mm"` or `"no nodule"` vs `"nodule"`).
3. **Abstention Gate (`ABSTAINED_MANUAL_REVIEW`):**
   - Triggers immediately if:
     - `model_abstention_requested == true`, OR
     - Schema validation fails after max 1 retry, OR
     - Required `finding` or `recommendation` quote is missing, empty, or fails Check A/B/C, OR
     - `finding_category == "unclear_requires_review"`.
   - On abstention, **all unverified AI structured fields are quarantined**, `grounding_status = "ABSTAINED_MANUAL_REVIEW"` is recorded, and the human reviewer sees the raw report text directly.

#### Stage 4: Duplicate Case Detection (Deterministic, Human-Resolved)
- **Matching Key:** Queries active/recent (`±90 days` around `study_date`) cases sharing:
  - Exact `patient_pseudo_id` AND
  - Same `modality` (or modality family, e.g., `CXR` ↔ `CXR`, `CT_CHEST` ↔ `LDCT`) AND
  - Normalized `anatomical_site` overlap OR token Jaccard similarity $\ge 0.65$ on `finding.summary_label` / `verbatim_quote`.
- **Policy:** **Never silently auto-drops a report.** Emits `DUPLICATE_WARNING` with candidate `case_id`(s), dates, and side-by-side verbatim quotes so the human reviewer explicitly chooses: `Merge as Addendum / Same Episode`, `Create New Separate Case` (e.g., new worsening finding), or `Skip as Re-Imported Report`.

#### Stage 5: Mandatory Human Verification Gate
- Every report (both `GROUNDING_VERIFIED` and `ABSTAINED_MANUAL_REVIEW`) lands in the **Verification Queue** before entering the active tracking dashboard.
- Reviewer sees: raw report on left with highlighted `[char_start, char_end)` spans; extracted fields on right; `Verify`, `Correct & Verify`, or `Reject / Dismiss (Reason Code)` actions.

#### Stage 6: Deterministic Protocol Rules Engine
- Evaluates **only** after Stage 5 `Verified` status.
- Matches `(verified_finding_category, verified_modality, verified_prior_comparison, verified_timeframe_days_explicit)` against versioned `protocol_rules.yaml`:
  - Example Rule `RULE-TH-TB-01`: `presumptive_tb_or_infiltrate` + (`certainty in [definite, hedged_uncertain]`) → `category: PRESUMPTIVE_TB_WORKUP`, `priority_tier: TIER_1_URGENT`, `protocol_window_days: 7`, `due_date = study_date + 7d`.
  - Example Rule `RULE-NODULE-EXPLICIT`: `pulmonary_nodule` + `timeframe_days_explicit != null` → `category: NODULE_SURVEILLANCE`, `priority_tier: TIER_2_SURVEILLANCE`, `due_date = study_date + verified_timeframe_days_explicit`.
  - Example Rule `RULE-STABLE-PRIOR`: `prior_comparison == "stable"` AND `follow_up_recommended == false` → `category: STABLE_BENIGN_LOGGED`, `priority_tier: TIER_3_SUPPRESSED`, `status: CLOSED_NO_FOLLOWUP`.
- **Missing Rule Fallback:** If no approved YAML rule matches, sets `status = PENDING_PROTOCOL_ASSIGNMENT` and flags for manual coordinator/admin category assignment—never falls back to LLM guessing.

---

## 2. Student-Team Model & Runtime Comparison Matrix

Evaluated specifically for a university/hackathon student team building Use Case A on synthetic/open non-PHI benchmarks and preparing for sovereign Thai hospital deployment:

| Model / Stack Option | Thai & TH-EN Code-Switching Capability | Structured JSON Reliability | Hardware / VRAM / Cost | Latency (per 300-token report) | Privacy & Data Residency | MVP Recommendation |
|---|---|---|---|---|---|---|
| **`typhoon-ai/typhoon2-qwen2.5-7b-instruct`** (`Ollama` Q4_K_M / `vLLM` AWQ) | **High** — Qwen2.5 base further tuned by SCB 10X specifically for Thai + English instruction & function calling. | **High** when paired with `vLLM` `guided_json` or `Ollama` JSON schema constraint (`temp=0.0`). | `~6–8 GB` VRAM (Q4_K_M fits RTX 3060/4060 laptop or free Colab T4 `16 GB`; `0 THB` API cost). | `~1.5–4.0 s` on T4/RTX GPU; `~12–25 s` on Apple Silicon/CPU. | **100% Local / Sovereign** — zero external network calls; safe for future hospital on-prem/Thai-VPC. | **Primary Recommended Local Extractor** for bilingual Thai-English MVP. |
| **`typhoon-ai/typhoon2.1-gemma3-4b`** (`Ollama` / `vLLM` / MLX) | **Good–High** — Typhoon 2.1 Thai-optimized Gemma 3 text model (`128K` context). | **Medium–High** (4B requires strict schema enforcement and occasionally needs Stage 3 abstention on complex multi-finding reports). | `~3.5–5 GB` VRAM (runs comfortably on `8 GB` student laptops / MacBook M-series; `0 THB`). | `~0.8–2.5 s` on consumer GPU / Apple Silicon. | **100% Local / Sovereign**. | **Best Lightweight Laptop Fallback** when team GPUs have `<= 8 GB` VRAM. |
| **`typhoon-ai/typhoon2.1-gemma3-12b`** (`vLLM` FP8 / Q4 GGUF) | **Very High** — strongest open-weight Thai/English nuance and implicit hedging resolution. | **Very High** with `guided_json` (fewer schema retries on multi-clause Thai prose). | `~9–14 GB` VRAM (Q4/FP8 fits single Colab T4/L4 or RTX 4080/4090; `0 THB`). | `~2.5–6.0 s` on L4/T4 GPU. | **100% Local / Sovereign**. | **Recommended Thai-VPC Pilot / Colab Pro Model** when `16–24 GB` VRAM is available. |
| **`Qwen/Qwen2.5-7B-Instruct` / `14B-Instruct`** (`Ollama` / `vLLM`) | **Good** (strong English + solid Thai, though slightly weaker on colloquial Thai medical shorthand than Typhoon 2/2.1). | **Very High** — strong native JSON schema adherence in `vLLM` / `Ollama`. | `~6–8 GB` (`7B`) or `~11–14 GB` (`14B` Q4); `0 THB`. | `~1.5–5.0 s` on T4/L4. | **100% Local / Sovereign**. | **Primary English Benchmark Baseline** (`MIMIC-IV-Note`, `RadGraph`) & bilingual ablation comparator. |
| **`BioClinical-ModernBERT-base` / `-large`** (`transformers`) | **Low for Thai** (English clinical pretraining only; 53.5B tokens). | N/A (encoder classifier/NER only; does not generate JSON quotes). | `< 1.5 GB` VRAM; runs in milliseconds even on CPU; `0 THB`. | `~10–50 ms` per report. | **100% Local / Sovereign**. | **English-Only Stage 1 Benchmark Tool** (`MIMIC-IV-Note` ablation); **do not** gate Thai reports with it. |
| **Commercial Cloud LLM APIs** (e.g., Gemini / OpenAI / Anthropic — **Synthetic Benchmarks Only**) | **Very High** | **Very High** (native structured outputs). | `$0.0005–$0.005` / report; zero local GPU needed. | `~0.8–2.0 s` network RTT. | **Blocked for Real Patient Data** (cross-border transfer / PDPA Sec. 28 & PhysioNet DUA risks). | **Permitted ONLY as upper-bound reference baseline on 100% synthetic data** (`ClearLoop-TH-Synth`). Hard-disabled in Hospital/Local Mode. |

---

## 3. Component-by-Component Engineering & Evaluation Specification

Below, **every** AI and deterministic logic component in the ClearLoop pipeline is audited across all seven mandatory engineering dimensions:

### Component 0: Input Normalization & Regex PHI Sanity Guard *(Deterministic)*
- **(a) Why deterministic code is used instead of AI:** Unicode normalization (`NFC`), index preservation, and structured identifier pattern checks (`13-digit Thai CID`, `08x-xxx-xxxx`, explicit `HN:`/`ชื่อ:` headers) must execute in `<1 ms` with zero network exposure before any LLM ever sees the text.
- **(b) Why conventional code is superior here:** An LLM cannot safely inspect raw text *to prevent* an LLM from seeing raw PHI, and checksum/regex matching on structured IDs is exact and deterministic.
- **(c) Input data:** Raw imported report record (`report_id`, `patient_pseudo_id`, `study_date`, `modality`, `report_text`, `execution_mode`).
- **(d) Expected output:** Normalized `report_text` + `phi_guard_status` (`PASS` or `QUARANTINED_PHI_WARNING` with redacted pattern category).
- **(e) Evaluation method:** Unit test suite of 50+ adversarial synthetic strings (Thai CIDs with/without dashes, Thai phone formats, zero-width spaces `\u200b`, Windows `\r\n` vs `\n` spans, benign numeric measurements like `"13 mm"` or `"2569"` that must *not* trigger false PHI blocks). Target: `100%` detection of seeded Thai CID/phone patterns; `< 2%` false quarantine on normal measurements.
- **(f) Failure modes:** False-positive quarantine on long numeric accession IDs; character-offset drift if normalization runs *after* extraction. *Safeguard:* Normalization runs strictly *before* Stage 2, and synthetic accession fields are excluded from body-text PHI regexes via column separation.
- **(g) Privacy implications:** Primary technical barrier preventing accidental real-PHI ingestion during student development and demos.

### Component 1: Optional Bilingual Cue & Sentence Router *(Deterministic Regex + Optional English `BioClinical-ModernBERT`)*
- **(a) Why deterministic telemetry / optional encoder is used (and why NOT required as a hard filter for MVP):** At MVP throughput (10–120 reports/day), sending every report directly to Stage 2 eliminates silent Stage 1 drop risk on Thai prose; `BioClinical-ModernBERT` is reserved for English-corpus benchmarking (`MIMIC-IV-Note`) and ablation comparisons.
- **(b) What conventional regex/rules cannot achieve:** Regex cues (`nodule`, `follow-up`, `แนะนำ`, `ติดตาม`) catch high-signal keywords for routing telemetry, but cannot distinguish `"no pulmonary nodule"` from `"cannot rule out nodule"` or resolve implicit follow-up obligations in mixed Thai-English narrative.
- **(c) Input data:** Normalized `report_text` and `report_language` hint.
- **(d) Expected output:** Section boundaries (`FINDINGS`, `IMPRESSION`), bilingual cue telemetry tags, and (in English ablation mode) `BioClinical-ModernBERT` actionable probability score.
- **(e) Evaluation method:** Recall-at-operating-point audit on `MIMIC-IV-Note` / `RadGraph` English subset (must achieve `>= 99%` recall if fast-path skipping is ever enabled) + runtime latency benchmark.
- **(f) Failure modes:** English-only encoder misclassifying Thai-only or code-switched sentences as negative (`False Negative`). *Safeguard:* Disabled as a drop gate for Thai/mixed reports in MVP (`all reports route to Stage 2`).
- **(g) Privacy implications:** Runs 100% locally in memory; zero data leaves host.

### Component 2: Constrained JSON Bilingual Clinical Extraction LLM *(AI / LLM)*
- **(a) Why AI is needed:** Signed radiology reports contain free-form narrative in English, Thai, and code-switched shorthand (`"RUL nodule 6 mm, cannot r/o early CA, แนะนำ F/U LDCT 3 mo"`).
- **(b) What conventional regex/rules cannot achieve:** Regex and keyword matchers fail on: (1) **complex/double negation** (*"no infiltrate, however 7 mm nodule cannot be excluded"*), (2) **epistemic hedging** (*"likely post-infectious, consider repeat CXR in 6–8 weeks if symptoms persist"*), (3) **longitudinal prior comparison** (*"unchanged calcified granuloma since 2023"* vs. *"new 8 mm solid nodule"*), and (4) **code-switched Thai-English syntax** separating a documented finding from an explicit clinician recommendation.
- **(c) Input data:** `normalized_report_text`, `modality`, `study_date` (pseudonymized—no patient names/HN in prompt), plus constrained JSON Schema (`ClearLoopExtractionV1`).
- **(d) Expected output:** Valid JSON matching `ClearLoopExtractionV1` containing finding classification, certainty, prior comparison, recommended next step, explicit timeframe text (or `null`), uncertainty markers, and candidate `verbatim_quote` entries.
- **(e) Evaluation method:**
  - *English Structural Benchmark:* Stratified sample from `MIMIC-IV-Note`, `RadGraph` / `RadGraph-XL` (negation/uncertainty/prior-stability), `INSPECT`, and `Open-i` reports.
  - *Bilingual Benchmark:* `ClearLoop-TH-Synth` (curated Thai & Thai-English code-switched reports reviewed by Thai clinician advisors).
  - *Metrics:* Actionable finding recall (`Target >= 95%`, `FNR <= 5%`), actionable finding F1 (`Target >= 88%`), recommendation/timeframe extraction exactness, schema validity rate (`>= 99%` with guided decoding), and negation/prior-stability error breakdown.
- **(f) Failure modes:** Malformed JSON; hallucinated timeframe not present in text; paraphrased instead of verbatim quote; mistaking negated or stable prior finding for new actionable finding. *Safeguard:* `temperature=0.0`, grammar-constrained decoding, strict Stage 3 verbatim span verifier, and mandatory Stage 5 human verification.
- **(g) Privacy implications:** Highest privacy-risk component if misconfigured. Must execute locally (`Ollama`/`vLLM`) or inside a Thai-region VPC on real/credentialed data; public cloud APIs strictly blocked outside 100% synthetic benchmarks.

### Component 3: Verbatim Quote & Character-Span Grounding + Abstention Gate *(Deterministic)*
- **(a) Why deterministic code is used instead of AI:** Verification of whether an extracted quote actually exists verbatim in the source report must be mathematically exact and unforgeable—asking a second LLM to "verify" a first LLM only adds non-deterministic hallucination risk.
- **(b) Why deterministic logic is superior here:** Exact string slicing (`text[start:end] == quote`) and exact substring/whitespace-collapsed alignment provide `100%` reproducible provenance and guarantee zero unquoted claims reach clinicians.
- **(c) Input data:** `normalized_report_text` + Stage 2 `ClearLoopExtractionV1` JSON.
- **(d) Expected output:** `GROUNDING_VERIFIED` (with authoritative `[char_start, char_end)` spans and verified `verbatim_quote` strings) OR `ABSTAINED_MANUAL_REVIEW` (quarantining unverified claims with structured `abstention_reason`).
- **(e) Evaluation method:** Unit + adversarial test suite (testing paraphrased quotes, swapped numbers `"6 mm"` → `"8 mm"`, dropped negation words, multi-line wrapped quotes, Thai tone-mark/vowel ordering) + Citation Precision measurement across benchmark runs (`Target: 100% verified substring fidelity on non-abstained outputs`).
- **(f) Failure modes:** Over-strict exact match rejecting legitimate line-wrapped prose (inflating abstention rate); or overly permissive fuzzy matching accepting altered measurements. *Safeguard:* Allow whitespace-only normalization for line wraps while strictly forbidding character edits on letters, Thai characters, digits, or punctuation.
- **(g) Privacy implications:** Prevents fabricated clinical text from entering medical tracking logs; stores span hashes in audit trail without duplicating raw report text unnecessarily.

### Component 4: Duplicate Case Detection *(Deterministic)*
- **(a) Why deterministic code is used instead of AI:** Duplicate episode matching relies on structured keys (`patient_pseudo_id`, `modality`, `study_date` window) and transparent lexical overlap—where silent false merges are clinically dangerous.
- **(b) Why deterministic logic is superior here:** Auditability and zero silent auto-dropping. A clinician must see *why* two reports matched (`same pseudo-ID + CT Chest + RUL nodule within 14 days`).
- **(c) Input data:** `(patient_pseudo_id, modality, study_date, normalized_anatomical_site, verbatim_quote)` + existing tracking database records.
- **(d) Expected output:** `NO_DUPLICATE` OR `DUPLICATE_WARNING` containing candidate `case_id`(s), date delta, and side-by-side quotes for human resolution.
- **(e) Evaluation method:** Precision/recall test on synthetic duplicate scenarios: exact re-imports, radiology addenda 2 days later, follow-up scan 90 days later (should *not* auto-drop), and distinct bilateral lesions (`RUL` vs `LLL` in same patient).
- **(f) Failure modes:** False merge hiding a *new* contralateral lesion (`LLL` merged into `RUL`); or missed addendum creating two redundant tickets. *Safeguard:* **Never auto-drop or auto-merge**; always present `DUPLICATE_WARNING` for explicit human `Merge / Create New / Skip` decision.
- **(g) Privacy implications:** Operates exclusively on `patient_pseudo_id` tokens inside the RBAC-protected tracking database.

### Component 5: Human Verification Gate *(Human-in-the-Loop UI/API Workflow)*
- **(a) Why human verification + deterministic state machine is used:** Clinical accountability and regulatory safety (`US FDA 520(o)(1)(E)` Criterion 4 independent reviewability; zero autonomous AI triage) require a human reviewer to confirm, correct, or reject every case before workflow deadlines activate.
- **(b) What automated rules/AI cannot replace:** Contextual judgment checking whether a finding was already addressed in clinic notes, resolving `ABSTAINED_MANUAL_REVIEW` reports, and deciding duplicate merge intent.
- **(c) Input data:** `ReportRecord` + `GROUNDING_VERIFIED` or `ABSTAINED_MANUAL_REVIEW` payload + optional `DUPLICATE_WARNING`.
- **(d) Expected output:** `VerifiedExtractionRecord` with `reviewer_id`, `review_action` (`VERIFIED`, `CORRECTED_AND_VERIFIED`, `REJECTED`), diff of human edits, and structured `reason_code`.
- **(e) Evaluation method:** Usability & timing audit (median verification time per report, human override rate tracking to detect systematic LLM drift, `100%` enforcement that unverified records cannot trigger Stage 6).
- **(f) Failure modes:** Alert fatigue causing "rubber-stamping" if noise is high; stale edits if two coordinators open the same case. *Safeguard:* Optimistic concurrency locking (`version` check), mandatory span highlighting, and structured dismissal reason codes.
- **(g) Privacy implications:** RBAC-gated (`Nurse Coordinator` / `Clinician`); every view, edit, and verification writes an immutable audit event.

### Component 6: Deterministic Protocol Rules Engine & SLA Status Tracker *(100% Deterministic)*
- **(a) Why deterministic code is used instead of AI:** Priority tiers (`Tier 1`, `Tier 2`, `Tier 3`) and follow-up due dates (`due_date`) represent institutional clinical governance and SLA commitments—using an LLM to invent deadlines is unsafe, non-reproducible, and legally indefensible.
- **(b) Why deterministic logic is superior here:** `100%` reproducibility, versioned YAML/DB auditability (`protocol_version`, `rule_id`), instant hospital-by-hospital configurability without model retraining, and explicit fail-safe handling when a protocol rule is missing.
- **(c) Input data:** `VerifiedExtractionRecord` (Stage 5) + hospital-approved `protocol_rules.yaml` + system `current_date`.
- **(d) Expected output:** `follow_up_category`, `priority_tier`, `due_date`, `protocol_rule_id`, and live dashboard status (`PENDING`, `APPROACHING_DUE`, `OVERDUE`, `COMPLETED_CLOSED`, `DISMISSED_CLOSED`, or `PENDING_PROTOCOL_ASSIGNMENT`).
- **(e) Evaluation method:** `100%` unit-test branch coverage across every protocol rule, leap-year/timezone boundary tests, missing-rule fallback test, and invalid status-transition rejection tests (`422` without reason code).
- **(f) Failure modes:** Missing rule for rare incidental finding (`extrapulmonary_incidental` adrenal/thyroid mass); clock/timezone mismatch near midnight `ICT (UTC+7)`. *Safeguard:* Missing rules route cleanly to `PENDING_PROTOCOL_ASSIGNMENT` for human selection (never AI fallback); all date calculations normalize explicitly to hospital local date (`Asia/Bangkok`, `UTC+7`).
- **(g) Privacy implications:** Processes only verified structured metadata and `patient_pseudo_id`; all status updates write fail-closed to the immutable audit log.
