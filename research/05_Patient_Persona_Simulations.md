> **[SIMULATED PERSONA — NOT REAL USER INTERVIEW DATA]**
>
> **Methodological Note:** Every persona, visit timeline, reaction, and critique in this document is a **synthetic scenario simulation** constructed to stress-test CareFlow AI's proposed feature set against realistic Thai and international outpatient hospital workflows. None of the profiles or behaviors below represent real patient interviews, clinical observations, or empirical field data. Any design claim derived from these simulations requires validation through real patient shadowing and usability testing.

# CareFlow AI — Patient Persona Simulations & Feature Stress-Tests

## Scope & Evaluated CareFlow AI Features

Each persona below is stress-tested against realistic outpatient realities (high-volume public tertiary hospitals, multi-building campuses, paper queue slips, eligibility/referral verification desks, split lab/imaging/pharmacy queues, and international outpatient equivalents) and evaluated across all six proposed CareFlow AI capabilities:

1. **Appointment & No-Show Prediction** (scheduling optimization, reminder nudges, overbooking/rescheduling predictions)
2. **Digital Check-In & Queue** (mobile/kiosk registration, digital queue numbers, push/SMS call alerts)
3. **Wayfinding** (indoor/campus turn-by-turn navigation across buildings, floors, and clinics)
4. **Cross-Department Referral Coordination** (sequencing multi-clinic visits, inter-unit handoffs, diagnostic prerequisites)
5. **Wait-Time Prediction** (real-time estimated wait times and queue transparency)
6. **Patient Assistance & Follow-Up** (AI chat/voice assistant, pre-visit prep instructions, post-visit medication/care reminders)

---

> **[SIMULATED PERSONA — NOT REAL USER INTERVIEW DATA]**

## Persona 1: Elderly First-Time Hospital Visitor — *Somchai (Age 72)*

### 1. Profile & Context
- **Demographics:** 72-year-old retired provincial bus driver living with his spouse (69) in a semi-urban district; children work in Bangkok.
- **Clinical Context:** Referred from a local community hospital (รพ.ชุมชน) to a large Thai public tertiary hospital for worsening bilateral knee osteoarthritis and suspected meniscus tear, plus persistent dizziness. First time ever visiting this tertiary campus.
- **Coverage & Paperwork:** Universal Coverage Scheme (UCS / "30-baht Gold Card") with a paper referral letter (*ใบส่งตัว*) stamped by his primary care unit, national ID card, and a folded plastic bag containing old X-ray CDs and handwritten medication lists.
- **Sensory, Physical & Tech Profile:**
  - Mild presbyopia (reads small print only with reading glasses he often forgets in his shirt pocket).
  - Mild high-frequency hearing loss (misses soft or echoed PA announcements in crowded halls).
  - Knee pain limits walking speed and makes standing in queues >10 minutes painful; avoids stairs.
  - Uses a basic mid-range Android phone mostly for LINE calls with his daughter; does not install new apps independently and struggles with small touch targets and glare.

### 2. Realistic Step-by-Step Hospital Visit Simulation
- **05:45 AM — Arrival & Parking Drop-Off:** His neighbor drops him off at the main OPD drop-off zone because parking is already overflowing. Even before 6:00 AM, hundreds of patients are seated outside the registration hall holding queue tokens.
- **06:10 AM — First-Time Registration & Referral Verification:** Somchai joins the wrong line for 15 minutes before a security guard points him to the "New Patient + Referral Letter" counter. He struggles to read the overhead LED board from 10 meters away without his glasses. At the counter, staff ask for his referral letter, check UCS eligibility, issue a hospital card/HN number, and hand him three stapled slips: an OPD routing sheet, a vital-signs slip, and a clinic queue slip.
- **07:05 AM — Vital Signs & Screening Desk:** He walks slowly to the ground-floor screening station, waits to have blood pressure and weight measured, and is told to take the elevator to Building 3, 4th floor (Orthopedics).
- **07:35 AM — Getting Lost Between Buildings:** Signage uses small Thai text and English abbreviations ("OPD Ortho / Building B / Skywalk"). The elevator is packed with wheelchairs and stretchers; he takes one elevator up to the wrong floor and asks a cleaner for directions back to the skywalk.
- **08:15 AM — Orthopedics Triage & Waiting Hall:** He hands his folder to the nurse station and sits in a row of 120 plastic chairs. A nurse calls names rapidly over a crackling microphone. Because of background chatter and mild hearing loss, Somchai misses his first name call for nurse screening and only notices when his neighbor seatmate taps his shoulder at the second call.
- **09:40 AM — Unplanned X-Ray Detour:** Before seeing the orthopedist—or immediately after a 4-minute initial consult—he is sent down to Radiology on the 1st floor of a different wing for standing knee X-rays. He has to join a separate X-ray registration line, change into shorts slowly with knee stiffness, wait 45 minutes, and walk back up to Orthopedics.
- **11:25 AM — Return Consult & Confusion:** Back in Orthopedics, he isn't sure whether he goes back to the end of the queue or notifies the nurse he returned from X-ray. He sits quietly for 30 minutes before asking at the desk; the nurse finds his slip and inserts him into the post-imaging review pile. The doctor briefly explains cartilage wear, orders physical therapy referral and pain medication, and writes an appointment for 6 weeks later.
- **12:30 PM — Cashier / Eligibility Clearance & Pharmacy:** He queues at the financial/rights verification counter (to stamp UCS zero-copay clearance), then moves to the central outpatient pharmacy hall where 250+ people are waiting. He cannot hear the pharmacy window call clearly and stands near the front counter for 25 minutes so he doesn't miss number `A-418`.
- **01:45 PM — Exit & Exhaustion:** Exhausted and hungry (skipped lunch afraid of missing his pharmacy number), he waits at the curb for his neighbor.
- **Evening at Home:** He opens four medication bags. Two painkillers look similar; the printed label font is tiny (`8–9 pt`), and he isn't sure whether to take the gastroprotective pill before or after meals, or when to start the physical therapy appointment printed on a separate slip.

### 3. Top Frustrations
1. **Ambiguous re-entry rules after X-ray/labs:** Not knowing whether returning from imaging restores his priority or puts him at the back of the line.
2. **Inaudible and visually distant queue calls:** Crackle-prone PA systems and high-mounted small LED boards exclude elders with presbyopia and hearing loss.
3. **Painful unnecessary walking:** Navigating multi-building skywalks and waiting in standing queues while experiencing knee pain.
4. **Post-visit label illegibility:** Tiny medication stickers and multiple stapled appointment slips create confusion once home.

### 4. Unmet Needs
- Clear, step-by-step confirmation of **"where I am in the sequence and what happens next"** in large print or spoken Thai.
- Tactile, accessible communication (vibration/large-text alerts or human escorts) rather than audio-only PA calls.
- Physical routing minimized for mobility-impaired first-timers (clear elevator/wheelchair guidance).
- Simple, large-font take-home summary of medications and next visit dates.

### 5. How Existing Systems Fail Them
- **Paper-heavy routing without sequence clarity:** Stapled slips tell staff what to do, not the patient how the steps connect.
- **Broadcast PA culture:** Assumes every patient has sharp hearing and fast reaction time in a noisy hall.
- **First-time invisibility:** Hospital layouts assume repeat visitors already know where "Building 3" or "Screening Unit 2" are located.

### 6. Honest Critique of CareFlow AI's 6 Proposed Features
| Feature | What Might Help | Where It Fails, Confuses, or Annoys |
|---|---|---|
| **1. Appointment & No-Show Prediction** | Sending a gentle reminder 2 days prior helps his daughter confirm his transport. | **Fails on referral reality:** First-time UCS referral visits are often walk-in/unscheduled or fixed by the referring clinic; predicting "no-show risk" and auto-rescheduling or tightening overbooking hurts elders who arrive slowly due to transport/mobility delays. |
| **2. Digital Check-In & Queue** | Large-font vibration alert on a clinic pager/phone could prevent missed PA calls. | **Breaks at onboarding:** If check-in requires downloading an app, scanning a QR code at the lobby, or entering an OTP while holding a cane and plastic bag of X-rays, he will fail or abandon it and fall back to paper slips—creating a painful two-tier queue confusion. |
| **3. Wayfinding** | Knowing which elevator to take and avoiding stairs helps knee pain. | **Unusable while walking:** Looking down at a smartphone 2D map/AR arrow while navigating crowds, steps, and wheelchairs is a fall hazard. Indoor GPS/BLE drift between hospital wings causes false turns that worsen anxiety. |
| **4. Cross-Dept Referral Coordination** | Automatically notifying Orthopedics that his X-ray is done removes the "sit and wonder if they forgot me" limbo. | **Fragile to physical reality:** Even if software sequences Ortho → X-ray → Ortho, it often ignores physical distance, changing-room delays, or whether the patient needs a wheelchair porter between wings. |
| **5. Wait-Time Prediction** | Knowing he has ~45 minutes at pharmacy allows him to sit down or eat safely. | **Irritating when volatile:** If an AI predicts "18 minutes" and an emergency/complex consult delays his doctor by 55 minutes, he loses trust and assumes the system skipped him. |
| **6. Patient Assistance & Follow-Up** | Simple large-text or voice-read medication timing at home could reduce confusion. | **Patronizing/unusable as a chatbot:** Typing Thai queries into a small chat window with presbyopia is exhausting; generic AI disclaimers ("consult your doctor") feel unhelpful when he just wants to know *"which white pill is for knee pain and which is for the stomach?"* |

### 7. Better Non-AI or Low-Tech Alternatives
- **Color-coded floor lines & high-contrast large signage** (e.g., "Follow the Blue Line + Knee Icon to Orthopedics Building 3, Elevator B").
- **Dedicated "First-Time / Senior" Volunteer Greeters (จิตอาสา)** at main entrances and X-ray/Ortho junctions to physically orient visitors and offer wheelchairs early.
- **Physical vibrating buzzer pucks** (like clinic/restaurant pagers) with large 2-digit numbers for hearing-impaired elders instead of app-based push alerts.
- **Large-print visual "Visit Passport" & colour-coded pill stickers** (Sun/Moon/Plate icons + 16pt Thai font) handed at pharmacy exit.

---

> **[SIMULATED PERSONA — NOT REAL USER INTERVIEW DATA]**

## Persona 2: Young First-Time Patient — *Nattapong / "Nat" (Age 23)*

### 1. Profile & Context
- **Demographics:** 23-year-old junior software/marketing coordinator who recently moved to a new city for his first full-time job; lives alone in a condo.
- **Clinical Context:** Experiencing persistent gastrointestinal discomfort, fatigue, and unexplained weight loss for 3 weeks. Decided to visit a large public/university hospital's general medicine / GI OPD on a weekday morning, taking half a day off work.
- **Coverage & Paperwork:** Enrolled in Thailand's **Social Security Scheme (SSS / ประกันสังคม)** registered at a *different* contracted private hospital across town—he mistakenly assumed any major public hospital accepts SSS walk-ins automatically without out-of-pocket charges or referral paperwork.
- **Tech Profile:** High smartphone fluency, mid-range iPhone/Android, unlimited 5G, prefers self-service apps and hates asking strangers questions when he feels embarrassed about not knowing hospital rules.

### 2. Realistic Step-by-Step Hospital Visit Simulation
- **07:50 AM — Arriving Late by Hospital Standards:** Used to 9-to-5 offices and private clinics, Nat arrives at 7:50 AM thinking he is early. The registration hall is already packed, and morning walk-in quota cards for General Medicine are nearly gone.
- **08:15 AM — Insurance / Eligibility Shock:** At the screening/eligibility counter, the clerk checks his ID card and informs him his SSS rights are tied to another hospital. Unless it is an emergency, he must pay out-of-pocket here (cash/QR transfer) or go back to his registered SSS hospital. Flustered and already having taken leave, he chooses to self-pay so he doesn't waste the morning.
- **08:40 AM — Confusing Multi-Building Layout & "Pre-Visit" Trap:** He receives a queue slip for Internal Medicine in Building A, 2nd Floor. After waiting 50 minutes, a nurse asks if he fasted (he drank iced coffee at 7:30 AM). Because he didn't fast, the physician he sees at 10:15 AM orders blood tests and an abdominal ultrasound—requiring him to return *another morning* fasting, or wait for afternoon non-fasting labs.
- **10:35 AM — Getting Lost Between Lab, Cashier, and Appointment Desk:** To book the fasting ultrasound and draw baseline blood today, he must: (1) go to the Cashier first to prepay for labs, (2) take the stamped receipt to the Central Lab on the 1st floor of Building C, (3) draw blood, (4) return to Building A's GI appointment counter to schedule the ultrasound, and (5) pick up symptomatic antacids at Pharmacy. Nobody explains the exact sequence clearly; he stands in the Lab line for 20 minutes only to be told *"You haven't paid at Financial Counter 4 yet."*
- **12:05 PM — Missed Work Meetings & Wait Uncertainty:** Nat tries to answer Slack messages on his phone while watching the queue screen. He has no idea if Pharmacy will take 15 minutes or 60 minutes and misses an afternoon work standup because he doesn't know whether he can step out to grab food.
- **01:10 PM — Exit:** Pays, collects medications, leaves stressed about total cost, the second fasting visit he still has to book leave for, and unclear lab result access.
- **Evening at Home:** Googles his symptoms and blood test codes because he wasn't told when or how he'll see today's lab results before his follow-up in 2 weeks.

### 3. Top Frustrations
1. **Hidden eligibility/payment rules:** Discovering at the counter—after commuting and taking leave—that SSS coverage does not apply seamlessly outside his registered hospital.
2. **Wasted visit due to unknown prep rules (fasting):** Drinking coffee before arrival ruined same-day fasting blood/ultrasound eligibility.
3. **Pay-first-then-test ping-pong:** Being turned away from the lab queue because outpatient self-pay requires visiting the cashier *before* specimen collection.
4. **Opaque wait times:** Inability to plan work leave, remote Slack check-ins, or meals due to zero visibility into queue velocity.

### 4. Unmet Needs
- Pre-visit clarity on **insurance/SSS coverage rules and estimated self-pay costs** *before* leaving home.
- Clear pre-visit **preparation checklists** (fasting hours, water rules, documents) tailored to likely symptoms/appointments.
- Transparent **step-by-step order of operations** (especially for self-pay: Doctor → Cashier → Lab → Appointment Desk).
- Reliable **wait-time ranges** and digital lab/visit summaries so he can manage work commitments.

### 5. How Existing Systems Fail Them
- **Institutional insider knowledge bias:** Hospitals expect patients to know the difference between SSS, UCS, CSMBS, and self-pay workflows, as well as the invisible rule that cashiers come before labs.
- **No pre-arrival quota or prep warning:** Walk-in caps and fasting requirements are only discovered face-to-face after hours of commuting and waiting.

### 6. Honest Critique of CareFlow AI's 6 Proposed Features
| Feature | What Might Help | Where It Fails, Confuses, or Annoys |
|---|---|---|
| **1. Appointment & No-Show Prediction** | Online booking with walk-in quota visibility prevents arriving after morning slots close. | **Misses his real blocker:** Predicting no-show risk doesn't tell a first-timer *whether his SSS covers this hospital* or *whether he should fast before coming*. Worse, punitive no-show scoring for rescheduling due to work/prep errors alienates young patients. |
| **2. Digital Check-In & Queue** | Nat *wants* mobile check-in, digital queue tracking, and remote wait monitoring so he can work from a café nearby. | **Fails when hospital desks ignore digital state:** If the nurse still requires a physical paper folder drop-off or stamps a paper receipt before the queue moves, digital check-in gives false confidence ("checked in on app, still not called"). |
| **3. Wayfinding** | Turn-by-turn campus map across buildings matches his mental model (like Google Maps / mall apps). | **Breaks on workflow dependencies:** Wayfinding tells him *how to walk to the Lab*, not *"Stop—you must visit Cashier Counter 4 before going to the Lab."* Navigating him efficiently to the wrong prerequisite desk wastes even more time. |
| **4. Cross-Dept Referral Coordination** | Sequencing Clinic → Cashier → Lab → Ultrasound Scheduling clearly in one checklist directly prevents the ping-pong failure. | **Over-promises if billing/SSS APIs aren't integrated:** Thai SSS/NHSO eligibility and real-time hospital billing systems are notoriously fragmented; inaccurate cost or coverage estimates cause sharp anger at the cashier window. |
| **5. Wait-Time Prediction** | Seeing "Est. 40–55 mins (14 ahead)" lets him message his manager accurately and grab coffee without anxiety. | **Annoys if overly precise or uncalibrated:** Showing "17 mins" when a doctor goes to a ward round or lunch break (12:00–13:00) breaks trust; confidence intervals ("35–60 min") are much more honest than false precision. |
| **6. Patient Assistance & Follow-Up** | Pre-visit checklist ("Should I fast before GI clinic?") and plain-language explanation of lab turnarounds help enormously. | **Feels patronizing if canned/defensive:** A chatbot that refuses to estimate self-pay price ranges or refuses to clarify when lab results appear in the portal feels like a bureaucratic wall dressed up as AI. |

### 7. Better Non-AI or Low-Tech Alternatives
- **Pre-visit 1-page web eligibility & prep checker** (static decision tree: *"Which insurance do you have? → Will you pay out of pocket? → Have you eaten in the last 8 hours?"*).
- **Automated SMS/LINE Official Account check-list** sent upon booking: explicit *"Pay at Cashier BEFORE Lab"* rule + campus map PDF.
- **Simple TV/web live queue ticker** showing current number being served + total waiting count (raw facts, no black-box prediction needed).

---

> **[SIMULATED PERSONA — NOT REAL USER INTERVIEW DATA]**

## Persona 3: Patient Visiting Multiple Departments — *Pranee (Age 58)*

### 1. Profile & Context
- **Demographics:** 58-year-old former garment shop owner living with her husband; manages her own health diligently.
- **Clinical Context:** Long-term chronic NCD patient with **Type 2 Diabetes, Hypertension, and mild diabetic retinopathy**, scheduled for a consolidated quarterly follow-up day at a busy public tertiary hospital:
  1. Fasting Blood Lab & Urine Test (06:30 AM)
  2. Internal Medicine / Endocrine Clinic (Morning)
  3. Ophthalmology / Diabetic Eye Screening with pupil dilation (Late Morning / Early Afternoon)
  4. Cardiology ECG / BP Review Clinic (Early Afternoon)
  5. Financial Clearance + Central Pharmacy (Late Afternoon)
- **Coverage & Paperwork:** CSMBS (Civil Servant Medical Benefit Scheme via retired spouse) — requires digital/ID card verification per visit, plus 4 separate appointment slips (*ใบนัด*) and a thick plastic folder of past prescriptions.
- **Tech Profile:** Uses LINE, Facebook, and mobile banking comfortably, wears reading glasses, prefers practical speed over fancy interfaces.

### 2. Realistic Step-by-Step Hospital Visit Simulation
- **06:15 AM — Fasting Lab Rush:** Arrives fasting since 10:00 PM (with dry mouth and slight dizziness from holding morning diabetes meds). Takes a queue ticket at the Central Blood Draw unit, waits 40 minutes among 200 other fasting patients, gets blood drawn and gives a urine sample.
- **07:10 AM — Breakfast & Timing Gamble:** Quickly eats rice soup at the hospital canteen and takes her delayed morning blood pressure pill. She then checks into **Endocrine (Clinic 1)** and **Cardiology (Clinic 2)** kiosks/desks—trying to register early at both so she doesn't end up at the bottom of Afternoon Cardiology.
- **08:45 AM — Cross-Department Queue Collision:** While waiting at Endocrine (3 patients away), her name is nearly up at Ophthalmology's pre-screening eye-drop station down the hall. She has to run to the Eye nurse desk to ask them to *"hold my queue because I'm about to enter Endocrine Room 4."*
- **10:15 AM — Ophthalmology & Dilated Vision Trap:** After Endocrine, she goes to Ophthalmology. Staff instill **mydriatic (pupil-dilating) eye drops**. For the next 2–3 hours, her near vision is severely blurred and bright lights hurt. She must wait 30 minutes for dilation, get retinal photography, wait for the ophthalmologist, and *still* get over to Cardiology!
- **12:00 PM — Lunch Hour Dead Zone:** Clinics pause/rotate staff between 12:00 and 1:00 PM. With blurry vision from eye drops, Pranee struggles to read small queue numbers on Cardiology's wall monitor and nearly walks into a pillar moving between wings.
- **01:40 PM — Missing Lab / Medication Sync Risk:** At Cardiology, the cardiologist checks her morning blood panel—cholesterol is fine, potassium is slightly off, and the endocrinologist already adjusted one overlapping blood pressure/renal-protective med earlier. Because paper notes weren't fully cross-read quickly, Pranee herself has to remind the cardiologist: *"Doctor, Endocrine already changed my morning pill to 10 mg today."*
- **02:50 PM — Cashier & Pharmacy Bottleneck:** All three clinics' orders converge at Financial Verification and Central Pharmacy. One clinic ordered a 90-day refill while another ordered a 30-day titration check—causing a pharmacy verification hold that adds another 35 minutes without telling her why her number hasn't appeared on the pickup board.
- **04:05 PM — Exit After 10 Hours:** Returns home exhausted, sun-sensitive from eye drops, carrying 9 medication bags and 3 different next-visit slips scheduled on *three different dates* next quarter unless she begs the nurse to align them.
- **Evening at Home:** Spends 20 minutes sorting her pillbox, cross-checking which old pills to stop and which 3-month vs 1-month follow-up dates conflict.

### 3. Top Frustrations
1. **Queue collision across clinics:** Checking into two clinics risks losing her spot in one while inside the consultation room of the other.
2. **Sequencing blindness (Eye drops before walking/reading):** Having pupil-dilating drops administered *before* she finishes Cardiology and Pharmacy leaves her half-blind for the rest of her hospital errands.
3. **Unaligned follow-up dates:** Leaving with 3 separate return dates instead of a single consolidated chronic-care day next quarter.
4. **Silent pharmacy holds:** Waiting 60–90 minutes at pharmacy with no explanation when doctors from two clinics trigger a duplicate-drug check.

### 4. Unmet Needs
- **Smart clinical-order sequencing** that accounts for *physiological side effects* (e.g., dilated eyes should come last, fasting blood draw first).
- **Queue "hold / pause" coordination** when a patient is actively inside another clinic room.
- **Consolidated next-appointment alignment** across departments.
- **Transparent status updates** for hidden bottlenecks (e.g., *"Lab results pending"*, *"Pharmacist checking drug overlap between Clinic A & B"*).

### 5. How Existing Systems Fail Them
- **Departmental silos:** Each clinic runs its own independent queue, appointment calendar, and nurse desk; nobody owns the *whole day* of a multi-morbid patient.
- **Schedule fragmentation:** Separate appointment clerks book the next visit based only on their own doctor's slot, multiplying future hospital trips.

### 6. Honest Critique of CareFlow AI's 6 Proposed Features
| Feature | What Might Help | Where It Fails, Confuses, or Annoys |
|---|---|---|
| **1. Appointment & No-Show Prediction** | Multi-clinic date clustering (aligning Endocrine + Eye + Cardio on the same weekday) would save her entire days of life. | **Breaks if optimized clinic-by-clinic:** Per-clinic no-show algorithms often split her appointments onto separate days to balance individual clinic loads—directly *worsening* her travel burden and forcing missed/cancelled visits. |
| **2. Digital Check-In & Queue** | Seeing all 3 clinic queue positions on one screen reduces frantic physical desk-hopping. | **Breaks during pupil dilation & double-calls:** When dilated, Pranee *cannot read a small phone screen*. And if two clinics call her simultaneously, an uncoordinated digital queue marks her "absent/skipped" in Clinic B while she is literally talking to the doctor in Clinic A. |
| **3. Wayfinding** | Knowing shortest indoor route between clinics saves energy during a 10-hour day. | **Useless for a veteran NCD patient:** Pranee already knows where Endocrine and Pharmacy are—what she needs isn't a walking map, it's *not having to walk back and forth 6 times* because of poor clinic order. Visually blurred patients also cannot follow screen-based maps after eye drops. |
| **4. Cross-Dept Referral Coordination** | **Highest potential value** *if* it dynamically locks/holds her Clinic B queue while she is in Clinic A, and schedules eye dilation *after* reading-heavy steps. | **Fails without clinical constraints:** A naive AI sequencer that only optimizes "shortest wait time" might put Ophthalmology first (short line at 08:00 AM!), blinding her for the next 4 hours of Cardiology, Cashier, and Pharmacy. |
| **5. Wait-Time Prediction** | Explaining *why* a queue is paused ("Awaiting morning fasting lab results" or "Pharmacist verifying 2 prescriptions") dramatically reduces anxiety. | **Fails if it hides dependencies:** Standard wait-time predictions based only on queue length fail completely when the real delay is lab turnaround time or an inter-clinic medication reconciliation hold. |
| **6. Patient Assistance & Follow-Up** | A reconciled "What changed today" medication diff (Old vs New dose across all 3 doctors) is genuinely valuable at home. | **Dangerous/annoying if AI hallucinates or hedges:** Medication reconciliation across multiple specialists is high-stakes; if the AI merely echoes raw drug names or misstates a stopped antihypertensive, it creates serious harm or forces her to call the hospital anyway. |

### 7. Better Non-AI or Low-Tech Alternatives
- **Rule-based scheduling rule for NCD clerks:** Simple fixed clinical sequence rule (*Fasting Lab → Cardio/Endo → Eye Dilation → Pharmacy*) + a "Same-Day Cluster" flag in the HIS booking screen.
- **Physical "Multi-Clinic Pass" colored folder** (bright yellow/orange sleeve) alerting nurse desks that the patient is active in >1 clinic today so they don't drop her queue during another consult.
- **Unified printed "Medication Change & Combined Return Slip"** generated at pharmacy checkout with audio voice-readout option for dilated-eye patients.

---

> **[SIMULATED PERSONA — NOT REAL USER INTERVIEW DATA]**

## Persona 4: Busy Caregiver Accompanying a Family Member — *Nida (Age 38)*

### 1. Profile & Context
- **Demographics:** 38-year-old accounting supervisor, married with one school-age child, taking **unpaid/annual leave** today to accompany her 79-year-old mother (*Mae Somjit*).
- **Clinical Context:** Her mother has moderate cognitive decline (early dementia/memory loss), uses a walker/wheelchair for long distances, and takes 7 daily medications. Today's visit is a Neurology + Geriatric follow-up with a CT/lab review at a crowded urban tertiary hospital.
- **Caregiver Reality:** Nida has a strict deadline to pick up her own child or return to an urgent afternoon work call by 2:30 PM. Her mother gets agitated, cold, and disoriented in noisy waiting rooms and frequently needs assisted restroom trips.
- **Tech Profile:** Very tech-savvy (uses banking, Grab, LINE, Notion/calendar apps daily), carries her own smartphone *plus* manages her mother's basic phone and paper folder.

### 2. Realistic Step-by-Step Hospital Visit Simulation
- **06:00 AM — Logistics Gauntlet:** Nida wakes at 5:15 AM, prepares breakfast/diapers/water, drives her mother to the hospital, drops her at the entrance under security guards shouting to move cars within 30 seconds, then circles 25 minutes for parking while her mother waits anxiously in a wheelchair alone (or Nida pays for a private hire car she can barely afford).
- **07:15 AM — Two-Person Split Dilemma:** To save time, Nida wants to queue at the registration/cashier counter while keeping her mother seated in a quieter corner—but registration staff demand *"Patient must be physically present with ID card / face check"* at screening, forcing Nida to wheel her mother through cramped bottlenecks.
- **08:30 AM — Restroom Crisis vs Queue Anxiety:** While waiting in Neurology (8 patients ahead), her mother needs the accessible restroom urgently. Taking her to the restroom, helping her transfer, and washing up takes 15 minutes. When they wheel back, her mother's name was called 4 minutes ago. Nida has to plead with a stressed nurse at the counter to re-insert them without restarting at the back.
- **10:20 AM — Communication Breakdown in the Consult Room:** The neurologist asks her mother about falls and medication side effects; her mother smiles and says *"I'm totally fine!"* Nida tries to interject quickly with the actual fall log and blood pressure notebook, while also holding her mother's bag and trying to memorize rapid verbal changes to 3 medications.
- **11:15 AM — Caregiver Proxy Friction at Pharmacy & Booking:** Nida goes to the pharmacy pickup and follow-up counter while watching her mother sitting 15 meters away. Wait time stretches past 1:15 PM; Nida is watching the clock panic over school pickup and lost wages. She receives zero advance warning about how long pharmacy compounding/sorting will take.
- **01:45 PM — Exit & Car Transfer:** Wheels her mother back to curb, retrieves car, drives home exhausted, and loses an entire workday's leave.
- **Evening at Home:** Nida texts her brother (who shares weekend caregiving) a blurry photo of the new prescription slips and tries to remember whether the neurologist said *"stop the evening half-tablet immediately or taper next week."*

### 3. Top Frustrations
1. **Zero support for "two-person choreography":** Systems assume one independent able-bodied patient—leaving Nida trapped between leaving her disoriented mother unattended vs pushing a wheelchair into every tiny queue.
2. **Queue penalty for caregiving realities:** Stepping away for an emergency restroom transfer or calming an agitated elder risks losing their queue slot.
3. **Privacy vs proxy wall:** Digital portals and SMS alerts go only to *the patient's* phone number/ID—which belongs to a mother with dementia who cannot read texts or hand over OTPs mid-queue.
4. **Time-loss invisibility:** Spending 7–8 hours of unpaid/annual leave for a 7-minute consultation because arrival/waiting buffers are completely uncoordinated.

### 4. Unmet Needs
- **Authorized Caregiver Proxy Access** (receiving queue alerts, lab readiness, and post-visit care summaries on *Nida's* phone without violating mother's consent).
- **Safe "Step-Away / Restroom Hold" flag** and reliable time windows so Nida knows when she can safely take her mother to the bathroom or cafeteria.
- **Pre-visit symptom/fall log intake** so Nida doesn't have to contradict her mother awkwardly in front of the doctor in 30 seconds.
- **Structured, shareable post-visit care summary** she can forward immediately to her siblings/co-caregivers.

### 5. How Existing Systems Fail Them
- **Single-identity patient assumptions:** Phone numbers, LINE OA registrations, and national ID kiosks bind all alerts to the patient—locking out the actual operational caregiver.
- **Rigid queue abandonment rules:** Missing a name call by 3 minutes due to disability/toileting is treated identically to a patient wandering off for shopping.

### 6. Honest Critique of CareFlow AI's 6 Proposed Features
| Feature | What Might Help | Where It Fails, Confuses, or Annoys |
|---|---|---|
| **1. Appointment & No-Show Prediction** | Smart scheduling into calmer mid-morning/early afternoon slots if feasible reduces 6 AM trauma. | **Harms caregivers if inflexible:** Caregivers juggle child school runs, transport, and patient bad mornings; if an AI labels them "high no-show risk" or auto-cancels late arrivals after 15 minutes, it severely penalizes families managing dementia/mobility crises. |
| **2. Digital Check-In & Queue** | Remote check-in from the drop-off/parking area and queue alerts sent directly to **Nida's** phone are hugely helpful. | **Breaks on identity/consent rigidity:** If digital check-in blocks proxy login ("Must verify via Patient's own phone OTP / Patient's ThaiID app"), the feature is dead on arrival because her mother cannot operate OTP authentication. |
| **3. Wayfinding** | Filtering routes for **wheelchair/elevator-only accessible paths** (avoiding narrow stairs or broken escalators) helps genuinely. | **Annoying if generic:** Standard walking routes that direct her down stairs, through turnstiles, or through narrow crowded corridors are worse than useless when pushing a wheelchair. |
| **4. Cross-Dept Referral Coordination** | Minimizing back-and-forth trips between buildings directly protects her mother's stamina and Nida's leave hours. | **Fails when caregiver constraints aren't modeled:** Scheduling a 30-minute gap across two distant wings ignores that transferring a frail elder to/from a wheelchair and toilet takes 20 minutes alone. |
| **5. Wait-Time Prediction** | Reliable "You have ~35 mins before call" lets Nida safely take her mother to the restroom or give her a snack without panic. | **Infuriating if unreliable:** If the prediction says "30 mins," so Nida starts a 15-minute restroom transfer and the clinic suddenly jumps 4 no-shows ahead and calls them in 6 minutes, the prediction *actively caused* the missed call. |
| **6. Patient Assistance & Follow-Up** | Generating a crisp family-shareable summary (medication changes, red-flag signs, next visit) saves sibling handoff headaches. | **Patronizing if it ignores caregiver burden:** Cheerful wellness tips addressed to "Mom" or generic chatbots asking *"How is your mood today?"* when Nida is burned out and fighting traffic feel tone-deaf. Needs explicit **consent-scoped proxy controls** so privacy isn't abused either. |

### 7. Better Non-AI or Low-Tech Alternatives
- **Caregiver Proxy SMS/LINE Opt-In at Registration:** Simple checkbox on paper/kiosk during registration: *"Send queue & medication alerts to Caregiver Phone #"* (verified once in person with mother's ID + consent).
- **"Restroom / Wheelchair Pause" physical token** handed to the nurse station so the queue holds for 15 minutes without dropping the patient.
- **1-page Pre-Visit Caregiver Note Slip** (3 checkboxes: *Falls since last visit? Med side effects? Main concern?*) clipped onto the chart before entering the room.
- **Pharmacy Pickup Locker / Express Drop-Off Delivery** (courier/Grab-meds or family pickup window) so Nida can take her mother home right after the doctor instead of waiting 90 more minutes for pills.

---

> **[SIMULATED PERSONA — NOT REAL USER INTERVIEW DATA]**

## Persona 5: Patient Unfamiliar with Digital Technology — *Boonmee (Age 61)*

### 1. Profile & Context
- **Demographics:** 61-year-old informal-sector street food vendor / motorcycle taxi helper with 6 years of formal schooling; lives in a rented room near an industrial estate.
- **Clinical Context:** Uncontrolled hypertension and recurrent skin/foot infection needing wound care and prescription adjustment at a public district/tertiary hospital. Took an unpaid morning off work—every hour at the hospital directly reduces today's cash income.
- **Coverage & Paperwork:** UCS (Gold Card), frequently confused about whether his right transferred after moving districts two years ago.
- **Tech Profile (Critical Constraints):**
  - Uses a 5-year-old low-end Android phone (16–32 GB storage, perpetually 98% full, cracked screen).
  - Sometimes shares a spare phone or relies on a neighbor's hotspot; uses **prepaid SIM with limited data** (often out of mobile data balance by mid-month, only has free social/voice bundles or turns mobile data off to save money).
  - Never downloads apps from Play Store independently (forgot Google password years ago); struggles with OTPs, camera QR scanning (autofocus broken/slow), CAPTCHAs, and **Thai/English medical jargon** (e.g., *"OPD", "ER", "ECG", "Follow-up", "HbA1c", "Refer"*).

### 2. Realistic Step-by-Step Hospital Visit Simulation
- **06:25 AM — Arrival & Kiosk Fear:** Arrives early to minimize lost morning work. At the entrance, volunteers and signs push patients toward self-service touchscreen kiosks ("Insert ID card & scan QR for CareFlow Digital Queue"). Boonmee hesitates—afraid of breaking the machine or pressing the wrong Thai/English button—and stands silently behind a line until someone helps or directs him to the slow manual counter.
- **07:10 AM — App Download & Storage Dead-End:** A well-meaning staff member tells him: *"Scan this QR code to see your queue and map on your phone so you don't have to crowd the hallway."* Boonmee opens his camera—no QR scanner built in, mobile data is turned off, and even on hospital public Wi-Fi, the captive portal login confuses him. If it redirects to Google Play Store, his phone says *"Insufficient storage—delete apps to install."* He gives up out of embarrassment and pretends *"Okay, thank you"* while walking away empty-handed.
- **08:30 AM — Jargon & Wrong-Room Confusion:** His paper slip says *"OPD Med 2 / Refer Check / Vital Sign"*. Not knowing what "OPD Med 2" or "Refer" means—and too shy to keep interrupting busy nurses—he sits in the wrong waiting zone for 40 minutes before realizing the numbers called (`M2-104`) don't match his slip (`S1-088`).
- **10:05 AM — Nurse & Doctor Interaction:** Because he couldn't understand the pre-screening signs about blood pressure posture or wound prep, screening takes extra tries. Inside the doctor's room, the doctor speaks quickly using mixed Thai-English terms (*"Control BP, follow-up 1 month, antibiotic 7 days, avoid salty food"*). Boonmee nods politely ("ครับๆ") so he doesn't look uneducated, even though he didn't grasp half the terms.
- **11:40 AM — Pharmacy Confusion & Lost Workday:** Waits in pharmacy hall staring at a crowded dual-screen monitor switching between Thai/English codes (`PH-1` vs `VIP/Fast`). Finally collects 4 bags of pills at 12:30 PM, rushes back to set up his afternoon food cart having lost half his daily income.
- **Evening at Home:** Cannot read the tiny English generic drug names printed next to Thai instructions. Has no mobile data to look anything up. Takes the antibiotic irregularly after symptoms ease on Day 3 because nobody explained clearly in plain spoken Thai that stopping early causes the infection to return.

### 3. Top Frustrations
1. **Digital-first pressure & shame:** Being told to "just scan the QR / download the app" when his phone has no storage, no data, and a broken camera—creating silent humiliation.
2. **English & medical jargon everywhere:** Signs and slips filled with *OPD, Lab, X-Ray, Refer, Med, Follow-up* exclude basic-literacy Thai citizens.
3. **Fear of asking "stupid" questions:** Staff rush makes him nod along rather than admit he doesn't understand instructions.
4. **Income loss from unpredictable wait times:** Every extra unannounced hour costs real daily wages.

### 4. Unmet Needs
- **Zero-smartphone, zero-data participation**—full equality of service without needing an app, email, Play Store password, or mobile internet.
- **Plain everyday Thai** (no English acronyms) on all signs, tickets, and drug labels (e.g., *"ห้องตรวจอายุรกรรม (ตรวจโรคทั่วไป)"* instead of *"OPD Med 2"*).
- **Respectful, judgment-free verbal reinforcement** of key instructions (especially when to stop/finish antibiotics).

### 5. How Existing Systems Fail Them
- **Smart-hospital digital divide:** Modernizing lobbies with QR codes, Wi-Fi portals, and app-only queues systematically degrades service for informal workers and low-income patients.
- **Acronym-heavy institutional language:** Hospital wayfinding and paper slips are written in clinician shorthand rather than patient language.

### 6. Honest Critique of CareFlow AI's 6 Proposed Features
| Feature | What Might Help | Where It Fails, Confuses, or Annoys |
|---|---|---|
| **1. Appointment & No-Show Prediction** | Phone-call or basic SMS reminder in plain Thai helps him plan which morning to close his stall. | **Unfairly penalizes informal workers:** Predictive no-show models often learn socioeconomic bias (marking missed/rescheduled low-income patients as "high risk" and double-booking over them, resulting in even longer waits when they *do* show up). |
| **2. Digital Check-In & Queue** | Works *only* if executed via a dead-simple physical ID-card tap kiosk that prints a large plain-Thai paper slip. | **Complete exclusion if app/QR/OTP-based:** Fails on insufficient phone storage, expired mobile data, broken QR cameras, captive Wi-Fi barriers, and OTP delays. Creates a humiliating "digital fast lane vs manual slow lane." |
| **3. Wayfinding** | N/A on smartphone. | **Totally unusable:** Requires GPS/Bluetooth permissions, data/Wi-Fi, screen readability, and spatial map literacy. Worse, map UIs often still display English/clinical department names. |
| **4. Cross-Dept Referral Coordination** | Backend coordination by staff (so Boonmee doesn't have to carry/interpret 3 confusing slips) helps silently behind the scenes. | **Breaks if coordination lives in a patient app:** Telling him *"Check your next step inside CareFlow"* leaves him completely stranded between desks. |
| **5. Wait-Time Prediction** | Seeing plain-Thai estimated minutes on a *shared wall screen* lets him decide whether to grab water or call his stall partner. | **Invisible if phone-only:** If wait predictions only live in an app or mobile web link, Boonmee never sees them. |
| **6. Patient Assistance & Follow-Up** | Short **plain-Thai voice messages or simple IVR phone calls** explaining *"Finish all 7 days of the yellow pill even if the wound looks better"* could genuinely improve adherence. | **Patronizing & inaccessible as text chat:** Complex chat interfaces, medical jargon, or reading-heavy AI summaries exclude him; assuming literacy in written Thai/English leads to silent non-use. |

### 7. Better Non-AI or Low-Tech Alternatives
- **1-Tap National ID Kiosk that prints a plain-Thai paper slip** (zero phone, zero app, zero data required) using icons + large Thai words (e.g., *"1. วัดความดัน (ชั้น 1) → 2. พบหมอ (ชั้น 2 ห้องสีเขียว) → 3. รับยา (ชั้น 1)"*).
- **Eliminate English hospital acronyms** on public wayfinding and printed slips—mandate plain Thai + universal pictograms (blood drop, heart, pill bottle, toilet).
- **SMS-only or Automated Voice Call (no data required)** for 1-line appointment confirmations and critical antibiotic completion reminders.
- **"Teach-Back" 15-second pharmacy check:** Pharmacist asks *"Which pill do you take until it's finished?"* rather than handing over text-heavy handouts or chatbots.

---

## Cross-Persona Conflict & Convergence Matrix

### 1. Where Personas Directly Conflict (Design Tensions)

| Design Dimension | Conflict Pair | Opposing Needs & Failure Risk | Resolution / Design Guardrail |
|---|---|---|---|
| **Check-In & Queue Channel** | **Nat (23, Smartphone Native)** vs **Boonmee (61, No Data/Storage) & Somchai (72, Presbyopia)** | Nat wants 100% mobile check-in and remote wait tracking so he can work from a café; Boonmee and Somchai are excluded or humiliated by QR codes, apps, OTPs, and small phone UIs. | **Zero-penalty dual-channel parity:** Physical ID-card tap → large-print paper slip + wall screens/buzzers must remain first-class; mobile view must mirror the *same* single queue without fast-tracking app users. |
| **Caregiver Proxy vs Patient Autonomy & Privacy** | **Nida (38, Caregiver)** vs **Pranee (58, Independent NCD) & Nat (23, Sensitive GI/Privacy)** | Nida needs full proxy access to her mother's queues, falls history, and med edits without OTP friction; Pranee and Nat do *not* want family members automatically seeing private labs, diagnoses, or visits. | **Explicit, revocable, tiered proxy consent:** Allow in-person ID-verified delegation for cognitive/mobility dependents, while defaulting independent adults to private alerts unless explicitly opted in. |
| **Department Sequencing Logic** | **Pranee (58, Multi-Clinic NCD)** vs **Nat (23, Self-Pay Acute) & Somchai (72, Mobility Pain)** | Pranee needs clinical/side-effect sequencing (Fasting Lab → Cardio/Endo → Eye Dilation LAST); Nat needs billing-first sequencing (Cashier → Lab); Somchai needs minimal physical transfers/stairs even if wait time is slightly longer. | **Constraint-aware sequencing (not pure speed):** Routing rules must honor *clinical state* (fasting, dilation), *payment prerequisites* (self-pay before labs), and *mobility cost* (minimize floor/wing hops). |
| **Wait-Time Precision vs Expectation Shock** | **Nat (23) & Nida (38)** vs **Somchai (72) & Pranee (58)** | Nat and Nida want exact estimates to schedule remote work calls or restroom breaks; overly confident point predictions ("18 min") cause missed queues or sharp distrust when emergency/lab holds strike. | **Honest ranges + dependency reasons:** Display conservative intervals (*"35–55 min"*) plus explicit blockers (*"Waiting for blood result"* / *"Doctor in procedure"*), never fake minute-level countdowns. |
| **No-Show / Late-Arrival Prediction** | **Hospital Throughput Goals** vs **Somchai (72), Nida (38), Boonmee (61)** | Tight predictive overbooking and automated late-arrival penalties boost clinic utilization for flexible young patients—but systematically punish elders with slow transport, caregivers handling crises, and low-income workers. | **Never auto-cancel or deprioritize silently:** Use predictions only to send friendly early-confirmation nudges or staff-assisted rescheduling, never punitive queue demotion. |
| **Language & Information Density** | **Nat (23) & Pranee (58)** vs **Boonmee (61) & Somchai (72)** | Nat wants detailed lab timelines, cost breakdowns, and clinical transparency; Boonmee needs jargon-free plain Thai with zero English acronyms, and Somchai needs 16pt+ concise essentials. | **Progressive disclosure by default:** Surface 3-line plain-language essentials + icons first, with optional tap/QR expansion for full clinical details and billing breakdowns. |

---

### 2. Where All 5 Personas Converge (High-Confidence Problem Priorities)

Despite wildly different ages, tech literacy, and clinical needs, all five simulated personas break down at the **exact same four systemic seams**:

1. **Invisible Step Dependencies (The "Wait-then-Rejected" Loop):**
   - Nat waited in Lab without paying Cashier first; Somchai waited silently after X-ray unsure if his slip was active; Pranee waited silently at Pharmacy during a multi-doctor drug check; Boonmee sat in the wrong zone for 40 minutes due to acronyms.
   - *Implication:* Patients need **prerequisite & state visibility** (*"Next required stop: Cashier Counter 4 before Lab"*) far more than AI route optimization or chatbots.
2. **Audio/Visual Queue Exclusion:**
   - Crackling PA calls, distant small LED boards, and no pause mechanism break down for hearing loss (Somchai), dilated pupils (Pranee), caregiving restroom emergencies (Nida), and acronym confusion (Boonmee).
   - *Implication:* Multi-modal alerts (high-contrast wall boards in plain Thai + vibrating pagers + optional SMS/LINE) outperform smartphone-only apps.
3. **Unreliable Time Uncertainty:**
   - Every persona—from informal vendor Boonmee losing wages to manager Nat missing standups and caregiver Nida missing school pickup—suffers most from *not knowing whether the wait is 10 minutes or 2 hours* and *why* it paused.
4. **Post-Visit Medication & Return-Date Fragmentation:**
   - Tiny 8–9pt labels, overlapping multi-clinic regimens, split return dates, and unexplained drug changes cause errors at home across *all* literacy and age levels.
   - *Implication:* A unified, large-print, plain-language **"Today's Changes & Next Steps" exit summary** (paper first, digital mirror optional) solves more real harm than conversational AI chatbots.
