# Phase 6 Stakeholder Interview Kit & Field Discovery Protocol: ClearLoop

**Document:** `research/phase6/12_STAKEHOLDER_INTERVIEW_KIT.md`  
**Role:** P6-2 — Stakeholder Research & Validation Designer (Phase 6, Harvard HSIL Hackathon 2027)  
**Locked MVP Scope (Use Case A):** Signed conventional radiology reports with explicit clinician-documented follow-up recommendations (excluding raw NHSO AI-CXR screening pixel interpretation).  
**Current Field Status:** **Zero interviews conducted, zero hospital partnerships signed, and zero empirical data collected to date.** This document is a pre-field research instrument designed to prevent confirmation bias, leading questions, and PDPA violations.

---

## 1. Ground Rules: Neutrality, Non-Leading Design & Open-Owner Discovery

To generate credible evidence rather than polite validation, every researcher conducting discovery interviews must follow five non-negotiable standards:

1. **Zero Solution Pitching:** Never mention `ClearLoop`, AI extraction, dashboards, alerts, or any proposed software workflow before or during the interview questions. Participants must describe their real world unprompted.
2. **No Hypothetical Feature or Willingness-to-Use Questions:** Anchor every prompt in **the most recent concrete case, shift, report, or referral** (e.g., *"Walk me through the last abnormal report you signed off"*). Ask strictly about past and current behavior rather than hypothetical software features, future adoption intent, or speculative pricing.
3. **Do Not Assume Follow-Up Ownership:** Earlier strategy drafts hypothesized that Hospital Quality/Referral Nurse Coordinators (`ศูนย์ประสานงานส่งต่อ`) or TB/NCD nurses own radiology follow-up tracking. **Field researchers must treat ownership as an open empirical question.** Ask neutrally *who* actually receives, reads, tracks, orders, and escalates pending follow-ups—and accept answers showing that doctors, ward clerks, radiology secretaries, or nobody currently owns the step.
4. **Counter Thai Politeness & Acquiescence Bias (`เกรงใจ`):** Clinicians and patients in Thailand frequently give accommodating answers to students. Use third-person operational framing (*"Where do cases typically stall on a busy Tuesday?"*) and actively ask for **disconfirming cases** (*"Tell me about a time a follow-up completed smoothly—what made that case work?"*).
5. **Zero Clinical Advice:** Field researchers must never interpret a patient's symptoms, radiology report, or appointment urgency. If a patient participant expresses urgent confusion about an active scan or result, advise them immediately to contact their ordering clinic, hospital referral desk, or Thailand's NHSO hotline (`1330`) / emergency line (`1669`).

### Interviewer Behavior Checklist (Clean Rules)

| Dimension | Do (Behavioral Standard) | Don't (Bias Trap to Avoid) |
|---|---|---|
| **Opening Frame** | Introduce the study as understanding how imaging results and follow-up plans move between departments and patients after a report is signed. | Describe any product idea, automation concept, or perceived gap before the participant speaks. |
| **Question Anchor** | Ask about the most recent specific report, clinic session, or patient visit and reconstruct the exact sequence of tools and people involved. | Ask general opinion questions, hypothetical future-adoption questions, or feature-rating prompts. |
| **Ownership Discovery** | Ask *"Once that report is signed, whose responsibility does the next step become, and how do they find out?"* | Presume that nurses, coordinators, or any single clinic owns radiology follow-up tracking. |
| **Artifact Inspection** | Ask to see blank templates, column headers, or redacted process maps if willingly offered. | Ask to see real patient lists, identifiable LINE chat threads, or active HN records. |
| **Disconfirmation** | Explicitly probe for times the current process catches everything cleanly and asks what makes a breakdown rare vs. routine. | Ignore or rationalize away participants who say follow-up works reliably today. |

---

## 2. Five Neutral, Non-Leading Stakeholder Interview Guides

All guides below focus strictly on **Use Case A**: signed conventional radiology reports (CXR, CT, Ultrasound, MRI) containing follow-up recommendations or clinically actionable findings. Each question is provided in natural Thai for field use alongside an exact English translation.

---

### Guide 1: Radiologists (`รังสีแพทย์ — รพศ. / รพท. / รพ.มหาวิทยาลัย / เอกชน / Teleradiology`)

- **Objectives:** Understand how follow-up recommendations and diagnostic uncertainty are worded and dictated in real Thai/English reports; map existing critical-result vs. non-critical incidental notification channels; identify whether radiologists experience alert fatigue or closed-loop blindness after sign-off; test whether existing registries already solve loop closure.
- **Recommended Duration:** `15–20 minutes` (respect clinical reading schedules).

#### Core Non-Leading Behavioral Questions (9)
1. **Recent Actionable Report Walkthrough:** *"รบกวนคุณหมอเล่าถึงเคสล่าสุดที่อ่านผลภาพถ่ายรังสี (เช่น CXR หรือ CT) แล้วเจอความผิดปกติที่ต้องนัดตรวจซ้ำหรือตรวจเพิ่มเติม พอคุณหมอพิมพ์และ Sign-off รายงานเสร็จแล้ว ขั้นตอนหลังจากนั้นเกิดอะไรขึ้นต่อครับ/ค่ะ?"*  
   *(Walk me through the most recent imaging case you read where there was an abnormality needing repeat or additional workup—once you dictated and signed off the report, what happened next?)*
2. **Language & Follow-Up Wording Habits:** *"เวลาคุณหมอเขียนแนะนำให้ติดตามผล (เช่น แนะนำ repeat CT 3 เดือน หรือ correlate clinically) ปกติคุณหมอเลือกใช้ภาษาไทย ภาษาอังกฤษ หรือปนกัน และมักใส่คำแนะนำไว้ในส่วน Findings หรือ Impression มากกว่ากันครับ/ค่ะ?"*  
   *(When documenting a follow-up recommendation, do you typically write in Thai, English, or mixed phrasing—and where in the report does it usually sit, Findings vs. Impression?)*
3. **Explicit Timeframe vs. Hedged Wording:** *"มีสถานการณ์แบบไหนบ้างครับ/ค่ะ ที่คุณหมอระบุกรอบเวลาชัดเจน (เช่น 3 เดือน 6 เดือน) เทียบกับกรณีที่เขียนเป็นคำแนะนำเชิงสังเกตอาการหรือให้แพทย์เจ้าของไข้พิจารณาเอง?"*  
   *(Under what circumstances do you specify an exact timeframe vs. writing open-ended wording leaving timing to the ordering clinician?)*
4. **Urgent vs. Non-Urgent Communication Channels:** *"สำหรับผลตรวจที่ต้องแจ้งด่วนมาก (Critical results) กับผลที่พบโดยบังเอิญแต่ยังไม่ด่วน (Incidental findings ที่ต้องนัดติดตามใน 1–6 เดือน) ช่องทางแจ้งแพทย์ผู้สั่งตรวจของโรงพยาบาลตอนนี้ต่างกันอย่างไรครับ/ค่ะ?"*  
   *(How do hospital notification pathways differ today between urgent critical results and non-urgent incidental findings needing 1–6 month follow-up?)*
5. **Teleradiology / Outsourced Reading Handoff (If Applicable):** *"ในกรณีที่อ่านผลจากระยะไกลหรือส่งผลข้ามระบบ เวลาเจอผลที่ต้องติดตามต่อ วิธีส่งสัญญาณกลับไปที่โรงพยาบาลต้นทางทำอย่างไร และเคยเจอปัญหาการสื่อสารตกหล่นตรงไหนไหมครับ/ค่ะ?"*  
   *(When reading remotely or across facilities, how is a follow-up need signaled back to the originating hospital, and where have handoffs broken down?)*
6. **Feedback on Loop Closure:** *"หลังจากคุณหมอ Sign-off รายงานไปแล้ว คุณหมอมีวิธีรู้ไหมครับ/ค่ะ ว่าคนไข้คนนั้นได้มาตรวจซ้ำตามที่แนะนำจริงหรือไม่? ครั้งล่าสุดที่คุณหมอเพิ่งมาเห็นทีหลังว่าคนไข้หลุดนัดไปนานแล้ว เกิดอะไรขึ้นในเคสนั้น?"*  
   *(After you sign a report, do you ever learn whether the patient actually completed the recommended test? Think of the last time you noticed later that a recommended follow-up had been missed—what happened?)*
7. **Alert / Call-Back Burden on Radiologists:** *"ในแต่ละสัปดาห์ คุณหมอต้องเสียเวลาโทรแจ้งผลหรือตามเรื่องผลผิดปกติเองบ่อยแค่ไหน และขั้นตอนไหนของระบบแจ้งผลปัจจุบันที่สร้างภาระหรือรบกวนเวลาอ่านฟิล์มมากที่สุด?"*  
   *(Each week, how often do you personally call clinics to flag abnormal results, and which part of current result communication creates the biggest burden or interruption?)*
8. **Comparison Across Visits (Prior Exams):** *"เวลาอ่านเคสที่มีฟิล์มเก่าเทียบ (เช่น ก้อนเดิมเมื่อปีที่แล้ว) คุณหมอพบปัญหาอะไรบ่อยที่สุดในการค้นหารายงานเก่าหรือดูว่าเคยมีการนัดติดตามมาก่อนหรือไม่?"*  
   *(When comparing against prior imaging, what difficulties come up most often when retrieving prior reports or checking whether a previous follow-up was already planned?)*
9. **Disconfirming / Smooth-Loop Example:** *"มีกรณีหรือแผนกไหนไหมครับ/ค่ะ ที่พอคุณหมอแนะนำให้ติดตามผลแล้ว มั่นใจได้แทบ 100% ว่าคนไข้จะไม่หลุด? ระบบหรือคนตรงนั้นเขาทำอย่างไรต่างจากจุดอื่น?"*  
   *(Are there specific clinics or workflows where, once you write a follow-up recommendation, you feel confident the patient will nearly always complete it? What makes that setting work?)*

#### Neutral Follow-Up Probes
- *"คำว่า 'ติดตาม' หรือคำแนะนำแบบสั้นๆ ที่คุณหมอและทีมมักพิมพ์เป็นตัวย่อในรายงานมีคำไหนที่ใช้บ่อยที่สุด?"* *(Which specific shorthand phrases or abbreviations appear most often in your department's reports?)*
- *"ตอนที่โทรแจ้งผลแล้วไม่เจอแพทย์ผู้สั่งตรวจ พยาบาลหรือเจ้าหน้าที่คนไหนเป็นคนรับเรื่องต่อแทน?"* *(When a phone call doesn't reach the ordering doctor, which specific role takes the message?)*

#### Disconfirmation Signals (Radiologist Hypothesis Falsified If Observed)
- Radiologists report that an existing PACS/RIS critical-and-incidental result log already tracks all non-urgent 3–6 month recommendations with routine audit closure.
- Radiologists consistently state they deliberately omit follow-up recommendations in prose or communicate nearly everything verbally during multidisciplinary conferences instead of reports.
- Radiologists report zero awareness of missed follow-ups because clinic tracking reliably returns patients for scheduled comparison scans.

---

### Guide 2: Referral / Quality Nurses & Clinic Coordinators (`พยาบาลศูนย์ประสานงานส่งต่อ / พยาบาล HA / พยาบาลคลินิก OPD-TB-NCD`)

- **Objectives:** **Empirically verify whether nurses or coordinators actually receive, view, or own radiology follow-up lists** (without assuming they do); map real-world Excel, paper logbook, and LINE workarounds; observe how long tracking takes and why cases drop; understand community/`รพ.สต.`/`อสม.` handoff realities.
- **Recommended Duration:** `20–25 minutes`.

#### Core Non-Leading Behavioral Questions (10)
1. **Actual Scope of Daily Tracking (Open-Owner Test):** *"ในงานประจำวันของพี่/คุณพยาบาล ตอนนี้มีหน้าที่ต้องติดตามรายการผู้ป่วยกลุ่มไหนบ้างครับ/ค่ะ และสำหรับผลเอกซเรย์หรือผล CT ที่มีคำแนะนำให้นัดตรวจซ้ำ รายชื่อพวกนี้ส่งมาถึงทีมพยาบาลหรือศูนย์ส่งต่อโดยตรงไหม หรืออยู่ที่ใคร?"*  
   *(In your daily role, which patient lists are you actually responsible for tracking—and for radiology/CT reports recommending follow-up, do those cases come to your nursing/referral desk directly, or do they stay elsewhere?)*
2. **Most Recent Abnormal Imaging Follow-Up Walkthrough:** *"ลองนึกถึงเคสล่าสุดที่พี่/คุณพยาบาลต้องช่วยตามคนไข้ที่มีผลตรวจภาพถ่ายรังสีผิดปกติให้กลับมาตรวจซ้ำหรือส่งต่อไปโรงพยาบาลอื่น พี่รู้เรื่องเคสนี้ได้อย่างไรตั้งแต่ต้น จนถึงวันที่คนไข้ได้ตรวจจริงหรือหลุดนัดไป?"*  
   *(Think of the most recent case where you had to track down a patient with an abnormal imaging report for repeat workup or referral—how did that case first reach you, and what happened step-by-step until completion or drop-off?)*
3. **Tools & Informal Workarounds Used Today:** *"ตอนนี้หน้างานใช้อะไรจดและเช็กสถานะเคสที่รอตรวจซ้ำหรือรอส่งต่ออยู่ครับ/ค่ะ (เช่น สมุดทะเบียน, Excel, HIS, โพสต์-อิท, กลุ่ม LINE ภายใน) ขอให้ช่วยเล่าโครงสร้างคอลัมน์หรือขั้นตอนการลงข้อมูลคร่าวๆ โดยไม่ต้องเปิดข้อมูลคนไข้จริงนะครับ/คะ"*  
   *(What tools do you actually use today to record and check pending repeat exams or referrals—logbooks, Excel, HIS, paper notes, internal LINE groups? Describe the general fields/steps without showing any real patient data.)*
4. **Time Burden & Bottleneck Step:** *"ในหนึ่งวันหรือหนึ่งสัปดาห์ งานไล่เช็กและตามเคสเหล่านี้ใช้เวลาประมาณกี่นาทีหรือกี่ชั่วโมง และขั้นตอนไหนที่เสียเวลาหรือต้องทำซ้ำซ้อนมากที่สุด?"*  
   *(In a typical day or week, roughly how much time goes into checking and chasing pending follow-up cases, and which step takes the most repetitive effort?)*
5. **How Cases Fall Through the Cracks:** *"จากประสบการณ์จริง เคสที่นัดตรวจติดตามผลรังสีหรือส่งต่อไปที่อื่นแล้ว 'หลุด' หรือไม่ได้มาตรวจตามกำหนด ส่วนใหญ่มักหลุดตรงรอยต่อไหนมากที่สุด?"*  
   *(In your experience, at which exact handoff do scheduled radiology follow-ups or referrals most commonly drop before completion?)*
6. **Confirming Whether the Test Actually Happened:** *"หลังจากส่งใบส่งตัว (`ใบส่งตัว`) หรือนัดคนไข้ไปตรวจ CT/เสมหะแล้ว พี่รู้ได้อย่างไรว่าคนไข้ไปตรวจเสร็จจริงแล้ว หรือยังไม่ได้ไป? ต้องรอคนไข้กลับมาบอกเองหรือเปิดเช็กจากระบบไหน?"*  
   *(After issuing a referral slip or booking a repeat CT/sputum test, how do you verify whether the patient actually completed it—do you wait for the patient to return, or check a specific system?)*
7. **Escalation When a Patient Doesn't Show Up:** *"ถ้าถึงกำหนดนัดแล้วคนไข้ยังไม่มาตรวจหรือติดต่อไม่ได้ ปกติพี่ทำอย่างไรต่อครับ/ค่ะ โทรกี่ครั้ง ใครเป็นคนโทร และมีส่งต่อให้แพทย์หรือ `รพ.สต.` / `อสม.` ช่วยตามไหม?"*  
   *(When an overdue date passes and a patient hasn't shown up or answered, what happens next—how many call attempts, who calls, and when do doctors, subdistrict clinics, or VHVs get involved?)*
8. **Data Privacy & LINE / Paper Friction:** *"เวลาต้องส่งต่อข้อมูลนัดหรือตามเคสข้ามแผนกหรือข้ามโรงพยาบาล มีข้อกังวลหรือข้อจำกัดเรื่องข้อมูลส่วนบุคคล (PDPA) หรือระเบียบโรงพยาบาลอะไรบ้างที่ทำให้ทำงานลำบากขึ้น?"*  
   *(When coordinating follow-ups across departments or facilities, what privacy/PDPA rules or hospital policies affect how your team communicates today?)*
9. **Volume of Benign vs. Urgent Follow-Ups:** *"ในแต่ละสัปดาห์ มีเคสผลตรวจที่ผิดปกติเล็กน้อยหรือไม่เร่งด่วนปนเข้ามาจนทำให้แยกเคสเร่งด่วนลำบากไหมครับ/ค่ะ ปกติแยกแยะความเร่งด่วนกันอย่างไร?"*  
   *(Each week, do minor or non-urgent findings mix into your queue and make urgent cases harder to spot? How do you currently prioritize them?)*
10. **Disconfirming / Ownership Boundary Probe:** *"ถ้าพูดกันตรงๆ งานติดตามผล CT หรือผลเอกซเรย์ที่แพทย์สั่งไว้นาน 3–6 เดือน ในบริบทของโรงพยาบาลนี้ ควรเป็นหน้าที่ของฝ่ายไหนกันแน่ และเคยมีโครงการหรือแบบฟอร์มติดตามที่ทำแล้วเลิกใช้ไปไหมครับ/ค่ะ เพราะอะไร?"*  
   *(Candidly, in this hospital's reality, which department or role actually owns 3–6 month radiology follow-ups—and have previous tracking logs or projects been abandoned here, and why?)*

#### Neutral Follow-Up Probes
- *"ระหว่างผลตรวจของผู้ป่วยใน (IPD) กับผู้ป่วยนอก (OPD/ER) อันไหนที่ตามยากกว่ากันในปัจจุบัน?"* *(Between inpatient discharge and OPD/ER visits, which setting loses more imaging follow-ups today?)*
- *"เวลาประสานงานกับ `รพ.สต.` หรือ `อสม.` ปกติส่งข้อมูลอะไรให้เขาไปช่วยตามคนไข้?"* *(When asking `รพ.สต.` or `อสม.` to locate a patient, what exact details are shared with them?)*

#### Disconfirmation Signals (Nurse-Ownership Hypothesis Falsified If Observed)
- Referral/Quality nurses state they **only** handle active inter-hospital transfers (`ใบส่งตัว` already ordered by a doctor) and have **zero visibility or mandate** over signed radiology reports waiting for an initial follow-up order.
- Clinic nurses report zero spare bandwidth (`0 minutes/day`) and state that any post-report tracking sits strictly with ordering physicians or medical records clerks.
- The hospital already runs an automated HIS/RIS worklist that nurses check daily with high satisfaction and minimal drops.

---

### Guide 3: Hospital Administrators / HA Quality Leads / IT-DPO (`ผู้อำนวยการ / รองฯ ฝ่ายการแพทย์ / หัวหน้างานคุณภาพ HA / ฝ่าย IT-DPO`)

- **Objectives:** Assess executive urgency (medico-legal risk, HAI/Patient Safety Goals, cancer/TB KPIs); identify IT, PDPA, NCSA CII, and procurement blockers; understand why hospitals reject standalone third-party tools; test feasibility of read-only report/order exports from existing HIS (`HOSxP`, `SSB`, `TrakCare`).
- **Recommended Duration:** `15–20 minutes`.

#### Core Non-Leading Behavioral Questions (9)
1. **Top Diagnostic Safety & HA Priorities:** *"ในปีงบประมาณนี้ ในมุมของงานคุณภาพ (HA) และความปลอดภัยของผู้ป่วย (Patient Safety Goals) ประเด็นเรื่องการติดตามผลตรวจทางรังสีหรือผลแล็บผิดปกติ (Closed-loop communication of test results) อยู่ลำดับความสำคัญระดับไหนของโรงพยาบาลครับ/ค่ะ?"*  
   *(This fiscal year, under Hospital Accreditation and Patient Safety Goals, how high a priority is closed-loop communication of abnormal radiology or lab results?)*
2. **Recent Incident / Near-Miss Review:** *"ในช่วง 1–2 ปีที่ผ่านมา เคยมีเคสอุบัติการณ์ (Incident / Near-miss) หรือข้อร้องเรียนที่เกิดจากการที่ผู้ป่วยไม่ได้รับการตรวจติดตามผลรังสีทันเวลาไหมครับ/ค่ะ ตอนสอบทานสาเหตุ (RCA) พบว่าติดขัดตรงจุดไหน?"*  
   *(In the past 1–2 years, has the hospital reviewed an incident or near-miss involving a delayed or missed radiology follow-up? When doing root-cause analysis, where did the process break?)*
3. **Current Accountability Charter:** *"ตามนโยบายหรือแนวทางปฏิบัติของโรงพยาบาลตอนนี้ หากมีผลเอกซเรย์หรือ CT แนะนำให้ตรวจซ้ำใน 3 เดือน ใครคือผู้รับผิดชอบหลักในการตรวจสอบว่าคนไข้ได้กลับมาตรวจจริง?"*  
   *(Under current hospital policy, when a radiology report recommends a 3-month repeat CT, who holds formal accountability for verifying that the follow-up occurred?)*
4. **Standalone Tool Rejection History:** *"ในอดีต เคยมีซอฟต์แวร์หรือระบบเสริมจากภายนอก (Standalone tools) เข้ามาเสนอใช้ในโรงพยาบาลแล้วไม่ผ่านการอนุมัติหรือถูกเลิกใช้ไปไหมครับ/ค่ะ อะไรคือเหตุผลหลักที่ฝ่ายบริหารหรือหน้างานปฏิเสธ?"*  
   *(In the past, have standalone external software tools been rejected during approval or discontinued after rollout? What were the decisive reasons?)*
5. **HIS Architecture & Export Reality (`HOSxP` / `SSB` / `TrakCare`):** *"สำหรับระบบ HIS ที่โรงพยาบาลใช้อยู่ปัจจุบัน การดึงข้อมูลรายงานผลรังสีและประวัติการสั่งตรวจออกมาแบบ Read-only (เช่น CSV หรือ HL7 รายวัน/รายสัปดาห์) ในทางเทคนิคและนโยบายทำได้ยากง่ายแค่ไหน และติดข้อจำกัดอะไรจาก Vendor หรือฝ่าย IT?"*  
   *(With your current HIS, how feasible technically and policy-wise is a read-only export of radiology report text and follow-up order records—such as daily/weekly CSV or HL7—and what vendor or IT constraints apply?)*
6. **PDPA, NCSA CII & Cloud Residency Rules:** *"เมื่อมีระบบภายนอกที่เกี่ยวข้องกับข้อมูลเวชระเบียนหรือข้อมูลสุขภาพ (PDPA มาตรา 26) เงื่อนไขด้านกฎหมาย พ.ร.บ. ไซเบอร์ (CII) และ DPO ของโรงพยาบาลกำหนดเรื่องการเก็บข้อมูลไว้ในประเทศ หรือ On-premise ไว้อย่างไรบ้าง?"*  
   *(When evaluating external tools touching sensitive health records, what rules do your DPO and NCSA CII cybersecurity standards enforce regarding on-premise deployment vs. domestic Thai cloud hosting?)*
7. **IT Maintenance & Staffing Burden:** *"ฝ่ายสารสนเทศของโรงพยาบาลมีกำลังคนดูแลระบบเพิ่มได้มากน้อยแค่ไหน หากมีโครงการนำร่อง (Pilot) แบบที่ไม่แตะฐานข้อมูลหลักของ HIS ขั้นตอนการอนุมัติใช้เวลากี่เดือนและต้องผ่านคณะกรรมการชุดไหนบ้าง?"*  
   *(What is your IT team's capacity to support an external pilot that does not modify core HIS tables? How many months does governance approval take, and which committees must sign off?)*
8. **Budget & Procurement Pathways:** *"สำหรับเครื่องมือด้านคุณภาพและความปลอดภัยผู้ป่วยที่ช่วยติดตามผลตรวจ ปกติโรงพยาบาลใช้งบประมาณหมวดไหนในการจัดซื้อหรือนำร่อง และเพดานงบประมาณหรือระเบียบจัดซื้อจัดจ้าง (เช่น พ.ร.บ. จัดซื้อฯ) มีข้อจำกัดอย่างไร?"*  
   *(For quality and patient-safety workflow tools, which budget line funds pilots or procurement, and what public procurement thresholds or contracting rules constrain adoption?)*
9. **Disconfirming Reality Check:** *"ในความเห็นของผู้บริหาร อะไรคือความเสี่ยงที่สุดที่อาจทำให้ระบบติดตามผลตรวจล้มเหลว แม้ระบบนั้นจะทำงานทางเทคนิคได้แม่นยำก็ตาม?"*  
   *(From leadership's perspective, what operational or organizational factor is most likely to cause a follow-up tracking initiative to fail even if its technical accuracy is high?)*

#### Neutral Follow-Up Probes
- *"ในแง่การรับรอง HA (เช่น 3P Safety) ตัวชี้วัดการสื่อสารผลตรวจสำคัญตอนนี้โรงพยาบาลเก็บข้อมูลและสุ่มตรวจอย่างไร?"* *(For HA 3P Safety accreditation, how does the hospital currently audit critical/actionable test-result communication?)*
- *"ถ้าเป็นการทำ Audit ย้อนหลังแบบไม่เชื่อมต่อกับคนไข้จริง (De-identified retrospective audit) ต้องผ่านขั้นตอน IRB หรือผู้อำนวยการอย่างไรบ้าง?"* *(What exact IRB or Director sign-off is required for a de-identified retrospective quality audit?)*

#### Disconfirmation Signals (Buyer/Governance Hypothesis Falsified If Observed)
- DPO/IT strictly prohibits **any** read-only text or order CSV/HL7 export leaving the HIS database, even to an on-premise hospital VM.
- Leadership states abnormal follow-up loss is not an executive priority, HA accreditation requires no audit proof for non-critical 3-month incidentals, and zero budget exists outside core HIS vendor contracts.
- Hospital leadership insists any alert or tracking workflow must live strictly inside the existing HIS physician inbox (rejecting external coordinator queues).

---

### Guide 4: Referring / Ordering Physicians (`แพทย์ผู้สั่งตรวจ — ER / OPD / GP / อายุรแพทย์`)

- **Objectives:** Understand how physicians discover (or miss) incidental findings and follow-up recommendations buried in radiology prose during high-volume consultations; verify **who physicians assume owns follow-up** after acute discharge; explore alert fatigue and inbox friction; test what makes planned orders fail.
- **Recommended Duration:** `10–15 minutes`.

#### Core Non-Leading Behavioral Questions (9)
1. **Busy Session Report Review Reality:** *"ในคาบตรวจ OPD หรือเวร ER ที่คนไข้เยอะที่สุด เวลาคุณหมอเปิดดูผลรังสีที่รังสีแพทย์อ่านเสร็จแล้ว ปกติใช้เวลาดูต่อเคสกี่วินาที และมักดูแค่ส่วนไหนของรายงาน (เช่น ดูหัวข้อ Impression อย่างเดียว หรืออ่าน Findings ด้วย)?"*  
   *(During your busiest OPD clinic or ER shift, how many seconds do you typically spend reviewing a signed radiology report, and which part do you usually read—Impression only, or full Findings?)*
2. **Results Returning After Patient Leaves:** *"สำหรับเคส OPD หรือ ER ที่คนไข้กลับบ้านไปแล้วก่อนรังสีแพทย์จะ Sign-off ผลอย่างเป็นทางการ กระบวนการที่ผลนั้นจะกลับมาถึงมือคุณหมอหรือคนไข้ตอนนี้ทำงานอย่างไรครับ/ค่ะ?"*  
   *(When a patient is discharged from ER or leaves OPD before the formal radiology report is signed off, how does that finalized report actually get reviewed and acted upon today?)*
3. **Last Missed or Delayed Incidental Finding:** *"ในช่วง 6 เดือนที่ผ่านมา เคยมีเคสไหมครับ/ค่ะ ที่คนไข้กลับมาตรวจด้วยเรื่องอื่นแล้วเพิ่งเห็นในประวัติว่าผล CT หรือเอกซเรย์ครั้งก่อนมีคำแนะนำให้ติดตามก้อนหรือรอยโรคไว้ แต่ยังไม่ได้ทำต่อ? ตอนนั้นเกิดจากอะไร?"*  
   *(In the past 6 months, have you encountered a patient returning later where a prior CXR/CT report had recommended follow-up that wasn't acted on? What caused it to be missed at the time?)*
4. **Assumed Owner After Discharge (Open-Owner Test):** *"สมมติคุณหมอเจอผลแนะนำให้ทำ CT ซ้ำในอีก 3 เดือน แต่คนไข้ไม่ได้มานอนโรงพยาบาลและวันนี้อาการเฉียบพลันดีขึ้นแล้ว หลังจากเขียนใบนัดหรือแนะนำคนไข้ไป คุณหมอมักคิดว่าใครเป็นคนคอยตามดูว่า 3 เดือนข้างหน้าคนไข้มาตรวจจริง?"*  
   *(Suppose a report recommends a 3-month repeat CT for an acute patient who is otherwise stable for discharge. Once you write an order or advise the patient, who do you assume verifies 3 months later that the scan actually happened?)*
5. **EHR / HIS Alert Fatigue:** *"ในระบบ HIS ที่คุณหมอใช้อยู่ตอนนี้ มีหน้าต่างเด้งเตือน (Pop-up) หรือกล่องข้อความแจ้งเตือนอะไรบ้างครับ/ค่ะ แล้วเวลาเจอแจ้งเตือนเยอะๆ ในชั่วโมงเร่งด่วน ปกติคุณหมอจัดการกับมันอย่างไร?"*  
   *(What pop-up alerts or inbox notifications appear in your HIS today, and how do you handle them during peak consultation hours?)*
6. **Communication Barriers With Patients in Short Consults:** *"ด้วยเวลาตรวจต่อรายที่จำกัด (ไม่กี่นาที) ตอนอธิบายผลพบก้อนเล็กๆ หรือจุดสงสัยที่ต้องนัดติดตามใน 3–6 เดือน อะไรคือจุดที่ยากที่สุดในการทำให้คนไข้เข้าใจและยอมกลับมาตรวจซ้ำ?"*  
   *(Given tight minutes per consult, when explaining a small incidental nodule needing 3–6 month surveillance, what is hardest about getting patients to understand and return?)*
7. **Cross-Clinic / Multi-Doctor Handoff:** *"ในโรงพยาบาลที่มีแพทย์หมุนเวียน (เช่น แพทย์ใช้ทุน/Intern/เวร ER) หรือคนไข้ตรวจหลายคลินิก รอยต่อระหว่างหมอคนที่สั่งตรวจกับหมอคนที่ต้องดูผลนัดติดตามมักเกิดความคลาดเคลื่อนตรงไหนบ่อยที่สุด?"*  
   *(With rotating doctors—interns, ER shifts—or multi-clinic patients, where do handoffs between the ordering doctor and the doctor reviewing the follow-up break down most often?)*
8. **Trust & Provenance in Escalations:** *"หากมีพยาบาลหรือเจ้าหน้าที่ฝ่ายคุณภาพทักมาแจ้งว่ามีคนไข้หลุดนัดติดตามผลรังสี คุณหมอต้องเห็นข้อมูลอะไรประกอบบ้าง (เช่น ประโยคเต็มจากรายงานรังสี วันตรวจเดิม ประวัติสั่งตรวจ) ถึงจะตัดสินใจต่อได้ทันทีในเวลาไม่ถึง 1 นาที?"*  
   *(If a nurse or quality staff member flags an overdue radiology follow-up to you, what exact evidence do you need to see alongside it to make a clinical decision in under a minute?)*
9. **Disconfirming / Existing Safety Net Check:** *"มีเคสหรือกลุ่มโรคแบบไหนที่ระบบปัจจุบันของแผนกคุณหมอจัดการได้รัดกุมอยู่แล้วจนแทบไม่เคยมีคนไข้หลุดติดตาม และอะไรที่ทำให้วิธีนั้นเวิร์ก?"*  
   *(Which clinical pathways or conditions in your department already achieve near-zero lost follow-ups today, and what makes that current workflow effective?)*

#### Neutral Follow-Up Probes
- *"ถ้าผลอ่านของรังสีแพทย์เขียนกำกวม เช่น 'cannot rule out' หรือ 'correlate clinically' ปกติคุณหมอตัดสินใจสั่งตรวจเพิ่มเลยหรือรอประเมินอาการรอบหน้า?"* *(When a report uses hedged wording like "cannot rule out" or "correlate clinically," do you typically order workup immediately or wait to reassess?)*
- *"เคสที่คนไข้ต้องส่งต่อไปทำ CT หรือส่องกล้องที่โรงพยาบาลระดับสูงกว่า คุณหมอรู้ผลย้อนกลับทางไหน?"* *(When referring a patient to a higher-tier hospital for CT or bronchoscopy, how do results return to you?)*

#### Disconfirmation Signals (Physician Hypothesis Falsified If Observed)
- Ordering physicians state they read every full radiology report line-by-line, manually log all 3-month repeat scans in a reliable HIS reminder list, and personally ensure closure.
- Physicians state they *refuse* to let any nurse or coordinator screen, queue, or contact patients regarding imaging follow-up without direct physician initiation for every single case.
- Physicians report that missed post-discharge radiology results are virtually non-existent in their clinic due to low daily patient volume or mandatory post-shift report sign-off queues.

---

### Guide 5: Patients or Patient Representatives (`ผู้ป่วยที่เคยได้รับการนัดตรวจติดตามทางรังสีวิทยา หรือญาติ/ผู้ดูแล`)

- **Objectives:** Understand how follow-up imaging, sputum, or referral instructions are communicated from the patient's perspective; uncover real structural, financial, emotional, and geographic reasons for delays or non-completion (travel cost, lost daily wages, caregiver availability, symptom absence, confusion across hospitals); verify consent and outreach channel preferences.
- **Recommended Duration:** `20–25 minutes` (unhurried pace; ensure zero clinical anxiety and zero PHI collection).

#### Core Non-Leading Behavioral Questions (9)
1. **Last Imaging & Follow-Up Experience Walkthrough:** *"ขออนุญาตรบกวนเล่าถึงครั้งล่าสุดที่ท่าน (หรือคนในครอบครัว) ได้รับการตรวจเอกซเรย์ หรือเอกซเรย์คอมพิวเตอร์ (CT) แล้วหมอหรือพยาบาลบอกให้กลับมาตรวจซ้ำหรือไปตรวจต่อที่อื่น วันนั้นเขาอธิบายให้ฟังว่าอย่างไรบ้างครับ/ค่ะ?"*  
   *(Walk me through the last time you or your family member had a chest X-ray or CT scan where staff said a repeat scan or further test was needed—how was that explained to you that day?)*
2. **Understanding Why & When:** *"ตอนเดินออกจากห้องตรวจวันนั้น ท่านเข้าใจชัดเจนไหมครับ/ค่ะ ว่าต้องไปตรวจอะไรเพิ่ม ที่ไหน และภายในเมื่อไร หรือมีส่วนไหนที่กลับบ้านมาแล้วยังงงๆ อยู่?"*  
   *(Walking out of the clinic that day, how clear was it what extra test was needed, where to go, and by when—or what still felt unclear once you got home?)*
3. **Paper Slips, Referral Forms & Communication Channels:** *"วันนั้นโรงพยาบาลให้เอกสารอะไรกลับมาบ้างครับ/ค่ะ (เช่น ใบนัด ใบส่งตัว ข้อความทางโทรศัพท์) แล้วท่านใช้วิธีไหนจำวันนัดไม่ให้ลืม?"*  
   *(What papers or messages did the hospital give you—appointment slips, referral forms, phone messages—and how did you keep track of the date?)*
4. **Experience With Delays or Missed Appointments:** *"เคยมีสักครั้งไหมครับ/ค่ะ ที่ได้วันนัดตรวจติดตามหรือส่งตัวแล้ว แต่ไม่ได้ไปตามวันนั้น หรือต้องเลื่อนออกไป? เล่าให้ฟังได้ไหมครับ/ค่ะ ว่าเหตุการณ์ครั้งนั้นเกิดจากอะไร?"*  
   *(Has there ever been a time when a follow-up scan or referral was scheduled, and you couldn't make it on that date or had to delay? Tell me specifically what got in the way that time.)*
5. **Travel, Cost & Work-Leave Realities:** *"เวลาต้องเดินทางไปตรวจซ้ำหรือไปโรงพยาบาลจังหวัด ค่าใช้จ่ายแฝง (เช่น ค่ารถ ค่าอาหาร) การลางาน/ขาดรายได้ หรือการหาคนพาไป มีผลต่อการตัดสินใจไปตามนัดมากน้อยแค่ไหนครับ/ค่ะ?"*  
   *(When traveling for a repeat scan or going to a provincial hospital, how much do travel costs, missed daily wages, or finding someone to accompany you affect whether you make the appointment?)*
6. **Waiting When Symptoms Feel Normal:** *"ถ้าหลังตรวจครั้งแรกอาการไอหรืออาการผิดปกติหายไปแล้ว แต่หมอยังนัดอีก 3 เดือนให้มาเอกซเรย์ซ้ำ ความรู้สึกตอนนั้นเป็นอย่างไรบ้างครับ/ค่ะ และคนรอบข้างหรือครอบครัวช่วยตัดสินใจอย่างไร?"*  
   *(If your initial symptoms improved and you felt fine, yet a 3-month repeat scan was scheduled, how did that feel—and how did family members weigh in on whether to go?)*
7. **Who Helps Navigate Between Visits:** *"เวลามีข้อสงสัยเรื่องใบนัด ต้องเลื่อนนัด หรือเตรียมตัวก่อนเข้าเครื่องสแกน ปกติท่านถามใครเป็นคนแรกครับ/ค่ะ (โทรโรงพยาบาล ถาม `รพ.สต.` ถาม `อสม.` แถวบ้าน หรือถามลูกหลาน)?"*  
   *(When unsure about a slip, needing to reschedule, or preparing for a scan, who do you ask first—hospital phone, local `รพ.สต.`, village health volunteer `อสม.`, or family?)*
8. **Outreach & Privacy Comfort Boundaries:** *"ถ้ามีเจ้าหน้าที่โรงพยาบาลหรือ `อสม.` ในชุมชนช่วยติดต่อเตือนเรื่องวันนัดหรือช่วยประสานงานเดินทาง ท่านรู้สึกสบายใจกับการติดต่อแบบไหนมากที่สุด (เช่น โทรศัพท์, LINE ทางการของโรงพยาบาล, SMS, หรือแจ้งผ่านญาติ) และเรื่องอะไรที่ไม่ต้องการให้คนในชุมชนรู้?"*  
   *(If hospital staff or a community health volunteer contacted you to remind or help with appointment logistics, which contact method feels most comfortable, and what health details would you prefer stay strictly private from community contacts?)*
9. **Disconfirming / Positive Experience Probe:** *"มีครั้งไหนที่ต้องไปตรวจติดตามหลายขั้นตอนหรือส่งตัวข้ามโรงพยาบาล แล้วรู้สึกว่าง่ายและไม่หลงขั้นตอนเลยไหมครับ/ค่ะ? วันนั้นมีอะไรหรือใครที่ช่วยทำให้มันง่าย?"*  
   *(Was there a time when a multi-step follow-up or referral across hospitals felt unusually easy and clear? What person or step made it go smoothly?)*

#### Neutral Follow-Up Probes
- *"จากบ้านถึงโรงพยาบาลที่ต้องไปตรวจ CT ใช้เวลาเดินทางไป-กลับประมาณกี่ชั่วโมง และต้องมีคนไปด้วยไหม?"* *(How many hours round-trip is travel to the CT hospital, and does someone need to take time off to go with you?)*
- *"ตอนที่ไม่ได้ไปตามนัดครั้งนั้น มีใครจากโรงพยาบาลโทรมาถามหรือนัดใหม่ให้ไหมครับ/ค่ะ?"* *(When you missed that appointment, did anyone from the hospital call to check in or rebook?)*

#### Disconfirmation Signals (Patient-Barrier Hypothesis Falsified If Observed)
- Patients consistently report clear verbal and written instructions, low friction rescheduling, zero cost/transport hurdles, and routine proactive call-backs from the hospital whenever an appointment is missed.
- Patients report strong discomfort with *any* VHV (`อสม.`) involvement—even purely logistical scheduling without clinical details—preferring strictly hospital-only telephone calls or family-only communication.

---

## 3. Realistic Student Recruitment & Outreach Plan in Thailand

**Non-Fabrication Notice:** As of Phase 6 preparation, **0 interviews have been completed** and **0 hospital partnerships exist**. All channels below represent realistic outreach paths for a Thailand-based university/hackathon team.

### 3.1 Practical Recruitment Channels (No Cold-Calling Executives Blindly)

| Target Cohort | Realistic Student Outreach Channels in Thailand | Target Sample (Initial Discovery) |
|---|---|---|
| **Radiologists (Guide 1)** | - University teaching hospital radiology resident/fellow clubs & academic rounds (e.g., Siriraj, Ramathibodi, Chulalongkorn, Chiang Mai, Khon Kaen, PSU alumni networks)<br>- Thai medical alumni working as junior radiologists in provincial (`รพท.`) or private imaging centers | `2–3` interviewees across at least 2 hospital settings |
| **Referral / Quality / Clinic Nurses (Guide 2)** | - Nursing student & alumni associations connected to `ศูนย์ประสานงานส่งต่อ` (Referral Centers), Quality/HA units, or TB/OPD clinics<br>- District/provincial public health seminars (`สสจ.` / HA forums) via faculty advisor introductions | `3–4` interviewees (mix of `รพช.`, `รพท.`, and university/private clinics) |
| **Hospital Admins / HA / IT-DPO (Guide 3)** | - Faculty advisor introductions to Hospital Quality (HA) leads, deputy directors, or `HOSxP` hospital IT administrators<br>- Thai Health Informatics / open-source `HOSxP` practitioner communities | `2–3` interviewees (including at least 1 IT/DPO voice) |
| **Ordering Physicians (Guide 4)** | - Medical alumni networks (`แพทย์ใช้ทุน` / Interns / GP / ER / Internal Medicine residents) working in MOPH community and provincial hospitals | `3–4` interviewees across OPD and ER shifts |
| **Patients / Caregivers (Guide 5)** | - Public health & patient advocacy groups (e.g., lung-health, chronic-care, or cancer peer support groups)<br>- Community elder clubs or non-clinical civic networks via community coordinators (never recruiting inside active clinic exam rooms without formal approval) | `4–6` interviewees (including rural/provincial UCS patients or caregivers) |

### 3.2 Phased Outreach Cadence (3-Week Discovery Sprint)
- **Week 1 (Warm Alumni & Advisor Intros):** Send short, non-commercial Thai/English academic discovery requests (`15–20 min` optional coffee/Zoom chat on radiology communication workflows) through faculty advisors and medical/nursing student alumni networks.
- **Week 2 (Snowball Sampling & Role Diversification):** At the end of each interview, ask: *"Who else inside a typical hospital touches this handoff after a report is signed?"* Use snowball referrals specifically to reach **non-obvious owners** (e.g., medical-record clerks, TB clinic nurses, or `รพ.สต.` coordinators).
- **Week 3 (Saturation Check & Rural/Private Contrast):** Balance initial university-hospital convenience samples with at least 2 provincial/community (`รพท.`/`รพช.`) voices so findings do not reflect only well-staffed Bangkok academic centers.

### 3.3 IRB / Ethics Awareness & Boundaries
- **Workflow & UX Discovery vs. Human Subjects Research:** Informal, anonymous, non-PHI qualitative conversations with consenting adults about general professional workflows or personal recollections (with **zero** medical record access, **zero** patient interventions, and **zero** identifiable data) serve as exploratory product/design discovery.
- **Hard Red Line Requiring Formal IRB Approval:** Before accessing *any* hospital clinical database, viewing *any* real patient radiology reports (even de-identified hospital extracts), recruiting patients inside hospital premises as research subjects, or running any retrospective/prospective evaluation, the team **must obtain formal Institutional Review Board (IRB) / Ethics Committee approval and Hospital Director/DPO authorization**.
- **Institutional Attribution Rule:** Never name an interviewee's hospital publicly in hackathon slides or reports without explicit written institutional permission; label quotes strictly by anonymized tier (e.g., `RN-02, Provincial MOPH Hospital`).

### 3.4 Explicit Non-Fabrication Policy
1. Every interview claim cited in future Phase 6/hackathon outputs must trace directly to a saved, anonymized field-note file (`research/phase6/notes/<RoleCode>-<NN>.md`).
2. Never round, extrapolate, or inflate small sample counts into population percentages (always write exact counts such as `3 of 4 interviewed nurses`, never `"75% of Thai hospitals"`).
3. If a target interview count is not reached before submission, report the exact completed count transparently (`0` until verified notes exist).

---

## 4. Consent, PDPA (B.E. 2562) & Non-PHI Field Protocol

Health and diagnostic information constitute **Sensitive Personal Data under Thailand's Personal Data Protection Act (PDPA) B.E. 2562 Section 26**, and unauthorized exposure triggers **72-hour breach notification duties under Section 37(4)**. Every discovery session must enforce **Zero-PHI Capture**.

### 4.1 Hard Non-PHI Field Rules (Read Aloud Before Every Session)
Interviewees must be explicitly instructed **NOT** to show, read aloud, forward, or display during the interview:
1. Real **Hospital Numbers (`HN`)**, Visit Numbers (`VN`), or National ID numbers (`บัตรประชาชน`).
2. Real **patient names**, phone numbers, home addresses, or exact dates of birth.
3. Identifiable **radiology reports, PACS/DICOM screens, HIS monitors, Excel patient logs, or hospital LINE chat threads** containing real patient rows.
4. If an interviewee offers to demonstrate a workflow tool (e.g., an Excel tracker or blank referral slip), researchers must ask them to show **only a blank template or synthetic dummy row**—never live patient records. If a physical paper form is shown, cover all patient header/ID/QR fields before looking at layout structure, and take **zero photographs** of real patient documents.

### 4.2 Ready-to-Use Verbal Consent Script (Thai & English)

> **Thai Script (อ่านก่อนเริ่มสัมภาษณ์ทุกครั้ง):**  
> *"สวัสดีครับ/ค่ะ พวกเราเป็นทีมนักศึกษาที่กำลังทำวิจัยเชิงสำรวจอิสระ เพื่อทำความเข้าใจขั้นตอนการทำงานจริงและประสบการณ์ของผู้เกี่ยวข้องในการสื่อสารและติดตามผลตรวจทางรังสีวิทยาหลังแพทย์อ่านผลเสร็จ การพูดคุยครั้งนี้ใช้เวลาประมาณ [15–25] นาที*  
> *เพื่อให้เป็นไปตามหลักจริยธรรมและกฎหมายคุ้มครองข้อมูลส่วนบุคคล (PDPA มาตรา 26) **ขอความร่วมมือท่านไม่เปิดเผย ไม่ส่ง และไม่อ่านชื่อ-นามสกุลจริงของผู้ป่วย เลข HN เลขบัตรประชาชน เบอร์โทรศัพท์ หรือรายงานผลตรวจจริงของคนไข้ใดๆ ทั้งสิ้น** หากต้องการยกตัวอย่าง กรุณาเล่าในเชิงขั้นตอนทั่วไปหรือสมมติข้อมูลขึ้นเท่านั้น*  
> *การสนทนานี้ไม่ใช่การให้คำแนะนำทางการแพทย์หรือการขายระบบ ท่านสามารถข้ามคำถามหรือยุติการสัมภาษณ์ได้ทุกเมื่อ ขออนุญาตจดบันทึกแบบไม่ระบุตัวตนของท่านและชื่อโรงพยาบาลได้ไหมครับ/คะ?"*
>
> **English Script:**  
> *"Hello, we are an independent student research team studying real-world workflows and experiences around communicating and following up after radiology reports are signed. This conversation takes about [15–25] minutes.*  
> *To comply with research ethics and Thailand PDPA Section 26, **please do not share, display, read aloud, or send any real patient names, Hospital Numbers (HN), National IDs, phone numbers, identifiable LINE chats, or real radiology reports**. Please describe workflows generally or use hypothetical examples only.*  
> *This is not medical advice or a software sales pitch. You may skip any question or stop at any time. Do you consent to participate with anonymized note-taking that does not identify you or your hospital?"*

### 4.3 Pre-Session Compliance Checklist
Confirm all 5 checks at the top of every field note before asking Question 1:
- `[ ]` Verbal consent script read in full and affirmative verbal consent received.
- `[ ]` Explicit instruction given: **Zero HN, Zero real patient names, Zero real reports/LINE screenshots.**
- `[ ]` Setting verified as private/quiet (no bystanders or waiting-room audio/screen bleed).
- `[ ]` Temporary audio recording policy confirmed (`No audio` preferred; if consented, delete raw audio within 24 hours after anonymized transcription).
- `[ ]` Anonymized participant ID assigned (`RAD-01`, `RN-01`, `ADM-01`, `MD-01`, `PAT-01`).

---

## 5. Structured Note-Taking Template & Thematic Coding Method

### 5.1 Standardized Field Note Template (Zero PHI)
Save one file per completed interview under `research/phase6/notes/<ParticipantCode>.md`.

```markdown
# Field Interview Note — [ParticipantCode: e.g., RAD-01 / RN-02 / ADM-01 / MD-01 / PAT-01]

## 1. Session Metadata (Zero PHI)
- **Participant Code:** `[RAD-NN | RN-NN | ADM-NN | MD-NN | PAT-NN]`
- **Date & Duration:** `YYYY-MM-DD` | `[XX] mins` | **Channel:** `[In-person / Zoom / Phone]`
- **Setting / Hospital Tier (Anonymized):** *(e.g., Provincial MOPH Hospital รพท., Community Hospital รพช., University Hospital, Private Hospital, Patient Home)*
- **Role / Clinical Unit:** *(e.g., Referral Center Nurse, Diagnostic Radiologist, OPD GP, HA Lead, UCS Patient)*
- **PDPA & Non-PHI Checklist Confirmed:** `[ ] Consent Script Read` `[ ] Zero HN/Real Reports Shared` `[ ] Audio: None / Deleted`
- **Interviewer(s):** `[Initials]`

## 2. Reconstructed Concrete Recent Case & Workflow Step Timestamps
*(Reconstruct the most recent real incident discussed—using relative day/hour offsets only, zero calendar PHI)*
- **Trigger Event (T = 0):** *(e.g., Signed CT chest report recommending 3-month repeat LDCT)*
- **Step 1 — Report Sign-Off -> Receipt (`T + [mins/hours/days]`):** *Who received or saw it first? Through what system?*
- **Step 2 — Action / Order Decision (`T + [hours/days]`):** *Who decided whether to order follow-up or notify the patient?*
- **Step 3 — Tracking & Storage (`T + [days/weeks]`):** *Where was the pending obligation recorded (HIS, Excel, notebook, LINE, nowhere)?*
- **Step 4 — Outreach / Closure / Drop (`T + [days/months]`):** *How was completion verified, or at what exact step did the case drop?*

## 3. Observed Ownership Map (Critical Open-Question Audit)
| Workflow Function | Who Actually Does It Today? (Exact Role Observed) | Tool / Channel Used | Clarity of Accountability (`Clear` / `Assumed` / `Unowned`) |
|---|---|---|---|
| **Reads signed report prose** | | | |
| **Logs pending follow-up** | | | |
| **Places confirmatory order/referral** | | | |
| **Checks if patient completed test** | | | |
| **Escalates overdue / no-show** | | | |

## 4. Verbatim Quotes (Exact Thai / English Words — Zero Paraphrasing)
- > "[Quote 1 — actual breakdown or friction]" *(Context: ...)*
- > "[Quote 2 — actual workaround or ownership statement]" *(Context: ...)*
- > "[Quote 3 — disconfirming view or smooth workflow]" *(Context: ...)*

## 5. Tools, Artifacts & Workarounds Observed (Redacted / Structural Only)
- **Tools Mentioned:** *(e.g., HOSxP, PACs viewer, paper logbook, Excel columns: Date/Clinic/Test/Status, LINE group)*
- **Estimated Time Burden:** *([XX] mins/day or [XX] mins/week reported by participant)*
- **Unprompted Effort Proof:** *(Evidence the team/patient already spends time, money, or staff hours coping with this)*

## 6. Disconfirming Evidence & Bias Audit
- **What works cleanly today without major drops?**
- **Where did reality contradict our initial assumptions (especially around nurse ownership, AI-CXR flood, or CSV feasibility)?**
- **Bias Check:** `[ ] Polite/acquiescent tone suspected` `[ ] Caregiver answered for patient` `[ ] Single outlier case`

## 7. 5-Minute Post-Interview Reflexive Memo
- **Top 2 Surprises:**
- **Adjustment for Next Interview:**
```

### 5.2 Thematic Coding & Cross-Role Triangulation Method

To prevent cherry-picking quotes that flatter an assumed design, synthesize interview notes using a **4-Step Deductive + Inductive Coding Method**:

1. **Dual-Coder Tagging Within 24 Hours:** Two team members independently code each anonymized note using a shared deductive codebook while adding inductive tags for unexpected themes:
   - `OWNERSHIP-VOID`: No named role tracks whether a 1–6 month follow-up actually completed.
   - `OWNERSHIP-MISMATCH`: Ordering doctors assume clinic/referral nurses track it, while nurses report they never receive signed imaging lists (or vice versa).
   - `OWNERSHIP-CONFIRMED`: An explicit role actively owns and audits follow-up tracking today.
   - `PROSE-BURIAL`: Actionable follow-up recommendations missed because they sat in Findings text, arrived post-discharge, or used hedged phrasing.
   - `WORKAROUND-EXCEL-LINE`: Manual logbooks, Excel spreadsheets, or consumer LINE groups used to bridge tracking gaps.
   - `ALERT-FATIGUE`: Clinicians or nurses ignoring existing pop-ups, queues, or low-specificity notifications.
   - `IT-PDPA-BLOCKER`: Governance, DPO, vendor, or `HOSxP` export restrictions blocking external tools or data flows.
   - `PATIENT-BARRIER-LOGISTICS`: Travel distance, bus fare, lost daily wages, caregiver absence, or symptom-absence causing patient drop-off.
   - `PATIENT-PRIVACY-VHV`: Patient sensitivity around community/`อสม.` visibility into diagnostic labels.
   - `DISCONFIRMING-CLEAN-LOOP`: Specific clinics or cases where existing workflows reliably close the loop.

2. **Cross-Role Ownership & Problem Triangulation Matrix:**
   Before claiming any pain point or ownership model is real, map frequency (`k / N`) across all 5 stakeholder groups:

   | Theme / Ownership Claim | Radiologists (`RAD`) | Referral/Quality Nurses (`RN`) | Admins / IT-DPO (`ADM`) | Ordering MDs (`MD`) | Patients (`PAT`) | Triangulation Verdict |
   |---|---|---|---|---|---|---|
   | *Example: Who owns non-critical 3-mo CT follow-up?* | `k/N` | `k/N` | `k/N` | `k/N` | `k/N` | `Unowned` / `Doctor-assumed` / `Nurse-owned` |

3. **Separate Prevalence From Severity:** Record exact numerators and denominators (`3/4 MDs`, `2/3 Nurses`) rather than vague qualifiers (*"most"*), and pair frequency with severity (e.g., rare high-harm missed mass vs. frequent minor scheduling friction).
4. **Mandatory Disconfirming Audit:** Every final discovery summary must include a dedicated section listing **what participants reported already works**, **who refused ownership**, and **which pre-field assumptions were falsified**.
