# York W0P2 — STRUCTURED EXTRACT of the 07-BLINDSPOTS file family
Source files: `york/07_blindspots.md` · `york/07_blindspots_hunt.md`
Judged ALREADY_CARRIED against `00_inventory_york.md` **and against `data/*.csv` directly**.
No cross-family dedup attempted beyond the explicit checks noted per record.
Shape copied from `notes/w0p2_pool/01_municipal_extract.md`.

### 1. Epilepsy York Region (EYR)
KIND: organisation
CATCHMENT: Epilepsy Ontario's agency register, **AREAS SERVED** field, verbatim: "Aurora | East Gwillumbury [sic] | Georgina | King Township | Markham | Newmarket | Richmond Hill | Vaughan | Whitchurch-Stouffville" — **all nine York municipalities, no more, no less**. EYR's own site: "we support all individuals and families living with epilepsy across York Region". 211Central: "Residency Requirements: York Region"
DISABILITY_HOOK: "provides support, education and advocacy to an estimated 7,300 to 14,600 people with epilepsy and their families in York Region"; support groups condition-gated — adults group is "A monthly social support group for adults, 18 years and up" for "those living with epilepsy"; parent group "for parents of a child, of any age, living with epilepsy". ⚠ The 211 Resource Centre record's "All those interested in learning more about epilepsy and seizure disorders" is open-access prose for THAT service only — **finder 02 generalised it to the whole agency; that is a misread**
AGES: whole lifespan. Adult group 18+; children's club and camp for children; parent group for parents of a child of any age
COST: "Fees: None" (211Central). "We have a variety of educational booklets available for free"
ROUTE: "Please contact us at info@epilepsyyork.org with any questions, inquiries or to sign-up for our programs" — or phone. No form, no eligibility screen published
SERVICES (complete, enumerated from its own sitemap — not a sample): Education & Training incl. "Seizure Training and First Aid" and "Epilepsy & Physical Disabilities" presentations · Community Outreach (YRDSB + York Catholic DSB, group homes, community centres) · **Glimmer of Hope (GOH) Summer Camp** for children with epilepsy, running "every summer" since 2021 · Webinars · Social Programming (Children & Family Community Club, includes siblings) · Support Groups ×2 · Spark Sheets (29 EN + 19 FR plain-language titles incl. "FINANCIAL SUPPORT IN ONTARIO", "DRUG BENEFIT PROGRAMS IN ONTARIO", "EPILEPSY & DRIVING IN ONTARIO") · Medication Updates · physical Resource Centre
URLS: https://epilepsyyork.org/ — LOADED-OK · /our-agency, /education-%26-training, /community-outreach, /goh-summer-camp, /support-groups, /social-programming, /webinars, /links, /spark-sheets, /contact-us-1 — **all LOADED-OK** · https://epilepsyyork.org/sitemap.website.xml — LOADED-OK (31 URLs = full site) · https://epilepsyontario.org/agency/epilepsy-york-region/ — LOADED-OK (independent verification) · https://211central.ca/record/97166110/ — LOADED-OK
CONTACT: 6356 Main Street, Stouffville, ON L4A 1G9 · 905-640-8000 · toll free 1-866-374-5377 (1-800-EPILEPSY) · fax 905-640-0038 · info@epilepsyyork.org · **Mon–Thu 10am–4pm only (four-day week)**. Staff: Claudia Cozza, Executive Director (ccozza@); Jayme Oppen, Director of Social Services (joppen@); Tina Ng, Office & Media Administrator (tng@)
CURRENCY_EVIDENCE: home page "2026 Glimmer of Hope Golf Tournament … registration is now open" and "Applications are now open for 2026 Epilepsy Ontario Scholarship"; sitemap contains /2026-eam-%26-pd-package; support-group next meetings **Thursday June 4 2026** and **Monday June 8 2026**; 211Central record **Last Updated April 12, 2026**
FINDER_CONFIDENCE: high — all six tests met from two independent non-self sources
ALREADY_CARRIED: **no** — nothing epilepsy-related exists in `data/` except two diagnosis rows (`dx_dravet_syndrome`, `dx_tuberous_sclerosis`)
SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: Fills a category measured at ZERO coverage in Hamilton; the only epilepsy body with a York catchment, and its catchment is stated municipality-by-municipality by the provincial network.
SOURCE_SECTION: 07_blindspots.md — "AXIS 1 … ⭐ Epilepsy York Region (EYR)"

### 2. GOH (Glimmer of Hope) Summer Camp — Epilepsy York Region
KIND: program
CATCHMENT: York Region (inherits EYR's catchment)
DISABILITY_HOOK: "we had always dreamt of running a camp for **children living with epilepsy**… Since then we have offered families a fun and exciting camp experience **every summer**"
AGES: **NO-ELIGIBILITY-PROSE** — no age range published
COST: **NO-ELIGIBILITY-PROSE** — no fee published
ROUTE: "Email us at info@epilepsyyork.org for more information"
URLS: https://epilepsyyork.org/goh-summer-camp — LOADED-OK
CONTACT: 905-640-8000 · info@epilepsyyork.org
CURRENCY_EVIDENCE: funded by the Glimmer of Hope Golf Tournament, whose **2026** edition has open registration on the home page
FINDER_CONFIDENCE: medium — existence and disability gate high; age, fee and intake unpublished
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **PHONE**
RATIONALE: A condition-specific children's camp is a high-value answer, but three of the four fields a caregiver needs are unpublished.
SOURCE_SECTION: 07_blindspots.md — Axis 1, EYR services

### 3. Penmore Financial Child and Youth with Epilepsy Awards
KIND: program (funding)
CATCHMENT: York Region (an EYR programme)
DISABILITY_HOOK: **NO-ELIGIBILITY-PROSE** — named only in Epilepsy Ontario's service list for EYR; the name implies children/youth with epilepsy
AGES / COST / ROUTE: not published anywhere
URLS: https://epilepsyontario.org/agency/epilepsy-york-region/ — LOADED-OK (the only mention) · **absent from all 31 pages of epilepsyyork.org's sitemap**
CONTACT: EYR 905-640-8000 · info@epilepsyyork.org
CURRENCY_EVIDENCE: none — cannot tell whether it still runs
FINDER_CONFIDENCE: low
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **PHONE**
RATIONALE: A named local funding instrument for children with epilepsy that exists on the parent body's page and nowhere on the operator's own site — the classic "may have quietly ended" shape.
SOURCE_SECTION: 07_blindspots.md — Axis 1, EYR services

### 4. Seizure Response Dog Guides — Lions Foundation of Canada Dog Guides
KIND: program — **⛔ INTAKE CLOSED**
CATCHMENT: national — "trained to assist **Canadians**"; in scope for York under the brief's "serving it from outside it" rule
DISABILITY_HOOK: "Seizure Response Dog Guides are trained to assist Canadians (**14 years or older**) diagnosed with **intractable epilepsy** through specific tasks. These Dog Guides are trained to bark in response to a seizure, go and get someone inside the home, fetch a medical kit or phone, and provide comfort during a recovery period"
AGES: **14+**
COST: ⚠ **NOT ESTABLISHED** — widely described as free, but I loaded no page stating it (two candidate index URLs 404'd)
ROUTE: five published steps — Discovery → Expression of Interest (phone interview) → Application + **in-home assessment** → Dog Team Matching → **On Campus residential training in Oakville, 10–21 days**. client-services@dogguides.com
⛔ STATUS, quoted: "**Please note that Applications are currently closed for the Program.** We will, however, continue to accept re-applications from our successor clients… **At this time, we do not have a date when applications will reopen**"
⚠ FAILURE MOMENT: **Epilepsy York Region's own Webinars page refers York families here** — "For more information about Seizure Response Dogs visit Seizure Response - Lions Foundation of Canada Guide Dogs." A York family following its local agency's referral hits a closed intake.
URLS: https://www.dogguides.com/programs/seizure-response/ — **LOADED-OK** · https://www.dogguides.com/programs/ — 404 (guessed) · https://www.dogguides.com/dog-guide-programs/ — 404 (guessed)
CONTACT: 152 Wilson Street, Oakville, ON L6K 0G6 · (905) 842-2891 · client-services@dogguides.com · charity 13024 5129 RR0001
CURRENCY_EVIDENCE: footer "© 2026 Lions Foundation of Canada Dog Guides"; closure notice in the present tense on the live programme page
FINDER_CONFIDENCE: high on eligibility, age gate, process and closure; not established on cost
ALREADY_CARRIED: no — zero hits for "dog guides"/"seizure response" in `data/`
SUGGESTED_DISPOSITION: **SHIP the closure as a currency fact** attached to epilepsy answers; the programme itself is national → census layer, not a York row
RATIONALE: A live-looking page for a programme not currently accepting anyone, sitting at the end of a referral our own new epilepsy row would create.
SOURCE_SECTION: 07_blindspots.md — Axis 1

### 5. Waymo / Epilepsy Ontario Scholarship 2026
KIND: program (funding)
CATCHMENT: Ontario-wide (therefore serves York)
DISABILITY_HOOK: "**students living with epilepsy** across Ontario"
COST/VALUE: "109 scholarships awarded and over **$150,000** in funding distributed"; per-award value not stated
ROUTE: "Applications are now open for 2026 Epilepsy Ontario Scholarship!" — application page behind a "CLICK HERE FOR MORE INFO" link **not resolved by me**
URLS: https://epilepsyyork.org/ — LOADED-OK (the announcement only)
CURRENCY_EVIDENCE: 2026 cycle stated open, named 2026 title sponsor (Waymo)
FINDER_CONFIDENCE: medium — value, deadline and criteria unread
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION** (province-wide → census layer, not a York row)
SOURCE_SECTION: 07_blindspots.md — Axis 1

### 6. The Ontario epilepsy-agency network — catchment structure
KIND: standing fact / absence (cross-area)
CATCHMENT: the complete Ontario register, 15 records, **both paginated pages read** — this is an enumeration, not a capped search
CONTENT: Epilepsy Sudbury · Canadian League Against Epilepsy (Markham) · Canadian Epilepsy Alliance · Epilepsy Niagara · Epilepsy North Bay · Epilepsy Sault Ste Marie · **Epilepsy York Region (Stouffville)** · Epilepsy Ottawa · Epilepsy South Central Ontario (Mississauga) · Epilepsy Durham Region (Whitby) · Epilepsy South Eastern Ontario (Kingston) · Seizure & Brain Injury Centre (Timmins) · **Epilepsy Toronto** (AREAS SERVED: "Toronto") · Epilepsy Peterborough & Area · Epilepsy Southwestern Ontario (London)
⇒ **York families do NOT route to Toronto or Simcoe** — the task's catchment-boundary question, settled.
⇒ **CROSS-AREA FLAGS (not York rows): there is NO epilepsy agency for SIMCOE, and none for HAMILTON, HALTON or PEEL** — the nearest is Epilepsy South Central Ontario, Mississauga. Someone should read ITS AREAS SERVED field before those areas are closed.
⇒ **Epilepsy Ontario itself is headquartered INSIDE York Region**: "Unit 15 – 470 North Rivermede Road, Concord, ON L4K 3R8 · 905-738-9431" (Concord = Vaughan). Charity 11890 0844 RR0001
URLS: https://epilepsyontario.org/agency/?region=ontario — LOADED-OK · https://epilepsyontario.org/agency/page/2/?region=ontario — LOADED-OK · https://epilepsyontario.org/agency/epilepsy-toronto/ — LOADED-OK
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **SHIP** the York catchment fact; the cross-area items are **FLAGS for other areas**
SOURCE_SECTION: 07_blindspots.md — Axis 1

### 7. Paediatric epilepsy / neurology clinic with a York catchment
KIND: **absence (PROVISIONAL)**
METHOD NAMED: (1) the province's epilepsy-agency register enumerated in full — no clinic and no York clinic partner in it; (2) EYR's complete 31-URL site names no clinic partner and no medical service (its /links page points only to AboutKidsHealth, CEA, CLAE, Epilepsy Ontario, ILAE, IBE, Best Medicines Coalition); (3) a web search for paediatric neurology/epilepsy clinics at Mackenzie Health, Southlake and Oak Valley returned no dedicated clinic page for any York hospital
FINDING: York's paediatric epilepsy route appears to be **SickKids in Toronto**; the only York-based paediatric neurology surfaced is **private practice (Maplekidz, Vaughan)**, which the brief puts OUT OF SCOPE
FINDER_CONFIDENCE: medium — ⚠ I did **not** drive centralhealthline's clinic taxonomy, did not exhaust the hospitals' own programme indexes, and did not phone
SUGGESTED_DISPOSITION: **ABSENCE-PROVISIONAL — do NOT close the cell on this**
SOURCE_SECTION: 07_blindspots.md — Axis 1, VERIFIED ABSENCE

### 8. CHATS Meals on Wheels — Community and Home Assistance to Seniors
KIND: program
CATCHMENT: "Area Served: **York Region and South Simcoe**" — ⚠ the same cross-CMSM shape the orchestrator recorded for YSSN Streamlined Access (B5)
DISABILITY_HOOK: **"Eligibility / Target Population: Older adults 55 years and older AND ADULTS WITH DISABILITIES"** — a disjunction; **no age floor stated on the disability limb**. ⚠ **This is the exact sentence every finder walked past in Hamilton.** ⚠ **CHATS's own website never mentions disability**: /getting-started/ says its mission is "to advocate for and deliver high-quality person-centred home and community services to **older adults and their caregivers**", and the Meals on Wheels page publishes **no eligibility section at all**. **The disability eligibility exists only in the funder's registry record.**
AGES: 55+ on one limb; **unstated on the disability limb** — the field that must be phoned
COST: "**$7.10 per entree, $3.50 each for soup, snack or dessert** · **Subsidies may be available based on a fee assessment and availability of funds**" (⚠ subsidy criteria unpublished). Operator's own page: "Order as needed. No subscription required. **Free Delivery.** More than 100 frozen entrees, soups, and desserts. Special dietary menu items are available, ie: diabetic, low fat, low salt, vegetarian, pureed, minced, **halal**"
ROUTE: "Call * pre-registration required" → Client Registration Form → "a service coordinator will contact you… **You must speak to a service coordinator to proceed with registration.** Applicable fees will be quoted during client registration process." Orders: form, mealsonwheels@chats.on.ca, or voicemail 905-713-3373 ext 7021. ⏰ "Orders placed by 12:00 noon Monday will be delivered Tuesday or Wednesday of **the following week**. Orders received after 12:00 noon Monday will be delivered **2 weeks** following"
NAMED LIMITATIONS (hard functional gates): "must be at home to receive meals on delivery day" · "clients must have access to a **working freezer** for safe food storage" · "must be able to collect deliveries from the exterior doorway" · "CHATS cannot guarantee availability of meals in an emergency… same-day delivery cannot be guaranteed"
URLS: https://www.centralhealthline.ca/displayService.aspx?id=142456 — LOADED-OK · https://www.centralhealthline.ca/listServices.aspx?id=10107&region=YorkRegion — LOADED-OK (taxonomy enumeration) · https://chats.on.ca/in-home-services/meals-on-wheels/ — LOADED-OK · https://chats.on.ca/getting-started/ — LOADED-OK · https://www.chats.on.ca/ — LOADED-OK (301→chats.on.ca) · https://www.chats.on.ca/sitemap_index.xml — 301, no sitemap served
CONTACT: 905-713-6596 · toll-free 1-877-452-4287 · fax 905-713-1705 · seniorshelp@chats.on.ca · **240 Edward St, Suite 1, Aurora, ON L4G 3S9** · Mon–Fri 8:30am–4:30pm. ⚠ **Same building as YSSN (Unit 3) and DSO Central East**
CURRENCY_EVIDENCE: centralhealthline record "last completely updated on **April 6, 2026**"; CHATS org record updated **April 14, 2026**; live order forms + current fee schedule on the operator's site
⚠ SOURCE_CONFLICT: funder's registry says "and adults with disabilities"; operator's own site says only "older adults and their caregivers" and publishes no MOW eligibility
FINDER_CONFIDENCE: high on programme/catchment/fees/route/contact; **medium on the under-65 disability door** (one source, contradicted by the operator's silence)
ALREADY_CARRIED: **no.** Finder 02 saw CHATS (21 York records) and dispositioned the agency "mostly out of scope" as a seniors body, flagging only its Vaughan Adult Day Program. Meals on Wheels was not among the records it surfaced
SUGGESTED_DISPOSITION: **SHIP**, with the under-65 limb → **PHONE**
RATIONALE: The Hamilton critic's measured blind spot, replicated exactly in York, with the mechanism now demonstrated on the page rather than assumed.
SOURCE_SECTION: 07_blindspots.md — "AXIS 2 … ⭐⭐ SHIP — CHATS Meals on Wheels"

### 9. Langar Seva Meal and Support Services
KIND: program
CATCHMENT: "Area Served: Brampton, Mississauga, Oakville, North York, Toronto, Etobicoke, Scarborough, **Woodbridge**, **Markham**, **Union Ville**" — Woodbridge = Vaughan; Markham/Unionville = Markham. In scope under the "serving it from outside it" rule
DISABILITY_HOOK: "Services are available to **all individuals** who are: • **unable to cook due to a serious health issue** and • are living at home • **have no support from family**, and • are able to direct their own dietary needs" — **conjunctive, and there is NO age criterion at all**. ⚠ "have no support from family" is a hard exclusion that will disqualify most caregiving families — carry it, do not soften it
AGES: **none published** — no floor, no ceiling. The only meal operator unambiguously inside the 0–65 band
COST: **"Fees: Free"**
ROUTE: "To refer a client, use the online client application form available at www.langarseva.ca/index.html **A referral from a registered health practitioner is required**; our staff will also conduct a final assessment" — ⚠ not self-referral
ALSO DELIVERS: "5 North-Indian, vegetarian, hot meals once-a-week"; friendly visiting; telephone reassurance; "Grocery Services: delivery of groceries" — all free
URLS: https://www.centralhealthline.ca/displayService.aspx?id=166572 — LOADED-OK · ⚠ https://langarseva.ca/ — **NOT LOADED BY ME**
CONTACT: ⚠ **NOT CAPTURED** — the record's phone block was not extracted in my pass; the verifier must pull it from the same record
CURRENCY_EVIDENCE: record "last completely updated on **June 30, 2026**" — the freshest meal record in the York set
FINDER_CONFIDENCE: medium-high — eligibility, catchment, cost, route and currency all from the funder's registry; own domain and phone unverified
ALREADY_CARRIED: **no** — and in no York finder file
SUGGESTED_DISPOSITION: **SHIP** (contact + own-domain verification first → NEEDS-VERIFICATION on those two fields only)
RATIONALE: The only York-serving meal delivery with a health/disability gate and **no age gate**, and it is free.
SOURCE_SECTION: 07_blindspots.md — Axis 2

### 10. Circle of Care — Meals on Wheels and Kosher Meals on Wheels
KIND: program
CATCHMENT: "Area Served: **King City**, Toronto downtown and North York, **Aurora, Newmarket, Richmond Hill, and Vaughan**" — five York municipalities; **not** Markham, Georgina, East Gwillimbury or Whitchurch-Stouffville
DISABILITY_HOOK: "Clients must meet **all** of the following conditions: **be 55 or older with nutritional concerns; have a physical, emotional, cognitive, or developmental disability; have difficulty shopping/cooking for themselves**" — **disability is REQUIRED, not merely tolerated**, but the 55+ floor is also required
AGES: **55+ hard floor (conjunctive)** ⇒ in-scope window for Antonio's 0–65 population is **55–65 only**
COST: "**Call Circle of Care for list of pricing**" — ⚠ no published price
ROUTE: "Call * pre-registration required"
OFFER: "frozen entrées · soup packs (3 frozen soups) · egg and tuna sandwiches · Kosher and Kosher-style options · Ensure meals replacement offered · special diets… lactose-restricted, gluten-free, dairy-free, **renal**, minced and pureed"; Kosher "prepared in certified Kosher kitchens under the Kashruth Council of Canada (COR)"
URLS: https://www.centralhealthline.ca/displayService.aspx?id=142441 — LOADED-OK · www.circleofcare.com/meals-on-wheels — cited by the record, **not loaded by me**
CONTACT: 416-635-2860 · fax 416-635-1692 · info@circleofcare.com · 4211 Yonge St, Suite 401, Toronto, ON M2P 2A9. Admin Mon–Fri 8:30–4:30; **delivery Tue–Fri 9am–4pm only**. CEO Carey Lucki
CURRENCY_EVIDENCE: record "last completely updated on **May 7, 2026**"
FINDER_CONFIDENCE: high on eligibility and catchment; not established on price
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **SHIP** for the 55–65 band with the 55+ floor stated plainly; price → **PHONE**
RATIONALE: Published eligibility that requires disability — but an age floor that must never be flattened, or an answer sends a 40-year-old to a door that will refuse them.
SOURCE_SECTION: 07_blindspots.md — Axis 2

### 11. Meal operators recorded OUT-OF-SCOPE with their excluding quote
KIND: absence / out-of-scope register (so the next sweep does not re-litigate)
- **Bernard Betel Centre for Creative Living — Meals on Wheels**: "Eligibility / Target Population: **Older adults**" — no disability limb. $14/meal. ⚠ Its own service-area description ("from Centre St to Wilson Ave, and from Dufferin St to Yonge St") is **in North York, not York Region**, so the record's "York Region" claim is unsupported by its own geography. `centralhealthline.ca/displayService.aspx?id=142408` — LOADED-OK, updated **2025-09-10**
- **Heart to Home Meals**: **NO ELIGIBILITY FIELD AT ALL**; "$40 minimum order * Free delivery"; "Order online or by phone". A **commercial frozen-meal retailer** — OUT per the brief's private-business rule. Worth one line of routing knowledge (delivers to all nine municipalities, no gate, no referral) but **not a row**. `…id=225151` — LOADED-OK, updated **2026-01-27**
- **Muslim Welfare Canada — Halal Meals on Wheels**: "Area Served: **Toronto (Malvern, Scarborough)**" — the record's own catchment field excludes York; a **false positive of the index's region filter**. `…id=143509` — LOADED-OK, updated **2025-09-30**
- **Carefirst Seniors and Community Services Association**: a real York-serving CSS agency whose published service list (17 named services) contains **no meal programme**; eligibility field reads "Adults". Recorded so nobody sweeps it again for meals. `…id=50230` — LOADED-OK, updated **2026-03-31**
- **Social Services Network / SSN Seniors Program**: "Eligibility / Target Population: **Seniors**"; no meal service in its two-item programme list. `…id=131660` — LOADED-OK
SUGGESTED_DISPOSITION: **OUT-OF-SCOPE**
SOURCE_SECTION: 07_blindspots.md — Axis 2, OUT-OF-SCOPE table

### 12. Congregate dining in York Region
KIND: **absence**
METHOD NAMED: **taxonomy enumeration, not keyword search** — centralhealthline's Congregate Dining category (`listServices.aspx?id=10887`) filtered `&region=YorkRegion`, LOADED-OK, returns **exactly one record**, "CHATS — Virtual Social and Wellness Programs", which is **virtual**, not a dining room
FINDING: **no in-person congregate dining programme is listed for York Region in Ontario Health atHome's own directory**. ⚠ Stated as an absence **in this source**, with the source named — not as a claim that no lunch is served anywhere in York; municipal seniors-centre lunches would sit outside this directory and would be seniors-scoped anyway
FINDER_CONFIDENCE: medium-high for the source; low as a universal claim
SUGGESTED_DISPOSITION: **ABSENCE (source-scoped)**
SOURCE_SECTION: 07_blindspots.md — Axis 2

### 13. MyCommunityHub (the platform)
KIND: resource / registration-and-spend route
CATCHMENT: Ontario-wide; 42 agencies, 5 with York-Region registered addresses
DISABILITY_HOOK: "MyCommunityHub is a registration service created to help **people with developmental disabilities or Autism**, their families, and caregivers, discover and register for programs and services in their community"
COST: free to browse; individual programmes priced (see record 14)
ROUTE: browse → add to cart → checkout. ⭐ **Wired to MyDirectPlan**: the SPA config carries `window.mdpLoginUrl = 'https://mydirectplan.com/web/'` — so the spend loop is find → pay → claim via MyDirectPlan. Site banner: "Are you managing **Passport funding**? … Learn more about the updates for **Passport funding** and **SSAH funding**" (survey "will remain open until October 2026")
URLS: https://mycommunityhub.ca/ — **LOADED-OK** · https://www.mycommunityhub.ca — **000 / DNS FAILURE** (the www host does not resolve — a finder probing only www. would call this site dead) · `/sitemap.xml`, `/robots.txt` — **both empty** · https://v2.mycommunityhub.ca/ — LOADED-OK (SPA shell only) · https://v2.mycommunityhub.ca/assets/config/config.js — **LOADED-OK** (gave up the API base) · https://api.v2.mycommunityhub.ca/api/agencies?pageSize=100 — **LOADED-OK, JSON, totalCount 42** · https://api.v2.mycommunityhub.ca/api/programs?pageSize=500&pageNumber=1..3 — **LOADED-OK, JSON, totalCount 1132, all retrieved**
⚠ CAP ESTABLISHED EMPIRICALLY: the programs endpoint **caps at 500 per request regardless of pageSize**; `skip`/`offset`/`cursor`/`start`/`pageIndex` are **silently ignored** (each returned the identical first record, id 55925); **only `pageNumber` paginates**. A finder using `skip=` would report 500 and believe it had them all
CURRENCY_EVIDENCE: Fall 2026 sessions dated 2026-09 → 2027-03, live `spacesRemaining` counts, a Passport survey open until October 2026, `wp-content/uploads/2026/08/MCH-Terms-Of-Use-and-Privacy-Policy-2026.pdf`
FINDER_CONFIDENCE: high
ALREADY_CARRIED: **the platform has no row of its own**, but it is already named in the notes/summary of `loc_karis`, `loc_pegasus`, `loc_larche_toronto`, `loc_springboard` — and those notes record a **"MyCommunityHub provider scan 2026-06"** done for **Toronto**. **Nobody had scanned it for York.**
SUGGESTED_DISPOSITION: **SHIP** as a `community_hub` / spend route for York, with the MyDirectPlan link
SOURCE_SECTION: 07_blindspots.md — "AXIS 3 — PART A"

### 14. Published fee-for-service prices with SUPPORT RATIOS (MyCommunityHub API)
KIND: standing data / depth
CATCHMENT: York agencies' own programmes — **205 of the 1132 programmes are linked to York agencies**; all statuses read `Open`
**Reena — Outreach Fall 2026, same programme priced three ways by support ratio:**
| Programme (8 weeks) | 1:3 | 1:1 | 1:1½ | Ages |
|---|---|---|---|---|
| ATHLETIC CLUB (Wed evenings, from 2026-10-21) | $484.50 | $816.00 | $1,224.00 | 7+ |
| COOKING CLUB (Thu evenings, from 2026-10-22) | $484.50 | $816.00 | $1,224.00 | 10+ |
| SUNDAY FRIENDS CLUB (Sundays, from 2026-10-18) | $816.00 | $1,326.00 | $1,606.50 | 6+ |
| BEST BUDDIES CLUB (Tue evenings, from 2026-10-20) | — | $816.00 | $1,204.00 | 6+ |
| CAFÉ LUNDI (Mon evenings, 8 separate weekly bookings from 2026-10-19) | **$46.00/week at ratio 1:5+** | — | — | 17+ |
⇒ **a 1:1½ place costs ~2.5× a 1:3 place in the same club**; CAFÉ LUNDI at $46/week is the only 1:5+ ratio and the lowest-commitment entry point
**Community Living Central York** — 11 programmes, ages 16/18+: 8-Week Cooking Program **$500** (4 variants), 8 Week Art Program **$400** (2 intakes), single-day outings **$100** each (Toronto Zoo 09-05, Brooks Farm 09-12, Pottery & Painting 09-19, Fall Craft & Café 09-26, Round the Bend Farm 10-03); 9–15 spaces remaining at time of read
**Community Living York South** — 20 programmes, **ages 19+**, cheapest in York: $25–$200 (Longo's Cooking Class $35 ×4, First Aid Basics $50, Basic Literacy Skills $75, Floral Arrangement Lessons $200, C4B August 2026 $0)
**Kerry's Place Autism Services** — 152 programmes, **75 of 152 free**, median $40, range $0–$2,000, ages 0–18. ⚠ **The named locations are overwhelmingly OUTSIDE York** — Guelph, Mississauga, Brampton, Milton, Peel, Oshawa appear in the programme titles. Kerry's Place is registered at an Aurora address but its MyCommunityHub catalogue is largely served elsewhere — **do not flatten into "Kerry's Place runs programs near you"**
URLS: as record 13
FINDER_CONFIDENCE: high — read from the operator's own API
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **DEPTH** on `loc_community_living_central_york`, `loc_community_living_york_south`, `loc_kerrys_place`, and on the new Reena/York row
RATIONALE: The fee-for-service axis a prior area measured at ZERO; support-ratio pricing is exactly what a family budgeting Passport dollars needs and it exists nowhere else.
SOURCE_SECTION: 07_blindspots.md — Axis 3 Part A

### 15. DramaWay — the York/Toronto collision, caught inside a provincial database
KIND: **out-of-scope / method warning**
FINDING: DramaWay's MyCommunityHub city field reads literally **"York"**, and its address is "11 Emmett Ave, York, **E6M2E3**". Emmett Avenue is in the **former City of York, Toronto** (Mount Dennis), and the postal code is **not an Ontario code at all** (`E` = New Brunswick) — the field is junk. **Any automated York filter over MyCommunityHub picks DramaWay up as a York agency. It is Toronto.**
URLS: https://api.v2.mycommunityhub.ca/api/agencies?pageSize=100 — LOADED-OK (the record)
SUGGESTED_DISPOSITION: **OUT-OF-SCOPE**
RATIONALE: Recorded so nobody re-derives it; this is the exact collision the task brief warned about, sitting in production data.
SOURCE_SECTION: 07_blindspots.md — Axis 3 Part A

### 16. The DSO Central East Region agency list
KIND: **absence — VERIFIED**
METHOD NAMED: three independent loaded paths — (1) `https://www.dsontario.ca/` full anchor graph, with `sitemap.xml`/`sitemap_index.xml`/`wp-sitemap.xml` all **404**; (2) `https://www.dsontario.ca/agencies/dso-central-east` — LOADED-OK, carries catchment, offices, phone and compliance status and **no agency list of any kind**; (3) `https://www.dsontario.ca/resources/community-resources` — LOADED-OK, and it is a list of ~13 **provincial** organisations, not a regional agency directory; (4) `https://www.dsontario.ca/find-your-area-dso` — LOADED-OK, "Revised June 17, 2026", a **geography index**, not an agency index
FINDING: **DSO Ontario publishes no per-region service-provider directory.** ⭐ **Finder 04 reached the same conclusion by a different route** (`04_provlocal_extract.md:418` — "high that no agency list is published"). **Two finders, independent methods, same answer — treat the cell as closed.**
⚠ DSO's own answer to "who provides what" is to send families to **ConnectABILITY** and **MyCommunityHub** — which is why Axis 3's real yield is the MyCommunityHub API, not a list
FINDER_CONFIDENCE: high
SUGGESTED_DISPOSITION: **ABSENCE**
SOURCE_SECTION: 07_blindspots.md — "AXIS 3 — PART B"

### 17. DSO Central East Region — depth on the carried row
KIND: depth
CATCHMENT, quoted verbatim: "DSO Central East Region — **We serve Port Severn · York · Kawartha Lakes · Simcoe · Peterborough · Northumberland · Haliburton · Durham**" — eight areas, confirmed a second time on /find-your-area-dso
CONTACT: "Main Office — 240 Edward St., Unit 3, Aurora, ON L4G 3S9" · **1-855-277-2121 · 905-953-0796 · Fax 905-952-2077 · TTY 905-898-1609** · dsocentraleast@yssn.ca · Mon–Fri 8:30am–4:30pm. ⚠ **The TTY number is not in the inventory**
⭐ **Third major York body at 240 Edward Street, Aurora** — with YSSN (orchestrator B3/B5) and CHATS Suite 1 (record 8). One building holds York's DSO, its Passport agency, its Streamlined Access intake and its Meals on Wheels operator
GOVERNANCE: "DSO CER is funded by the Ministry of Children, Community and Social Services, and is administered by **Your Support Services Network**." Mission "Communicate. Connect. Collaborate."
CURRENCY_EVIDENCE: "**DSO CER was found to be in compliance with Ontario Regulation 299/10 of SIPDDA (Quality Assurance Measures)**" with a linked compliance letter; page "Revised May 28, 2025"; footer "©2026"
URLS: https://www.dsontario.ca/agencies/dso-central-east — LOADED-OK · https://www.dsontario.ca/find-your-area-dso — LOADED-OK
FINDER_CONFIDENCE: high
SUGGESTED_DISPOSITION: **DEPTH** on `loc_dso_central_east`
SOURCE_SECTION: 07_blindspots.md — Axis 3 Part B

### 18. ConnectABILITY · IF Library — two provincial directories the DSO itself names
KIND: leads
- **ConnectABILITY** — DSO's own words: "Helps you find **fee-for-service resources** in your community. connectability.ca" — **the DSO's named answer to the fee-for-service question**, the axis a prior area measured at zero
- **IF Library** — "The **Individualized Funding Library** is a website to help you learn how to find and use your Individualized Funding. https://iflibrary.ca/" — directly on the Passport/SSAH spend axis
URLS: ⚠ **neither loaded by me** — named only on https://www.dsontario.ca/resources/community-resources (LOADED-OK)
FINDER_CONFIDENCE: low (existence only)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION** (province-wide → census layer, not York rows)
SOURCE_SECTION: 07_blindspots.md — Axis 3 Part B

### 19. ⭐ Community Homes for Opportunity (CHO) — CMHA York Region & South Simcoe
KIND: program (intake route + supportive housing)
CATCHMENT: York Region and South Simcoe (the branch's own name). ⚠ The CHO page itself states only "be a resident of Ontario" — the geographic gate comes from the branch, not the page
DISABILITY_HOOK, quoted verbatim in full: "**Who is This Program Intended For?** Those **16 years of age or above who are experiencing serious mental illness and who may require daily care**. Be a recipient of OHIP at the time of application and be a resident of Ontario · Have the ability to manage self-care and activities of daily living **with some supervision** · Be willing to live in a **congregate residential setting including shared bedrooms** · Provide **medical documentation that includes diagnostic information** · **Ambulate independently; homes are not fully accessible and cannot support wheelchairs. Use of walkers will be assessed on a case-by-case basis** · Understand that **medication compliance will be requested by Home Operators**. Individuals with diabetes need to be able to monitor their own blood sugar levels and/or administer self-injections of insulin · Be able to understand the rights of others… and not pose a threat to themselves or others · **Disclose history of and potential for physical aggression or violence** · **Have a qualifying source of income and be able to provide proof**"
⚠ **"Homes are not fully accessible and cannot support wheelchairs" appears NOWHERE on York Region's Housing with Supports page.** A family placing a wheelchair user is being pointed at housing that cannot take them
AGES: **16+** — ⚠ **lower than the Region's 18+ gate for Housing with Supports; the two instruments do not align, and a 16- or 17-year-old is inside CHO and outside the Region's subsidy**
COST: not published; "Have a qualifying source of income and be able to provide proof" is the who-pays clause
⭐ STATUS, quoted: "**We ARE accepting referrals at this time.**"
ROUTE: CHO Referral Form on the page, or **905-686-0159**, or choadministrator@cmha-yr.on.ca. **Corroborated verbatim in FOUR independent operator records** in Ontario Health atHome's directory: "Application submitted with Community Homes for Opportunity (CHO) either calling 905-686-0159 or complete Intake Assessment at cmha-yr.on.ca/…"
⚠ TWO-STAGE ACCEPTANCE, quoted: "If a person is found eligible after an assessment with CMHA YR-SS, **the CHO Home Operator will make the final determination of the Client's suitability and acceptance into the home**" — eligibility and admission are separate decisions by separate bodies
⚠ **This CONTRADICTS York Region's published route.** york.ca says "Contact the home you are interested in"; the operators say apply to CHO first. A caregiver following the Region's instruction alone will be sent back out
URLS: https://cmha-yr.on.ca/get-support/community-homes-for-opportunity-16 — **LOADED-OK**
CONTACT: CHO 905-686-0159 · choadministrator@cmha-yr.on.ca. CMHA YR-SS: **905-841-3977** · toll-free **1-866-345-0183** · **Central Intake 1-866-345-0183 ext. 3321** · yorkregion@cmha-yr.on.ca. Crisis boundary quoted: "1-855-310-COPE (2673)… 9-8-8 or call 9-1-1"
CURRENCY_EVIDENCE: the "We ARE accepting referrals at this time" status statement; a live referral form; "Mental Health in Motion **2026**" in the site nav
FINDER_CONFIDENCE: **high** — six tests met; named independently by four operator records AND by CMHA's own page
ALREADY_CARRIED: **no.** "Community Homes for Opportunity" returns **zero hits across all of `data/`**; and **CMHA York Region & South Simcoe is not carried** — `data/local_resources.csv` holds `loc_cmha_halton` but no York branch. Confirms and works up orchestrator B5's lead
SUGGESTED_DISPOSITION: **SHIP** — CHO as a `residential_care_subsidy` / supportive-housing intake route, **plus a new row for CMHA York Region & South Simcoe**
RATIONALE: The operator-side answer to the cell my task assigned, and it contradicts the Region's own published route in a way that costs a family a phone call and a wait.
SOURCE_SECTION: 07_blindspots.md — "AXIS 4 … ⭐⭐ THE OPERATOR-SIDE FIND"

### 20. Four Housing-with-Supports-type operators NOT on York Region's published home list
KIND: providers
METHOD: centralhealthline taxonomy → Residential Care (`listCategories.aspx?id=10054`) → "Housing and Residential Care for People with Mental Illness" (`listServices.aspx?id=10664`) filtered `&region=YorkRegion` — **LOADED-OK, 26 records** (16 York, 10 out-of-area false positives); cross-checked name-by-name against the 24 homes finder 03 transcribed from york.ca
| Operator | Eligibility, quoted | Fees, quoted | Area served | Updated |
|---|---|---|---|---|
| **Brown's Residential Home** | "Adults 18 years and older * **Must be a female with a mental illness**" | "Please call for fee information" | "Newmarket and surrounding area" | 2026-02-18 |
| **Gordon's Residential Home** | "**Women aged 18 and older living with a mental health condition**" | "call 905-686-0159 for more info" (**the CHO line is the fee line**) | **"Holland Landing"** (East Gwillimbury) | 2026-02-26 |
| **Jay-Kare Lodge** | "**Persons discharged from provincial psychiatric hospitals and those with developmental challenges**" | "Call for further details" | **"York Region and area"** | 2026-02-06 |
| **Palmer Home Community Support Housing** | "**Young adults 17-21 years old that have a dual diagnosis of a developmental disability and emotional/behavioral problems**" | **"DSO eligible"** | "Richmond Hill and area"; **6 homes** — Richmond Hill, Markham, Tottenham, Mono, Orangeville, Wasaga Beach | 2026-03-30 |
**Palmer Home** is the most notable: a **DSO-funded** dual-diagnosis group home for **17–21-year-olds** — exactly the youth-to-adult transition cliff — on a **different funding instrument** from the Region's Housing with Supports. Its record publishes a full care matrix: "6 homes, each with a maximum capacity of 8 people"; Mental/Emotional Disturbance **Y**, Cognitively Impaired **Y**, Acquired Brain Injury **Y**, Paraplegic **N**, Quadriplegic **N**; Bathing/Dressing/Toileting/Feeding Assistance all **Y**; "Medication Monitoring — **Yes, there is an in house Psychiatrist**"; "All houses have 24-hour support and supervision"; "Average Waiting Period: Depends on bed availability"
URLS: `centralhealthline.ca/displayService.aspx?id=` 130227 (Brown's) · 130727 (Gordon's) · 130877 (Jay-Kare) · 130440 (Palmer) — **all LOADED-OK**
FINDER_CONFIDENCE: high on the records; **medium on why they are absent from York's list** — either they are unsubsidised or the Region's list is incomplete, and I could not settle which
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION** (Palmer Home → arguably SHIP on its own, as a dual-diagnosis transition-age residential option)
SOURCE_SECTION: 07_blindspots.md — Axis 4

### 21. What the listed homes say about who pays — the dual subsidised/private-pay model
KIND: standing fact
- **Halsey Lodge Adult Care Facility** (Georgina): "Adult Care Facility for people **ages 18 years and over with mental health problems** * accommodation also provided for anyone who needs assistance with day-to-day living skills **on a private pay basis** * provides **short-term stay or long-term stay**". Eligibility: "**Psychiatric diagnosis and requires assistance with daily living activities**". Fees: "Call for further details. **Subsidies may be available to eligible individuals**". Area "Georgina and area". Updated **2025-10-09**. ⭐ Confirms finder 03's short-term-respite note from a second source
- **Heritage Lodge** (Newmarket): "**Home for special care and domiciliary home** for people 18 and over with mental health problems". Eligibility: "**Must have mental/physical illness and require assistance for daily living activities**". Fees: "Call for fee information. **Fee Reduction: Depends on income — call to enquire**". Updated **2026-06-10**. ⚠ "Home for special care" is a **third distinct provincial instrument** (Homes for Special Care Act) alongside domiciliary hostel / Housing with Supports — flagged, not resolved
⇒ **THE ANSWER TO MY AXIS QUESTION:** every one of these homes runs a **dual model — a subsidised bed and a private-pay bed in the same house**. The phrase "accommodation also provided for anyone who needs assistance with day-to-day living skills **on a private pay basis**" recurs **verbatim** across Halsey, Heritage, Brown's and Jay-Kare. **No operator publishes a price; every fee line is "call".** An answer should say that no price exists in public, not imply a family can find out online
URLS: `centralhealthline.ca/displayService.aspx?id=130747` (Halsey), `id=130787` (Heritage) — both LOADED-OK
FINDER_CONFIDENCE: high
SUGGESTED_DISPOSITION: **SHIP as prose** on the Housing with Supports row
SOURCE_SECTION: 07_blindspots.md — Axis 4

### 22. ⭐ York Region Standards of Care for Housing with Supports (Dec 2021, 51 pp)
KIND: source document — **carries eligibility rules that are NOT on york.ca's public page**
URLS: https://york.ca/media/107186/download?attachment= — **HTTP 200, application/pdf, 1,062,886 bytes**. Method: curl with browser UA to disk, extracted locally with `pypdf`. ⚠ **Finder 03 read the Lodging Bylaw (media/107191); this is a DIFFERENT document (media/107186)**
⭐ ELIGIBILITY, quoted verbatim: "Applicants must meet the following eligibility criteria, as determined by the Region: • Be at least 18 years of age • Require supervision in activities of daily living • Not be eligible for long-term care • **Not have assets valued at greater than TEN THOUSAND DOLLARS ($10,000.00)** or exceed allowable asset limits under the Ontario Works Act or the Ontario Disability Support Program Act… • **Not have an income that is greater than the amount determined in accordance with the following formula: Per Diem Rate x Number of Days in Month + Personal Allowance = Resident Monthly Income Limit**" … "They also must either: • **Have a physical, and/or developmental disability, and/or mental health diagnosis, documented by a medical doctor using the Medical Report (Appendix B-10)** or a form otherwise acceptable to the Region • Be a frail and/or elderly person"
⚠ **THE $10,000 ASSET LIMIT AND THE INCOME FORMULA APPEAR NOWHERE ON york.ca's PUBLIC PAGE.** The public page's "Require financial help*" with footnote "This will be assessed by York Region staff" — **this document is what that footnote means.** A family with $10,001 in savings is ineligible and nothing public says so
OPERATIONAL RULES: "All completed Intake Assessment Forms… will be provided to the Region, **within forty-eight (48) hours**" · "**Operators may determine whether an individual, deemed by the Region as eligible… is a suitable Resident** for their facility, in part based on level of care required" (**same two-stage structure as CHO — eligible ≠ admitted, in both instruments**) · "Every Resident will have a **Tenancy Agreement**" · orientation "within **seventy-two (72) hours** of moving into the Home", including signing the **Resident's Bill of Rights (Appendix B-8)** · "Review, approve and issue payments to Operators for **Per Diem, Quality of Life, Personal Allowance and Sundry Billings**" (four payment streams) · dietary plans "including… **applying for special diet allowances**" (links to the OW/ODSP Special Diet Allowance we carry) · "items over **$200** must be pre-approved by the Region"
⭐ PERSONAL ALLOWANCE AGREEMENT (Appendix B-1), quoted: "I agree to have my monthly Personal Allowance (PA) paid in trust directly to the operator of my home. **I understand that this is my money, and it is still available to me, in whole or in part, at any time, at my request.** … **I am not required to enter into this agreement.** … **I can cancel or revoke this agreement at any time with 30 days written notice** to the operator. **I am not entering into this agreement as a result of any undue influence, or any duress** … I understand that I have the right to obtain legal counsel before signing" *(appendix revised December 2018)* — **a resident cannot be required to sign, and can revoke on 30 days' notice**
CURRENCY_EVIDENCE: document dated **December 2021**; ⚠ **not recent** — any rate would have moved since
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **SHIP** — the asset limit, income formula, 48/72-hour rules, two-stage acceptance and the Personal Allowance revocation right all belong on the Housing with Supports row
RATIONALE: Client-protective and eligibility-decisive rules that exist only in a practitioner PDF; the highest-value document on this axis.
SOURCE_SECTION: 07_blindspots.md — Axis 4

### 23. The Housing with Supports per-diem rate and Personal Allowance amount
KIND: **absence — VERIFIED, two sources, two methods**
METHOD NAMED: I extracted the **full text of the 51-page governing Standards of Care document** — the document that defines the rate's role — and ran a regex for every dollar figure across all 51 pages. It returns **exactly three**: the **$10,000 asset limit** and two instances of the **$200 equipment pre-approval threshold**. **The document uses "Per Diem Rate" as a variable in a formula and never states its value; there is no Personal Allowance figure either.** Plus one targeted web search, which surfaced the Standards of Care doc and no rate
CORROBORATION: finder 03 reached the same negative independently via budget documents, annual reports and targeted searches (`03_cmsm_hunt.md:109`)
FINDING: **the per-diem rate and the Personal Allowance amount are not public. Stop looking; phone.**
FINDER_CONFIDENCE: high
SUGGESTED_DISPOSITION: **ABSENCE** → and **PHONE** (see phone ledger)
SOURCE_SECTION: 07_blindspots.md — Axis 4

### 24. Three uncarried York services surfaced in the same residential enumeration
KIND: leads
- **YSSN — Streamlined Access — Short-Term Crisis Bed Program, Aurora** (`id=218934`) and **Short-Term Crisis Beds, Newmarket** (`id=207506`) — **two separate records**. Orchestrator B3 listed "Crisis Beds" as a YSSN stream we do not name; **these are the actual service records behind it.** ⚠ Eligibility prose **not extracted by me**
- **CMHA York Region Branch — Support Within Housing, Aurora** (`id=195539`) — a second CMHA York housing programme, distinct from CHO. ⚠ Prose not extracted
- **LOFT Community Services — York Region And South Simcoe Supportive Housing — Residential Program — Crosslinks** (`id=199829`) — ⭐ **an independent third confirmation of orchestrator B4's finding that LOFT serves York**, and it names the York programme (**Crosslinks**), which B4 did not
URLS: `centralhealthline.ca/listServices.aspx?id=10664&region=YorkRegion` — LOADED-OK (the enumeration); the individual records **were not opened**
FINDER_CONFIDENCE: low-medium (existence and titles only)
SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION**; the LOFT item → **DEPTH** on `loc_loft_community_services`
SOURCE_SECTION: 07_blindspots.md — Axis 4
