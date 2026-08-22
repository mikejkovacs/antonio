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

### Grandview Kids Preschool Speech and Language Program — the MCCSS-named Durham body pass 1 explicitly could not find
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

### Lake Ridge Community Support Services — S.A.F.E. Hub (Sexuality Awareness for Everyone) — Durham's only sexuality-and-relationships service for autistic and intellectually disabled people, and it appears in no index **[RECOVERED + RE-VERIFIED]**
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

### ⚠ Vendor-page defect on `/healthy-sexuality-for-adults` — carry the Eligibility block, not the "Who Should Join" bullet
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

### Region of Durham — Mobile ID and Benefits Access Hubs — the closest thing Durham has to a local DTC/CDB helper, and it travels to Cannington **[RECOVERED + RE-VERIFIED]**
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

### ⚠ The CVITP coverage hole inside the same axis — Whitby and Oshawa have no community tax clinic at all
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

### Lions Foundation of Canada Dog Guides — free assistance dogs for Durham families, and I re-derived the programme page pass 1 recorded as a 404 **[RECOVERED + RE-VERIFIED + AGE CORRECTION]**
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
