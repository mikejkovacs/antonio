# Toronto retro sweep — finder 01-MUNICIPAL (toronto.ca + City service pages)

Sweep date: 2026-08-18. Modality: municipal sites only.
**This is the consolidated municipal file** — my own finds first, then both sub-agents' finds merged
in verbatim below the divider.

**CONSOLIDATED COUNTS (after de-duplicating the 3 entities found twice):**
**~34 candidates — 15 high · 3 medium-high · 8 medium · 2 low-medium · 6 low**
**12 verified absences · 19 NEEDS BROWSER (20 raw, 1 shared) · 0 unresolved required cells**

Of which mine alone: 5 high · 4 medium · 4 low-or-out · 1 verified absence (the required
home-repair cell) · 3 NEEDS BROWSER.

**REQUIRED DELIVERABLE STATUS: SETTLED.** `home_accessibility_repair` is a **verified absence** —
Toronto's Ontario Renovates equivalent (Toronto Renovates Homeowners Program) was **discontinued**
c. March 2024 and the City's page now 301-redirects. Four independent legs of method, next section.

The single most productive page in the whole sweep was the City's own disability index —
`/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/`.
It is NOT linked from the recreation or social-services trees; it hangs off the corporate
accessibility/AODA section, which is why a benefits-shaped crawl misses it. Most finds below
came off it.

---

## ===== REQUIRED DELIVERABLE: home_accessibility_repair — SETTLED AS ABSENCE =====

### Toronto Renovates Homeowners Program — DISCONTINUED (was Toronto's Ontario Renovates)
- **What it is:** Toronto's local delivery of the provincial Ontario Renovates stream — forgivable
  loans/grants to low-income homeowners who are seniors or people with disabilities for health &
  safety repairs and accessibility modifications. **It no longer exists.**
- **Who ran it:** City of Toronto Housing Secretariat (municipal, delivering provincial IAH/COCHI funds)
- **Catchment:** "own a home in the City of Toronto"
- **Disability hook (as it stood):** "lower-income seniors and persons with disabilities who own a
  home in the City of Toronto and wish to make health or safety repairs or accessibility
  modifications to their homes"; eligibility was "a resident of the city, over age 65 or a person
  with a disability and meets the income threshold"
- **Value (as it stood):** up to $25,000 for home modification (forgivable loan; accessibility work
  could be a grant to $5,000 under the provincial Ontario Renovates rules)
- **Status statement (City's own words, via its 311 knowledge base):** "Due to insufficient
  provincial program funding, the Toronto Renovates Homeowners Program has been discontinued and is
  not expected to be reactivated. City staff are in the process of contacting those who have
  submitted applications to inform them of the program discontinuation." Published ~March 2024.
- **URLs:**
  - `https://www.toronto.ca/community-people/employment-social-support/housing-support/financial-support-for-homeowners/toronto-renovates-homeowners-program/` — **301 REDIRECT** (curl, today) to
    `.../community-people/housing-shelter/financial-support-for-housing/financial-support-for-homeowners/`. The program page is gone.
  - `https://www.toronto.ca/community-people/employment-social-support/housing-support/toronto-renovates-homeowners/` — **404**
  - `https://www.toronto.ca/community-people/housing-shelter/financial-support-for-housing/financial-support-for-homeowners/` — **LOADED-OK**, Date Modified **March 23, 2026**. Lists only: Emergency Energy Fund, Property Tax & Water Relief, Financial Assistance with Electricity Costs, Ontario Electricity Support Program, saveONenergy Home Assistance, OW Home Energy Conservation Costs ($50), OW Home Safety Costs (smoke alarm $25 / CO detector $50). **No home repair or accessibility-modification program of any kind.**
  - `https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cw0zCAA` — **JS-only** (Salesforce-rendered; the shell renders the "Financial Support for Homeowners" page). Title indexed as "Toronto Renovates Homeowners Program - City of Toronto". → NEEDS BROWSER (see hunt file).
- **METHOD FOR THE ABSENCE (four independent legs, not a fetch-only null):**
  1. Live HTTP: the City's own program URL 301s away — verified by `curl -L -w` today, not by a fetch failure.
  2. Wayback CDX timeline for that exact URL: `200` continuously to **20230614**, then **20240204 = 302**, then **20240927 = 301**. The page went from live to redirect between June 2023 and Feb 2024 — consistent with the March 2024 discontinuation notice.
  3. The successor parent page, modified **2026-03-23**, enumerates homeowner financial supports and contains no repair/accessibility program.
  4. The City's own 311 KB article states the discontinuation in the City's words (retrieved via two independent search passes returning identical wording).
- **Confidence:** **high** that Toronto has NO municipal home-accessibility/repair program as of today.
- **Routing note for the row:** with Toronto Renovates gone, a Toronto family needing home
  modification has no municipal option; the live routes are provincial/federal and already carried
  (OHVMP via March of Dimes, ADP, Home Accessibility Tax Credit). This is worth capturing explicitly
  as a *negative* fact — a caregiver will otherwise be sent to a dead City page by every third-party
  directory, several of which still list it as live (disabilityresources.ca, rexdalechc.com, VHA).
- **New?** Not in inventory. Settles the one undispositioned cell.

---

## ===== HIGH CONFIDENCE =====

### Homemakers and Nurses Services (City of Toronto)
- **What it is:** City-funded, income-tested in-home homemaking — light housekeeping, laundry,
  shopping and meal preparation — delivered by contracted agencies.
- **Who runs it:** City of Toronto, Seniors Services & Long-Term Care division (municipal). Delivered
  under the provincial *Homemakers and Nurses Services Act*; the **City is the local delivery agent**.
- **Catchment:** "Toronto resident"
- **Disability hook (VERBATIM):** age requirement is **"18 years of age or over (priority is given to
  applicants who are seniors)"**, and the under-65 route is **"Have a physical disability or mental
  condition that a physician confirms, in writing, is not expected to improve."**
- **Ages:** 18+. **Explicitly in-population** — this is not a seniors-only program despite living
  under the /seniors-services/ URL path. That URL placement is exactly why it reads as out-of-scope
  and gets skipped.
- **Other eligibility (published):** limited income and liquid assets (financial assessment); unable
  to perform necessary homemaking tasks; stable medical/mental health status and compliant with
  treatment; no access to other formal or informal support; must live in a self-contained unit
  (excludes rooming houses, shelters, retirement homes); home poses no environmental risk to providers.
- **Cost / value:** subsidy-approved; fee not published on the page (caseworker determines subsidy at
  the financial assessment).
- **How to apply:** call 416-392-8579 → telephone screening by an intake caseworker → home visit for
  financial and functional assessment → caseworker seeks subsidy/service approval → verification
  letter + agency assignment → agency schedules service.
- **URLs:** parent `https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/` **LOADED-OK**;
  child `https://www.toronto.ca/community-people/children-parenting/seniors-services/seniors-health-services/homemakers-and-nurses-services/` **LOADED-OK**
- **Contact:** 416-392-8579 (from the program page)
- **Currency evidence:** page **Date Modified: January 21, 2026**; live intake phone line and a
  described current 6-step intake process.
- **Confidence:** **high** — explicit 18+ eligibility with a quoted disability clause, named intake
  line, recent modified date.
- **Modality + provenance:** municipal. Found on the City's disability index page under "Personal Support".
- **New?** **YES.** Not in inventory. **This fills the open `homemaking_support` checklist cell.**

### Every Child Belongs (Special Needs Resourcing in licensed child care)
- **What it is:** Free resource-consultation service that puts a specialist into a child's licensed
  child care program to build and run an individualised support plan, and trains the centre to be
  inclusive.
- **Who runs it:** City of Toronto Children's Services (municipal / CMSM function), delivered through
  five contracted agencies.
- **Catchment:** City of Toronto — children enrolled in Toronto licensed child care (centre-based or
  licensed home child care).
- **Disability hook (VERBATIM):** the service is for "children with extra support needs", and the
  page states **"The term 'extra support needs' refers to 'special needs'"**. "Each child care program
  has access to an Every Child Belongs Resource Consultation Staff who works with the child care
  program and family to develop strategies and carry out individualized support plans for a child."
- **Ages:** child-care age range (0–12 in licensed care); not separately stated on the page.
- **Cost / value:** no fee to the family — it is attached to the child care program, not billed.
- **How to apply:** if the child is already in licensed care, ask the centre Supervisor or the Home
  Visitor from the home child care agency to "make a request for service". If not yet in a program,
  go through the **SmartStart Hub**.
- **Delivering agencies (named on the City page):** Centennial Infant and Child Centre · Holland
  Bloorview Kids Rehab (Play and Learn site) · Holland Bloorview Kids Rehab (Scarborough site) ·
  Silver Creek Centre for Early Learning & Development · Yes I Can Nursery School
- **URLs:** `https://www.toronto.ca/community-people/children-parenting/children-programs-activities/licensed-child-care/services-for-children-with-extra-support-needs/` **LOADED-OK**
- **Contact:** SmartStart Hub 1-833-575-KIDS (5437); Resource Consultation Staff contact is listed on
  each child care centre's registry page.
- **Currency evidence:** page **Date Modified: May 14, 2026**; five currently-named delivery agencies.
- **Confidence:** **high**
- **Modality + provenance:** municipal. Search "City of Toronto Children's Services Special Needs Resourcing … Ontario" → City page.
- **New?** **YES.** Not in inventory. This is a significant municipal disability program for the 0–12
  cohort and we carry nothing like it for Toronto.
- **Knock-on:** **three of the five delivery agencies are not in the inventory** — Centennial Infant
  and Child Centre, Silver Creek Centre for Early Learning & Development, Yes I Can Nursery School.
  Flagging for the org-tier verifier (Holland Bloorview is already carried).

### Wheel-Trans Travel Training (TTC)
- **What it is:** Free one-to-one training, up to four sessions with a trainer who rides with you, to
  learn to use the TTC's conventional bus/streetcar/subway system independently.
- **Who runs it:** Toronto Transit Commission, Wheel-Trans — Family of Services (municipal agency)
- **Catchment:** Toronto (TTC service area)
- **Disability hook (VERBATIM):** "for all Wheel-Trans customers who are required to take conventional
  transit" — i.e. eligibility is derivative of Wheel-Trans registration, which is itself disability-tested.
  Program goal: "to support customers who want to learn how to travel safely and independently on the
  TTC's conventional system."
- **Ages:** not restricted on the page (any Wheel-Trans customer)
- **Cost / value:** free. Up to four individual accompanied sessions covering trip planning,
  wayfinding, PRESTO use, boarding, accessibility features, problem-solving.
- **How to apply:** email traveltraining@ttc.ca or call 416-472-2393
- **URLs:** parent `https://www.ttc.ca/accessibility` **LOADED-OK**;
  child `https://www.ttc.ca/wheel-trans/family-of-services/travel-training` **LOADED-OK**
  (child page also serves a Travel Training Brochure 2.38 MB + Handbook 6.85 MB)
- **Contact:** traveltraining@ttc.ca · 416-472-2393
- **Currency evidence:** "Since 2017 … over 700 Travel Training sessions" (TTC *Access* newsletter,
  Summer 2025 issue is live on ttc.ca); live booking email + phone on the current page.
- **Confidence:** **high**
- **Modality + provenance:** municipal. ttc.ca/accessibility → Family of Services → Travel Training.
- **New?** **YES.** We carry Wheel-Trans itself but not this. It is the operationally important one
  for families being moved off door-to-door service onto Family of Services conditional trips.

### Front or Side Door Garbage Collection (assisted waste collection)
- **What it is:** The City collects garbage/recycling/organics from the resident's door instead of the
  curb, for residents who cannot move bins to the curb.
- **Who runs it:** City of Toronto, Solid Waste Management Services (municipal)
- **Catchment:** City of Toronto curbside-collection households
- **Disability hook:** listed by the City itself under "City Services for People with Disabilities"
  (Home-Related Support). "For Toronto residents who need help getting garbage and recycling bins to
  the curb. An application must be signed by your physician." The physician sign-off is the disability test.
- **Ages:** not restricted
- **Cost / value:** free (no fee published; it is an accommodation to standard collection)
- **How to apply:** application form via 311; must be signed by the applicant's physician
- **URLs:** parent (City disability index) **LOADED-OK**;
  child `https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cvfgCAA&searchTerm=side%20door` — **JS-only** → NEEDS BROWSER
- **Contact:** 311 (311 / 416-392-CITY outside Toronto)
- **Currency evidence:** currently linked from the City's live disability services index; a live 311
  service-request path.
- **Confidence:** **high** that it exists and is disability-gated; **medium** on the exact published
  eligibility wording and form route until the 311 article is read in a browser.
- **Modality + provenance:** municipal. City disability index → "Front or Side Door Garbage Collection program".
- **New?** **YES.** Not in inventory. Small program, but it is a recurring real-world ask from families
  with a wheelchair user or a post-surgical member, and nobody thinks to look for it.

### TTC "Please Offer Me a Seat" program
- **What it is:** A free button/card a rider displays to request a priority seat without having to
  explain or disclose their condition.
- **Who runs it:** Toronto Transit Commission (municipal agency)
- **Catchment:** TTC system, Toronto
- **Disability hook (VERBATIM):** for "customers with a disability, customers who are pregnant, or
  customers who are elderly." The page states users "are not required to explain why they need a seat"
  and that participation "is completely voluntary."
- **Ages:** not restricted
- **Cost / value:** free
- **How to apply:** ask a Customer Service Agent or a Collector Booth at any TTC station for a button or card
- **URLs:** parent `https://www.ttc.ca/accessibility` **LOADED-OK**;
  child `https://www.ttc.ca/accessibility/Easier-access-on-the-TTC/TTCs-Please-Offer-Me-a-Seat-Program` **LOADED-OK**
- **Contact:** TTC Customer Service `https://www.ttc.ca/customer-service/contact-us`
- **Currency evidence:** live page in the current accessibility tree; originated under the TTC
  2018–2022 Corporate Plan and still published.
- **Confidence:** **high** on existence and eligibility; the page carries no recent date stamp, so
  **medium** on "actively distributed" — worth one confirmation call.
- **Modality + provenance:** municipal. ttc.ca/accessibility.
- **New?** **YES.** Distinct from the TTC Support Person Assistance Card we already carry (that one
  is about a companion riding free; this one is about the rider's own seating).

---

## ===== MEDIUM CONFIDENCE =====

### Adult Day Programs (City of Toronto)
- **What it is:** Weekday social/recreational day program with meals and wellness education, run by
  the City inside three of its long-term care homes; explicitly framed as caregiver respite.
- **Who runs it:** City of Toronto, Seniors Services & Long-Term Care (municipal)
- **Catchment:** Toronto; Ontario residency + valid Ontario Health Card required
- **Disability hook (VERBATIM eligibility):** "Have assessed needs which can be met by the program";
  "Caregiver assessed and in need for regular periods of respite"; "Be self-medicating"; "Able to
  weight-bear and require no more than one-person assistance with transferring"; "Not active
  exit-seeking or high-risk behaviours"; "Must not require heavy physical care or have severe
  cognitive impairment."
- **Ages:** **no minimum age published.** The page frames it as "seniors living in the community."
  This is the open question — see below.
- **Cost / value:** not published on the page
- **How to apply:** assessment required; a Day Program agreement must be signed before first attendance
- **Locations / contacts (all from the program page):** Bendale Acres (Scarborough) 416-397-7020 ·
  Katie.Paterson@toronto.ca | Cummer Lodge (North York) 416-392-9502 · Stefania.Ramirez@toronto.ca |
  Kipling Acres (Etobicoke) 416-392-2299 · Tony.Disepolo@toronto.ca
- **URLs:** `https://www.toronto.ca/community-people/children-parenting/seniors-services/seniors-recreation-and-things-to-do/adult-day-programs/` **LOADED-OK**
- **Currency evidence:** page **Date Modified: May 12, 2026**; three named staff contacts with
  individual City email addresses.
- **Confidence:** **medium** — it is unambiguously a real, current, City-run respite service and the
  City lists it under services for people with disabilities, but the published text is seniors-framed
  and states no minimum age. **Unsettled:** whether a 45-year-old with an acquired brain injury or
  early-onset dementia can be admitted. One call to any of the three named contacts settles it.
- **Modality + provenance:** municipal. City disability index → "Adult Day Programs".
- **New?** **YES.** Not in inventory. Touches the `respite_provider` cell at the municipal tier.

### Adapted & Inclusive Recreation Services — bookable sub-services not captured by the AIS row
We already carry "Adapted and Inclusive Recreation Services (AIS)". These are **separately bookable,
separately priced, separately gated** services underneath it that a single AIS row will not surface.
Recommend they enrich the existing row rather than become new rows — but they must be captured.
- **Snoezelen multi-sensory room** — Agincourt Recreation Centre, 31 Glen Watford Dr., Scarborough.
  **$8.50 per 45-minute session**, book min. 48 hours ahead, 24-hour cancellation or you are charged.
  Phone 416-395-6128.
- **Therapeutic pool & fitness access, York Recreation Centre** (416-392-9675) — pool therapy Mon/Fri
  2:45–3:45 p.m.; fitness therapy Mon–Fri 9:20–10:50 a.m. **Gated by medical documentation:** requires
  documentation from a regulated practitioner confirming the disability/injury and prescribing the
  activity. Drop-in, no booking.
- **Sledge (adaptive skating) loan** — free public use at leisure skates; request via the AIS hotline
  416-395-6128 or **aiscw@toronto.ca**, minimum **10 business days** notice.
- **Aquatic chairs, lift chairs, portable lift with sling** (portable lift at Douglas Snow Aquatic
  Centre); warm-water pools 88–92°F.
- **AIS membership is a prerequisite** for adapted activities and must be **renewed every year** by
  resubmitting the Participant Information Package. Contact the hotline **at least four weeks before
  registration**. That four-week lead time and the annual renewal are the two operational facts most
  likely to burn a family, and neither is in our row.
- **Inclusive Support Worker limits (published):** max **two weeks per child** for summer camps
  citywide; **one recreation activity per season**; **not available** evenings/weekends in summer, at
  museum camps, at Creative Arts Centre activities, or where 1:1 behavioural/personal/medical support
  is needed — in which case "Individuals who require 1:1 support due to personal care needs, intense
  behavioural support and/or medical care … will be required to arrange for an external support staff"
  (may be agency staff, a family member, or a volunteer aged 14+; an external support agreement must be completed).
- **URLs:** `.../city-services-for-people-with-disabilities/accessible-recreation/` **LOADED-OK**
  (Date Modified **September 25, 2025**); `.../accessible-recreation-facilities-equipment/`
  **LOADED-OK** (Date Modified **April 7, 2026**)
- **Contact:** AIS hotline 416-395-6128 · aiscw@toronto.ca
- **Confidence:** high on the facts; **medium** on whether they are rows or row-depth — verifier's call.
- **New?** The parent program is carried; **all of the above detail is new.**

### SmartStart Hub (Toronto) = Surrey Place
- **What it is:** Ontario's single front door for families seeking child development services; Toronto's
  designated Hub.
- **Who runs it:** Surrey Place (already an inventory org) holds the SmartStart Hub designation for
  Toronto; Children's Treatment Centres hold it elsewhere. Provincial program, **local designated agent**.
- **Catchment:** Toronto
- **Disability hook:** entry point "to services and supports offered by agencies that serve children
  with extra support needs"
- **Ages:** "birth until the age of 19, or up to age 21 if they are in school and living in Ontario"
- **Cost / value:** free
- **How to apply:** call **1-833-575-KIDS (5437)**
- **URLs:** City page (above) **LOADED-OK**; `https://www.ontario.ca/page/smartstart-hubs-guidelines` (provincial, indexed)
- **Currency evidence:** cited as the current referral route on a City page modified 2026-05-14
- **Confidence:** **medium-high** — the Toronto-Hub-is-Surrey-Place mapping came from search
  synthesis rather than a Surrey Place page I loaded myself. Verifier should confirm on surreyplace.ca.
- **Modality + provenance:** municipal. City "extra support needs" page → SmartStart Hub.
- **New?** Surrey Place is carried as an org; **the SmartStart Hub designation and the 1-833 number are
  not.** This settles the `smartstart_or_child_access` cell.

### TTC Community Bus (routes 400–406)
- **What it is:** Fixed-route, fully accessible neighbourhood bus linking shops, community centres,
  health facilities and seniors' residences, with flag-anywhere-along-the-route boarding.
- **Who runs it:** TTC, within the Wheel-Trans Family of Services (municipal agency)
- **Catchment:** six named corridors — 400 Lawrence Manor · 402 Parkdale · 403 South Don Mills ·
  404 East York · 405 Etobicoke · 406 Scarborough-Guildwood
- **Disability hook:** **weak by eligibility, real by design.** The page says "Anyone can ride a
  Community Bus — not just Wheel-Trans customers" and Wheel-Trans registration is not required. It sits
  inside the Wheel-Trans Family of Services and is the low-barrier option for riders with mobility
  limitations who cannot manage a regular route.
- **Cost / value:** standard TTC fare
- **How to use:** fixed schedule, no advance booking; board at stops or flag anywhere on the route
- **URLs:** `https://www.ttc.ca/wheel-trans/learn-more-about-community-bus` **LOADED-OK**
- **Currency evidence:** **Route 406 Scarborough-Guildwood launched June 24, 2025** as a nine-month
  pilot (Tue–Thu, 9:30 a.m.–6 p.m., Scarborough Centre ↔ Guildwood GO).
- **Confidence:** **medium** — real and current, but the open-to-all eligibility makes it arguably
  routing knowledge rather than a disability row. **Also note the 406 pilot was nine months from
  June 2025, so it expired around March 2026 — its current status is unconfirmed.**
- **Modality + provenance:** municipal. ttc.ca/accessibility → Community Bus.
- **New?** **YES**, not in inventory.

---

## ===== LOW / PROBABLY OUT (recorded so nobody re-hunts them) =====

### Emergency Energy Fund (EEF) — City of Toronto
Live on the homeowners page (parent modified 2026-03-23). Covers reconnection, disconnection
prevention and energy arrears (hydro/gas/oil). Eligibility as published is **"Low-income Toronto
residents"** — **no disability hook**. Per the scope rule this is routing knowledge, not a row.
Flagging only because it sits one click from programs we do carry and a verifier may wonder why it's absent.

### Ontario Works home-cost reimbursements — City of Toronto
Home Energy Conservation Costs (one-time, up to **$50**: caulking, weather-stripping, insulation, flow
restrictors) and Home Safety Costs (smoke alarm up to **$25**, CO detector up to **$50**). Route:
"Speak to your Ontario Works caseworker." Gated on OW receipt, not disability. These are OW
discretionary items and plausibly belong as depth on the TESS row rather than as rows.

### "Applying for ODSP through Ontario Works" — City of Toronto
Not a distinct program; it is the City's description of its caseworker role in the ODSP Disability
Determination Package. Useful **depth on the Toronto Employment & Social Services row**: caseworkers
distribute the DDP; health care providers complete the medical forms **at no cost**; forms can be
submitted digitally by the provider; **expedited processing if previously approved for ODSP**.
Contacts: Disability Adjudication Unit 416-326-5079 / 1-888-256-6758; DAU, Box B18, Toronto ON M7A 1R3;
Health Care Connect 1-800-445-1822. URL **LOADED-OK**, Date Modified **April 17, 2025**.

### Toxic Taxi / Accessible Park Washrooms Map
Both listed by the City under services for people with disabilities. Toxic Taxi is free household
hazardous waste pickup (min. quantity thresholds) — no disability gate. The washroom map is
informational. Neither is a row.

---

## ===== SCOPE NOTE =====
Per the inventory instruction I did **not** sweep the City's grant streams that fund community
organisations (Community Investment Funding, Access & Equity grants, Toronto Arts Council). Those are
funder-tier and the province-wide funder register is already built. One line, as instructed.


---

# ===== MERGED: SUB-AGENT RETURNS (same municipal modality) =====

Both sub-agents ran the municipal modality on surfaces I delegated, and both filed their own full
records. Their candidate blocks are reproduced below **verbatim and in full** so this file is the
single consolidated municipal findings file for Toronto. Source files kept alongside:
`01_municipal_sub_ops.md` (55.7 KB) and `01_municipal_sub_tpl_tph.md` (46.8 KB).

**De-duplication against my own finds above — read this before counting:**
- **Homemakers and Nurses Services** appears in my section AND in sub-agent B's. **One entity.** We
  reached it by different paths and independently transcribed the same verbatim disability clause and
  the same 416-392-8579 intake line. Treat the duplication as corroboration, not as two rows.
- **Front or Side Door garbage/waste collection** appears in mine and in B's. **One entity**, and we
  were both blocked by the same JS-only 311 article — **one** NEEDS BROWSER item, not two.
- **Adult Day Programs** appears in mine and in B's, and both of us flagged the same open question
  (no published minimum age).
- **Surrey Place / 1-833-575-KIDS** is reached in my section via the child-care/SmartStart route and
  in sub-agent A's via the Toronto Public Health service-transfer route. Same entity, two directions.

---

## ----- Sub-agent B: City operations · parking · paramedic · shelter & housing · snow -----

### FINDS

#### Toronto Paramedic Services — Community Paramedicine Program
- **What it is:** A City-run paramedic program that sends community paramedics into people's homes for non-emergency assessment, chronic-disease coaching, system navigation, vaccination and referral, plus a sub-program that builds first-responder care plans for medically complex children.
- **Who runs it:** Toronto Paramedic Services, a City of Toronto division (single-tier municipal).
- **Catchment:** Complex Care Cases eligibility states the client "Lives within the City of Toronto ('M' postal code)." Program page describes city-wide service.
- **Disability hook (quoted):**
  - Program: "provides community based medical care, referrals and system navigation to seniors and vulnerable individuals through home visits, remote consultations and wellness clinics."
  - Complex Care Cases (CCC): "identify clients (usually children) living in the community who have medically complex care requirements"; "Every client is issued a specialized treatment plan (also known as an Emergency Information Sheet) which provides guidance to family members, caregivers, and first responders in the event of a medical emergency requiring a 911 response." Eligibility bullets: lives in Toronto 'M' postal code; "Complex treatment requirements outside standard paramedic scope"; "Non-standard hospital destination needs."
  - CPLTC: "supporting clients who are eligible for or awaiting placement within a long-term care home… create or enhance the clients' connections and supports while they await long-term care placement."
  - Home Visit: "Typically referrals are responded to within one to three business days."
  - Targeted Street Outreach: "Weekly joint visits with Streets-to-Homes workers"; Naloxone kit distribution through "The Works."
- **Ages:** No published age floor or ceiling. CCC is explicitly paediatric-weighted ("usually children"). CPLTC skews older but is not published as 65+ only. **In scope.**
- **Cost / value:** Free (City-delivered paramedic service; no fee published).
- **How to apply:** Third-party referral or self/caregiver referral. "The Community Paramedicine program also receives referrals directly from third party sources, including local hospitals, primary care, community agencies, allied emergency services, as well as clients and caregivers." CREMS referrals originate from paramedics on a 911 call. CCC referrals come "directly from either the Hospital for Sick Children Complex Care team or through the HCCSS Care Coordinator" (now Ontario Health atHome).
- **URLs:**
  - Parent: https://www.toronto.ca/community-people/public-safety-alerts/community-safety-wellbeing-programs/community-paramedicine-program/ — **LOADED-OK**
  - Child (311 KB, home visits): https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cw0BCAQ — **JS-only** (returns the 311 shell)
  - Child (311 KB, CREMS): https://www.toronto.ca/311/knowledgebase/kb/docs/articles/toronto-paramedic-services/program-development-and-service-quality/community-safeguard-services/community-paramedicine-programs/community-referrals-by-emergency-medical-services-crems-paramedic-referrals.html — **JS-only**
  - Budget: https://www.toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261037.pdf (2026 Budget Notes, Toronto Paramedic Services) — not fetched (PDF), listed as currency corroboration lead
- **Contact:** cphome@toronto.ca · 416-397-4322 (option 1) · Fax 416-696-3500. Homebound vaccination: homevaccination@toronto.ca · 416-397-4322 (option 2). All from the Community Paramedicine Program page.
- **Currency evidence:** Page carries the current Homebound Vaccination seasonal statement — "This program is seasonal and runs from October to March each year" — and names Ontario Health atHome (the post-2025 HCCSS successor), i.e. the page has been maintained past the 2025 rename. A 2026 Budget Notes PDF exists for the division.
- **Confidence:** **HIGH** — City division, named contacts, structured sub-programs, current org names.
- **Modality + provenance:** WebSearch (toronto.ca-scoped) "Toronto Paramedic Services Community Paramedicine program Ontario" → program page → WebFetch.

---

#### Habitat Services (Mental Health Program Services of Metropolitan Toronto) — Habitat Services Subsidy Program
**This is the answer to the residential care subsidy / domiciliary hostel question in the brief.** Toronto does not run a program called "Residential Care Subsidy" or "Domiciliary Hostel." Its functional equivalent — subsidised boarding-home/rooming-house living with support for adults with serious mental illness — is delivered by Habitat Services under a legal agreement with the City, jointly funded by the City and the Ministry of Health.
- **What it is:** A subsidy program that contracts with private and non-profit boarding-home and apartment landlords across Toronto so that adults with mental illness can live there at a fixed, income-tested rent with support and City monitoring.
- **Who runs it:** Mental Health Program Services of Metropolitan Toronto, operating as Habitat Services — a non-profit under agreement with the City of Toronto (Toronto Shelter and Support Services / Housing Secretariat lineage), jointly funded with the Province.
- **Catchment (source's words):** "Habitat Services funds and monitors 45 boarding homes and 31 apartment units at sites across the City of Toronto." Applicant must be "living/staying or planning to live/stay in Toronto."
- **Disability hook (quoted):** Applicants must "be 16 years of age or older, have mental health and/or addictions concerns, qualify for a housing subsidy under the criteria set by the Ministry of Health, and must be willing to accept some level of support from the housing provider." Council's own framing: payments are for "housing and supports for psychiatric consumer survivors living in Habitat Services contracted boarding or rooming houses."
- **Ages:** 16+. No upper limit published. **In scope.**
- **Cost / value:** "Tenants who receive benefits from the Ontario Disability Support Program (ODSP) pay $543.30 per month, while tenants in receipt of Ontario Works (OW) pay $356.72 per month." Other income sources pay "a rate that is calculated as a percentage of income." Applicants ineligible for subsidy pay "individually negotiated rent." Boarding homes "provide meals, 24-hour staffing, and housekeeping services." Council record: City payments "up to $11.099 million gross and $1.885 million net in 2019 and $11.099 million gross and $2.220 million net in 2020," plus "$9.214 million annually in 2019 and 2020" received from the Ministry of Health and Long-Term Care for the same purpose.
- **How to apply:** Not direct. "All referrals to Habitat-funded housing must be made through The Access Point office." The Access Point takes professional referrals and self-referrals and uses a Coordinated Access Referral Form; it "receives referrals from over 100 sources, including hospitals, community mental health agencies and shelters."
- **URLs:**
  - Parent: https://habitatservices.org/ — **LOADED-OK**
  - Child: https://habitatservices.org/intake-and-referral/ — **LOADED-OK**
  - Child: https://habitatservices.org/for-tenants/ — **404**
  - City funding page naming Habitat: https://www.toronto.ca/services-payments/grants-incentives-rebates/housing-homelessness-grants/supportive-housing-grants/ — **LOADED-OK**
  - Council item: https://secure.toronto.ca/council/agenda-item.do?item=2019.EC6.10 — **403** direct; **LOADED-OK** via https://r.jina.ai/https://secure.toronto.ca/council/agenda-item.do?item=2019.EC6.10
  - 211 record: https://211central.ca/record/69795770/ — not fetched (search-surfaced only)
- **Contact:** Habitat Services (416) 537-2721 · info@habitatservices.org (habitatservices.org). The Access Point 416-640-1934 (habitatservices.org intake page).
- **Currency evidence:** City Supportive Housing Grants page lists "Mental Health Program Services of Metropolitan Toronto" operating the "Habitat Housing Access Project" for the **April 1, 2025 to March 31, 2028** funding term; that page **last modified April 13, 2026**. Current tenant rent figures ($543.30 ODSP / $356.72 OW) are published on the live intake page. Council decision dated **July 16, 17 and 18, 2019**.
- **Confidence:** **HIGH** on existence, eligibility, rent amounts and City funding relationship. **MEDIUM** on whether a distinct "Personal Needs Allowance" line still exists — the Habitat pages do not mention one (see Verified Absences).
- **Modality + provenance:** WebSearch "Toronto Habitat Services supportive housing rent supplement mental health Ontario" → toronto.ca Supportive Housing Grants + habitatservices.org; council corroboration via toronto.ca-scoped search then r.jina.ai.

---

#### City of Toronto Homemakers and Nurses Services (HMNS)
- **What it is:** A City-funded, agency-delivered in-home homemaking service (housekeeping, laundry, shopping, meal prep) for low-income Toronto residents whose disability or health condition stops them doing those tasks.
- **Who runs it:** City of Toronto, Seniors Services and Long-Term Care division, delivered "through community agency contracts" (single-tier municipal).
- **Catchment:** Applicant must "live in a self-contained unit within the City of Toronto" / be a "Toronto resident in self-contained housing."
- **Disability hook (quoted):** Applicants must have "a physical disability or mental condition that a physician confirms, in writing, is not expected to improve; OR are sixty-five years of age or over and have a sustained or periodic impairment." Also must be "unable to carry out homemaking tasks that are necessary to maintain independence, health and well-being," "have stable medical and/or mental health status and be compliant with a medically recommended treatment plan," "be able to self-direct their care," and "be unable to access homemaking assistance through other formal or informal supports."
- **Ages:** "18 years of age or over (priority is given to applicants who are seniors)." **Under-65 adults with a physician-confirmed permanent disability are explicitly eligible — the 65+ clause is an alternative route, not a gate.** In scope.
- **Cost / value:** Income and liquid-asset tested ("Limited income and liquid assets per financial assessment"). No fee schedule published on the page.
- **How to apply:** Contact the program → phone screening by an intake caseworker → home visit assessment → approval → agency placement → ongoing reassessment. There is a wait list.
- **URLs:**
  - Parent: https://www.toronto.ca/community-people/children-parenting/seniors-services/seniors-health-services/homemakers-and-nurses-services/ — **LOADED-OK**
  - Sibling index: https://www.toronto.ca/community-people/children-parenting/seniors-services/seniors-health-services/ — not fetched
  - 311 KB: https://www.toronto.ca/311/knowledgebase/kb/docs/articles/long-term-care-homes-and-services/resident-care-and-services/homemakers-and-nurses-services-program-hmns.html — **JS-only** (not fetched to text)
  - Disability hub that surfaced it: https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/ — **LOADED-OK**
- **Contact:** 416-392-8579 (program page); ltc-comm@toronto.ca and 3-1-1 (search-surfaced 311 article).
- **Currency evidence:** Program page **last modified January 21, 2026**.
- **Confidence:** **HIGH** — explicit disability eligibility prose, explicit 18+ age floor, City phone number, recent last-modified date.
- **Modality + provenance:** Surfaced by the City's own "City Services for People with Disabilities" hub page (listed under "Personal Support"), then toronto.ca-scoped WebSearch → WebFetch. Note: this sits in Seniors Services & LTC, i.e. **adjacent to my four assigned areas** — flagging so it is not dropped between sub-agents.

---

#### On-Street Accessible Parking Space designation + Toronto's municipal accessible-parking exemptions
- **What it is:** Two distinct City services that sit on top of the province's Accessible Parking Permit: (a) Transportation Services will install a designated accessible parking space on the street in front of a permit holder's home, and (b) Toronto's own by-law gives permit holders free metered parking and exemptions from posted time limits and permit-parking requirements.
- **Who runs it:** City of Toronto Transportation Services (space designation, via 311 and Toronto Municipal Code Ch. 903 "Parking for Persons with Disabilities"). The **permit itself is provincial (ServiceOntario)** — neither City page states an issuer, and the City page only cites "the Ontario Highway Traffic Act and the Revised Regulations of Ontario 1990, Reg. 581." Treat the City's role as designation + exemption + enforcement, not issuance.
- **Catchment:** City of Toronto streets. "An on-street parking space bounded on either side by an official accessible parking permit sign constitutes a designated accessible parking space."
- **Disability hook (quoted):** To request a space in front of your home you must "Have a valid permanent Accessible Parking Permit, Live at the address where the space is requested, Have no available off-street parking (for example, no driveway, garage or parking pad)." Non-drivers: "If you do not drive, you must provide confirmation from the Toronto Transit Commission (TTC) that you are a regular Wheel-Trans user." Permit rules: "Accessible Parking Permits are issued to the individual with the disability, the permit privileges are not transferable"; the permit "is not valid when displayed on a vehicle and the vehicle is not being used to pick up, drop off or transport the holder of the permit named therein."
- **Ages:** None published. In scope.
- **Cost / value:** Space designation is free (a 311 service request). Exemptions have real cash value: a permit holder "may park at on-street parking meters, parking machines or mobile only zones without depositing a payment during the hours of legal operation," and is exempt from "Signed prohibited parking areas (this includes time restricted areas only between the hours of 10 a.m. to 3 p.m.)," "Signed on-street permit parking areas or streets," and "signed parking limits such as one-hour and two-hour maximums" — all "for a period not to exceed a maximum of 24 hours."
- **How to apply:** "Contact 311 to submit a service request to install, modify or remove an on-street accessible parking space." City staff then conduct a site investigation; changes affecting a larger street area can require Council approval.
- **URLs:**
  - Parent: https://www.toronto.ca/services-payments/streets-parking-transportation/sidewalk-tours-wayfinding/accessible-streets/accessible-parking-permits/ — **LOADED-OK**
  - Child (311 KB, exemptions/responsibilities): https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cwQ6CAI — **LOADED-OK** (this one rendered)
  - Child (311 KB, static mirror): https://www.toronto.ca/311/knowledgebase/kb/docs/articles/transportation-services/district-transportation-services/traffic-operations/permits-accessible-parking-permits-parking-exemptions-and-holder-responsibilities.html — **JS-only**
  - By-law: https://www.toronto.ca/legdocs/municode/1184_903.pdf (Municipal Code Ch. 903, Parking for Persons with Disabilities) — not fetched (PDF)
  - Sample delegated staff report: https://www.toronto.ca/legdocs/mmis/2025/te/bgrd/backgroundfile-254580.pdf ("Accessible Parking Space - Riverdale Avenue (Non-Delegated)") — not fetched (PDF)
- **Contact:** 311 (416-338-0889 from outside Toronto; TTY via 711 relay).
- **Currency evidence:** Accessible Parking Permits page **last modified July 3, 2026**. A 2025 Toronto East York Community Council staff report on an individual accessible parking space designation exists (backgroundfile-254580), showing the designation pipeline is live.
- **Confidence:** **HIGH** on the City services; **MEDIUM-HIGH** on the City-vs-ServiceOntario split — I could not find a toronto.ca sentence naming ServiceOntario as issuer, so that half is inference from the absence plus the Reg. 581 citation. Flag for a browser check.
- **Modality + provenance:** toronto.ca-scoped WebSearch "City of Toronto accessible parking permit on-street designated space Ontario" → two pages → WebFetch.

---

#### Toronto Community Crisis Service (TCCS)
- **What it is:** A free, city-wide, 24/7 non-police mobile mental-health crisis response — trained crisis workers dispatched in pairs to mental health crises and wellness checks, with follow-up.
- **Who runs it:** City of Toronto (Community Safety and Wellbeing), delivered by four community anchor partners with Findhelp | 211 as dispatch (single-tier municipal).
- **Catchment:** "city-wide"; "TCCS supports Toronto residents 16 years of age or older."
- **Disability hook (quoted):** "provides free, confidential, in-person mental health supports city-wide from mobile crisis worker teams"; "a non-police-led, community-based, client focused, and trauma-informed response to mental health crisis calls and wellness checks."
- **Ages:** "16 years of age or older." No ceiling. **In scope.**
- **Cost / value:** "free, confidential." Supports "can include food, clothing, harm-reduction supplies, referral to shelter beds, transport to hospital and more," plus post-crisis follow-up and connection to ongoing case management.
- **How to apply:** "Call 211 to be Connected to TCCS," 24/7. TTY 1-888-340-1001.
- **URLs:**
  - Parent: https://www.toronto.ca/community-people/public-safety-alerts/community-safety-wellbeing-programs/toronto-community-crisis-service/ — **LOADED-OK**
  - Child: .../tccs-when-to-call/ — not fetched
  - Child: .../community-partners-toronto-community-crisis-service/ — not fetched
  - 311 KB: https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001UtFpCAK — not fetched
- **Contact:** 211 · TTY 1-888-340-1001 (City TCCS page). Anchor partners: Taibu Community Health Centre, 2-Spirits, CMHA Toronto, Gerstein Crisis Centre.
- **Currency evidence:** Live Service Dashboard tile on the page dated **December 2025**; program is post-pilot and citywide (Executive Committee adopted citywide expansion after year one).
- **Confidence:** **HIGH** — City page, published age floor, single access number, current dashboard.
- **Modality + provenance:** toronto.ca-scoped WebSearch "Toronto Community Crisis Service…" → WebFetch. Not in the already-carried list.

---

#### Streets to Homes (S2H) — including the Multi-Disciplinary Outreach Team (M-DOT)
- **What it is:** The City's 24/7 street outreach and housing-follow-up service for people sleeping outdoors, with an embedded mental-health outreach team and harm reduction.
- **Who runs it:** City of Toronto, Toronto Shelter and Support Services, with funded partner agencies (single-tier municipal).
- **Catchment:** Toronto-wide. Partners split the city: Albion Neighbourhood Services (west — Etobicoke, Parkdale), Salvation Army Gateway (centre/east — East York, central Toronto, Rosedale Valley Road), Agincourt Community Services (North York, Scarborough), YMCA (youth 16–24 citywide), NaMeRes, M-DOT.
- **Disability hook (quoted):** the program offers "mental health supports through the Multi-Disciplinary Outreach Team (M-Dot)" and provides "harm reduction supplies and harm reduction services"; follow-up workers "provide referrals to other supports, including longer-term case management, health care providers and harm reduction supports."
- **Ages:** "people who are 16 years or older and are sleeping outside." **In scope.**
- **Cost / value:** Free.
- **How to apply:** "To access Streets to Homes outreach services for yourself or someone in need, call 311." Or walk in to SHARC (Streets to Homes Assessment and Referral Centre), 129 Peter St., 24/7.
- **URLs:**
  - Parent: https://www.toronto.ca/community-people/housing-shelter/homeless-help/streets-to-homes-street-outreach-support-program/ — **LOADED-OK**
  - Child (funding/partners): https://www.toronto.ca/services-payments/grants-incentives-rebates/housing-homelessness-grants/client-case-management-street-outreach/ — not fetched
- **Contact:** 311; SHARC, 129 Peter St., open 24/7 (program page).
- **Currency evidence:** Page **last modified July 4, 2026**.
- **Confidence:** **MEDIUM-HIGH** — the program is unambiguous and current; the disability hook is a named mental-health team inside a homelessness program rather than a disability eligibility test. Carry it as a routing/access row, not an entitlement row.
- **Modality + provenance:** toronto.ca-scoped WebSearch → WebFetch.

---

#### Eviction Prevention in the Community (EPIC)
- **What it is:** A referral-only City case-management program that intervenes when a low-income household is about to be evicted — financial-support applications, navigation of legal/health/housing services, and a longer-term housing stability plan.
- **Who runs it:** City of Toronto (launched March 2017 by Shelter, Support and Housing Administration; now Toronto Shelter and Support Services), "delivered through a network of community agencies and City staff."
- **Catchment:** Toronto; the page describes "geographic coverage and multiple access points" without naming catchments.
- **Disability hook (quoted):** **None on the City page.** The page says only "low-income households facing imminent risk of eviction" and refers to "community organizations working with vulnerable tenants." This fails the disability-hook bar as published.
- **Ages:** Not published.
- **Cost / value:** Free; assistance includes "applications for financial supports that could help prevent eviction and sustain housing" and "applying for rent-geared-to-income housing or other benefits."
- **How to apply:** No self-referral. Referral through Toronto Shelter Support Services, community legal clinics, Toronto Rent Bank, or The Housing Help Centre.
- **URLs:**
  - Parent: https://www.toronto.ca/community-people/housing-shelter/rental-housing-rights-information/understand-prevent-evictions/eviction-prevention-in-the-community-epic/ — **LOADED-OK**
  - Evaluation PDF: https://www.toronto.ca/wp-content/uploads/2018/10/8ea4-EPIC_Summary_Report_AODA.pdf — not fetched (PDF)
  - Delivery agency example: https://tngcommunityto.org/Programs-Services/Programs/Clinical-and-Case-Management/The-Eviction-Prevention-Intervention-in-the-Commun?cat=8578 — not fetched
- **Contact:** No direct number published; access is via the named referral partners.
- **Currency evidence:** Page **last modified December 3, 2025**.
- **Confidence:** **MEDIUM** on existence and currency; **LOW** as a disability row — no disability-specific eligibility prose exists on the City page. Recommend carrying as routing knowledge (a referral destination for a disabled tenant facing eviction), not as a disability program row, unless a browser pass finds a delivery-agency page with a disability stream.
- **Modality + provenance:** WebSearch "Toronto Eviction Prevention in the Community EPIC program Ontario" → City page → WebFetch.

---

#### Toronto Police Service — Vulnerable Persons Registry (VPR)
- **What it is:** A free, voluntary registry letting a person or their substitute decision-maker file de-escalation strategies, routines, physical description and emergency contacts so responding officers know how to interact with them.
- **Who runs it:** Toronto Police Service (local police service board, Toronto-only). **Not** a Toronto Paramedic Services program — the brief's "Vulnerable Persons Registry / Special Needs registry" under Paramedic Services does not exist; this is the Toronto instance.
- **Catchment:** Toronto Police Service jurisdiction (City of Toronto).
- **Disability hook (quoted):** "A voluntary database that provides important information to first responders about the issues that vulnerable members of the community might be coping with." Press coverage frames it as covering people with "emotional, psychological, medical, or other physical conditions" — but the TPS page itself does not publish a condition list, only who may register (the person, a parent or guardian, or someone with power of attorney).
- **Ages:** None published.
- **Cost / value:** Free (no fee published).
- **How to apply:** Complete an online or paper application → attend your local police division with government photo ID and guardianship documentation if registering someone else → email confirmation once verified.
- **URLs:**
  - Parent: https://www.tps.ca/services/vulnerable-persons-registry/ — **403** direct; **LOADED-OK** via https://r.jina.ai/https://www.tps.ca/services/vulnerable-persons-registry/
- **Contact:** VPR@tps.ca (TPS VPR page).
- **Currency evidence:** Page states registry entries expire after 2 years with TPS contacting registrants for renewal — a live operational rule. Caveat: a 2024 Toronto Ombudsman finding (CBC) reported only 305 registrations and that the service "failed to do its job," so the program is real but thinly used.
- **Confidence:** **MEDIUM** — entity and process verified; the disability eligibility prose is generic ("vulnerable members"), and there is a documented governance problem.
- **Modality + provenance:** WebSearch "Toronto Vulnerable Persons Registry paramedic services special needs registry Ontario" → tps.ca (403) → r.jina.ai.

---

#### Front or Side Door Waste Collection (accessible waste set-out)
- **What it is:** A Solid Waste accommodation that moves your garbage/recycling/organics pickup point from the curb to your front or side door when you cannot physically get bins to the curb.
- **Who runs it:** City of Toronto, Solid Waste Management Services (single-tier municipal).
- **Catchment:** City of Toronto curbside-collection households.
- **Disability hook (quoted):** The City's own "City Services for People with Disabilities" hub lists "Front or Side Door Garbage Collection program" under **Home-Related Support**. A third-party (Senior Toronto) summary states "The application must be signed by your physician." **I could not load a toronto.ca page carrying the eligibility prose verbatim** — the 311 knowledge-base article is JS-only and the Solid Waste houses pages do not mention it.
- **Ages:** Not published.
- **Cost / value:** No fee found.
- **How to apply:** Via 311 — request a mail-out of the application form or print it from toronto.ca; the form requires a physician signature (per the third-party summary).
- **URLs:**
  - Hub listing it: https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/ — **LOADED-OK**
  - 311 KB: https://www.toronto.ca/311/knowledgebase/kb/docs/articles/solid-waste-management-services/collections-operations/daytime-collections/front-or-side-door-garbage-collection-applications-not-picked-up.html — **JS-only**
  - https://www.toronto.ca/services-payments/recycling-organics-garbage/houses/set-out-tips/ — **LOADED-OK**, no mention (last modified January 15, 2026)
  - https://www.toronto.ca/services-payments/recycling-organics-garbage/houses/ — **LOADED-OK**, no mention
  - https://seniortoronto.ca/content/front-or-side-door-garbage-collection — **DNS failure (ENOTFOUND)**; content only seen in the search snippet
- **Contact:** 311.
- **Currency evidence:** Listed on the current City disabilities hub. No dated City page for the program itself yet.
- **Confidence:** **LOW-MEDIUM** — the program exists (the City lists it as a disability service) but I have no City-hosted eligibility prose or application URL. **NEEDS BROWSER.**
- **Modality + provenance:** Found via the City's disabilities hub inventory, then two WebSearches; blocked by the JS-only 311 knowledge base.

---

#### Adult Day Programs at City-operated long-term care homes
- **What it is:** Weekday day programming with meals and personal care at three City-run LTC homes, explicitly structured to give the caregiver regular respite.
- **Who runs it:** City of Toronto, Seniors Services and Long-Term Care (single-tier municipal). Bendale Acres (Scarborough), Cummer Lodge (North York), Kipling Acres (Etobicoke).
- **Catchment:** "Have a valid Ontario Health Card number and be an Ontario resident."
- **Disability hook (quoted):** Program serves "individuals living in the community who are physically frail, have a cognitive impairment or are socially isolated." Eligibility bullets: "Caregiver assessed and in need for regular periods of respite, which can be met by the program"; "Able to weight-bear and require no more than one-person assistance with transferring"; "Must not require heavy physical care or have severe cognitive impairment"; "Not active exit-seeking or high-risk behaviours."
- **Ages:** **No age requirement is published on the page.** It sits under Seniors Services and is described in search summaries as serving seniors, so treat the practical population as older adults — but there is no published 65+ gate, so I am not excluding it.
- **Cost / value:** Not published on the City page. A search summary states "There is usually a fee to participate, and subsidies may be available" — unverified against a City fee schedule.
- **How to apply:** Contact the home directly. "A Day Program agreement must be signed for all new clients prior to the first attendance day."
- **URLs:**
  - Parent: https://www.toronto.ca/community-people/children-parenting/seniors-services/seniors-recreation-and-things-to-do/adult-day-programs/ — **LOADED-OK**
  - Related: https://www.toronto.ca/community-people/children-parenting/seniors-services/senior-caregiver-supports/ — not fetched
- **Contact:** Bendale Acres 416-397-7020 · Cummer Lodge 416-392-9502 · Kipling Acres 416-392-2299 (program page).
- **Currency evidence:** Page **last modified May 12, 2026**.
- **Confidence:** **MEDIUM** — verified page, verified contacts, published eligibility; but no published age band and no published fee, and it is likely de-facto 65+.
- **Modality + provenance:** Surfaced from the disabilities hub ("Adult Day Programs" under Recreational Activities) → toronto.ca-scoped WebSearch → WebFetch. **Adjacent lane** (Seniors Services), flagged so it is not dropped.

---

#### CMHA Toronto — Home For Good
- **What it is:** A staffed transitional housing residence on Broadview Ave for people with complex mental health, physical health and addiction needs moving out of shelters, hospitals or the justice system toward permanent housing.
- **Who runs it:** Canadian Mental Health Association Toronto, "in partnership with the City of Toronto"; the "Home For Good" funding stream is provincial (Ontario Ministry of Housing).
- **Catchment:** Toronto (Broadview Avenue site).
- **Disability hook (quoted):** provides "24-hour intensive case management services for people with complex needs, including those experiencing mental health, physical health, and addiction challenges."
- **Ages:** "clients aged 50 and above." **Partially in scope (50–65).**
- **Cost / value:** Not published in what I retrieved.
- **How to apply:** Not published in what I retrieved; CMHA Toronto intake.
- **URLs:**
  - https://cmhato.org/programs/home-for-good-innovative-housing/ — not fetched (search-surfaced only)
  - https://cmhato.org/news/home-for-good/ — not fetched
  - Provincial guideline: https://pub-greatersudbury.escribemeetings.com/filestream.ashx?documentid=719 (2017 Home For Good Program Guidelines, Ministry of Housing) — not fetched
- **Contact:** Not captured.
- **Currency evidence:** None dated captured.
- **Confidence:** **LOW** — I have not loaded the CMHA pages. This is a **lead**, not a find. Also note the brief's "Home for Good" is a provincial funding stream the City receives ($90M over 3 years to Toronto, ~1,880 households), not a City program with its own front door.
- **Modality + provenance:** WebSearch "\"Home for Good\" Toronto housing program supports Ontario".

---

#### John Howard Society of Toronto — Homes for Good (H4G)
- **What it is:** Housing assistance plus intensive follow-up support for men and male-identifying people who are homeless after a stay in a provincial institution.
- **Who runs it:** John Howard Society of Toronto.
- **Catchment:** Toronto.
- **Disability hook (quoted):** **None.** Eligibility is "30+ cumulative nights in a provincial institution within the past six months" plus homelessness — provincial institutions include correctional and psychiatric facilities, but no disability or mental-health eligibility prose is published. Fails the hook bar.
- **Ages:** "No age restrictions mentioned."
- **Cost / value:** Not published.
- **How to apply:** "Sign up on our waiting list" via online form.
- **URLs:** https://johnhoward.on.ca/toronto/h4g/ — **LOADED-OK**
- **Contact:** homesforgood@jhst.ca (program page).
- **Currency evidence:** None dated on the page.
- **Confidence:** **LOW** — **lead only, recommend NOT carrying.** No disability hook, no dated currency evidence.
- **Modality + provenance:** WebSearch "\"Home for Good\" Toronto housing program supports Ontario" (H4G surfaced as a name collision).

---

### NOT ROWS — but worth recording

#### Vehicle-for-Hire accessible service standards (Municipal Code Ch. 546) — a consumer right, not a benefit
Toronto's VFH by-law imposes parity duties that a wheelchair user can actually invoke: "the average wait time for accessible service must be the same as the average wait time for non-accessible taxicab service," and fares "cannot be higher than the lowest cost non-accessible service offered by the private transportation company." This is the substance behind "the Toronto Accessible Taxi program" in the brief — there is no separately named Toronto Accessible Taxi *program* for riders; there is a licensing class plus these standards.
- URLs: https://www.toronto.ca/legdocs/municode/toronto-code-546.pdf — **LOADED but unreadable** (WebFetch returned raw PDF streams; metadata confirms "Chapter 546," City of Toronto, **last modified October 29, 2024**). https://www.toronto.ca/legdocs/mmis/2024/ex/bgrd/backgroundfile-251312.pdf (2024 Review of the Vehicle-for-Hire By-law) — not fetched. https://secure.toronto.ca/nm/api/individual/notice/5763.do — not fetched.
- **NEEDS BROWSER / needs PDF text extraction** for verbatim clause text.

#### Accessibility Fund Program for Taxicab Owners and Vehicle-For-Hire Drivers — supply side, out of scope for rows
- "The Accessibility Fund Program was created to support the availability of accessible taxicab service and to offset the higher cost of providing wheelchair accessible service." Grants go to **owners and drivers**, not riders: a one-time $55,000 grant for newly converted accessible vehicles registered 2025–2026; annual grants up to $5,187.82 (side-entry), $3,921.26 (rear-entry), $2,366.00 (VFH drivers). Those contracted with TTC Wheel-Trans are excluded.
- Applications for 2025 service "are being accepted year-round and the deadline to apply is December 31, 2026." Contact accessibilityfundprogram@toronto.ca, fax 416-392-4515.
- URL: https://www.toronto.ca/services-payments/permits-licences-bylaws/limousine-service-company-owner-driver/taxicab-or-limousine-driver-vehicle-for-hire-driver/accessibility-fund-program-for-taxicab-or-limousine-drivers/ — **LOADED-OK**, **last modified July 14, 2026**.
- Verdict: a business grant. Do not carry as a care-receiver row; useful as context for why accessible taxi supply exists.

#### Warming Centres / 24-Hour Respite Sites — accessibility attributes, not a separate program
Not a new program, but the accessibility attributes are documented and worth attaching to existing shelter/respite data: select locations have "permanent ramps, automatic door openers," a "wheelchair accessible washroom and shower with grab bars," and ground-floor resting spaces; "Warming Centres are pet-friendly"; "If someone arrives at a Warming Centre and it is at capacity, the City will assist with transportation to another Warming Centre, if space is available." Activation at −5 °C or on a winter weather event warning; surge sites at −15 °C. Walk-in, no Central Intake needed.
- URL: https://www.toronto.ca/community-people/housing-shelter/homeless-help/toronto-warming-centres/ — **LOADED-OK**, **last modified April 8, 2026**. Contact: Toronto Shelter and Support Services, Metro Hall 6th Floor, 55 John Street, M5V 3C6, 416-392-8741.
- 24-hour respite sites: Central Intake 416-338-4766 / 1-877-338-3398. https://www.toronto.ca/community-people/housing-shelter/homeless-help/24-hour-respite-sites/ — not fetched.

#### 711 Relay Service (City access accommodation)
"711 telecommunications relay services support people who are deaf, deafened, hard of hearing, or those with speech disabilities to place telephone calls." Route to City services: dial 711 on a TTY, wait for the operator, type 311 (or 416-338-0889 outside Toronto) then "GA".
- URL: https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/711-relay-service/ — **LOADED-OK**, **last modified January 24, 2025**.
- Verdict: an access channel, not a benefit. Carry as a contact-modality attribute on Toronto rows if the schema supports it.

#### Text with 9-1-1 (T9-1-1) — provincial/carrier, not City
Registration is with the **wireless carrier**, not the City or TPS: "Only Deaf, Deafened, Hard of Hearing or Speech impaired (DHHSI) persons may register for this service, and they must have a compatible cell phone and must register with their wireless service provider. Without registration, there is no access to T9-1-1 services." Toronto's local delivery agent for the 911 answering point is Toronto Police Service (https://www.tps.ca/contact/text-9-1-1/ — not fetched).
- Verdict: out of scope per the provincial/federal rule, except as the local-agent note above.

---

### VERIFIED ABSENCES (with method)

1. **There is no longer a City of Toronto sidewalk snow clearing program specific to seniors and people with disabilities.** Method: loaded the City's own Sidewalk Clearing page (https://www.toronto.ca/services-payments/streets-parking-transportation/road-maintenance/winter-maintenance/clearing-snow-and-ice-from-your-property/ — **LOADED-OK**, last modified **July 16, 2026**), which states the expansion means "residents, including seniors and persons with disabilities, receive sidewalk snow-clearing directly through City operations, **without the need for a separate assistance program**." Corroborated by the City news release on the mechanical sidewalk clearing expansion and the 2021.IE22.13 Infrastructure & Environment Committee item. **If our dataset carries a Toronto seniors/disability sidewalk snow clearing registration program, it is stale and should be retired.** (Note: a 2025 staff report "Accessibility and snow clearing," https://www.toronto.ca/legdocs/mmis/2025/di/bgrd/backgroundfile-254931.pdf, exists and was not fetched — worth a look for any residual accommodation.)

2. **Toronto's windrow (driveway-end) clearing is universal, not disability-gated.** Method: same page plus CP24 (2026-01-30) reporting the City clears windrows for ~262,000 households in North York, Scarborough and Etobicoke, with the rest of the city being the resident's responsibility. No application, no disability test. Not a row.

3. **The City runs no yard/lawn assistance program.** Method: the 311 service article "Private Property Maintenance for Seniors or Disabled Persons" (search-surfaced text; page itself JS-only) states the City "does not clear snow or maintain grass on private property," that residents should "contact 211 to access community services," and that what exists is "a brokered working program where workers are paid an hourly rate… This is not a free service or an emergency service." Summer/spring scope is "grass cutting and raking of leaves." Verdict: a referral, not a City program.

4. **Toronto has no program called "Residential Care Subsidy," "Domiciliary Hostel," or a standalone "Personal Needs Allowance."** Method: searched toronto.ca and Ontario policy directives for those exact terms; the Ontario-side hits are Ottawa's Residential Services Homes and the OW directive 6.11 "Persons in Domiciliary-Type Hostels" / ODSP directive 8.1. Toronto's functional equivalent is the **Habitat Services Subsidy Program** (above), with fixed ODSP/OW rent contributions rather than a published PNA line. Council language for the same money is "housing and supports for psychiatric consumer survivors." **Caveat:** I did not find a Toronto page confirming or denying a PNA top-up under CHPI — this is an absence-of-evidence, not proof, and is the one item I would re-check with a browser.

5. **Green P (Toronto Parking Authority) gives accessible parking permit holders no free or discounted off-street parking.** Method: the City's own 311 exemptions article states permit holders may park free at "on-street parking meters, parking machines or mobile only zones," and search-surfaced City text states "there is no exemption for off-street parking meters/machines (e.g. on private property or in Green P parking lots)." The Green P accessibility page itself (https://parking.greenp.com/about/accessibility/ — **blank on direct fetch**, **LOADED-OK via r.jina.ai**) covers only AODA commitments, a Multi-Year Accessibility Plan 2020-2024, a 2023 Accessibility Compliance Report and the contact aoda@greenpmobility.com — no fare concession. Not a row.

6. **There is no Toronto Paramedic Services "Vulnerable Persons Registry" or "Special Needs registry."** Method: searched for it; the only Toronto instance is the Toronto Police Service VPR (above). The Paramedic Services equivalent function is the **Complex Care Cases Emergency Information Sheet** inside Community Paramedicine, which is referral-gated (SickKids Complex Care team or Ontario Health atHome care coordinator), not a public self-registration.

7. **The City runs no medical-alert or check-in subscription service of its own.** Method: searched MedicAlert Connect Protect + Toronto; Connect Protect is a MedicAlert Foundation Canada product with a "$75" one-time activation fee and paid subscription plans, partnered with police/PSAP/paramedic services — not a City program and not free. Toronto Police "strongly recommends" both VPR and Connect Protect. Not a City row.

---

### NEEDS BROWSER

1. `https://www.toronto.ca/311/knowledgebase/kb/docs/articles/solid-waste-management-services/collections-operations/daytime-collections/front-or-side-door-garbage-collection-applications-not-picked-up.html` — **JS-only.** Expect: the Front or Side Door Collection eligibility criteria, whether a physician signature is required, and the application form URL.
2. `https://www.toronto.ca/311/knowledgebase/kb/docs/articles/transportation-services/district-transportation-services/road-operations/Snow-clearing-summer-and-spring-maintenance-private-property-seniors-or-disabled-persons.html` — **JS-only.** Expect: the verbatim brokered private-property maintenance article (snow + grass + leaf raking, hourly-paid workers, 211 route).
3. `https://www.toronto.ca/311/knowledgebase/kb/docs/articles/transportation-services/district-transportation-services/road-operations/Sidewalk-snow-clearing-required-seniors-or-disabled-persons-City-property.html` — **JS-only.** Expect: whether any residual registration-based sidewalk clearing accommodation survives.
4. `http://www.toronto.ca/311/knowledgebase/kb/docs/articles/municipal-licensing-and-standards/bylaw-enforcement/licensing-enforcement/taxis-taxicabs-vehicle-for-hire-accessible-taxis-fares-city-of-toronto.html` — **JS-only.** Expect: rider-facing accessible taxi booking route and fare rules.
5. `https://www.toronto.ca/legdocs/municode/toronto-code-546.pdf` — **PDF, 2.4MB, text not extractable by WebFetch** (saved locally at `~/.claude/projects/-Users-michaelkovacs-Developer-Antonio/c864a0a8-1540-44b4-bf22-a734b18ad49d/tool-results/webfetch-1787072853294-rfzls5.pdf`). Expect: the accessible taxicab definitions, wait-time and fare parity clauses, driver duties, service-animal duties.
6. `https://www.toronto.ca/legdocs/municode/1184_903.pdf` (Municipal Code Ch. 903, Parking for Persons with Disabilities) — not fetched. Expect: the authoritative municipal exemption list and the definition of a designated on-street accessible space.
7. `https://www.toronto.ca/legdocs/mmis/2025/di/bgrd/backgroundfile-254931.pdf` ("Accessibility and snow clearing", 2025 Disability Advisory Committee) — not fetched. Expect: whether any accommodation replaced the retired seniors/disability sidewalk program.
8. `https://secure.toronto.ca/council/agenda-item.do?item=*` — **403 to WebFetch**, works via `r.jina.ai`. Recorded as a standing workaround.
9. `https://www.tps.ca/*` — **403 to WebFetch**, works via `r.jina.ai`. Recorded as a standing workaround.
10. `https://parking.greenp.com/about/accessibility/` — renders blank to WebFetch (JS-only); r.jina.ai returned partial. Expect: whether accessible spaces are reserved and how payment accommodation works.
11. `https://cmhato.org/programs/home-for-good-innovative-housing/` — not attempted. Expect: Home For Good intake route, age band confirmation, funder.

---

---

## ----- Sub-agent A: Toronto Public Library · Toronto Public Health -----

### FINDS

#### Toronto Public Library — Home Library Service (HLS)
- **What it is:** Free monthly delivery of library materials to the homes of Toronto residents who cannot get to a branch because of disability, illness, mobility or age.
- **Who runs it:** Toronto Public Library (City of Toronto agency; single-tier municipal).
- **Catchment:** "Toronto residents who are homebound for three months or longer due to age, mobility, illness or disability."
- **Disability hook:** Quoted eligibility — "Toronto residents who are homebound for three months or longer due to age, mobility, illness or disability." Page further offers "Winter service … available for customers who use mobility aids, or who otherwise are physically unable to visit the library" and "Short term service … to those recovering from illness or injury lasting three months or longer."
- **Ages:** No age restriction published — eligibility is the homebound criterion, not age. (In scope for 0–65.)
- **Cost / value:** "free of charge"; "up to 20 items" per month — "regular print hardcovers and paperbacks, large print books, magazines, CDs, DVDs, audiobooks, and DAISY Talking Books."
- **How to apply:** Phone or email HLS directly; staff verify eligibility, set the monthly delivery day, and take reading interests. No form, no medical documentation named on the page.
- **URLs:**
  - Parent: https://tpl.ca/accessibility/accessibility-services/ — LOADED-OK
  - Child: https://tpl.ca/using-the-library/services/home-library-service/ — LOADED-OK
  - Old path https://www.torontopubliclibrary.ca/using-the-library/accessibility-services/ — 301 REDIRECT to tpl.ca
- **Contact:** 416-395-5557 / hls@tpl.ca — both from the Home Library Service page above.
- **Currency evidence:** Page footer "Last Updated: August 18, 2026" (i.e. today). Service update note dated June 29 re: an Envoy Connect 2 device lending pilot.
- **Confidence:** HIGH — disability wording is in the eligibility sentence itself, contact is on-page, page updated today.
- **Modality + provenance:** WebSearch "Toronto Public Library Home Library Service eligibility disability Ontario" → tpl.ca service page; corroborated by the Accessibility Services hub which lists it first.

---

#### Toronto Public Library — Talking Books Status + CELA / accessible-format collections
- **What it is:** A library-card status for people with print disabilities that unlocks the Talking Books collection and free registration into CELA (Centre for Equitable Library Access), including Bookshare.
- **Who runs it:** Toronto Public Library, with CELA as the national accessible-collection partner.
- **Catchment:** Toronto — requires "a valid full-service Toronto Public Library card"; "Non-Resident cardholders are currently ineligible."
- **Disability hook:** Eligibility is defined by statute and quoted on the page, per section 32 of the Canadian Copyright Act — "learning disability: an impairment relating to comprehension"; "physical disability: the inability to hold or manipulate a book"; "visual disability: severe or total impairment of sight or the inability to focus or move one's eyes."
- **Ages:** None published — CELA collection described as "700,000 items for all ages."
- **Cost / value:** Free. Formats: "audio, eaudio, etext, braille, printbraille, e-braille." Status also exempts the holder from "fines for holds not picked up" and from "being referred to a collection agency for long overdue items or charges." Limited DAISY player loans for eligible customers.
- **How to apply:** Complete the Talking Books Status Application online or at a branch; staff confirm status within two business days. CELA can also be self-registered on CELA's own site, or set up by TPL by phone/email.
- **URLs:**
  - Parent: https://tpl.ca/accessibility/ — LOADED-OK
  - Child: https://tpl.ca/accessibility/collections/ — LOADED-OK
  - Child: https://tpl.ca/accessibility/accessibility-services/talking-books-status/ — LOADED-OK
  - Guessed path https://tpl.ca/accessibility/talking-book-status/ — 404 (wrong guess; correct path is nested under accessibility-services/)
  - Guessed path https://tpl.ca/accessibility/accessible-collections/ — 404 (correct path is /accessibility/collections/)
- **Contact:** Home Library Services 416-395-5557 / hls@tpl.ca (registration + Talking Books info); Membership Services 437-908-7358 / membershipservices@tpl.ca (alternate formats / help completing the form) — both from the Talking Books Status page.
- **Currency evidence:** A dated service change is published on the collections page — "CELA ceases DAISY production July 31, 2025; TPL continues offering them." That forward-looking operational note is itself the currency marker.
- **Confidence:** HIGH — statutory eligibility quoted verbatim, two working contact routes, a dated service change.
- **Modality + provenance:** WebSearch "Toronto Public Library CELA NNELS accessible collections print disability Ontario" → /accessibility/collections/; the status-application URL came from a second targeted search after the first guessed URL 404'd.

---

#### Toronto Public Library — Persons with Disabilities Status
- **What it is:** A separate library-card status for people whose disability prevents them from returning items or picking up holds on time; it removes the resulting penalties.
- **Who runs it:** Toronto Public Library.
- **Catchment:** Toronto — "A valid full-service Toronto Public Library card is mandatory. Non-Resident cardholders are currently ineligible."
- **Disability hook:** Quoted — "Persons with Disabilities Status is for people with disabilities who cannot return library materials on time or pick up holds on time because of a disability."
- **Ages:** None published.
- **Cost / value:** Free. Exempts the holder from "fines for holds not picked up" and from "being referred to a collection agency for long overdue items or charges." Standard loan periods, borrowing limits and suspension thresholds are unchanged.
- **How to apply:** Application completed in person or with staff assistance at a branch (an online form is also referenced); staff confirm status within two business days.
- **URLs:**
  - Parent: https://tpl.ca/accessibility/accessibility-services/ — LOADED-OK
  - Child: https://tpl.ca/accessibility/persons-with-disabilities-status/ — LOADED-OK
- **Contact:** Membership Services 437-908-7358 / membershipservices@tpl.ca; Accessibility Services 416-393-7099 / accessibleservices@tpl.ca — both from the Persons with Disabilities Status page.
- **Currency evidence:** Live current-state statement "Non-Resident cardholders are currently ineligible," plus the ongoing responsibilities list (annual card renewal, notifying the library of a change in disability status).
- **Confidence:** HIGH — distinct from Talking Books Status (different benefit, different eligibility test, different phone number), eligibility quoted, two contacts.
- **Modality + provenance:** Listed as item 3 on the Accessibility Services hub page.

---

#### Toronto Public Library — Request Accessibility Supports (accessible formats + program accommodations)
- **What it is:** On-request accommodations so a person with a disability or a Deaf person can use library documents, programs and events — alternate formats, interpretation, captioning, intervenor services.
- **Who runs it:** Toronto Public Library.
- **Catchment:** TPL customers city-wide (no narrower catchment published).
- **Disability hook:** Quoted — the library serves "persons with disabilities and persons who are Deaf" and is "committed to providing equitable access to Library services and materials for all customers."
- **Ages:** None published.
- **Cost / value:** Free to the requester. Accessible formats: "audio, braille, large print and accessible digital documents." Program supports: "sign language interpretation, closed captioning, or intervenor services."
- **How to apply:** Two request forms — one for formats, one for programs/events. "At least 2 weeks' notice is preferred for requests." Cancellation needs "at least 3 business days … or 10 business days for LSQ Interpretation, so that no fees are charged to TPL."
- **URLs:**
  - Parent: https://tpl.ca/accessibility/accessibility-supports/ — LOADED-OK
  - Child: https://tpl.ca/accessibility/accessibility-supports/formats/ — link present on parent, not separately fetched
  - Child: https://tpl.ca/accessibility/accessibility-supports/programs-and-events/ — link present on parent, not separately fetched
- **Contact:** 416-397-5981 — from the Accessibility Supports page.
- **Currency evidence:** The live LSQ 10-business-day cancellation rule is an operational, currently-enforced term; page is in the current /accessibility/ tree reachable from the hub.
- **Confidence:** MEDIUM-HIGH — clearly real and disability-scoped, but it is an accommodation channel rather than a benefit with a dollar value. The two child forms were not individually loaded.
- **Modality + provenance:** Listed on https://tpl.ca/accessibility/ as "Request Accessibility Supports."

---

#### Toronto Public Library — Sensory Room (S. Walter Stewart branch)
- **What it is:** A free, bookable, self-serve interactive sensory space built for children with sensory processing needs, usable with a parent or caregiver.
- **Who runs it:** Toronto Public Library, at the S. Walter Stewart branch.
- **Catchment:** One location — S. Walter Stewart branch. No residency test published; "All children are welcome at the library!"
- **Disability hook:** Quoted — the space was "created with children with sensory processing needs in mind" and is designed to "engage and delight the senses, stimulate reactions and development, support self-regulation, and encourage communication."
- **Ages:** "open to all children, aged birth to 12 years, to use with their parents or caregivers."
- **Cost / value:** Free. Sessions of 15 to 60 minutes during regular branch hours.
- **How to apply:** "Call 416-396-3975 or ask at the Children's Desk at S. Walter Stewart branch. Bookings can be made on the same day or up to one week in advance."
- **URLs:**
  - Parent: https://tpl.ca/accessibility/ — LOADED-OK (links to it under Related Resources)
  - Child: https://tpl.ca/using-the-library/services/sensory-room/ — LOADED-OK
- **Contact:** 416-396-3975 (S. Walter Stewart Children's Desk) — from the Sensory Room page.
- **Currency evidence:** Live booking rule (same-day to one week ahead) and current session lengths; also listed in the current A–Z services index at https://tpl.ca/using-the-library/services/.
- **Confidence:** HIGH — explicit sensory-processing framing, published age band, bookable with a direct phone number.
- **Modality + provenance:** Found via the Accessibility hub's "Related Resources" block, not via the Accessibility Services list — it would have been missed by sweeping /accessibility-services/ alone.

---

#### Toronto Public Library — Adaptive workstations and assistive equipment at branches
- **What it is:** Assistive technology and adaptive equipment installed at TPL branches — screen readers, magnification software, scanning-and-read-aloud stations, braille writers, adaptive input devices and an FM amplification system.
- **Who runs it:** Toronto Public Library.
- **Catchment:** Named branches. All branches carry the baseline kit; specialised stations are at named locations only.
- **Disability hook:** The page's own categories are the hook — equipment is organised by disability need. Quoted items: "Computer with screen reader software (JAWS)"; "Computer with Kurzweil 1000 software and scanner"; "Computer with Kurzweil 3000 software and scanner"; "Computer with screen magnification software (Zoomtext)"; "Braille writer"; "CCTV - Print Magnifier" (magnifies up to 50x); "Large trackball mouse" — "requires less fine motor control"; "Page turner" — "assists with limited hand mobility"; "FM personal amplification system"; "Wheelchair Accessible Furniture" with 29" clearance.
- **Branch specifics (as published):**
  - All branches: book stand, handheld magnifier (2x), natural spectrum lamp, ZoomText computer, large trackball mouse, page turner, large print keyboard, wheelchair accessible furniture.
  - Kurzweil 1000 + scanner: North York Central, Toronto Reference.
  - Kurzweil 3000 + scanner: Cedarbrae, Fairview, North York Central, Richview, Toronto Reference.
  - JAWS screen reader: Cedarbrae, Richview, Toronto Reference.
  - Braille writer: North York Central, Toronto Reference.
  - FM personal amplification system: Toronto Reference Library only.
  - CCTV print magnifier: "check local branch for availability."
- **Ages:** None published.
- **Cost / value:** Free with library access; no booking system or fee published on the page.
- **How to apply:** Walk-in use at the listed branches. The page does not publish a booking procedure — noted as a gap, not an absence.
- **URLs:**
  - Parent: https://tpl.ca/accessibility/ — LOADED-OK
  - Child: https://tpl.ca/accessibility/branch-equipment/ — LOADED-OK
- **Contact:** No equipment-specific contact on the page. Nearest published route: Accessibility Services 416-393-7099 / accessibleservices@tpl.ca (from the Persons with Disabilities Status page), or TPL general 416-397-5981.
- **Currency evidence:** Branch-by-branch software naming (Kurzweil 1000 vs 3000, ZoomText, JAWS) is a maintained inventory; the page sits in the current /accessibility/ tree linked from the hub.
- **Confidence:** MEDIUM-HIGH — equipment and locations are explicit and quotable; downgraded because the page publishes no contact, no booking route and no date of its own.
- **Modality + provenance:** Listed on https://tpl.ca/accessibility/ as "Accessibility at Library Branches."

---

#### Toronto Public Library — Social and Crisis Support Services
- **What it is:** Free drop-in crisis and mental-health support staffed by community crisis workers inside seven TPL branches, with no appointment.
- **Who runs it:** Toronto Public Library in partnership with Gerstein Crisis Centre and TAIBU Community Health Centre.
- **Catchment:** Seven named branches, city-wide reach. "Anyone seeking help or guidance" — no residency or eligibility restriction published.
- **Disability hook:** Mental-health scope stated on the page — offers "short-term crisis counselling" and connects people to "mental health supports," wellness programs and services navigation. NB this is a mental-health hook, not a stated disability test; see Confidence.
- **Ages:** None published.
- **Cost / value:** Free.
- **How to apply:** "No appointment is needed." Drop in during the posted per-branch hours:
  - Toronto Reference Library: Mon–Fri 10 am–6 pm
  - Cedarbrae: Tue 12:30–8:30 pm; Wed 10 am–6 pm; Sat 9 am–5 pm
  - Lillian H. Smith: Mon–Wed 10 am–6 pm
  - Malvern: Thu 12:30–8:30 pm; Fri 10 am–6 pm
  - Maria A. Shchuka: Thu–Fri 10 am–6 pm
  - Parkdale: Mon, Tue, Fri 10 am–6 pm
  - Parliament Street: Wed–Thu 10 am–6 pm
- **URLs:**
  - Parent: https://tpl.ca/using-the-library/services/ — LOADED-OK
  - Child: https://tpl.ca/using-the-library/services/social-crisis-support-services/ — LOADED-OK
- **Contact:** 416-397-5981 / https://tpl.ca/contact/ — from the Social and Crisis Support Services page.
- **Currency evidence:** Live per-branch staffing schedule with named partner agencies — a schedule that specific is maintained.
- **Confidence:** MEDIUM — real, verifiable, free, and squarely mental-health; but it is open to "anyone" with no disability eligibility test, so it is disability-*relevant* routing rather than a disability-gated program. Include or exclude on the disability-relevance rule, not on evidence quality.
- **Modality + provenance:** Found only via the A–Z services index at https://tpl.ca/using-the-library/services/ — it is not on the accessibility hub.

---

#### Toronto Public Health / Surrey Place — Infant Hearing Program (Toronto delivery agent)
- **What it is:** Ontario's Infant Hearing Program as delivered in Toronto — newborn hearing screening, audiology assessment, hearing technology, family support and communication development for children with permanent hearing loss.
- **Who runs it:** **Surrey Place** is the Toronto delivery agent. Province-funded (MCCSS). **Toronto Public Health transferred this program to Surrey Place effective April 1, 2022** — this is the key routing fact.
- **Catchment:** Quoted — must "live in City of Toronto (postal codes starting with M only)."
- **Disability hook:** Quoted risk/eligibility criteria — children who "have a permanent hearing loss"; "family history of childhood permanent hearing impairment"; "postnatal infections associated with hearing impairment, including bacterial meningitis."
- **Ages:** Published in three service bands — "zero – two months," "two – 24 months," "24 months – six years."
- **Cost / value:** "free hearing screening"; program is "fully funded by the Province of Ontario – so there is no cost to families." Services: hearing assessment, hearing technology evaluation, "family support" counselling, and "oral and/or visual communication support" with language development guidance.
- **How to apply:** Contact Surrey Place directly. "You do not need a doctor's referral or OHIP to register."
- **URLs:**
  - Parent (public): https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/speech-language-vision-hearing/ — LOADED-OK
  - Child (public): https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/speech-language-vision-hearing/hearing/ — LOADED-OK
  - Child (professional, richest eligibility detail): https://www.toronto.ca/community-people/health-wellness-care/information-for-healthcare-professionals/maternal-child-health-info-for-doctors/infant-hearing-program/ — LOADED-OK
- **Contact:** Surrey Place 416-925-5141; Infant Hearing Program direct 416-925-5141 ext. 2529; central registration 1-833-575-KIDS (5437) — from the toronto.ca professional page and the Surrey Place program pages.
- **Currency evidence:** Public hearing page "Date Modified: August 13, 2026" — five days ago. That page also carries a live operational notice that Surrey Place "is currently experiencing a labour disruption," which is a strong currency signal and an operational fact worth carrying. Professional page "Date Modified: April 1, 2022" (the transfer date).
- **Confidence:** HIGH — postal-code catchment quoted, age bands published, transfer of delivery agent documented with a date, live service-disruption notice.
- **Modality + provenance:** TPH program A–Z index at /health-programs-advice/ surfaced "Speech & Language, Vision, Hearing"; drilled to the hearing child page, then to the health-professional page for eligibility depth.

---

#### Toronto Public Health / Surrey Place — Blind-Low Vision Early Intervention Program (Toronto delivery agent)
- **What it is:** Ontario's Blind-Low Vision Early Intervention Program as delivered in Toronto — family-centred early intervention for children who are blind or have low vision, from birth to school entry.
- **Who runs it:** **Surrey Place** is the Toronto delivery agent, "as of April 1, 2022; previously Toronto Public Health." Province-funded.
- **Catchment:** Toronto — "Contact Surrey Place at 416-925-5141 for Toronto services"; other regions are directed to the Ministry of Children, Community and Social Services.
- **Disability hook:** Quoted eligibility — "Diagnosed visual impairment that is impacting the child's development and access to learning," defined as "visual acuity of no better than 20/70 in the better eye after correction"; "visual field restriction to 20 degrees or less"; or a physical condition of the visual system that cannot be medically corrected and requires specially designed intervention, "including cortical visual impairment, delayed visual maturation, progressive visual loss."
- **Ages:** "Birth until school entry."
- **Cost / value:** "free services and supports"; "fully funded by the Province of Ontario – so there is no cost to families."
- **How to apply:** Contact Surrey Place. An ophthalmologist diagnosis is required for services, **but families may receive support while awaiting formal diagnosis** — an operationally important nuance.
- **URLs:**
  - Parent (public): https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/speech-language-vision-hearing/ — LOADED-OK
  - Child (public): https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/speech-language-vision-hearing/vision/ — LOADED-OK
  - Child (professional): https://www.toronto.ca/community-people/health-wellness-care/information-for-healthcare-professionals/maternal-child-health-info-for-doctors/blind-low-vision-early-intervention-program/ — LOADED-OK
- **Contact:** Surrey Place 416-925-5141; central registration 1-833-575-KIDS (5437) — from the toronto.ca professional page.
- **Currency evidence:** Public vision page "Date Modified: July 22, 2026." Professional page "Date Modified: April 1, 2022" (transfer date).
- **Confidence:** HIGH — clinical eligibility thresholds quoted with numbers, age band published, delivery agent and transfer date documented, public page modified within the last month.
- **Modality + provenance:** Same route as the Infant Hearing Program — TPH A–Z → speech-language-vision-hearing hub → vision child page → professional page.

---

#### Toronto Public Health / Surrey Place — Preschool Speech and Language Program (Toronto delivery agent)
- **What it is:** Ontario's Preschool Speech and Language Program as delivered in Toronto — assessment and intervention for preschool children with speech and language delays or disorders, and their families.
- **Who runs it:** **Surrey Place** is the Toronto delivery agent as of April 1, 2022 (previously Toronto Public Health, where it ran as "Early Abilities"). Province-funded.
- **Catchment:** Quoted — must "live in City of Toronto (postal codes starting with 'M' only)."
- **Disability hook:** Quoted — "Assessment and intervention for preschool aged children with communication delays/difficulties, and their families." Eligibility route is a concern about "speech and/or language development" where the child "hasn't met age milestones." The page adds "One out of every ten preschool children experiences some type of speech and/or language delay."
- **Ages:** Quoted — "a child from birth up until August 31st of the year they would normally begin attending junior kindergarten."
- **Cost / value:** No cost — "fully funded by the Province of Ontario." (Note the page's own contrast: "There may be a cost associated with community-based speech and language services" — i.e. the private alternative is not free.)
- **How to apply:** Contact Surrey Place. "OHIP is not required." No doctor's referral needed.
- **URLs:**
  - Parent (public): https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/speech-language-vision-hearing/ — LOADED-OK
  - Child (public): https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/speech-language-vision-hearing/speech-and-language/ — LOADED-OK
  - Child (professional): https://www.toronto.ca/community-people/health-wellness-care/information-for-healthcare-professionals/maternal-child-health-info-for-doctors/speech-and-languague-vision-and-hearing/ — LOADED-OK (note the typo "languague" is in the real City URL)
- **Contact:** Surrey Place 416-925-5141; central registration 1-833-575-KIDS (5437).
- **Currency evidence:** Public speech-and-language page "Date Modified: January 5, 2026." Professional page "Date Modified: April 1, 2022."
- **Confidence:** HIGH — postal-code catchment and the August-31 age cutoff are both quoted; no-OHIP/no-referral access rules published.
- **Modality + provenance:** Same route as above. The misspelled City URL segment was recovered from a WebSearch result, not guessed.

---

#### Toronto Public Health — Healthy Babies Healthy Children (HBHC)
- **What it is:** A free voluntary home-visiting and developmental-screening program run by Public Health Nurses and Family Home Visitors for pregnant people and families with children under three.
- **Who runs it:** Toronto Public Health (City of Toronto, single-tier) — TPH is the local delivery agent for this provincial program.
- **Catchment:** Clients must be "living in Toronto." Program itself is "offered province wide" with each Public Health Unit delivering locally.
- **Disability hook:** The developmental route into the program is quoted in the eligibility list — "Client has concerns or questions about the child's health and development, parenting, parent-child relationship" and "Healthcare professional has concerns about the health and well-being of the client, family and/or child." Also on the list: "History of physical/mental health issues affecting parenting capacity." NB this is a developmental-concern hook, not a diagnosed-disability test — see Confidence.
- **Ages:** "Prenatal period and to families with children in their early years (birth up until a child's third birthday)." Universal screening is offered "to all families just after their babies are born."
- **Cost / value:** "The program is free, voluntary and offered province wide." Delivers screening, targeted assessment, intervention services, home visiting, and referrals into community resources.
- **How to apply:** Regulated healthcare providers use the Online Referral Form. Families and non-professionals contact Toronto Public Health directly. Full eligibility requires living in Toronto, being pregnant or parenting a child under three, being the legal guardian, being available for home visits, **and** meeting at least one of the listed risk conditions.
- **URLs:**
  - Parent: https://www.toronto.ca/community-people/health-wellness-care/information-for-healthcare-professionals/patient-referrals/ — referenced, reached via its child
  - Child: https://www.toronto.ca/community-people/health-wellness-care/information-for-healthcare-professionals/patient-referrals/healthy-babies-healthy-children-hbhc-program/ — LOADED-OK
  - Guessed public path https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/pregnancy-and-parenting/healthy-babies-healthy-children/ — 404 (no public-facing HBHC page found under health-programs-advice; see HUNT RECORD)
- **Contact:** Toronto Public Health intake 416-338-7600 / intake@toronto.ca (referral route, from the search-surfaced TPH referral guidance); TPH general 416-338-7600 / PublicHealth@toronto.ca.
- **Currency evidence:** "Date modified: October 3, 2025" on the HBHC referral page.
- **Confidence:** MEDIUM — the program, catchment, ages, cost and referral route are all solid and dated. Downgraded because the disability hook is "concerns about the child's health and development" rather than a disability eligibility test; HBHC is best carried as the *screening-and-referral front door* that routes families toward Surrey Place and developmental services, not as a disability benefit in its own right.
- **Modality + provenance:** WebSearch "toronto.ca Healthy Babies Healthy Children …" after the guessed public URL 404'd; landed on the health-professional referral page, which turned out to hold the full eligibility list.

---

#### Toronto Public Library — Light Therapy Lamps
- **What it is:** Free in-branch light therapy lamps at eleven TPL locations for seasonal affective disorder and the "winter blues."
- **Who runs it:** Toronto Public Library.
- **Catchment:** Eleven named branches — Agincourt, Brentwood, Don Mills, Fairview, Forest Hill, Malvern, Maria A. Shchuka, North York Central (4th floor and Teen Zone), Parkdale, Parliament, Toronto Reference Library (4th and 5th floors).
- **Disability hook:** Quoted — "Light therapy lamps are designed to mimic spring and summer light levels as a way to treat the 'winter blues' or seasonal affective disorder (SAD)." The page cites the Canadian Mental Health Association: "2-3% of the general population of Ontario have SAD and another 15% have a less severe experience."
- **Ages:** None published.
- **Cost / value:** Free. Usage guidance: "sit about 2 feet away," "20-30 minutes."
- **How to apply:** First-come, first-served, in-branch only — lamps "cannot be removed from the library."
- **URLs:**
  - Parent: https://tpl.ca/using-the-library/services/ — LOADED-OK
  - Child: https://tpl.ca/using-the-library/services/light-therapy-lamps/ — LOADED-OK
- **Contact:** 416-397-5981 / https://tpl.ca/contact/ — from the Light Therapy Lamps page.
- **Currency evidence:** Current eleven-branch inventory with floor-level detail; listed in the live A–Z services index.
- **Confidence:** LOW-MEDIUM — genuinely verifiable and explicitly framed around a diagnosable mental-health condition with a CMHA citation, but it is an in-branch amenity with no eligibility test and no application. Carry only if amenity-grade mental-health items are in scope. Note the published contraindication: "People with certain medical conditions (retinal disease, macular degeneration or diabetes), and those taking certain medications (melatonin, thioridazine, or lithium) should consult a doctor before using."
- **Modality + provenance:** A–Z services index at https://tpl.ca/using-the-library/services/.

---

### RULED OUT (checked, with the reason)

- **TPL tpl:map / Museum + Arts Pass** — general library-card perk, no disability eligibility. "TPL customers 18 years and older are eligible"; the only carve-outs are corporate, digital-access, non-resident, visitor and temporary cardholders. No accessibility angle in the eligibility. OUT. (https://tpl.ca/using-the-library/services/map/ and .../map/faq/ — surfaced via search, LOADED-OK via search snippets.)
- **TPL Adult Literacy Program** — free 1:1 tutoring for adults 19+ reading below Grade 12. No disability hook in eligibility; searched specifically for a learning-disability angle and found none on TPL's own pages (United for Literacy runs the LD-specific program, and it is a different organisation). OUT as generic. (https://tpl.ca/using-the-library/services/adult-literacy/)
- **TPL Library Settlement Partnerships / New to Canada** — newcomer settlement, no disability hook. OUT.
- **TPL Sunnybrook Hospital Service** — real and verifiable (Sunnybrook Health Sciences Centre, Aging and Veterans Care, L Wing; Mon–Fri 9–5; 416-480-6100 ext. 62624; https://tpl.ca/using-the-library/services/sunnybrook-hospital-service/ LOADED-OK). But it is a branch-in-a-hospital serving "hospital patients, veterans and staff," sited in the **Aging and Veterans Care** wing, with **no disability or accessibility wording on the page** and a population skewing 65+. OUT on both the age bound and the missing disability hook. Recorded because the task asked whether it exists — it does.
- **Toronto Public Health "Investing in Families"** — a 2019 TPH + Toronto Employment and Social Services + Parks/Forestry/Recreation collaborative service model for families receiving Ontario Works. Goal is "to reduce the impact of poverty and increase prosperity for families with children and youth." No disability eligibility, no disability hook. Also: no toronto.ca program page found (see HUNT RECORD for method) — the only substantive documentation is third-party (NCCDH). OUT as generic low-income.
- **Toronto Public Health Student Nutrition Program** — school meal programs, funding-and-grants oriented (TGRIP grant portal, snp@toronto.ca). Universal school-based, no disability hook. OUT as generic.
- **Toronto Public Health School Dental Screening** — annual screening in public schools with parental opt-out. No disability hook. Feeds the dental program we already hold. OUT.
- **Toronto Public Health Mobile Dental Care Pilot** — confirmed to be a City of Toronto **Long-Term Care Homes** partnership (contact 416-338-5824, staff-facing only: "If you work at a City of Toronto Long Term Care Home, please call"). Seniors/LTC population, no disability wording. OUT on age bound. **Correction to the brief's premise:** the "Mobile Dental Clinic … for eligible clients who have difficulty accessing dental services in a customary manner" phrasing appears in search snippets, but I could not find that wording on any live toronto.ca page — the live pages describe only the LTC pilot. Treat the "difficulty accessing services" framing as unverified.
- **Toronto Public Health Seniors Dental / OSDCP / Dental Screenings in Seniors' Facilities** — 65+. OUT on age bound.
- **Toronto Public Health Liaison Public Health Nurse** — school-based public health nursing on "select health topics including mental health and wellbeing," with assigned nurses for hundreds of Toronto schools for 2025-2026. Contact 416-338-7600 / PublicHealth@toronto.ca. **No disability, special-needs or medically-fragile wording** on the page — it is school-level health promotion, not individual student support. OUT, but flagged as a near-miss worth a second look if school-based supports come into scope.
- **Toronto Public Health Nurse-Family Partnership** — evidence-based home visiting for "young, first-time pregnant individuals" for pregnancy plus the child's first two years. Eligibility is age-and-first-pregnancy based, not disability. OUT.

---

### VERIFIED ABSENCES (with method)

- **No Toronto Public Health "Peer Nutrition Program" currently published.** Method: targeted WebSearch "Toronto Public Health Peer Nutrition Program eligibility toronto.ca Ontario" returned only Student Nutrition Program pages; independently, the full TPH program A–Z at https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/ (LOADED-OK, ~118 programs enumerated) contains "Student Nutrition Program," "Nutrition and Food Access," "Healthy Eating During Pregnancy," "Feeding Your Infant/Toddler/School-Age" — but **no Peer Nutrition entry**. Two independent modalities (site index enumeration + targeted search) agree. Concluding: discontinued or renamed. Not a fetch-only absence.
- **No current TPH at-home / mobile immunization service for medically fragile or homebound people.** Method: WebSearch "Toronto Public Health immunization at home medically fragile homebound exemption Ontario" returned only (a) the ISPA **medical exemption** paperwork route — a Statement of Medical Exemption form completed by a health care practitioner, which is an exemption from school immunization requirements, not a home-visit service — and (b) a 2021 CBC article about pandemic-era in-home COVID vaccination for homebound seniors. The TPH program A–Z lists "Immunization & Vaccines" and "Report Student Vaccination (ISPA)" but no home/mobile immunization program. Corroborated by index enumeration + search. **Caveat:** the ISPA medical exemption itself may be worth carrying separately as a disability-adjacent administrative route for medically fragile children — it is real (form published at https://www.toronto.ca/wp-content/uploads/2021/12/8b60-3.-COVID-19-Statement-of-Medical-Exemption12222021.pdf, though that specific PDF is the COVID-era one).
- **No public-facing (family-facing) Healthy Babies Healthy Children page under /health-programs-advice/.** Method: guessed URL 404'd; the pregnancy-and-parenting hub at https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/pregnancy-and-parenting/ (LOADED-OK) lists only Healthy Pregnancy, Postpartum Depression, Breastfeeding/Chestfeeding, Healthy Parenting — no HBHC; and the Healthy Parenting page (LOADED-OK) explicitly does not mention HBHC, developmental screening, home visiting or special needs. HBHC is documented **only** on the health-professional referral page. This is a real finding: families cannot easily self-discover HBHC on toronto.ca.
- **TPL publishes no booking procedure, cost or contact for assistive equipment** on https://tpl.ca/accessibility/branch-equipment/. Method: page loaded in full; the inventory is complete but the operational layer is absent from that page.

---

### NEEDS BROWSER

- **https://tpl.ca/accessibility/accessibility-supports/formats/** — the "Request an Accessible Format" form. Expect: a web form with the format menu (audio / braille / large print / accessible digital), turnaround commitment, and possibly an eligibility attestation. Linked from the Accessibility Supports parent page; not individually fetched.
- **https://tpl.ca/accessibility/accessibility-supports/programs-and-events/** — the "Request Program Support" form. Expect: the accommodation menu (ASL/LSQ interpretation, closed captioning, intervenor services), the 2-week notice field, and the cancellation terms.
- **https://tpl.ca/accessibility/aoda-compliance/** — AODA multi-year accessibility plan. Expect: a dated multi-year plan PDF and a feedback route. Not fetched; low program value but it is the dated compliance artifact if currency evidence is ever challenged.
- **https://tpl.bibliocommons.com/v2/list/display/2862188857/2931551577** — TPL "Deaf and Disability Book Lists." BiblioCommons is a JS-driven single-page app; will not render via fetch. Expect: curated booklists, not a program. Low priority.
- **https://tph.icon.ehealthontario.ca/** — Toronto Public Health Immunization Connect portal. React/SPA behind a login. Expect: the individual immunization-record and exemption submission flows. Would confirm or refute any at-home/medically-fragile immunization pathway that is not published on the static site.
- **https://www.surreyplace.ca/programs/inquire/3d67f33e-3929-f111-88b4-002248af7c9d/infant-hearing-program-ihp** — Surrey Place's own IHP intake page (GUID-based route, likely a dynamic CRM-backed form). Expect: the live registration form, current intake status, and confirmation of the labour-disruption impact flagged on toronto.ca as of 2026-08-13. **Worth doing** — Surrey Place is now the delivery agent for three programs above, and its live intake state is the operational fact most likely to be stale in our data.

---

