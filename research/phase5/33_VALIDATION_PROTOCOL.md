# Phase 5 Validation Protocol, Stakeholder Economics & Market Alternatives (`SafeStep`)

**Document:** `research/phase5/33_VALIDATION_PROTOCOL.md`  
**Role:** P5-3 (Validation, Stakeholder Economics & Alternatives Analyst)  
**Target Project:** `SafeStep` (`Opp C5` — Vernacular Home Fall-Hazard Vision AI & Subsidy/Micro-Fix Copilot, Harvard HSIL Hackathon 2027)  
**Epistemic Standard:** Zero fabricated interviews, zero invented willingness-to-pay (WTP), and strict separation between pre-hackathon prototype validation and multi-month clinical efficacy trials.  

> **Tagging Legend:**  
> - `[Verified Fact]` — Observed in peer-reviewed studies, official Thai government/retail documentation, live product websites, or exact binomial calculations.  
> - `[Assumption]` — Unverified behavioral, operational, or commercial hypothesis requiring empirical testing.  
> - `[Recommendation]` — Revised engineering, validation, or go-to-market protocol decision for Phase 5.

---

## PART A (Prompt Section 4) — Challenging Phase 4 Thresholds & Redesigning the Validation Protocol

### 1. Statistical & Practical Critique of Phase 4 Thresholds

In Phase 4 ([`28_TOP_TWO_VALIDATION_PLAN.md`](file:///c:/Users/annon/Desktop/CareFlow/research/phase4/28_TOP_TWO_VALIDATION_PLAN.md)), three primary GO/PIVOT gates were proposed for a 14-day student sprint:
1. `≥85%` PT/OT concordance on top-3 environmental hazards across `15–20` real homes (with `<70%` triggering abandon/pivot).
2. `100%` compliance separating Tier-1 DIY micro-fixes from Tier-2 technician-verified structural hardware.
3. `≥50%` 14-day household micro-fix action rate (`n = 8–10` audited homes) and `≥2` `Khet`/`อบต.` offices confirming packet friction reduction OR `≥40%` urban caregiver WTP.

While directionally sensible as an early sanity check, rigorous statistical and clinical inspection exposes **five critical flaws** in how those Phase 4 thresholds were framed:

#### 1.1 Exact Binomial Confidence Intervals Reveal Severe Sample-Size Instability
Using exact **Clopper-Pearson binomial 95% confidence intervals** (`[Verified Fact]`, computed directly from the exact Beta quantiles of the binomial distribution):

| Phase 4 Metric / Hypothetical Outcome | Sample (`k / n`) | Point Estimate | Exact 95% Clopper-Pearson CI | Practical Interpretation |
| :--- | :---: | :---: | :---: | :--- |
| Phase 4 GO target (`85%` concordance) | `17 / 20` | `85.0%` | **`62.1% – 96.8%`** | A true underlying accuracy of `63%` (worse than the `<70%` ABANDON trigger!) passes `17/20` by chance. |
| Phase 4 ABANDON trigger (`<70%`) | `14 / 20` | `70.0%` | **`45.7% – 88.1%`** | Massive **`26.0` percentage-point overlap** (`62.1%–88.1%`) between the GO (`17/20`) and ABANDON (`14/20`) intervals. |
| Smaller home sample (`n = 15`) | `13 / 15` | `86.7%` | **`59.5% – 98.3%`** | Compatible with true concordance below `60%`. |
| "Perfect" Tier-1/Tier-2 safety (`100%`) | `20 / 20` | `100.0%` | **`83.2% – 100.0%`** | **Rule of 3:** $3 / 20 = 15.0\%$ (exact $1 - 0.05^{1/20} = 13.9\%$). Zero observed errors in 20 homes still permits up to a **`~14%–15%` true unsafe recommendation rate**. |
| Phase 4 `50%` 14-day micro-fix rate | `5 / 10` | `50.0%` | **`18.7% – 81.3%`** | Spans from severe failure (`<20%` trigger) to strong adoption (`81%`); practically uninformative for go/no-go. |
| Phase 4 `40%` caregiver WTP intent | `4 / 10` | `40.0%` | **`12.2% – 73.8%`** | Indistinguishable from `<20%` disinterest. |
| **Redesigned Hazard-Instance Unit (`n = 100`)** | `85 / 100` | `85.0%` | **`76.5% – 91.4%`** | Substantially tighter precision, and `100/100` shrinks the Rule-of-3 upper failure bound from `15%` to **`3.0%`** (`96.4%–100.0%`). |

*Note on Clustering:* Treating individual hazards (`n ≈ 80–120`) inside `20–25` rooms as independent Bernoulli trials narrows nominal CIs, but hazards within the same dim bathroom share lighting/camera artifacts (`intra-cluster correlation`). Therefore, Tier 1 must report **both** hazard-level sensitivity/FPR **and** room-cluster-adjusted (bootstrap) confidence intervals `[Recommendation]`.

#### 1.2 Home-Level `%` Concordance Conceals Hazard-Level False Negative Rates (FNR)
Scoring whether the AI matches "top-3 hazards at the home level" obscures asymmetric clinical severity:
* Suppose a Thai bathroom has **4 real hazards**: (1) glossy wet floor with zero drainage separation, (2) an unmarked `8 cm` wet curb drop (`Critical`), (3) loose bathmat (`Moderate`), and (4) clutter/slippers (`Low`).
* If a Vision-AI prototype flags the slippers, mat, and dim mirror—while **missing the `8 cm` curb drop**—a home-level "2-of-3 match" or vague top-3 score looks acceptable (`67%`), even though **Sensitivity on Critical Fall Hazards is low and False Negative Rate (FNR) is dangerous** `[Recommendation]`.
* Conversely, in a room with only 1 true hazard, forcing a "top-3" output incentivizes **hallucinated False Positives (FPR)**, eroding caregiver trust and triggering alarm fatigue.

#### 1.3 Raw `%` Agreement with 2–3 PT/OTs Ignores Chance Agreement & Severity Weighting
* Raw `%` agreement between a VLM and 2–3 PT/OTs conflates true clinical discernment with **base-rate chance agreement**: if nearly every Thai wet bathroom lacks a grab bar (`~80%–90%` prevalence), a naive rule that always flags "missing grab bar" scores high raw `%` agreement without visual understanding `[Assumption / Methodological Fact]`.
* Furthermore, misclassifying a `High/Structural` hazard as `Low` is far worse than confusing `Low` vs. `Moderate`.
* **Required Fix:** Use **Weighted Cohen's Kappa ($\kappa_w$)** (quadratic or linear weights across ordinal severity tiers) for pairwise AI-vs-PT/OT and PT-vs-OT agreement, and **Fleiss' Kappa ($\kappa$)** across 3+ PT/OT reviewers on hazard presence/category `[Recommendation]`.

#### 1.4 Convenience Urban Student Sampling Fails External Validity for Thai Fall Epidemiology
Phase 4's primary epidemiological rationale relies on:
* **Pantong et al. (2024)** (`n = 12,130`, Southern Thailand subdistrict hospitals; `12.1%` falls, with **outdoor toilets** as an independent predictor and qualitative misconceptions among elders) `[Verified Fact]` ([DOI: 10.1111/jan.15945](https://doi.org/10.1111/jan.15945)).
* **Thiamwong et al. / Thai-FRAT (2008)** (`PMID: 19133516`), which identified **"Thai-style house" (`บ้านยกพื้นสูง >= 1.5 m` / steep stairs)** as one of 6 core predictors `[Verified Fact]` ([PubMed](https://pubmed.ncbi.nlm.nih.gov/19133516/)).
* **Chindapol & Arkarapotiwong (2023)** (Chiang Mai University), documenting that rural/regional Thai vernacular houses and body/living habits differ sharply from Western universal design templates `[Verified Fact]` ([ThaiJO](https://www.thaijo.org/index.php/KJSS/article/view/261070)).
* **Aclan, George, & Laver (2023)** (*JMIR Aging*, `PMID: 37883134`), validating an 89-item digital home self-assessment tool against gold-standard OT home visits, specifically finding **lower concordance in toilets, bathrooms, and backyards**—the exact spaces where Thai falls concentrate `[Verified Fact]` ([JMIR Aging](https://aging.jmir.org/2023/1/e49500)).

If a student team tests `15–20` homes drawn only from Bangkok condos, dorms, and modern townhouses, the sample systematically excludes **rural elevated wooden stairs, detached outdoor toilets, squat toilets (`ส้วมซึม`), porous/rotting timber walls, and `<5,000 THB/mo` homes (`64.2%` of Thai elders)**—invalidating any claim of "vernacular Thai" validation `[Recommendation]`.

#### 1.5 Structural Safety (`100%` Tier-1/Tier-2) Cannot Be Proven by Sampling Alone
A VLM prompt can occasionally hallucinate or blur Tier-1 vs. Tier-2 advice even if `20/20` test photos happen to pass. **Safety boundaries must be enforced deterministically in software architecture (code-level guardrails), not hoped for via stochastic VLM sampling** `[Recommendation]`.

---

### 2. Redesigned Realistic 4-Tier Student Validation Protocol

To ensure total statistical honesty and hackathon realism, `SafeStep` validation is split into **four strictly separated tiers**. **Tiers 1–3 are executable within a 2-week student validation window**; **Tier 4 is explicitly Post-Hackathon scope** `[Recommendation]`.

| Tier | Scope & Timing | Unit of Analysis & Sample | Primary Metrics & Guardrails | What It Proves vs. Cannot Prove |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 1: Technical Prototype Validation** | Pre-hackathon (`Days 1–7`) | **Individual hazard instances** (`n = 80–120` annotated hazards) across **`20–25` stratified Thai room archetypes** (urban tiled bathrooms, squat/wet bathrooms, outdoor detached toilets, elevated wooden stairs, dim bedrooms) | - Hazard-level **Sensitivity (Recall)** & **FNR** (esp. Critical wet-floor/step/lighting hazards)<br>- **False Positive Rate (FPR)** / hallucination count per room<br>- **Ablation:** Deterministic Rule Engine + VLM vs. Raw VLM error reduction<br>- Cluster-bootstrapped 95% CIs | **Proves:** Technical feasibility and error profile on diverse Thai room lighting/geometry.<br>**Does NOT prove:** Clinical fall reduction or PT/OT equivalency. |
| **Tier 2: Expert Safety Validation** | Pre-hackathon (`Days 5–10`) | **`2–3` licensed Thai PT/OTs** reviewing: (a) complete deterministic Tier-1/Tier-2 rule table, and (b) **adversarial / worst-case failure images** (glare, low light, hollow AAC/wood walls, squat toilets) | - **0 unsafe structural recommendations** verified by **code-level architecture** (Tier-2 items locked to "Technician Inspection Required" regardless of VLM confidence)<br>- **Weighted Cohen's Kappa ($\kappa_w$)** on ordinal severity tiers<br>- **Fleiss' Kappa ($\kappa$)** across PT/OT raters | **Proves:** Deterministic safety guardrails and clinician alignment on hazard severity.<br>**Does NOT prove:** Wall load-bearing safety from photos or real-world clinical efficacy. |
| **Tier 3: User Desirability & Comprehension Validation** | Pre-hackathon (`Days 7–14`) | **`n = 10–12` adult-child caregivers & elders (`60+`)** (mixed urban/suburban + at least `3–4` provincial/older-home families) using **non-leading task walkthroughs** | - **Task comprehension** vs. paper `Thai-FRAT` / Blue Book / CDC STEADI checklist (can user identify #1 hazard & explain why NOT to DIY-drill?)<br>- **Trust / scam perception** (LINE vs. web)<br>- **Behavioral intent signal** (e.g., clicking into exact `<500 THB` micro-fix shopping spec or saving DOP checklist, *not* leading WTP questions) | **Proves:** Understandability, visual clarity, and trust vs. static paper forms.<br>**Does NOT prove:** 30-day retention, paid conversion, or actual fall reduction. |
| **Tier 4: Real-World Intervention Validation** | **Explicitly Post-Hackathon** (`3–12 months`, IRB + MoU) | Longitudinal cohort (`N ≥ 150–300+` households across Bangkok `Khet` + rural `รพ.สต.`/`อบต.`) | - **Actual fall incidence** & Fear of Falling (`FES-I`) at 6–12 mo<br>- **Verified physical completion** of Tier-1 & contractor-installed Tier-2 modifications<br>- **MSDHS/DOP (`up to 60,000 THB` FY2570, per `30`) approval & disbursement rate/days**<br>- Unit economics & paid clinic/insurer conversion | **Only Tier 4 can prove clinical effectiveness, grant conversion, or commercial ROI.** Must **never** be claimed from a 2-week student convenience sample. |

#### Detailed Execution Rules for Tiers 1–3 `[Recommendation]`
1. **Stratified Room Benchmark (No Urban-Only Convenience Bias):** Of the `20–25` room-archetype test sets, require at least:
   * `6` urban/suburban tiled wet bathrooms (with threshold lips or glass/curtain dividers)
   * `5` vernacular rural/older Thai features (elevated wooden steps, detached/outdoor toilet entrances, squat-to-sit transitions)
   * `5` dim nighttime bedroom-to-bathroom corridors (tested under actual evening lighting, not midday flash)
   * `4–9` cluttered living/kitchen walkways and stairs (`zero faces, zero GPS EXIF, zero national IDs`).
   * *Source ethically:* Consented photos from team members' extended provincial family homes, community senior centers, or publicly licensed Thai real-estate/housing imagery labeled blindly by Thai PT/OTs—clearly separating real consented homes from any benchmark stock images.
2. **Mandatory Ablation Benchmark (Proving AI + Guardrails Value):** Score **Raw VLM zero-shot** vs. **SafeStep Hybrid (Guided 4-angle prompt + Vietnamese/Thai-context rule table + deterministic Tier-1/Tier-2 classifier)** on the exact same `80–120` hazard instances. This directly answers HSIL Q&A scrutiny on *why* SafeStep is safer and more accurate than pasting a photo into raw ChatGPT/Gemini.
3. **Non-Leading Tier 3 Comprehension Protocol:** Never ask *"Would you use/pay for this app?"* Instead, present a side-by-side blinded test of **(A) Paper `Thai-FRAT` / STEADI checklist** vs. **(B) SafeStep annotated photo report**, and ask:
   * *"Looking at this bathroom report, what are the top two things you are allowed to fix yourself this weekend, and what are you NOT allowed to install yourself—and why?"*
   * *"If your parent lives in this house, what would make them refuse this change?"*
   * *"Where would you look next if you wanted to buy the non-slip mat or apply for support?"*

---

## PART B (Prompt Section 5) — Testing Actual Users, Beneficiaries, Payers & Approvers

A pervasive healthcare venture failure mode is assuming **User = Beneficiary = Payer = Approver**. In Thai elderly home modification, **all four roles are frequently split across different people or institutions** `[Verified Fact / Assumption]`.

### 1. Six-Stakeholder Role, Economic & Authority Matrix

| Stakeholder | **Who Uses** (Operates Tool) | **Who Benefits** (Outcome) | **Who Pays** (Cash / Budget) | **Who Approves Intervention** (Veto Power) | Key Friction & Validation Test Needed |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Older Adults (`60+`)** | **Low direct operation** (unless tech-literate urban `60–69`; digital exclusion & presbyopia limit solo capture) `[Verified Fact]` | **Primary Beneficiary** (fewer falls, hip fractures, & Fear of Falling; preserved ADL independence) `[Verified Fact]` | **Rarely pays** for software (`64.2%` earn `<5,000 THB/mo` in low-SES cohorts; `14.29M` elders overall) `[Verified Fact]` | **ULTIMATE VETO POWER** over any home alteration—especially as legal homeowner or respected parent in filial hierarchy `[Assumption / Cultural Reality]` | **Stigma & Denial:** `Pantong 2024` documented elder misconceptions about fall risk; AARP/home-mod literature shows grab bars signal "frailty/disability" `[Verified Fact]`. |
| **2. Adult Children & Caregivers** | **Primary End-User** (photographs rooms via smartphone/LINE during visits; reviews prioritized fix list) `[Recommendation]` | **Secondary Beneficiary** (reduced caregiver anxiety, fewer emergency hospital trips & lost workdays) `[Assumption]` | **Primary Private Micro-Fix Payer** (`<300–1,500 THB` mats, nightlights, tape; potentially `390 THB` HomePro install); **software WTP `[Assumption]`** | **Co-Approver / Initiator Only** — cannot drill walls or discard parent's rugs without elder parent's consent (or landlord consent if renting) `[Assumption]` | Must test whether filial guilt/convenience creates real purchase behavior or only passive "save for later" clicks. |
| **3. Physical & Occupational Therapists (PT/OT)** | **Secondary Clinical Reviewer** (uses triage output or pre-visit photo packet to prioritize scarce home-visit time) `[Verified Fact: Mahidol tele-mod]` | **Workflow Beneficiary** (arrives at home visit with pre-mapped dimensions/hazards, or screens discharged patients remotely) `[Assumption]` | **Does NOT pay out-of-pocket**; hospital rehab department or university clinic only adopts if reimbursed or workload-neutral `[Assumption]` | **Clinical Authority** (sets safe grab-bar height/placement & mobility-aid prescriptions) — **zero authority** over family budget or landlord walls | `Kao-ngampanich & Puttason 2022` proved Mahidol PTs already improvised online photo checklists during COVID-19 `[Verified Fact]`. |
| **4. Local Gov Officers (`Khet` / `อบต.` / `พมจ.`)** | **Intake Officer / LAO Care Manager (`CM`) / VHV (`อสม.`)** capturing or reviewing hazard photos for subsidies `[Assumption]` | **Administrative Beneficiary** (faster verification, standardized photo documentation for DOP audits) `[Assumption]` | **Public Grant Funder (`up to 60,000 THB/house` DOP FY2570; `40,000 THB` DEP disability)** via MSDHS rules (`30`), *not* software SaaS without municipal procurement `[Verified Fact]` | **Subsidy Gatekeeper** (approves/rejects eligibility via mandatory on-site `ประชาคม` + `กองช่าง` inspection, low-income proof + **written homeowner consent** if elder is not titleholder) `[Verified Fact]` | **Unknown Bottleneck:** Annual local quota ceilings, budget freezes, and whether officers accept external pre-intake checklists remain **`[Unvalidated]`**. |
| **5. Home-Mod Contractors & Hardware Retailers** | **Lead Recipient / Fulfillment Partner** (receives pre-scoped room photo + Tier-2 hardware spec; **no tool use needed** for simple referral) `[Recommendation]` | **Commercial Beneficiary** (higher qualified conversion on grab bars, anti-slip tiles, bathroom remodels) `[Assumption]` | **Plausible Affiliate / Lead-Gen Payer** (e.g., HomePro HomeService `390 THB` grab-bar install / `699 THB` survey; SCG Eldercare consults) `[Assumption]` | **Technical Safety Approver** (certified technician inspects concrete vs. hollow AAC block vs. rotting wood before drilling) `[Verified Fact: HomePro guidance]` | **Margin Reality:** Retailers already sell `390–699 THB` install/survey directly (`homepro.co.th`); they only pay referral fees for *verified, ready-to-book* leads `[Assumption]`. |
| **6. Private Clinics & Insurers** | **Hospital Discharge / FLS Coordinator** (hands QR sheet to hip-fracture / orthopedic / geriatric OPD families) `[Recommendation]` | **Financial & Quality Beneficiary** (prevents costly post-fall readmissions, attracts sandwich-gen families via value-add perk) `[Assumption]` | **Highest-Margin B2B Payer Candidate** (health insurers or private orthopedic/FLS clinics bundling `SafeStep` as a patient safety perk) `[Assumption]` | **Distribution Gatekeeper** (controls whether staff can hand out QR codes to patients; requires PDPA/IT compliance) `[Verified Fact]` | **Unproven ROI:** Without Tier-4 fall-reduction RCTs, Thai insurers/clinics treat it as a **branding/retention perk**, not an actuarial cost-saver yet `[Assumption]`. |

---

### 2. Deep Analysis: The Elder Homeowner Veto & Cultural Barriers

Even when an adult child (`User`) wants to fix a slippery bathroom and can pay `1,000 THB` (`Payer`), **interventions stall at the `Approver` layer**:

1. **Legal & Intergenerational Homeowner Authority:**
   * In Thai multi-generational or aging-in-place households, the older parent typically holds the house title (`เจ้าบ้าน`) or commands filial deference (`กตัญญู`). Adult children who attempt to unilaterally discard worn floor mats, rearrange bedroom furniture, or drill bathroom tiles face sharp familial conflict `[Assumption]`.
   * Even under the public **MSDHS/DOP subsidy (`up to 60,000 THB` FY2570; previously `40,000 THB` at `dop.go.th/th/knowledge/1/2623`)**, if the elder is not the property owner (e.g., living in an adult child's house or renting), the government explicitly requires **>=1 year actual residence AND a signed consent letter from the legal property owner (`หนังสือยินยอมจากเจ้าของกรรมสิทธิ์`)** `[Verified Fact]`.
2. **Psychological Stigma & Misconceptions:**
   * `Pantong et al. (2024)` (`n = 12,130` + `50` interviews) documented widespread fall misconceptions among older Thais `[Verified Fact]`.
   * International adherence studies on **AARP HomeFit** and **CDC STEADI** similarly show that older adults perceive visible medicalized modifications (hospital-style grab bars, raised toilet seats) as **stigmatizing symbols of frailty and loss of autonomy**, driving refusal even when free or affordable `[Verified Fact]`.
3. **Design Implication for `SafeStep` (`[Recommendation]`):**
   * **Visual Empathy Over Scolding:** Showing the elder a clear bounding-box photo of *their own* dark threshold or wet floor step—framed around *"keeping you independent in your own home so you never have to move to a nursing ward"* rather than *"you are frail"*—directly targets elder buy-in.
   * **Non-Invasive Tier-1 First:** Starting with **zero-drilling, reversible, aesthetically neutral Tier-1 fixes** (warm motion-sensor nightlights, slim anti-slip strips/drainage tiles, tidy cable channels) avoids triggering homeowner/landlord veto.

---

### 3. Easiest Realistic First User Segment (Student-Feasible Beachhead)

| Dimension | Recommended First Beachhead Segment | Why It Beats Alternative First Segments |
| :--- | :--- | :--- |
| **Segment Definition** | **Urban & suburban Thai adult-child caregivers (`25–50 yrs`)** whose parents (`60+`) either **had a fall/near-miss in the past 12 months** or express **Fear of Falling** (`21%–35%` prevalence near Bangkok, `[Verified Fact]`) and live in parent-owned townhouses/single homes/condos. | Reached directly via student networks, university alumni/staff, and urban LINE communities in 14 days—without hospital IRB lockouts, HIS integration, or waiting for rural `อบต.` budget cycles `[Recommendation]`. |
| **First Action Scope** | **Tier-1 Non-Structural Micro-Fixes (`<500–1,500 THB`)** + **Visual Hazard Report** + **Optional HomePro/SCG/Technician Checklist** for Tier-2 bars. | Zero wall-drilling liability, zero landlord veto on non-permanent lighting/mats/tape, and immediate weekend actionability `[Recommendation]`. |
| **Epistemic Guardrail on Revenue** | **Commercial Willingness-to-Pay (WTP) remains `[Assumption]` until tested.** | Do **NOT** assume adult children will pay a standalone SaaS fee for a one-time home audit (most home audits are one-off events, unlike daily chronic disease tracking). Test **B2B2C retail kit margins / clinic-sponsored perks** rather than consumer subscriptions `[Recommendation]`. |
| **Equity Secondary Track** | **MSDHS/DOP (`up to 60,000 THB`) Pre-Intake Photo & Checklist Helper** validated concurrently with `2–3` `Khet`/`อบต.` officers and `2–3` provincial/low-income homes. | Preserves HSIL health-equity impact for qualifying `<5,000 THB/mo` elders (`64.2%`) without claiming automated subsidy submission or depending solely on slow `กองช่าง` disbursement for MVP validation `[Recommendation]`. |

---

## PART C — Market Alternatives & Buyer Implications (Verified via `search_web`)

A full, URL-verified comparison of Thai and international alternatives (`SCG Eldercare Solution`, `HomePro / Home Service`, `Thai-FRAT` / MOPH `Blue Book`, university PT/OT tele-modification programs, `CDC STEADI`, `AARP HomeFit`, `HomeFAST`, `Jukebox Health`, `SmartPeep`, `Kepler Vision`, `Kubo Care`, and peer-reviewed CV/VLM papers `Aclan et al. 2023`, `SafetyDetect 2024`, `HomeSafe-Bench 2026`) reveals **four decisive buyer and positioning implications** for `SafeStep`:

1. **Do NOT Compete Against HomePro/SCG on Installation (`[Verified Fact]`):** HomePro already sells certified grab-bar installation starting at **`~390 THB` (20–30 min, 180-day warranty)** and full elderly bathroom survey + 3D design at **`~699 THB` (redeemable toward renovation, 1-year warranty)** (`homepro.co.th`). `SafeStep` should act as the **pre-purchase visual triage & qualified lead funnel** feeding HomePro/SCG/municipal technicians—never a DIY wall-drilling competitor.
2. **Paper Checklists & Apps Have Proven Adherence/Bathroom Gaps (`[Verified Fact]`):** MOPH's `Thai-FRAT` (`PMID: 19133516`) and `Blue Book` (`bluebook.anamai.moph.go.th`), `CDC STEADI` (`50%–57%` overall adherence, steep drop-off outside exercise), `AARP HomeFit`, and `HomeFAST` (`PMID: 12004972`) are free, but `Aclan et al. (2023)` (`JMIR Aging`, `PMID: 37883134`) demonstrated that digital self-checklists lose validity specifically in **toilets, bathrooms, and backyards**—the exact niche where `SafeStep`'s photo-guided Vision AI + Thai vernacular rules add real value.
3. **Facility Fall-Detection Sensors (`SmartPeep`, `Kepler Vision`, `Kubo Care`) Are Reactive & B2B-Priced (`[Verified Fact]`):** They charge recurring per-bed/room SaaS + hardware fees to detect falls *after* or during bed-exit in hospitals/care homes, facing bathroom camera-privacy barriers and Wi-Fi/mounting requirements. `SafeStep` is **zero-hardware, pre-fall environmental prevention**.
4. **US Payer Playbook (`Jukebox Health`) vs. Thai Payer Reality (`[Verified Fact / Recommendation]`):** `Jukebox Health` offers free OT virtual checkups to consumers because **US Medicare Advantage / Medicaid MCO supplemental benefits pay for the modifications** (`jukeboxhealth.com`). Thailand has **no direct Medicare Advantage equivalent**; Thailand's closest public payer analog is the **MSDHS/DOP grant (`up to 60,000 THB/house` in FY2570, updated from `40,000 THB` at `dop.go.th/th/knowledge/1/2623`)** for qualifying low-income elders, paired with **retail bundle affiliates / private orthopedic FLS & insurer perks** for middle/upper-income urban families.

*(Full verified comparison table with exact URLs and source details delivered in the Phase 5 P5-3 completion summary for `34_MVP_SCOPE_AND_FINAL_GO_NO_GO.md`.)*
