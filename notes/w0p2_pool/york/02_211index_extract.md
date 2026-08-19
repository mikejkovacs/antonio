# York W0P2 — STRUCTURED EXTRACT of the 02-211INDEX file family
Source: `211central.ca` (Findhelp Information Services) enumerated at a Newmarket anchor, `sd=40`;
plus the **Ontario Autism Program Provider List** (`oapproviderlist.ca`) enumerated in full.
Judged ALREADY_CARRIED against `notes/w0p2_pool/00_inventory_york.md` (25 entries). No cross-family dedup attempted.
Every `211central.ca/record/<id>/` cited was LOADED-OK and its `Eligibility` / `Fees` / `Service Area(s)` /
`Last Updated On` fields transcribed. Records with no eligibility prose are flagged **NO-ELIGIBILITY-PROSE**.

---

### 1. loc_findhelp_211_central — CATCHMENT CORRECTION (York)
KIND: correction
CATCHMENT: "211 Central Serving Toronto and Durham, Peel and York Regions" (site banner, verified live 2026-08-19)
DISABILITY_HOOK: n/a — this is the community information & referral backbone, not a disability program
AGES: all
COST: free, 24/7, 180+ languages
ROUTE: dial 2-1-1; database at 211central.ca
URLS: https://211central.ca/ — LOADED-OK
CONTACT: 2-1-1 · 416-392-4605 · 1-800-836-3238 · TTY 1-888-340-1001 · 1 St Clair Ave W 10th Fl, Toronto M4V 1K6
CURRENCY_EVIDENCE: banner live 2026-08-19; every York record in this sweep served from this instance
FINDER_CONFIDENCE: high
ALREADY_CARRIED: **yes — but scoped to Toronto only**
SUGGESTED_DISPOSITION: **CORRECTION (extend, never duplicate)**
RATIONALE: Settles York's `community_info_211` cell by extending `serves_municipalities` to York's nine municipalities. The row's own notes field already instructs this. ⚠ The row's "dispatch line for the Toronto Community Crisis Service" sentence is Toronto-only and must be fenced — York's crisis route is the carried YSSN Crisis Response Network. Full write-up: `00_corrections_02_211index.md` C1.
SOURCE_SECTION: 02_211index_hunt.md — "STEP 1"

---

### 2. York Region Snow Removal Assistance Network (8 municipal programs)
KIND: program (×8)
CATCHMENT: each program's `Service Area(s)` is its own municipality — Aurora · East Gwillimbury · Georgina · King · Markham · Newmarket · Richmond Hill · Whitchurch-Stouffville
DISABILITY_HOOK: **Aurora** — "Residents between 16 and 65, current and valid doctor's certificate confirming they are physically unable to clear snow must be provided"; **King** — "Residents between 12 and 65, physically unable to clear snow with a current and valid doctor's certificate"; **East Gwillimbury** — "Residents aged 65 and older at the date of application or be an applicant with a permanent physical disability"
AGES: disability streams run 12–65 (King) and 16–65 (Aurora) — inside our 0–65 population
COST: Aurora "$200 per household, financial assistance available"; King "None"; East Gwillimbury "a one-time grant of $150 … 150 grants will be available for this pilot program"
ROUTE: Aurora — in person, locations on the website; King — online or downloadable form; East Gwillimbury — in person at the Civic Centre (19000 Leslie St) or EG Sports Complex (1914B Mount Albert Rd)
URLS: /record/92244653/ (Aurora) · /92244738/ (Georgina) · /92218620/ (King) · /92218642/ (Markham) · /92244810/ (Newmarket) · /92218676/ (Richmond Hill) · /92218663/ (Whitchurch-Stouffville) · /92244673/ (East Gwillimbury) — **all LOADED-OK**. Municipal child URLs published on each record — **NOT loaded by me**, flagged for the verifier.
CONTACT: Aurora 905-727-3123 · Georgina 905-476-4301 · King 905-833-5231 · Markham 905-477-5530 · Newmarket 905-895-5193 · Richmond Hill 905-771-8800 · Whitchurch-Stouffville 905-640-1900 · East Gwillimbury 905-478-4282
CURRENCY_EVIDENCE: all eight **Last Updated On November 11, 2025**; Aurora names the current season — "from December 1 to April 1, 2026"
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: Settles the `snow_or_yard_assistance` cell for 8 of 9 municipalities with quoted under-65 disability eligibility and published dollar figures. Textbook case of a seniors-sounding program hiding an in-scope disability stream — exactly the trap the brief names. ⚠ Vaughan has no record in this network; **NOT asserted as an absence** (single-index miss).

---

### 3. York Region Public Health — Dental Clinics (5 sites)
KIND: program
CATCHMENT: `Service Area(s)` "York Region"; sites Markham · Newmarket · Richmond Hill · Sutton (Georgina) · Vaughan
DISABILITY_HOOK: ⚠ **WEAK — flagged honestly.** In-scope stream prose is income+clinical, not disability: "Children and Youth Dental: residents of York Region 0-17 years old and meeting financial and clinical eligibility criteria". Disability appears only as an *interaction* in the seniors stream's exclusion: "no other form of dental benefits, including private insurance or dental coverage under another government program such as Ontario Works, **Ontario Disability Support Program** or Non-Insured Health Benefits"
AGES: 0–17 (in scope); 65+ (out of scope)
COST: "Fees: None"
ROUTE: "Call to book an appointment" — Health Connection 1-800-361-5653
URLS: /record/68921395/ (Newmarket) LOADED-OK · /68921390/ Markham · /68921399/ Richmond Hill · /92990103/ Sutton · /68921403/ Vaughan. Child URL https://www.york.ca/health/dental — **not loaded by me**
CONTACT: 1-800-361-5653 · TTY 1-866-512-6228 · 22 Prospect St, Newmarket L3Y 3S9 · Lisa Demaline, Manager, Child and Family Health
CURRENCY_EVIDENCE: **Last Updated On November 24, 2025**; named current manager
FINDER_CONFIDENCE: high on operation; medium on Layer-1 fit
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **SHIP** as the `public_health_dental` cell-filler, **with the ODSP-dental interaction carried as the disability relevance** — not as a disability program in its own right.
RATIONALE: Settles an undispositioned cell. I am flagging rather than inflating the hook.

---

### 4. Ontario Health atHome — Markham and Newmarket branches
KIND: program / intake_routing
CATCHMENT: **quoted** — "Residency Requirements: York Region, South Simcoe County, and parts of North Toronto and Etobicoke"
DISABILITY_HOOK: "People of all ages who are facing the challenges of age, illness, injury, or **disability**"
AGES: all ages
COST: "Covered by OHIP"
ROUTE: "Call * no referral required for most services * referral through school for in-school services"
URLS: /record/97464091/ (Markham) · /record/97463888/ (Newmarket) · /record/97675520/ (LTC Placement Services, Newmarket) — **all LOADED-OK**
CONTACT: Markham 905-948-1872, fax 905-948-8011 · Newmarket 905-895-1240 / 1-888-470-2222, fax 905-952-2404 · TTY 711
CURRENCY_EVIDENCE: current named nursing clinics — Markham/Richmond Hill/Vaughan (Markham branch); Alliston/Bradford/Keswick/Newmarket (Newmarket branch)
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (the inventory names "OH atHome: Central" as a crosswalk fact, not as rows)
SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: ➜ **Settles the open `oh_athome_branch` cell** with two named branches, quoted catchment, direct phone numbers and the service list that matters to caregivers (care coordination, PSW, school health, equipment, LTC and supportive-living access).

---

### 5. Kinark Child and Family Services — York Region
KIND: organisation (children's mental health + autism; ⭐ the largest single miss)
CATCHMENT: "Offices located in Aurora, Keswick, Markham, and Vaughan"; OAP listing adds "Services Available in York, Simcoe, Durham, Toronto and Peel Regions"
DISABILITY_HOOK: "Children and youth birth-18 years, who are experiencing emotional and/or behavioural problems, and their families"
AGES: birth–18
COST: **"Fees: None"** (the 211 children's-mental-health record); its OAP work is separately funded
ROUTE: "Contact Central Intake for referral process"
SERVICES (quoted): "crisis services * residential treatment * education/day treatment * EarlyON Child and Family Centres for children birth-6 years and their families and caregivers * **respite** * Triple P Positive Parenting Program"; "Families First and Behaviour Stabilization and Consultation Team -- delivers intensive short-term services to family within their own home"; "Therapeutic Family Care -- places children and youth with trained treatment parents"
URLS: https://211central.ca/record/70329065/ — LOADED-OK · https://kinarkautismservices.ca/ (from the OAP listing) — **not loaded by me**
CONTACT: 1-800-230-8533 · 905-479-0158 · 7271 Warden Ave, Markham L3R 5X5 · OAP-listed line +1-800-283-3377
CURRENCY_EVIDENCE: **the OAP Provider List carries 32 Markham + 32 Oak Ridges + 30 Thornhill clinician listings plus Concord and Richmond Hill sites — ~95 currently-listed clinicians**, which is live-operation evidence of an unusually strong kind
FINDER_CONFIDENCE: **high** — found independently by BOTH modalities (211 index and the OAP provider list)
ALREADY_CARRIED: **no**
SUGGESTED_DISPOSITION: **SHIP — highest priority in this file**
RATIONALE: Kinark is the dominant OAP provider in York by a wide margin AND a free children's-mental-health agency with four York offices spanning respite, crisis, day treatment, residential and EarlyON. It touches `respite_provider`, `family_hub`, `childrens_treatment_centre` and the fee-for-service axis simultaneously, and nothing equivalent is carried.

---

### 6. Community Living Georgina
KIND: organisation (developmental services)
CATCHMENT: `Service Area(s)` "Georgina"; "Residency Requirements: Georgina and area"
DISABILITY_HOOK: residential — "Adults with developmental disabilities * All applicants will be assessed by the Developmental Services Ontario (DSO) to determine eligibility with the Ministry of Community and Social Services requirements"; day — "Adults **and children** with developmental disabilities"
AGES: adults (residential); adults and children (day)
COST: residential "Call for fee information"; day **"Annual Membership for individuals: $10"**
ROUTE: "Contact the Developmental Services Ontario (DSO)- Central East Region to apply … must fill out and sign an Application for Developmental Services and Support (ADSS) form"
URLS: /record/97166051/ (Residential) · /record/97675498/ (Day Programs) · /record/97166053/ — **LOADED-OK**; http://www.communitylivinggeorgina.com — not loaded by me
CONTACT: 905-722-8947, fax 905-722-9591 · 20849 Dalton Rd, Sutton West L0E 1R0 · Susan Beatty, Program Manager, ext 5535
CURRENCY_EVIDENCE: **Last Updated On May 24, 2026** (residential), **June 9, 2026** (day)
FINDER_CONFIDENCE: high
ALREADY_CARRIED: **no**
SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: The inventory carries Community Living **Central York** and **York South**. **Georgina is a distinct third Community Living body and is missing** — a clean, high-confidence structural gap, and Georgina is York's most rural/underserved municipality.

---

### 7. Participation House (Markham)
KIND: organisation (developmental + physical disability; residential, day, respite)
CATCHMENT: `Service Area(s)` "Markham"; "Residency Requirements: Markham and area"
DISABILITY_HOOK: "Older adults and people with physical and developmental disabilities, who need physical, social, or emotional supports"; description — "Residential and service supports for adults with developmental and physical disabilities * **respite services**, day programs, recreation and adult education services available"
AGES: adults
COST: "Varies per program"
ROUTE: "Available online * referrals via Developmental Services Ontario"
SITES: Butternut Manor · Cedarcrest Manor · Farintosh Group Home · Frances DiCarlo House · Hagerman Corners · St. Luke's Lodge · Tony Wong Place
URLS: /record/97464392/ · /97464389/ · /97464395/ · /97464398/ — LOADED-OK
CONTACT: 905-477-9925 / 905-294-1008, fax 905-477-5350 · 379 Church St Suite 402, Markham L6B 0T1 · Cathy Price, Supervisor
CURRENCY_EVIDENCE: **Last Updated On June 1, 2026**; named supervisor; hours Mon–Sun 8:30–4:30
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **SHIP** — also relevant to `respite_provider`

---

### 8. L'Arche Daybreak (Richmond Hill)
KIND: organisation (developmental services; ⭐ fee-for-service axis)
CATCHMENT: Richmond Hill / York Region
DISABILITY_HOOK: "Individuals 18 years and older with a developmental disability"
AGES: 18+
COST: **"Fees through ODSP and Passport Funding through DSO"**
ROUTE: "By referral by DSO (Developmental Services Ontario); **For fee for service day support programs call for information**"
URLS: https://211central.ca/record/69802257/ — LOADED-OK; http://www.larchedaybreak.com — not loaded by me
CONTACT: 905-884-3454, fax 905-884-0580 · 11339 Yonge St, Richmond Hill L4S 1L1 · Trish Glennon, Executive Director, ext 230
CURRENCY_EVIDENCE: **Last Updated On April 14, 2026**
FINDER_CONFIDENCE: high
ALREADY_CARRIED: **no for York** — L'Arche is carried for Toronto only
SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: Explicit Passport-spend route, which is precisely the assigned extra axis.

---

### 9. Our Happy Place Supportive Services (Newmarket)
KIND: program (recreational day program; ⭐ published fee schedule)
CATCHMENT: `Service Area(s)` "York Region"
DISABILITY_HOOK: "Adults **18-65 years** with developmental disabilities"
AGES: **18–65 — exactly our population band, stated by the source**
COST: **"$105-$195 per day, depending on level of care needed"**
URLS: https://211central.ca/record/94904624/ — LOADED-OK
CONTACT: 16775 Yonge St Unit 1, Newmarket L3Y 8J4
CURRENCY_EVIDENCE: **Last Updated On July 16, 2026**
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: A published per-diem is rare and directly actionable for a family budgeting Passport dollars.

---

### 10. Meta Centre for the Developmentally Disabled
KIND: organisation (day programs)
CATCHMENT: "Residency Requirements: York Region"; sites Richmond Hill + Vaughan Day Program
DISABILITY_HOOK: "Individuals must have a primary diagnosis of a developmental disability"
COST: **"Daily fee"** (fee-for-service)
URLS: /record/97165373/ (Richmond Hill) · /record/97165376/ (Vaughan) — LOADED-OK
CONTACT: 905-771-6843 · 905-605-7333 · 10 West Pearce St Unit 10, Richmond Hill L4B 1B6 · Sara Williamson, Facilitator, 416-736-0199 ext 320
CURRENCY_EVIDENCE: **Last Updated On June 9, 2026**
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP**

---

### 11. New Leaf Living and Learning Together (East Gwillimbury)
KIND: organisation (residential + day; dual diagnosis)
CATCHMENT: `Service Area(s)` "Toronto, York Region"
DISABILITY_HOOK: "Adults 18 years and older who have an intellectual disability **and a dual diagnosis**"
COST: "Varies by program" · ROUTE: "Referral from social services organization only"
SCALE: "13 homes · 112 acre working farm · staffed 24 hours"
URLS: https://211central.ca/record/69792092/ — LOADED-OK; https://www.newleaf.ca — not loaded by me
CONTACT: 905-478-1418, fax 905-478-8102 · PO Box 230, 19601 Leslie St, East Gwillimbury L0G 1R0
CURRENCY_EVIDENCE: **Last Updated On April 19, 2026**
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: Dual diagnosis is a niche nothing in the inventory covers.

---

### 12. Karis Disability Services — Central District Office (Vaughan)
KIND: organisation (supportive living + employment)
CATCHMENT: "Residency Requirements: Toronto, York and Simcoe regions"; `Service Area(s)` Durham · Simcoe · Toronto · York
DISABILITY_HOOK: "Adults with a developmental disability"
COST: "Program fees may apply, call for more information" · ROUTE: "Contact Developmental Services Ontario to apply for services"
URLS: https://211central.ca/record/97165309/ — LOADED-OK
CONTACT: 416-630-3646, fax 416-630-2579 · 3901 Hwy 7 Suite 301, Vaughan L4L 8L5
CURRENCY_EVIDENCE: **Last Updated On August 9, 2026** — freshest record in the sweep
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP** (formerly Christian Horizons; carry once, cross-area)

---

### 13. Aptus Treatment Centre — Children's Day Treatment Program (Richmond Hill)
KIND: program (school-board partnership)
CATCHMENT: "Residency Requirements: York Region"
DISABILITY_HOOK: "children who are currently unable to succeed within a mainstream school due to their development disability and/or mental health concern"; eligibility "Children ages 4-21 years old"
AGES: **4–21** · COST: **"None"**
ROUTE: "Referrals accepted from school board representatives and other professionals"
URLS: https://211central.ca/record/97616599/ — LOADED-OK
CONTACT: 905-761-7948, fax 416-630-2236 · 301 Roney Ave, Richmond Hill L4C 2H4 · James Brown, Team Supervisor
CURRENCY_EVIDENCE: **Last Updated On June 15, 2026**
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: Free, in partnership with the York Region District School Board, with named Snoezelen/sensory facilities.

---

### 14. York Hills Centre for Children, Youth and Families — York Region Centralized Children's Respite Services
KIND: program (⭐ the region's CENTRALIZED children's respite intake)
CATCHMENT: `Service Area(s)` "York Region"
DISABILITY_HOOK: "Families and caregivers of children and youth **5-18 years with complex mental health needs**, who are involved with a children's mental health agency"; description — "Respite for children and youth relief for family/caregiver who is temporarily overwhelmed with caring for a child/youth with social, emotional and behavioural difficulties · designed to preserve and support existing home placement · range of flexible respite options: in-home or out of home"
AGES: 5–18 · COST: **"None"**
ROUTE: "Referrals accepted only from children's mental health agencies"
URLS: https://211central.ca/record/69802638/ — LOADED-OK; https://www.yorkhills.ca/services/respite-services — not loaded by me
CONTACT: 1-866-536-7608 · 905-503-9560 (Intake) · 402 Bloomington Rd, Aurora L4G 0L9 · Lisa Visinski, Respite Coordinator
CURRENCY_EVIDENCE: **Last Updated On April 19, 2026**; named current coordinator
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: ➜ The **children's** half of `respite_provider` (YSSN DS Access is the developmental-disability half). Note the gate is a mental-health-agency referral, and the hook is mental health rather than developmental disability — carry that distinction or a caregiver will be misrouted.

---

### 15. Cherish Integrated Services (Markham)
KIND: organisation (clinical + day + camps; fee-for-service)
DISABILITY_HOOK: "Individuals with a diagnosed developmental or intellectual disability such as Down Syndrome, Autism Spectrum Dis…" ⚠ **clause truncated by my extractor — verifier must transcribe in full**
SERVICES: registered SLP · mental-health counselling (registered social workers) · OT consultations · Mon–Fri day program · vocational training with co-op · 1:1 training · Kids Link Social Club · Youth Connect · **summer/winter/March-break holiday camps**
URLS: https://211central.ca/record/69802753/ — LOADED-OK; https://www.cherishis.org — not loaded by me
CONTACT: 905-604-9290 · 1271 Denison St Units 64-65, Markham L3R 4B5
FINDER_CONFIDENCE: high on scope; medium on the full clause
ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION** (transcribe the eligibility clause, then SHIP)
RATIONALE: Touches `respite_provider`, `camp_subsidy` and the fee-for-service axis at once.

---

### 16. Centre for Dreams (Markham)
KIND: organisation (adult + youth day program; ⭐ Passport spend route)
DISABILITY_HOOK: "Adults living with intellectual and developmental disabilities"; "Youth Achieving Dreams (YAD): youth ages 13-21 living with intellectual and developmental disabilities"
AGES: 13–21 (youth) and adults
COST: **"Members can use their funding, Passport funding or funding from the Ontario Disability Support Program"**
CAREGIVER-FACING: "Caregiver Wellness Group - a space for caregivers for personal growth, educate, empower and self-care"
URLS: https://211central.ca/record/69802864/ — LOADED-OK; https://www.centrefordreams.ca — not loaded by me
CONTACT: 905-209-9092 · 8515 McCowan Rd Ste 200, Markham L3P 5E4 · Kyle Graves, Program Manager
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP**

---

### 17. ABLE Network (4 York sites)
KIND: organisation (employment/independence for adults with intellectual disability)
CATCHMENT: `Service Area(s)` "York Region"; sites **Aurora · Newmarket · Richmond Hill · Stouffville**
DISABILITY_HOOK: "Adults with an intellectual disability, who have left high school and have a desire to work and be independent"
COST: "Program fees, contact for details"
URLS: /record/69802491/ (Aurora) · /94171503/ (Newmarket) · /69802494/ (Richmond Hill) · /73276203/ (Stouffville) — LOADED-OK
CONTACT: Trinity Anglican Church Rectory, 44 Metcalfe St, Aurora L4G 1E6
CURRENCY_EVIDENCE: **Last Updated On March 25, 2026**
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: Four-site coverage of the post-school transition moment, which is a high-salience caregiver question.

---

### 18. DeafBlind Ontario Services (Newmarket HQ)
KIND: organisation (deafblind + developmental)
CATCHMENT: `Service Area(s)` "Ontario" — **headquartered inside York** (Newmarket)
DISABILITY_HOOK: "People who are deafblind, as well as those living with a developmental disability who are Deaf, hard of hearing or use non-traditional forms of communication"; second record adds "18 year(s) and up"
COST: **"None"**
URLS: /record/69802429/ · /record/93660232/ — LOADED-OK
CONTACT: 17665 Leslie St Unit 15, Newmarket L3Y 3E3
CURRENCY_EVIDENCE: **Last Updated On April 19, 2026**
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: Nothing deafblind is carried anywhere; HQ is in York.

---

### 19. York-Simcoe Brain Injury Services (Richmond Hill)
KIND: organisation (ABI — the only one found in York)
CATCHMENT: `Service Area(s)` "Simcoe County · York Region"
DISABILITY_HOOK: "Require medical documentation of an acquired brain injury and be **16 years of age and older**. Acquired brain injury is damage to the brain which occurs after birth as a result of a traumatic or non-traumatic event"
AGES: 16+ · COST: **"None"**
URLS: https://211central.ca/record/97165836/ — LOADED-OK
CONTACT: 13311 Yonge St Suite 202, Richmond Hill L4E 3L6
CURRENCY_EVIDENCE: **Last Updated On June 23, 2026**
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: Fills an entire missing modality (ABI) for York **and** Simcoe — relevant to the Simcoe pass too.

---

### 20. Kayla's Children Centre (Vaughan/Thornhill)
KIND: organisation (children's day school + treatment; OAP-listed)
CATCHMENT: `Service Area(s)` "Markham · Vaughan"
DISABILITY_HOOK: "Infants, youth and teens with **any kind of disability including physical, neurological, learning or developmental disabilities**; therapy clinic open to the public - no diagnosis or disability necessary"
COST: "fees apply to some services - contact organization for details"
URLS: https://211central.ca/record/69803131/ — LOADED-OK; kaylaschildrencentre.org — not loaded by me
CONTACT: 36 Atkinson Ave, Vaughan L4J 8C9 · 905-738-5542 · alex@kaylas.org (from the OAP listing)
CURRENCY_EVIDENCE: **Last Updated On June 24, 2026**; also a current OAP provider listing
FINDER_CONFIDENCE: high — surfaced by BOTH modalities · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP**

---

### 21. Giant Steps Toronto/York Region (Markham)
KIND: organisation (autism)
CATCHMENT: `Service Area(s)` "York Region"
DISABILITY_HOOK: "Full and half day programs for children **2-10 years** with primary diagnosis of Autism Spectrum Disorder; Individual therapy sessions for children **18 months - 14 years**"
COST: "Annual parent fees"
URLS: https://211central.ca/record/69802245/ — LOADED-OK
CONTACT: 75 Waterbridge Lane, Markham L3R 4G3
CURRENCY_EVIDENCE: **Last Updated On May 21, 2026**
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP**

---

### 22. Wayne's Cup Café and Life Skills Centre (Markham)
KIND: program (day program + social enterprise)
CATCHMENT: `Service Area(s)` "York Region"
DISABILITY_HOOK: "day program for adults with special needs includes, but is not limited to autism spectrum disorder, Asperger syndrome and developmental delay, **ages 18 to 64**"
AGES: **18–64 — exactly our band** · COST: "Program; Service"
URLS: https://211central.ca/record/69803368/ — LOADED-OK
CONTACT: 9889 Markham Rd Unit 4, Markham L6E 0B7
CURRENCY_EVIDENCE: **Last Updated On May 22, 2026**
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP**

---

### 23. Clarico Place of York Region (Vaughan)
KIND: organisation (community programs + respite)
CATCHMENT: `Service Area(s)` "York Region"
DISABILITY_HOOK: "Youth and adults with developmental disabilities; some programs for adults 18 years and older"
COST: "Service, some free programs; visit website for information"
URLS: https://211central.ca/record/69803020/ — LOADED-OK
CONTACT: 10 Planchet Rd Unit 19, Vaughan L4K 2C8
CURRENCY_EVIDENCE: **Last Updated On July 9, 2026**
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP** — also a `respite_provider` candidate

---

### 24. Waves of Changes for Autism (Vaughan)
KIND: program (means-tested autism support — a funder-like local hook)
CATCHMENT: "Residency Requirements: Vaughan"
DISABILITY_HOOK: "Families with children **ages 13 and younger** with autism **with financial need**; the child must be a Canadian citizen or permanent resident"
COST: **"None"**
URLS: https://211central.ca/record/69802769/ — LOADED-OK
CONTACT: 260 Edgeley Blvd Unit 32, Vaughan L4K 3Y4
CURRENCY_EVIDENCE: **Last Updated On March 25, 2026**
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: A local, means-tested, disability-specific support — the exact shape the brief says to keep (income test WITH a disability hook).

---

### 25. Richmond Hill Mobility Accessibility Foundation
KIND: organisation (municipal-scope accessibility)
CATCHMENT: "Residency Requirements: Richmond Hill"
DISABILITY_HOOK: "Persons with a disability or special needs who would benefit from improved accessibility of services and facilities"
COST: **"Fees vary by program; subsidies available"**
URLS: https://211central.ca/record/73773979/ — LOADED-OK
CONTACT: 9225 Leslie St Unit 228, Richmond Hill L4B 3H6
CURRENCY_EVIDENCE: **Last Updated On March 25, 2026**
FINDER_CONFIDENCE: medium-high (broad prose; subsidy mechanism not specified)
ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION**

---

### 26. Achēv — Specialized Employment Services, Richmond Hill
KIND: program (⭐ explicit ODSP auto-hook)
CATCHMENT: `Service Area(s)` "Richmond Hill"
DISABILITY_HOOK: "job seekers **in receipt of Ontario Disability Support Program (ODSP)** able to self-identify as a person with a disability; Legally entitled to work in Canada"
COST: **"None"**
URLS: https://211central.ca/record/95099330/ — LOADED-OK
CONTACT: 420 Hwy 7 E, Suite 204B-203, Richmond Hill L4B 3K2
CURRENCY_EVIDENCE: **Last Updated On July 28, 2026**
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: An ODSP-recipient eligibility gate is exactly the "income-based WITH a disability hook" shape the brief keeps. Note the standing fact that ODSP Employment Supports routes to Employment Ontario — this is what that routing looks like on the ground in York.

---

### 27. Markham Stouffville Hospital — Child Development Programs
KIND: program (Preschool Speech and Language + Infant Hearing — the provincial programs' LOCAL delivery agent)
CATCHMENT: `Service Area(s)` includes York Region (plus Durham, Haliburton, Kawartha Lakes, Northumberland, Peterborough)
DISABILITY_HOOK: "Preschool Speech and Language - children from birth until school entry who have trouble talking or understanding language; **must be residents of York Region**. Infant Hearing Program - children from birth until six years"
COST: **"None"**
URLS: https://211central.ca/record/69802910/ — LOADED-OK
CONTACT: 379 Church St Ste 309, Markham L6B 0T1
CURRENCY_EVIDENCE: **Last Updated On July 28, 2026**
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: Exactly the brief's "only the LOCAL DELIVERY AGENT is a candidate" case for two provincial programs.

---

### 28. Learning Disabilities Association of York-Simcoe (Richmond Hill)
KIND: organisation
CATCHMENT: `Service Area(s)` "Simcoe County · York Region"
DISABILITY_HOOK: "Children, youth and adults with Learning Disabilities. Learning Disabilities refers to a variety of disorders that affect the acquisition, retention, understanding, and organization of information"
COST: **"Fees for some programs. Subsidies available for some programs."**
URLS: /record/84591427/ · /record/69802575/ — LOADED-OK
CONTACT: 9030 Leslie St Suite 216, Richmond Hill L4B 1G2
CURRENCY_EVIDENCE: **Last Updated On April 1, 2026**
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: ⚠ Note the taxonomy node "People with learning disabilities" returned **0** for York — yet this body exists. Concrete proof that the node zeros are tagging gaps, not absences.

---

### 29. DANI (Markham)
KIND: organisation (neurodiverse adults)
CATCHMENT: `Service Area(s)` Durham · GTA · Halton · Peel · **York Region**
DISABILITY_HOOK: "Neurodiverse adults including but not limited to adults with developmental and intellectual disabilities, autism, cognitive challenges and the greater spectrum; eligibility varies by program"
COST: "Fees vary; contact for information"
URLS: https://211central.ca/record/97508451/ — LOADED-OK
CONTACT: 501 Clark Ave W, Markham L4J 4E5
CURRENCY_EVIDENCE: **Last Updated On March 25, 2026**
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no for York (the Toronto pass surfaced DANI for Toronto) · SUGGESTED_DISPOSITION: **SHIP / extend catchment**

---

### 30. Krasman Centre (Richmond Hill)
KIND: organisation (peer-run mental health; ⭐ 24/7 warm line)
CATCHMENT: "Residency Requirements: York Region, South Simcoe, and North York (Toronto)"
DISABILITY_HOOK: "Individuals **16 years and older**, with lived experience of mental health challenges, addictions, and/or homelessness, **and their loved ones**"
AGES: 16+ · COST: free
SERVICES: Drop-In Centre (Richmond Hill) · **Warm Line and Peer Crisis Support Service**
URLS: /record/95109935/ · /record/85353684/ · /record/95110008/ — LOADED-OK
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: Explicitly serves **caregivers** ("and their loved ones") — rare and directly on our value prop. Independently corroborated by the orchestrator's browser pass as a YSSN Streamlined Access partner.

---

### 31. CHATS — Vaughan Adult Day Program, Physically Disabled/Frail Elderly
KIND: program
CATCHMENT: `Service Area(s)` "Richmond Hill · Vaughan"; "Residency Requirements: Vaughan and area"
DISABILITY_HOOK: "Older adults **and adults with disabilities**, who need physical, social, or emotional supports * care coordinators assess the needs of applicants"
COST: **"subsidy available for eligible participants"**
ROUTE: "Contact Ontario Health atHome at 416-222-2241 or 1-888-470-2222"
URLS: https://211central.ca/record/97678184/ — LOADED-OK
CONTACT: 1-877-452-4287 · 905-713-3373 ext 6085 · 9401 Jane St Suite 312, Vaughan L6A 4H7 · Ashley Almeida, Day Program Supervisor
CURRENCY_EVIDENCE: **Last Updated On June 15, 2026**
FINDER_CONFIDENCE: medium-high
ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION**
RATIONALE: CHATS is a seniors agency (21 York records) and mostly out of scope, but **this one program names adults with disabilities and carries a subsidy** — the verifier should confirm whether under-65 adults are actually served before shipping.

---

### 32. Epilepsy York Region (Whitchurch-Stouffville)
KIND: organisation · CATCHMENT: `Service Area(s)` "York Region"
DISABILITY_HOOK: "All those interested in learning more about epilepsy and seizure disorders" — ⚠ **open-access prose; the hook is the condition focus, not an eligibility gate**
COST: **"None"** · URLS: /record/97166110/ + 5 more — LOADED-OK
CONTACT: 6356 Main St, Whitchurch-Stouffville L4A 1G9
CURRENCY_EVIDENCE: **Last Updated On April 12, 2026** · FINDER_CONFIDENCE: high
ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP** (6 records = a substantial local presence)

---

### 33. Spinal Cord Injury Ontario [Central East]
KIND: organisation
CATCHMENT: Central East region incl. York — ⚠ **the record's address is the Barrie Regional Office (outside York)**; in scope under the brief's "serving it from outside it" rule, but say so
DISABILITY_HOOK: "Ages: **16 year(s) and up**. People who have a physical disability that affects their mobility **and their families**"
URLS: https://211central.ca/record/71111923/ — LOADED-OK
FINDER_CONFIDENCE: medium — York catchment not stated in the record's own words
ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION** (settle the York catchment from SCIO's own site)

---

### 34. Canadian Hearing Services — York Region office (Newmarket)
KIND: organisation · CATCHMENT: York Region (office name)
DISABILITY_HOOK: "People of all ages who are Deaf and hard of hearing"
URLS: https://211central.ca/record/69794506/ — LOADED-OK · https://www.chs.ca — not loaded by me
CONTACT: 1-866-518-0000 · 16635 Yonge St Unit 9, Newmarket L3X 1V6
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP** (local delivery office of a provincial body)

---

### 35. Home on the Hill Supportive Housing (Richmond Hill)
KIND: organisation (supportive housing + family support)
DISABILITY_HOOK: "Individuals **21 years and older** living with severe mental health disorders **and their families and caregivers**"
COST: **"None"** · URLS: /record/69803313/ — LOADED-OK
CONTACT: 905-737-0825 · 10825 Yonge St Suite 201, Richmond Hill L4C 3E3 · Joni Dulberg, Family Support Worker, 416-953-7836
CURRENCY_EVIDENCE: **Last Updated On May 26, 2026**
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP**

---

### 36. Beyond Abilities Centre (Newmarket)
KIND: organisation (physical disability; recreation + funding navigation)
DISABILITY_HOOK: "No restrictions; primarily those with a physical disability"
SERVICES incl.: "attendant care funding · orthotics and prosthetics · provides information on modifications for home accessibility · … martial arts, horseback riding, swim programs, suit therapy"
COST: "Membership - Family or individual $10; Agency $35; Corporate $75; Lifetime $150; **Lifetime for person with disability $50**; Service - Fees vary"
URLS: /record/69802860/ — LOADED-OK · BeyondAbilitiesCentre.ca — not loaded by me
CONTACT: 905-478-2888 · 1111 Davis Dr Unit 1 Suite 167, Newmarket L3Y 9E5
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP**

---

### 37. Shining Through Centre (Vaughan)
KIND: organisation (autism; EIBI/ABA) — surfaced by BOTH modalities
DISABILITY_HOOK: "Children diagnosed with autism/PDD **21 years and under**; Bridges Program for youth"
URLS: /record/69802293/ — LOADED-OK · shiningthrough.ca — not loaded by me · **also on the OAP Provider List (2 clinician listings)**
CONTACT: 905-851-7955 · 7365 Martin Grove Rd, Vaughan L4L 9E4 · Tara Weir, MA, BCBA, R.B.A.(Ont.), Clinical Director
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **SHIP**

---

### 38. Autism Ontario — Central East Region office (Richmond Hill)
KIND: organisation (LOCAL DELIVERY OFFICE of a provincial body)
CATCHMENT: "Residency Requirements: **York Region and South Simcoe**"
DISABILITY_HOOK: "No restrictions" (open access) — service is "information and referral to families and caregivers supporting people living with Autism Spectrum Disorders"
URLS: /record/89332097/ — LOADED-OK
CONTACT: 416-246-9592 ext 270 · 11181 Yonge St, Richmond Hill L4S 1L2 · Laura Webb, Program and Volunteer Coordinator
CURRENCY_EVIDENCE: **Last Updated On June 23, 2026**
FINDER_CONFIDENCE: high · ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION** — ⚠ shares its catchment wording with the carried **York Simcoe Autism Network (YSAN)**; confirm they are distinct bodies before shipping both.

---

### 39. Johnson Adult Foster Care (Vaughan)
KIND: provider (MCCSS-licensed residential)
DISABILITY_HOOK: ⚠ **NO-ELIGIBILITY-PROSE** — the eligibility clause was cut off by my extractor; the description is functional ("residential care … to individuals who have special needs", behaviour modification, individualized plans of care)
CURRENCY_EVIDENCE: "Licensed with the Ministry of Children, Community and Social Services (MCCSS)"
URLS: /record/71088190/ — LOADED-OK · jafc.ca — not loaded by me
CONTACT: 905-775-4372 · 7777 Keele St Unit 200, Vaughan L4K 1Y7
FINDER_CONFIDENCE: medium-high · ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION**
RATIONALE: The only MCCSS-licensed adult residential provider surfaced; bears on `residential_care_subsidy`.

---

### 40. Mackenzie Health — Autism Services / Centre for Behaviour Health Sciences
KIND: organisation (hospital-based autism + behaviour services) — surfaced by BOTH modalities
CATCHMENT: York Region (Richmond Hill sites)
DISABILITY_HOOK: ⚠ **NO-ELIGIBILITY-PROSE transcribed** — the 211 record `Autism Services` was surfaced in the list view (Pateras Plaza, 13311 Yonge St, Richmond Hill L4E 3L6) but its eligibility clause was not transcribed
URLS: 211 list record for "Mackenzie Health — Autism Services" · OAP-listed sites 10 Trench St, Richmond Hill L4C 4Z3 and 13311 Yonge St #115, Richmond Hill L4E 3L6 · mackenziehealth.ca/en/programs-services/mackenzie-health-autism-services.aspx and /programs-services/mental-health/centre-for-behaviour-health-sciences-for-children-and-families — **none loaded by me**
CONTACT: 905-773-2362 · 705-728-9143 · elizabeth.renshaw@ / jessica.panza@ / kimberly.ribeiro@mackenziehealth.ca (from the OAP listing)
CURRENCY_EVIDENCE: 4+ current OAP clinician listings
FINDER_CONFIDENCE: high on existence, low on eligibility detail
ALREADY_CARRIED: no · SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION** — high priority; a hospital-based OAP provider in York is a significant route.

---

# ⭐ THE ASSIGNED EXTRA AXIS — FEE-FOR-SERVICE / OAP PROVIDERS SERVING YORK
**Toronto measured this at ZERO coverage. It is now enumerated for York.**

METHOD: the **Ontario Autism Program Provider List** at `https://oapproviderlist.ca/` was enumerated **in full** — not sampled. Its results are AJAX-paginated; I recovered the endpoint (`POST /wp-admin/admin-ajax.php`, `action=digia_search`, `nonce`, `page`) from the site's own `search.min.js` and the `digia_ajax` object, then pulled **all 103 pages → 1,026 clinician listings → 1,345 organisation blocks → 722 distinct organisations**, of which **101 carry a York Region address**. Full list at `oap_york.txt`. (Sub-agent A began this enumeration and was killed by the monthly spend limit before saving anything; I redid it locally with curl, at no API cost.)

NOISE REMOVED: "Private Practice" (16 listings), "Self Employed"/"Self-Employed"/"Self-employed" (27) are placeholder org names for independent clinicians, not organisations. Kinark appears under **8 different name spellings**, Superminds 3, Autism in Mind 3, Centre for Behaviour Health Sciences 3 — the list is not name-normalised, so a raw org count overstates.

**ALREADY CARRIED and confirmed present on the list:** Kerry's Place Autism Services (6 clinician listings). This is a useful positive control — our inventory does intersect the list correctly.

**NOT CARRIED — the material York-serving OAP providers**, in rough order of scale:

| organisation | York sites | listings | evidence |
|---|---|---|---|
| **Kinark Child and Family Services** | Markham (7271 Warden Ave) · Oak Ridges (12960 Yonge St) · Thornhill/Concord (1600 Steeles Ave W) · Richmond Hill | **~95** | see record 5 above; `kinarkautismservices.ca`; 1-800-283-3377 |
| **Monarch House** | Markham (50 McIntosh Dr #252) | 10 | monarchhouse.ca · info@monarchhouse.ca |
| **Breakthrough Autism** | Richmond Hill (519 16th Ave) | 6 | — |
| **Mackenzie Health / Centre for Behaviour Health Sciences** | Richmond Hill ×2 | 4+ | see record 40 |
| **Apex Educational Consulting Services Inc.** | York | 4 | — |
| **Glowing Growth (Autism Service)** | York | 6 | — |
| **Nexus Therapy** · **Reach Beyond Behaviour Therapy** · **ABA Scarborough** · **Side By Side Therapy** (Markham, Thornhill, Vaughan — 3 sites) | York | 3 each | — |
| **Kayla's Children Centre** | Thornhill (36 Atkinson Ave) | 1 | also in 211 — record 20 |
| **Shining Through Centre** | Vaughan | 2 | also in 211 — record 37 |
| **Hope Autism Services – Vaughan** | 9100 Jane St, Vaughan L4K 0A4 | 2 | hopeautism.ca · info@hopeautism.ca |
| **NeuroVaughan Autism Clinic** | 9222 Keele St, Vaughan L4K 5A3 | 1 | vaughanautismclinic.com · 416-930-9666 |
| **Autism Unplugged Learning Centre** | 23324 Woodbine Ave, **Keswick** L4P 0N1 | 1 | autismunplugged.ca · (905) 252-4273 — the only Georgina-area OAP provider found |
| **Making Small Talk** · **OpenMind Alliance Inc.** | York | 1 each | **also surfaced independently by the 211 index** |
| others | — | 1–2 | Autism in Mind Children's Charity · CARE Centre for Autism Remediation & Education · Superminds · The Village BITO · InspireKids · Sparkling Seeds · Kid Mechanix · John Cooper Learning Centre · Little Treasures Learning Centre · Cornell Park Therapy · Speech Road Clinic · Andalusia Speech Therapy · Adora Bright · Joyful Connections OT · Sweet Magnolia OT · Nutcracker Therapy · Great Gains Therapy · Santana Behavioural Services · Alliance Behaviour Consulting · Aurora behavioral consulting · Discovering Abilities · Colours of the Spectrum · Catch a Balloon · Speak Volumes · Two Can Talk · Talk with Tania · Ascent Speech Therapy · Bridge to Communication · Hello Speech Developmental Services · Spectrum of Light Services · Sunmountain Behavioural Solutions · The Beautiful Mind ABA & Tutoring Academy · Gifted People Services · Cognifi · Connect the Dots · Endless Possabilities · Aspiration & Discoveries · Leaps and Bounds · SMILE Therapy for Kids · Speech Hub · Speech Partners · socialskilled · Mindful OT · TELUS Health–Children Support · Closing the Gap Healthcare · 105 Gibson Centre · Parent2Parent · Steer Friends · **York Region District School Board** |

DISABILITY_HOOK for the axis as a whole: inclusion on the OAP Provider List is itself the eligibility fact — these are the providers a family holding an **OAP childhood budget or core clinical services funding** can actually spend it with. Per the brief's fence, private clinics are in scope **only because** this listing names them; the listing is what makes them navigable.
NO-ELIGIBILITY-PROSE: **the long tail above carries no per-provider eligibility prose** and is recorded as leads, not finds.
SUGGESTED_DISPOSITION: **SHIP Kinark now** (record 5). **DEPTH/NEEDS-VERIFICATION** for Monarch House, Breakthrough Autism, Mackenzie Health, Hope Autism, NeuroVaughan, Autism Unplugged. The remaining long tail is **routing knowledge**, better served by carrying the OAP Provider List itself as a navigable source than by 60 thin rows.
RATIONALE: Closes the assigned axis, and the three-way overlap (Shining Through, Making Small Talk, OpenMind Alliance found by both the 211 index and the OAP list independently) is good evidence both enumerations are sound.

---

# ABSENCES AND OPEN CELLS — stated precisely
- **`residential_care_subsidy` — NOT SETTLED, and NOT an absence.** The index surfaces residential *providers* (Johnson Adult Foster Care, Country Living Residence, Valley View Rest Home, Memory Lane Home Living, Cedar Heights Residential Living, Country Home Care by Stonewood) but **not the subsidy instrument**. Of these, only Johnson Adult Foster Care is MCCSS-licensed and clearly in-population; Valley View is a "Senior Residence" (out of scope). Method used: keyword `residential care subsidy` / `domiciliary hostel` at the York anchor, plus a regex scan of all 768 cached York record pages for `domiciliary|residential care subsidy|per diem|rest home|Homes for Special Care` — **one hit, and it was the seniors residence**. That is a single-index miss, not a verified absence. **Recommend the CMSM modality settle this from York Region's own social-services pages.**
- **`family_hub` — PARTIALLY settled, left open.** York's EarlyON layer is visible (Kinark operates EarlyON centres; York Child Development and Family Services runs CAPC programming in Vaughan, Markham and Georgina from 17310 Yonge St Unit 6, Newmarket, 905-806-1895, updated 2026-04-24) but I did not enumerate York's EarlyON operators to a conclusion. **Not asserted either way.**
- **Taxonomy nodes returning 0 for York** — "People with learning disabilities", "Sport for people with disabilities", "Transportation for people with disabilities". **These are NOT absences.** Refuted directly from within this sweep: the Learning Disabilities Association of York-Simcoe (record 28) and ADAPT of Ontario's accessible transportation (`/record/69803472/`, "People with physical or cognitive disabilities and their caregivers") both exist and both sit in nodes that returned zero. Recorded as index tagging gaps.
- **Vaughan snow removal** — no record in the snow-removal network. **Not asserted as absent** (single-index miss; the other eight municipalities all have records, which makes a Vaughan program plausible).
- **`respite_provider` — FILLED, not absent**, four ways: York Hills Centralized Children's Respite (record 14), YSSN DS Access (the surviving respiteservices.com York host — see corrections C2), Participation House (record 7), Clarico Place (record 23), Kinark (record 5).

---

# CROSS-MODALITY CORROBORATION (worth the orchestrator's attention)
Three organisations were found **independently** by the 211 index and the OAP Provider List: **Shining Through Centre**, **Making Small Talk**, **OpenMind Alliance**. Two more were found independently by this modality and the orchestrator's browser pass: **Krasman Centre** and **CMHA York Region and South Simcoe** (both named as YSSN Streamlined Access partners). Independent rediscovery across unrelated sources is the strongest currency evidence available short of a phone call.
