# Real-World Field Validation & User Interview Guide

> **Purpose:** Replace all synthetic simulations (`05_Patient_Persona_Simulations.md`, `06_Healthcare_Worker_Simulations.md` — currently `[Simulated Insight — Unvalidated]`) with verified primary human evidence before committing engineering resources for **Harvard HSIL Hackathon 2027**.
> **Primary Focus:** Validate the #1 recommended wedge from `11_CareFlow_Recommendation.md` (**post-visit medication, red-flag, and next-visit-prep comprehension across elderly/chronic patients and family caregivers**) while falsifying remaining assumptions about Thai OPD workflows, OCR inputs, and economic buyers.

---

## 1. Ethics, Thailand PDPA B.E. 2562 & Non-PHI Field Safeguards

Health, medication, and diagnostic records constitute **Sensitive Personal Data under Thailand PDPA B.E. 2562 Section 26**, and breaches carry a **72-hour PDPC notification mandate under Section 37(4)** (`04`, `06`, `09`). Even student/hackathon discovery teams must enforce strict IRB-style safeguards:

### 1.1 Non-Negotiable Red Lines (Zero PHI Capture)
1. **NEVER photograph or record real patient identifiers:** Do **not** capture National ID cards, Hospital Numbers (`HN`), Visit Numbers (`VN`), full patient names, birthdates, phone numbers, or scannable HIS QR/barcodes on real patient slips or medication bags.
2. **Strict Masking Protocol for Sample Artifact Collection:** If a participant voluntarily shows a medication bag or appointment slip (`ใบนัด`) to demonstrate label readability, **cover the top header (name, HN, age, QR code) with opaque sticky tape or a blank index card *before* taking any reference photo**, leaving only generic drug names, dosing instructions, font sizes, and clinic labels visible.
3. **Zero Unconsented Audio/Video Recording:** Never record in public OPD waiting rooms, registration counters, or pharmacy halls where bystanders' faces, voices, or medical conditions may be captured. Conduct interviews in private/semi-private spaces with explicit verbal or signed consent.
4. **Zero Clinical Advice:** Field researchers must **never** interpret prescriptions, suggest changing doses, or answer medical questions. If a participant expresses confusion about an active medication, advise them to contact their dispensing pharmacist, prescribing clinic, or Thailand medical hotline (`1669` for emergencies / NHSO `1330` for coverage).
5. **Local Encrypted Storage & Auto-Deletion:** Store anonymized field notes (`Participant ID: CG-04`, never real names) in password-protected workspace folders; delete raw voice memos immediately after anonymized transcription.

### 1.2 Standard 30-Second Verbal Consent Script (Thai & English)
> **Thai:** *"สวัสดีครับ/ค่ะ พวกเราเป็นทีมวิจัยนักศึกษา กำลังศึกษาเรื่องความยากง่ายในการอ่านฉลากยาและใบนัดหลังกลับจากโรงพยาบาล เพื่อออกแบบเครื่องมือช่วยให้ผู้สูงอายุและคนดูแลจัดการยาได้ง่ายขึ้น การพูดคุยใช้เวลาประมาณ 15 นาที ไม่มีการเก็บชื่อ เลข HN หรือข้อมูลส่วนตัว และไม่ใช่การให้คำแนะนำทางการแพทย์ ท่านสามารถหยุดหรือข้ามคำถามได้ตลอดเวลา สะดวกให้สัมภาษณ์ไหมครับ/คะ?"*
>
> **English:** *"Hi, we are a student research team studying how patients and family caregivers manage medication instructions and follow-up slips after hospital visits. This takes ~15 minutes, we do not record names, hospital numbers, or personal health identifiers, and we do not give medical advice. You can skip any question or stop anytime. May we proceed?"*

---

## 2. Target Sample Sizes & Recruitment Channels

Conduct **27–41 total conversations** over **Weeks 1–2** (minimum **22** before hitting Go/Pivot/Kill review):

| Stakeholder Group | Target Sample | Inclusion Criteria | Practical Recruitment Channels |
| :--- | :---: | :--- | :--- |
| **1. Patients (Elderly / Chronic / Low-Tech)** | **8–12** | Age `≥60` (or `≥45` with `≥2` chronic NCDs / `≥4` daily medications); mix of public MOPH/university OPD users and private hospital visitors; include ≥3 low-smartphone-proficiency users. | Community elder clubs (*ชมรมผู้สูงอายุ*), temple/neighborhood community health volunteers (*อสม.*), family/extended networks, outpatient pharmacy waiting areas *(with site permission)*. |
| **2. Family Caregivers (Dyad Counterparts)** | **8–12** | Adult children, spouses, or relatives who either escort an elder to OPD visits **or** manage home pillboxes/medications for an aging parent. | Working-age caregiver networks, LINE community groups, caregiver support forums, adult children recruited alongside Patient interviews (interviewed separately if possible to avoid politeness bias). |
| **3. OPD Nurses, Clerks & Outpatient Pharmacists** | **5–8** | Include at least **2–3 outpatient dispensing pharmacists** (critical for our #1 medication wedge), **2 OPD triage/floor nurses**, and **1–2 registration/appointment clerks**. | Alumni networks, nursing/pharmacy school contacts, community pharmacy owners participating in NHSO refill schemes (`PMC11834770`). |
| **4. OPD Physicians** | **3–5** | Attending physicians or residents in Internal Medicine, Geriatrics, Endocrinology, Cardiology, or Family Medicine (public & private mix). | University hospital faculty/resident contacts, medical alumni networks. |
| **5. Hospital IT / Admin / Payer Decision-Makers** | **3–4** | Private hospital pharmacy/OPD ops manager, public hospital IT/CII lead or `HOSxP` admin, health insurer/TPA clinical ops or CSR program lead. | Healthcare startup/mentor introductions, Harvard HSIL / Thai medtech alumni intros. |

---

## 3. Non-Leading ("Mom Test") Interview Scripts

**Golden Rule:** Never pitch CareFlow/KinCue during the first 12 minutes. Never ask *"Would you use an app that scans pill bags?"* (people say "yes" to be polite). Anchor every question in **specific past behavior from their most recent hospital visit**.

### 3.1 Patients (`15 min` — Plain Thai / Caregiver Optional)
1. **Last Visit Reconstruction:** *"เล่าถึงครั้งล่าสุดที่ไปโรงพยาบาลให้ฟังหน่อยครับ/ค่ะ ตั้งแต่ไปถึงจนได้ยากลับบ้าน เจอขั้นตอนไหนที่งงหรือเหนื่อยที่สุด?"* *(Walk me through your last hospital visit from arrival to going home—which step felt most tiring or confusing?)*
2. **Exit & Pharmacy Recall:** *"ตอนรับยาที่ช่องจ่ายยา เภสัชกรอธิบายอะไรบ้างครับ/ค่ะ แล้วพอกลับถึงบ้าน ยังจำได้ทั้งหมดไหม?"* *(At the pharmacy window, what did the pharmacist explain? Once home, did you remember all of it?)*
3. **Physical Pill-Bag Inspection (Behavioral Proof):** *"เวลาเปิดถุงยาที่บ้าน ดูออกไหมครับ/ค่ะ ว่าซองไหนกินเวลาไหน และซองไหนเป็นยาตัวใหม่ที่เพิ่งเปลี่ยน?"* *(When opening drug bags at home, how do you tell which pill goes at what time, and which one changed today?)*
4. **Workarounds Today:** *"ถ้าลืมหรือไม่แน่ใจวิธีทานยา ปกติทำอย่างไรครับ/ค่ะ—โทรถามลูก อ่านฉลาก หยุดกินก่อน หรือถามร้านยาใกล้บ้าน?"* *(When unsure about a dose, what do you actually do—call your child, read the sticker, skip it, or ask a local pharmacy?)*
5. **Pre-Visit Prep & *ใบนัด*:** *"เคยไปถึงโรงพยาบาลแล้วเพิ่งรู้ว่าลืมงดน้ำงดอาหาร หรือลืมเอกสารบางอย่างไหมครับ/ค่ะ เกิดอะไรขึ้นวันนั้น?"* *(Have you ever arrived at the hospital and realized you forgot fasting rules or a document? What happened?)*
6. **Channel Reality Check:** *"ในโทรศัพท์ตอนนี้ใช้แอปอะไรบ่อยสุดครับ/ค่ะ? เวลามีข้อความหรือใบแจ้งเตือน อ่านเองหรือให้ใครช่วยดู?"* *(Which apps do you actually use on your phone? When messages arrive, do you read them yourself or ask someone else?)*

### 3.2 Family Caregivers (`15–20 min`)
1. **The Last Handoff:** *"ครั้งล่าสุดที่พ่อแม่/ผู้สูงอายุไปหาหมอ ใครเป็นคนพาไป และใครเป็นคนจัดยาที่บ้าน? สื่อสารกันยังไงหลังกลับจากโรงพยาบาล?"* *(Last visit, who escorted them and who sorts pills at home? How did you hand off what the doctor changed?)*
2. **Real Failure Incidents:** *"ใน 3 เดือนที่ผ่านมา เคยมีเหตุการณ์จัดยาผิด กินซ้ำซ้อน สับสนยาก่อน-หลังอาหาร หรือจำวันนัดผิดไหมครับ/ค่ะ เล่าเหตุการณ์นั้นให้ฟังหน่อย"* *(In the past 3 months, did any wrong-dose, duplicate-pill, meal-timing, or missed-appointment incident happen? Tell me specifically what occurred.)*
3. **Current Tools & Friction:** *"ตอนนี้ใช้วิธีอะไรช่วยจำยาและวันนัดครับ/ค่ะ (ถ่ายรูปส่ง LINE กลุ่ม, เขียนบนซอง, กล่องยา 7 วัน, โน้ตมือถือ)?"* *(What workaround do you use today—LINE group photos, marker pen on bags, 7-day pillbox, phone notes?)*
4. **Time & Wage Cost:** *"ครั้งล่าสุดที่พาไปโรงพยาบาล ใช้เวลากี่ชั่วโมง และต้องลางานไหม? ช่วงไหนที่เสียเวลาหรือเครียดที่สุด?"* *(How many hours did the last visit take, did you take leave, and which part caused the most stress?)*
5. **Artifact Capture Test (Last 3 Minutes Only):** Show 1 redacted mock medication bag or ask them to pull up a recent anonymized photo if they already take pill photos in LINE: *"ถ้าให้ถ่ายรูปซองยาแบบนี้ส่งเข้า LINE เพื่อแปลงเป็นตารางเช้า-กลางวัน-เย็น-ก่อนนอน คิดว่าจะติดขัดตรงไหน?"* *(Probe friction—lighting, privacy fear, number of bags, trust—rather than asking "do you like it?").*

### 3.3 Outpatient Pharmacists, OPD Nurses & Clerks (`15 min`)
1. **Repeat Clarification Volume (Pharmacists/Nurses):** *"ในหนึ่งวัน เจอคนไข้หรือญาติกลับมาถามเรื่องซองยา/วิธีใช้ยาเดิมๆ หรือโทรกลับมาถามบ่อยแค่ไหน? คำถามไหนเจอบ่อยที่สุด?"* *(In a typical day, how often do patients/relatives come back or call confused about labels or prep? Which questions repeat most?)*
2. **Current Discharge/Label Constraints:** *"ข้อจำกัดของฉลากยาหรือใบนัดที่โรงพยาบาลพิมพ์ออกมาตอนนี้คืออะไร (ขนาดตัวอักษร คำย่อ ภาษา หลายคลินิก)?"* *(What breaks down with the printed drug stickers or appointment slips today—font size, abbreviations, language, multi-clinic overlap?)*
3. **Sabotage & Second-Screen Check:** *"ถ้ามีระบบใหม่ที่ขอให้พยาบาลหรือเภสัชกรกดยืนยันในหน้าจอแยกอีก 1 แท็บระหว่างชั่วโมงเร่งด่วน คิดว่าจะรอดเกิน 3 วันไหม? ทำไม?"* *(If a new tool asked nurses/pharmacists to click confirm in a second browser tab during morning rush, would it survive 3 days? Why or why not?)*
4. **Patient-Initiated Boundary:** *"ถ้าเป็นระบบที่คนไข้หรือญาติถ่ายรูปซองยาเองที่บ้าน/หน้าห้องยา โดยโรงพยาบาลไม่ต้องต่อ HIS และไม่ต้องให้เจ้าหน้าที่กดอะไร จะมีปัญหาความถูกต้องหรือความเสี่ยงตรงไหนบ้าง?"* *(If patients/families scan their own bags with zero HIS link and zero staff clicks, where could errors or clinical risks still happen?)*

### 3.4 OPD Physicians (`10–15 min`)
1. **Medication Reconciliation Blindness:** *"ในคาบตรวจ OPD ที่คนไข้เยอะ คนไข้มักจำยาเดิมหรือยาที่คลินิกอื่นเปลี่ยนได้แม่นแค่ไหน? เสียเวลาซักยาเฉลี่ยกี่นาทีต่อเคส?"* *(During busy OPD sessions, how accurately do patients recall prior meds or changes from other clinics? How much time is lost reconstructing med lists?)*
2. **Pre-Visit & Post-Visit Failure Modes:** *"เคสไหนที่คนไข้เตรียมตัวมาผิด (เช่น ไม่ได้งดน้ำงดอาหาร หรือไม่หยุดยาตามสั่ง) หรือกลับไปแล้วเกิดปัญหาจากความเข้าใจผิดเรื่องยา?"* *(Which cases fail due to wrong pre-visit prep or post-visit medication misunderstanding?)*
3. **Trust & Liability Red Lines:** *"ถ้าคนไข้ถือสรุปตารางยาที่เครื่องมือข้างนอกช่วยจัดมาให้ดู คุณหมอต้องการเห็นอะไรควบคู่ด้วย (เช่น รูปฉลากจริง ชื่อสามัญทางยา) ถึงจะกล้าเชื่อถือโดยไม่กลัวข้อมูลผิด?"* *(If a patient brings an externally generated med schedule, what provenance—like raw bag photos or generic names—must be attached so you trust it?)*

### 3.5 Hospital IT / Admin / Payer Decision-Makers (`15 min`)
1. **Procurement & Budget Reality:** *"สำหรับงบประมาณปีนี้ ปัญหาฝั่ง OPD ข้อไหนที่ผู้บริหารยอมจ่ายจริง (ลดความแออัด, ลด Medication Error/Readmission, เพิ่มคะแนน NPS เอกชน, หรือลดสายโทรถาม)?"* *(Which OPD pain actually has budget priority—crowding, med errors/readmissions, private NPS, or call deflection?)*
2. **HIS & PDPA Boundaries:** *"ถ้าโซลูชันต้องการเชื่อมต่อ `HOSxP` / `TrakCare` / `SSB` เทียบกับแบบ `Zero-HIS` (คนไข้สแกนเองผ่าน LINE) แบบไหนผ่านการพิจารณาด้าน CII/PDPA ได้เร็วกว่า และติดเงื่อนไขอะไร?"* *(Comparing HIS integration vs. patient-initiated Zero-HIS over LINE, which clears CII/PDPA review faster and what blockers remain?)*
3. **Willingness-to-Pay Probe:** *"ถ้าพิสูจน์ได้ว่าช่วยลดความสับสนเรื่องยาหรือเพิ่มความพึงพอใจคนไข้สูงอายุ หน่วยงานแบบไหนควรเป็นผู้จ่าย (โรงพยาบาลเอกชน, ประกันสุขภาพ, ร้านยาเครือข่าย, หรือตัวญาติผู้ป่วยเอง)?"*

### 3.6 "What NOT to Ask" Anti-Bias Checklist
* ❌ *"Would you pay 99 THB/month for CareFlow AI?"* → Ask instead: *"How much did you spend on transport, pillboxes, or private pharmacy re-visits last time something went wrong?"*
* ❌ *"Do you think AI can read your pill bags accurately?"* → Ask instead: *"Show me how you read this sticker right now—which line is hardest to understand?"*
* ❌ *"Would you like a live wait-time countdown?"* → Ask instead: *"Last time you waited >2 hours, what did you do while waiting and did you miss any call?"*

---

## 4. Passive OPD Observation & Paper-Artifact Audit Protocol

Alongside interviews, complete **2–3 passive 2-hour observation sessions** in public spaces (with facility permission where required; **zero photography of patients or faces**):

### 4.1 Passive Flow & Friction Tally Sheet
Track counts (purely anonymous tallies, no personal identifiers) over 60-minute blocks at **(a) Registration/Kiosk Zone** and **(b) Outpatient Pharmacy Pickup Hall**:
* **Kiosk Abandonment Count:** How many elderly/accompanied visitors attempt a kiosk vs. abort and ask a guard/volunteer or join the manual counter?
* **Pharmacy Clarification Tally:** How many patients return to the pharmacy counseling window *after* receiving their bags to re-ask timing/meal rules?
* **Caregiver Presence Ratio:** Out of `30` consecutive elderly-appearing outpatients exiting pharmacy, how many are **(1) alone**, **(2) with an adult-child/younger caregiver**, or **(3) with an elderly spouse**?
* **Phone Usage at Exit:** How many caregivers photograph medication bags or `ใบนัด` slips immediately at the lobby/bench?

### 4.2 Anonymized Paper-Artifact Audit Checklist (For Realistic OCR & UX Design)
Collect **15–30 fully redacted/blank sample artifacts** (e.g., family members' expired/completed old pill bags with all name/HN strips blacked out/cut off, or blank hospital demonstration templates):

| Artifact Type | Attributes to Measure & Log |
| :--- | :--- |
| **Medication Bag Thermal Stickers (`ซองยา`)** | Sticker dimensions; font size (pt) of dosing line vs. drug name; print contrast/fading; Thai-only vs. bilingual Thai/English drug names; shorthand codes (`1x2 pc`, `prn`, `hs`, `ก่อนอาหาร 30 นาที`); presence of hospital QR/barcodes. |
| **Appointment Slips (`ใบนัด`)** | Paper size & thermal vs. laser print; clarity of fasting/med-hold rules; visibility of clinic building/floor vs. cryptic codes (`OPD MED 2`); presence of multi-clinic conflicting dates. |
| **Routing / Queue Slips (`ใบนำทาง` / บัตรคิว)** | Number of separate slips stapled together per visit; presence of plain-Thai explanations vs. English acronyms (`Lab`, `X-Ray`, `Cashier`, `Refer`). |
| **Discharge / Referral Summaries (`ใบสรุปอาการ` / `ใบส่งตัว`)** | Density of clinical abbreviations; whether stopped/changed medications are clearly flagged vs. buried in full active lists. |

---

## 5. Quantitative Validation Scorecard & Go / Pivot / Kill Gates

After completing `n ≥ 22` interviews + `30` redacted artifact audits, score all four core hypotheses before building the Harvard HSIL 2027 MVP:

| Validation Gate | Primary Metric | **GO** (Proceed as Planned) | **PIVOT** (Adjust Wedge/Channel) | **KILL** (Abandon Wedge) |
| :--- | :--- | :--- | :--- | :--- |
| **Gate 1: Medication & Prep Pain (`H1`)** | % of real patient/caregiver dyads reporting `≥1` concrete dosing, meal-timing, med-change, or fasting prep confusion in past 3 months. | **≥60%** of dyads confirm recurring confusion or caregiver handoff errors. | **30%–59%** (pain concentrated only in narrow subgroups like post-op/polypharmacy `≥5` drugs → narrow target cohort). | **<30%** report confusion (printed Thai labels already clear enough). |
| **Gate 2: Caregiver LINE Capture & Elder Parity (`H2`)** | % of caregivers able to photograph 3 redacted drug bags & verify extracted slots in **<3 minutes**; % rating audio/large-print paper output useful (`≥4/5`). | **≥70%** complete capture smoothly & want sibling-share + elder card. | Caregivers resist photo upload due to privacy/effort → **Pivot** to pharmacist/clinic-side standardized QR export at exit. | **<35%** caregiver adoption or elders reject caregiver-mediated cards entirely. |
| **Gate 3: Real-World Thai Sticker OCR (`H3`)** | End-to-end extraction accuracy (`drug name + qty + meal timing + frequency`) across `30` redacted real Thai hospital drug bags + caregiver 1-tap verify. | **≥90%** verified accuracy (raw OCR `≥80%` + easy 1-tap fix). | **65%–89%** accuracy (thermal fade/handwriting breaks OCR → restrict MVP to structured pharmacy templates/QR or curated top-50 NCD drugs). | **<65%** accuracy on printed stickers with high error rate on dosing quantities. |
| **Gate 4: Zero Staff Tax & Buyer Path (`H4`)** | `0` interviewed nurses/pharmacists flagging added clerical burden; `≥2` credible payer/pilot leads (private OPD, pharmacy chain, insurer, or ≥30% caregiver WTP). | **100%** zero-staff-click acceptance + **≥2** clear pilot/payer paths. | Staff accept zero-click model, **but** hospitals won't pay → **Pivot** to B2C caregiver freemium / community pharmacy / insurer/CSR sponsorship. | Clinicians warn of severe patient-safety risk even with human verify, **and** zero payers exist. |
