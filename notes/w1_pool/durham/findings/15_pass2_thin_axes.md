# Durham W1 pass 2 — nine thin axes, drilled

**Agent:** `15_pass2_thin_axes`, model `claude-opus-5`. 2026-08-21. No sub-agents.
**Hunt record:** `15_pass2_thin_axes_hunt.md` — **read its first section before this one.** Five of
my nine axes were not thin at all; they were **structurally invisible to the register parser**
(`08_axes_sub_stigma2.md`, 46 KB, every candidate written at `##` where the parser matches `#{3,4}`).
Blocks below marked **[RECOVERED + RE-VERIFIED]** carry that agent's evidence, **re-loaded
first-party by me this session**, re-emitted at a heading depth the register can see.

Axis order as tasked: earlyon-dev · meals · sexuality · dtc/rdsp · service-dogs · military/mfrc ·
francophone · justice · food-security.

---

## ⚠ REGISTER MAPPING — read this before you assume a block is missing

I ran `python3 scripts/w1_extract_pool_candidates.py --area durham --dry-run` against this file.
**13 of my blocks extract as new rows (D174–D186). The rest are suppressed, and the suppressions
split into two kinds. I did NOT rename blocks to force duplicates past the matcher** — that would
manufacture double rows for organisations the register already holds.

**(a) CORRECTLY suppressed — the ORGANISATION is already a register row; my block is an ENRICHMENT
of it, and the orchestrator should attach it there rather than open a new row:**

| my block | attach to |
|---|---|
| Lake Ridge Community Support Services (LRCSS) S.A.F.E. Hub | **D099** Lake Ridge Community Support Services (LRCSS) |
| LRCSS Healthy Sexuality for Adults page defect | **D099** |
| Durham Mental Health Services Justice Initiatives | **D157–D161** (the DMHS cluster) — none of them is the justice line |
| Centres d'Accueil Héritage — Service de jour Oshawa | **D044** Centres d'Accueil Héritage. Oshawa — the row has the body, not the Durham service, address, hours, $17 fee, transport or intake line |
| Canadian Mental Health Association Durham Hub food program | **D043** Canadian Mental Health Association (CMHA) Durham |
| Grandview Kids Preschool Outreach Program (POP) | suppressed by my OWN Grandview PSL block this run — same organisation, two programmes; **both are new programmes on an existing body** |

**(b) FALSELY suppressed — grep-confirmed ABSENT from `durham_pool_v2.csv`, masked by the
matcher's generic-token collision. These are NEW and the orchestrator must add them by hand:**

| my block | grep on the register | what masked it |
|---|---|---|
| **Mobile ID and Benefits Access Hubs (Region of Durham Social Services)** | `benefits access hub` → 0 · `mobile id` → 0 | generic `durham`/`mobile`/`access` co-occurrence |
| **AIDS Committee of Durham Region (ACDR)** | `aids committee` → 0 | lead token `committee` + `durham` |
| **Durham Community Health Centre** | `durham community health` → 0 | lead token `durham` + `health` |
| **Durham Alliance Outreach (DAO)** | `alliance outreach` → 0 | `durham` + `outreach`, masked by *DMHS Indigenous Addiction and Mental Health Outreach* |

**(c) VERIFIED ABSENCES and correction/defect notes are excluded BY DESIGN** — the extractor's
`META` filter drops any heading containing "verified absence", "correction", "could not" and
similar, because an absence is not a candidate. **That is correct behaviour and I have not fought
it**, but it means five real findings in this file will never appear in the register:
the DTC/RDSP absence · the service-dog absence · the no-MFRC-in-Durham absence · the Victim
Services absence · the Durham OW guide-dog-benefit publication gap · the STHS currency doubt.
**They live here and in the hunt record only. Whoever writes the area's absence list must read
this file, not the CSV.**

---

# AXIS 1 — earlyon-dev (was 0 rows)

### Special Connections — the disability-specific EarlyON drop-in, running in four Durham municipalities and named in none of the pass-1 files
- **What it is:** a free, no-registration EarlyON drop-in built specifically for families of
  children with special needs — sensory-sensitive room, other families in the same situation, and
  on-site connection to community agencies. It is a *stream inside* EarlyON, not the generic centre.
- **Who runs it:** delivered under the **Region of Durham**'s EarlyON Child and Family Centres
  system (upper-tier municipal / CMSM), at named school and community-centre sites, by the Region's
  two EarlyON operators (**YMCA Family Support and Enrichment Programs** for the six urban
  municipalities, **Durham Farm and Rural Family Resource** for Uxbridge/Brock).
- **Which municipality:** confirmed running at **Ajax** (Ajax Community Centre, 75 Centennial Rd),
  **Oshawa** (Village Union P.S. — the South Oshawa site, 155 Gibb St), **Whitby**
  (St. Marguerite d'Youville C.S., 250 Michael Blvd — branded *"Special Connections: Sensory
  Experiences"*), and **Scugog** (494 Queen St, Port Perry). Not seen at Pickering, Clarington,
  Brock, Uxbridge in the window I pulled.
- **Catchment:** Durham Region; EarlyON is *"open to all families across the Durham Region"*
  (Region of Durham, EarlyON page). Drop-in — no catchment test at the door.
- **Disability hook:** the Region's own programme description, verbatim: *"**Special Connections
  (birth to 6 years)** — Join us for a **free accessible program for families and children with
  special needs**. We provide a **sensory sensitive, non-judgmental and supportive environment**.
  Come in and engage with families who have similar experiences and gain connections to various
  community agencies."* The same wording is repeated verbatim in each live calendar event.
  ⚠ A **second, differently-named** special-needs stream exists in the same document —
  *"**Connections café (birth to 6 years)** — Join us for a free accessible program for families
  and children with special needs. Families will have the opportunity to connect with each other as
  well as information on community supports and resources. **No registration required, siblings are
  welcome.**"* I did **not** find a live Connections café event in the calendar window I pulled;
  treat it as a published-but-unscheduled sibling programme, not as a second confirmed row.
- **Ages:** birth to 6 years (siblings welcome).
- **Cost:** free. No registration. (A KEyON membership keytag is the sign-in mechanism for all
  Durham EarlyON programmes; it is free.)
- **How to apply:** just attend. Sign-in via **KEyON** (`www.keyon.ca` → Become a Member → pick up a
  keytag at any EarlyON site). Site phones: Ajax 905-619-4565 · Oshawa 905-434-3831 ·
  Whitby 905-666-4794 · Port Perry/Scugog 905-985-2824.
- **URLs:**
  `https://www.durham.ca/en/living-here/earlyon-child-and-family-centres.aspx` — **LOADED-OK**
  (200, 25,592 b, real body). ⚠ **The `/en/….aspx` path that other Durham finders recorded as the
  dead old-site pattern serves a full live page here**; the *new*-pattern
  `https://www.durham.ca/living-here/earlyon-child-and-family-centres/` is the one that **404s**
  (200-with-404-body, "we've launched our new website"). The correct live URL is the `.aspx` one.
  · `https://www.durham.ca/media/2gvfod4j/program-descriptions-2023.pdf` — **LOADED-OK** (200,
  181,851 b, 3 pp., extracted with pypdf); the Region's full EarlyON programme catalogue and the
  source of both quoted descriptions.
  · `https://www.keyon.ca/api/program/calendar-programs?selectedSite=<id>&username=&start=…&end=…`
  — **LOADED-OK** (200, JSON) for all 12 Durham sites; this is where the live dated events are.
- **Contact:** Region of Durham, 605 Rossland Rd E, Whitby L1N 6A3 · **311** in-region ·
  905-668-7711 · 1-800-372-1102 (from the EarlyON page footer).
- **Currency evidence:** **live calendar events dated 2026-08-06, 2026-08-20 and 2026-08-27**
  (Whitby and South Oshawa) pulled from the KEyON API today, each carrying the Special Connections
  description in full, with capacity/participants counters. The programme-description PDF itself is
  older (`/ModDate D:20230602`) — **the currency comes from the calendar, not the PDF.**
- **Confidence:** **high** — two independent first-party artifacts (the Region's catalogue and the
  Region's live booking system), and dated events inside the current month.
- **Modality + provenance:** the Region's EarlyON page → its linked programme-descriptions PDF →
  then the **KEyON Angular SPA's REST endpoints**, found by reading `main.*.js`: an anonymous
  `/api/regions/getregiondropdown` gives `regionId 79 = Durham Region`, `/api/site/getsitesformap`
  gives all **12 Durham EarlyON sites with ids, addresses and phones**, and
  `/api/program/calendar-programs?selectedSite=<id>` returns every dated event with its full
  description. **Zero WebSearch cost.** (Instrument note for the shared brief in the hunt record —
  this endpoint enumerates EarlyON for **every** Ontario region, not just Durham.)
- **Already carried?** `grep -ic 'Special Connections' data/local_resources.csv data/programs.csv`
  → **0 and 0. NEW.** Also 0 in `durham_pool_v2.csv`. ("EarlyON" appears 6× in each data file, but
  as generic EarlyON references, not this stream.)

### Grandview Kids Preschool Speech and Language Program — Durham's MCCSS lead agency for preschool speech, the SmartStart partner pass 1 searched 183 index records for and never located
- **What it is:** Durham's designated preschool speech-and-language program — assessment and
  parent-coaching intervention for communication delay, birth to school entry.
- **Who runs it:** **Grandview Kids** (Grandview Children's Centre), Durham's children's treatment
  centre — charity / provincially-funded, delivered locally. **Grandview is the LEAD AGENCY.**
- **Which municipality:** region-wide, from Grandview's six sites — Ajax (HQ, 1461 Harwood Ave N),
  Oshawa (590 Rossland Rd W), Bowmanville/Clarington (222 King St E), Port Perry/Scugog
  (S.A. Cawker P.S., 16200 Old Simcoe Rd), Whitby (Abilities Centre, 1 Jim Flaherty St).
- **Catchment:** in the source's own words — *"**Geographic Criteria: Children living in Durham
  Region.**"* and *"Grandview Kids is the **lead agency for preschool speech and language services
  in Durham Region**. This program is **one of 30 preschool speech and language initiatives funded
  by Ontario's Ministry of Children, Community and Social Services**."*
- **Disability hook:** *"**Diagnostic Criteria: Concerns with potential delays in expressive and/or
  receptive communication skills.**"* — a communication-delay gate, no diagnosis required. The
  programme's own framing: *"At least 1 in 10 children will require help to develop appropriate
  communication skills."* Named target areas: *"Social Skills · Talking · Understanding of language ·
  Learning to listen – with hearing technology · Articulation/Pronunciation · Fluency · Voice ·
  Feeding/Swallowing."*
- **Ages:** *"**Age Criteria: Preschool children are eligible from birth until the summer before
  they start school.**"*
- **Cost:** not stated on the page — MCCSS-funded, i.e. no fee to the family. ⚠ Flag for the
  verifier: Grandview runs a **separate paid "Purchased Services"** line (page `modified
  2026-08-19`), so a family must be told which door they are being sent to.
- **How to apply:** **self-referral, no doctor needed** — *"Families are able to initiate a
  **self-referral** for speech and language services. **No medical referral is required.**"*
  Referral form at `grandviewkids.ca/refer/`. ⚠ **Dated referral windows are published elsewhere on
  the same site:** *"We are accepting referrals to: Preschool Speech and Language Program (Early
  Years Speech-Language Pathology) for children **born in 2023 or later**. The deadline to refer if
  your child is born in 2023 is **March 1, 2027**."*
- **URLs:** `https://grandviewkids.ca/services-programs/speech-language-pathology/` — **LOADED-OK**
  (200, 426,372 b; 14,209 chars of real prose extracted) · `https://grandviewkids.ca/refer/`
  (WP REST `modified 2026-06-25`) · `https://grandviewkids.ca/services-programs/speech-language-pathology/aac/`
  (AAC child page, `modified 2026-01-08`) · `https://grandviewkids.ca/wp-json/wp/v2/pages?search=speech`
  — **LOADED-OK**, the enumeration route, zero search cost.
- **Contact:** Grandview Kids, 1461 Harwood Ave N, Ajax ON L1T 0R3 · **905-728-1673** (from the
  Phase A contact sheet, `grandviewkids.ca/contact/`).
- **Currency evidence:** WordPress `modified` timestamps on the live pages — the referral page
  **2026-06-25**, AAC **2026-01-08**, plus the future-dated **March 1, 2027** referral deadline.
- **Confidence:** **high.**
- **Modality + provenance:** `grandviewkids.ca` **WP REST** (`wp-json/wp/v2/pages?search=speech`,
  then `/wp-json/wp/v2/search?search=preschool+speech`) — no WebSearch spent. I went looking
  because `02_211index_smartstart_subagent.md` recorded the *"Durham Preschool Speech and Language
  program"* as an **MCCSS-named SmartStart formal partner it could not locate** ("NOT IN THE INDEX",
  183 records over three tokens). **It is not a separate agency — it is a named programme inside
  Grandview Kids**, which is why an agency-name search never found it. That resolves an open
  question in the pass-1 record.
- **Already carried?** `grep -ic 'Preschool Speech' data/local_resources.csv data/programs.csv`
  → 6 and 5 — **but every hit is another area's lead agency** (ErinoakKids/Peel, CTN Simcoe York,
  RVH Barrie, Silver Creek Etobicoke, York EIS, ASCY Hamilton "Early Words"). **No Durham row.
  NEW.**

### Grandview Kids Preschool Outreach Program (POP) — the Special Needs Resourcing arm that goes into the child-care room
- **What it is:** Grandview's clinical team (PT/OT/SLP) goes into a licensed child-care centre to
  support the educators around a specific child, so the child can take part in the program.
- **Who runs it:** Grandview Kids, as one of Durham's **Special Needs Resourcing (SNR)** agencies;
  *"funded through the **Regional Municipality of Durham** by the **Ministry of Education**"*.
- **Which municipality:** region-wide (any licensed child-care program in Durham Region).
- **Catchment:** *"Children attending a licensed child care program **in Durham region** a minimum
  of **two days per week**."*
- **Disability hook:** *"Children who have a **developmental need identified by the child care
  provider**."* ⚠ **READ THE EXCLUSION SHAPE:** the gate is *the provider's* identification, and the
  referral route is *the provider's* too — *"Referrals can be **initiated by the Resource Consultant
  at your child's daycare**."* **A parent cannot self-refer into POP.** That is the single most
  important thing to tell a Durham caregiver about this programme, and it is easy to miss because
  the page reads as parent-facing. A partial parent-side route does exist: *"Your Grandview Kids POP
  Service Navigator can help facilitate discussions… at the request of: **Parents/Legal Guardians**,
  Grandview Kids staff, Other community agencies."*
- **Ages:** preschool in licensed child care; *"School-aged children receiving services from a
  Grandview Kids physiotherapist and/or occupational therapist **may** be eligible."*
- **Cost:** free (Ministry of Education funded through the Region).
- **How to apply:** through the child-care centre's Resource Consultant; or ask the POP Service
  Navigator to open the conversation.
- **URLs:** `https://grandviewkids.ca/services-programs/pre-school-outreach/` — **LOADED-OK**
  (200, 410,636 b; full prose extracted), WP REST `modified` **2026-03-05**.
- **Contact:** Grandview Kids, 1461 Harwood Ave N, Ajax ON L1T 0R3 · 905-728-1673.
- **Currency evidence:** WP `modified` **2026-03-05** on the live page.
- **Confidence:** **high** on the programme; **medium-high** that it is not already covered — pass 1
  names "Grandview Preschool Outreach" inside the SNR *layer* in `08_axes.md` §3's summary table but
  wrote no candidate block for it.
- **Modality + provenance:** `grandviewkids.ca` WP REST enumeration.
- **Already carried?** `grep -ic 'Preschool Outreach' data/local_resources.csv data/programs.csv`
  → **0 and 0. NEW.**

---

# AXIS 2 — meals (was 0 rows)

### Community Care Durham Meals on Wheels — the region's Meals on Wheels, and its own fact sheet says the target population is "Seniors and Adults (16 +)"
- **What it is:** hot and frozen meals delivered to the door by volunteers, with a wellbeing check
  on every delivery. Region-wide.
- **Who runs it:** **Community Care Durham (CCD)** — a multi-service registered charity;
  *"CCD is a multi-service registered charitable organization providing a broad range of support
  services for **individuals over the age of 16** and their caregivers."*
- **Which municipality:** **all eight.** Offices: Pickering/Ajax (1420 Bayly St #6, 905-837-0896) ·
  Whitby/Oshawa (20 Sunray St #1, 905-430-1506) · Clarington (2440 Hwy 2 #1, inside the Garnet B.
  Rickard Rec Complex, Bowmanville, 905-623-8210) · Port Perry/Scugog (16100 Old Simcoe Rd,
  905-985-2294).
- **Catchment:** the fact sheet's **Program Locations** field reads simply *"Durham Region"*.
  ⚠ **One real geographic edge, published:** *"Hot Meals are available Monday to Friday and are
  delivered between 11 a.m. and 1 p.m. Please note: **Brock Township delivers hot meals on
  Wednesdays only.**"* A Brock family gets one hot-meal day a week, not five.
- **Disability hook:** the fact sheet's own target-population line is **"Meals on Wheels —
  Seniors and Adults (16 +)"**. **That is the whole point of this row: it is NOT a seniors-only
  service**, which is what the axis was checking, and the agency-level statement backs it
  (*"individuals over the age of 16 and their caregivers"*). The web page adds *"**You don't need to
  meet any requirements to get started.**"* ⚠ Read honestly: there is **no disability-specific
  eligibility clause**. The hook is (a) the explicit 16+ non-seniors framing, (b) that the whole
  agency is built around people with health-related support needs and their caregivers, and
  (c) the clinical diet range below, which is what makes it usable by a disabled care receiver.
- **Ages:** **16 and over** (per the fact sheet's own population line).
- **Cost:** **Hot meals $12.00** (4 oz protein, entrée, soup, bun, dessert). **Frozen packages:**
  $63.00 (7 entrées) · $62.50 (5 entrées + 5 sides) · $80.50 (7 entrées + 5 sides) · $80.00
  (5 entrées + 10 sides); extra entrée $9.00, extra side $3.50. **"Delivery (no charge) — Meals are
  delivered by one of our friendly volunteers at no charge."** Payment is processed on the last
  business day of the month for the previous month.
- **How to apply:** you must be a registered CCD client first — call **1-888-255-6680** or book a
  telephone intake at `https://search.caredove.com/service/23895/request`. Existing clients order
  online or by phone; automatic recurring delivery plans are available. Frozen orders by **noon
  Wednesday** for the following week. Cancellations need **two business days'** notice.
  ⚠ **A published eligibility condition worth carrying:** *"Individuals must provide **daytime
  emergency contact information** to receive hot meals"* and *"**Clients must be at home to receive
  delivery.**"*
- **URLs:** `https://www.communitycaredurham.on.ca/services/meals-on-wheels/` — origin **403s to
  `curl`** (Cloudflare); **LOADED-OK via `https://r.jina.ai/https://…` (22,534 b of real body)** ·
  **`https://www.communitycaredurham.on.ca/wp-content/uploads/2026/04/COM_DOC_MOW-Fact-Sheet-2026-04-06.pdf`
  — LOADED-OK directly (200, 174,250 b, application/pdf, 2 pp., extracted with pypdf).** ⚠ Note the
  asymmetry for the next agent: **the HTML 403s but the PDF in `/wp-content/uploads/` serves
  cleanly to plain `curl`.** · `https://www.communitycaredurham.on.ca/services/` LOADED-OK via proxy.
- **Contact:** **1-888-255-6680** (single regional intake line) · office addresses above ·
  `https://www.communitycaredurham.on.ca/contact-us/`.
- **Currency evidence:** the fact sheet's **own filename and content date: `2026-04-06`**, uploaded
  under `/uploads/2026/04/`, carrying current 2026 prices to the cent. Strongest possible currency
  for this axis.
- **Confidence:** **high.**
- **Modality + provenance:** own-site read of the provider that would run this if anyone did →
  its `/services/` menu → the Meals on Wheels page → **its linked dated fact-sheet PDF, which is
  where the population line and the Brock limitation live and where the web page does not state
  them.** No WebSearch spent.
- **Already carried?** `grep -ic 'Community Care Durham' data/local_resources.csv data/programs.csv`
  → **0 and 0. NEW.** (`Meals on Wheels` matches 4 and 11, all other areas' providers.) ⚠ CCD spans
  many axes of this sweep (adult day program, assisted living, personal support and caregiver
  relief, transportation, WeConnect, Community Food Box, Meals on Wheels) — **de-duplicate at the
  ORGANISATION level, not the programme level.**

---

# AXIS 3 — sexuality (was 0 rows; ⚠ stigmatised class, own-site read mandatory)

### Lake Ridge Community Support Services (LRCSS) S.A.F.E. Hub — Durham's only sexuality-and-relationships service for autistic and intellectually disabled people, and it appears in no index **[RECOVERED + RE-VERIFIED]**
- **What it is:** a whole service line — clinician-delivered (ABA) sexuality, relationships and
  puberty education for autistic people and people with intellectual disabilities, in three
  delivery modes: 1:1, peer groups, and caregiver/mediator training.
- **Who runs it:** **Lake Ridge Community Support Services (LRCSS)**, a Whitby charity and Ontario
  Autism Program provider. ⚠ **NAME TRAP: this is NOT Lakeridge Health** (the hospital corporation,
  which other Durham finder files carry). The two names differ by one space.
- **Which municipality:** delivered in person at **Whitby** — 900 Hopkins Street, Unit 8. The free
  stream is gated on residence anywhere in Durham Region (all eight municipalities).
- **Catchment:** in the source's words — *"For DSO-eligible clients **residing in the Durham
  Region** make a referral through Developmental Services Ontario (DSO) at 1-855-277-2121"*; and
  *"For non-DSO eligible clients or those **residing outside of the Durham Region**, a group fee
  applies."* **The catchment is not a wall, it is a price.**
- **Disability hook:** verbatim from the S.A.F.E. Hub page — *"S.A.F.E. Hub Groups offers
  **autistic individuals and those with intellectual disabilities** a secure and collaborative space
  to learn about healthy sexuality topics amongst their peers. All our groups are facilitated by
  qualified clinicians… **Each of our services is provided by Registered Behaviour Analysts (RBAs)
  qualifying in Certified Behavioural Sexology (CBS)**."* Programme eligibility: *"Participants must
  be **18 years and older with intellectual/developmental disabilities (ID) or a diagnosis of autism
  spectrum disorder (ASD)**."*
  ⚠⚠ **READ THE EXCLUSION, NOT ONLY THE INCLUSION.** The group stream publishes an *"Individual
  Skill Requirements"* gate: *"Joint attention skills · Discrimination skills · Echoic skills ·
  Motor imitation skills · Ability to follow common 1-step instructions · **Participate in session
  with limited caregiver assistance** · **Safety concerns and challenging behaviour are low**
  and/or caregivers are able to safely manage any challenging behaviour."* **A person who needs a
  support worker in the room, or whose behaviour is not "low", is excluded from the groups** — the
  1:1 stream is their route, and it starts at **$7,079.29**.
- **Ages:** the adult groups are **18+**; the hub as a whole covers *"youth, teens and adults"* —
  **The Growth Zone: Puberty for Youth** is a 4-week youth group, and LRCSS publishes both
  `/kids-groups` and `/adult-groups`.
- **Cost:** groups **FREE with a DSO Central East referral**; otherwise **$854.20** (9-week Dating
  101 / Healthy Relationships) or **$975.83** (10-week Healthy Sexuality). 1:1 assessment and
  treatment **from $7,079.29**. **The DSO referral is worth roughly $850–$7,000 to a family** —
  that is the single most useful sentence to give a Durham caregiver about this service.
- **How to apply:** free stream — call **DSO Central East, 1-855-277-2121**. Fee stream — LRCSS
  Service Navigator. Named programme contact: **Natalie Driscoll, 343-227-6822,
  adultgroups@lrcss.com**. Main line **905-666-9688**, lrcss@lrcss.com.
- **URLs:** `https://www.lrcss.com/safe-sexuality` — **LOADED-OK re-verified today (200, 93,876 b;
  full hub prose, the three service modes and the $7,079.29 figure all read from the body)** ·
  `https://www.lrcss.com/sitemap.xml` — **LOADED-OK (200, 62,340 b, 1,007 URLs)**, which enumerates
  the whole line: `/healthy-sexuality-for-adults` · `/dating101-for-adults` · `/healthy-relationships`
  · `/puberty` · `/lasting-friendships` · `/internet-safety` · `/adult-groups` · `/kids-groups` ·
  `/group-programs`, plus an event page `/events/more-than-friends-sexuality-intimacy-amp-asd`.
- **Contact:** **900 Hopkins Street, Unit 8, Whitby ON L1N 6A9 · 905-666-9688 · lrcss@lrcss.com**
  (read off the S.A.F.E. Hub page footer today). Hours Mon–Thu 8:30–19:30, Fri 8:30–16:00.
  Programme-specific: 343-227-6822 / adultgroups@lrcss.com.
- **Currency evidence:** **future-dated cohorts with registration deadlines**, taken from the
  programme pages: Dating 101 sessions **9 Sep – 28 Oct 2026** (mediator training 2 Sep 2026);
  Healthy Relationships **16 Dec 2026 – 10 Feb 2027**; Healthy Sexuality **12 Jan – 16 Mar 2027**.
  ⚠ **Time-critical:** the Dating 101 DSO registration deadline (**19 Aug 2026**) has just passed as
  of today, 21 Aug 2026.
- **Confidence:** **high.**
- **Modality + provenance:** [RECOVERED] from `08_axes_sub_stigma2.md` (found there by own-site read
  after the Central East Healthline's nodes 10096 Sexual Health Clinics, 10455 LGBTQ+ and 402613
  Family Planning returned it in none of them). **Re-verified by me today**: hub page and sitemap
  both re-loaded first-party.
- **Already carried?** `grep -ic 'Lake Ridge Community' data/local_resources.csv data/programs.csv`
  → **0 and 0. NEW.**

### LRCSS Healthy Sexuality for Adults page defect — carry the Eligibility block, not the "Who Should Join" bullet
- **What it is:** not a candidate — a **flag for the verifier**. The Healthy Sexuality page lists
  under *"Who Should Join?"*: *"Adults with autism or intellectual disabilities **who struggle with
  anger management**."* LRCSS runs a **separate** `/handling-anger` group; the clause is
  transposed from it and contradicts the same page's Eligibility block, which imposes no such
  condition.
- **Confidence:** medium-high that this is a copy-paste error. **Do not write a row that says this
  programme is for people with anger-management difficulties.**
- **Already carried?** n/a — defect note.

---

# AXIS 4 — dtc/rdsp (was 0 rows)

### Mobile ID and Benefits Access Hubs (Region of Durham Social Services) — the closest thing Durham has to a local DTC/CDB helper, and it travels to Cannington **[RECOVERED + RE-VERIFIED]**
- **What it is:** a travelling one-stop event where several providers sit in one room so a resident
  can get ID, file taxes, open an RESP/Canada Learning Bond and **apply for federal disability
  benefits** in one visit.
- **Who runs it:** **Region of Durham, Social Services** (upper-tier municipal), with Service
  Canada and community agencies on site.
- **Which municipality:** rotates — the current page names **Oshawa**, **Bowmanville
  (Clarington)**, **Ajax**, **Pickering** and **Cannington (Brock)** among others.
- **Catchment:** Durham Region residents.
- **Disability hook:** verbatim — *"**Service Canada can help with Canada Disability Benefit and
  Canadian Dental Care Plan applications**"* (offered at all hubs); and *"Eligible seniors, children
  under 18, and **adults with a valid Disability Tax Credit certificate** who have received a letter
  in the mail from the government of Canada can get help at a hub to sign-up for this benefit."*
  Also on every hub menu: *"Learn about benefits that can boost your income, such as … **Disability
  Benefits**"* and *"**Accessing food/learning about food banks**"*.
- **Ages:** no age gate on the hub. The CDB stream is federally **18–64**, which sits inside the
  project's 0–65 population.
- **Cost:** free.
- **How to apply:** attend; some hubs require registration for the tax-filing stream.
- **URLs:** `https://www.durham.ca/living-here/living-with-low-income/id-and-benefits-access-hubs/`
  — **LOADED-OK re-verified today (200, 160,194 b of real body; the accordions and the
  services-by-hub table are all present in the served HTML — Umbraco renders server-side)** ·
  `https://www.durham.ca/living-here/living-with-low-income/disability-tax-credits-and-benefits/`
  — **LOADED-OK re-verified today (200, 141,744 b)**.
- **Contact:** Region of Durham, 605 Rossland Rd E, Whitby L1N 6A3 · **311** in-region ·
  905-668-7711 · 1-800-372-1102.
- **Currency evidence:** the page names **"Fall Hub events … October and November 2026"** —
  future-dated; and the DTC page's CDB text references the **2026-2027** eligibility review and the
  **April 30** filing deadline.
- **Confidence:** **high.**
- **Modality + provenance:** [RECOVERED] from `08_axes_sub_stigma2.md`; **both Region pages
  re-loaded first-party by me today.**
- **Already carried?** `grep -ic 'benefits access hub' data/local_resources.csv data/programs.csv`
  → **0 and 0. NEW.**

### ✅ VERIFIED ABSENCE — no Durham agency helps a family FILL IN a T2201 or OPEN an RDSP **[RECOVERED + RE-VERIFIED, and the decisive quote re-read today]**
- **Grain:** the whole Region of Durham (all eight municipalities), on the narrow question the axis
  asks — a **local body that sits with a family and completes the Disability Tax Credit form or
  opens the Registered Disability Savings Plan**.
- **Method:** the Region's own DTC page read in full (browser-equivalent `curl --compressed`, real
  body quoted below); own-site reads of the plausible provider set; the Central East Healthline
  taxonomy, which **has no leaf for this at all**.
- **The decisive evidence is the Region's own page, which answers the question by pointing OUTSIDE
  Durham.** Re-read today, verbatim: *"It can be **challenging to apply** for the Disability Tax
  Credit, but there are **organizations funded by the federal government** to provide accessible,
  individualized disability benefits navigation support on a one-to-one basis."* It then names
  **seven bodies, not one of them in Durham or even in the GTA**: Canadian Association of the Deaf ·
  Disability Alliance British Columbia / Disability Alliance Canada · Inclusion Canada · Indigenous
  Disability Canada / BCANDS · Mood Disorders Society of Canada · **Plan Institute** · Vision Loss
  Rehabilitation Canada. **The Region of Durham, asked where to get DTC help, names no local agent.**
- **Provider set read, and what each returned:** **Durham Community Legal Clinic** — full published
  practice list (`/services/dclc-legal-specific-services/`, `modified 2026-06-02`): ODSP, CPP,
  Ontario Works, employment, notarizing, IPV/sexual assault, POA and guardianship — **DTC and RDSP
  are not on it** (ODSP and CPP-D appeal representation IS, and that is a separate real service).
  · **Community Development Council Durham** — all 44 `wp-json` pages enumerated; **no tax or DTC
  page.** · **North House** (north Durham) — runs `/income-tax/` and `/tax-prep/` (CVITP filing),
  **not DTC.** · **Grandview Kids** — `wp-json` search for "disability tax credit" returned three
  irrelevant hits. · **Durham Family Resources / DAFRS** — ⚠ **BLOCKED, NOT ABSENT: `dafrs.com`
  returns a Cloudflare "Just a moment…" interstitial. I re-probed it today and got the same
  (403, 5,463 b, title "Just a moment...").** This is the one unclosed hole in the provider-set leg
  and it needs a real browser.
- **"No programme keyed to disability" ≠ "no help available".** A Durham family has (a) the
  **CVITP tax-clinic network**, which is what actually converts a DTC certificate into money;
  (b) **Service Canada staff on site at the Region's own ID and Benefits Access Hubs** handling
  **Canada Disability Benefit** applications; (c) the seven federally-funded national navigators the
  Region names. **What does not exist locally is a person in Durham who fills in the T2201 with you.**
- ⚠ **This absence is WEAKER than it would have been before 2026-08-21.** DTC help is never a
  taxonomy leaf and never a programme title — it is a line inside another agency's service
  description, i.e. exactly the eligibility-prose layer the banned index reached and no replacement
  instrument does.
- **Confidence:** medium-high as an absence — the decisive artifact is the Region's own page, but
  one provider (DAFRS) is unread.
- **Already carried?** n/a — absence.

### CVITP community volunteer tax clinics in Durham — Whitby and Oshawa have no community tax clinic at all
- **What it is:** not an organisation — a **quotable coverage gap** in the supporting layer, from
  `durham.ca/living-here/living-with-low-income/file-your-taxes/`. Community CVITP clinics exist in
  **Ajax** (CADJPro, virtual, year-round; Diverse Financial Group, weekends Feb–Jun 2026),
  **Clarington** (AL-IKRAM Foundation, Newcastle, Sundays Mar–Dec 2026), **north Durham**
  (North House, Uxbridge, drop-off Mar–Nov 2026, serving Brock/Scugog/Uxbridge) and **Pickering**
  (Muhammad's Community Tax Clinic, Tuesday mornings Apr–Nov 2026).
- **Disability hook:** the published "simple return" definition includes income from *"Benefits such
  as Canada Pension Plan, **Disability**, Canada Child Benefit, Employment Insurance or Ontario
  Works"*; thresholds 1 person **$40,000** · 2 **$55,000** · 3 **$60,000** · 4 **$65,000** ·
  5 **$70,000**.
- **The gap:** **Whitby and Oshawa list NO community clinic** — only the Ontario Works IESD
  drop-off clinic, which is for OW recipients. **A person on ODSP rather than OW, living in Whitby
  or Oshawa, has no listed clinic in their own town.** Brock and Scugog are covered only by a
  drop-off in Uxbridge.
- **Confidence:** medium-high. **Modality + provenance:** [RECOVERED] from `08_axes_sub_stigma2.md`.
- **Already carried?** 0 hits — this is a routing fact, not a row; recorded so the axis is not read
  as settled.

---

# AXIS 5 — service-dogs (was 0 rows)

### Lions Foundation of Canada Dog Guides — free assistance dogs for Durham families; I re-derived the live programme page and the published ages differ from what pass 1 carried **[RECOVERED + RE-VERIFIED]**
- **What it is:** Canada's largest assistance-dog school; **seven programmes**, dogs placed free of
  charge, residential training in Oakville.
- **Who runs it:** Lions Foundation of Canada Dog Guides (charity), Oakville. **Serving Durham from
  outside it — explicitly in scope under the finder brief.**
- **Which municipality:** all eight — the service is national; the training campus is at
  **152 Wilson Street, Oakville ON L6K 0G6**.
- **Catchment:** *"All of Canada"* (Central East Healthline record, which files the body under both
  Durham West and Durham North East as providing service to Durham).
- **Disability hook:** first-party, from the programme page I re-derived — *"We train and provide
  Dog Guides for **people living with disabilities** across seven different program areas."*
  **Hearing** — *"Canadians (16+ years) who are **deaf or hard of hearing**"*; **Seizure Response**
  — *"Canadians (**14 years or older**) diagnosed with **intractable epilepsy**"*; **Service** —
  *"Canadians (**14+ years**) who have a **physical or medical disability**… trained to retrieve
  objects, open and close doors and appliances, and get help by barking or activating an alert
  system"*; **Autism Assistance** — *"**children (ages 3-12)** on the autism spectrum"*;
  **Diabetes Alert** — *"Canadians (**14+ years**) who have **type 1 diabetes**"*; **Canine Vision**
  — *"Canadians (**14+ years**) who are **blind or visually impaired**"*; **Facility Support** —
  for professional agencies, not individuals.
- **Ages:** ⚠⚠ **CORRECTION, both sides quoted.** `08_axes_sub_stigma2.md` recorded, from a search
  leg, *"Autism Assistance 3–12 only, **Seizure Response 10+**"*. **The organisation's own current
  programme page says Seizure Response is "14 years or older"**, not 10+. Autism Assistance 3–12 is
  confirmed. **Carry 14+, and carry the 3–12 autism ceiling as a real and non-obvious exclusion** —
  a Durham parent of a 13-year-old autistic child cannot apply to that programme.
- **Cost:** **free of charge** (handlers may fundraise); residential training in Oakville, follow-up
  care provided. **A placement worth tens of thousands of dollars; the family's only cost is
  getting to Oakville.**
- **How to apply:** *"1. Online application by applicant 2. Online application completed by
  **physician** 3. Placed on wait list if necessary."* Wait *"often between 4 months – 1.5 years."*
- **URLs:** ⭐ `https://www.dogguides.com/get-a-dog-guide/` — **LOADED-OK (200, 44,428 b), and this
  is the page pass 1 could not find**: it recorded `https://www.dogguides.com/programs/` as a
  **404** and left the child pages un-derived. I re-confirmed `/programs/` and `/our-programs/`
  both **404** and located the live path off the homepage nav. `https://www.dogguides.com/` —
  LOADED-OK (200, 252,377 b). `centraleasthealthline.ca/displayService.aspx?id=13414` — the Durham
  catchment record.
- **Contact:** 152 Wilson St, Oakville ON L6K 0G6.
- **Currency evidence:** the live site is running "The Difference Campaign" as its homepage title
  today, and the seven-programme page is the current published route.
- **Confidence:** **high** now (pass 1 rated medium-high because it never reached a first-party
  programme page; I did).
- **Modality + provenance:** [RECOVERED] from `08_axes_sub_stigma2.md`, **URL re-derived and ages
  corrected first-party by me today** off `dogguides.com`'s homepage link set.
- **Already carried?** `grep -ic 'Lions Foundation' / 'Dog Guides' data/local_resources.csv
  data/programs.csv` → **0 for the organisation. NEW.** (`data/programs.csv` carries
  `prog_toronto_guide_dog_benefit`, a City of Toronto OW cash benefit, and `data/local_resources.csv`
  carries `loc_cope_service_dogs` — neither is this body.)

### ✅ VERIFIED ABSENCE — there is no service-dog organisation based in Durham Region **[RECOVERED]**
- **Grain:** an organisation **located in** any of the eight municipalities that trains, funds or
  supports service-dog handlers.
- **Method:** (a) Central East Healthline taxonomy node **10977 "Service Animals"**, both region
  slugs — the *located-in* run is **empty in both**; all four records are filed as *"located outside…
  but provide service to"*; (b) the provider registry *Service Dog Providers in Ontario* (PDF, read
  as text), which lists the five CAGADS-supported Ontario training programmes and **none is in
  Durham**; (c) a targeted search across Oshawa/Whitby/Bowmanville/Pickering that surfaced only
  commercial obedience trainers and the Ontario SPCA Durham Region Animal Centre — none of which
  trains or places assistance dogs, and private businesses are out of scope.
- **"No organisation here" ≠ "no dog available":** every Durham family is served free by
  province-wide bodies. **The absence is of a local body, not of the service.**
- ⚠ **Registry caveat:** the provider PDF is dated **October 2019** — STRONG for existence and
  catchment, **WEAK for currency**. ⚠ Weakened by the 211 ban in the usual way: a handler-support
  group hosted inside another agency carries its hook in eligibility prose only.
- **Confidence:** medium-high. **Already carried?** n/a — absence.

### ⚠ Canadian Guide Dogs for the Blind — an unsettled Durham catchment, both sides quoted **[RECOVERED]**
- **What it is:** a flagged contradiction, **not an assertion**. The Central East Healthline lists
  Canadian Guide Dogs for the Blind (4120 Rideau Valley Dr N, Manotick, 613-692-7777) under node
  10977 for **both** Durham slugs as *"located outside of Durham … but provide service to"* Durham.
  The provider registry says its catchment is *"**200 km radius of Ottawa** (about as far West as
  Kingston)"* — **Durham is roughly 350 km from Ottawa and well west of Kingston.**
- **Disposition:** the two sources disagree and this was **not settled**. **Do not carry CGDB as a
  Durham-serving body on the healthline's word alone.**
- **Confidence:** low (as a candidate). **Already carried?** 0 hits.

### ⚠ Durham's OW page omits a MANDATORY disability benefit — the guide/service-dog allowance **[RECOVERED]**
- **What it is:** a correction-shaped finding, both sides quoted, **not yet verified for Durham**.
  `data/programs.csv` carries `prog_toronto_guide_dog_benefit`: *"If someone in your household
  receives Ontario Works and has a specially trained guide, hearing or service dog, the City pays
  **$84 a month** toward the dog's care — no receipts required. **This is a MANDATORY benefit, not a
  favour: if it is refused, the refusal can be appealed.**"* Authority: **O. Reg. 134/98 s.55**.
- **What Durham publishes:** `durham.ca/living-here/ontario-works-social-assistance/additional-benefits/`
  lists Dental · Prescription medication · Vision · Diabetic/surgical supplies · Education ·
  Recreation subsidy · Travel and transportation for medical purposes · Extended health benefits.
  **The guide/service-dog benefit is not on the list**, and it is nowhere else on `durham.ca`.
- **The careful inference:** s.55 binds every Ontario delivery agent, so a Durham OW recipient with
  a certified service dog is **entitled** whether or not the Region advertises it. **The gap is one
  of publication, not of entitlement** — which is exactly the kind of thing this product exists to
  tell a family. ⚠ **The current Durham amount is NOT verified. Do not clone Toronto's $84 into a
  Durham row without a call to Durham OW (905-666-6239 / 311).**
- **Confidence:** medium — high that Durham does not publish it, unverified that Durham pays it.
- **Already carried?** the Toronto row is; a Durham row is not.

---

# AXIS 6 — military / MFRC (was 0 rows)

### Toronto Military Family Resource Centre — its published area of responsibility names Durham Region, and Durham has its own CAF unit in Oshawa
- **What it is:** the Military Family Resource Centre for the whole GTA — family services, child
  care help, deployment support, veteran family programme, and a dedicated disability stream for
  military-connected children and youth.
- **Who runs it:** Toronto MFRC, within **CFMWS / Canadian Forces Morale and Welfare Services**
  (federal, delivered locally). **Serving Durham from outside it — explicitly in scope.**
- **Which municipality:** **all eight** are inside the catchment; the centre itself is in Toronto
  (Denison Armoury / Garrison Toronto). ⚠ **No MFRC and no base is located in Durham** — see the
  verified absence below.
- **Catchment:** first-party, re-read today, verbatim: *"**The area of responsibility for the
  Toronto MFRC spans the Greater Toronto Area and includes the City of Toronto and the Regions of
  Halton, Peel, York, and Durham.** Our CAF community includes **Regular and Reserve Force members,
  Veterans, Defence Team civilian employees, and their families.**"*
- **Disability hook:** CFMWS publishes a standing family-support section titled **"Families with
  Children & Youth with Disabilities"** in the same navigation, alongside Elder Care, Caregivers and
  the **CAF Long Term Disability Insurance** page. The MFRC is the local delivery door to those.
  ⚠ Read honestly: the MFRC's *own* eligibility is military-connection, not disability — the
  disability hook is the programme stream inside it, and the reimbursement grant below.
- **Ages:** no age gate on the MFRC. Its CAF community list names **The Ontario Regiment (33 CBG)**
  — the Oshawa armoury — so Durham residents are inside the community by unit as well as by
  geography.
- **Cost:** free.
- **How to apply:** contact the Toronto MFRC through `cfmws.ca/toronto`; the **Family Information
  Line** is the national 24/7 door.
- **URLs:** `https://cfmws.ca/toronto/welcome-to-toronto/about-the-greater-toronto-area` —
  **LOADED-OK (200, 35,263 b), and this is the page carrying the Durham sentence** ·
  `https://www.cfmws.ca/toronto` — LOADED-OK (200, 261,333 b). ⚠ **Instrument note: the obvious
  guesses `/toronto/about`, `/toronto/about-us`, `/toronto/contact-us`, `/toronto/our-community`
  and `/toronto/who-we-are` ALL 404.** The catchment statement lives under `/welcome-to-toronto/`.
  ⚠ `torontomfrc.ca` and old `cafconnection.ca` deep links redirect into `cfmws.ca` — **a 404 on an
  old MFRC link means "URL moved", never "programme ended".**
- **Contact:** via `cfmws.ca/toronto`; site feedback address `web@cfmws.com`.
- **Currency evidence:** the page is the current live CFMWS estate and its CAF community list is
  present in the served body today; the linked Support Our Troops grant (below) publishes
  **FY2026-27** application windows.
- **Confidence:** **high** on catchment; **medium-high** as a shippable row, because the disability
  hook is a stream inside a military-eligibility service rather than a disability eligibility.
- **Modality + provenance:** [RECOVERED] from `08_axes.md` §17 (which found it and was then
  **suppressed by the register's duplicate matcher** — see the hunt record). **Catchment sentence
  and CAF unit list re-read first-party by me today.**
- **Already carried?** `grep -ic 'MFRC' data/local_resources.csv` → 1 hit, and it is
  **`loc_borden_mfrc` — CFB Borden, `service_area` Simcoe-only.** **Toronto MFRC is NEW**, and the
  Borden row does not cover Durham.

### Support Our Troops — National Child and Youth Disability Reimbursement Program — up to $2,500 per child per year, with three dated windows, and it EXCLUDES the three things a caregiver expects
- **What it is:** a national charitable reimbursement fund for assessments, therapies and equipment
  that help a CAF member's school-aged disabled child access their education.
- **Who runs it:** **Support Our Troops** (the CAF's official charity, within CFMWS) — federal
  charity, delivered nationally, reaching Durham through the Toronto MFRC community.
- **Which municipality:** all eight (national programme).
- **Catchment:** Canada-wide; Durham CAF families qualify by membership, not by address.
- **Disability hook:** verbatim — *"provides financial reimbursement (**up to a total of $2,500 per
  applicant per fiscal year**) for **assessments/therapies and/or equipment to assist dependent
  school-aged children with disabilities access their education**."* Eligibility: *"**Currently
  serving Regular and Reserve Force CAF members with dependent school-aged children with
  disabilities** who require accommodations to access their education. Dependent school-aged
  children must be enrolled in an accredited elementary or secondary school or following a
  homeschool program. Additional populations will be considered on a case-by-case basis."*
- **Ages:** school-aged dependants (elementary or secondary, or homeschooled).
- **Cost / value:** **up to $2,500 per child per fiscal year** — split as **up to $1,500 for
  assessments/therapies** and **up to $1,000 for equipment**, in each case *"not already covered by
  insurance"*, one reimbursement per category per child per year.
  ⚠⚠ **The exclusions are the story.** *"This program is **entirely funded by charitable donations**,
  submissions are accepted **only while funding is available**"*, and reimbursement is capped per
  window *"or until the **maximum funding amount for the application window is reached**, whichever
  comes first."* **There is no pre-approval** — *"all required validating documents and paid invoices
  must be submitted together"*, i.e. **the family pays first and claims after.** A caregiver who
  reads "$2,500 for a disabled child" and expects camps, respite or tutoring will be disappointed:
  the fund is scoped to education access.
- **How to apply:** inside a published window, with paid invoices. **Application Window 1:
  15 June – 3 July 2026 (closed). Window 2: 15 October – 5 November 2026. Window 3: 15 February –
  5 March 2027.** Receipts dated any time in the fiscal year from **1 April 2026** are accepted.
- **URLs:** `https://supportourtroops.ca/Get-Support/Special-Needs-Grant` — **LOADED-OK (200,
  28,464 b; serves the National Child and Youth Disability Reimbursement Program page)**.
  ⚠ **URL-shape warning: the path still says `Special-Needs-Grant` while the programme is named
  "National Child and Youth Disability Reimbursement Program" — a name/path mismatch that makes
  this findable by neither name alone.**
- **Contact:** through `supportourtroops.ca/Contact-Us` or the Toronto MFRC.
- **Currency evidence:** **three future-dated FY2026-27 application windows on the live page**, the
  next opening **15 October 2026** — the strongest currency evidence on this axis.
- **Confidence:** **high.**
- **Modality + provenance:** [RECOVERED] from `08_axes.md` §17; **re-loaded and the FY2026-27
  windows re-read first-party by me today.**
- **Already carried?** `grep -ic 'Support Our Troops' data/local_resources.csv data/programs.csv`
  → **0 and 0. NEW.**

### ✅ VERIFIED ABSENCE — no Canadian Forces base and no MFRC is located in Durham Region
- **Grain:** the CFMWS community estate, i.e. the list of MFRCs and bases, tested against the eight
  Durham municipalities.
- **Method:** first-party enumeration of the CFMWS estate (`cfmws.ca`), plus the Toronto MFRC's own
  area-of-responsibility page, which **assigns Durham to Toronto**. If Durham had its own MFRC, the
  Toronto centre would not claim the region.
- **What Durham does have:** **The Ontario Regiment (RCAC)**, a Reserve armoured unit in **Oshawa**,
  named on the Toronto MFRC's own CAF-community list as *"The Ontario Regiment (33 CBG)"*. **A
  reserve unit is not an MFRC**: it has no family-services centre. **The nearest MFRC to a Durham
  family is in Toronto.**
- **"No MFRC here" ≠ "no help available":** Durham CAF families are inside a claimed, staffed
  catchment and eligible for everything above.
- **Confidence:** **high** — this is an absence established from the positive claim of the body that
  covers the gap, not from a failed search.
- **Already carried?** n/a — absence. But note `data/local_resources.csv` carries exactly one MFRC
  (`loc_borden_mfrc`, Simcoe-only), so **Durham currently maps to no MFRC at all in our data.**

---

# AXIS 7 — francophone (was 1 row)

### Centres d'Accueil Héritage — Service de jour Oshawa — "le seul service de jour entièrement dédié aux francophones dans l'ensemble de la région de Durham"
- **What it is:** a French-language adult day programme in Oshawa — physical, cognitive and social
  activity in a supervised setting, with a hot meal and door-to-door transport, giving the caregiver
  a full day of respite.
- **Who runs it:** **Les Centres d'Accueil Héritage (CAH)** — a Toronto-based francophone charity,
  **and one of only four bodies with a French-language service obligation reaching Durham**: it is
  designated under the *French Language Services Act*, **O. Reg. 398/93, s. 1, item 63** —
  *"Centres d'Accueil Héritage in respect of the programs carried out on behalf of the Ministry of
  Health."* **Serving Durham with a site IN Durham.**
- **Which municipality:** **Oshawa** — **384 Hillside Avenue, Oshawa** (*"stationnement et entrée à
  l'arrière de l'édifice de la Paroisse Assomption de Notre Dame"* — parking and entrance at the
  REAR of the parish building, which a family will otherwise not find).
- **Catchment:** in the organisation's own words — *"Le Service de jour d'Oshawa demeure, à ce jour,
  **le seul service de jour entièrement dédié aux francophones dans l'ensemble de la région de
  Durham**."* (*The Oshawa day programme remains the only day programme entirely dedicated to
  francophones in the whole of Durham Region.*)
- **Disability hook:** *"Ces programmes combinent activités physiques, cognitives et sociales dans
  un environnement chaleureux et sécuritaire, tout en offrant **un répit essentiel aux aidants**.
  La programmation dans les deux sites est adaptée aux besoins des participants qui ont accès au
  programme **après une évaluation standardisée**."* The programme content names *"Activation
  cognitive… incluant la **musico-thérapie**, l'**art-thérapie** et les exercices cognitifs
  personnalisés validés par la méthode Montessori"*. ⚠ **Read honestly: the framing is
  aging/autonomy-decline, not disability per se.** A Central East Healthline record for the same
  site states the population as *"Francophone seniors and adults **55 years and up**, experiencing a
  decline in physical and/or cognitive autonomy."* **The 55–65 band is inside the project's 0–65
  population, so this is in scope — but it should NOT be written as a service for a 30-year-old with
  a developmental disability.** The access gate is the standardised assessment, not an age rule
  published on the CAH page.
- **Ages:** not stated on the CAH page; **55+ per the healthline record.** In scope for 55–65.
- **Cost:** **$17.00 per day.** *"Une subvention peut être accordée sur présentation de documents
  attestant du revenu, selon la disponibilité des fonds de CAH."* (Income-tested subsidy, subject to
  available funds.) *"Partiellement financé par Santé Ontario (Ministère de la Santé)."*
  **Hot meal included; return transport available at this site** — *"Un service de transport est
  disponible."*
- **How to apply:** free assessment — **416-365-3350 ext. 233** (the intake line for both sites),
  or the Oshawa site directly on **(905) 914-0126**. Hours **Tuesday to Thursday, 08:30–16:30**
  (⚠ three days a week, not five — the Toronto site runs Mon–Fri).
- **URLs:** `https://caheritage.org/service-de-jour-sdj` — **LOADED-OK (200, 40,792 b, real French
  body; every quote above read from it today)** · `https://caheritage.org/services-aux-aidants/` —
  **LOADED-OK (200, 41,150 b; the caregiver-support page naming Service de jour and Aide à domicile)**
  · `https://caheritage.org/` — LOADED-OK (200, 252,381 b; carries a named Oshawa client testimonial,
  *"Monsieur Salim Sarwari, client du Service de jour (SDJ) de CAH à Oshawa"*) ·
  `https://www.ontario.ca/laws/regulation/930398` (the designation).
  ⚠ `https://www.centredaccueilheritage.ca/` **does not resolve (000)** — the live domain is
  `caheritage.org`.
- **Contact:** **384 Hillside Avenue, Oshawa · (905) 914-0126**; general **info@caheritage.org**;
  intake/assessment **416-365-3350 poste 233**; head office 33 Hahn Place, Toronto.
- **Currency evidence:** the CAH French site is fully built and current (unlike the designated
  Durham agency in the pass-1 francophone file, whose whole French site is Lorem Ipsum); the site
  carries a live named Oshawa client testimonial and current 2026 pricing.
- **Confidence:** **high** on existence, address, cost and hours; **medium** on whether it ships as
  a disability row rather than an aging-and-autonomy row — see the honest note under the hook.
- **Modality + provenance:** `08_axes_sub_franco.md` named CAH as an FLSA-designated agency with an
  Oshawa site and flagged it as **NEW with 0 grep hits**, but wrote **no candidate block** for it —
  it was listed under "other designated agencies". I went to CAH's own site and got the Durham
  service, its address, hours, cost, transport and intake line, none of which were in the pool.
- **Already carried?** `grep -ic "Centres d'Accueil" / "Accueil Heritage" data/local_resources.csv
  data/programs.csv` → **0 and 0. NEW.**

### Jouer pour apprendre @ École élémentaire Viola-Léger — the French-language EarlyON drop-in in Clarington, running weekly
- **What it is:** the French-language stream of Durham's EarlyON system — a parent-and-child
  drop-in run entirely in French.
- **Who runs it:** the **Region of Durham** EarlyON system, hosted at a French-language school.
- **Which municipality:** **Clarington** — *"École élémentaire Viola-Léger, **116 Ontario Street,
  Bowmanville**"*; administered under the Region's **Bowmanville** EarlyON site (600 Townline Rd S,
  365-885-6317).
- **Catchment:** Durham Region; EarlyON is open to all families in the region.
- **Disability hook:** ⚠ **NONE — and I am saying so rather than inflating it.** The programme
  description is *"Programme d'acceuil pour parent/éducatrice avec des enfants de naissance à six
  ans. Jouer pour Apprendre est un programme d'insertion conçu pour encourager les interactions de
  qualité entre adultes et enfants."* **This is a French-language ACCESS row, not a disability
  row** — the same disposition the pass-1 francophone file gave CFSD. Its value is that a
  francophone Durham family with a young child has one local French early-years door, and until now
  the pool said the nearest French anything was an hour away.
- **Ages:** *"tous les ages avec un enfant de la naissance a 6 ans"* — any adult with a child birth
  to six.
- **Cost:** free, drop-in, no registration (KEyON sign-in).
- **How to apply:** attend. Bowmanville EarlyON **365-885-6317**; sign-in via `keyon.ca`.
- **URLs:** `https://www.keyon.ca/api/program/calendar-programs?selectedSite=506&username=&start=…&end=…`
  — **LOADED-OK (200, JSON)**, returning **17 dated Jouer pour apprendre events** with the address
  and description in the body · `https://www.durham.ca/media/2gvfod4j/program-descriptions-2023.pdf`
  — LOADED-OK, which carries the same programme in the Region's own catalogue.
- **Contact:** Bowmanville EarlyON, 600 Townline Road South, Oshawa · 365-885-6317; Region 311.
- **Currency evidence:** **17 dated events** in the live booking system.
- **Confidence:** **medium-high** on the programme; **low** as a disability row — it has no
  disability hook and should be recorded as francophone-access routing knowledge.
- **Modality + provenance:** the KEyON REST API (see axis 1).
- **Already carried?** `grep -ic 'Jouer pour' data/local_resources.csv data/programs.csv` →
  **0 and 0. NEW.** ⚠ **Geography note that corrects the Phase A file:** Phase A states *"the
  nearest French-language school for a Brock, Scugog or Uxbridge family is in
  Pickering/Whitby/Oshawa"* and lists no Clarington French school. **École élémentaire Viola-Léger
  exists at 116 Ontario Street, Bowmanville and is hosting a weekly French EarlyON programme.**
  Both sides quoted; the correction is to the Phase A school list, not to a shipped row.

---

# AXIS 8 — justice (was 1 row; ⚠ stigmatised class)

### Durham Mental Health Services Justice Initiatives — Court Support, Youth Court Support, Court Diversion, Release from Custody and Safe Beds, now inside Lakeridge Health **[RECOVERED + RE-VERIFIED, confidence upgraded]**
- **What it is:** a five-programme justice line that redirects people with mental-health problems
  out of the criminal-justice system into treatment — adult court support, **youth** court support
  under the YCJA, Crown-side court diversion, release-from-custody case management, and
  justice-involved crisis beds.
- **Who runs it:** **Durham Mental Health Services**, now part of **Lakeridge Health** — public
  hospital tier, not the independent charity the name implies. `dmhs.ca` resolves to a Lakeridge
  Health page and every staff address is `@lh.ca`.
- **Which municipality:** service delivered at the **Oshawa** courthouse (150 Bond St E);
  organisation based in **Whitby** (519 Brock St S; a second DMHS site at 306 Brock St N).
- **Catchment:** *"Area Served: **Durham Region**."*
- **Disability hook:** verbatim from the live Lakeridge/DMHS page, re-read today —
  *"Durham Mental Health Services provides a variety of programs that **redirect people with mental
  health problems from the criminal justice and corrections systems** to mental health services and
  supports."* **Mental Health Court Support:** *"assists **adults with mental health problems** who
  find themselves in conflict with the criminal justice system. A Court Support Worker assesses each
  referral… **Consultation, education, advocacy and linkage to other supports are also available to
  family members.**"* — note the explicit **family-facing** clause, which is what makes this a row
  for a caregiver and not only for the accused. **Youth Mental Health Court Support:** *"A Court
  Support Worker, experienced working with the children and youth sector, is available to provide
  **youth charged under the Youth Criminal Justice Act** with court support (including diversion)."*
  **Court Diversion:** *"a pre-trial procedure where the Crown Counsel decides **not to prosecute**
  if the accused agrees to a treatment plan… for **low risk offenders**, participation is
  voluntary."* **Safe Beds:** *"short-term residential crisis beds for individuals living with
  mental health problems, **who are in contact with the justice system**… a safe alternative (where
  appropriate) to **incarceration or hospitalization**."*
- **Ages:** not gated; **a distinct youth stream is named.**
- **Cost:** **"Fees: None."**
- **How to apply:** intake through **Central Connect, 905-440-7534 / 1-833-392-7363**, fax
  905-440-7560, **CentralConnectMHA@lh.ca**; **patient self-referral form and health-care-provider
  e-referral form both published.** Programme line 905-444-3196; **Distress Centre Durham crisis
  line 905-430-2522 / 1-800-452-0688, 24/7**.
- **URLs:** `https://dmhs.ca/` — **LOADED-OK re-verified today (200, 155,235 b; title "Durham Mental
  Health Services | Lakeridge Health"; the Justice Initiatives section and all five programmes read
  from the served body)** · `https://durhammentalhealth.ca/` — a second live domain ·
  `centraleasthealthline.ca/displayService.aspx?id=50559` (the record last completely updated
  **2026-07-20**).
- **Contact:** Central Connect **905-440-7534 / 1-833-392-7363**, CentralConnectMHA@lh.ca;
  wheelchair accessible, ramp at entrance; Mon–Fri 8:30–16:30.
- **Currency evidence:** the live Lakeridge Health site publishes the programme set today with
  working self-referral and e-referral forms; the healthline record is dated **2026-07-20**.
- **Confidence:** **high.** ⚠ **This is an UPGRADE on pass 1**, which rated it *medium* because
  *"I did not reach a Lakeridge Health page that names Court Support Services by that title."*
  **The page names "Durham Mental Health Services Court Support Program" and "Durham Mental Health
  Services – Release From Custody Program" in its own navigation.** Pass 1 also did not have
  Safe Beds.
- **Modality + provenance:** [RECOVERED] from `08_axes_sub_stigma2.md`; **re-verified and extended
  first-party by me today on `dmhs.ca`.**
- **Already carried?** `grep -ic 'Durham Mental Health' data/local_resources.csv data/programs.csv`
  → **0 and 0. NEW.**

### John Howard Society of Durham Region — Justice Services — the current first-party programme list, and its own site no longer publishes the programme pass 1 doubted
- **What it is:** court diversion and criminal-record services — Community Service Order,
  Record Suspension (pardons), John School, and Direct Accountability pre- and post-charge diversion.
- **Who runs it:** John Howard Society of Durham Region (charity), offices in Oshawa, Whitby,
  Bowmanville and an appointment-only Ajax sub-office.
- **Which municipality:** **Oshawa** (75 Richmond St W, L1G 1E3) · **Whitby** (#200-114 Dundas St E,
  905-666-8847) · **Bowmanville/Clarington** (132 Church St, 905-623-6814) · **Ajax** (by
  appointment, 905-579-8482).
- **Catchment:** Durham Region.
- **Disability hook:** ⚠ **NONE published on the current Justice Services page, and I am recording
  that plainly rather than inferring one.** The programmes are gated on charge type and age, e.g.
  *"individuals over 18 charged with non-violent offenses and who are court-ordered to complete
  community service hours"*; Direct Accountability *"for individuals 18 years or older who have
  committed minor criminal offenses… **This program accepts referrals from Durham Regional Police
  Services**"*. **On the six-test bar this is routing knowledge, not a disability row** — but the
  axis names court diversion, and a caregiver of a person with a disability facing a minor charge
  needs to know these exist and that the police can refer pre-charge.
- **Ages:** 18+ for the adult justice programmes; separate youth streams (Extrajudicial Measures,
  Youth in Transition, CASS) sit under Community and Justice Services.
- **Cost:** free for the diversion programmes; a published **Fee Schedule** page exists
  (`/durham/fee-schedule/`, modified 2024-07-29) — check it before telling a family "free".
- **How to apply:** referral from Durham Regional Police (pre-charge) or the Crown (post-charge);
  Record Suspension is self-referral.
- **URLs:** ⭐ `https://johnhoward.on.ca/durham/justice-services/` — **LOADED-OK (200, 29,712 b of
  real prose)** and `https://johnhoward.on.ca/durham/wp-json/wp/v2/pages?per_page=100` —
  **LOADED-OK (36 pages with `modified` dates)**. ⚠⚠ **INSTRUMENT CORRECTION: pass 1 recorded
  `jhsdurham.on.ca/durham/justice-services/` and `johnhoward.on.ca/jhs-office/durham-region/` as
  "JS-only (nav-only partial render)". They are not.** The live content sits under the
  **`johnhoward.on.ca/durham/`** sub-path and `curl --compressed` gets the full body plus a working
  WP REST index. `jhsdurham.on.ca` is a redirecting alias into that path.
- **Contact:** as above; `https://johnhoward.on.ca/durham/contact/` (modified 2025-09-23).
- **Currency evidence:** WP `modified` dates on the Durham office's own pages — Justice Services
  **2025-09-17**, Welcome **2025-10-28**, Community/Employment Services **2025-11-11**, Careers
  **2026-05-21**, Donors **2026-04-08**.
- **Confidence:** **high** on existence and the programme list; **low as a disability row** (no
  hook). Recorded so the axis is not read as unswept.
- **Modality + provenance:** own-site read + WP REST, no WebSearch.
- **Already carried?** `grep -ic 'John Howard' data/local_resources.csv data/programs.csv`
  → **0 and 0. NEW.**

### ⚠ Sex Trade Housing Support Program (STHS) — the "live-looking page for a programme that may have quietly ended", and the local site's own inventory now argues it has
- **What it is:** a housing-support programme for sex-trade workers in Durham that carries **the
  only explicit disability-inclusion clause** of any JHS Durham card: *"It is inclusive of youth,
  adults, **persons with disabilities**, persons with addictions and mental health issues, persons
  involved with the criminal justice system and victims of domestic violence."*
- **⚠ THE CURRENCY PROBLEM, sharpened today, both sides stated:**
  · The **provincial** JHS programme lookup still serves the card, and names its funder as
    *"the Government of Canada's **Homelessness Partnering Strategy** Outreach Communities
    Initiative, through the United Way of Durham Region."* **HPS was replaced by Reaching Home in
    2019.**
  · **New evidence I added:** every one of the 365 provincial programme cards carries the same
    bulk `modified` timestamp **2025-06-21T02:01:3x** — that is a site migration, **not** a
    programme-by-programme review, so the provincial card is worth nothing as currency evidence.
  · **And the Durham office's own site does not list it.** Its complete 36-page WP REST inventory
    contains **Housing Services** (2023-09-19), **Housing Outreach Services** (2025-11-11),
    **Youth Transitional Housing Program** (2025-09-17) and **Harm Reduction Services**
    (2025-11-11) — **there is no STHS page.**
- **Disposition:** **do not ship.** **Confidence: low.** The verifier should phone 905-579-8482
  before this becomes a row; the shape is exactly the brief's "quietly ended but still has a
  live-looking page."
- **Already carried?** 0 hits.

### ✅ VERIFIED ABSENCE — Victim Services of Durham Region has no disability stream **[RECOVERED]**
- **Grain:** the organisation, region-wide — Durham's single police-based victim-services agency,
  and the only Durham-addressed record under Central East Healthline node **10464 Victim Services**.
- **Method:** own-site read of the agency's complete published programme list, plus the healthline
  record's eligibility field, both read in full. (⚠ I re-probed `victimservicesdurham.ca/programs`
  today and got a **301** — the path has moved; the finding stands on the pass-1 read, and the
  verifier should re-derive the current path rather than treat the 301 as a change of service.)
- **What was read:** the complete programme list is **Crisis Response · System Navigation · Victim
  Quick Response Program+ (VQRP+) · Human Trafficking Prevention & Intervention · Child and Youth
  Advocacy Centre · Missing Persons Project · Prevention Programming · The Nest · VSDR STEP
  Program**. **None is keyed to disability.**
- **The exclusion is by omission, and it is quotable:** the site's own accessibility promise reads
  *"Our services are available to anyone in Durham who identifies as a victim/survivor of crime
  **regardless of race, class, sexual orientation or gender**"* — **disability is not in that list**,
  and there is no accommodation clause. The healthline eligibility field says only *"Victims,
  witnesses and families impacted by crime and tragic circumstance"* (record updated **2026-02-17**).
- **"No programme keyed to disability" ≠ "no help available":** VSDR is a **universal** 24/7 free
  service, self-referral accepted without police involvement, with interpretation in 300+ languages.
  **A disabled victim in Durham is served — there is simply no disability-keyed stream and no
  published accommodation commitment to carry as a row.**
- ⚠ **Weaker than it would have been before 2026-08-21:** a disability accommodation clause is
  exactly the eligibility-prose hook the banned index surfaced, measured at 76% of records in one
  area. It could not be tested there.
- **Confidence:** medium-high. **Already carried?** 0 hits.

---

# AXIS 9 — food-security (was 1 row)

### Community Care Durham Community Food Box (Fresh Food Box) — free weekly delivery, region-wide, and the operator's own page is broader than the index says **[RECOVERED + RE-VERIFIED]**
- **What it is:** an ordered weekly fresh-food box **delivered free** by the region's community
  support agency for adults with health-related support needs.
- **Who runs it:** Community Care Durham (charity).
- **Which municipality:** **delivery region-wide**; pick-up in **Whitby**. Offices: Pickering/Ajax
  (1420 Bayly St #6, 905-837-0896) · Whitby/Oshawa (20 Sunray St #1, 905-430-1506) · Clarington
  (2440 Hwy 2 #1, inside Garnet B. Rickard Rec Complex, Bowmanville, 905-623-8210) ·
  Port Perry/Scugog (16100 Old Simcoe Rd, 905-985-2294).
- **Catchment:** ⚠ **A CONFLICT, both sides quoted per the correction rule.** The **operator's own
  page**, re-read today: *"**Available for all residents of Durham Region!**"* — no gate at all. The
  **Central East Healthline record** (`displayService.aspx?id=194634`) states Eligibility / Target
  Population as *"Adults with needs related to aging or physical or mental health."* **The index
  narrows what the operator publishes as universal. Carry the operator's sentence; record the
  index's as the agency-level population.** CCD's own nav describes the agency as serving
  *"individuals **over the age of 16** and their caregivers"* — that is the real in-population fact.
- **Disability hook:** agency-level — CCD exists for people with health-related support needs and
  their caregivers, **16 and over**, not seniors-only. The box itself is universal.
- **Ages:** **16+** (agency level).
- **Cost:** **Regular box $39.00 · Small box $25.00. "There is no charge for delivery."**
  Contents named: a dozen eggs (White Feather Farms), 1 L Kawartha Dairy 1% milk, a loaf from Bun
  King (not in the small box), plus seasonal local produce. **Delivered every Friday**; orders by
  **Thursday noon a week ahead**; weekly, bi-weekly or as needed; pick-up available in Whitby.
- **How to apply:** call **1-888-255-6680**, or request a telephone intake at
  `https://search.caredove.com/service/23904/request`. **No referral required for the food box**
  (the Ontario Health atHome referral applies to the *adult day program*, not to food).
- **URLs:** origin **403s to `curl` (Cloudflare)**; **LOADED-OK re-verified today via
  `https://r.jina.ai/https://www.communitycaredurham.on.ca/services/community-food-box/`
  (200, 22,692 b — the "Available for all residents of Durham Region!", the $39.00/$25.00 prices and
  the "no charge for delivery" line all re-read from that body)** ·
  `…/services/mobile-food-market/` LOADED-OK via the same proxy ·
  `centraleasthealthline.ca/displayService.aspx?id=194634`.
- **Contact:** **1-888-255-6680** · office addresses above.
- **Currency evidence:** re-read live today; the Mobile Food Market page carries 2025-dated photo
  assets (`…/2025/06/…MFM-Ajax_setup6_2025-06-11…`) and a current seasonal produce list.
- **Confidence:** **high** on the food box; **medium** on which population it is gated to.
- **Modality + provenance:** [RECOVERED] from `08_axes_sub_stigma2.md`; **re-fetched and re-quoted
  by me today.**
- **Already carried?** `grep -ic 'Community Care Durham'` → **0 and 0. NEW.** (Same organisation as
  the Meals on Wheels row — **de-duplicate at the organisation level.**)
- **Also on the same body — Mobile Food Markets**, *"open to everyone"*, no registration,
  cash/debit/credit: **Ajax** (Ajax Community Centre, 75 Centennial Rd, every Wednesday 11–1) ·
  **Whitby** (Whitby 55+ Recreation Centre, 801 Brock St S, every third Wednesday 2–3:30) ·
  **Scugog** (16100 Old Simcoe Rd, Port Perry, third Thursday 12:30–2), plus **meal kits** at
  Pickering/Ajax, Whitby/Oshawa, Clarington and Port Perry.

### Columbus Community United Church — a delivery-only food bank whose stated purpose is people who cannot reach a food bank **[RECOVERED]**
- **What it is:** a food bank that **only** delivers. This is the axis's literal definition.
- **Who runs it:** Columbus Community United Church (charity), a Feed the Need in Durham member.
- **Which municipality:** **Oshawa** — 3285 Simcoe St N.
- **Catchment / purpose, in the source's words:** *"To serve the City of Oshawa by **delivering food
  to those who cannot access conventional Food Banks**."*
- **Disability hook:** the eligibility **is** the hook — inability to attend in person is the gate.
  ⚠ **Read honestly: the record names the consequence, not the cause.** It does not say
  "disability". Flag for the verifier as a **hook by function rather than by diagnosis**.
- **Ages:** not published. **Cost:** free.
- **How to apply:** contact the church directly.
- **URLs / method:** recovered from the **Feed the Need in Durham member registry**, enumerated
  through the **GraphQL endpoint behind FTND's Vue single-page app**, which returned all **63**
  member agencies at zero search cost. ⚠ **No own-site leg was run on this body** — that is the gap
  in this block.
- **Contact:** info@columbusunitedchurch.ca · **289-385-1462**.
- **Currency evidence:** FTND record `modifiedUtc` **2025-05-05** — the freshest of the 63.
- **Confidence:** **medium-high** (dated agency-registry source; no first-party page read).
- **Modality + provenance:** [RECOVERED] from `08_axes_sub_stigma2.md`.
- **Already carried?** 0 hits — NEW.

### Canadian Mental Health Association Durham Hub food program — a closed-door food bank for CMHA's own clients, invisible to every food search **[RECOVERED]**
- **What it is:** a food bank you can use **only if you are already CMHA Durham's client** — which
  is exactly why it never appears under a food taxonomy and exactly why it matters to a caregiver.
- **Who runs it:** Canadian Mental Health Association — Durham (charity).
- **Which municipality:** **Oshawa** — 60 Bond Street West.
- **Catchment:** CMHA Durham's client base, Durham Region.
- **Disability hook:** quoted — *"**Closed program** – CMHA Durham's Hub provides food to their
  **marginalized clients at risk of food security**."* **Being a mental-health client IS the gate.**
- **Ages:** not published. **Cost:** free. **Hours:** Mon–Fri 8:30–16:00.
- **How to apply:** through an existing CMHA Durham service relationship.
- **URLs:** recovered from the **Feed the Need in Durham** member registry (enumerated through the
  GraphQL endpoint behind FTND's Vue single-page app — all **63** member agencies at zero search
  cost); `cmhadurham.ca` probe **200**. ⚠ **No own-site leg run on the food programme itself.**
- **Contact:** cmha@cmhadurham.org · **1-844-436-8760** · 60 Bond St W, Oshawa.
- **Currency evidence:** the FTND registry record; the agency's own domain is live.
- **Confidence:** **medium** — registry-sourced, no first-party page for this programme.
- **Modality + provenance:** [RECOVERED] from `08_axes_sub_stigma2.md`.
- **Already carried?** `grep -ic 'Canadian Mental Health Association' data/local_resources.csv` →
  the national body appears; **no Durham food-programme row. NEW.**

### AIDS Committee of Durham Region (ACDR) — an appointment-only food bank for its own community, and the venue for Durham's Pflag parents group **[RECOVERED]**
- **What it is:** a closed food bank plus a community venue.
- **Who runs it:** AIDS Committee of Durham Region (charity).
- **Which municipality:** **Oshawa** — 115 Simcoe Street South, L1H 4G7.
- **Catchment:** ACDR's own community, Durham Region.
- **Disability hook:** quoted — *"**Closed program** – Food bank open **by appointment only to
  members of the AIDS Committee of Durham community**."* HIV status is the gate; a chronic-illness
  hook, not a developmental-disability one — **read it as what it is.**
- **Ages:** not published. **Cost:** free. **Hours:** Tue 14:00–17:00, Wed 09:00–17:00.
- **How to apply:** by appointment through ACDR membership.
- **URLs:** `aidsdurham.com` — probe **200**; the food record from the FTND registry.
- **Contact:** info@aidsdurham.com · **905-576-1445** · 115 Simcoe St S, Oshawa.
- **Currency evidence:** live domain; FTND registry record.
- **Confidence:** **medium.**
- **Modality + provenance:** [RECOVERED] from `08_axes_sub_stigma2.md`. ⚠ **Cross-axis: this address
  is also where Pflag Durham Region's monthly Parents Group meets (third Wednesday, 18:00–20:00)** —
  relevant to the sexuality axis, where the Central East Healthline's LGBTQ+ node returned **zero**
  Durham-addressed records.
- **Already carried?** `grep -ic 'AIDS Committee of Durham'` → **0. NEW.**

### Durham Community Health Centre — client-only food bank at its Oshawa South and Pickering sites **[RECOVERED + RE-VERIFIED]**
- **What it is:** a food bank open only to the health centre's registered clients, at two sites.
- **Who runs it:** Durham Community Health Centre (community health centre).
- **Which municipality:** **Oshawa** (115 Grassmere Avenue, Thursdays 14:00–15:00) and
  **Pickering** (Kingston Rd #17, Wednesdays 11:00–14:00).
- **Catchment:** the CHC's rostered clients.
- **Disability hook:** quoted — *"Food bank program **open for clients of** the Durham Community
  Health Centre."* Being a CHC client is the gate; CHC rosters are built around people with complex
  health and social needs.
- **Ages:** not published. **Cost:** free.
- **How to apply:** through an existing CHC client relationship.
- **URLs:** `https://durhamchc.ca/` — **re-probed by me today: 200, 155,679 b, live.** ⚠ its
  `/sitemap.xml` **404s** and the site carries `<meta name='robots' content='noindex, follow'>` —
  enumerate via WP REST, not the sitemap.
- **Contact:** cfurtado@durhamchc.ca · **905-723-0036 x1202**.
- **Currency evidence:** live site re-probed today; FTND registry record.
- **Confidence:** **medium.**
- **Modality + provenance:** [RECOVERED] from `08_axes_sub_stigma2.md`; domain re-probed by me.
- **Already carried?** `grep -ic 'Durham Community Health Centre'` → **0. NEW.**

### Durham Alliance Outreach (DAO) — a food bank for the 2SLGBTQI community, and the second independent refutation of the healthline's LGBTQ+ null **[RECOVERED]**
- **What it is:** a weekly food bank explicitly for 2SLGBTQI people.
- **Who runs it:** Durham Alliance Outreach (charity).
- **Which municipality:** **Oshawa** — 717 Wilson Road South, Unit 8.
- **Catchment:** Durham Region.
- **Disability hook:** ⚠ **NONE on the disability test** — the gate is community identity:
  *"**Food Bank for the 2SLGBTQI Community**."* Recorded because it is the **second independent
  refutation** of the Central East Healthline's LGBTQ+ node 10455 returning **zero** Durham bodies —
  a 2SLGBTQI-specific service, in Oshawa, found in a *food* registry. **That is the stigmatised-class
  under-recall, measured a second time in this area.**
- **Ages:** not published. **Cost:** free. **Hours:** Fridays 15:30–17:30.
- **How to apply:** attend.
- **URLs:** FTND member registry (GraphQL enumeration).
- **Contact:** info@durhamallianceoutreach.org. ⚠ **The listed phone "9005-738-8133" is malformed in
  the source (11 digits). The verifier must re-derive it; do NOT carry it as published.**
- **Currency evidence:** FTND registry record only. **Confidence:** **low-medium** as a row (no
  disability hook, malformed contact); high as evidence about index recall.
- **Modality + provenance:** [RECOVERED] from `08_axes_sub_stigma2.md`.
- **Already carried?** 0 hits.

### St. Andrew's Community Food Bank — a Whitby food bank that publishes home delivery **[RECOVERED]**
- **What it is:** a general food bank that delivers, which is the accessibility gate for someone who
  cannot get there.
- **Who runs it:** St. Andrew's (church-based charity), a Feed the Need in Durham member.
- **Which municipality:** **Whitby** — 209 Cochrane Street.
- **Catchment:** Whitby.
- **Disability hook:** the delivery provision, quoted — *"St. Andrew's Community Food Bank provides
  food and resources to all who attend. **We also provide food delivery**, winter coats and back to
  school supplies."* ⚠ Universal food bank otherwise; the hook is by function, not by diagnosis.
- **Ages:** not published. **Cost:** free. **Hours:** Fridays 10:00–14:30.
- **How to apply:** attend or call for delivery.
- **URLs:** Feed the Need in Durham member registry (GraphQL enumeration). ⚠ **No own-site leg run.**
- **Contact:** standrewscommunityfoodbank@gmail.com · **905-668-4022**.
- **Currency evidence:** FTND record modified **2024-08-26** — two years old; verify.
- **Confidence:** **medium.**
- **Modality + provenance:** [RECOVERED] from `08_axes_sub_stigma2.md`.
- **Already carried?** 0 hits — NEW.

### St. Vincent de Paul Society, St. Gertrude's Conference — Oshawa food and voucher delivery, seven days a week **[RECOVERED]**
- **What it is:** food and voucher **delivery**, with the widest published hours of any of Durham's
  63 Feed the Need member agencies.
- **Who runs it:** Society of St. Vincent de Paul, St. Gertrude's Conference (charity).
- **Which municipality:** **Oshawa** — 690 King Street East.
- **Catchment:** Oshawa.
- **Disability hook:** the delivery provision, quoted — *"**Delivering food and vouchers to those in
  need. Now accepting new clients.**"* ⚠ Hook by function, not by diagnosis.
- **Ages:** not published. **Cost:** free. **Hours:** **Mon–Sun 07:00–19:00.**
- **How to apply:** call.
- **URLs:** Feed the Need in Durham member registry (GraphQL enumeration). ⚠ **No own-site leg run.**
- **Contact:** **905-431-1796** · 690 King St E, Oshawa.
- **Currency evidence:** FTND record modified **2023-12-06** — the oldest of the food candidates;
  *"now accepting new clients"* needs a phone check before it ships.
- **Confidence:** **medium.**
- **Modality + provenance:** [RECOVERED] from `08_axes_sub_stigma2.md`.
- **Already carried?** 0 hits — NEW.
