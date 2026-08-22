# London — batch 2 verdicts (44 rows)

Verifier pass, 2026-08-22. Method: bulk curl with a full Chrome header set (`london.ca` and
`tvcc.on.ca` both cleared; `tvcc.on.ca` additionally needed `--http1.1`), local grep over
extracted text, plus targeted second-leg fetches for every URL the finder left unloaded.
`Catchment, per municipality` is answered twice on every row: **City of London family** and
**Middlesex township family** (Adelaide Metcalfe · Lucan Biddulph · Middlesex Centre · Newbury ·
North Middlesex · Southwest Middlesex · Strathroy-Caradoc · Thames Centre).


## Summary

| Verdict | Count |
|---|---|
| SHIP-WITH-CORRECTION | 36 |
| SHIP-THIN | 5 |
| SHIP (clean) | 1 |
| EDIT `loc_autism_ontario` | 1 |
| REJECT (as a row; keep as lead) | 1 |
| **Total** | **44** |

**43 of 44 rows moved (97.7%).** Split: **42 CORRECTION/COMPLETION (95.5%)**, **1 REJECTION
(2.3%)**, **1 clean (2.3%)**.

**27 of 44 rows (61%) have a DIFFERENT answer for a City of London family than for a Middlesex
township family** — above the addendum's 56% baseline. They are: L031 · L088 · L161 · L014 · L037 ·
L182 · L075 · L130 · L106 · L052 · L085 · L205 · L028 · L154 · L019 · L030 · L111 · L044 · L053 ·
L120 · L020 · L173 · L167 · L015 · L024 · L060 · L124.
The 17 area-uniform rows are: L003 · L067 · L117 · L146 · L155 · L009 · L090 · L135 · L104 · L165 ·
L073 · L144 · L169 · L138 · L050 · L042 · L115.

### Phone ledger items (`notes/phone_ledger.md`)
- **L037** VON Middlesex-Elgin fees — $6.30 flat / $0.60 per km / $15.00 per hour waiting come from
  a County-hosted PDF filed under `/2024-05/`. Confirm on **519-245-3170** before quoting.
- **L182** VON Dorchester fee — no figure published on the record. **519-268-7028.**
- **L155** OSI Clinic intake number — not on either first-party page. Widely-published
  519-685-4292 ext. 42399 / 1-888-237-6967 is secondary-sourced only.
- **L205** Special Olympics London — 519-455-3323 is from TVCC's list, not first-party; fees and
  ages unpublished.
- **L154** GOADogs — no cost published for the assistance-dog or owner-training side. **519-670-1809.**
- **L120** CNIB Transit Pass — application counter unknown; `cnib.ca/…/community-hubs/london` 404s.
- **L053** tykeTALK Strathroy satellite — 114 Albert St / 519-245-0999 / 519-663-0273 are
  archive-only (record last maintained Feb 2024, now deleted). **Confirm the site still operates
  before sending anyone.**
- **L173** Dale Brain Injury Services — is self-referral accepted? The record says referrals come
  from Ontario Health atHome coordinators and hospitals. **519-668-0023 ext 1126.**
- **L042** Reach Out — the rural-Middlesex-youth transport to the London crisis centre is stated on
  one index record and nowhere first-party. **519-433-2023.**
- **L144** CCFL francophone shuttle (navette) — **(519) 854-4130**, found only on a four-year-stale
  page.
- **L111 / L044 / L173 / L167** — item lists and fees unpublished ("varies per program", "set
  fees"). Never ship an amount by analogy with another area.
- **L024** Newbury listings — undated; Four Counties Transit Bus has no phone on the page.
- **L088** Parkwood Fitness — Open Gym / FES fee amount and financial-assistance terms unpublished.

### Method notes worth carrying forward
- `london.ca` is **UA-gated**, not flaky: a browser header set returned 200 first time on every
  path. The "403 is transient, retry it" rule is refuted for this host.
- `tvcc.on.ca`, `cscn.ca`, `goadogs.ca`, `newbury.ca` and `crestsupportservices.com` return an
  **empty body over HTTP/2** with a browser header set and need **`--http1.1`**. That is a new
  failure mode for this wave — it looks like a dead host and is not.
- **A body is not a status, measured five more times:** a 198,711-byte 404 (london.ca), a
  26,838-byte 404 and a 25,262-byte 403 (tvcc.on.ca), a 45,711-byte 404 (cnib.ca), a 9,159-byte 404
  (strathroy-caradoc.ca) — against a genuine **247-byte** 404 on familyinfo.ca.
- **Try the UPPERCASE extension before recording a 404 on a hand-built static site.** GOADogs'
  `/html/programs.html` 404s; `/html/programs.HTM` is 200 and carries the whole programme list.
- `viamonde.ca` (200/6,956 B) is still not the board; `csviamonde.ca` is.
  `goldenopportunity.ca` is a **114-byte** parked lander — the third in this area.
- **ROT13 `data-mail-to` attributes** on `middlesex.ca` recover the real addresses behind the
  `@email` placeholder: `communitynavigator@middlesex.ca`, `benefits@middlesex.ca`.
- `cpri.ca` **redirects to ontario.ca** — the "no first-party leg" gap on L169 was one fetch away.

---

### L003 Ontario Renovates
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of London Municipal Housing, a municipal department; corroborated on a second
     independent governmental host, `middlesex.ca`, which names the City as administrator. Two
     backends, both governmental. PASS.
  2. *URLs* — parent `london.ca/living-london/building-renovating/home-repair-accessibility-funding`
     200/39,146 B; child news release 200/36,712 B; **the County page the finder left unloaded,
     `middlesex.ca/departments/human-services/housing-and-homelessness/ontario-renovates-program`,
     I loaded: 200/118,559 B.** PASS.
  3. *Catchment* — quoted identically on both sites: *"the sole and principal residence located
     within London or Middlesex County."* Middlesex page adds *"extends support to homeowners in
     the City of London and Middlesex County."* PASS, and area-uniform.
  4. *In-population* — *"Seniors aged 60 or older **and/or** persons with disabilities."* No lower
     age bound on the disability stream. PASS.
  5. *Contact* — `housingprograms@london.ca`, 519-661-2489 x7831, published on both sites under the
     label "If you have questions about the program". Label read; it is the programme line, not a
     switchboard. PASS.
  6. *Currency* — *"Now accepting applications for 2026!"*; **"Last modified: Tuesday, June 16,
     2026"** on the City page; 2025 CRA NOA required. PASS.
- **What moved:**
  - **The finder's open question is now SETTLED.** He flagged "MEDIUM on whether the County's page
    is the same allocation." It is the same allocation and the same door: the County page states
    *"Administered by the City of London Municipal Housing, the program extends support to
    homeowners in the City of London and Middlesex County."* One row, one service manager — the
    Hamilton/Peel/Simcoe convention holds.
  - **THREE HARD GATES THE ROW DOES NOT CARRY, and they are the ones that disqualify people:**
    *"Annual gross household income at or below **$95,000** (based on previous year Notice of
    Assessment line 15000)"* · *"Total household liquid assets at or below **$30,000**"* ·
    *"Property tax assessment value at or below **$320,000** (not fair market value/resale
    value)."* The $320,000 assessment cap is the binding one in London and it is not in the row.
  - **ONE-TIME-ONLY, stated as an exclusion:** *"Applicants who had previously received Ontario
    Renovates Program funding"* are ineligible, as are households that received Affordable Housing
    Program or Off-Reserve Aboriginal Housing (Trust) funding. Also excluded: central air
    conditioning, cosmetic work, landscaping, solar, and *"Supportive care, nursing care or
    therapeutic equipment"* — i.e. this fund does **not** buy equipment.
  - **DEADLINE MECHANICS the row does not carry:** repairs must begin **within 60 days** of the
    Letter of Agreement, accessibility modifications **within 30 days**, and *"All approved work
    must be completed by the end of the calendar year."* Payments are made **to the homeowner, not
    the contractor**, ~15 business days after completion documents are approved, and *"Any project
    costs that exceed the approved funding amount are the homeowner's responsibility."*
  - **A DISCREPANCY BETWEEN THE TWO GOVERNMENT PAGES — quote both sides.** City: *"A one-time
    10-year **forgivable** loan up to $25,000 for home repairs and/or accessibility modifications.
    If approved for accessibility modifications, the first $5,000 is a one-time grant."* County:
    *"a one-time 10-year loan up to $25,000 for home repairs · a one-time grant up to $5,000 for
    home accessibility modifications."* **The County text drops "forgivable" and splits the two
    envelopes.** The City administers, so the City wording governs; carry the City's.
  - Contact email on the County page renders as the Drupal placeholder `@email` — do not source the
    address from there.
- **Catchment, per municipality:** **City of London family — YES. Middlesex township family — YES,
  all eight**, on the County's own page, and they apply to the *same* City counter. This is one of
  the few genuinely area-uniform rows in this batch. Do not tell the Middlesex family they are
  "part of London" — tell them the City administers the fund for both.
- **Dated facts:** "Now accepting applications for 2026" — phrase as *"the 2026 intake is open and
  is first-come first-served until the allocation is exhausted"*, not as a date that has passed.
  Requires the **2025** CRA Notice of Assessment.

---

### L031 LTC Specialized Transit (paratransit)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — London Transit Commission, a statutory municipal commission of the City of London;
     own domain plus the City's own transit pages. PASS.
  2. *URLs* — `/our-services/specialized-transit/` 200/65,421 B · `/booking-specialized-transit-services/`
     200/61,723 B · the August-2025 application PDF 200/269,859 B · **and the fourth URL the finder
     left unloaded, `/specialized-transit-online-portal/`, which I loaded: 200/61,560 B.** PASS.
  3. *Catchment* — *"designed to meet the needs of the citizens of London"*, verbatim, still live.
     PASS.
  4. *In-population* — permanent/temporary/conditional disability categories; *"Eligibility will not
     be based upon … The age of the applicant … The income of the applicant."* PASS.
  5. *Contact* — 450 Highbury Avenue North; Brokerage Office **519-451-1340 ext 381** (labelled
     "to request an application form"); **booking line 519-453-3444** (labelled "Bookings and
     Cancellations"); portal support **519-451-1340 ext. 250**. Labels read; three different numbers
     for three different jobs. PASS.
  6. *Currency* — application form filename "Updated August 2025"; live online booking portal.
     PASS.
- **What moved:**
  - **The row carries a registration route and NO booking route, and booking is where a family gets
    stuck.** Completed from the two pages the finder read plus the portal page he did not:
    trips are booked **up to 3 days in advance**, first-come first-served; the booking/cancellation
    line is **519-453-3444**, open to **8:00am–7:00pm on Sundays & holidays**; *"Scheduled trips not
    cancelled at least 3 hours before the scheduled pick-up time will be recorded as a late
    cancellation."*
  - **PERMANENT ("subscription") BOOKINGS — the fact that changes daily life and is not in the row:**
    *"Permanent booking arrangements for service may be requested for persons who will be traveling
    on a regular pre-determined basis to or from a destination such as work or post-secondary school
    or certain medical purposes. In addition, one personal permanent booking may be requested."* With
    the trap attached: *"All subscription bookings that fall on a Statutory Holiday will be
    considered cancelled by the service provider unless otherwise notified by the customer."*
  - **THIRD-PARTY BOOKING IS EXPLICITLY ALLOWED** — *"People who support registered customers may
    make bookings, modifications, or cancel trips, provided they have the proper registration number
    for that customer."* That is the single most caregiver-relevant sentence on the site and the row
    does not have it.
  - **The online portal has a precondition the row does not carry:** *"before being able to use the
    online customer portal, London Transit must have your preferred email on file and you must have
    notifications set up – please confirm or provide your email to a Specialized Booking Agent."*
    Also *"you should allow 90 minutes of travel time"* and *"Return trips are also not guaranteed."*
  - The page/form disagreement the finder flagged (page: "sections A through C"; form: "Fill out
    Parts B and C") is **confirmed still live on the page**, verbatim. Carry the form's instruction.
  - Non-peak request confirmed: *"we ask that people schedule personal trips in non-peak hours
    (10:00am – 2:30pm)."*
- **Catchment, per municipality:** **City of London family — YES. Middlesex township family — NO,
  none of the eight.** A Strathroy-Caradoc, Lucan Biddulph, Thames Centre, Middlesex Centre, North
  Middlesex, Southwest Middlesex, Adelaide Metcalfe or Newbury family **cannot register**. This row
  must never be answered without that sentence attached, and the county alternative (VON
  Middlesex-Elgin, L037/L182; Middlesex County Connect) must be named in the same breath.
- **Dated facts:** none with an expiry. The form is "Updated August 2025" — phrase as *"the current
  application form, last revised August 2025"*, not as a date the programme changed.

---

### L067 School Therapy Services (TVCC)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — TVCC, the region's designated Children's Treatment Centre; own domain plus the
     province's own OAP provider register (ontario.ca) names "TVCC (formerly Thames Valley
     Children's Centre)". Two independent backends, one governmental. PASS.
  2. *URLs* — all three re-loaded 200 (`/program/school-therapy-services` 37,211 B ·
     `/school-related-services` 27,841 B · `/tvcc-referral-forms` 28,809 B). ⚠ **Method note for the
     next agent: `tvcc.on.ca` returns an empty body over HTTP/2 with a browser header set and needs
     `--http1.1`.** PASS.
  3. *Catchment* — *"TVCC provides School Therapy Services in publicly funded schools in London,
     Middlesex, Elgin, Oxford, Huron, Perth, Grey and Bruce counties."* Confirmed verbatim today.
     PASS.
  4. *In-population* — school-aged students needing OT/PT/SLP to attend and participate. PASS.
  5. *Contact* — Intake Coordinators 519.685.8716 (London calling area) / 1.866.590.8822 ext 58716
     (outside it); **fax 519.685.8705**; TVCC, 779 Base Line Road E., London N6C 5Y6, Attention:
     INTAKE. Labels read — these are intake, not switchboard. PASS.
  6. *Currency* — live first-party page with an active recruitment posting for a School Therapy
     Services physiotherapist. PASS.
- **What moved:**
  - **The First Nations clause is confirmed verbatim and it is the most valuable line in the row:**
    *"TVCC also provides OT, PT and SLP services for students at Standing Stone School on the Oneida
    Nation of the Thames and Antler River School on the Chippewas of the Thames First Nation."* Both
    are federally operated and therefore outside "publicly funded schools" — which is exactly why
    they are named separately. Keep both sentences together or the row misroutes.
  - **THERE IS A WAITLIST, and the row does not say so:** *"TVCC will review the referral package
    received from the school. If the student is placed on a waitlist for service, the school will
    receive confirmation."* and *"Referrals are prioritized based on urgency/severity of need."*
  - **A DISCHARGE GATE AND A RE-REFERRAL LOOP:** *"Some students may be discharged after the
    assessment if it is determined that they do not meet criteria for a session of service"*, and at
    the end, *"If it is determined that an additional session of service is required, a re-referral
    will be recommended by the TVCC clinician with your consent."* Service is delivered in
    time-boxed "sessions of service", not as an open-ended entitlement — a family told "you're
    discharged" needs to know a re-referral is the normal route back in.
  - **A WAITING-LIST MAINTENANCE RULE the family will otherwise get wrong:** while waiting, changes
    (increased need, change of school, change of custody or contact) go in on the **Student Update
    Form**, and TVCC says explicitly *"Please submit the form instead of calling TVCC directly."*
    An increase in need *"may change the length of time waiting for service."*
  - The finder's headline routing fact — parent cannot self-refer, the school refers — is confirmed
    verbatim, **with one nuance he did not carry**: `/tvcc-referral-forms` does publish a *"TVCC Self
    Referral Form"*, but it is for general TVCC intake; **School Therapy Services has its own
    separate form set (STS Referral Form + School Therapy OT/PT or SLP form + Student Background
    Form), all school-submitted.** The existence of a self-referral form on the same page is a real
    misreading risk and should be pre-empted in the row.
- **Catchment, per municipality:** **City of London family — YES. Middlesex township family — YES,
  all eight**, since the catchment is stated at county grain ("London, Middlesex"). ⚠ **Per-arm
  warning:** this is TVCC's *school therapy* arm and its eight-county list is **not** the same as
  TVCC's autism arm, which the province's own register puts at **ten** counties including Lambton
  and Essex (see L117). Do not carry one catchment for "TVCC".
- **Dated facts:** none dated.

---

### L088 Parkwood Fitness Centre
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — St. Joseph's Health Care London (Parkwood Institute), a public hospital; own domain
     plus an independent agency's published resource list (Dale Brain Injury Services). PASS.
  2. *URLs* — `sjhc.london.on.ca/areas-of-care/fitness-centre` 200/12,122 B; Dale's Recreation
     Activities page 200/13,202 B. ⚠ **I also probed the sub-path
     `/areas-of-care/fitness-centre/parkwood-virtual-fitness-centre` — 404 (34,892 bytes of full
     chrome). PVFC has no page of its own; the sibling-path guess fails on this host too.** PASS.
  3. *Catchment* — **unstated, and I confirm it is unstated.** The page says only "community
     members". Record as unstated, per the finder. PASS with the caveat carried.
  4. *In-population* — *"community members with mobility impairments and physical disabilities"* —
     confirmed verbatim, and the finder's warning holds: **this is a physical/neurological service,
     not a developmental one.** PASS for the physical-disability population only.
  5. *Contact* — **519-685-4292 ext. 42918**, first-party, under the label *"give us a call or send
     us an email and let us know what program you are interested"* — the programme line, not a
     switchboard. Email renders as the Drupal placeholder `@email`; do not record it. PASS.
  6. *Currency* — *"In 2024, the Parkwood Fitness Centre Open Gym program got a fresh start in a new
     space"* plus a live waiting-list statement. PASS (moderate — no 2026-dated artifact).
- **What moved:**
  - **The extension discrepancy is REAL and I confirm it from both sides, which is what makes it a
    correction rather than an impression.** SJHC's own page: *"519-685-4292 ext. 42918."* Dale Brain
    Injury Services' live Recreation Activities page: *"Parkwood Fitness Centre … Call 519-685-4292
    ext. 41192."* **Use 42918.** Dale's list is a third-party copy and is stale on this line.
  - **Only ONE of the four programmes is free, and the row's summary line ("4 programs, one FREE")
    is right but the fee prose needs to travel with it:** Open Gym and FES are *"fee-for-service …
    Financial assistance is available for those who may need it"* — **amount not published, so the
    row must not imply a price.** PVFC *"is free to attend."*
  - **The gate on FES is a real barrier and belongs in the row:** *"A clinical recommendation and/or
    physician clearance are required to participate in this program."*
  - **Open Gym has a live waiting list** — *"There is currently a waiting list to participate in this
    program."*
  - **The YMCA arm's shape is not what the row implies.** It is *"two assisted hours on the Fitness
    Floor at the Centre Branch YMCA"* supported by 3–4 staff/volunteers, jointly with YMCA
    Southwestern Ontario — i.e. **a scheduled two-hour weekly slot at a different building**, not a
    Parkwood programme. A family sent to Parkwood for it goes to the wrong address.
- **Catchment, per municipality:** **City of London family — YES. Middlesex township family —
  NOT STATED EITHER WAY.** SJHC's institutional catchment is London + southwestern Ontario, but this
  programme publishes no geography. **Do not tell a Strathroy-Caradoc family they are eligible and
  do not tell them they are not** — the honest row is "the programme does not publish a catchment;
  ask on 519-685-4292 ext. 42918." Note also the practical barrier: Parkwood is in south London and
  LTC Specialized Transit (L031) does not serve the county.
- **Dated facts:** none dated. "for over 20 years" and "In 2024 … a fresh start" both read true
  today and in future.

---

### L117 TVCC — Caregiver-Mediated Early Years (C-MEY): JASPER, PRT and Social ABCs
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — TVCC, listed by name in the **province's own C-MEY service-provider register** on
     `ontario.ca`, plus TVCC's own programme pages. Two independent backends, one governmental.
     PASS.
  2. *URLs* — TVCC JASPER page 200/75,363 B, `/intake-referrals` 200/31,352 B, ontario.ca C-MEY
     register 200/35,867 B (all re-fetched today). PASS.
  3. *Catchment* — the province's register, verbatim: TVCC *"Local areas served: Bruce,
     Chatham-Kent, Elgin, Essex (including Windsor), Grey, Huron, Lambton (including Sarnia),
     **Middlesex (including London)**, Oxford (including Woodstock), and Perth (including Stratford)
     counties"*, plus *"Online/virtual programs: yes, for families located anywhere in Ontario as
     space allows."* PASS.
  4. *In-population* — children 12–48 months registered in the OAP with autism. PASS.
  5. *Contact* — Samantha McCarthy, C-MEY Program Coordinator: Samantha.McCarthy@tvcc.on.ca ·
     866-590-8822 ext 53777 · **text 519-953-5680** — all three confirmed live on the page today.
     General ABS: abs@tvcc.on.ca, 1-866-590-8822 then press 1. PASS.
  6. *Currency* — programme pages live today; province's register live. PASS.
- **What moved:**
  - **⚠ THE HARD DISQUALIFIER, from the province's own page, and it is NOT in the row:** *"If your
    child is receiving core clinical services or has an active behaviour plan, you're not eligible
    to receive caregiver-mediated early years programs."* A family in OAP core clinical services is
    **shut out** of C-MEY. That single sentence decides whether the row is useful or misleading, and
    it points the opposite way to the row's "TVCC delivers all three" framing.
  - **The compatibility half of the same rule, which is the good news:** *"Children who are
    receiving caregiver-mediated early years programs can receive other Ontario Autism Program
    supports (other than OAP core clinical services), special needs supports and/or early
    intervention programs at the same time… for example, foundational family services or urgent
    response services."*
  - **A HARD DURATION CAP the row does not carry:** *"Programs are free of charge and available for
    up to six months per child."* JASPER specifically: *"8-12 weeks in length. Appointments are 30-45
    minutes and occur once or twice per week."*
  - **The three-programme claim is CONFIRMED against an independent governmental source** — the
    province lists TVCC's programmes as exactly *"PRT, Social ABCs, JASPER"*, out of six that exist
    province-wide. **The other three (ESI/SCERTS, PLAY Project, Project ImPACT) are NOT available
    from TVCC**, which is a real limitation for a London family and is worth carrying as the
    negative.
  - Social ABCs' age band is **12 to 42 months**, not 12–48 — the province states it separately from
    JASPER/PRT. The row's "Social ABCs is for toddlers … diagnosed with ASD" is incomplete.
  - **The "four partner agencies" remain UNNAMED after my pass too.** They are not on TVCC's pages
    and not in the province's register entry (which, unlike Hamilton Health Sciences' and CTC
    Chatham-Kent's entries, carries no "Partnered with" line). **Could not settle — carry it as an
    open question, not as a fact.**
- **Catchment, per municipality:** **City of London family — YES. Middlesex township family — YES,
  all eight**, on the province's own wording *"Middlesex (including London)"* — i.e. the county is
  the unit and London is called out as being inside it. Virtual delivery removes the travel barrier
  for the eight. This is an area-uniform row.
- **Dated facts:** none dated. The invitation gate is a standing rule, not an expiring one.

---

### L146 TVCC Talk With Me francophone autism consultation
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — TVCC (see L067/L117); the francophone consultant is published on TVCC's own page.
     PASS.
  2. *URLs* — `/program/talk-me` 200/30,123 B (re-fetched today, **French link present in the raw
     body**), `/autism-behavioural-services` 200/50,575 B, `/search/node?keys=francophone` 200. ⚠
     **I independently reproduced both traps the finder recorded:** `/service/foundational-family-services`
     returns **403 carrying 25,262 bytes of full site chrome**, and `/program/autism-behavioural-services`
     returns **404 carrying 26,838 bytes of full chrome**. Byte count is not status on this host.
     PASS.
  3. *Catchment* — *"Reach out to us today if you are in Ontario and are eligible for registration
     with the Ontario Autism Program"*; delivery is virtual or by phone by default. PASS.
  4. *In-population* — *"parents and caregivers of children/youth with ASD who are registered (or
     are in the process of registering) with the Ontario Autism Program (OAP)."* PASS.
  5. *Contact* — **Lucie.Volquardsen@tvcc.on.ca**, confirmed today as the target of the link labelled
     *"Contacter un consultant francophone"* on TVCC's own live page. General ABS: Shellee Hamilton,
     Autism Family Liaison, abs@tvcc.on.ca, 1-866-590-8822 Ext 53746 — confirmed verbatim. PASS.
  6. *Currency* — live booking flow and a live ABS page. PASS with one correction (below).
- **What moved:**
  - **A CURRENCY CORRECTION — quote both sides.** The row's evidence says *"the page footer reads
    'TVCC Copyright 2026'."* **The footer as served today reads `TVCC Copyright . All Rights
    Reserved` with no year at all** (the year is script-injected). **Do not cite the footer year as
    currency evidence for this host.** The real currency anchors are the live Microsoft Bookings
    link and the ABS page's *"for 25 years"*.
  - **AN OPERATIONAL RULE THE ROW MISSES, published right beside the booking link:** *"Please only
    schedule ONE appointment at a time. If you are unable to keep your appointment, kindly cancel or
    reschedule using the link provided in your confirmation email."*
  - **The in-person route is more specific than the row says.** The page's mailto to FFS@tvcc.on.ca
    is pre-templated and asks for: your name · **TVCC location near you** · date/time · **child's
    initials** · **child's OAP reference number** · topic. A family should have the OAP reference
    number in hand before writing.
  - **Delivery mode is broader than the row's quote:** the page says both *"online using TEAMS or by
    phone"* and, lower down, *"virtually (either TEAMS or Zoom) or by phone"*, and requires *"a
    device with a camera and internet connection"* for a virtual session.
  - **An AGE BOUND that corrects the row's "ALL AGES".** TVCC's own ABS FAQ states *"Children receive
    services and supports until the age of **18**."* The "ALL AGES" label on the Foundational Family
    Services tile means all ages of child/youth **within the OAP**, not all ages full stop. The row
    as written would tell a caregiver of a 22-year-old that this is open to them.
  - **Independent first-party corroboration of the ten-county reach:** *"Autism & Behavioural
    Services are available in all 10 counties of South-Western Ontario."*
- **Catchment, per municipality:** **City of London family — YES. Middlesex township family — YES,
  all eight, on identical terms**, because the consultation is virtual/phone by default and the only
  published gate is OAP registration, not geography. This is one of the rows where the city/county
  answer genuinely does not differ, and it is worth saying so explicitly since so few here are.
- **Dated facts:** none dated.

---

### L155 St. Joseph's Health Care London Operational Stress Injury (OSI) Clinic
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. *Entity* — St. Joseph's Health Care London; the clinic is *"one of 10 outpatient clinics within
     the Canadian Operational Stress Injury National Network"* and is *"fully funded by Veterans
     Affairs Canada"* — a federal-department affiliation, so a governmental second witness. PASS.
  2. *URLs* — clinic page 200/13,917 B, veterans-care parent 200/14,768 B, both re-loaded today and
     read in full. PASS.
  3. *Catchment* — **CORRECTED, see below.** PASS as corrected.
  4. *In-population* — veterans, currently serving CAF members, and eligible RCMP members with an
     OSI. Working-age. PASS, **with the exclusion the finder correctly identified: the eligible
     client is the member, not the family.**
  5. *Contact* — **FAILS as first-party.** Neither page carries a clinic intake number. The only
     numbers in the two bodies are Patient Relations (519-646-6100 ext. 61234), the Privacy/FOI
     consultant (519-646-6100 ext. 64545), Parkwood tours (519-685-4053) and **VAC 1-866-522-2122
     (English) / 1-877-678-4711 (French)**, all correctly labelled. This is exactly the failure the
     brief warns about — the patient-relations number is right there and is not the intake line.
     **Ship thin with VAC as the published route and the clinic number as a phone item.**
  6. *Currency* — live hospital pages; research collaborations described as current. PASS.
- **What moved:**
  - **A CATCHMENT CORRECTION — both sides quoted.** The row carries the parent page's prose:
    *"We serve clients from southwestern Ontario, the Greater Toronto area, Hamilton and Niagara and
    **portions of** Northern and Western Ontario."* **The clinic's own page states it as a flat
    four-item list with no "portions of" hedge:** *"St. Joseph's OSI Clinic provides service across
    Ontario to those living in: Southwestern Ontario · Greater Toronto Area · Hamilton and Niagara ·
    Northern and Western Ontario."* The clinic page is the more specific source; the hedge is the
    parent page's paraphrase. Either way **all nine of this area's municipalities are inside it.**
  - **The VAC gate is confirmed verbatim on the parent page** — *"Veterans Affairs Canada decides who
    is eligible for our programs and services"* — and the FAQ adds the practical answer for a family
    who cannot find the service records: *"Please contact Veterans Affairs Canada (VAC) at
    1-866-522-2122 (English) or 1-877-678-4711 (French) for assistance."*
  - **The sibling-programme confusion the finder flagged is real and I confirm the numbers:** the
    Veterans Care Program is **141 beds across three units** and *"Most of our resident veterans
    served in World War II and/or the Korean War"* — **out of population on age** — while the OSI
    clinic is working-age outpatient. Additionally *"Only eligible veterans can be admitted to a bed
    in the VCP"*, so a non-veteran family member cannot use the respite beds.
  - **A STALE ORGANISATION NAME, first-party, same defect as L009:** the VCP page routes long-term
    care and respite applications to *"Home and Community Care Support Services. Please call
    519-473-2222."* **HCCSS no longer exists under that name — it is Ontario Health atHome.** The
    number should be carried; the organisation name on the hospital's own live page is wrong today.
  - The clinic was **established in 2003** and treats through *"individual therapy, group therapy,
    medication, couples and/or family counseling, and education"* — confirming that a spouse is
    reached only as part of the member's care.
- **Catchment, per municipality:** **City of London family — YES. Middlesex township family — YES,
  all eight.** The gate is service affiliation, not geography, so this is one of the genuinely
  area-uniform rows. **Never phrase it as "London serves you"** — the correct sentence to a
  Strathroy-Caradoc veteran is that the clinic covers southwestern Ontario and eligibility is
  decided by VAC.
- **Dated facts:** none with an expiry.

---

### L161 VON Middlesex-Elgin Host Family Respite Program
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — VON Canada (Victorian Order of Nurses), a national registered charity; own national
     domain plus the southwesthealthline provider record for the Middlesex-Elgin branch (see L037)
     and VON's own Caredove booking platform. PASS.
  2. *URLs* — `von.ca/en/von-care/family-supports-host-family-respite-program` 200/12,724 B,
     re-loaded today and read in full. PASS.
  3. *Catchment* — *"Service Locations — Offered in the following locations: Middlesex-Elgin"*,
     confirmed verbatim, **and confirmed as the only location listed for this programme.** PASS.
  4. *In-population* — *"individuals who have developmental disabilities."* PASS **with the age
     correction below.**
  5. *Contact* — branch line 519-659-2273 option 0 (London office) / 519-245-3170 (Strathroy),
     inherited from L037 where they are first-party. The programme page itself carries only a
     generic "Contact Us". SHIP-THIN on this test; number verified through the branch row.
  6. *Currency* — live programme page. PASS (moderate).
- **What moved:**
  - **THE AGE QUESTION THE FINDER LEFT OPEN IS ANSWERED, and it is in the page title he did not
    read.** He wrote: *"ages: not published on the page — 'individuals', no age bound stated. Ask on
    the phone."* The page's own `<title>` is **"Overnight respite for adults with a developmental
    disability | VON Canada."** **This is an ADULT service.** A caregiver of a 12-year-old sent here
    is sent to the wrong programme. That is a correction, not a completion, and it changes who the
    row serves.
  - **The match is two-sided and can fail** — *"Host providers could be an individual, a couple or a
    family"* and *"Host families are carefully matched with family input to ensure compatibility and
    potential for long-term relationships."* So there is a matching step, not an intake queue; the
    honest framing to a family is "you are matched, and matching takes time", not "book a weekend".
  - **The cap is confirmed verbatim: *"Respite is provided up to one weekend a month."*** Cost
    remains unpublished — **do not ship a price and do not imply it is free** (VON's Waterloo-area
    lesson: "not published" must never be shipped as "free").
  - The finder's observation that this programme lists **one** branch where siblings list 2–8 is
    confirmed on the live page and is worth carrying: it means there is no fallback location.
- **Catchment, per municipality:** **City of London family — YES** (VON's branch head office is at
  100-1151 Florence St, London). **Middlesex township family — YES for Strathroy-Caradoc and Thames
  Centre with certainty** (VON has offices in both, see L037/L182); **for Adelaide Metcalfe, Lucan
  Biddulph, Middlesex Centre, Newbury, North Middlesex and Southwest Middlesex the branch name
  "Middlesex-Elgin" covers the county but the page names no towns — ask.** ⚠ Newbury sits in the
  Erie St. Clair home-care region, not South West; do not assume a London-centred service reaches it.
- **Dated facts:** none dated.

---

### L009 Strathmere Lodge
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — *"Strathmere Lodge, a not-for-profit, long-term-care home is owned by the County of
     Middlesex"* — a municipal corporation, on its own governmental domain, licensed under the
     Fixing Long-Term Care Act. PASS.
  2. *URLs* — `/departments/long-term-care` 200/27,077 B · `/long-term-care/admissions-care`
     200/113,541 B · `/long-term-care/services` 200/113,420 B, all three re-loaded today. PASS.
  3. *Catchment* — located in Strathroy-Caradoc; admission is province-wide through the placement
     co-ordinator, not municipally gated. PASS.
  4. *In-population* — **partial, and the finder is right to flag it.** Long-term care is
     overwhelmingly 65+. The genuinely in-scope pieces are *"special care area for Dementia
     residents, respite care/ short stay"* and the on-staff **Behavioural Supports Ontario** team.
     PASS only for those pieces.
  5. *Contact* — 599 Albert Street, Box 5000, Strathroy N7G 3J3 · 519-245-2520 · fax 519-245-5711.
     PASS, **and improved — see below.**
  6. *Currency* — **August 2026 and July 2026 Family Newsletters both linked from the live page**;
     rate sheets published for **2025-2026 and 2026-2027**. Strong. PASS.
- **What moved:**
  - **A NAMED CAREGIVER-FACING CONTACT THE ROW DOES NOT HAVE, and this is the label-reading win.**
    The staff table on the LTC page lists **"Kristie Ouellette x 6223 — Resident & Family Liaison"**
    and **"Sarah Muylaert, Jodi Viales x 6322 — Behavioural Supports Ontario."** The row publishes
    only the main switchboard. A family with a responsive-behaviours question should be told to ask
    for BSO at ext. 6322, and a family navigating admission should ask for the Resident & Family
    Liaison at ext. 6223. (Staff emails render as the Drupal `@email` placeholder — do not record
    them.)
  - **THE STALE ORGANISATION NAME IS CONFIRMED FIRST-PARTY, and the finder's call was right:** the
    live admissions page reads *"All applications are handled through **Home and Community Care
    Support Services South West (HCCSS)** (please call 519-473-2222)."* **HCCSS no longer exists
    under that name — it is Ontario Health atHome.** The number is the one to carry; the name on the
    County's own live page is wrong today and a caregiver searching for "HCCSS South West" finds
    nothing. **This is the second row in this batch with the same defect (see L155).**
  - **What HCCSS/Ontario Health atHome actually decides, quoted, because it saves a family a call:**
    *"HCCSS will tell you the eligibility criteria, the types of information you need to give them,
    how the admission process works, how to get on the waiting list, the prospective-resident's
    rights, and the monthly co-payment rates."* Applications, waitlist and co-payment are **not**
    handled by the Lodge.
  - **DENTAL IS NOT PROVIDED, stated plainly, and it is the kind of thing families assume:**
    *"Dental care is not provided and is the responsibility of the resident. Our staff will assist
    with making dental appointments and provide transportation within Strathroy."*
  - Confirmed: 160 residents, rebuilt 2006, five-acre site; 24-hour RN/RPN; medical director Dr.
    Philip Vandewalle; guest meals $9.00; specialised foot care by a contracted RPN; a Lodge-operated
    bus for local recreation; a Residents' Council.
  - The County's own LTC page cross-links *"VON Accessible Transportation Program and Dental Hygiene
    Services"* — an independent confirmation that VON Middlesex-Elgin (L037) is the transport answer
    the County itself points residents to.
- **Catchment, per municipality:** **City of London family — YES** (a London resident may be placed
  here; placement is by the provincial co-ordinator, not by residence). **Middlesex township family
  — YES, all eight**, and this is *their* County-owned home. ⚠ But the practical answer differs:
  for the eight, Strathmere is the local home; for a London family it is a 25-minute drive out of
  the city. Do not present it as a London option without saying where it is.
- **Dated facts:** rate sheets for **2025-2026 and 2026-2027** are both published — phrase as *"the
  County publishes both the current and the coming year's accommodation rates"*, never as a single
  year. The **August 2026** newsletter records a change *"effective July 1, 2026"* moving monthly
  accommodation and trust-account statements from post to email — that has already taken effect and
  should be phrased in the past-completed tense, not as upcoming.

---

### L090 Fanshawe College — CICE (Program Code CIT2)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Fanshawe College, a public Ontario college; own domain plus the provincial
     application system (OntarioColleges.ca / OCAS) which carries the programme code. PASS.
  2. *URLs* — `/programs/cit2-…/next` 200/51,096 B (the finder's URL) **and the parent
     `/programs/cit2-…` 200/412,649 B, which he did not load and which carries the admission
     requirements.** ⚠ The `/admission-requirements` and `/program-details` sub-paths I guessed both
     **404** — the tabs are all inside the parent page. PASS.
  3. *Catchment* — London Campus; open to any Ontario resident. **Selection criterion published:
     *"Preference for Permanent Residents of Ontario."*** PASS.
  4. *In-population* — *"a two-year, post-secondary, **modified** college certificate program
     designed for **adults** with developmental disabilities, acquired brain injuries, intellectual
     disabilities and other related learning challenges."* PASS.
  5. *Contact* — application is through OntarioColleges.ca; the page has a Contact/Questions tab.
     PASS (institutional).
  6. *Currency* — offerings table reads **"2026 September · London · Open"** against "2025 September
     · London · Closed". PASS.
- **What moved:** this row was one loaded page short of being genuinely useful, and the parent page
  changes what a family should do.
  - **⚠ IT IS A *MODIFIED* CERTIFICATE, and the row says "Ontario College Certificate" flat.** The
    programme's own words: *"a two-year, post-secondary, **modified** college certificate program"*.
    That distinction decides what the credential is worth to an employer and must not be smoothed
    over.
  - **THE FIVE AREAS ARE NAMED and the row does not name them:** *"Culinary, Photography, Recreation
    and Leisure, Early Childhood Education and Office Administration."* Structure: eleven courses in
    the chosen area + six core CICE seminar courses + three field placements across two years.
  - **⚠ THE APPLICATION TRAP, verbatim: *"Apply to Program Code CIT2, do not apply to the program of
    your Area of Interest."*** A family that applies to "Early Childhood Education" instead of CIT2
    applies to the wrong programme. This is exactly the kind of fact the row exists to carry.
  - **ADMISSION REQUIREMENTS, none of which are in the row:** *"Ontario Secondary School Diploma
    (OSSD) **or Ontario Secondary School Certificate (OSSC) where curriculum modification was
    required**, or equivalent, or mature applicant"* **AND** *"Completion of an Advocate Reference
    Form, Resume and Independent Interview."* The OSSC clause is the door for a modified-curriculum
    student and is the single most important line for this population.
  - **A DEADLINE AND A SCORED GATE:** selection criteria include *"Receipt of Application by
    **February 1st**"*, and *"students who have passed both the film and reading comprehension
    exercises and whose combined scores are **70 or higher out of the 100 possible points** are
    recommended for admission. The top scorers … are offered admission first. Those scoring above 70
    who are not offered admission will be placed on a **waiting list**."*
  - **POST-ADMISSION REQUIREMENTS with cost and time attached:** *"Police Record Check and Vulnerable
    Sector Screening, including a check of the Pardoned Sexual Offenders Database"* and a *"Year 1:
    Professional Practice Health Form"*, with *"Required documentation and associated fees for
    placement will vary."*
  - **PUBLISHED READINESS EXPECTATIONS — the honest fit test, and a family deserves to see it before
    applying.** "Recommended Academic Preparation" includes *"Ability to use public transportation or
    arranged transportation independently"*, *"Can sit in a classroom for at least 50 minutes"*,
    *"Understand the importance of keeping scheduled appointments and take responsibility of
    scheduling their own appointments."* "Recommended Personal Preparation" includes *"Practices
    proper personal hygiene daily"*, *"Basic understanding of sexual health and relationships"*,
    *"Ability to be independent and responsible without constant supervision."*
  - Domestic-applicants-only is confirmed, with the definition: *"Domestic applicants include
    Canadian citizens, permanent residents, protected persons and Convention refugees."*
- **Catchment, per municipality:** **City of London family — YES. Middlesex township family — YES,
  all eight**, on identical terms; it is not a residency-gated programme. ⚠ But the readiness list
  above includes independent transportation, and **LTC Specialized Transit (L031) does not serve the
  eight** — for a county student the transport question is the practical gate, not the admission
  criteria.
- **Dated facts:** **"2026 September · Open"** — phrase as *"the September 2026 intake is currently
  open; the September 2025 intake is closed"*, and pair it with the February 1st application-timing
  criterion so the sentence stays true as the year turns.

---

### L135 §C10 Robarts School for the Deaf
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — a Provincial School operated by the Ministry of Education through the Provincial and
     Demonstration Schools Branch. **The finder had only a school board's PDF; I added the
     first-party leg**: `rob.pdsbnet.ca` (200/82,311 B) and the Branch's own admissions and catchment
     pages on `pdsbnet.ca`. Two independent governmental backends. PASS.
  2. *URLs* — ⚠ **the two paths I first guessed both 404'd** (`pdsbnet.ca/en/schools/robarts/`,
     `ontario.ca/page/provincial-and-demonstration-schools`), the classic guessed-domain trap. The
     real host is **`rob.pdsbnet.ca`**: `/` 200 · `/about_us` 200 · `/contact_us` 200 ·
     `/admissions` 200/89,460 B · Branch catchment page
     `pdsbnet.ca/schools/admissions/school_for_the_deaf_admissions/catchment_area` 200/88,051 B.
     `rob.pdsbnet.ca/catchment_area` is a **404** — catchment lives at Branch level only. PASS.
  3. *Catchment* — **CORRECTED IN SHAPE, see below.** PASS as corrected.
  4. *In-population* — deaf and hard-of-hearing students; bilingual/bicultural ASL–English. PASS.
  5. *Contact* — **the row had NO contact and therefore failed test 5 as written. Now first-party:
     Robarts School for the Deaf, 1515 Cheapside Street, London ON N5V 3N9 · Phone (519) 453-4400 ·
     TTY (519) 453-4400.** PASS.
  6. *Currency* — the Branch publishes a **2026-27 PDSB School Year Calendar** and nine current
     2026-numbered job competitions (PDSB26-108 … PDSB26-128); site chrome © 2026. PASS.
- **What moved:**
  - **A COUNT CORRECTION — both sides quoted.** The row's rationale says Robarts is *"one of Ontario's
    **four** Provincial Schools for the Deaf."* **The Branch's own admissions page lists three, by
    name: "Provincial Schools for the Deaf: Robarts · Ernest C. Drury · Sir James Whitney."** (The
    French-language Centre Jules-Léger sits outside this list.) Carry three.
  - **THE CATCHMENT IS DEFINED BY SCHOOL BOARD, NOT BY MUNICIPALITY — that is a structural fact the
    row gets wrong in shape.** The row says *"serving western Ontario"*. The Branch's own catchment
    page, quoting PPM 1: *"Robarts School for the Deaf: **All boards in the western Ontario Region**,
    plus the Brant County Board of Education, the Brant County R.C.S.S. Board, Haldimand. Norfolk
    R.C.S.S. Board, and Norfolk Board of Education."* ⚠ Note the list uses **pre-1998 board names**
    that no longer exist — a genuinely stale governing document, still published as authoritative.
    The practical answer is unchanged for us and should be stated that way: it is your **board** that
    determines the school, and both Thames Valley DSB and the London District Catholic School Board
    cover the City and the whole County.
  - **FIVE ADMISSION CONDITIONS THE ROW DOES NOT CARRY, all published:** the student must *"Meet the
    admissions requirements outlined in O. Reg 296"* · *"Qualify as a resident pupil of a school
    board … and be registered in their home school"* · **"Be under the age of 21 years on the first
    day of the school year"** · *"Have an **audiogram** indicating type and level of hearing"* ·
    *"Have a recommendation from an **Identification, Placement, and Review Committee (IPRC)** … The
    board must provide a copy of the IPRC statement to our admissions committee."*
  - **The routing fact is confirmed AND softened in a way that helps a family.** The row says the
    route is not a parent application — true. But the Branch adds: *"Our **resource team** will
    consult with the student, family and school-based team to provide information and support the
    application process."* **So a family may call the school for information and support; they simply
    cannot lodge the application.** Telling them "you can't apply" without the second half sends
    them away from a service that will help them.
  - The two "hidden benefits" the finder found in the board's plan — five-day residential facilities
    and board-provided transportation to Provincial Schools — are consistent with the Branch's own
    Student Lodging section (`/programs_and_services/student_lodging`, with its own Admissions,
    Student Development Plans and Inspections sub-pages). **Not read in full — flagged as an open
    leg for a deep-dive, not shipped as detail.**
- **Catchment, per municipality:** **City of London family — YES. Middlesex township family — YES,
  all eight**, because the gate is the school board and both London-area boards span the City and
  the County. **This is one of the rows where the answer is genuinely the same for both — but say it
  the right way:** it is not that the county family is "part of London", it is that their board is
  inside Robarts' region. The school building is in London (1515 Cheapside St), and the five-day
  residence exists precisely for families who cannot commute.
- **Dated facts:** *"under the age of 21 years on the first day of the school year"* — an age gate,
  not a date. The LDCSB headcount ("0 students in 2026-27") is a fact about one board's placements,
  not about the school's operation; do not carry it as an operating signal.

---

### L014 Water Customer Assistance Program / leak allowance
- **VERDICT:** SHIP-WITH-CORRECTION (as **routing knowledge**, not a disability row)
- **Six tests:**
  1. *Entity* — City of London Water division; own governmental domain, billing operated jointly
     with London Hydro. PASS.
  2. *URLs* — `london.ca/living-london/water-environment/your-water-bill` 200/44,337 B, read in
     full. PASS.
  3. *Catchment* — City of London water customers only. PASS.
  4. *In-population* — ⚠ **NO DISABILITY HOOK, and I confirm the absence by my own full read of the
     page.** I grepped the complete body for medical, dialysis, disability and accessibility
     provisions and there are none. **Per the project's disability-relevance inclusion rule this is
     routing knowledge, not a Layer 1 disability row** — the finder's call is correct and I am
     recording it as a *verified* absence at page grain, method: full first-party page read.
     **But it is a universal-service absence, not a no-help-available absence** — a household on
     ODSP facing water arrears is squarely who the fund is for.
  5. *Contact* — **two addresses, and the row has only one.** `water@london.ca` to request the form
     and ask questions; **`leakallowance@london.ca`** to submit the completed application or if you
     have trouble submitting. Also 519-661-2489 x 5081 for the Water Engineering Division (a
     different job — meters, not assistance). PASS.
  6. *Currency* — **"Last modified: Wednesday, August 05, 2026"** and a complete 2026 rate table.
     PASS.
- **What moved:**
  - **⚠ THE PROGRAMME CAN BE SUSPENDED MID-YEAR, and nothing in the row says so:** *"if the money
    from these funds has been used-up at any point in the calendar year, then the program will be
    suspended until January 1st of the following year when the funds are topped up again."* A family
    told "London has a $100,000 fund" in October may find it closed. This is the single most
    consequential omission on the row.
  - **A HARD TWO-MONTH DEADLINE:** *"The application and all required documentation must be
    submitted within two months of detecting the issue and completion of repair."*
  - **A 3× CONSUMPTION THRESHOLD:** *"The monthly water usage during the plumbing failure is at
    least three times the average monthly consumption."*
  - **ONCE PER LIFETIME, twice over:** *"Applicant has never received this one-time relief before"*,
    and separately, an account *"previously approved for the Customer Assistance Program"* does not
    qualify.
  - **MULTI-RESIDENTIAL IS EXCLUDED** — *"Plumbing failure occurred at a multi-residential property
    (ie. duplex, triplex, etc.)"* does not qualify, nor does a vacant/unattended home. Renters and
    duplex households — disproportionately low-income — are outside this.
  - **THE CAP:** *"A maximum of 3 months of water and wastewater usage charges only, may be credited
    … The repair, replacement or any other associated costs due to the failure will not be
    credited."* Response time ~10 business days.
  - **The fund's own funding mechanism**, worth knowing because it explains the ceiling: a **25-cent
    fixed monthly charge** on every single-family residential bill, feeding a reserve used for the
    low-income crisis fund, the fixture-replacement stream and the leak allowance.
- **Catchment, per municipality:** **City of London family — YES. Middlesex township family — NO,
  none of the eight.** This is a City of London water-utility programme; county households are on
  their own municipal or private water systems and are not billed by London Hydro. **Do not offer
  this to a Middlesex family at all.**
- **Dated facts:** the 2026 rate tables and the "Last modified August 05, 2026" stamp — phrase rates
  as *"the 2026 rates as published"*, not as permanent. The suspension rule is the dated behaviour
  that matters: it resets **January 1st** each year.

---

### L037 VON Canada, Middlesex-Elgin — Transportation Services (Strathroy office)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — VON Canada, a national registered charity. **Two genuinely independent backends:**
     VON's own `von.ca` location page and Caredove booking platform (first-party), and the
     southwesthealthline record (id **10862** — 5 digits, healthline family, NOT a 211 skin). PASS.
  2. *URLs* — `von.ca/en/locations/middlesex-elgin` 200/11,585 B · healthline 10862 200/17,727 B ·
     Caredove sid/5960 200/684,262 B · County-hosted VON client letter PDF 200/239,922 B. ⚠ **I
     reproduced every one of the finder's negative probes:** `von.ca/en/locations/607/services` →
     **400** · `/en/locations/middlesex-elgin/services` → **404 carrying 10,822 bytes** ·
     `/en/service/accessible-transportation` → **404 carrying 10,801 bytes** ·
     `/en/middlesex-elgin/service/transportation-services` → 200 but JS-only shell. PASS.
  3. *Catchment* — **CORRECTED AND SPLIT, see below.**
  4. *In-population* — *"Older adults and adults with disabilities"*, and Caredove's
     *"Registrant is either a senior and/or an adult with disabilities."* **Age floor 18+ confirmed
     twice, on two backends.** PASS for 18–65; **a child is not covered.**
  5. *Contact* — 274 Head Street N., Strathroy N7G 4L7 · **519-245-3170** · toll-free
     1-800-265-7058 · fax 519-245-3164 · Mon–Fri 8am–4pm. Programme Supervisor **Kelly Noakes,
     519-245-3170 ext 6410, kelly.noakes@von.ca**, labelled "Public Contacts" on a record updated
     2025-09-24. PASS.
  6. *Currency* — healthline record *"last completely updated on September 24, 2025"*; VON location
     page live; Caredove accepting sign-ups. PASS.
- **What moved:**
  - **⚠⚠ THE ACCESSIBILITY CAVEAT, and it is the most consequential thing on this row.** The
    healthline record's Accessibility Notes read, verbatim: ***"Most vehicles non-accessible ***
    **wheelchair acessible van available in some communities."*** [sic] The row presents this as an
    accessible transport service. **Most of the fleet is not accessible.** A family with a
    wheelchair user must ask for the accessible van by name and by community, and must not assume.
  - **A CATCHMENT CORRECTION — three sources, and they do not agree, so quote all three.** The row
    says "London + Strathroy-Caradoc + Thames Centre per the branch catchment."
    · VON's own location page: *"VON services are available in these Middlesex Elgin communities:
    **Elgin · London · Strathroy · Thames Centre**"* — four named communities for the branch as a
    whole.
    · The healthline record's **Area Served** field: *"**Elgin and Middlesex**"* — county grain.
    · The healthline record's **service description** for *this* (Strathroy) office: *"wheelchair
    accessible and ambulatory transportation is available in **Strathroy-Caradoc, Thames Centre,
    Aylmer, East Elgin, St Thomas and Central Elgin**"* — **and London is NOT in that list.**
    **Read together: the Strathroy office's published service area does not include the City of
    London; the DORCHESTER office's does (see L182).** That is the opposite of what the branch's
    London head-office address would suggest, and it is a routing finding, not a quibble.
  - **THE FIVE-HOUR DOUBLE-BILLING RULE is real and the row has it right — keep it**, because it is
    the single fact that changes the cost of a dialysis or day-surgery day. ⚠ **But the fee figures
    ($6.30 / $0.60 per km / $15.00 per hour waiting) come only from a County-hosted PDF filed under
    `/2024-05/` — over two years old.** They must go to `notes/phone_ledger.md` and be confirmed on
    519-245-3170 before being quoted to a family. The healthline record and Caredove both say only
    *"Set fee"* / *"Cost is based on distance travelled"*.
  - **Two named coordinators from two differently-dated sources** (Kelly Noakes, 2025-09-24;
    Liz Dupuis, 2024 letter). The finder's rule is right and I endorse it: **publish the main line,
    not a person's name.**
  - **Pre-booking is required** — both the healthline record (*"Call * pre-booking required"*) and
    Caredove agree. This is not a same-day service.
  - **Independent corroboration from a fourth, governmental source:** the County of Middlesex's own
    Strathmere Lodge page (L009) links *"VON Accessible Transportation Program and Dental Hygiene
    Services"* — the County itself routes residents here.
- **Catchment, per municipality:** **City of London family — AMBIGUOUS from the Strathroy office
  (VON's branch page lists London; this office's service description does not) — route them to the
  Dorchester office (L182), whose description names London explicitly.** **Middlesex township
  family — Strathroy-Caradoc YES and Thames Centre YES, both named. Adelaide Metcalfe, Lucan
  Biddulph, Middlesex Centre, Newbury, North Middlesex, Southwest Middlesex: NOT NAMED by any
  source — the county-grain "Elgin and Middlesex" field is the only thing that reaches them, and
  mileage is billed from 274 Head St N, Strathroy, so a Glencoe or Parkhill trip starts the meter
  before the driver arrives.** Ask, do not assume.
- **Dated facts:** the 2024 fee letter — phrase as *"the fee schedule VON published in 2024; confirm
  the current rate on 519-245-3170"*, never as today's price.

---

### L182 VON Canada, Middlesex-Elgin — Transportation Services (DORCHESTER office)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — same body as L037. PASS.
  2. *URLs* — southwesthealthline record id **164615** (6 digits — healthline family), 200/17,286 B,
     re-loaded and read in full. PASS.
  3. *Catchment* — **Area Served: *"Rural Middlesex and area"***; service description: *"wheelchair
     accessible and ambulatory transportation is available in **Dorchester, London, Thorndale and
     surrounding areas**."* PASS.
  4. *In-population* — *"Older adults and adults with disabilities."* Same 18+ floor. PASS.
  5. *Contact* — Dorchester Community Centre, 2066 Dorchester Rd, Dorchester N0L 1G2 ·
     **519-268-7028** · toll-free 1-866-252-1113 · fax 519-268-2972 · Mon–Fri 8am–4pm. PASS.
  6. *Currency* — **the record is *"last completely updated on June 15, 2026"* — nine months fresher
     than the Strathroy record (2025-09-24), and the row does not say so.** PASS, strongly.
- **What moved:**
  - **A CURRENCY UPGRADE the row does not carry: this record was updated 2026-06-15**, making it the
    freshest VON evidence in the batch. Where the two offices' records disagree, this one is newer.
  - **⚠ AN ACCESSIBILITY CORRECTION, and it differs from L037's:** this record's Accessibility field
    reads ***"Partially Accessible"*** with the note *"Wheelchair accessible transportation available
    in **some locations**."* Neither office can promise an accessible vehicle. The row says nothing
    about accessibility at all.
  - **THE ROUTING FINDING: this is the office whose published service area includes the City of
    London**, while the Strathroy office's does not. A London family calling 519-245-3170 (Strathroy)
    may be told they are out of area; **519-268-7028 (Dorchester) is the number to give them.**
  - **No fee is published on this record** — only *"Set fee"*. The Strathroy fee schedule is the only
    published one and it is from 2024. **Do not carry Strathroy's numbers onto the Dorchester office;
    they are separate records and neither publishes a current rate.** Phone item.
  - *"Call * pre-booking required"* confirmed here too.
- **Catchment, per municipality:** **City of London family — YES, named explicitly.** **Middlesex
  township family — Thames Centre YES (Dorchester and Thorndale are both in Thames Centre, and this
  is the office they should call, not Strathroy). Middlesex Centre — plausible via "surrounding
  areas" but not named; ask. Adelaide Metcalfe, Lucan Biddulph, Newbury, North Middlesex, Southwest
  Middlesex — NOT NAMED; "Rural Middlesex and area" is the only reach and it is a directory field,
  not a promise.**
- **Dated facts:** record updated 2026-06-15 — a fact about the record, not a service change.

---

### L075 Community Legal Services (CLS), Faculty of Law, Western University
- **VERDICT:** SHIP-WITH-CORRECTION (as **routing knowledge** — the row exists to prevent a
  misroute, and that purpose is confirmed)
- **Six tests:**
  1. *Entity* — operated by Western Law, *"funded by Legal Aid Ontario, the Law Foundation of
     Ontario, and Western's University Students Council and Faculty of Law"* — a Legal Aid Ontario
     funded clinic on a university domain. PASS.
  2. *URLs* — `/legal_clinics/community_legal_services/index.html` 200/9,444 B ·
     `…/i_need_legal_help.html` 200/34,951 B. ⚠ **I independently confirmed the dead path:**
     `/current_students/experiential_learning/community_legal_services/index.html` returns a
     **6,649-byte page whose body reads "404 - Western Law … Page Not Found."** The finder's
     "moved, not ended" call is correct. PASS.
  3. *Catchment* — **PER-ARM, and this is where the row is incomplete — see below.**
  4. *In-population* — ⚠ **NO DISABILITY HOOK, confirmed by my own full read of both pages. And the
     finder's headline finding is CONFIRMED: there is no ODSP, no Ontario Works, no social
     assistance and no Social Benefits Tribunal work anywhere on the practice-area page.** A
     caregiver sent here for an ODSP denial is turned away. Recording this is the row's whole value.
  5. *Contact* — **519-661-3352** · **fax 519-661-3428** · **clsinfo@uwo.ca** · **Law Building,
     room 126**, 1151 Richmond St, London N6A 3K7. Hours Mon–Fri 8:30–4:00, *"Closed on statutory
     holidays and the week of Christmas."* PASS, **and the row had neither the email, the fax, the
     room number nor the closure period.**
  6. *Currency* — **CORRECTED, and this inverts the finder's argument — see below.**
- **What moved:**
  - **⚠⚠ THE CURRENCY EVIDENCE HAS EXPIRED AND NOW POINTS THE OTHER WAY. Both sides quoted.** The
    row's *only* currency anchor is: *"a forward-dated first-party notice on the page — 'Notarial
    services will be available as of June 2026. More information coming soon.'"* **Today is
    2026-08-22. June 2026 has passed, and the page still says "will be available as of June 2026 …
    More information coming soon."** A notice promising a service "as of June" that is still
    promising it in late August is **evidence the page has not been maintained**, not evidence that
    it has. **Do not carry that sentence as currency evidence, and do not tell a family notarial
    services are coming.** The sound anchors are the live online intake forms and the "now accepting
    new clients" notice.
  - **THE FIRST STEP IS NOW AN ONLINE FORM, not a phone call — the row's route is out of date.**
    The index page publishes three intake forms: *"Criminal, Provincial & Municipal Offences – Online
    Intake Form"* · *"Civil Law – Landlord/Tenant – Online Intake Form"* · *"Family Law – Online
    Intake Form"*, then *"If your legal issue falls within the areas we support and are currently
    accepting, please call us at 519-661-3352 to check your eligibility and schedule an
    appointment."* The row's *"Walk-in appointments are not accepted. Phone 519-661-3352"* is true
    but is no longer the whole route.
  - **INTAKE IS PARTIAL, and the currently-accepting list is SHORTER than the practice list.**
    Index: *"now accepting new clients for **select** legal matters … Criminal Law, Small Claims,
    Housing Law, Family Law, or Provincial Offences Act matters."* **Student Appeals appears on the
    practice-area page but not in the accepting list.**
  - **⚠ CATCHMENT IS PER-ARM INSIDE THIS ONE CLINIC — the addendum's rule 2, measured again.** The
    top-level test is *"a legal issue in the London/Middlesex jurisdiction."* But:
    · **Criminal:** *"The offence(s) must be before a court located in London, Ontario. **We do not
    provide representation on matters heard outside of London.**"*
    · **Municipal offences:** *"offences typically under a **City of London By-Law**"* — a
    Strathroy-Caradoc or Middlesex Centre by-law charge is not covered.
    · **Small Claims:** *"We are also **unable to assist with lawsuits outside London**."*
    · **Family:** framed as *"improve access to justice in family law disputes for persons in the
    **London community**"*, with *"Priority is given to referrals received from the Family Law
    Information Centre (FLIC) or Family Law Duty Counsel located at the **London Courthouse**."*
  - **SCOPE LIMITS INSIDE CRIMINAL:** only *"most summary conviction Criminal Code and Controlled
    Substances Act offences"*; **not "super" summary offences and not indictable offences**, with a
    published list of excluded sections (s.95, s.151, s.152, s.153, s.253…). Provincial and
    municipal representation is limited to *"the most serious"* charges *"because of the high demand
    for our service."* Small Claims cap **$35,000**, and *"it will usually take at minimum 6-9
    months, and could take over a year."*
  - **CLS publishes its own referral-out route** — an *"External Legal Resources"* page *"for
    assistance with legal matters CLS is unable to assist with"*. That is the sentence to give a
    caregiver who arrives here with an ODSP problem, alongside naming NLSLM.
- **Catchment, per municipality:** **City of London family — YES, on every arm. Middlesex township
  family — MIXED, and this is the failure mode the addendum warns about.** The clinic's headline
  test says "London/Middlesex jurisdiction", but **Small Claims explicitly excludes matters outside
  London, criminal work is limited to the London courthouse, and municipal-by-law work is City of
  London by-laws only.** Housing/LTB and Family are the arms where a county family is on firm
  ground. **Never answer "CLS covers London and Middlesex" flat — answer per matter type.**
- **Dated facts:** *"Notarial services will be available as of June 2026"* — **already past and
  still unfulfilled on the page.** If carried at all, phrase it as *"the clinic announced notarial
  services from June 2026; as of late August 2026 its page still says 'more information coming
  soon' — call to check."* Never as "they offer notarial services."

---

### L104 Chippewa Transit
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Chippewas of the Thames First Nation, a First Nation government, on its own domain
     (`cottfn.com`, 200/197,151 B). PASS.
  2. *URLs* — `/programs/chippewa-transit/` 200, read in full without needing r.jina.ai (a browser
     header set is enough). PASS.
  3. *Catchment* — origins on Chippewas of the Thames and Oneida; destinations in the City of
     London. PASS, **and the full stop list is now recovered — see below.**
  4. *In-population* — ⚠ **no disability keying published, and I confirm the absence by a full
     first-party read of the whole page.** Method: complete page-grain read of the only published
     surface for this service. **This is "no programme keyed to disability", NOT "no help
     available"** — the bus exists and is the only fixed-route transit these two communities have.
  5. *Contact* — **Amy Henry · 226-386-6545 · transportation@cottfn.com**, confirmed verbatim;
     band office **320 Chippewa Road, Muncey, Ontario N0L 1Y0**. PASS.
  6. *Currency* — schedule table headed **"Chippewa Transit Schedule (Effective 2025)"**, live.
     PASS (moderate).
- **What moved:**
  - **THE FULL STOP LIST, which the row does not have and which is the whole usefulness of the
    service:** Bear Creek Gas Bar 7:15 AM · Chippewa Community Center 7:30 AM · Oneida Community
    Center 7:45 AM · **Fanshawe College 8:15 AM** · **White Oaks Mall 8:35 AM** · **Westmount Mall
    8:55 AM**, returning Westmount 5:25 PM · Oneida 6:00 PM · Chippewa 6:10 PM. **It stops at
    Fanshawe College — which is the campus for L090's CICE programme.** That connection is worth
    carrying on both rows.
  - **⚠ IT IS ONE ROUND TRIP A DAY, NOT "twice-daily".** The row's summary says "a twice-daily
    scheduled bus"; the table is a single morning run in and a single evening run out. **A 2 p.m.
    medical appointment in London is not servable by this bus**, and a family told "there's a bus
    twice a day" will plan wrongly.
  - **AN OPERATIONAL RULE the row lacks: *"Chippewa Transit follows all Middlesex County bus
    cancellations."*** In winter, the transit runs or does not run according to the County's
    school-bus cancellation notice.
  - **AN AGE CORRECTION.** The row says no age bar is published. The page **does** publish a life-stage
    tagging: *"Life stage: Adults (26–64) · Children (0–12) · Elders (65+) · Youth (13–25)"* — i.e.
    **all ages, stated.** That is a completion in the family's favour.
  - **It sits under the band's *"Employment and Training"* department** — which explains the
    work/school-day timetable and is a clue that the service's purpose is commuting.
  - Fare **$5 one way / $60 monthly pass** confirmed verbatim; no concession, no support-person fare
    and no accessibility statement published. **Those remain phone questions for Amy Henry.**
- **Catchment, per municipality:** **City of London family — NO as an origin** (the bus does not
  pick up in London; a London resident cannot use it to get out). **Middlesex township family — NO
  for all eight.** Chippewas of the Thames and Oneida of the Thames are **First Nations reserves,
  not Middlesex County municipalities**, and the row must never present this as county transit.
  It serves members of those two Nations travelling to London.
- **Dated facts:** *"Schedule (Effective 2025)"* — phrase as *"the schedule the Nation currently
  publishes, effective 2025"*; times should be confirmed before a family relies on them.

---

### L165 CSCN "Need Help Now?" urgent-support line 1-877-480-2726
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Community Services Coordination Network, the MCCSS-funded body that runs **DSO South
     West Region and the Passport Program**. Own domain plus its statutory role. PASS.
  2. *URLs* — `cscn.ca/need-help-now` 200/691,038 B (needed `--http1.1`), read in full;
     `cscn.ca/` 200/900,860 B. PASS.
  3. *Catchment* — DSO South West Region covers London and Middlesex. PASS.
  4. *In-population* — developmental-disability urgent response. PASS.
  5. *Contact* — **1-877-480-2726**, confirmed verbatim under the label *"please call us at"*
     immediately after the urgency test. PASS.
  6. *Currency* — footer *"© 2025 by CSCN"*, live Wix site. PASS (moderate — the footer year is
     2025, not 2026; do not overstate).
- **What moved:**
  - **The trigger sentence is confirmed verbatim** — *"If you are in urgent need of support (i.e.
    your unpaid caregiver is no longer able to care for you, you are homeless, or your well-being is
    at risk), please call us at 1-877-480-2726."* **Read the label carefully: this is a
    developmental-services urgent-response door, and CSCN places it AFTER the crisis list, not
    instead of it.** Do not carry it as a crisis line.
  - **THE PAGE IS A CRISIS LADDER AND THE ROW CARRIES ONE RUNG OF IT.** The rest, all first-party
    and all more useful than the row alone: 911 · nearest hospital ED · **"Text or dial 988 to reach
    the Suicide Crisis Helpline"** · **"Text CONNECT to 686868 or call 1-800-668-6868 to connect to
    Kids Help line"** · **ConnexOntario 1-866-531-2600** · and, for this exact area, *"**Elgin,
    Middlesex, Oxford and London – REACH OUT 519-433-2023 or 1-866-933-2023**."*
  - **⚠ THAT LAST LINE IS AN INDEPENDENT SECOND WITNESS FOR L042 (Reach Out 24/7)** — first-party
    from the DSO/Passport agency, naming the same two numbers and the same four-county catchment.
    L042's corroboration is no longer single-backend.
  - **⭐ A WHOLE SERVICE THE ROW DOES NOT MENTION, and it is squarely in population: ReportON.**
    *"ReportON is a telephone line and email address where people can report actual or suspected
    abuse, and neglect of **adults with a developmental disability**."* **Call toll-free
    1-800-575-2222 · TTY 1-844-309-1025 · reportONdisability@ontario.ca**, and
    *"People who contact ReportON are not required to provide their name or contact details."*
    Anonymous reporting for adults with a developmental disability is a distinct provincial service
    and should be its own row, not a footnote.
- **Catchment, per municipality:** **City of London family — YES. Middlesex township family — YES,
  all eight** — DSO South West Region is the statutory access point for the whole area, and the
  crisis-line line on the same page names *"Elgin, Middlesex, Oxford and London"* together.
  Area-uniform. ⚠ But note CSCN's page also lists Windsor/Essex, Chatham-Kent, Lambton, Huron Perth
  and Grey Bruce crisis lines — **do not give a Middlesex family the Chatham-Kent number by reading
  the wrong row of that list.**
- **Dated facts:** none dated. Footer says 2025 — carry as *"CSCN's site as published"*, not as a
  2026 verification.

---

### L130 Women's Rural Resource Centre of Strathroy & Area
- **VERDICT:** SHIP-THIN (as **routing knowledge**, not a disability row)
- **Six tests:**
  1. *Entity* — WRRC, on its own domain; a named VAW agency with a published 24/7 provincial-format
     crisis line. **Only one backend loaded — its own site.** See "collapsed to one backend" below.
     PASS on existence, WEAK on independent corroboration.
  2. *URLs* — `wrrcsa.org/` 200/9,546 B · `/about-us/` 200/8,811 B · **`/what-we-do/` 200/34,816 B,
     which the finder did not load.** ⚠ `/programs/` → **404** (my guess; the real path is
     `/what-we-do/`). PASS.
  3. *Catchment* — *"we provide education, prevention, and support services for individuals and
     families impacted by violence against women **in Middlesex County**"* — confirmed verbatim
     from the raw body. PASS.
  4. *In-population* — ⚠ **NO DISABILITY HOOK. I upgraded the finder's "not published as far as I
     read" to a verified absence at the grain of the agency's complete published service tree** —
     I read `/`, `/about-us/` and `/what-we-do/` in full and found no accessible-shelter statement,
     no disability stream and no ODSP provision. **Method: full first-party read of every service
     page in the site's own navigation.** Under the disability-relevance inclusion rule this is
     **routing knowledge, not a Layer 1 disability row** — but it is a real, staffed service and the
     finder's "LEAD" verdict is now settled as "real, out of scope as a row, keep as routing."
  5. *Contact* — **145 Beech Street, Strathroy, Ontario N7G 1K9** (the row has no address at all) ·
     Crisis 1-800-265-5390 · General 519-246-1526 · fax 519-246-1422 · info@wrrcsa.org ·
     office Mon–Fri 9:00–5:00. PASS.
  6. *Currency* — a live operational notice on the home page: *"Our Community Food Cupboard is open
     Monday's and Thursday's 10am until 7pm."* PASS (moderate — no dated artifact).
- **What moved:**
  - **⚠ THE CRISIS LINE IS 24/7 AND THE ROW DOES NOT SAY SO.** The services page labels it
    ***"WRRC 24/7 HelpLine: 1-800-265-5390"*** and adds *"WRRC has a 24/7 phone number you can call
    if you are in any kind of crisis, **or just need to talk through your options**."* The row lists
    the number under "Crisis" with no hours. This is precisely the defect the verifier brief cites —
    a crisis line whose availability was mis-stated — and it points the helpful way here.
  - **THE ADDRESS**, absent from the row: 145 Beech Street, Strathroy N7G 1K9.
  - **A CONCRETE FREE RESOURCE the row misses: a Community Food Cupboard, open Mondays and
    Thursdays 10am–7pm.**
  - The service structure, in the agency's own four headings: *"I'm in Crisis Right Now"* · *"I Want
    to Explore my Options"* (a confidential risk-assessment conversation, *"whether you decide to
    leave or stay in the relationship"*) · *"I'm on a Healing Journey"* · *"I Want to Change the
    World"*.
- **Catchment, per municipality:** **City of London family — NO, on the agency's own words.** Its
  published catchment is *"Middlesex County"*, and the City of London is a separated single-tier
  city, **not part of the County**. London's equivalent is a different agency. **Middlesex township
  family — YES, all eight**, and this is one of the very few bodies in this sweep whose own mission
  statement names Middlesex County. ⚠ **Do not tell a Strathroy-Caradoc family this is "a London
  service", and do not offer it to a London family as theirs.** In practice a 24/7 VAW helpline will
  not refuse a caller — but the row must publish the catchment as the agency states it.
- **Dated facts:** none dated.

---

### L106 Middlesex County Community Navigator
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — County of Middlesex, delivered through Middlesex County Library, on the County's own
     governmental domain. PASS.
  2. *URLs* — `/community-navigator` 200/89,067 B · `/humanservices/communitysupports` 200/33,110 B
     · **and `/departments/library/community-navigator`, which the finder cited but did not load —
     I loaded it: 200/186,256 B.** PASS.
  3. *Catchment* — *"If you are a resident of Middlesex County you qualify for assistance"*.
     PASS.
  4. *In-population* — a general navigator, not disability-keyed; in scope as **routing knowledge**
     and as the County's own front door for the eight.
  5. *Contact* — **⚠ THE FINDER'S FLAGGED GAP IS NOW CLOSED. He wrote "LOW on the phone number".
     The County's own live page publishes it: "By phone at 519-930-1012."** Email
     **communitynavigator@middlesex.ca**, which I independently recovered by ROT13-decoding the
     page's `data-mail-to` attribute (the rendered text is the Drupal `@email` placeholder).
     Also reachable *"Via Facebook"*. PASS.
  6. *Currency* — live County page; no date stamp. PASS (moderate).
- **What moved:**
  - **THE PHONE NUMBER — 519-930-1012 — which the row explicitly lacked.** This is the single most
    valuable thing recovered on this row.
  - **THE NO-BARRIERS SENTENCE, verbatim, and it is the one to quote to a family:** *"If you are a
    resident of Middlesex County you qualify for assistance: **there is no referral required, no
    eligibility requirements, and no cost**."*
  - **WHAT THE NAVIGATOR ACTUALLY DOES is broader than "finds services":** *"from discovering which
    program may be best suited to your needs, to referrals and connections with that program, as
    well as **compiling and completing required documentation**."* A navigator who will help fill in
    the forms is a materially different offer from a directory, and it is exactly what a caregiver
    drowning in paperwork needs to hear.
  - **The domains it covers, listed:** *"housing, securing employment, education, accessing mental
    health and addiction services, food and clothing support, social assistance, and everything in
    between."*
  - ⚠ **A TRAP FOR THE NEXT AGENT: the County's administrative offices are at 399 Ridout Street
    North, London ON N6A 2P1** — the County's head office is physically inside the City of London.
    **Do not let that address turn this into a London service.**
- **Catchment, per municipality:** **City of London family — NO.** The eligibility sentence is
  *"resident of Middlesex County"*, and a Londoner is not one. **Middlesex township family — YES,
  all eight, with no referral, no eligibility test and no cost.** This is the clearest county-only
  row in the batch and it is the County's own front door — pair it with L015 (the County's
  Community Supports directory) and L111 (Discretionary Benefits), which share the same boundary.
- **Dated facts:** none dated.

---

### L052 The child-care waitlist is ONE registry for both bodies (OneHSN / OneList)
- **VERDICT:** SHIP-WITH-CORRECTION — **and it is an INTERACTION, not a service row.** It should be
  authored against the two fee-subsidy rows (City of London and County of Middlesex), not as a
  standalone resource.
- **Six tests:**
  1. *Entity* — a live system co-owned by two service managers; its own page title is *"City of
     London & County of Middlesex | Child Care Waitlist"*. PASS.
  2. *URLs* — `london.onehsn.com/` 200/20,035 B · `…?alias=ServiceManager` 200/53,485 B ·
     `…?alias=FeeSubsidy` 200/53,559 B — **all three re-loaded and read today.** PASS.
  3. *Catchment* — both service-manager territories, in the system's own title and tagline.
     PASS.
  4. *In-population* — licensed child care and the subsidy that pays for it; in scope as the route
     a family with a disabled child must take. PASS.
  5. *Contact* — **Suite 248 - 355 Wellington St, London N6A 3N7 · Manager of Client Services ·
     519-661-4834 · fax (519) 661-5821 · childcare@london.ca · Mon–Fri 8:30–4:30, and the 3rd and
     4th Tuesday to 6:00.** All confirmed verbatim today. PASS.
  6. *Currency* — **the footer renders a live server timestamp: "Timestamp: 8/22/2026 8:22:49 PM
     +00:00", "Version: 3.133.0.4"** — i.e. verified running today. Strongest currency evidence in
     the batch. PASS.
- **What moved:** **the register row is a stub; the finder's own file (`03_cmsm.md` §3.2) carries
  five facts the extractor dropped, and I have re-verified each one first-party today.**
  - **The tagline, which is the whole point:** *"London and Middlesex Region Child Care Waitlist —
    **One application. One list.**"*
  - **⚠ IT TRAVELS UNDER TWO NAMES.** The County calls it **OneHSN**; the London-Middlesex family
    portal calls it **"OneList"**. **Carry both as aliases** or a family searching one will not find
    the other.
  - **⚠ A HARD SEQUENCING RULE, published nowhere but inside the system's own modal, confirmed
    today:** *"**You must apply for child care prior to completing your child care subsidy
    application.** To Continue, click Apply to Programs below or Cancel to return to the Home
    screen."* **A family that goes to the City or the County counter first, asking for subsidy, is
    in the wrong order.**
  - **ONE LIST, TWO SUBSIDY DOORS — and the shared system says so itself**, which is the strongest
    possible place for it to come from: *"The City of London **and** the County of Middlesex Child
    Care Fee Subsidy **programs** help families pay for licensed child care so they can go to work
    or school"*, followed by **two separate links, one to london.ca and one to middlesex.ca.**
    Plural "programs". This is the two-body answer the addendum says the pool carries only one side
    of.
  - **THE EXTENDED HOURS the row does not have:** *"3rd and 4th Tuesday 8:30 to 6:00"* — the only
    after-hours window published anywhere on this axis, and exactly what a working caregiver needs.
  - **A COLLECTION NOTICE WITH A REAL CONSEQUENCE:** *"If your child has attended a child care centre
    in the past, **information regarding outstanding child care fees may be shared between child
    care operators before your child is placed again**."* A family with an old balance should know
    that before they apply.
  - **A SECOND ADDRESS, and the discrepancy is resolved not repeated:** the collection notice gives
    *"Manager of Children's Services 151 Dundas St., London, ON N6A 4L6. Tel: 519 661-4834"* while
    the service-manager block gives *"Suite 248 - 355 Wellington St, London, N6A 3N7"*. **Two real
    addresses, two real postcodes, one phone number** — carry both; do not merge them.
- **Catchment, per municipality:** **City of London family — YES. Middlesex township family — YES,
  all eight.** The **list** is genuinely shared. **But the SUBSIDY is not**: a London family applies
  to the City, a county family applies to the County, and the system itself links to two different
  websites. **This is the row where "one list" and "two doors" must never be collapsed into one
  sentence** — it is the single most misroutable fact on the child-care axis in this area.
- **Dated facts:** the live timestamp is evidence of operation on 2026-08-22, not a dated commitment.

---

### L073 Autism Ontario in London-Middlesex
- **VERDICT:** EDIT `loc_autism_ontario` — **do not author a London chapter row.**
- **Six tests:**
  1. *Entity* — Autism Ontario, a registered charity, on its own domain. PASS.
  2. *URLs* — `/region/west` 200/68,732 B · `/contact-us-AO` 200/72,384 B, both re-loaded today.
     PASS.
  3. *Catchment* — London and Middlesex fall inside **West Region**. PASS.
  4. *In-population* — autism, all ages. PASS.
  5. *Contact* — **improved substantially, see below.** PASS.
  6. *Currency* — live regional page with a named, staffed coordinator role. PASS.
- **What moved:**
  - **⚠ THE VERIFIED ABSENCE HOLDS, and I re-measured it: the string "London" does not appear
    anywhere on Autism Ontario's West Region page.** Method: full first-party read plus a raw-body
    grep of `/region/west`. **There is no London chapter, no London office and no London-Middlesex
    structure.** Any carried text implying a London chapter is wrong today.
  - **⭐ A NAMED, STAFFED CONTACT — the finder had only the generic mailbox.** The West Region page
    publishes: **"Regional Program and Volunteer Coordinator — Lindsay Speare —
    lindsey.speare@autismontario.com — 1-800-472-7789 ext 474."** ⚠ Note the page's own
    inconsistency: the name is spelled *Lindsay* and the email is *lindsey.speare@* — **carry the
    email exactly as published**, and publish the general mailbox `west@autismontario.com` as the
    durable route, per the standing rule about not shipping a person as the contact.
  - **⭐ A FRENCH-LANGUAGE ROUTE the row does not have**, published on the same page: *"Pour les
    services en français, veuillez envoyer un courriel à **melanie@autismontario.com**"*, with the
    provincial line **1-800-472-7789 poste 240**. This pairs directly with L146 (TVCC's francophone
    autism consultant) as the second francophone autism door in this area.
  - **AN ADULT-SPECIFIC MAILBOX from the contact page: `adultsupports@autismontario.com`** — the
    18-plus transition is the hardest moment for this population and this is the published door for
    it. Also `info@autismontario.com` for general questions.
  - Head office: 1179 King Street West, Suite 004 (Toronto) — **not a London address; do not record
    a London address for this body.**
- **Catchment, per municipality:** **City of London family — YES, via West Region. Middlesex
  township family — YES, all eight, via West Region, on identical terms.** Area-uniform, because the
  region is provincial and the delivery is remote. **The thing to say is "you are in Autism
  Ontario's West Region", never "there is an Autism Ontario London chapter."**
- **Dated facts:** the finder noted `/news/london-events` renders **December 2020** content. That is
  a live-looking page with four-year-old material — **flag it so no one quotes an event from it.**

---

### L085 DeafBlind Ontario Services — supported living homes in London
- **VERDICT:** SHIP-WITH-CORRECTION
  ⚠ **Register-row defect: the extractor mis-joined this candidate to the heading "Independent
  confirmation of another agent's trap" from `06_snowball.md`.** That heading is about
  `forwardhouse.ca` being the wrong organisation for Forward House of London — an unrelated finding.
  **The candidate this row actually describes is DeafBlind Ontario Services** (`06_snowball.md`
  lines 479–500 and 558–575). Verified against the correct block. **Name the row accordingly.**
- **Six tests:**
  1. *Entity* — DeafBlind Ontario Services, a provincial charity, own domain; corroborated
     independently by CSCN's `/resources` "Regional" block (CSCN being the MCCSS-funded DSO/Passport
     agency). Two backends. PASS.
  2. *URLs* — `/deafblind-service-locations/` 200/82,599 B · `/services-for-individuals/deafblind-supported-living-homes/`
     200/83,334 B · `/apply-for-service/` 200/103,389 B · **`/contact-us/` 200/69,639 B, which the
     finder did not load and which was his stated gap.** PASS.
  3. *Catchment* — the provider's own complete province-wide enumeration, re-read today:
     **"Supported Living Homes: … Kitchener · London (3) · Oshawa …"** and **"Community Services:
     … Kitchener · Lakeshore · Newmarket · Ottawa (3) …"** — **London appears in the first list and
     NOT in the second.** Confirmed. PASS.
  4. *In-population* — *"Are deafblind, **as well as those living with a developmental disability
     who are Deaf, hard of hearing, or use non-traditional forms of communication**."* Wider than
     the organisation's name implies. PASS.
  5. *Contact* — **THE FINDER'S FAILING TEST IS NOW CLOSED. From `/contact-us/`: "T: (905) 853-2862
     · T: 1-855-340-DBOS (3267) · E: info@deafblindontario.com."** PASS.
  6. *Currency* — **"Copyright © 2026 DeafBlind Ontario Services"** on the live apply page, plus a
     working online application form. PASS — the finder's second stated gap is also closed.
- **What moved:**
  - **⭐⭐ THE ROUTE, AND IT IS TWO DIFFERENT DOORS DEPENDING ON WHICH HALF OF THE ELIGIBILITY YOU
    FALL UNDER. The row has neither.** Verbatim from `/apply-for-service/`:
    · *"People who are **deafblind** or their families who wish to apply for new or enhanced
    ministry-funded services must apply through the **Access Intervenor Services (AIS)**. AIS is a
    digital, single point of access for the Intervenor Services program in Ontario."*
    · *"People with a **developmental disability who are Deaf, hard of hearing or use
    non-traditional forms of communication** can apply for service through **Developmental Services
    Ontario (DSO)**. There are 9 DSO locations across Ontario."*
    **For this area the DSO door is DSO South West Region, which is run by CSCN — the same body as
    L165.** That is a direct interaction between two rows in this batch and should be authored as
    one.
  - **THE PRECISE NEGATIVE, and it is what makes the row honest:** London has **three supported
    living homes and NO community/outreach service**. So DeafBlind Ontario is an answer for a family
    considering a residential move and **not** an answer for a family looking for support at home.
    A row that says "DeafBlind Ontario serves London" without that distinction is misleading.
  - **NO MIDDLESEX COUNTY TOWN APPEARS IN EITHER LIST** — verified against the provider's own
    complete province-wide enumeration, which is the right grain for this absence.
  - Service definition confirmed: *"Supported living homes provide accessible, barrier-free,
    affordable housing and access to support services 24/7."*
  - The apply page carries a live enquiry form with fields for **Sensory Loss** (deafblind vs
    Deaf/hard of hearing/non-traditional communication) and **Service Areas** — so a family can
    self-initiate contact even though the funded route runs through AIS or DSO.
- **Catchment, per municipality:** **City of London family — YES, three supported living homes,
  residential only.** **Middlesex township family — NO location in any of the eight**, but the
  service is residential, so a county family would be moving to a London home; the honest answer is
  "the homes are in the City of London; you apply through DSO South West or AIS regardless of which
  municipality you live in." **The application route is area-uniform; the housing is not.**
- **Dated facts:** none dated. "© 2026" is a currency signal, not a commitment.

---

### L144 Accès Franco-Santé London (AFSL)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — a partnership hosted at the Carrefour communautaire francophone de London, funded by
     Ontario Health. Two backends: `francosante.ca` (its own site) and `ccflondon.ca` (the parent
     body's site, which links to it). PASS.
  2. *URLs* — `francosante.ca/` 200/34,590 B · `/services-sociaux` 200/868,335 B ·
     `/our-team` 200/690,303 B · sitemap 200/13,184 B · `ccflondon.ca/en/acces-franco-sante-london-2`
     200/31,881 B · `/vulnerable` 200/28,289 B. PASS.
  3. *Catchment* — **CONFIRMED VERBATIM, and this is the row's most important sentence.** From
     `/services-sociaux`, as a standalone line: ***"Nous desservons London et les comtés
     environnants."*** Plus the service page's *"la communauté francophone du **sud-ouest de
     l'Ontario**."* PASS.
  4. *In-population* — mental health and addictions (children, youth, young adults, adults),
     **chronic-disease self-management**, and *"Services et programmes destinés aux personnes âgées
     **et à leurs soignants**"* — i.e. caregivers are named. **The finder's honest reading is
     confirmed: this is NOT a developmental-disability service and the words *handicap* /
     *déficience* do not appear as a service category.** In scope as a francophone navigation
     door, not as a DD row. PASS with that limit.
  5. *Contact* — **920 Huron St, London ON N5Y 4K4 · (519) 670-1996**, confirmed on the live home
     page under *"Pour prendre un rendez-vous"* — the appointment line, label read. Mental-health
     support line published separately as **1-519-601-8055 / 1-844-360-8055** with the instruction
     *"Demandez des services en français."* PASS.
  6. *Currency* — a **new staffed service** announced on the live home page: *"Nouveau Service à
     AFSL — Navigateur de Santé Noire Francophone… pour la communauté noire francophone de London
     **et ses comtés environnants**"*, with a named post-holder on the team page. PASS.
- **What moved:**
  - **THE COUNTY-REACHING SENTENCE IS CONFIRMED TWICE, not once.** Besides
    *"Nous desservons London et les comtés environnants"*, the new Black-francophone-navigator
    announcement on the home page repeats the same reach: *"de London **et ses comtés
    environnants**."* Two independent statements on the same site. **A Strathroy-Caradoc or Lucan
    Biddulph francophone family is inside AFSL's own catchment even though O. Reg. 272/25 gives them
    no statutory right to French-language service.** That gap between the published catchment and
    the statutory designation is the finding and it should be carried explicitly.
  - **⚠ THE STALE PAGE IS WORSE THAN THE ROW SAYS, and I read it in full.** `/vulnerable` is
    reachable from the current navigation, carries no date, and its body is entirely COVID-era: a
    news item dated *"21 juillet 2020"*, a *"Télémarche"* starting *8 juin 2020*, COVID-19 economic
    response plans, and weekly senior Zoom meetings given at two different times on the same page
    (13h–17h in one place, 13h–15h in another). **Nothing on that page may be shipped.**
  - **⭐ BUT ONE THING ON THE STALE PAGE IS WORTH A PHONE CALL, and the row does not mention it:**
    *"**La navette**: Le CCFL a une navette à la disposition des francophones. Elle est disponible du
    lundi au vendredi, pour un rendez-vous médical ou pour faire les courses alimentaires… Appelez
    au **(519) 854-4130** pour réserver votre place."* **A francophone medical-and-grocery shuttle in
    London appears nowhere else in this sweep.** It sits on a four-year-stale page, so it goes to
    `notes/phone_ledger.md` as a lead to confirm, not to a row.
  - Named staff confirmed on `/our-team`, and the row's list is right. **Publish the office line
    (519-670-1996), not a person** — two of the four named people are employed by *other* agencies
    (CMHA Thames Valley, London InterCommunity Health Centre) and answer on those agencies' numbers.
  - The `@`/language note: nothing published on cost; it is an Ontario-Health-funded navigation
    point. **"Not published" is not "free" — say it is a funded public navigation service, and do
    not print a price.**
- **Catchment, per municipality:** **City of London family — YES. Middlesex township family — YES,
  all eight, on AFSL's own words** (*"London et les comtés environnants"*). ⚠ **But say it with the
  caveat that makes it honest:** AFSL will serve them; the *statutory* French-language-services
  designation does not cover the county, so a county family has no legal entitlement to French
  service from other bodies. This is one of the few rows where the service is wider than the law.
- **Dated facts:** the `/vulnerable` page's 2020 content — never quote it. The Black-francophone
  navigator is described as *"nouveau"*; phrase as *"AFSL has added a francophone Black health
  navigator"*, which stays true as the announcement ages.

---

### L205 Special Olympics Ontario — London community
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. *Entity* — Special Olympics Ontario / London community council. Corroborated by the national
     body's own registration portal (`portal.specialolympics.ca/ontario`) and by TVCC's published
     recreation list. PASS.
  2. *URLs* — `soolondon.com/` and `/sport-schedule` **serve no readable content over curl even with
     a full browser header set — the site is a Web.com/wzuk JS builder** and the HTML body carries
     only chrome. Rendered via `r.jina.ai`: both 200 with content. PASS with a method caveat.
  3. *Catchment* — "London community"; no geographic eligibility published. **WEAK.**
  4. *In-population* — *"our vision is that sport will open hearts and minds towards people with
     **intellectual disabilities**"* — first-party, on `/who-we-are`. PASS.
  5. *Contact* — ⚠ **FAILS FIRST-PARTY. There is no phone number, no email and no address anywhere
     on soolondon.com** — I read `/`, `/who-we-are` and `/sport-schedule`. The row's **519-455-3323
     comes from TVCC's recreation list, a third party.** Record it as secondary-sourced and put it
     in `notes/phone_ledger.md`. **The durable published route is the provincial one — see below.**
  6. *Currency* — **CORRECTED, see below.**
- **What moved:**
  - **⚠ A CURRENCY CORRECTION, and it points the wrong way.** The row's evidence is *"2025–2026 sport
    calendar posted; page published 2026-07-01."* **The `/sport-schedule` page as served today lists
    exactly two calendars: "2025-2026 Sport Calendar" (V4) and "2024-2025 Sport Calendar" (V5).
    There is no 2026-2027 calendar.** The Special Olympics sport year runs September to August, so
    **the most recent posted calendar covers a season that has just ended.** That is thinner evidence
    than the row implies — it shows the club was running last season, not that this season's
    programme is set.
  - **⭐ THE REGISTRATION ROUTE, which the row does not have.** The national portal at
    `portal.specialolympics.ca/ontario/athlete-registration` carries the actual intake: an **Athlete
    Intake Form** for new athletes, with *"Be ready to give contact information for **two** people who
    can help in an emergency"* and *"[Terms & Conditions] must be signed by the athlete's **legal
    guardian**."* And the rule that saves a returning family a wasted form: *"This form is for NEW
    athletes who have never participated with Special Olympics Ontario before. If you are a returning
    Special Olympics Ontario athlete, please contact your Community to re-register."*
  - The local site's own "Become an Athlete" route is a downloadable **Athlete Profile PDF**, which
    is consistent with the portal but older.
  - **Fees and ages remain unpublished at the London level** — the finder said so and I confirm it
    after reading the local site. **Do not print a fee and do not print an age range for the London
    club.** Phone items.
- **Catchment, per municipality:** **City of London family — YES. Middlesex township family — NOT
  STATED.** No geographic eligibility is published anywhere on the London club's site. Special
  Olympics organises by "Community", and a county family would be told which Community they belong
  to at registration. **The honest answer is: register provincially and ask which Community serves
  your municipality — do not assert that London's club covers the eight.**
- **Dated facts:** the 2025-2026 calendar — phrase as *"the club's most recently posted sport
  calendar covers the 2025-26 season"*, never as "this year's schedule".

---

### L169 CPRI — Dual Diagnosis Behaviour and Anxiety Clinic (DDBAC)
- **VERDICT:** SHIP-WITH-CORRECTION — **and the row is far too small for what is behind it.**
- **Six tests:**
  1. *Entity* — the Child and Parent Resource Institute, *"**directly operated by the Government of
     Ontario**"*. ⚠ **`cpri.ca` redirects to `ontario.ca` — so the first-party leg the finder listed
     as an "open leg" is a Government of Ontario page, and I closed it (200/106,852 B).** Two
     independent backends, one of them the province itself. PASS.
  2. *URLs* — `cpri.ca` → ontario.ca CPRI page 200 · southwesthealthline id **12654** 200/16,735 B.
     PASS.
  3. *Catchment* — **"Area Served: Ontario"** on the index record; the province's page confirms a
     provincial institute. **Author it as provincial-with-a-London-site**, per the finder. PASS.
  4. *In-population* — **CORRECTED, see below.** PASS as corrected.
  5. *Contact* — **much richer than the row.** 600 Sanatorium Road, London N6H 3W7 (at Oxford St W,
     **London Transit route #17**) · Tel **519-858-2774** · **Toll-free 1-877-494-2774** ·
     **TTY 519-858-0257** · Fax 519-858-3913 (clinical records) · **CPRI.Intake@ontario.ca** for
     intake and clinical services · CPRI.Educate@ontario.ca for general and education enquiries.
     Open Mon–Fri 8:30 a.m.–5:00 p.m.; **inpatient services 24 hours daily.** Wheelchair accessible.
     Labels read — Intake and Educate are different mailboxes for different jobs. PASS.
  6. *Currency* — **"Our last accreditation cycle was in **May 2025** and we have been **Accredited
     with Exemplary Standing**"** by Accreditation Canada — a dated first-party artifact, which the
     row lacked. Index record *"last completely updated on August 7, 2026."* PASS, strongly.
- **What moved:**
  - **AN ELIGIBILITY CORRECTION — both sides quoted.** The index record (the row's only source)
    says: *"Children 2-18 years with a **developmental disability** and mental health concerns."*
    **The province's own page says: *"Dual Diagnosis Behaviour & Anxiety Clinic — For children and
    youth age 2 up to age 18 who have an **intellectual disability** along with severe psychiatric
    concerns, behaviour problems or emotional disorders."*** **Intellectual disability is narrower
    than developmental disability**, and the province is the operator. Carry the province's wording.
  - **⚠⚠ CPRI EXPLICITLY DOES NOT DO CRISIS WORK, and nothing in the row says so:** *"All of our
    services are voluntary. Before providing services, we need informed consent… **We do not do risk
    assessments, emergency or crisis intervention or parent or custody assessments.**"* A family in
    crisis must go to Reach Out 24/7 (L042) or CSCN's urgent line (L165), not here. **This single
    sentence prevents the most likely misroute on this row.**
  - **THE ROUTE IS TWO-STEP AND THE ROW HAS HALF OF IT:** the row says *"Fill out outpatient referral
    form * must be signed by child's doctor."* The province adds the other half: ***"All inpatient
    referrals and some outpatient referrals must be made through the local Single Point Access
    agency."*** Four referral forms are published (Outpatient, Inpatient, Agency-to-Agency,
    Tertiary Medical).
  - **⭐ THE ROW CARRIES ONE CLINIC. CPRI RUNS TWELVE NAMED PROGRAMMES AT THIS LONDON SITE**, and
    several are squarely in population and nowhere else in this pool: **Inpatient Services** (to 18,
    complex developmental/mental-health/medical) · **ACES** attachment consultation · **The Brake
    Shop** (tic and disinhibition disorders — OCD, BFRB) · **DDBAC** · General Clinical Services ·
    **Homeshare** — *"For children and youth with **multiple disabilities who aren't able to remain
    with their own families**"* · **Home Visiting Program for Infants (HVPI)** — *"For children up to
    age 6 that have or are at risk of having a developmental delay in **London-Middlesex**, Oxford,
    Elgin, Huron and Perth counties"* · **Interdisciplinary Autism Services** · Mood & Anxiety
    Clinic · **Pratten 1 Complex Care** (medically fragile / technology-dependent, birth to 18) ·
    Sexual Behaviours Team · Tertiary Medical Consultation. **HVPI is the one to note hardest: it is
    the only CPRI programme with an explicit London-Middlesex catchment, and it is an early-years
    developmental-delay service the pool does not otherwise carry.**
  - **French is available:** the index record's Language Notes — *"French website * French
    interpretation available upon request"*; the province's page is bilingual.
- **Catchment, per municipality:** **City of London family — YES. Middlesex township family — YES,
  all eight** — Area Served is *Ontario*, so geography is not a gate for the clinic. ⚠ **The
  exception is HVPI**, whose catchment is stated as *"London-Middlesex, Oxford, Elgin, Huron and
  Perth"* — still covers all nine, but at county grain. **Never describe CPRI as "a London service":
  it is a provincial institute that happens to sit at 600 Sanatorium Road**, and a family from
  outside the area is equally eligible.
- **Dated facts:** *"last accreditation cycle was in May 2025 … Accredited with Exemplary Standing"*
  — phrase as *"accredited with Exemplary Standing at its most recent Accreditation Canada cycle in
  May 2025"*, which stays true as time passes.

---

### L138 §C15 Viamonde summer camp for students with special education needs
- **VERDICT:** REJECT **as a shippable row** — real, but not routable. Keep as a LEAD for a
  Viamonde-specific deep dive; re-check in spring 2027.
  **The evidence, not the impression:** it fails **two required tests outright**. Test 2 — the row
  carries **no typed URL at all**, and I searched the board's live site (`csviamonde.ca`,
  200/122,310 B) and found no camp page, no registration page and no mention of the camp. Test 5 —
  **no contact of any kind is published**. Its only evidence is a **past-tense sentence in an annual
  report** (*"un camp d'été **a été offert**… **a desservi 32 élèves**"*) about a programme that ran
  28 July – 15 August and served roughly six children per site. There is nothing a family can be
  sent to. Per the brief, `low` on a required item does not ship, and shipping this would produce a
  row whose only possible instruction is "ask your school" — which is not a finding.
  ⚠ **It is REAL and should not be re-chased as non-existent**: the source is a dated first-party
  board document and the camp demonstrably happened.
- **Six tests:**
  1. *Entity* — Conseil scolaire Viamonde, a French-language public school board. ⚠ **The brief's own
     example applies here and I re-measured it: `viamonde.ca` is NOT the board** (200, 6,956 bytes,
     a parked/for-sale shell). **The board is `csviamonde.ca`** — 200/122,310 B, title *"CS Viamonde
     | Écoles publiques francophones en Ontario."* PASS, with the domain corrected.
  2. *URLs* — **the row carries NO URL at all.** The evidence is a page of the board's *Plan annuel
     2026-2027* (p.84). I loaded the board's live site and **found no camp page, no registration
     page and no mention of the camp anywhere on it.** FAIL on a live typed URL.
  3. *Catchment* — the City of London is one of five named sites (Peel, London, Windsor, Niagara,
     Hamilton). PASS.
  4. *In-population* — *"élèves avec des besoins particuliers en éducation spécialisée"* — the
     population is the eligibility. PASS.
  5. *Contact* — **none published.** The route would be the child's Viamonde school. FAIL.
  6. *Currency* — **CORRECTED, see below.**
- **What moved:**
  - **⚠⚠ THE SOURCE IS PAST TENSE AND THE ROW READS AS PRESENT.** Verbatim: *"Du 28 juillet au 15
    août, un camp d'été **a été offert** aux élèves… Le camp **a eu lieu** sur 5 sites… et **a
    desservi** 32 élèves des 3e, 4e et 5e années de 12 écoles du Conseil."* This is an annual report
    of a camp that **ran**, not an offer a family can take up. **Per the dated-fact rule the row must
    read: "Viamonde ran a summer camp for students with special education needs from 28 July to 15
    August, at five sites including London; there is no published registration page and no
    forward-looking announcement."** Never "Viamonde offers a summer camp."
  - **THE SCALE IS TINY AND THE ROW DOES NOT SAY SO: 32 students in total, across FIVE sites, from
    12 schools.** That is roughly six children per site. A family told "there is a board summer camp
    in London" will badly over-estimate their chances.
  - **THE GATE, which the finder flagged and I endorse: it is open to Viamonde students only** — a
    French-public-school-family offer, not an open community camp. A family whose child is at a
    Thames Valley DSB or LDCSB school cannot use it.
  - Grades **3, 4 and 5** only — a narrow band, and the row has it right.
- **Catchment, per municipality:** **City of London family — YES, but only if the child attends a
  Conseil scolaire Viamonde school.** **Middlesex township family — YES on the same condition**,
  since the board's catchment is regional and the site is in London; but the child must be a
  Viamonde student and must get to London. **The gate here is school board, not municipality** —
  the same shape as Robarts (L135).
- **Dated facts:** *"Du 28 juillet au 15 août"* — **that window has closed for 2026 (today is
  2026-08-22).** Write it as a completed programme with no announced repeat.

---

### L028 Snow Angels (volunteer snow-clearing matching)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Municipality of Strathroy-Caradoc, on its own governmental domain plus its own
     hosted forms subdomain. PASS.
  2. *URLs* — news/announcement page 200/66,061 B · live registration form
     `form.strathroy-caradoc.ca/CS/Snow-Angels-Program` 200/23,265 B. ⚠ **I reproduced the finder's
     negative: `/Resident-Services-forms/Snow-Angels-Program` → 404 carrying 9,159 bytes.** PASS.
  3. *Catchment* — *"Residents must live within the Municipality of Strathroy-Caradoc to register as
     a recipient."* Confirmed verbatim on both pages. PASS.
  4. *In-population* — ⚠ **NO disability or senior wording, confirmed by full read of both pages.**
     The published test is functional need only — *"residents in need of assistance with snow
     clearing"*. **Need-based, disability-adjacent; do not write it up as a seniors-and-disability
     programme.** The finder's call is correct.
  5. *Contact* — **52 Frank Street, Strathroy ON N7G 2R4 · 519-245-1070 · fax 519-245-6353.** The
     row lacked the postal code and the fax. PASS.
  6. *Currency* — announcement **dated Oct 07, 2025**; the registration form is live and accepting
     submissions today. PASS with the dated caveat below.
- **What moved:**
  - **All three hedges are confirmed verbatim and they are the row's real content — keep every one:**
    *"we are unable to guarantee that you will receive assistance… at times, we do not have enough
    volunteers"* · *"Volunteers are generally students or work daytime hours. This results in snow
    often not being removed until the **evening hours**. The Municipality **will not be able to use
    their own snow removal resources as a substitute** within this program"* · *"Snow Angel
    volunteers are **not affiliated with the Municipality** … and are **not covered by the
    Municipality's liability insurance** or policies."*
  - **A small usability fact the row misses: ONE form serves both roles.** The live form carries a
    "Snow Angel Volunteer" selector alongside the recipient registration — so a family registering
    for help must pick the right option on a shared form.
  - **The commitment is per-snowfall, per-season:** *"We have requested that the Snow Angels remove
    snow from the essential pathways of their assigned resident(s) **each time it snows for the
    season**."* Registration is seasonal, not permanent.
- **Catchment, per municipality:** **City of London family — NO.** **Middlesex township family — YES
  for Strathroy-Caradoc ONLY; NO for Adelaide Metcalfe, Lucan Biddulph, Middlesex Centre, Newbury,
  North Middlesex, Southwest Middlesex and Thames Centre.** This is a single-municipality programme
  and the eligibility sentence is explicit.
- **Dated facts:** the announcement is **Oct 07, 2025**, and no 2026-27 seasonal posting had appeared
  as of 2026-08-22. Phrase as *"the municipality ran the programme in the 2025-26 winter and its
  registration form is live year-round; call 519-245-1070 to confirm the coming season"* — not as
  "the programme is open for this winter."

---

### L154 Golden Opportunity Assistance Dogs (GOADogs)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — a London assistance-dog organisation on its own domain. ⚠ **Charitable status still
     not confirmed by me** — I did not reach a CRA/registry record, and the finder did not either.
     **One backend for existence beyond the own site.** See "collapsed to one backend".
  2. *URLs* — `goadogs.ca/` 200/9,960 B (needed `--http1.1`) · `/html/events.html` 200/25,796 B ·
     `/html/contact.html` 200/26,405 B. ⚠⚠ **`goldenopportunity.ca` IS a parked lander and I
     confirmed it byte-for-byte: 114 bytes,
     `<script>window.onload=function(){window.location.href="/lander"}</script>` — the third parked
     London domain in this area, with jessicashouse.ca and swomfrc.ca. The working domain is
     `goadogs.ca`.** PASS.
  3. *Catchment* — *"placed with individuals with disabilities in **London and the immediate
     surrounding area**"*, with the referral offer for everyone else. PASS.
  4. *In-population* — *"facilitate independence for people with **physical disabilities**"*. ⚠ **And
     the Programs page narrows it further — see below.** PASS for physical disability only.
  5. *Contact* — **519-670-1809 · info@GOADogs.ca**, confirmed verbatim on `/html/contact.html`. **No
     street address is published anywhere.** PASS (phone/email only).
  6. *Currency* — **CORRECTED for the date, confirmed for the finding — see below.**
- **What moved:**
  - **⭐⭐ A METHOD CORRECTION THAT RECOVERED A WHOLE PAGE. The finder recorded `/html/programs.html`
    as an "honest 404 (475 bytes)". The real path is `/html/programs.HTM` — an UPPERCASE extension —
    and it returns 200/36,715 B.** The nav on every page links to it. **That was a false absence
    caused by a case-sensitive path guess, and it is worth logging as a method note: on hand-built
    static sites, try the uppercase extension before recording a 404.**
  - **WHAT THE PROGRAMS PAGE SAYS, none of which is in the row:**
    · **Placements** — *"Providing highly trained canine companions for individuals with **mobility
    impairments**."* ⚠ **Narrower than the mission sentence's "physical disabilities"** — quote the
    Placements wording when answering a placement question.
    · **Project F.I.T.** — *"Teaching youth 'at-risk' to train service dogs as a means of
    intervention and prevention."*
    · **Opportunity B.A.R.K.S.** — a summer youth internship programme.
    · **Mission Pawsible — marked "(Future Opportunity)"** — *"Enabling our local veterans with PTSD
    to find hope and healing by engaging them to train service dogs for fellow veterans with
    physical disabilities."* **It is announced, not running. Do not offer it to a veteran family.**
    · **Foster Homes** and **Volunteers** — community routes.
    · **Public Education presentations** to school and community groups, ⚠ *"(Honorarium requested
    with proceeds put towards a medical fund for our service dogs)"* — i.e. presentations are not
    free.
  - **The owner-training sentence is confirmed verbatim** on `/html/contact.html`, and the finder is
    right that it is the row's most valuable line: it is the only local route that does not require
    a closed provincial waitlist.
  - **The referral-out offer is confirmed verbatim** — *"For those who reside outside our immediate
    area, feel free to contact us and we will be happy to direct you to other organizations closer
    to you."* **Ship that, not a guess about Middlesex.**
  - **⚠ THE CURRENCY DATE HAS PASSED.** The row's evidence is *"Pawlooza - London - Saturday, August
    15, 2026… six days before this sweep."* **Today is 2026-08-22 — that event is now in the past.**
    The durable anchor is the other line on the same page: *"Upcoming Events **2026** … Pet First Aid
    Courses — **One Saturday class per month**"* — a recurring commitment, not a single date. **The
    inverted trap the finder identified stands and is real: every page footer reads "Copyright 2007",
    the site is NetObjects Fusion 8, and the newest "In the News" item is 2014 — yet the events page
    carries 2026 dates. A dead-looking site for a live organisation.**
  - **Cost is still not published anywhere**, including on the Programs page. **Do not ship a price
    and do not imply the dog is free.** Phone item.
- **Catchment, per municipality:** **City of London family — YES. Middlesex township family —
  UNRESOLVED BY THE SOURCE, and the source itself tells you what to do about it.** *"London and the
  immediate surrounding area"* is undefined. **Do not guess. Ship the organisation's own sentence:
  contact them, and if you are outside their area they will refer you onward.** That is a real,
  publishable answer for a Strathroy-Caradoc or North Middlesex family and is better than a yes/no
  we cannot evidence.
- **Dated facts:** Pawlooza 15 August 2026 — past; use the monthly Pet First Aid class instead.
  Mission Pawsible — *"a veterans' programme the organisation has announced but not launched."*

---

### L019 ★ Property Tax Assistance (Township of Adelaide Metcalfe)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Township of Adelaide Metcalfe, a lower-tier municipality on its own governmental
     domain; MPAC (a provincial corporation) is the second, governmental witness the page itself
     names. PASS.
  2. *URLs* — `/services/taxes-and-assessments` 200/16,533 B · `/services/accessibility`
     200/14,438 B. ⚠ **The finder's sitemap finding stands and matters: neither page is in the
     township's `sitemap.xml`. A sitemap-only sweep misses Adelaide Metcalfe's entire services
     tree**, and the tax-assistance text sits inside a collapsed `<details><summary>` element.
     PASS.
  3. *Catchment* — Township of Adelaide Metcalfe only. PASS.
  4. *In-population* — *"If you receive either the **Guaranteed Income Supplement** for seniors **or
     if you have a disability, and you receive support through the Ontario Disability Support
     Program**, you may be eligible for property tax assistance."* ODSP receipt is an explicit
     qualifying route. PASS.
  5. *Contact* — Township of Adelaide Metcalfe, **2340 Egremont Drive, Strathroy ON N7G 3H6** ·
     (519) 247-3687 · toll free (866) 525-8878 · fax (519) 247-3411. ⚠ **The office address is *in
     Strathroy* — do not file this township under Strathroy-Caradoc; it is a separate municipality.**
     PASS.
  6. *Currency* — the same page carries 2026 tax rates and rate tables back to 2020; the
     accessibility page links **Joint Accessibility Status Reports for both 2024 and 2025**. PASS.
- **What moved:**
  - **THE FINDER'S TWO CRITICISMS ARE BOTH CONFIRMED VERBATIM, and I endorse both.**
    (a) The page **omits any assessment threshold** and instead says only *"**additional eligibility
    requirements apply beyond the basic criteria listed above**."*
    (b) It routes the resident to **MPAC at 1-866-296-6722**, and MPAC is the *assessment*
    corporation, not the administrator of Municipal Act s.319 tax relief. The linked MPAC page is
    the **"Exemption for Seniors and Persons with a Disability"**, which is a *different legal
    instrument* — an Assessment Act exemption for the value of accessibility improvements.
    **The page appears to conflate two programmes, and a family should be told to ask the township
    office AND to look at the MPAC exemption separately.**
  - **⚠⚠ A CONTEXT FACT WITH TEETH, from the same page, that the row does not carry:**
    *"Properties were to be re-assessed in 2020, but due to the COVID-19 pandemic this has been
    delayed. **Property assessments will continue to be based on the fully phased-in January 1, 2016
    current values.**"* **Every assessment-value threshold in this area — including Ontario
    Renovates' $320,000 cap (L003) — is being applied against 2016 values.** That is decisive for
    whether a household qualifies and it is published nowhere in the pool.
  - **A SECOND, DIFFERENT TAX RELIEF ON THE SAME PAGE with a hard deadline:** s.357/358 refunds for
    fire, demolition, renovations preventing normal use, ceasing to be liable, or becoming exempt —
    *"you must complete and submit the Application for Tax Relief Form **no later than February 28 of
    the year following the taxation year** to which the application relates."*
  - **A 40% property-tax rebate for registered charities**, administered by the municipal office.
  - **The township's AODA commitments are parallel to Lucan Biddulph's (L020)** and the row does not
    connect them: personal assistive devices permitted; accessible formats on request; emergency
    plan in an accessible format; published Support Person, Service Animal, Maintenance and
    Temporary Service Disruption procedures; and the **Middlesex County & Local Municipal Partners
    Joint Multi-Year Accessibility Plan 2022-2027** — a county-wide instrument that binds all eight.
  - Tax certificates: **$60, or $85 rush (24-hour)** — a real cost a family selling a home meets.
- **Catchment, per municipality:** **City of London family — NO.** **Middlesex township family — YES
  for Adelaide Metcalfe ONLY.** ⚠ The row's finding is that Adelaide Metcalfe is the *second* of the
  eight found publishing a seniors-and-disability tax assistance line (Middlesex Centre is the
  other) — **so six of the eight publish nothing, and a family in those six must ask their own
  office.** Do not generalise this to "Middlesex County offers property tax assistance."
- **Dated facts:** the 2016 assessment base — phrase as *"assessments remain based on the fully
  phased-in January 1, 2016 values; the 2020 province-wide reassessment has not taken place."* The
  s.357/358 deadline is **February 28 of the following year**, an annually recurring date.

---

### L030 Thames Centre Playground Summer Camp
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Municipality of Thames Centre, own governmental domain. PASS.
  2. *URLs* — `/parks-recreation-and-community/playground-summer-camp/` 200/72,948 B, read in full.
     PASS.
  3. *Catchment* — *"This is a locally sponsored program, therefore all families registering must
     **live, work or go to school in Thames Centre**."* Confirmed verbatim. PASS.
  4. *In-population* — ⚠ **NO disability provision, AND NO REFUSAL — and I upgraded this to a
     measured absence. Method: full first-party page read plus a term grep for
     `special need|disabilit|accommodat|toilet|1:1|inclusion|support worker` → ZERO matches on the
     entire page.** Thames Centre publishes neither an accommodation offer nor an exclusion. **A
     family must ask.** This is "no programme keyed to disability", not "no help available".
  5. *Contact* — online registration; municipal office. Thin — the page gives no programme phone.
  6. *Currency* — the page carries the complete **2026** week-by-week schedule and a *"Download the
     2026 Playground Calendar"* link. PASS.
- **What moved:**
  - **⚠⚠ THE 2026 SEASON ENDED YESTERDAY. The published weeks are: Week 1 June 29–July 3 (short) ·
    Week 2 July 6–10 · Week 3 July 13–17 · Week 4 July 20–24 · Week 5 July 27–31 · Week 6 August 4–7
    (short) · Week 7 August 10–14 · **Week 8 August 17–21, 2026**.** Today is 2026-08-22. **A row
    that says "$225 per week, register by the Tuesday before" would today be describing a camp that
    finished.** Per the dated-fact rule the row must read: *"Thames Centre runs a summer Playground
    camp each year; the 2026 season ran 29 June to 21 August and the calendar is posted in spring."*
  - The registration deadline is confirmed **with the page's own worked example**: *"There will be
    NO last-minute registrations accepted; children must be registered for the upcoming week no
    later than the Tuesday before. For example, to register for Week: 1, this must be completed by
    **Tuesday, June 23 by 11:59pm**."*
  - **The free wraparound care is confirmed and it is genuinely the best fact on the row:** *"The
    program runs from 9:00am - 4:00pm, but we do offer **free before/after care from 7:30am -
    5:30pm**."* Ten hours of covered care with no extended-care fee.
  - **NO FEE SUBSIDY IS PUBLISHED** — confirmed by full page read. At $225/week that is a real
    barrier and the absence should be stated, not glossed.
  - Leaders in Training: 14–15 years old, **must be a resident of Thames Centre** (a narrower test
    than the camp's live/work/school test), applications available June 1.
- **Catchment, per municipality:** **City of London family — YES IF they work or go to school in
  Thames Centre, otherwise NO.** The live/work/school test is genuinely wider than residence and a
  London parent commuting to Dorchester qualifies. **Middlesex township family — YES for Thames
  Centre; NO for the other seven** unless they work or attend school there.
- **Dated facts:** the 2026 weeks above, all now past; and the Tuesday-before deadline, which is a
  recurring rule, not a date.

---

### L111 Discretionary Benefits (County of Middlesex)
- **VERDICT:** SHIP — **clean, and I am saying so explicitly because a clean pass is the surprising
  outcome in this wave.** Every field in the register row read true, verbatim, against the live
  source today. Nothing in the row needs changing. The items under "What moved" below are
  cross-row context and a confirmation of an absence, not corrections to this row.
- **Six tests:**
  1. *Entity* — County of Middlesex, Human Services Department — the CMSM for the eight lower-tier
     municipalities. Own governmental domain. PASS.
  2. *URLs* — `/departments/human-services/discretionary-benefits` 200/24,768 B, read in full.
     PASS.
  3. *Catchment* — **CONFIRMED VERBATIM, and it is the clearest county/city boundary statement in
     the whole batch:** *"Support may be available to: Ontario Works recipients; Ontario Disability
     Support Program (ODSP) recipients; and Low-income residents of Middlesex County. **Please note
     that residents of the City of London are not eligible for Middlesex County Discretionary
     Benefits.**"* PASS.
  4. *In-population* — **ODSP recipients named as a distinct eligible class**, alongside a
     non-social-assistance low-income stream. No age condition. PASS.
  5. *Contact* — *"Phone: **519-434-7321, select extension 2, then extension 4**"*, confirmed
     verbatim. Email renders as the Drupal `@email` placeholder; **I independently recovered it by
     ROT13-decoding the page's own `data-mail-to` attribute (`orarsvgf/ng/zvqqyrfrk/qbg/pn`) →
     `benefits@middlesex.ca`.** PASS.
  6. *Currency* — **no date on the page**, and its child page cites "Starting February 2023". WEAK,
     and see the staleness finding under L015. PASS thinly.
- **What moved:**
  - **THE ITEM LIST IS GENUINELY UNPUBLISHED and I confirm it by full page read.** The page carries
    no amounts and no list of covered items — only *"financial assistance for eligible
    **health-related and emergency needs that are not covered through other programs**."* **A row
    must not invent the list from other areas' discretionary-benefit rows.** The honest instruction
    to a family is: ask the Benefits Team what is covered, because Middlesex does not publish it.
    That is a phone item, not a gap to be filled by analogy.
  - **The City-exclusion sentence is the row's most valuable content and it is stated by the County
    itself** — this is one side of the two-body answer the London addendum says the pool carries only
    half of. **The other side (what the City of London offers a Londoner instead) is NOT on this
    page and is not in this batch; it must be authored alongside or the row misroutes a Londoner
    into a dead end.**
  - **A COMPANION PROGRAMME ON THE SAME AXIS, found on the County's own Community Supports directory
    (L015) and not on this page: the Homelessness Prevention Program (HPP)** — *"Problems with hydro
    bills? Do you have an eviction notice? … HPP may be available to OW and ODSP recipients as well
    as low-income residents of Middlesex County."* Same eligibility shape, different fund. ⚠ The
    directory gives **two different phone numbers for HPP on the same page** — (519) 434-7321 in one
    entry and 519-930-1012 in another. Carry the main County line.
- **Catchment, per municipality:** **City of London family — NO, explicitly excluded in the
  programme's own words.** **Middlesex township family — YES, all eight.** ⚠ **This is the row where
  the addendum's rule 3 bites hardest: never tell a Middlesex family they are "part of London", and
  never tell a London family this is theirs.** Pair with L106 (Community Navigator) and L015, which
  share exactly this boundary.
- **Dated facts:** none dated on the page; the "Starting February 2023" on the child page should be
  phrased as *"in place since February 2023"*, not as a start date still ahead.

---

### L044 Crest Support Services (+ Community Living, + Connections)
- **VERDICT:** SHIP-WITH-CORRECTION — ⚠ **and it is a DUPLICATE of L167 in this same batch.** Both
  describe Crest Support Services, reached by different modalities (L044 from the index, L167 from
  the DS-provider sweep). **Merge them into one row; do not author two.**
- **Six tests:**
  1. *Entity* — Crest Support Services, a developmental-services agency. Two backends: three
     southwesthealthline records (ids 12035 / 12036 / 12040 — 5-digit, healthline family) and the
     agency's own site (`crestsupportservices.com`). PASS.
  2. *URLs* — all three index records re-loaded 200 today; the agency's `/services`,
     `/accommodations-supports` and `/connections` pages all 200. PASS.
  3. *Catchment* — **PER-ARM, and the three records genuinely differ — see below.** PASS.
  4. *In-population* — *"Adults 18 years and older with a developmental disability and/or serious
     mental illness"*, confirmed on the org record **and** first-party: *"We support **adults** with
     a serious mental illness and / or developmental disability."* PASS.
  5. *Contact* — **13570 Elginfield Rd., Lucan ON N0M 2J0 · 519.227.6766 (Connections ext 231) ·
     info@crestsupportservices.ca** — all confirmed first-party today. PASS.
  6. *Currency* — records *"last completely updated"* **December 2, 2025** (org) and **December 9,
     2025** (both services); live first-party site. PASS.
- **What moved:**
  - **⚠ A GATE ON CONNECTIONS THE ROW LOSES.** The row quotes the eligibility as *"Adults 18 years
    and older with a developmental disability and/or serious mental illness."* **The Connections
    record (12040) says: *"Adults 18 years and older with a developmental disability and/or serious
    mental illness, **who are accessing agency services**."*** **Connections is open to existing
    Crest clients only, not to the public.** A family sent to the bake shop / lawn-care / woodworking
    day programme without first being a Crest client will be turned away.
  - **THE THREE ARMS HAVE THREE DIFFERENT CATCHMENTS — quote them separately:**
    · Organisation (12035): **"Lucan Biddulph and North Middlesex"**
    · Community Living / residential (12036): **"Ailsa Craig, Granton, Ilderton, and Lucan"** —
      ⚠ **Ilderton is in MIDDLESEX CENTRE, a third municipality the org-level record does not
      mention.** The residential arm reaches further than the agency's own catchment line.
    · Connections (12040): **"Lucan Biddulph and North Middlesex"**
  - **THE RESIDENTIAL ROUTE IS NOT THE AGENCY:** *"Call **Developmental Services Ontario South West
    Region at 1-855-437-6797**"* — i.e. **CSCN, the same body as L165.** Day/vocational (Connections)
    is *"Call or visit website"* at ext 231. **Two different doors for two different services in one
    agency**, and the row runs them together.
  - **FEES: "Varies per program" (org record).** **Not free.** Nothing published; phone item.
  - **A DOMAIN NUANCE that sharpens L167's rule.** The finder's rule is "NEVER store the `.ca`
    domain" because `crestsupportservices.ca` returns **HTTP 525** (a real Cloudflare SSL handshake
    failure, which I reproduced: 525/7,112 B). **But the agency's published EMAIL addresses are on
    the `.ca` domain — `info@crestsupportservices.ca` and `sheryl@crestsupportservices.ca`.** So:
    **never store `.ca` as a WEBSITE; the `.ca` IS the email domain.**
  - **First-party additions the index records do not carry:** *"For more than **40 years**, Crest
    Support Services has provided supports and services to individuals with a developmental and/or
    mental health disability"*; accommodation supports *"range from highly supervised environments
    to supported living arrangements"*; and a named service list including **Case Management**,
    person-centred life planning, employment and career support, and a **Summer Career Employment
    Experience**.
  - The finder's "dual-diagnosis-adjacent and rare" observation is confirmed on all three records
    and first-party. **An agency whose front door accepts "developmental disability AND/OR serious
    mental illness" is genuinely unusual and is exactly what a dual-diagnosis family needs.**
- **Catchment, per municipality:** **City of London family — NO** (no arm lists London). **Middlesex
  township family — Lucan Biddulph YES (all arms; Lucan and Granton named) · North Middlesex YES
  (Ailsa Craig named) · Middlesex Centre YES for the residential arm only (Ilderton named) · Adelaide
  Metcalfe, Newbury, Southwest Middlesex, Strathroy-Caradoc, Thames Centre — NO, not named by any
  arm.** ⚠ **Per-arm, not per-organisation** — the addendum's rule 2, measured a fourth time.
- **Dated facts:** none dated.

---

### L053 tykeTALK — TVCC Strathroy Satellite Site
- **VERDICT:** SHIP-THIN — **the SITE could not be confirmed as currently operating.**
- **Six tests:**
  1. *Entity* — tykeTALK is the Thames Valley Preschool Speech and Language Program, delivered by
     TVCC. **First-party confirmed today: `tyketalk.com` is live (200/34,163 B) and serves TVCC's
     own site chrome** — the programme is unambiguously real and TVCC-operated. PASS.
  2. *URLs* — ⚠ **The row's live record is GONE.** `familyinfo.ca/en/Services/Display/172662/…`
     → **404 (247 bytes — an honest 404, unusually)**. The record survives only in the Wayback
     snapshot the finder recovered (`web.archive.org/web/20250208072124id_/…/172662`, 200/2,223 B),
     which I re-loaded and read in full. **`tvcc.on.ca/our-locations` and `/locations` both 404, and
     the string "Strathroy" does not appear in TVCC's 272-URL sitemap.** FAIL on a live URL for the
     Strathroy site.
  3. *Catchment* — **PER-ARM.** The archived record's Area Served is **"Middlesex County"** — the
     eight, **not** the City of London, which is served from the London sites. But the live
     `tyketalk.com` describes the programme's reach as *"children in the **Thames Valley region**
     from birth to school-age."* **Site-level catchment ≠ programme-level catchment.** PASS as
     split.
  4. *In-population* — *"Children from birth to school entry"* with *"speech, language and
     **feeding/swallowing** assessment and therapy"*. PASS.
  5. *Contact* — from the archived record: 114 Albert St, Strathroy N7G 1V5 · 519-245-0999 · *"For
     new referrals: **519-663-0273**"* · toll-free 1-877-818-8255 · fax 519-245-9737. **All of it is
     archive-sourced and none of it is confirmed live.** THIN.
  6. *Currency* — ⚠ **CORRECTED, and this is the material finding — see below.** WEAK.
- **What moved:**
  - **⚠⚠ A CURRENCY CORRECTION. The archived record's own stamp reads "Last Updated: **Feb 2,
    2024**"** — not February 2025, which is only the date of the *snapshot* the finder retrieved.
    **The underlying record was last maintained in February 2024, and the live version of it has
    since been deleted.** That is two-and-a-half-year-old, archive-only evidence for a specific
    service location, and the row should not present it as current.
  - **I could not confirm the Strathroy satellite site still operates.** TVCC publishes no locations
    page I could reach, its sitemap contains no Strathroy reference, and the index record is gone.
    **This is my clearest "could not settle" in the batch.** Ship the programme; put the Strathroy
    address and the 519-245-0999 / 519-663-0273 numbers in `notes/phone_ledger.md` to be confirmed
    before any family is sent to 114 Albert St.
  - **⭐ A FRANCOPHONE FINDING THE ROW LOSES ENTIRELY**, from the archived record's Language Notes:
    *"**French speech-language pathologist** * French resources through the office and website *
    French link on website called '**petitsPARLEURS**' * Interpretation available upon request."*
    **A French-speaking SLP for preschoolers belongs beside L144 (AFSL) and L146 (TVCC's francophone
    autism consultant) as the third francophone door in this area.**
  - **Wheelchair accessible**; hours *"Administration: Mon-Fri 8am-5pm * TykeTalk sessions by
    appointment"*.
  - **The self-referral route is the row's best fact and it is confirmed:** *"referrals accepted from
    **families** or community professionals"*, and it is **the opposite of School Therapy Services
    (L067), where a parent cannot self-refer.** Carry both together or a parent will use the wrong
    door for the wrong age.
  - **Free, confirmed:** *"Free * services are covered by the Ministry of Children, Community and
    Social Services."*
- **Catchment, per municipality:** **City of London family — YES for the programme, NO for this
  site** (the archived record's Area Served for the Strathroy satellite is "Middlesex County"; London
  families are served from the London sites). **Middlesex township family — YES, all eight, at
  county grain** — this is a genuinely Middlesex-facing service point, which is exactly why it
  matters and exactly why its unconfirmed status is a problem.
- **Dated facts:** *"Last Updated: Feb 2, 2024"* — phrase any use as *"as last recorded in February
  2024; the index record has since been removed and the site has not been re-confirmed."*

---

### L120 CNIB Transit Pass
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — London Transit Commission, funded by a City of London Grant; evidenced in a City
     staff report to the Strategic Priorities and Policy Committee. Governmental. PASS.
  2. *URLs* — `pub-london.escribemeetings.com/filestream.ashx?DocumentId=123220` 200/441,511 B,
     34 pages, extracted with pypdf and read. ⚠ **`cnib.ca/en/programs-and-services/live/community-hubs/london`
     → 404 (45,711 bytes of chrome)** — the CNIB-side route the row calls "plausible" is **not** at
     that path, and I did not find it. PASS for the report, FAIL for the CNIB leg.
  3. *Catchment* — City of London only (LTC serves the City). PASS.
  4. *In-population* — *"fully subsidized transit access on a per-ride basis for individuals who are
     **visually impaired and registered with CNIB**"*; verification control *"Valid CNIB registrant"*.
     The disability IS the eligibility category. PASS.
  5. *Contact* — ⚠ **NOT ESTABLISHED.** The report gives no application counter, and the CNIB London
     hub page 404s. **The row's "CNIB Community Hub — London, 171 Queens Ave Suite 101,
     519-685-8420" remains index-sourced and unverified.** Phone item.
  6. *Currency* — the report is dated **April 21, 2026** and carries ridership through **2025**.
     PASS.
- **What moved:**
  - **The cost line is CONFIRMED verbatim from the report's own table: 100% subsidized · user fee
    "$10 per year (admin fee)" · City of London Grant $2.65 per ride · full fare $2.65 per ride.**
    And the report adds the reason: *"The $10 annual fee for the CNIB program serves an
    **administrative purpose rather than a cost-recovery purpose**."*
  - **THE PROGRAMME DATES FROM 1979** — the oldest of London's six subsidized transit programmes,
    and the only one gated on disability affiliation rather than age or income.
  - **SCALE, which the row does not have: 74,735 CNIB rides in 2025** (0.4% of subsidized ridership),
    costing the City **$198,048** — up 50% from $131,968 in 2022. Rides have been *"effectively
    stable since 2023."*
  - **⚠⚠ THE PROGRAMME IS UNDER REVIEW AND THE ROW DOES NOT SAY SO — and this is the fact with a
    future in it.** The same report recommends *"that Civic Administration report back with **options
    to redesign the program**"*, and observes that *"municipalities are moving toward **income-based
    eligibility** … rather than broadly applied across demographic groups"*, while noting that
    London's *"highest subsidies [are] applied to **affiliation-based (i.e., CNIB)** and age-based
    programs."* **Option 1 of the options list is status quo.** Per the dated-fact rule this must
    read: ***"the CNIB Transit Pass is running today at $10 a year; a City review completed in April
    2026 recommended that staff bring back options to redesign London's subsidized transit
    programmes, and no change has been approved."*** It must NOT read as "the pass is being cut."
  - The report also names the sibling programme a low-income disabled Londoner may qualify for
    instead or as well: the **Income Related Transit Program Pass** — *"a subsidized monthly transit
    pass for adults with income below the Low-Income Cut-Off (LICO)"*, 36% subsidized, $72 per pass
    to the user against a $112 full price, application-approval controlled.
  - ⚠ **Method note the finder made and I confirm: this document is invisible to eSCRIBE's own
    full-text search and was reachable only through the calendar API.** Worth logging.
- **Catchment, per municipality:** **City of London family — YES.** **Middlesex township family — NO,
  none of the eight** — LTC serves the City, and the county's inter-community service is **Middlesex
  County Connect**, which is a different fare structure entirely (see L015: **$5 one way, and
  *"Children 5 and under, **support persons**, and veterans can ride free of charge"***). **Never
  offer the CNIB pass to a county family; offer them County Connect's free support-person fare
  instead.**
- **Dated facts:** the April 2026 review — phrase as above, in both windows. The $10 fee and $2.65
  fare are 2026 figures.

---

### L020 Support-person admission-fee waiver + accessibility commitments (Lucan Biddulph)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Township of Lucan Biddulph, own governmental domain; the county-wide Joint
     Accessibility Plan is the second governmental witness. PASS.
  2. *URLs* — `/municipal-services/accessibility` 200/16,435 B and the township home 200/87,658 B,
     both read. PASS.
  3. *Catchment* — *"in **all municipally-owned and operated public facilities**"* in Lucan Biddulph.
     PASS.
  4. *In-population* — people with disabilities, all ages, explicitly. PASS.
  5. *Contact* — ⚠ **the row has NO phone. The page publishes one: *"For Questions Contact the
     Township Office at: **519-227-4491**"*** (email renders as the `@email` placeholder). PASS.
  6. *Currency* — the page links the **2025 Middlesex County Joint Accessibility Annual Report** and
     the **2022-2027 Joint Multi-Year Plan**, plus compliance reports for 2019 and 2021; the township
     home page carries a "2025 Year in Review". PASS.
- **What moved:**
  - **⚠⚠ THE ROW CARRIES ONLY THE FAVOURABLE HALF OF THE SUPPORT-PERSON CLAUSE. The other half,
    verbatim:** *"**The municipality reserves the right to REQUEST a person with a disability to be
    accompanied by a support person** when on the premises, but only if, after consulting with the
    person with a disability and consider[ing] the available evidence, the municipality determines
    that: A support person is necessary to protect the health or safety of the person with a
    disability or the health or safety or others on the premises; **and** There is no other
    reasonable way to protect the health or safety…"* **A family can be told they must bring a
    support person.** The fee waiver and the requirement are two sides of one clause and shipping
    only the first is a real distortion.
  - **A FEE CAVEAT ON ACCESSIBLE FORMATS the row misses:** alternate formats are provided *"upon
    request, in a timely manner and **at a cost that is no more than the cost charged for the
    original format**"* — i.e. not necessarily free, just not marked up.
  - The rest of the row is confirmed verbatim: admission fees waived for support persons; service
    animals permitted unless excluded by law; personal assistive devices permitted with an
    obligation to *"work with the individual to determine an alternate means"* if the device is not
    enough; an explanation plus a **summary in an accessible format** where an alternate format is
    not practicable; emergency information in an accessible format on request; a published feedback
    form.
  - **The concrete example holds:** a disabled child or adult attending public swim, skating or a
    rental at the **Lucan Biddulph Community Memorial Centre** does not pay a second admission for
    their support person.
  - **PROCUREMENT commitment, not in the row:** *"The municipality will incorporate accessibility
    design, criteria and features when purchasing or acquiring goods, services or facilities, except
    where it is not practicable to do so."*
- **Catchment, per municipality:** **City of London family — NO** for this policy (London has its
  own). **Middlesex township family — YES for Lucan Biddulph.** ⚠ **BUT: the same commitments are
  published, in near-identical wording, by Adelaide Metcalfe (L019) and North Middlesex, and all
  eight are bound by the Middlesex County & Local Municipal Partners Joint Multi-Year Accessibility
  Plan 2022-2027.** The honest answer for the other seven is *"your municipality is a partner in the
  county-wide joint accessibility plan and publishes the same AODA commitments; check your own
  township's accessibility page for the admission-fee waiver."* **Do not assert the fee waiver
  exists in a municipality whose page you have not read.**
- **Dated facts:** the 2022-2027 plan is mid-term — phrase as *"the current county-wide plan runs to
  2027"*, and the 2025 Annual Report as *"the most recent annual report"*.

---

### L050 Hutton House — Day Break
- **VERDICT:** SHIP-WITH-CORRECTION — **and the corrections change what a family is told about
  money, waiting and transport.**
- **Six tests:**
  1. *Entity* — Hutton House, a registered charity. ⚠ **The register row cites the index record; I
     went to the first-party page and it publishes the registry number: "Hutton House Registered
     Charitable **#108071861RR0001**."** That is a CRA-registry-grade second witness. PASS.
  2. *URLs* — **`huttonhouse.com/respite` 200/1,206,557 B, read in full — the first-party leg the
     row did not have.** ⚠ The row carries no URL. PASS as corrected.
  3. *Catchment* — *"Reside in **London or Middlesex County**"*, first-party. PASS.
  4. *In-population* — **CORRECTED AND NARROWED, see below.**
  5. *Contact* — **CORRECTED, see below.**
  6. *Currency* — live first-party page carrying an active waitlist notice and an Ontario Health
     atHome funding reference (the current name, not the superseded HCCSS). PASS.
- **What moved:** four corrections, and three of them are the kind a family acts on.
  - **⚠⚠ "FREE" IS WRONG. Both sides quoted.** The row says *"**Free for up to 20 hours per week** *
    additional hours may be available for a fee."* **The first-party page says: *"Individuals can
    attend Day Break up to 20 hours of **funding** per week **through Ontario Health @Home**.
    Additional hours may be available for a fee through Hutton House. Fee for service is offered if
    space is available."*** **It is not free — it is FUNDED, and the funding is allocated by Ontario
    Health atHome after an assessment.** A family told "free, call Hutton House" will hit a gate they
    did not know existed. The correct instruction is: **the hours come through Ontario Health atHome
    (519-473-2222), and Hutton House sells additional hours if space allows.**
  - **⚠ THERE IS A WAITLIST, stated plainly and absent from the row:** *"Please note that currently,
    the Day Break Program **has a wait list**."*
  - **⚠ TWO COSTS THE FAMILY CARRIES, and for a Middlesex family the second is decisive:**
    *"Individuals are responsible for their own **lunch** and **transportation to and from Hutton
    House**."* Day Break is at 140 Ann Street in downtown London; **LTC Specialized Transit (L031)
    does not serve the eight**, so a county family's transport is entirely their own problem.
  - **⚠ A CONTACT CORRECTION — both sides.** Row: *"**519-472-6381 ext 1301** · **daybreak@huttonhouse.com**."*
    Live first-party page: *"**519-472-6381 · hhservices@huttonhouse.com · 654 Wonderland Road
    North**"*, and the instruction *"contact our **Intake Specialist** below or fill out the contact
    form."* **Neither the ext 1301 nor the daybreak@ address appears on the live page.** Carry the
    published pair and note the two addresses: **the programme runs at 140 Ann Street; the
    organisation is at 654 Wonderland Road North.**
  - **⚠ THE ELIGIBILITY IS NARROWER FIRST-PARTY THAN IN THE INDEX RECORD — both sides.** Row (index):
    *"must required 24-hour care or support due to **physical, cognitive, or developmental**
    disability * must **no longer be eligible for educational support**."* First-party: *"Must live
    at home with your family or caregiver · Reside in London or Middlesex County · Require 24 hour
    care or support due to **physical or physical/cognitive/intellectual** disability · **Are not
    attending high school** · Are at least 18 years of age."* **The first-party wording requires a
    physical component** — a young adult with a developmental disability and no physical care needs
    may not qualify. And *"are not attending high school"* is the actual, checkable test.
  - **⭐ THE FACILITY DETAIL, absent from the row and genuinely decision-relevant:** *"Day Break has
    its own **wheelchair-accessible van**"* for outings; *"Two large accessible bathrooms · Open
    leisure areas · **Lifts and lift tracks throughout** · A computer lab · **Snoezelen room** · Spa
    room · Games and crafts area · Large, open kitchen · Community garden."* Programme runs **Monday
    to Friday, 9am to 4pm.** Objectives include OT/PT, massage, literacy, cooking and nutrition,
    personal care, laundry, personal safety, bowling and shopping.
  - The finder's framing is still right and worth keeping: **this is the "school ends and then what"
    answer, and it explicitly covers Middlesex.** The corrections make it usable rather than
    disappointing.
- **Catchment, per municipality:** **City of London family — YES. Middlesex township family — YES,
  all eight, first-party.** This is one of very few adult day programmes in the batch whose own
  eligibility names Middlesex County. ⚠ **But the answer is not the same in practice:** a county
  family must solve transport to 140 Ann Street themselves, and the funded hours come through
  Ontario Health atHome — **South West for seven of the eight, but Newbury sits in Erie St. Clair.**
  Do not state a home-care region for a Newbury family; route them to the postal-code router.
- **Dated facts:** the waitlist is a present condition, not a date — phrase as *"the programme
  maintains a waiting list; ask the Intake Specialist about current wait times."*

---

### L173 Dale Brain Injury Services — Group Services
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Dale Brain Injury Services, on its own domain (`daleservices.on.ca`, 200/251,315 B)
     and in the southwesthealthline record id **12042** (5-digit, healthline family). Two backends.
     PASS.
  2. *URLs* — record 200/64,470 B, re-loaded and read in full today; agency site live. PASS.
  3. *Catchment* — **Area Served: "London and area."** ⚠ Vague, and see below. PASS thinly.
  4. *In-population* — *"Adults 18 years and older with an acquired brain injury"* plus six
     must-meet conditions and a must-meet-at-least-one list. PASS.
  5. *Contact* — 345 Saskatoon St, London N5W 4R4 · 519-668-0023 ext 1126 (group services) ·
     Mon–Fri 10am–4pm · **Kim Hathaway, Manager of Group Services, ext 342, kimk@daleservices.on.ca**
     — published under the record's "Public Contacts" label. PASS.
  6. *Currency* — record *"last completely updated on **November 27, 2025**"* — **the row carries no
     date at all.** PASS.
- **What moved:**
  - **⚠⚠ THE ROUTE IS WRONG IN THE ROW'S OWN HEADING. Both sides quoted.** The finder's provenance
    heading reads *"Dale Brain Injury Services — Group Services (ABI, **self-referral accepted**)."*
    **The record's Application field says: *"**Accepts referrals from Ontario Health atHome care
    coordinators and hospitals**."*** **There is no self-referral statement on the record I loaded.**
    A family told they can self-refer, who then call and are asked for their Ontario Health atHome
    care coordinator, has been sent wrong. **Carry the published route and flag self-referral as a
    phone question.**
  - **THE "caregiver requires respite" CLAUSE IS REAL and I confirm it verbatim** as one of the
    three at-least-one qualifying routes, alongside *"potential to improve through the rehabilitation
    process"* and *"requires support to maintain or increase quality of life."* The finder is right
    that this is a clause families never find, and it should be quoted to a caregiver directly.
  - **THE PROGRAMMES ARE NAMED and the row does not name them:** the **Nigel and Rhonda Gilby Centre
    for New Tomorrows** — a London-based adult day programme for adults with an acquired brain
    injury — and a **Life After Stroke** specialised day programme. *"Variety of group services
    offered **five days a week with occasional evening and weekend activities**."*
  - **SERVICE DURATION, absent from the row and unusual:** *"services available on a **short-term,
    transitional, or life-long basis**."* A life-long option is rare and is exactly what a family
    planning past a caregiver's own capacity needs to hear.
  - **French is available:** Languages *"English * French"*, *"Interpretation available upon
    request."*
  - **Fees: "Set fees", amount not published.** Not free. Phone item.
  - ⚠ **Cross-row note: Dale's own Recreation Activities page publishes a stale extension for the
    Parkwood Fitness Centre (ext. 41192 against SJHC's first-party 42918 — see L088).** Dale's
    curated resource list is useful for discovery and unreliable for contact details.
- **Catchment, per municipality:** **City of London family — YES.** **Middlesex township family —
  NOT DETERMINED. "London and area" is not a catchment.** The referral route (Ontario Health atHome
  care coordinators) is region-wide, which suggests county reach, but nothing published says so.
  **Ask on 519-668-0023 ext 1126 — do not assert either way**, and note that a Strathroy-Caradoc
  family attending a five-day-a-week day programme at 345 Saskatoon St has an unsolved transport
  problem.
- **Dated facts:** none dated.

---

### L042 Reach Out 24/7
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Reach Out, a CMHA-branded regional crisis service. **THREE independent backends,
     which is the strongest corroboration in this batch:** its own site `reachout247.ca`
     (200/74,469 B), **CSCN's first-party crisis list (L165)**, and the **County of Middlesex's own
     Community Supports directory (L015)**. PASS.
  2. *URLs* — `reachout247.ca/` 200 and `/in-person-supports/` 200/57,032 B, both read;
     southwesthealthline id **10115** 200/50,951 B. PASS.
  3. *Catchment* — **CONFIRMED VERBATIM first-party:** *"Reach Out 24/7 is a free and confidential
     mental health and addiction support line for people living in **London, Middlesex, Oxford, and
     Elgin counties**."* PASS. ⚠ Note the County directory's entry is internally inconsistent —
     header *"Serves Elgin, Middlesex & London"*, body *"Elgin, Middlesex and Oxford and London"*.
     **The first-party four-county statement is the one to carry.**
  4. *In-population* — mental health and addiction support for anyone in the four counties,
     *"for themselves or someone they care about"* — **which explicitly covers a caregiver calling
     about someone else.** PASS.
  5. *Contact* — **Call 519-433-2023 / 1-866-933-2023 · TEXT 519-433-2023 · web chat**, all confirmed
     first-party, with a French banner (*"Vous avez besoin d'aide immédiatement? COMPOSEZ LE…"*).
     PASS.
  6. *Currency* — live site with a working web-chat entry point; index record *"last completely
     updated on **April 17, 2026**"*. PASS.
- **What moved:**
  - **⚠ THE ROW'S HEADLINE CLAIM — the rural-youth transport — HAS EXACTLY ONE BACKEND, and it is
    not the first-party one.** The claim, verbatim from southwesthealthline record 10115: *"…
    **transportation available for rural Middlesex youth to and from the Mental Health and Addictions
    Crisis Centre in London**."* **I read Reach Out's own home page and its `/in-person-supports/`
    page in full: neither mentions transport at all** (the in-person page offers *"Walk-in or Mobile
    Crisis Response"*). **The service has three backends; the transport fact has one.** Ship it with
    that stated — it is too valuable to drop and too thinly sourced to assert flatly. Phone item.
  - **THE SERVICE IS BROADER THAN "a phone line" and the row treats it as one:** phone, **text to the
    same number**, and **web chat**, all 24/7, plus *"In-Person Supports"* and *"Walk-in or Mobile
    Crisis Response"*, and a published *"Support by 9-8-8 Crisis Services"* linkage.
  - **THE POSITIONING SENTENCE, from the County's own directory and worth quoting to a family:**
    *"If you need mental health and addictions help, **Reach Out is the one service you should
    connect with**."* A service-system manager naming a single front door is a strong routing signal.
  - **French service is published first-party** — the banner and instructions appear in French with
    the same numbers.
  - **Free and confidential**, confirmed on all three backends.
- **Catchment, per municipality:** **City of London family — YES. Middlesex township family — YES,
  all eight** — the catchment is stated at county grain by three independent sources. **This is a
  genuinely area-uniform row and one of the few.** ⚠ The **transport** element, if real, is
  explicitly for **rural Middlesex youth** — i.e. it is a *county-only* sub-service inside an
  area-uniform line, and a London family should not be offered it.
- **Dated facts:** none dated.

---

### L115 Homeownership Down Payment Assistance Program
- **VERDICT:** SHIP-WITH-CORRECTION (as **routing knowledge**, not a disability row) — **and the
  row's URL and two of its numbers are wrong.**
- **Six tests:**
  1. *Entity* — City of London, Municipal Housing; *"a partnership between the Government of Canada,
     the Province of Ontario and the City of London through the **Ontario Priorities Housing
     Initiative**."* Governmental. PASS.
  2. *URLs* — ⚠⚠ **THE ROW'S PATH IS WRONG.** Its fragment
     `…/housing-and-homelessness/home-ownership-assistance-program` and my two other reconstructions
     **all 404** — and each 404 came back carrying **198,711 bytes of full site chrome** (a body is
     not a status, measured a third time in this batch). **The live path, found by enumerating links
     from another london.ca page, is
     `https://london.ca/living-london/homeownership-down-payment-assistance-program` — 200/216,770 B.**
     PASS as corrected.
  3. *Catchment* — *"purchasing affordable homes in **London or Middlesex County**"*, and *"Applicant
     must be a renter in London or Middlesex County."* PASS.
  4. *In-population* — ⚠ **NO disability or accessibility provision, confirmed by my own full page
     read.** Routing knowledge, per the inclusion rule. The finder's call is correct.
  5. *Contact* — **housingprograms@london.ca** · 519-661-2489 x 7831 · drop-off at City Hall, 300
     Dufferin Ave, **Path2Approval counter, 2nd floor, Mon–Fri 8:30–4:30** — with the verbatim
     caveat the row correctly carries: *"Path2Approval counter staff at City Hall are only accepting
     completed application packages and unable to assist with program inquires."* PASS.
  6. *Currency* — **"Last modified: Wednesday, July 22, 2026"**, plus a dated in-page change (below).
     PASS.
- **What moved:**
  - **⚠⚠ THE INCOME LIMITS IN THE ROW ARE BOTH WRONG. Both sides quoted.** Row: *"Maximum income
    limits are **$95,000 for a single person and $115,000 for a family**."* **Live page: *"Maximum
    gross household income limit is **$113,700**. Total household income includes the gross income of
    all household members aged 18 and over."*** **One figure, not two, and neither of the row's
    numbers is it.** (The $95,000 the row carries is the *Ontario Renovates* income limit — L003 —
    which suggests the two programmes' figures were crossed.)
  - **⚠ THE AMOUNT IS MISSING FROM THE ROW ENTIRELY:** *"an **interest-free forgivable loan over 20
    years, covering up to 5% of the home's purchase price, to a maximum of $25,000**."*
  - **⚠⚠ THE REPAYMENT TERMS, which turn this from a grant into a contingent debt:** *"If the
    applicant decides to sell the home or if in default, the principal **and 5% capital gains** (if
    applicable) must be repaid"* · *"If a purchaser **ceases to occupy** a home as a sole and primary
    residence within 20 years of the date of purchase, it is **deemed a sale**"* · *"**Money put into
    renovations made to the property cannot be deducted from the capital gains**"* · *"On the 20th
    anniversary, the loan is automatically forgiven if no event of default has taken place."* ⚠ **The
    "deemed a sale" clause matters enormously for this population: a disabled owner who has to move
    into supportive housing or long-term care within 20 years triggers repayment.** There is a
    capital-loss waiver, but only on an arm's-length sale at an independently appraised fair market
    value.
  - **A DATED CHANGE ALREADY IN FORCE:** *"**NEW! Effective April 5, 2026** - Require **2025** Notice
    of Assessment (NOA) from the Canada Revenue Agency (CRA)."*
  - **OTHER GATES the row lacks:** applicant may not own or part-own any residential property
    (including a cottage) **and may not be in a spousal relationship with someone who does** · must
    be a renter *"with a rental agreement for a self-contained unit with a property owner who is
    **not a relative**"* · must agree not to lease the home or any room in it and to occupy it for
    the loan term · **mortgage insurance is required** · the purchaser covers legal, closing,
    registration and inspection costs · the home *"must be modest in size, relative to community
    norms"* · a home inspection is required for resale homes **at the homeowner's expense**, with the
    report supplied after approval but before funding.
  - **NO DEADLINE, and a published decision time:** *"Applications will be accepted on a continuous
    basis until our funding is depleted"*; *"Applicants who submit complete applications can expect
    to receive an eligibility decision **within five business days**."*
  - **A practical trap:** *"Choosing a lawyer outside of London may result in delays in processing
    your cheque. Clients who choose an out-of-town lawyer are also responsible for arranging the
    pickup and delivery of their cheque to their lawyer."* **That falls on Middlesex families
    specifically**, who are the ones likeliest to use a Strathroy or Parkhill lawyer.
- **Catchment, per municipality:** **City of London family — YES. Middlesex township family — YES,
  all eight**, administered by the City for both, exactly like Ontario Renovates (L003). **Area
  uniform — but the out-of-town-lawyer clause is a county-specific friction and should be said.**
- **Dated facts:** *"Effective April 5, 2026 — require 2025 NOA"* — already in force; phrase as a
  current requirement. *"Last modified July 22, 2026."* Funding is first-come until depleted, so
  never state it as open indefinitely.

---

### L167 Crest Support Services (Lucan)
- **VERDICT:** SHIP-WITH-CORRECTION — ⚠ **DUPLICATE of L044. Merge; author one row.**
- **Six tests:**
  1. *Entity* — see L044. Two backends (healthline records + own site) plus CSCN's `/resources`
     agency list, which is where the finder found the correct domain. PASS.
  2. *URLs* — ⚠ **I reproduced the domain finding exactly: `https://crestsupportservices.ca/`
     returns **HTTP 525** (7,112 bytes) — a genuine Cloudflare SSL handshake failure, not a
     bot-block. The live site is `https://www.crestsupportservices.com/` — 200/574,553 B (needed
     `--http1.1`), and `/services` 200/600,865 B · `/connections` 200/569,792 B ·
     `/accommodations-supports` 200/565,053 B all load.** PASS.
  3. *Catchment* — the row says *"catchment not yet quoted"*; **it is now quoted, per arm, in L044.**
     PASS as completed.
  4. *In-population* — first-party, from the site footer: *"We support **adults** with a serious
     mental illness and / or developmental disability by providing quality services that foster
     personal growth and participation as full citizens in their communities."* PASS.
  5. *Contact* — **first-party now: `info@crestsupportservices.ca` · 519.227.6766 · 13570 Elginfield
     Rd., Lucan ON N0M 2J0.** Also named: **Sheryl Blair, Director of Finance and Administration,
     sheryl@crestsupportservices.ca** (donations only — read the label; not an intake contact).
     PASS.
  6. *Currency* — live first-party site with current pages; index records updated December 2025.
     PASS.
- **What moved:**
  - **THE OWN-SITE LEG THE FINDER FLAGGED AS PENDING IS NOW DONE, and it settles his MEDIUM.** The
    agency's own pages confirm eligibility, contact and service structure, and add: *"**For more than
    40 years**, Crest Support Services has provided supports and services to individuals with a
    developmental and/or mental health disability."*
  - **⚠ A SHARPENING OF THE FINDER'S DOMAIN RULE. He wrote "NEVER store the `.ca` domain." That is
    right for the WEBSITE and wrong for EMAIL: both published mailboxes — `info@crestsupportservices.ca`
    and `sheryl@crestsupportservices.ca` — are on the `.ca` domain.** Store `.com` as the website and
    `.ca` as the email domain, and say so, or the next agent will "fix" the email addresses.
  - **The service list, first-party:** person-centred life planning · recruitment and training of
    volunteers · **Summer Career Employment Experience** · community development and special
    projects · leisure and recreational activities · employment and career support · accommodation
    supports · **Case Management**. Accommodation supports *"range from highly supervised
    environments to supported living arrangements."*
  - **Connections runs three real businesses** as training/employment placements — a **bake shop**,
    **lawn care**, and a **woodworking shop**, with a "Bake Shop Menu" in the site's main navigation.
  - **See L044 for the two gates that matter: Connections is for existing clients only, and the
    residential route runs through DSO South West (1-855-437-6797), not through the agency.**
- **Catchment, per municipality:** as L044. **City of London — NO. Lucan Biddulph — YES · North
  Middlesex — YES · Middlesex Centre — YES (residential arm only, via Ilderton) · Adelaide Metcalfe,
  Newbury, Southwest Middlesex, Strathroy-Caradoc, Thames Centre — NOT NAMED.** The finder's framing
  is right and worth keeping: **this is the only developmental-services provider physically located
  in the eight outside Strathroy.**
- **Dated facts:** *"For more than 40 years"* — phrase as-is; it stays true.

---

### L015 County of Middlesex "Community Supports" directory
- **VERDICT:** SHIP-WITH-CORRECTION — **and the most important correction is that the directory
  itself is partly stale.**
- **Six tests:**
  1. *Entity* — County of Middlesex, Human Services. Own governmental domain. PASS.
  2. *URLs* — `middlesex.ca/humanservices/communitysupports` 200/33,110 B, content recovered from the
     rendered text, read in full. PASS.
  3. *Catchment* — the eight Middlesex municipalities; individual entries carry their own
     "Serves …" line, which is the useful grain. PASS.
  4. *In-population* — a general referral directory; in scope as **routing knowledge** and as the
     list a County worker reads from.
  5. *Contact* — County of Middlesex, Administration Offices, 399 Ridout Street North, London ON
     N6A 2P1 · Tel. 519-434-7321 · fax 519-434-0638. PASS.
  6. *Currency* — **CORRECTED: partly stale, see below.**
- **What moved:** I read the directory end to end, and it is both more valuable and less current
  than the row says.
  - **⚠⚠ IT CONTRADICTS THE COUNTY'S OWN ONTARIO RENOVATES PAGE. Both sides quoted.** The directory
    says: *"**The 2025 Ontario Renovates Program has closed** - please check back in the spring for
    the 2026 application package."* The County's dedicated Ontario Renovates page (L003) says:
    *"**Now accepting applications for 2026!**"* **Two pages on the same governmental domain disagree,
    and a family reading the directory is told a live programme is closed.** The dedicated page is
    right. **This is the single most consequential defect in the directory.**
  - **A SECOND STALENESS MARKER:** the CVITP free-tax-clinic entry still lists *"**2022** Tax Notice
    of Assessment · **2023** Income Receipts · **2023** Rent Receipts · **2023** Final Municipal
    Property Tax Statement"* — a 2023-tax-year document list still published in August 2026.
  - **INTERNAL INCONSISTENCIES a verifier should know about before quoting from it:** Next Wave YOU
    is given at **32 Front St W** in one entry and **23 Front St W** in another, on the same page; the
    Homelessness Prevention Program carries **(519) 434-7321** in one entry and **519-930-1012** in
    another; and *"Reach Out Program - Coming Soon / Check back soon!"* is an unfilled placeholder.
  - **⭐ WHAT IT IS GENUINELY GOOD FOR, and this is what makes it worth carrying:** it is the only
    place in this sweep that states, in the County's own voice, **which bodies serve "Middlesex
    County" versus "London & Middlesex"** — a per-entry catchment field. Examples that settle other
    rows: **WRRC — "Serves Middlesex County"** (an independent governmental second witness for L130,
    which otherwise had only its own site) · **Anova — "Serves London & Middlesex"** (the London-side
    counterpart) · **Reach Out — "Serves Elgin, Middlesex & London"** (a third backend for L042) ·
    **Community Navigator — "Serves Middlesex County", 34B Frank St, Strathroy, 519-930-1012** (an
    address for L106 that its own page does not give) · **CMHA TVAMHS, 21 Richmond St, Strathroy,
    (519) 245-0120 — "Serves Middlesex County"** · **Victim Services Middlesex-London, (519) 661-5636
    — "Serves London & Middlesex"** · **NLSLM, (519) 438-2890 — "Serves London & Middlesex"**,
    confirming the ODSP/poverty-law clinic that CLS (L075) is NOT.
  - **⭐⭐ AND IT CARRIES THE COUNTY TRANSPORT ANSWER THAT THIS BATCH OTHERWISE LACKS — Middlesex
    County Connect**, verbatim: *"an inter-community public transit service that connects our local
    municipalities in Middlesex County to one another and to London, Woodstock, Ingersoll, St.
    Thomas, and Southwold. For only **$5 one-way** … **Children 5 and under, support persons, and
    veterans can ride free of charge. All our buses are wheelchair accessible with high floor ramp
    access, two (2) wheelchair spaces and equipped with a wheelchair lift.** Buses also have a front
    mounted bike rack." Routes: **Route 1 Lucan, Ilderton, Arva, London (weekdays only) · Route 2
    Woodstock, Ingersoll, Putnam, Dorchester, London (weekdays only) · Route 3 Dorchester, London,
    St. Thomas, Southwold (Monday to Saturday)**.* **This is the row that must be named every time
    LTC Specialized Transit (L031) or the CNIB pass (L120) is refused to a county family** — and its
    **free support-person fare** is a disability provision, not just a fare.
  - **INsite (Vanier)** — free, immediate, confidential counselling every **Thursday**, with named
    clinic sites in five of the eight: *"Dorchester - Dorchester Community Church · Glencoe - Quest
    Centre · Lucan - Lucan Public Library · Parkhill - Parkhill Public Library · Strathroy - Next
    Wave Youth Centre."*
- **Catchment, per municipality:** **City of London family — NO as the intended audience** (it is the
  County's list for County residents), **though many of its entries are marked "Serves London &
  Middlesex" and are usable by a Londoner.** **Middlesex township family — YES, all eight.** ⚠ The
  County's own offices are at 399 Ridout Street North **in London** — do not let the address make
  this a London service.
- **Dated facts:** the Ontario Renovates entry (*"the 2025 … has closed"*) and the CVITP document
  list (2022/2023) are both stale. **Never quote a dated fact out of this directory without checking
  the dedicated page behind it.**

---

### L024 Newbury Community Listings
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. *Entity* — the Village of Newbury, own governmental domain. PASS.
  2. *URLs* — `newbury.ca/community-listings` 200/633,412 B. ⚠ **Method correction: the row says the
     site is Wix/JS and "a direct scrape returns renderer JSON", requiring r.jina.ai. That is not
     so — with a full browser header set and `--http1.1`, the complete text ships in the HTML.** No
     proxy needed. PASS.
  3. *Catchment* — Village of Newbury (population **439**, published in the site header). PASS.
  4. *In-population* — ⚠ **NO disability-specific item on the page, and I confirm the absence by a
     full read of the entire directory.** The nearest is the transit entry. **This is "the village
     publishes no disability-keyed programme", NOT "no help available."**
  5. *Contact* — Village of Newbury, 22910 Hagerty Rd · 519-693-4941 · office@newbury.ca. PASS.
  6. *Currency* — live 2026 site; library hours current on the page. ⚠ **No dates on the individual
     listings — the finder's MEDIUM-on-currency call is right and I endorse it.** THIN.
- **What moved:**
  - **⭐ THE MOST USEFUL ENTRY IS THE ONE THE ROW DOES NOT MENTION — the Newbury Services Office:**
    *"**Assistance filling out money orders, cheques and applications. Provides applications for SIN,
    Birth & Death Certificates, Marriage Licenses, and Ontario Housing.**"* **A staffed counter in a
    village of 439 people that will help a resident complete an application is precisely the kind of
    thing a caregiver drowning in forms needs**, and it is the village's answer to the County's
    Community Navigator (L106). Commissioner of Oath services available for a fee.
  - **The transit entry, verbatim and thin:** *"**Four Counties Transit Bus** — Moderate fare
    transportation to and from the hospital for appointments or day programs."* **No phone, no
    operator, no schedule.** It corroborates the Four Counties transit find elsewhere in this pool
    but adds no operational detail. Phone item.
  - **W. Bayne Library** — *"Videos, FREE Internet as well as special programs for children, and
    **forms for talking books**."* ⚠ **"Forms for talking books" is a small accessibility service** —
    it is the CNIB/CELA route through a village library. Hours **Mondays 2pm–6pm, Thursdays
    3pm–7pm** — four hours a week each, and a family should know that before driving there.
  - Animal control routed to the **Humane Society London & Middlesex, 1-877-909-0519**; dog tags from
    the municipal office.
  - The whole directory is **eight entries**, three of which are a ball park, a by-law and a
    wastewater plant. **The row's framing — "in practice the whole of Newbury's published community
    resource list" — is confirmed and is the point: this is what the smallest municipality in the
    area publishes.**
  - ⚠ **THE ADDENDUM'S NEWBURY RULE APPLIES AND NOTHING ON THIS PAGE ADDRESSES IT.** Newbury's
    crosswalk carries **Erie St. Clair**, not South West, for home care. The village publishes
    nothing about home care. **No row may assert a home-care region for a Newbury family from this
    page; route them to the province's postal-code router.**
- **Catchment, per municipality:** **City of London family — NO.** **Middlesex township family — YES
  for Newbury ONLY.** ⚠ Newbury is the westernmost of the eight and its practical service
  orientation is toward Four Counties Health Services (Newbury) and Chatham-Kent/Erie St. Clair, not
  toward London. **Do not answer a Newbury question with a London answer.**
- **Dated facts:** none dated on the listings — which is itself the finding. Phone-verify before
  shipping any individual entry.

---

### L060 London Regional Employment Services (LRES)
- **VERDICT:** SHIP-WITH-CORRECTION — **and the row is a stub in front of two disability-keyed
  employment services that belong in Layer 1 in their own right.**
- **Six tests:**
  1. *Entity* — the City of London holding an Employment Ontario Service System Manager
     transfer-payment agreement; *"This Employment Ontario project is funded in part by the
     Government of Canada and the Government of Ontario."* Governmental, on `london.ca`. PASS.
  2. *URLs* — `london.ca/lresnetwork` 200/35,579 B · `/lresnetwork/service-providers/county-middlesex`
     200/36,663 B · the 2023 SSM designation news release 200/35,946 B. ⚠ **The finder's method
     finding is confirmed: with a browser User-Agent every `london.ca` path returned 200 first time —
     the "403 is transient, retry it" rule is refuted; it is UA gating.** PASS.
  3. *Catchment* — *"the London catchment area that includes the City of London, County of Middlesex,
     St. Thomas–County of Elgin, and County of Oxford"*, and on the live network page *"London,
     Oxford, Elgin, St. Thomas, and Middlesex."* PASS.
  4. *In-population* — the SSM itself is not disability-keyed, **but two of the four Middlesex
     providers it lists are.** See below.
  5. *Contact* — **355 Wellington Street, London ON · 519-661-2525 · LRES@LRESNetwork.ca.** ⚠ Note:
     **the same building as the City/County child-care service manager (L052, Suite 248).** PASS.
  6. *Currency* — *"Last modified: **Wednesday, April 01, 2026**"* on the Middlesex provider page.
     PASS.
- **What moved:**
  - **⭐⭐ TWO DISABILITY-KEYED EMPLOYMENT PROVIDERS SERVING MIDDLESEX, NAMED ON THE CITY'S OWN PAGE,
    AND NEITHER IS IN THE ROW:**
    · **Employment Solutions** — *"The team at Employment Solutions **help individuals with
    disabilities find work**, and help employers create opportunities. The team offers case
    management, job search programs, candidate development and coaching, and market research
    analysis… to promote client independence and community acceptance through proactive planning,
    job placement techniques, and education."*
    · **Leads Employment Services** — *"a not-for-profit employment and skills development agency.
    **Since 1986, LEADS has been providing specialized and customized services for people with
    disabilities and/or employment-related barriers throughout Southwestern Ontario.**"* Including
    post-employment supports, and employer-side *"training and accommodation recommendations."*
    **These are Layer 1 disability rows, not routing knowledge, and they are the employment answer
    for the eight municipalities.**
  - **PHYSICAL SERVICE POINTS IN THE COUNTY, named:** *"Community Employment Choices has locations at
    the **Parkhill Library**, in **Strathroy** and the **Glencoe Library**."* Three of the eight
    municipalities have a walk-in employment service point; the row implies none.
  - **Youth Opportunities Unlimited (YOU)** — *"Since 1982, YOU has helped lead youth in **London and
    Middlesex County**… basic needs and housing; access to physical, mental or dental health care; or
    education and employment supports."*
  - **⭐ THE COUNTY'S EIGHT MUNICIPALITIES ARE ENUMERATED VERBATIM on a City of London page** — *"The
    County of Middlesex encompasses the Township of Adelaide Metcalfe, Township of Lucan Biddulph,
    Municipality of Middlesex Centre, Municipality of Southwest Middlesex, Municipality of North
    Middlesex, Municipality of Strathroy-Caradoc, Municipality of Thames Centre, and the Village of
    Newbury."* **A clean, citable, first-party list of the eight — useful for the crosswalk.**
  - The SSM designation news release is dated **Thursday, March 9, 2023** — historical context, not
    currency evidence. The **April 1, 2026** page stamp is the currency anchor.
- **Catchment, per municipality:** **City of London family — YES** (there is a separate
  `/service-providers/city-london` page). **Middlesex township family — YES, all eight, and they have
  their own dedicated provider page**, which is a rare instance in this batch of the City publishing
  a county-specific answer rather than a merged one. ⚠ **The providers differ between the two pages
  — do not give a Middlesex family the City list.** The SSM designation is a fact about who holds
  it; the family walks into Employment Solutions, LEADS, Community Employment Choices or YOU, not
  into LRES.
- **Dated facts:** *"Last modified April 01, 2026"*; the 2023 designation — phrase as *"the City has
  been the Service System Manager for the London catchment area since 2023"*.

---

### L124 A CLOSURE — London CARES' House of Hope
- **VERDICT:** SHIP-WITH-CORRECTION — ⚠⚠ **THE ROW'S CENTRAL DATED FACT IS NOW WRONG. This is the
  most consequential correction in the batch.**
- **Six tests:**
  1. *Entity* — London Cares Homeless Response Services, a charity; House of Hope at 362 Dundas St.
     **Three backends: CBC News, CTV News, and London Cares' own site (`londoncares.ca`,
     200/110,607 B).** PASS.
  2. *URLs* — the CBC article the row cites is **403 to both WebFetch and `r.jina.ai` today**
     (r.jina.ai returned 403/6,199 B), so I went first-party instead:
     **`londoncares.ca/house-of-hope-worked/` 200/75,416 B (dated 2026-05-25)** and
     **`londoncares.ca/house-of-hope-the-next-stage/` 200/74,821 B (dated 2026-07-09)**. PASS as
     re-sourced.
  3. *Catchment* — City of London. PASS.
  4. *In-population* — highly supportive housing for people experiencing chronic homelessness with
     *"significant health and mental health challenges, high emergency system use, and profound
     vulnerability"*, with 24-hour wraparound supports. PASS.
  5. *Contact* — London Cares; Executive Director Chris Moss. PASS.
  6. *Currency* — **a first-party update dated 2026-07-09, two months newer than the CBC story the
     row is built on.** PASS.
- **What moved:**
  - **⚠⚠ THE CLOSURE HAS BEEN DEFERRED, AND THE ROW WOULD TELL A FAMILY IN AUGUST THAT A STILL-OPEN
    PROGRAMME IS SHUTTING IN NOVEMBER.** Both sides quoted.
    · **The row's source (London Cares, 2026-05-25):** *"Very sadly, House of Hope will close at the
    end of **November 2026** following unsuccessful efforts to secure ongoing funding. This closure
    affects **45 residents and 24 staff**."*
    · **The superseding first-party update (London Cares, 2026-07-09):** *"We have an update to share
    about House of Hope and a funding extension that will keep it open during the winter months. Our
    much-valued service will **continue our lease through the end of March 2027, with operations
    until January**. The funding extension, made possible through commitments from the **Health and
    Homelessness Fund for Change** and the **City of London**, provides valuable time for London
    Cares and its partners to complete individualized transition planning for every resident."*
  - **BOTH PAGES ARE STILL LIVE ON LONDON CARES' OWN SITE**, and the May page still says November.
    **A verifier or a freshness pass that loaded only the May page would re-confirm a superseded
    fact.** This is exactly the brief's "a carried agency's own live page can itself be the stale
    source" warning, measured live.
  - **THE PHRASING THAT SURVIVES BOTH WINDOWS:** *"House of Hope, London Cares' 45-unit highly
    supportive housing programme at 362 Dundas St, is closing. Provincial funding was declined in
    May 2026 and the original closing date was the end of November 2026. In July 2026 a funding
    extension from the Health and Homelessness Fund for Change and the City of London extended
    **operations to January 2027, with the lease held to the end of March 2027**, to allow
    individualised transition planning for every resident. London Cares states that **homes have not
    yet been identified for all residents**."*
  - ⚠ **Do NOT write "open through March 2027."** The first-party wording separates the two: **the
    lease** runs to end of March 2027; **operations** run until January. Secondary coverage blurs
    them.
  - **The honest sentence for a family, quoted:** *"Every resident at House of Hope has unique
    health, mental health, addiction and housing needs. **We do not yet have homes identified for
    all residents.** Moving people successfully into permanent housing requires careful planning…
    There is no one-size-fits-all solution."*
  - **Provenance of the funding, first-party:** *"the Health and Homelessness Fund for Change, which
    is held at **London Community Foundation** on behalf of the **anonymous donor family**"*, with
    original build funding from **London Health Sciences Centre**, the **City of London** and
    resident contributions.
- **Catchment, per municipality:** **City of London family — YES, this is a London programme at 362
  Dundas St.** **Middlesex township family — NO.** ⚠ **And the important thing for both is what
  happens next, not the address:** 45 people with the highest needs in the community are being
  transitioned, and the row's value to Layer 1 is as a **closure/transition fact**, not as a service
  a family can be referred into. Do not carry it as an available supportive-housing option.
- **Dated facts:** **three of them, all live.** Closure announced end-November 2026 (superseded) ·
  operations extended to **January 2027** · lease held to **end of March 2027**. **Any row must
  carry the July 2026 update or it is wrong today.**

---
