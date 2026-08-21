# 08_axes — SUB-AGENT A (model: claude-opus-5, named explicitly by parent) — Waterloo Region


⚠ **STATUS: INCOMPLETE — TERMINATED BY A HOST USAGE LIMIT.** This file reaches **two** of the six
axes listed below: the fee-for-service agency layer and condition associations. **Axes 1, 4, 5 and
6 — EarlyON specialized developmental streams, home-delivered meals, DTC/RDSP help, and food
security with a disability hook — were assigned and NEVER SWEPT here.** The parent picked them up
in the resumed run; see `08_axes.md` and the eighteen-axis table for their disposition.

Axes: (1) EarlyON specialized developmental streams · (2) the fee-for-service agency layer ·
(3) condition associations · (4) home-delivered meals · (5) DTC/RDSP help · (6) food security with a
disability hook.

**De-dup basis:** `grep -h '^### '` over all 26 existing pool files (411 headings) + `grep -i` over
`data/local_resources.csv` (244 rows) and `data/programs.csv`. Only NEW things are below.

**Primary instrument:** `wwhealthline.ca` driven by TAXONOMY, rebuilt independently (27 top-level
categories → **347 leaf nodes**, matching 02_211index's count exactly), then **38 axis-relevant leaves
× 2 sub-regions = 76 leaf fetches + 40+ `displayService.aspx` detail fetches**, all by direct URL,
**zero WebSearch spent on the enumeration**. Every candidate then given a **first-party own-site leg**.

---
# AXIS 2 — THE FEE-FOR-SERVICE AGENCY LAYER (the parent's highest-value axis)

**Framing the parent asked for, and it holds up:** DSO Central West declares **0 respite resources
against 713 Waterloo requests** (pool §04_provlocal B). SDRC's three named children's providers
(Extend-A-Family host families, Parents for Community Living weekend group home, Sunbeam
medically-fragile) are the *allocated* layer and are already in the pool. **Everything below is the
PURCHASABLE layer — you buy it with Passport / SSAH / OAP money or out of pocket, and none of it is
in a government index.** For an adult Waterloo family this is not a supplement; it is the only
answer that exists.

⚠ **Scope note I am flagging rather than hiding:** the finder brief lists "private businesses" as out
of scope, while axis 2 explicitly commissions them. I have resolved it by including only agencies
whose own site states a **disability-specific service AND a named public-funding route** (Passport /
SSAH / OAP / Urgent Response), and excluding generic private clinics with no such hook. The private
SLP/audiology long tail is enumerated in the hunt record but not written up as candidates.

### bitKIDS Behaviour Consulting — a private ABA/IBI clinic in Kitchener, and an OAP **Urgent Response Service** provider
- **What it is:** A privately-run applied-behaviour-analysis clinic in Kitchener selling ABA, IBI, direct instruction, caregiver coaching and AAC, and delivering the Ontario Autism Program's **Urgent Response Service** locally.
- **Who runs it:** bitKIDS Behaviour Consulting (private incorporated clinic — the fee-for-service tier).
- **Which municipality:** **Kitchener** (clinic), serving Waterloo Region.
- **Catchment (source's words):** wwhealthline record 214605 — Area Served: "**Kitchener and area**". Own site page title: "**bitKIDS ABA Clinic in Kitchener/ Waterloo Region**".
- **Disability hook (quoted, wwhealthline 214605 detail, LOADED-OK):** "Programs and services for children and youth who are experiencing challenges with their emotional, psychological, and social well-being * services include: **applied behaviour analysis (ABA)**, **intensive behaviour intervention (IBI)**, direct instruction, **urgent response services offered through Sunbeam Developmental Resource Centre**"; Eligibility / Target Population: "**Children that face challenges with mental health and autism**".
- ⭐ **The load-bearing detail:** the record ties bitKIDS to **SDRC's Urgent Response Service** — i.e. this private clinic is a *delivery arm* of the publicly-funded OAP urgent-response pathway that the pool already carries through SDRC. bitKIDS publishes its own page for it: `https://bitkids.ca/services/urgent-response-service-provider/` — **LOADED-OK 200, 35,587 bytes**.
- **Ages:** children and youth (OAP-shaped).
- **Cost:** wwhealthline Fees: "**Set fees**". This is the purchasable layer, spendable with OAP/SSAH funding.
- **How to apply:** "Call or email." Own intake page `https://bitkids.ca/about-us-draft/our-intake-process/` (in the REST page list).
- **URLs:** `https://bitkids.ca/` — **LOADED-OK 200, 33,782 bytes**; `https://www.bitkids.ca/wp-json/wp/v2/pages?per_page=100` — **LOADED-OK 200, 24 pages enumerated with `modified` dates**; `/services/` **LOADED-OK 200, 33,069 b**; `/services/urgent-response-service-provider/` **LOADED-OK 200**; `/services/intensive-behaviour-intervention/` (One to One ABA Services) and `/services/behaviour-supports/` (Caregiver Coaching and Consultation) both in the REST list; `/services/determination-of-needs-don-meeting-preparation/` — **a page about preparing for the OAP Determination of Needs meeting**, which is a caregiver-navigation artifact in its own right.
- **Contact:** **519-742-5437** · info@bitkids.ca · **1601 River Rd E, Suite 202, Kitchener, ON N2A 3Y4** — wwhealthline 214605 detail page.
- **Currency evidence:** WordPress REST `modified` timestamps, first-party and dated: homepage **2026-05-20**, `/services/intensive-behaviour-intervention/` **2026-04-28**, `/services/behaviour-supports/` **2026-02-03**, `/aba-faqs/` **2026-01-09**; wwhealthline record "last completely updated on **March 10, 2026**". Also actively hiring: `/instructor-therapists-needed/` (modified 2025-11-05).
- **Confidence:** HIGH — two independent surfaces, first-party dated REST, address + phone + email published.
- **Modality + provenance:** wwhealthline taxonomy leaf 10195 (Autism Support Groups and Organizations), located-in Kitchener–Waterloo sub-region → detail 214605 → own-site + wp-json.
- **Already carried?** `grep -ic bitKIDS` over `data/local_resources.csv` + `data/programs.csv` → **0**. Pool grep → **0**. NEW.

### Adults in Motion — **Kitchener–Waterloo** and **Cambridge** (two NEW SIBLING sites of an organisation we already carry twice)
- **What it is:** A weekday adult day programme for adults with developmental disabilities, sold to families and **paid for with Passport funding**, with **respite by arrangement**. Two Waterloo-Region sites.
- **Who runs it:** Adults in Motion (private/charitable day-programme operator; parent org already in Layer 1).
- **Which municipalities:** **Kitchener** (317 Franklin Street North) — page states "**Serving Kitchener and Waterloo**" — and **Cambridge** (653 King St E).
- **Catchment (source's words):** own site `/locations/kitchener-waterloo`: "**Serving Kitchener and Waterloo**"; "One weekday home on Franklin Street **for both cities**". wwhealthline 211465 Area Served: "Kitchener and area"; 221469: "Cambridge and area".
- **Disability hook (quoted, wwhealthline 211465/221469):** "Adult day program * social, recreational, and therapeutic activities for older adults **and for people with disabilities** in a group setting for part of the day * **helps to support family caregivers who provide day-to-day care**"; Eligibility: "**Older adults and adults with disabilities, who need physical, social, or emotional supports**".
  ⚠ **Read for exclusions:** this is a *mixed* older-adult/disability programme, NOT seniors-only — the disability clause is explicit and the carried sibling rows describe it as "for adults with developmental disabilities". In scope.
- ⭐ **THE PURCHASABLE PROOF, first-party verbatim** (`https://adultsinmotion.org/locations/kitchener-waterloo`, **LOADED-OK 200, 73,599 bytes**): "Your first day is on us. Come spend a full day with us in Kitchener–Waterloo: meet the community, join in, and see how it feels. No cost, no pressure. **We'll help with Passport funding when you're ready.**" And under Plan your visit: "Weekdays 8:15 – 3:45 · **Respite By arrangement** · Stat holidays Closed."
- **Ages:** adults (18+). No upper bound published.
- **Cost:** fee-for-service, **Passport-fundable** (own site, above). wwhealthline Fees: "Subsidy available for eligible participants."
- **How to apply:** "Join today" on the location page; or drop in any weekday. wwhealthline's application line says "Contact Ontario Health atHome Waterloo-Wellington" — ⚠ **that is the subsidised-access route and it disagrees with the operator's own "Join today" self-referral route.** Carry both; do not average them.
- **URLs:** `https://adultsinmotion.org/kitchener-waterloo/` → **301 → `/locations/kitchener-waterloo` LOADED-OK 200, 73,599 b**; `https://adultsinmotion.org/cambridge/` → **301 → `/locations/cambridge` LOADED-OK 200, 75,302 b**. (Note `adultsinmotion.**ca**` — the domain a guesser would try — **does not resolve**: `curl: (6) Could not resolve host`. The live domain is `.org`.)
- **Contact:** Kitchener **519-577-3723** front desk, **519-572-2420** direct line, kitchener@adultsinmotion.org, 317 Franklin St N, Kitchener N2A 1V6, wheelchair accessible, named staff contact **Caralee R, Regional Manager of Programs & Services, Waterloo Region** (own site). Cambridge **519-277-3723**, cambridge@adultsinmotion.org, 653 King St E, Cambridge N3H 3N7, wheelchair accessible.
- **Getting there (own site):** "Accessible transit via **MobilityPLUS (Grand River Transit)**" — corroborates the pool's MobilityPLUS work.
- **Currency evidence:** wwhealthline records "last completely updated on **May 6, 2026**" (both sites); own site names current staff by first name + initial and runs a live enquiry form with a location picker listing "Kitchener–Waterloo, Cambridge, Hamilton, Oakville" — i.e. **four live sites, two of them ours**.
- **Confidence:** HIGH.
- **Already carried?** `loc_adults_in_motion_oakville` (serves: Oakville) and `loc_adults_in_motion_hamilton` (serves: Hamilton) exist — **the Kitchener–Waterloo and Cambridge sites are NOT carried.** Build them as two further sibling rows in the same shape (the Hamilton row's own note says the shape was chosen "so the two read as siblings"). ⚠ The carried Hamilton note warns that the deep path `/day-programs-for-adults-with-developmental-disabilities/` 301s to `/day-programs`; **the same site has since moved locations under `/locations/<city>` — store the destination, not the guess.**

### Monarch House — Waterloo (a NEW SITE of an organisation carried only for Oakville)
- **What it is:** A private multidisciplinary clinic (ABA/behaviour, speech-language, OT) with a Waterloo office.
- **Which municipality:** **Waterloo** — 630 Weber St N, Suite 204, Waterloo, ON N2V 2N2 (Weber St N & Benjamin Rd, "Waterloo (Conestoga)").
- **Disability hook:** listed by wwhealthline under leaf 10764 **Speech and Language**, located-in Kitchener–Waterloo (record 191188).
- **URLs:** `https://monarchhouse.ca/waterloo/` — **LOADED-OK 200, 30,560 bytes**. ⚠ `https://www.monarchhouse.ca/locations/kitchener/` — **404 (17,223-byte 404 body read)**; the live path is `/waterloo/`, not `/locations/kitchener/`.
- **Contact:** **519-514-5770** · fax 226-646-1287 · info@monarchhouse.ca (wwhealthline 191188).
- **Confidence:** MEDIUM-HIGH — own site + directory both live; I did not extract a dated first-party artifact from the Waterloo page, so the currency leg rests on the wwhealthline record.
- **Already carried?** `loc_monarch_house_oakville` (serves: Oakville) only. **Waterloo site NEW.**

### New Haven Learning Centre — Ontario Autism Program **Caregiver-Mediated Programs**, delivered into Waterloo Region
- **What it is:** A private ABA provider delivering OAP caregiver-mediated programmes (SCERTS, **Pivotal Response Training**) into Waterloo Region, in-home / community / virtual.
- **Catchment:** wwhealthline 220377 Location: "**Waterloo Region**" (located-in, i.e. it registers a Waterloo delivery point, not just a catchment claim).
- **Disability hook (quoted, 220377):** "Private clinical services and supports for children and youth with a **diagnosis of Autism Spectrum Disorder (ASD)** ... services provided by **applied behaviour analysts (ABA)** * in-home, community setting and virtual services available. Services and programs include: **social communication emotional regulation and transactional supports (SCERTS)**, **pivotal response training (PRT)**"
- ⭐ **Why it matters:** the pool already carries **KidsAbility's** CMEY/SCERTS as the *public* caregiver-mediated route, and separately records that **KidsAbility has PAUSED its ABA therapy service** (pool §4f). New Haven is the **purchasable alternative for the same programme type in the same region** — exactly the substitution a family hits when the public door closes.
- **URLs:** `https://newhavencentre.com/products/prt-waterloo` — **LOADED-OK 200, 37,348 bytes** (a Waterloo-specific product page). ⚠ `www.newhavenlearning.com` **does not resolve**; the live domain is `newhavencentre.com`.
- **Contact:** **647-465-7811** · info@newhavencentre.com · named clinicians **Sandra Hughes, BCBA** (shughes@newhavencentre.com) and **Sarah Palermo, RBT** (spalermo@newhavencentre.com).
- **Confidence:** MEDIUM-HIGH — a *Waterloo-named product page* on the operator's own commerce site is strong, but the head office is not local; carry it as a body serving Waterloo from outside, not as a Waterloo site.
- **Already carried?** 0 in CSVs, 0 in pool. NEW.

### WeeCare Pediatric Home Health Care — purchasable in-home/in-school **respite and PSW hours for children**, no referral
- **What it is:** A private paediatric home-health agency selling nursing, personal support and **respite** in the child's home, school and community across Waterloo Region.
- **Catchment (source's words):** wwhealthline 219994 — Area Served "**Waterloo Region**", Location "Waterloo Region", Hours "**Daily 24 hours**".
- **Disability hook (quoted, 219994):** "Provides nursing, personal support, and **respite services to children** in their home, school, and community settings"; Eligibility: "**Children and youth 21 years and younger**". Filed by the index under leaf **10929 Respite Care for Children with Disabilities**.
- **Ages:** **21 and under** — a published upper bound, worth carrying because it is *higher* than the SDRC under-18 line and therefore covers the 18–21 gap the pool's age-split creates.
- **Cost:** "**Set fees**" — SSAH-billable shape (SSAH pays for purchased respite/personal-support hours).
- **How to apply:** "**Call or email * no referral required**" — the only Waterloo children's respite route in this sweep that needs no coordinator.
- **URLs:** ⚠ **`weecare.ca` is a PARKED DOMAIN FOR SALE** (LOADED-OK 200, 3,894 bytes, body reads "weecare.ca for sale | Spaceship.com … Domain for sale") — **do not store it**. The live site is **`https://www.weecarehealth.ca/` — LOADED-OK 200, 63,132 bytes.** This is exactly the blocked-200 class: a 200 that looks like a hit and is a domain-parking page.
- **Contact:** **905-699-9339** · fax 289-667-3289 · info@**weecarehealth.ca** (wwhealthline 219994).
- **Currency evidence:** wwhealthline "last completely updated **September 30, 2025**"; own site live at 63KB. Self-description on the record: "Independently owned and operated … **Registered member of Home Care Ontario**."
- **Confidence:** MEDIUM-HIGH — head office is out of region (905 number), so this is a body serving Waterloo from outside; the "Location: Waterloo Region" field is the index's, not the operator's.
- **Already carried?** 0 / 0. NEW.

### Recreational Respite — a province-wide purchasable respite company that **names Waterloo Region in its own catchment**
- **What it is:** A fee-for-service inclusion/respite company providing one-to-one support in the home and community, usable **as respite for a caregiver**, and reimbursable from ministry funding.
- **Catchment (source's words), wwhealthline 74566 Area Served:** "Hamilton, London, Toronto, Bruce County, Dufferin County, Durham Region, Grey County, Halton Region, Niagara Region, Peel Region, **Waterloo Region**, York Region, and Ottawa."
- **Disability hook (quoted, 74566):** "promotes inclusion and nurtures social health for children, youth, adults and older adults **with disabilities**, mental health experiences, and other barriers to participation … One-to-one services are provided in your home or community, and **can be used as respite for a caregiver**, and as individual support in summer camps or general recreation programs. **No diagnosis is required to access supports.**"
- ⭐ **The Passport/SSAH sentence, verbatim:** "Recreational Respite's supports and services are **recognized by public/ministry and private foundations for funding or reimbursement for families who qualify.**"
- **Ages:** children, youth, adults and older adults — no gate.
- **Cost:** "**Some services are free, others have a set fee.**"
- **How to apply:** "**No referral required** * Call or email", **1-877-855-7070**.
- **URLs:** `https://www.recrespite.com/` — **LOADED-OK 200, 289,160 bytes**; `https://www.recrespite.com/sitemap.xml` → **LOADED-OK, a WIX sitemap index with `lastmod` 2026-08-07** (first-party dated currency, two weeks old).
- **Contact:** 1-877-855-7070 · info@recrespite.com · head office **Alliston, ON** · named executives **Allison Reis, CEO/Owner** (allison@recrespite.com), **Jessica Decoeur, Client Relations Manager**.
- **Confidence:** MEDIUM — catchment and funding claim are strong and first-party-corroborated by a dated sitemap, but **there is no Waterloo address**; it delivers into the region from Alliston. Say so in the row.
- **Already carried?** `grep -ic 'Recreational Respite'` → **1 hit, and it is not a row** — it appears inside another row's prose. Treat as NEW, but verify which row mentions it before authoring.

### Tri-County Mennonite Homes — **Aldaview Services**, New Hamburg (the only developmental-services provider *inside a township*)
- **What it is:** Developmental-services day/community supports and adult respite run out of New Hamburg — i.e. **inside Wilmot Township**, not in the three cities.
- **Which municipality:** **Wilmot (New Hamburg)**, 200 Boullee St, New Hamburg, ON N3A 2K4.
- **Catchment (source's words):** wwhealthline 214752 Area Served: "**Wilmot and area**"; Location: "New Hamburg".
- **Disability hook (quoted, 214752):** "Provides facilitation and support for **persons with developmental and intellectual disabilities** — supports with daily living activities, supports for growth and independence, trained professionals to support, community workshops, clubs, and groups, wellness opportunities such as fitness groups, exercise, outdoor recreation, hiking, and sports, employment search, volunteering, arts and crafts, social activities." Indexed under **10276 Respite Care Facilities for Adults with Disabilities**, 11 other leaves aside.
- ⭐ **Why this is the single most useful geographic find in my set:** the pool's own §C measurement is that **every Employment Ontario provider in Waterloo Region sits in Kitchener, Waterloo or Cambridge — zero in any of the four townships.** Aldaview is a *developmental-services operator physically located in a township*, which is the exception to the region's whole "everything is in the cities" shape.
- **How to apply:** "Call or email."
- **URLs:** ⚠ `https://tcmhomes.com/aldaview-services/` — **404 (8,133-byte body read)**; the live path is **`https://tcmhomes.com/developmental-services/` — LOADED-OK 200, 9,704 bytes.** `tcmhomes.com/sitemap.xml` → **301 → `wp-sitemap.xml` LOADED-OK 200**, 5 child sitemaps.
- **Contact:** **519-662-5174** · fax 519-662-3666 · info@tcmhomes.com · 200 Boullee St, New Hamburg (wwhealthline 214752).
- **Currency evidence:** wwhealthline "last completely updated **September 25, 2025**"; own `/developmental-services/` page live.
- **Confidence:** HIGH on existence, location and population; MEDIUM on whether the respite is *purchasable* vs *allocated* — the record does not carry a Fees field, which is itself a finding.
- **Already carried?** CSV 0 for both "Aldaview" and "Tri-County Mennonite". Pool: 1 heading each — **check 06_snowball before authoring; it may already be flagged there.**

### ⚠ Tri-County Mennonite Homes / Aldaview — **WITHDRAWN AS A NEW CANDIDATE, it is already in the pool**
After writing the block above I checked the pool at heading grain and found `02_211index.md` already carries
"### Tri-County Mennonite Homes — Aldaview Services (id 214752) — the only developmental-services agency sited in a
township", with the same address, phone and verbatim description. **My block above is a DUPLICATE — do not author a
second row.** Keeping it visible rather than deleting it, because the two independent arrivals corroborate each
other and because 01_municipal_hunt.md explicitly handed Aldaview off as "named by a municipality, none verified on
its own surface" — I have now given it that own-surface leg: `https://tcmhomes.com/developmental-services/`
**LOADED-OK 200, 9,704 bytes** (and `/aldaview-services/` **404**, body read, so the guessed path is wrong).

---
# AXIS 3 — CONDITION ASSOCIATIONS WITH A REAL WATERLOO SERVICE

**Provider set enumerated first**, then each own-sited. The two the parent flagged as already handled
(Epilepsy South Central Ontario, Autism Ontario) are EDITs in `06_snowball_subB_seac.md` and I have not
re-litigated them — but see the **Epilepsy corroboration** note at the end of this axis, which adds a
second independent leg to that EDIT.

### ⭐ Young Onset Dementia Association (YODA) — Region of Waterloo — **the under-65 dementia stream, and my single best axis-3 find**
- **What it is:** A Region-run social/day programme **exclusively for people diagnosed with dementia before age 65**, at Sunnyside in Kitchener, three days a week, member-designed.
- **Who runs it:** **Region of Waterloo, Community Services — Older Adult Health / Dementia Services** (municipal-regional, directly operated).
- **Which municipality:** **Kitchener** (Sunnyside Campus, 247 Franklin St N) — catchment **Waterloo Region**.
- **Catchment (source's words):** wwhealthline 209327 Area Served: "**Waterloo Region**". Region's own page sits under the Region's regional service pages and lists all seven municipalities in its footer.
- ⭐ **Disability hook / the age gate, first-party verbatim** (`regionofwaterloo.ca`, LOADED-OK): "**When you are diagnosed with dementia before you are 65, it is called young onset dementia.** To support the unique needs of persons living with this dementia, the Region created a social group called **Young Onset Dementia Association (YODA)**. YODA brings together people who are living with younger onset dementia to learn, socialize and explore new talents. Members design the program and decide what they want to do or learn; drawing on their individual interests, hobbies and skills." wwhealthline 209327 Eligibility: "People with Alzheimer's disease and other dementias, and their caregivers * **applicant diagnosed before the age of 65 with a dementia**."
- **⚠⚠ THIS IS THE MEASURED URL TRAP IN THE FINDER BRIEF, LIVE IN THIS AREA.** The old path `regionofwaterloo.ca/en/health-and-wellness/dementia-services.aspx` **301s to `https://www.regionofwaterloo.ca/programs-and-services/seniors-and-long-term-care/community-programs-for-older-adults/dementia-programs-and-services/` — LOADED-OK 200, 36,836 bytes.** An **under-65-only** programme lives under a `/seniors-and-long-term-care/community-programs-for-older-adults/` URL. Exactly the brief's "three in-scope 18+ Toronto programs sit under `/seniors-services/` URLs" trap, reproduced in Waterloo. A path-based scope filter would have dropped it.
- **Ages:** diagnosed **before 65**. Squarely in the 0–65 population.
- ⚠ **COST — A CORRECTION, BOTH SIDES QUOTED.** **Region's own page (2026-08-21):** "The cost is **$21.00 per day**. Subsidies are available to those who qualify." **wwhealthline 209327 (updated 2026-02-17):** "**$20 per day** * subsidy available for eligible participants." Carry the Region's **$21.00**; the index is six months stale on the fee. Flagging because a $1/day error compounds over a 3-day-a-week programme.
- **How to apply:** "**Call or email * no referral required**" (index) — Region's page: "Email the Young Onset Dementia Association or call **519-893-8494 ext. 6289**". ⚠ **Note the contrast with the sibling Day Programs on the same page: those route through Ontario Health atHome at 519-748-2222. YODA is self-referral. Do not merge the two routes.**
- **Schedule:** "**Tuesdays, Wednesdays and Thursdays, 11:00 a.m. to 4:00 p.m.** at 247 Franklin Street North in Kitchener" (Region's page; index agrees: Tue/Wed/Thu 11am-4pm).
- **URLs:** Region page **LOADED-OK 200, 36,836 b**; wwhealthline `displayService.aspx?id=209327` **LOADED-OK**.
- **Contact:** **519-893-8494 ext 6289** · **bgalbraith@regionofwaterloo.ca** (named staff contact, from wwhealthline 209327) · Sunnyside Campus, 247 Franklin St N, Kitchener N2A 1Y5 · wheelchair accessible.
- **Currency evidence:** the Region's page carries member testimonial quotes and a linked video; wwhealthline "last completely updated **February 17, 2026**". The Region's own page is the dated first-party artifact for the $21 fee.
- **Confidence:** HIGH.
- **Already carried?** `grep -ic 'YODA'` → 0; `'Young Onset'` → 0. **NEW.** (The pool's `03_cmsm`/`01_municipal` files carry "Region of Waterloo — Older Adult Health" bodies but not this programme.)
- ⚠ **Sibling programmes on the same page that are NOT in scope and I am recording so nobody re-chases them:** the **Community Alzheimer Program Day Programs** ($21.00/day, Kitchener/Cambridge/Waterloo, funded by Ontario Health, apply via Ontario Health atHome 519-748-2222) and the **Overnight Stay Program** (247 Franklin St N, **$46.60 per night**, subsidies available) publish **no age floor at all** — they are not seniors-*only* on their face, so a verifier should read them as possible in-scope respite rather than assume out. The Overnight Stay Program in particular is **purchasable overnight respite at a published price**, which is rare and belongs in the axis-2 conversation.

### Parkinson Society Southwestern Ontario — Waterloo Region (with a **young-onset program**), plus Kitchener and Cambridge support groups
- **What it is:** The regional office of Parkinson Society Southwestern Ontario serving Waterloo Region, running counselling, exercise/support-group listings, voice training, a newly-diagnosed series, a music choir, and a **young-onset program**.
- **Which municipalities:** service base at **Westhill Retirement Residence, 25 Westhill Dr, Waterloo, ON N2T 0B6** (Ira Needles Blvd & Erb St W); separate **Kitchener** and **Cambridge** support groups (records 214516, 220959).
- **Catchment (source's words):** wwhealthline 214967 Area Served: "**Waterloo Region**".
- **Disability hook (quoted, 214967):** "Services that provide support, or diagnosis and treatment for people with Parkinson's disease. Programs and services include: counselling program, support and exercise group listing, getting connected, voice training program, newly diagnosed series, music choir, **young-onset program**, support groups." Eligibility: "People diagnosed with Parkinson's disease, **their families and friends**."
- ⭐ **The under-65 leg:** a named **young-onset program** is what keeps this in scope — Parkinson's associations otherwise skew heavily 65+. Say so in the row.
- **Ages:** not gated; young-onset stream named.
- **Cost:** "**Free**."
- **How to apply:** "Call or email."
- **URLs:** `https://www.psso.ca/programs-services/support-groups/` → 301 → `https://psso.ca/programs-services/support-groups/` — **LOADED-OK 200, 19,332 bytes**; `https://www.psso.ca/wp-json/wp/v2/pages?per_page=100` — **LOADED-OK 200** (WordPress REST live, `modified` dates available).
- **Contact:** **519-652-9437** · toll-free **1-888-851-7376** · fax 519-652-9267 · info@psso.ca (wwhealthline 214967).
- **Currency evidence:** wwhealthline "last completely updated **August 5, 2026**" — **sixteen days old**, the freshest index record in my whole sweep.
- **Confidence:** HIGH.
- ⚠ **A DATA DEFECT IN THE INDEX, recorded so a verifier does not copy it:** record 214967 gives Address "Westhill Retirement Residence, 25 Westhill Dr, **Waterloo**, ON N2T 0B6" but Location "**Kitchener (Rockway)**". Those are two different cities and the postal code N2T is **Waterloo**. Trust the address, not the Location field.
- **Already carried?** `grep -ic parkinson` over both CSVs → 4 hits, none of them a Waterloo body (`loc_*` rows are Hamilton/Barrie/York-shaped). **NEW.**

### Spinal Cord Injury Ontario — Waterloo Wellington (⚠ a "regional office" with **no physical office in the region** — both sides quoted)
- **What it is:** SCI Ontario's Waterloo-Wellington service, offering **Service Navigation, Peer Support, Employment Services** and the **Cortree** learning platform.
- **Catchment (source's words):** wwhealthline 214871 Area Served: "**Guelph and Waterloo Region areas**"; Location "Waterloo Region".
- **Disability hook (quoted, 214871):** "Assists people with **spinal cord injury (injuries) and other physical disabilities** achieve independence, self-reliance and community participation. Services include: **Service Navigation** — providing practical help, advocacy and assistance from injury to rehabilitation to the community; **Peer Support** — matches people who are newly injured and their family members to people who have lived experience with a spinal cord injury; **Employment Services** — job coaching and skills workshop; **Cortree** — learning platform."
- ⚠ **READ FOR EXCLUSIONS:** "and **other physical disabilities**" — this is not SCI-only, which widens it usefully. But it is **physical**-disability-shaped; a developmental-disability family is not the audience.
- **Ages:** "**Adults 16 years and over**" — a published floor; note it, because 16 is lower than the usual 18 adult gate and matches DSO's "apply at 16" advice.
- **Cost:** "**Free**."
- **How to apply:** "Call or email * **referral form**."
- **⚠ THE CORRECTION THAT MATTERS — both sides:** **SCI Ontario's own site** (`https://www.sciontario.org/contact-us/regions/` — **LOADED-OK 200, 87,248 bytes**) lists, verbatim: "**Waterloo Wellington** — Office address: **c/o 520 Sutherland Drive, Toronto, ON M4G 3V9** — Email: kitchener-waterloo@sciontario.org — Phone: **1-877-422-1112**". **wwhealthline 214871** by contrast files it as *located in* Waterloo Region with no street address and Mon–Fri 9–5 service hours. **There is no bricks-and-mortar SCI office in Waterloo Region; it is a named regional service line administered from Toronto.** Carry the region-specific email and toll-free line, and do **not** tell a family to visit an office.
- **URLs:** own regions page **LOADED-OK 200**. ⚠ `https://sciontario.org/regional-services/` — **404 (a 609,565-byte 404 body — a huge page that is still a 404; status-only reading would have called it a hit)**; `sciontario.org/sitemap.xml` → 301 → `sitemap_index.xml` **LOADED-OK 200**, 11 child sitemaps.
- **Contact:** **1-877-422-1112** · **kitchener-waterloo@sciontario.org**.
- **Currency evidence:** wwhealthline "last completely updated **October 16, 2025**"; own site live and lists the region among its current regional contacts.
- **Confidence:** HIGH on the service, HIGH on the no-local-office correction.
- **Already carried?** `loc_sciontario_hamilton` (serves: Hamilton) and `loc_sciontario_barrie` exist — **Waterloo Wellington is NOT carried. NEW.**

### Arthritis Society Canada — **Arthritis Rehabilitation and Education Program (AREP)**, Kitchener AND Cambridge sites
- **What it is:** A free, OHIP-funded clinical rehab programme — OTs, physiotherapists and social workers — for children and adults with arthritis, with **two named Waterloo-Region delivery sites**.
- **Which municipalities:** **Kitchener** (record 177673) and **Cambridge** (record 177668) — two separate registered sites.
- **Catchment (source's words):** both records, Area Served: "**Waterloo-Wellington**".
- **Disability hook (quoted, 177673/177668):** "Range of services for **children and adults with arthritis** * the services provided by **Occupational Therapists, Physiotherapists and Social Workers** include: consultation and guidance on arthritis self-management in the community/home/workplace, including physical, emotional and psychological management strategies as required; **customized arthritis service plan**; group education…" Eligibility: "**Ontario residents of all ages (including children) with a suspected or confirmed arthritis diagnosis** * clients are matched on registration to the closest available site to their home or virtually."
- ⭐ **"including children" and "suspected" are both load-bearing** — juvenile idiopathic arthritis families qualify, and **a diagnosis is not required to start**. That is unusual and worth surfacing.
- **Ages:** all ages, children explicitly named.
- **Cost:** "**Free to Ontario residents with a valid OHIP card**."
- **How to apply:** "**Self-referral** or referral from a health care provider. Call or download referral form" — **1-800-321-1433 ext 3307**, arep@arthritis.ca.
- **URLs:** `arthritis.ca/sitemap.xml` → 301 → `sitemap_index.xml` **LOADED-OK 200** (17 child sitemaps, `page-sitemap.xml` `lastmod` **2026-08-21** — today). ⚠ `https://arthritis.ca/treatment/arthritis-rehabilitation-and-education-program-arep` — **404, 16,936-byte body read**; the guessed AREP path is wrong and I did not find the live one within budget. **This is my weakest own-site leg in axis 3 and I am saying so** — the AREP programme is evidenced from two wwhealthline records + a live, dated arthritis.ca sitemap, not from an AREP page.
- **Contact:** 1-800-321-1433 ext 3307 · fax 1-888-519-6869 · arep@arthritis.ca · "**By appointment only**" · wheelchair accessible.
- **Currency evidence:** both records "last completely updated **April 8, 2026**"; arthritis.ca `page-sitemap.xml` `lastmod` **2026-08-21**.
- **Confidence:** MEDIUM-HIGH — two independent index records with identical prose and a live parent site; the missing AREP landing page is the gap.
- **Already carried?** `grep -ic arthritis` → 3, none a Waterloo body. **NEW.** ⚠ Note two SISTER sites just outside our area, recorded so the catchment is not over-drawn: **AREP Erin** (222848) and **AREP Palmerston** (222847), both filed as "located outside … but provide service to" the Waterloo sub-regions.

### Brain Injury Association Waterloo Wellington (BIAWW) — with a named **Caregivers Program**
- **What it is:** Community-based support and rehabilitation for adults living with acquired brain injury, plus a distinct caregiver stream, peer support, art therapy and a school helmet-safety programme.
- **Which municipality:** **Kitchener** — 41 River Rd E, Unit 1, Kitchener, ON N2B 3G3.
- **Catchment (source's words):** wwhealthline 213743 Area Served: "**Waterloo Region and Wellington County areas**".
- **Disability hook (quoted, 213743):** "Community-based support and rehabilitation services for **adults living with the effects of an acquired brain injury**. **Lidz on Kidz** — education program for elementary school children on helmet safety; **Peer Support Program** — matches mentors (experienced survivors) with partners; **Art Therapy Programs**." Eligibility: "**People living with the effects of an acquired brain injury**."
- **Named sub-programmes (own records):** **Caregivers Program** (216274) — "Peer support groups, education, and training for **family members, service providers, and caregivers** * sessions may include information such as **advanced directives**"; **Survivor Programs – Support Groups** (216276); **Community Programs – Intimate Partner Violence Program**; **Survivor Programs – Brain Connect**.
- ⭐ **The Intimate Partner Violence Program is the interesting one** — a brain-injury service aimed at IPV survivors is a stigmatised-class intersection the indexes systematically under-recall, and it is the kind of thing the category-axis checklist's stigmatised-class rule exists for. Worth a dedicated look by whoever runs that axis.
- **Ages:** adults (survivor programmes); the Lidz on Kidz education stream is for elementary children but is education, not a family service.
- **Cost:** "**Varies per program**."
- **How to apply:** "Call or email."
- **URLs:** ⚠ **`biaww.com` 301s to `https://www.biaww.org/` — LOADED-OK 200, 30,293 bytes.** The index publishes the `.com`; **store the `.org`**, and note that `.com` currently redirects (it may not always).
- **Contact:** **226-747-6246** · info@biaww.com · 41 River Rd E Unit 1, Kitchener N2B 3G3 · wheelchair accessible · Mon 10am-4pm.
- **Currency evidence:** wwhealthline "last completely updated **April 20, 2026**"; live Facebook/Instagram/YouTube channels named in the record.
- **Confidence:** HIGH.
- **Already carried?** Pool has 1 heading mentioning Brain Injury; CSV has 16 hits but none is a Waterloo BIA body. **Check `06_snowball` before authoring.** Likely NEW.

### Kidney Foundation of Canada — Waterloo Wellington and District (based in **Elmira**, i.e. inside Woolwich Township)
- **Which municipality:** **Woolwich (Elmira)** — 87 Arthur St S, PO Box 421, Elmira, ON N3B 3A9.
- **Catchment (source's words):** wwhealthline 219532 Area Served: "**Waterloo Region and area**".
- **Disability hook (quoted, 219532):** "Volunteer-based health charity that works to eliminate kidney diseases such as **kidney failure** and related disorders such as high blood pressure and diabetes * provides research funding, education and **support**." Eligibility: "**People suffering from decreased kidney function**."
- ⚠ **Honest read: the service content is thin** — "research funding, education and support", Hours "Meeting times and locations vary". This is closer to the awareness end of the axis's awareness-vs-service test than YODA or AREP are. **Flagging it rather than promoting it**; a verifier should call before authoring a service row. Its value is the **named staff contact and the township location**.
- **Cost:** "**Free**." **How to apply:** "Call or email."
- **Contact:** **226-338-6961** · toll-free 1-800-387-4474 ext 4966 · **leigh-anne.quinn@kidney.ca** (a named person, not a generic box).
- **Currency evidence:** wwhealthline "last completely updated **June 23, 2026**" — recent.
- **Confidence:** MEDIUM — existence and contact HIGH, "runs a real family service" UNSETTLED.
- **Already carried?** 0 / 0. NEW.

### Cystic Fibrosis Canada — Kitchener-Waterloo and District Chapter
- **Catchment:** wwhealthline 214590 Area Served "**Waterloo Region and area**", Location "Waterloo Region".
- **Disability hook (quoted):** "Services provide support, or diagnosis and treatment for people with cystic fibrosis * public education available and supports research." Eligibility: "**People affected by cystic fibrosis and their families**."
- ⚠ **ADDRESS IS TORONTO** — "20 Eglington Ave W, Suite 1305, Toronto, ON M4R 1K8" — i.e. a **volunteer chapter with no local address**, administered nationally. Do not publish a Kitchener address.
- **The local clinical partner, and the more useful row:** **WRHN@Midtown — Paediatric Cystic Fibrosis Clinic** (record 100957), filed as *located in* the Kitchener–Waterloo sub-region. That is the actual Waterloo delivery point for a CF family. **Recommend the clinic as the row and the chapter as a contact.**
- **Cost:** "Free." **Apply:** "Call or email." **Toll-free 1-800-378-2233.**
- **URLs:** `https://cysticfibrosis.ca/about-us/in-your-community/chapters` — **LOADED-OK 200, 37,046 bytes**; `cysticfibrosis.ca/sitemap.xml` **LOADED-OK 200, 18,986 b**.
- **Currency:** record updated **September 2, 2025**.
- **Confidence:** MEDIUM (chapter), MEDIUM-HIGH (WRHN clinic).
- **Already carried?** 0 / 0. NEW.

### Crohn's and Colitis Canada — Kitchener and Waterloo Chapter
- **Catchment:** wwhealthline 214589 Area Served "**Waterloo Region and area**", Location "Waterloo Region".
- **Disability hook (quoted):** "Services that provide support, or diagnosis and treatment for chronic digestive disorders such as **Crohn's disease, ulcerative colitis, inflammatory bowel disease (IBD), and celiac disease**… To reach out to one of our Southwest Ontario Chapters, contact southwestontario@crohnsandcolitis.ca." Eligibility: "**People affected by inflammatory bowel disease * friends and family are welcome**."
- ⚠ Address is again a **c/o head office, Toronto** (439 University Ave, Unit 2110, M5G 1Y8) — volunteer chapter, no local premises.
- ⭐ **A local email that is NOT the national one:** **waterlooregion@crohnsandcolitis.ca**. That is the routable thing.
- **URLs:** `https://crohnsandcolitis.ca/Location/Ontario/Waterloo-Region` — **LOADED-OK 200, 94,987 bytes** (a Waterloo-Region-specific page on the national site — a genuine own-site leg). ⚠ `crohnsandcolitis.ca/sitemap.xml` — **404 with a 51,220-byte body**, another big-body 404.
- **Cost:** "Free." Toll-free **1-800-387-1479**. **Currency:** record updated **September 17, 2025**.
- **Confidence:** MEDIUM-HIGH.
- **Already carried?** 0 / 0. NEW.

### Canadian Council of the Blind — Waterloo Regional Club
- **Which municipality:** **Waterloo** — 130 Weston Pl, Waterloo, ON N2J 3W1.
- **Catchment:** "**Waterloo Region and area**" (214911). **Disability hook (quoted):** "Supports for people living with vision loss * research, public education, and social services." Eligibility: "**People who are visually impaired, blind, or deaf blind**."
- **Cost:** ⚠ "**Membership fees**" — a paid-membership club, not a free service. Say so.
- **Contact:** **519-572-5435** · 1-877-304-0968 · ccb@ccbnational.net · wheelchair accessible · "Meeting times vary".
- **Currency:** record updated **December 1, 2025**. **Confidence:** MEDIUM (a local club with a local address and phone, but the currency leg is index-only).
- **Already carried?** 0 / 0. NEW. Filed by the index under **both** Blindness/Vision Loss and *Fitness, Recreation and Social Programs for People with Disabilities* — so it doubles as an adapted-recreation entry for whoever runs that axis.

### Vision Loss Rehabilitation Canada — **Kitchener** (a NEW SITE of an org we carry for Halton/Peel and Hamilton)
- **Which municipality:** **Kitchener** — **31 Kingsbury Dr, Unit 113, Kitchener, ON N2A 0K5** (Fairway Rd S & King St E), wheelchair accessible, "**Braille labelling of rooms and talking elevators**", Mon–Fri 8:30am–4:30pm.
- **Disability hook (quoted, 208459):** "Rehabilitation and healthcare services for **people with low vision** * supports clients in maintaining safety and independence * assistance with: choosing **low-vision aids and assistive devices** for daily tasks; learning **safe methods for meal preparation** and using household appliances; techniques for organizing and identifying household items."
- **Contact:** toll-free **1-844-887-8572** · fax **519-742-4003** · info@vlrehab.ca.
- **Confidence:** HIGH — a real staffed office with a street address, hours and an accessibility description.
- **Already carried?** `loc_vlro_halton_peel` (Mississauga, serves Halton/Peel) and `prog_vlrc_hamilton` exist. **The Kitchener office is NOT carried. NEW — build it as a sibling of `loc_vlro_halton_peel`.** ⚠ **And this connects to a carried row:** `prog_cnib_card` states that a NEW CNIB Card application goes through **VLRC 1-844-887-8572** — the same toll-free line. A Waterloo family now has a local VLRC office to walk into for that.

### Waterloo Wellington Myalgic Encephalomyelitis Association
- **Which municipality:** **Kitchener** (Pioneer Park PO Box 20075, N2P 2B4 — a PO box, not premises).
- **Hook (quoted, 214711):** "**Support groups for those affected by Myalgic Encephalomyelitis**." Eligibility: "Persons affected by Myalgic Encephalomyelitis." **Cost: "Membership fees."** Apply: **Email** — wwmea3@yahoo.ca. Site `www.wwmea.ca`.
- **Confidence:** LOW-MEDIUM — a Yahoo address, a PO box, no phone, record updated **October 17, 2025**. ME/CFS is a genuinely under-served disability with essentially no other local body, so I am reporting it rather than dropping it, but **a verifier must confirm it is still meeting**.
- **Already carried?** 0 / 0. NEW.

### Smaller condition bodies found in-area, reported as a batch (each is a real located-in record; none own-sited by me for budget)
| body | wwhealthline id | note |
|---|---|---|
| **Breakthrough T1D — Waterloo** (formerly JDRF) | 214813 | type-1 diabetes, located-in K-W |
| **Canadian Diabetes Association — Central West Ontario Region Office** | 214933 | located-in K-W |
| **Lymphoma Foundation Canada — Southwestern Ontario** | 214339 | located-in K-W |
| **Waterloo Region Lyme Disease Group** | 214873 | located-in K-W |
| **Vasculitis Foundation Canada** | 214157 | located-in K-W — a NATIONAL body headquartered in the region, which is unusual |
| **Sjogren's Syndrome Support Group — Cambridge, Guelph and Kitchener** | 214990 | outside-but-serving; names all three cities in its own title |
| **Overeaters Anonymous — Waterloo Region** | 214444 | located-in; mutual-aid, not disability-keyed |

### ⚠ AXIS-3 VERIFIED ABSENCES — enumerated provider set, method stated
**Grain:** a **local chapter or delivery point with a Waterloo catchment**, tested against (a) the wwhealthline
taxonomy leaf dedicated to that condition, run for **both** Waterloo sub-regions and reading **both** the
located-in and the located-outside-but-serving repeaters, and (b) the national body's own site or sitemap.

| body | leaf | located-in Waterloo? | own-site leg | verdict |
|---|---|---|---|---|
| **MS Canada** (MS Society) | 10530 Multiple Sclerosis | **0 located-in**, 8 outside-serving (MS Canada + its 1:1 Peer Support, Accessible Physical Activity, MS Knowledge Network, MS Support Groups, Quality of Life Program) | `mscanada.ca/sitemap.xml` **LOADED-OK 200, 177,643 bytes**; grepped for `kitchener|waterloo|cambridge|guelph` → **zero URLs**; `mscanada.ca/community-support/on/kitchener-waterloo` **404** | **NO Waterloo chapter or office.** ⚠ **But this is "no local body", NOT "no help": five NATIONAL MS Canada programmes are indexed as serving this region, including named MS Support Groups and a Quality of Life Program that is a real financial-assistance stream** (it also appears under leaf 10448, Financial Assistance for People with Disabilities). Route a Waterloo MS family to the national programmes, not to a local office that does not exist. |
| **ALS Society of Ontario / ALS Canada** | 10190 Lou Gehrig's Disease | **0 located-in**; 2 outside-serving = **ALS Canada** and **LHSC University Hospital Motor Neuron Disease Clinic (London)** | not separately own-sited | **NO local ALS body and NO local ALS clinic — the nearest specialist clinic is in LONDON.** That is a routing fact a Waterloo ALS family needs and it is a finding, not a blank. |
| **Muscular Dystrophy Canada** | 10740 Muscular Dystrophy | **0 located-in**; 2 outside-serving = **MDC Ontario Regional Office** and **Defeat Duchenne Canada** | `musculardystrophy.ca` — **connection reset by peer (curl 35), origin refuses datacentre egress**; per the brief this is a block, not death | **NO local MDC presence.** Provincial office serves in. |
| **Tourette Canada** | 10762 Tourette Syndrome | **0 located-in**; 2 outside-serving = **Tourette Canada** and **CPRI Brake Shop Clinic (London)** | `tourette.ca/sitemap.xml` → 301 → `wp-sitemap.xml` **LOADED-OK 200** | **NO Waterloo Tourette chapter.** Nearest specialist clinical resource is **CPRI's Brake Shop in London**. |
| **Ontario Federation for Cerebral Palsy** | 10370 Cerebral Palsy | **0 located-in**; **1** outside-serving = OFCP alone | `ofcp.ca` → 301 → `https://www.ofcp.ca/` **LOADED-OK 200, 52,150 bytes** | **NO local CP body of any kind.** The single record in the entire cerebral-palsy leaf for both sub-regions is the provincial federation. A CP family in Waterloo has no condition-specific local organisation. |
| **CADDAC / ADHD** | (no dedicated leaf) | Centre for ADHD Awareness Canada appears only as outside-serving under 10471 | — | **NO local ADHD organisation.** ⚠ **But NOT "no help":** the pool already carries **Woolwich Counselling Centre — ADHD Services** with an ODSP fee hook. Universal-service distinction applies. |
| **Canadian Hearing Services** | 10620 Hearing Loss | **0 located-in**; CHS and CHS Ontario Interpreting Services both outside-serving | `chs.ca/sitemap.xml` **LOADED-OK 200, 43,861 bytes** — grepped for `kitchener|waterloo|cambridge` → **zero URLs**. `chs.ca/locations` **301 → /contact-us/chs-office-locations, 403**; `r.jina.ai/https://www.chs.ca/…` also **403** (proxy challenged) | **NO CHS office in Waterloo Region**, evidenced from CHS's own sitemap rather than from the blocked locations page. ⚠ Softened: the locations page itself was never read — the sitemap is the leg. Our CSV carries CHS rows for **Mississauga, Hamilton and Newmarket** and none for Waterloo, which is consistent. |
| **CNIB** | 10383 Blindness and Vision Loss | CNIB itself is **outside-serving only**; **Vision Loss Rehabilitation Canada – Kitchener is located-in** | `cnib.ca/en/programs-and-services` **LOADED-OK 200, 63,565 bytes** | **CNIB (the community/advocacy arm) has NO Waterloo site; its CLINICAL arm VLRC does.** This is the exact CNIB-vs-VLRC split our `prog_cnib_card` row already documents, reproduced geographically. |
| **Sickle cell** | — | no leaf; no in-area record surfaced in 76 leaf fetches | — | **NOT FOUND. I am recording this as UNSETTLED, not as an absence** — I did not run a dedicated own-site leg over the Sickle Cell Awareness Group of Ontario, and sickle-cell services are exactly the class the 211-family stop cost me most (see hunt record). |
| **Alzheimer Society Waterloo Wellington — under-65 stream** | 10329 Dementia | **located-in ×3** (main 214569, Kitchener 209303, Cambridge 209306) + First Link (209377) and Cambridge Caregiver Support (209373) | `alzheimerww.ca` **301 → `https://alzheimer.ca/ww/en` LOADED-OK 200, 20,768 b**; `/help-support/programs-services` **LOADED-OK 200, 21,306 b**; site search for "young onset" **LOADED-OK 200, 18,496 b** returned only **national explainer content** ("Young-onset dementia — When symptoms of dementia start before the age of 65…"), **not a Waterloo-Wellington programme** | ⚠ **VERIFIED ABSENCE AT A NARROW GRAIN: Alzheimer Society Waterloo Wellington publishes no under-65-specific programme of its own** on the surfaces I read. **The under-65 dementia programme in this region is the REGION'S, not the Society's — YODA.** This is the finding: for a young-onset family, the Society is the wrong first call and the Region is the right one. Main office **116-82 Wilson Ave, Kitchener N2C 0E4 · 519-742-1422** (own site). **Per our 65+ scope rule the Society's mainstream dementia programming is OUT; YODA is IN.** |
| **Epilepsy South Central Ontario** | 10211 Epilepsy | **located-in ×1**: "Epilepsy Ontario - **Epilepsy South Central Ontario - Kitchener-Waterloo-Guelph**" (214738); outside-serving includes "Epilepsy South Central Ontario - **Halton, Peel, Hamilton, Waterloo, Wellington, Dufferin Regions**" (60584) | (EDIT already written in `06_snowball_subB_seac.md`) | ⭐ **A THIRD INDEPENDENT LEG FOR THE EXISTING EDIT.** That EDIT rests on epilepsysco.org's own catchment sentence plus a WRDSB SEAC seat. wwhealthline independently files a **K-W-Guelph-named record as LOCATED IN the Kitchener–Waterloo sub-region**, and a second record whose own title enumerates "…**Waterloo**…" — so three unrelated publishers now agree Waterloo is in catchment while our `loc_epilepsy_sco.serves_municipalities` still says "Hamilton". **The EDIT should ship.** |
