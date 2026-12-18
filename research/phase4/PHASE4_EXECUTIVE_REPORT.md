# Phase 4 Executive Report: Challenging `BridgeDose` & Selecting Our Final Direction

**Document:** `research/phase4/PHASE4_EXECUTIVE_REPORT.md`  
**Target:** Harvard Health Systems Innovation Lab (HSIL) Hackathon 2027 — Theme: *"Building High-Value Health Systems: Leveraging Artificial Intelligence"*  
**Outcome:** **PIVOT** from `BridgeDose` (Narrowed Opp C6) to **`Opp C5: SafeStep` — Vernacular Home Fall-Hazard Vision AI & Subsidy/Micro-Fix Copilot**, gated on a concrete 14-day field validation sprint (`28_TOP_TWO_VALIDATION_PLAN.md`).

---

## 1. Why We Reopened the Decision

In Phase 3, we selected **`BridgeDose`** (a zero-PII Thai-to-Burmese audio-pictogram medication bridge) because it stayed safely outside Thai FDA SaMD and avoided crowded Thai medication apps (`OonJai`, `CareCircle`, `RDU รู้เรื่องยา`). However, committing to a hackathon project requires testing it against the **actual Harvard HSIL 2027 rubric**, **real market substitutes**, and **genuine AI justification**—not sunk research effort.

---

## 2. What the `BridgeDose` Stress Test Exposed (`26_BRIDGEDOSE_STRESS_TEST.md`)

1. **AI-Theme Paradox:** In Phase 3, we banned AI from translation (`Phosri & Lertnattee 2018` `<80%` MT accuracy) and demoted Thai OCR to optional because it missed `16.8%` of PII (`83.2%` recall) and pushed dispensing past Thailand's `<20 sec` labeling norm (`45–90+ sec` risk). That left `BridgeDose` v1 as a **non-AI static preset QR + MP3 lookup**—directly weak against the HSIL 2027 AI theme.
2. **Stronger Substitutes Than Assumed:** `[Competitor Info]` Border/industrial pharmacies already use `0.50 THB` pre-printed Burmese zip-lock bags (`ซองยาภาษาพม่า`) + Sharpie `1/2/3` marks; commercial pharmacy POS **Hygeia** prints Burmese labels + QRs; Thai hospitals like Sangkha deploy QR **"Talking Labels" (`ฉลากยาพูดได้`)**; and 2026 English-pivoted multimodal LLMs remain unbenchmarked against `BridgeDose`.
3. **Access & Business Model Fragility:** `[Published Research]` In Samut Sakhon Hospital (`Angkoonsit 2015`, `n = 2,269`), foreign patients accounted for `7.8%` of counseling visits (`53.7%` DRPs, led by ADRs `41.05%` ahead of non-adherence `37.90%`), while `>50%–75%+` of informal migrants face cost/SSS-evasion/deportation barriers *before* reaching a counter. Reliance on erratic NGO grants (`PMC7722309`) gives `BridgeDose` a weak Venture Incubation business model (`2/5`).

---

## 3. Fair Weighted Comparison Results (HSIL 2027 Rubric, `27_FINAL_OPPORTUNITY_COMPARISON.md`)

Evaluated across 8 weighted criteria grounded in the official HSIL 10-criterion (`20-pt`, `3-min pitch + 5-min Q&A`) rubric:

| Rank | Opportunity | Weighted Score (/5.00) | % | Decisive Strength vs. Decisive Weakness |
| :---: | :--- | :---: | :---: | :--- |
| **1** | **`Opp C5: SafeStep`** *(Home Fall Vision AI + DOP/Micro-Fix)* | **4.10** | **82.0%** | **Genuine non-SaMD Vision AI** + newly verified **MSDHS/DOP `40,000 THB` photo-required grant** + B2B2C safety-kit/insurer model; *must verify DOP waitlists & 14-day family action*. |
| **2** | **`Opp B`** *(Pre-Proc Prep & High-Risk IPD Discharge)* | **3.30** | **66.0%** | Clear hospital slot/readmission ROI; *zero Thai routine OPD prep-error baseline & failed IM RCT (`PMID 41428784`)*. |
| **3** | **`Opp C2`** *(Rural Early CKD & NSAID Interception)* | **3.00** | **60.0%** | Strongest epidemiology (`26.85%` rural Isan CKD); *overwhelms รพ.สต. lab budgets, wage-driven NSAIDs, MOPH-only payer*. |
| **4T** | **`BridgeDose`** *(Narrowed Opp C6)* | **2.60** | **52.0%** | High equity story & zero-PII design; *no essential AI (`1/5`), grant-only model (`2/5`), `45–90s` counter friction, unverified Samut Sakhon access*. |
| **4T** | **`Opp A: Refined KinCue`** *(Warnings & Caregiver Sync)* | **2.60** | **52.0%** | Easy urban access; *duplicated by live `OonJai`, `CareCircle Thailand`, `RDU รู้เรื่องยา` (`1/5` differentiation); `3.3%` churn; `45.1%` non-readers*. |

---

## 4. Why Phase 4 Pivots to `Opp C5` (`SafeStep`) — And What Remains Unverified

* **`[Verified Evidence]` The Game-Changing Discovery:** Unlike NHSO LTC (which pays Caregiver hours only), Thailand's **MSDHS Department of Older Persons (DOP)** *already funds* up to **`40,000 THB/household`** for elderly bathroom/ramp/grab-bar modifications via `Khet`/`พมจ.`/`อบต.`—and **requires hazard photos as application evidence**. `SafeStep`'s Vision AI turns 4 phone photos into: (1) bounding-box hazard education, (2) **Tier-1 `<300–1,500 THB` zero-risk micro-fixes** separated strictly from **Tier-2 technician-verified grab bars**, and (3) a **1-click DOP `40,000 THB` photo-application packet** (plus retail/insurer B2B2C pathways).
* **`[Unvalidated Hypothesis]` Critical Unknowns Before Locking Code:** Zero real interviews or photo tests have been run yet. Before writing final hackathon code, the team **must** execute [`28_TOP_TWO_VALIDATION_PLAN.md`](file:///c:/Users/annon/Desktop/CareFlow/research/phase4/28_TOP_TWO_VALIDATION_PLAN.md) over 14 days to confirm:
  1. `≥85%` Vision-AI concordance with 2–3 Thai PT/OT reviewers on `15–20` real Thai homes (and `100%` Tier-1/Tier-2 safety separation);
  2. Active `Khet`/`อบต.` DOP packet pull (`≥2` offices) **OR** `≥40%` urban caregiver safety-kit/referral WTP;
  3. `≥50%` 14-day household completion of `≥1` Tier-1 micro-fix.
  If `Opp C5` fails those thresholds, **`Opp B`** serves as the immediate validated fallback.
