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

# AXIS 2 — HOME-DELIVERED MEALS WITH DISABILITY ELIGIBILITY PROSE

## ⚠ THE HAMILTON FINDING REPLICATES IN YORK, EXACTLY, AND FOR THE SAME REASON

A grep of the **entire** York finder pool (`notes/w0p2_pool/york/`) for
`meals on wheels|meal delivery|home-delivered meal|congregate din|frozen meal` returns
**ZERO matches**. Nobody on this sweep looked.

**And the reason the trap works is now demonstrated on the page, not assumed:**
**CHATS's own website never mentions disability.** Its `/getting-started/` page says its mission is
*"to advocate for and deliver high-quality person-centred home and community services to **older
adults and their caregivers**"*; its Meals on Wheels page publishes **no eligibility section at
all**. The organisation is literally named *"Community and Home Assistance to **Seniors**."*
**The disability eligibility exists only in the Ontario Health atHome registry record** — which is
maintained by the funder, not by the operator. **A finder who reads the operator's own site
concludes "seniors service" and is wrong.** That is the title-vs-eligibility trap in its purest form.

**Method used (per the brief's taxonomy rule, not keyword search):** `centralhealthline.ca` is
Ontario Health atHome's own directory and it publishes an explicit **"Eligibility / Target
Population"** field per service. It has a **region filter as a query parameter**
(`&region=YorkRegion`) and a browsable taxonomy under *Home Health and Community Supports*
(`listCategories.aspx?id=10012`, 70 service categories enumerated). I drove **`Meal Delivery
Services` (id 10107)** and **`Congregate Dining` (id 10887)** with `region=YorkRegion`. **These are
taxonomy enumerations, not keyword searches, and neither returned a round number** (6 and 1
respectively) — so **no cap was hit**.

---

## ⭐⭐ SHIP — CHATS Meals on Wheels (Community and Home Assistance to Seniors)

- **What it is:** weekly frozen-meal delivery to the home across all of York Region, with a
  doorstep security check, ordered as needed.
- **Who runs it:** CHATS — Community and Home Assistance to Seniors. Charity / Ontario Health
  atHome-funded community support service agency.
- **Catchment, in the source's own words:** *"Area Served: **York Region and South Simcoe**"*
  (centralhealthline record 142456). ⚠ Note this is the **same cross-CMSM catchment shape** the
  orchestrator recorded for YSSN Streamlined Access (B5) — York Region **plus South Simcoe**. A
  second independent body drawing the same non-standard boundary is worth carrying.
- **⭐ DISABILITY HOOK — the eligibility prose, quoted VERBATIM:**
  > **"Eligibility / Target Population: Older adults 55 years and older **and adults with
  > disabilities**"**
  **This is the sentence every finder walked past in Hamilton.** It is a disjunction: *55+* **OR**
  *adults with disabilities*. Read literally there is **no age floor on the disability limb**.
- **Ages:** 55+ on the seniors limb; **no age stated on the disability limb** — this is exactly the
  point on which the record must be confirmed by phone before it is written as "any adult".
- **Cost / value, quoted:** *"**$7.10 per entree, $3.50 each for soup, snack or dessert** ·
  **Subsidies may be available based on a fee assessment and availability of funds**"*.
  From CHATS's own page: *"Order as needed. No subscription required. **Free Delivery.** More than
  100 frozen entrees, soups, and desserts. Special dietary menu items are available, ie: diabetic,
  low fat, low salt, vegetarian, pureed, minced, **halal**."*
  ⚠ **The subsidy has NO published criteria** — "based on a fee assessment and availability of
  funds" is the whole of it. → phone ledger.
- **Named limitations, quoted (the operational layer, and it decides real cases):**
  > *"must be at home to receive meals on delivery day"* · *"upon delivery, the volunteer's route
  > sheet must be signed or initialed"* · *"clients must have access to a **working freezer** for
  > safe food storage"* · *"must be able to collect deliveries from the exterior doorway; clients in
  > need of assistance will notify the office and alternate arrangements made for delivery"* ·
  > *"CHATS cannot guarantee availability of meals in an emergency… same-day delivery cannot be
  > guaranteed"*.
  **A working freezer and the ability to reach an exterior door are hard functional gates** that a
  caregiver needs to know before applying.
- **How to apply:** *"Call * pre-registration required"*. CHATS's own page: complete the Client
  Registration Form → *"a service coordinator will contact you to complete the process. **You must
  speak to a service coordinator to proceed with registration.** Applicable fees will be quoted
  during client registration process."* Ordering: MOW order form, `mealsonwheels@chats.on.ca`, or
  voicemail **905-713-3373 ext 7021**. ⏰ *"Orders placed by 12:00 noon Monday will be delivered
  Tuesday or Wednesday of **the following week**. Orders received after 12:00 noon Monday will be
  delivered **2 weeks** following"* — a two-week lead time is a real fact for a family in crisis.
- **URLs:**
  - `https://www.centralhealthline.ca/displayService.aspx?id=142456` — **LOADED-OK** (the record
    carrying the disability eligibility)
  - `https://www.centralhealthline.ca/listServices.aspx?id=10107&region=YorkRegion` — **LOADED-OK**
    (the taxonomy enumeration)
  - `https://chats.on.ca/in-home-services/meals-on-wheels/` — **LOADED-OK**
  - `https://chats.on.ca/getting-started/` — **LOADED-OK**
  - `https://www.chats.on.ca/` — **LOADED-OK** (301→`chats.on.ca`)
  - `https://www.chats.on.ca/sitemap_index.xml` — **301, no sitemap served**
- **Contact:** **905-713-6596** · toll-free **1-877-452-4287** · fax 905-713-1705 ·
  `seniorshelp@chats.on.ca` · **240 Edward St, Suite 1, Aurora, ON L4G 3S9** · Mon–Fri 8:30am–4:30pm.
  ⚠ **240 Edward St, Aurora is the SAME BUILDING as YSSN** (Unit 3 — see orchestrator B3/B5). Two
  major York agencies at one address; worth noting for a caregiver making one trip.
- **Currency evidence:** centralhealthline record *"last completely updated on **April 6, 2026**"*;
  CHATS org record updated **April 14, 2026**; live order forms and a current fee schedule on the
  operator's own site.
- **⚠ SOURCE CONFLICT, stated honestly:** the **funder's registry** says *"and adults with
  disabilities"*; the **operator's own site** says only *"older adults and their caregivers"* and
  publishes no eligibility on the MOW page. The registry is the more authoritative and the more
  recent, but **the under-65 door is not confirmed by CHATS itself**.
- **Confidence:** **HIGH** that the program exists, its catchment, fees, route and contact.
  **MEDIUM** on the under-65 disability door (one source, contradicted by the operator's silence).
- **New?** **NOT in the York inventory.** Finder 02 saw CHATS (21 York records) and dispositioned
  the agency *"mostly out of scope"* as a seniors body, flagging only its **Vaughan Adult Day
  Program**. **Meals on Wheels was not among the records it surfaced.**
- **Proposed disposition: SHIP, with the under-65 limb → PHONE.**

---

## ⭐⭐ SHIP — Langar Seva Meal and Support Services — **free, no age gate at all, and it serves Markham, Unionville and Woodbridge**

**The strongest find on this axis.** Its eligibility names a health gate and **no age whatsoever** —
so it is unambiguously in the 0–65 band, unlike every other operator here.

- **What it is:** a volunteer-run programme delivering **five hot North-Indian vegetarian meals once
  a week** to people who cannot cook, plus friendly visiting, telephone reassurance and grocery
  delivery.
- **Who runs it:** Langar Seva (charity / volunteer-based; `langarseva.ca`).
- **Catchment, in the source's own words:** *"Area Served: Brampton, Mississauga, Oakville, North
  York, Toronto, Etobicoke, Scarborough, Woodbridge, **Markham**, **Union Ville**"*.
  ⇒ **Woodbridge = Vaughan; Markham and Unionville = Markham.** In scope for York under the brief's
  "serving it from outside it" rule — **say so explicitly: this is a GTA body whose named catchment
  reaches into two York municipalities and no further.**
- **⭐ DISABILITY / HEALTH HOOK — quoted VERBATIM, and note there is NO age criterion:**
  > *"Services are available to **all individuals** who are: • **unable to cook due to a serious
  > health issue** and • are living at home • **have no support from family**, and • are able to
  > direct their own dietary needs"*
  The four conditions are conjunctive. *"Unable to cook due to a serious health issue"* is a
  functional-impairment gate; *"have no support from family"* is a **hard exclusion that will
  disqualify most of the caregiving families Antonio serves** — carry it, do not soften it.
- **Ages:** **none published.** No floor, no ceiling.
- **Cost: "Fees: Free."**
- **How to apply, quoted:** *"To refer a client, use the online client application form available at
  www.langarseva.ca/index.html **A referral from a registered health practitioner is required**; our
  staff will also conduct a final assessment"*. ⚠ **Practitioner referral required — not
  self-referral.**
- **Also delivers:** *"Friendly visits"*, *"Telephone reassurance"*, *"Grocery Services: delivery of
  groceries"* — a small multi-service package, all free.
- **URLs:** `https://www.centralhealthline.ca/displayService.aspx?id=166572` — **LOADED-OK**.
  ⚠ `https://langarseva.ca/` — **NOT LOADED BY ME** (cited by the record only). → verify.
- **Contact:** ⚠ **NOT CAPTURED** — the record's phone block was not extracted in my pass. → the
  verifier must pull it from the same record.
- **Currency evidence:** record *"last completely updated on **June 30, 2026**"* — the freshest
  meal record in the York set.
- **Confidence:** **MEDIUM-HIGH.** Eligibility, catchment, cost, route and currency are all from the
  funder's registry; the org's own domain and its phone are unverified.
- **New?** **NOT in the inventory and in no York finder file.**
- **Proposed disposition: SHIP** (contact + own-domain verification first → NEEDS-VERIFICATION on
  those two fields only).

---

## SHIP-WITH-CAVEAT — Circle of Care, Meals on Wheels and Kosher Meals on Wheels

- **What it is:** weekly frozen meal delivery, Kosher and kosher-style, with medical/therapeutic diets.
- **Who runs it:** Circle of Care (Sinai Health) — charity. President & CEO **Carey Lucki**.
- **Catchment, quoted:** *"Area Served: **King City**, Toronto downtown and North York, **Aurora,
  Newmarket, Richmond Hill, and Vaughan**"* — **five York municipalities named** (King, Aurora,
  Newmarket, Richmond Hill, Vaughan). Not Markham, not Georgina, not East Gwillimbury, not
  Whitchurch-Stouffville.
- **⭐ DISABILITY HOOK — quoted VERBATIM, and note it is CONJUNCTIVE:**
  > *"Clients must meet **all** of the following conditions: **be 55 or older with nutritional
  > concerns; have a physical, emotional, cognitive, or developmental disability; have difficulty
  > shopping/cooking for themselves**"*
  **Disability is named explicitly and is REQUIRED, not optional** — this is not a seniors service
  that tolerates disability, it is a service that *requires* it. But the **55+ floor is also
  required**, so the in-scope window for Antonio's 0–65 population is **55–65 only**.
- **Ages:** **55+** (hard floor, conjunctive).
- **Cost:** *"**Call Circle of Care for list of pricing**"* — ⚠ **no published price.** → phone.
- **What is offered, quoted:** *"frozen entrées · soup packs (3 frozen soups) · egg and tuna
  sandwiches · Kosher and Kosher-style options available · Ensure meals replacement offered ·
  special diets available * lactose-restricted, gluten-free, dairy-free, **renal**, minced and
  pureed"*. Kosher meals *"prepared in certified Kosher kitchens under the Kashruth Council of
  Canada (COR)"*; the non-Kosher line is *"'kosher-style' and do not include pork or shellfish, and
  do not contain both meat and milk together."*
- **How to apply:** *"Call * pre-registration required"*.
- **URLs:** `https://www.centralhealthline.ca/displayService.aspx?id=142441` — **LOADED-OK** ·
  `www.circleofcare.com/meals-on-wheels` — cited by the record, **not loaded by me**.
- **Contact:** **416-635-2860** · fax 416-635-1692 · `info@circleofcare.com` · 4211 Yonge St, Suite
  401, Toronto, ON M2P 2A9. Admin Mon–Fri 8:30am–4:30pm; **delivery Tue–Fri 9am–4pm only**.
- **Currency evidence:** record *"last completely updated on **May 7, 2026**"*.
- **Confidence:** **HIGH** on eligibility and catchment; **not established** on price.
- **New?** NOT in the inventory; not in any York finder file.
- **Proposed disposition: SHIP** for the 55–65 band, with the **55+ floor stated plainly** so an
  answer never sends a 40-year-old there. Price → PHONE.

---

## OUT-OF-SCOPE — recorded with the excluding quote so the next sweep does not re-litigate

| Operator | York coverage claimed | The EXCLUDING quote, verbatim | URL |
|---|---|---|---|
| **Bernard Betel Centre for Creative Living — Meals on Wheels** | *"Toronto (North York) and York Region"* | **"Eligibility / Target Population: Older adults"** — no disability limb, no age floor given, seniors framing only. $14 per meal. Service area described as *"from Centre St to Wilson Ave, and from Dufferin St to Yonge St"* — **that corridor is in North York, not York Region**, so the "York Region" claim in the Area Served field is not supported by the record's own geographic description. | `centralhealthline.ca/displayService.aspx?id=142408` — LOADED-OK (updated **September 10, 2025**) |
| **Heart to Home Meals — York Region, Bradford, Caledon and Orangeville** | *"…and York Region"* | **NO ELIGIBILITY FIELD AT ALL** — the record publishes none. *"Fees: $40 minimum order * Free delivery"*, *"Application: Order online or by phone"*. This is a **commercial frozen-meal retailer**, which the brief puts OUT of scope ("private businesses"). Worth one line in routing knowledge — it delivers to all nine municipalities with no eligibility gate and no referral — **but it is not a row.** | `centralhealthline.ca/displayService.aspx?id=225151` — LOADED-OK (updated **January 27, 2026**) |
| **Muslim Welfare Canada — Halal Meals on Wheels** | filed under Meal Delivery in the York Region result set | **"Area Served: Toronto (Malvern, Scarborough)"** — the record's own catchment field **excludes York entirely**; the service is *"distribution of bagged lunch in downtown Toronto area each Saturday for individuals who are homeless or in need."* Appears in the York result set as a **false positive of the index's region filter**. | `centralhealthline.ca/displayService.aspx?id=143509` — LOADED-OK (updated **September 30, 2025**) |
| **Carefirst Seniors and Community Services Association** | *"Toronto, York Region and Peel Region"* | Carefirst is a real York-serving CSS agency, but **its published service list contains no meal programme**: the record enumerates 17 named services (Assisted Living, Lifeline, Chronic Disease Management Centre, Diabetes Education, Elder Abuse Helpline, GAIN Clinic, Home Care, Adult Day Programs, Supportive Housing, Transitional Care, Transportation, Vocational Training, Youth Leadership…) and **not one is a meal service**. Eligibility field reads simply *"Adults"*. **Recorded so nobody sweeps it again for meals.** | `centralhealthline.ca/displayService.aspx?id=50230` — LOADED-OK (updated **March 31, 2026**) |
| **Social Services Network / SSN Seniors Program** | York Region | **"Eligibility / Target Population: Seniors"**; *"Fees: None"*. No meal service in its two-item programme list (*"Information and Referral"*, *"Seniors Program"*). | `centralhealthline.ca/displayService.aspx?id=131660` — LOADED-OK |

---

## VERIFIED ABSENCE — congregate dining in York Region

- **Method named:** taxonomy enumeration, not keyword search. `centralhealthline.ca`'s **Congregate
  Dining** category (`listServices.aspx?id=10887`) filtered to `region=YorkRegion` — **LOADED-OK**,
  and it returns **exactly one record**, *"CHATS — Virtual Social and Wellness Programs"*, which is
  a **virtual** programme, not a dining room.
- **The honest statement: there is no in-person congregate dining programme listed for York Region
  in Ontario Health atHome's own directory.** ⚠ Municipal seniors-centre lunch programmes may exist
  outside this directory and would be seniors-scoped anyway. Recorded as an absence **in this
  source**, with the source named — not as a claim that no lunch is served anywhere in York.

## COVERAGE MAP — meal delivery with an under-65 disability door, by municipality

| Municipality | CHATS MOW (55+ **or** disability) | Langar Seva (no age gate) | Circle of Care (55+ **and** disability) |
|---|---|---|---|
| Aurora | ✅ (York Region-wide) | — | ✅ |
| East Gwillimbury | ✅ | — | — |
| Georgina | ✅ | — | — |
| King | ✅ | — | ✅ (King City) |
| Markham | ✅ | ✅ **(Markham + Unionville)** | — |
| Newmarket | ✅ | — | ✅ |
| Richmond Hill | ✅ | — | ✅ |
| Vaughan | ✅ | ✅ **(Woodbridge)** | ✅ |
| Whitchurch-Stouffville | ✅ | — | — |

**⇒ Every one of the nine municipalities has at least one meal-delivery route whose published
eligibility names disability. Antonio carries none of them.**

---

# AXIS 3 — MYCOMMUNITYHUB AND THE DSO CENTRAL EAST AGENCY LIST

## PART A — MYCOMMUNITYHUB: swept, via its REST API, completely

Finder 02 recorded MyCommunityHub as **unswept** and noted a dead sub-agent had claimed "37
agencies" but saved nothing. **It is now swept, and the number is 42, not 37.**

### How it was done (the method matters — a fetch-only agent gets nothing here)
1. `https://www.mycommunityhub.ca` — **connection failure (000)**; `https://mycommunityhub.ca` —
   **LOADED-OK**. (The `www` host does not resolve. A finder probing only `www.` would call this
   site dead.)
2. `mycommunityhub.ca/sitemap.xml` and `/robots.txt` — **both empty**. Marketing site is WordPress;
   **the actual product is an Angular SPA at `https://v2.mycommunityhub.ca/`** whose routes are
   hash-fragment filters (`#/list?f={"agencyIds":[41]…}`) — **invisible to any crawler and to
   WebFetch.**
3. The SPA's own config file gave up the backend:
   `https://v2.mycommunityhub.ca/assets/config/config.js` — **LOADED-OK**, containing
   `window.apiUrl = 'https://api.v2.mycommunityhub.ca/api/'` and
   **`window.mdpLoginUrl = 'https://mydirectplan.com/web/'`**.
4. **`https://api.v2.mycommunityhub.ca/api/agencies?pageSize=100` — HTTP 200, `totalCount: 42`,
   all 42 returned.** `https://api.v2.mycommunityhub.ca/api/programs?pageSize=500&pageNumber=N` —
   HTTP 200, `totalCount: 1132`, **all 1132 retrieved over 3 pages.**
   ⚠ **CAP ESTABLISHED EMPIRICALLY, per the brief:** the programs endpoint **caps at 500 records
   per request** regardless of `pageSize`. `skip` / `offset` / `cursor` / `start` / `pageIndex` are
   all **silently ignored** (each returned the identical first record, id 55925); **only
   `pageNumber` paginates.** A finder using `skip=` would have reported 500 programs and believed
   it had them all. **Recorded for the runbook.**
5. Endpoints probed and **404**: `/api/agency`, `/api/Agency`, `/api/agency/list`, `/api/agency/all`,
   `/api/organization(s)`, `/api/lookup/agency`, `/api/public/agency`, `/api/event(s)`,
   `/api/program`, `/api/offerings`, `/api/courses`, `/api/classes`, `/api/items`, `/api/catalog`.
   `/api/activities` — **401** (authenticated).

### ⭐ Structural fact: MyCommunityHub is wired to MyDirectPlan
`window.mdpLoginUrl = 'https://mydirectplan.com/web/'` — the platform carries a **MyDirectPlan
login integration**. MyDirectPlan is the Passport/SSAH claim-submission service. **So the spend
loop is: find the program on MyCommunityHub → pay → claim through MyDirectPlan.** The site's own
banner confirms the funding frame: *"Are you managing **Passport funding**? … Learn more about the
updates for **Passport funding** and **SSAH funding**."* (survey *"will remain open until October
2026"*). Neither platform is in Antonio.

### What it is, in its own words
> *"MyCommunityHub is a registration service created to help **people with developmental
> disabilities or Autism, their families, and caregivers**, discover and register for programs and
> services in their community."*

That sentence is the platform-level disability hook. Individual programs carry their own age gates.

### ⚠ WHAT THE PROVIDER SWEEP ACTUALLY YIELDS: almost nothing NEW — and that is the finding
Of 42 agencies, **five have a York-Region registered address**, and **four of those are already
known**:

| Agency | MCH address (from the API) | Status |
|---|---|---|
| Community Living Central York (id 7102) | 575 Penrose St, **Newmarket** L3Y 5L5 | **ALREADY CARRIED** (`loc_community_living_central_york`) |
| Community Living York South (id 41) | 101 Edward Avenue, **Richmond Hill** L4C 5E5 | **ALREADY CARRIED** (`loc_community_living_york_south`) |
| Kerry's Place Autism Services (id 60) | 34 Berczy Street, **Aurora** L4G 1W9 | **ALREADY CARRIED** (`loc_kerrys_place`) |
| **Reena (id 48927)** | **927 Clark Ave West, Thornhill L4J 8G6** | **NOT CARRIED** — finder 02 named it once in `02_211index.md` as *"Reena (York presence)"* but **it has no record in `02_211index_extract.md`.** Worked up below. |
| DramaWay (id 40619) | 11 Emmett Ave, **"York"** E6M2E3 | **⚠ FALSE POSITIVE — see below** |

**⚠ THE YORK COLLISION, CAUGHT IN THE DATA.** DramaWay's MyCommunityHub city field reads literally
**"York"**. **It is not York Region.** Emmett Avenue is in the **former City of York, Toronto**
(Mount Dennis), and the record's postal code `E6M2E3` is not even an Ontario code (`E` = New
Brunswick) — i.e. the field is junk. **This is precisely the collision the task warned about, and
it is sitting inside a provincial platform's database.** Any automated York filter over
MyCommunityHub picks DramaWay up as a York agency. It is Toronto. Recorded so nobody re-derives it.

Also captured for **other W0P2 areas** (flagged, not York rows): **Rygiel Supports — Hamilton**
(id 46272) · **Community Living Association [South Simcoe] — Alliston** (id 2863) · **E3 Community
Services — Collingwood** (36259) · **Brampton Caledon Community Living** (3067) · **Community Living
Mississauga** (48584).

---

## ⭐⭐ THE REAL PRIZE: PUBLISHED FEE-FOR-SERVICE PRICES, WITH SUPPORT RATIOS

**This is the axis the Toronto sweep measured at ZERO and that finder 02's dead sub-agent was
chasing.** The `/api/programs` payload carries `price`, `minAge`, `maxAge`, `startDate`, `endDate`,
`spacesRemaining`, `waitlistCount` and `status` per program. **205 of the 1132 programs are linked
to York agencies.** All statuses read `Open`. Fall 2026 sessions are live.

### Reena — Outreach Fall 2026 — **the same program priced three ways by SUPPORT RATIO**
**This is the single most useful thing on this axis.** A family budgeting Passport dollars needs the
ratio price, and it is published nowhere a caregiver would look.

| Program (Fall 2026, 8 weeks) | 1 : 3 | 1 : 1 | 1 : 1½ | Ages |
|---|---|---|---|---|
| **ATHLETIC CLUB** (Wednesday evenings, from 2026-10-21) | **$484.50** | **$816.00** | **$1,224.00** | 7+ |
| **COOKING CLUB** (Thursday evenings, from 2026-10-22) | **$484.50** | **$816.00** | **$1,224.00** | 10+ |
| **SUNDAY FRIENDS CLUB** (Sundays, from 2026-10-18) | **$816.00** | **$1,326.00** | **$1,606.50** | 6+ |
| **BEST BUDDIES CLUB** (Tuesday evenings, from 2026-10-20) | — | **$816.00** | **$1,204.00** | 6+ |
| **CAFÉ LUNDI** (Monday evenings, 8 separate weekly bookings from 2026-10-19) | **$46.00 per week**, ratio **1:5+** | — | — | 17+ |
| Outreach Summer Camp Reena 2026 (three ratios) | **$0.00** listed | | | 0+ |

**⇒ A 1:1½ place costs roughly 2.5× a 1:3 place in the same club.** Nothing in Antonio lets a
family see that. **⏰ And CAFÉ LUNDI is sold week-by-week at $46** — an unusually low-commitment
entry point, and the only 1:5+ ratio offered.

### Community Living Central York — 11 programs, Fall 2026, **ages 16/18+**
Eight-week blocks: **8 Week Cooking Program — $500** (four variants: *Build-A-Bowl Dinner Club*,
*Fresh & Fast: Healthy Cooking Made Simple*, *Pasta Night*, *Taco Tuesday*) · **8 Week Art
Program — $400** (two intakes). Single-day outings at **$100 each**: *Toronto Zoo* (2026-09-05),
*Apple Picking at Brooks Farm* (09-12), *Pottery and Painting Day* (09-19), *Fall Craft & Café*
(09-26), *Round the Bend Farm — Pumpkin Picking* (10-03). Spaces remaining 9–15 per program at time
of read.

### Community Living York South — 20 programs, **ages 19+**, the cheapest in York
**$25** *Seniors Sensory Art Workshop* / *Country Hoedown* · **$35** *Longo's Cooking Class* ×4 ·
**$40** *Halloween Party*, *Seniors Sensory Art Session* · **$50** *First Aid Basics* · **$60**
*Chunky Blanket Making* · **$75** *Basic Literacy Skills*, *Holiday Wreath Arrangement Workshop* ·
**$80/$140** *Scrapbooking* · **$120** *Creativity and Horse Play*, *Discovery Pathways* · **$150**
*Connect & Explore*, *Drama* · **$200** *Floral Arrangement Lessons* · **$0** *C4B August 2026*.

### Kerry's Place Autism Services — 152 programs, **half of them free**
Price range **$0 – $2,000**, **75 of 152 free**, median **$40**. Ages 0–18. ⚠ **The named
locations are overwhelmingly OUTSIDE York** — Guelph, Mississauga, Brampton, Milton, Peel, Oshawa
appear in the program titles (*"PA Day Camp - Peel - Ages 6-12"*, *"FUNdamentals - Guelph - Ages
5-9"*, *"Saturday Day Respite Group - Oshawa"*). **Kerry's Place is registered at an Aurora address
but its MyCommunityHub programme catalogue is largely served elsewhere.** That is a real and
non-obvious fact for a York family and should not be flattened into "Kerry's Place runs programs
near you."

- **Disability hook (platform level), quoted:** *"…created to help **people with developmental
  disabilities or Autism**, their families, and caregivers…"*
- **URLs:** `https://mycommunityhub.ca/` — **LOADED-OK** · `https://www.mycommunityhub.ca` —
  **000 / DNS failure** · `https://v2.mycommunityhub.ca/` — **LOADED-OK (SPA shell only)** ·
  `https://v2.mycommunityhub.ca/assets/config/config.js` — **LOADED-OK** ·
  `https://api.v2.mycommunityhub.ca/api/agencies?pageSize=100` — **LOADED-OK, JSON, 42 records** ·
  `https://api.v2.mycommunityhub.ca/api/programs?pageSize=500&pageNumber=1..3` — **LOADED-OK, JSON,
  1132 records** · `https://mycommunityhub.ca/partner/` and `/frequently-asked-questions/` — not
  loaded.
- **Currency evidence:** Fall 2026 sessions with 2026-09 to 2027-03 dates, live
  `spacesRemaining` counts, a Passport survey *"open until October 2026"*, and a
  `wp-content/uploads/**2026/08**/MCH-Terms-Of-Use-and-Privacy-Policy-2026.pdf`.
- **Confidence: HIGH** on the platform, the 42-agency enumeration, the 1132-program catalogue and
  every price above — read from the operator's own API. **MEDIUM** on Reena as an entity (address
  and description from the API; I did not load `reena.org`).
- **Proposed disposition:**
  - **SHIP — MyCommunityHub** as a `community_hub` / registration-and-spend route for York, with
    the MyDirectPlan link.
  - **SHIP — Reena** as a York (Vaughan/Thornhill) `service_provider`, after loading its own site.
  - **DEPTH** on `loc_community_living_central_york`, `loc_community_living_york_south` and
    `loc_kerrys_place` — the price lists and the Kerry's-Place-programs-are-elsewhere caveat.
  - **OUT-OF-SCOPE — DramaWay** (Toronto, false positive), recorded with its reason.

### Reena — the description, quoted (URL-decoded from the API's `description` field)
> *"Reena is a non-profit organization that promotes dignity, individuality, independence, personal
> growth and community inclusion for **people with diverse abilities** within a framework of Jewish
> culture and values."*
> *"Welcome to Reena's thriving social programs, where we are dedicated to fostering inclusivity and
> celebrating diversity. Our social initiatives serve as the heartbeat of a warm and supportive
> community, offering a diverse range of engaging activities throughout the year."*
- **Address (from the API): 927 Clark Ave West, Thornhill, ON L4J 8G6** — **L4J is Vaughan.** In York.
- ⚠ **NO PHONE, NO EMAIL, NO WEBSITE in the API record** (all blank). → the verifier must take
  contact from Reena's own site.
- **New?** **NOT in the inventory; no record in `02_211index_extract.md`.**

### Corrections handed to the row build (DEPTH, from the API's own description fields)
- **Community Living Central York — a catchment in its OWN words, which we do not carry:**
  > *"We provide essential daily living supports to people who have a developmental disability. Our
  > programs currently serve over **450 individuals** who reside in **Aurora, East Gwillimbury,
  > Newmarket, Township of King, and Whitchurch Stouffville**."* Founded **1954**.
  **Five named municipalities — not all nine.** A York family in Markham or Vaughan is not in CLCY's
  catchment. → `notes/w0p2_pool/york/00_corrections_07_blindspots.md`.
- **Community Living York South:** *"supports people with **intellectual disabilities**… provides
  residential and community participation supports to over **300 people** who have an intellectual
  disability."*

---
