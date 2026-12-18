# Phase 6 Validation Protocol & Success Criteria: ClearLoop

**Document:** `research/phase6/18_VALIDATION_AND_SUCCESS_CRITERIA.md`  
**Role:** P6-2 — Stakeholder Research & Validation Designer (Phase 6, Harvard HSIL Hackathon 2027)  
**Locked MVP Scope (Use Case A):** Signed conventional radiology reports containing explicit clinician-documented follow-up recommendations (excluding raw NHSO AI-CXR screening pixel interpretation).  
**Current Validation Status:** **Zero hospital pilots, zero retrospective clinical audits, zero human usability trials, and zero real-world outcome studies have been completed.** All thresholds below define falsifiable pre-pilot and pilot evaluation gates.

> **Mandatory Evidence-Boundary Caveat (Non-Overclaiming Rule):**  
> `ClearLoop` **cannot** claim improved patient health outcomes (such as earlier cancer diagnosis, reduced mortality, or higher real-world follow-up completion) based solely on synthetic datasets, open public English benchmarks (`MIMIC-IV-Note`, `RadGraph-XL`), hackathon prototypes, or controlled usability sessions. Synthetic and benchmark tests prove *software extraction mechanics and interface usability*; only IRB-approved retrospective hospital audits and controlled prospective clinical pilots can measure real-world care gaps or system impact.

---

## 1. Exact Metric Definitions & Measurement Formulas (3 Evaluation Tiers)

All metrics are defined mathematically below so no benchmark can be cherry-picked or ambiguously reported. Throughout all evaluations, **Thai-language and Thai-English code-switched reports must be stratified separately from pure English datasets**—English accuracy scores may never be pooled with or cited as evidence for Thai clinical performance.

### 1.1 Tier 1 — AI Extraction & Grounding Performance

Let each report $i \in \{1, \dots, N\}$ contain a gold-standard set of clinically actionable findings $G^{(f)}_i$ and explicit follow-up recommendations $G^{(r)}_i$, and let the pipeline output predicted sets $\hat{P}^{(f)}_i$ and $\hat{P}^{(r)}_i$ unless the system **abstains** (routes the report to `Needs Manual Review` due to low confidence, schema failure, or grounding mismatch).

#### 1. Finding Extraction Precision, Recall & $F_1$
- **Matching Unit:** A predicted finding $\hat{p} \in \hat{P}^{(f)}_i$ matches a gold finding $g \in G^{(f)}_i$ ($TP_f$) iff:
  1. `finding_category` matches (e.g., `pulmonary_nodule`, `lung_mass`, `presumptive_tb`, `pleural_effusion`, `other_actionable`),
  2. `certainty` polarity is clinically compatible (`definite` or `hedged_uncertain` vs. `negated`—confusing a negated finding for an active finding is an automatic $FP_f$ and $FN_f$), and
  3. `anatomical_site` does not contradict the gold site (e.g., `RUL` vs. `LLL`).
- **Formulas (evaluated on non-abstaining reports, and separately with abstentions counted as misses in end-to-end safety audit):**
  $$\text{Precision}_f = \frac{TP_f}{TP_f + FP_f}, \qquad \text{Recall}_f = \frac{TP_f}{TP_f + FN_f}, \qquad F_{1,f} = \frac{2 \cdot \text{Precision}_f \cdot \text{Recall}_f}{\text{Precision}_f + \text{Recall}_f}$$
  $$\text{False Negative Rate (FNR)}_f = 1 - \text{Recall}_f = \frac{FN_f}{TP_f + FN_f}$$

#### 2. Follow-Up Recommendation Extraction Precision, Recall & $F_1$ *(Primary Use Case A Safety Metric)*
- **Matching Unit:** A predicted follow-up recommendation $\hat{r} \in \hat{P}^{(r)}_i$ matches a gold clinician-documented recommendation $g_r \in G^{(r)}_i$ ($TP_{rec}$) iff:
  1. `recommended_action` matches the clinical modality/step class (`repeat_imaging_CT`, `repeat_CXR`, `sputum_TB_workup`, `specialist_referral`, `clinical_correlation_or_biopsy`), and
  2. `recommended_timeframe_days` falls within the same clinical SLA bucket (`urgent <= 7d`, `short_term 8-30d`, `surveillance 31-180d`, `long_term > 180d`, or `unspecified_timeframe`), with exact numeric tolerance $\pm 7$ days where an explicit integer interval is stated.
- **Formulas:**
  $$\text{Precision}_{rec} = \frac{TP_{rec}}{TP_{rec} + FP_{rec}}, \qquad \text{Recall}_{rec} = \frac{TP_{rec}}{TP_{rec} + FN_{rec}}, \qquad F_{1,rec} = \frac{2 \cdot \text{Precision}_{rec} \cdot \text{Recall}_{rec}}{\text{Precision}_{rec} + \text{Recall}_{rec}}$$

#### 3. Exact Supporting-Quote Span Accuracy (Provenance Grounding)
Every non-abstaining extraction must emit `verbatim_quote`, `quote_char_start`, and `quote_char_end`. Two complementary metrics are measured:
- **Deterministic Character-Exact Substring Rate:**
  $$\text{Substring Match Rate} = \frac{\sum_{k=1}^{M} \mathbb{I}\left(\text{Text}_k[\text{start}_k : \text{end}_k] == \text{quote}_k \;\land\; \text{len}(\text{quote}_k) > 0\right)}{M}$$
  where $M$ is total surfaced extractions. Because the deterministic grounding gate rejects ungrounded spans before UI display, surfaced UI records must maintain $100\%$ exact substring integrity.
- **Semantic Quote Overlap Accuracy (Against Gold Evidence Span $S_{\text{gold}}$):**
  Using character-level Intersection-over-Union ($\text{IoU}_{\text{char}}$) between the predicted span $[\text{start}_k, \text{end}_k]$ and the blinded annotator's highlighted evidence sentence(s):
  $$\text{IoU}_{\text{char}}(\hat{S}, S_{\text{gold}}) = \frac{|\hat{S} \cap S_{\text{gold}}|}{|\hat{S} \cup S_{\text{gold}}|}, \qquad \text{Span Accuracy} = \frac{1}{M} \sum_{k=1}^{M} \mathbb{I}\left(\text{IoU}_{\text{char}}(\hat{S}_k, S_{\text{gold},k}) \ge 0.80\right)$$
  Plus **Citation Clinical Relevance Precision** (human-judged fraction of displayed quotes that actually support the extracted action without misquoting negation).

#### 4. Thai vs. English Stratified Performance *(Mandatory Non-Pooling Rule)*
Every Stage 1 and Stage 2 metric must be reported as **three separate rows**—never averaged into one headline score:
1. **Stratum EN:** Pure English radiology prose (e.g., `MIMIC-IV-Note`, `RadGraph-XL`).
2. **Stratum TH-EN:** Thai-English code-switched reports typical of Thai practice (e.g., English anatomical/imaging terms mixed with Thai clinical context/instructions).
3. **Stratum TH:** Pure Thai-language radiology notes and follow-up directives.
- **Reporting Rule:** Passing thresholds must be achieved independently on **Stratum TH-EN** and **Stratum TH** before progressing; high `Stratum EN` performance cannot compensate for lower Thai accuracy.

#### 5. Abstention Rate & Abstention Appropriateness
Let $N_{\text{abstained}}$ be the number of reports routed automatically to `Needs Manual Review` (due to missing/invalid character offsets, schema violation, contradictory negation/recommendation cues, or confidence below threshold).
- **Overall Abstention Rate:**
  $$\text{Abstention Rate} = \frac{N_{\text{abstained}}}{N_{\text{total}}}$$
- **Safe Abstention Precision** *(share of abstentions that occurred on genuinely ambiguous, corrupted, contradictory, or hard edge-case reports $H_{\text{ambig}}$)*:
  $$\text{Safe Abstention Precision} = \frac{|A \cap H_{\text{ambig}}|}{|A|}$$
- **False Abstention Rate** *(share of clear, unambiguous explicit recommendations $C_{\text{clear}}$ where the pipeline unnecessarily abstained, creating avoidable manual triage)*:
  $$\text{False Abstention Rate} = \frac{|A \cap C_{\text{clear}}|}{|C_{\text{clear}}|}$$
  *Clinical Safety Principle:* When uncertain, abstaining (`Needs Manual Review`) is always preferred over hallucinating a clean "normal" suppression; however, excessive false abstentions degrade workflow value.

#### 6. Human Correction Rate
Measured during blinded expert review (Stage 2), usability testing (Stage 3), silent audit (Stage 4), or pilot (Stage 5):
$$\text{Human Correction Rate} = \frac{N_{\text{cases where clinician/coordinator modifies extracted tier, action, timeframe, or dismisses extraction as erroneous}}}{N_{\text{total AI-surfaced cases reviewed}}}$$

---

### 1.2 Tier 2 — Workflow Performance

1. **Median Case Review Time (seconds):**
   $$T_{\text{review, median}} = \text{Median}\left(t_{\text{action\_logged}} - t_{\text{ticket\_opened}}\right)$$
   Measured per surfaced case in seconds, stratified by Tier 1 (urgent) vs. Tier 2 (surveillance) and abstained (`Needs Manual Review`) vs. grounded tickets.

2. **Time to Locate Outstanding / Overdue Cases vs. Baseline Log/Excel Search:**
   Given a standardized batch (e.g., 150 simulated reports containing 18 pending/overdue cases) and an identical baseline spreadsheet/logbook representation:
   $$\Delta T_{\text{locate}} = T_{\text{baseline\_search}} - T_{\text{ClearLoop\_search}}, \qquad \text{Speedup Ratio} = \frac{T_{\text{baseline\_search}}}{T_{\text{ClearLoop\_search}}}$$
   Measured across standardized retrieval prompts (e.g., *"Identify all patients >30 days overdue for repeat chest CT without an active order"*).

3. **Number of Unresolved Cases Surfaced in Synthetic / Retrospective Batches:**
   - *Synthetic Batch (Stage 1/3):* $\text{Planted Gap Detection Rate} = \frac{N_{\text{planted unresolved cases surfaced}}}{N_{\text{total planted unresolved cases}}}$.
   - *Retrospective Hospital Audit (Stage 4):* Raw count $N_{\text{unresolved}}$ and audit rate $\frac{N_{\text{unresolved actionable cases lacking order/completion at } T_{\text{window}}}}{N_{\text{total eligible actionable reports audited}}}$, verified manually by hospital clinical auditors.

4. **Duplicate Case Detection Rate:**
   When a patient has multiple signed reports or amended addenda for the same finding inside an active follow-up window, let $D_{\text{gold}}$ be true duplicate/repeat episodes that should merge onto an existing open ticket rather than spawning duplicate follow-up tasks:
   $$\text{Duplicate Detection Rate} = \frac{TP_{\text{dup}}}{TP_{\text{dup}} + FN_{\text{dup}}}, \qquad \text{Duplicate False-Merge Rate} = \frac{FP_{\text{dup}}}{\text{Total distinct new episodes}}$$
   *(Note: False merges—suppressing a genuinely new abnormality as a duplicate—must remain near zero).*

5. **User Task Completion Rate & System Usability Scale (SUS):**
   $$\text{Task Completion Rate} = \frac{N_{\text{benchmark scenarios completed unassisted without critical workflow error}}}{N_{\text{total user-scenario attempts}}}$$
   Paired with the standardized 10-item **System Usability Scale (SUS, 0–100)** administered immediately after think-aloud usability sessions before any coaching.

---

### 1.3 Tier 3 — Potential Healthcare-System Impact *(Stage 5 Prospective Pilot Only)*

> **Strict Validity Restriction:** Tier 3 metrics **cannot** be measured or claimed in Stages 1–3. Stage 4 (retrospective silent mode) may establish a local hospital *baseline* only. Tier 3 impact claims require an IRB-approved Stage 5 prospective pilot with a pre-specified comparator (pre-post or matched control clinic).

1. **Follow-Up Completion Rate ($W \in \{30, 90\}$ days):**
   $$\text{Completion Rate}_W = \frac{N_{\text{eligible actionable cases with verified test/referral completion or documented clinical dismissal within } W \text{ days of report sign-off}}}{N_{\text{total eligible actionable cases}}}$$

2. **Median Time from Signed Report to Completed Follow-Up (days):**
   $$T_{\text{closure, median}} = \text{Median}\left(t_{\text{confirmatory exam completed}} - t_{\text{report signed}}\right)$$
   Tracked alongside intermediate workflow latency $T_{\text{order, median}} = \text{Median}\left(t_{\text{follow-up order placed}} - t_{\text{report signed}}\right)$.

3. **Number & Rate of Actionable Cases Lost to Follow-Up (LTFU):**
   $$N_{\text{LTFU}} = \text{Count of eligible actionable cases with no completed exam, no active future scheduled appointment, and no documented clinical dismissal at } T_{\text{due}} + 30\text{d}$$
   $$\text{LTFU Rate} = \frac{N_{\text{LTFU}}}{N_{\text{total eligible actionable cases}}}$$

### Claim Boundary Summary Table

| Evidence Stage | What We **Can** Legitimately Claim | What We **Cannot** Claim |
|---|---|---|
| **Stages 1–2** *(Synthetic + Open + Blinded Annotation)* | Extraction precision/recall by language stratum, span grounding integrity, abstention behavior, inter-rater agreement. | Real-world hospital accuracy on unseen shorthand, nurse time savings, or clinical outcome improvements. |
| **Stage 3** *(Synthetic UI Usability)* | Scenario pass rate, SUS score, lookup speedup vs. mock Excel, comprehension of provenance/abstention UI. | Hospital adoption under real clinic load, IT/DPO approval, or reduced patient LTFU. |
| **Stage 4** *(Retrospective Silent Audit — IRB/Director Approved)* | Local hospital baseline LTFU gap, real-world Thai shorthand recall, simulated daily triage volume & noise ratio. | Causal improvement in patient follow-up rates or faster clinical care. |
| **Stage 5** *(Prospective Pilot — IRB/Governance Approved)* | Pilot-site follow-up completion lift, time-to-order/completion delta, sustained staff usage, safety event profile. | Nationwide generalizability or diagnostic efficacy outside Use Case A. |

---

## 2. Staged 5-Step Evaluation Protocol & Measurable Go / No-Go Criteria

Progression from one stage to the next is strictly gated. **Failing any mandatory Go/No-Go criterion halts advancement** until resolved or triggers the corresponding pivot rule in Section 3.

### Stage 1: Synthetic & Open-Benchmark Technical Testing
- **Purpose:** Verify pipeline correctness, bilingual Thai/English extraction, deterministic span verification, and resistance to false alarms before involving external clinicians.
- **Test Corpus Composition (Zero Real Patient PHI):**
  1. **English Benchmark Subset:** Stratified samples from `MIMIC-IV-Note`, `RadGraph-XL`, and `Open-i` covering explicit nodules, hedged recommendations, prior-stability comparisons (`stable since 2023` vs. `new 7 mm`), and normal exams.
  2. **Bilingual Thai/English Synthetic Corpus (`ClearLoop-TH-Synth`, $\ge 200$ cases):** Explicitly stratified into `Stratum TH-EN` and `Stratum TH`, systematically testing:
     - Buried recommendations inside `Findings` (absent from `Impression`).
     - Complex double negations and uncertainty (*"no definite mass, cannot exclude early lesion"*, *"อาจเป็น... แนะนำติดตาม"*).
     - Longitudinal prior-stability suppression vs. new/growing lesion escalation.
     - **Adversarial No-Recommendation Controls ($\ge 25\%$ of corpus):** Normal check-up CXRs, explicit *"no follow-up required"* notes, healed granulomas, and boilerplate text containing time words (*"cough for 3 months, CXR normal"*) designed to trick naive regex into false follow-up tickets.
- **Stage 1 Go / No-Go Criteria (Must Pass on `Stratum EN`, `Stratum TH-EN`, and `Stratum TH` Separately):**
  - Finding Extraction $\text{Recall}_f \ge 95\%$ ($\text{FNR}_f \le 5\%$).
  - Follow-Up Recommendation $\text{Recall}_{rec} \ge 95\%$ and $\text{Precision}_{rec} \ge 85\%$.
  - Deterministic Substring Match Rate $= 100\%$ on surfaced UI outputs; Gold Span $\text{IoU}_{\text{char}} \ge 0.80$ on $\ge 95\%$ of matched cases; Clinical Quote Relevance $\ge 99\%$.
  - Adversarial No-Recommendation False-Positive Rate $\le 5\%$.
  - False Abstention Rate $\le 5\%$ on unambiguous explicit recommendations; Safe Abstention Precision $\ge 80\%$ on corrupted/ambiguous stress cases.
  - Strict JSON Schema Validity $= 100\%$ (zero unparsed crashes).

### Stage 2: Blinded Expert Annotation & Inter-Rater Agreement
- **Purpose:** Eliminate author bias in synthetic/de-identified test labels by evaluating the pipeline against independent, blinded Thai clinical judgment.
- **Protocol:**
  1. Recruit **$\ge 2$ independent Thai physicians/radiologists** (not involved in writing extraction prompts) to label a held-out evaluation set ($\ge 120$ bilingual Thai/English & Thai synthetic or ethically cleared educational cases, blinded to model predictions and to each other's labels).
  2. Annotate: *(a)* presence of actionable finding, *(b)* presence of explicit follow-up recommendation + modality + timeframe bucket, *(c)* urgency tier (`Tier 1 / Tier 2 / Tier 3 / None`), and *(d)* exact supporting quote span.
  3. Disagreements resolved by a third senior physician/radiologist adjudicator to form the locked Gold Set.
- **Stage 2 Go / No-Go Criteria:**
  - Inter-rater agreement between blinded annotators: Cohen's $\kappa \ge 0.80$ on follow-up necessity and urgency tier (if $\kappa < 0.70$, first clarify annotation guidelines and report report-ambiguity rate transparently).
  - Pipeline vs. adjudicated Gold Set (**reported separately for `Stratum TH-EN` and `Stratum TH`**):
    - Recommendation $\text{Recall}_{rec} \ge 93\%$ (and $\ge 95\%$ for Tier 1 urgent findings).
    - Recommendation $\text{Precision}_{rec} \ge 85\%$.
    - Span $\text{IoU}_{\text{char}} \ge 0.80$ accuracy $\ge 95\%$ and Clinical Citation Precision $\ge 99\%$.
    - Simulated Human Correction Rate on surfaced cases $\le 15\%$.

### Stage 3: Think-Aloud Usability Testing on Synthetic UI
- **Purpose:** Validate comprehension, trust in verbatim quotes/abstentions, triage speed, and workflow fit with representative Thai hospital staff (role selected based on Phase 6 interview ownership findings, rather than assuming a universal nurse coordinator).
- **Protocol:**
  1. Recruit **5–8 representative target users** matching the empirically discovered follow-up owner role(s) (e.g., Referral/Quality Nurses, Clinic Nurses, Ordering Physicians, or Radiology Quality Staff).
  2. Conduct individual **30–45 minute think-aloud sessions** using **100% synthetic bilingual scenarios** across 6 standardized tasks:
     - *(T1)* Morning batch triage of 15 mixed Tier 1/2/3 cases.
     - *(T2)* Inspecting an abstained (`Needs Manual Review`) report and resolving it from the highlighted source text.
     - *(T3)* Resolving a duplicate repeat-scan notification.
     - *(T4)* Locating all >30-day overdue pulmonary nodule cases vs. searching a mock Excel/logbook baseline (order randomized across participants to prevent learning bias).
     - *(T5)* Reconciling an external order CSV and performing 1-click loop closure with reason code.
     - *(T6)* Generating/verifying consent gating on a patient reminder slip.
- **Stage 3 Go / No-Go Criteria:**
  - Unassisted Task Completion Rate $\ge 85\%$ across all scenarios, with **zero critical safety errors** (e.g., mistaking an abstained case for "cleared" or ignoring a verbatim mismatch warning).
  - Median Case Review Time $\le 45\text{ seconds/case}$ (extrapolated simulated daily queue $\le 15\text{ minutes}$).
  - Overdue Case Lookup Speedup $\ge 3\times$ faster than baseline mock Excel/log search.
  - Duplicate Detection Comprehension: $\ge 90\%$ of users correctly merge/handle planted duplicate tickets without creating redundant work.
  - System Usability Scale (SUS) median score $\ge 72$ (no individual participant below $55$ due to unrecoverable UI confusion).

### Stage 4: Retrospective Silent-Mode Testing *(Strictly Conditional)*
- **Mandatory Pre-Conditions (Hard Legal & Governance Gates):**
  - Formal **Hospital IRB / Ethics Committee approval**.
  - Written **Hospital Director & Data Protection Officer (DPO)** authorization.
  - Deployment strictly **on-premise inside the hospital network or an approved Thai-region VPC** complying with **PDPA B.E. 2562 (Sections 26/28)** and **NCSA Cybersecurity Act B.E. 2562 (Section 49 CII)**.
  - **Zero patient contact, zero live clinical alerts, and zero HIS write access** (read-only historical export of 6–12 months of signed radiology reports + follow-up order/visit logs).
- **Protocol:** Run `ClearLoop` silently over historical batches (`>= 500` consecutive signed reports or all abnormal/flagged scans from the period). Hospital clinical auditors manually verify a stratified sample (all surfaced unresolved cases + random negative sample) to measure real-world shorthand generalization and local baseline LTFU.
- **Stage 4 Go / No-Go Criteria:**
  - **Zero PDPA / Security Incidents:** $0$ unauthorized PHI egress events; $100\%$ pseudonymization integrity.
  - **Real-World Thai Shorthand Recall:** $\text{Recall}_{rec} \ge 92\%$ ($\ge 95\%$ for Tier 1 urgent mass/TB recommendations) on audited real-world reports.
  - **Manageable Daily Queue Volume:** Tier 3 suppression + precision keeps simulated active queue at $\le 20\text{ minutes/day}$ for the designated owner role.
  - **Abstention & Correction Bounds:** Overall Abstention Rate $\le 12\%$; Human Correction Rate $\le 15\%$.
  - **Proven Local Clinical Need (Anti-Null-Problem Gate):** Audited baseline confirms meaningful unresolved follow-up loss (e.g., baseline 90-day LTFU $\ge 10\%$ or $\ge 15$ actionable unresolved cases per 6 months) justifying prospective intervention.

### Stage 5: Prospective Clinical Pilot *(Strictly Conditional)*
- **Mandatory Pre-Conditions (Hard Legal, Regulatory & Governance Gates):**
  - Executed **Hospital Pilot MOU / Research Agreement** + Prospective IRB approval.
  - Formal **Thai FDA SaMD classification review / pre-submission consultation** (Medical Device Act B.E. 2551 & Amendment No. 2 B.E. 2562—explicitly **not** assuming automatic exemption solely because DICOM pixels are absent, even with strictly text-based administrative tracking, mandatory verbatim provenance, human verification, and zero autonomous diagnosis/ordering).
  - DPO sign-off on patient consent & minimum-necessary outreach workflow (if patient/VHV reminders are included).
  - Signed **Clinical Governance SOP** naming the accountable queue owner, escalation SLAs, fallback manual review rule for abstained cases, and weekly physician exception review.
- **Protocol:** 60–90 day controlled prospective deployment in 1–2 hospital clinics/units using daily/periodic read-only CSV/HL7 drops, measured against the Stage 4 hospital retrospective baseline (or concurrent non-intervention unit).
- **Stage 5 Go / No-Go Criteria (Pilot Success Definition):**
  - **Operational Adoption:** Designated owner logs active queue triage on $\ge 80\%$ of clinical workdays; median daily triage $\le 20\text{ minutes/day}$; Human Correction Rate $\le 10\%$.
  - **Follow-Up Completion Lift (Tier 3 Pilot Site Only):** Statistically and clinically meaningful improvement over Stage 4 site baseline—targeting $\ge 25\%$ relative reduction in 30/90-day LTFU rate (or achieving $\ge 85\%$ 30-day Tier 1 / $\ge 80\%$ 90-day Tier 2 closure, calibrated to baseline).
  - **Time-to-Completion Reduction:** Reduction in median days from signed report to ordered/completed follow-up compared to Stage 4 site baseline.
  - **Zero Harm & Zero PDPA Breaches:** $0$ unconsented patient/VHV outreach events and $0$ adverse clinical safety events attributable to tool misrouting or silent suppression.

---

## 3. Quantitative Failure Thresholds & Pivot Triggers

To prevent sunk-cost bias, the team commits to executing the specific corrective action below whenever a quantitative trigger trips at any stage.

| Trigger Category | Exact Quantitative Failure Signal | Stage Observed | Mandatory Action / Pivot Decision |
|---|---|---|---|
| **1. Pause AI Extraction** *(Safety / Grounding Failure)* | - Thai/code-switched $\text{Recall}_{rec} < 90\%$ ($\text{FNR}_{rec} > 10\%$)<br>- Deterministic substring validity $< 99\%$ or semantic quote $\text{IoU}_{\text{char}} \ge 0.80$ drops $< 90\%$<br>- Adversarial No-Recommendation FP rate $> 10\%$<br>- Abstention Rate $> 20\%$ or Human Correction Rate $> 25\%$ | Stage 1, 2, or 4 | **Immediately freeze automated AI extraction surfacing.** Do not deploy to clinicians. Switch to error analysis: expand Thai shorthand training/prompt examples, tighten Stage-1 high-recall fallback, or limit extraction strictly to high-precision explicit timeframe patterns while reverting ambiguous reports to manual triage. |
| **2. Redesign Workflow / UI** *(Usability / Fatigue Failure)* | - Task Completion Rate $< 75\%$ or SUS $< 65$<br>- Median Case Review Time $> 90\text{ sec/case}$ or Daily Queue $> 25\text{ min/day}$<br>- Duplicate Detection Rate $< 80\%$ causing $> 15\%$ duplicate tickets<br>- Pilot coordinator active-day usage $< 60\%$ after Week 2 | Stage 3, 4, or 5 | **Halt rollout and redesign the operational UX.** Diagnose whether bottlenecks stem from noisy Tier-2/3 boundaries, slow order-reconciliation matching, confusing abstention queues, or excessive click counts—and re-test in Stage 3 before any clinical continuation. |
| **3. Wrong Owner / Wrong Problem / Stop** *(Structural Invalidation)* | - **Wrong Owner:** $\ge 4$ of $5$ interviewed hospitals reject nurse-coordinator ownership *and* reveal no designated role willing to operate an external follow-up queue (or leadership mandates GP-only HIS inbox routing)<br>- **Null Problem:** Stage 4 audit shows baseline 90-day LTFU is already $< 5\%–10\%$ across $\ge 500$ reports<br>- **Hard Data Block:** Hospital IT/DPO blocks even local on-prem read-only CSV/HL7 exports | Discovery (Kit) or Stage 4 | **Stop building the current nurse-dashboard configuration.** Either **(a)** pivot the queue owner to the empirically verified owner discovered in interviews (e.g., Radiology Quality Desk / Clinic Medical Records Secretary / PACS-RIS vendor integration), or **(b)** pivot away from Use Case A entirely if baseline follow-up is already reliably closed or exports are legally blocked. |

---

## 4. Validation Audit Checklist (Pre-Submission & Pre-Pilot)

Before presenting any validation claim externally (e.g., hackathon judges, faculty advisors, or hospital directors), verify all five items:
1. `[ ]` Every reported metric states exact sample size $N$, dataset source, and **separates `Stratum EN`, `Stratum TH-EN`, and `Stratum TH`**.
2. `[ ]` Zero synthetic or usability results are framed as clinical outcome improvements.
3. `[ ]` Abstention rates and human correction rates are reported alongside precision/recall (no cherry-picked "happy-path only" accuracy).
4. `[ ]` Stage 4/5 milestones explicitly note required IRB, Hospital Director, DPO, and formal Thai FDA SaMD classification / governance gates rather than claiming automatic exemption or implying unapproved clinical deployment.
5. `[ ]` Any triggered failure threshold from Section 3 is disclosed transparently alongside the resulting pivot.
