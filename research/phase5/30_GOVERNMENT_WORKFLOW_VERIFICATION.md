# Phase 5: DOP Government Workflow Verification & Audit

**Document:** `research/phase5/30_GOVERNMENT_WORKFLOW_VERIFICATION.md`  
**Role:** P5-1 — DOP Government Workflow Auditor (Phase 5: Real-World Feasibility & Validation, Harvard HSIL Hackathon 2027)  
**Audit Date:** December 15, 2026 (2569 B.E.)  
**Target Programme:** Department of Older Persons (กรมกิจการผู้สูงอายุ — DOP), Ministry of Social Development and Human Security (พม. / MSDHS) — *โครงการปรับสภาพแวดล้อมและสิ่งอำนวยความสะดวกของผู้สูงอายุให้เหมาะสมและปลอดภัย* (Elderly Home Environment and Facility Modification Programme)

> **Epistemic Tags Used Throughout:**  
> - `[Verified Fact]` — Directly observed in official Thai government websites/PDFs (`dop.go.th`, `m-society.go.th`, `oic.go.th`, `prd.go.th`, `antifakenewscenter.com`, municipal `อบต.` announcements) or national public media (`thaipbs.or.th`, `thansettakij.com`, `posttoday.com`) during this audit.  
> - `[Assumption]` — Inferred operational parameter or unverified local execution detail requiring field confirmation in Thailand.  
> - `[Recommendation]` — Design, messaging, or scope correction for **SafeStep** (`Opp C5`) and Phase 5 validation.

---

## Executive Summary & Key Corrections to Phase 4

1. **Funding Ceiling Updated (`40,000 THB` → `60,000 THB`):** `[Verified Fact]` For **FY2570 (rolled out Oct–Dec 2026 / 2569 B.E.)**, DOP raised the maximum lump-sum (`เหมาจ่าย`) home-modification grant from **40,000 THB** to **60,000 THB per house** (inclusive of materials, labor/helper compensation, estimator fee, signboard, and management costs). Phase 4's repeated `"40,000 THB"` figure (`27`, `28`, `29`, `PHASE4_EXECUTIVE_REPORT.md`) reflects the superseded FY2564–FY2569 ceiling and the parallel **DEP Persons with Disabilities** programme (`40,000 THB`), and must be updated across all SafeStep pitch and product materials.
2. **Strict Means-Testing (NOT Universal):** `[Verified Fact]` The DOP grant is strictly limited to Thai nationals aged **60+ who are poor or have insufficient income for livelihood** (`มีฐานะยากจน หรือมีรายได้ไม่เพียงพอต่อการยังชีพ`), living in unsafe/deteriorated housing without sufficient state aid, and subject to local annual quotas. Middle-income "sandwich-generation" households (`SafeStep`'s commercial Tier-1/Tier-2 target) are **ineligible** for DOP grants.
3. **No Cash Payout & No Automated Application:** `[Verified Fact]` Funds are **never paid as cash to the elder**. Implementing agencies (`พมจ.` / `อบต.` / `เทศบาล` / `ศพส.`) disburse funds via the **Public Procurement and Supplies Administration Act B.E. 2560** (`พ.ร.บ.การจัดซื้อจัดจ้างฯ พ.ศ. 2560`) after mandatory on-site social-welfare verification, community assembly (`ประชาคม`), local engineering (`กองช่าง`) BOQ estimation (`แบบ ปร.4` / `ปร.5`), and post-work committee inspection (`คณะกรรมการตรวจรับ`).
4. **Realistic SafeStep Boundary:** `[Recommendation]` SafeStep **must NOT be pitched or built as an automatic subsidy application system**. Its realistic, defensible role is a **pre-intake readiness copilot** (eligibility pre-screen + DOP vs. DEP routing + guided "before" hazard photos + document checklist) that reduces household drop-off before human intake at `อบต.` / `สำนักงานเขต` / `พมจ.`.

---

## 1. Current Maximum Funding Amount & Ceiling Evolution

### 1.1 Current DOP Elderly Grant Ceiling (`60,000 THB / House`)

* `[Verified Fact]` Under **FY2570 (`ประจำปีงบประมาณ พ.ศ. 2570`)** criteria announced in October–December 2026 (`ต.ค.–ธ.ค. 2569`), DOP provides a lump-sum (`อัตราเหมาจ่าย`) grant of **up to 60,000 THB per house**, covering home repair/modification, management costs, and statutory compensations ([DOP News Gallery 14844, 26 Nov 2569](https://www.dop.go.th/th/gallery/1/14844); [Chiang Rai PRD, 13 Nov 2569](https://chiangrai.prd.go.th/th/content/category/detail/id/9/iid/559991); [Saosaikhao SAO FY2570 Notice, 29 Oct 2569](https://www.saosaikhao.go.th/detail.php?id=2250); [Thai PBS, 1 Dec 2569](https://www.thaipbs.or.th/now/content/573608)).
* `[Verified Fact]` On 26 November 2026 (`26 พ.ย. 2569`), DOP Director-General **Kitti Inthakul (`นายกิตติ อินทรกุล`)** publicly confirmed the national increase from max **40,000 THB** to **60,000 THB per house** on NBT's *“ทำไม ?”* programme ([DOP Gallery 14844](https://www.dop.go.th/th/gallery/1/14844)).
* `[Verified Fact]` Within the **60,000 THB** lump-sum ceiling, FY2570 local implementation rules specify strict internal sub-caps and procurement rules ([Saosaikhao SAO FY2570](https://www.saosaikhao.go.th/detail.php?id=2250)):
  * **Helper / Technician Compensation (`ค่าตอบแทนผู้ช่วยในการซ่อมแซมฯ (ช่าง)`):** Not exceeding **37% of actual material cost** paid per house (`ไม่เกินร้อยละ 37 ของค่าวัสดุในการซ่อมแซมฯ ที่จ่ายจริงในแต่ละหลัง`).
  * **Cost Estimator Compensation (`ค่าตอบแทนผู้ประมาณการซ่อมแซม`):** Maximum **600 THB per person per house**.
  * **Project House Signboard (`ค่าป้ายบ้าน`):** Maximum **800 THB per plaque** (`ไม่เกินแผ่นละ 800 บาท`).
  * **Procurement Law:** All purchasing/hiring must comply with the **Public Procurement and Supplies Administration Act B.E. 2560** (`ระเบียบกระทรวงการคลังว่าด้วยการจัดซื้อจัดจ้างและการบริหารพัสดุภาครัฐ พ.ศ. 2560`) — i.e., formal quotations (`ใบเสนอราคา`), purchase orders (`ใบสั่งซื้อ`), and receipts (`ใบรับเงิน`) rather than direct cash transfers to beneficiaries ([Thai PBS](https://www.thaipbs.or.th/now/content/573608); [Saosaikhao SAO](https://www.saosaikhao.go.th/detail.php?id=2250)).

### 1.2 Historical Ceiling Progression & Parallel DEP `40,000 THB` Scheme

| Programme / Agency | Target Group | Effective Period | Max Ceiling (THB/House) | Source Status |
| :--- | :--- | :--- | :---: | :--- |
| **DOP** (`กรมกิจการผู้สูงอายุ`) | Poor/vulnerable Thai elders **60+** | Early phase (e.g., FY2561) | **20,000 THB** | `[Verified Fact]` ([DOP FY2561 PDF](https://www.dop.go.th/download/knowledge/th1512638510-112_4.pdf)) |
| **DOP** (`กรมกิจการผู้สูงอายุ`) | Poor/vulnerable Thai elders **60+** | FY2564 – **FY2569** | **40,000 THB** | `[Verified Fact]` ([DOP FY2564+ PDF](https://www.dop.go.th/download/knowledge/th1670507001-1758_0.pdf); [AFNC, 18 Jan 2026](https://www.antifakenewscenter.com/%E0%B8%99%E0%B9%82%E0%B8%A2%E0%B8%9A%E0%B8%B2%E0%B8%A2%E0%B8%A3%E0%B8%B1%E0%B8%90%E0%B8%9A%E0%B8%B2%E0%B8%A5-%E0%B8%82%E0%B9%88%E0%B8%B2%E0%B8%A7%E0%B8%AA%E0%B8%B2%E0%B8%A3/%E0%B8%9E%E0%B8%A1-%E0%B9%80%E0%B8%9B%E0%B8%B4%E0%B8%94%E0%B8%AB%E0%B8%A5%E0%B8%B1%E0%B8%81%E0%B9%80%E0%B8%81%E0%B8%93%E0%B8%91%E0%B9%8C%E0%B8%8B%E0%B9%88%E0%B8%AD%E0%B8%A1%E0%B9%81%E0%B8%8B%E0%B8%A1%E0%B8%9A%E0%B9%89%E0%B8%B2%E0%B8%99%E0%B8%9C%E0%B8%B9%E0%B9%89%E0%B8%AA%E0%B8%B9%E0%B8%87%E0%B8%AD%E0%B8%B2%E0%B8%A2%E0%B8%B8-%E0%B8%AB%E0%B8%A5%E0%B8%B1%E0%B8%87%E0%B8%A5%E0%B8%B0%E0%B9%84%E0%B8%A1%E0%B9%88%E0%B9%80%E0%B8%81%E0%B8%B4%E0%B8%99-40000-%E0%B8%9A%E0%B8%B2%E0%B8%97/); [Banhun SAO FY2569](https://www.banhun.go.th/Pages/news_detail/159)) |
| **DOP** (`กรมกิจการผู้สูงอายุ`) | Poor/vulnerable Thai elders **60+** | **FY2570 onward** *(current, Oct–Dec 2026)* | **60,000 THB** | `[Verified Fact]` ([DOP Gallery 14844](https://www.dop.go.th/th/gallery/1/14844); [Saosaikhao SAO FY2570](https://www.saosaikhao.go.th/detail.php?id=2250); [Thai PBS](https://www.thaipbs.or.th/now/content/573608)) |
| **DEP** (`กรมส่งเสริมและพัฒนาคุณภาพชีวิตคนพิการ`) | Registered Persons with Disabilities (**Disability ID Card**) | Dec 2566 / Jan 2567 – **Present** *(raised from 33,000 THB)* | **40,000 THB** | `[Verified Fact]` ([PostToday, 9 Jan 2567](https://www.posttoday.com/smart-life/704223); [DEP Fund](https://dfund.dep.go.th/%E0%B8%9E%E0%B8%81-%E0%B8%88%E0%B8%B1%E0%B8%94%E0%B8%9B%E0%B8%A3%E0%B8%B0%E0%B8%8A%E0%B8%B8%E0%B8%A1%E0%B8%8A%E0%B8%B5%E0%B9%89%E0%B9%81%E0%B8%88%E0%B8%87%E0%B9%81%E0%B8%99%E0%B8%A7%E0%B8%97%E0%B8%B2/)) |

### 1.3 Why Phase 4's `"40,000 THB"` Claim Was Outdated / Conflated

* `[Verified Fact]` Phase 4 documents (`27_FINAL_OPPORTUNITY_COMPARISON.md`, `28_TOP_TWO_VALIDATION_PLAN.md`, `29_FINAL_PROJECT_RECOMMENDATION.md`, `PHASE4_EXECUTIVE_REPORT.md`) described a `"40,000 THB"` DOP elderly subsidy (and casually grouped `"DOP and DEP"` together).
* `[Verified Fact]` That claim is outdated for DOP elderly grants for two concrete reasons:
  1. **FY2569 → FY2570 Policy Shift:** The **40,000 THB** ceiling was DOP's FY2564–FY2569 rule (still visible on FY2569 local pages such as [Banhun SAO](https://www.banhun.go.th/Pages/news_detail/159) and early-2026 fact-checks like [AFNC Jan 2026](https://www.antifakenewscenter.com/%E0%B8%99%E0%B9%82%E0%B8%A2%E0%B8%9A%E0%B8%B2%E0%B8%A2%E0%B8%A3%E0%B8%B1%E0%B8%90%E0%B8%9A%E0%B8%B2%E0%B8%A5-%E0%B8%82%E0%B9%88%E0%B8%B2%E0%B8%A7%E0%B8%AA%E0%B8%B2%E0%B8%A3/%E0%B8%9E%E0%B8%A1-%E0%B9%80%E0%B8%9B%E0%B8%B4%E0%B8%94%E0%B8%AB%E0%B8%A5%E0%B8%B1%E0%B8%81%E0%B9%80%E0%B8%81%E0%B8%93%E0%B8%91%E0%B9%8C%E0%B8%8B%E0%B9%88%E0%B8%AD%E0%B8%A1%E0%B9%81%E0%B8%8B%E0%B8%A1%E0%B8%9A%E0%B9%89%E0%B8%B2%E0%B8%99%E0%B8%9C%E0%B8%B9%E0%B9%89%E0%B8%AA%E0%B8%B9%E0%B8%87%E0%B8%AD%E0%B8%B2%E0%B8%A2%E0%B8%B8-%E0%B8%AB%E0%B8%A5%E0%B8%B1%E0%B8%87%E0%B8%A5%E0%B8%B0%E0%B9%84%E0%B8%A1%E0%B9%88%E0%B9%80%E0%B8%81%E0%B8%B4%E0%B8%99-40000-%E0%B8%9A%E0%B8%B2%E0%B8%97/)). As of **Oct–Dec 2026 (FY2570)**, DOP's elderly housing modification ceiling is **60,000 THB/house**.
  2. **Separate DEP Disability Scheme (`40,000 THB`):** The **40,000 THB** cap remains active in the **parallel DEP scheme** (*กองทุนส่งเสริมและพัฒนาคุณภาพชีวิตคนพิการ*) for **Persons with Disabilities** (`บัตรประจำตัวคนพิการ`, ≥6 months residency, insufficient income, unsuitable housing), which has separate eligibility, forms, and funding ([PostToday, 9 Jan 2567](https://www.posttoday.com/smart-life/704223)).
* `[Verified Fact]` Nationally, DOP reported modifying **39,403 houses** cumulatively since the programme began in October 2019 (`ตุลาคม 2562`) through December 2026 ([Thai PBS, 1 Dec 2569](https://www.thaipbs.or.th/now/content/573608)) — roughly ~5,500 houses/year nationwide against 14.29M older adults, demonstrating that the programme is heavily quota-rationed.

---

## 2. Eligibility Requirements (Strict Means-Testing)

`[Verified Fact]` All four core criteria below are mandatory across official MSDHS/DOP announcements ([Chiang Rai PRD](https://chiangrai.prd.go.th/th/content/category/detail/id/9/iid/559991); [Saosaikhao SAO](https://www.saosaikhao.go.th/detail.php?id=2250); [Thai PBS](https://www.thaipbs.or.th/now/content/573608); [OIC Record](https://infocenter.oic.go.th/FILEWEB/CABINFOCENTER70/DRAWER024/GENERAL/DATA0000/00000093.PDF)):

1. **Age & Nationality:** Aged **60 completed years or older** (`อายุ 60 ปีบริบูรณ์ขึ้นไป`) and holding **Thai nationality** (`สัญชาติไทย`).
2. **Strict Means-Test (Poverty / Insufficient Income):** Must be **poor or have insufficient income for livelihood** (`มีฐานะยากจน หรือมีรายได้ไม่เพียงพอต่อการยังชีพ`).
3. **Housing Condition:** Current dwelling is **structurally unstable, deteriorated, unsuitable, or unsafe for daily living** (`ที่อยู่อาศัยไม่มั่นคง ไม่เหมาะสม หรือไม่ปลอดภัยต่อการดำรงชีวิต` — e.g., leaking roof, rotting floor/walls, slippery bathroom floor, squat toilet without grab bars, steep stairs, or unsafe wiring).
4. **No Overlapping / Sufficient State Aid:** Must **not have received housing assistance from another state agency**, or received assistance that was **insufficient** (`ไม่ได้รับความช่วยเหลือจากหน่วยงานของรัฐ หรือได้รับแต่ไม่เพียงพอ`). Repeat applications in a subsequent year are not strictly prohibited by regulation if officers verify ongoing necessity, though priority goes to unmet need ([Thai PBS FAQ](https://www.thaipbs.or.th/now/content/573608)).
5. **Residency & Property-Owner Consent Rule (Non-Owners / Non-Heirs):**
   * If the house and/or underlying land does **not** belong to the elder or their legal heir (`ไม่ได้เป็นของผู้สูงอายุหรือทายาท`), the elder must have **actually resided there for at least 1 year (`อาศัยอยู่จริงไม่น้อยกว่า 1 ปี`)** AND submit **written consent from the legal property owner** (`หนังสือให้ความยินยอมจากเจ้าของกรรมสิทธิ์`) ([Saosaikhao SAO](https://www.saosaikhao.go.th/detail.php?id=2250); [Banhun SAO](https://www.banhun.go.th/Pages/news_detail/159)).
   * If the elder has resided there ≥1 year and **cannot contact the landowner** for signature, DOP rules permit a formal residency certification letter signed by the **head of the local service unit** (`หนังสือจากหัวหน้าหน่วยบริการในพื้นที่รับรอง`) confirming the residency duration and inability to reach the owner ([Thai PBS FAQ](https://www.thaipbs.or.th/now/content/573608)).
   * Land occupancy forms such as **S.K.1 (`ส.ค.1`)**, **S.P.K. (`ส.ป.ก.`)**, or **P.B.T.5 (`ภ.บ.ท.5`)** are eligible if supported by occupancy/use-right evidence, non-encroachment, and owner permission ([Thai PBS FAQ](https://www.thaipbs.or.th/now/content/573608)).

> **Critical Equity & Scope Warning (`[Verified Fact]` + `[Recommendation]`):**  
> The DOP grant is **NOT available to all elderly households in Thailand**. Middle-income families (e.g., urban "sandwich generation" households paying out of pocket) do **not** pass means-testing, and even among low-income elders, local LAOs and `พมจ.` enforce strict annual household quotas (~39,403 homes modified across ~7 years nationwide). SafeStep's positioning must explicitly separate **means-tested public subsidy readiness (low-income eligible elders)** from **self-funded Tier-1 micro-fixes / vetted hardware (general households)**.

---

## 3. Required Documents

`[Verified Fact]` Official DOP, `พมจ.`, and LAO (`อบต.`/`เทศบาล`) intake checklists require the following physical/paper packet ([Thai PBS](https://www.thaipbs.or.th/now/content/573608); [Saosaikhao SAO](https://www.saosaikhao.go.th/detail.php?id=2250); [Banhun SAO](https://www.banhun.go.th/Pages/news_detail/159); [Banlamnow SAO PDF](https://www.banlamnow.go.th/news/doc_download/a_231221_100417.pdf)):

| # | Document (Thai Official Term) | Purpose & Who Prepares It |
| :-: | :--- | :--- |
| 1 | **Official Application / Needs-Survey Form** (`แบบคำขอรับการสนับสนุน / แบบสำรวจความต้องการปรับปรุงซ่อมแซมที่อยู่อาศัย`) | Initiates the request; provided by local LAO (`กองสวัสดิการสังคม`) / `สำนักงานเขต` / `พมจ.` / `ศพส.`. |
| 2 | **Certified Copy of Elder's National ID** (`สำเนาบัตรประจำตัวประชาชนของผู้สูงอายุ`) | Verifies age ≥60 and Thai nationality (signed true copy). |
| 3 | **Certified Copy of House Registration** (`สำเนาทะเบียนบ้านของผู้สูงอายุ`) | Verifies household registration and local jurisdiction. |
| 4 | **Hazard / Existing Condition Photographs** (`ภาพถ่ายสภาพบ้านเดิม / จุดที่ต้องการปรับปรุง`) | Color photos showing **overall exterior of the house** AND **specific hazardous zones** (bathroom, squat toilet, stairs, floor, roof) to justify necessity. |
| 5 | **Written Property-Owner Consent** (`หนังสือให้ความยินยอมให้ปรับปรุงบ้าน`) *(if non-owner/non-heir)* | Signed consent from legal owner + copies of owner's ID & house registration (or ≥1-year residency certification from local unit head if owner unreachable). |
| 6 | **Community Assembly / Survey Record** (`สำเนารายงานการประชุมประชาคม / หนังสือการสำรวจฯ`) | Prepared by village/community assembly (`ประชาคม`) & social welfare officers to validate poverty, need, and priority ranking. |
| 7 | **Official Cost & Quantity Estimate (`แบบ ปร.4` & `แบบ ปร.5`) / Quotation** (`แบบประมาณการค่าใช้จ่ายในการปรับสภาพบ้าน ปร.4, ปร.5 / ใบเสนอราคา`) | **Prepared ONLY by qualified local engineer/technician (`กองช่าง อบต./เทศบาล`) or appointed estimator** (`ผู้ประมาณการราคา`) + contractor quotation (`ใบเสนอราคา`). |

---

## 4. Formal Photograph & On-Site Inspection Requirements

### 4.1 Mandatory 3-Stage Photo Documentation & Blue-and-White Signboard

`[Verified Fact]` DOP manuals and LAO disbursement files mandate **color photographic evidence across 3 distinct stages**, without which `พมจ.` / LAOs cannot close the case or clear budget disbursement ([DOP Knowledge Portal 2623](https://www.dop.go.th/th/know/12/2623); [DOP Signboard/Reporting PDF](https://ltc-older.dop.go.th/download/knowledge/th1544698323-110_0.pdf); [DOP 3-Stage PDF](https://ltc-older.dop.go.th/download/knowledge/knowledge_th_20152212144750_1.pdf); [Banhun SAO](https://www.banhun.go.th/Pages/news_detail/159); [Saosaikhao SAO](https://www.saosaikhao.go.th/detail.php?id=2250)):

1. **Before Modification (`ภาพถ่ายก่อนปรับปรุง`):** Full-house exterior view plus close-up photos of every hazardous/deteriorated zone to be repaired (e.g., slippery bathroom floor, squat toilet, missing grab bars, step drop, rotting wood, leaking roof).
2. **During Modification (`ภาพถ่ายระหว่างปรับปรุง`):** Photos of technicians/helpers actively executing repairs, structural work, or Universal Design installations according to `ปร.4`/`ปร.5`.
3. **After Modification + Official Project Signboard (`ภาพถ่ายหลังปรับปรุง + ป้ายโครงการ`):** Completed modification photos showing safe, Universal Design-compliant features **alongside the installed official project plaque (`ป้ายบ้าน` / `ป้ายโครงการ`)**:
   * **Signboard Spec:** **Blue background with white lettering (`พื้นสีน้ำเงิน ตัวหนังสือสีขาว`)**, standard size ~`12 × 24 inches` (or locally adapted durable acrylic/plate, capped at **≤800 THB/plaque**).
   * **Required Text & Logos:** Programme title (*โครงการปรับสภาพแวดล้อมและสิ่งอำนวยความสะดวกของผู้สูงอายุให้เหมาะสมและปลอดภัย*), beneficiary's full name and address, and official logos/names of MSDHS/DOP/`พมจ.` and the implementing local agency (`อบต.`/`เทศบาล`), formally handed over and photographed.

### 4.2 Mandatory On-Site Physical Inspections (Cannot Be Replaced by AI or Apps)

`[Verified Fact]` Every approved DOP case requires **at least three distinct physical/human-verified steps** ([Banhun SAO](https://www.banhun.go.th/Pages/news_detail/159); [Saosaikhao SAO](https://www.saosaikhao.go.th/detail.php?id=2250); [Thai PBS](https://www.thaipbs.or.th/now/content/573608)):

1. **Social Welfare Home Survey & Community Assembly (`การสำรวจ + ประชาคม`):** Local welfare officers (`กองสวัสดิการสังคม`), community leaders, and/or Village Health Volunteers inspect the household physically to verify poverty/vulnerability, check residency (`≥1 year` if non-owner), and ratify household selection via **`ประชาคม`** minutes.
2. **Engineering / Technician Physical Assessment (`กองช่าง อบต./เทศบาล`):** A municipal civil technician (`นายช่างโยธา` / `กองช่าง`) or appointed estimator physically measures dimensions, inspects structural load capacity (wood/brick/concrete/roofing), specifies Universal Design items, prepares **`แบบ ปร.4`** (Bill of Quantities) and **`แบบ ปร.5`** (Cost Summary), and sets the official reference price (`ราคากลาง`).
3. **Procurement & Final Inspection Committee (`จัดซื้อจัดจ้าง พ.ศ. 2560 + คณะกรรมการตรวจรับพัสดุ/งานจ้าง`):** After contractors/helpers complete the work, a formal **Inspection & Acceptance Committee** visits the home in person to verify that materials and workmanship match `ปร.4`/`ปร.5` and contract specifications, collects beneficiary satisfaction forms and signed tax/payment receipts (`ใบเสร็จรับเงิน`, `ใบสำคัญรับเงิน`), and authorizes disbursement.

---

## 5. Exact Responsibilities by Government Office

`[Verified Fact]` Responsibilities differ structurally between **Bangkok** and **Provincial Thailand** ([DOP Gallery 14844](https://www.dop.go.th/th/gallery/1/14844); [Chiang Rai PRD](https://chiangrai.prd.go.th/th/content/category/detail/id/9/iid/559991); [Thai PBS](https://www.thaipbs.or.th/now/content/573608); [Saosaikhao SAO](https://www.saosaikhao.go.th/detail.php?id=2250)):

| Jurisdiction | Government Office / Unit | Exact Verified Responsibilities |
| :--- | :--- | :--- |
| **National / Policy** | **DOP (`กรมกิจการผู้สูงอายุ`)** *(MSDHS Building, Floor 6, Krung Kasem Rd, Bangkok; Tel: `02-659-6811`, `02-659-6836`)* | Sets national programme regulations, ceiling (`60,000 THB`), manuals, and reporting standards; allocates annual quotas/budgets; acts as direct Bangkok intake office. |
| **National Hotline** | **MSDHS Social Assistance Center — Hotline `1300`** *(24/7; `ศูนย์ช่วยเหลือสังคม` / `ศรส.`)* | Answers citizen eligibility/channel inquiries 24/7; receives urgent vulnerability reports and routes referrals to Bangkok `ศพส.`/`สำนักงานเขต` or provincial `พมจ.`. |
| **Bangkok (`กรุงเทพมหานคร`)** | **Ban Bang Khae Social Welfare Development Center (`ศพส.บ้านบางแค`)** | Direct Bangkok intake, consultation, and field implementation unit for eligible older persons in Bangkok. |
| **Bangkok (`กรุงเทพมหานคร`)** | **Bangkok District Offices (`สำนักงานเขต`)** *(by elder's house registration `ตามภูมิลำเนา`)* | Local Bangkok intake desk (`ฝ่ายพัฒนาชุมชนและสวัสดิการสังคม`), document/eligibility screening, and coordination of local home surveys/repairs. |
| **Provinces (`ต่างจังหวัด`)** | **Provincial Social Development & Human Security Office (`พมจ.`)** | Provincial coordinator and **budget approval / disbursement authority (`พมจ. เบิกจ่ายเงิน`)**; reviews packets submitted by LAOs/`ศพส.` and reports provincial outcomes to DOP. |
| **Provinces (`ต่างจังหวัด`)** | **LAOs (`อบต.`, `เทศบาลตำบล`, `เทศบาลเมือง`, `เทศบาลนคร`, `เมืองพัทยา`)** | **Primary frontline execution:** Intake (`กองสวัสดิการสังคม`), community assembly (`ประชาคม`), engineering survey & `ปร.4`/`ปร.5` (`กองช่าง`), B.E. 2560 procurement, construction oversight, blue-and-white signboard, and `ตรวจรับ` inspection. |
| **Provinces (`ต่างจังหวัด`)** | **Regional Older Persons Welfare Centers (`ศพส.`)** *(e.g., Songkhla, Lampang, Buriram, Khon Kaen, Phuket, Chiang Mai, Pathum Thani, Chonburi, Yala, Nakhon Phanom)* | Regional DOP centers accepting applications, conducting field assessments, and executing/supporting modifications within their service regions. |

---

## 6. Verified Official Process Map & Realistic SafeStep Role

### 6.1 End-to-End Official DOP Workflow (`Mermaid flowchart TD`)

The diagram below explicitly separates **Realistic SafeStep Pre-Intake Assist Points** (green dashed boundary) from **Official Mandatory Government Steps** (which SafeStep **cannot** automate or replace):

```mermaid
flowchart TD
    Start(["Household / Caregiver / อสม. Identifies Fall Hazards"]) --> PreCheck

    subgraph SafeStepScope ["Realistic SafeStep Pre-Intake Assist Scope (NON-Submission)"]
        PreCheck["1. Eligibility Pre-Screen (Age 60+, Thai, Low-Income, >=1yr Residency vs DEP Card)"]
        PhotoGuide["2. Guided 'Before' Hazard Photos (Exterior + Bathroom/Stairs/Floor, Zero Faces)"]
        DocChecklist["3. Thai Readiness Checklist (ID, ทะเบียนบ้าน, Owner Consent Need) + Tier-1 Micro-Fixes"]
        PreCheck --> PhotoGuide --> DocChecklist
    end

    DocChecklist --> RouteDecision{"Jurisdiction?"}

    subgraph OfficialMandatory ["Official Mandatory Government Workflow (SafeStep CANNOT Replace)"]
        RouteDecision -->|"Bangkok"| BKKIntake["Local Intake: กรมกิจการผู้สูงอายุ / ศพส.บ้านบางแค / สำนักงานเขต (or Call 1300)"]
        RouteDecision -->|"Provinces"| ProvIntake["Local Intake: อบต. / เทศบาล (กองสวัสดิการสังคม) / พมจ. / ศพส."]

        BKKIntake --> SocialSurvey["Mandatory On-Site Welfare Survey + ประชาคม (Community Prioritization)"]
        ProvIntake --> SocialSurvey

        SocialSurvey --> QuotaGate{"Eligible & Within Annual Quota?"}
        QuotaGate -->|"No / Waitlisted"| AlternativeCare["Waitlist / Non-DOP Self-Pay Micro-Fixes (<1,500 THB) or DEP 40,000 THB Referral"]
        QuotaGate -->|"Yes"| TechSurvey["Mandatory กองช่าง / Engineer Site Visit: Structural Check & ปร.4 / ปร.5 BOQ"]

        TechSurvey --> Approval["พมจ. / Agency Budget Approval (Max 60,000 THB Lump-Sum)"]
        Approval --> Procurement["B.E. 2560 Procurement (Quotations, PO, Contractor/Helper <=37% Materials)"]
        Procurement --> Execution["Construction + 'During' Progress Photos (Universal Design)"]
        Execution --> FinalInspect["Mandatory คณะกรรมการตรวจรับ On-Site Inspection + Satisfaction Form"]
        FinalInspect --> Signboard["Install Blue/White Signboard (<=800 THB) + 'After' Photos + Receipts -> Disbursement"]
    end

    style SafeStepScope fill:#ecfdf5,stroke:#059669,stroke-width:2px,stroke-dasharray: 5 5
    style OfficialMandatory fill:#f8fafc,stroke:#334155,stroke-width:2px
```

### 6.2 Strict Functional Boundary: What SafeStep Can and Cannot Do

| Dimension | Official Mandatory Step (SafeStep CANNOT Replace) | Realistic SafeStep Pre-Intake Assist Role (`[Recommendation]`) |
| :--- | :--- | :--- |
| **Eligibility Determination** | Means-testing, `ประชาคม` community assembly ranking, and quota allocation by `อบต.`/`สำนักงานเขต`/`พมจ.`. | **Plain-language Thai pre-check:** Screens age `60+`, Thai nationality, income hardship perception, housing ownership/`≥1 yr` consent need, and routes disability-card holders to **DEP (`40,000 THB`)** vs. elderly **DOP (`60,000 THB`)**—with an explicit disclaimer that local officers make the final eligibility decision. |
| **Application Submission** | Physical/local intake at `อบต.`, `เทศบาล`, `สำนักงานเขต`, `พมจ.`, or `ศพส.` (no public external API exists for auto-submission). | **NOT an auto-submission portal:** Generates a clean, printable/LINE-shareable **Pre-Intake Summary & Photo Sheet** plus the exact nearest office (`อบต.` / `สำนักงานเขต` / `พมจ.` / `1300`) so the caregiver/elder arrives prepared. |
| **Hazard & Structural Assessment** | Physical on-site measurement by `กองช่าง` civil technician and preparation of **`ปร.4` / `ปร.5`** and `ราคากลาง`. | **Guided "Before" Photo Capture:** Prompts the family/`อสม.` to capture the exact exterior + hazard photos needed at intake, paired with non-structural **Tier-1 micro-fix education** (`<300–1,500 THB`). Explicitly flags structural items (grab bars, ramps, wiring) as requiring `กองช่าง` or certified-installer on-site verification. |
| **Procurement & Completion** | `พ.ร.บ.จัดซื้อจัดจ้างฯ พ.ศ. 2560`, contractor hiring, `during`/`after` photos, blue-and-white signboard (`≤800 THB`), and `คณะกรรมการตรวจรับ`. | **Out of Scope:** SafeStep does not handle funds, contractor procurement, `ปร.4`/`ปร.5` pricing, or post-work government audit sign-off. |

---

## 7. Actionable Corrections Required for Phase 5 & Pitch Materials

1. `[Recommendation]` **Replace `"40,000 THB"` with `"up to 60,000 THB"`** everywhere SafeStep references DOP's elderly housing modification programme (`27`, `28`, `29`, `PHASE4_EXECUTIVE_REPORT.md`, and any Phase 5 demo/pitch deck), explicitly noting the FY2570 increase (`Oct–Dec 2026`) and separating **DEP's parallel `40,000 THB` disability scheme**.
2. `[Recommendation]` **Drop `"1-Click DOP Application"` / `"Auto-Filled Application"` claims:** Reframe SafeStep's PDF/LINE output accurately as a **"Pre-Intake Photo & Document Readiness Pack"** (`ชุดเตรียมความพร้อมก่อนยื่นคำขอ อบต./เขต/พมจ.`) that supports `ภาพถ่ายก่อนปรับปรุง` and documents, while respecting mandatory `ประชาคม`, `กองช่าง ปร.4/ปร.5`, and `ตรวจรับ` steps.
3. `[Recommendation]` **Segment Users Honestly:** Do not market DOP grants to middle-income sandwich-generation users; route low-income eligible households to the DOP/DEP readiness pack + `1300`, and route ineligible or waitlisted households to immediate `<300–1,500 THB` Tier-1 micro-fixes and vetted Tier-2 installers.
4. `[Assumption]` **Field Validation Question for P5-3 / `อบต.` & `สำนักงานเขต` Interviews:** Verify locally how rapidly individual `อบต.` and Bangkok `สำนักงานเขต` offices have operationalized the FY2570 `60,000 THB` ceiling in Q1 FY2570 (Oct–Dec 2026), what current waitlist durations look like, and whether `กองสวัสดิการสังคม` officers find an external pre-intake photo & document checklist genuinely helpful.

---

## References (Directly Verified Sources)

1. Department of Older Persons (DOP). (26 Nov 2026 / 2569 B.E.). *ผส. สัมภาษณ์ในรายการ “ทำไม ?” ประเด็นรัฐบาลปรับเพิ่มค่าซ่อมแซมบ้านผู้สูงอายุ (40,000 → 60,000 THB/house)*. https://www.dop.go.th/th/gallery/1/14844
2. Department of Older Persons (DOP). *Knowledge Portal: คู่มือแนวทางการดำเนินงานโครงการปรับสภาพแวดล้อมและสิ่งอำนวยความสะดวกของผู้สูงอายุให้เหมาะสมและปลอดภัย*. https://www.dop.go.th/th/know/12/2623 (PDF: https://www.dop.go.th/download/knowledge/th1765170352-2623_0.pdf)
3. Department of Older Persons (DOP). *Historical Guideline PDFs (20,000 THB early era; 40,000 THB FY2564+ era; Signboard & 3-Stage Photo Reporting)*. https://www.dop.go.th/download/knowledge/th1512638510-112_4.pdf ; https://www.dop.go.th/download/knowledge/th1670507001-1758_0.pdf ; https://ltc-older.dop.go.th/download/knowledge/th1544698323-110_0.pdf ; https://ltc-older.dop.go.th/download/knowledge/knowledge_th_20152212144750_1.pdf
4. Saosaikhao Subdistrict Administrative Organization (`อบต.ทรายขาว`). (29 Oct 2026 / 2569 B.E.). *การดำเนินโครงการ “การปรับปรุงที่อยู่อาศัยผู้สูงอายุให้เหมาะสมและปลอดภัย” ประจำปีงบประมาณ พ.ศ. 2570 (60,000 THB ceiling, 37% labor cap, 600 THB estimator cap, 800 THB signboard cap, B.E. 2560 Procurement Act)*. https://www.saosaikhao.go.th/detail.php?id=2250
5. Banhun Subdistrict Administrative Organization (`อบต.บ้านหัน`). *หลักเกณฑ์การขอรับการสนับสนุนฯ (คู่มือดำเนินโครงการ ประจำปีงบประมาณ พ.ศ. 2569 — legacy 40,000 THB ceiling, ปร.4/ปร.5, ประชาคม, blue signboard)*. https://www.banhun.go.th/Pages/news_detail/159
6. Public Relations Office of Chiang Rai (`สำนักงานประชาสัมพันธ์จังหวัดเชียงราย`, PRD). (13 Nov 2026 / 2569 B.E.). *ข่าวดี! กระทรวง พม. ปรับหลักเกณฑ์ช่วยซ่อมแซมบ้านผู้สูงอายุ สนับสนุนสูงสุด 60,000 บาทต่อหลัง*. https://chiangrai.prd.go.th/th/content/category/detail/id/9/iid/559991
7. Office of the Official Information Commission (`oic.go.th`). *ข้อมูลข่าวสารโครงการปรับสภาพแวดล้อมและสิ่งอำนวยความสะดวกของผู้สูงอายุให้เหมาะสมและปลอดภัย*. https://infocenter.oic.go.th/FILEWEB/CABINFOCENTER70/DRAWER024/GENERAL/DATA0000/00000093.PDF
8. Anti-Fake News Center Thailand (`ศูนย์ต่อต้านข่าวปลอม`). (18 Jan 2026 / 2569 B.E.). *พม. เปิดหลักเกณฑ์ซ่อมแซมบ้านผู้สูงอายุ หลังละไม่เกิน 40,000 บาท (Pre-FY2570 verification)*. https://www.antifakenewscenter.com/%E0%B8%99%E0%B9%82%E0%B8%A2%E0%B8%9A%E0%B8%B2%E0%B8%A2%E0%B8%A3%E0%B8%B1%E0%B8%90%E0%B8%9A%E0%B8%B2%E0%B8%A5-%E0%B8%82%E0%B9%88%E0%B8%B2%E0%B8%A7%E0%B8%AA%E0%B8%B2%E0%B8%A3/%E0%B8%9E%E0%B8%A1-%E0%B9%80%E0%B8%9B%E0%B8%B4%E0%B8%94%E0%B8%AB%E0%B8%A5%E0%B8%B1%E0%B8%81%E0%B9%80%E0%B8%81%E0%B8%93%E0%B8%91%E0%B9%8C%E0%B8%8B%E0%B9%88%E0%B8%AD%E0%B8%A1%E0%B9%81%E0%B8%8B%E0%B8%A1%E0%B8%9A%E0%B9%89%E0%B8%B2%E0%B8%99%E0%B8%9C%E0%B8%B9%E0%B9%89%E0%B8%AA%E0%B8%B9%E0%B8%87%E0%B8%AD%E0%B8%B2%E0%B8%A2%E0%B8%B8-%E0%B8%AB%E0%B8%A5%E0%B8%B1%E0%B8%87%E0%B8%A5%E0%B8%B0%E0%B9%84%E0%B8%A1%E0%B9%88%E0%B9%80%E0%B8%81%E0%B8%B4%E0%B8%99-40000-%E0%B8%9A%E0%B8%B2%E0%B8%97/
9. Thai PBS NOW. (1–2 Dec 2026 / 2569 B.E.). *เปิดวิธีลงทะเบียน ยื่นขอปรับปรุงบ้านผู้สูงอายุ ไม่เกิน 60,000 บาท/หลัง* (39,403 homes since Oct 2019; 5 FAQs on land consent & B.E. 2560 procurement). https://www.thaipbs.or.th/now/content/573608 ; https://www.thaipbs.or.th/now/infographic/722
10. Thansettakij. (18 Nov 2026 / 2569 B.E.). *เช็กหลักเกณฑ์ พม.สนับสนุนเงินซ่อมแซมบ้านผู้สูงอายุสูงสุด 6 หมื่นบาท*. https://www.thansettakij.com/general-news/674036
11. Banlamnow SAO (`อบต.บ้านลำนาว`). *แบบฟอร์มและรายการหลักฐานการขอรับการสนับสนุนฯ*. https://www.banlamnow.go.th/news/doc_download/a_231221_100417.pdf
12. Department of Empowerment of Persons with Disabilities (DEP) & PostToday. (9 Jan 2024 / 2567 B.E.). *เปิดหลักเกณฑ์เงินสนับสนุนซ่อมที่อยู่ผู้พิการวงเงินใหม่ 40,000 บาท*. https://www.posttoday.com/smart-life/704223 ; https://dfund.dep.go.th/%E0%B8%9E%E0%B8%81-%E0%B8%88%E0%B8%B1%E0%B8%94%E0%B8%9B%E0%B8%A3%E0%B8%B0%E0%B8%8A%E0%B8%B8%E0%B8%A1%E0%B8%8A%E0%B8%B5%E0%B9%89%E0%B9%81%E0%B8%88%E0%B8%87%E0%B9%81%E0%B8%99%E0%B8%A7%E0%B8%97%E0%B8%B2/
