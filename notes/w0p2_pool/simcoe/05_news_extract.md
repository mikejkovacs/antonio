# FINDER 05 — Simcoe NEWS + COUNCIL/STAFF REPORTS — structured extract

**STATUS: IN PROGRESS.** Re-saved as work proceeds. One record per candidate.

---

### 1. Aspire Services (Aspire Community & Developmental Services)
KIND: provider
CATCHMENT: Barrie premises at 4 Cedar Pointe, Unit N; the site markets across Ontario and delivers virtually — "All coaching and most programs can be done Virtual or in person."
DISABILITY_HOOK: "We support people with various diagnoses including, but not limited to **Autism Spectrum Disorder (ASD), Attention Deficit Hyperactivity Disorder (ADHD), Fetal Alcohol Spectrum Disorders (FASDs), Learning Disabilities and Intellectual Disabilities**." (organisation's own FAQ). Also: "We will support young people and adults with exceptionalities who are motivated and willing to gain key life skills" — **note this motivation condition; it is the eligibility-prose-not-the-title trap the brief warns about, and it would exclude some individuals.**
AGES: "We support people **12 years of age and older, with no maximum age.**" In-population for 12–65.
COST: **fee-for-service, and this is the decisive fact.** No price is published. But the FAQ answers the funding question directly: **"Can we use our yearly funding for your programs and coaching? Yes! Special Services at Home (SSAH), Passport Funding and some other community funds can be used for our life [skills programs]…"**
ROUTE: "Book a Call" / contact form on aspireservices.ca. Services: 1:1 coaching (sessions up to an hour), group Programs (4–10 sessions), Workshops, Counselling, Equine-Assisted Counselling, Post-Secondary Support, job coaching and pre-employment support, plus parent/guardian education and support.
URLS: https://aspireservices.ca/ — LOADED-OK · https://aspireservices.ca/faq — LOADED-OK (200, 268,692 B, real content) · https://aspireservices.ca/programs — LOADED-OK (200, 179,845 B) · https://www.barrietoday.com/local-news/developmental-services-company-marks-grand-opening-at-new-location-9611067 — LOADED-OK · https://infobarrie.cioc.ca/record/BAR1985 — **200 but ACCESS-RESTRICTED record** (see currency)
CONTACT: 4 Cedar Pointe, Unit N, Barrie (from the organisation's own news release). No phone published on the pages fetched; contact is via web form.
CURRENCY_EVIDENCE: live site fetched 2026-08-19 with an Upcoming Events calendar and full FAQ. Grand-opening news release 2024-10-03. **Counter-signal worth carrying:** its Information Barrie community-index record (BAR1985) returns "exists in the database, but **access to it has been restricted from this area**… the program or service may no longer be offered, or the type of service may have changed making it no longer appropriate for the record to be listed here." The live site contradicts "no longer offered"; the likeliest reading is that a fee-for-service provider was de-listed from a community-services directory. Not resolved.
FINDER_CONFIDENCE: high (entity, hook, ages, funding-eligibility) / medium (whether it belongs in Layer 1 at all)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: **My first pass had this as a possible new provider row; the fee evidence changes the question, and the answer is not "out of scope" either.** Under the shared brief a private business is OUT. Aspire is a private fee-for-service practice — but it is an explicitly **Passport- and SSAH-purchasable** one, in its own words. That is a different object from a row: it is a *what can I spend my Passport money on, locally* fact, which is what `data/fund_spend_catalog.csv` (83 rows) exists to hold, and it sits squarely under the carried `spend_passport_community_participation` category ("Classes and recreational, social, leisure, cultural, learning and skill-development activities in your community"). **Recommend: not a `local_resources` row; consider as a Simcoe-local example under the Passport/SSAH spend catalogue, IF the orchestrator wants named local vendors there at all** — that is a policy call above my level, and naming private vendors has obvious maintenance and neutrality costs. Flagging rather than deciding.
**Also note for the 211/community-index finder:** the restricted CIOC record means a keyword sweep of Information Barrie will NOT surface this provider. A community index is not a superset.
SOURCE_SECTION: §1

---

_Further records appended as the sweep proceeds. Sub-agent records land in `05_news_sub_council.md` and `05_news_sub_agency.md` and are folded in here._

---

### 2. County of Simcoe Community Rent Subsidy Program (delivered by Empower Simcoe)
KIND: program
CATCHMENT: "the region" / County of Simcoe. The County is CMSM for the 16 member municipalities plus Barrie and Orillia; the release does not narrow it further.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the published eligibility is "low- to moderate-acuity clients who are experiencing, or at risk of experiencing, homelessness in the region." **No disability criterion is stated.** The disability relevance is INDIRECT: the delivery agent is Empower Simcoe, the area's largest developmental-services agency and a carried org.
AGES: not stated
COST: free to the applicant; the subsidy is the benefit — "Community rent subsidies ranging from $800 to $1,000"
ROUTE: through Empower Simcoe as the County's delivery partner; no application URL published in the release
URLS: https://www.orilliamatters.com/local-news/county-empower-simcoe-team-up-to-provide-rent-subsidy-program-7419173 — LOADED-OK · https://www.simcoe.ca/HomelessnessSystem — NOT YET PROBED (named in the release as the strategy's home) · https://www.simcoe.ca/buildingup — NOT YET PROBED
CONTACT: none published in the release
CURRENCY_EVIDENCE: County of Simcoe news release dated 2023-08-18, stating "Beginning Sept. 1, 2023". **Nothing dated after 2023 confirms it still runs** — this is the gap.
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Bears directly on the open `housing_stability_fund` cell for Simcoe, and it is a County programme with a named dollar range and a named delivery agent — but it FAILS the disability-hook test on its published prose (test 4) and fails currency (test 6). Under the shared brief a generic low-income/homelessness programme with no disability hook is out of scope as a ROW; its value here is ROUTING knowledge (Empower Simcoe delivers a County rent subsidy) and as a pointer to the County's 10-point homelessness prevention strategy, which is itself a programme index. Sub-agent A is checking the staff-report layer for its current status.
SOURCE_SECTION: §2

---

### 3. Town of Bradford West Gwillimbury — subsidised wheelchair-accessible taxi contracts
KIND: program
CATCHMENT: "within the town" — Town of Bradford West Gwillimbury
DISABILITY_HOOK: "will not only increase the availability of wheelchair-accessible taxicab services to residents, but will also assist in creating an awareness of accessible transit services offered within the town" — staff report by Valerie Vicary, accessibility advisory committee coordinator / deputy clerk. Wheelchair accessibility is the explicit and only purpose of the procurement.
AGES: not stated
COST: not stated (a fare service; the town subsidises the operator, not the rider, so far as the source says)
ROUTE: not a rider-facing application — the town contracts operators. Rider route not established.
URLS: https://www.bradfordtoday.ca/local-news/wheels-in-motion-council-seeks-more-accessible-taxi-options-8560257 — LOADED-OK
CONTACT: none published
CURRENCY_EVIDENCE: council decision at the **2024-04-02** meeting — "council approved going to public procurement for accessible taxi services in town"; two contracts plus a $38K grant. **Not confirmed for 2026.**
FINDER_CONFIDENCE: low
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: BWG is one of the 18 units and we carry NO Bradford transit or accessible-taxi row. The disability hook is explicit and it is a municipal programme, so it is in scope in principle. But: (a) it may be an operator subsidy with no family-facing application, which would make it routing knowledge rather than a row; (b) BWG has since moved to an on-demand transit pilot (rolled out 2025-04, extended 2026-08, $4.1M provincial pledge 2026-08-12) and the accessible-taxi contracts may have been absorbed or dropped. Current status must be established before this ships.
SOURCE_SECTION: §2

---

### 4. South Georgian Bay TransitPLUS — carried row CONFIRMED, not corrected
KIND: correction
CATCHMENT: "An accessible van, part of the TransitPLUS fleet serving Collingwood, Wasaga Beach, and Clearview Township" — CollingwoodToday photo caption, 2026-06-24
DISABILITY_HOOK: n/a for this record — this is a confirmation of a carried row
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: https://www.collingwoodtoday.ca/local-news/towns-accessibility-plan-being-refreshed-and-transit-was-a-hot-topic-12461879 — LOADED-OK · https://www.collingwoodtoday.ca/local-news/it-makes-me-angry-ace-slashes-hours-for-accessible-cabs-9648219 — LOADED-OK
CONTACT: n/a
CURRENCY_EVIDENCE: CollingwoodToday, **2026-06-24**, on the town's new accessibility plan given initial council approval 2026-06-15, final vote 2026-07-06.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes — `prog_sgb_transitplus`
SUGGESTED_DISPOSITION: ALREADY-SHIPPED
RATIONALE: **DIFF RULE APPLIED — and it turned a would-be correction into a confirmation.** The Ace Cabs story (2024-10-11: Ace cut accessible-taxi hours to 5 p.m. weekdays, no weekends; a linked CollingwoodToday piece is headlined "Council extending transit hours, ending Ace Cabs contract in 2025") looked like a live change to our data. Diffed against `prog_sgb_transitplus`, which currently says catchment `Wasaga Beach|Collingwood|Clearview` and that TransitPLUS "replaced the older Red Cross service and subsidized accessible-taxi" — **our row is already right on both counts.** The 2026-06-24 caption independently re-confirms the exact tri-municipal catchment we store. This is a correction to the world, not to us. Recording it as fresh CURRENCY EVIDENCE (our row's `last_verified_date` is 2026-06-26; this is contemporaneous third-party corroboration).
SOURCE_SECTION: §2

---

### 5. Innisfil recreation user-fee review — WATCH item on a carried row
KIND: correction
CATCHMENT: Town of Innisfil
DISABILITY_HOOK: n/a — this is a forward-looking watch note on a carried row
AGES: n/a
COST: n/a
ROUTE: https://www.getinvolvedinnisfil.ca/fees (survey, closed 2026-07-31)
URLS: https://www.innisfiltoday.ca/local-news/new-survey-focuses-on-price-of-innisfils-recreational-user-fees-12494320 — LOADED-OK
CONTACT: n/a
CURRENCY_EVIDENCE: InnisfilToday, **2026-07-06**; survey open online until 2026-07-31
FINDER_CONFIDENCE: high (that the review happened) / low (that our row is or will be wrong)
ALREADY_CARRIED: yes — `prog_innisfil_fair`
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: **Not a correction today — a dated warning that our F.A.I.R. row may go stale.** The Town states it will use the survey "to help determine future fees and assistance programs", and the survey explicitly asks "If the town increases recreation user fees, which types of users, if any, should receive discounts or subsidies?" F.A.I.R. is exactly such an assistance programme. Our row was verified 2026-06-26, i.e. BEFORE the survey opened. The survey closed 2026-07-31 and a fee/assistance decision is likely pending at council now. This is the change this modality exists to catch — Toronto's news finder's best work was a fare product 13 days from making our row wrong. Re-check `prog_innisfil_fair` against Innisfil's next fee by-law.
SOURCE_SECTION: §2

---

### 6. OWLS — Orillia Wheelchair Limousine Service
KIND: program
CATCHMENT: City of Orillia — "Accessible transportation in Orillia is provided through the City's Orillia Wheelchair Limousine Service (OWLS)."
DISABILITY_HOOK: "Residents can apply for this application-based, curb-to-curb service if they are **unable to use conventional public transit and need the assistance of a wheelchair-accessible vehicle**." Functional eligibility, stated by the City, not inferred from the name — clears evidence test 4.
AGES: no age limit published. Note: "Children under 13 travelling without an attendant must be met by an adult at their destination" — so under-13s ride. In-population.
COST: **Through the affordable transit initiative, reduced fares are currently in place until March 31, 2027.** Single ride (adult and senior) $2.00 (exact change or cOnnect pass); 7-day unlimited $10.00 (cOnnect pass); 30-day unlimited $30.00 (cOnnect pass); Teen cOnnect pass FREE (ages 13–19). **Support persons are not charged a fare** (see record 7).
ROUTE: application-based registration ("Apply for accessible transportation" / the ridership application). Registered riders book by phone, "at least 24 hours ahead", up to one month in advance, first-come first-served.
URLS: https://www.orillia.ca/roads-and-environment/getting-around/transit/accessible-transportation/ — LOADED-OK (200, 82,101 B) · https://www.orillia.ca/roads-and-environment/getting-around/transit/transit-schedule-and-fares/ — LOADED-OK (200, 76,310 B) · https://www.orillia.ca/en/living-here/accessible-transit.aspx — **404** (legacy IA; see hunt record)
CONTACT: **705-327-0411** (booking line, published on the accessible-transportation page). OWLS operating hours as published: Sun 09:00–16:00 (last booking 15:30); Mon–Fri 06:30–22:30 (last booking 22:00); Sat 09:00–19:30 (last booking 19:00). No service on 11 named holidays.
CURRENCY_EVIDENCE: the live City page carries a **forward-dated fare commitment — "reduced fares are currently in place until March 31, 2027"** — which is a dated, current fee schedule, the strongest form of currency evidence in the six tests. Page fetched 2026-08-19, 200, 82 KB of real content.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: **no**
SUGGESTED_DISPOSITION: SHIP
RATIONALE: **This is the largest gap this finder found.** Orillia is one of the two separated cities in the service area and `grep -ric "OWLS" data/*.csv` returns **zero across every CSV**; `data/programs.csv` contains **no Orillia municipal programme row of any kind** (the only rows carrying the string "Orillia" are county-wide programmes and org rows with Orillia addresses). We carry specialized transit for the county (LINX PLUS+) and for South Georgian Bay (TransitPLUS), and an attendant card for Barrie — but nothing for Orillia, whose specialized transit is a distinct, application-based, city-run service. A wheelchair user in Orillia asking us how to get to an appointment currently gets no Orillia answer. Every one of the six evidence tests is met.
NOTE ON OWNERSHIP: municipal service pages belong to another finder on this sweep. This surfaced here because change-detection question 6 in my own brief asked me to establish the status of Orillia's "affordable transit initiative" and OWLS. **Flagging as likely-duplicate with finder 01 — dedupe at adjudication rather than assuming it is uniquely mine.**
SOURCE_SECTION: §5

---

### 7. Orillia Transit / OWLS — Support Person rides free
KIND: program
CATCHMENT: City of Orillia. "Support Persons apply to **both conventional and specialized** transportation services" — i.e. Orillia Transit fixed route AND OWLS.
DISABILITY_HOOK: "Neither service can charge fares to support persons. **People who need assistance from a support person when travelling must demonstrate this need.** People travelling with support person(s) need assistance with mobility, communication, accessibility, personal or medical care during trips."
AGES: not stated
COST: **free** — "Support persons ride free of charge."
ROUTE: "If you are in need of a support person, please have the support person fill out **'Section E: Support Person Application'** of the ridership application." Examples of a support person given by the City: "a personal support worker, a volunteer, a family member, or a friend." Constraint published: "A registered OWLS client cannot act as an attendant."
URLS: https://www.orillia.ca/roads-and-environment/getting-around/transit/accessible-transportation/ — LOADED-OK · https://www.orillia.ca/roads-and-environment/getting-around/transit/transit-schedule-and-fares/ — LOADED-OK
CONTACT: 705-327-0411 (transit booking); transit division 705-325-3975 (published on the fares page)
CURRENCY_EVIDENCE: live City pages fetched 2026-08-19, both 200 with 76–82 KB of real content, carrying the current fare table and the March 31 2027 fare commitment.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: **no**
SUGGESTED_DISPOSITION: SHIP
RATIONALE: We carry the **Barrie Transit Attendant Card** (`prog_barrie_attendant_card`) and the **Simcoe County LINX Support Person Card** (`prog_simcoe_linx_support_person`) — the two sibling products in this service area — but not Orillia's. That is a straight category gap of exactly the shape the sweep exists to close: the same job-to-be-done, same axis, third municipality, missing. It applies to BOTH the conventional and the specialized service, which is broader than the Barrie card.
SOURCE_SECTION: §5

---

### 8. Orillia Transit — free rides for CNIB cardholders
KIND: program
CATCHMENT: City of Orillia (Orillia Transit conventional service)
DISABILITY_HOOK: "Those with a valid **CNIB card** may ride Orillia Transit for free." The eligibility criterion IS a disability credential — vision loss, evidenced by CNIB membership.
AGES: not stated
COST: free
ROUTE: show a valid CNIB card to the operator. No application to the City published.
URLS: https://www.orillia.ca/roads-and-environment/getting-around/transit/transit-schedule-and-fares/ — LOADED-OK (200, 76,310 B)
CONTACT: transit division 705-325-3975; City Centre, 50 Andrew Street South, Orillia, ON L3V 7T5
CURRENCY_EVIDENCE: live page 2026-08-19 carrying the current fare table and the "until March 31, 2027" reduced-fare commitment.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: **no** — `grep -ric CNIB data/*.csv` shows CNIB appears in 7 files, but no Orillia transit row exists at all
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Small but unambiguous, zero-friction disability benefit with a clean credential gate. Cheap to carry, and it is the kind of fact a family never finds on their own. Ship alongside records 6 and 7 as one Orillia transit cluster.
SOURCE_SECTION: §5

---

### 9. Orillia "affordable transit initiative" — reduced fares to March 31, 2027 (CHANGE-DETECTION ANSWER)
KIND: resource
CATCHMENT: City of Orillia — applies to both Orillia Transit conventional and OWLS specialized
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — this is a universal fare reduction, not a disability programme. It is recorded because it **sets the fare** for records 6, 7 and 8 and carries an expiry date.
AGES: n/a (Teen cOnnect pass free, ages 13–19)
COST: n/a — this IS the cost basis
ROUTE: n/a
URLS: https://www.orillia.ca/roads-and-environment/getting-around/transit/transit-schedule-and-fares/ — LOADED-OK · https://www.orillia.ca/roads-and-environment/getting-around/transit/accessible-transportation/ — LOADED-OK
CONTACT: n/a
CURRENCY_EVIDENCE: **"Through the affordable transit initiative, reduced fares are currently in place until March 31, 2027"** — published verbatim on BOTH the fares page and the accessible-transportation page, fetched 2026-08-19.
FINDER_CONFIDENCE: high (that the fares and the end date are as published) / medium (on what happens after — the by-law behind it is with sub-agent A)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: **This directly answers change-detection question 6 in my brief.** The initiative is LIVE, not ended, and the City states its own expiry: 2027-03-31. Any Orillia transit row we ship must carry that expiry, or it becomes wrong on 2027-04-01. This is precisely the "13 days from making our row wrong" failure the modality exists to prevent — except here we get seven months' warning, in the City's own words. Whether it is extended is a council decision; sub-agent A is looking for the by-law/report behind it.
SOURCE_SECTION: §5

---
---

# RECORDS FROM THE COUNCIL / STAFF-REPORT LAYER (sub-agent A)
_Source file: `05_news_sub_council.md`. Read back by me. All quotes are from County of Simcoe staff
reports on **CivicWeb** (`simcoe.civicweb.net`) — the County does **not** use eScribe
(`pub-simcoe.escribemeetings.com` does not resolve; DNS failure)._

---

### 10. Ontario Renovates (County of Simcoe) — CARRIED ROW CONFIRMED FUNDED FOR 2026-2027
KIND: correction
CATCHMENT: County of Simcoe (service-manager area)
DISABILITY_HOOK: n/a — confirmation of a carried row
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: https://simcoe.civicweb.net/document/161054/CCW%202026-182%20Canada-Ontario%20Community%20and%20Ontario%20.pdf — LOADED-OK (PDF-extracted, 6pp) · https://simcoe.civicweb.net/document/161171 — LOADED-OK (parent agenda)
CONTACT: John Connell, Manager, Housing Programs (report author)
CURRENCY_EVIDENCE: **CCW 2026-182, Joint Council and Committee of the Whole, 2026-06-23.** Allocation line: "Ontario Renovates | Urgent homeowner/multi-unit repairs | $250,000" for 2026-04-01 → 2027-03-31. Province confirmed the COCHI ($6,578,600) and OPHI ($1,826,100) allocations "In a letter dated May 25, 2026".
FINDER_CONFIDENCE: high (funded) / medium (accessibility stream specifically)
ALREADY_CARRIED: yes — `prog_simcoe_ontario_renovates`
SUGGESTED_DISPOSITION: ALREADY-SHIPPED
RATIONALE: **This is the answer to change-detection question 1 and it is a CONFIRMATION.** Simcoe's Ontario Renovates is NOT a Toronto-style zombie page — it is in the Halton/Hamilton camp. The approved recommendation authorises signing "Ontario Renovates… agreements", which is evidence of an operating programme, not a dormant envelope. **Two caveats must travel with the row:** (a) the budget descriptor is "Urgent homeowner/multi-unit repairs" and does not name accessibility modifications, and the $250K is not split by stream — so the envelope is proven funded, the accessibility *stream's* intake is not; (b) the report states 2026-2027 is "the penultimate year of a nine-year cycle of funding", so **set a re-verify trigger for mid-2027**.
SOURCE_SECTION: sub-A Q1

---

### 11. LINX PLUS+ — CARRIED ROW CONFIRMED, with a precise service window and fare band
KIND: correction
CATCHMENT: "LINX PLUS operates within the same areas as the LINX routes, ensuring coverage **within 1 km of existing LINX routes** for eligible residents who are unable to use conventional transit."
DISABILITY_HOOK: "Persons with disabilities" (eligibility column, Table 9) + "designed to offer accessible transportation for individuals with mobility challenges… for eligible residents who are unable to use conventional transit" — functional, not diagnostic.
AGES: not stated
COST: **"Zone based $2-$6"** — the same fare band as conventional LINX
ROUTE: separate registration from every other local specialized provider (see record 12)
URLS: https://simcoe.civicweb.net/document/153754/CCW%202025-310%20Schedule%201.pdf — LOADED-OK (PDF-extracted, 87pp)
CONTACT: n/a
CURRENCY_EVIDENCE: **CCW 2025-310 Schedule 1, "County-wide Transit Service Delivery Review — Existing Conditions and Engagement Report", Joint Council and Committee of the Whole, 2025-11-25.** Service window from Table 9: "Mon-Fri: 5:30-19:00".
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes — `prog_simcoe_linx_plus`
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Confirms the carried row (1 km catchment, functional eligibility, zone fare) from the County's own consultant-authored inventory, and **adds two facts we can carry**: the Mon–Fri 05:30–19:00 service window and the explicit $2–$6 zone fare band. **Watch item:** CCW 2026-088 (2026-03-24) records that **TOK Transit replaced First Canada ULC as LINX operator on 2026-07-01**, and that the vendor is "prepared for… **expanded LINX PLUS service**" — booking contacts may have changed hands; re-verify after 2026-07-01. **Absence established:** no fare change, no route cut and no eligibility change for LINX PLUS anywhere in the 2023–2026 County corpus searched.
SOURCE_SECTION: sub-A Q2

---

### 12. Specialized-transit fragmentation across Simcoe — ROUTING KNOWLEDGE + two new candidates
KIND: resource
CATCHMENT: county-wide
DISABILITY_HOOK: "Passengers must register for each local specialized transit provider and LINX PLUS **separately**. While Barrie and Orillia's OWLS service shares eligibility criteria with LINX PLUS…, the application form and eligibility are **different** on BWG Transit, Community Reach, and Transit PLUS."
AGES: n/a
COST: n/a
ROUTE: THE POINT OF THIS RECORD — there is no single door. Booking windows also differ: "Community Reach allowing bookings up to four days in advance, while Transit PLUS, Barrie, and OWLS operate on a first-come, first-served basis."
URLS: https://simcoe.civicweb.net/document/153754/CCW%202025-310%20Schedule%201.pdf — LOADED-OK
CONTACT: n/a
CURRENCY_EVIDENCE: CCW 2025-310 Schedule 1, 2025-11-25
FINDER_CONFIDENCE: high
ALREADY_CARRIED: partially
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: **This is high-value reasoning material, not just a row.** The County's own review says a Simcoe family must register separately with every specialized provider, on different forms with different eligibility. That is exactly the kind of unasked-for fact this product exists to surface. It also names the full specialized-provider set: **LINX PLUS+ · Transit PLUS (Wasaga Beach/Collingwood/Clearview) · Community Reach (North Simcoe) · Barrie Transit door-to-door · Orillia Transit door-to-door (OWLS) · BWG Transit**. Cross-checked against `data/`: we carry LINX PLUS+ and Transit PLUS; **Community Reach's specialized transit and BWG Transit's are NOT carried as programmes** (Community Reach exists only as an organisation row). Note the report independently corroborates OWLS (record 6) and BWG (record 3).
SOURCE_SECTION: sub-A Q2

---

### 13. Housing Retention programme / rent bank / energy arrears (County of Simcoe)
KIND: program
CATCHMENT: County of Simcoe service-manager area
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the staff report describes the programme's benefits, not a disability test. In-scope only if the disability-relevance rule is met on further evidence.
AGES: not stated
COST: free to applicant
ROUTE: **NOT STATED in the staff report** — this is the gap. Housing Retention is typically reached through the County's Ontario Works / Housing offices and the funded agencies, but that is inference, not source.
URLS: https://simcoe.civicweb.net/document/155930/CCW%202026-045%20-%20Homelessness%20Services%20Funding%20Alloc.pdf — LOADED-OK (PDF-extracted) · https://simcoe.civicweb.net/document/155929/CCW%202026-045%20Schedule%201.pdf — LOADED-OK
CONTACT: not published in the report
CURRENCY_EVIDENCE: **CCW 2026-045, "Homelessness Services Funding Allocations 2026-2027", Committee of the Whole, 2026-02-10.** Report body: "the **Housing Retention program, which provides assistance with first and last month's rent, moving costs, and rental and energy arrears**." Schedule 1 HPP table: "**Housing Retention, rent bank, energy arrears $1,740,000.00**".
FINDER_CONFIDENCE: high (funded and named) / medium (family-facing route)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: **Bears directly on the open `housing_stability_fund` cell.** A $1.74M County line that explicitly includes a **rent bank** and **energy arrears** is a real, substantial family-facing benefit. It fails the disability-hook test on the report's prose alone and has no published application route, so it cannot ship as-is — but this is the staff-report layer settling a cell faster than the public pages could, exactly as my brief predicted. **Operational risk worth carrying:** the report warns "MMAH **has not yet confirmed the HPP allocation for 2026-2027**, although the program fiscal year begins April 1. Confirmation from MMAH for 2025 funding was not confirmed until July 2025."
SOURCE_SECTION: sub-A Q3

---

### 14. Housing Stability Fund — delivered by Empower Simcoe (RENAMED)
KIND: program
CATCHMENT: County of Simcoe
DISABILITY_HOOK: no eligibility prose in the report. **Indirect but meaningful:** the delivery agent is Empower Simcoe, the area's largest developmental-services agency and a carried org.
AGES: not stated
COST: free to applicant
ROUTE: via Empower Simcoe
URLS: https://simcoe.civicweb.net/document/155929/CCW%202026-045%20Schedule%201.pdf — LOADED-OK
CONTACT: via Empower Simcoe
CURRENCY_EVIDENCE: CCW 2026-045 Schedule 1, 2026-02-10 — "Empower Simcoe | Housing Assistance | **Housing Stability Fund (previously Landlord Partnership and Landlord Damage Fund)** | 210,000.00"
FINDER_CONFIDENCE: high (on the name, the funding and the delivery agent)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: **Directly names the open `housing_stability_fund` cell — and supplies its rename.** Anyone searching Simcoe for "Landlord Partnership Fund" or "Landlord Damage Fund" is searching for a retired name; the current name is **Housing Stability Fund**, funded $210,000 for 2026-2027 and delivered by Empower Simcoe. Needs a family-facing route and an eligibility test before it ships.
SOURCE_SECTION: sub-A Q3

---

### 15. Human Services Navigators (library-based) — County of Simcoe
KIND: provider
CATCHMENT: five named libraries — Barrie, Innisfil, Collingwood, Midland, Orillia
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a general human-services navigation service, no disability gate stated.
AGES: not stated
COST: free, walk-in
ROUTE: walk-in at the named libraries
URLS: https://simcoe.civicweb.net/document/155929/CCW%202026-045%20Schedule%201.pdf — LOADED-OK
CONTACT: not published in the report
CURRENCY_EVIDENCE: CCW 2026-045 Schedule 1, 2026-02-10, Municipal Homelessness Funds envelope — Barrie Library $120,000 · Innisfil Library $120,000 · Collingwood Library $70,000 · Midland Library $70,000 · Orillia Library $70,000
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A free, non-clinical, walk-in human-services navigator in five Simcoe libraries is a genuinely useful thing to be able to tell a caregiver — a physical place to go, in the five largest centres, at no cost and with no referral. No disability hook, so it is **routing knowledge rather than a benefit row**, but it is the kind of local, low-barrier front door that is hard to find and easy to recommend. Needs the public-facing service name, hours and contact before use.
SOURCE_SECTION: sub-A Q4

---

### 16. Town of Penetanguishene recreation fee subsidy (via We Are The Villagers)
KIND: program
CATCHMENT: "residents of Penetanguishene"
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the published hook is income, not disability: "a subsidy available to the residents of Penetanguishene for **low income families** for use towards the fees for the Town's recreation programs."
AGES: not stated (WATV is a children's-activity funder)
COST: subsidy toward Town recreation programme fees; amount not published
ROUTE: "Feel free to contact us, or the Town of Penetanguishene, for more information or to apply for funding!" — the WATV funding application
URLS: https://watvnew.com/contact-us/support-application/ — LOADED-OK (200, 113,401 B)
CONTACT: via We Are The Villagers; or the Town of Penetanguishene
CURRENCY_EVIDENCE: live WATV application page, fetched 2026-08-19, carrying 2026 events (Back to School Backpack Sponsorship 2026, Aug 2 – Sep 30; Julianna Matyas Memorial Golf Tournament, Aug 30 2026)
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: **no** — verified: "Penetanguishene" appears on 5 rows in `data/programs.csv` and **all five are county-wide programmes merely listing it as a served municipality**
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: We carry the **Tiny** and **Oro-Medonte** WATV-administered recreation subsidies and missed the **Penetanguishene** sibling — same administering charity, same product, third municipality. A clean category-coverage gap. **But the published hook is low-income with no disability criterion**, which under the shared brief makes it routing knowledge unless a disability hook is found. Note the Tiny row is corroborated by the same page, which also names `tiny.ca/playportal` as the township-side entry point.
SOURCE_SECTION: sub-B §1-special

---
---

# RECORDS FROM THE WAYBACK-CDX / SITE-STRUCTURE LAYER (sub-agent B)
_Source file: `05_news_sub_agency.md`. Read back by me._

---

### 17. County of Simcoe housing programmes — THREE of four are not carried as rows
KIND: resource
CATCHMENT: County of Simcoe service-manager area
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE at this level — this record is a COVERAGE finding, not a candidate row. Each named programme needs its own disability-relevance test.
AGES: n/a
COST: n/a
ROUTE: https://simcoe.ca/residents/housing/affordable-housing-programs/ (live, 200, 42,558 B)
URLS: https://simcoe.ca/residents/housing/affordable-housing-programs/ — LOADED-OK · https://simcoe.ca/residents/housing/housing-retention-program/ — LOADED-OK (200, 36,807 B, standalone page)
CONTACT: n/a
CURRENCY_EVIDENCE: live page fetched 2026-08-19; the same page carries the Ontario Renovates content confirmed funded to 2027-03-31 by CCW 2026-182 (record 10)
FINDER_CONFIDENCE: high
ALREADY_CARRIED: partially — 1 of 4
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The County's own Affordable Housing Programs page enumerates **four** programmes — **Secondary Suites Program · Affordable Homeownership Program · Ontario Renovates · Housing Retention Program**. We carry **Ontario Renovates as a row**; the other three appear exactly once each in `data/programs.csv`, **as prose mentions inside that one row, not as rows of their own.** That is a category-coverage gap on the County's flagship housing surface, found not by enumerating the site (another finder owns that) but by CDX-sweeping which pages exist. **The Housing Retention Program is the highest-value of the three** — it is the family-facing front door for record 13's $1,740,000 "Housing Retention, rent bank, energy arrears" line, it has a live standalone page, and it is framed around eviction prevention.
SOURCE_SECTION: sub-B §1c

---

### 18. Three simcoe.ca housing pages went 200→404 — and NO programme ended (VERIFIED ABSENCES)
KIND: absence
CATCHMENT: County of Simcoe
DISABILITY_HOOK: n/a
AGES: n/a
COST: n/a
ROUTE: n/a
URLS: https://simcoe.ca/residents/housing/rent-supplement-housing-allowance/ — **404 today** (135,466 B "Page not found - Simcoe County" template) · https://simcoe.ca/residents/housing/eviction-prevention/ — **404 today** · https://simcoe.ca/residents/housing/rental-development/ — **404 today** · https://simcoe.ca/residents/linx-transit/about-simcoe-linx/ — **404 today** · https://simcoe.ca/residents/housing/access-to-housing/tenant-and-landlord-resources/ — LOADED-OK (200, 178,465 B) · https://simcoe.ca/residents/linx-transit/about-linx-transit/ — LOADED-OK (200, 193,724 B)
CONTACT: n/a
CURRENCY_EVIDENCE: Wayback CDX prefix sweep, `matchType` on `simcoe.ca/residents/<section>/*` with `collapse=urlkey&from=2024` — 343 raw / 232 cleaned distinct paths, then a live `curl -L` on every path that looked like a real page. Dated transitions: rent-supplement **200→404 on 2025-08-10**; eviction-prevention 200 at 2025-01-14 and 2025-04-16, 404 today; rental-development **200→307 2025-11-18, 307→404 2026-01-20**; about-simcoe-linx **301 2024-07-01 → 404 2024-07-04**.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: **This is the modality's core job done properly, and the answer is reassuring.** Four County pages died, and in **every** case the content demonstrably moved into a surviving page rather than the programme ending — rent supplements folded into Access to Housing (*"Accessing RGI, affordable housing rentals, **rent supplements**, barrier-free units…"*), eviction prevention folded into `tenant-and-landlord-resources/` (*"If you are facing an eviction, please read Tenant and Landlord Resources…"*), rental development folded into Affordable Housing Programs, and `about-simcoe-linx/` was simply renamed to `about-linx-transit/`. **The brief's rule — a 404 after a relaunch means "moved" until proven otherwise — held four times out of four.** Method named, per the standing rule that a fetch-only "not found" is not a verified absence: CDX for the dating, live `curl -L` for today's status, and the successor page's own words for where the content went.
**One curiosity worth not tidying away:** the child `…/about-simcoe-linx/linx-card/` still serves **200** (193,149 B) under the *retired* parent slug — a WordPress permalink that outlived its parent. It is the correct place to verify LINX PLUS+ fare mechanics and is reachable only via the old path.
**One item handed off:** `ontario-works/foire-aux-questions/` 404s (captured 2025-04-16) while the English OW FAQ is alive — a **French-language gap on the County's own site**, belonging to the francophone-coverage finder, not to me.
SOURCE_SECTION: sub-B §1c

---

### 19. Empower Simcoe group-home closures — RESOLVED, and the death hypothesis is REFUTED
KIND: correction
CATCHMENT: "Group Living and Supported Independent Living supports are located in **both the cities of Orillia and Barrie** as well as in surrounding areas."
DISABILITY_HOOK: n/a — this is change-detection on a carried org
AGES: adults, plus a children's stream — "around-the-clock support for children with intellectual and physical disabilities… integrates education at local schools"
COST: n/a
ROUTE: "To access services for an Adult an application needs to be completed and submitted through **Developmental Services Ontario (DSO)** … or call **1-855-277-2121**."
URLS: https://www.empowersimcoe.ca/accommodations/ — LOADED-OK via r.jina.ai (`modified` 2026-02-06) · https://www.empowersimcoe.ca/ — **403 to curl**, cleared by r.jina.ai · https://www.empowersimcoe.ca/wp-json/wp/v2/posts — 403 to curl, cleared by r.jina.ai
CONTACT: Barrie **39 Fraser Court, 705-726-9082**; Orillia **35 West Street N., 705-327-5391**. CEO Dr. Claudine Cousins.
CURRENCY_EVIDENCE: live post feed 2026-08-12, 2026-07-20, 2026-07-17, 2026-07-16 ×3, 2026-07-03, 2026-06-30; Accommodations page `modified` 2026-02-06; Annual Report 2024-25 page `modified` 2025-09-18; a 2026 AGM advertised.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes — `loc_empower_simcoe`
SUGGESTED_DISPOSITION: ALREADY-SHIPPED
RATIONALE: **This is the modality's characteristic failure mode caught before it could be written down.** The 2024-07-05 BarrieToday/OrilliaMatters headline "Empower Simcoe closing group homes in Barrie, Orillia" reads as a carried org losing its residential service. **It is not.** The agency's own audited Annual Report 2024-25 says it "implemented its housing strategy by **closing two supported living homes** and initiating a strategic review to optimize properties for future community-based use" — two homes, framed as a housing-strategy step as well as a funding-driven one. The service continues at scale: **"165 adults across 36 locations in Barrie and Orillia"** with round-the-clock staff, plus **"147 adults"** in Supported Independent Living. Same name, same two offices, same CEO. **And capacity was ADDED in the same window** — Lakeshore Ridge is a new build that opened in 2022, six residents, complex needs. **No correction to our row; recorded so the headline is not re-chased.**
**Two red herrings logged so nobody re-chases them either:** "Statement re: Lakeshore Ridge Home, Oro-Medonte" is dated **2021-06-25** and predates that home's opening; "Shifting from Building-Based Supports to Direct Community Participation" is dated **2022-04-01** and concerns day programmes.
**Method worth reusing:** `empowersimcoe.ca` 403s curl on both HTML and `wp-json`. `r.jina.ai` cleared both — and the productive move was to **proxy the REST API, not the page** (`r.jina.ai/https://…/wp-json/wp/v2/posts?slug=<slug>&_fields=date,title,content`), because the theme's mega-menu chrome is ~110 KB on every page and swamps the body. All 38 posts between 2024-05-01 and 2024-12-31 were enumerated via `?after=…&before=…` — **there is no July 2024 closure announcement**; the agency's acknowledgement is a 2024-09-04 post, "Advocating for Increased Funding from the Province".
SOURCE_SECTION: sub-B Part 2

---

### 20. Empower Simcoe — a cluster of services flagged NEW on the org's own navigation
KIND: provider
CATCHMENT: County of Simcoe, centred on Barrie and Orillia
DISABILITY_HOOK: developmental/intellectual disability throughout; the OAP stream is autism-specific ("OAP approved provider", services "guided by a Registered Behaviour Analyst")
AGES: children, youth and adults; scale "more than 1700 children, youth, and adults" supported each year
COST: not published per-service
ROUTE: adults via **DSO, 1-855-277-2121**; other streams via the org
URLS: https://www.empowersimcoe.ca/accommodations/ — LOADED-OK (via jina) · https://www.empowersimcoe.ca/damage-fund — LOADED-OK (via jina)
CONTACT: as record 19
CURRENCY_EVIDENCE: the org's own navigation marks several of these **"new"/"NEW"**; a five-year **Strategic Plan 2025–2030** launched after the previous three-year plan closed in FY2024-25.
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no (as distinct services; the org row exists)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Change-detection output on a carried org, not an enumeration — these are the items the org itself flags as new or recently launched, and several are directly caregiver-facing: **Ontario Autism Program services** (nav-marked "new"), **Transition Support / Transition Services** ("NEW"), **Purchased Services → Youth** ("NEW"), **Respitality** (a pilot respite programme with its own annual-report metrics), **Home Relief Bank** (launched with **United Way Simcoe Muskoka**), **Residential Respite**, **"Cooking Up Capability"**, **Journey to Independence – Residential Skill Development**, **Lakeshore Ridge Treatment Home**, and a **new Thornton EarlyON Child and Family Centre**.
**⚑ The housing cluster corroborates extract #14 from the other direction:** Empower Simcoe's site carries **Landlord Damage Fund** (`/damage-fund`), **Landlord Partnership Program**, **RentSmart Certificate**, **Regional Housing First Program** and **Housing Resource Centres** — and CCW 2026-045 records the County renaming exactly that pairing to **"Housing Stability Fund (previously Landlord Partnership and Landlord Damage Fund)"**, $210,000 for 2026-2027. **The agency site still uses the retired names.** Anyone reconciling the two will need both.
**Respite is the highest-value item here** — Respitality and Residential Respite are concrete respite offerings at the area's largest developmental-services agency, and respite is a top caregiver need.
SOURCE_SECTION: sub-B Part 2
