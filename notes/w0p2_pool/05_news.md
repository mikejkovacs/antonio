# Toronto retro sweep — modality 05: LOCAL NEWS + COUNCIL / STAFF REPORTS

Finder: 05-news. Window swept: 2024-08 → 2026-08 (plus a few earlier items where they
explain a current state). Every web search had "Ontario" appended per the standing rule.

---

## PART A — CORRECTIONS (things that ENDED, were renamed, replaced, cut or moved)

These are worth more than new rows. Each one is a correction to data we already ship, or a
disposition of an open checklist cell.

### A1. Toronto Renovates Homeowners Program — DISCONTINUED  ⚑ HIGHEST VALUE
- **What it was:** City of Toronto forgivable-loan + grant program for lower-income
  homeowners who are seniors OR persons with disabilities, for health/safety repairs and
  accessibility modifications (ramps, grab bars, stair lifts, widened doorways). The
  Ontario-Renovates-class program. Up to ~$20,000 (≈$15,000 forgivable repair/accessibility
  loan + ≈$5,000 accessibility modification grant).
- **Who ran it:** City of Toronto Housing Secretariat (Toronto is its own Service Manager),
  federal/provincial funded.
- **Status:** **Discontinued.** The City's own 311 knowledge-base article states: *"Due to
  insufficient provincial program funding, the Toronto Renovates Homeowners Program has been
  discontinued and is not expected to be reactivated. City staff are in the process of
  contacting those who have submitted applications to inform them of the program
  discontinuation."* — article posted **March 27, 2024**.
- **Corroboration (independent of the KB article):** the City's own parent page
  `…/housing-support/financial-support-for-homeowners/` — the page that would host it — lists
  Emergency Energy Fund, Property Tax & Water Relief, and two Ontario Works reimbursements,
  and **does NOT list Toronto Renovates**, as of its published *"Date modified: March 23,
  2026."* The former deep-link `…/housing-support/toronto-renovates-homeowners/` returns
  **404**.
- **URLs:**
  - `https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cw0zCAA`
    — **JS-only**. WebFetch and r.jina.ai both returned the generic financial-support
    boilerplate, not the article body. The discontinuation sentence above came from the
    search-engine index of this page (returned twice, independently). **NEEDS BROWSER** to
    capture verbatim.
  - `https://www.toronto.ca/community-people/employment-social-support/housing-support/financial-support-for-homeowners/`
    — **LOADED-OK**, date modified March 23, 2026, no Toronto Renovates.
  - `https://www.toronto.ca/community-people/employment-social-support/housing-support/toronto-renovates-homeowners/`
    — **404**.
  - Stale third-party directories still listing it as live (evidence the ending is not
    propagated): `https://www.communityresources.rexdalechc.com/…/toronto-renovates-homeowners-program`
    **LOADED-OK**, still advertising it with phone (416) 392-7620;
    `https://www.disabilityresources.ca/ontario/toronto/…` **404**.
- **Disposition of the open checklist cell `home_accessibility_repair`:**
  **VERIFIED ABSENCE — the program existed and was discontinued.** Method: City 311 KB
  article stating discontinuation + the City's current parent page omitting it (dated
  2026-03-23) + 404 on the old deep link. This is the classic "quietly ended but still has
  live-looking pages elsewhere" case the brief asks for.
- **Confidence:** HIGH on "not currently available"; MEDIUM-HIGH on the exact quoted
  sentence pending a browser render of the JS-only KB article.
- **Modality/provenance:** search → City 311 KB snippet → City parent page cross-check.
- **New?** Not in inventory. It is a *negative* row / verified absence, not a program row.

### A2. Snow-clearing assistance for seniors and persons with disabilities — REPLACED
- **What changed:** Toronto formerly ran an application-based **Sidewalk Snow Clearing
  Program for Seniors or Persons with Disabilities** (application PDF `950a-TS_Sidewalk-Snow-
  Clearing-Program-for-Seniors.pdf` still circulating on third-party mirrors). It has been
  superseded by universal citywide sidewalk clearing.
- **The City's current words:** *"The City of Toronto now clears approximately 98% of all
  sidewalks across the city as part of its winter maintenance program… This expanded
  city-wide service means residents, including seniors and persons with disabilities, receive
  sidewalk snow-clearing directly through City operations, **without the need for a separate
  assistance program**."*
- **What residents are told instead:** for snow on *private property*, contact **211
  Ontario**; the City notes this is not a free service.
- **URL:** `https://www.toronto.ca/services-payments/streets-parking-transportation/road-maintenance/winter-maintenance/clearing-snow-and-ice-from-your-property/`
  — **LOADED-OK**, *"Date modified: July 16, 2026."*
- **Disposition of checklist cell `snow_or_yard_assistance`:**
  **VERIFIED ABSENCE, stated by the source.** Method: authoritative City page explicitly
  saying no separate assistance program is needed, dated 2026-07-16.
- **Confidence:** HIGH.
- **New?** Not in inventory; disposes a checklist cell.

### A3. Canada-Ontario Housing Benefit — Toronto allocation CUT by ~80% over two years ⚑
- **What changed:** Ontario cut Toronto's COHB allocation to **$7.95M for 2026**, down from
  **$19.75M in 2025** and **$38M in 2024**. Practical effect quoted by the Mayor: *"the
  province has said we can only allow for 40 more households to move into housing between now
  and March 2026 within the funding they've provided,"* and *"all funds will be spent by the
  end of October."*
- **Source:** Mayor Olivia Chow, letter to Executive Committee, **September 26, 2025**,
  *"Cuts to Federal and Provincial Support for Housing."*
  `https://www.toronto.ca/legdocs/mmis/2025/ex/bgrd/backgroundfile-258825.pdf` — **LOADED-OK**
  (fetched as binary, extracted locally with pypdf).
- **Why it matters to us:** we already carry "Canada-Ontario Housing Benefit (Toronto
  administration)" as a row. Availability is now effectively rationed to a trickle of
  households. Any answer that presents Toronto COHB as an open door is wrong for 2026.
- **Also in the same letter (context, not a row):** federal Interim Housing Assistance
  Program cut — City projected to receive funding for only 26% of projected refugee shelter
  spend; a $107M in-year cut.
- **Confidence:** HIGH.
- **New?** Correction to an existing row.

### A4. Multi-Year Accessibility Plan → replaced by the Disability Inclusion Action Plan
- **What changed:** the City's **Multi-Year Accessibility Plan (MYAP) 2020-2024** (adopted
  Dec 2019) concluded and was replaced by the **2025-2029 Disability Inclusion Action Plan
  (DIAP)**, adopted by City Council **July 2025**, with 85 actions.
- **URLs:** `https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/multi-year-accessibility-plan/`
  — **LOADED-OK**, *"Date modified: January 20, 2026"*;
  DIAP PDF `https://www.toronto.ca/wp-content/uploads/2025/10/9665-Disability-Inclusion-Action-Plan2025-2029.pdf`
  — **LOADED-OK** (binary, extracted locally, 60 pp).
- **Why it matters:** it is the naming/authority document a caregiver or a verifier will hit.
  It is NOT a benefit program — see D1 for what I checked it against.
- **Confidence:** HIGH. **New?** Not a row; a rename/replacement fact.

### A5. Wheel-Trans fare media — tokens, tickets and day passes ENDED
- **What changed:** *"December 31, 2025, will be the last day Wheel-Trans customers can pay
  their fare with a TTC token, youth/senior ticket, or day pass. After this date, TTC tokens,
  tickets, and day passes will no longer be accepted on Wheel-Trans vehicles."* Accepted:
  cash, PRESTO, debit/credit, digital wallets. No refunds for unused tokens.
- **Source:** TTC *Access* newsletter, Winter 2025 —
  `https://www.ttc.ca/wheel-trans/newsletter/Access---Winter-2025` — **LOADED-OK**.
- **Also (same issue, operational, likely not row-level):** from **Dec 7, 2025** Wheel-Trans
  pick-up/drop-off at Yorkdale, Scarborough Town Centre, Fairview Mall, Cloverdale Mall and
  Sherway Gardens is restricted to specific entrances; over the Dec 21 2025 – Jan 3 2026
  holiday period recurring subscription trips are auto-cancelled **except dialysis trips**.
- **Confidence:** HIGH. **New?** Correction/detail on an existing Wheel-Trans row.

### A6. Wheel-Trans Legacy re-registration — nearly complete, a live eligibility risk
- **What changed:** all customers registered **before January 1, 2017** ("Legacy" customers)
  must re-register into the three IASR categories (unconditional / conditional / temporary).
  As of the Dec 2024 board report: 38,439 active customers — 18,685 (49%) unconditional,
  16,202 (42%) conditional, 3,552 (9%) temporary. As of Winter 2025 newsletter: *"approximately
  1,000 active customers still need to re-register."*
- **Sources:** TTC Board, **December 3, 2024**, *2024-2028 TTC 5-Year Accessibility Plan and
  Wheel-Trans Transformation Program Update* —
  `https://cdn.ttc.ca/-/media/Project/TTC/DevProto/Documents/Home/Public-Meetings/Board/2024/December-3/4_2024_2028_TTC_5_Year_Accessibility_Plan_and_WT_Transformation_Program_Update.pdf`
  — **LOADED-OK** (binary, extracted locally, 73 pp); plus Access Winter 2025 and Summer 2026.
- **Why it matters:** a long-standing Wheel-Trans user can lose door-to-door service for some
  trips if reclassified "conditional". This is the kind of thing a caregiver needs warned about.
- **Confidence:** HIGH. **New?** Correction/depth on an existing row.

### A7. Toronto Community Bus route 403 renamed
- Dec 2024 board report lists "403 Don Mills South"; the current TTC page lists
  **"403 South Don Mills"**. Minor naming correction only.
- **Confidence:** MEDIUM (naming inconsistency between two TTC sources).

### A8. Ontario dental: CDCP displaced ODSP/OW/Healthy Smiles dental coverage
- From **August 1, 2024** the federal **Canadian Dental Care Plan** became the primary payer
  ahead of ODSP / Ontario Works / Healthy Smiles Ontario dental for eligible people; HSO/ODSP
  may top up to their schedule, and balance-billing is not permitted when used to supplement.
- Toronto Public Health's dental page now foregrounds CDCP: *"newly accepting eligible
  adults"* 18–64 with household income under $70,000, **416-338-7600**.
- **URL:** `https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/dental-and-oral-health-services/`
  — **LOADED-OK**, *"Date modified: February 12, 2026."*
- **Why it matters:** correction to the already-carried "Toronto Public Health Dental Care" row.
  Note the page does **not** state a disability/ODSP eligibility route for adults; the adult
  route is CDCP + income. Streams currently published: children/youth 0-17 free; perinatal/
  parenting adults by referral; Ontario Seniors Dental Care Program 65+ (out of our age scope);
  low-cost facilities for the ineligible.
- **Confidence:** HIGH on the page contents; MEDIUM on the CDCP/ODSP coordination detail
  (it came from provincial/RCDSO-level sources, not the City page).
- **New?** Correction to an existing row.

### A9. Welcome Policy subsidy amounts have RISEN sharply — carried figures will be stale ⚑
- **Current published amounts (date modified 2026-06-24):** **$683.04/yr** for children and
  youth **up to age 24**; **$314.60/yr** for adults **25+**.
- **What they were:** third-party and older City material still circulating quotes **$494**
  and **$230** — i.e. the values have gone up roughly **38%**. Any answer quoting the old
  numbers is wrong.
- **Disability hook (worth carrying explicitly):** recipients of **ODSP**, Ontario Works, or
  the Toronto Children's Services Child Care Fee Subsidy **need only provide their program
  identification number — no income documentation.** Everyone else is income-tested against
  **LIM-AT** (e.g. $30,255 for 1 person; $42,787 for 2). Main applicant must be 18+ and a
  Toronto resident.
- **No support-person provision is published** on the Welcome Policy page — the support-person
  cost for adapted/inclusive recreation falls under the AIS external-support rule (see B6),
  not under the subsidy. Worth flagging: this is a real gap a caregiver will hit.
- **How to apply:** online portal; phone **416-338-8888** (social assistance recipients);
  in person at Regent Park Community Centre, Keele Community Hub, or Scarborough Civic Centre;
  or by mail to City of Toronto, 55 John Street, Toronto ON M5V 3C6.
- **Contacts:** Human Services Integration Office **416-338-8888**; Recreation Client Services
  **416-396-7378** (option 1).
- **URL:** `https://www.toronto.ca/community-people/employment-social-support/child-family-support/welcome-policy-recreation-fee-subsidy/`
  — **LOADED-OK**, *"Date modified: June 24, 2026."*
- **Budget corroboration:** 2026 Parks & Recreation budget notes record a *"Welcome Policy
  volume adjustment of $0.5 million net, reflecting higher program utilization and associated
  costs"* — i.e. the program is **growing, not being cut**. 12.5% of residents qualify;
  **14% of fee-paying registrations** are projected to use it; 39 Free Centres.
  `https://www.toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261733.pdf` — **LOADED-OK**
  (binary, extracted locally, 39 pp).
- **Also in that budget (context):** a **2% inflationary increase to all user fees and permits**
  in 2026; and the CampTO **Nutrition** Program expanded to all sites, up to **185 camp
  locations** citywide — that one is a low-income equity measure with **no disability hook**,
  so out of scope, recorded here so it is not re-chased.
- **Confidence:** HIGH. **New?** Correction to an existing row.

### A10. Ontario employment-services transformation shuttered disability employment programs
- The Trillium, **February 19, 2025**: at least six organisations ended disability-focused
  employment programs; Community Living Oshawa and Clarington ended a program running since
  the 1980s on **Feb 28, 2025** after *"a 67 per cent funding cut."* Named: Abilities to Work,
  Community Living Upper Ottawa Valley, Community Living Grimsby, Community Living Oshawa and
  Clarington, Community Living Brant, District School Board of Niagara; plus college-run
  Community Employment Services at Humber, Sheridan (Oakville, ended March 2024), Mohawk,
  Collège La Cité, St. Lawrence.
- **URL:** `https://www.thetrillium.ca/…/10256821` — **403** direct; retrieved via
  `https://r.jina.ai/https://www.thetrillium.ca/…` — **LOADED-OK**. Mirror
  `baytoday.ca/…/10264147` — **403**.
- **Toronto relevance:** **no Toronto-based agency was named in this article.** Recorded as a
  standing risk to Toronto disability-employment providers rather than a Toronto correction.
  Humber College is in Toronto — its "Community Employment Services" is named as ending, but
  the article does not date it or specify the Toronto sites. **UNSETTLED — see hunt file.**
- **Confidence:** HIGH on the province-wide fact; LOW on any Toronto-specific row edit.

---

## PART B — NEW / NOT-YET-CARRIED CANDIDATES

### B1. City of Toronto Homemakers and Nurses Services  ⚑ HIGHEST-VALUE NEW ROW
- **What it is:** a City-run, income-tested in-home homemaking service — light housekeeping,
  laundry, shopping, meal preparation — for people who cannot do these tasks themselves.
- **Who runs it:** City of Toronto (Seniors Services & Long-Term Care), funded by the City of
  Toronto **and** the Province of Ontario. Municipal tier.
- **Catchment:** Toronto residents living in a self-contained unit within the City of Toronto.
- **Disability hook (this is the load-bearing part — the program sits under a *seniors* URL
  but is NOT seniors-only):** eligibility is **18+**, and the medical criterion is a
  *"physical disability or mental condition confirmed by physician as non-improving; **OR**
  65+ with sustained/periodic impairment."* Applicant must be *"unable to carry out homemaking
  tasks that are necessary to maintain independence, health and well-being"* and *"unable to
  access homemaking assistance through other formal or informal supports."*
- **Ages:** 18+ (seniors prioritised, but not required). **Fully in our 0-65 scope for adults.**
- **Cost:** income and liquid-asset tested; fee schedule not published on the page.
- **How to apply:** phone referral → telephone screening → in-home assessment → approval →
  agency coordination (5 steps).
- **URL:** `https://www.toronto.ca/community-people/children-parenting/seniors-services/seniors-health-services/homemakers-and-nurses-services/`
  — **LOADED-OK**. Parent: `https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/`
  — **LOADED-OK** (the City itself lists it under "City Services for People with Disabilities",
  which is the independent corroboration that it is disability-facing, not seniors-only).
- **Contact:** **416-392-8579**, from the program page above.
- **Currency evidence:** *"Date modified: January 21, 2026."*
- **Confidence:** **HIGH.** Municipal source, explicit disability eligibility prose, current date.
- **Modality/provenance:** found via the City's own "City Services for People with
  Disabilities" index page, which I reached from a Disability-Inclusion-Action-Plan search —
  i.e. exactly the "buried on a bigger page" pattern. It is filed under *seniors-services* in
  the URL tree, which is why a directory sweep would miss it as out-of-age-scope.
- **Checklist cell:** fills **`homemaking_support`**.
- **New?** **Not in the inventory.**

### B2. TTC Wheel-Trans Travel Training Program (+ Train the Trainer)
- **What it is:** free one-on-one training that teaches a Wheel-Trans customer to use the
  accessible conventional TTC (bus/streetcar/subway) — *"up to four 1:1 sessions travelling
  with the customer on the route of their choice."* Covers trip planning with accommodations,
  wayfinding, PRESTO, boarding, requesting accessible features, handling disruptions.
  Participants receive a Travel Training Handbook.
- **Who runs it:** Toronto Transit Commission, Wheel-Trans (municipal agency).
- **Catchment:** Toronto (TTC service area).
- **Disability hook:** *"a free Travel Training program for all Wheel-Trans customers who are
  required to take conventional transit"* — i.e. tied to Wheel-Trans **conditional**
  eligibility, which is by definition a disability determination under O. Reg. 191/11 s.63(1).
- **Ages:** not age-limited on the page.
- **Cost:** free.
- **How to apply:** email **traveltraining@ttc.ca** or phone **416-472-2393**.
- **Second stream:** *"Travel Training for organizations: Train the Trainer"* — for
  disability-serving community agencies. Named as newly available in the Winter 2025 newsletter.
- **URLs:**
  - `https://www.ttc.ca/wheel-trans/family-of-services/travel-training` — **LOADED-OK**
  - `https://www.ttc.ca/wheel-trans` — **LOADED-OK** (parent index)
  - `https://www.ttc.ca/wheel-trans/travel-training` — **404** (do not use this path)
  - `https://www.ttc.ca/wheel-trans/newsletter/Access---Winter-2025` — **LOADED-OK**
  - `https://www.ttc.ca/wheel-trans/newsletter/Access---Summer-2026` — **LOADED-OK**
- **Contact:** traveltraining@ttc.ca / 416-472-2393 (from both the program page and both newsletters).
- **Currency evidence:** named in the TTC Board report of Dec 3 2024 (700+ trained since
  rollout, 164 in 2023, **three additional travel-training specialists funded in the 2024
  Wheel-Trans budget**, target 600 sessions/yr, promo campaign started May 2024); promoted
  again in Access Winter 2025 and Access Summer 2026 (new instructional videos on the TTC
  YouTube channel).
- **Confidence:** **HIGH.**
- **Why it matters:** this is the direct counterpart of the re-registration risk in A6 — a
  conditional-eligibility customer's remedy. A caregiver told "you've been made conditional"
  needs this in the same answer.
- **New?** **Not in the inventory.**

### B3. TTC Community Bus (routes 400/402/403/404/405, + NEW 406 Scarborough-Guildwood)
- **What it is:** accessible fixed-route buses with community-oriented stops (plazas,
  supermarkets, hospitals, community service locations) that **can be hailed or waved down**
  between stops, so a rider does not have to reach a stop in time.
- **Who runs it:** TTC (run out of Wheel-Trans).
- **Catchment:** five established routes — 400 Lawrence Manor, 402 Parkdale, 403 South Don
  Mills, 404 East York, 405 Etobicoke — plus **406 Scarborough-Guildwood, launched Tuesday
  June 24, 2025** as *"a nine-month pilot"* to *"better meet the needs of customers in the
  east end of Toronto,"* Scarborough Centre Station ↔ Guildwood GO, Tue/Wed/Thu ~9:30 a.m.–
  6 p.m., every 60 minutes.
- **Disability hook — READ THIS BEFORE SHIPPING:** the TTC page says *"Anyone can ride a
  Community Bus — not just Wheel-Trans customers,"* with a valid TTC fare. The board report
  says the service *"is great for seniors and persons with disabilities due to the vehicle type
  used and the strategic placement of stops."* So the **purpose** is disability/senior access
  but there is **no disability eligibility test**. Per the project's rule that eligibility
  prose is the filter, this is a *disability-relevant* service (hail-anywhere + accessible
  vehicle + Wheel-Trans-operated), not a disability-gated one.
- **Cost:** regular TTC fare.
- **URLs:** `https://www.ttc.ca/wheel-trans/learn-more-about-community-bus` — **LOADED-OK**;
  the Dec 3 2024 board PDF above — **LOADED-OK**.
- **Currency evidence:** 406 launch date June 24 2025; 2023 total Community Bus ridership
  35,680; board report marks the Community Bus Enhancements initiative *"now complete."*
- **Confidence:** **MEDIUM-HIGH** on facts; **MEDIUM** on whether it clears the
  disability-relevance inclusion rule. Flagging for the verifier rather than deciding.
- **New?** **Not in the inventory.**
- **⚠ Pilot caveat:** 406 is a nine-month pilot from June 2025 — i.e. scheduled to lapse
  around **March 2026**. I could **not** confirm whether it was extended or ended (search
  budget exhausted). **NEEDS FOLLOW-UP** — see hunt file.

### B4. TTC Wheel-Trans Self-Registration / Self-Serve Portal + online appeals
- **What it is:** `https://portal.ttc.ca/` lets a customer register, **re-register**, and
  **appeal an eligibility decision online**, *"eliminating the need for customers to fax or
  mail a paper application."*
- **Why it matters:** the appeal route is operational knowledge a caregiver needs when a
  re-registration downgrades someone (A6). We carry Wheel-Trans; I did not see the appeal
  route in the inventory summary.
- **URLs:** `https://portal.ttc.ca/` (not fetched — login wall, **NEEDS BROWSER**);
  `https://www.ttc.ca/wheel-trans/how-to-appeal-a-decision` (linked from the Wheel-Trans index,
  **not fetched — ran out of budget**);
  `https://www.ttc.ca/wheel-trans/eligibility-re-registration-program` (same).
- **Confidence:** MEDIUM — the facts are from the Dec 2024 board report, the child pages are
  unfetched. **Depth on an existing row, not a new entity.**

### B5. TTC Accessible Flashcard
- A free card a rider shows the operator to request the bus ramp without speaking. Named in
  Access Summer 2026. Small; listed for completeness. **Confidence: MEDIUM.** Depth item.

### B7. TTC "Please Offer Me a Seat" Program
- **What it is:** a free button or card a rider wears/shows to ask other passengers for a
  seat. *"The Please Offer Me a Seat Program provides assistance to customers with
  accessibility needs in finding or obtaining a seat when travelling on TTC vehicles."*
- **Disability hook:** for customers with disabilities (explicitly including non-visible ones),
  pregnant customers, and older passengers. The key eligibility fact is that there is **no
  eligibility test and no disclosure requirement**: *"They will not be required to give reasons
  or explain why they may need a seat."* Voluntary; does not guarantee a seat.
- **Cost:** free. **How to get it:** ask any Customer Service Agent or collector booth at any
  TTC station.
- **URL:** `https://www.ttc.ca/accessibility/Easier-access-on-the-TTC/TTCs-Please-Offer-Me-a-Seat-Program`
  — **LOADED-OK**; parent `https://www.ttc.ca/accessibility` — **LOADED-OK**.
- **Currency evidence:** weak — the page ties the program to the TTC's **2018-2022** Corporate
  Plan and shows no launch or review date. The page is live and linked from the current TTC
  accessibility index, which is the best currency I have.
- **Confidence:** **MEDIUM** — real, free, disability-facing, and on a live official page, but
  low-value and the only date reference is a lapsed corporate plan.
- **New?** Not in the inventory. This is the Toronto counterpart of the sunflower-lanyard
  pattern (D6) — the TTC has its *own* non-visible-disability courtesy scheme and never needed
  the Sunflower one.

### B8. ⚠ Link rot on the already-carried TTC Support Person Assistance Card
- The TTC's **current** accessibility index links the Support Person Assistance Card to a
  legacy CMS path — `/TTC/DevProto/Home/Fares-and-passes-old/Other passes/Support Person
  Assistance Card` — which is not a resolvable public URL. My two direct attempts
  (`https://www.ttc.ca/accessibility/Support-Person-Assistance-Card`) returned **404**.
- **Action for the verifier:** whatever URL we currently ship for this row should be
  re-checked; the TTC has moved this page and its own index has not caught up.
- Separately, the Dec 2024 TTC board report commits to *"Rollout a new PRESTO-enabled Support
  Person Card"* — so the card itself is changing form. Currency + change both live here.
- **Confidence:** HIGH that the linked path is broken; MEDIUM on the PRESTO rollout status.
- **New?** Correction to an existing row.

### B9. City of Toronto Home Healthcare Waste — free dialysis waste collection exemption
- **What it is:** the City collects home healthcare waste (sharps, needles, lancets, injectors,
  pre-filled pens; and dialysis tubing, IV bags, catheters, colostomy bags, dressings,
  **incontinence products**, disposable PPE). Free. Separately, there is a **certified
  exemption for dialysis waste collection**.
- **Disability/medical hook (quoted):** *"To be eligible for this exemption, an application form
  must be filled out and certified by your Physician, Nurse or Home Dialysis Associate."*
- **Cost:** free. Toxic Taxi pickup for 10–50 L/kg quantities is also free, arranged via **311**.
- **How to apply:** call **311** for the application form.
- **URL:** `https://www.toronto.ca/services-payments/recycling-organics-garbage/houses/what-goes-in-my-garbage/home-healthcare-waste/`
  — **LOADED-OK**, *"Date modified: April 22, 2024."*
- **Confidence:** MEDIUM-HIGH — real, free, explicitly clinician-certified, on a live City page,
  but the page date is the oldest of anything I found (2024-04-22).
- **Why it matters:** a family managing home dialysis or heavy incontinence-product volume in
  Toronto is otherwise paying excess-garbage fees. Small, unglamorous, and exactly the kind of
  thing no directory carries.
- **New?** Not in the inventory. Low value on its own; genuinely useful in a home-dialysis answer.
- **Related negative:** the garbage **bin-size fee** page publishes **no** medical/disability
  volume exemption — the only relief there is income-based (see Part C).

### B6. Adapted & Inclusive Recreation — the sub-program list (depth on an existing row)
Not a new entity, but the AIS row is thin in our inventory and the City publishes a full
program catalogue with a hard eligibility gate that matters:
- **Gate:** *"Participants must be able to follow verbal and visual instructions and function
  independently within the activity ratio."* Registration requires an **AIS membership**,
  obtained via a call to **416-395-6128 at least 4 weeks before registration**, a Participant
  Information Package, and an **in-person assessment meeting**.
- **Inclusive-services limits:** *"Inclusive services cannot be provided for evenings and
  weekends in the summer, for museum camps…or in cases where participants require 1:1 support
  for behavioural, personal or medical care."* Max **2 weeks per child** for summer camps;
  **one activity per season**.
- **1:1 support is the family's responsibility:** a participant needing 1:1 for personal care,
  intense behaviour support or medical care must bring their own support person (agency staff,
  family member, or a volunteer **minimum 14 years old**) and complete an *external support
  agreement*.
- **Programs published:** Adapted Arts; Adapted Dance; **Adapted CampTO Explore**; **Adapted
  CampTO Plus**; Virtual CampTO; Adapted Active8 (19+); Adapted Recreation (6-12, 13-29);
  Adapted Social (13-29, 19+); Adapted Cooking (6-12, 13-29); Adapted Sports; ParaSport Sledge
  Hockey; ParaSport Wheelchair Basketball (13-29); Adapted Fitness; **Adapted Leisure Swim
  (FREE)**; Adapted Ultra Swim (1:3 ratio); Adapted SPLASH Swim Team; Adapted Aquatic Games;
  Virtual Adapted Activities; Adapted Ski.
- **URL:** `https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/accessible-recreation/`
  — **LOADED-OK**, *"Date modified: September 25, 2025."*
- **Checklist relevance:** `adapted_inclusive_recreation` (carried) and **`camp_subsidy`** —
  Adapted CampTO is the City's adapted camp; the *fee* route for it is the Welcome Policy.
- **Confidence:** HIGH. **New?** Depth, not a new entity.

---

## PART C — CURRENCY EVIDENCE for programs we already carry

| Row we carry | Dated evidence it is running | Source |
|---|---|---|
| Toronto Rent Bank | 2026 budget: **$10.8M total, ~2,800 families**, up **$2.6M** year over year, expected to help 600 more households (3,000+ in 2026); "nearly doubled since 2023" | Mayor's 2026 budget release + CBC Toronto |
| Canada-Ontario Housing Benefit (Toronto admin) | Still administered but **rationed** — see A3 | EX staff letter 2025-09-26 |
| Toronto Public Health Dental Care | page live, *date modified 2026-02-12*; adult 18-64 CDCP intake open, 416-338-7600 | toronto.ca dental page |
| Adapted and Inclusive Recreation Services | full program catalogue live, *date modified 2025-09-25*; hotline 416-395-6128 | toronto.ca accessible-recreation |
| Wheel-Trans | Access Summer 2026 newsletter; TTC Annual Public Forum on Accessible Transit **Tue Nov 10, 2026**, MaRS, 101 College St, hybrid, captioning + ASL + attendant care | ttc.ca |
| Fair Pass Transit Discount Program | still advertised in Access Summer 2026 as **36% single-ride discount, 21% monthly pass discount** for eligible low-income Toronto residents | ttc.ca Access Summer 2026 |
| Housing Stabilization Fund | live City page; eligibility explicitly includes **ODSP recipients** and OW recipients and Emergency Assistance | toronto.ca HSF page |
| Toronto Hardship Fund | live City page: *"help if you need to pay for special health-related items"*, for **OW or ODSP** recipients | toronto.ca hardship-fund page |
| Property Tax, Water and Solid Waste Relief | live on the financial-support-for-homeowners page, *date modified 2026-03-23*, explicitly *"low-income seniors or low-income persons with disabilities"* | toronto.ca |
| — its **solid waste** arm, named separately | **Single-Family Residential Low-Income Relief Program**: rebate **$72.41–$227.01/yr** depending on bin size, for *"seniors or persons living with a disability who have a household income of $62,000 or less"*. Dollar figures + threshold are current as of *date modified 2026-06-29*. Worth carrying as named sub-detail — the rebate name differs from the umbrella row name. | `toronto.ca/services-payments/recycling-organics-garbage/houses/garbage-bin-sizes-fees/` **LOADED-OK** |
| Welcome Policy | see A9 — amounts **$683.04 / $314.60**, *date modified 2026-06-24*; 2026 budget adds $0.5M for higher utilization | toronto.ca + 2026 P&R budget notes |
| Adapted & Inclusive Recreation staffing | 2024: A&I team trained 147 full-time programmers + 200+ senior part-time staff; Adapted Integrated Management System being modernised under the Registration and Booking Transformation Project | MYAP 2024 Status Report (Aug 21 2025) |

---

## PART D — CHECKED AND RULED OUT (so nobody re-sweeps them)

- **D1. 2025-2029 Disability Inclusion Action Plan** — 85 actions, adopted July 2025. I
  extracted all 60 pages and grepped for subsidy/grant/fund/program language. It is a
  **corporate accessibility commitment plan**, not a benefit catalogue. The only *fund* in it
  is the Vehicle-for-Hire Accessibility Fund (see D2). **No new resident-facing City disability
  benefit program was created by it.** That is a useful negative: the City did not quietly
  launch a new disability benefit in 2025-2029 planning.
- **D2. Vehicle-for-Hire Accessibility Fund Program** — **NOT a family-facing benefit.** It is
  an industry grant: in 2024 the City *"disbursed over $1 million dollars to 175 wheelchair
  accessible taxicab owners and vehicle-for-hire drivers… in recognition of their higher
  operating costs."* Funded by a regulatory charge on industry members who do not provide
  accessible service. Out of scope. Source: MYAP 2024 Status Report.
- **D3. Eviction Prevention in the Community (EPIC)** — six City-funded agency programs
  (Agincourt Community Services Association, Albion Neighbourhood Services, Good Shepherd
  Ministries, Midaynta Community Services, The Neighbourhood Group, The Housing Help Centre),
  funding term **April 1, 2025 – March 31, 2028**. Page publishes **no disability-specific
  stream**. Generic homelessness prevention → routing knowledge, not a row. Source
  `https://www.toronto.ca/services-payments/grants-incentives-rebates/housing-homelessness-grants/homelessness-prevention/`
  — **LOADED-OK**, *date modified 2026-04-13*.
- **D4. Emergency Energy Fund (EEF)** — City program for energy arrears/disconnection, low
  income, **no disability hook published**. Routing knowledge, not a row.
- **D5. FitnessTO** — City recreation membership program; announced **September 23, 2023**
  (outside window) and the announcement contains **no disability or support-person provision**.
  Discounts are age-based (60+, youth 13-18). Out of scope.
- **D6. Billy Bishop Toronto City Airport Hidden Disabilities Sunflower Program** — launched
  **January 15, 2025**, free lanyards/stickers. Airport-operator courtesy scheme, not a benefit
  program, and the TTC has only *"explored the feasibility of a new pilot, such as the Hidden
  Disabilities Sunflower Program"* — no TTC launch found. Out of scope; recorded so it is not
  re-chased.
- **D7. Ontario Seniors Dental Care Program (Toronto delivery)** — 65+ only, out of our age
  bound. Contact recorded anyway: 416-916-0204 / 1-833-207-4435.
- **D8. Toronto Adult Day Programs / Supportive Housing Program for Seniors** — published under
  seniors services; **not** dispositioned as in-scope (unlike Homemakers & Nurses, which
  publishes an explicit 18+ disability route). Flagged for a future age-scope check.
- **D9. Toxic Taxi** (free household hazardous waste pickup) — no disability eligibility prose
  found. Out of scope.

---

## PART E — LABOUR DISRUPTION (flagged, NOT row facts)

Per the standing ruling — Layer 1 records the **persistent state** of the landscape; a strike
or a paused intake is not a row edit, a dissolution/closure/rename is.

- **Nothing found.** I did not surface any Toronto disability-service strike, lockout or
  paused intake in the 2024-08 → 2026-08 window in my own sweep. This is a **thin negative,
  not a verified absence** — my WebSearch budget was exhausted before I could run the
  dedicated labour queries. See hunt file. Two sub-agents were tasked with news and council
  sweeps that would surface these; their output is folded in below if it arrived.
- **Category note for the verifier:** A1 (Toronto Renovates) is a **discontinuation** = row
  edit. A2 (snow clearing) is a **replacement/absorption** = row edit. A3 (COHB) is a
  **funding-level change with a real availability consequence** = row edit on availability
  prose, not a deletion. A5/A6 are **policy changes** = row edits. Nothing found in this sweep
  falls in the "strike / temporary pause, do not edit" bucket.

---

## PART F — SUB-AGENT FINDINGS (folded in)

Two sub-agents were spawned (declared in the hunt file). Their returned content is recorded
in the hunt file and in:
- `findings/05_news_sub_council.md` (City of Toronto council/committee sweep)
- `findings/05_news_sub_agency.md` (local news + agency press-release sweep)

**Status at time of writing: not yet returned.** Anything they surface should be read
alongside Part A above — in particular they were both asked to settle the Toronto Renovates
question independently, and the agency agent was asked specifically about **community legal
clinic amalgamations** in Toronto (Legal Aid Ontario funding pressure has driven clinic
mergers province-wide, and we carry six Toronto clinics as separate rows — a merger there
would be a multi-row correction).
