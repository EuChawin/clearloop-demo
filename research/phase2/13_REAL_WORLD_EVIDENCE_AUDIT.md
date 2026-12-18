# Phase 2 Real-World Evidence Audit: Re-Verifying Phase 1 Claims

> **Epistemic Tagging Legend:**
> - `[Actual Research Finding]` — Empirically measured statistic from a peer-reviewed study or primary dataset verified via `search_web` in this audit.
> - `[Expert/Institutional Opinion]` — Official policy brief, government/agency report (MOPH, NHSO, WHO), or industry/news reporting.
> - `[Assumption]` — Unverified leap, inference, or cross-setting extrapolation made in Phase 1 without direct Thai primary data.
> - `[AI Simulation — Phase 1]` — Synthetic personas (`05`) or staff roleplays (`06`) generated in Phase 1; never treated as empirical human evidence.
>
> **Audit Stance:** Independent verification assuming Phase 1 (`02`, `03`, `04`, `09`, `11`) could be outdated, over-generalized, or misapplying Western Emergency Department (ED) and inpatient metrics to Thai Outpatient Departments (OPDs).

---

## Executive Audit Takeaways

1. **Major Cross-Setting Extrapolation Error in Phase 1 (`09`, `11`):** Phase 1's pivot to **KinCue** rests heavily on four headline statistics—**41%** medication comprehension (`PMC11560540`), **47%** verbal recall (`PMID 31439363`), **53%** post-discharge medication errors (`PMC7235049`), and **36.8%** unscheduled follow-up / **10.3%** readmission (`PMID 33469750`). Direct source verification confirms **all four come from Western Emergency Departments or US/UK inpatient hospital discharges**, *not* routine Thai OPD clinics.
2. **Phase 1 Missed Direct Thai Outpatient Labeling Data:** While Phase 1 claimed zero Thai comprehension data existed (`03` Gap #7), Thai Rational Drug Use (RDU) outpatient evaluations exist—and show a **sharply different pattern**: in Phetchaburi Province (`n = 400` outpatients, Silpakorn Univ., Nov 2022), **100%** understood tablet counts and **>70%** understood generic names, strengths, indications, and dosing times, whereas **only 23.5%** understood **drug warnings/precautions**. Thus, the real Thai OPD comprehension gap is concentrated in *warnings, side effects, and home caregiver management*—not basic tablet-count illiteracy.
3. **Pandemic-Era & Pre-COVID Lag in Thai Digital/Wait-Time Stats:** Siriraj's **74.0%** elderly eHealth illiteracy (`PMC12237077`, published Jul 2025) actually used **Jan–Jul 2021** COVID-era data; similarly, the **91.89-minute** community-hospital OPD wait average (`PMC7475617`) reflects **2013–2017** pre-COVID operations in southern Thailand.
4. **Statistical Misreading of Thai MRP Preventability (`02`):** In `PMID 28230579` (`n = 3,069` OPD visits across 11 Thai hospitals), **71.4%** preventability applies to the **35 non-elective visits that had causal MRPs (`25/35`)**, *not* to all `764` non-elective visits.

---

## Claim-by-Claim Verification Audit (15 Audited Phase 1 Claims)

### Claim 1: Thai Public OPD Waiting Times Average 91.89 / 109 / 177 Minutes
* **Phase 1 Claim & Files Cited:** Public Thai hospitals experience multi-hour OPD stays averaging `91.89 min` (upper southern community hospitals), `109 min` (case-study hospital), and `177 min` (Bantak Hospital), with little historical improvement (`02` Sec. (a)1, `03` Theme (a), `09` Sec. 1, `11` Sec. 2).
* **Verification Status:** `Partially Accurate / Nuanced` *(mixes outdated 2013–2017 multi-hospital data with single-site 2023–2025 studies)*
* **Original Source Details:**
  1. **91.89 min** — `[Actual Research Finding]` *Iran J Public Health* (May 2020; `PMC7475617`). **Location:** 52 community hospitals in upper southern Thailand. **Data period:** 2013–2017 (16 Balanced Scorecard KPIs across 5 years). **Limitations:** Pre-COVID dataset; geographically limited to 52 upper-southern hospitals (out of ~780 community hospitals nationwide); excludes super-tertiary/Bangkok hospitals and post-2020 digital/telemedicine shifts.
  2. **177 min -> 159 min** — `[Actual Research Finding]` *Journal of the Thai Medical Informatics Association* (Jun 2024). **Location:** Bantak Hospital, Tak Province, Thailand. **Sample/Population:** Single district hospital OPD QI project comparing July 2023 baseline (`177 min`) vs. August 2023 post-workflow streamlining (`159 min`). **Limitations:** Single-center before–after QI observation over 1 month without control arm or long-term sustainability tracking.
  3. **109 min (1 hr 49 min)** — `[Actual Research Finding]` Chinvigai et al., *The Journal of Industrial Technology* (Dec 2025). **Location:** One Thai hospital serving ~120 outpatients/day. **Sample/Population:** Observational baseline (`29.48 min` history-taking wait, `35.54 min` pre-doctor wait) + Arena discrete-event simulation of 8 scheduling scenarios (`-29.03%` projected total time). **Limitations:** Single small hospital; the `29.03%` reduction is simulated, not empirically implemented.
* **Direct Original Source URLs (via `search_web`):**
  * `PMC7475617`: https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGoySJ4NzL7Vz8rr7PyNfq5B22msLdXdB3FceyHoesII---_NNQhSx-_XD8U9uxFoYgPuT13Kz_Ic8YnL7XXz10Fd2vnORONkbSJRctzUUwjSdwM2D3gwrpr7lFzSKRO621zVHQX7iw
  * Bantak Hospital (`JTMI 2024`): https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG1SOl8CkzhlfWOwQGhhsuF_np4VPwtVCZkGcaatsJtfqzSwCAWcRP-PeB_vOZqJAEZuko5ELUCwFJYeE6I40YBO40T9GseGHGYeLvfpVpoKFs6ovIBbIo0Fek01LRT1un-VTYsO8sKPszst8JUv783X_s=
  * Chinvigai et al. (`JIT 2025`): https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH5enmc7dx8T-u0F51ZUXi9ygvpYt5__FIJ0R4booMHBDS3F5to_akcSYZMDa3oqQm3ek5dskAS4bKLzYGvltYDNUe73t5H23-hPJP-XBlPsEUyVlsrXyzHtmUwUQcTCEeZ4o5XAtajfxVm8zm7VTM2f0liNSrl6rQQTU8=
* **Required Correction or Nuance:** The numbers are accurately quoted from each paper, **but `91.89 min` is 9–13 years old (2013–2017)** and the 2024–2025 numbers are **single-hospital case studies (~120–150 OPD/day)**—not a national benchmark for Bangkok super-tertiary hospitals. Furthermore, `[Expert/Institutional Opinion]` Thailand's MOPH has since mandated a **2-hour (120-min)** end-to-end OPD target by March 2027 ([Bangkok Post, Dec 2026](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFSYu6Xr16sUzbhTL17fZvUYio_9nxOuDBtygsEhIb9eBzJHiflWW3ghalPeorEcD00ALVYDgNyTblDBM2fkX_LDYioy6zzsJPA0lfTp45dpzY2nIUK8OG4lRJ0nbPn5TC-7eZvRE4TpFJljHnpPljPIpLx-zgxHVAkpVrlZb_Mj9OLDYQH-VfRUR5H9z8mMG6Kd0Os-Ac35FTx)).

---

### Claim 2: 74.0% of Older Adults at Siriraj Hospital Have Inadequate eHealth Literacy
* **Phase 1 Claim & Files Cited:** **74.0%** (`n = 97`) of older adults (≥60) at Siriraj Hospital had inadequate eHealth literacy (eHEALS < 26) vs. `22.7%` of younger adults (`02` Sec. (e)1, `03` Theme (e), `09` Challenge 6, `11` Sec. 1 & 4).
* **Verification Status:** `Outdated / Nuanced` *(published July 2025, but collected during COVID-19 in 2021)*
* **Original Source Details:** `[Actual Research Finding]` *Journal of Medical Internet Research* (e-published **July 1, 2025**; `PMC12237077`). **Location:** Siriraj Hospital OPD, Bangkok, Thailand. **Sample/Population:** `n = 400` outpatients (recruited via convenience sampling; `97` older adults had inadequate eHealth literacy, representing `74.0%` of the ≥60 subgroup). **Data collection:** **January 2021 – July 2021**. **Limitations:** Cross-sectional single-center urban academic sample; self-reported eHEALS instrument; **5-year lag** from 2021 COVID-era collection to 2026, during which Thai senior smartphone and *MorProm* exposure increased substantially.
* **Direct Original Source URL (via `search_web`):** https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHUi5Wabh4bWJanWDB-E3a8HIfvvs1GdA5q1yrhuG_MAoeYu8i-3RHfz9jtr0386b7xBphY7xZdZTgF8mYsm2JOZaOIWO2D005eGtmRcSfoVQB3BXtLfcWvzZDm4kz72t9dyAx6fx56
* **Required Correction or Nuance:** Phase 1 cited the July 2025 publication date without disclosing that **field data are from early 2021**. Treating 2021 eHEALS scores at one Bangkok tertiary center as a timeless national metric is an `[Assumption]`; however, paired with late-2025 rural data (`PMC12529737`), low senior digital health proficiency remains real.

---

### Claim 3: 14.0% Smartphone Health Proficiency & 84.5% Inappropriate Medication Use in Rural NE Thailand
* **Phase 1 Claim & Files Cited:** Across `1,461` older adults (≥60) in 20 northeastern Thai provinces, only **14.0%** were proficient in accessing health information via smartphone and **84.5%** reported inappropriate medication/health product use without professional consultation (`02` Sec. (e)1, `03` Theme (e), `09` Challenge 6, `11` Sec. 4).
* **Verification Status:** `Verified` *(accurate recent Thai finding; scope includes OTC/health products)*
* **Original Source Details:** `[Actual Research Finding]` *Global Health Action*, Vol. 18, Issue 1 (published online **October 15, 2025**; `PMC12529737`). **Location:** Rural areas across 20 northeastern Thai provinces (Health Regions 7–10). **Sample/Population:** `n = 1,461` community-dwelling older adults (≥60 years). **Limitations:** Cross-sectional self-reported survey; "inappropriate medication and health product (M&HP) use" encompasses non-consulted OTC drugs, herbs, and supplements in community life—not solely misreading hospital-dispensed prescription stickers.
* **Direct Original Source URL (via `search_web`):** https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHUufuFSA92jJZCOPtm1uR2jJTKr1YjZxhirE9usaG0h0k__8kxZWRHhsONiOdFpr2a757-hGwrEPgV81F3AdkTXh-EQWmyWw2whNDxb6nNXjhJgLHGnh3oFVBkimThOg==
* **Required Correction or Nuance:** Numbers and setting are verified. However, Phase 1 (`11`) must avoid conflating **community self-medication without a doctor (`84.5%`)** with **hospital prescription sticker comprehension failure**.

---

### Claim 4: 41% Older-Adult Medication Instruction Comprehension
* **Phase 1 Claim & Files Cited:** Only **41%** (95% CI 31%–50%) of older adults understand medication instructions at discharge; cited as the central anchor for KinCue's outpatient medication translator (`02` Sec. (d)2, `03` Theme (d), `09` Exec Verdict & Challenge 1, `11` Sec. 2, 4, 8).
* **Verification Status:** `Over-generalized` *(extrapolated from Western Emergency Departments onto Thai OPD clinics)*
* **Original Source Details:** `[Actual Research Finding]` *Academic Emergency Medicine* (published **September/November 2024**; `PMC11560540`). **Location:** Predominantly English-speaking / Western emergency care systems. **Sample/Population:** Systematic review and meta-analysis of **7 studies** (screened from 2,898 records) of older adults discharged home from **Emergency Departments (EDs)**. **Limitations:** Small study count (`N = 7`) preventing robust publication bias/meta-regression; substantial heterogeneity (`I² = 73%–95%` in diagnosis/return precautions); inconsistent definitions of comprehension across constituent studies; **zero Thai or Southeast Asian OPD data**.
* **Direct Original Source URL (via `search_web`):** https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEXAYYjwH5IHflKRPTVmJ5A_v5LqwpUD55dDF4u397277u1l7PkGHA2FIeLvNQ-NhHpkPR5F7pP91CRRDvQX3o85zAP7EvDfNjUmLAIsKycDgMmahvdTSProoRZ2ieCVOWukVlbIKFgyA==
* **Required Correction or Nuance:** **Major Phase 1 extrapolation.** Acute ED discharges in Western hospitals (often involving acute pain, sedation, rapid verbal discharge) cannot be equated to scheduled Thai OPD pharmacy pickups using standardized Thai Rational Drug Use (RDU) pill bags. In fact, a Thai RDU outpatient study in Phetchaburi (`n = 400`, Silpakorn Univ., Nov 2022) found **100%** understood tablet quantities and **>70%** understood generic names/timing, while **only 23.5%** understood **drug warnings** ([Silpakorn Univ. 2022](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF6DFKJCeOA0MrykjOIvEYbuHgGuG8Y2TnY8Oz9Qe746tvUhWmu50bhXI2NYAbN-CcAHWfl2JJpUjLeeamfUYEZb7cqRSxqqVV87vOhAMnHpPO3c3Og4bkRVg7uVtgNtKyIWLU7gW_guhBavLeH)).

---

### Claim 5: 47% Verbal-Only Discharge Recall
* **Phase 1 Claim & Files Cited:** Patients receiving verbal-only discharge instructions average **47%** correct recall (vs. 58% written, 67% video), used to claim Thai OPD exit counseling collapses (`09` Challenge 1, `11` Sec. 2 & 4).
* **Verification Status:** `Over-generalized` *(extrapolated from Western Emergency Departments; Thai OPDs do NOT give verbal-only instructions)*
* **Original Source Details:** `[Actual Research Finding]` Hoek et al., *Annals of Emergency Medicine* (**2020**; `PMID 31439363`). **Location:** International **Emergency Departments** (database search through March 2018; predominantly Western/developed EDs). **Sample/Population:** Meta-analysis of 51 ED studies: **1,460 patients** across 12 verbal-only studies, 3,395 written (30 studies), and 459 video (7 studies). **Limitations:** Wide heterogeneity in recall testing intervals and assessment definitions; diverse ED acuities; **pre-2018 literature restricted to Emergency Departments**.
* **Direct Original Source URL (via `search_web`):** https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGTIzF5X7LVz5R8llhwENsvDExvJNbYImIfVUZvZcbjcikAEB_hvgdFkCPYqtW9ECr167M4sfpSTE1mhkXAGeSBrTDOIYJahrhQqGhmCU2bPM3bQOfKD0MhaCdLZc0ayw==
* **Required Correction or Nuance:** **Double extrapolation.** First, `PMID 31439363` is an **ED** meta-analysis, not an OPD study. Second, Thai OPD clinics do **not** dispense "verbal-only" instructions—MOPH RDU standards require printed Thai drug labels (`ฉลากยา`) on every bag plus appointment slips (`ใบนัด`), which aligns closer to written/combined formats than verbal-only recall.

---

### Claim 6: 53% Post-Discharge Medication Errors
* **Phase 1 Claim & Files Cited:** Adult median rates reach **53%** for post-discharge medication errors (plus 50% discrepancies, 27% ADRs, 19% ADEs), cited repeatedly as proof of massive post-OPD-visit harm (`02` Sec. (d)2, `03` Theme (d), `09` Exec Verdict & Challenge 1, `11` Sec. 2 & 4).
* **Verification Status:** `Over-generalized` *(inpatient hospital-to-community transitions, mostly US/UK—NOT routine OPD revisits)*
* **Original Source Details:** `[Actual Research Finding]` Alqenae, Steinke & Keers, *Drug Safety* (**June 2020**; `PMC7235049`). **Location:** 26 countries covering 20,895 discharges, heavily skewed to high-income Western systems (**31.5% US, 13.0% UK**; LMICs scarce). **Sample/Population:** Systematic review of **54 studies** tracking **inpatient hospital-to-community discharge transitions** (`n = 5` studies pooled for the `53%` median medication error rate, IQR 33%–60.5%). **Limitations:** Extreme heterogeneity in error definitions and follow-up windows (2 to 180 days); retrospective/observational bias; scarce LMIC data; **exclusively inpatient-to-community transitions** where inpatient regimens are abruptly changed at discharge.
* **Direct Original Source URL (via `search_web`):** https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGAOoO-L8LG_LVNJOSBGsibLbUokKbooEl1p_4mMuSMaQAxg-tcwCjObA6CIpABrRCkq_LNf9zfQZ8-4QOH1B8KhOMkeOX1Toxtk0MaaL1Zfdrtdb5OL9ZbHKWiMiRZeh3kA36WiH3y
* **Required Correction or Nuance:** Routine chronic OPD follow-ups (refilling stable hypertension/diabetes meds) have far lower regimen-change velocity than acute **inpatient ward discharges**. Using `53%` to describe routine Thai OPD visits is a `[Assumption]` / cross-setting over-generalization.

---

### Claim 7: 3.7% Thai OPD Causal MRPs & 71.4% Preventable
* **Phase 1 Claim & Files Cited:** Across `3,069` Thai OPD visits in 11 hospitals, **3.7%** (`113`) had causal MRPs; `02` wrote *"43.4% overall—and 71.4% among non-elective OPD visits (`n = 764`)—were preventable"* (`02` Sec. (d)2, `03` Theme (d), `09` Challenge 1, `11` Sec. 4).
* **Verification Status:** `Partially Accurate / Nuanced` *(sample denominator for 71.4% misstated in `02`)*
* **Original Source Details:** `[Actual Research Finding]` *Journal of Patient Safety* (**January 1, 2021**; `PMID 28230579`). **Location:** 11 hospitals in lower northern Thailand. **Sample/Population:** Multicenter prospective observational study screening `n = 3,069` OPD visits, identifying **113 (`3.7%`)** causal MRPs (`43.4%` preventable overall). Among **non-elective (unplanned/emergency) OPD patients who had causal MRPs (`n = 35`)**, **25 (`71.4%`)** were judged preventable (out of `764` total non-elective visits screened). **Limitations:** Restricted to lower northern Thailand; pharmacist record-review/interview screening misses undocumented sub-clinical issues; subjective 3-expert preventability rating.
* **Direct Original Source URL (via `search_web`):** https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEW9jqu5_RJh_TJWqPd5SKA_rwWwvXUguXhWHEr3sDHZy1f0wwjoGEy2BAtW3PTKzHOzRdqy7_mGMHB6X5c1QEvLChX-CZKoEIOiQwazGgIKtGj-eEbP44VReSRLEd36Q==
* **Required Correction or Nuance:** Clarify that `71.4%` is `25/35` non-elective MRP cases (i.e., `3.3%` of all `764` non-elective OPD visits had a preventable MRP). Importantly, explicit non-adherence accounted for only `48` (`1.6%`) of the `3,069` OPD visits—meaning **96.3% of Thai OPD visits did NOT present with a causal MRP**, tempering any hype that half of OPD visits fail catastrophically.

---

### Claim 8: 51.0% Malaysian Non-Adherence & Caregiver Management AOR 8.436
* **Phase 1 Claim & Files Cited:** Among `429` older Malaysian outpatients, **51.0%** (`219`) were non-adherent, and full caregiver medication management had **AOR 8.436 (`p = 0.004`)**, cited in `11` to prove caregiver confusion causes non-adherence (`02` Sec. (d)2, `03` Theme (d), `11` Sec. 1 & 4).
* **Verification Status:** `Partially Accurate / Nuanced` *(cross-sectional confounding by indication; Malaysia ≠ Thailand)*
* **Original Source Details:** `[Actual Research Finding]` *BMC Geriatrics* (**May 2024**; `PMC11110348`). **Location:** Outpatient clinics of a teaching hospital in Pahang, Malaysia (data Apr–Sep 2023). **Sample/Population:** `n = 429` older adult outpatients using self-reported MyMAAT adherence scores. **Limitations:** Cross-sectional design **cannot establish causality**; single teaching hospital; self-report bias; **confounding by indication** (frail, cognitively impaired, or complex polypharmacy patients are disproportionately placed under full caregiver control).
* **Direct Original Source URL (via `search_web`):** https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFduY7zLXnHhMdH0ROUFOJQ80y5ajFH9I1vWwYBvoFQ7f9SV0jGuH-KeKsOsR2_0XefRjWc0QKzQRPjVB-RxD13J1jzftDEfGbPRFoT4QJptlXTQ1rcNM9u3aRunAyoXKyK_SeQVvoghw==
* **Required Correction or Nuance:** Do **not** imply that giving a caregiver responsibility *causes* an 8.4× increase in non-adherence; rather, caregiver-managed dyads are a high-risk marker needing support. Note also that Thailand-specific dyad evidence exists: a 2026 study in Mahasarakham (`n = 47` dyads, *Geriatric Nursing*, Aug 2026) documented **67.7%** older-adult non-adherence and caregiver knowledge gaps in **adverse-effect management (72.3%)**, **drug interactions (68.1%)**, and **side effects (66.0%)** ([PubMed / nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHNFZcwq4VisZegAyN2-3XrJLygQyMWsu6iB1Kql9gHglIVbQ6hl60M7qsSptvVV0ComFObtgCrwCJqqLIpLSQ1Cf34AqL5MCx_7jl5K49b0GkatXSSoVBS3QLK5DAM0A==)).

---

### Claim 9: 36.8% Unscheduled Follow-Up & 10.3% Readmission Rate
* **Phase 1 Claim & Files Cited:** **36.8%** (`18,664/50,772`) lacked scheduled follow-up at discharge, and 30-day readmission jumped from `6.0%` (arrived) to `8.8%` (none) and **10.3%** (missed) (`02` Sec. (d)2, `03` Theme (d), `09` Challenge 1, `11` Sec. 2 & 4).
* **Verification Status:** `Over-generalized` *(US inpatient IDN discharge cohort from 2018; NOT Thai OPD)*
* **Original Source Details:** `[Actual Research Finding]` Coppa et al., *Journal of General Internal Medicine* (**2021**; `PMID 33469750`). **Location:** 12 hospitals in one US Integrated Delivery Network (Northwell Health, New York, USA). **Sample/Population:** `n = 50,772` **hospitalized inpatients** (2018 admissions). **Limitations:** Single US regional health system; **out-of-network follow-ups and readmissions could not be tracked** (inflating the `36.8%` "no follow-up" figure if patients saw external PCPs); observational confounding by clinical severity/SDOH; no qualitative data on why visits were missed.
* **Direct Original Source URL (via `search_web`):** https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG7kJ_NdAd6pD4e4c5emJ00NFF0yVwfsCZjQbjYWUgxMlHk1ZufWC9F2fOrPLP0B-CaOaaFVZZ0eJOdaPuG2XRoQ7uLUuMnJZjV35JbMdo0w4sGbzUuNs3R4Fsr7lZHng==
* **Required Correction or Nuance:** **Severe US-inpatient-to-Thai-OPD mismatch.** Unlike US inpatient networks lacking unified outpatient scheduling, Thai hospitals routinely print an `ใบนัด` at OPD/ward checkout. Meanwhile, Thailand's actual 30-day **inpatient** readmissions are well-documented in Thai studies: **17%** for cirrhosis nationwide (`n = 134,038` NHSO UCS patients, `PMC7049670`), **14.07%** for chronic heart failure (`n = 718` tertiary center, *JMAT* Jul 2011), and **24.3%–25.3%** for COPD/NCDs in ThaiJO hospital audits.

---

### Claim 10: Only 2 of 50 ML No-Show Prediction Models Beat Clinic Baseline Show Rates
* **Phase 1 Claim & Files Cited:** A PRISMA review of 50 no-show prediction studies found **only 2/50** achieved higher accuracy than the clinic's baseline show rate (and only 1/50 had AUC > 0.90) (`02` Sec. (c)2, `03` Theme (c), `09` Exec Verdict & Challenge 3, `11` Sec. 6).
* **Verification Status:** `Verified`
* **Original Source Details:** `[Actual Research Finding]` Carreras-García et al., *Entropy* (**June 2020**; `PMC7517206`). **Location:** Global literature review. **Sample/Population:** PRISMA systematic review of **50 primary no-show prediction studies**. **Limitations:** Pre-2020 model baseline (heavy logistic regression share); inconsistent validation across studies; notes nominal accuracy inflation under class imbalance rather than proving modern cost-sensitive/workflow-embedded models are impossible—though subsequent 2025–2026 reviews (`PMC12235123` precision `0.115–0.123`; `PMC13400385` PROBAST bias) confirm low precision and poor external generalizability persist.
* **Direct Original Source URL (via `search_web`):** https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEig0a1bnXp0gDo0vHePVkC5tmlXl54fYViNsjByGowhwBcPnignRPt3lZKbylkoLVa5J4jkztS3i6menJJl71_z-n5Tcd2iqfPKV4il-BPHxWZG3HjcRx-Vn3XtptPknNFuswe7u5f
* **Required Correction or Nuance:** Statistically verified and supported by newer 2025–2026 evidence (`PMC12235123`).

---

### Claim 11: 56.0 Million Thai LINE Monthly Active Users (78.2% of Population)
* **Phase 1 Claim & Files Cited:** Thailand has **56.0M LINE MAUs (78.2% of Thai population)**, used to justify building KinCue on LINE OA so zero app download is needed (`11` Sec. 4 & 5).
* **Verification Status:** `Verified` *(population-wide figure verified, but senior health-literate reach is an `[Assumption]`)*
* **Original Source Details:** `[Expert/Institutional Opinion]` DataReportal *Digital 2025: Thailand* and *Digital 2026: Thailand* (incorporating LINE's own reported Thai MAU disclosures). **Metrics:** **56.0 million MAUs** (`78.2%` of total population; `82.6%–85.7%` of internet users; roughly `56.3M` in late-2026 updates). **Limitations:** Aggregate platform self-reporting; counts active accounts across all age groups (heavily concentrated in urban/working-age cohorts), does **not** prove rural elders aged ≥60–70 can navigate LINE Official Account mini-apps/LIFF webviews independently.
* **Direct Original Source URL (via `search_web`):** https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHGg0wMGG0b7QVfCo1U5tkLZ1-ZZHhRnUc0bOP_EBZgNSfcyJXqNC0EBBaSYhomdp7REMp0mtLvEZShCrXFViF6qaIffmDeDeSk4Z08zFaqwCbqy3cd6WcSZs3dJnS9rvsFk6PEfF_stWk0Ug==
* **Required Correction or Nuance:** The **56.0M** number is verified for general Thai internet users (including **family caregivers**, supporting caregiver-facing LINE UX), but does not negate the **14.0%** rural elder smartphone health-info proficiency (`PMC12529737`).

---

### Claim 12: NHSO Received ~4,000 *ใบส่งตัว* (Referral Letter) Complaints
* **Phase 1 Claim & Files Cited:** Between late February and April 2024, NHSO received **nearly 4,000 complaints**, mostly targeting Bangkok primary clinics restricting *ใบส่งตัว* referrals (`04` Exec Summary & Sec. 3.1, `09` Challenge 1).
* **Verification Status:** `Partially Accurate / Nuanced` *(exact number 3,771 in early 2024 Bangkok transition; lacks 2025–2026 follow-up)*
* **Original Source Details:** `[Expert/Institutional Opinion]` *Bangkok Post* and *The Thaiger* (2024 news reporting citing NHSO). **Exact figure:** **3,771 complaints** logged between late February and April 2024 regarding Bangkok primary care clinics forcing up to 30-day waits or 7-day medication limits under capitation pressures. **Limitations:** News-media snapshot of an acute policy transition window in Bangkok; does not measure post-reform complaint volume in 2025–2026 after NHSO restructured subsidies, dispatched investigative panels, and expanded "30 Baht Treatment Anywhere" across all 77 provinces.
* **Direct Original Source URL (via `search_web`):** https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGB1h-dHNkWFPnlBv8CQUIr7G-buOxO8pUp_jj2d0wdbZ6388D0uVWHWAkOxtlIEZdpfJ_2BJHz0KI08u1LkTlQ343odoySce2u3PEugIZl7yr6sRCflqr9DQ_FjlX8E6wLfuw17krB9bbwPaAtj-QhzZS-9Llm4BfhSqOQ99ANoXEX6-tokTrnElLVXh0=
* **Required Correction or Nuance:** Report the exact **3,771** count (late Feb–Apr 2024, Bangkok), not an ongoing nationwide annual rate, and note it reflects **payer capitation policy friction**, not a software failure.

---

### Claim 13: HOSxP Holds >50% Market Share of Thai Public Hospitals
* **Phase 1 Claim & Files Cited:** HOSxP (BMS) holds roughly **>50%** of Thai public hospitals (`04` Sec. 4.1, `09` Challenge 5).
* **Verification Status:** `Partially Accurate / Nuanced` *(colloquial/vendor/Wikipedia estimate rather than audited MOPH census)*
* **Original Source Details:** `[Expert/Institutional Opinion]` Wikipedia, BMS documentation (`hosxp.net`), and secondary Thai health-IT market profiles. **Footprint cited:** **300+ core hospitals** (mainly MOPH community/district and general hospitals) plus **2,000+ PCUs** (`HOSxP-PCU`), frequently cited colloquially as **50% to >70%** of MOPH community/general hospitals. **Limitations:** No audited recent MOPH/HSRI nationwide census table was verified providing an exact percentage across all ~900+ MOPH hospitals (let alone all ~1,300+ Thai public and private hospitals); `04` relied in part on Wikipedia.
* **Direct Original Source URL (via `search_web`):** https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHfG_81bLv7yWlraofcmYYdSrbdXSi3UqKbXaUvL75Tdr6Zpg9MKUA1FcVP96FqyRDRwldOedr68YjYbzeEXlYGmSEapQ-at30fYzb7Qm3kO3mlpa1wVjCrkDigknZgj2SBw8aBV5asVRDhROwrlkOwjcog1cl7jjVo7CIjn9csi2Cr5gKw3DMb5bg893De1m0i_479gfPgEPYFfBTSlTG8tw8mNa3-xFEngMpVAw8=
* **Required Correction or Nuance:** Frame as **"widely reported as >50% of MOPH community/general hospitals (300+ hospitals, 2,000+ PCUs)"** rather than an exact audited market-share statistic.

---

### Claim 14: Singapore HealthHub App Adoption Drops Sharply at Age ≥70
* **Phase 1 Claim & Files Cited:** `51.2%` (`216/422`) of Singaporean adults ≥40 used HealthHub, with significantly lower adoption among adults **aged ≥70** and those with secondary education or below (`02` Sec. (e)2, `03` Theme (e), `09` Challenge 6, `11` Sec. 3).
* **Verification Status:** `Verified` *(with important English-literacy selection bias & country caveat)*
* **Original Source Details:** `[Actual Research Finding]` *PLOS ONE* (**2025**; `PMC12270099`). **Location:** Public housing estate in Singapore. **Sample/Population:** `n = 422` community-dwelling adults aged ≥40. **Limitations:** Cross-sectional self-reported survey; **required English proficiency and excluded cognitive impairment** (meaning true real-world non-adoption among non-English-speaking or cognitively frail elders is likely *even worse*); Singapore's urban infrastructure differs from rural Thailand.
* **Direct Original Source URL (via `search_web`):** https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEQsT85OuhJ4Jf9yl8eFM0spg9LsT-LFYo0z8nhUCbYrZPBn_WAV9ZVTQ53EI-NFGv4RHLtInaqbdSnVElyY5nFN_gBLpKYeelNfHnBdNEd5vuKZzEACHqWT_QdwPlVfQo9nkqVyDKJ0g==
* **Required Correction or Nuance:** Verified as a directional benchmark in a high-connectivity city-state; cannot be assumed to equal exact Thai adoption rates for *MorProm*.

---

### Claim 15 (Additional Audit): Thai OPD Non-Attendance Rates (20.6% Songklanagarind / 39.62% Khon Kaen / 11.2% Siriraj Adolescent)
* **Phase 1 Claim & Files Cited:** Thai OPD missed-appointment rates of **20.6%** (Songklanagarind psychiatry), **39.62%** (Khon Kaen T2DM), and **11.2%** despite `95.3%` phone reminders (Siriraj adolescent clinic) (`02` Sec. (c)1, `03` Theme (c), `09` Challenge 3).
* **Verification Status:** `Outdated / Partially Accurate` *(specialized single-clinic/small-sample cohorts, 2007–2024)*
* **Original Source Details:** `[Actual Research Finding]` (1) Songklanagarind (`PMID 19845246`, Oct 2009, 2007 data, `n = 11,753` psychiatric visits—**19-year-old** psychiatry-only data); (2) Khon Kaen (`PMC11476070`, Oct 2024, `n = 106` T2DM patients in one PCU—very small sample); (3) Siriraj (`PMID 24765897`, Feb 2014, `n = 126` adolescents, 429 visits—12+ years old, adolescent-specific).
* **Direct Original Source URLs:** *(Verified in Phase 1 `02`/`03` via PubMed/PMC: `https://pubmed.ncbi.nlm.nih.gov/19845246/`, `https://pmc.ncbi.nlm.nih.gov/articles/PMC11476070/`, `https://pubmed.ncbi.nlm.nih.gov/24765897/` — retained from Phase 1 bibliography; note that no representative national multi-specialty Thai OPD no-show baseline exists).*
* **Required Correction or Nuance:** These three studies represent **specialized sub-populations (psychiatry, 106 rural T2DM patients, adolescents)** and 2007–2014 data in two cases; Phase 1 correctly avoided extrapolating them as a national Thai OPD no-show average, and any hackathon pitch must not cite `20.6%` or `39.62%` as a universal Thai OPD no-show rate.

---

## Summary Audit Table: Solid vs. Over-Generalized vs. Extrapolated

| Phase 1 Claim | Status | Reality Check | Verdict for Phase 2 Use |
| :--- | :--- | :--- | :--- |
| **14.0% rural smartphone proficiency / 84.5% self-medication** (`PMC12529737`) | **Verified** | Oct 2025, `n=1,461`, 20 NE Thai provinces; `84.5%` = community M&HP use without consult. | **Solid** (do not conflate community OTC use with Rx sticker errors). |
| **2/50 ML no-show models beat baseline** (`PMC7517206`) | **Verified** | Jun 2020 PRISMA review (`50` studies), corroborated by 2025–2026 reviews. | **Solid** for rejecting ML no-show prediction. |
| **56.0M Thai LINE MAUs** (DataReportal 2025/2026) | **Verified** | `78.2%` of total pop (`56.0–56.3M`), skews younger/caregiver vs. rural elders. | **Solid** for *caregivers*; `[Assumption]` for *elders*. |
| **HealthHub ≥70 drop-off** (`PMC12270099`) | **Verified (Nuanced)** | `n=422` Singapore English-literate adults; non-English elders excluded. | **Solid directional benchmark** (not Thai data). |
| **OPD waits: 91.89 / 109 / 177 min** (`PMC7475617`, `JTMI`, `JIT`) | **Partially Accurate / Outdated** | `91.89` is 2013–2017 southern Thailand; `109`/`177` are single small-hospital studies. | Use with **setting & year caveats** + MOPH 2-hr 2027 directive. |
| **Siriraj 74.0% inadequate eHealth literacy** (`PMC12237077`) | **Outdated / Nuanced** | Published Jul 2025, but collected **Jan–Jul 2021** at 1 urban hospital (`n=400`). | Disclose **2021 COVID-era collection**; pair with 2025 rural data. |
| **3.7% causal MRPs / 71.4% preventable** (`PMID 28230579`) | **Partially Accurate** | `71.4%` = `25/35` non-elective MRP cases (not `n=764`); 96.3% had no causal MRP. | Fix denominator (`25/35`) to avoid overstating OPD MRP frequency. |
| **51.0% Malaysian non-adherence; caregiver AOR 8.436** (`PMC11110348`) | **Partially Accurate** | Cross-sectional confounding (frailest patients get caregiver mgmt); Malaysia ≠ Thailand. | Replace/pair with **Thai caregiver data** (`n=47` Mahasarakham 2026). |
| **NHSO ~4,000 *ใบส่งตัว* complaints** (Bangkok Post 2024) | **Partially Accurate / Outdated** | Exact figure **3,771** (Feb–Apr 2024 Bangkok transition); policy changed since. | Cite exact **3,771** Bangkok Feb–Apr 2024 context. |
| **HOSxP >50% share** (Wikipedia / BMS) | **Partially Accurate** | Colloquial estimate (`300+` hospitals, `2,000+` PCUs); no official MOPH census cited. | Frame as **widely cited estimate**, not audited census. |
| **41% older-adult med comprehension** (`PMC11560540`) | **Extrapolated** | **Western Emergency Departments** (`7` studies, high `I²`), NOT Thai OPD. | **Stop citing as Thai OPD baseline.** Use Thai RDU (`23.5%` warning comprehension). |
| **47% verbal-only recall** (`PMID 31439363`) | **Extrapolated** | **Western/intl EDs** (pre-2018); Thai OPDs provide printed RDU labels, not verbal-only. | **Do not apply directly to Thai OPD.** |
| **53% post-discharge med errors** (`PMC7235049`) | **Extrapolated** | **Inpatient-to-community transitions** (31.5% US, 13% UK), NOT routine OPD visits. | Restrict strictly to **inpatient discharge transitions**. |
| **36.8% unscheduled follow-up / 10.3% readmission** (`PMID 33469750`) | **Extrapolated** | **US inpatient network** (NY 2018); Thai OPDs print `ใบนัด` & Thai readmission data exists. | Replace with Thai inpatient readmission data (`17%` cirrhosis, `14.1%` HF, `24–25%` COPD). |
