# W1 — Waterloo verification — batch_2 verdicts

Verifier pass, 2026-08-22. 39 rows. Format per `notes/w1_pool/00_verifier_brief.md`.
Binding: `00_calibration_brief.md`, `notes/w1_structural_addenda.md § WATERLOO`.
No 211-family source used for discovery anywhere in this batch.

---

### W002 Township of Woolwich — "Adult Accessing Recreation" (+ PAL, Jumpstart)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* Township of Woolwich — municipal corporation, its own domain `woolwich.ca`; delivery partner Woolwich Community Services, own domain `woolwichcommunityservices.org` (LOADED 200, address + phone match the Township's). Two independent witnesses, one governmental. PASS.
  2. *URLs:* `https://www.woolwich.ca/explore-play/recreation-programs/assistance-programs/` LOADED 200, raw HTML read (not summary). `https://www.woolwichcommunityservices.org/` LOADED 200. PASS.
  3. *Catchment:* Woolwich Township residents only — page says "for Woolwich residents". Single-tier lower municipality; no per-municipality split needed inside it.
  4. *Population:* **The rec-subsidy stream has NO disability hook** — the finder is right about that. But the **same page publishes PAL**, which is disability-gated in its own words: "Anyone who is more than four years old, and has a disability that restricts them from performing activities, which has lasted longer than six months and cannot be eliminated by the use of a technical aide, such as eyeglasses, is eligible for a PAL card." In-population, ages 4+. PASS on PAL, routing-only on the subsidy.
  5. *Contact:* WCS, 5 Memorial Ave, Elmira, 519-669-5139 — published by the Township and matched on WCS's own site (which also carries 1-800-661-7918 toll-free, **not in the row**). Township 24 Church St. W. Elmira, 519-669-1647. PASS.
  6. *Currency:* Township page live and maintained; WCS site carries "CRAFTSHOW 2026" / "CNOY 2026" dated items. PASS.
- **What moved:** **The finder's `cost` quotes are not on the page.** Row claims: *"10 visit pass for activity of their choice — 10 weeks of one activity per week"* and *"Promise that all information is kept private."* The Township's actual and complete text is: **"A subsided assistance program for adults with a limited income. Financial assistance is available for swimming and fitness programs for Woolwich residents."** There is no 10-visit pass, no "activity of their choice" (it is **swimming and fitness only**), and no privacy promise on this page. Correct the row to the Township's wording and mark the mechanics as held by WCS, unpublished.
  Also added, all missing from the row: PAL requires **two references**, which WCS/Township contact and check before approval; **attendants must be 15+**; an attendant who actually participates pays the fee; PAL is **not accepted at ticketed events run by external operators** in Township facilities; and **PAL reciprocity is published** — "The PAL card is also accepted by our program partners, including the city of Kitchener, Waterloo, Cambridge, Guelph and Thunder Bay." Paper applications at 24 Church St. W. Elmira, Woolwich Memorial Centre (24 Snyder Ave. S, Elmira) and Breslau Community Centre (100 Andover Dr., Breslau). Temporary PAL cards exist for temporary disabilities.
- **Catchment, per municipality:** Woolwich only (Elmira, St. Jacobs, Breslau, Conestogo, Bloomingdale, Maryhill, Floradale, West Montrose, Winterbourne, Heidelberg). PAL usable **outside** Woolwich at the five named partner cities.
- **Dated facts:** none with an expiry. WCS event names carry 2026.

---

### W007 North Dumfries — sidewalk clearing is a universal service; no disability-keyed windrow programme
- **VERDICT:** ABSENCE (with a universal service recorded)
- **Six tests:**
  1. *Entity:* Township of North Dumfries, `northdumfries.ca`, municipal corporation, lower-tier of Region of Waterloo. PASS.
  2. *URLs:* `/living-here/roads-and-parking/snow-removal/` LOADED 200. PASS.
  3. *Catchment:* Township of North Dumfries; the sidewalk statement is scoped to **Ayr** in the Township's own words.
  4. *Population:* n/a — universal.
  5. *Contact:* Public Works 519-632-8800 ext. 136, published on the page. PASS.
  6. *Currency:* live maintained municipal page. PASS.
- **What moved:** the row was an empty shell (no catchment, no hook, no cost). Filled from the source. The Township's own words: **"The Township is responsible for winter maintenance of the entire sidewalk network in Ayr, in accordance with the Ontario Minimum Maintenance Standards for Ontario Highways."** Windrows are addressed only as an unavoidable by-product of plowing — the page does **not** offer windrow removal assistance.
- **ABSENCE, and the grain:** *no disability- or senior-keyed snow-removal assistance programme published by the Township of North Dumfries*, at the grain of the Township's own snow-removal page. **Method:** direct HTTP read of the Township page plus a sweep of the Township site's own roads/parking section; **not** a search-engine miss. This is the brief's "universal service is not an absence" case, and it is recorded correctly here as *both*: an Ayr resident needing sidewalk clearing already has it, free, from the Township. **⚠ North Dumfries residents ARE inside Community Support Connections' published service area** (see W022/W037) — CSC names "Cambridge, Kitchener, North Dumfries, or Waterloo" — so the family route for driveway/walkway help is CSC's fee-for-service Snow Removal at 519-772-8787, not the Township.
- **Dated facts:** none.

---

### W012 `loc_employnext` — carried row's catchment omits every Waterloo municipality, and its contact_url is dead
- **VERDICT:** EDIT `loc_employnext`
- **Six tests:**
  1. *Entity:* EmployNext, Serco Canada, Employment Ontario service system manager. Carried row already corroborated (County of Simcoe news release). PASS.
  2. *URLs:* **`https://employnext.ca/about-us/` — the value carried in the row's `contact_url` — returns HTTP 404.** The live equivalent is `https://kwb.employnext.ca/about-us/`; `https://employnext.ca/` 200s but is now a four-region splash (kp / kwb / nw / ab sub-portals). `https://kwb.employnext.ca/` LOADED 200. **FAIL as carried; fixed by repointing.**
  3. *Catchment:* the KWB portal enumerates verbatim: "Penetanguishene, Midland, Tay, Tiny, Gravenhurst, Severn, Oro-Medonte, Orillia, Ramara, Wasaga Beach, Collingwood, Springwater, Clearview, Essa, Innisfil, East Gwillimbury, Adjala-Tosorontio, New Tecumseth, Bradford West Gwillimbury, Shelburne, Mono, Orangeville, Minto, Wellington North, Erin, Mapleton, Centre Wellington, **Woolwich, Wellesley, Perth East, Wilmot, North Dumfries, Cambridge**, Puslinch, Guelph/Eramosa, Guelph."
  4. *Population:* routing infrastructure, no eligibility prose — correct for the class, as the carried row already says.
  5. *Contact:* 1-888-319-7197 (matches the carried row). Head office 220 Bay Street, Suite 800, Toronto M5J 2W4 — **not carried**, and worth carrying because it tells a family the SSM is not a local counter.
  6. *Currency:* live portal, current four-region structure. PASS.
- **What moved (correction QUOTES BOTH SIDES):**
  - Repo carries `serves_municipalities` = `Orillia|Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|Bradford West Gwillimbury|New Tecumseth|Innisfil|Essa|Adjala-Tosorontio|Oro-Medonte|Ramara|Severn` — **seventeen Simcoe-area municipalities and zero Waterloo ones.**
  - Source publishes **five Waterloo municipalities inside the same catchment**: Woolwich, Wellesley, Wilmot, North Dumfries, Cambridge. The finder's claim is confirmed exactly.
  - **Add** `Woolwich|Wellesley|Wilmot|North Dumfries|Cambridge` (and, if the row is to be honest about its whole footprint, Guelph, Puslinch, Guelph/Eramosa, Erin, Mapleton, Minto, Wellington North, Centre Wellington, Shelburne, Mono, Orangeville, Gravenhurst, East Gwillimbury, Perth East).
  - **Repoint** `contact_url` `https://employnext.ca/about-us/` → `https://kwb.employnext.ca/about-us/`; consider `overview_url` → `https://kwb.employnext.ca/`.
  - **The carried note's Barrie observation now understates the problem.** The catchment is named "Kitchener–Waterloo–Barrie" and its published municipality list contains **none of Kitchener, Waterloo or Barrie** — all three namesake cities are absent, not just Barrie. Say that plainly; a Kitchener or Waterloo jobseeker must still ask.
- **Catchment, per municipality:** in Waterloo Region — Cambridge, North Dumfries, Wellesley, Wilmot, Woolwich **yes** (published); Kitchener and City of Waterloo **not published**, status unknown, ask.
- **Dated facts:** none.
- **Note on the pool row:** W012's `urls` field carries a Kitchener PAL page, which has nothing to do with EmployNext — an ingest field-mismatch defect. The provenance heading is the real content.

---

### W017 Adaptive Sport Fundamentals (City of Cambridge)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* City of Cambridge, municipal, `cambridge.ca`. PASS.
  2. *URLs:* `https://www.cambridge.ca/resident-services/equity-accessibility/support-accommodations/` LOADED 200, raw HTML read. The row's CORAL deep link (`anc.ca.apm.activecommunities.com/cambridgeont/...activity_keyword=adaptive%20sport`) is a query-string search, not a stable child page — keep the City page as the parent and treat CORAL as a search route, not a URL fact.
  3. *Catchment:* City of Cambridge (municipal recreation). Not Region-wide. Non-residents are not excluded in the prose but fees/priority are municipal.
  4. *Population:* PASS, and the row's quote is verbatim: **"Classes are modified for all abilities and are open to participants ages 6–12 and 13–20."**
  5. *Contact:* **inclusion@cambridge.ca** for inclusion/adapted programmes, accessibility@cambridge.ca for accessibility, Service Cambridge (519) 623-1340. The row carried none of these.
  6. *Currency:* the page is live and carries the current registration flow; the 2026 municipal election alert banner dates the site. Aquatics schedules on the sibling page run to 31 March 2027. PASS.
- **What moved:**
  1. **A material eligibility gate the row does not carry:** "Participants must be **program ready**, meaning they can follow staff direction, engage safely in a group setting, and **participate in at least 50 percent of program activities** with support if needed." For a family with a severe developmental disability that is the sentence that decides whether this programme is for them, and it was missing.
  2. **The full City sentence about the class** is longer than the row's quote: "This registered adapted program helps participants develop fundamental movement skills—such as running, throwing, catching, and jumping—through structured sports and low-organized games."
  3. **A two-step route the row omits:** you cannot simply register. Step 1 is a **Participant Information Form** creating an *Inclusion Portfolio*, after which the City adds an **inclusion membership to the CORAL account**; only then do you register. Questions to inclusion@cambridge.ca.
  4. **Three sibling adapted/integrated programmes on the same page are not in the row**, and two are stronger disability matches than this one: **Leisure Buddy** (ages 4–21, trained staff support across swimming/sports/arts/fitness), **Sunblast & Imagination Station** (ages 4–12 with exceptionalities, 1:4 ratio, 9 a.m.–3 p.m.), and **Adapted Leisure Swim** (all ages, sensory-friendly, no music, whistles in emergencies only).
  5. **External support workers attend City programmes at no cost**, must be **16+**, and sign a Support Worker Agreement Form — the operational fact a family with an agency worker needs.
  6. ⚠ **The City's own page misprints its contact address as `inclusion@cambrdge.ca`** (missing the `i`) in the registration section, while printing `inclusion@cambridge.ca` correctly elsewhere. Carry the correct spelling.
- **Catchment, per municipality:** Cambridge only. A Kitchener/Waterloo/township family is served by their own municipality's equivalent, not by this.
- **Dated facts:** none with an expiry on this row.

---

### W022 Snow Removal Assistance Program (City of Cambridge)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* City of Cambridge (municipal) + **Community Support Connections** — CSC independently verified: own domain, **CRA charitable registration 129621298 RR0001** published on its own site, office at **61 Woolwich St. N., P.O. Box 29, Breslau, ON N0B 1M0**. Two independent witnesses, one a CRA registration. PASS.
  2. *URLs:* `https://www.cambridge.ca/resident-services/roads-sidewalks/snow-removal-assistance-program/` LOADED 200. CSC `https://communitysupportconnections.org/`, `/contact/`, `/fees/`, `/help-at-home/` all LOADED 200 and read. PASS.
  3. *Catchment:* Cambridge, in the City's own words: "Are a resident of the City of Cambridge". PASS.
  4. *Population:* PASS, verbatim: "Are a person living with a disability that prevents you from removing snow, and have no person living in the same household who is physically able to remove snow"; income "below $40,000 (single) or $50,000 (couple)". **No age gate — a working-age adult with a disability qualifies.** In scope 0–65.
  5. *Contact:* CSC (519) 772-8787, info@cscmow.org — label on the City page is the application route, correct. Service Cambridge (519) 623-1340 is labelled for **programme questions**, not applications. Both labels verified. PASS.
  6. *Currency:* the page states the current-season window in present tense; CSC's site is live and its fee schedule is maintained. PASS.
- **What moved:**
  1. **The service standard is not in the row and is the thing a family actually asks about:** clearing happens **"within 36 hours following the end of a weather event"** and only when accumulation reaches **5+ centimetres**. (Note this differs from Kitchener's 2.5 cm / 24 hours — do not carry one city's trigger on the other's row.)
  2. **The cap is a hard 50 and the season is fixed:** "50 eligible residents between November 1 – April 30"; applications are taken **year-round, first come first served**; acceptance is notified **by November 1**.
  3. **CSC's published service area is narrower than Waterloo Region and this is the addenda's flagged defect, now settled from CSC's own words:** *"If you are outside our service area of **Cambridge, Kitchener, North Dumfries, or Waterloo**, there may be similar services to ours offered in your region."* CSC's **office is in Breslau, which is in Woolwich — a township CSC does not serve.** Any row using CSC's Breslau address as a catchment is wrong.
  4. **The paid alternative belongs on the row:** CSC also sells snow removal through brokered independent contractors at **$22/hour** using the client's equipment, or **$25–$30/hour** with the contractor's own — the route for the 51st applicant and for anyone over the income line.
- **Catchment, per municipality:** City of Cambridge only for the free programme. CSC's fee service: Cambridge, Kitchener, North Dumfries, City of Waterloo — **not** Wellesley, Wilmot or Woolwich.
- **Dated facts:** "November 1 – April 30" is a recurring season, not an expiry — phrase it as *"runs each winter from November 1 to April 30; acceptances are issued by November 1"*, which reads true before and after any given November.
- **Duplicate check:** `grep -i 'Community Support Connections' data/programs.csv data/local_resources.csv` → **0 hits**. CSC is genuinely new; author it **once** as a provider and hang W022, W037 and W190 off it rather than authoring it three times.

---

### W027 AquaBility (City of Cambridge aquatics)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* City of Cambridge. PASS.
  2. *URLs:* `https://www.cambridge.ca/recreation-culture/pools-aquatics/swim-schedules-lessons/` LOADED 200, raw HTML read (the row was right that the description sits in collapsed accordions — the rendered text alone loses it). PASS.
  3. *Catchment:* Cambridge municipal pools — John Dolson Centre, W.G. Johnson Centre, plus outdoor pools.
  4. *Population:* the row's quote is **verbatim and correct**. But see below — the hook is soft and there is a better one on the same page.
  5. *Contact:* Service Cambridge (519) 623-1340; inclusion@cambridge.ca for the adapted stream. Not carried on the row.
  6. *Currency:* **strong** — the page publishes dated schedules for W.G. Johnson **8 September 2026 – 31 March 2027** with AquaBility timetabled, plus March Break swims 14–21 March 2027. PASS.
- **What moved:**
  1. **The row's framing claim is wrong.** It says AquaBility "is the closest thing Cambridge publishes to therapeutic aquatics." On the **same page** Cambridge publishes **Sensory Swim**: "An open swim opportunity for children, youth and adults **with diverse abilities** to participate in a fun, supportive and supervised water environment." That is an explicit disability hook, all ages, and the City's accessibility page names the same thing as **Adapted Leisure Swim** ("sensory-friendly environment features no music and whistles used only in emergencies"). **Sensory Swim / Adapted Leisure Swim is the disability-keyed aquatic offer; AquaBility is an ability-adapted fitness class.** Ship both, and do not let AquaBility stand in for the adapted swim.
  2. **The two City pages use two different names for the same swim** (aquatics page: "Sensory Swim"; accessibility page: "Adapted Leisure Swim"). Carry both names or a family searching one will not find the other.
  3. **Schedule facts now available and not in the row:** Sensory Swim runs at W.G. Johnson — Sat/Sun 9–11 a.m. in the summer schedule, and **Monday and Friday 1–2:30 p.m.** in the 8 Sept 2026 – 31 Mar 2027 schedule. AquaBility runs Tue/Thu 10–10:45 a.m. (John Dolson) and Tue/Wed 9–9:45 a.m. (W.G. Johnson).
  4. **Two dated closures are published and are exactly the kind of fact a family gets caught by:** John Dolson Pool closed for maintenance **8–15 September 2026**; W.G. Johnson Pool closed **14–20 December 2026**.
- **Catchment, per municipality:** Cambridge.
- **Dated facts:** the pool closures above are **future** as of 2026-08-22 — phrase as *"the John Dolson Pool is scheduled to close for maintenance from 8 to 15 September 2026"* and *"the W.G. Johnson Pool is scheduled to close from 14 to 20 December 2026"*, both of which read true before and after the dates.

---

### W032 Every Kid Counts (City of Kitchener)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* City of Kitchener, municipal. PASS.
  2. *URLs:* `/recreation-and-sports/accessibility-and-inclusion/every-kid-counts/` LOADED 200; `/recreation-and-sports/accessibility-and-inclusion/inclusion-support/` LOADED 200, raw HTML read; donation page 200. PASS, parent and child.
  3. *Catchment:* Kitchener — "helps to make camp an option for every child and young person in Kitchener."
  4. *Population:* PASS, verbatim: "Every Kid Counts provides free 1:1 support for children and youth with disabilities at City of Kitchener summer camps."
  5. *Contact:* **519-904-5793 verified with its label** — it is the **Inclusion Services** line: "If you have any questions during the application process, call us at 519-904-5793. Our office hours are Monday to Friday from 8:30 a.m. to 5 p.m." (also the number to *request* support, and to call if plans change). access@kitchener.ca is for paper forms. 519-741-2382 is the **camp registration** line and 519-741-2345 the general city line — three different numbers with three different jobs; the row must not merge them. PASS.
  6. *Currency:* 2025 outcome figures — 139 children and youth, 243 weeks of support, 41 inclusion support workers — are the **most recent published year** as of 2026-08-22. PASS but note the lag.
- **What moved:**
  1. **A hard cap the row does not carry, and it changes the answer for a family:** "**support staff may be supplied for summer camp for up to two weeks** (contingent on availability)." Free 1:1 camp support is *not* available for the whole summer.
  2. **Two more limits, also missing:** "Requests must be received **at least two weeks in advance** of the program start date," and "**Evening and weekend support are limited in the summer months.**"
  3. **The double-registration trap:** "registering for inclusion support alone does not register your child in camp. You must register for **both** inclusion support **and** camp for the same week." This is the single most likely way a Kitchener family loses a camp place.
  4. **Membership lead time:** the inclusion membership "usually takes between **five and 10 business days**" to approve — so the two-weeks-ahead rule is really more.
  5. The row's route statement ("you access Every Kid Counts by getting an inclusion membership") is **confirmed correct**; there is no separate EKC application.
- **Catchment, per municipality:** City of Kitchener.
- **Dated facts:** "Registration for City of Kitchener summer camps will open on **Tuesday, March 24**, at 8:30 a.m." is published without a year and 24 March is a Tuesday in 2026 — carry it as *"summer-camp registration opens in late March; the City published Tuesday 24 March, 8:30 a.m. for the most recent season — confirm the current year's date"*, never as a bare future date.

---

### W037 Assisted sidewalk and windrow clearing (City of Kitchener)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* City of Kitchener + Community Support Connections (CRA 129621298 RR0001, verified at W022). PASS.
  2. *URLs:* `/living-in-kitchener/leaves-snow-and-garbage/snow-removal/` LOADED 200; CSC `https://communitysupportconnections.org/help-at-home/` LOADED 200 and read — the finder did not fetch it, so this closes that gap. PASS.
  3. *Catchment:* "Must live in Kitchener." PASS.
  4. *Population:* PASS, and the row is right about the structure: "Must be 65 years-old or older. **OR** Have a disability that prevents you from removing snow." The **disability branch is not age-gated** — a working-age adult qualifies. Income: "The total gross household income for all people aged 18 or over living in the same home must not be above $46,000."
  5. *Contact:* "Community Support Connections at **519-772-8787 Ext. 213** or email **info@cscmow.org**" — verified verbatim on the City page, and the **extension 213 is real and is the operational detail**; the bare number reaches CSC's main line. PASS.
  6. *Currency:* the page is live; **its deadline is not.** See below.
- **What moved — and this is the row's load-bearing defect:**
  1. **The published deadline is stale in a way that will mislead.** The City page today still reads: **"Applications are considered for the 2025/2026 winter season until September 8, 2025."** Today is **2026-08-22** — that season is over and the 2026/27 deadline is **not published**. A row that repeats the sentence tells an August-2026 family the door shut a year ago. Required phrasing: *"Kitchener published an application deadline of 8 September 2025 for the 2025/26 season and has not yet posted the 2026/27 date — call Community Support Connections at 519-772-8787 ext. 213 to ask when applications open."* True in both windows.
  2. **The service trigger is confirmed and belongs on the row:** clearing happens "within **24 hours** after a snowfall of more than **2.5 cm** (1 inch)" — materially different from Cambridge's 36 hours / 5 cm.
  3. **The "genuine exception" claim is confirmed:** Kitchener does **not** plow sidewalks generally; property owners must clear their own sidewalk **within 24 hours**, and the City clears only "specific sidewalks, trails, paths and bike lanes." So this programme is a real exception, not a universal service.
  4. **CSC's catchment now settled from CSC's own words** — "Cambridge, Kitchener, North Dumfries, or Waterloo". Kitchener is in. CSC's Breslau address is **not** its catchment.
  5. CSC's Help at Home page confirms the four service lines (Homemaking, Home Maintenance, Snow Removal, Yard Work) and the **$22/hour** contractor rate for the paid alternative.
- **Catchment, per municipality:** City of Kitchener for the free programme.
- **Dated facts:** the September 8, 2025 deadline — phrased above so it reads true in both windows.

---

### W042 Senior Day Program (City of Waterloo)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* City of Waterloo, municipal, `waterloo.ca`. PASS.
  2. *URLs:* `https://www.waterloo.ca/senior-services/join-the-senior-day-program/` LOADED 200. PASS.
  3. *Catchment:* City of Waterloo — a lower-tier municipality inside the Region. The page does not publish a residency exclusion, but this is a City recreation-tier service; do not assert Region-wide.
  4. *Population:* PASS, and the finder's central point is verified verbatim: **"Weekday day program for those 55+ living with chronic illness, physical disability or memory impairment."** **55+, not 65+**, and the gate is a health condition, not age alone, so a 55–65 adult is squarely in this project's population. This is the `/senior-services/` URL trap the brief warns about, caught correctly.
  5. *Contact:* 519-888-6356 labelled programme inquiries; 519-748-2222 labelled Ontario Health atHome referral. Both verified with their labels. PASS.
  6. *Currency:* live fee, live waitlist statement, current "Ontario Health atHome" naming (post-2024 rebrand). PASS.
- **What moved:** the row had **no location and no hours** — the two things a family needs before they can picture attending. Added from the source: **Community Pavilion Senior Centre, 100 Regina Street South, Waterloo**, running **Monday to Friday, 10 a.m. to 3 p.m.** Everything else the finder wrote — the $17/day fee, "Subsidies are available if necessary", "There is a waitlist for this service", the Ontario Health atHome referral gate — reads back **verbatim and correct**.
- **Catchment, per municipality:** City of Waterloo.
- **Dated facts:** none. The waitlist statement is a standing condition, not a dated one — carry it as *"the City states there is a waitlist"*, not as a date.
- **Note:** the finder's own qualification is worth keeping on the row — a 55–64 adult is *eligible* on the published wording but the programme is marketed to seniors and is waitlisted. Say both.

---

### W047 Ontario Works health and other benefits (Region of Waterloo)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* Region of Waterloo, the CMSM. Governmental. PASS.
  2. *URLs:* the row's URL is **elided in the register** (`…/employment-and-financial-supports/ontario-works/after-applying-for-ontario-works/`). Resolved and loaded: `https://www.regionofwaterloo.ca/programs-and-services/employment-and-financial-supports/ontario-works/after-applying-for-ontario-works/` — **HTTP 200**. The `/en/…​.aspx` legacy forms of these Region paths **404**; only the `/programs-and-services/` form resolves. Carry the full path. PASS after resolution.
  3. *Catchment:* Region of Waterloo, all seven municipalities (CMSM function).
  4. *Population:* income-gated with real disability content — the list names **mobility or hearing aids**, **diabetic, surgical supplies and dressings**, **travel to medical appointments**, **drugs and medical supplies**. In scope.
  5. *Contact:* verified on-page: **1-888-999-6130** labelled *MyBenefits technical help*, 8:30 a.m.–5 p.m. Mon–Fri; **519-575-4400** Region HQ. ⚠ **The row's "Intake 519-883-2100 option 1" is NOT on this page** — it is published on the Region's own utility-bill-help page, where it is verified (see W052). Corroborated, but do not cite it to this URL.
  6. *Currency:* the page carries a **May 2025** rule change described as new — dated first-party evidence of maintenance. PASS.
- **What moved:**
  1. **The finder was RIGHT and I nearly corrected it wrongly.** The row says the online-banking payee is "**Waterloo Region Social Services**". The page also says cheques are "payable to the **Region of Waterloo**". **Both are true and they are different instruments** — online banking payee = *Waterloo Region Social Services*, cheque payee = *Region of Waterloo*, SAMS ID# as the account number either way. Carrying only one would send a repayment to the wrong place.
  2. **The repayment rate is not on the row and it is the number people ask about:** "Each month that you receive assistance, **five to ten percent of your benefits will be deducted** until the extra amount is paid back in full."
  3. **The mailing address is missing:** Region of Waterloo, Corporate Finance – Ontario Works Finance, 150 Frederick St., 4th Floor, Kitchener, ON N2G 4J3.
  4. **The May-2025 rule needs date-safe phrasing.** Not "changed in May 2025" but: *"for files closed at any time after May 2025, unpaid overpayments transfer to the Ministry of Children, Community and Social Services for collection one month after file closure; before that month is up you can still pay the local office."* True in both windows.
  5. **A whole sibling benefit sits on the same page and is not in the row:** **LEAP (Learning, Earning and Parenting)** — "A program for parents under 26 years of age receiving Ontario Works", supporting completion of a high-school diploma.
  6. The row's headline caveat is confirmed: **the Region publishes the benefit list and publishes no amounts and no schedule anywhere.** Say that on the row rather than leaving a family to assume amounts exist.
- **Catchment, per municipality:** region-wide. In-person repayment is only at **three Community Services Welcome Spaces** (Cambridge, Kitchener, Waterloo — see W052) — none in North Dumfries, Wellesley, Wilmot or Woolwich, which is an access fact for township families.
- **Dated facts:** the May 2025 overpayment rule, phrased above.

---

### W052 Waterloo Region Energy Assistance Program (WREAP)
- **VERDICT:** SHIP-WITH-CORRECTION (ship as **routing**, not as a disability benefit)
- **Six tests:**
  1. *Entity:* Region of Waterloo (Ontario Works) with Enova Power Corp. and GrandBridge Energy. Governmental + two utilities. PASS.
  2. *URLs:* `https://www.regionofwaterloo.ca/programs-and-services/employment-and-financial-supports/financial-support-for-renters-and-homeowners/utility-bill-help/` **HTTP 200**. The legacy `/en/living-here/utility-bill-help.aspx` **301-redirects** here — carry the destination, not the redirect. PASS.
  3. *Catchment:* Region of Waterloo. **But the drop-in route is not region-wide:** Welcome Spaces exist in **Cambridge, Kitchener and Waterloo** only.
  4. *Population:* **the finder's honest call is confirmed — WREAP itself has no disability test; it is purely income-banded.** It ships as routing knowledge under the disability-relevance rule. The **disability hook on the page is a different programme**: "Speak to your **Ontario Works or Ontario Disability Support Program caseworker** to apply for the Ontario Electricity Support Program." That sentence, not WREAP, is why this page belongs in Layer 1.
  5. *Contact:* **519-883-2100 option 1** verified on-page as the Region's application line. PASS — and this is where the W047 number is actually sourced.
  6. *Currency:* live maintained Region page carrying current utility names (Enova Power Corp. is the post-merger Kitchener-Wilmot/Waterloo North entity). PASS.
- **What moved:**
  1. **The income bands in the row are incomplete as quoted.** Verified full ladder: "Less than **$38,000**; **$38,001 to $54,000** if two or more people live in the household; **$54,001 to $65,000** if three or more; **$65,001 to $71,000** if five or more." Note the **gap at four people** — the bands as published jump from "three or more" to "five or more"; do not silently smooth it.
  2. **The precondition is a hard gate and belongs in the first sentence:** "Before applying for WREAP, you will need to **talk to your utility provider about a payment plan** for your bill." A family that calls without doing this is turned around.
  3. **A municipality-specific fork the row has but must not lose:** gas/heating LEAP is 1-855-487-5327 for Union/Enbridge customers, **but "If you are a Kitchener Utilities customer, please call 519-883-2100."** Kitchener Utilities customers are routed to the Region, not the utility.
  4. **The no-ID fallback** — a family with neither a health card nor a SIN is routed to **Healthcaring KW Outreach Services** (`healthcaringkw.org/outreach-services`). That is the row's most useful sentence for the hardest-hit family and it is a separate provider worth carrying.
  5. Five utilities are named on the page: Union Gas, Enbridge Gas, Enova Power Corp., GrandBridge Energy, Kitchener Utilities.
- **Catchment, per municipality:** eligibility region-wide; **in-person access Cambridge / Kitchener / Waterloo only.**
- **Dated facts:** none.

---

### W057 Special Needs Resourcing Collaborative of Waterloo Region (SNR Collaborative / SNRC)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* a named partnership of two verifiable charities — **"Together, KidsAbility and KW Habilitation make up the SNR Collaborative."** KW Habilitation independently confirmed at `kwhab.ca` (99 Ottawa Street South, Kitchener, N2G 3S8, 519-744-6307, © 2026). Funder stated: "Funding for the SNR Collaborative is provided by the **Region of Waterloo and the Province of Ontario**." Governmental funder + two agency domains. PASS.
  2. *URLs:* `/`, `/about/`, `/supports-available/`, `/referrals/` all **200**. ⚠ **`https://snrcwaterlooregion.ca/contact/` returns a bare `403 - Forbidden` to a plain `curl`** and loads normally through a browser-class fetch. **This is the addenda's byte-identical CDN-403 pattern hitting a disability-services site.** An absence resting on that fetch would have been false. PASS after re-fetch.
  3. *Catchment:* **CORRECTED — see below.**
  4. *Population:* **CORRECTED — see below. The gate is not geography, it is the setting.**
  5. *Contact:* SNAP **519-514-7627** and **snap@kwhab.ca** — verified on the contact page and corroborated in the Region's Parent Guide PDF as "**519-514-SNAP**" (the same number spelled). Also: KidsAbility SPOT team `spotservices@kidsability.ca`; KW Hab early learning `earlylearning@kwhab.ca`. PASS.
  6. *Currency:* site footer "© 2026"; the Region's 2026-current Parent Guide names SNAP with the same number and email. PASS.
- **What moved — two corrections, and the second one changes who this row is for:**
  1. **Catchment (both sides quoted).** The pool row's `catchment` field reads "**Cambridge, Kitchener, Waterloo, North Dumfries, …**". The site's own words, repeated identically on three pages, are: "**The SNR Collaborative provides support to Licensed Child Care Programs across Waterloo Region for children up to 12 years of age.**" **The municipality list is not published anywhere on the site.** Record the catchment as *Waterloo Region* at the region grain and drop the enumerated list, which is inference dressed as a quote.
  2. **⚠ The service is not accessed by a family; it is accessed by a licensed child-care programme.** Every published sentence scopes it to "Licensed Child Care Programs", and the mandate reads "To work as partners **to support licensed early learning and child care programs** in meeting the diverse needs of children and families in Waterloo Region." **A child not enrolled in licensed child care has no door here** — and a child in a **school-board-operated** before/after programme is *explicitly excluded* (see W062). The row must say so, or it sends families to a number that cannot serve them.
  3. **Ages: "up to 12 years of age"** is the published figure — the row's "0–12" is right; the row's finer sub-bands (KW Hab Tiers 1–3 for 0–4) are not on these four pages and should be attributed to the KW Hab arm page, not to SNRC.
  4. **Fee:** the row says none is published. Confirmed — **no fee is published on any of the four pages loaded**, so carry it as *"no fee is published"*, not as *"free"*.
  5. Structure verified: **SPOT therapists sit at KidsAbility; Resource Consultants sit at KW Habilitation's Early Learning, Child Care and Family Resources (ELCCFR)**, "designed to support licensed early learning and child care programs in meeting the needs of all children from 0-12 years of age, regardless of their abilities."
- **Catchment, per municipality:** Waterloo Region as published; **no per-municipality statement exists**, so make no per-municipality claim.
- **Dated facts:** none.

---

### W062 SNAP's published exclusion — school-board-operated programmes (PDF-only fact)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* Region of Waterloo Children's Services, publisher of the Parent Guide. Governmental. PASS.
  2. *URLs:* PDF re-downloaded **first-hand — HTTP 200, 580,816 bytes, text extracted** and the passage read directly, not taken on the finder's word. PASS.
  3. *Catchment:* Waterloo Region (the Guide's own scope).
  4. *Population:* children **0–12** with developmental concerns in licensed child care. In scope.
  5. *Contact:* verified in the PDF — SNAP **519-514-SNAP**, snap@kwhab.ca. PASS.
  6. *Currency:* the Guide is the Region's current parent-facing publication, linked from the live Region page. PASS.
- **What moved:**
  1. **The exclusion reads back verbatim and the finder quoted it correctly** — this one is confirmed, not corrected: "SNAP is a single point of access for referrals to services and supports for children **0-12 years of age** who are attending or planning to attend licensed child care program or Before or After School Program within Waterloo Region (**except School Board operated programs**)."
  2. **The correction is on the other side of the exclusion — the row gives only ONE of the two board routes.** The row names WCDSB (extended.day@wcdsb.ca, 519-578-3660). The same PDF page also publishes the **WRDSB** route, and WRDSB is the larger board: "**Email: care@wrdsb.ca · Phone: Extended Day Information Line at 519-570-0003 ext. 4704.**" A row that offers only the Catholic board's number leaves most excluded families with nowhere to go.
  3. **A third route on the same page, also missing:** complaints about licensed care go to the Ministry of Education at **1-877-510-5333** / childcare_ontario@ontario.ca (unlicensed: 1-844-516-6263 / UCCV@Ontario.ca), or to **Region of Waterloo Children's Services, 519-575-4400**.
  4. The row is right that this exclusion appears **only in the PDF** — it is on none of the four SNRC web pages I loaded (W057). This is the strongest single reason to carry the row.
- **Catchment, per municipality:** Waterloo Region. The exclusion bites wherever a WRDSB or WCDSB extended-day programme operates, i.e. everywhere in the Region.
- **Dated facts:** none.
- **Accessibility note worth carrying:** the Guide is also published in Arabic, French, Hindi, Ojibwe, Rohingya, Spanish, Ukrainian and Urdu.

---

### W067 Anishnabeg Outreach — Indigenous-led EarlyON Child and Family Centre
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* **now corroborated on three independent backends**, where the finder had first-party only. (a) `aocan.org`, the organisation's own site; (b) **CRA-registered charity, legal name "ANISHNABEG OUTREACH EMPLOYMENT AND TRAINING INC."**, listed on CanadaHelps and Charitable Impact; (c) a **healthline-family** record, `wwhealthline.ca/displayService.aspx?id=213400`. PASS.
  2. *URLs:* `https://aocan.org/about-family-centre.html` LOADED 200. PASS.
  3. *Catchment:* Waterloo Region; the physical centre is in **Kitchener**. It is described as the Region's **first Indigenous EarlyON**.
  4. *Population:* ⚠ **the ages in the row need correcting — this is birth to six, not 0–12.** "all children aged birth to six years of age, and their families", focused on **First Nations, Métis and Inuit** families. **The disability hook is weak and must be stated as weak**: the only disability-adjacent content is parent education on "supporting a child with ADHD or FAS". This ships as an **Indigenous-specific EarlyON door and routing knowledge**, not as a disability programme.
  5. *Contact:* **236 Woodhaven Road, Kitchener, ON**, **519-208-5333**, **earlyon@aocan.org**; Mon–Thu 9 a.m.–4 p.m., **Fri 9 a.m.–noon**. PASS.
  6. *Currency:* "Open Since September 16, 2019"; named current staff (Supervisor John Small; Indigenous Program Consultant Jessica; EarlyON Facilitators Kyla and Aaron). PASS.
- **What moved:** ages corrected 0–12 → **birth to six**; hours added, including the **short Friday**, which is exactly the fact that wastes a family's afternoon; the finder's self-declared gap ("did not corroborate independently") **closed** with a CRA charity registration and a healthline record.
- **⚠ Corroboration audit:** the healthline record surfaces at **two hostnames — `wwhealthline.ca` and `lignesanteww.ca` — carrying the identical record id `213400`.** Those are the English and French skins of **one** backend. Counted as **one witness, not two.**
- **Catchment, per municipality:** centre located in Kitchener; no municipal exclusion published; service is defined by **community (FNMI), not by municipality**.
- **Dated facts:** opened 16 September 2019 — a past-tense origin date, safe as written.

---

### W072 Infant and Child Development Program (ICDP) — Waterloo Region, sponsored by KW Habilitation
- **VERDICT:** SHIP (right as written — see the note below, which is why this one is unusual)
- **Six tests:**
  1. *Entity:* three independent witnesses, one of them a recognised federation: **OAICD** (Ontario Association for Infant and Child Development) member directory record; **KW Habilitation's own site**; and **ontario.ca's** ICDP programme page. PASS.
  2. *URLs:* `https://www.oaicd.ca/memberdirectory/infantandchilddevelopmentprogramwaterloo` **200** and re-read field by field; `https://kwhab.ca/early-learning/` **200** and re-read. Parent and child both live. PASS. ⚠ The finder's own warning stands and is worth keeping on the row: `oaicd.ca/wp-content/uploads/2017/06/OAICD-Directory-2022-…pdf` **serves HTML, not a PDF** — do not cite it as a document.
  3. *Catchment:* the register's own fields, verbatim — **Area: "Waterloo Region"**; **Includes: "Ayr, Baden, Branchton, Breslau, Cambridge, Elmira, Heidelberg, Kitchener, Linwood, New Dundee, New Hamburg, St. Agatha, St. Clements, St. Jacobs, Waterloo, Wellesley."** Sixteen named communities spanning all four townships plus the three cities. The finder's decision to treat *Area* as operative and *Includes* as illustrative is the right reading and I am ratifying it.
  4. *Population:* PASS. From ontario.ca: "The program serves children from **birth to school entry** who have a **developmental disability and/or risk of developmental delay**", and "**a medical diagnosis is not required, you do not need a referral from your doctor**."
  5. *Contact:* **99 Ottawa Street South, Kitchener, ON N2G 3S8**; **519-964-2227 ext 101**; **icdp@kwhab.ca**; staff Kristy Heimpel (Manager) and Karen Marche (Supervisor). Every field read back identically from the register. PASS.
  6. *Currency:* KW Habilitation's site carries **© 2026** and describes the Infant and Child Development Program in present tense — "We support children from birth to school entry who have an established developmental delay or are identified as a risk of delay… within the comfort of their homes." Federation register plus a dated first-party page. PASS.
- **What moved:** **nothing.** I checked every field against the source and this row is **right as written** — the sponsoring agency, the address, the extension, the email, the Area line, the sixteen-community Includes list, the free/home-based/no-diagnosis characterisation and the ICDP-is-not-Preschool-Speech-and-Language distinction all read back exactly. Saying so plainly, per the calibration brief: **a clean row is a real result.** The one thing I would add to the row rather than change: KW Hab's own page confirms the home-based model in its own words, which gives the claim a second first-party witness.
- **Catchment, per municipality:** Cambridge, Kitchener, City of Waterloo, North Dumfries (Ayr, Branchton), Wellesley (Wellesley, St. Clements, Linwood, Heidelberg), Wilmot (New Hamburg, Baden, New Dundee, St. Agatha), Woolwich (Elmira, St. Jacobs, Breslau) — **all seven municipalities named or covered**. Because it is delivered **in the home**, this is the rare row where the township family is served without travelling.
- **Dated facts:** none.
- **⚠ Home-care rule check:** this row asserts no home-care region for Wellesley or Wilmot and must not be made to. ICDP catchment is the agency's own, not an HCCSS boundary.

---

### W077 Discretionary Benefits (Ontario Works **and ODSP**) — Region of Waterloo
- **VERDICT:** SHIP-WITH-CORRECTION (as an enrichment/interaction row, not a new programme row)
- **Six tests:**
  1. *Entity:* Region of Waterloo, Community Services. Governmental. PASS.
  2. *URLs:* the primary evidence is a council record, and **I loaded it first-hand rather than trusting the finder**: Strategic Planning and Budget Committee post-minutes, 11 December 2024, `pub-regionofwaterloo.escribemeetings.com/Meeting.aspx?Id=e033222d-6b22-4d70-a17f-bb31736b4d1a&Agenda=PostMinutes&lang=English`. ⚠ **That host 403s a plain fetch and returns 200 to a browser-class request** — another instance of the addenda's CDN-403 pattern, this time on a *government* portal. PASS after re-fetch. ⚠ The Region's own budget-options PDF (`…/Budget/Options-to-achieve-Councils-2025-Budget-Guideline---01-19.pdf`), which is where the finder's caseload prose comes from, now returns **HTTP 404**; the same content is live on eSCRIBE as DocumentId 10660 (see W152).
  3. *Catchment:* Region of Waterloo, all seven municipalities.
  4. *Population:* PASS, and this is the row's value — the Region's own budget option is titled "**Discretionary Benefit (OW/ODSP)**", i.e. **the Region states the benefit reaches ODSP recipients, not only OW recipients.** That is the fact a family on ODSP needs and it is not on the Region's public-facing pages.
  5. *Contact:* none published for this benefit specifically; the route is the OW caseworker / 519-883-2100 option 1 (verified at W052).
  6. *Currency:* the 2024-12-11 vote, plus the benefit still being described as a live budget line at the 2025-11-18 committee. PASS.
- **What moved:**
  1. **The vote reads back verbatim and exactly as the finder wrote it** — I quote the minutes directly: "Moved by N. Salonen, Seconded by C. James — That the 2025 operating budget be amended to **Decrease Discretionary Benefit (OW/ODSP) by 30%, resulting in a reduction of $300,000. Opposed (14) … Defeated (0 to 14).**" **Unanimously protected.** Confirmed, not corrected.
  2. **The ~$1M envelope must NOT ship.** The finder flagged it himself as arithmetic on a council document, and I agree: 30% ≈ $300,000 implies ≈$1M only if the saving is gross and full-year, and neither is stated. **Carry the $300,000/30% option and the vote; do not carry a derived total.**
  3. **The "approximately 17,500 people on OW" figure IS verified** — I found it after the 404 above, in **Appendix A of the same budget package** (`FileStream.ashx?DocumentId=10660`, 5 pages, HTTP 200), which reads verbatim: "Discretionary benefits provides for the purchase of items necessary for daily living for low-income residents on OW and ODSP. **Currently, there are approximately 17,500 people on OW.**" Ship it, dated to the 2025 budget package. (The `regionofwaterloo.ca/.../Budget/Options-to-achieve-…pdf` copy is what 404s; the eSCRIBE copy is live — see W152 for the general rule.)
  4. **Duplicate check:** `grep -i 'discretionary benefit'` across `data/programs.csv` and `data/local_resources.csv` returns **Toronto, Peel, Simcoe and York rows only — no Waterloo row exists.** So this is genuinely new for Waterloo, and it should be authored as the *Waterloo* sibling of `prog_simcoe_discretionary_benefits`, matching that row's shape.
  5. **Three sibling facts verified in the same minutes and worth folding in rather than losing**, all first-hand: the **Counselling Collaborative** 30% cut ($150,569) — "Opposed (14) … Defeated (0 to 14)"; **Children and Youth Dental Services** ($197,490) — "Opposed (15)"; and the **Affordable Transit Program** amendment — "that the ratio for the GRT pass be altered to reflect that the affordable transit program pass remain the same rate for 2025 … **Carried (10 to 3)**."
- **Catchment, per municipality:** region-wide.
- **Dated facts:** the vote is a completed past event — phrase as *"Regional Council's budget committee rejected a proposed 30% cut to discretionary benefits on 11 December 2024, by 0 to 14"*, which is true in every window. Do **not** phrase it as "discretionary benefits are protected", which is a claim about the future.

---

### W082 Golf Fore Life — Doon Valley Golf Course (City of Kitchener)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* City of Kitchener, municipal golf course. PASS.
  2. *URLs:* `https://www.kitchener.ca/news/posts/golf-fore-life-program-supports-individuals-living-with-dementia/` LOADED 200, dated on the page. PASS. ⚠ The row's second reference, `Kitchener.ca/GolfForeLife`, was never probed by the finder and is a vanity path, not a verified child URL — do not type it into a row until it resolves.
  3. *Catchment:* Kitchener (Doon Valley Golf Course). No residency restriction is published; registration is through ActiveNet, which serves non-residents at non-resident rates.
  4. *Population:* the disability hook reads back **verbatim** — "Golf Fore Life offers individuals living with dementia the opportunity to enjoy the game of golf in a welcoming, social, and supportive environment… Each participant is paired with a trained volunteer caddie who provides one-to-one support throughout the round." ⚠ **No age floor or ceiling is published**, so the finder's own flag stands: this is a dementia programme, and dementia skews above our 0–65 bound. It is in scope for a **young-onset** participant and should be cross-referenced to YODA (W117), which *is* explicitly under-65.
  5. *Contact:* **519-783-8615 is labelled for volunteer caddie enquiries, not for participant registration** — read the label. Participants register on ActiveNet. PASS with that caveat, which the row must carry.
  6. *Currency:* post dated **20 May 2026**, and it says the programme is "returning… this summer", i.e. at least its second season. PASS.
- **What moved:** the row had **no schedule at all**. Verified and added: **Tuesdays and Thursdays, 9–11:30 a.m., starting 23 and 25 June, running 9–10 weeks**, on the **Classic 9-hole course** at Doon Valley. **Cost is genuinely not published** — the finder was right not to assert that Leisure Access applies, and I could not find a fee either; carry it as *"no fee is published; ask when you register."*
- **Catchment, per municipality:** Kitchener.
- **Dated facts — this row needs careful phrasing and the register's version would go stale in weeks.** Registration codes **214706 and 214707** and the 23/25 June start are **2026-season** values; a 9–10 week season from late June ends in late August, i.e. **the 2026 season is ending as this verdict is written (2026-08-22)**. Required phrasing: *"Golf Fore Life runs each summer at Doon Valley Golf Course, Tuesdays and Thursdays 9–11:30 a.m. for 9–10 weeks from late June. For the 2026 season the City published ActiveNet codes 214706 and 214707 and a 23 June start; check ActiveNet for the current season's codes."* True before, during and after the season. **Never carry the bare codes as if they were permanent.**

---

### W087 Woolwich Community Health Centre — System Navigation
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* WCHC, a funded Community Health Centre, own domain `wchc.on.ca`. The pool already holds the org (id 208343). PASS.
  2. *URLs:* `https://wchc.on.ca/community-programs/system-navigation/` LOADED 200. PASS.
  3. *Catchment:* **verified verbatim and it is the row's most valuable field** — "System navigation is available to **anyone** living within the **Townships of Woolwich, Wellesley, and Wilmot**." Three townships, named. PASS.
  4. *Population:* ⚠ **there is no disability statement, and the finder is right that this IS the finding.** It is a **universal** service for the three western townships. Under the brief's own rule — "a universal service is not an absence… 'no programme keyed to disability' and 'no help available' are different findings" — this ships as the **navigation door** for the three townships CSC does not serve (compare W022/W037: CSC covers Cambridge, Kitchener, North Dumfries and Waterloo only). **These two rows together answer the whole Region.**
  5. *Contact:* "please call **519-664-3794 ext. 237**", published on the page and correctly extension-qualified. PASS.
  6. *Currency:* sitemap `lastmod` **2026-04-13** on the system-navigation page. PASS.
- **What moved:** the row states **"cost: free (no fee mentioned; CHC services are not billed)"**. **No cost statement of any kind appears on the page.** "No fee mentioned" is not the same claim as "free", and the parenthetical is the finder's general knowledge about CHCs, not this source. Correct to **"no fee is published"** — the true statement — and let the general CHC fact live where it can be sourced.
- **Catchment, per municipality:** Woolwich ✔ · Wellesley ✔ · Wilmot ✔. **Not** Kitchener, Waterloo, Cambridge or North Dumfries.
- **⚠ Home-care rule check:** this row touches Wellesley and Wilmot and **correctly asserts no home-care region for either.** It must stay that way. If a family from Wellesley or Wilmot asks the navigator about home care, the answer is the **route** — the province's postal router with their own postal code — because the boundary cuts inside the N3A FSA (N3A 1G1 → Waterloo Wellington, N3A 4G4 → South West).
- **Dated facts:** none.

---

### W092 Camino Wellbeing + Mental Health — FASD Diagnostic Clinic and FASD Classroom
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* Camino Wellbeing + Mental Health, own domain, seven published offices. **The rename is confirmed, not a dissolution:** `carizon.ca` returns **NXDOMAIN** at the DNS level (I re-ran `host carizon.ca` → "not found: 3(NXDOMAIN)") while the successor is live — exactly the case the brief tells you to check for a live successor before recording a death. PASS.
  2. *URLs:* `caminowellbeing.ca` → 301 → `www.caminowellbeing.ca` 200; `/services/supports-for-fasd` 200; `/about/contact` 200. The row's note that `sitemap.xml` returns an **empty `<sitemapindex/>`** is worth keeping so nobody re-tries it. PASS.
  3. *Catchment:* Waterloo Region. Offices in **Kitchener (four), Waterloo (two), Cambridge (one)** — see below. No township office.
  4. *Population:* PASS on the FASD stream — PLEXUS's own words: "**FASD is a lifelong disability** that affects the brain and body of people who were exposed to alcohol in the womb." Diagnostic clinic **up to age 17**; the classroom takes **new high school students by referral before the school year starts**.
  5. *Contact:* **(519) 743-6333** general, `info@caminowellbeing.ca`, `intake@caminowellbeing.ca`. PASS.
  6. *Currency:* **"2026 Impact Report"** and **"Spring 2026 Newsletter"** on the site. PASS — stronger than the row's "Fall 2026 registration" banner.
- **What moved — and the first item changes where a family actually goes:**
  1. **The FASD clinic is not booked through Camino.** Camino's own page says it runs "**In collaboration with Plexus**" and the register/learn-more link goes to **`plexusfasd.ca`**, a separate network with its own named staff (**Karen Huber and Michelle Hughes, FASD Coordinators**) describing itself as "a network of FASD supports and services in what is now known as **Waterloo Region**." **PLEXUS is the door; Camino is one partner behind it.** The row sends the family to the wrong front counter.
  2. **The row lists two Kitchener offices; there are seven sites.** Verified: 480 Charles St E, Kitchener N2G 4K5 (Mon–Thu 8:30–20:00, Fri 8:30–17:00) · 400 Queen St S, Kitchener N2G 1W7 (same hours) · 645 Westmount Rd E, Kitchener N2E 3S3 (by appointment) · **231 Herbert St, Waterloo N2J 1V1** · **150 Ainslie St N, Cambridge N1R 3P5** · 60 Paulander Dr Unit 1, Kitchener N2M 5A5 · 45F Amos Ave, Waterloo N2L 2W6. A Cambridge family was being told to drive to Kitchener.
  3. **⚠ The no-turn-away quote is NOT on the contact page.** The row attributes an organisation-wide "no one is turned away due to an [inability to pay]" policy to Camino; it does not appear on `/about/contact`, and I could not source it in this pass. **Do not ship that quote until it is located on a Camino page.** Flagged rather than deleted, because it is very likely real and merely on another page.
  4. Neither the clinic page nor the contact page publishes a **fee** for the FASD clinic. Carry "no fee published", not "free".
- **Catchment, per municipality:** Kitchener, Waterloo, Cambridge have offices; the service is region-wide; **no township site**.
- **Dated facts:** none with an expiry.
- **Duplicate check:** `grep -ic Carizon` and `grep -ic Camino` against `data/local_resources.csv` → **0 / 0**. New, and **author it under the Camino name with Carizon as an alias**, or a family holding an old referral letter will not find it.

---

### W097 HopeSpring Cancer Support Centre
- **VERDICT:** REJECT (out of population — record as routing knowledge only, do not author a Layer 1 row)
- **Six tests:**
  1. *Entity:* **PASSES easily** — own domain plus **CRA charitable number 898994 3857 RR 0001** published in its own site footer, and a named Waterloo Region Community Foundation grant. Real, and I am not rejecting it for being unreal.
  2. *URLs:* ⚠ `https://hopespring.ca/` **403s to a normal fetch and returns 200 to a browser-class request** — a third instance of the addenda's CDN-403 pattern in this batch. `hopespring.ca/contact-us/` **404s** (the row's contact route is dead); the footer of the 404 page nonetheless carries the real contact block.
  3. *Catchment:* **much wider than Waterloo Region and the row understates it** — verbatim: "your neighbours in **Waterloo, Wellington, Perth, Grey, Bruce Counties, Saugeen First Nation, Chippewas Anwasah Unceded First Nation, and beyond**."
  4. *Population:* **FAILS.** The published eligibility is "**Free Support for everyone impacted by cancer**" and "**Every Cancer. Every Stage. Everyone.**" There is **no disability eligibility, no disability programme and no disability language anywhere on the site.** A cancer-support charity is a health-condition-specific body, not a disability body. Under the project's disability-relevance rule — income- or condition-based is fine *with a disability hook*, and there is none here — this is **routing knowledge, not a Layer 1 row.** `low` on a required test does not ship.
  5. *Contact:* found despite the dead contact page — **54 Benton St, Kitchener, ON N2G 3H2 · 519-742-HOPE (4673) · volunteer@hopespring.ca**. The row carried only `marketing@hopespring.ca`, which is a communications address, not an intake route — again, read the label.
  6. *Currency:* mixed. Footer reads "**© HopeSpring 2025**"; a homepage banner still says "Register for spring and summer programming coming soon **from May to August**", which is stale on 2026-08-22; a live event banner promotes "Pars 'N Stars". Real but not crisply dated.
- **What moved:** the row is **upgraded on facts and rejected on scope**. Everything factual improved — a charity number, a real street address, the real phone, the true multi-county catchment — and none of it changes the answer to "does this serve our population?", which is no.
- **If REJECT — the evidence, not the impression:** the entire published eligibility surface is cancer, stated three times in the organisation's own words; there is no disability gate, no disability programme, and no developmental-disability content on any page loaded. The catchment also spans five counties and two First Nations, so it is not even a Waterloo-specific body.
- **Kept for the record so nothing is lost:** HopeSpring, 54 Benton St, Kitchener N2G 3H2, 519-742-4673, CRA 898994 3857 RR 0001, free counselling / wigs / camisoles / support groups, self-referral. If a Waterloo caregiver's care-receiver has cancer alongside a disability, this is a good onward referral — as routing knowledge.

---

### W102 WRFN "List of Housing Resources" — the A New Chapter housing document
- **VERDICT:** SHIP-THIN (real, corroborated, and the document itself is unreadable to any automated re-check — the gap is tracked, not hidden)
- **Six tests:**
  1. *Entity:* **Waterloo Region Family Network (WRFN)** — corroborated on a **second, independent backend** that the finder did not have: the **eMentalHealth.ca** register (record 17994), which is neither the 211 family nor the healthline family. It carries WRFN's address, phone, fees, referral rule and service area, and it independently lists "**A New Chapter: Families Moving Forward** (This peer-led group is for parents/caregivers interested in preparing for the future of their youth/adult family member with a **lifelong disability**.)" — the finder's quote, from a different source. PASS.
  2. *URLs:* ⚠ **CORRECTED, and this is the row's most useful change.** The row's URL is `wrfn.info/userContent/documents/source%20-%20housing%20list%20of%20resources%20for%20website%20(updated).pdf`. The **published, indexed URL is `https://wrfn.info/userContent/documents/WRFN%20List%20of%20Housing%20Resources.pdf`** — a cleaner filename, and the one a search engine surfaces with the document's own opening line. **Method, named as the brief requires:** both URLs return **HTTP 403 with a Cloudflare "Just a moment…" body to every shell client** (I tried plain curl, curl with full browser headers including Sec-Fetch-*, and two independent server-side fetchers); the clean URL then **loaded successfully in a real browser**, whose tab title resolved to "**WRFN List of Housing Resources.pdf**". It is live. It is also **absent from the Wayback CDX index** for `wrfn.info/userContent/documents/*`, so there is no archived copy to fall back on.
  3. *Catchment:* Waterloo Regional Municipality — stated by the independent register, matching the document's own framing.
  4. *Population:* PASS, and squarely — "youth/adult with a **lifelong disability**"; WRFN's register listing is topic-tagged under **Developmental, Intellectual Delay and Disabilities**, Autism, FASD, Physical Disabilities, Learning Disorders and Tourette Syndrome.
  5. *Contact:* **65 Hanson Ave, Kitchener, ON N2C 2H6 · 519-886-9150 · info@wrfn.info** (address and phone from the independent register; the row had only the email). **Fees: None. To be seen: clients/families may self refer.** PASS.
  6. *Currency:* the register lists the organisation as current; WRFN's own site is live behind Cloudflare. **The document itself carries no visible date I could read**, which is the honest weak leg.
- **What moved:** the URL corrected to the published filename; the entity corroborated on an independent backend; a street address and phone added; "Fees: None" and "may self refer" added from the register; the Wayback fallback checked and found **absent**, which is worth recording so nobody spends on it again.
- **Why SHIP-THIN and not SHIP:** I verified that the document exists, is published, and is by and for exactly our population — but **I could not read its nine pages in this pass**, so every claim about its *contents* still rests on the finder's browser read. Ship the row as a **pointer to a curated housing list**, with the contents claim attributed, and flag that **this URL cannot be re-verified by any fetch-only freshness check** — a scheduled link-checker will report it dead forever.
- **Duplicate check:** `grep -i 'WRFN' / 'Waterloo Region Family Network'` across both CSVs → **0 / 0**. WRFN is entirely new to the repo, and on this evidence it is a significant miss — it is a region-wide, free, self-referral family network for exactly our population, with seven named programmes.

---

### W107 Talking About Sexuality — EAFWR with SHORE Centre
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* Extend-A-Family Waterloo Region (EAFWR), own domain, delivering "in partnership with **SHORE Centre**" — two named organisations. PASS.
  2. *URLs:* `https://www.eafwr.on.ca/training/talking-sexuality/` LOADED 200. PASS.
  3. *Catchment:* Kitchener base (91 Moore Ave.); **because it is on-demand it is deliverable wherever the requester is** — so the catchment is the requester's, not the venue's. Do not record a municipal catchment for an on-demand workshop.
  4. *Population:* **PASS, and this is one of the clearest disability hooks in the batch** — verbatim: "This 2-hour workshop is geared towards **caregivers/parents/guardians of people with developmental and/or physical disabilities** and Direct Support People, and is open to all community members," and "It is designed for **families who care for and support someone with a disability**, Direct Support People, employees in developmental services, **adults who receive support** and community members." Note it serves **both** the caregiver and the supported adult.
  5. *Contact:* ⚠ **the route is a single named individual** — "This workshop is delivered on-demand. Please reach out to **Cheryl at cheryl.fuller@eafwr.on.ca**". Facilitators: **Cheryl Fuller (she/her), EAFWR** and **Jeneka Johnson (she/her), SHORE Centre**. PASS, with the fragility noted below.
  6. *Currency:* **the weak leg, and the finder flagged it honestly.** The workshop page's `modified` is **2024-04-05**; it is listed on a `/training/` index modified **2026-05-29**. There is no cohort date to anchor because the format is on-demand. **This is exactly the brief's "a carried agency's own live page can itself be the stale source" case.**
- **What moved:**
  1. **The audience sentence is broader than the row's headline** and I am adding the second quote in full — "**adults who receive support**" are named as an audience, so this is not only a caregiver workshop. The row's provenance heading calls it "the CAREGIVER-facing half"; the source says both.
  2. **Cost verified as "Free"** — stated, not inferred. Good.
  3. **⚠ A single-person route is a freshness risk that must be written onto the row.** If Cheryl Fuller leaves EAFWR, this row dies silently and no link check will notice — the URL will keep returning 200. Carry the **organisation** (EAFWR, 91 Moore Ave., Kitchener) as the durable route and the named person as the current contact, not the other way round.
  4. **I did not email to confirm**, which the finder asked a verifier to do. Sending mail on the project's behalf is not mine to do unilaterally — **logged to `notes/phone_ledger.md` as a confirm-before-shipping item** rather than silently shipped as current.
- **Catchment, per municipality:** on-demand — no municipal claim made.
- **Dated facts:** none published. The 2024-04-05 page date is metadata, not a programme date; do not turn it into "runs since 2024".

---

### W112 Monarch House — Waterloo site
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* Monarch House, a national private clinic chain, already in the repo as `loc_monarch_house_oakville`. PASS.
  2. *URLs:* `https://monarchhouse.ca/waterloo/` **200**; the row's warning is confirmed — `https://www.monarchhouse.ca/locations/kitchener/` **404s**, and the live path is `/waterloo/`. **This is precisely the brief's "a domain reached by guessing is never verified by loading it" hazard in reverse, caught correctly.** `monarchhouse.ca/funding-assistance/` **200**. PASS.
  3. *Catchment:* **City of Waterloo** — 630 Weber St N, Suite 204, Waterloo N2V 2N2. ⚠ **Do not record this as "Kitchener–Waterloo".** The directory record's "located in Kitchener–Waterloo" is the directory's regional bucket; the clinic's own address is in the **City of Waterloo**, a distinct lower-tier municipality. **Catchment comes from the record's own service-area fields, never from the label it was reached by.**
  4. *Population:* PASS — Behaviour Therapy, Speech Therapy, Occupational Therapy, Psychotherapy, Group Therapy and **Caregiver-Mediated Early Years Services (Project ImPACT)**. The row lists only "ABA/behaviour, speech-language, OT" — psychotherapy, group therapy and Project ImPACT are missing, and Project ImPACT is the one a parent of a newly diagnosed toddler most wants.
  5. *Contact:* **519-514-5770**, fax 226-646-1287, info@monarchhouse.ca — verified on the clinic's own page, not only in the directory. PASS.
  6. *Currency:* ⚠ **the weak leg is real.** The Waterloo page's only dated content is "has provided quality therapy services to families **since 2018**" and an organisation founded 2009 — **an origin date is not evidence of current operation.** The finder said the currency leg rests on the healthline record, and that remains true. **Per the brief, a provider registry is STRONG for existence and catchment and WEAK for currency**, so this ships with currency marked weak.
- **What moved — the most consequential item is money, and the row has none of it:**
  1. **The repo's own Oakville row already carries the warning this one is missing**, and the two must match. Verified on `monarchhouse.ca/funding-assistance/`: Ontario funding accepted is **"Ontario Autism Program (OAP)", "Special Services at Home"** and **Jordan's Principle** — and **no fee or price list appears on any page**; "funding eligibility will be reviewed during the first intake meeting". There **is** a **free initial consultation** ("Book a Free Consultation"). The Waterloo row must carry the identical clear-eyed framing the Oakville row carries: fee-for-service, no published prices, OAP rarely stretches to an intensive programme, **ask what the gap is at the free consultation.**
  2. **Service list expanded** (psychotherapy, group therapy, Project ImPACT) — see test 4.
  3. **Jordan's Principle added** — it is listed for Ontario and is absent from both the pool row and, for that matter, the carried Oakville row's summary.
  4. **Author as a sibling site, not a duplicate organisation.** `loc_monarch_house_oakville` exists with `parent_org = Monarch House`; the Waterloo row should be `loc_monarch_house_waterloo` under the same parent, so a family does not meet the chain twice with two different descriptions.
- **⚠ Corroboration audit:** the row cites `wwhealthline` records **191188** (org) and leaf **10764**. Record ids of **six digits** mark this as the **healthline** family, genuinely distinct from the 211 family's eight-digit ids — so `monarchhouse.ca` + `wwhealthline` really are **two backends**, not one published twice. Counted as two.
- **Dated facts:** "since 2018" is an origin date — phrase as *"the Waterloo clinic has operated since 2018"*, never as evidence that it is open today.

---

### W117 Young Onset Dementia Association (YODA) — Region of Waterloo
- **VERDICT:** SHIP-WITH-CORRECTION (and this row moved more than any other in the batch)
- **Six tests:**
  1. *Entity:* Region of Waterloo, Community Services — Seniors and Long Term Care, directly operated at Sunnyside. Governmental. PASS.
  2. *URLs:* ⚠ **the row's Region URL is elided and the obvious construction 404s.** `…/seniors-and-long-term-care/young-onset-dementia-association/` → **HTTP 404**. The live page is `https://www.regionofwaterloo.ca/programs-and-services/seniors-and-long-term-care/community-programs-for-older-adults/dementia-programs-and-services/` — YODA is a **section of the Dementia Programs and Services page**, not a page of its own. There is also a **first-party booking record** on the Region's own Caredove instance: `caredove.com/regionofwaterloocommunityservices/service/detail/sid/4604`. PASS after correction.
  3. *Catchment:* Waterloo Region; delivered at **Sunnyside, 247 Franklin Street North, Kitchener**.
  4. *Population:* **PASS and it is the row's whole point** — "When you are diagnosed with dementia **before you are 65**, it is called young onset dementia." Squarely inside the 0–65 bound, and the only under-65 dementia stream found.
  5. *Contact:* **519-893-8494 ext. 6289**, verified on the Region's page. ⚠ **The named email conflicts across sources — see below.**
  6. *Currency:* the Region's page is live and carries the current fee; the Caredove record carries a **live waitlist figure**, which is the strongest currency evidence in this row. PASS.
- **What moved — five corrections, two of which would have misled a family outright:**
  1. **⚠ The row says YODA is self-referral and warns a verifier NOT to merge it with the Ontario Health atHome route. That warning is wrong.** The Region's own Caredove record says applicants should "**contact Ontario Health atHome (519-748-2222)**" **or** call the programme directly. **Both routes are live.** The row's emphatic "Do not merge the two routes" would have had us delete a working door. This is the batch's clearest case of a *correction pointing the opposite way to the truth*.
  2. **⚠ A full eligibility screen is missing from the row, and it is restrictive.** From the Region's own booking record: the person must be "diagnosed **before the age of 65** with a dementia"; be "**in the early stages of memory loss**"; be "**independent with Activities of Daily Living, and able to self manage medications**"; must **not** be **exit-seeking**; must **not** be living in a congregate care setting; and there must be a "**local emergency contact who is able to pick-up… within 45 minutes**." A family whose relative needs personal care or wanders does **not** qualify, and the row as written implies they do.
  3. **⚠ There is a 3–7 month waitlist and the programme is "not accepting referrals from congregate settings."** Neither is on the row. A caregiver told to "call, no referral required" and then handed a half-year wait is exactly the trust failure this project exists to prevent.
  4. **Days conflict between two Region sources and the row matches neither cleanly.** The Region's Dementia Programs page: "**YODA is offered on Tuesdays, Wednesdays and Thursdays, from 11:00 a.m. to 4:00 p.m.**" The Region's Caredove record: "Available 11:00am – 4:00pm, **Tue – Thu**" but its body text reads "**Tuesdays and Thursdays**". The row says "three days a week". **Carry the Region web page's Tue/Wed/Thu and flag the conflict**; do not silently pick one.
  5. **The named staff email is contested.** The row carries `bgalbraith@regionofwaterloo.ca`, sourced from a healthline record. The Region's **own** booking system publishes `jwalker@regionofwaterloo.ca`. **Prefer the Region's first-party system over the directory**, and carry the extension (519-893-8494 ext. 6289) as the durable route — a personal address is the first thing to rot.
  6. **Fee confirmed:** "The cost is **$21.00 per day. Subsidies are available to those who qualify.**" The finder had this right.
  7. **The row's sibling-programme contrast is confirmed and worth keeping**, just not as an exclusivity claim: the Region's general **day and dinner programs** are applied for through **Ontario Health atHome at 519-748-2222**, at the same **$21.00/day**, running Kitchener Mon–Sat 10:00–15:00, Cambridge Mon–Fri 09:30–14:30, Waterloo Mon–Fri 10:00–15:00.
- **Catchment, per municipality:** Waterloo Region; the programme itself runs only in **Kitchener**, so every township and Cambridge family travels to Franklin Street — which, with the 45-minute pick-up rule, is a real constraint for a Wellesley or Wilmot family.
- **Dated facts:** the waitlist is a current condition, not a date — phrase as *"as of August 2026 the Region published a 3–7 month wait and was not accepting referrals from congregate settings; ask for the current wait when you call."*

---

### W122 Kidney Foundation of Canada — Waterloo Wellington and District
- **VERDICT:** REJECT (out of population — keep as routing knowledge, do not author a Layer 1 row)
- **Six tests:**
  1. *Entity:* real — the Kidney Foundation of Canada is a national registered charity, and the district office is carried in a **healthline-family** record (`wwhealthline.ca/displayService.aspx?id=219532`, six-digit id). PASS on existence.
  2. *URLs:* the row types **no first-party URL at all** — its only source is the directory record. That is a fail on test 2 as the row stands: a directory record is not the organisation's own page, and `kidney.ca` was never loaded. **FAIL as written.**
  3. *Catchment:* the record's own Service Area field says "**Waterloo Region and area**". ⚠ **The row's catchment field says "Woolwich (Elmira)" and cites the address 87 Arthur St S, PO Box 421, Elmira.** That is a **PO Box mailing address**, and this is the addenda's own flagged Waterloo defect — *address does not imply catchment* — in its purest form. Correct to the record's Service Area; the Elmira PO box tells a family nothing about where they can be served.
  4. *Population:* **FAILS.** The published eligibility is "**People suffering from decreased kidney function**." There is no disability gate, no developmental-disability content, and the described activity is "research funding, education and support" by a "volunteer-based health charity". Under the project's disability-relevance rule this is a **condition-specific health charity**, not a disability body.
  5. *Contact:* 226-338-6961; toll-free 1-800-387-4474 ext 4966; **leigh-anne.quinn@kidney.ca**. ⚠ A **named individual's** address is the whole contact route — a silent-rot risk, and another reason not to carry this thinly.
  6. *Currency:* directory "last completely updated **June 23, 2026**" — recent, but **per the brief a registry is STRONG for existence and WEAK for currency**, and there is no first-party dated artifact here at all.
- **What moved:** catchment corrected from a **PO-box township** to the record's own "Waterloo Region and area"; the missing first-party URL identified as a gap; and the finder's own honest flag — "'runs a real family service' UNSETTLED" — is upheld rather than papered over. I could not find, in this pass, any Waterloo-local family service this office actually delivers.
- **If REJECT — the evidence, not the impression:** the only eligibility sentence published anywhere for this record is "People suffering from decreased kidney function"; there is no disability eligibility and no first-party page in the row to check one against. Two required tests (2 and 4) fail.
- **Kept as routing knowledge:** Kidney Foundation of Canada, Waterloo Wellington and District — 226-338-6961 / 1-800-387-4474 ext 4966. Useful onward referral if a care-receiver has kidney disease alongside their disability.

---

### W127 Special Olympics Cambridge
- **VERDICT:** SHIP-THIN (real and currently active; the sport/age detail ships, the contact does not)
- **Six tests:**
  1. *Entity:* Special Olympics Ontario, **charity 11906 8435 RR0001**, published on the community's own page; the Cambridge community is a Volunteer Community Council under it. Federation + charity registration. PASS.
  2. *URLs:* `https://cambridge.specialolympicsontario.ca/` **200**, `/programs` **200**, `/about-us` **200**, `/contact-us` **200**; `/sports` **404** (the KW community uses `/sports`, Cambridge uses `/programs` — different templates, so a path guessed from the KW site would have produced a false absence). PASS.
  3. *Catchment:* **Cambridge**, in the community's own words — "Dedicated to enriching the lives of individuals in **Cambridge** with intellectual disabilities through the power of sport." **North Dumfries is not named**, and I am not extending it there; a North Dumfries family should ask.
  4. *Population:* **PASS and strongly** — "providing sport opportunities for individuals with **intellectual disabilities**". Ages published per programme: **Active Start (2–4)** and **FUNdamentals (7–12)**, which are a children's stream the KW community does not publish. Full verified list — Fall/Winter: 10-Pin Bowling, Active Start (2–4), Alpine Skiing, Basketball, Figure Skating, Floor Hockey, FUNdamentals (7–12), Multi-Sport, Powerlifting, Rhythmic Gymnastics, Snowshoeing, Swimming, Track & Field; Spring/Summer: Bocce, Multi-Sport, Soccer, Softball, Track & Field; plus 5-Pin Bowling and Golf in the nav.
  5. *Contact:* **FAILS as published, exactly as the finder warned.** The `/contact-us` page is an **unfilled template** — "Community Coordinator/Chair — **Jane Smith** — community.coordinator@specialolympicsontario.ca" followed by "Volunteer Coordinator / **Name** - Email" repeated for seven roles. `community.coordinator@specialolympicsontario.ca` is a **generic provincial address, not a Cambridge route**. **Do not ship a contact for this row.**
  6. *Currency:* **the finder said "confirm Cambridge is an ACTIVE community before shipping" — I did, and it is.** The community's own pages carry **no date** and the homepage tiles are still the COVID-era set ("practicing social distancing", "Stay Active … from home"). But Special Olympics Ontario's provincial coverage of the **2026 Team Ontario training squad for the Special Olympics Canada Summer Games (Medicine Hat, July 2026)** names **Amiera Black as the Cambridge community coordinator** — a dated 2026 provincial artifact naming a serving Cambridge officer. That is the independent currency the local site could not supply.
- **What moved:** currency upgraded from "weak, confirm before shipping" to **confirmed active in 2026 via the provincial body**; the real coordinator's name surfaced (**Amiera Black**, provincially published) in place of the template's "Jane Smith"; and the contact field is **explicitly withheld** rather than shipped generic.
- **Why SHIP-THIN:** the programme and age detail is solid and genuinely useful — it is the only children's-stream Special Olympics offer found in the Region — but the local site publishes no working local contact, so the row must route through the **provincial** athlete-registration path and say so, rather than printing a placeholder inbox. **Gap tracked: obtain the Cambridge coordinator's direct contact from the provincial office; logged to `notes/phone_ledger.md`.**
- **Catchment, per municipality:** Cambridge named; **North Dumfries not named**; KW is a separate community with its own council.
- **Dated facts:** none on the local site. The 2026 Canada Summer Games reference is a past/ongoing-season fact — do not carry it as this community's schedule.

---

### W132 National Service Dogs (NSD)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* **National Service Dogs, Charitable Registration 898029228 RR0001**, published in its own site footer. Own domain plus CRA registration. PASS.
  2. *URLs:* `https://nsd.on.ca/` **200**; `/contact/` **200**. PASS, parent and child.
  3. *Catchment:* ⚠ **the row's framing needs care.** NSD **places dogs across Canada** but **Team Training happens in Kitchener, Ontario** and the client must travel to it at their own cost — so the operative geography is *"anywhere, but you come here"*, which is the opposite of a local catchment and must be written that way.
  4. *Population:* PASS, and the programme list is the row's biggest gap. **Five programmes verified: Service Dogs for Autism** (autistic children and their families), **Service Dogs for PTSD** (veterans and first responders), **Canine Assisted Intervention (CAI)** (dogs partnered with treatment professionals), **Skilled Companion Dogs** (children with a range of disabilities), and **Very Important Pets (VIP)** (adoption of dogs leaving working life). The **autism** and **skilled companion** streams are squarely our population; the PTSD stream is not.
  5. *Contact:* **(519) 623-4188**, info@nsd.on.ca. **Two sites confirmed first-hand on `/contact/`, and the finder was right that there are two:** the **Cambridge mailing address, 1286 Cedar Creek Rd, Cambridge N1R 5S5**, and the **Kitchener Dog Education Centre, 1440 King St E, Kitchener N2G 2N7**. Note the labels: Cambridge is the *mailing* address; Kitchener is where the *education centre* is — and Team Training is in Kitchener. A family that drives to Cedar Creek Road for training goes to the wrong place.
  6. *Currency:* **strong** — dated 2026 news on the site (a July 2026 CBC Radio feature on facility dog NSD Baker; a May 2026 online-store launch), plus `wp-json` `modified` of 2026-04-21 on the site root. PASS.
- **What moved:**
  1. **⚠ The row's confidence note says "high on everything above, **including the closure**." I found no closure.** `/contact/` and the homepage carry **no statement of any facility closing or opening**, and both sites are published as current. **Whatever "the closure" refers to did not survive into this pool row, and no closure should be shipped on this evidence.** If a closure is real it needs its own dated source; as it stands, shipping one would tell a family a live centre had shut.
  2. **The five-programme list is missing from the row entirely** — see test 4. Without it a family cannot tell whether NSD is for them.
  3. **The money detail the row does carry is good and should be kept exactly as phrased**, because it is the most decision-relevant thing on the row: a Service/Facility Dog partnership is "**valued at $50,000 … but provided at no charge to clients**", with the client responsible for a **$250 equipment fee**, **travel, lodging and food for Team Training week in Kitchener**, and the dog's day-to-day costs; **"NSD retains ownership of all working service and facility dogs"**; Skilled Companion Dogs are "valued at $30,000"; and there is a **$50 application fee** at the detailed-application stage. ⚠ I could not re-source the $250/$50/$30,000 figures on the two pages I loaded — they sit deeper in the site — so **carry them attributed to the NSD programme pages, and re-check the two fees before publishing a dollar figure.**
- **Catchment, per municipality:** headquartered in **Cambridge**, education centre in **Kitchener**; placements nationwide. Not a Waterloo-only service.
- **Dated facts:** the "**eight year partnership**" is a duration, not a date — safe as written.

---

### W137 North Dumfries Community Health Centre — a satellite of Langs
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* **Langs** (Langs Community Health Centre, Cambridge), with the North Dumfries CHC as its satellite. Confirmed first-party at `langs.org/north-dumfries-chc` and corroborated on the **healthline** family (`wwhealthline.ca/displayService.aspx?id=208330`, six-digit id) — two genuinely different backends. PASS.
  2. *URLs:* ⚠ **the row cites only two Township pages and no Langs URL** — it was modelled from the municipality, not from the operator. Loaded and added: `https://www.langs.org/north-dumfries-chc` **200**, plus `langs.org/locations-hours`. **This is exactly the provenance heading's own point ("it is a SATELLITE OF LANGS, and that changes how it should be modelled") and the row did not act on it.**
  3. *Catchment:* **CORRECTED and it crosses the regional boundary.** Langs' own words: "North Dumfries Township including **Ayr, Roseville, Branchton, Clyde, Drumbo, New Dundee and Plattsville**." **Drumbo and Plattsville are in Oxford County, not Waterloo Region**, and **New Dundee is in Wilmot Township, not North Dumfries** — so the "North Dumfries CHC" serves beyond both its name and the Region. A row that records "North Dumfries" as the catchment is wrong in three directions.
  4. *Population:* ⚠ **the row's ages claim is not on the operator's page.** The row says "explicitly all three — children/youth, adults and older adults"; **Langs' own North Dumfries page states no ages and lists no disability-specific programme.** Attribute the ages to whichever Township or directory page produced them, or drop the claim. The CHC ships as **a primary-care and community-health door for a township with few**, which is real and useful — not as a disability programme.
  5. *Contact:* **2958 Greenfield Road, Ayr, ON N0B 1E0 · 519-632-1229 · Monday–Thursday 8:30 a.m.–8:00 p.m., Friday 8:30 a.m.–4:30 p.m.** Hours are new to the row and are the operational fact. The co-location observation is confirmed and worth keeping: it shares a building with the **Ayr Farmers Mutual Community Centre** (formerly the North Dumfries Community Complex).
  6. *Currency:* live first-party page with current hours; "established in **2003**" is an origin date, not currency. PASS on the page, and note the origin date is not evidence of operation.
- **What moved:** operator identified and sourced (Langs, first-party, where the row had only the municipality); **catchment corrected and shown to cross into Oxford County and Wilmot**; hours added; the unsourced ages claim flagged.
- **⚠ Corroboration audit:** the search surface for this body returns `211north.ca/record/**73442342**/` and `211ontario.ca/service/**73442342**/…` — **the identical eight-digit record id on two hostnames. That is ONE backend published twice, not two witnesses.** Counted as one, and neither was used for discovery.
- **Catchment, per municipality:** North Dumfries (Ayr, Roseville, Branchton, Clyde) ✔ · **Wilmot** (New Dundee) ✔ · **Oxford County** (Drumbo, Plattsville) ✔ — outside our area but published, so say so rather than truncating the operator's own list.
- **⚠ Home-care rule check:** New Dundee is in **Wilmot**, and the addenda measures New Dundee into **South West** home care while other Wilmot addresses are Waterloo Wellington. **This row must not assert a home-care region for New Dundee or anywhere else in Wilmot** — the answer is the route: send the family to the province's postal router with their own postal code.

---

### W142 Accessibility services desk — City of Waterloo
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* City of Waterloo, READI team (Reconciliation, Equity, Accessibility, Diversity and Inclusion), with the **Grand River Accessibility Advisory Committee** shared with Kitchener. Municipal. PASS.
  2. *URLs:* `https://www.waterloo.ca/council-and-city-administration/reconciliation-equity-accessibility-diversity-and-inclusion/find-accessibility-services/` **200**. PASS.
  3. *Catchment:* City of Waterloo — a lower-tier municipality inside the Region, **not** the Region and **not** "Waterloo" the region. Worth flagging on the row because this is the batch's most confusable name.
  4. *Population:* PASS — an accessibility desk with named, concrete supports rather than a policy statement.
  5. *Contact:* ⚠ **CORRECTION, and it is the kind that sends mail into a void.** The row carries **`info@waterloo.ca`**. The page publishes **`access@waterloo.ca`**. Correct it. The phone **519-747-8780** is right, and its **label is specific** — it is the number for requesting a document or communication support **in another format**, not a general accessibility line.
  6. *Currency:* **Multi-year Accessibility Plan 2025 to 2030**, plus the Hidden Disability Sunflower programme. PASS.
- **What moved:**
  1. **Email corrected** `info@waterloo.ca` → **`access@waterloo.ca`** (both sides quoted above).
  2. **The concrete inventory was missing and it is the whole value of the row.** Verified: **hearing loops** at City Hall, Community Pavilion, Waterloo Memorial Recreation Complex and RIM Park Manulife Sportsplex (switch the hearing device to the "T"/telecoil setting); **assistive equipment** including elevators, wheelchairs, **water wheelchairs (up to 250 lbs)**, **wheelchair skates**, **adult change tables**, **universal washrooms with ceiling track lifts**, **sensory backpacks** and mobility-scooter charging areas. "Accessible venues, supports on request" is boilerplate; *water wheelchairs and wheelchair skates* is an answer.
  3. **Alternate formats enumerated:** "Braille, large print, audio, closed captioning, ASL interpretation or translation and interpretation support."
  4. **A service standard the row lacks:** barriers are reported through the online **Report an Issue** form, and "if follow-up is needed, **staff will contact you within 1 to 3 business days**."
  5. **The Sunflower route is concrete and free:** "visit any city facility or **Waterloo Public Library** branch and ask customer service for a **free sunflower lanyard or bracelet**" — note the library is a valid pick-up point, which the row omits.
- **Catchment, per municipality:** City of Waterloo only. Kitchener runs its own desk; the two share only the Grand River Accessibility Advisory Committee.
- **Dated facts:** the plan is titled **2025 to 2030** — phrase as *"the City's current multi-year accessibility plan runs 2025 to 2030"*, which reads true throughout its term.

---

### W147 Early Years and Child Care (EYCC) Navigators — YMCA of Three Rivers
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* **YMCA of Three Rivers**, funded by the **Region of Waterloo** — the page states "Early Years and Child Care (EYCC) Navigator roles are funded by the Region of Waterloo", and the operator is identified by its own `ymcathreerivers.org` contact domain. Governmental funder + named operator. PASS.
  2. *URLs:* `https://earlyyearsinfo.ca/waterloo/early-years-and-child-care-eyccn-navigators/` **200**. PASS.
  3. *Catchment:* ⚠ **CORRECTED — it is wider than the row says.** The row records "Waterloo Region". The page's own catchment is **Waterloo Region *and the City of Stratford***. Ship both, or a Stratford family reading our answer is told they are out of area when they are not.
  4. *Population:* ⚠ **soft, and the row overstates it slightly.** Ages are firm — "EYCC Navigators support families with children **under 6 years of age**" — but the disability hook is a single bullet about "connecting with other services", i.e. this is a **child-care navigation** service that will route a disability question onward, not a disability programme. Ship as **routing/navigation**, which is genuinely valuable given SNAP's licensed-child-care-only gate (W057) and its school-board exclusion (W062).
  5. *Contact:* **the row had neither a phone nor an email; both are published.** Added: **519-741-8585 ext. 3008** and **elccnavigator@ymcathreerivers.org**, alongside the online request form and in-person community visits ("We can meet your family in person, in your neighbourhood or at…"). PASS after addition.
  6. *Currency:* free virtual **"OneList 101"** sessions listed for **September 29, October 28 and November 26, 6:30–7:30 p.m.** PASS.
- **What moved:** catchment widened to include **the City of Stratford**; **phone and email added**; the disability hook honestly downgraded from a programme claim to a routing claim; cost confirmed **free**.
- **Catchment, per municipality:** all seven Waterloo Region municipalities **plus the City of Stratford** (Perth County). Because navigators travel to the family, this is one of the few children's services a township family can use without driving to Kitchener.
- **Dated facts:** ⚠ **the OneList 101 dates are published without a year.** Do **not** carry "September 29th" as a bare date. Phrase as *"the YMCA runs free virtual 'OneList 101' sessions through the autumn — most recently listed for 29 September, 28 October and 26 November; check the page for the current year's dates."* True in both windows.

---

### W152 The 2025 budget-cut list that was proposed and voted down
- **VERDICT:** SHIP-WITH-CORRECTION (as a source-and-method row plus a set of dated facts — it is not a programme)
- **Six tests:**
  1. *Entity:* Region of Waterloo, Strategic Planning and Budget Committee. Governmental. PASS.
  2. *URLs:* **all re-loaded first-hand, not taken on trust.** `FileStream.ashx?DocumentId=10660` (**Appendix A: Summary of 2025 Plan and Budget Savings Options**) — **HTTP 200, application/pdf, 215,099 bytes, 5 pages, 11,274 characters extracted**. The meeting record at `Meeting.aspx?Id=e033222d-…&Agenda=PostMinutes` — **200** and read. ⚠ **Both required a browser-class request; the eSCRIBE host returns 403 to a plain fetch and to at least one server-side fetcher.** PASS after re-fetch.
  3. *Catchment:* Region of Waterloo.
  4. *Population:* the list's disability-relevant items are OW/ODSP discretionary benefits, adult and child dental, the Counselling Collaborative and the Affordable Transit Program — all in scope or adjacent.
  5. *Contact:* n/a — this is a document, not a service.
  6. *Currency:* the documents are live and dated to the 2025 budget cycle; the 2025-11-18 committee confirms the discretionary benefit was still a live line a year later. PASS.
- **What moved:**
  1. **Every figure the finder quoted reads back verbatim from Appendix A — I checked five of them and all five matched.** Verbatim: "Decrease Discretionary Benefit (OW/ODSP) by 30% … **Currently, there are approximately 17,500 people on OW** … **$300,000** … 01/01/2025"; "Stop providing Adult Emergency Dental Services … **low income adults (18-65)** … an average of **72 adults are served per year** … **$102,228**"; "Decrease funding by 30% to Counselling Collaborative agencies … **$150,569**", naming Camino Wellbeing and Mental Health, Interfaith Counselling Centre, Porchlight Counselling and Addictions Services, Shalom Counselling Services and "**Woowich** Counselling Centre" — **the typo is genuinely in the source**, and the real name is Woolwich. This is a confirmation, not a correction, and it is worth saying so.
  2. **A number the finder did not carry and that frames the whole list:** Appendix A's own totals are **$5,203,068 gross / $5,203,068 levy / $7,804,406 annualised** across all savings options.
  3. **The row's real contribution is a method note and it should ship as one:** on this eSCRIBE instance a `FileStream.ashx?DocumentId=N` **can return a genuine 404 while the search index still lists that DocumentId** — the finder hit it on 16596 and 263, and I hit the same class of failure on the Region's own `regionofwaterloo.ca/.../Budget/Options-to-achieve-…pdf`, which now **404s while its content is live on eSCRIBE as DocumentId 10660**. **A 404 here means "that copy was purged", not "the document does not exist" — try the Merged Agenda Package.** That belongs in the runbook, not only in a candidate row.
  4. **This row overlaps W077 substantially** — same meeting, same appendix, same discretionary-benefits item. **Fold them: W077 is the discretionary-benefits fact, W152 is the source-and-method.** Do not author the vote twice.
- **Dated facts:** every item is a **completed 2024-12-11 decision about a 2025 budget**. Phrase each as *"on 11 December 2024 the Region's budget committee rejected a proposal to [X], by [vote]"* — never as "[X] is funded", which is a claim about today that the document does not support.

---

### W158 Waterloo Wellington Down Syndrome Society — four bursaries
- **VERDICT:** SHIP-WITH-CORRECTION (and the correction is a hard eligibility gate the row does not mention)
- **Six tests:**
  1. *Entity:* **Charitable Registration 89198-1441-RR0001**, published by the society; named on **both** school boards' SEAC rosters. Own domain plus a charity registration plus two governmental committee rosters. PASS.
  2. *URLs:* `https://www.wwdss.ca/` **200**; `/programs/passport-funding-preparation-bursary-program` **200** and read in full; `/programs/camp-bursary` **200**; `/programs/adult-programming-bursary-program` **200**. ⚠ Keep the finder's tooling note: the site runs **Concrete CMS, not WordPress**, so `wp-json` returns a 22,793-byte **404 HTML page** — that is not evidence of anything, and enumeration must be by parsing the home page's hrefs. PASS.
  3. *Catchment:* Waterloo Region and Wellington (the society's own name); the WRDSB SEAC seat requires its representative to "live in Waterloo Region". Office at 508 Claridge Pl, Waterloo.
  4. *Population:* **PASS and it is exact** — every bursary is gated on **Down syndrome by name**, e.g. "All children/youth with Down syndrome aged 4-21 can apply"; the Passport bursary requires a "**teen who is 16 or 17 years of age this calendar year that still requires a psychological assessment**."
  5. *Contact:* **508 Claridge Pl, Waterloo, ON N2T 2N4 · (519) 896-4488** — ⚠ and the published caveat must ship with the number, verbatim: "**This is a voicemail only phone number.** Please leave a message and someone will get back to you as soon as possible." **Read the label**: a caregiver dialling this expecting a person will not get one.
  6. *Currency:* its representative **Roberta Thompson** files a dated report at WRDSB SEAC monthly through **11 February 2026**; the site sells a "2026 Calendar"; the bursary pages reference "Applications for **2026**". PASS.
- **What moved — the first item would change who can apply:**
  1. **⚠ TWO membership and volunteer preconditions are published and are absent from the row.** Verbatim from the Passport bursary page: "Must be a **member of WWDSS in good standing for a minimum of one calendar year**" and "Must be **willing to volunteer a minimum of 10 hours** to help WWDSS plan and execute our fundraising and social events." **A family that finds this bursary the month they need it is already ineligible — the one-year membership clock is the binding constraint**, and a row that omits it promises money that cannot be reached. This is the single most consequential omission I found in the batch.
  2. **The purpose reads back verbatim and is the row's real value:** the bursary exists to "help offset the high cost of a **psychological assessment that is a requirement for our young adults in order to qualify and receive the Province of Ontario's Passport Funding**." Layer 1 carries no other answer to that cost barrier anywhere.
  3. **Application routes confirmed:** an online form **or** a paper form "to be printed, filled out, scanned and sent back via email, mail, or fax" — the paper route matters for a family without reliable internet.
  4. **The row says all four are "reimbursement-based"; the Passport page does not say so**, and publishes no amount. Carry "**no amount is published**" and attribute the reimbursement mechanic to whichever page states it, or drop it.
- **Catchment, per municipality:** Waterloo Region (all seven) and Wellington County.
- **Dated facts — the row's deadline needs rewriting.** The live page still shows "**Registration Closes November 1 2025**" alongside "Applications for 2026", and the site's own rule is "Applications will open in the **fall** for the following year with a deadline of **November 1st**." Today is 2026-08-22, so the displayed banner is a year stale. Required phrasing: *"WWDSS bursary applications open each autumn for the following year and close on 1 November; the site's most recent posted banner reads 1 November 2025, so confirm the current year's window before relying on it."* True in both windows, and it does not tell an August-2026 family the door is shut.
- **Already carried:** `grep -i "Down Syndrome" data/local_resources.csv` returns **Halton and Simcoe** associations only. **New**, and the four bursaries' eligibility, deadlines and the Passport-assessment purpose appear nowhere in the pool.

---

### W163 Waterloo Wellington Hospice Palliative Care Consultation Services
- **VERDICT:** SHIP-WITH-CORRECTION (ship as a **provider-facing** routing/anti-routing row, never as a family door)
- **Six tests:**
  1. *Entity:* ⚠ **the row names no operator at all, and the record does.** The service sits at **Hospice of Waterloo Region**, 100 Solstice Way, Waterloo N2K 0G3, with the email domain `hospicewaterloo.ca`. That is the second witness the finder said he lacked — the record plus the operator's own domain. PASS after the addition; **the row as written had a one-source existence claim.**
  2. *URLs:* `https://www.wwhealthline.ca/displayService.aspx?id=209418` **200**, re-read. ⚠ **Still no own-site leg** — I did not load a `hospicewaterloo.ca` page for this programme in this pass, and the finder's own note flags that. Weak but not failing, given the operator is now identified.
  3. *Catchment:* ⚠ **CONTRADICTION IN THE SOURCE, and I am flagging it rather than picking.** The record's **Service Area field reads "Kitchener (Bridgeport East)"** — a single neighbourhood — while the service is *named* "Waterloo Wellington" and its address is in **Waterloo**. Per the brief, catchment comes from the record's own Service Area field, not from the name or the URL — but a one-neighbourhood service area on a regionally-named consult team is far more likely a mis-keyed "located in" field. **Do not assert either. Record the conflict and route through the phone.**
  4. *Population:* **PASS in the negative, and that is the row's value.** Verbatim: "Eligibility / Target Population: **Service providers offering end-of-life care**", described as "Education and consultation to service providers offering end-of-life care". **This is not a family service.** The row exists precisely so nobody routes a caregiver into it, and it does that job.
  5. *Contact:* ⚠ **the row's contact field is EMPTY and the record publishes a full one.** Added: **519-743-4114 ext 129** and **hpcinfo@hospicewaterloo.ca**. Note the extension — the bare number is the hospice switchboard, not this team.
  6. *Currency:* "last completely updated on **December 2, 2025**". Per the brief, **a registry is strong for existence and weak for currency**, and with no first-party page this is the only currency evidence there is. Mark currency **weak**.
- **What moved:** operator identified (**Hospice of Waterloo Region**); **phone with extension and email added where the row had none**; the catchment contradiction surfaced; currency downgraded to weak with the reason stated. The "provider-facing, not a family door" finding is **confirmed verbatim** and should stay exactly as the finder wrote it.
- **Catchment, per municipality:** unresolved — see test 3. Do not publish a municipality list for this row.
- **Dated facts:** none. "Fees: Free · Call, no referral required" is a standing rule, not a date.

---

### W168 Community Networks of Specialized Care — Central West Region
- **VERDICT:** EDIT `loc_cwsds_passport` (the finder's own read is right: this is a new fact about a carried row, not a new row)
- **Six tests:**
  1. *Entity:* the CNSC is an MCCSS-funded provincial network of eight accountability agencies; **Central West's is CWSDS**, which the repo already carries. PASS.
  2. *URLs:* `https://www.community-networks.ca/network-regions/` **200** and read; `https://cwsds.ca/` **200**. PASS.
  3. *Catchment:* **verified verbatim** — "**Central West Region covers the districts of Dufferin, Halton, Peel, Waterloo and Wellington. Accountability Agency: Central West Specialized Developmental Services.**" All eight regions and agencies confirmed on the same page (Central East–CLH; Central West–CWSDS; South Eastern–Ongwanada; Eastern–Valor & Solutions; North–Hands The Family Help Network; Southern–Bethesda; South West–Regional Support Associates; Toronto–Surrey Place).
  4. *Population:* "support adults with developmental disabilities with **high support and complex care needs**" — in population, adults. ⚠ But the **justice toolkit is training material for police, corrections, probation, crowns and youth-justice staff**, not a service a family can use. The finder's own scope call — *routing knowledge, not a row* — is correct and I am upholding it.
  5. *Contact:* ⚠ **no Central West contact is published on the CNSC contact page** (it lists three people, at CLH Midland and Valor & Solutions). The Waterloo route is CWSDS: **905-844-7864**, 53 Bond St, Oakville. **Note what that means for a family: the specialized-care door for Waterloo Region answers in Oakville.**
  6. *Currency:* ⚠ **thin, and the finder was right not to dress it up.** The CNSC site's newest artifact is an **Annual Report 2020-21**; the Justice Toolkit "officially launched in **November 2017**" with French versions still "available soon". **The network structure is current** — the region/agency mapping matches MCCSS's live accountability agencies, which I independently confirmed — **but the content is dormant.**
- **What moved — the EDIT, with both sides quoted:**
  - **Repo carries** `loc_cwsds_passport` with `service_system_region` = "**Central West (Peel, Halton, Dufferin, Wellington)**" and `serves_municipalities` = "Mississauga|Brampton|Caledon|Oakville|Burlington|Milton|Halton Hills". **Waterloo appears in neither field.**
  - **Two independent sources say Waterloo is in.** (a) `community-networks.ca/network-regions/`: "Central West Region covers the districts of Dufferin, Halton, Peel, **Waterloo** and Wellington." (b) The **Passport** agency listing at `passportfunding.ca/agencies/dso-central-western-ontario`: Central West Specialized Developmental Services "serves Dufferin, Halton, Peel, **Waterloo**, Wellington", 53 Bond Street, Oakville, Mon–Fri 8:00–16:00. **I checked the second deliberately, because extending a Passport row on the strength of a Community-Networks page would have been exactly the kind of correction that damages a correct row — the Passport source confirms it independently.**
  - **Edit:** add `Waterloo` to `service_system_region`, add Kitchener, Cambridge, Waterloo, North Dumfries, Wellesley, Wilmot, Woolwich to `serves_municipalities`, and add the CNSC role to the notes — **CWSDS is not only the Passport agency for Waterloo, it is the CNSC accountability agency**, which is how a developmental-disability *justice* question is routed here.
  - **A third fact worth adding while the row is open:** **DSO Central West Region is administered by Sunbeam Community and Developmental Services**, which is itself a Waterloo Region agency — so the DSO a Waterloo family deals with is locally administered even though CWSDS sits in Oakville.
  - **Do not author a "Community Networks of Specialized Care" row.** `grep -ic 'Community Network of Specialized Care' data/*.csv` → 0/0, and it should stay 0: it is a system-level network, and its only consumer-facing product is police/crown training material.
- **Route, verbatim and important:** "**All our services are provided based on a referral from Developmental Services Ontario (DSO).**" **A family cannot self-refer.**
- **Catchment, per municipality:** all seven Waterloo Region municipalities, via DSO Central West.

---

### W174 Southwestern Ontario Military Family Resource Centre (SWOMFRC)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* delivered under **Canadian Forces Morale and Welfare Services (CFMWS)** — federal / non-public funds — through a locally governed MFRC with its own board. Federal body plus own `swomfrc.ca` email domain. PASS.
  2. *URLs:* `https://cfmws.ca/southwestern-ontario/military-family-resource-centre` **200** (the catchment sentence is on this page) and `…/contact-us` **200**, both re-loaded. ⚠ Keep the finder's note: the legacy `cafconnection.ca/London.aspx` still resolves and **301s** into `cfmws.ca/southwestern-ontario/` — **store the `cfmws.ca` URL**; the old one works but is not canonical.
  3. *Catchment:* **verified verbatim, and it names Waterloo** — "Our centre's area of responsibility covers Southwestern Ontario from Windsor to Hamilton and the Niagara Region including all of the following counties: Essex, Oxford, Kent, Wellington, Lambton, **Waterloo**, Huron, Brant, Middlesex, Haldimand-Norfolk, Elgin, Hamilton-Wentworth, Perth, Niagara." This is an **out-of-area body serving the area**, correctly flagged as such.
  4. *Population:* ⚠ **honest downgrade needed.** The MFRC itself is **not disability-gated** — the page names "family separation and reunion, crisis and intervention, positive parenting and care giving" and no disability programme. The disability content the row cites (**"Families with Children & Youth with Disabilities"**, the **National Child and Youth Disability Reimbursement Program**, CAF Long Term Disability Insurance, Soldier On / Assistive Equipment Grants) sits at the **CFMWS national level**, not on this centre's page. **Ship the MFRC as the local door and the national disability reimbursement programme as the actual benefit — two things, clearly separated.** As written the row blurs them.
  5. *Contact:* **Main Office – Wolseley Barracks, 701 Oxford Street East, Building 50, London, ON N5Y 4T7 · 519-660-5366 · programs@swomfrc.ca** — verified on the centre's own contact page. **No hours are published.** PASS.
  6. *Currency:* ⚠ **partially corrected.** The finder cites five dated 2026 events including "SWOMFRC Connex: Military Family Hike, **August 22, 2026**" and "SWOMFRC AGM Meeting, **September 21, 2026**". **Those events are not on the MFRC page I loaded** — they sit on the centre's events calendar elsewhere on `cfmws.ca`. The claim is plausible and the site footer carries © 2026 CFMWS, but **attribute the events to the calendar page, not to the MFRC page.** PASS with the citation corrected.
- **What moved:** the disability hook separated from the MFRC and attributed to the national CFMWS programme where it actually lives; the currency evidence re-attributed to the correct page; the canonical URL confirmed over the legacy 301; "no published hours" recorded.
- **Catchment, per municipality:** all seven Waterloo Region municipalities are inside "Waterloo" county as named. **The nearest CAF presence in the Region is the Royal Highland Fusiliers of Canada, an Army Reserve unit with armouries in Cambridge and Kitchener** — the population this catchment exists to cover. Service is delivered **from London**, so a Waterloo family travels or uses virtual/phone service.
- **Dated facts:** ⚠ the finder's "**August 22, 2026**" hike is **today** as this verdict is written and will be past tomorrow. **Never put a single dated event on a Layer 1 row.** Phrase as *"the centre publishes a rolling events calendar; check it for current activities."*
- **Already carried:** `grep -ic 'Military Family' data/local_resources.csv` → **1**, and it is **`loc_borden_mfrc`** — the CFB Borden MFRC, a different centre for Simcoe. `grep -ic 'SWOMFRC'` → 0. **New, and the Borden row proves the shape already exists in Layer 1** — author it the same way rather than inventing a new one.

---

### W179 Lions Foundation of Canada Dog Guides
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* **Lions Foundation of Canada Dog Guides, charity 13024 5129 RR0001**; own domain; recognised national assistance-dog school. PASS.
  2. *URLs:* `https://www.dogguides.com/` **200 (real body)**; `/get-a-dog-guide/` **200** and re-read programme by programme; `/about-us/faqs/` **200**; `/programs-resources/dog-guide-programs/` **404**. PASS.
  3. *Catchment:* **national, and that is the affirmative answer** — every programme is written as assisting "**Canadians**", with no geographic gate. A Waterloo family qualifies. **Out-of-area body (Oakville) serving the area — flagged as the brief requires.**
  4. *Population:* **PASS, and the age gates read back verbatim, all seven:** "**Hearing** Dog Guides assist Canadians (**16+ years**) who are deaf or hard of hearing"; "**Seizure Response** Dog Guides are trained to assist Canadians (**14 years or older**)"; "**Service** Dog Guides assist Canadians (**14+ years**) who have a **physical or medical disability**"; "**Autism Assistance** Dog Guides assist **children (ages 3-12)** on the autism spectrum"; "**Diabetes Alert** Dog Guides assist Canadians (**14+ years**) who have **type 1 diabetes**"; "**Canine Vision** Dog Guides assist Canadians (**14+ years**) who are blind or visually impaired"; **Facility Support** dogs are for "professional agencies that assist individuals in traumatic situations". ⚠ **One correction: the row's Seizure Response quote appends "diagnosed with intractable epilepsy"; the sentence on `/get-a-dog-guide/` as served today stops at "(14 years or older)".** The epilepsy qualifier is likely on the programme's own child page — **quote it from there or drop it**, because as attributed it does not match the page cited.
  5. *Contact:* **152 Wilson Street, Oakville, ON L6K 0G6 · (905) 842-2891.** PASS.
  6. *Currency:* footer "**© 2026 Lions Foundation of Canada Dog Guides**", a live "Building Update… National Training School project" item and an open "Join Our Day School Program" call. PASS.
- **What moved:**
  1. **⚠ The cost, the training requirement and the breed/allergy detail are NOT on `/get-a-dog-guide/`.** The row attributes to that page the "**at no cost to them**" statement, the "**up to 3 weeks … in Oakville**" training rule, and the standard-poodle-for-allergies fact. **None of the three appears on the page as served to me today** — they sit on the homepage and FAQs. **Re-attribute each to the page that carries it.** The facts are almost certainly right; the citation is wrong, and a citation that does not check out is how a correct row later gets deleted by someone who checks.
  2. **The three-week Oakville training requirement is the row's most important sentence for a Waterloo family** and should be raised out of the route field into the summary: free is not free if it costs three weeks away from home.
  3. **The pass-1 correction the row records is itself correct and worth preserving as a method rule:** pass 1 recorded `dogguides.com` as a Cloudflare "Sorry, you have been blocked" page at 41,650 bytes; on retry with a Chrome UA the same URL returned **41,651 bytes of the real page**. **The block was UA-conditional, not permanent — when a host is UA-gated the fix is a HEADER, not a browser**, and a transient block must be retried with one before an absence is recorded. I hit the same class of failure four separate times in this batch (SNRC, HopeSpring, eSCRIBE, eMentalHealth).
- **Catchment, per municipality:** all seven — national programme, no geographic gate. Delivered from Oakville.
- **Dated facts:** none. Age gates are standing rules.

---

### W185 Kaleidoscope Kids — disability-specific EarlyON (EarlyON Waterloo Region with WRFN)
- **VERDICT:** SHIP (right as written on every checkable field — the second clean row in this batch)
- **Six tests:**
  1. *Entity:* **EarlyON Child and Family Centres, Waterloo Region and the City of Stratford**, operated by **YMCA of Three Rivers**, with **Waterloo Region Family Network (WRFN)** as the partner questions go to. WRFN independently corroborated at W102 (eMentalHealth record 17994; 65 Hanson Ave, Kitchener; 519-886-9150). Two witnesses. PASS.
  2. *URLs:* `https://earlyyearsinfo.ca/waterloo/earlyon-programs/` **HTTP 200, 100,943 bytes**, and I found the programme block in the raw text rather than trusting the row. Registration host **`keyon.ca` resolves** (`www.keyon.ca` → `keyon3.azurewebsites.net`), so the registration route is live, not a dead link. PASS.
  3. *Catchment:* EarlyON Waterloo Region **and the City of Stratford** — the site's own masthead, which independently confirms the Stratford correction I made at W147.
  4. *Population:* **PASS, verbatim and unusually explicit** — "**As special needs families**, life is constantly changing but together we can help each other see that it remains beautiful. Come play, connect, support and be supported as we bring our differences together. **Kaleidoscope Kids is a free pre-registered program for children under 8 years of age and their parent or caring adult. You are encouraged to bring your children with special needs, siblings or come by yourself.**"
  5. *Contact:* "Registration is required. Register at **www.KEyON.ca**. If you have any questions, please reach out to **info@wrfn.info**." PASS.
  6. *Currency:* the page's `modified` is **2026-08-17 — five days before this verdict** — and the same page publishes current EarlyON calendars. **The strongest currency evidence of any row in the batch.** PASS.
- **What moved:** **nothing on any checkable field.** The quote, the under-8 age, the free/pre-registered status, the registration host and the WRFN contact all read back **exactly** as the finder wrote them. Saying so plainly, as the calibration brief asks.
- **Two of the finder's own observations verified and worth keeping on the row, because they are the reason it matters:**
  1. **"or come by yourself"** — a caregiver may attend **without** the child. That is a respite-adjacent affordance and it is not standard for an EarlyON programme.
  2. **Ages run to under 8, above the EarlyON 0–6 ceiling.** The same site's generic EarlyON definition is "children from birth to age six"; this programme runs to 8, so **a family with a 7-year-old would be screened out by the generic age rule and should not be.**
- **What is still thin, and the finder flagged it honestly:** **the site and the schedule are not published in the programme description** — only the registration route. Carry it as *"registration at KEyON.ca will show current sessions and locations"*, not as a standing weekly session at a named centre.
- **Catchment, per municipality:** Waterloo Region and Stratford; site-specific, so the actual location depends on the current calendar.
- **Dated facts:** none. (The 2026-08-17 page modification is metadata, not a programme date.)

---

### W190 Medically-tailored meals — Community Care Concepts (Woolwich, Wellesley, Wilmot)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity:* **Community Care Concepts** — "a non-profit volunteer based organization", own domain, its own mission statement naming its three townships. PASS.
  2. *URLs:* ⚠ **CORRECTION, and it is the kind that makes a live agency look dead.** `https://communitycareconcepts.ca/` **fails outright** — `openssl s_client` returns "**no peer certificate available**" and the TLS connection is reset. **The site serves only over plain HTTP**: `http://www.communitycareconcepts.ca/` → **HTTP 200**, `/mow.htm` → **HTTP 200**, `/contact.htm` → **HTTP 200**. **Any freshness check that types `https://` will record this agency as dead forever.** Store the `http://` URL and put a note on the row. Wayback CDX confirms continuous 200s through **2026-04-12**, so the site is maintained, not abandoned.
  3. *Catchment:* **verified from CCC's own mission statement** — "Community Care Concepts provides high quality support services **throughout the Townships of Woolwich, Wellesley and Wilmot**." ⭐ **This is the complement of Community Support Connections' catchment** (Cambridge, Kitchener, North Dumfries, Waterloo — W022/W037). **Together the two agencies cover all seven municipalities, and neither covers the other's.** That pairing should be an interaction row; it is the single most useful structural fact in this batch.
  4. *Population:* **PASS, and better than the row claims.** CCC's own mission names "seniors **and special needs clients**" — an explicit disability hook the row did not carry. And the therapeutic-diet sentence reads back **verbatim**: "**Some special diets can also be accommodated such as diabetic, minced, low fat, low cholesterol, etc. ask for details.**" The finder's point about "**minced**" stands — it is a texture-modified (dysphagia) diet, exactly what someone with swallowing difficulty after a stroke or with cerebral palsy needs, and no food-security search would surface it.
  5. *Contact:* **the row had a phone and nothing else.** Added from `/contact.htm`: **929 Arthur St. S., Elmira, ON N3B 2Z2 · Phone 519-664-1900 · Fax 519-664-1944 · Toll Free 1-855-664-1900 · info@communitycareconcepts.ca.** The toll-free number matters for a township household. PASS.
  6. *Currency:* ⚠ **the row's "frozen at 2015" claim does not survive checking.** The live homepage carries "**Join us as we celebrate 30 years of serving the community**" and the site is served today with a maintained Wayback trail through April 2026. It is a **spartan, old-fashioned site — not a dead one.** Downgrade the freshness warning from "must re-confirm by phone before it ships" to "confirm the current diet list by phone", which is ordinary practice for any menu.
- **What moved:** the HTTPS failure discovered and the correct scheme recorded; the catchment sourced first-party and paired with CSC's; the "special needs clients" hook added; the full contact block added; the "frozen at 2015" currency claim corrected.
- **Additional operational facts now on the row:** hot meals are soup, salad, entrée and dessert, **Monday to Friday at lunch**; frozen meals cover evenings and weekends; setup takes "**approximately two days**"; meals are hand-delivered by volunteers who also do a **security check**, and "**Meals will not just be left at your door for food safety reasons**" — if there is no answer they call the client or the emergency contact. That last rule is a genuine safety feature for an isolated disabled adult and is worth carrying.
- **Catchment, per municipality:** Woolwich ✔ · Wellesley ✔ · Wilmot ✔. **Not** Kitchener, Waterloo, Cambridge or North Dumfries — those are CSC's.
- **⚠ Home-care rule check:** this row covers **Wellesley and Wilmot** and **asserts no home-care region for either**, which is correct and must stay that way. CCC's own catchment is an agency catchment, not an HCCSS boundary; the home-care answer for those two townships is the **route** (the province's postal router, with the family's own postal code), because the boundary cuts inside the N3A FSA.
- **Dated facts:** "30 years" is undated on the page — do not convert it into a founding year.

---

### W197 `regionofwaterloo.ca` (Umbraco / uSkinned, not GovStack)
- **VERDICT:** REJECT (not a candidate — this is a tooling note that the extractor lifted into the register as a row)
- **Six tests:** not applicable, and that is the finding. There is no entity, no catchment, no population, no contact and no service. The `name` field is a **domain and a CMS identification**; the `urls` field contains a fragment (", `customerId 868` / `engineId 9788` (off `data-cludo-customer-id` /…") that is not a URL at all; `catchment`, `disability_hook`, `ages`, `cost`, `route` and `contact` are all empty. The provenance heading — `05_news_hunt.md :: regionofwaterloo.ca (Umbraco / uSkinned, **not** GovStack — note /umbraco/ in the delivered JS)` — makes plain that this was a **hunt-record observation about how to crawl the Region's site**, not a candidate resource.
- **What moved:** the row is reclassified rather than shipped or discarded. **This is the extractor's error bar showing, exactly as the verifier brief warns** ("It is an instrument, and instruments have error bars"): a mechanical lift from a `##` heading in a hunt file produced a row with a CMS name in the `name` column.
- **Where the content should go instead — it is genuinely useful, just not as a row:** `regionofwaterloo.ca` runs **Umbraco with a uSkinned theme, not GovStack**, and its site search is **Cludo** (`customerId 868` / `engineId 9788`, readable from `data-cludo-customer-id`). Practical consequences already confirmed elsewhere in this batch: **the legacy `/en/*.aspx` paths 301 or 404 and only the `/programs-and-services/…` paths resolve** (see W047, where the `.aspx` form 404s and the new form 200s, and W052, where the `.aspx` form 301s to the new one). **Fold this into `landscape_onboarding_runbook.md` as a Region-of-Waterloo crawl note**, alongside the eSCRIBE `FileStream.ashx` purge rule from W152 and the UA-gating rule from W179.
- **If REJECT — the evidence, not the impression:** no entity, no service, no contact, no catchment, no eligibility. Nothing to send a family to.

---

## Batch 2 — tally

| Verdict | Count | Rows |
|---|---|---|
| SHIP (clean) | 2 | W072, W185 |
| SHIP-WITH-CORRECTION | 29 | W002 W017 W022 W027 W032 W037 W042 W047 W052 W057 W062 W067 W077 W082 W087 W092 W107 W112 W117 W132 W137 W142 W147 W152 W158 W163 W174 W179 W190 *(29 of these listed)* |
| SHIP-THIN | 2 | W102, W127 |
| EDIT | 2 | W012 (`loc_employnext`), W168 (`loc_cwsds_passport`) |
| REJECT | 3 | W097, W122, W197 |
| ABSENCE | 1 | W007 |
| PHONE | 0 | — |
| **Total** | **39** | |

**Moved: 37 of 39 = 94.9%.** Split: **CORRECTION 34 (87.2%)** · **REJECTION 3 (7.7%)**.
Only W072 (ICDP) and W185 (Kaleidoscope Kids) were right as written.

**Corroboration audit — one backend published twice: 2 rows.**
W067 (`wwhealthline.ca` + `lignesanteww.ca`, identical id **213400** — EN/FR skins of the healthline)
and W137 (`211north.ca` + `211ontario.ca`, identical eight-digit id **73442342**). Counted as one
witness each. No 211-family source was used for discovery anywhere in this batch.

**CDN/UA gating hit five times** — `snrcwaterlooregion.ca/contact/` (403 to curl, fine to a
browser-class fetch), `hopespring.ca` (same), `pub-regionofwaterloo.escribemeetings.com` (403 to a
plain fetch AND to a server-side fetcher; 200 to a browser UA — a *government* portal),
`ementalhealth.ca` (same), and `wrfn.info` (Cloudflare JS challenge; cleared only in a real
browser). Plus `communitycareconcepts.ca`, which is a different failure: **no TLS at all**, HTTP-only.
