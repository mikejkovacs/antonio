# FINDER 07 — NAMED BLIND SPOTS (York Region, W0 Part 2) — candidate blocks

Four assigned axes:
1. Epilepsy-specific services (measured ZERO in Hamilton)
2. Home-delivered meals with disability eligibility prose (measured ZERO in Hamilton)
3. MyCommunityHub + DSO Central East agency list (reported unswept by finder 02)
4. `residential_care_subsidy` from the OPERATOR side

⚠ **Both sub-agents were REFUSED by the session concurrency ceiling** ("Concurrent subagent limit
reached… Do not retry"). All four axes were run by me, single-threaded. See the hunt record.

---

# AXIS 1 — EPILEPSY-SPECIFIC SERVICES

## ⭐ Epilepsy York Region (EYR)

- **What it is:** York Region's own epilepsy charity — a community agency providing support groups,
  seizure first-aid training, school outreach, a resource centre and a summer camp for children
  living with epilepsy.
- **Who runs it:** Epilepsy York Region — charity; *"An Independent Partner Agency with Epilepsy
  Ontario"* (Epilepsy Ontario's own words on its agency register). Founded **1988**.
- **Catchment, in the source's own words — and it is EXACTLY the nine municipalities:**
  Epilepsy Ontario's agency record lists, under **AREAS SERVED**: *"Aurora | East Gwillumbury [sic]
  | Georgina | King Township | Markham | Newmarket | Richmond Hill | Vaughan |
  Whitchurch-Stouffville"*. Its own site: *"we support all individuals and families living with
  epilepsy **across York Region**"*. The 211Central record adds *"Residency Requirements: York
  Region"* and *"Service Area(s): York Region"*.
  **⇒ The catchment-boundary question in my task is SETTLED: a York family does NOT route to
  Toronto or Simcoe. Epilepsy Toronto's own AREAS SERVED field reads simply "Toronto".**
- **Disability hook:** the condition itself. Epilepsy Ontario's record: *"Epilepsy York Region is a
  non-profit, community-based, multi-service agency. Founded in 1988, it now provides support,
  education and advocacy to an estimated **7,300 to 14,600 people with epilepsy and their families
  in York Region**."* Programs are gated by diagnosis in their own descriptions — the adult group is
  *"A monthly social support group for adults, 18 years and up"* for *"those living with epilepsy"*;
  the parent group is *"for parents of a child, of any age, living with epilepsy"*.
  ⚠ Finder 02 flagged the 211 record's hook as *"open-access prose… not an eligibility gate"* — that
  is right for the **Resource Centre** service specifically (*"All those interested in learning more
  about epilepsy"*), and wrong for the agency as a whole. The support groups and the camp ARE
  condition-gated. **This is a title-vs-eligibility correction to finder 02's read.**
- **Ages:** Adult support group **18+**; Parent/Caregiver group open to parents of a child *"of any
  age"*; Child & Family Community Club and GOH Summer Camp are for children. Whole-lifespan agency.
- **Cost:** **"Fees: None"** (211Central record). Educational booklets: *"We have a variety of
  educational booklets available for free."*
- **What it actually provides** (enumerated from its own site's link graph — a complete list, not a
  sample):
  - **Education & Training** — *"Seizure Training and First Aid"*; *"General Informative Epilepsy
    Presentations 'Let's Talk Epilepsy'"*; specified presentations including **"Epilepsy & Physical
    Disabilities"** and *"Epilepsy with Connection to other Neurological Conditions"*; audiences
    include *"Professional Care Takers, Educators & Staff Faculty"*. Booking: *"If you are
    interested in booking a presentation email (info@epilepsyyork.org) or call our office
    (905-640-8000). We are flexible to dates and times that work best for you."*
  - **Community Outreach — and this is the school-advocacy answer**, quoted: *"CURRENTLY IN
    CONNECTION WITH: York Region District School Board · York Region Catholic District School Board
    · Senior Living & Retirement Homes / Long Term Care Facilities · Faith Based Organizations ·
    Community Centres, Groups & Local Organizations · Community Events through the Town of
    Whitchurch-Stouffville & Other Cities within York Region"*. Presentation environments include
    *"York Region Elementary and High Schools"* and *"Group Homes"*.
  - **⭐ Glimmer of Hope (GOH) Summer Camp** — quoted: *"At Epilepsy York Region (EYR) we had always
    dreamt of running a camp for children living with epilepsy. Thanks to the Glimmer of Hope Golf
    Tournament our dream became a reality in the summer of **2021**. Since then we have offered
    families a fun and exciting camp experience **every summer**… Email us at info@epilepsyyork.org
    for more information."* ⚠ **NO-ELIGIBILITY-PROSE on age, fee or intake** — the page publishes
    none. → phone ledger.
  - **Support Groups** (two, both monthly, both virtual) — Adults 18+, and Parent/Caregiver.
  - **Social Programming — Children & Family Community Club**, quoted: *"EYR hosts various social
    events throughout the year to encourage children living with epilepsy **and their siblings**…"*
    (sibling inclusion is a real and uncommon feature).
  - **Webinars**; **Spark Sheets** (a 29-title English + 19-title French plain-language library
    including *"FINANCIAL SUPPORT IN ONTARIO"*, *"DRUG BENEFIT PROGRAMS IN ONTARIO"*, *"EPILEPSY &
    DRIVING IN ONTARIO"*, *"SEIZURE RESPONSE DOGS"*, *"EPILEPSY DISCLOSURE IN THE WORKPLACE"*);
    **Medication Updates**; **Resource Centre** (physical, at the Stouffville office).
  - Named on Epilepsy Ontario's record but **not** on EYR's own site: *"Peer to Peer Support"*,
    *"Information & Referral"*, *"Monthly Members' Updates"*, **"Penmore Financial Child and Youth
    with Epilepsy Awards"**, *"New Horizons Seniors' Project"*, *"Youth and Epilepsy"*.
    ⚠ **The Penmore Financial Child and Youth with Epilepsy Awards is the funding instrument my
    axis asked about and it appears on NO EYR page.** → NEEDS-VERIFICATION / phone.
- **How to apply:** *"Please contact us at info@epilepsyyork.org with any questions, inquiries or to
  sign-up for our programs."* Or call. No form, no eligibility screen published.
- **URLs** (all fetched with a browser UA; the site is a GoDaddy/wsimg build, plain HTML, no JS gate):
  - `https://epilepsyyork.org/` — **LOADED-OK** (200)
  - `https://epilepsyyork.org/our-agency` — **LOADED-OK**
  - `https://epilepsyyork.org/education-%26-training` — **LOADED-OK**
  - `https://epilepsyyork.org/community-outreach` — **LOADED-OK**
  - `https://epilepsyyork.org/goh-summer-camp` — **LOADED-OK**
  - `https://epilepsyyork.org/support-groups` — **LOADED-OK**
  - `https://epilepsyyork.org/social-programming` — **LOADED-OK**
  - `https://epilepsyyork.org/webinars` · `/links` · `/spark-sheets` · `/contact-us-1` — **LOADED-OK**
  - `https://epilepsyyork.org/sitemap.website.xml` — **LOADED-OK** (31 URLs, full site enumerated)
  - `https://epilepsyontario.org/agency/epilepsy-york-region/` — **LOADED-OK** (the independent
    verification, test 1)
  - `https://211central.ca/record/97166110/` — **LOADED-OK**
- **Contact:** **6356 Main Street, Stouffville, ON L4A 1G9** · **P: 905-640-8000** · toll free
  **1-866-374-5377 (1-800-EPILEPSY)** · F: 905-640-0038 · `info@epilepsyyork.org`.
  Named staff (from `/our-agency`): **Claudia Cozza, Executive Director** (`ccozza@epilepsyyork.org`)
  · **Jayme Oppen, Director of Social Services** (`joppen@epilepsyyork.org`) · Tina Ng, Office and
  Media Administrator (`tng@epilepsyyork.org`).
  ⚠ **Source conflict:** Epilepsy Ontario's record names *"Paige Jemmett, Director of Social
  Services"* and gives **FAX: 905-640-8000** (identical to the phone — an obvious transcription
  error on EO's side). Prefer EYR's own site for staff and fax.
  **Hours: Monday–Thursday 10am–4pm** (both sources agree). Quoted from the home page: *"Our office
  is open Monday to Thursday from 10am to 4pm. Visitors are welcome but please call (905-640-8000)
  or email (info@epilepsyyork.org) before you come by to ensure that we are not out in the
  community."* — **a four-day week is an operational fact worth carrying.**
- **Currency evidence (dated, multiple):** home page carries *"2026 Glimmer of Hope Golf Tournament…
  registration is now open"* and *"Applications are now open for 2026 Epilepsy Ontario Scholarship"*;
  sitemap contains `/2026-eam-%26-pd-package`; support-group pages give next meeting dates of
  **Thursday June 4th 2026** and **Monday June 8th 2026**; 211Central record **Last Updated On April
  12, 2026**.
- **Confidence:** **HIGH.** All six tests met: independently verifiable (Epilepsy Ontario's agency
  register + 211Central, neither of which is EYR), every URL loaded, catchment documented twice in
  two sources' own words, disability match stated, contact published and consistent, currency dated
  in 2026 from three independent places.
- **Modality + provenance:** the 211Central record finder 02 already had (`/record/97166110/`) →
  its **Website** link → direct domain probe of `epilepsyyork.org` (200) → full-site enumeration via
  `sitemap.website.xml` → independent verification via Epilepsy Ontario's `ec-agency-list` plugin at
  `epilepsyontario.org/agency/?region=ontario`.
- **New?** **The organisation is not in the York inventory.** Finder 02 surfaced the 211 records and
  said SHIP, but captured no organisational identity, no catchment prose, no phone, no service list
  and no non-211 source. **This block is the evidence finder 02's record lacked.**
- **Proposed disposition: SHIP** as a York `service_provider` / condition-specific support
  organisation. GOH Summer Camp and the Penmore award → NEEDS-VERIFICATION / PHONE.

---

## ⭐ THE ONTARIO EPILEPSY-AGENCY NETWORK, ENUMERATED — and it is 15 bodies, not a province-wide service

**Why this matters:** my task said Ontario's epilepsy agencies are *"a network of independent local
charities with hard, non-obvious catchment boundaries."* That is exactly right, and the boundaries
are now **read off the network's own register**, not inferred.

- **URL:** `https://epilepsyontario.org/agency/?region=ontario` (page 1) and
  `https://epilepsyontario.org/agency/page/2/?region=ontario` — **both LOADED-OK**. This is a
  WordPress plugin (`ec-agency-list`) rendering server-side, so it is fetchable; the region filter
  is a `?region=` query parameter, which is how the enumeration was made complete.
- **The complete Ontario list (15 records, 2 pages, both paginated pages read — this is an
  enumeration, not a capped keyword search):**
  Epilepsy Sudbury · **Canadian League Against Epilepsy (CLAE) — office in Markham, ON** · Canadian
  Epilepsy Alliance (CEA) · Epilepsy Niagara · Epilepsy North Bay · Epilepsy Sault Ste Marie ·
  **Epilepsy York Region — Stouffville** · Epilepsy Ottawa · Epilepsy South Central Ontario —
  Mississauga · Epilepsy Durham Region — Whitby · Epilepsy South Eastern Ontario — Kingston ·
  Seizure & Brain Injury Centre — Timmins · **Epilepsy Toronto** · Epilepsy Peterborough & Area ·
  Epilepsy Southwestern Ontario — London.
- **⇒ CROSS-AREA FACTS FOR W0 PART 2, handed up deliberately (not asserted as York rows):**
  - **There is NO epilepsy agency for SIMCOE COUNTY** in the province's own register. A Simcoe
    family has no local epilepsy charity. (Relevant to the Simcoe sweep.)
  - **There is NO epilepsy agency for HAMILTON, HALTON or PEEL as such** — the nearest is
    **Epilepsy South Central Ontario, Mississauga**. The Hamilton critic's "zero coverage" finding
    is therefore partly a real-world absence, not only a sweep failure. **Someone should read
    Epilepsy South Central Ontario's own AREAS SERVED field** before Hamilton/Peel are closed.
  - **Epilepsy Ontario itself is headquartered INSIDE York Region** — *"Unit 15 – 470 North
    Rivermede Road, Concord, ON Canada L4K 3R8 · 905-738-9431"*. Concord is in **Vaughan**. The
    provincial body sits in the area we are sweeping. Charity Reg **11890 0844 RR0001**.
- **Confidence:** HIGH. **Disposition: SHIP** the York catchment fact; the cross-area notes are
  **FLAGS for other areas, not York rows.**

---

## ⭐ Seizure Response Dog Guides — Lions Foundation of Canada — **APPLICATIONS ARE CLOSED, and EYR still refers York families to it**

**This is the "live-looking page for a programme that is not currently taking anyone" pattern the
brief prizes, and it is a live failure moment for a York family today.**

- **What it is:** the only seizure-response dog programme in the referral path for York families.
- **Who runs it:** Lions Foundation of Canada Dog Guides — charity **13024 5129 RR0001**, 152 Wilson
  Street, Oakville, ON L6K 0G6, **(905) 842-2891**. Training facility in **Oakville, Ontario**.
- **Catchment:** national — *"trained to assist **Canadians** (14 years or older)"*. **In scope for
  York under the brief's "bodies serving it from outside it" rule — say so explicitly.**
- **Disability hook, quoted verbatim:** *"Seizure Response Dog Guides are trained to assist Canadians
  (**14 years or older**) diagnosed with **intractable epilepsy** through specific tasks. These Dog
  Guides are trained to bark in response to a seizure, go and get someone inside the home, fetch a
  medical kit or phone, and provide comfort during a recovery period."*
  ⚠ Note the gate is **intractable (drug-resistant) epilepsy**, not epilepsy — a tight eligibility
  filter a caregiver would not guess from the name.
- **Ages:** **14+**.
- **⛔ THE STATUS, QUOTED VERBATIM:** *"Please note that **Applications are currently closed for the
  Program**. We will, however, continue to accept re-applications from our successor clients who have
  previously had a Dog Guide from us. Please e-mail (client-services@dogguides.com) if you are a
  successor. **At this time, we do not have a date when applications will reopen** and will post any
  updates on this webpage and in our monthly newsletters."*
- **⚠ THE FAILURE MOMENT:** **Epilepsy York Region's own Webinars page tells York families to go
  there** — quoted: *"For more information about Seizure Response Dogs visit Seizure Response - Lions
  Foundation of Canada Guide Dogs."* A York family following its local epilepsy agency's referral
  arrives at a closed intake with no reopening date. **An answer that names seizure-response dogs
  without naming the closure is wrong today.**
- **How to apply (when open):** a five-step process, published: Discovery → Expression of Interest
  (phone interview) → Application + **in-home assessment (in person or virtual)** → Dog Team Matching
  → **On Campus Training in Oakville, 10–21 days residential**. `client-services@dogguides.com`.
  ⏰ The residential training requirement is itself a real barrier and is rarely surfaced.
- **URLs:** `https://www.dogguides.com/programs/seizure-response/` — **LOADED-OK (200)** ·
  `https://www.dogguides.com/programs/` — **404** (guessed) · `https://www.dogguides.com/dog-guide-programs/`
  — **404** (guessed; the live nav label is "Dog Guide Programs" but the slug differs).
- **Currency evidence:** site footer *"© 2026 Lions Foundation of Canada Dog Guides"*; the closure
  notice is written in the present tense on the live program page.
- **Cost:** ⚠ **NOT ESTABLISHED from a page I loaded.** Lions Foundation is widely described as
  providing Dog Guides at no cost to the client, but I did not load a page stating it — the two
  candidate program-index URLs 404'd. → **NEEDS-VERIFICATION** on cost only.
- **Confidence:** **HIGH** on eligibility, age gate, process and the closure; **not established** on
  cost.
- **New?** **Nothing on epilepsy or dog guides exists anywhere in `data/`** — a grep of the whole
  data directory for `lions foundation|dog guides|seizure response|epilepsy` returns hits **only in
  `data/diagnoses.csv`** (Dravet Syndrome, Tuberous Sclerosis), i.e. epilepsy exists in Antonio as a
  *diagnosis* with **no service attached to it anywhere in the landscape**.
- **Proposed disposition:** **SHIP the closure as a currency fact** attached to any epilepsy answer;
  the programme itself is province/nation-wide, so it belongs to the census layer, not to a York
  local row. **Flag to the Layer 1 census: epilepsy is a zero-service diagnosis in Antonio today.**

---

## Waymo / Epilepsy Ontario Scholarship 2026 — a live provincial funding instrument, uncarried

- **Quoted from epilepsyyork.org's home page:** *"Applications are now open for 2026 Epilepsy Ontario
  Scholarship! This year, the program is proudly supported by **Waymo** as the title sponsor. This
  scholarship has a strong legacy of impact, with **109 scholarships awarded and over $150,000 in
  funding distributed to students living with epilepsy across Ontario**."*
- **Disability hook:** *"students living with epilepsy"*.
- **Catchment:** Ontario-wide (therefore serves York).
- **URL:** `https://epilepsyyork.org/` — LOADED-OK (the announcement). The application page behind
  "CLICK HERE FOR MORE INFO" was **not loaded** — the link target was not resolved.
- **Currency evidence:** the 2026 cycle is stated open, with a named 2026 title sponsor.
- **Confidence:** MEDIUM — value, deadline and eligibility criteria not read from source.
- **Disposition: NEEDS-VERIFICATION** (province-wide → census layer, not a York row).

---

## VERIFIED ABSENCE — no paediatric epilepsy / neurology clinic with a York catchment was established

- **Method named:** (1) the province's own epilepsy-agency register enumerated in full (15 records,
  both pages) — **no clinic, and no York-region clinic partner, appears in it**; (2) EYR's own
  complete site (31 URLs from its sitemap) names **no clinic partner and no medical service** —
  its `/links` page points only to AboutKidsHealth, CEA, CLAE, Epilepsy Ontario, ILAE, IBE and the
  Best Medicines Coalition; (3) a web search for a paediatric neurology / epilepsy clinic at
  Mackenzie Health, Southlake or Oak Valley Health returned **no dedicated clinic page** for any
  York hospital (results were SickKids, McMaster Children's and US hospitals).
- **The honest statement:** York's paediatric epilepsy care route is **SickKids in Toronto**, and
  the only York-based paediatric neurology I surfaced is **private practice** (Maplekidz, Vaughan),
  which the brief puts **OUT OF SCOPE** (private clinics selling services).
- ⚠ **This is a MEDIUM-strength absence, not a hard one.** I did not drive `centralhealthline.ca`'s
  clinic taxonomy or the hospitals' own program indexes, and I did not phone. **Do not close the
  cell on this.** → carried as ABSENCE-PROVISIONAL.

---
