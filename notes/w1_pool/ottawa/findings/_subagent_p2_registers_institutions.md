# Ottawa W1 pass 2 — sub-agent B: registers (Angle 4) + hospital/post-secondary surfaces (Angle 5)

STATUS: COMPLETE
Date 2026-08-21. Model named on spawn: opus. No sub-agents spawned (forbidden by task).
Every candidate below was checked against all 396 names in `ottawa_pool.csv` and is NOT in it.

---

## ANGLE 5 — The Ottawa Hospital Rehabilitation Centre (TOHRC), 505 Smyth Rd

**Enumeration method (not a keyword search):** loaded
`/en/departments-and-services/rehabilitation-centre/programs` and
`/…/specialty-services-care-stream` with a browser User-Agent + `curl --compressed -L`
(bare curl 301s; `r.jina.ai` was reported unreliable on this host by pass 1 and I did not need
it), then extracted every `<a href>` under the `rehabilitation-centre` path. That yields the
site's OWN care-stream tree: ABI, Locomotor, Neuromuscular, Specialty Services — 20 child pages.
Pass 1 recorded only 3 of them (Driving = O385, Chronic Pain = O386, RCAC = O387). The 5 below
are the ones that clear the community-access test and the disability hook.

### Augmentative Communication and Writing Service (ACWS) — TOHRC
- **What it is:** the ADULT augmentative-and-alternative-communication (AAC) clinic for Eastern Ontario — assessment, device matching, equipment trials, and ADP-funded device prescription for adults who cannot communicate with natural speech or writing.
- **Who runs it:** The Ottawa Hospital (public hospital), Rehabilitation Centre — Specialty Services Care Stream.
- **Which municipality:** City of Ottawa (505 Smyth Road). Regional catchment, see below.
- **Catchment:** the ACWS page itself does not restate a county list; the care-stream siblings on the same site state the TOHRC referral catchment as "Renfrew. Lanark. Leeds and Grenville. Stormont, Dundas and Glengarry. Prescott and Russell. Ottawa-Carleton. Western Quebec (inpatient treatment only)." Ottawa is inside it. Flag for the verifier: catchment quoted from a SIBLING page, not from ACWS's own page.
- **Disability hook (quoted):** "We serve patients 18 years of age or older with acquired and congenital physical disabilities whose: Natural speech does not meet their daily needs (little or no speech, or have speech that is difficult to understand) and requires assistance with face-to-face communication. Ability to write is compromised, affecting their daily activity."
- **Ages:** "18 years of age or older" — in scope to 65.
- **Cost / value:** not priced on the page. The funding fact is the valuable one, quoted: "As a certified expanded-level AAC clinic through Ontario's Assistive Devices Program (ADP), we can prescribe AAC devices and obtain funding for leasing or purchasing equipment." That makes this an ADP *authorizer* site, which the pool explicitly records as a gap (O159: "ADP has no public authorizer directory").
- **How to apply:** "A referral from a physiatrist at The Ottawa Hospital Rehabilitation Centre is required. Family doctors can also refer patients, but a physiatrist consultation must follow. A screening form must be completed as part of the referral process." Two-hop — a family doctor referral alone is not enough.
- **URLs:** parent `https://www.ottawahospital.on.ca/en/departments-and-services/rehabilitation-centre/programs` LOADED-OK (200, 166,569 bytes, body read); child `https://www.ottawahospital.on.ca/en/departments-and-services/rehabilitation-centre/augmentative-communication-and-writing-service` LOADED-OK (200, 143,396 bytes, body read — text quoted above). Note the `programs` page links this service under a DIFFERENT path (`/specialty-services-care-stream/augmentative-communication`) — both resolve.
- **Contact:** 613-737-7350 ext. 78254; The Ottawa Hospital Rehabilitation Centre, 505 Smyth Road, Ottawa ON K1H 8M2 — from the service page's own "Contact us" block.
- **Currency evidence:** page is on TOH's current (relaunched, JS-heavy Drupal) site and names the current ADP "expanded-level" clinic designation; ADP expanded-level status is a live provincial designation, not archival prose.
- **Confidence:** high.
- **Modality + provenance:** register-style enumeration of the hospital's own care-stream link tree (no WebSearch used).
- **Already carried?** `grep -i "Augmentative Communication" data/local_resources.csv data/programs.csv` → 1 hit, and it is **Children's Treatment Network of Simcoe York** (`loc_ctn_simcoe_york`), a different body in a different area. `grep -i "Ottawa Hospital"` → 0 hits in both files. NOT carried. Distinct from pool O084 (CHEO Clinic for Augmentative Communication), which is the paediatric clinic; this is the adult one.

### Rehabilitation Engineering — TOHRC
- **What it is:** a professional-engineering service that custom-designs, modifies, repairs and fits assistive/mobility equipment for people with physical disabilities whose needs are too complex for an off-the-shelf device.
- **Who runs it:** The Ottawa Hospital, Rehabilitation Centre — Specialty Services Care Stream.
- **Which municipality:** City of Ottawa (505 Smyth Road, Room 1401).
- **Catchment:** not stated on this page; same TOHRC referral catchment applies per the sibling care-stream pages (Ottawa-Carleton named).
- **Disability hook (quoted):** "We support people with physical disabilities who have complex or unique equipment-related needs. This includes anyone who requires a custom device or a modification to existing equipment to improve independence and daily function." And: "our team is authorized by Professional Engineers Ontario to provide professional engineering services to the public."
- **Ages:** not age-gated on the page; includes an infant-crib loan ("Loan program for accessible infant cribs (for TOHRC patients)"), so paediatric-adjacent.
- **Cost / value:** quoted — "Some services may involve fees. However, many patients qualify for provincial or other funding programs, which can cover a large portion of the cost. All custom work includes a written warranty. Patients are responsible for any costs not covered by external funding."
- **How to apply:** "To access our services, a medical referral is required. Patients, family members or caregivers can contact us for general information." — i.e. the family may phone directly for information, but entry needs a doctor.
- **URLs:** `https://www.ottawahospital.on.ca/en/departments-and-services/rehabilitation-centre/rehabilitation-engineering` LOADED-OK (200, 145,981 bytes, body read).
- **Contact:** **named** contact on the page — "Louis Goudreau, P.Eng., Clinical Engineer, 613-737-8899 ext. 75587, lgoudreau@toh.ca", Room 1401, 505 Smyth Road, Ottawa ON K1H 8M2.
- **Currency evidence:** live current-site page carrying a named staff member and a direct extension/email.
- **Confidence:** high.
- **Modality + provenance:** same link-tree enumeration.
- **Already carried?** `grep -i "Rehabilitation Engineering" data/` → 0 hits. NOT carried. Adjacent to but distinct from pool O080 (STRIDE Wheelchairs Plus recycling depot) and O081/O082 (commercial vendors) — this is the custom-fabrication/engineering door, which nothing in the pool covers.

### Robin Easey Centre (REC) — TOHRC Acquired Brain Injury Care Stream, 125 Scrivens Street
- **What it is:** a community-based residential + outreach ABI rehabilitation house — life-skills instruction, cognitive rehab and family education for adults with moderate-to-severe acquired brain injury; five private bedrooms in a wheelchair-accessible two-storey home, plus five named outreach/group programs.
- **Who runs it:** The Ottawa Hospital (public hospital) — a satellite site, NOT at 505 Smyth.
- **Which municipality:** City of Ottawa (125 Scrivens Street, K2B 6H3 — Britannia/Bay ward).
- **Catchment (quoted):** "Live in Eastern Ontario or Western Quebec (priority is given to applicants in this area)." Referral catchment on the sibling BRS page: "Renfrew. Lanark. Leeds and Grenville. Stormont, Dundas and Glengarry. Prescott and Russell. Ottawa-Carleton. Western Quebec (inpatient treatment only)."
- **Disability hook (quoted):** "This program is for adults with a moderate to severe acquired brain injury." Admission criteria quoted in full on the page, including "Have difficulties with daily tasks due to their brain injury, but can manage basic self-care (ADLs) with or without reminders" and "Can transfer with up to one-person moderate physical assistance and are safe without constant supervision."
- **Ages:** adults; no upper bound published.
- **Cost / value:** not published (public hospital program; OHIP-funded rehabilitation).
- **How to apply:** "Referrals can be made by hospitals, physicians, health-care professionals or community services. Please clearly indicate that the referral is for the Robin Easey Centre (REC) programs and request a physiatry consultation through the ABI Outpatient Clinic." Referrals to Admitting, TOHRC, fax 613-733-8336.
- **Named sub-programs (each is a distinct thing a family would ask for):** The Residential Program; ABI Transitional Program; Outreach life skills program; Virtual Counselling (STEPS Program — one-on-one coaching + a 12-week small group); Meaningful Life Group (12 weeks); ABI Self-Learning Group (ongoing weekly); Relationship and Socialization Group (eight sessions, biweekly); Drop-in Recreation and Resource Group. Plus family/caregiver counselling, support groups and education, offered concurrently.
- **URLs:** `https://www.ottawahospital.on.ca/en/departments-and-services/rehabilitation-centre/abi-care-stream/robin-easey-centre` LOADED-OK (200, 168,442 bytes, body read).
- **Contact:** Admissions Coordinator for REC Outreach, 613-761-5186, fax 613-726-1764, The Robin Easey Centre, 125 Scrivens Street, Ottawa ON K2B 6H3.
- **Currency evidence:** current-site page with a live direct admissions line and a current programme roster including a virtual (STEPS) stream.
- **Confidence:** high.
- **Modality + provenance:** link-tree enumeration of the ABI care stream.
- **Already carried?** `grep -i "Robin Easey" data/` → 0 hits. NOT carried; not in the 396-row pool. Complements O117 (Vista Centre Brain Injury Services) — Vista is the community charity, REC is the hospital-run residential/outreach programme, and a caregiver needs both names.

### Behavioural Rehabilitation Service (BRS) — TOHRC ABI Care Stream
- **What it is:** inpatient (4–6 beds, Ward C, ~6-month average stay) and community-outreach neurobehavioural rehabilitation for people with brain injury who have challenging behaviours.
- **Who runs it:** The Ottawa Hospital, Rehabilitation Centre — ABI Care Stream (outreach admin based at the Robin Easey Centre).
- **Which municipality:** City of Ottawa (505 Smyth Road inpatient; 125 Scrivens Street outreach).
- **Catchment (quoted):** "We accept referrals from the counties of: Renfrew. Lanark. Leeds and Grenville. Stormont, Dundas and Glengarry. Prescott and Russell. Ottawa-Carleton. Western Quebec (inpatient treatment only). While community-based services are limited to the counties listed, people from other areas will be considered for outpatient consultation and admission to inpatient services."
- **Disability hook (quoted):** "The Behavioural Rehabilitation Service (BRS) helps people with brain injuries manage challenging behaviours and regain independence."
- **Ages:** adults; not further specified.
- **Cost / value:** not published (OHIP-funded).
- **How to apply — THE VALUABLE FACT, quoted:** "We accept referrals from hospitals, physicians, health-care providers, family members, community services and insurance companies. **We also accept self-referrals.**" This is a rare direct family door into a hospital rehab programme.
- **URLs:** `https://www.ottawahospital.on.ca/en/departments-and-services/rehabilitation-centre/abi-care-stream/behavioural-rehabilitation-service` LOADED-OK (200, 153,131 bytes, body read).
- **Contact:** Outreach — Admissions Coordinator, 613-726-1558 ext. 31, fax 613-726-1764, Robin Easey Centre, 125 Scrivens Street K2B 6H3. Inpatient — Admissions Triage Nurse, 613-737-7350 ext. 75685, fax 613-733-8336, 505 Smyth Road K1H 8M2.
- **Currency evidence:** current-site page with a documented four-step post-referral process (review → assessment → waiting list → triage), i.e. an operating intake.
- **Confidence:** high.
- **Modality + provenance:** link-tree enumeration.
- **Already carried?** `grep -i "Behavioural Rehabilitation" data/` → 0 hits. NOT carried.

### ABI Outpatient Services (incl. the Concussion stream) — TOHRC
- **What it is:** the physiatrist-led outpatient clinic + day hospital for acquired brain injury, with two named streams: acute/chronic brain injury, and concussion with prolonged symptoms.
- **Who runs it:** The Ottawa Hospital, Rehabilitation Centre — ABI Care Stream.
- **Which municipality:** City of Ottawa, 505 Smyth Road.
- **Catchment (quoted):** same six-county list as BRS above, plus Western Quebec inpatient-only.
- **Disability hook (quoted):** "For patients with traumatic brain injury, anoxic brain injury, encephalitis, brain tumours or other acquired brain injuries." Concussion stream: "For patients with concussion symptoms lasting more than one month. Referrals are accepted within nine months of injury."
- **Ages:** adults (TOHRC is the adult rehab centre; paediatric ABI goes to CHEO).
- **Cost / value:** quoted, and it is a caregiver-relevant caveat: "Some services are publicly funded and provided at the hospital. Others may be available in the community through different funding sources." Concussion-stream community referrals are "often covered by third parties (e.g. health benefits plans or motor vehicle insurance)."
- **How to apply:** "We only accept referrals from physicians and nurse practitioners." — note this is the OPPOSITE of BRS, which takes self-referrals. A family reading one page and assuming the other is wrong.
- **Deadline fact worth carrying:** concussion referrals must arrive **within nine months of injury**.
- **URLs:** `https://www.ottawahospital.on.ca/en/departments-and-services/rehabilitation-centre/abi-care-stream/abi-outpatient-services` LOADED-OK (200, 150,627 bytes, body read).
- **Contact:** Service Nurse Clinician, Acquired Brain Injury Care Stream, 613-737-7350 ext. 75406, fax 613-733-8336, 505 Smyth Road K1H 8M2.
- **Currency evidence:** current-site page naming a physician-assistant role and an operating two-stream triage.
- **Confidence:** high.
- **Modality + provenance:** link-tree enumeration.
- **Already carried?** 0 hits. NOT carried.

### TOHRC ALS Clinic / Neuromuscular Care Stream — MEDIUM, and one artefact worth chasing
- **What it is:** the regional multidisciplinary ALS programme (mobility, self-care, communication, nutrition, breathing, psychosocial), with an anticipatory risk-screening approach.
- **Who runs it:** The Ottawa Hospital, Rehabilitation Centre — Neuromuscular Care Stream.
- **Which municipality:** City of Ottawa, 505 Smyth Road.
- **Catchment:** "Champlain District" per the named care pathway (below).
- **Disability hook (quoted):** "designed to support people living with amyotrophic lateral sclerosis (ALS)… a progressive condition that affects the nerve cells controlling voluntary muscles."
- **Ages:** adults.
- **Cost / value:** not published (OHIP).
- **How to apply:** "All new patients and patients who have not been seen in the previous 12 months must be referred to the program by a doctor." — the 12-month re-referral rule is the operational fact.
- **The artefact:** the page names a **"ALS Integrated Care Pathway for the Champlain District"** — described as presenting "an overview of the progression of ALS and… a list of local resources that can be accessed to support clients with ALS at different stages of the disease." That is a region-specific resource MAP published by a hospital. I did NOT retrieve the document itself (the link target was not exposed in the extracted HTML I read). **Flag for Phase B / a verifier: retrieve the Champlain ALS ICP — it is a ready-made local-resource enumeration for a progressive-disability population.**
- **URLs:** `https://www.ottawahospital.on.ca/en/departments-and-services/rehabilitation-centre/neuromuscular-care-stream/als-clinic` LOADED-OK (200, 152,558 bytes, body read).
- **Contact:** TOHRC Outpatient Department, 613-737-7350 ext. 7521, 505 Smyth Road; "Monday to Friday 8 a.m. to 4 p.m."
- **Confidence:** medium-high as a candidate (single-diagnosis clinic, doctor-referral only); the ICP artefact is a HIGH-value lead.
- **Already carried?** 0 hits.

### Locomotor Outpatient Services — TOHRC (recorded, lower priority)
- Outpatient assessment/treatment for "people with physical impairments — especially those with complex pain or joint and muscle problems." Doctor referral only. 613-737-7350, **TTY 613-526-1132** (a TTY number for the centre, which nothing else in the pool carries). Arranges prosthetic/orthotic, pulmonary, foot care and SLP services. LOADED-OK (200, 155,140 bytes). Confidence medium — the disability hook is "physical impairment," broad but real. Not carried.
- **Sibling specialty services also enumerated and loaded but NOT written up as separate candidates** (they are device/clinic services a verifier can fold into one TOHRC row): Prosthetics Services (142,935 b), Orthotic Services (147,739 b), Chiropody and Pedorthics (150,507 b), Musculoskeletal Rehabilitation, Respiratory Rehabilitation. All LOADED-OK.

---

## ANGLE 5 — The Royal (theroyal.ca), enumerated from its own `directory-sitemap.xml`

**Method:** `https://www.theroyal.ca/sitemap.xml` → Yoast index → `directory-sitemap.xml` = **24 URLs**, the hospital's complete Programs/Clinics/Services directory. Pool row O232 is "The Royal" as a single undifferentiated body; O073 and O337 pick out two units. The directory enumeration surfaces the rest. Full 24-item list is in the hunt file. The two that clear the community-access + disability-hook bar as SEPARATE candidates are below, plus the two REFERRAL DOORS they exposed, which are the most valuable things I found on this angle.

### AccessMHA (Regional Coordinated Access) — eastern Ontario single-door mental health / substance use intake ⭐
- **What it is:** one free, province-funded intake door for mental-health, substance-use-health and addictions services across eastern Ontario. You fill one form, a case worker phones you, and they connect you into a network of partner organisations. "One starting point. One referral. One intake process."
- **Who runs it:** "Regional Coordinated Access" — a partnership of eastern-Ontario providers (The Royal names itself a partner). Provincially funded.
- **Which municipality:** Ottawa is inside the service area (the site's own under-16 redirect names "Ottawa, Pembroke, Cornwall, Hawkesbury, and surrounding areas").
- **Catchment (quoted):** "Serving parts of eastern Ontario." / "Anyone aged 16 years or older residing within our service area can access AccessMHA." The under-16 FAQ enumerates the geography: "Ottawa, Pembroke, Cornwall, Hawkesbury, and surrounding areas, including the counties of Lanark, Leeds and Grenville, Stormont, Dundas and Glengarry, Prescott-Russell, and Renfrew."
- **Disability hook (quoted):** "AccessMHA is for anyone looking for mental health, substance use health or addiction services, that is: 16 years of age or older; lives within our service area." Mental-health/addictions disability, consistent with the pool's existing mental-health rows (O072, O073, O232).
- **Ages:** 16+. Under 16 → 1Call1Click (Ottawa/Champlain), Open Doors for Lanark, Children's Mental Health of Leeds and Grenville, Maltby Centre (KFL&A), Children's Mental Health Services Hastings–Prince Edward.
- **Cost (quoted):** "AccessMHA is funded by the Province of Ontario and there is no cost to use it… Many of these services are free but some charge a fee on a sliding scale or are subsidized. The staff member will let you know if the services have fees associated with them."
- **How to apply — SELF-REFERRAL, quoted:** "No, you can refer yourself for AccessMHA services." Online booking form with a chosen call-back time, then questionnaires, then a phone screening. Third parties allowed: "You can request service for someone else, but they must be aware of the request and must agree to participate in the screening and assessment appointment."
- **Waitlist mitigation named on the page** (useful for a caregiver stuck waiting) — peer-support partners: **Peer Support South East Ontario; Parents' Lifeline Eastern Ontario; Psychiatric Survivors of Ottawa; CAPSA All People All Pathways.**
- **URLs:** `https://www.accessmha.ca/` LOADED-OK (200, 172,807 bytes, body read and quoted). ⚠ **`https://accessmha.ca/` (apex, no `www`) returns curl exit-code 000 — connection failure, not a 404**; and `https://r.jina.ai/https://accessmha.ca/` returns **403**. Three clients tried; only `www.` + browser-UA curl worked. Record the `www.` form as the canonical URL.
- **Contact:** 1-833-527-8207; inquiries@accessmha.ca ("Do not send personal health information by email"). From the site's own CONTACT block.
- **Currency evidence — first-party and dated:** "We are currently booking appointments for late August. **Last updated: August 10, 2026**." Plus a live counter: "63,904 clients served since 2021." Plus a published wait-time caveat: "Wait times vary by referral type. Self-referrals are booked right away, while provider referrals require processing and may take longer." Footer "© 2026".
- **Confidence:** high.
- **Modality + provenance:** surfaced from The Royal's OSP directory page ("Individuals can start the referral process by using AccessMHA"), then verified on its own site. Not reachable from any ottawa.ca or 211 route I saw in the pool.
- **Already carried?** `grep -ic AccessMHA` → **0 in `ottawa_pool.csv` (all 396 rows), 0 in `data/local_resources.csv`, 0 in `data/programs.csv`.** NEW. This is a top-level routing door for an entire population and the pool has no row for it.

### Ontario Structured Psychotherapy (OSP) — EAST region, delivered by The Royal + named partners ⭐ (area-extension of a program we already carry)
- **What it is:** free, publicly funded CBT and related structured psychotherapy for adults with depression and anxiety-related conditions, delivered in a stepped model.
- **Who runs it (locally):** The Royal, with the partner list published on its own page: "Addiction and Mental Health Services – KFLA; Cornwall Community Hospital; **Jewish Family Services**; **Montfort Hospital**; Pembroke Regional Hospital; **Rideau Community Health Centre**." (Bolded three are Ottawa bodies; JFS = pool O230, Montfort = O012-adjacent, Rideau CHC not in the pool under that name.)
- **Which municipality:** City of Ottawa + eastern-Ontario partners.
- **Catchment (quoted):** "The OSP program offers a range of services for adults (18+) in Ontario."
- **Disability hook (quoted):** treats "Depression and low mood; Generalized anxiety and worry; Panic attacks and agoraphobic fears; Social anxiety and performance fears; Health anxiety; Obsessive-compulsive symptoms; Specific phobias; Posttraumatic stress."
- **Ages:** 18+. Published alternative for 15–17: "you may access the BounceBack program through the Canadian Mental Health Association."
- **Cost:** free, publicly funded.
- **How to apply — DIFFERENT FROM THE ROW WE CARRY:** "Individuals can start the referral process by using **AccessMHA** or by scheduling an appointment with their primary care provider." Providers refer "through the **Ocean eReferral** platform or through AccessMHA.ca."
- **Named service formats:** guided self-help (BounceBack, clinician-assisted bibliotherapy by phone); therapist-guided iCBT; individual and group CBT; 15-week transdiagnostic mood/anxiety groups; 12-week Cognitive Processing Therapy (PTSD) groups; 12-week depression groups; 16-week OCD groups.
- **URLs:** `https://www.theroyal.ca/programs-clinics-services-directory/ontario-structured-psychotherapy-osp-program/` LOADED-OK (200, 315,969 bytes, body read).
- **Contact:** The Royal, Ottawa Campus, 1145 Carling Ave., Ottawa ON K1Z 7K4, (613) 722-6521; Community Mental Health site 2121 Carling Ave., Ottawa ON K2A 1H2.
- **Currency evidence:** page on a Yoast sitemap whose `directory-sitemap.xml` carries `lastmod 2026-08-20`.
- **Confidence:** high.
- **Already carried? — THIS IS THE POINT.** `grep -i "Structured Psychotherapy" data/programs.csv` → **1 hit, `prog_osp_west_hamilton`, "Ontario Structured Psychotherapy — West Region (Hamilton)"**, whose route is a **1-833-944-9966 self-referral line run by St. Joseph's Hamilton/London**. That row is region-scoped (`local_on` / Hamilton) and **its route is wrong for Ottawa** — an Ottawa family told to call 1-833-944-9966 is calling the West region. The East delivery row (The Royal, via AccessMHA / Ocean eReferral) does not exist. **A correction-shaped find: both sides quoted — ours says "St. Joseph's Healthcare Hamilton and St. Joseph's Health Care London… you can refer yourself, on 1-833-944-9966"; The Royal's page says "Individuals can start the referral process by using AccessMHA or by scheduling an appointment with their primary care provider."** Note the carried row's decision-changing exclusion list (crisis, self-harm, addiction, mania/psychosis in 12 months, "moderate or severe cognitive impairment is a hard exclusion") is NOT restated on The Royal's page — the verifier should not assume it travels.

### The Royal — Youth Psychiatry Program, incl. the Adolescent Day Treatment Unit (Section 23) ⭐
- **What it is:** specialized psychiatric treatment for youth 16–24: an 8-bed inpatient unit, a Partial Hospitalization (day) Unit, an **Adolescent Day Treatment Unit delivered inside a community high school**, and CAPA-model outpatient care.
- **Who runs it:** The Royal (public specialty psychiatric hospital), in the "Young Minds Partnership with CHEO."
- **Which municipality:** City of Ottawa (1145 Carling Ave.).
- **Catchment:** regional — the shared CHEO/Royal intake covers Ottawa and the Champlain counties (see 1Call1Click below).
- **Disability hook (quoted):** "we support young people facing serious or complex mental illness." Day Treatment Unit criteria, quoted: youth who "Are experiencing early onset of a major psychiatric illness; Have complex or severe emotional and behavioural symptoms; Are unable to succeed in a mainstream school setting and may benefit from structured mental health and educational support."
- **Ages (quoted):** "youth aged 16-24" / "The Royal's Youth Psychiatry Program serves youth between the ages of 16 and 24." — squarely in our 0–65 window and covering the 18-transition cliff.
- **Cost:** OHIP-funded; not priced.
- **How to apply — TWO DIFFERENT DOORS, and this is the operationally valuable bit:**
  - General: "The Royal and CHEO share a centralized intake through **1Call1Click.ca**. Youth, families and health care providers can schedule an appointment with an Intake Worker online, or via phone at **613-260-2360 (extension 2)** or toll free at **1-877-377-7775**." A **self-referral form** is published alongside the provider form.
  - Adolescent Day Treatment Unit ONLY: "Referrals are made through the **Coordinated Access and Referral Committee (Section 23) via the school board**. If you believe this program may be appropriate for a student, please contact their school directly." — i.e. **the hospital cannot take this referral; the school board does.** That is exactly the kind of routing fact a caregiver gets wrong.
  - "The Royal delivers this service in partnership with the Ministry of Education and local school boards."
- **URLs:** `https://www.theroyal.ca/programs-clinics-services-directory/youth-psychiatry-program/` LOADED-OK (200, 327,311 bytes, body read).
- **Contact:** 1Call1Click intake 613-260-2360 ext. 2 / 1-877-377-7775; The Royal Ottawa Campus (613) 722-6521, 1145 Carling Ave.
- **Currency evidence:** directory sitemap `lastmod 2026-08-20`; page names the current Young Minds Partnership and the CAPA outpatient model.
- **Confidence:** high.
- **Already carried?** `grep -i "Section 23" data/programs.csv` → 2 hits, both **York Region** (`prog_yrdsb_ctep` Care and Treatment Education Programs; `prog_ycdsb_home_instruction`). So the *concept* is carried for York but **Ottawa's Section 23 route and its Coordinated Access and Referral Committee are not**. `grep -i "Young Minds"` → 0. NEW for Ottawa.

### 1Call1Click.ca (Kids Come First Health Team) — the under-16 / child-and-youth mental health single door for Ottawa ⭐
- **What it is:** the shared centralized intake for children's and youth mental-health and addictions services in Ottawa/Champlain — an initiative of the **Kids Come First** Ontario Health Team; the door AccessMHA sends everyone under 16 to, and the door The Royal and CHEO share.
- **Which municipality:** Ottawa + "Pembroke, Cornwall, Hawkesbury, and surrounding areas, including the counties of Lanark, Leeds and Grenville, Stormont, Dundas and Glengarry, Prescott-Russell, and Renfrew" (quoted from AccessMHA's FAQ, an independent source — test 1 of the evidence bar).
- **Ages:** under 16 per AccessMHA's routing; The Royal's page shows it also handles the 16–24 youth-psychiatry intake, i.e. the age bands overlap by design.
- **How to apply:** online Intake Worker appointment; **613-260-2360 ext. 2**; toll free **1-877-377-7775**. Self-referral form published.
- **URLs:** `https://1call1click.ca/` LOADED-OK (200, 91,023 bytes) — **but the body is a JS-driven shell**: the extracted text is banner/accessibility chrome plus "Loading News Feed…", with no program prose. Marked **JS-only**; the substantive facts above are taken from the two independent sources that route into it (accessmha.ca and theroyal.ca), not from this page. A verifier should re-load it in a browser.
- **Contact:** info@1call1click.ca (published on the page's accessibility notice).
- **Currency evidence:** cited as the live routing destination by two separate first-party sites read today (2026-08-21); one of them (AccessMHA) is dated 2026-08-10.
- **Confidence:** medium-high (entity and routing role are solid from two independent sources; its own site did not render for me).
- **Already carried?** `grep -i "1Call1Click"` → **0 in `data/`**; **1 hit in `ottawa_pool.csv`, but only as an incidental mention inside row O383's prose (CHEO Foundational Family Services)** — there is no candidate row FOR it. Effectively new.

### Parents' Lifeline of Eastern Ontario (PLEO) ⭐ — a CAREGIVER-facing service, which is this project's own user
- **What it is:** family peer support for parents and caregivers of children/youth/young adults with mental-health or addiction challenges — a helpline, in-person and virtual support groups, 8-week one-on-one peer support, on-site presence at partner locations, and navigation/advocacy help.
- **Who runs it:** PLEO — "a family-led, non-profit organization" (charity), Eastern Ontario.
- **Which municipality:** Ottawa-based, serving "communities across Eastern Ontario."
- **Catchment (quoted):** "parents and caregivers of children and youth up to age 25… in communities across Eastern Ontario."
- **Disability hook (quoted):** "supporting parents and caregivers of children, youth, and young adults (up to age 25) facing mental health or addiction challenges in Eastern Ontario." **And an explicit neurodevelopmental-disability hook in a currently-listed event: "Caregiver Neurodevelopmental Drop-In Virtual Support Group from Pleo and CHEO Neurodevelopmental Health (NDH)"** — a joint programme with CHEO NDH (pool row O070).
- **Ages:** the care receiver is "up to age 25"; the SERVICE USER is the parent/caregiver.
- **Cost (quoted):** "Thanks to the support of our funders, all of our services are available at no cost."
- **How to apply — quoted, and this is the rare part:** "Parents or caregivers **do not need a referral** to access our services." Helpline: "Available Monday–Friday, 9am–7pm EST. Parents or caregivers of children up to age 25 can call anytime, as often as needed—**no waitlist, no fee, no paperwork**, just immediate support." Self-referral form online; provider referrals accepted with the parent's consent.
- **URLs:** `https://www.pleo.on.ca/` LOADED-OK (200, 490,646 bytes, body read and quoted).
- **Contact:** **613.321.3211** and toll-free **855.775.7005**; from the site's "Call or Refer Today" block.
- **Currency evidence:** live events list carries current items — the CHEO-NDH neurodevelopmental drop-in group, a French SMART Recovery Family and Friends drop-in ("second Monday of each month"), and an open call for its Family/Caregiver Advisory Committee. Also named as a current AccessMHA peer-support partner on a page dated 2026-08-10.
- **Confidence:** high.
- **Modality + provenance:** named on accessmha.ca's waitlist-mitigation list, then verified on its own site.
- **Already carried?** `grep -ic` for "Parents' Lifeline" / "Parents Lifeline" / "PLEO" → **0 in the 396-row pool, 0 in `data/local_resources.csv`, 0 in `data/programs.csv`.** NEW. Given this project's user IS the caregiver, a free no-referral no-waitlist caregiver helpline covering Ottawa is arguably the single highest-value miss in the pool.

### Psychiatric Survivors of Ottawa (PSO) and CAPSA — leads, own sites reachable
- Both named as AccessMHA peer-support partners (page dated 2026-08-10). `https://pso-ottawa.ca/` LOADED-OK (200, 678,324 bytes) — fetched but **not read in depth this pass**; `grep` → 0 in pool and 0 in `data/`. Recorded as **medium-low confidence leads**, not written up: PSO is a consumer/survivor peer organisation (in-scope shape), CAPSA is addictions-stigma focused (hook not yet established).
- Also named and unchecked: **Peer Support South East Ontario** (likely Kingston-based, catchment into Ottawa unverified) — lead only.

---

## ANGLE 5 — Bruyère Health

**Method:** `https://www.bruyere.org/en/services` (the A–Z Programs and Services index) LOADED-OK 200, 55,674 bytes; every service link extracted (37 unique). **`bruyere.org/sitemap.xml` → 404** (no root sitemap; the A–Z page is the enumeration). Most of the A–Z is 65+-only and therefore OUT of scope for us — Care of the Elderly, Geriatric Assessment Outreach Team, John and Jennifer Ruddy Geriatric Day Hospital, Joie de vivre Adult Day Program, Memory Clinic, Senior Living (Besserer Place / The Villas), four LTC homes. Two clear the 0–65 bar.

### Bruyère Health — Physical Medicine and Rehabilitation Clinic (incl. the spasticity/hypertonicity clinic)
- **What it is:** an outpatient physiatrist consultation clinic. Named streams, quoted: "Stroke rehabilitation; Consultation; Fast track stroke rehabilitation consultations; **Spasticity/ hypertonicity, outpatient clinics**; Musculoskeletal, outpatient clinics; Specialty consultation to geriatric rehabilitation, palliative care, complex medical care and family medicine."
- **Who runs it:** Bruyère Health (public hospital corporation), Élisabeth-Bruyère site.
- **Which municipality:** City of Ottawa, 75 Bruyère St., room 321YY, K1N 5C8.
- **Catchment:** not stated on the page — flag. Bruyère is a Champlain-region hospital.
- **Disability hook (quoted, from the parent programs page):** "Bruyère Health provides a wide range of vital programs and services, and specializes in compassionate health care for some of the most vulnerable people in our community: the frail elderly, people with chronic and terminal illness, **and persons with disabilities**." The clinic-level hook is the spasticity/hypertonicity stream — that is CP, MS, stroke and brain-injury tone management, an in-population service.
- **Ages:** not age-gated on the page. NOT a seniors-only service — this is the one Bruyère outpatient clinic that is clearly open below 65.
- **Cost:** OHIP; not priced.
- **How to apply (quoted):** "Direct inquiries to the coordinator: 613-562-6262 ext. 1007. Fax referrals to: 613 562-6312. Hours of operation: Monday to Friday, 8 a.m. to 4 p.m." Referral-based.
- **URLs:** parent `https://www.bruyere.org/en/services` LOADED-OK (200, 55,674 b); child `https://www.bruyere.org/en/physical-medicine-rehabilitation` LOADED-OK (200, 67,991 b); sibling `https://www.bruyere.org/en/rehabilitation` LOADED-OK (200, 78,578 b).
- **Contact:** coordinator 613-562-6262 ext. 1007; department 613-562-6262 ext. 1758; fax 613-562-6312; 75 Bruyère St., room 321YY, Ottawa ON K1N 5C8.
- **Currency evidence:** the sibling Rehabilitation page carries a dated process change — "**Effective December 2, 2024**, referrals for Complex Care should be submitted through the Ocean eReferral website." ⚠ Site footer reads "© Copyright 2024" — currency is adequate but not strong; a verifier should phone.
- **Confidence:** medium-high.
- **Already carried?** `grep -i "Bruyère"` and `grep -i "Bruyere"` → 0 in `data/`, 0 in the 396-row pool other than **O332 "Bruyère Health — Palliative Care"**, which is a different unit. NEW.

### Bruyère Health — Complex Care (Saint-Vincent Hospital), incl. chronic assisted ventilator care
- **What it is:** hospital-based complex medical care in two streams — short-term (average 90-day stay, low-intensity rehab, wound care) and **long-term complex medical including ventilator care and dialysis**. This is where an adult under 65 with very high medical/physical support needs actually lives when home and LTC cannot meet the need.
- **Who runs it:** Bruyère Health — Saint-Vincent Hospital, 60 Cambridge Street North.
- **Which municipality:** City of Ottawa.
- **Catchment:** not stated; regional.
- **Disability hook (quoted):** "The common admission requirement for both streams is that patients need the support of others to complete their activities of daily living including: bed mobility, transfers, toileting and feeding." And: long-term complex care "includes: **Chronic assisted ventilator care patients who require permanent ventilator care**, and People who have chronic renal failure and require hemodialysis or peritoneal dialysis."
- **Ages:** **not age-gated** — and the page says so about the palliative approach explicitly: "palliative care treats people with complex illness **at any age and any stage** and not just at end of life." In scope.
- **Cost:** OHIP; not priced.
- **How to apply (quoted):** "Any registered healthcare provider can submit a referral. Effective December 2, 2024, referrals for complex care should be submitted through the Ocean eReferral website." Family cannot self-refer. Discharge routes explicitly through **Ontario Health atHome** (pool O004).
- **URLs:** `https://www.bruyere.org/en/complex-continuing-care` LOADED-OK (200, 86,771 b). Also fetched: `/en/s-saint-vincent-hospital` (68,027 b), `/en/bruyere-helpline` "Red Dot Alerts – Formerly Bruyère Helpline" (72,452 b) — the latter not written up; **name-change lead** worth a verifier's minute.
- **Contact:** Clinical Admissions Coordinator, Bruyère Health Saint-Vincent Hospital, 60 Cambridge Street North, Ottawa ON K1R 7A5, 613-562-6262 ext. 4050 (complex care) / ext. 1488 (rehabilitation).
- **Currency evidence:** the 2024-12-02 Ocean eReferral switchover, restated identically on two sibling pages.
- **Confidence:** medium-high.
- **Already carried?** 0 hits in `data/`; not in the pool. NEW.

---

## ANGLE 5 — Queensway Carleton Hospital (QCH)

**Method:** `https://www.qch.on.ca/sitemap.xml` LOADED-OK 200, 52,264 bytes, **358 URLs enumerated** (full list retained in scratch). The overwhelming majority are governance, childbirth virtual-tour and geriatric pages. QCH's disability-relevant surface for 0–65 is its Mental Health Program; its Geriatrics cluster (GDH, GEM, BERT, ACE, SubAcuteGeriatrics, Dementia, FallPreventionforSeniors, InpatientGeriatricConsultService, BehaviourSupportClinicalService) is 65+ and **OUT of scope** — recorded as a scoped absence, not a gap.

### QCH Mental Health Program — One Step Transitional Day Treatment Program, Working with Emotions group, Medication Clinic
- **What it is:** the outpatient arm of QCH's Mental Health Program: an 8-week structured day treatment program, an 8-week emotion-regulation group, and an outpatient medication/monitoring clinic.
- **Who runs it:** Queensway Carleton Hospital (public community hospital), 3045 Baseline Road.
- **Which municipality:** City of Ottawa (west end); the page also names telemedicine outreach to Arnprior & District Memorial Hospital and Carleton Place Memorial Hospital.
- **Catchment:** west Ottawa + regional partner hospitals; not otherwise bounded on the page.
- **Disability hook (quoted):** One Step is "an eight-week group program designed to support people taking steps towards transitioning from the hospital to the community. The program focuses on stabilization, recovery and growth, promoting the use of skills to improve individuals' functioning and connection to social supports." Medication Clinic is "for medication administration, monitoring and support including RN assessment for outpatients on Long-Acting Injections, **Community Treatment Orders**, Clozapine treatment/monitoring" — CTO and clozapine monitoring are serious-mental-illness markers.
- **Ages (quoted):** "Participants must be over the age of 18 and attend four days per week (Monday to Thursday) for two hours per day for eight weeks."
- **Working with Emotions (quoted):** "an eight-week group program that runs once per week for 90-minute sessions… emotional regulation, distress tolerance, mindfulness and interpersonal skills."
- **Cost:** OHIP; not priced.
- **How to apply:** not stated on the page — flag for the verifier. The page instead lists community routes.
- **Route facts published on the page (worth carrying in their own right):** "24 Hour Mental Health Crisis Line **613-722-6914** (within Ottawa)/**1-866-966-0991** (outside Ottawa)"; "Suicide Crisis Helpline (call or text) 9-8-8"; "Kids Help Phone 1-800-668-6868"; and it names **Access MHA** — a third independent corroboration of AccessMHA. ⚠ Note the crisis-line out-of-town number here is **1-866-966-0991** while Montfort publishes **1-866-996-0991** for the same line — **the two hospitals disagree on one digit.** Flagged, not resolved.
- **Also named:** "**Recovery Connections** program through which peer and family support workers provide support to people in hospital experiencing mental health and/or substance use issues **and their family and friends**" — QCH says it is a partner. Family-facing; recorded as a LEAD (not verified on its own site).
- **URLs:** `https://www.qch.on.ca/sitemap.xml` LOADED-OK (200, 358 URLs); `https://www.qch.on.ca/MentalHealth` LOADED-OK (200, 112,103 b, body read and quoted); `https://www.qch.on.ca/departmentsServices` LOADED-OK (200, 103,699 b); `https://www.qch.on.ca/QueenswayCarletonRehabilitationCentre` LOADED-OK (200, 100,108 b, fetched not written up).
- **Contact:** Queensway Carleton Hospital, 3045 Baseline Road, Ottawa ON K2H 8P4, (613) 721-2000.
- **Currency evidence:** weak — the page carries no date and the footer copyright year is templated. The 9-8-8 helpline reference dates it to 2023-or-later. **Confidence: medium** on currency, high on existence.
- **Already carried?** `grep -i Queensway data/` → 1 hit in each file, both false positives (Toronto's `loc_neighbours_community_homes`; York's `prog_york_adult_day_programs`). NEW.

---

## ANGLE 5 — Hôpital Montfort (francophone) ⭐

**Block and how I got round it:** `hopitalmontfort.com` sits behind a **Cloudflare "Just a moment…" interstitial** — the measured blocked-200 variant. `curl --compressed` + Chrome UA + cookie jar + `Accept-Language: fr-CA` → **403, 5,736 bytes, body = "Just a moment... Enable JavaScript and cookies to continue"**, on every path, on repeat attempts. `https://r.jina.ai/https://hopitalmontfort.com/…` → **403** as well. **WebFetch's renderer passed the challenge** (it returned a clean 404 for a wrong path and real content for right ones), so: *Montfort blocks datacentre curl and r.jina.ai; use WebFetch or a browser.* One incidental `curl` to `/wp-json/…` slipped through and returned a rendered Drupal 404 (145,209 b, `lang="fr"`), which is how I learned the site is Drupal and French-first (`/fr/…`, `/en/…`). `sitemap.xml` via WebFetch contains only corporate/news/`node` URLs — **the sitemap is not the service enumeration on this host.**

### Hôpital Montfort — Outpatient Mental Health Clinics (Cliniques de santé mentale), Level 00 Wing B, Room 00B190
The francophone outpatient psychiatry set. Twelve named clinics/groups on one page; the four that matter most for our population:
- **Psychiatric Consultation** — eligibility quoted: "Be between the ages of 18 and 65 and live in Ontario" with a valid Health Card. Physician/NP/inpatient referral. **That age band is exactly our population bound.**
- **Transition Clinic for Young Adults (CAJAR)** — **ages 16–24**, professional referral. This is a francophone service sitting directly on the 18-transition cliff, which this project treats as a priority moment.
- **Day Hospital** — mood/anxiety disorders with severe symptoms, **ages 18–65**, physician referral. Exclusions quoted: "Substance use problems," "Housing and/or transportation problems," "Psychotic disorders (with some exceptions)."
- **Borderline Personality Disorder Clinic** — "diagnosed with borderline personality traits or disorder whose symptom severity interferes with functioning"; a **12-week DBT skills group, once a week, three-hour sessions.**
- Others named: Medication Clinic (Montfort psychiatrists' own clients only); Anxiety Management Group; Multidisciplinary Team Follow-up; Transitional Discharge Model (TDM); **Perinatal Psychiatry Clinic** ("pregnant or postpartum women who had mental health problems before pregnancy, who develop them during pregnancy or after giving birth" — "You must obtain a referral from your family physician"); Recovery Through Activity for Psychosis (RAP); Community Stepped-Care Telehealth Program; and **Ontario Structured Psychotherapy**.
- **The self-referral fact:** the page's own note — **"Only OSP allows self-referral; all other clinics require professional referrals."** And Montfort's OSP entry independently corroborates the OSP-East routing: "Self-referral via AccessMHA platform OR physician/NP referral through Ocean eReferral system," contact "Royal Ottawa Mental Health Centre: +1 (877) 527-8207." (⚠ Note: **877**-527-8207 here vs **833**-527-8207 on accessmha.ca — a second inter-source phone discrepancy. Flagged, not resolved.)
- **Contact:** 613-746-4621 x 3579 for essentially every clinic; fax 613-748-4938 (psychiatric consultation). Address: Level 00 – Wing B, Room 00B190.
- **URLs:** `https://hopitalmontfort.com/en/cliniquessantementale` LOADED-OK via WebFetch (Cloudflare-blocked to curl/r.jina.ai — see above).
- **Confidence:** high on content; **medium on currency** (no date rendered through WebFetch's conversion).
- **Already carried?** `grep -i Montfort data/` → **0**. In the pool, only **O012 "Montfort Renaissance – Centre de services Guigues"**, which is a **different corporate body** (Montfort Renaissance is a separate community agency from Hôpital Montfort). NEW.

### Hôpital Montfort — Assertive Community Treatment (ACT) Team, Ottawa ⭐
- **What it is:** the **francophone** ACT team for Ottawa — a mobile multidisciplinary mental-health team that supports and accompanies people in their own living environment.
- **Catchment + eligibility (quoted):** "French-speaking individuals 18 years of age and older who live in the Ottawa area," serving those with "schizophrenia, mood disorders or other psychotic disorders."
- **Ages:** 18+.
- **How to apply — the valuable bit:** referrals accepted "from family physicians, psychiatrists, community agencies, hospitals, **individuals, family, friends**, or healthcare professionals" — i.e. **a family member can refer directly.**
- **Contact:** **613-688-1083**; Monday–Friday 8 a.m.–4 p.m.; crisis line 613-722-6914 / 1-866-996-0991.
- **URL:** `https://hopitalmontfort.com/en/care-admin/community-services` LOADED-OK via WebFetch.
- **Confidence:** high. **Already carried?** 0. NEW.
- **Same page, also new, also Montfort-run:** **Community Treatment Order Coordination (CTOC)** — physician referral only, serves "Ottawa and rural Champlain territory," 613-746-4621 ext. 3564, otmc-cto@montfort.on.ca. A CTO-coordination door is a real thing families of people with serious mental illness need and nothing in the pool covers it. **Prescott-Russell Community Mental Health Centre** (also Montfort-run) is 16+, Prescott-Russell only — **OUT of Ottawa's catchment**, recorded so a verifier does not mis-file it.
- **Also named and NOT chased:** "Programme de télésanté mentale communautaire par étapes (PTMCPE)" — `https://hopitalmontfort.com/en/PTMCPE` — "targets French-speaking patients aged 18 and over, living in Ontario"; a province-wide francophone stepped-care telehealth programme. **LEAD, not verified.**

---

# ANGLE 4 — MCCSS-funded agency registers

## ⚠ SEED SET, NOT A CENSUS
Everything in this section is a **seed set**. No register I found lists MCCSS transfer-payment recipients by municipality with a current date. The licensed-residence register is real and enumerable but **stale by design** (see below); the Public Accounts payment schedule is current but **carries no geography column**. Neither can support an absence claim about "all MCCSS-funded agencies in Ottawa," and I make none.

## Register 1 — Licensed Children's Residences in Ontario (MCCSS licence register) — ENUMERATED IN FULL

**Source:** `data.ontario.ca` dataset `licensed-childrens-residences-in-ontario`, resource **Data (CSV)**, `https://files.ontario.ca/opendata/childrens_residences_opendata_-_oct_10.csv` LOADED-OK (200, 31,008 bytes). Dataset `metadata_modified 2026-06-09`.
**Enumeration, not a place-name grep:** parsed all **423 rows**, all `Lic_Type = CR`, grouped by the register's own `Region` field → East 125, Central 102, West 95, Toronto 80, North 21. Then took every row whose `Civ_City` is a City-of-Ottawa community (Ottawa, Orleans, Nepean, Kanata, Stittsville, Carp, Navan, Richmond, Gloucester, Vanier, …): **28 licences held by 16 distinct licensees.**

**⚠ CURRENCY — the register is old.** Its filename says `oct_10` and every `Ex_Date` falls in **2016–2017**. It is the ONLY resource the province publishes under this dataset. So: **STRONG for existence and corporate name, USELESS for currency.** Every candidate below therefore got an own-site leg before I recorded it.

**The 16 Ottawa licensees, with pool status:**
| Licensee (register's own spelling) | Licences | Pool status |
|---|---|---|
| Bairn Croft Residential Services Inc. | 3 (Orleans) | already O074 |
| Christian Horizons | 1 (Ottawa) | already O078 (now Karis) |
| OTTAWA-CARLETON ASSOCIATION FOR PERSONS WITH DEVELOPMENTAL DISABILITIES (OCAPDD) | 1 | already O169 |
| Partners in Parenting Inc. | 1 | already O065 / O286 |
| Roger's House for Palliative Care | 1 (cap 10) | already O324 (Roger Neilson House) |
| THE OTTAWA ROTARY HOME | 1 (cap 13) | already O064 |
| YOUTH SERVICES BUREAU OF OTTAWA | 1 | already O229 |
| **ROBERTS / SMART CENTRE** | 3 (Ottawa, Nepean ×2) | **NEW — written up below** |
| **MARYHOMES INC.** | **6** (Orleans ×4, Navan, Ottawa) | **NEW — largest Ottawa licensee by licence count** |
| **Terrace Youth Residential Services Inc.** | 2 (Carp, Stittsville) | **NEW** |
| **Main Street Community Services** | 2 (Kanata, Richmond) | **NEW** |
| **ST MARY'S HOME** | 1 (cap 23 — largest single residence) | **NEW** |
| **Genesis Residential Treatment Program Inc.** | 2 (Ottawa) | **NEW** |
| **STOREY HOMES LTD. (OTTAWA)** | 1 | **NEW** |
| **Camey Group Home Inc.** | 1 (cap 8) | **NEW** |
| **Kom's Kids Kare** | 1 (Nepean, cap 4) | **NEW** |
`grep -ic` each of the nine new names against `ottawa_pool.csv`, `data/local_resources.csv` and `data/programs.csv` → **0 everywhere.**

### Roberts/Smart Centre (R/SC) ⭐ — the biggest miss on this angle
- **What it is:** a 50-year-old Ottawa children's mental health treatment agency running eight distinct programs — Secure Treatment, Open Live-in Treatment, **Day Treatment (Section 23-style classrooms)**, the Roberts/Smart Academy (DCLA), School-Based Mental Health, CORATH (anti-trafficking), Community Reintegration, and **Support for families**.
- **Who runs it:** Roberts/Smart Centre, a charity/agency (MCCSS-licensed; three CR licences on the register), founded 1973 ("Transforming the lives of Ontario's most vulnerable youth since 1973").
- **Which municipality:** City of Ottawa — Ottawa ×1, Nepean ×2 on the register; head office 1737 Woodward Dr.
- **Catchment (quoted):** "Support the most critical 2 to 5% of youth with complex mental health and behavioural needs **from across the province of Ontario**." Day Treatment is narrower: "The English Day Treatment programs are available in the **City of Ottawa** and the French program is in the Township of Alfred and Plantagenet and serving the United Counties of Prescott and Russell."
- **Disability hook (quoted):** "We provide treatment to youth dealing with complex mental health and behavioural challenges"; Day Treatment is for "youth facing severe mental health and behavioural challenges."
- **Ages (quoted):** Day Treatment "students grades 7 to 12"; CORATH "youth, aged 12 to 24."
- **Cost:** not published (MCCSS-funded).
- **How to apply — the routing fact:** "**Program admission is decided upon by the Coordinated Referral Committees located in the corresponding region.** For inquiries about the Day Treatment Program, contact our Intake team or speak to your school." This is **the same Coordinated Access and Referral Committee (Section 23) mechanism The Royal's Adolescent Day Treatment Unit names** — two independent Ottawa institutions routing through one committee the pool has no row for.
- **School-board partners named:** English Day Treatment "in partnership with the **M.F. McHugh Education Centre**, delivered through the **Ottawa-Carleton District School Board (OCDSB)** and **Ottawa Catholic School Board (OCSB)**." French programme ("l'Annexe") with **CSDCEO** in Alfred and Plantagenet. Capacity: "Three programs with a capacity of 8 students per classroom."
- **URLs:** `https://www.robertssmartcentre.com/` LOADED-OK (200, 167,136 b); `/contact/` LOADED-OK (200, 159,480 b); `/day-treatment/` LOADED-OK (200, 164,190 b). ⚠ `/contact-us/` **404s** — the working path is `/contact/`. Site is WordPress+Divi; **`wp-json/wp/v2/pages` returns raw Divi shortcodes, not prose** (the measured `wp-json` trap) — it was still useful for the 42-page slug list and `modified` dates, but the CONTENT had to come from the rendered HTML.
- **Contact (from `/contact/`):** Head Office, Roberts/Smart Centre, **1737 Woodward Dr. Suite 104, Ottawa ON K2C 0P9**; (613) 728-1946; fax (613) 728-4986; toll-free 1-800-279-9941; **TTY 613-235-2257**; info@rsc-crs.com. **Intake Office: (613) 728-1946 ext. 236, intake@rsc-crs.com.** CORATH: **SMS (613) 576-4006**, toll-free 1-888-918-0186, corath@rsc-crs.com.
- **Currency evidence — strong:** wp-json `modified` dates show `home` 2025-08-21, `contact` 2025-03-11, `about` **2026-03-09**, `corath` **2026-02-04**, `employees` 2026-02-04. News post 2025-09-15 reports the 11th Annual Fall Classic raising $60K; the 2024–25 annual-report post states "**We achieved re-accreditation through 2029, secured full licensing for our Secure Reintegration program**."
- **Confidence:** high.
- **Modality + provenance:** enumerated out of the MCCSS licensed-children's-residence register, then own-site leg. **No web search was used to find it.**
- **Already carried?** 0 hits in pool and in `data/`. NEW.

### MARYHOMES INC. — six Ottawa licences, thinnest web presence
- **What it is:** a residential/foster-care operator holding **six** MCCSS children's-residence licences inside Ottawa (four in Orleans, one Navan, one Ottawa; capacities 8–9) — **more Ottawa licences than any other body on the register**, and it appears nowhere in the 396-row pool. Its own site names Clinical services including an "**Occupational Therapist & Behavioral Therapist**", an "**Assessment & Emergency Program**", "Animal Assisted Counseling", Programs, Homes and Family sections.
- **Which municipality:** City of Ottawa — Orleans ×4, Navan ×1, Ottawa ×1.
- **Disability hook:** **NOT YET ESTABLISHED to the evidence bar.** The named OT/behavioural-therapist and assessment services are a strong indicator, but I did not extract eligibility prose — the site is a JS/menu-driven build and the homepage body I retrieved is a navigation menu only (62,205 bytes, extracted text = menu labels). **Do not ship on my evidence; this is a high-priority verify.**
- **URLs:** `https://maryhomes.ca/` LOADED-OK 200, 62,205 bytes — **but the body verified as menu chrome only.** Marked JS-only for content purposes.
- **Currency evidence:** none obtained. Register entry is 2016-vintage.
- **Confidence:** **medium on existence (register + live domain), LOW on scope.**
- **Already carried?** 0. NEW.

### Terrace Youth Residential Services Inc. — ⚠ host returns HTTP 526
- Two licences (Carp, Stittsville, cap 6 each). `https://www.terraceyouth.ca/` → **HTTP 526 with a 149,479-byte body** (Cloudflare "invalid SSL certificate" at origin). Per the brief's rule this is a TLS/bot-block symptom, **not evidence of death** — and a 149KB body came back, so something is serving. **Not resolved.** Next step for a verifier is a registry (Wayback CDX / CRA charity search), not another domain probe. `grep` → 0 in pool and `data/`. NEW, unverified.

### Main Street Community Services and Genesis Residential Treatment Program Inc. — domains do not resolve
- `https://mainstreetcommunityservices.ca/` → **curl exit 000** (no connection). `https://genesisresidential.ca/` → **curl exit 000**. Both guessed domains; neither is a confirmed dissolution. Per the brief, a failed domain probe is **not** a liveness finding — the correct next step is a registry, which I did not have budget to run for these two. **LEADS ONLY.** Main Street holds Kanata + Richmond licences; Genesis holds two Ottawa licences (cap 8, cap 6). `grep` → 0. NEW, unverified.

### ST MARY'S HOME — largest single Ottawa children's residence (capacity 23)
- `https://www.stmaryshome.com/` LOADED-OK (200, 106,330 b) — fetched, **not read in depth this pass**. Register capacity 23 is by far the largest Ottawa CR licence. St Mary's Home's known focus is pregnant and parenting young women, so **the disability hook is unestablished and may fail scope**; recorded so a verifier can settle it rather than rediscover it. `grep` → 0.

### STOREY HOMES LTD. (OTTAWA), Camey Group Home Inc., Kom's Kids Kare — recorded names, unverified
- `https://www.storeyhomes.ca/` LOADED-OK (200, 74,461 b), not read in depth. Camey Group Home Inc. (Ottawa, cap 8) and Kom's Kids Kare (Nepean, cap 4) — **no own-site leg attempted**; these are exactly the "weak or no web presence" bodies the angle was aimed at, and they are the residue I could not close. `grep` → 0 for all three.


## Register 2 — Public Accounts of Ontario, Detailed Schedule of Payments (**"Formerly Public Accounts: Volume 3"**) — ENUMERATED IN FULL FOR MCCSS ⭐

**⚠ This directly qualifies the Durham finding I was told to verify.** The Durham agent measured that "no TPA register is published on `data.ontario.ca`: all 21 relevant datasets carry ZERO resources." **I confirm that for the datasets named "transfer payment …"** — I ran `package_search` for `transfer+payment`, `transfer+payment+recipients`, `public+accounts` and `children+community+social+services` (counts 67 / 73 / 44 / 416) and **every** one of `transfer-payment-contracting-data`, `transfer-payment-organization-reporting`, `transfer-payment-data-set`, `transfer-payment-agency-building-conditions`, `transfer-payment-programs-tracking-tool`, `board-transfer-payment-reporting-data`, `transfer-payment-funding-package-road-map`, `transfer-payment-agency-major-capital-projects`, `transfer-payment-agency-risk-assessment-reporting`, `staffing-and-compensation-data-for-transfer-payment-agencies`, `voluntary-sector-relations-unit-vsru-transfer-payment-agreements-data`, `children-and-youth-services-transfer-payment-agency-collective-bargaining-data`, `data-on-children-and-youth-services-funding-for-transfer-payment-agencies`, `ministry-of-children-and-youth-services-transfer-payment-agency-risk-assessment`, `ministry-of-community-and-social-services-transfer-payment-tp-service-costing-database` etc. returned **`res: 0`** — inventory stubs with no downloadable file.

**BUT the recipient list IS published, under a different name.** `public-accounts-detailed-schedule-of-payments` carries **23 resources**, and its own description reads: "(_Formerly Public Accounts: Volume 3_)… This dataset contains the details of payments made by ministries to vendors (including sales tax) **and transfer payment recipients** that are not deemed to be prohibited by the Freedom of Information and Protection of Privacy Act." **So the answer to "is the MCCSS transfer-payment recipient schedule on data.ontario.ca?" is YES — you have to look for "Detailed Schedule of Payments", not "transfer payment".** Worth propagating to the other areas.

**What I downloaded and enumerated:** resource **2024-2025 (EN)**, `https://data.ontario.ca/dataset/56c9a95f-c7b6-40ee-a4b8-d2343e51c83d/resource/1677dc37-00e5-437a-bb39-c918b243f9a9/download/1677dc37-00e5-437a-bb39-c918b243f9a9.csv` — LOADED-OK 200, **1,931,765 bytes**, `last-modified: Fri, 14 Nov 2025`. Columns: `Amount $, Ministry, Category, Payment Detail, Recipient, Statutory, Additional Detail`. **15,571 rows total; 1,367 for "Ministry Of Children, Community And Social Services", of which 1,187 are `Category = Transfer Payments`.** I enumerated all 1,187 — no place-name grep of the source.

**⚠ THE REGISTER'S LIMIT, stated plainly:** it has **no geography column**. Ottawa recipients can only be picked out by NAME, so this identification **under-recalls by construction** — an agency called "Maryhomes Inc" or "Bairn Croft" carries no place token and would be invisible to any name scan. Treat the 40 hits below as a floor, never a count.

**Name scan over the full 1,187 (tokens: ottawa|carleton|nepean|orléans|kanata|gloucester|vanier|stittsville|rideau|champlain|eastern ontario|prescott|russell|cheo|outaouais) → 40 recipients.** Already in the pool: City Of Ottawa; Children's Aid Society Of Ottawa (O228); CHEO–Ottawa Children's Treatment Centre (O003/O025) $57,176,791; OCAPDD (O169) $32,642,952; Youth Services Bureau (O229) $15,003,999; Association Pour L'Integration Sociale D'Ottawa (O275) $12,092,767; The Ottawa Rotary Home (O064) $3,986,274; Ronald McDonald House Ottawa (O216) $3,850,000; L'Arche-Ottawa (O171) $2,987,189; John Howard Society Of Ottawa (O137/O339) $2,475,064; WOCRC (O019) $2,167,922; Royal Ottawa Health Care Group (O232/O280) $1,162,304; Eastern Ottawa Resource Centre (O018) $891,072; Ottawa Victim Services (O341) $757,452; CSC Vanier (O109) $334,254.
**Also confirmed by the cross-check I ran of the 16 residence licensees against this schedule:** **Roberts / Smart Centre → $1,207,800**, **St Mary's Home → $1,026,311**, **Karis Disability Services → $188,233,672** (province-wide). Bairn Croft, Maryhomes, Terrace Youth, Main Street, Storey, Camey, Kom's Kids, Genesis and Partners in Parenting have **no MCCSS transfer-payment row of their own** — consistent with per-diem/purchase-of-service funding flowing through a CAS or another agency rather than a direct TPA agreement. Recorded because it is a real structural fact about how these bodies are funded, not evidence they are inactive.

### Ottawa-Carleton Lifeskills Inc. (OCL) ⭐⭐ — $17,575,414 of MCCSS money and not one mention in the 396-row pool
- **What it is:** a developmental-services agency running four core programs for adults with developmental disabilities — Residential Support, Supported Independent Living (SIL/ESIL), Home Share, and Day Support. Operating since 1985.
- **Who runs it:** Ottawa-Carleton Lifeskills Inc., non-profit/charity (Business # 10780 5673 RT0001).
- **Which municipality:** City of Ottawa — head office **9–1 Brewer Hunt Way, Kanata, ON K2K 2B5**; programmes concentrated in the city's west end.
- **Catchment:** Ottawa (agency's own framing: "OCL serves more than 200 individuals").
- **Disability hook (quoted from its own home page):** "Improving the quality of life for adults with developmental disabilities and their families… Developmental Disabilities: Down Syndrome, Autism, Asperger Syndrome, FASD, **Dual Diagnosis**. Disorders: Bipolar, Seizure, Psychotic, Personality, Panic, Anxiety, Reactive Detachment, Oppositional Defiance Disorder. We also help parents/families with services for their adult children with DD who are also: **Blind, Deaf, Non-verbal**." That is one of the most explicit multi-diagnosis eligibility statements I saw anywhere in this sweep.
- **Ages:** adults (18+).
- **Cost:** MCCSS-funded; the site carries a **"Financial Assistance"** page (modified 2024-01-29) not read this pass.
- **How to apply:** DSO Eastern Region is the door for MCCSS-funded adult DS (pool O002); OCL's own site offers "Book a tour" and a "Program Registration" contact form.
- **URLs:** `https://ocl.ca/` LOADED-OK (200, 95,599 b, body read and quoted); `https://ocl.ca/about-ocl-1/` LOADED-OK (200, 45,297 b); **`https://ocl.ca/wp-json/wp/v2/pages?per_page=50` LOADED-OK (200, 8,555 b) and here wp-json WORKED** — it returned a clean 50-page slug/link/`modified` inventory (unlike Roberts/Smart's Divi shortcodes). Programme child pages, all real paths: `/programs/residential-program/`, `/programs/independent-living-program/` (SIL/ESIL, mod 2024-10-01), `/programs/home-share-program/`, `/programs/community-day-supports/`, `/financial-assistance/`, `/french-language-services/`, `/family-resources/`, `/resources-for-adults-with-developmental-disabilities/`, `/fetal-alcohol-spectrum-disorder/`, `/about-ocl/annual-reports/`.
- **Contact:** Ottawa-Carleton Lifeskills Inc., 9 – 1 Brewer Hunt Way, Kanata ON K2K 2B5; **Tel 613.254.9400**; Fax 613.254.8414; info@ocl.ca.
- **Currency evidence — two independent, both strong:** (1) **$17,575,414 in MCCSS transfer payments in the 2024-25 Public Accounts**, a government financial statement; (2) wp-json `modified` timestamps — **Board of Directors 2026-07-14**, Annual Reports **2026-01-30**, Board Recruitment 2025-12-08, Careers 2025-12-05.
- **Confidence:** high.
- **Modality + provenance:** **found by enumerating the Public Accounts MCCSS schedule** — not by any directory, not by an Ottawa disability search. One WebSearch was then used only to locate its domain (`ocl.ca`, which is not guessable from the name).
- **Already carried?** `grep -ic "Lifeskills"` → **0 in the pool, 0 in `data/local_resources.csv`, 0 in `data/programs.csv`.** NEW. **On dollar volume this is the largest single Ottawa developmental-services provider absent from the pool.**

### Ottawa Foyers Partage (OFP) ⭐ — $7,745,880 MCCSS, francophone, and it runs RESPITE
- **What it is:** a 40-year-old bilingual/francophone disability-services organisation. Four services named on its own home page: **Supportive Housing · Flexible Community Programming · Respite · Passport Administration.**
- **Who runs it:** Ottawa Foyers Partage (non-profit).
- **Which municipality:** City of Ottawa.
- **Catchment (from the champlainhealthline record):** Ottawa. Eligibility there, quoted: "Individuals 18 years and over with a developmental disability **and their caregivers**."
- **Disability hook (quoted, own site):** "OFP provides support to empower people with disabilities to engage with the world"; the healthline record adds "permanent housing and programming for people with multiple disabilities" and "**in-home day respite for caregivers**."
- **Ages:** 18+.
- **How to apply:** MCCSS-funded adult DS goes through DSO Eastern Region — OFP's own contact page carries the redirect verbatim, in both languages: "Si vous désirez avoir accès à des services résidentiels et non résidentiels pour les adultes qui ont une déficience intellectuelle, financés par le ministère des Services sociaux et communautaires, s.v.p. joindre les Services de l'Ontario pour les personnes ayant une déficience intellectuelle (SOPDIRE)… admin@dsoer.ca; Téléphone: 1 855 376-3737." **Note the French acronym SOPDIRE for DSOER — a fourth alias for the same door, on top of the three the pool's O002 already flags.**
- **⚠ FLAG — "Passport Administration":** OFP lists Passport Administration as one of its four services. Pool row O001 records **March of Dimes Canada** as the Eastern Region Passport agency. These are not necessarily in conflict (a provider can administer an individual's Passport funds without being the regional Passport agency) but **a verifier must settle which role OFP plays before any row asserts either.**
- **⚠ CORRECTION, both sides quoted — the address in the index records is out of date.** The search-surfaced healthline/211 record gives "**44 Eccles St Suite 50, Ottawa, ON, K1R 6S4**"; **OFP's own contact page, loaded today, gives "Ottawa Foyers Partage, 764 Belfast Road, Ottawa, ON, K1G 0Z5"** and its own page `<title>` is "Ottawa Foyers Partage | Disability Services | **764 Belfast Road**, Ottawa". Phone agrees (613-744-3562); email on the own site is **info@ofp.ca**. Office hours published: Mon–Fri 8:30–4:30, closed weekends. **The first-party address supersedes the index.**
- **URLs:** `https://www.ottawafoyerspartage.org/` LOADED-OK (200, 1,142,217 b — Wix); `https://www.ottawafoyerspartage.org/contact-us` LOADED-OK (200, 942,086 b). Both bodies read and quoted.
- **Currency evidence — first-party, dated, and unusually good:** its own news feed carries "**MCCSS Compliance Inspection (2026)** — We are happy to share that we have successfully completed our annual compliance inspection with the Ministry of Children, Community and Social Services (MCCSS), and have been found to be in compliance." A 2026 ministry compliance inspection is about as strong an "it is running" artefact as exists. Also on the feed: a caregiver-facing explainer "What Is Respite Care, and How Does It Help Family Caregivers?" and "**Ottawa Agencies Sound Alarm Over Deepening Crisis in Developmental Services**" (context for the pool's O203 / waitlist rows).
- **Confidence:** high.
- **Modality + provenance:** Public Accounts MCCSS enumeration → one WebSearch for the domain → own-site leg.
- **Already carried?** `grep -ic "Foyers Partage"` / `"Ottawa Foyers"` → **0 in pool, 0 in `data/`.** NEW. Note the pool's francophone coverage (O012, O021, O109, O120, O123, O237, O253, O275, O345) does not include OFP — the francophone tree has a hole exactly where the money is.

### Youville Centre (Centre Youville Ottawa-Carleton Inc.) — $249,851 MCCSS — BORDERLINE, recorded for a judgment call
- **What it is:** a non-profit for adolescent mothers and their children, with a licensed child development program and a fully accredited secondary school.
- **Disability hook (quoted, and this is what makes it arguable):** "Youville Centre is a non-profit, registered charity and **Accredited Child and Youth Mental Health Agency**… trauma-informed, holistic programs and services include: crisis intervention, **intensive mental health therapy and treatment**, substance use counseling, collaborative problem solving, a licensed child development program with a focus on **infant mental health**, attachment-based parenting programs with intervention and treatment."
- **Ages (quoted):** "If you are between the ages of 14 and 25…"
- **Which municipality:** City of Ottawa. **How to apply:** "(613) 231-5150 Ext. 121 or email us at intake@youvillecentre.org."
- **URL:** `https://youvillecentre.org/` LOADED-OK (200, 168,446 b).
- **Currency evidence:** blog posts dated **25 June 2026** ("Youville Centre Graduation 2026"), 15 April 2026, 20 November 2025.
- **Confidence:** medium. **Scope call for the orchestrator:** it is an accredited child-and-youth *mental health* agency (in-population by this project's own mental-health precedent) but its gate is "pregnant/parenting teen," not disability. I did not elevate it; I did not discard it.
- **Already carried?** 0. NEW.

### Recorded from the same enumeration, NOT written up (name + amount + why)
- **Rideau Community Health Services** — $230,795 MCCSS, and independently **named by The Royal as an OSP East delivery partner**. Two-source, in-population, `grep` → 0 in pool and `data/`. **This is the strongest un-worked lead I am leaving.**
- **The Interdisciplinary Family Centre of Eastern Ontario Inc / Le Centre interdisciplinaire familial de l'Est ontarien** — $192,800; francophone; `grep` → 0. Domain guess `tifc.ca` → curl exit 000 (not a dissolution finding). LEAD.
- **Ottawa Network for Education** — $2,315,498; likely school nutrition, disability hook unestablished. LEAD.
- **Nelson House of Ottawa-Carleton** ($932,439), **Interval House of Ottawa** ($1,268,646), **Ottawa Rape Crisis Centre** ($523,752), **Sexual Assault Support Centre of Ottawa** ($498,929), **Centre francophone d'aide et de lutte contre les agressions à caractère sexuel d'Ottawa** ($482,140), **Immigrant Women Services Ottawa** ($507,586) — VAW/SA sector; in-scope only if they carry a disability stream, which I did not test. The pool's Axis-5 sexuality work (O333–O335) suggests this is worth one pass.
- **Counselling and Family Service Ottawa / Family Services à la famille Ottawa** ($699,012), **Boys & Girls Club of Ottawa** ($857,480), **EBO Financial Education Centre** ($138,500), **Ottawa Community Housing Corporation** ($5,511,528) — named, not assessed.
- **Outside Ottawa's catchment, recorded so nobody re-checks them:** Valoris for Children and Adults of Prescott-Russell ($39.0M), United Counties of Prescott & Russell ($11.2M), Community Living Upper Ottawa Valley ($10.1M — "Upper Ottawa Valley" is Renfrew County, **not** the City of Ottawa; a name-token trap), North Eastern Ontario Family and Children's Services ($23.7M), Eastern Ontario Health Unit ($2.8M — SDG/PR, not Ottawa), Centre Novas–CALACS Prescott-Russell, Services aux victimes Prescott-Russell, YMCA of Northeastern Ontario.


## Register 3 — Ontario Public Sector Salary Disclosure ("Sunshine List"), 2020 compendium

**Finding about the register itself:** `data.ontario.ca` publishes salary disclosure **only up to 2020** — `package_search "salary disclosure"` returns **25 datasets, 1996–2020, none for 2021–2025**. Later years live on ontario.ca's own Sunshine List application, not as open data. So this register is **6 years stale** and can corroborate existence but never currency.
**What I did:** downloaded `en-2020-pssd-compendium.csv` (LOADED-OK, **25,710,457 bytes, 205,855 rows**), filtered to `Sector = "Other Public Sector Employers"` (**8,162 rows, 1,226 distinct employers**), and enumerated them — then name-scanned that enumeration for Ottawa tokens → **47 employers**.
**Value delivered:** it **independently corroborates** both of my biggest Angle-4 finds as real, funded, staffed bodies — "**Ottawa Carleton Lifeskills Inc**" and "**Ottawa Foyers Partage**" each appear with disclosed employees, from a source that is neither their own website nor the Public Accounts. It also gives corporate spellings.
**New names it surfaced that are in neither the pool nor `data/` (all `grep` → 0), recorded as leads:**
- **Ottawa Inner City Health Inc** (7 disclosures) — health services for people experiencing homelessness; ABI/mental-health overlap plausible, hook untested.
- **The Dementia Society of Ottawa and Renfrew County** (1) — **young-onset dementia is under 65**, so this is not automatically out of scope. LEAD.
- **Équipe de santé familiale communautaire de l'est d'Ottawa** (13) — francophone FHT. LEAD.
- **Rideau Community Health Services** (12) — third independent hit on this body (Public Accounts + The Royal's OSP partner list + Sunshine List). **Strongest un-worked lead in this file.**
- **Geriatric Psychiatry Community Services of Ottawa** (1) — 65+, OUT of scope, recorded so it is not re-checked.
- **Catholic Centre for Immigrants Ottawa** (2), **Ottawa YM/YWCA** (6), **St Patrick's Home of Ottawa** (7, LTC), **Ottawa Jewish Home for the Aged** (3, LTC) — named, not assessed.
- ⚠ **Name-token trap recorded:** "**Madame Vanier Children's Services**" matched my `vanier` token but is a **London, Ontario** agency, not Ottawa's Vanier. Same class of trap as "Community Living Upper Ottawa Valley" (= Renfrew County).

---

## ANGLE 5 (continued) — Carleton University Athletics ⭐⭐ CORRECTS A PASS-1 ABSENCE

**⚠ CORRECTION, both sides quoted.** Pass 1's institutions sub-agent recorded (pool row **O380**) "**Other Carleton community-facing checks — nothing beyond what the pool already carries**", alongside O379 recording the READ Initiative as "a **VERIFIED ABSENCE** as a family-facing service." The READ finding I do not dispute. **O380 is refuted:** Carleton Athletics runs a whole community-open adaptive-sport programme with published Fall **2026** dates, a two-tier community/student fee, and named charitable funders — and none of it is in the 396-row pool.

### Carleton Athletics — Inclusive / Para Sports and Recreation programme
- **What it is:** a suite of adaptive sport and fitness programmes run by Carleton University's Athletics department, **open to the general public** at a community rate. Named programmes: **Intro to Para Swim · Adaptive Boccia · Adaptive Strength and Flexibility · Para Personal Training · Junior Ravens Wheelchair Basketball · Ravens Multi Para Sport Camp**, plus documented accessible facilities.
- **Who runs it:** Carleton University Athletics (public university), 1125 Colonel By Drive.
- **Which municipality:** City of Ottawa.
- **Catchment:** not geographically bounded — the fee table's own categories are "Community" and "CU Students," i.e. **membership of the university is not required**. This is the community-access test passed explicitly, in the source's own words.
- **Disability hook (quoted):** Intro to Para Swim "is designed to provide swimmers with **physical, developmental, or sensory disabilities** the opportunity to develop their swimming skills in a supportive and inclusive environment… **In-water support is available**." Adaptive Boccia: "Boccia can be played by anyone, with or without a disability. Recognized Paralympic sport…"
- **Ages (published, per programme):** Para Swim Group #1 **9–16**, Group #2 **14+** ("The age overlap allows flexibility based on comfort and skill level. Coaches may move participants between groups after consulting with parents or guardians"). The Para Sports index page shows further bands: "Ages 10+", "Ages 8–18", "Ages 6–17", "Ages 16+", "Ages 9+", "Ages 14+".
- **Cost (published, and the two-tier structure is the point):**
  - Intro to Para Swim, Fall Term: **Community $150 · CU Students Free** — Fridays **Sept 18 – Dec 4**, Group #1 6:30–7:15pm, Group #2 7:15–8:00pm; "Each session is 45 mins – 12 sessions total." "**Winter Term: There are currently no dates for this term yet.**" "Summer Term: We do not offer this program during the summer due to the high volume of Children's summer camps."
  - Adaptive Boccia, Fall 2026: **$75 for Non-Carleton Students · Free for Carleton Students** — Sundays **Sept 20 – Nov 29, 2026**, 12:30–2:00pm, "10 games in the season", "There are no games on October 11, 2026."
- **Entry requirements, quoted (Para Swim):** "swimmers should: Feel comfortable in the water. Be able to float on their front or back and move around independently in the water. Have an interest in improving their swimming stroke skills." — a real eligibility filter a caregiver needs before registering.
- **How to apply:** online registration portal; "For **new participants**, before committing you can arrange a **trial session**. Contact the Aquatics Department at **aquatics@cunet.carleton.ca**." Boccia via "Register Now". "Registration is required in advance and space is limited."
- **Practical access facts published on the Accessible Facilities page** — unusually good, and directly useful to our families:
  - Pool has "a **gentle-incline ramp and a mechanical PAL chair lift**"; "Swimmers are required to be able to transfer on and off the PAL chair lift independently or with assistance from a support person or caregiver of their choice."
  - Sensory honesty, quoted: "the pool operates at varying capacity throughout the day, and **there is no consistent low-stimulus or quieter time**." For the Fitness Centre: "For individuals who may benefit from a lower-traffic environment, including those with sensory sensitivities, the Fitness Centre is generally less busy from opening until the start of Women's-Only hours."
  - **Para Transpo routing, per building:** "For players who take Para Transpo, access to the Icehouse Building is via **Stop #4: Health Services/CTTC**." Designated Para Transpo pick-up/drop-off near the Ice House and Fieldhouse; O-Train Line 2 (Trillium) serves campus. Accessible parking **P3** (Ice House) and **P5** (Alumni Hall). This dovetails with the pool's Para Transpo rows (O008, O030, O040).
  - Wheelchair-accessible fitness equipment; adaptive personal training; accessible washrooms and change rooms in the Ice House and Fieldhouse; a **Family / Gender-Inclusive Change Room** on the second floor; "**Pool Gallery** (accessible on the 3rd floor) is available for parent/guardians."
- **Funders named (independent corroboration + subsidy evidence):** "We are thankful to **Canadian Tire Jumpstart Charities** for selecting Carleton University to receive a grant from their **Sport Relief Fund**. With Jumpstart's support, we are able to provide equipment, quality coaching and **subsidized registration fees** for all participants who attend our Adaptive Sport programs." Para Swim "is run in partnership with **Swim Ontario** and with **ParaSport® Ontario** supported by the **Ontario Trillium Foundation**", developed with Swim Ontario's **Darda Sales** (paradevelopment@swimontario.com). Boccia thanks the **Toronto Accessible Sports Council** and the **Ontario Cerebral Palsy Sports Association**. (Pool row O323 flags ParaSport Ontario "Find a Club" Ottawa results as not exhaustively enumerated — this is one of them.)
- **URLs:** `https://athletics.carleton.ca/community/inclusive/` LOADED-OK (200, 211,602 b — ⚠ **but the parent page's programme slots render as "Loading… No page posts are available" to my client**, a JS/embed failure, NOT a cancellation); child pages all LOADED-OK with full content: `/community/inclusive/para-swimming/` (200, 198,056 b), `/community/inclusive/adaptive-boccia/` (200, 201,296 b), `/community/inclusive/accessible-facilities/` (200, 203,582 b), `/community/inclusive/para-sports-and-recreation/` (200, 184,162 b).
- **Contact:** aquatics@cunet.carleton.ca (Aquatics Department); Carleton Athletics; locations — Carleton Pool, Alumni Hall (swim); Combatives Studio 2406 / Activity Room 2404 / Multipurpose Room 2409 (boccia).
- **Currency evidence — first-party and explicitly dated into the future:** "Registration for **Fall 2026** Adaptive Boccia is now open," season **Sept 20 – Nov 29, 2026**, with a named blackout date (Oct 11, 2026). Wayback CDX confirms the child URLs were being archived through **2026-05-15**.
- **Confidence:** high.
- **Modality + provenance:** one WebSearch for "Carleton adapted physical activity community Ontario" → the athletics site → **Wayback CDX enumeration of `athletics.carleton.ca/community/inclusive*`** to recover the child URLs the JS parent would not render. The CDX step is what made this work.
- **Already carried?** `grep -ic` "Carleton Athletics" / "Para Swim" / "Boccia" / "Jumpstart" → **0 in the 396-row pool.** NEW.

### ⚠ Possible quiet ending, DATED, flagged not asserted — Carleton "Adaptive Dance"
- `https://athletics.carleton.ca/cu-fitness/adaptive-dance/` **404s today** (200, 72,398 b of Carleton's branded 404 page — verified by body, not status). Wayback CDX shows it returning **200 on 2023-02-03, 2023-05-31, 2023-06-03, 2023-12-11, 2024-01-30, 2024-04-16 and most recently 2025-08-18**, with `/embed/` captured 2025-08-20. It does **not** appear among the `/community/inclusive/*` child URLs archived through 2026.
- **Reading:** either the programme moved during the athletics-site restructure into `/community/inclusive/` under a new name (the brief's "after a relaunch a 404 means URL moved") or it quietly ended between **2025-08-18 and now**. A live search result still points at the dead URL — the exact "still has a live-looking page" shape. **I did not settle it.** Cheapest next step: the Wayback capture of 2025-08-18, then one call to Carleton Athletics.

### Saint Paul University — Counselling and Psychotherapy Centre (CPC) — recorded, scope call needed
- **What it is:** a low-cost bilingual training clinic offering individual, couple and family therapy to the public, delivered by counselling interns.
- **Which municipality:** City of Ottawa — Residence, 150 Hazel St, Second Floor, Ottawa ON K1S 5T8.
- **Catchment:** "people in the **Ottawa-Gatineau** area" — cross-provincial, same shape as pass 1's uOttawa CPSR (O381).
- **Ages:** "open to the general public **16 years and over**, and **12 years and over in family counselling**."
- **Cost:** "$80/hour with a sliding scale (**$10 – $80**) available for clients who qualify."
- **How to apply:** direct booking. **Phone 613-782-3022**, toll-free 1-800-637-6859 ext 3022, **counselling@ustpaul.ca**. Hours published: **Monday–Thursday 9:00 a.m.–8:00 p.m., Friday closed.**
- **Currency evidence — excellent and rare:** the centre publishes a **live wait-time table** on its own front page: Individual Counselling **English approx. 2–6 months / French approx. 2 weeks**; Couples **English 2–3 months / French 2 weeks**; Family **English 2–3 months / French 2 weeks**. **The French-vs-English wait gap (2 weeks vs up to 6 months) is itself a decision-changing fact for a bilingual Ottawa family** and nothing in the pool carries it.
- **URLs:** `https://ustpaul.ca/en/counselling-and-psychotherapy-centre/` LOADED-OK (200, 110,326 b); `/contact-us/` LOADED-OK (200, 108,842 b).
- **⚠ SCOPE CALL for the orchestrator:** this is a **universal** service with **no disability gate** in its eligibility prose. Under the brief that makes it "not a programme keyed to disability" — but the brief also says a universal service is not an absence and is often what the family needs. Pass 1 accepted uOttawa's CPSR (O381) on the same footing, so consistency argues for including this one. **Confidence: high on facts, the include/exclude decision is not mine.**
- **Already carried?** `grep -ic "Saint Paul"` → **0 in pool, 0 in `data/`.** NEW.

