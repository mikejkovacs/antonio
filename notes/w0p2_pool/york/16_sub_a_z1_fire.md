# Finder 16 · Sub-agent A · Axis Z1 — lower-tier FIRE / EMERGENCY-SERVICE vulnerable-occupant registries, York Region

**Status: COMPLETE — 7 of 7 swept, all converged.** Sweep date 2026-08-19.
No sub-agents spawned (not permitted at this level).

Already settled by the parent finder and NOT re-done here:
- **Vaughan = FIND** — Vaughan Fire and Rescue Service "Vulnerable Persons Registry",
  `vaughan.ca/residential/vaughan-fire-and-rescue/annual-reports/vulnerable-persons-registry`,
  905-832-8506; registry separate from YRP's; list retained one year.
- **Richmond Hill = ABSENT** — fire programs page loaded; nearest shape a 55+ Seniors' Home
  Safety Check, no disability hook.

---

## 1. Table

| Municipality | Verdict | One line |
|---|---|---|
| **Markham** | **VERIFIED ABSENT** | Whole-site sitemap enumerated (13 fire child pages + every registration page); 6 pages loaded; accordion "Fire Safety for People with Special Needs" opened from raw HTML = two OFM brochures, no registry. |
| **Newmarket** | **VERIFIED ABSENT** | No own fire dept — Central York Fire Services. Whole cyfs.ca site (40 URLs) enumerated + 10 loaded; the disability page tells residents to build a *personal* support network. |
| **Aurora** | **VERIFIED ABSENT** | Same service (CYFS); same determination. Aurora's own EP page routes disability planning **up to York Region**, not to a town registry. |
| **King** | **VERIFIED ABSENT** | Full Fire & Emergency Services nav enumerated (8 pages) + 5 loaded; EP page names the population but offers only self-planning advice. |
| **Whitchurch-Stouffville** | **VERIFIED ABSENT** | Full fire section enumerated from sitemap + section nav (13 pages) + 8 loaded; nearest shape "Home Safe Home" free assessment, universal, no disability eligibility. |
| **East Gwillimbury** | **VERIFIED ABSENT** | Whole-site sitemap (44 KB) + the education hub's own topic list; 6 pages loaded; `emergency-planning.aspx` uses the words "vulnerable persons" but links **out to the provincial guide** — no registry. |
| **Georgina** | **VERIFIED ABSENT** | `sitemap.xml` genuinely 404s; used the site's own `/sitemap` page → complete 27-page Fire and Rescue section; 6 loaded; nearest shape "Home Safe Home" door-to-door alarm program, universal. |

**Score for axis Z1 across all nine York lower-tiers: 1 FIND (Vaughan), 8 VERIFIED ABSENT.**
The windrow was checked for and is **not** present on this axis — Vaughan is a genuine
one-off, not the first instance of a pattern. **No new candidate rows from this axis.**

The **negative** finding is the useful one and should be carried as routing knowledge:
outside Vaughan, the only vulnerable-persons registry available to a York Region family is
**York Regional Police's regional Vulnerable Person Registry** (`yrp.ca/en/community/vulnerable-person-registry.asp`)
— and three of the seven municipalities' own pages explicitly hand the resident upward
(to York Region or to the Province) at exactly the point where Vaughan hands them a form.

---

## 2. Structural finding — Aurora and Newmarket are ONE fire service (established, not assumed)

Quoted from `https://www.newmarket.ca/resident-services/emergency-services-preparedness/fire-police`
(LOADED-OK 200, 135 KB):

> "Central York Fire Services (CYFS) is a full time Fire Department that provides protection
> to the Town of Aurora and the Town of Newmarket, in York Region, Ontario, Canada. CYFS
> serves a combined population of approximately 146,000 and covers an area of 90 square
> kilometres."

> "On January 1, 2002, the Aurora and Newmarket Fire Departments officially joined forces to
> form Central York Fire Services (CYFS)."
> — `https://www.aurora.ca/town-services/central-york-fire-services/` (LOADED-OK 200)

Independently corroborated (test 1 — a source that is not itself): Wikipedia,
*Fire services in York Region* (LOADED-OK via WebFetch) lists **nine** York Region fire
services and maps "Central York Fire Services → Newmarket, Aurora". Full list as published
there: Georgina Fire and Rescue; East Gwillimbury Emergency Services; King Township Fire &
Emergency Services; Central York Fire Services; Whitchurch–Stouffville Fire Department;
Vaughan Fire and Rescue Services; Richmond Hill Fire & Emergency Services; Markham Fire and
Emergency Services; **Georgina Island Fire Department** (Fox / Georgina / Snake Islands).

⚠ **`centralyorkfire.ca` DOES NOT EXIST** — curl exit 6 / HTTP 000, DNS does not resolve.
**CYFS's own web presence is `cyfs.ca`.** Do not cite the other domain.

Contact, from `https://www.aurora.ca/town-services/emergency-preparedness/fire-and-emergency-services/`
(LOADED-OK 200): Central York Fire Services, 984 Gorham Street, Newmarket ON L3Y 1Y8,
**905-895-9222**, fax 905-895-1900, **info@cyfs.ca**.

⚠ **Georgina Island Fire Department is a TENTH body inside York Region** (Chippewas of
Georgina Island First Nation) and is **outside this axis's seven**. It was not swept. Flagging
it to the orchestrator as a possible uncovered jurisdiction, not as a find.

---

## 3. FIND blocks

**None.** Zero candidates on this axis in the seven municipalities. Every nearest-shape
program encountered failed test 4 (in-population match quoted from eligibility prose) —
they are universal or advisory, not disability-gated. Each is recorded below under its
municipality with the flag `NO-ELIGIBILITY-PROSE`.

---

## 4. Verified-absence blocks (method named for each)

### 4.1 Markham — VERIFIED ABSENT

**Method.**
1. `https://www.markham.ca/sitemap.xml` — LOADED-OK (200, 117,511 bytes). Enumerated the
   **entire** markham.ca URL set, then filtered it twice: for
   `fire|emergenc|vulnerab|special-need|preparedness|alarm|life`, and for
   `registr|accessib|disab|special`. That yields the complete Fire Services & Emergency
   Preparedness section (13 child pages) and every registration-shaped page on the site.
2. Loaded 6 pages with `curl` + browser UA and grepped **raw HTML**, not extracted text, so
   collapsed JavaScript accordions were inside the search:
   - `/neighbourhood-services/fire-services-emergency-preparedness` — LOADED-OK 200 (186 KB)
   - `…/emergency-preparedness` — LOADED-OK 200 (205 KB)
   - `…/community-safety-resources` — LOADED-OK 200 (177 KB)
   - `…/fire-safety` — LOADED-OK 200 (216 KB)
   - `…/emergency-preparedness/make-plan` — LOADED-OK 200 (178 KB)
   - `/about-city-markham/seniors-older-adults/emergency-preparedness-safety-tips` — LOADED-OK 200
3. The site-wide registration list contains only: basement-apartment registration, backflow
   prevention, business licence, birth/death registration, pet licence, lottery licence,
   recreation registration. **No vulnerable-persons / special-needs registry of any kind.**

**Nearest shape — the accordion, checked and opened.** `…/fire-safety` carries a collapsed
accordion titled *"Fire Safety for People with Special Needs"*. Its entire contents, read out
of the raw HTML, are two links: *"Fire Safety for Older Adults (PDF)"* and *"Fire Safety for
the Physically Challenged (PDF)"* — Fire-Marshal-style education brochures. No intake, no
form, no phone-in, no renewal. `NO-ELIGIBILITY-PROSE`.
`…/community-safety-resources` is a referral directory (YRP, Victim Services of York Region,
shelters, crisis lines) — no municipal registry.

**Contact as published** (section index): Markham Fire & Emergency Services, 8100 Warden
Avenue, Markham ON L6G 1B4, 905.415.7521, fax 905.479.7770, customerservice@markham.ca,
Mon–Fri 8:30 AM–4:30 PM. Emergency-management contact quoted from the EP page: *"Program
Manager, Emergency Management & Business Continuity, phone: 905.477.5530."*

**Currency evidence.** The EP page carries the **2026** Heat Relief Strategy
(*"The 2026 Heat Relief Strategy is effective from June 1 to September 30, 2026"*) and a
`/sites/default/files/2026-01/…` asset — maintained in 2026.

### 4.2 Newmarket + Aurora (Central York Fire Services) — VERIFIED ABSENT

**Method.**
1. `https://www.newmarket.ca/sitemap.xml` — LOADED-OK (200, 237,756 bytes). Newmarket's whole
   emergency section is **three** pages: `/resident-services/emergency-services-preparedness`,
   `…/extreme-weather`, `…/fire-police`. First and third loaded, LOADED-OK 200.
2. `https://www.aurora.ca/sitemap.xml` — LOADED-OK (200, 190,074 bytes). Aurora's whole
   emergency section is `/town-services/central-york-fire-services/`,
   `/town-services/emergency-preparedness/`, `…/extreme-weather-conditions-and-emergencies/`,
   `…/fire-and-emergency-services/`, `…/warming-and-cooling-centres/`. Three loaded, LOADED-OK 200.
3. **CYFS's own site enumerated in full.** `https://cyfs.ca/sitemap.xml` (LOADED-OK 200, 184 B
   — a sitemap *index*) → `https://cyfs.ca/sitemap.website.xml` (LOADED-OK 200, 5,692 bytes)
   = **40 URLs, the entire site.** Loaded 10, covering every plausible carrier:
   `/people-with-disabilities-1`, `/programs`, `/services`, `/smoke-and-carbon-monoxide`,
   `/bookmark-program`, `/high-rise-fire-safety`, `/residential-safety-tips`,
   `/fire-prevention-1`, `/municipal-emergency-plans`, `/` — all LOADED-OK 200. Grepped each
   for `registr|vulnerab|hard of hearing|strobe|bed-shaker|vial of life|file of life|deaf`.
   **Zero hits**, other than one incidental equipment mention on `/smoke-and-carbon-monoxide`
   (*"a newer home built with all hard-wired and strobe Smoke Alarms on each floor"*) — a
   description of the Fire Code, not a program.

**Nearest shape, and why it is the opposite of a registry.**
`https://cyfs.ca/people-with-disabilities-1` (LOADED-OK 200) is titled on-page **"People
Requiring Assistance Evacuating"**. It is pure self-help: *"A personal support network, or
self-help team, can help you prepare for a disaster"*; *"Do not rely on just one person, have
at least three people trained in your network."* **It instructs the resident to assemble
their own network precisely because there is no service-side registry.** No intake, no form,
no renewal. `NO-ELIGIBILITY-PROSE`.

Aurora's EP page routes the same need **upward to the Region**, quoted:
> "If you have a disability or special needs, additional preparations will be required. The
> Region of York offers important information on how to prepare."

CYFS's complete program list (`https://cyfs.ca/programs`, LOADED-OK 200): Stay Fire Smart;
Arson Prevention Program (*"children aged 2-17 years"*); Junior Firefighter Camp; Emergency
Preparedness Week; Fire Prevention Week; Station Tour/Truck Visits; INSPIRE; Bookmark
Program; Trailblazer Program. **None is a registry; none has a disability eligibility hook.**

**Currency evidence.** `/town-services/central-york-fire-services/` lists 2026 incident
reports through *"Vandorf Side Road, Aurora – July 22, 2026"*; cyfs.ca footer reads
"Copyright © 2026 Central York Fire Services".

**Adjacent, noted not claimed:** CYFS *"launches neighbourhood fire risk portal using
real-time, local data"*, 2026-04-17 (news post carried on both aurora.ca and newmarket.ca).
It is a risk-map data product, not a person-level registry — out of scope for Z1.

### 4.3 King Township — VERIFIED ABSENT

**Method.** `https://www.king.ca/sitemap.xml` — LOADED-OK (200, 438,701 bytes) — but note it
**under-enumerates** the fire section (only 3 deep URLs plus the short aliases `/fire`,
`/fireprevention`, `/fire/emergency-preparedness`). So the section nav was read out of the
page HTML instead, which gives the **complete** Fire & Emergency Services menu — 8 items:
Our Team (`/fire`), Emergency Preparedness (`/fire/emergency-preparedness`), Preparing Your
Home & Family, Prevention & Education (`/fireprevention`), Open Air Burning By-Law,
Suppression, Firefighter Recruitment, FAQ.
Loaded 5 (all LOADED-OK 200): `/fire`, `/fire/emergency-preparedness`, `/fireprevention`,
`/township-services/fire-emergency-services/emergency-preparedness/preparing-your-home-family`,
`/township-services/fire-emergency-services/faq`. Grepped each for the registry vocabulary.

**Nearest shape.** The EP page names the population and then offers only self-planning:
> "Emergencies can be particularly stressful for children, seniors and individuals with
> disabilities or special needs. They may feel especially vulnerable if they rely on
> caregivers for assistance and are separated from them when the incident occurs. If your
> household includes a person who requires extra assistance, be sure your plan reflects them."

No registry, no intake, no contact for one. `NO-ELIGIBILITY-PROSE`.
`preparing-your-home-family` lists *"Assistive devices such as canes, walkers, hearing aids
(extra hearing aid batteries), breathing apparatus"* as kit items — advice only.

**Worth a second look by someone (lead, not a find):** King staffs a **"Community Resilience
Officer"** (Heather Watson) inside Fire & Emergency Services, alongside the Fire Chief
(Courtney Allen), two Deputy Chiefs and two Fire Prevention Officers — the team list is on
`https://www.king.ca/fire` (LOADED-OK 200; staff emails are Cloudflare-obfuscated
`/cdn-cgi/l/email-protection` links, so no address is quotable from the page). That is the
role that would own a registry if King ever stood one up. **Nothing on the public site says
it does** — this is flagged as an unresolved *thread*, not an absence in doubt.

**Currency evidence.** Site banner dated *"Latest Update: August 17, 2026"*; HIRA described as
conducted *"by the Community Emergency Management Coordinator in conjunction with York Region
Emergency Management"*.

### 4.4 Whitchurch-Stouffville — VERIFIED ABSENT

**Method.** `https://www.townofws.ca/sitemap.xml` redirects to `https://www.townofws.ca/sitemap/`
— LOADED-OK (200, 158,010 bytes). Enumerated the whole Fire and Emergency Services section
(12 URLs) and, because the sitemap missed one child, also read the section nav out of the
page HTML, which added `…/fire-prevention-preparedness/emergency-preparedness/`.
Loaded 8, all LOADED-OK 200: `/live/fire-and-emergency-services/`,
`…/fire-prevention-preparedness/`, `…/fire-prevention-preparedness/emergency-preparedness/`,
`…/fire-prevention-safety-tips/`, `…/fire-prevention-safety-tips/home-safe-home/`,
`…/public-safety-education/`, `…/smoke-and-co-alarms/`,
`…/permits-applications/lock-box-application/`, plus `/emergency-information/`.
Grepped each for the registry vocabulary — the only hits were the site-wide boilerplate
*"Accessible formats available upon request."*

**Nearest shape, quoted.** *"Home Safe Home — Free Home Fire Safety Assessments. Are you aware
that Stouffville Fire & Emergency Services offers complimentary home fire safety assessments?
… Our assessments ensure the effectiveness of your smoke and carbon monoxide alarms and help
you establish a reliable home escape plan."* Booked by *"Contact us at (905) 640-9595 or email
fire.prevention@townofws.ca"*. **Universal — no disability eligibility anywhere in the
prose.** `NO-ELIGIBILITY-PROSE`; out of scope on test 4.
The lock-box application is a building key-box for commercial/institutional premises, not a
person-level program.

**Contact as published:** Whitchurch-Stouffville Fire & Emergency Services, 100 Weldon Road,
Stouffville ON L4A 1N2, **(905) 640-9595**, wsfes@townofws.ca (prevention:
fire.prevention@townofws.ca). Town: 111 Sandiford Drive, (905) 640-1900.

**Currency evidence.** Emergency Management By-law linked as `2023-129-fr.pdf`; a **Fire Open
House on Sep 12** (2026) is listed on the town's live event feed; smoke/CO page states
*"Effective January 1, 2026, laws have changed for carbon monoxide (CO) alarms."*

### 4.5 East Gwillimbury — VERIFIED ABSENT

**Method.** `https://www.eastgwillimbury.ca/sitemap.xml` — LOADED-OK (200, 44,025 bytes), the
whole site; filtered to 14 emergency/fire URLs = the complete Emergency and Community Safety
Services section. Loaded 6 (all LOADED-OK 200):
`/en/municipal-services/emergency-and-community-safety-services.aspx`,
`…/about-emergency-and-community-safety-services.aspx`, `…/emergency-planning.aspx`,
`…/community-education-and-fire-prevention.aspx`, `…/fire-safety-at-home.aspx`,
`…/smoke-alarms.aspx`. Because EG's education hub renders its child list from an inline JSON
blob rather than links, that blob was read directly out of the raw HTML — it adds
`Car_Fire_Safety`, `Chimney_Safety`, `Close_Your_Door_at_Night`, `holidaysafety`, `Thin_Ice`,
`lithiumbatterysafety`, `open-air-burning-safety`, `community-risk-assessment` (topics not in
the sitemap filter). **All are hazard-topic pages; none is a person-level program.**

**Nearest shape — this is the closest miss of the seven, and it still fails.**
`emergency-planning.aspx` is exactly the Vaughan URL shape, and it is the only page in the
whole sweep that uses the literal phrase "vulnerable persons":
> "Create an emergency plan to help your family tackle unique challenges that could arise.
> Families with vulnerable persons, such as seniors, pets, or those with disabilities, may
> require additional support and planning strategies."

and it then routes the resident **out to the Province**:
> "Emergency Preparedness Guide for People with Disabilities/Special Needs was prepared by
> the Government of Ontario's Emergency Management Ontario in partnership with the
> Accessibility Directorate of Ontario."
> (target `https://www.ontario.ca/page/emergency-preparedness-guide-people-disabilities`)

`fire-safety-at-home.aspx` adds only *"If someone in your home has a disability, develop a
home fire escape plan that considers their unique needs."* Advice, not a service.
`NO-ELIGIBILITY-PROSE`.

**Currency evidence.** Booking runs through a live form host
(`forms.eastgwillimbury.ca/ECSS-Forms/Community-Engagement-Request-Form`); the CO-alarm page
reflects the 2026 Fire Code change.

### 4.6 Georgina — VERIFIED ABSENT

**Method.** `https://www.georgina.ca/sitemap.xml` **genuinely 404s** — and the 404 body is
38,418 bytes, i.e. a full styled error page. (Checked by body, not status; this one really is
a 404, not a costume.) Fell back to the site's own HTML sitemap at
`https://www.georgina.ca/sitemap` — LOADED-OK (200, 140,150 bytes) — and extracted the
complete **Fire and Rescue Services** section: **27 child pages** (After a Fire; Barbecue,
Battery, Carbon Monoxide, Chimney, Electrical, Farm, Fireworks, Kitchen, Portable Heater,
Smoking, Water-and-Boating safety; Burn Permits; Community Risk Portal; Emergency
Preparedness; Fire Bylaws; Fire Code for Business; Fire Hydrants; Fire Prevention and
Education; Fire Safety Plans; Fire Stations and Apparatus; Fire Volunteer Recruitment; Home
Escape Planning; Power Outages; Smoke Alarm; Superior Tanker Shuttle Accreditation).
Loaded 6 (all LOADED-OK 200): section index, `/emergency-preparedness`,
`/fire-prevention-and-education`, `/…/smoke-alarm`, `/…/home-escape-planning`,
`/community-risk-portal`. Grepped each for the registry vocabulary — **zero hits.**

Georgina's EP page routes **upward to the Region**, quoted:
> "The Region of York has a webpage – york.ca/BePrepared – to help everyone prepare for an
> emergency."

**Nearest shape, quoted.** *"Home Safe Home is a door-to-door educational program to ensure
that every home in Georgina has working smoke and carbon monoxide (CO) alarms."* Firefighters
*"assist with the installation of smoke and CO alarms (if wiring is required, an electrician
may be required)"*; *"Home Safe Home visits are confidential and free."* **Door-to-door and
universal — not self-referral, no disability eligibility.** `NO-ELIGIBILITY-PROSE`; fails
test 4. (Same program name as Whitchurch-Stouffville's, different mechanism: WS is
book-an-appointment, Georgina is firefighters-canvass-your-street.)

**Contact as published.** Georgina Fire and Rescue Services — **905-476-5167** (prevention,
inspections, booking) and **firesafety@georgina.ca**; the Director of Emergency
Services/Fire Chief is also the Community Emergency Management Coordinator, 905-476-5167.
Town: 26557 Civic Centre Rd, Keswick ON L4P 3G1, 905-476-4301 / 705-437-2210,
info@georgina.ca, Mon–Fri 8:30 a.m.–4:30 p.m.

**Currency evidence.** Live Community Risk Portal and a What3Words integration promoted on the
section index; Emergency Plan PDF (`fire_emergencyplan2019_public.pdf`) resolves.

---

## 5. Adjacent shapes explicitly looked for, and where they landed

| Shape | Result across the seven |
|---|---|
| **File of Life / Vial of Life** | **Not present anywhere.** Zero hits for `file of life` / `vial of life` across every page fetched (~45 pages). |
| **Free strobe / bed-shaker alarm for the hard of hearing** | **Not present anywhere.** Zero hits for `hard of hearing`, `bed shaker`, `deaf`. The single `strobe` hit (CYFS) describes an existing Fire-Code installation, not a giveaway. |
| **Special-needs registry run by the emergency-management office rather than the fire service** | **Not present.** Every municipality's emergency-management function is *inside* the fire service (King's CEMC, Georgina's Fire Chief-as-CEMC, Markham's EM & Business Continuity program manager) and none publishes a registry. |
| **Free home fire-safety visit / alarm installation** | Present in **Whitchurch-Stouffville** ("Home Safe Home", appointment) and **Georgina** ("Home Safe Home", door-to-door). Both universal, both fail the disability-hook test. CYFS's "Stay Fire Smart" door-knock is the same shape. |
| **Municipal seniors-only home safety check** | Richmond Hill only (already settled by the parent finder, 55+, out of scope). |

---

## 6. Hunt record

**Tool-call count: ~34.** 1 Read, 1 ToolSearch, ~23 Bash (each running 1–12 curls), **5
WebSearch**, 2 WebFetch, 3 Writes. Ran roughly 35 minutes of wall clock.
**WebSearch budget: 5 of my ~25 self-cap used. I did NOT run out of search** — this sweep was
carried by sitemap enumeration and direct URL probing, exactly as the tooling rule prescribes.

**Sitemaps fetched (the primary method):** markham.ca 200/117 KB · newmarket.ca 200/238 KB ·
aurora.ca 200/190 KB · king.ca 200/439 KB · townofws.ca 200/158 KB (redirects to `/sitemap/`)
· eastgwillimbury.ca 200/44 KB · **georgina.ca 404** (worked round) ·
**centralyorkfire.ca DNS failure** (wrong domain) · cyfs.ca 200 index → 200/5.7 KB.

**Pages loaded and grepped:** ~45, every one of them checked by body content, not status.

**Searches run (all with "Ontario" appended, per the rule), and what they returned:**
1. `"vulnerable persons registry" fire department Ontario York Region municipality` →
   surfaced YRP's regional registry, Vaughan's (already known), Mississauga's and Brampton's
   fire-run registries, and a York Region VPR deck. **No seventh-municipality registry.**
2. `Markham fire "vulnerable persons registry" Ontario` → returned Markham's fire pages and
   YRP's registry; the engine's own summary states there is no Markham-specific registry.
   **Empty for the purpose.**
3. `"King Township" OR "Whitchurch-Stouffville" fire "vulnerable persons registry" Ontario`
   → 211 and Fandom listings, registries in Waterloo / Nova Scotia / BC. **Empty.**
4. `Georgina OR "East Gwillimbury" fire services "vulnerable persons registry" Ontario` →
   surfaced the Georgina/EG joint-fire-services story and Wikipedia's York fire-service list.
   **Empty for the registry.**
5. `Georgina East Gwillimbury joint fire services study public input Ontario 2026` → dated the
   story to **2022** (Municipal Modernization Program, ~$356K provincial funding, public
   sessions June 28–29, survey to end of July, 137 Georgina / 100 EG responses) and to the
   conclusion that **consolidation was NOT recommended**; shared fleet maintenance only. So
   there is no imminent merger that would change the Z1 answer.

**Blocks encountered and how they were handled:**
- `centralyorkfire.ca` — curl exit 6, HTTP 000: **DNS does not resolve.** Not a block; the
  domain is simply not CYFS's. Correct domain (`cyfs.ca`) recovered from newmarket.ca and
  aurora.ca link targets.
- `georgina.ca/sitemap.xml` — 404 with a 38 KB styled body. Verified by body. Worked round via
  the site's own `/sitemap` HTML page; `?page=1`, `sitemap_index.xml` and `/en/sitemap.aspx`
  also probed and all 404.
- `oafc.on.ca` article — WebFetch 404, and **`r.jina.ai` returned a Cloudflare interstitial
  (403, 6,045-byte "Just a moment…" body)**. Did not get round it; routed around the source
  instead by dating the story from search results and the municipalities' own documents.
  ⚠ Logged as a measured costume for the pool: **r.jina.ai does NOT clear Cloudflare managed
  challenge** — it returns 403 with a challenge page, not content.
- `211ontario.ca` — three service pages returned **200 with 1,760-byte bodies**: a JS shell,
  i.e. a non-fetch. Treated as blocked, not as empty. Not needed for the determination.
- **Municipal site-search endpoints are useless as enumeration here and I did not rely on
  them.** Measured: `georgina.ca/search?search_api_fulltext=vulnerable` returned
  *"Showing 1 - 12 of 1038 results"* — the **whole site**, keyword ignored (results are
  rendered client-side). markham.ca, newmarket.ca, king.ca, aurora.ca and townofws.ca all
  returned JS shells or the home page. `eastgwillimbury.ca/en/search.aspx` 404s.
  **A round-number-looking site-search result on these platforms is not a capped search — it
  is no search at all.** Sitemap enumeration is what carries the absences above.
- Markham/King page bodies are 180–440 KB of which ~95% is nav chrome and inline JS; a naive
  text extractor returns navigation only. Built a `<main>`-scoped extractor **and** grepped
  raw HTML in parallel, so a program inside a collapsed accordion could not hide — which is
  how the Markham "Fire Safety for People with Special Needs" accordion was opened and ruled
  out rather than guessed at.

**Verified absences established (with method), restated for the checklist:** vulnerable-persons
/ special-needs registry — absent in Markham, Newmarket, Aurora, King, Whitchurch-Stouffville,
East Gwillimbury, Georgina. File/Vial of Life — absent in all seven. Free strobe or
bed-shaker alarm program for the hard of hearing — absent in all seven. Emergency-management
special-needs registry outside the fire service — absent in all seven.

**Unresolved / for someone else:**
1. **King's "Community Resilience Officer"** — the role exists, the public site shows no
   registry. A phone call (King Fire & Emergency Services via ServiceKing) would settle
   whether anything unpublished exists. Low expected value; recorded so it is not re-hunted.
2. **Georgina Island Fire Department** (Chippewas of Georgina Island First Nation) — a tenth
   fire service inside York Region, outside my seven and not swept by anyone on this axis.
3. Whether **York Regional Police's regional Vulnerable Person Registry** is already carried
   in Layer 1 — it is the actual answer a York family outside Vaughan needs, and this axis
   says nothing at the lower tier replaces it. Not mine to decide; flagged to the parent.
