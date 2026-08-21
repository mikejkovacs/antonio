# Niagara — modality 04_provlocal — FINDINGS

**STATUS: COMPLETE.** Written early per the brief and re-saved throughout.
Agent model: **Opus**. Started 2026-08-21.

Modality: provincial/federal programme -> its LOCAL DELIVERY AGENT in Niagara.
"Administered centrally, no local agent" is a REAL ANSWER and is recorded as such.

---

# 1. ASSISTIVE DEVICES PROGRAM (ADP) — Niagara

## 1a. VENDORS — the open-data enumeration, complete

### Niagara ADP vendor registry (Ontario open data, March 2026)
- **What it is:** the province's own list of every ADP-registered vendor, by device class, with a City column — enumerated in full and filtered to Niagara's twelve municipalities.
- **Who runs it:** Ministry of Health (CKAN publisher shown as organisation **"Health"** on data.ontario.ca). Provincial programme, **vendors are private businesses and hospitals** — the ADP itself has no Niagara office.
- **Method — ENUMERATED, NOT GREPPED.** I pulled the CKAN API (`package_search?q=assistive+devices`, then `package_show` on each), downloaded **all 13 English CSVs**, and filtered **4,908 rows** locally by a municipality-alias map + postal-FSA cross-check. No place-name search was run against the registry.
- **Currency evidence — first-party and dated:** every one of the 13 packages carries CKAN field
  **`current_as_of: 2026-03-25`**, and every filename ends `_en_march_2026.csv`. That is a dated
  provincial artifact from five months before this pass. (Registry = STRONG for existence and
  catchment, WEAK for a given vendor still trading — see the caveat below.)
- **URLs:** `https://data.ontario.ca/api/3/action/package_search?q=assistive+devices` — LOADED-OK (JSON, `success:true`, count 12) · `package_show?id=<pkg>` × 9 — all LOADED-OK · all 13 CSV `download/` URLs — LOADED-OK (8 KB – 382 KB).
- **The 13 device-class files:** communication_aids · hearing_aids · hearing_implants · telecommunication_device · home_oxygen · respiratory_devices · mobility_devices · limb_prostheses_conventional · limb_prostheses_externally_powered · orthotic_devices · pressure_modification_devices (garments/pumps) · ocular_maxillofacial_devices (facial prosthetics) · visual_aids.
- **Confidence:** HIGH on the enumeration and the counts. MEDIUM on any individual vendor still trading (registry currency).
- **Already carried?** `grep -i` on `data/local_resources.csv` + `data/programs.csv` — **no ADP vendor rows for Niagara at all**; ADP is carried as a programme only.

### ⚠ THE PER-MUNICIPALITY PICTURE — this is the finding

**98 unique ADP vendor sites in Niagara, 175 registry rows.** Distribution (unique sites):

| municipality | vendor sites | device classes present |
|---|---|---|
| **St. Catharines** | **36** | 12 of 13 |
| Niagara Falls | 19 | 4 |
| Fort Erie | 8 | 3 |
| Welland | 7 | 4 |
| Grimsby | 6 | 4 |
| Niagara-on-the-Lake | 5 | 4 |
| Pelham | 5 | 3 |
| Port Colborne | 4 | 3 |
| Lincoln | 4 | 2 (hearing, vision only) |
| Thorold | 3 | 2 (hearing, vision only) |
| **West Lincoln** | **1** | 1 — a single hearing clinic in Smithville |
| **WAINFLEET** | **0** | **NONE — no ADP vendor of ANY device class** |

**⚠ WAINFLEET HAS ZERO ADP VENDORS IN ANY OF THE 13 DEVICE CLASSES.** West Lincoln has exactly
one (Smithville Hearing Clinic) and nothing else. Lincoln and Thorold have hearing and vision
only. In a twelve-municipality area this is a real, quantified statement about distance: a
Wainfleet family needs a wheelchair, a CPAP or a brace and there is no registered vendor in
their township at all — the nearest are in Welland or Port Colborne.

### ⚠ DEVICE CLASS × NIAGARA — where the whole REGION is empty

| device class | municipalities in Niagara with a vendor |
|---|---|
| hearing aids / FM systems | 11 of 12 (all but Wainfleet) |
| visual aids | 9 |
| mobility aids | 8 — **not** Lincoln, Thorold, Wainfleet, West Lincoln |
| hearing implants (cochlear speech processors) | 3 — St. Catharines, Welland, Virgil (NOTL) |
| respiratory equipment & supplies | 3 — St. Catharines, Niagara Falls, Fort Erie |
| garments, pumps & braces | 2 — St. Catharines, Grimsby |
| home oxygen therapy | **1 — St. Catharines only** |
| communication aids (AAC) | **1 — St. Catharines only** |
| custom orthotic braces | **1 — St. Catharines only** |
| limb prosthetics (conventional) | **1 — St. Catharines only** |
| limb prosthetics (myoelectric) | **1 — St. Catharines only** |
| facial prosthetics (ocular/maxillofacial) | **1 — St. Catharines only** |
| **teletypewriters / TTY for the deaf or speech-impaired** | **⚠ ZERO — NONE ANYWHERE IN NIAGARA** |

**⚠ THE TTY ABSENCE IS REGION-WIDE AND VERIFIED BY FULL ENUMERATION.** I read all 33 rows of
`telecommunication_device_vendors_en_march_2026.csv` for the whole province. Not one is in
Niagara. **The nearest is Canadian Hearing Services, Hamilton, L8P 4W3, 905-522-0755**; the next
are Brantford (N3T 2H2, 519-753-3162) and Hamilton Health Sciences (L8L 2X2). A Deaf or
speech-impaired Niagara resident seeking an ADP-funded TTY **must leave the region**. Grain: the
province's own complete vendor register for that device class, at 2026-03-25. Method: full
33-row enumeration of the register, not a place-name search.

### The named single-source vendors — the ones a family cannot substitute
These are the whole of Niagara's supply for their class. All four sit on one street:

- **PBO Niagara — 547 Glenridge Ave, St. Catharines · 905-688-2553.** The **ONLY** ADP vendor in
  Niagara for **conventional limb prosthetics, myoelectric limb prosthetics AND custom orthotic
  braces**, and also registered for garments/pumps. Three device classes with no alternative in
  the region.
- **Hotel Dieu Shaver Health and Rehabilitation Centre — 541 Glenridge Ave, St. Catharines,
  L2T 4C2 · 905-685-1381.** Registered for **communication aids (AAC)** and **hearing implants**.
  ⚠ **This is Niagara's rehabilitation hospital and it was not on my task list — it surfaced only
  out of the ADP registry.** See its own block below.
- **Niagara Prosthodontics — 421 St. Paul St., St. Catharines · 905-688-5200.** The only
  **facial/ocular prosthetics** vendor in Niagara.
- **Home oxygen — three, all St. Catharines:** Medigas (305 Niagara St., 905-641-5272), ProResp
  (235 Martindale Rd., 905-641-9838), VitalAire (282 Linwell Rd., 905-563-1338).

### ⚠ THE REGISTRY CARRIES NIAGARA CHILDREN'S CENTRE UNDER ITS FORMER NAME
`communication_aids_vendors_en_march_2026.csv` lists, verbatim:
> `Niagara Peninsula Childrens Centre,Communication Aids,"567 Glenridge Ave.",St Catharines,L2T4C2,905-688-3550`

**567 Glenridge Avenue and 905-688-3550 are exactly the address and reception line of Niagara
Children's Centre.** So (a) the CTC **is an ADP-registered communication-aids (AAC) site** — a
funding-relevant fact its own site does not lead with, and (b) **the province's live 2026 open
data still publishes the Centre's OLD name, "Niagara Peninsula Children's Centre."** A family
searching the ADP list for "Niagara Children's Centre" will not find it. Carry the alias.

### ⚠ TWO DATA-QUALITY DEFECTS IN THE PROVINCIAL REGISTRY (found by the FSA cross-check)
Both would silently corrupt any City-only filter, in opposite directions:
1. **`Special Needs Computer Solutions Inc.`, "unit 2B, 300 Welland Ave", City = `St Catharines`,
   Postal Code = `L7R7L9`** (communication aids and visual aids, 4 rows). **L7R is BURLINGTON.**
   City and postal code disagree; I could not settle which is right from the registry alone, so
   it is **excluded from the Niagara counts and flagged** rather than silently counted.
2. **`Breathing Solutions`, "unit 208, 300 King St W", City = `Oshawa`, Postal Code = `L2J2K1`**
   (respiratory, 5 rows). **L2J is NIAGARA FALLS**, and "300 King St W" with a 416 phone reads as
   Toronto/Oshawa. Excluded from the Niagara counts and flagged.
Also `Hall & Associates Ocularists`, 208 Orkney Rd., City = `Hamilton`, `L0R1T0` — L0R straddles
Niagara and Hamilton; Orkney Rd is Stoney Creek/Hamilton, so correctly excluded.
**Lesson for the other areas: a City-column filter alone under-counts (L0R towns — Beamsville,
Smithville — read as "not Niagara" to an FSA-only filter) and over-counts (the two rows above).
Both filters are needed and their disagreements must be read, not averaged.**

## 1b. ADP AUTHORIZERS in Niagara — who can PRESCRIBE, by device class
ADP pays only on an authorization by a **registered ADP authorizer** (profession varies by class).
The vendor registry above answers "who sells it"; this answers "who can sign for it". Sources are
the clinics' own pages (below); the class-to-profession mapping is ADP's.

| device class | Niagara authorizer | evidence |
|---|---|---|
| **communication aids (AAC)** — children | **Niagara Children's Centre AAC Clinic**, 567 Glenridge Ave | NCC `/augmentative-and-alternative-communication`, and NCC is an ADP-registered communication-aids site in the March 2026 registry |
| **communication aids (AAC)** — adults | **Hotel Dieu Shaver Health and Rehabilitation Centre**, 541 Glenridge Ave | ADP registry, March 2026 |
| **seating & mobility** — children | **Niagara Children's Centre Seating and Mobility Clinic** | NCC `/seating-mobility`, named on NCC's own referrals page as an intake option |
| **hearing** | 11 of 12 municipalities have an audiology/hearing vendor; most dispense and authorize | ADP hearing_aids registry |
| **limb prosthetics / custom orthotic braces** | **PBO Niagara**, 547 Glenridge Ave, 905-688-2553 — the only Niagara vendor in all three classes | ADP registry |
| **teletypewriters (TTY)** | **NONE IN NIAGARA** — nearest Canadian Hearing Services **Hamilton** 905-522-0755 | full 33-row enumeration of the provincial TTY vendor file |
- **The Glenridge Avenue rehab cluster is the practical answer for the hard device classes:**
  541 (Hotel Dieu Shaver, adult rehab hospital) · 547 (PBO Niagara, prosthetics/orthotics) ·
  567 (Niagara Children's Centre) — three doors on one street in St. Catharines.
- **Confidence:** HIGH that these are ADP-registered sites (provincial registry). MEDIUM on the
  precise authorizer-vs-vendor role for each — ADP registration and ADP authorizer status are
  different designations and I did not find a public Niagara authorizer roster. **Flagged as
  unsettled rather than asserted.**

---

# 2. NIAGARA CHILDREN'S CENTRE — the biggest structural find in this modality

**⚠ NCC IS NOT JUST THE CTC. It is the LOCAL DELIVERY AGENT for at least SIX separate provincial
programmes.** Every one of these is a provincial/federal programme this project already carries,
whose Niagara delivery agent was previously unknown to us. Sourced first-party from the Centre's
own programme pages, all HTTP 200, all read 2026-08-21.

### Niagara Children's Centre (the body)
- **What it is:** Niagara's children's treatment centre — the single multi-disciplinary rehab and
  development service for children 0–21 in the region, and the local agent for six provincial programmes.
- **Who runs it:** independent registered charity (**Charitable Registration # 12342 8799 RR0001**,
  published in its own site footer), MCCSS/Ministry-funded. Provincial-delivered-locally.
- **Which municipalities:** all twelve.
- **Catchment, in its own words** (`/referrals`, 200): *"The child/youth is a resident of the
  **Regional Municipality of Niagara**. Programs/services are available from birth to age 21,
  depending on the specific program"*; and *"The child/youth must have a suspected or diagnosed
  physical, developmental and/or communication delay or disability."*
- **⚠ SITES: ONE. There is no satellite.** `/hoursofoperationslocation` (200) publishes a single
  address and calls it *"Headquarters (Glenridge Facility)"*. I enumerated the **full 108-URL
  sitemap** and every programme page's own Location block repeats **567 Glenridge Avenue** and
  nothing else. **A Fort Erie or Wainfleet family travels to St. Catharines for all of it** —
  40–50 km each way, in a region where seven of twelve municipalities have no in-town specialized
  transit. Grain: the Centre's own site, complete sitemap enumeration, 2026-08-21. Method: sitemap
  + per-page Location block, not a search.
- **Contact:** 567 Glenridge Avenue, St. Catharines, ON **L2T 4C2** · Reception **905-688-3550** ·
  Toll-free **1-800-896-5496** · General fax 905-688-1055 · **Referrals (Intake) fax 905-688-9181**
  · info@niagarachildrenscentre.com. **Hours: Mon–Thu 8am–8pm, Fri 8am–5pm** (evening hours to 8pm
  four nights a week is a real caregiver affordance and is published).
- **⚠ THE INTAKE NUMBER IS NOT THE RECEPTION NUMBER.** Every intake route on the site is
  **905-688-1890 ext. 110** (Intake Coordinators), not 905-688-3550. Publishing reception as the
  way in would send a family to the wrong desk.
  - ext. **110** — Intake Coordinators: SmartStart Hub, ICDP, social work, general service requests
  - ext. **121** — SSAH (`SSAH@niagarachildrenscentre.com`)
  - ext. **231** — School Authority secretary · ext. **232** — School Authority admission/transition
  - ⚠ **This corrects Phase A**, which recorded 905-688-1890 as the *School Authority's own line,
    "distinct from the Centre's reception."* It is not School-Authority-specific: **905-688-1890 is
    the Centre's second main line and carries clinical intake, SSAH and the school.** Both sides
    quoted — Phase A's claim above, and NCC `/infant-child-development`, `/smartstarthub`,
    `/social-work`, `/referrals` and `/SSAH`, all 200, all giving 905-688-1890 with a non-school extension.
- **Waitlist:** the Centre publishes **no wait times**. It publishes a role that owns them —
  `/parent-supports` (200): *"For questions relating to the waitlist of services, please contact
  [name], **Clinical Services Pathway Coordinator**."* Carry the role, not the name.
  Attendance rules that put a child BACK on the waitlist are published (`/appointments`, 200):
  *"Cancelled/missed initial assessment appointments will only be rescheduled twice before your
  child will be placed back on the waiting list (on the end of the list)"*; max 3 cancelled-with-
  notice reschedules per service plan; **only 1 "no-show" is rescheduled**, further no-shows
  *"are more likely to result in a discharge from Centre services."* **This is the operational
  layer a caregiver is never told and it can cost them their place.**
- **Currency evidence:** `/infant-child-development` announces *"Starting April 1, 2025!"* and
  `/smartstarthub` *"Referrals accepted as of February 18, 2025"* — dated, recent, first-party.
- **Already carried?** `grep -i 'niagara children' data/local_resources.csv data/programs.csv` →
  **NO MATCH. This is a NEW row.** ⚠ And note the aliasing trap below.
- **Confidence:** HIGH.

### ⚠ ALIAS TRAP — the province still calls it by its OLD NAME
Ontario's live **March 2026** ADP open data lists the AAC vendor at 567 Glenridge Ave as
**"Niagara Peninsula Childrens Centre"**, not Niagara Children's Centre. Same address, same phone
(905-688-3550). A family cross-referencing a government list will not find "Niagara Children's
Centre" on it. **Carry `Niagara Peninsula Children's Centre` as a former name.**

## The six provincial programmes NCC delivers for Niagara

### (i) Special Services at Home (SSAH) — Niagara's agency administrator
- **The provincial half:** approval and the funding amount are **MCCSS's**, not NCC's — verbatim:
  *"Approval decisions & the amount of funding are made by the Ministry of Children, Community and
  Social Services."* There is **no local SSAH approval office**; that is the real answer to "who
  processes SSAH for Niagara."
- **The local half, and it is substantial:** NCC is the **agency administrator** a Niagara family
  can name on the form. Verbatim: *"Agency-Administered Funding: Parents purchase the services and
  supports and submit expense claims to the agency for reimbursement. **Niagara Children's Centre
  offers this service to families of Centre clients.**"* And: *"For families who want Niagara
  Children's Centre to administer their funding: **Niagara Children's Centre must be selected on
  the application under Administration of funding**."*
- **⚠ The eligibility gate on the agency option:** *"families of Centre clients."* A Niagara family
  not already an NCC client appears to get self-administration by default. Worth confirming.
- **Self-administered route:** *"submit expense claims directly to the Ministry of Children,
  Community and Social Services **regional offices**"*, and *"Families contact their **Special
  Agreements Officer** from the Ministry."* — the Special Agreements Officer is the actual named
  provincial contact and we do not carry that role anywhere.
- **NCC also runs application-help clinics:** *"Niagara Children's Centre provides assistance for
  completing SSAH applications through **regular virtual or in-person workshops**."*
- **Hard operational deadlines, first-party and nowhere else in our data:** *"Invoices MUST be
  submitted **by the 10th of the month** for payment that month… If the 10th falls on a weekend,
  the invoices must be submitted by **8 p.m.**… The reimbursement/payment date is **5 business days
  after the 15th** of the month. **A separate invoice for EACH worker must be submitted.**"*
  Plus: **families pay up front** — *"The Ministry… and Niagara Children Centre will not pay on
  behalf of families"* — and an **EFT form plus a void cheque** must be returned before any
  reimbursement. Families may switch between self- and agency-administered **at any time**.
- **Eligibility as NCC states it:** resident of Ontario; ongoing functional limitations from a
  disability; support beyond normal family responsibility; lives at home or away from home but
  **not in a Ministry-funded residential setting**; **"There are no income requirements."** Under 18.
- **Contact:** SSAH@niagarachildrenscentre.com · **905-688-1890 ext. 121**
- **URL:** `https://www.niagarachildrenscentre.com/SSAH` — LOADED-OK (200, 97,027 bytes)
- **Confidence:** HIGH. **Already carried?** SSAH the programme is carried; **no Niagara administrator row.**

### (ii) Preschool Speech and Language Program — NCC IS THE LEAD AGENCY
- Verbatim (`/speech-language-therapy`, 200): *"**Niagara Children's Centre is the lead agency in
  Niagara for Ontario's Preschool Speech and Language Program.** The program provides assessment
  and intervention for children aged 0-4 with speech and language delays."*
- Ages **0–4**, precisely: referrals accepted *"for children from birth until **August 31st of the
  year the child turns 4**."* Parents/legal guardians may **self-refer** (no physician needed).
- **Confidence:** HIGH — a lead-agency designation stated in the agency's own words.

### (iii) Infant Hearing Program — NCC delivers language services; the LEAD AGENCY IS IN HAMILTON
- Verbatim (`/infant-hearing-program`, 200): *"The lead agency for the **Central South (Ontario)
  Infant Hearing Program** is **Affiliated Services for Children and Youth (ASCY)**, based in
  **Hamilton**, and services the communities of **Niagara, Brant, Haldimand-Norfolk and Hamilton**.
  It [is] funded by the Ministry of Children, Community and Social Services."*
- **The split matters:** newborn screening and audiology are *"facilitated by ASCY; **not a Niagara
  Children's Centre service**"*; NCC provides the **language development services** (SLP, including
  auditory verbal therapy) for children 0–4 with permanent hearing loss.
- **⚠ NEW BODY: Affiliated Services for Children and Youth (ASCY)** — Hamilton-based, catchment
  explicitly includes Niagara. `grep -i 'ASCY\|Affiliated Services for Children' data/` → **NO
  MATCH; not carried under Hamilton either.** This is exactly the "carried under a different area"
  case the brief warns about, except we do not have it at all. **Candidate row, medium-high.**

### (iv) Ontario Autism Program — the local clinical delivery, and it is a THREE-WAY partnership
- **Diagnosis:** *"Niagara Children's Centre provides autism diagnostic services in partnership
  with the **Autism Spectrum Disorder Diagnostic Hub – West Region**, through the **Ron Joyce
  Children's Health Centre at McMaster Children's Hospital**."* Eligibility: *"available at the
  Niagara Children's Centre for children **aged 0-4** who are **residents of Niagara**. Referrals
  for diagnostic services are accepted from **community physicians and Centre staff**"* — i.e.
  **parents cannot self-refer for diagnosis.** A designated **social worker** supports families
  through diagnosis *"including supporting families with their **OAP registration process**."*
- **OAP Caregiver-Mediated Early Years Program** — *"Niagara Children's Centre is partnered with
  **McMaster Children's Hospital – Hamilton Health Sciences**, and **Bethesda Community Services**."*
  Ages **12–48 months**, must be registered in OAP, **free**, *"available for **up to six months**
  per child."*
- **OAP Entry to School Program** — same three partners; children starting kindergarten or Grade 1
  for the first time; a **six-month group skill-building programme** plus transition supports and
  six months of in-school consultation on request.
- **⚠ THE REGISTRATION ROUTE FOR BOTH IS BETHESDA, NOT NCC.** Verbatim, twice: *"Families who
  receive an invitation letter can register for the program through **Bethesda at 905-684-6918
  ext. 170 or serviceinfo@bethesdaservices.com**."* And note the gate: **you register only on an
  invitation letter** — AccessOAP invites, you cannot walk in.
- **AccessOAP** is named in NCC's own referral supporting documents (*"Families AccessOAP Handout"*)
  — confirming the provincial front door is AccessOAP and the local clinical delivery is this trio.
- **Already carried?** `loc_mch_autism_program` (McMaster Children's Hospital Autism Program)
  **already carries Niagara in `serves_municipalities`** — correct, no duplicate. `loc_bethesda`
  exists but is written Hamilton-first (see the correction below). **Neither row carries the
  905-684-6918 ext. 170 OAP registration line, which is the actual number a Niagara family dials.**

### (v) Coordinated Service Planning (CSP) — the Special Needs Strategy programme, run by NCC
- Verbatim: *"Coordinated Service Planning (CSP) was created to support families and improve
  service experiences and outcomes for children and youth with **multiple and/or complex special
  needs**. Through the support of a **Service Planning Coordinator**, families will experience an
  integrated, collaborative, and family-centered coordinated service planning process that will
  result in **a single coordinated plan**."* The coordinator connects schools, therapists,
  community supports and medical professionals and *"Help[s] you to tell your story only once."*
- Route in: **905-688-1890 ext. 110**, or via a Centre social worker (`/social-work`, Tier 3).
- **This is a named provincial entitlement most families never hear of. HIGH value, HIGH confidence.**

### (vi) SmartStart Hub — Niagara's no-diagnosis-needed front door for child development
- Verbatim: *"SmartStart Hub at Niagara Children's Centre is a **one-stop shop**… A clear point of
  entry to child development services, SmartStart Hub is for parents and legal guardians who have
  concerns about their child's development."*
- **Eligibility, verbatim: *"Children are eligible from birth to age 19, or 21 if they are in
  school and live in Ontario. **No diagnosis is required.**"*** — note this one says *Ontario*, not
  Niagara, unlike every other NCC programme.
- Appointments *"typically about 30 minutes"*, **in person, virtually or by phone**, and
  *"**Booking an appointment in advance may not be necessary**, dependent on our volume of calls."*
- Route: **905-688-1890 ext. 110** or the online SmartStart Hub Referral Portal. Physicians fax
  **905-688-9181**.
- **Currency:** *"Referrals accepted as of February 18, 2025."*
- **Confidence:** HIGH. **Already carried?** No SmartStart Hub row anywhere in `data/`.

### (vii) Infant & Child Development Program (ICDP) — and it MOVED TO NCC ON 2025-04-01
- Verbatim: *"**Starting April 1, 2025!** The Infant & Child Development Program (ICDP) supports
  children who live in the Niagara Region **from birth to school entry**… ICDP is **primarily a
  home visiting program**… **funded by the Ontario Ministry of Children, Community and Social
  Services (MCCSS) and is administered by the Niagara Children's Centre.** This program is a member
  of the **Ontario Association for Infant and Child Development (OAICD)**."*
- **This is a dated transfer of a provincial programme to a new local agent, five months before
  this pass.** Any pre-2025 source naming a different Niagara ICDP host is stale. ⚠ I did NOT
  establish who ran it before 2025-04-01 — flagged, not asserted.
- Eligibility, verbatim: children *"born prematurely… have a diagnosis that could impact their
  child's development… were **multiple births such as twins, triplets**… experienced challenges at
  birth or early in life… experiencing developmental differences."* **Home visiting**, individual
  Family Service Plan, developmental screening.
- Route: online ICDP Referral Portal, or **905-688-1890 x110**. **Parents may self-refer.**
- **Confidence:** HIGH.

### (viii) School-Based Rehabilitation Services (SBRS) — NCC delivers OT/PT/SLP inside Niagara schools
- Verbatim: *"School-Based Rehabilitation Services (SBRS) are available to children attending
  publicly funded schools **until the age of 21**. The mandate of SBRS is to provide Occupational
  Therapy, Physiotherapy, and Speech-Language Pathology services for students in order for the
  student to attend school, participate in school routines, and receive instruction."*
- **⚠ THE GATE THAT WILL SURPRISE A FAMILY: *"All referrals to SBRS are completed by school
  administrative staff (i.e. Principal or Educational Resource Teacher…). **Parents and legal
  guardians are not able to self-refer to SBRS at this time.**"*** A caregiver must go through the
  principal. This is the single most useful sentence on the page.
- **The SLP scope split, verbatim:** SBRS SLPs *"address concerns with the **physical production of
  speech** (speech sound production, fluency/stuttering, resonance, and quality of voice).
  **Language and social communication challenges are addressed by school boards.**"* Two different
  bodies for two halves of "speech therapy at school" — a routing fact families get wrong constantly.
- **⚠ STALE REFERENCE ON A LIVE PAGE (a defect in THEIR data, not ours):** the page tells parents of
  private-school and homeschooled children to *"inquire… through **Home and Community Care Support
  Services**"* — a **retired organisation name**; it is Ontario Health atHome now. Same class of
  stale-legacy-name defect this project already recorded against the City of Hamilton. Never repeat
  the legacy name to a family; the live route is Ontario Health atHome **1-833-515-1234**.

### (ix) Inclusion Resource Services Model (IRSM) — the child-care inclusion programme
- Verbatim: *"provides support to children attending **licensed childcare and EarlyON sites**"*,
  delivered by **Inclusion Quality Coordinators** who are RECEs. *"IRSM services are available to
  children who are referred and meet criteria **through their Licensed Childcare or EarlyON
  setting**"* — ⚠ **the childcare refers, not the parent** (stated twice, once in French).
- Note the naming trap: the URL is `/preschool-resource` (the old "preschool resource teacher"
  name) but the programme is now **IRSM**. Searching either name should find it.

### (x) Home and Vehicle Program — NCC's own accessibility-modification team
- Verbatim: *"assists families with projects that improve home and vehicle accessibility for
  children and youth with **physical disabilities**. The program team includes an **occupational
  therapist and a social worker**… Services include: Providing information and resources…
  **Determining available funding options** … **Assisting with funding applications** if required."*
- Ages **birth to 18**. Projects named: porch/platform lifts, ramps, elevators, stair lifts,
  portable ceiling lifts/tracks, curbless (wheel-in) showers, accessible bathrooms, accessible vans.
- **⚠ Read what this IS:** it is a **navigation and application-support service**, not a fund. It
  is the local human help for the province-wide modification funds — exactly this project's own
  value proposition, staffed, in Niagara, free, and almost invisible.
- Parents, legal guardians and primary care providers may refer. **Confidence:** HIGH.

### (xi) Niagara Children's Centre School Authority — the fifth schooling option
- **A Section 68 school authority**, separately governed: its own **School Board Trustees**, School
  Council, strategic priorities, financial statements and staff directory (`/school-authority`,
  `/schooltrustees`, `/schoolcouncil`, `/school-financialstatements`, all in the sitemap).
- **Admission criteria, verbatim** (`/school-programs`, 200) — the operational gate, quoted in full
  because a family cannot guess it:
  > *"Children must have a valid Ontario Health Card to gain entry into the Centre School ·
  > Children entering our school are **between the ages of 4 and 21** · Children must **reside in
  > the Regional Municipality of Niagara** · The child must require a **multi-disciplinary team
  > approach** for academics and therapy · Children must have complex needs in **two or more** of
  > the following therapy areas: Physiotherapy — moderate to severe delay in gross motor
  > development. Occupational therapy — moderate to severe delay in fine motor development and/or
  > functional skills. Speech Language Pathology — moderate to severe delay in receptive,
  > expressive language and/or speech development. Augmentative or Alternative Communication —
  > exhibits face to face communication needs and/or written communication needs."*
- **Size and staffing, verbatim:** *"**6 classrooms**… Each classroom provides support to students
  of mixed ages and abilities… Each classroom team includes: a special education teacher, **2
  education assistants**, an occupational therapist, physiotherapist, a speech-language pathologist
  and a communication disorders assistant."* Composition reviewed annually. Every student has an
  **IEP**, shared with families in **November, February and June**.
- **The door:** School Authority **905-688-1890 ext. 232 — Special Education Consultant**
  (admission/transition). ext. 231 is the school secretary.
- **Confidence:** HIGH. **Already carried?** No.

---

# 3. CONTACT NIAGARA — the second structural find, and it was on nobody's list

### Contact Niagara for Children's and Developmental Services
- **What it is:** Niagara's **single access/intake agency for children's developmental services,
  autism services, transitional-aged-youth planning, youth justice, FASD and coordinated service
  planning** — the local counterpart to Hamilton's Contact Hamilton, and the body a Niagara family
  with a child under 18 actually phones first.
- **Who runs it:** independent MCCSS-funded agency (provincial-delivered-locally). Its own footer:
  *"Proud to be a part of the Niagara-Ontario Health Team."*
- **Which municipalities:** all twelve (Niagara Region).
- **Catchment, in its own words:** *"Youth/families **living in the Niagara Region**"* (CSP page).
- **Disability hook, verbatim:** *"If you are a youth under 18 with a **developmental disability**
  or have a child or youth in your care under the age of 18 who has a **developmental disability**,
  we are a good place to contact for Developmental Services."*
- **Ages:** under 18 for developmental and autism services; **TAY from age 14**; CSP to 21 if in school.
- **Cost:** not stated; MCCSS-funded access service (free).
- **How to apply:** phone **905-684-3407**, TTY 905-684-6289, or the online request forms at
  `contact-niagara.ontarionow.ca/external-referral/` — separate forms for families, physicians and
  **transitional-aged youth**. Fax 905-684-2728.
- **URLs:** `https://www.contactniagara.org/` — LOADED-OK (200) · `/services` — LOADED-OK ·
  `/coordinated-service-planning` — LOADED-OK · `/intake-process`, `/publications`, `/contact` —
  LOADED-OK · sitemap.xml — LOADED-OK, 22 URLs, enumerated in full.
- **Contact:** **23 Hannover Drive, Unit 8, St. Catharines, ON L2W 1A3** · Phone **905-684-3407** ·
  Toll-free **1-800-933-3617** · Fax 905-684-2728 · **TTY 905-684-6289** · info@contactniagara.org
- **Second site:** **Youth Wellness Hub Niagara, 225 East Main St., Welland, ON L3B 3W7,
  905-229-9946** (see below).
- **Currency evidence:** the site carries a dated service-transfer notice (*"As of October 31,
  2023…"*), a live 2023-dated TAY referral form (`INTEGRATED TRANSITION PLANNING REFERRAL FORM -
  CN Dec2023.pdf`), and a currently-running new programme (1-2-3 Magic, funded by the Niagara
  Community Foundation).
- **Confidence:** HIGH.
- **Already carried?** `grep -i 'contact niagara' data/local_resources.csv data/programs.csv` →
  **0 matches. NEW.** (We carry `loc_contact_hamilton`, the Hamilton equivalent — different body,
  different catchment, not a duplicate.)

### ⚠ THE CHILD/ADULT SPLIT, STATED FIRST-PARTY — this is the routing answer
Contact Niagara's own Transitional Aged Youth page, verbatim:
> *"For all questions or access to **Adult** Developmental Services, call **Developmental Services
> Ontario Hamilton-Niagara Region**."*

So Niagara's developmental-services door depends on age and it is **two different organisations in
two different cities**: **under 18 → Contact Niagara, St. Catharines, 905-684-3407**; **adult →
DSOHNR, Hamilton, Niagara direct line 289-477-5305.** TAY planning starts at **14** and is run by
Contact Niagara, i.e. the child agency owns the handover. Getting this wrong sends a family 60 km
in the wrong direction.

### Coordinated Service Planning — ⚠ TWO NIAGARA AGENCIES NAME THEMSELVES AS THE CSP DOOR
Both `contactniagara.org/coordinated-service-planning` and
`niagarachildrenscentre.com/coordinated-service-planning` are live (both 200, both read
2026-08-21) and **both describe CSP in near-identical MCCSS boilerplate**. Contact Niagara's page
is the operationally complete one and names a **CSP System Lead** with a direct extension —
*"call CSP System Lead… Tel: (905) 684-3407 **ext. 7232**"* — the phrase *"System Lead"* implying
Contact Niagara holds the system role and NCC is a delivery partner. **I could not settle the
split from first-party sources and I am not going to guess it.** Practical guidance for the row:
**publish Contact Niagara 905-684-3407 as the CSP referral route** (it accepts **self-referral** —
*"Youth/caregivers can also self-refer"* — where NCC's route runs through intake), and note NCC as
a CSP delivery site.
- **CSP eligibility, verbatim (Contact Niagara):** *"Children/youth **under 18**, and young people
  **between 18 and 21 who remain in school** · Children/youth with multiple and/or complex special
  needs · Families of children who have **at least two service providers** involved in their child
  or youth's care (including schools, therapists, community supports, and medical professionals) ·
  Families who need extra support to navigate the system. **This service is focused on the
  child/youth's needs and is not specific to a particular diagnosis.**"*
  — the "at least two service providers" test is the concrete gate and it is nowhere in our data.

### ⚠ A DATED TRANSFER: child & youth mental health left Contact Niagara for Pathstone
Contact Niagara's `/services`, verbatim:
> *"**As of October 31, 2023** — **Pathstone Mental Health** is the new access point for publicly
> funded mental health services for those aged **birth-18 years**. Please call or e-mail Pathstone
> directly at **905-688-6850 ext. 8** or **intake@pathstone.ca** or visit
> www.pathstonementalhealth.ca"*
- **Pathstone Mental Health is Niagara's child & youth mental-health lead**, and this is a dated
  first-party artifact naming the change and the date. Phase A flagged Pathstone off the Children's
  Centre's referral-partner list; this independently corroborates it **and supplies the intake
  route**. `grep -i pathstone data/` → **0 matches. NEW.**

### ⚠ THE FRENCH-LANGUAGE EXCEPTION — and it closes a loop the HAMILTON pass left open
Same page, verbatim, as the stated exception to the Pathstone route:
> *"For **French language mental health services**, you can call [name] at **Centre de santé
> communautaire Hamilton-Niagara** directly at **905-734-1141 ext. 2222** or
> **1-866-885-5947 ext. 2222**"*

**BOTH SIDES QUOTED.** Our row `loc_cschn_hamilton` (last_verified 2026-08-20) carries
`serves_municipalities: Hamilton` and its notes say, verbatim: *"⚠ Its child and youth mental
health service is a PHONE item, not shipped — its page gives a Hamilton family the WELLAND number
(905-734-1141 poste 2222) and **we will not publish a Welland number as the Hamilton contact**."*
**That call was right for Hamilton and it is exactly wrong to leave it there for Niagara: for a
NIAGARA family the Welland number IS the local number.** The Hamilton pass parked a fact that this
area needs, and Contact Niagara independently corroborates it as Niagara's French-language CYMH route.

**CSCHN's Niagara sites, from its own contact page** (`cschn.ca/wp-json/wp/v2/pages/788`,
LOADED-OK via the WordPress REST API, **`modified: 2026-04-17`** — a dated first-party artifact):
- **Welland — 810 rue East Main, Welland, ON L3B 3Y4** · toll-free **1-866-885-5947** ·
  tel **905-734-1141** · confidential fax 905-734-1017.
  **Hours: Mon & Wed 8:30–17:00, Tue & Thu 8:30–20:00, Fri 8:30–16:30** — two evenings a week.
- **Welland — Clinique MPOC (COPD clinic), 1 promenade Vanier, Welland, ON L3B 1A1**,
  905-714-9935, fax 905-714-1088, Mon–Fri 8:30–16:30.
- Hamilton — 1320 rue Barton Est (the site we already carry).
**Three sites in total, TWO of them in Niagara**, established by enumerating the contact page's
full content rather than by search. **`loc_cschn_hamilton` needs Welland added, or a sibling row.**
Note the organisation's name is literally *Hamilton/Niagara* — this is the "carried under a
different area" case the brief warns about, caught.

### Youth Wellness Hub Niagara (YWHN) — Youth Wellness Hubs Ontario, delivered locally
- **What it is:** the Niagara site of the province's **Youth Wellness Hubs Ontario** network —
  walk-in-style integrated youth services.
- **Who runs it:** Contact Niagara (it is Contact Niagara's second location).
- **Ages, verbatim:** *"Youth Wellness Hub Niagara for ages **12-25 years**"*
- **Contact:** **225 East Main St., Welland, ON L3B 3W7** · **905-229-9946** ·
  `https://youthhubs.ca/en/sites/niagara/`
- **Note it is named as an EXCEPTION to the Pathstone route** — a 12–18-year-old in Niagara has two
  valid doors, and the hub is the walk-in one. **In Welland, not St. Catharines.**
- **Disability hook: WEAK on its face** — a youth mental-health hub is not disability-keyed. In
  scope here as the **crisis/mental-health leg of the dual-diagnosis and transition pathway**, not
  as a disability programme in its own right. Flagged honestly rather than dressed up.

### ⚠ THE MCCSS SERVICE-PARTNER SET, PUBLISHED BY THE ACCESS AGENCY ITSELF
Contact Niagara's home page lists its **Developmental Service Partners** by name — this is a
register published by the body that routes to them, which is far stronger than a name-scan:
> Niagara Children Developmental Services · **Bethesda Children's Services** · **Community Living
> St. Catharines** · **Community Living Fort Erie** · **Community Living Welland/Pelham** ·
> **Community Living Grimsby, Lincoln, West Lincoln** · **Community Living Port
> Colborne/Wainfleet** · **Niagara Support Services** · **Niagara Training & Employment Agency** ·
> **Niagara Children's Centre**
> Regional resources: Child Parent Resource Institute (CPRI) · McMaster Child and Youth Mental
> Health Program · Lynwood Charlton Centre

**FIVE Community Living agencies cover the twelve municipalities**, and their names encode the
geography: St. Catharines · Fort Erie · Welland/Pelham · Grimsby, Lincoln, West Lincoln · Port
Colborne/Wainfleet. That accounts for nine of twelve; **Niagara Falls, Niagara-on-the-Lake,
Thorold and Wainfleet's adult side are not named in any agency title** — see §6.
Live partner domains taken off the page's own hrefs: `clstcatharines.ca` (200) ·
`cl-grimsbylincoln.ca` · `portcolbornecommunityliving.com` · `clwp.ca` ·
`bethesdaservices.com/en/youth/home`.
⚠ **`clwp.ca` (Community Living Welland/Pelham) resolves to a WordPress
`?password-protected=login` redirect — the public site is behind a password wall.** That is a
live-but-unreadable site, not a dead agency; do not record it as defunct.

---

# 4. ODSP, OW and ACSD — enumerated from the PROVINCE'S OWN OFFICE REGISTER

## Method — a register enumerated, and it was hiding behind a JS app
`http://www.officelocator.mcss.gov.on.ca/` is MCCSS's Ontario Works / ODSP **Office Locator**
(HTTPS does NOT resolve — **HTTP only**; the HTTPS host returns `000`). The page itself is an
empty JS shell: **no `<form>`, no `<select>`, no `<option>`, no `<input>`** survive an HTML scrape,
so a fetch-only read returns nothing and would read as "no data". Reading its inline script gave
the AJAX endpoint:
> `jx.load("connector.aspx?lang=en_CA&q=" + _search, searchHandler, "text", "GET");`

**`http://www.officelocator.mcss.gov.on.ca/connector.aspx?lang=en_CA&q=<postal FSA or city>`**
returns the office table as HTML. I queried it for **19 FSAs covering all twelve municipalities**
— L2A L0R L0S L2E L2G L2H L2J L2M L2N L2P L2R L2S L2T L2V L2W L3B L3C L3J L3K L3M — i.e. an
enumeration, not a place-name search. (The commented-out source also references an
`App_Data/data/Offices.xml` register; every path I probed for it returned a real 404, and the
source itself says *"Currently the status is showing as 403 - Forbidden"* — so the XML is not
reachable and `connector.aspx` is the way in.)

### ⚠ ODSP: ONE LOCAL OFFICE FOR ALL TWELVE MUNICIPALITIES
Every Niagara FSA returns the same single ODSP office:
- **St. Catharines Local Office (ODSP)** — **Garden City Tower, 301 St. Paul Street, Mezzanine
  Floor, St. Catharines, ON L2R 7R4**
- **Phone (905) 688-3022 · toll-free 1-800-263-5413 · Odspstcath@ontario.ca**
- **⚠ Mailing address is NOT the office: "PO Box 3399 Stn Main, Markham, ON, L3R 6J2."** Mail goes
  to Markham; the counter is in St. Catharines. Anyone posting documents to 301 St. Paul Street is
  sending them to the wrong place, and no amount of reading the street address would tell you.
- **There is no ODSP office in Niagara Falls, Welland, Fort Erie or anywhere else in the region.**
  A Fort Erie resident is ~40 km from their ODSP office; a Wainfleet resident ~45 km. The Region's
  five **Ontario Works** counters (below) are a different programme run by a different government
  and **do not** serve ODSP.
- **Confidence:** HIGH — the province's own locator, enumerated across every Niagara FSA.

### ⚠ GRIMSBY AND WEST NIAGARA ARE AMBIGUOUS IN THE PROVINCE'S OWN REGISTER
`q=L3M` (Grimsby) and `q=L0R` (Beamsville/Smithville/rural west) each return **TWO ODSP offices**:
St. Catharines **and** **Hamilton Local Office (ODSP), 119 King St. West 3rd Floor, Hamilton,
L8P 4Y7, (905) 521-7280 / 1-800-561-0369, ODSP.Hamilton@ontario.ca**. `q=L0R` additionally returns
**Brantford Local Office (ODSP), 195 Henry Street, Building 4, Unit 2, Brantford N3S 5C9,
(519) 756-5790 / 1-866-729-2228** and two City of Hamilton OW offices. The locator returns
*candidates near the postal code*, not a boundary ruling, and L0R spans three service areas.
**Do not tell a Grimsby or west-Niagara family they have one ODSP office** — tell them
St. Catharines is Niagara's, and that the register also surfaces Hamilton for their postal code.

### ⚠⚠ L3J RETURNS A BROKEN RESULT — AND THIS IS THE SECOND PROVINCIAL SYSTEM TO FAIL ON L3J
`q=L3J` (Lincoln — Beamsville's newer FSA, incl. 4800 South Service Rd, the Town Hall) returns
**ONLY** *"St. Catharines Ontario Works (OW)"*. **No ODSP office. No ACSD office.** Every other
Niagara FSA returns all three.
**Phase A independently found that the Ontario Health atHome postal router has NO ENTRY AT ALL for
the L3J FSA** (`L3J 1L3`, `L3J 0S4`, `L3J 1P7`, `L3J 2C1` all returned empty bodies). **Two
unrelated provincial systems — MCCSS's office locator and Ontario Health atHome's region router —
are both incomplete for the same recently-created FSA.** A Lincoln family typing their own current
postal code into either government tool gets silence or a partial answer. Neither failure is
visible as an error. Grain: the two provincial lookup services, each enumerated across every
Niagara FSA, 2026-08-21. Method: API/endpoint enumeration, both directions, with working controls.

### ⚠ NEW: ASSISTANCE FOR CHILDREN WITH SEVERE DISABILITIES (ACSD) — Niagara's office is in HAMILTON
Returned by the locator for **every** Niagara FSA except L3J, verbatim:
> **"Hamilton/Niagara (Assistance for Children with Severe Disabilities) Office — 119 King St.
> West, 3rd Floor, Hamilton, L8P 4Y7 — Phone: 905-521-7456"**

- **What it is:** ACSD is the provincial monthly benefit (plus drug/dental/travel coverage) for
  parents of a child under 18 with a severe disability. **This is its local administering office.**
- **The office is named "Hamilton/Niagara" — a fourth service system Niagara shares with Hamilton**,
  alongside the DSO, Passport and home care. Phase A identified three; **this is the fourth.**
- **Same building and floor as ODSP Hamilton (119 King St. West, 3rd Floor) but a DIFFERENT phone**
  — 905-521-7456 vs ODSP Hamilton's 905-521-7280. Do not merge them.
- `grep -i 'ACSD\|Assistance for Children with Severe' data/local_resources.csv` → **no local
  office row anywhere.** ACSD's *programme* may be carried; **its Niagara delivery office is not.**
- **Confidence:** HIGH (provincial register, returned consistently across 18 of 19 FSA queries).

### Ontario Works offices — the province's register vs the Region's page
The locator's five Niagara OW offices, with postal codes the Region's own page does not publish:

| office | address (province's register) | phones |
|---|---|---|
| St. Catharines | 234 Bunting Road, P.O. Box 850, **L2R 6Z4** | 905-641-9960 · **1-866-627-1110** |
| Fort Erie | Unit 12 - 1264 Garrison Rd, **L2A 3T8** | **905-641-9230** · 1-866-627-1110 |
| Niagara Falls | 5853 Peer Street, **L2G 1X4** | 905-354-3561 · 905-641-9230 · 1-866-627-1110 |
| Port Colborne | 92 Charlotte St., **L3K 5V7** | 905-734-7975 · **905-834-4445** · 1-866-627-1110 |
| Welland | 250 Thorold Road, **L3C 3W3** | 905-734-7975 · 1-866-627-1110 |
**All five give the SAME mailing address: 234 Bunting Road, St. Catharines, ON L2R 6Z4.**

⚠ **A DISCREPANCY WORTH RECORDING, BOTH SIDES QUOTED.** Phase A, from
`niagararegion.ca/social-services/work-locations.aspx` (200, read 2026-08-21), lists **Fort Erie:
905-354-3561** and concludes *"Fort Erie and Niagara Falls share 905-354-3561"*. The **province's**
locator gives Fort Erie **905-641-9230** and lists 905-641-9230 as a *second* Niagara Falls number.
Two first-party sources, two different numbers for the same counter. I did not phone either.
**Publish both, or phone to settle — do not silently pick one.** Also new from the province and
absent from the Region's table: a **single Niagara-wide OW toll-free, 1-866-627-1110**, and Port
Colborne's second line **905-834-4445**.

---

# 5. THE ADULT DUAL-DIAGNOSIS PATHWAY — and BETHESDA is far bigger in Niagara than our row says

### Southern Network of Specialized Care (SNSC) — Niagara's Community Network of Specialized Care
- **Catchment, verbatim** (`community-networks.ca/network-regions/`, 200): *"**Southern Region
  covers the districts of Brant, Brantford, Haldimand – Norfolk, Hamilton and Niagara.
  Accountability Agency: Bethesda Services.**"*
- **What it is, verbatim:** *"The Southern Network of Specialized Care facilitates a unified
  network of cross-sectoral partners that offer individuals with a **dual diagnosis** and their
  families the highest quality of assessment, treatment and support."* Its vision names the
  population precisely: *"People with **developmental disabilities and co-existing mental health
  issues and/or challenging behaviours**."*
- **⚠ THE ROUTE IN, verbatim and unambiguous:** *"**All our services are provided based on a
  referral from Developmental Services Ontario (DSO).**"* → for Niagara that is **DSOHNR,
  289-477-5305**. There is no self-referral.
- **The Hamilton/Niagara contact is physically in NIAGARA** (`/about-us-old/southern-network-of-
  specialized-care/`, 200): *"[name]: **Hamilton/Niagara** — **1-800-789-1773, ext 493** —
  **3280 Schmon Parkway, Thorold, ON L2V 4Y6**"* — Bethesda's own head office.
- **⚠ CURRENCY IS THE WEAK LEG and I am not dressing it up.** The regions page's WordPress
  `modified` is **2021-01-11**; the SNSC page's is **2017-08-01**; the site's newest linked artifact
  is an **Annual Report 2020-2021**; and the SNSC page lives under a URL path literally named
  `/about-us-old/`. **STRONG for structure and catchment, WEAK for currency.** What rescues it is
  independent corroboration from a *live* source: **Bethesda's own site (© 2026) publishes the same
  Thorold address and the same 905.684.6918 switchboard**, and its Community Response Program page
  names the same five-region footprint. Treat the network as live, treat the named staffer as
  churn-prone, and **prefer Bethesda's own current contact over the network page's extension**.
- **Already carried?** `grep -i 'specialized care\|community network' data/` → **0 matches. NEW.**

### ⚠ CORRECTION TO `loc_bethesda` — Niagara is its HOME, not its outreach
**BOTH SIDES QUOTED.** Our row `loc_bethesda` (last_verified 2026-06-02, confidence **medium**)
says, verbatim: *"It serves the Hamilton area from a Niagara base"*, `serves_municipalities:
Hamilton|Niagara|Brant|Haldimand|Norfolk`, **no address, no phone**, and notes *"Niagara-HQ'd —
confirm a Hamilton-local service address/phone before publishing a Hamilton contact… **MEDIUM on
Hamilton-local contact**."*
Bethesda's own contact page (`bethesdaservices.com/en/adult/contact-us`, 200, footer **"Copyright
2026 Bethesda"**) gives:
- **Bethesda — 3280 Schmon Parkway, Thorold, ON L2V 4Y6**
- **Niagara Family Centre — 3310 Schmon Parkway, Thorold, ON L2V 4Y6** (a second, separate site)
- **T: 905.684.6918** · info@bethesdaservices.com · adultserviceinfo@bethesdaservices.com
**Both sites are in THOROLD, not St. Catharines**, and neither address nor phone is in our row.
For Niagara, Bethesda is a **primary local provider with two local addresses**, and the row's
medium confidence was a statement about *Hamilton* contact, not about Bethesda's identity. It
should not be read as low confidence for this area.

### What Bethesda actually delivers into Niagara (all first-party, read 2026-08-21)
Enumerated from its **sitemap.xml**, not from its front page:
1. **OAP Core Clinical Services** (`/en/youth/core-clinical-services`, 200) — verbatim: *"Starting
   in **March 2021**, the Ministry of Children, Community and Social Services began offering
   needs-based funding to families for Core Clinical Services."* Inclusions listed: *"Applied
   Behaviour Analysis. Speech-Language Pathology. Occupational Therapy. **Mental Health Services,
   including counselling and/or psychotherapy.** Technology at the recommendation of a regulated
   health professional or **Board-Certified Behaviour Analyst (BCBA)**."* Route: *"Contact a
   **Service Coordinator**."* **This is the answer to "who delivers OAP core clinical services in
   Niagara."**
2. **OAP Urgent Response Service (URS)** (`/en/youth/urgentresponseservice`, 200) — ⚠ **the lead
   agency is in another city:** verbatim, *"**Contact Brant is the Lead Agency for the Urgent
   Response Service (URS)** in the communities of Brant, Haldimand-Norfolk, Hamilton, Mississaugas
   of the Credit First Nation, **Niagara**, and Six Nations of the Grand River. **Bethesda works in
   partnership with Contact Brant to deliver the Urgent response service in Niagara.**"* Eligibility:
   *"Children and youth **registered with the Ontario Autism Program** are eligible for URS when
   experiencing **new or worsening high-risk behaviours**."* **Not Contact Niagara — Contact BRANT.**
   That is exactly the kind of counter-intuitive routing a family cannot guess. `grep -i 'contact
   brant' data/` → 0 matches.
3. **OAP Foundational Family Services**, **Caregiver-Mediated Early Years**, **Entry to School** —
   all on the same OAP menu; NCC independently names Bethesda as the registration point for the
   last two (**905-684-6918 ext. 170**, serviceinfo@bethesdaservices.com).
4. **Passport Services — Niagara ONLY** (`/en/adult/passport-program`, 200), verbatim:
   *"**Passport Services are available within the Niagara region only.**"* Bethesda support workers
   *"work with individuals in their homes or the community"* on *"Developing social, communication,
   and life skills · Participating in community events, classes, and recreational programs ·
   **Providing respite care for unpaid caregivers**"*. Route: **905.684.6918 ext. 385**,
   **AdultFeeForService@bethesdaservices.com**. **This is a purchasable Passport RESPITE provider in
   Niagara** — see §7. Note the split: **Passport HN (Hamilton) holds the money; Bethesda (Thorold)
   supplies the workers.**
5. **Community Response Program** (`/en/adult/intensive-treatment-program`, 200) — the adult
   behavioural/crisis service, verbatim: *"In **Hamilton, Niagara, Brant, Haldimand and Norfolk**
   Regions, Bethesda's Community Response Program offers support and intervention in partnership
   with our **Regional Behaviour Providers** by connecting with our **Outreach Behaviour Resource
   Consultant**."* Four streams: **"In-Bed Treatment: Providing specialized in-bed treatment in
   VINELAND, ON"**; Mobile Treatment across the four regions; a **short-term Assessment Bed**; and
   community training/workshops. Route, verbatim: *"These services can be accessed through
   **Developmental Services Ontario** and need the support of the **regional Behaviour Provider**."*
   ⚠ **VINELAND IS IN THE TOWN OF LINCOLN** — so Bethesda has a treatment-bed site in a **third**
   Niagara municipality, and Lincoln (which the ADP registry shows has almost nothing) turns out to
   hold the region's specialized in-bed treatment.
6. **LifeShare (host family / FamilyHome)** (`/en/adult/lifeshare`, 200) — MCCSS residential
   host-family programme, verbatim: *"The FamilyHome program, LifeShare, started in **1984**, as
   part of the **Ministry of Community and Social Service's** commitment… LifeShare helps adults
   with special needs, who are **18 and older**, [to] live as independently as possible."* Ontario
   families act as **home providers**; adults with disabilities as **home sharers**. A residential
   option most families have never heard of.

**So the adult dual-diagnosis / crisis pathway in Niagara is: DSOHNR (289-477-5305) → regional
Behaviour Provider → Bethesda Community Response Program (mobile, or beds in Vineland), under the
Southern Network of Specialized Care, whose accountability agency is Bethesda itself.**
The immediate-crisis phone leg is **COAST Niagara 1-866-550-5205** (Phase A, off dsohnr.ca).

---

# 6. EMPLOYMENT ONTARIO — the Service System Manager, verified WITH DATES

### Fedcap Inc. / Fedcap Canada — SSM for the **Hamilton-Niagara** catchment
- **⚠ NIAGARA'S EMPLOYMENT ONTARIO CATCHMENT IS SHARED WITH HAMILTON TOO — THIS IS A FIFTH SHARED
  SYSTEM.** Phase A found three (DSO, Passport, home care); §4 above adds ACSD; this adds
  Employment Ontario. The province's own name for the catchment is **"Hamilton-Niagara."**
- **Who holds it now, and the dated first-party proof.** MLTSD ADM memo *"Selection of Phase 1
  Service System Managers"*, **dated April 25, 2022**, from the Assistant Deputy Minister, verbatim:
  > *"Halton: **Fedcap Inc.** … **Fedcap Inc. is the current SSM for the prototype catchment area
  > of Hamilton-Niagara.**"*
  and, naming the prototypes: *"As with the three prototype catchments (**Peel, Muskoka-Kawarthas
  and Hamilton-Niagara**)…"*
  Source: `https://eopg.labour.gov.on.ca/wp-content/uploads/2025/01/est-adm-memo-eo-network-phase1-ssms-selection-en.pdf`
  — LOADED-OK (170,759 bytes), text extracted locally with `pypdf`.
- **⚠ AND IT IS DATED FORWARD, WHICH IS BETTER.** MLTSD memo *"Integrated Employment Services
  Update"*, **dated June 30, 2026 — seven weeks before this pass** — announces that the ministry
  *"will be introducing a competitive process to **regularly re-compete all SSM catchments at
  five-year intervals**"*, and lists **Hamilton-Niagara in CFP 1 (April to December 2027)**, with
  *"CFP 1 – TPAs will start **April 1, 2028**."*
  Source: `https://eopg.labour.gov.on.ca/wp-content/uploads/2026/06/ies-memo-eopg-ies-next-steps-en.pdf` — LOADED-OK, extracted with `pypdf`.
  **So: Fedcap holds Hamilton-Niagara today; the catchment goes to open competition April–December
  2027; a new agreement starts 1 April 2028.** That is a scheduled expiry date on this fact — put a
  refresh trigger on it rather than treating it as stable.
- **A disability-relevant policy signal from the same memo**, verbatim — the ministry's stated
  objectives for IES policy improvements before CFP 1 lead with: *"**Strengthening service access
  and outcomes for people with disabilities.**"*
- **The provider network:** Fedcap Canada oversees a network of providers across Hamilton, Niagara
  and Halton. **A Niagara jobseeker's actual door is a local provider, not Fedcap.** ⚠ **I did NOT
  finish enumerating the Niagara provider list to the evidence bar** — see the hunt record. What I
  can say first-party from the ministry: the SSM is Fedcap, and the ministry's own provider locator
  (**FEATS**) is the register to enumerate; `feats.app.grants.gov.on.ca` and
  `eoss.tcu.gov.on.ca/EOSSPortal` both returned `000` (no TLS/connection) from this host, and
  `ontario.ca/page/find-employment-ontario-service-provider` returns a **true 404 with a 27 KB
  body** — the ontario.ca 404 page. **This is an incomplete leg, stated as incomplete.**
- **Already carried?** `grep -i 'fedcap\|employment ontario' data/local_resources.csv` → 0 matches
  for Fedcap. **NEW.**
- **Confidence:** HIGH on the SSM identity and the 2027 re-competition (two dated ministry memos).
  LOW on the Niagara provider list (not enumerated).
- ⚠ Settled and NOT re-opened, per my brief: MCCSS's **ODSP Employment Supports** directives are
  scoped *"only for First Nations sites"*; everyone else routes to Employment Ontario. I spent no
  calls on it.

---

# 7. LEGAL — Niagara Community Legal Clinic, and it reaches the towns nothing else does

### Niagara Community Legal Clinic / Clinique juridique communautaire de Niagara
- **What it is:** Niagara's Legal Aid Ontario–funded community legal clinic — free legal help and
  Social Benefits Tribunal representation for people on low incomes.
- **Who runs it:** independent clinic, *"**Funded by Legal Aid Ontario**"* (its own footer).
- **Catchment:** Niagara region; two main offices plus five monthly satellite clinics (below).
- **⚠ DISABILITY HOOK — AN EXPLICIT ODSP AUTO-QUALIFICATION**, verbatim from `/financial-eligibility/`:
  > *"If your **main source of income** is one of the following, then **you qualify financially for
  > our service**: Ontario Works (OW) · **Ontario Disability Support Program (ODSP)** · Old Age
  > Security Pension with Guaranteed Income Supplement · War Veterans' Allowance · Canada Pension
  > Plan (if a CPP application where CPP is the primary source of family income) · Workplace Safety
  > and Insurance Board (WSIB) which are temporary or threatened"*
  **An ODSP recipient does not have to prove income — receipt of ODSP is itself the test.** That is
  the in-scope hook, in the source's own words.
- **Practice areas it names on its own menu:** **Ontario Disability Support Program (ODSP)** ·
  Ontario Works (OW) · **Canada Pension Plan – Disability (CPP-D)** · Human Rights Law · Workers'
  Compensation · Housing Law · Employment and Work · Employment Insurance · **French Language
  Services** · Immigration/Refugee · Small Claims · Tribunals and Courts · Wills and Powers of
  Attorney · Affidavits and Notary Services. **ODSP and CPP-D appeals are both named practices.**
- **⚠ STALE DOLLAR FIGURES ON A LIVE PAGE — do not quote them.** The financial-eligibility page's
  WordPress `modified` is **2019-04-02** and it still prints *"a single person… could have an income
  up to **$21,144** per year… A single parent with two children… up to **$39,143**."* Seven years
  old. **Publish the ODSP/OW auto-qualify (which does not date) and route the income test to a phone
  call.** Method: WordPress REST `modified` field, which gives the age for free.
- **Contact:** **905-682-6635** (intake) · toll-free **1-877-801-5956** · fax 905-732-6133
- **Offices:** **St. Catharines — 8 Church Street, 2nd Floor, St. Catharines, ON L2R 3B3** ·
  **Welland — 15 Burgar Street, Suite 100, Welland, ON**
- **⚠ HOURS THAT WILL CATCH A CAREGIVER OUT**, verbatim: *"Monday to Thursday: 8:30 to noon and
  1:00pm to 4:00pm · **Friday: Offices closed.** Appointments scheduled via telephone from 8:30 to
  noon. · Closed: Weekends and all statutory holidays."* **Closed Fridays** and **closed over
  lunch.** Nobody publishes this in a directory.

### ⚠ THE FIVE SATELLITE CLINICS — the single most useful access fact in this whole modality
`/satellite-offices/` (200, WordPress `modified` **2025-06-09**, site © 2026). Verbatim list, with
the monthly schedule each carries — **all take walk-ins**:

| satellite | address | when |
|---|---|---|
| **Niagara Falls Library** | 4848 Victoria Ave, Niagara Falls, ON L2E 4C5 | **last Thursday of every month** |
| **Community Care of West Niagara** | 4309 Central Ave, **Beamsville** (Lincoln), ON L0R 1B6 | **last Wednesday of every month** |
| **Fort Erie Native Friendship Centre** | 796 Buffalo Rd, **Fort Erie**, ON L2A 5H2 | **first Tuesday of every month** |
| **NCLC – BUSU Legal Clinic** (Brock University) | 1812 Sir Isaac Brock Way, St. Catharines, ON L2S 3A1 | twice a month on a Thursday, **appointment preferred** |
| **Quest Community Health Centre** | 145 Queenston St, St. Catharines, ON L2R 2Z9 | last Thursday of every month |

*"Walk-ins accepted. You can also book an appointment in-advance."* (all but BUSU).
**Beamsville and Fort Erie are exactly the two ends of the region with no ODSP office, no CTC site
and — in Beamsville's case — one ADP vendor and no in-town specialized transit.** A monthly
walk-in legal clinic in those towns is a real, findable, free service and it is invisible from
every directory I checked. **HIGH confidence, HIGH value.**
- **Already carried?** `grep -i 'niagara community legal\|legal clinic' data/` → 0 Niagara matches. **NEW.**
- ⚠ **DOMAIN TRAP:** the clinic is at **`niagaracommunitylegalclinic.COM`**. The `.ca` of the same
  name returns `000` (does not resolve) and `niagaralegal.ca` **301s to a private law firm**
  (`hooshmand.legal`). Publishing either wrong domain sends a caregiver to a paid lawyer.

---

# 8. RESPITE — ⚠ THE PREMISE OF THE QUESTION IS WRONG FOR NIAGARA, AND THAT IS THE FINDING

My brief said *"`respiteservices.com` stopped operating 2025-04-01. Find what Niagara families use
now."* I enumerated the register rather than searching it, and the answer is better than expected:

**`respiteservices.com` still serves a live page (HTTP 200, `/index.html`, © 2025) and that page
PUBLISHES ITS COMPLETE HOST-AGENCY LIST.** Verbatim shutdown notice:
> *"Thank you for your involvement with **RespiteServices.com / SupportYourWay.ca**… Unfortunately,
> **effective April 1, 2025, this site no longer operational**. **The Geneva Centre in Toronto**,
> which has hosted the site since its launch, has made the difficult decision to end their role as
> owner and host of this site. **Please contact your local host agency** for further information
> regarding supports in your community… **alternative solutions are being explored.**"*

### ⚠ NIAGARA WAS NEVER ON THE REGISTRY — a verified absence, at the right grain, by full enumeration
I read **all 16 communities** in the "Contact list of host sites… that have been involved this past
year", not a place-name search of it:
> Algoma (THRIVE Child Development Centre) · Chatham Kent (Community Living Wallaceburg) ·
> Frontenac-Lenox-Addington (CL Kingston & District) · **Halton (Central West Specialized
> Developmental Services)** · Muskoka/Parry Sound & Nipissing (CL North Bay; CL South Muskoka) ·
> Ottawa (Service Coordination Support) · **Peel (Child Development Resource Connection Peel)** ·
> Perth (Family Service Perth-Huron) · **Hamilton (Rygiel Supports for Community Living)** ·
> **Simcoe (Empower Simcoe; Catulpa Community Support Services)** · **York (Your Support Services
> Network)** · Durham (Durham Family Resources) · Sudbury & Manitoulin (Children's Community
> Network) · Thunder Bay (Wesway) · Kenora (Wesway, Rainy River) · Windsor-Essex (Family Respite
> Services Windsor-Essex)

**NIAGARA IS NOT AMONG THEM.** Nor is any Niagara agency.
**So the respiteservices.com shutdown changed nothing in Niagara — because Niagara never used it.**
That is a real answer, it is the opposite of what the question assumed, and it matters directly:
five of this project's six existing areas (Hamilton, Halton, Peel, Simcoe, York) ARE on that list
and lost something on 2025-04-01; **Niagara did not, and a Niagara answer must not inherit the
Hamilton framing.**
- **Grain:** the registry's own complete host list, as published on its own live page, © 2025.
- **Method:** full 16-item enumeration of the register (browser-equivalent fetch + text extraction),
  not a keyword search.
- **Confidence:** HIGH for "Niagara had no host agency on this registry." **MEDIUM** for "no shared
  Niagara respite-worker registry exists at all" — I did not find a Niagara equivalent, but the
  absence of a *second* registry is a weaker claim and I am not asserting it.

### What a Niagara family actually does for respite — the route, assembled first-party
- **Children and youth (under 18):** **Contact Niagara, 905-684-3407** — the access agency that
  routes to the developmental service partners; plus **SSAH** money (administered by **Niagara
  Children's Centre**, 905-688-1890 ext. 121) which explicitly funds *"Respite services and
  supports"* as one of its three eligible categories.
- **Adults (18+):** **DSOHNR 289-477-5305 / 1-877-376-4674 x340** for eligibility → **Passport HN**
  for the money (base **$5,500/yr**, see below) → a provider for the workers.
- **The purchasable layer, named first-party:** **Bethesda Passport Services — Niagara only —
  905.684.6918 ext. 385, AdultFeeForService@bethesdaservices.com**, whose own page lists
  *"Providing respite care for unpaid caregivers"* as a service. Also **Bethesda LifeShare**
  (host-family) and the **Community Response Program's short-term assessment bed / in-bed
  treatment in Vineland** for the crisis end.
- **Out-of-home / overnight respite beds:** ⚠ **NOT SETTLED.** I found the Bethesda treatment and
  assessment beds (clinical, DSO-gated) but **no ordinary overnight respite bed programme in
  Niagara**, and I am flagging that as unknown rather than absent — the five Community Living
  agencies were not swept to their own sitemaps within this pass.

---

# 9. HOTEL DIEU SHAVER — Niagara's rehabilitation hospital, and an ADP-DESIGNATED CLINIC

**⚠ This body was on nobody's list. It surfaced from the ADP vendor registry** (an ADP-registered
communication-aids and hearing-implants site at 541 Glenridge Ave) and turned out to be the adult
half of Niagara's rehab system.

### Hotel Dieu Shaver Health and Rehabilitation Centre
- **What it is, in its own words:** *"a **specialty hospital** that excels in providing
  **rehabilitation and complex care** to thousands of patients **across the Niagara Region**."*
- **Who runs it:** public hospital. **Contact:** **541 Glenridge Avenue, St. Catharines, ON
  L2T 4C2 · (905) 685-1381.** Site © 2026.
- **Which municipalities / catchment:** *"across the Niagara Region"* — its own words, all twelve.
- **Programmes relevant here** (enumerated from its sitemap): Inpatient **High-Intensity
  Rehabilitation**, **Low-Intensity Rehabilitation**, Short-Term Complex Medical Management,
  End-of-Life/Palliative; Outpatient **Augmentative and Alternative Communication Clinic**,
  **Audiology & Hearing Aid Clinic**, **Neurology**, **Orthopedics**, **Parkinson's Rehab Program**,
  **Speech-Language Pathology**, Cancer Rehab, Stroke, South Niagara Health & Wellness.
- **Already carried?** `grep -i 'hotel dieu\|shaver' data/local_resources.csv data/programs.csv` →
  **0 matches. NEW.**

### ⚠⚠ THE AAC CLINIC IS AN **ADP EXPANDED-LEVEL DESIGNATED CLINIC** — the ADP authorizer answer for adults
`/site/outpatient-aac-clinic` — LOADED-OK (200, 68,118 bytes). Verbatim:
> *"**There is no fee for the services provided by the AAC Clinic. We are designated as an
> expanded level clinic by the Assistive Devices Program (ADP).** If eligible, the Ministry of
> Health and Long-Term Care ADP may provide funding assistance for the purchase or lease of
> prescribed communication aids. Funding assistance may also be available through the **Ontario
> Disability Support Program (ODSP)**, extended benefits, and various organizations such as
> **Ontario Federation of Cerebral Palsy** and **ALS Canada**."*

- **Disability hook, verbatim:** *"Adults whose **verbal communication is unreliable, insufficient,
  or not well understood** by others · Adults with **physical difficulties that impede functional
  writing and/or computer use** · Adults whose speech or written communication is **anticipated to
  decline with progression of illness**."*
- **Admission criteria, verbatim:** *"Valid Ontario Health Card · **18 years or older** · Speech
  and/or handwriting does not currently meet daily communication needs (or there is an anticipated
  decline in function)."*
- **Referral:** *"A referral from a **physician or nurse practitioner is required.**"* (Outpatient
  Rehab Referral Form on the page.) **No self-referral.**
- **Team:** SLP, OT, Communication Disorders Assistant, **Equipment Coordinator**.
- **Services include:** face-to-face and written communication assessment; tablets with
  communication software; communication boards; specialised mice/keyboards/**head control/eye
  control**; **device mounting to a wheelchair**; **voice banking and message banking** *"(available
  for qualifying clients only)"*; client and **family/caregiver training**; troubleshooting; and
  re-assessment as needs change. **In-person and remote appointments.**
- **⚠ CONTACT: the AAC department direct line is (905) 685-1381 **x85210** — not the switchboard.**
- **Why this matters:** an adult with ALS, MS, cerebral palsy, a stroke or a progressive condition
  who is losing speech has ONE door in Niagara for a funded communication device, it is free, and
  it needs a doctor's referral. **Together with Niagara Children's Centre's AAC clinic (0–18) this
  completes the region's AAC pathway across the whole age range.**
- **Confidence:** HIGH.

### Audiology & Hearing Aid Clinic — a non-profit hearing-aid dispenser
`/site/outpatient-hearing-aid-clinic` — LOADED-OK. Verbatim: *"**No Referral Needed** — Book
directly with us, no physician referral required"*; *"If you purchase a hearing aid, **your test
fee will be fully reimbursed** and there will be no charge for **annual re-tests during the hearing
aid warranty period**"*; *"**100% of proceeds are reinvested into patient care at Hotel Dieu
Shaver**."* Staffed by *"3 Audiologists, 1 Audiology Assistant, 1 Patient Scheduler"*, registered
with **CASLPO**. **A hospital-run, self-referral, non-profit alternative to the ~40 commercial
hearing vendors in the ADP registry** — worth surfacing precisely because a family comparing
hearing-aid quotes has no idea it exists.

---

# 10. THE THREE SHARED-WITH-HAMILTON ROWS — confirmed, and each gained real depth

### 10a. `loc_dsohnr` — CONFIRMED, and it carries a NIAGARA-SPECIFIC 51-PAGE ARTIFACT
- **Niagara direct line 289-477-5305 CONFIRMED** (Phase A's read of `dsohnr.ca/contact-us/`;
  the page's WordPress `modified` is **2025-10-24**, which dates it).
- **⚠ NEW EXTENSIONS OUR ROW DOES NOT CARRY** (`/our-services`, `modified` 2025-10-24):
  - **Intake and Eligibility team: 1-877-376-4674 x340** — *"Call our Intake and Eligibility team
    if you would like to apply for services."*
  - **Service Navigation: 1-877-376-4674 x212 · servicenavigation@dsohnr.ca**
  - **Housing Navigator: 1-877-376-4674 x255 · housing@dsohnr.ca**
- **⚠ THE AGE RULE, verbatim, and it is a trap families fall into:** *"a person may begin the
  eligibility and application process **as early as age 16**, however, **referrals and service
  registrations for eligible persons cannot be made until the person is 18 years of age or older**…
  Individuals who are 16 and 17 will have to **wait until their 18th birthday**."* Apply at 16; get
  nothing until 18. Our row says "from age 16, confirmed at 18" — correct, but the two-year dead
  zone is not spelled out.
- **⚠ THE "WHILE YOU ARE WAITING" DUTY — the single most actionable sentence on the site**, verbatim:
  > *"There can be a **waiting period** for many services. While people are waiting, their
  > circumstances or needs may change… the person loses their housing support, or **the primary
  > caregiver becomes ill or unable to continue providing care**. In this case, the person or their
  > caregivers are asked to **call the DSOHNR to provide the updated information**"* — DSOHNR then
  updates the record, adjusts referrals, and explores *"any **urgent services** that may be
  available."* And: *"it is important to keep the DSOHNR updated **when the person moves or has a
  new phone number**, so that the DSOHNR can contact them when services become available."*
  **A caregiver whose health deteriorates is supposed to phone x212. Almost nobody knows this.**
- **Passport base amount, first-party:** *"The person is eligible to receive a base amount of
  Passport funding (**currently $5,500**) annually to support their community participation and/or
  respite."*
- **⚠ A NIAGARA-SPECIFIC DSOHNR PUBLICATION, and we hold nothing like it:**
  **`Housing-Resources-Niagara-April-2023.pdf`** — LOADED-OK (200, 1,502,130 bytes,
  `application/pdf`), **51 pages**, title page *"Housing Resources: Niagara Region — Last Updated
  April 2023"*, produced by *"the Developmental Services Ontario Hamilton Niagara (DSOHNR)
  **Housing Navigators**."* Four separate regional editions exist (Niagara, Hamilton,
  Haldimand-Norfolk, Brant) — **the shared row has a per-area deliverable.**
  - **Content check (I did not take the title's word for it):** 60 mentions of "Niagara" vs 11 of
    "Hamilton", with genuinely Niagara-specific content throughout.
  - ⚠ **BUT ITS OWN BOILERPLATE IS WRONG:** the *Niagara* edition's disclaimer still reads *"not
    intended to serve as an exhaustive list of all services offered in **Hamilton**"* and *"intended
    to help individuals with navigating housing and homelessness resources in the **Hamilton**
    Region."* The template was copied and the boilerplate not updated. Content is Niagara; the
    framing text is not. Cite the content, never the disclaimer.
  - Its social-housing pointer for Niagara is **Niagara Regional Housing, `nrh.ca`** — a body we do
    not carry (`grep -i 'niagara regional housing\|nrh.ca' data/` → 0 matches).
  - **From its page 45, "Mental Health and Crisis Services" — Niagara's crisis numbers, first-party
    in a DSO publication:**
    - **C.O.A.S.T. (Crisis Outreach and Support Team) — 1-866-550-5205 ext 1** (independently
      corroborates Phase A's COAST Niagara number, and adds the extension)
    - **Niagara Region Adult Mental Health Services — 1-866-550-5205** — ⚠ **so the Region DOES
      still run adult mental health services**, on the same number as COAST
    - **CMHA Niagara — (905) 641-5222**, `niagara.cmha.ca`
    - **Distress Centre Niagara — FOUR per-area lines:** St. Catharines / Niagara Falls & area
      **905-688-3711** · Port Colborne / Wainfleet & area **905-734-1212** · Fort Erie & area
      **905-382-0689** · **Grimsby / West Lincoln 905-563-6674**
      ⚠ Note the Grimsby/West Lincoln line uses the **905-563** exchange — the same exchange as
      DSBN's separate west-Niagara number (Phase A). **Two unrelated organisations both run a
      separate west-Niagara line.** Phase A called this a telephone-exchange fact rather than a
      service boundary; this is a second, independent instance of it.
  - **Currency caveat:** the guide is *"Last Updated April 2023"* — three years old. Its DSO
    extensions are corroborated by the 2025-10-24 live page; its third-party numbers are not.
    Treat the crisis numbers as leads to confirm, not as verified current.

### 10b. `loc_oh_athome_hnhb` — CONFIRMED; the Niagara office and postal code stand
Phase A's read of `ontariohealthathome.ca/region/hamilton-niagara-haldimand-brant/` gives the
Niagara office as **149 Hartzel Road, St. Catharines, ON L2P 1N6**, one of four HNHB offices.
**I did not re-fetch it** — it is Phase A's evidence and I am not double-counting it as mine.
What THIS modality adds:
- **Ontario Health atHome is named as a REFERRAL SOURCE by Niagara Children's Centre**, verbatim —
  its list of "Physicians or Medical Professionals" who may refer includes *"**Ontario Health at
  Home Care Coordinators**."* So the home-care coordinator is a live route into the CTC.
- **⚠ A STALE LEGACY NAME ON A LIVE THIRD-PARTY PAGE, and it is the same defect class this project
  already recorded against the City of Hamilton.** NCC's School-Based Rehabilitation Services page
  tells parents of private-school and homeschooled children to inquire *"through **Home and
  Community Care Support Services**"* — the retired name. **Both sides quoted**: our row's note
  (2026-08-20) says *"Never repeat the legacy name in an answer"*; NCC's live page still does.
  A Niagara family following NCC's instruction searches a dead brand. The live route is
  **1-833-515-1234**.
- **Do NOT publish 1-866-790-4642 as intake** — it is HNHB patient relations. Re-confirmed as a
  standing caution, not re-verified here.

### 10c. `loc_passport_hn` — CONFIRMED, and there is NO NIAGARA-SIDE PASSPORT OFFICE
- **Answer to my brief's question — "establish whether there is any Niagara-side presence": NO.**
  `passporthn.ca`'s WordPress page index (REST API, 16 pages, all enumerated) contains **no Niagara
  location page**, and the site publishes a single address, **140 King Street East, Suite 4,
  Hamilton, ON L8N 1B2**. **"Administered centrally from Hamilton, no Niagara office" is the real
  answer and it should be recorded as one.**
- **⚠ NEW STRUCTURAL EVIDENCE THAT DSOHNR AND PASSPORT HN ARE ONE OPERATION.** Their two WordPress
  installs return **identical page slugs with identical `modified` timestamps** — `code-of-conduct`
  (2025-11-07), `accessible-customer-services` (2025-11-07), `publications` (2025-11-07), `careers`
  (2026-02-02), `privacy-records-requests` (2026-06-05), `vision-and-mission` (2025-11-07),
  `board-of-directors` (2026-05-04), `about-us` (2025-10-24). **Same multisite, same governance —
  both run by Contact Hamilton.** Method: WordPress REST enumeration of both sites, compared. This
  is a cheap, decisive corroboration of the `parent_org: Contact Hamilton` we already carry.
- **Passport HN's own live pages, all with dates:** `what-is-passport-funding` (2025-06-18) ·
  `i-applied-now-what` (2025-06-18) · `managing-my-funding` (2025-10-24) · `contact-us` (2025-10-24)
  · `events` (2025-06-17). **`last_verified_date` on our row is 2026-06-02 — the oldest of the
  three. This pass re-verifies it to 2026-08-21.**
- **The extensions Phase A found (380 approvals / 381 agency-administered / 383 self-administered,
  local line 905-529-5100) stand** and are not carried in our row.
- **⚠ THE SPLIT A NIAGARA FAMILY NEEDS SPELLED OUT:** eligibility is decided in **Hamilton**
  (DSOHNR); the money is administered in **Hamilton** (Passport HN); **the workers are bought in
  Niagara** (e.g. Bethesda Passport Services, Thorold, 905-684-6918 ext. 385 — *"Passport Services
  are available within the Niagara region only"*). Three steps, two cities.

---

# 11. MCCSS TRANSFER-PAYMENT AGENCIES IN NIAGARA — the five Community Livings, located

Enumerated from **Contact Niagara's own published Developmental Service Partner list** (§3), then
each agency's own site loaded to get an address. Every one of these is an MCCSS-funded adult and/or
children's developmental services agency; **the adult route into all of them is DSOHNR.**

| agency | address | phone | site |
|---|---|---|---|
| **Community Living St. Catharines** | **79 Welland Avenue, St. Catharines, ON L2R 2M8** | **(905) 688-5222** (also 688-9926) | `clstcatharines.ca` — 200 |
| **Community Living Welland Pelham** | **535 Sutherland Avenue, Welland, ON L3B 5A4** (2nd site **800 Niagara Street, Welland, L3C 5Z4**) | **905-735-0081** (also 735-9431, 735-2256) | `clwp.ca` — 200 |
| **Community Living Port Colborne-Wainfleet** | **100 McRae Ave., Port Colborne, ON L3K 2A8** | **(905) 835-8941** (x100 admin; also 835-5515) | `portcolbornecommunityliving.com` — 200. Hours 8:30am–4:00pm |
| **Community Living Fort Erie (CLFE)** | **615 Industrial Drive, Fort Erie, ON L2A 5M4** | **905-871-6770** | `clfe.ca` — 200. Its own menu names **Passport Program**, Residential Services & Supports, Family Support, Community Support, IPRDO |
| **Inclusion West Niagara** (formerly Community Living Grimsby, Lincoln and West Lincoln) | **191 South Service Road (corner of Kerman Ave), Grimsby, ON L3M 4H6** | **905-563-4115** · info@inclusionwestniagara.ca | `inclusionwestniagara.ca` — 200, **© 2026**, publishes a **Strategic Plan 2026-2030** |

### ⚠ A REBRAND, A LIVE SUCCESSOR, AND A STALE LINK ON A LIVE PAGE
**`cl-grimsbylincoln.ca` 301-redirects to `inclusionwestniagara.ca`.** Community Living Grimsby,
Lincoln and West Lincoln now trades as **Inclusion West Niagara**. The old domain still resolves
and forwards, so nothing is broken — but **Contact Niagara's own live partner list still prints the
old name and links the old domain**, and **`clstcatharines.ca/index.php`, also linked from Contact
Niagara, returns a real 404** (the live site is the bare host). Two stale links on the access
agency's own front page. *Registries settle liveness; domain probes don't* — I confirmed the
successor by following the redirect to a live © 2026 site with a 2026-2030 strategic plan, not by
recording a dead domain.
- **Carry both names.** A caregiver told "Community Living Grimsby Lincoln West Lincoln" and one
  told "Inclusion West Niagara" are being sent to the same agency.
- ⚠ **AND IT REFRAMES GRIMSBY.** Phase A established that Grimsby has no OW counter, no recreation
  fee assistance, an explicit refusal on snow clearing, no fixed-route transit and no in-town
  specialized transit. **But the developmental-services agency for the whole west end of the region
  is headquartered IN Grimsby, at 191 South Service Road**, with adult, children's, community
  participation and **Skills to Success employment services**. Grimsby is not empty; it is empty of
  *municipal* programmes. Do not let the municipal picture stand as the whole answer.

### Other partners named by Contact Niagara, dispositions
- **Bethesda Children's Services** — §5 above; Thorold, two sites.
- **Niagara Children's Centre** — §2 above.
- **Niagara Support Services** and **Niagara Training & Employment Agency** — named on Contact
  Niagara's partner list, but **I could not resolve a live first-party site for either**
  (`niagarasupportservices.ca/.com`, `nsscares.ca`, `ntec.on.ca`,
  `niagaratrainingandemployment.com` all returned `000` — no connection, not a 404) and a web search
  for "Niagara Support Services" returned no matching organisation. **Recorded as UNRESOLVED, not
  as defunct.** Per the brief, a failed domain probe is not evidence of death — the next step is a
  **registry** (CRA charity, 211 Central South, Wayback CDX), which I did not get to. **Flagged.**
- **Community Living Niagara Falls / Thorold / Niagara-on-the-Lake:** ⚠ **there is no Community
  Living agency named for Niagara Falls, Thorold or Niagara-on-the-Lake** in Contact Niagara's list.
  The five named agencies cover nine of the twelve municipalities by name. **I did NOT establish who
  covers the other three** and I am not inferring it. Open question.
- Regional resources Contact Niagara names for out-of-area specialist care: **Child Parent Resource
  Institute (CPRI)** (London), **McMaster Child and Youth Mental Health Program**, **Lynwood
  Charlton Centre** (Hamilton).

---

# SUMMARY — candidates by confidence

**HIGH (13):** Niagara Children's Centre (+ its 6 provincial programme roles + the School
Authority) · Contact Niagara · Pathstone Mental Health (intake route) · CSCHN Welland (2 sites) ·
ODSP St. Catharines Local Office · ACSD Hamilton/Niagara Office · the ADP vendor enumeration
(incl. Wainfleet=0 and the region-wide TTY absence) · Hotel Dieu Shaver + its ADP expanded-level
AAC clinic · Niagara Community Legal Clinic + its 5 satellites · Fedcap as Hamilton-Niagara EO SSM
(+ the 2027 re-competition) · Bethesda's Niagara footprint and its 6 programme roles · the five
Community Living agencies · Affiliated Services for Children and Youth (IHP lead).

**MEDIUM (4):** Southern Network of Specialized Care (structure HIGH, currency WEAK — 2017/2021
page dates, rescued by Bethesda's live © 2026 corroboration) · the ADP *authorizer* mapping by
device class (registration ≠ authorizer designation) · Contact Brant as URS lead (single source,
Bethesda's page) · the CSP division of labour between Contact Niagara and NCC.

**LOW / UNRESOLVED (4):** the Employment Ontario **provider** list for Niagara (FEATS unreachable)
· Niagara Support Services and Niagara Training & Employment Agency (domains dead, no registry
check done) · who covers Niagara Falls / Thorold / NOTL for Community Living · out-of-home
overnight respite beds.

## The three most valuable finds
1. **Niagara Children's Centre is the local delivery agent for six provincial programmes**, not one
   — SSAH agency administration, **lead agency for the Preschool Speech and Language Program**,
   Infant Hearing language services, OAP diagnosis, Coordinated Service Planning, SmartStart Hub,
   ICDP (moved to them 2025-04-01), School-Based Rehab and IRSM — **all from ONE site at 567
   Glenridge Ave**, with the real intake number being **905-688-1890 ext. 110**, not reception.
2. **The whole-region ADP picture, quantified from the province's own March-2026 open data:**
   Wainfleet has **zero** ADP vendors of any class, West Lincoln has one, and **not one TTY vendor
   exists anywhere in Niagara** (nearest: Hamilton) — while **one address, 547 Glenridge Ave, is the
   region's only source of limb prosthetics, myoelectric prosthetics AND custom orthotic braces.**
3. **Two independent provincial lookup systems are both broken for the L3J postal code (Lincoln)** —
   MCCSS's office locator returns no ODSP and no ACSD office for it, and Phase A found Ontario
   Health atHome's router has no entry for it at all. Silent failures in two governments' tools for
   the same town.

## Runner-up worth naming
**The Niagara Community Legal Clinic's five monthly walk-in satellites** — including Beamsville and
Fort Erie, the two ends of the region with no ODSP office — free, walk-in, and with an explicit
**ODSP-recipient auto-qualification** on financial eligibility.
