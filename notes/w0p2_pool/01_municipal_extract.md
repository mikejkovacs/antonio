# Toronto W0P2 — STRUCTURED EXTRACT of the 01-MUNICIPAL file family
Source files: findings/01_municipal.md · findings/01_municipal_hunt.md · findings/01_municipal_sub_ops.md · findings/01_municipal_sub_tpl_tph.md
Judged ALREADY_CARRIED against inventory.md. No cross-family dedup attempted.

### 1. Toronto Renovates Homeowners Program (DISCONTINUED)
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: "lower-income seniors and persons with disabilities who own a home in the City of Toronto and wish to make health or safety repairs or accessibility modifications to their homes"; eligibility was "a resident of the city, over age 65 or a person with a disability and meets the income threshold"
AGES: 65+ OR person with a disability (no separate floor published)
COST: was up to $25,000 forgivable loan for home modification; accessibility work could be a grant to $5,000 under provincial Ontario Renovates rules
ROUTE: gone — City's own 311 KB: "Due to insufficient provincial program funding, the Toronto Renovates Homeowners Program has been discontinued and is not expected to be reactivated. City staff are in the process of contacting those who have submitted applications to inform them of the program discontinuation."
URLS: https://www.toronto.ca/community-people/employment-social-support/housing-support/financial-support-for-homeowners/toronto-renovates-homeowners-program/ — 301 REDIRECT · https://www.toronto.ca/community-people/employment-social-support/housing-support/toronto-renovates-homeowners/ — 404 · https://www.toronto.ca/community-people/housing-shelter/financial-support-for-housing/financial-support-for-homeowners/ — LOADED-OK · https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cw0zCAA — JS-only
CONTACT: —
CURRENCY_EVIDENCE: successor parent page Date Modified March 23, 2026 lists no repair/accessibility program; Wayback CDX for the program URL 200 through 20230614 → 302 on 20240204 → 301 on 20240927; 311 discontinuation notice published ~March 2024
FINDER_CONFIDENCE: high (that Toronto has NO municipal home-accessibility/repair program today)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Settles the inventory's one undispositioned cell `home_accessibility_repair` as a verified absence; live routes are provincial/federal (OHVMP via March of Dimes, ADP, Home Accessibility Tax Credit) and already carried.
SOURCE_SECTION: 01_municipal.md — "REQUIRED DELIVERABLE: home_accessibility_repair — SETTLED AS ABSENCE"; 01_municipal_hunt.md — "VERIFIED ABSENCES" item 1

### 2. Homemakers and Nurses Services (HMNS) — City of Toronto
KIND: program
CATCHMENT: City of Toronto — must "live in a self-contained unit within the City of Toronto" (excludes rooming houses, shelters, retirement homes)
DISABILITY_HOOK: "18 years of age or over (priority is given to applicants who are seniors)" and applicants must have "a physical disability or mental condition that a physician confirms, in writing, is not expected to improve; OR are sixty-five years of age or over and have a sustained or periodic impairment"
AGES: 18+ (under-65 route is the physician-confirmed disability clause; NOT seniors-only despite the /seniors-services/ URL path)
COST: income and liquid-asset tested ("Limited income and liquid assets per financial assessment"); subsidy-approved; no fee schedule published
ROUTE: call 416-392-8579 → telephone screening by intake caseworker → home visit for financial + functional assessment → subsidy/service approval → verification letter + agency assignment → agency schedules service; there is a wait list
URLS: https://www.toronto.ca/community-people/children-parenting/seniors-services/seniors-health-services/homemakers-and-nurses-services/ — LOADED-OK · https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/ — LOADED-OK · https://www.toronto.ca/311/knowledgebase/kb/docs/articles/long-term-care-homes-and-services/resident-care-and-services/homemakers-and-nurses-services-program-hmns.html — JS-only · https://www.toronto.ca/community-people/employment-social-support/support-for-people-in-financial-need/homemakers-nurses-services/ — 404 (guessed) · https://www.toronto.ca/community-people/children-parenting/seniors-services/seniors-health-services/ — not fetched
CONTACT: 416-392-8579; ltc-comm@toronto.ca; 3-1-1
CURRENCY_EVIDENCE: program page Date Modified January 21, 2026; live intake phone line; described current 6-step intake process
FINDER_CONFIDENCE: high (both finders independently: HIGH)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Fills the open `homemaking_support` checklist cell with quoted 18+ disability eligibility prose, found independently by two finders who transcribed the same clause and same intake line.
SOURCE_SECTION: 01_municipal.md — "HIGH CONFIDENCE" (finder's own) AND merged "Sub-agent B" block; 01_municipal_sub_ops.md — "FINDS"

### 3. Every Child Belongs (Special Needs Resourcing in licensed child care)
KIND: program
CATCHMENT: City of Toronto — children enrolled in Toronto licensed child care (centre-based or licensed home child care)
DISABILITY_HOOK: for "children with extra support needs", and the page states "The term 'extra support needs' refers to 'special needs'"; "Each child care program has access to an Every Child Belongs Resource Consultation Staff who works with the child care program and family to develop strategies and carry out individualized support plans for a child."
AGES: child-care age range (0–12 in licensed care); not separately stated on the page
COST: no fee to the family — attached to the child care program, not billed
ROUTE: if already in licensed care, ask the centre Supervisor or the home child care agency Home Visitor to "make a request for service"; if not yet in a program, go through the SmartStart Hub
URLS: https://www.toronto.ca/community-people/children-parenting/children-programs-activities/licensed-child-care/services-for-children-with-extra-support-needs/ — LOADED-OK
CONTACT: SmartStart Hub 1-833-575-KIDS (5437); Resource Consultation Staff contact listed on each child care centre's registry page
CURRENCY_EVIDENCE: page Date Modified May 14, 2026; five currently-named delivery agencies
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Significant municipal disability program for the 0–12 cohort with nothing comparable carried for Toronto.
SOURCE_SECTION: 01_municipal.md — "HIGH CONFIDENCE"

### 4. Centennial Infant and Child Centre
KIND: provider
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as one of five agencies contracted by City of Toronto Children's Services to deliver Every Child Belongs resource consultation to "children with extra support needs"
AGES: —
COST: —
ROUTE: via the child's licensed child care centre Supervisor, or SmartStart Hub 1-833-575-KIDS
URLS: https://www.toronto.ca/community-people/children-parenting/children-programs-activities/licensed-child-care/services-for-children-with-extra-support-needs/ — LOADED-OK (names the agency)
CONTACT: —
CURRENCY_EVIDENCE: named on a City page Date Modified May 14, 2026
FINDER_CONFIDENCE: high (that it is a current named delivery agency); no org page loaded
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Finder explicitly flagged it as not in inventory and passed it to the org-tier verifier; settling fact = its own website confirming Toronto catchment and service scope.
SOURCE_SECTION: 01_municipal.md — "Every Child Belongs" → Knock-on

### 5. Silver Creek Centre for Early Learning & Development
KIND: provider
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as one of five Every Child Belongs delivery agencies for "children with extra support needs"
AGES: —
COST: —
ROUTE: via the child's licensed child care centre Supervisor, or SmartStart Hub 1-833-575-KIDS
URLS: https://www.toronto.ca/community-people/children-parenting/children-programs-activities/licensed-child-care/services-for-children-with-extra-support-needs/ — LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: named on a City page Date Modified May 14, 2026
FINDER_CONFIDENCE: high (as a named delivery agency); no org page loaded
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Flagged by the finder for the org-tier verifier; settling fact = its own site confirming it is a Toronto special-needs early-learning provider.
SOURCE_SECTION: 01_municipal.md — "Every Child Belongs" → Knock-on

### 6. Yes I Can Nursery School
KIND: provider
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as one of five Every Child Belongs delivery agencies for "children with extra support needs"
AGES: —
COST: —
ROUTE: via the child's licensed child care centre Supervisor, or SmartStart Hub 1-833-575-KIDS
URLS: https://www.toronto.ca/community-people/children-parenting/children-programs-activities/licensed-child-care/services-for-children-with-extra-support-needs/ — LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: named on a City page Date Modified May 14, 2026
FINDER_CONFIDENCE: high (as a named delivery agency); no org page loaded
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Flagged by the finder for the org-tier verifier; settling fact = its own site confirming Toronto catchment and integrated/special-needs mandate.
SOURCE_SECTION: 01_municipal.md — "Every Child Belongs" → Knock-on

### 7. Holland Bloorview — Play and Learn site + Scarborough site (Every Child Belongs delivery)
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named as two of the five Every Child Belongs delivery sites serving "children with extra support needs"
AGES: child-care age range (0–12 in licensed care)
COST: no fee to family
ROUTE: via the child's licensed child care centre Supervisor, or SmartStart Hub 1-833-575-KIDS
URLS: https://www.toronto.ca/community-people/children-parenting/children-programs-activities/licensed-child-care/services-for-children-with-extra-support-needs/ — LOADED-OK
CONTACT: SmartStart Hub 1-833-575-KIDS (5437)
CURRENCY_EVIDENCE: named on a City page Date Modified May 14, 2026
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes (Holland Bloorview is an inventory org)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Adds a named municipal child-care resourcing role (two sites) to a provider row we already carry.
SOURCE_SECTION: 01_municipal.md — "Every Child Belongs" → Delivering agencies / Knock-on

### 8. Wheel-Trans Travel Training (TTC)
KIND: program
CATCHMENT: Toronto (TTC service area)
DISABILITY_HOOK: "for all Wheel-Trans customers who are required to take conventional transit" — eligibility derivative of Wheel-Trans registration, which is itself disability-tested; program goal "to support customers who want to learn how to travel safely and independently on the TTC's conventional system."
AGES: not restricted on the page (any Wheel-Trans customer)
COST: free; up to four individual accompanied sessions (trip planning, wayfinding, PRESTO use, boarding, accessibility features, problem-solving)
ROUTE: email traveltraining@ttc.ca or call 416-472-2393
URLS: https://www.ttc.ca/accessibility — LOADED-OK · https://www.ttc.ca/wheel-trans/family-of-services/travel-training — LOADED-OK (also serves a Travel Training Brochure 2.38 MB + Handbook 6.85 MB)
CONTACT: traveltraining@ttc.ca · 416-472-2393
CURRENCY_EVIDENCE: "Since 2017 … over 700 Travel Training sessions" (TTC Access newsletter, Summer 2025 issue live on ttc.ca); live booking email + phone on the current page
FINDER_CONFIDENCE: high
ALREADY_CARRIED: partial (Wheel-Trans itself is carried; Travel Training is not)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Operationally critical for families being moved off door-to-door service onto Family of Services conditional trips.
SOURCE_SECTION: 01_municipal.md — "HIGH CONFIDENCE"

### 9. Front or Side Door Garbage/Waste Collection (accessible waste set-out)
KIND: program
CATCHMENT: City of Toronto curbside-collection households
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: the City's own "City Services for People with Disabilities" hub lists "Front or Side Door Garbage Collection program" under Home-Related Support; the physician sign-off requirement ("The application must be signed by your physician") comes from a third-party summary (Senior Toronto), not a City-hosted page; sub-agent B states "I could not load a toronto.ca page carrying the eligibility prose verbatim"
AGES: not published
COST: free / no fee found
ROUTE: application form via 311 (request a mail-out or print from toronto.ca); form requires a physician signature per the third-party summary
URLS: https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/ — LOADED-OK · https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cvfgCAA&searchTerm=side%20door — JS-only · https://www.toronto.ca/311/knowledgebase/kb/docs/articles/solid-waste-management-services/collections-operations/daytime-collections/front-or-side-door-garbage-collection-applications-not-picked-up.html — JS-only · https://www.toronto.ca/services-payments/recycling-organics-garbage/houses/set-out-tips/ — LOADED-OK (no mention, mod. Jan 15 2026) · https://www.toronto.ca/services-payments/recycling-organics-garbage/houses/ — LOADED-OK (no mention) · https://seniortoronto.ca/content/front-or-side-door-garbage-collection — DNS failure (ENOTFOUND)
CONTACT: 311 (416-338-CITY / 416-338-0889 outside Toronto)
CURRENCY_EVIDENCE: currently linked from the City's live disability services index; live 311 service-request path; no dated City page for the program itself
FINDER_CONFIDENCE: main file "high that it exists and is disability-gated; medium on the exact published eligibility wording"; sub-agent B "LOW-MEDIUM"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: The single settling fact is the JS-only 311 article's eligibility wording and whether a physician signature is actually required; recurring real-world ask from families with a wheelchair user.
SOURCE_SECTION: 01_municipal.md — "HIGH CONFIDENCE" (finder's own) AND merged "Sub-agent B" block; 01_municipal_sub_ops.md — "FINDS"

### 10. TTC "Please Offer Me a Seat" program
KIND: program
CATCHMENT: TTC system, Toronto
DISABILITY_HOOK: for "customers with a disability, customers who are pregnant, or customers who are elderly"; users "are not required to explain why they need a seat" and participation "is completely voluntary."
AGES: not restricted
COST: free
ROUTE: ask a Customer Service Agent or a Collector Booth at any TTC station for a button or card
URLS: https://www.ttc.ca/accessibility — LOADED-OK · https://www.ttc.ca/accessibility/Easier-access-on-the-TTC/TTCs-Please-Offer-Me-a-Seat-Program — LOADED-OK
CONTACT: TTC Customer Service https://www.ttc.ca/customer-service/contact-us
CURRENCY_EVIDENCE: live page in the current accessibility tree; originated under the TTC 2018–2022 Corporate Plan and still published; no recent date stamp
FINDER_CONFIDENCE: high on existence and eligibility; medium on "actively distributed"
ALREADY_CARRIED: no (distinct from the TTC Support Person Assistance Card already carried)
SUGGESTED_DISPOSITION: PHONE
RATIONALE: Finder says "worth one confirmation call" that buttons/cards are still actively distributed; everything else is quoted and live.
SOURCE_SECTION: 01_municipal.md — "HIGH CONFIDENCE"

### 11. Adult Day Programs at City-operated long-term care homes
KIND: program
CATCHMENT: Toronto; "Have a valid Ontario Health Card number and be an Ontario resident"
DISABILITY_HOOK: serves "individuals living in the community who are physically frail, have a cognitive impairment or are socially isolated"; eligibility bullets "Have assessed needs which can be met by the program"; "Caregiver assessed and in need for regular periods of respite, which can be met by the program"; "Be self-medicating"; "Able to weight-bear and require no more than one-person assistance with transferring"; "Not active exit-seeking or high-risk behaviours"; "Must not require heavy physical care or have severe cognitive impairment."
AGES: no minimum age published; page frames it as "seniors living in the community"; both finders flagged this as the unresolved question
COST: not published on the City page; a search summary states "There is usually a fee to participate, and subsidies may be available" — unverified against a City fee schedule
ROUTE: assessment required; contact the home directly; "A Day Program agreement must be signed for all new clients prior to the first attendance day"
URLS: https://www.toronto.ca/community-people/children-parenting/seniors-services/seniors-recreation-and-things-to-do/adult-day-programs/ — LOADED-OK · https://www.toronto.ca/community-people/children-parenting/seniors-services/senior-caregiver-supports/ — not fetched
CONTACT: Bendale Acres (Scarborough) 416-397-7020 · Katie.Paterson@toronto.ca | Cummer Lodge (North York) 416-392-9502 · Stefania.Ramirez@toronto.ca | Kipling Acres (Etobicoke) 416-392-2299 · Tony.Disepolo@toronto.ca
CURRENCY_EVIDENCE: page Date Modified May 12, 2026; three named staff contacts with individual City email addresses
FINDER_CONFIDENCE: medium (both finders)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: PHONE
RATIONALE: The single settling fact is whether an under-65 adult (e.g. 45 with acquired brain injury or early-onset dementia) can be admitted — one call to any of the three named contacts settles it; touches the `respite_provider` cell at the municipal tier.
SOURCE_SECTION: 01_municipal.md — "MEDIUM CONFIDENCE" (finder's own) AND merged "Sub-agent B" block; 01_municipal_sub_ops.md — "FINDS"

### 12. AIS — Snoezelen multi-sensory room (Agincourt Recreation Centre)
KIND: depth
CATCHMENT: City of Toronto — Agincourt Recreation Centre, 31 Glen Watford Dr., Scarborough
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: it is a bookable sub-service inside the City's Adapted & Inclusive Recreation Services (AIS), which is disability-scoped; no separate eligibility clause quoted
AGES: —
COST: $8.50 per 45-minute session; book min. 48 hours ahead; 24-hour cancellation or you are charged
ROUTE: phone 416-395-6128
URLS: https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/accessible-recreation/ — LOADED-OK (mod. Sept 25 2025) · .../accessible-recreation-facilities-equipment/ — LOADED-OK (mod. April 7 2026)
CONTACT: AIS hotline 416-395-6128 · aiscw@toronto.ca
CURRENCY_EVIDENCE: pages modified 2025-09-25 and 2026-04-07; live price and booking rules
FINDER_CONFIDENCE: high on the facts; medium on whether it is a row or row-depth
ALREADY_CARRIED: partial (parent AIS row carried; this detail is not)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Separately bookable and separately priced under a row we already hold — enriches AIS rather than being a new row (finder's own recommendation, verifier's call).
SOURCE_SECTION: 01_municipal.md — "MEDIUM CONFIDENCE" → "Adapted & Inclusive Recreation Services — bookable sub-services"

### 13. AIS — Therapeutic pool & fitness access, York Recreation Centre
KIND: depth
CATCHMENT: City of Toronto — York Recreation Centre
DISABILITY_HOOK: "Gated by medical documentation: requires documentation from a regulated practitioner confirming the disability/injury and prescribing the activity" (finder's transcription of the published gate)
AGES: —
COST: not stated (drop-in, no booking)
ROUTE: drop-in; pool therapy Mon/Fri 2:45–3:45 p.m.; fitness therapy Mon–Fri 9:20–10:50 a.m.
URLS: https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/accessible-recreation/ — LOADED-OK · .../accessible-recreation-facilities-equipment/ — LOADED-OK
CONTACT: 416-392-9675 (York Recreation Centre); AIS hotline 416-395-6128 · aiscw@toronto.ca
CURRENCY_EVIDENCE: pages modified 2025-09-25 / 2026-04-07; live weekly schedule
FINDER_CONFIDENCE: high on the facts; medium on row vs row-depth
ALREADY_CARRIED: partial (parent AIS row carried)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A separately gated sub-service (practitioner documentation required) under an existing row.
SOURCE_SECTION: 01_municipal.md — "Adapted & Inclusive Recreation Services — bookable sub-services"

### 14. AIS — Sledge (adaptive skating) loan
KIND: depth
CATCHMENT: City of Toronto — public leisure skates
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: adaptive equipment offered under the disability-scoped AIS service; no eligibility clause quoted
AGES: —
COST: free public use at leisure skates
ROUTE: request via the AIS hotline 416-395-6128 or aiscw@toronto.ca, minimum 10 business days notice
URLS: https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/accessible-recreation/ — LOADED-OK · .../accessible-recreation-facilities-equipment/ — LOADED-OK
CONTACT: 416-395-6128 · aiscw@toronto.ca
CURRENCY_EVIDENCE: pages modified 2025-09-25 / 2026-04-07; live 10-business-day notice rule
FINDER_CONFIDENCE: high on the facts; medium on row vs row-depth
ALREADY_CARRIED: partial (parent AIS row carried)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Operational lead-time fact attached to an existing row.
SOURCE_SECTION: 01_municipal.md — "Adapted & Inclusive Recreation Services — bookable sub-services"

### 15. AIS — Aquatic chairs, lift chairs, portable lift with sling; warm-water pools
KIND: depth
CATCHMENT: City of Toronto — portable lift at Douglas Snow Aquatic Centre; warm-water pools city-wide
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: accessibility equipment inventory published under the City's disability-services recreation pages
AGES: —
COST: —
ROUTE: AIS hotline
URLS: https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/accessible-recreation-facilities-equipment/ — LOADED-OK (mod. April 7 2026)
CONTACT: 416-395-6128 · aiscw@toronto.ca
CURRENCY_EVIDENCE: page Date Modified April 7, 2026; warm-water pools stated at 88–92°F
FINDER_CONFIDENCE: high on the facts; medium on row vs row-depth
ALREADY_CARRIED: partial (parent AIS row carried)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Facility/equipment attributes that enrich the existing AIS row.
SOURCE_SECTION: 01_municipal.md — "Adapted & Inclusive Recreation Services — bookable sub-services"

### 16. AIS membership prerequisite — annual renewal + four-week registration lead time
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: an administrative prerequisite of the disability-scoped AIS service (Participant Information Package)
AGES: —
COST: —
ROUTE: submit the Participant Information Package; must be renewed every year by resubmitting it; contact the AIS hotline at least four weeks before registration
URLS: https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/accessible-recreation/ — LOADED-OK
CONTACT: 416-395-6128 · aiscw@toronto.ca
CURRENCY_EVIDENCE: page Date Modified September 25, 2025
FINDER_CONFIDENCE: high on the facts
ALREADY_CARRIED: no (finder: "neither is in our row")
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Finder names the four-week lead time and annual renewal as "the two operational facts most likely to burn a family" and absent from the carried AIS row.
SOURCE_SECTION: 01_municipal.md — "Adapted & Inclusive Recreation Services — bookable sub-services"

### 17. AIS — Inclusive Support Worker limits and external support agreement
KIND: depth
CATCHMENT: City of Toronto recreation programs citywide
DISABILITY_HOOK: "Individuals who require 1:1 support due to personal care needs, intense behavioural support and/or medical care … will be required to arrange for an external support staff"
AGES: external support staff may be "a family member, or a volunteer aged 14+"
COST: —
ROUTE: an external support agreement must be completed; support may be agency staff, a family member, or a volunteer aged 14+
URLS: https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/accessible-recreation/ — LOADED-OK
CONTACT: 416-395-6128 · aiscw@toronto.ca
CURRENCY_EVIDENCE: page Date Modified September 25, 2025
FINDER_CONFIDENCE: high on the facts
ALREADY_CARRIED: partial (parent AIS row carried; the limits are not)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Published caps (max two weeks per child for summer camps citywide; one recreation activity per season; not available evenings/weekends in summer, at museum camps, or Creative Arts Centre activities) materially change what a family can expect from a row we already hold.
SOURCE_SECTION: 01_municipal.md — "Adapted & Inclusive Recreation Services — bookable sub-services"

### 18. SmartStart Hub (Toronto) — designated agent Surrey Place
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: entry point "to services and supports offered by agencies that serve children with extra support needs"
AGES: "birth until the age of 19, or up to age 21 if they are in school and living in Ontario"
COST: free
ROUTE: call 1-833-575-KIDS (5437)
URLS: https://www.toronto.ca/community-people/children-parenting/children-programs-activities/licensed-child-care/services-for-children-with-extra-support-needs/ — LOADED-OK · https://www.ontario.ca/page/smartstart-hubs-guidelines — indexed (provincial)
CONTACT: 1-833-575-KIDS (5437); Surrey Place 416-925-5141
CURRENCY_EVIDENCE: cited as the current referral route on a City page modified 2026-05-14; the same 1-833 number surfaced independently by sub-agent A via the Toronto Public Health transfer route
FINDER_CONFIDENCE: medium-high — "the Toronto-Hub-is-Surrey-Place mapping came from search synthesis rather than a Surrey Place page I loaded myself"
ALREADY_CARRIED: partial (Surrey Place carried as an org; the SmartStart Hub designation and the 1-833 number are not)
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settles the `smartstart_or_child_access` cell; the settling fact is a surreyplace.ca page stating the SmartStart Hub designation.
SOURCE_SECTION: 01_municipal.md — "MEDIUM CONFIDENCE"

### 19. TTC Community Bus (routes 400–406)
KIND: program
CATCHMENT: six named corridors — 400 Lawrence Manor · 402 Parkdale · 403 South Don Mills · 404 East York · 405 Etobicoke · 406 Scarborough-Guildwood
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: "weak by eligibility, real by design"; the page says "Anyone can ride a Community Bus — not just Wheel-Trans customers" and Wheel-Trans registration is not required; it sits inside the Wheel-Trans Family of Services as the low-barrier option for riders with mobility limitations
AGES: not restricted
COST: standard TTC fare
ROUTE: fixed schedule, no advance booking; board at stops or flag anywhere along the route
URLS: https://www.ttc.ca/wheel-trans/learn-more-about-community-bus — LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: Route 406 Scarborough-Guildwood launched June 24, 2025 as a nine-month pilot (Tue–Thu, 9:30 a.m.–6 p.m., Scarborough Centre ↔ Guildwood GO)
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Open-to-all eligibility makes it arguably routing knowledge rather than a disability row, and the 406 nine-month pilot from June 2025 expired ~March 2026 — its current status is unconfirmed; one check of the live route list settles both.
SOURCE_SECTION: 01_municipal.md — "MEDIUM CONFIDENCE"

### 20. Emergency Energy Fund (EEF) — City of Toronto
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — published eligibility is "Low-income Toronto residents" with no disability hook
AGES: not published
COST: covers reconnection, disconnection prevention and energy arrears (hydro/gas/oil)
ROUTE: not captured beyond the City homeowners financial-support page
URLS: https://www.toronto.ca/community-people/housing-shelter/financial-support-for-housing/financial-support-for-homeowners/ — LOADED-OK (mod. March 23, 2026)
CONTACT: —
CURRENCY_EVIDENCE: live on the homeowners page, parent modified 2026-03-23
FINDER_CONFIDENCE: low / "probably out"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic low-income with no disability hook — routing knowledge, not a row (the disability-relevance inclusion rule); recorded so nobody re-hunts it.
SOURCE_SECTION: 01_municipal.md — "LOW / PROBABLY OUT (recorded so nobody re-hunts them)"; 01_municipal_hunt.md — "Deliberately not swept"

### 21. Ontario Works home-cost reimbursements — Home Energy Conservation Costs / Home Safety Costs
KIND: depth
CATCHMENT: City of Toronto (Ontario Works recipients)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — gated on OW receipt, not disability
AGES: not published
COST: Home Energy Conservation Costs one-time up to $50 (caulking, weather-stripping, insulation, flow restrictors); Home Safety Costs smoke alarm up to $25, CO detector up to $50
ROUTE: "Speak to your Ontario Works caseworker."
URLS: https://www.toronto.ca/community-people/housing-shelter/financial-support-for-housing/financial-support-for-homeowners/ — LOADED-OK (mod. March 23, 2026)
CONTACT: —
CURRENCY_EVIDENCE: enumerated on the City homeowners page modified 2026-03-23
FINDER_CONFIDENCE: low / "probably out"
ALREADY_CARRIED: partial (Toronto Employment & Social Services is carried)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Finder's own recommendation — OW discretionary items that "plausibly belong as depth on the TESS row rather than as rows."
SOURCE_SECTION: 01_municipal.md — "LOW / PROBABLY OUT"

### 22. Applying for ODSP through Ontario Works (City of Toronto caseworker role)
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: it is the City's description of its caseworker role in the ODSP Disability Determination Package, i.e. disability-specific by subject matter but with no eligibility clause of its own
AGES: —
COST: health care providers complete the medical forms at no cost
ROUTE: caseworkers distribute the Disability Determination Package; forms can be submitted digitally by the provider; expedited processing if previously approved for ODSP
URLS: https://www.toronto.ca/community-people/employment-social-support/support-for-people-in-financial-need/assistance-through-ontario-works/applying-for-ontario-disability-support-program-through-ontario-works/ — LOADED-OK
CONTACT: Disability Adjudication Unit 416-326-5079 / 1-888-256-6758; DAU, Box B18, Toronto ON M7A 1R3; Health Care Connect 1-800-445-1822
CURRENCY_EVIDENCE: Date Modified April 17, 2025
FINDER_CONFIDENCE: low as a row; the facts themselves are page-sourced
ALREADY_CARRIED: partial (City of Toronto — Toronto Employment & Social Services is carried)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Finder: "Not a distinct program … Useful depth on the Toronto Employment & Social Services row."
SOURCE_SECTION: 01_municipal.md — "LOW / PROBABLY OUT"

### 23. Toxic Taxi (free household hazardous waste pickup)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — listed by the City under services for people with disabilities but with "no disability gate"; minimum quantity thresholds apply
AGES: —
COST: free
ROUTE: via 311
URLS: https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/ — LOADED-OK (lists it)
CONTACT: 311
CURRENCY_EVIDENCE: listed on the current City disability services index
FINDER_CONFIDENCE: low — "Neither is a row"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: No disability gate — fails the disability-relevance inclusion rule despite appearing on the City's disability index.
SOURCE_SECTION: 01_municipal.md — "LOW / PROBABLY OUT"

### 24. Accessible Park Washrooms Map
KIND: program
CATCHMENT: City of Toronto parks
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — informational map listed by the City under services for people with disabilities; no eligibility, no benefit
AGES: —
COST: free
ROUTE: —
URLS: https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/ — LOADED-OK (lists it)
CONTACT: 311
CURRENCY_EVIDENCE: listed on the current City disability services index
FINDER_CONFIDENCE: low — "informational … Neither is a row"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Informational asset, not a benefit or service with an intake — no row.
SOURCE_SECTION: 01_municipal.md — "LOW / PROBABLY OUT"

### 25. City of Toronto community-organisation grant streams (Community Investment Funding, Access & Equity Grants, Toronto Arts Council)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — not swept; these fund organisations, not care receivers
AGES: —
COST: —
ROUTE: —
URLS: —
CONTACT: —
CURRENCY_EVIDENCE: —
FINDER_CONFIDENCE: — (deliberately not swept per the inventory instruction)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Funder-tier; the inventory states the province-wide funder register is already built and instructs not to sweep funding aggregators.
SOURCE_SECTION: 01_municipal.md — "SCOPE NOTE"; 01_municipal_hunt.md — "Deliberately not swept"

### 26. Toronto Paramedic Services — Community Paramedicine Program
KIND: program
CATCHMENT: City-wide; Complex Care Cases eligibility states the client "Lives within the City of Toronto ('M' postal code)"
DISABILITY_HOOK: "provides community based medical care, referrals and system navigation to seniors and vulnerable individuals through home visits, remote consultations and wellness clinics."
AGES: no published age floor or ceiling; CCC explicitly paediatric-weighted ("usually children"); CPLTC skews older but is not published as 65+ only — finder concludes "In scope"
COST: free (City-delivered paramedic service; no fee published)
ROUTE: third-party referral or self/caregiver referral — "receives referrals directly from third party sources, including local hospitals, primary care, community agencies, allied emergency services, as well as clients and caregivers"; "Typically referrals are responded to within one to three business days."
URLS: https://www.toronto.ca/community-people/public-safety-alerts/community-safety-wellbeing-programs/community-paramedicine-program/ — LOADED-OK · https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cw0BCAQ — JS-only · https://www.toronto.ca/311/knowledgebase/kb/docs/articles/toronto-paramedic-services/program-development-and-service-quality/community-safeguard-services/community-paramedicine-programs/community-referrals-by-emergency-medical-services-crems-paramedic-referrals.html — JS-only · https://www.toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261037.pdf — not fetched (PDF)
CONTACT: cphome@toronto.ca · 416-397-4322 (option 1) · Fax 416-696-3500
CURRENCY_EVIDENCE: page carries the current Homebound Vaccination seasonal statement "This program is seasonal and runs from October to March each year" and names Ontario Health atHome (the post-2025 HCCSS successor); a 2026 Budget Notes PDF exists for the division
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: City division with named contacts, structured sub-programs and current org names; no age gate, so in-population.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent B"

### 27. Community Paramedicine — Complex Care Cases (CCC) / Emergency Information Sheet
KIND: depth
CATCHMENT: "Lives within the City of Toronto ('M' postal code)"
DISABILITY_HOOK: "identify clients (usually children) living in the community who have medically complex care requirements"; "Every client is issued a specialized treatment plan (also known as an Emergency Information Sheet) which provides guidance to family members, caregivers, and first responders in the event of a medical emergency requiring a 911 response"; eligibility bullets "Complex treatment requirements outside standard paramedic scope"; "Non-standard hospital destination needs."
AGES: paediatric-weighted ("usually children"); no published floor or ceiling
COST: free
ROUTE: referral-gated — "directly from either the Hospital for Sick Children Complex Care team or through the HCCSS Care Coordinator" (now Ontario Health atHome); not a public self-registration
URLS: https://www.toronto.ca/community-people/public-safety-alerts/community-safety-wellbeing-programs/community-paramedicine-program/ — LOADED-OK
CONTACT: cphome@toronto.ca · 416-397-4322 (option 1)
CURRENCY_EVIDENCE: page names Ontario Health atHome (post-2025 rename), i.e. maintained past 2025
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The single most in-population stream of the Community Paramedicine row (medically complex children) and the functional substitute for a paramedic "special needs registry."
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS" + "VERIFIED ABSENCES" item 6

### 28. Community Paramedicine for Long-Term Care (CPLTC)
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: "supporting clients who are eligible for or awaiting placement within a long-term care home… create or enhance the clients' connections and supports while they await long-term care placement."
AGES: "skews older but is not published as 65+ only"
COST: free
ROUTE: referral into Community Paramedicine
URLS: https://www.toronto.ca/community-people/public-safety-alerts/community-safety-wellbeing-programs/community-paramedicine-program/ — LOADED-OK
CONTACT: cphome@toronto.ca · 416-397-4322 (option 1)
CURRENCY_EVIDENCE: on the live program page maintained past the 2025 HCCSS rename
FINDER_CONFIDENCE: HIGH (as part of the parent program)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A named sub-stream of the Community Paramedicine row; de-facto older population but no published 65+ gate.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS"

### 29. Community Referrals by Emergency Medical Services (CREMS)
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: named as the referral stream where "CREMS referrals originate from paramedics on a 911 call"
AGES: —
COST: free
ROUTE: initiated by paramedics during a 911 call, not by the family
URLS: https://www.toronto.ca/311/knowledgebase/kb/docs/articles/toronto-paramedic-services/program-development-and-service-quality/community-safeguard-services/community-paramedicine-programs/community-referrals-by-emergency-medical-services-crems-paramedic-referrals.html — JS-only
CONTACT: 416-397-4322
CURRENCY_EVIDENCE: named on the live Community Paramedicine program page
FINDER_CONFIDENCE: HIGH (as part of the parent program); the dedicated 311 article is JS-only
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A referral mechanism inside the Community Paramedicine row, not a separate front door.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS"

### 30. Toronto Paramedic Services — Homebound Vaccination
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: named as the homebound stream of Community Paramedicine; "This program is seasonal and runs from October to March each year"
AGES: —
COST: free
ROUTE: homevaccination@toronto.ca · 416-397-4322 (option 2)
URLS: https://www.toronto.ca/community-people/public-safety-alerts/community-safety-wellbeing-programs/community-paramedicine-program/ — LOADED-OK
CONTACT: homevaccination@toronto.ca · 416-397-4322 (option 2)
CURRENCY_EVIDENCE: the Oct–March seasonal statement is on the current page
FINDER_CONFIDENCE: HIGH (as part of the parent program)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Separate email/phone option on an existing candidate row; note it partially contradicts the sub-agent-A absence finding on at-home immunization (see CONTRADICTIONS).
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS"

### 31. Community Paramedicine — Targeted Street Outreach
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: "Weekly joint visits with Streets-to-Homes workers"; Naloxone kit distribution through "The Works"
AGES: —
COST: free
ROUTE: outreach-initiated
URLS: https://www.toronto.ca/community-people/public-safety-alerts/community-safety-wellbeing-programs/community-paramedicine-program/ — LOADED-OK
CONTACT: 416-397-4322
CURRENCY_EVIDENCE: on the live program page
FINDER_CONFIDENCE: HIGH (as part of the parent program)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Named sub-stream that links the Community Paramedicine row to Streets to Homes.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS"

### 32. Habitat Services Subsidy Program (Mental Health Program Services of Metropolitan Toronto)
KIND: program
CATCHMENT: "Habitat Services funds and monitors 45 boarding homes and 31 apartment units at sites across the City of Toronto"; applicant must be "living/staying or planning to live/stay in Toronto"
DISABILITY_HOOK: applicants must "be 16 years of age or older, have mental health and/or addictions concerns, qualify for a housing subsidy under the criteria set by the Ministry of Health, and must be willing to accept some level of support from the housing provider"; Council framing "housing and supports for psychiatric consumer survivors living in Habitat Services contracted boarding or rooming houses"
AGES: 16+, no upper limit published
COST: "Tenants who receive benefits from the Ontario Disability Support Program (ODSP) pay $543.30 per month, while tenants in receipt of Ontario Works (OW) pay $356.72 per month"; other income sources pay "a rate that is calculated as a percentage of income"; ineligible applicants pay "individually negotiated rent"; boarding homes "provide meals, 24-hour staffing, and housekeeping services"
ROUTE: not direct — "All referrals to Habitat-funded housing must be made through The Access Point office"; Coordinated Access Referral Form; professional and self-referrals accepted
URLS: https://habitatservices.org/ — LOADED-OK · https://habitatservices.org/intake-and-referral/ — LOADED-OK · https://habitatservices.org/for-tenants/ — 404 · https://www.toronto.ca/services-payments/grants-incentives-rebates/housing-homelessness-grants/supportive-housing-grants/ — LOADED-OK · https://secure.toronto.ca/council/agenda-item.do?item=2019.EC6.10 — 403 direct, LOADED-OK via r.jina.ai · https://211central.ca/record/69795770/ — not fetched
CONTACT: Habitat Services (416) 537-2721 · info@habitatservices.org; The Access Point 416-640-1934
CURRENCY_EVIDENCE: City Supportive Housing Grants page lists "Mental Health Program Services of Metropolitan Toronto" operating the "Habitat Housing Access Project" for the April 1, 2025 – March 31, 2028 funding term, page last modified April 13, 2026; live rent figures on the intake page; Council decision July 16–18, 2019 (City payments up to $11.099M gross / $1.885M net 2019 and $11.099M gross / $2.220M net 2020, plus $9.214M annually from MOHLTC)
FINDER_CONFIDENCE: HIGH on existence, eligibility, rent amounts and City funding relationship; MEDIUM on whether a distinct Personal Needs Allowance line still exists
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: This is Toronto's functional `residential_care_subsidy` cell — 16+, mental-health/addictions eligibility, published rent rates, City-funded.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent B"

### 33. The Access Point (coordinated access referral body)
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: named as the mandatory referral route into Habitat-funded housing for adults with "mental health and/or addictions concerns"; it "receives referrals from over 100 sources, including hospitals, community mental health agencies and shelters" and uses a Coordinated Access Referral Form
AGES: — (Habitat stream is 16+)
COST: —
ROUTE: professional referrals and self-referrals via the Coordinated Access Referral Form
URLS: https://habitatservices.org/intake-and-referral/ — LOADED-OK (names it)
CONTACT: 416-640-1934
CURRENCY_EVIDENCE: named on the live Habitat Services intake page carrying current 2026 rent figures
FINDER_CONFIDENCE: HIGH (as the named referral body)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A Toronto-wide coordinated-access intake body for mental-health supportive housing — a routing entity a caregiver cannot bypass.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS" → Habitat Services

### 34. On-Street Accessible Parking Space designation + Toronto municipal accessible-parking exemptions
KIND: program
CATCHMENT: City of Toronto streets — "An on-street parking space bounded on either side by an official accessible parking permit sign constitutes a designated accessible parking space."
DISABILITY_HOOK: to request a space in front of your home you must "Have a valid permanent Accessible Parking Permit, Live at the address where the space is requested, Have no available off-street parking (for example, no driveway, garage or parking pad)"; non-drivers "must provide confirmation from the Toronto Transit Commission (TTC) that you are a regular Wheel-Trans user"; "Accessible Parking Permits are issued to the individual with the disability, the permit privileges are not transferable"
AGES: none published
COST: space designation free (a 311 service request); exemptions have cash value — a holder "may park at on-street parking meters, parking machines or mobile only zones without depositing a payment during the hours of legal operation," and is exempt from "Signed prohibited parking areas (this includes time restricted areas only between the hours of 10 a.m. to 3 p.m.)," "Signed on-street permit parking areas or streets," and "signed parking limits such as one-hour and two-hour maximums" — all "for a period not to exceed a maximum of 24 hours"
ROUTE: "Contact 311 to submit a service request to install, modify or remove an on-street accessible parking space"; City staff conduct a site investigation; larger changes can require Council approval
URLS: https://www.toronto.ca/services-payments/streets-parking-transportation/sidewalk-tours-wayfinding/accessible-streets/accessible-parking-permits/ — LOADED-OK · https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cwQ6CAI — LOADED-OK (this 311 article did render) · https://www.toronto.ca/311/knowledgebase/kb/docs/articles/transportation-services/district-transportation-services/traffic-operations/permits-accessible-parking-permits-parking-exemptions-and-holder-responsibilities.html — JS-only · https://www.toronto.ca/legdocs/municode/1184_903.pdf — not fetched (PDF) · https://www.toronto.ca/legdocs/mmis/2025/te/bgrd/backgroundfile-254580.pdf — not fetched (PDF)
CONTACT: 311 (416-338-0889 from outside Toronto; TTY via 711 relay)
CURRENCY_EVIDENCE: Accessible Parking Permits page last modified July 3, 2026; a 2025 Toronto East York Community Council staff report on an individual space designation (backgroundfile-254580) shows the pipeline is live
FINDER_CONFIDENCE: HIGH on the City services; MEDIUM-HIGH on the City-vs-ServiceOntario split
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Fills the `accessible_parking_municipal` cell; the permit itself is provincial (out of scope) but the designation, exemption and enforcement are municipal — flag that the ServiceOntario-as-issuer half is inference, not a quoted City sentence.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent B"

### 35. Toronto Community Crisis Service (TCCS)
KIND: program
CATCHMENT: "city-wide"; "TCCS supports Toronto residents 16 years of age or older"
DISABILITY_HOOK: "provides free, confidential, in-person mental health supports city-wide from mobile crisis worker teams"; "a non-police-led, community-based, client focused, and trauma-informed response to mental health crisis calls and wellness checks"
AGES: "16 years of age or older"; no ceiling
COST: "free, confidential"; supports "can include food, clothing, harm-reduction supplies, referral to shelter beds, transport to hospital and more," plus post-crisis follow-up and connection to ongoing case management
ROUTE: "Call 211 to be Connected to TCCS," 24/7; TTY 1-888-340-1001
URLS: https://www.toronto.ca/community-people/public-safety-alerts/community-safety-wellbeing-programs/toronto-community-crisis-service/ — LOADED-OK · .../tccs-when-to-call/ — not fetched · .../community-partners-toronto-community-crisis-service/ — not fetched · https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001UtFpCAK — not fetched
CONTACT: 211 · TTY 1-888-340-1001
CURRENCY_EVIDENCE: live Service Dashboard tile dated December 2025; post-pilot and citywide after Executive Committee adopted citywide expansion
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: City-run, free, published 16+ age floor, single access number — a major municipal mental-health crisis route not carried.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent B"

### 36. TAIBU Community Health Centre (TCCS anchor partner / TPL crisis-support partner)
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named as one of four TCCS community anchor partners delivering mobile mental-health crisis response, and as a TPL Social and Crisis Support Services partner
AGES: — (TCCS is 16+)
COST: free (via TCCS / TPL)
ROUTE: via 211 (TCCS) or drop-in at the named TPL branches
URLS: https://www.toronto.ca/community-people/public-safety-alerts/community-safety-wellbeing-programs/toronto-community-crisis-service/ — LOADED-OK · https://tpl.ca/using-the-library/services/social-crisis-support-services/ — LOADED-OK
CONTACT: 211
CURRENCY_EVIDENCE: named on a City page with a December 2025 dashboard and on a live TPL page with a per-branch staffing schedule
FINDER_CONFIDENCE: HIGH (as a named partner); no org page loaded
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Named twice in two different modalities as a Toronto mental-health delivery partner; settling fact = its own site confirming catchment and disability/mental-health service scope.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS" → TCCS; 01_municipal_sub_tpl_tph.md — "FINDS" → Social and Crisis Support Services

### 37. 2-Spirits (2-Spirited People of the 1st Nations) — TCCS anchor partner
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as one of four TCCS community anchor partners delivering mobile mental-health crisis response
AGES: — (TCCS is 16+)
COST: free (via TCCS)
ROUTE: via 211
URLS: https://www.toronto.ca/community-people/public-safety-alerts/community-safety-wellbeing-programs/toronto-community-crisis-service/ — LOADED-OK
CONTACT: 211
CURRENCY_EVIDENCE: named on a City page with a December 2025 dashboard tile
FINDER_CONFIDENCE: HIGH (as a named partner); no org page loaded
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A named municipal crisis-response delivery partner; settling fact = its own site confirming the TCCS role and service scope.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS" → TCCS

### 38. CMHA Toronto (Canadian Mental Health Association Toronto) — TCCS anchor partner
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named as one of four TCCS community anchor partners; separately operates Home For Good (record 50) providing "24-hour intensive case management services for people with complex needs, including those experiencing mental health, physical health, and addiction challenges"
AGES: — (TCCS is 16+; Home For Good is 50+)
COST: free (via TCCS)
ROUTE: via 211 (TCCS); CMHA Toronto intake for its own programs
URLS: https://www.toronto.ca/community-people/public-safety-alerts/community-safety-wellbeing-programs/toronto-community-crisis-service/ — LOADED-OK · https://cmhato.org/programs/home-for-good-innovative-housing/ — not fetched · https://cmhato.org/news/home-for-good/ — not fetched
CONTACT: 211
CURRENCY_EVIDENCE: named on a City page with a December 2025 dashboard tile
FINDER_CONFIDENCE: HIGH as a TCCS partner; LOW on its own Home For Good program (pages not loaded)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A major Toronto mental-health provider named as a City crisis-service anchor; settling fact = loading cmhato.org for its program list and intake route.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS" → TCCS and → CMHA Toronto Home For Good

### 39. Gerstein Crisis Centre — TCCS anchor partner / TPL crisis-support partner
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named as one of four TCCS community anchor partners and as a TPL Social and Crisis Support Services partner staffing "short-term crisis counselling" in branches
AGES: — (TCCS is 16+)
COST: free
ROUTE: via 211 (TCCS) or drop-in at the named TPL branches
URLS: https://www.toronto.ca/community-people/public-safety-alerts/community-safety-wellbeing-programs/toronto-community-crisis-service/ — LOADED-OK · https://tpl.ca/using-the-library/services/social-crisis-support-services/ — LOADED-OK
CONTACT: 211
CURRENCY_EVIDENCE: named on a City page with a December 2025 dashboard and on a live TPL page with a per-branch staffing schedule
FINDER_CONFIDENCE: HIGH (as a named partner); no org page loaded
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Named in two independent modalities as a Toronto mental-health crisis provider; settling fact = its own site confirming 24/7 crisis line and catchment.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS" → TCCS; 01_municipal_sub_tpl_tph.md — "FINDS" → Social and Crisis Support Services

### 40. Streets to Homes (S2H) — including the Multi-Disciplinary Outreach Team (M-DOT)
KIND: program
CATCHMENT: Toronto-wide; partners split the city — Albion Neighbourhood Services (west: Etobicoke, Parkdale), Salvation Army Gateway (centre/east: East York, central Toronto, Rosedale Valley Road), Agincourt Community Services (North York, Scarborough), YMCA (youth 16–24 citywide), NaMeRes, M-DOT
DISABILITY_HOOK: the program offers "mental health supports through the Multi-Disciplinary Outreach Team (M-Dot)" and provides "harm reduction supplies and harm reduction services"; follow-up workers "provide referrals to other supports, including longer-term case management, health care providers and harm reduction supports"
AGES: "people who are 16 years or older and are sleeping outside"
COST: free
ROUTE: "To access Streets to Homes outreach services for yourself or someone in need, call 311"; or walk in to SHARC, 129 Peter St., 24/7
URLS: https://www.toronto.ca/community-people/housing-shelter/homeless-help/streets-to-homes-street-outreach-support-program/ — LOADED-OK · https://www.toronto.ca/services-payments/grants-incentives-rebates/housing-homelessness-grants/client-case-management-street-outreach/ — not fetched
CONTACT: 311; SHARC, 129 Peter St., open 24/7
CURRENCY_EVIDENCE: page last modified July 4, 2026
FINDER_CONFIDENCE: MEDIUM-HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Finder's own call — "the disability hook is a named mental-health team inside a homelessness program rather than a disability eligibility test. Carry it as a routing/access row, not an entitlement row"; the settling fact is whether M-DOT has its own published disability/mental-health eligibility.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent B"

### 41. Albion Neighbourhood Services (Streets to Homes west partner)
KIND: provider
CATCHMENT: west Toronto — Etobicoke, Parkdale
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as a funded Streets to Homes outreach partner in a program that offers mental-health and harm-reduction supports
AGES: 16+ (S2H rule)
COST: free
ROUTE: call 311
URLS: https://www.toronto.ca/community-people/housing-shelter/homeless-help/streets-to-homes-street-outreach-support-program/ — LOADED-OK
CONTACT: 311
CURRENCY_EVIDENCE: named on a City page last modified July 4, 2026
FINDER_CONFIDENCE: MEDIUM-HIGH (as a named partner)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Named local delivery partner; settling fact = its own site showing whether it runs any disability-specific stream beyond street outreach.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS" → Streets to Homes

### 42. Salvation Army Gateway (Streets to Homes centre/east partner)
KIND: provider
CATCHMENT: centre/east Toronto — East York, central Toronto, Rosedale Valley Road
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as a funded Streets to Homes outreach partner
AGES: 16+ (S2H rule)
COST: free
ROUTE: call 311
URLS: https://www.toronto.ca/community-people/housing-shelter/homeless-help/streets-to-homes-street-outreach-support-program/ — LOADED-OK
CONTACT: 311
CURRENCY_EVIDENCE: named on a City page last modified July 4, 2026
FINDER_CONFIDENCE: MEDIUM-HIGH (as a named partner)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Named local delivery partner; settling fact = whether it publishes any disability-gated service.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS" → Streets to Homes

### 43. Agincourt Community Services Association (Streets to Homes North York/Scarborough partner)
KIND: provider
CATCHMENT: North York, Scarborough
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as a funded Streets to Homes outreach partner
AGES: 16+ (S2H rule)
COST: free
ROUTE: call 311
URLS: https://www.toronto.ca/community-people/housing-shelter/homeless-help/streets-to-homes-street-outreach-support-program/ — LOADED-OK
CONTACT: 311
CURRENCY_EVIDENCE: named on a City page last modified July 4, 2026
FINDER_CONFIDENCE: MEDIUM-HIGH (as a named partner)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Named local delivery partner; settling fact = whether it publishes any disability-gated service.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS" → Streets to Homes

### 44. YMCA (Streets to Homes youth 16–24 citywide partner)
KIND: provider
CATCHMENT: Toronto citywide (youth stream)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as the youth 16–24 Streets to Homes outreach partner
AGES: 16–24 (youth stream)
COST: free
ROUTE: call 311
URLS: https://www.toronto.ca/community-people/housing-shelter/homeless-help/streets-to-homes-street-outreach-support-program/ — LOADED-OK
CONTACT: 311
CURRENCY_EVIDENCE: named on a City page last modified July 4, 2026
FINDER_CONFIDENCE: MEDIUM-HIGH (as a named partner)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Named local delivery partner for the in-population youth band; settling fact = whether the YMCA youth outreach stream publishes any disability hook.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS" → Streets to Homes

### 45. NaMeRes (Na-Me-Res / Native Men's Residence) — Streets to Homes partner
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as a funded Streets to Homes outreach partner
AGES: 16+ (S2H rule)
COST: free
ROUTE: call 311
URLS: https://www.toronto.ca/community-people/housing-shelter/homeless-help/streets-to-homes-street-outreach-support-program/ — LOADED-OK
CONTACT: 311
CURRENCY_EVIDENCE: named on a City page last modified July 4, 2026
FINDER_CONFIDENCE: MEDIUM-HIGH (as a named partner)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Named local delivery partner; settling fact = whether it publishes any disability-gated service.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS" → Streets to Homes

### 46. SHARC — Streets to Homes Assessment and Referral Centre
KIND: depth
CATCHMENT: Toronto — 129 Peter St.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: the 24/7 walk-in front door of Streets to Homes, which carries the M-DOT mental-health team
AGES: 16+ (S2H rule)
COST: free
ROUTE: walk in, 24/7
URLS: https://www.toronto.ca/community-people/housing-shelter/homeless-help/streets-to-homes-street-outreach-support-program/ — LOADED-OK
CONTACT: 311; 129 Peter St.
CURRENCY_EVIDENCE: named on a City page last modified July 4, 2026
FINDER_CONFIDENCE: MEDIUM-HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A named physical 24/7 access point that belongs on the Streets to Homes record rather than as its own row.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS" → Streets to Homes

### 47. Eviction Prevention in the Community (EPIC)
KIND: program
CATCHMENT: Toronto; the page describes "geographic coverage and multiple access points" without naming catchments
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — finder states "None on the City page"; the page says only "low-income households facing imminent risk of eviction" and refers to "community organizations working with vulnerable tenants"
AGES: not published
COST: free; assistance includes "applications for financial supports that could help prevent eviction and sustain housing" and "applying for rent-geared-to-income housing or other benefits"
ROUTE: no self-referral — referral through Toronto Shelter Support Services, community legal clinics, Toronto Rent Bank, or The Housing Help Centre
URLS: https://www.toronto.ca/community-people/housing-shelter/rental-housing-rights-information/understand-prevent-evictions/eviction-prevention-in-the-community-epic/ — LOADED-OK · https://www.toronto.ca/wp-content/uploads/2018/10/8ea4-EPIC_Summary_Report_AODA.pdf — not fetched (PDF) · https://tngcommunityto.org/Programs-Services/Programs/Clinical-and-Case-Management/The-Eviction-Prevention-Intervention-in-the-Commun?cat=8578 — not fetched
CONTACT: no direct number published; access via the named referral partners
CURRENCY_EVIDENCE: page last modified December 3, 2025
FINDER_CONFIDENCE: MEDIUM on existence and currency; LOW as a disability row
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Borderline — generic low-income as published; the settling fact is whether a delivery-agency page (e.g. TNG) publishes a disability stream, which the finder says would flip it.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent B"

### 48. TNG Community Services (EPIC delivery agency example)
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as an example EPIC delivery agency under Clinical and Case Management
AGES: —
COST: —
ROUTE: via EPIC referral partners
URLS: https://tngcommunityto.org/Programs-Services/Programs/Clinical-and-Case-Management/The-Eviction-Prevention-Intervention-in-the-Commun?cat=8578 — not fetched
CONTACT: —
CURRENCY_EVIDENCE: —
FINDER_CONFIDENCE: not stated (surfaced only as a URL lead)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Named in passing as an EPIC delivery agency; the settling fact is whether its EPIC page publishes a disability stream — the same fact that would flip EPIC itself.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS" → EPIC

### 49. Toronto Police Service — Vulnerable Persons Registry (VPR)
KIND: program
CATCHMENT: Toronto Police Service jurisdiction (City of Toronto)
DISABILITY_HOOK: "A voluntary database that provides important information to first responders about the issues that vulnerable members of the community might be coping with"; press coverage frames it as covering people with "emotional, psychological, medical, or other physical conditions" — but "the TPS page itself does not publish a condition list, only who may register (the person, a parent or guardian, or someone with power of attorney)"
AGES: none published
COST: free (no fee published)
ROUTE: complete an online or paper application → attend your local police division with government photo ID and guardianship documentation if registering someone else → email confirmation once verified
URLS: https://www.tps.ca/services/vulnerable-persons-registry/ — 403 direct; LOADED-OK via https://r.jina.ai/https://www.tps.ca/services/vulnerable-persons-registry/
CONTACT: VPR@tps.ca
CURRENCY_EVIDENCE: registry entries expire after 2 years with TPS contacting registrants for renewal — a live operational rule; caveat: a 2024 Toronto Ombudsman finding (CBC) reported only 305 registrations and that the service "failed to do its job"
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A free, Toronto-only, disability-relevant registry with a working intake and a documented renewal rule — carry with the thin-usage caveat attached.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent B"

### 50. CMHA Toronto — Home For Good (Broadview Ave transitional housing)
KIND: program
CATCHMENT: Toronto (Broadview Avenue site)
DISABILITY_HOOK: provides "24-hour intensive case management services for people with complex needs, including those experiencing mental health, physical health, and addiction challenges"
AGES: "clients aged 50 and above" — finder: "Partially in scope (50–65)"
COST: not published in what was retrieved
ROUTE: not published in what was retrieved; CMHA Toronto intake
URLS: https://cmhato.org/programs/home-for-good-innovative-housing/ — not fetched (search-surfaced only) · https://cmhato.org/news/home-for-good/ — not fetched · https://pub-greatersudbury.escribemeetings.com/filestream.ashx?documentid=719 — not fetched
CONTACT: not captured
CURRENCY_EVIDENCE: none dated captured
FINDER_CONFIDENCE: LOW — "I have not loaded the CMHA pages. This is a lead, not a find."
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Lead only; the settling fact is loading cmhato.org to confirm the age band, intake route and whether the site is still operating.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent B"

### 51. John Howard Society of Toronto — Homes for Good (H4G)
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — finder states "None"; eligibility is "30+ cumulative nights in a provincial institution within the past six months" plus homelessness (provincial institutions include correctional and psychiatric facilities, but no disability or mental-health eligibility prose is published)
AGES: "No age restrictions mentioned."
COST: not published
ROUTE: "Sign up on our waiting list" via online form
URLS: https://johnhoward.on.ca/toronto/h4g/ — LOADED-OK
CONTACT: homesforgood@jhst.ca
CURRENCY_EVIDENCE: none dated on the page
FINDER_CONFIDENCE: LOW — "lead only, recommend NOT carrying"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Fails the disability-hook bar — eligibility is institutional-stay + homelessness with no disability test (disability-relevance inclusion rule); surfaced as a name collision with "Home for Good".
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent B"

### 52. Vehicle-for-Hire accessible service standards (Toronto Municipal Code Ch. 546)
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: "the average wait time for accessible service must be the same as the average wait time for non-accessible taxicab service"; fares "cannot be higher than the lowest cost non-accessible service offered by the private transportation company"
AGES: —
COST: parity duty — no accessible-service surcharge permitted
ROUTE: a consumer right invoked against the licensee, not an application
URLS: https://www.toronto.ca/legdocs/municode/toronto-code-546.pdf — LOADED but unreadable (raw PDF streams; metadata confirms "Chapter 546," City of Toronto, last modified October 29, 2024) · https://www.toronto.ca/legdocs/mmis/2024/ex/bgrd/backgroundfile-251312.pdf — not fetched · https://secure.toronto.ca/nm/api/individual/notice/5763.do — not fetched · http://www.toronto.ca/311/knowledgebase/kb/docs/articles/municipal-licensing-and-standards/bylaw-enforcement/licensing-enforcement/taxis-taxicabs-vehicle-for-hire-accessible-taxis-fares-city-of-toronto.html — JS-only
CONTACT: 311
CURRENCY_EVIDENCE: by-law PDF metadata last modified October 29, 2024; a 2024 Review of the Vehicle-for-Hire By-law exists
FINDER_CONFIDENCE: not stated numerically — recorded under "NOT ROWS — but worth recording"; NEEDS BROWSER / PDF text extraction for verbatim clause text
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A consumer right rather than a benefit — attach to Toronto transportation routing knowledge; also carries the correction that no rider-facing "Toronto Accessible Taxi program" exists (see record 60).
SOURCE_SECTION: 01_municipal_sub_ops.md — "NOT ROWS — but worth recording"

### 53. Accessibility Fund Program for Taxicab Owners and Vehicle-For-Hire Drivers
KIND: program
CATCHMENT: City of Toronto licensees
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: "The Accessibility Fund Program was created to support the availability of accessible taxicab service and to offset the higher cost of providing wheelchair accessible service"; grants go to owners and drivers, not riders
AGES: —
COST: one-time $55,000 grant for newly converted accessible vehicles registered 2025–2026; annual grants up to $5,187.82 (side-entry), $3,921.26 (rear-entry), $2,366.00 (VFH drivers); those contracted with TTC Wheel-Trans are excluded
ROUTE: applications for 2025 service "are being accepted year-round and the deadline to apply is December 31, 2026"
URLS: https://www.toronto.ca/services-payments/permits-licences-bylaws/limousine-service-company-owner-driver/taxicab-or-limousine-driver-vehicle-for-hire-driver/accessibility-fund-program-for-taxicab-or-limousine-drivers/ — LOADED-OK
CONTACT: accessibilityfundprogram@toronto.ca · fax 416-392-4515
CURRENCY_EVIDENCE: page last modified July 14, 2026; live 2026 application deadline
FINDER_CONFIDENCE: verdict stated as "a business grant. Do not carry as a care-receiver row"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Supply-side business grant to private fee-for-service operators — out per the private-business rule; useful only as context for accessible taxi supply.
SOURCE_SECTION: 01_municipal_sub_ops.md — "NOT ROWS — but worth recording"

### 54. Warming Centres / 24-Hour Respite Sites — accessibility attributes
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: documented accessibility attributes rather than eligibility — select locations have "permanent ramps, automatic door openers," a "wheelchair accessible washroom and shower with grab bars," and ground-floor resting spaces
AGES: —
COST: free; walk-in, no Central Intake needed; "Warming Centres are pet-friendly"; "If someone arrives at a Warming Centre and it is at capacity, the City will assist with transportation to another Warming Centre, if space is available"
ROUTE: walk-in; activation at −5 °C or on a winter weather event warning, surge sites at −15 °C; 24-hour respite sites via Central Intake
URLS: https://www.toronto.ca/community-people/housing-shelter/homeless-help/toronto-warming-centres/ — LOADED-OK · https://www.toronto.ca/community-people/housing-shelter/homeless-help/24-hour-respite-sites/ — not fetched
CONTACT: Toronto Shelter and Support Services, Metro Hall 6th Floor, 55 John Street, M5V 3C6, 416-392-8741; Central Intake 416-338-4766 / 1-877-338-3398
CURRENCY_EVIDENCE: page last modified April 8, 2026
FINDER_CONFIDENCE: stated as "Not a new program, but the accessibility attributes are documented and worth attaching to existing shelter/respite data"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Accessibility attributes to attach to shelter/respite data rather than a new row.
SOURCE_SECTION: 01_municipal_sub_ops.md — "NOT ROWS — but worth recording"

### 55. 711 Relay Service (City access accommodation)
KIND: depth
CATCHMENT: City of Toronto services
DISABILITY_HOOK: "711 telecommunications relay services support people who are deaf, deafened, hard of hearing, or those with speech disabilities to place telephone calls."
AGES: —
COST: free
ROUTE: dial 711 on a TTY, wait for the operator, type 311 (or 416-338-0889 outside Toronto) then "GA"
URLS: https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/711-relay-service/ — LOADED-OK
CONTACT: 711 → 311 / 416-338-0889
CURRENCY_EVIDENCE: page last modified January 24, 2025
FINDER_CONFIDENCE: verdict "an access channel, not a benefit"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Finder's own recommendation — "Carry as a contact-modality attribute on Toronto rows if the schema supports it."
SOURCE_SECTION: 01_municipal_sub_ops.md — "NOT ROWS — but worth recording"

### 56. Text with 9-1-1 (T9-1-1)
KIND: program
CATCHMENT: Canada-wide via wireless carriers; Toronto's 911 answering point is Toronto Police Service
DISABILITY_HOOK: "Only Deaf, Deafened, Hard of Hearing or Speech impaired (DHHSI) persons may register for this service, and they must have a compatible cell phone and must register with their wireless service provider. Without registration, there is no access to T9-1-1 services."
AGES: —
COST: free (carrier registration)
ROUTE: register with your wireless service provider — not with the City or TPS
URLS: https://www.tps.ca/contact/text-9-1-1/ — not fetched
CONTACT: your wireless carrier
CURRENCY_EVIDENCE: —
FINDER_CONFIDENCE: verdict "out of scope per the provincial/federal rule, except as the local-agent note"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Registration is with a private carrier under a national CRTC scheme — out per the provincial/federal rule; only the local-agent note (TPS as the Toronto PSAP) is carriable.
SOURCE_SECTION: 01_municipal_sub_ops.md — "NOT ROWS — but worth recording"

### 57. MedicAlert Connect Protect
KIND: absence
CATCHMENT: national product marketed in Toronto; partnered with police/PSAP/paramedic services
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: a paid medical-alert subscription that Toronto Police "strongly recommends" alongside the VPR
AGES: —
COST: "$75" one-time activation fee plus paid subscription plans
ROUTE: purchase from MedicAlert Foundation Canada
URLS: —
CONTACT: —
CURRENCY_EVIDENCE: —
FINDER_CONFIDENCE: verdict "not a City program and not free … Not a City row"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Private fee-for-service product, not a municipal program — out per the private-business rule; also establishes the absence that the City runs no medical-alert or check-in subscription service of its own.
SOURCE_SECTION: 01_municipal_sub_ops.md — "VERIFIED ABSENCES" item 7

### 58. Toronto Public Library — Home Library Service (HLS)
KIND: program
CATCHMENT: "Toronto residents who are homebound for three months or longer due to age, mobility, illness or disability"
DISABILITY_HOOK: "Toronto residents who are homebound for three months or longer due to age, mobility, illness or disability"; "Winter service … available for customers who use mobility aids, or who otherwise are physically unable to visit the library"; "Short term service … to those recovering from illness or injury lasting three months or longer"
AGES: no age restriction published — eligibility is the homebound criterion
COST: "free of charge"; "up to 20 items" per month — "regular print hardcovers and paperbacks, large print books, magazines, CDs, DVDs, audiobooks, and DAISY Talking Books"
ROUTE: phone or email HLS directly; staff verify eligibility, set the monthly delivery day and take reading interests; no form, no medical documentation named on the page
URLS: https://tpl.ca/accessibility/accessibility-services/ — LOADED-OK · https://tpl.ca/using-the-library/services/home-library-service/ — LOADED-OK · https://www.torontopubliclibrary.ca/using-the-library/accessibility-services/ — 301 REDIRECT to tpl.ca
CONTACT: 416-395-5557 · hls@tpl.ca
CURRENCY_EVIDENCE: page footer "Last Updated: August 18, 2026" (the sweep date); service update note dated June 29 re: an Envoy Connect 2 device lending pilot
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Disability wording sits in the eligibility sentence itself, contact is on-page, page updated the day of the sweep.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent A"

### 59. TPL Envoy Connect 2 device lending pilot
KIND: depth
CATCHMENT: Toronto (Home Library Service customers)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: a dated service-update note on the Home Library Service page (an audiobook player lending pilot for homebound customers)
AGES: —
COST: —
ROUTE: via Home Library Service
URLS: https://tpl.ca/using-the-library/services/home-library-service/ — LOADED-OK
CONTACT: 416-395-5557 · hls@tpl.ca
CURRENCY_EVIDENCE: service update note dated June 29
FINDER_CONFIDENCE: high (recorded as the currency marker on HLS)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A current pilot attached to the HLS record, not a row of its own.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "FINDS" → Home Library Service

### 60. Toronto Public Library — Talking Books Status + CELA registration
KIND: program
CATCHMENT: Toronto — requires "a valid full-service Toronto Public Library card"; "Non-Resident cardholders are currently ineligible"
DISABILITY_HOOK: statutory, per section 32 of the Canadian Copyright Act — "learning disability: an impairment relating to comprehension"; "physical disability: the inability to hold or manipulate a book"; "visual disability: severe or total impairment of sight or the inability to focus or move one's eyes"
AGES: none published — CELA collection described as "700,000 items for all ages"
COST: free; formats "audio, eaudio, etext, braille, printbraille, e-braille"; status also exempts the holder from "fines for holds not picked up" and from "being referred to a collection agency for long overdue items or charges"; limited DAISY player loans for eligible customers
ROUTE: complete the Talking Books Status Application online or at a branch; staff confirm status within two business days; CELA can also be self-registered on CELA's own site, or set up by TPL by phone/email
URLS: https://tpl.ca/accessibility/ — LOADED-OK · https://tpl.ca/accessibility/collections/ — LOADED-OK · https://tpl.ca/accessibility/accessibility-services/talking-books-status/ — LOADED-OK · https://tpl.ca/accessibility/talking-book-status/ — 404 (wrong guess) · https://tpl.ca/accessibility/accessible-collections/ — 404 (wrong guess)
CONTACT: Home Library Services 416-395-5557 / hls@tpl.ca; Membership Services 437-908-7358 / membershipservices@tpl.ca
CURRENCY_EVIDENCE: dated service change published on the collections page — "CELA ceases DAISY production July 31, 2025; TPL continues offering them"
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Statutory print-disability eligibility quoted verbatim, two working contact routes, a dated service change; distinct from record 62.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent A"

### 61. CELA (Centre for Equitable Library Access) / Bookshare
KIND: provider
CATCHMENT: national accessible-collection partner, reachable through TPL for Toronto residents
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named as the national partner whose collection is unlocked by TPL's Talking Books Status (itself gated on the s.32 Copyright Act print-disability definitions)
AGES: "700,000 items for all ages"
COST: free registration via TPL or self-registration on CELA's own site
ROUTE: TPL sets it up by phone/email, or self-register with CELA
URLS: https://tpl.ca/accessibility/collections/ — LOADED-OK (names CELA and Bookshare)
CONTACT: via TPL — 416-395-5557 / hls@tpl.ca
CURRENCY_EVIDENCE: "CELA ceases DAISY production July 31, 2025; TPL continues offering them"
FINDER_CONFIDENCE: HIGH (as the named partner)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A national body, not a Toronto one — the settling fact is whether it is carried as a province-wide/national row elsewhere, or should ride as depth on the TPL Talking Books record.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "FINDS" → Talking Books Status

### 62. Toronto Public Library — Persons with Disabilities Status
KIND: program
CATCHMENT: Toronto — "A valid full-service Toronto Public Library card is mandatory. Non-Resident cardholders are currently ineligible."
DISABILITY_HOOK: "Persons with Disabilities Status is for people with disabilities who cannot return library materials on time or pick up holds on time because of a disability."
AGES: none published
COST: free; exempts the holder from "fines for holds not picked up" and from "being referred to a collection agency for long overdue items or charges"; standard loan periods, borrowing limits and suspension thresholds unchanged
ROUTE: application completed in person or with staff assistance at a branch (an online form is also referenced); staff confirm status within two business days; annual card renewal and notifying the library of a change in disability status are ongoing responsibilities
URLS: https://tpl.ca/accessibility/accessibility-services/ — LOADED-OK · https://tpl.ca/accessibility/persons-with-disabilities-status/ — LOADED-OK
CONTACT: Membership Services 437-908-7358 / membershipservices@tpl.ca; Accessibility Services 416-393-7099 / accessibleservices@tpl.ca
CURRENCY_EVIDENCE: live current-state statement "Non-Resident cardholders are currently ineligible" plus the ongoing responsibilities list
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Finder explicitly warns this would very likely be collapsed with Talking Books Status — different test, different benefit, different phone number.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent A"

### 63. Toronto Public Library — Request Accessibility Supports (formats + program accommodations)
KIND: program
CATCHMENT: TPL customers city-wide (no narrower catchment published)
DISABILITY_HOOK: the library serves "persons with disabilities and persons who are Deaf" and is "committed to providing equitable access to Library services and materials for all customers"
AGES: none published
COST: free to the requester; accessible formats "audio, braille, large print and accessible digital documents"; program supports "sign language interpretation, closed captioning, or intervenor services"
ROUTE: two request forms (one for formats, one for programs/events); "At least 2 weeks' notice is preferred for requests"; cancellation needs "at least 3 business days … or 10 business days for LSQ Interpretation, so that no fees are charged to TPL"
URLS: https://tpl.ca/accessibility/accessibility-supports/ — LOADED-OK · https://tpl.ca/accessibility/accessibility-supports/formats/ — link present, not separately fetched · https://tpl.ca/accessibility/accessibility-supports/programs-and-events/ — link present, not separately fetched
CONTACT: 416-397-5981
CURRENCY_EVIDENCE: the live LSQ 10-business-day cancellation rule is a currently-enforced operational term; page in the current /accessibility/ tree
FINDER_CONFIDENCE: MEDIUM-HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Disability-scoped and real; finder's only downgrade is that it is an accommodation channel rather than a benefit with a dollar value, and the two child forms were not loaded.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent A"

### 64. Toronto Public Library — Sensory Room (S. Walter Stewart branch)
KIND: program
CATCHMENT: one location — S. Walter Stewart branch; no residency test published; "All children are welcome at the library!"
DISABILITY_HOOK: the space was "created with children with sensory processing needs in mind" and is designed to "engage and delight the senses, stimulate reactions and development, support self-regulation, and encourage communication"
AGES: "open to all children, aged birth to 12 years, to use with their parents or caregivers"
COST: free; sessions of 15 to 60 minutes during regular branch hours
ROUTE: "Call 416-396-3975 or ask at the Children's Desk at S. Walter Stewart branch. Bookings can be made on the same day or up to one week in advance."
URLS: https://tpl.ca/accessibility/ — LOADED-OK · https://tpl.ca/using-the-library/services/sensory-room/ — LOADED-OK
CONTACT: 416-396-3975 (S. Walter Stewart Children's Desk)
CURRENCY_EVIDENCE: live booking rule (same-day to one week ahead) and current session lengths; listed in the current A–Z services index
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Explicit sensory-processing framing, published age band, bookable with a direct phone number; finder notes it would have been missed by sweeping /accessibility-services/ alone.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent A"

### 65. Toronto Public Library — Adaptive workstations and assistive equipment at branches
KIND: program
CATCHMENT: named branches — all branches carry the baseline kit; specialised stations at named locations only (Kurzweil 1000 + scanner: North York Central, Toronto Reference · Kurzweil 3000 + scanner: Cedarbrae, Fairview, North York Central, Richview, Toronto Reference · JAWS: Cedarbrae, Richview, Toronto Reference · Braille writer: North York Central, Toronto Reference · FM personal amplification: Toronto Reference only · CCTV print magnifier: "check local branch for availability")
DISABILITY_HOOK: equipment is organised by disability need — "Computer with screen reader software (JAWS)"; "Computer with Kurzweil 1000 software and scanner"; "Computer with screen magnification software (Zoomtext)"; "Braille writer"; "CCTV - Print Magnifier" (up to 50x); "Large trackball mouse" — "requires less fine motor control"; "Page turner" — "assists with limited hand mobility"; "FM personal amplification system"; "Wheelchair Accessible Furniture" with 29" clearance
AGES: none published
COST: free with library access; no booking system or fee published on the page
ROUTE: walk-in use at the listed branches; the page publishes no booking procedure
URLS: https://tpl.ca/accessibility/ — LOADED-OK · https://tpl.ca/accessibility/branch-equipment/ — LOADED-OK
CONTACT: no equipment-specific contact on the page; nearest route Accessibility Services 416-393-7099 / accessibleservices@tpl.ca, or TPL general 416-397-5981
CURRENCY_EVIDENCE: branch-by-branch software naming (Kurzweil 1000 vs 3000, ZoomText, JAWS) is a maintained inventory; page in the current /accessibility/ tree
FINDER_CONFIDENCE: MEDIUM-HIGH — downgraded because the page publishes no contact, no booking route and no date of its own
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Equipment and locations are explicit and quotable; the missing operational layer is itself recorded as a verified absence.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent A"

### 66. Toronto Public Library — Social and Crisis Support Services
KIND: program
CATCHMENT: seven named branches, city-wide reach — Toronto Reference, Cedarbrae, Lillian H. Smith, Malvern, Maria A. Shchuka, Parkdale, Parliament Street; "Anyone seeking help or guidance"
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: mental-health scope only — offers "short-term crisis counselling" and connects people to "mental health supports," wellness programs and services navigation; finder notes "this is a mental-health hook, not a stated disability test"
AGES: none published
COST: free
ROUTE: "No appointment is needed" — drop in during the posted per-branch hours (Toronto Reference Mon–Fri 10–6; Cedarbrae Tue 12:30–8:30, Wed 10–6, Sat 9–5; Lillian H. Smith Mon–Wed 10–6; Malvern Thu 12:30–8:30, Fri 10–6; Maria A. Shchuka Thu–Fri 10–6; Parkdale Mon/Tue/Fri 10–6; Parliament Street Wed–Thu 10–6)
URLS: https://tpl.ca/using-the-library/services/ — LOADED-OK · https://tpl.ca/using-the-library/services/social-crisis-support-services/ — LOADED-OK
CONTACT: 416-397-5981 · https://tpl.ca/contact/
CURRENCY_EVIDENCE: live per-branch staffing schedule with named partner agencies (Gerstein Crisis Centre, TAIBU Community Health Centre)
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Borderline — finder says "Include or exclude on the disability-relevance rule, not on evidence quality"; the settling judgment is whether an open-to-anyone mental-health drop-in counts as disability-relevant routing.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent A"

### 67. Infant Hearing Program — Toronto delivery agent Surrey Place
KIND: program
CATCHMENT: must "live in City of Toronto (postal codes starting with M only)"
DISABILITY_HOOK: children who "have a permanent hearing loss"; "family history of childhood permanent hearing impairment"; "postnatal infections associated with hearing impairment, including bacterial meningitis"
AGES: three service bands — "zero – two months," "two – 24 months," "24 months – six years"
COST: "free hearing screening"; "fully funded by the Province of Ontario – so there is no cost to families"
ROUTE: contact Surrey Place directly — "You do not need a doctor's referral or OHIP to register."
URLS: https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/speech-language-vision-hearing/ — LOADED-OK · .../speech-language-vision-hearing/hearing/ — LOADED-OK · https://www.toronto.ca/community-people/health-wellness-care/information-for-healthcare-professionals/maternal-child-health-info-for-doctors/infant-hearing-program/ — LOADED-OK · https://www.surreyplace.ca/programs/inquire/3d67f33e-3929-f111-88b4-002248af7c9d/infant-hearing-program-ihp — NEEDS BROWSER (GUID/CRM route)
CONTACT: Surrey Place 416-925-5141; IHP direct 416-925-5141 ext. 2529; central registration 1-833-575-KIDS (5437)
CURRENCY_EVIDENCE: public hearing page Date Modified August 13, 2026, carrying a live notice that Surrey Place "is currently experiencing a labour disruption"; professional page Date Modified April 1, 2022 (the transfer date)
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: partial (Surrey Place is a carried org; this delivery role and the postal-code catchment are not)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The provincial program is out of scope but its named Toronto local delivery agent is in — and the 2022 transfer means any row routing this to Toronto Public Health is wrong.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent A"

### 68. Blind-Low Vision Early Intervention Program — Toronto delivery agent Surrey Place
KIND: program
CATCHMENT: Toronto — "Contact Surrey Place at 416-925-5141 for Toronto services"; other regions directed to MCCSS
DISABILITY_HOOK: "Diagnosed visual impairment that is impacting the child's development and access to learning," defined as "visual acuity of no better than 20/70 in the better eye after correction"; "visual field restriction to 20 degrees or less"; or a physical condition of the visual system that cannot be medically corrected and requires specially designed intervention, "including cortical visual impairment, delayed visual maturation, progressive visual loss"
AGES: "Birth until school entry"
COST: "free services and supports"; "fully funded by the Province of Ontario – so there is no cost to families"
ROUTE: contact Surrey Place; an ophthalmologist diagnosis is required for services, but families may receive support while awaiting formal diagnosis
URLS: https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/speech-language-vision-hearing/ — LOADED-OK · .../speech-language-vision-hearing/vision/ — LOADED-OK · https://www.toronto.ca/community-people/health-wellness-care/information-for-healthcare-professionals/maternal-child-health-info-for-doctors/blind-low-vision-early-intervention-program/ — LOADED-OK
CONTACT: Surrey Place 416-925-5141; central registration 1-833-575-KIDS (5437)
CURRENCY_EVIDENCE: public vision page Date Modified July 22, 2026; professional page Date Modified April 1, 2022 (transfer date)
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: partial (Surrey Place is a carried org; this delivery role is not)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Clinical eligibility thresholds quoted with numbers, published age band, documented delivery-agent transfer; the "support while awaiting diagnosis" nuance is operationally important.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent A"

### 69. Preschool Speech and Language Program — Toronto delivery agent Surrey Place (formerly TPH "Early Abilities")
KIND: program
CATCHMENT: must "live in City of Toronto (postal codes starting with 'M' only)"
DISABILITY_HOOK: "Assessment and intervention for preschool aged children with communication delays/difficulties, and their families"; entry is a concern about "speech and/or language development" where the child "hasn't met age milestones"; page adds "One out of every ten preschool children experiences some type of speech and/or language delay."
AGES: "a child from birth up until August 31st of the year they would normally begin attending junior kindergarten"
COST: no cost — "fully funded by the Province of Ontario"; page contrasts "There may be a cost associated with community-based speech and language services"
ROUTE: contact Surrey Place; "OHIP is not required"; no doctor's referral needed
URLS: https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/speech-language-vision-hearing/ — LOADED-OK · .../speech-language-vision-hearing/speech-and-language/ — LOADED-OK · https://www.toronto.ca/community-people/health-wellness-care/information-for-healthcare-professionals/maternal-child-health-info-for-doctors/speech-and-languague-vision-and-hearing/ — LOADED-OK (the typo "languague" is in the real City URL)
CONTACT: Surrey Place 416-925-5141; central registration 1-833-575-KIDS (5437)
CURRENCY_EVIDENCE: public speech-and-language page Date Modified January 5, 2026; professional page Date Modified April 1, 2022
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: partial (Surrey Place is a carried org; this delivery role and the "Early Abilities" former name are not)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Postal-code catchment and the August-31 age cutoff both quoted; no-OHIP/no-referral access rules published; carries the former-name alias that a caregiver may still search for.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent A"

### 70. Healthy Babies Healthy Children (HBHC) — Toronto Public Health
KIND: program
CATCHMENT: clients must be "living in Toronto"; program "offered province wide" with each Public Health Unit delivering locally
DISABILITY_HOOK: "Client has concerns or questions about the child's health and development, parenting, parent-child relationship"; "Healthcare professional has concerns about the health and well-being of the client, family and/or child"; "History of physical/mental health issues affecting parenting capacity" — finder notes "this is a developmental-concern hook, not a diagnosed-disability test"
AGES: "Prenatal period and to families with children in their early years (birth up until a child's third birthday)"; universal screening offered "to all families just after their babies are born"
COST: "The program is free, voluntary and offered province wide"
ROUTE: regulated healthcare providers use the Online Referral Form; families and non-professionals contact Toronto Public Health directly; full eligibility requires living in Toronto, being pregnant or parenting a child under three, being the legal guardian, being available for home visits, and meeting at least one listed risk condition
URLS: https://www.toronto.ca/community-people/health-wellness-care/information-for-healthcare-professionals/patient-referrals/healthy-babies-healthy-children-hbhc-program/ — LOADED-OK · https://www.toronto.ca/community-people/health-wellness-care/information-for-healthcare-professionals/patient-referrals/ — referenced · https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/pregnancy-and-parenting/healthy-babies-healthy-children/ — 404 (guessed; no public-facing page exists)
CONTACT: TPH intake 416-338-7600 / intake@toronto.ca; TPH general 416-338-7600 / PublicHealth@toronto.ca
CURRENCY_EVIDENCE: "Date modified: October 3, 2025" on the HBHC referral page
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Finder's recommended framing — carry as "the screening-and-referral front door that routes families toward Surrey Place and developmental services, not as a disability benefit in its own right."
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent A"

### 71. Toronto Public Library — Light Therapy Lamps
KIND: program
CATCHMENT: eleven named branches — Agincourt, Brentwood, Don Mills, Fairview, Forest Hill, Malvern, Maria A. Shchuka, North York Central (4th floor and Teen Zone), Parkdale, Parliament, Toronto Reference Library (4th and 5th floors)
DISABILITY_HOOK: "Light therapy lamps are designed to mimic spring and summer light levels as a way to treat the 'winter blues' or seasonal affective disorder (SAD)"; page cites CMHA — "2-3% of the general population of Ontario have SAD and another 15% have a less severe experience"
AGES: none published
COST: free; guidance "sit about 2 feet away," "20-30 minutes"; contraindication published — "People with certain medical conditions (retinal disease, macular degeneration or diabetes), and those taking certain medications (melatonin, thioridazine, or lithium) should consult a doctor before using"
ROUTE: first-come, first-served, in-branch only — lamps "cannot be removed from the library"
URLS: https://tpl.ca/using-the-library/services/ — LOADED-OK · https://tpl.ca/using-the-library/services/light-therapy-lamps/ — LOADED-OK
CONTACT: 416-397-5981 · https://tpl.ca/contact/
CURRENCY_EVIDENCE: current eleven-branch inventory with floor-level detail; listed in the live A–Z services index
FINDER_CONFIDENCE: LOW-MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Borderline — an in-branch amenity with no eligibility test and no application; the settling judgment is whether amenity-grade mental-health items are in scope at all.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "FINDS"; reprinted in 01_municipal.md — "Sub-agent A"

### 72. TPL tpl:map / Museum + Arts Pass (MAP)
KIND: program
CATCHMENT: Toronto (TPL cardholders)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "TPL customers 18 years and older are eligible"; the only carve-outs are corporate, digital-access, non-resident, visitor and temporary cardholders; "No accessibility angle in the eligibility."
AGES: 18+
COST: free museum/arts passes
ROUTE: via a TPL library card
URLS: https://tpl.ca/using-the-library/services/map/ and .../map/faq/ — LOADED-OK via search snippets
CONTACT: —
CURRENCY_EVIDENCE: —
FINDER_CONFIDENCE: ruled out
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: General library-card perk with no disability eligibility — fails the disability-relevance inclusion rule.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "RULED OUT"

### 73. TPL Adult Literacy Program
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — free 1:1 tutoring for adults 19+ reading below Grade 12; "No disability hook in eligibility; searched specifically for a learning-disability angle and found none on TPL's own pages"
AGES: 19+
COST: free
ROUTE: via TPL
URLS: https://tpl.ca/using-the-library/services/adult-literacy/ — surfaced
CONTACT: —
CURRENCY_EVIDENCE: —
FINDER_CONFIDENCE: ruled out
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic adult literacy with no disability hook; the LD-specific program is run by a different organisation (see record 74a / United for Literacy, record 84).
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "RULED OUT"

### 74. TPL Library Settlement Partnerships / New to Canada
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — newcomer settlement, no disability hook
AGES: —
COST: free
ROUTE: via TPL branches
URLS: —
CONTACT: —
CURRENCY_EVIDENCE: —
FINDER_CONFIDENCE: ruled out
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Newcomer settlement service with no disability eligibility — fails the disability-relevance inclusion rule.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "RULED OUT"

### 75. TPL Sunnybrook Hospital Service
KIND: program
CATCHMENT: Sunnybrook Health Sciences Centre, Aging and Veterans Care, L Wing
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — serves "hospital patients, veterans and staff" with "no disability or accessibility wording on the page"
AGES: population skewing 65+
COST: free
ROUTE: in-hospital branch, Mon–Fri 9–5
URLS: https://tpl.ca/using-the-library/services/sunnybrook-hospital-service/ — LOADED-OK · https://www.torontopubliclibrary.ca/hospital-service/ — 301 REDIRECT
CONTACT: 416-480-6100 ext. 62624
CURRENCY_EVIDENCE: live page in the A–Z services index
FINDER_CONFIDENCE: ruled out — "OUT on both the age bound and the missing disability hook. Recorded because the task asked whether it exists — it does."
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Seniors/veterans population and no disability hook — out on the 65+ rule and the disability-relevance rule.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "RULED OUT"

### 76. Toronto Public Health — "Investing in Families"
KIND: program
CATCHMENT: Toronto (families receiving Ontario Works)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — goal is "to reduce the impact of poverty and increase prosperity for families with children and youth"; no disability eligibility, no disability hook
AGES: families with children and youth
COST: —
ROUTE: a 2019 TPH + Toronto Employment and Social Services + Parks/Forestry/Recreation collaborative service model
URLS: no toronto.ca program page found (two searches, including a site-scoped one, returned nothing on toronto.ca); only substantive documentation is third-party (NCCDH)
CONTACT: —
CURRENCY_EVIDENCE: none — no live City page located
FINDER_CONFIDENCE: ruled out
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic low-income (OW-gated) with no disability hook; also unverifiable on the City's own estate.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "RULED OUT"

### 77. Toronto Public Health Student Nutrition Program
KIND: program
CATCHMENT: Toronto schools
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — universal school-based meal programs, funding-and-grants oriented (TGRIP grant portal); no disability hook
AGES: school-age
COST: —
ROUTE: school-based; grants via TGRIP
URLS: https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/ — LOADED-OK (index entry)
CONTACT: snp@toronto.ca
CURRENCY_EVIDENCE: listed in the live TPH program A–Z (~118 programs)
FINDER_CONFIDENCE: ruled out
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Universal school program with no disability hook — fails the disability-relevance inclusion rule.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "RULED OUT"

### 78. Toronto Public Health School Dental Screening
KIND: program
CATCHMENT: Toronto public schools
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — annual screening with parental opt-out; no disability hook
AGES: school-age
COST: free
ROUTE: in-school screening
URLS: https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/dental-and-oral-health-services/ — LOADED-OK (dated 2026-02-12)
CONTACT: —
CURRENCY_EVIDENCE: dental services index dated February 12, 2026
FINDER_CONFIDENCE: ruled out
ALREADY_CARRIED: partial (Toronto Public Health Dental Care is carried; screening feeds it)
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: No disability hook; feeds the dental program already held.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "RULED OUT"

### 79. Toronto Public Health Mobile Dental Care Pilot
KIND: correction
CATCHMENT: City of Toronto Long-Term Care Homes
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — staff-facing only ("If you work at a City of Toronto Long Term Care Home, please call"); no disability wording on live pages. Correction: the phrasing "Mobile Dental Clinic … for eligible clients who have difficulty accessing dental services in a customary manner" appears in search snippets but the finder "could not find that wording on any live toronto.ca page"
AGES: LTC/seniors population
COST: —
ROUTE: staff-initiated within City LTC homes
URLS: https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cwFuCAI — LOADED-OK (Mobile Dental = LTC pilot only)
CONTACT: 416-338-5824
CURRENCY_EVIDENCE: 311 article loaded and read
FINDER_CONFIDENCE: ruled out on age bound; the "difficulty accessing services" framing explicitly flagged as unverified
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Out on the 65+/LTC age bound; recorded as a correction because the wider "difficulty accessing services" framing does not survive verification and must not be carried.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "RULED OUT"

### 80. Toronto Public Health Seniors Dental / OSDCP / Dental Screenings in Seniors' Facilities
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — age-gated at 65+
AGES: 65+
COST: —
ROUTE: —
URLS: https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/dental-and-oral-health-services/ — LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: dental services index dated February 12, 2026
FINDER_CONFIDENCE: ruled out
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Seniors-only (65+) — out per the age-bound rule.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "RULED OUT"

### 81. Toronto Public Health Liaison Public Health Nurse
KIND: program
CATCHMENT: Toronto schools (assigned nurses for hundreds of schools, 2025-2026)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — school-based public health nursing on "select health topics including mental health and wellbeing"; "No disability, special-needs or medically-fragile wording on the page"
AGES: school-age
COST: free
ROUTE: school-level, not individual student support
URLS: https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/liaison-public-health-nurse/ — LOADED-OK
CONTACT: 416-338-7600 · PublicHealth@toronto.ca
CURRENCY_EVIDENCE: assigned nurses published for the 2025-2026 school year
FINDER_CONFIDENCE: ruled out, "but flagged as a near-miss worth a second look if school-based supports come into scope"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Health promotion at the school level with no disability hook; finder explicitly asks that it be re-checked if school-based supports enter scope.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "RULED OUT"

### 82. Toronto Public Health Nurse-Family Partnership
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — eligibility is age-and-first-pregnancy based; evidence-based home visiting for "young, first-time pregnant individuals" for pregnancy plus the child's first two years
AGES: young first-time pregnant individuals; child 0–2
COST: free
ROUTE: TPH
URLS: https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/ — LOADED-OK (index entry)
CONTACT: 416-338-7600 · PublicHealth@toronto.ca
CURRENCY_EVIDENCE: listed in the live TPH program A–Z
FINDER_CONFIDENCE: ruled out
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Eligibility is demographic, not disability — fails the disability-relevance inclusion rule.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "RULED OUT"

### 83. ISPA Statement of Medical Exemption (school immunization medical exemption)
KIND: program
CATCHMENT: Toronto (Toronto Public Health administers ISPA locally)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — weaker basis: "a Statement of Medical Exemption form completed by a health care practitioner, which is an exemption from school immunization requirements"; the finder flags it as "worth carrying separately as a disability-adjacent administrative route for medically fragile children"
AGES: school-age children
COST: free (form-based)
ROUTE: health care practitioner completes the form; submitted to Toronto Public Health
URLS: https://www.toronto.ca/wp-content/uploads/2021/12/8b60-3.-COVID-19-Statement-of-Medical-Exemption12222021.pdf — the published form found, though "that specific PDF is the COVID-era one" · https://tph.icon.ehealthontario.ca/ — NEEDS BROWSER (React/SPA behind a login)
CONTACT: 416-338-7600 · PublicHealth@toronto.ca
CURRENCY_EVIDENCE: TPH program A–Z lists "Immunization & Vaccines" and "Report Student Vaccination (ISPA)"; the only exemption PDF located is COVID-era
FINDER_CONFIDENCE: raised as a caveat inside a verified absence, not asserted as a find
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Borderline — the settling fact is whether a current (non-COVID) ISPA medical exemption form and route are published for medically fragile children.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "VERIFIED ABSENCES" → at-home immunization caveat

### 84. United for Literacy (learning-disability literacy program operator)
KIND: provider
CATCHMENT: not established
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only in passing: "United for Literacy runs the LD-specific program, and it is a different organisation" from TPL
AGES: —
COST: —
ROUTE: —
URLS: —
CONTACT: —
CURRENCY_EVIDENCE: —
FINDER_CONFIDENCE: mentioned in a ruling-out sentence, no confidence stated
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Named in passing as the operator of the learning-disability-specific literacy program; the settling fact is whether it delivers in Toronto and publishes an LD eligibility.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "RULED OUT" → TPL Adult Literacy Program

### 85. CORRECTION — Toronto Public Health no longer delivers Infant Hearing, Blind-Low Vision or Preschool Speech and Language
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a routing correction, not an eligibility statement: all three programs "transferred to Surrey Place effective 2022-04-01"; PSL previously ran at TPH as "Early Abilities"
AGES: —
COST: —
ROUTE: route families to Surrey Place 416-925-5141 or 1-833-575-KIDS, not to Toronto Public Health
URLS: https://www.toronto.ca/community-people/health-wellness-care/information-for-healthcare-professionals/maternal-child-health-info-for-doctors/infant-hearing-program/ — LOADED-OK · .../blind-low-vision-early-intervention-program/ — LOADED-OK · .../speech-and-languague-vision-and-hearing/ — LOADED-OK
CONTACT: Surrey Place 416-925-5141; 1-833-575-KIDS (5437)
CURRENCY_EVIDENCE: all three professional pages Date Modified April 1, 2022 (the transfer date); public pages modified 2026-08-13, 2026-07-22 and 2026-01-05
FINDER_CONFIDENCE: HIGH; the consolidating finder calls it "Most consequential return"
ALREADY_CARRIED: unknown — finder's warning is "If any Layer 1 row routes those to TPH it is wrong"
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Check Layer 1 for any Toronto row routing these three programs to Toronto Public Health and repoint to Surrey Place.
SOURCE_SECTION: 01_municipal_hunt.md — "Sub-agent returns" → Sub-agent A; 01_municipal_sub_tpl_tph.md — "FINDS"

### 86. CORRECTION — all torontopubliclibrary.ca URLs now 301-redirect to tpl.ca
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a URL-freshness correction
AGES: —
COST: —
ROUTE: —
URLS: https://www.torontopubliclibrary.ca/using-the-library/accessibility-services/ — 301 REDIRECT to tpl.ca · https://www.torontopubliclibrary.ca/hospital-service/ — 301 REDIRECT to tpl.ca
CONTACT: —
CURRENCY_EVIDENCE: two 301s observed on the sweep date; "WebFetch returns the redirect rather than following it cross-host … Old torontopubliclibrary.ca paths in our data will still resolve in a browser but will break naive fetchers"
FINDER_CONFIDENCE: high (observed directly, twice)
ALREADY_CARRIED: unknown
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Any stored TPL URL on the old host should be repointed to tpl.ca before it silently breaks a fetch-based freshness check.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — site note + "Blocks encountered"

### 87. CORRECTION — toronto.ca reorganised its whole housing information architecture
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a URL-freshness correction
AGES: —
COST: —
ROUTE: —
URLS: /community-people/employment-social-support/housing-support/ — 301 REDIRECT to /community-people/housing-shelter/financial-support-for-housing/ · the Toronto Renovates program URL 301s to /community-people/housing-shelter/financial-support-for-housing/financial-support-for-homeowners/
CONTACT: —
CURRENCY_EVIDENCE: live curl -L observations on the sweep date
FINDER_CONFIDENCE: high (observed directly)
ALREADY_CARRIED: unknown — finder: "Any stored Toronto housing URLs in Layer 1 from before that move will be silently redirecting. Worth a URL-freshness check on the Toronto housing rows."
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Triggers a URL-freshness pass over every carried Toronto housing row.
SOURCE_SECTION: 01_municipal_hunt.md — "URLs loaded — result by URL" → 301 REDIRECT

### 88. Toronto sidewalk snow clearing program for seniors and people with disabilities — RETIRED
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the City states the expansion means "residents, including seniors and persons with disabilities, receive sidewalk snow-clearing directly through City operations, without the need for a separate assistance program"
AGES: —
COST: free (universal City operation)
ROUTE: none — no registration exists
URLS: https://www.toronto.ca/services-payments/streets-parking-transportation/road-maintenance/winter-maintenance/clearing-snow-and-ice-from-your-property/ — LOADED-OK (last modified July 16, 2026) · https://www.toronto.ca/311/knowledgebase/kb/docs/articles/transportation-services/district-transportation-services/road-operations/Sidewalk-snow-clearing-required-seniors-or-disabled-persons-City-property.html — JS-only (also JS-only via r.jina.ai) · https://www.toronto.ca/legdocs/mmis/2025/di/bgrd/backgroundfile-254931.pdf — not fetched
CONTACT: 311
CURRENCY_EVIDENCE: City page last modified July 16, 2026; corroborated by the City news release on the mechanical sidewalk clearing expansion and Infrastructure & Environment Committee item 2021.IE22.13
FINDER_CONFIDENCE: high (three legs: live City page + news release + committee item)
ALREADY_CARRIED: unknown — finder: "If our dataset carries a Toronto seniors/disability sidewalk snow clearing registration program, it is stale and should be retired"
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Settles the `snow_or_yard_assistance` cell for sidewalks and carries a retire-if-present instruction; a 2025 Disability Advisory Committee report on "Accessibility and snow clearing" was not fetched and could hold a residual accommodation.
SOURCE_SECTION: 01_municipal_sub_ops.md — "VERIFIED ABSENCES" item 1

### 89. Toronto windrow (driveway-end) clearing is universal, not disability-gated
KIND: absence
CATCHMENT: North York, Scarborough and Etobicoke (~262,000 households); rest of the city is the resident's responsibility
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — no application, no disability test
AGES: —
COST: free where provided
ROUTE: automatic; no registration
URLS: https://www.toronto.ca/services-payments/streets-parking-transportation/road-maintenance/winter-maintenance/clearing-snow-and-ice-from-your-property/ — LOADED-OK
CONTACT: 311
CURRENCY_EVIDENCE: City page (mod. July 16, 2026) plus CP24 reporting dated 2026-01-30
FINDER_CONFIDENCE: high — "Not a row"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Universal service with no disability gate — not a row, but the geographic split is worth holding as routing knowledge.
SOURCE_SECTION: 01_municipal_sub_ops.md — "VERIFIED ABSENCES" item 2

### 90. No City of Toronto yard/lawn assistance program
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the 311 article "Private Property Maintenance for Seniors or Disabled Persons" states the City "does not clear snow or maintain grass on private property," directs residents to "contact 211 to access community services," and describes "a brokered working program where workers are paid an hourly rate… This is not a free service or an emergency service"; summer/spring scope is "grass cutting and raking of leaves"
AGES: —
COST: paid hourly by the resident — not free
ROUTE: 211 referral to community services
URLS: https://www.toronto.ca/311/knowledgebase/kb/docs/articles/transportation-services/district-transportation-services/road-operations/Snow-clearing-summer-and-spring-maintenance-private-property-seniors-or-disabled-persons.html — JS-only (text seen only via search snippet)
CONTACT: 311; 211
CURRENCY_EVIDENCE: search-surfaced text of a live 311 article; the article page itself is JS-only
FINDER_CONFIDENCE: high on the verdict — "a referral, not a City program"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Completes the `snow_or_yard_assistance` cell on the yard side; the verbatim article text is still NEEDS BROWSER.
SOURCE_SECTION: 01_municipal_sub_ops.md — "VERIFIED ABSENCES" item 3

### 91. No Toronto "Residential Care Subsidy," "Domiciliary Hostel" or standalone "Personal Needs Allowance"
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — none exists; Toronto's functional equivalent is the Habitat Services Subsidy Program (record 32) with fixed ODSP/OW rent contributions rather than a published PNA line; Council language for the same money is "housing and supports for psychiatric consumer survivors"
AGES: —
COST: —
ROUTE: The Access Point (for the Habitat equivalent)
URLS: — (searched toronto.ca and Ontario policy directives for the exact terms; Ontario-side hits were Ottawa's Residential Services Homes and OW directive 6.11 "Persons in Domiciliary-Type Hostels" / ODSP directive 8.1)
CONTACT: —
CURRENCY_EVIDENCE: term-search across toronto.ca plus provincial directives
FINDER_CONFIDENCE: high on the naming absence; explicitly flagged caveat — "I did not find a Toronto page confirming or denying a PNA top-up under CHPI — this is an absence-of-evidence, not proof, and is the one item I would re-check with a browser"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Dispositions the `residential_care_subsidy` cell via Habitat Services, with the CHPI Personal Needs Allowance question left explicitly open.
SOURCE_SECTION: 01_municipal_sub_ops.md — "VERIFIED ABSENCES" item 4

### 92. Green P (Toronto Parking Authority) offers no accessible-permit parking concession
KIND: absence
CATCHMENT: City of Toronto off-street Green P lots
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the City's 311 exemptions article states holders may park free at "on-street parking meters, parking machines or mobile only zones," and search-surfaced City text states "there is no exemption for off-street parking meters/machines (e.g. on private property or in Green P parking lots)"
AGES: —
COST: no concession — full rates apply off-street
ROUTE: —
URLS: https://parking.greenp.com/about/accessibility/ — blank on direct fetch, LOADED-OK (partial) via r.jina.ai; covers only AODA commitments, a Multi-Year Accessibility Plan 2020-2024, a 2023 Accessibility Compliance Report
CONTACT: aoda@greenpmobility.com
CURRENCY_EVIDENCE: the Green P accessibility page content plus the City's own live 311 exemptions article
FINDER_CONFIDENCE: high — "Not a row"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: A negative fact worth carrying so a caregiver is not told free parking extends to Green P lots.
SOURCE_SECTION: 01_municipal_sub_ops.md — "VERIFIED ABSENCES" item 5

### 93. No Toronto Paramedic Services "Vulnerable Persons Registry" or "Special Needs registry"
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the only Toronto instance is the Toronto Police Service VPR (record 49); the Paramedic Services equivalent function is the Complex Care Cases Emergency Information Sheet (record 27), which is referral-gated (SickKids Complex Care team or Ontario Health atHome care coordinator), not a public self-registration
AGES: —
COST: —
ROUTE: —
URLS: —
CONTACT: —
CURRENCY_EVIDENCE: targeted search; the search resolved to TPS
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Corrects the sweep brief's premise and redirects to the two real Toronto mechanisms.
SOURCE_SECTION: 01_municipal_sub_ops.md — "VERIFIED ABSENCES" item 6

### 94. No Toronto Public Health "Peer Nutrition Program" currently published
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the program does not appear to exist any more
AGES: —
COST: —
ROUTE: —
URLS: https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/ — LOADED-OK (~118 programs enumerated; contains Student Nutrition Program, Nutrition and Food Access, Healthy Eating During Pregnancy, Feeding Your Infant/Toddler/School-Age — but no Peer Nutrition entry)
CONTACT: —
CURRENCY_EVIDENCE: two independent modalities agree — site index enumeration + targeted WebSearch; "Not a fetch-only absence"
FINDER_CONFIDENCE: high — "Concluding: discontinued or renamed"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Established by index enumeration plus targeted search, satisfying the two-modality standard.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "VERIFIED ABSENCES"

### 95. No current TPH at-home / mobile immunization service for medically fragile or homebound people
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — searches returned only the ISPA medical-exemption paperwork route and a 2021 CBC article about pandemic-era in-home COVID vaccination for homebound seniors; the TPH program A–Z lists "Immunization & Vaccines" and "Report Student Vaccination (ISPA)" but no home/mobile immunization program
AGES: —
COST: —
ROUTE: —
URLS: https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/ — LOADED-OK · https://tph.icon.ehealthontario.ca/ — NEEDS BROWSER
CONTACT: —
CURRENCY_EVIDENCE: index enumeration + targeted search
FINDER_CONFIDENCE: high, with an explicit caveat that the ISPA medical exemption itself may be worth carrying (record 83)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Two-modality absence; NOTE it conflicts with the Community Paramedicine Homebound Vaccination stream (record 30) — see CONTRADICTIONS.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "VERIFIED ABSENCES"

### 96. No public-facing (family-facing) Healthy Babies Healthy Children page on toronto.ca
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a discoverability finding: HBHC is documented only on the health-professional referral page
AGES: —
COST: —
ROUTE: families must call TPH directly; there is no public page to find
URLS: https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/pregnancy-and-parenting/healthy-babies-healthy-children/ — 404 · https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/pregnancy-and-parenting/ — LOADED-OK (lists only Healthy Pregnancy, Postpartum Depression, Breastfeeding/Chestfeeding, Healthy Parenting) · the Healthy Parenting page — LOADED-OK (no mention of HBHC, developmental screening, home visiting or special needs)
CONTACT: TPH 416-338-7600 · intake@toronto.ca
CURRENCY_EVIDENCE: 404 plus two live parent pages enumerated in full
FINDER_CONFIDENCE: high — "This is a real finding: families cannot easily self-discover HBHC on toronto.ca"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: A discoverability gap that raises the value of carrying HBHC (record 70) as a routing row.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "VERIFIED ABSENCES"

### 97. TPL publishes no booking procedure, cost or contact for assistive equipment
KIND: absence
CATCHMENT: City of Toronto (TPL branches)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — an operational-layer gap on an otherwise complete equipment inventory
AGES: —
COST: —
ROUTE: none published — walk-in only, by inference
URLS: https://tpl.ca/accessibility/branch-equipment/ — LOADED-OK (page loaded in full)
CONTACT: nearest published routes are Accessibility Services 416-393-7099 / accessibleservices@tpl.ca and TPL general 416-397-5981
CURRENCY_EVIDENCE: page loaded in full; inventory complete, operational layer absent
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Documents why record 65 was downgraded — the gap is real, not a retrieval failure.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "VERIFIED ABSENCES"

### 98. No City-run recreation fee subsidy other than the Welcome Policy
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — enumeration finding: the recreation and disability trees were enumerated and AIS and Welcome Policy are the only two, both already carried
AGES: —
COST: —
ROUTE: —
URLS: the City recreation and disability trees (see records 12–17 URLs) — LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: full enumeration of the recreation and disability trees on the sweep date
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes (both Welcome Policy and AIS are in inventory)
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Closes `recreation_fee_subsidy` and `camp_subsidy` hunting at the municipal tier.
SOURCE_SECTION: 01_municipal_hunt.md — "VERIFIED ABSENCES" item 2

### 99. City homeowner financial-support page carries no disability-gated benefit other than Property Tax & Utility Relief
KIND: absence
CATCHMENT: City of Toronto homeowners
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — enumeration finding: the full page list contains Emergency Energy Fund, Property Tax & Water Relief, Financial Assistance with Electricity Costs, Ontario Electricity Support Program, saveONenergy Home Assistance, OW Home Energy Conservation Costs, OW Home Safety Costs — and nothing else disability-gated
AGES: —
COST: —
ROUTE: —
URLS: https://www.toronto.ca/community-people/housing-shelter/financial-support-for-housing/financial-support-for-homeowners/ — LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: page Date Modified March 23, 2026, enumerated in full
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes (Property Tax, Water and Solid Waste Relief Program is in inventory)
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Confirms nothing disability-gated is missing from the homeowner-support tree beyond the row already held.
SOURCE_SECTION: 01_municipal_hunt.md — "VERIFIED ABSENCES" item 3

### 100. No 18-month well-baby visit page in the expected toronto.ca tree
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a guessed URL 404'd and the finder classes it as one of two 404s that "turned out to be real absences from the expected tree"
AGES: 18 months
COST: —
ROUTE: —
URLS: guessed path under /children-parenting/pregnancy-and-parenting/parenting/ — 404 · https://www.toronto.ca/community-people/children-parenting/pregnancy-and-parenting/parenting/healthy-child-development/ — LOADED-OK (no screening/disability wording)
CONTACT: —
CURRENCY_EVIDENCE: 404 plus a full read of the healthy-child-development page
FINDER_CONFIDENCE: recorded in the Blocks section, not asserted as a headline absence
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Recorded so the next sweep does not re-hunt the 18-month enhanced well-baby visit on toronto.ca; it is a provincial/primary-care item, not a City page.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "Blocks encountered and how they were handled"

### 101. TPH Free Dental Care page carries no disability, special-needs or homebound wording
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — finder states the page has "no disability/special-needs/homebound wording"
AGES: —
COST: free dental care (income-tested streams)
ROUTE: via Toronto Public Health dental clinics
URLS: https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/dental-and-oral-health-services/free-dental-care/ — LOADED-OK (dated 2024-07-12) · .../dental-and-oral-health-services/ — LOADED-OK (11 dental programs, dated 2026-02-12)
CONTACT: —
CURRENCY_EVIDENCE: free-dental-care page dated July 12, 2024; parent dental index dated February 12, 2026
FINDER_CONFIDENCE: high on the observation
ALREADY_CARRIED: yes (Toronto Public Health Dental Care is in inventory)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Depth/negative attribute on a row we already carry — the City's free dental stream is income-gated only, so a disability-based route should not be implied.
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "HUNT RECORD" → Toronto Public Health URLs attempted

### 102. CORRECTION — there is no rider-facing "Toronto Accessible Taxi program"
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "there is no separately named Toronto Accessible Taxi program for riders; there is a licensing class plus these standards" (Municipal Code Ch. 546 wait-time and fare-parity duties, record 52)
AGES: —
COST: —
ROUTE: —
URLS: https://www.toronto.ca/legdocs/municode/toronto-code-546.pdf — LOADED but unreadable · http://www.toronto.ca/311/knowledgebase/kb/docs/articles/municipal-licensing-and-standards/bylaw-enforcement/licensing-enforcement/taxis-taxicabs-vehicle-for-hire-accessible-taxis-fares-city-of-toronto.html — JS-only
CONTACT: 311
CURRENCY_EVIDENCE: by-law metadata last modified October 29, 2024
FINDER_CONFIDENCE: stated as a correction to the sweep brief's premise
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Do not create an "accessible taxi program" row; the settling fact is the JS-only 311 article's rider-facing booking route and fare rules.
SOURCE_SECTION: 01_municipal_sub_ops.md — "NOT ROWS — but worth recording" → Vehicle-for-Hire

### 103. CORRECTION — "Home for Good" is a provincial funding stream to the City, not a City program with a front door
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a naming/structure correction; the money is a provincial Ministry of Housing stream ($90M over 3 years to Toronto, ~1,880 households), and the two Toronto entities carrying the name are CMHA Toronto's Home For Good residence (record 50) and John Howard Society's Homes for Good (record 51), which is a name collision
AGES: —
COST: —
ROUTE: —
URLS: https://pub-greatersudbury.escribemeetings.com/filestream.ashx?documentid=719 (2017 Home For Good Program Guidelines, Ministry of Housing) — not fetched
CONTACT: —
CURRENCY_EVIDENCE: none dated captured
FINDER_CONFIDENCE: stated as a correction alongside a LOW-confidence lead
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Prevents a funding stream being modelled as a program; the settling fact is whether either named Toronto residence has its own public intake.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS" → CMHA Toronto Home For Good

### 104. CORRECTION — third-party directories still list Toronto Renovates as live
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a staleness warning: "a caregiver will otherwise be sent to a dead City page by every third-party directory, several of which still list it as live (disabilityresources.ca, rexdalechc.com, VHA)"
AGES: —
COST: —
ROUTE: —
URLS: disabilityresources.ca · rexdalechc.com · VHA (all named, none loaded)
CONTACT: —
CURRENCY_EVIDENCE: observed during the Toronto Renovates search passes on the sweep date
FINDER_CONFIDENCE: high on the observation
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Carry the negative fact explicitly (paired with record 1) so a caregiver is not routed to a discontinued program by a stale directory.
SOURCE_SECTION: 01_municipal.md — "Toronto Renovates … Routing note for the row"

### 105. City of Toronto "City Services for People with Disabilities" index page
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a hand-maintained City list of ~20 services for people with disabilities, hanging off the corporate AODA/accessibility section rather than the social-services or recreation tree
AGES: —
COST: free (an index)
ROUTE: —
URLS: https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/ — LOADED-OK · https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/ — LOADED-OK · a guessed variant .../services-for-people-with-disabilities/ — 404 (correct slug is city-services-for-people-with-disabilities)
CONTACT: 311
CURRENCY_EVIDENCE: currently live and enumerating ~20 services; it surfaced Homemakers & Nurses, Adult Day Programs and Front/Side Door Garbage Collection
FINDER_CONFIDENCE: high — "the highest-yield single page of the sweep"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A routing/index resource, not a benefit; the finder recommends the runbook add "find the municipality's own accessibility/AODA index page" as an explicit municipal-modality step.
SOURCE_SECTION: 01_municipal_hunt.md — "Method note"; 01_municipal.md — intro

### 106. City of Toronto Human Services Integration benefits picker (programs-benefits) + Support Service Map
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a City-built interactive tool: "Explore programs, benefits, and subsidies … Create a customized list and print a record of your selections"; the listings render client-side and the fetched HTML contains only the intro
AGES: —
COST: free
ROUTE: web tool
URLS: https://www.toronto.ca/community-people/employment-social-support/financial-social-support-for-me/programs-benefits/ — JS-only, NEEDS BROWSER · https://www.toronto.ca/community-people/employment-social-support/financial-social-support-for-me/support-service-map/ — not fetched · https://www.toronto.ca/community-people/employment-social-support/financial-social-support-for-me/ — LOADED-OK
CONTACT: 311
CURRENCY_EVIDENCE: live City tool in the current financial-social-support tree
FINDER_CONFIDENCE: flagged as "the highest-value browser item"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Expected to hold "the City's own complete enumeration of every Toronto benefit and subsidy with its eligibility filters — i.e. a direct cross-check against our whole Toronto row set"; one browser pass settles whether any municipal program remains untouched.
SOURCE_SECTION: 01_municipal_hunt.md — "NEEDS BROWSER" item 3

### 107. ActiveNet adapted-activity registration catalogue (City of Toronto recreation)
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the live registration catalogue filtered to adapted/inclusive activity categories
AGES: —
COST: per-activity fees (published in the catalogue)
ROUTE: online registration
URLS: anc.ca.apm.activecommunities.com/toronto/activity/search?...activity_category_ids=56|49|79|80|120 — not fetched, "lower priority browser item (not blocking)"
CONTACT: AIS hotline 416-395-6128
CURRENCY_EVIDENCE: a live registration system
FINDER_CONFIDENCE: lower priority, not blocking
ALREADY_CARRIED: partial (AIS row carried)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Would give "the current live list of adapted activities, camps and inclusive-support slots with fees" — depth on the AIS row, not a new row.
SOURCE_SECTION: 01_municipal_hunt.md — "Lower priority browser items"

### 108. Surrey Place labour disruption (operational currency fact)
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — an operational service-status fact: the City's hearing page carries a live notice that Surrey Place "is currently experiencing a labour disruption"
AGES: —
COST: —
ROUTE: —
URLS: https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/speech-language-vision-hearing/hearing/ — LOADED-OK · https://www.surreyplace.ca/programs/inquire/3d67f33e-3929-f111-88b4-002248af7c9d/infant-hearing-program-ihp — NEEDS BROWSER
CONTACT: Surrey Place 416-925-5141
CURRENCY_EVIDENCE: notice live on a City page Date Modified August 13, 2026 (five days before the sweep)
FINDER_CONFIDENCE: high — "a strong currency signal and an operational fact worth carrying"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Affects intake for four carried/candidate Surrey Place programs; finder calls its live intake state "the operational fact most likely to be stale in our data."
SOURCE_SECTION: 01_municipal_sub_tpl_tph.md — "FINDS" → Infant Hearing Program; "NEEDS BROWSER"

### 109. Hospital for Sick Children Complex Care team (referral source for Complex Care Cases)
KIND: depth
CATCHMENT: Toronto / provincial paediatric referrals
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as one of the two gatekeepers into Toronto Paramedic Services Complex Care Cases: referrals come "directly from either the Hospital for Sick Children Complex Care team or through the HCCSS Care Coordinator" (now Ontario Health atHome)
AGES: paediatric
COST: —
ROUTE: clinician-initiated
URLS: https://www.toronto.ca/community-people/public-safety-alerts/community-safety-wellbeing-programs/community-paramedicine-program/ — LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: named on a City page maintained past the 2025 HCCSS rename
FINDER_CONFIDENCE: HIGH (as a named referral route)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A named referral gatekeeper that belongs on the Complex Care Cases record — a family cannot self-refer without it.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS" → Community Paramedicine

### 110. The Housing Help Centre (EPIC referral partner)
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named only as one of four referral routes into EPIC (alongside Toronto Shelter Support Services, community legal clinics and Toronto Rent Bank)
AGES: —
COST: —
ROUTE: referral into EPIC
URLS: https://www.toronto.ca/community-people/housing-shelter/rental-housing-rights-information/understand-prevent-evictions/eviction-prevention-in-the-community-epic/ — LOADED-OK (names it)
CONTACT: —
CURRENCY_EVIDENCE: named on a City page last modified December 3, 2025
FINDER_CONFIDENCE: not separately stated (named in passing on the EPIC record)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Named in passing as a Toronto housing-help referral body; the settling fact is which organisation this actually is and whether it publishes a disability-relevant service.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS" → EPIC

### 111. Findhelp | 211 (dispatch for Toronto Community Crisis Service)
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named as the dispatch partner for TCCS ("Call 211 to be Connected to TCCS," 24/7, TTY 1-888-340-1001) and as the referral destination the City's own yard/snow 311 article points to ("contact 211 to access community services")
AGES: — (TCCS is 16+)
COST: free
ROUTE: dial 211
URLS: https://www.toronto.ca/community-people/public-safety-alerts/community-safety-wellbeing-programs/toronto-community-crisis-service/ — LOADED-OK
CONTACT: 211 · TTY 1-888-340-1001
CURRENCY_EVIDENCE: named on a City page with a December 2025 dashboard tile
FINDER_CONFIDENCE: HIGH (as a named dispatch partner)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Touches the `community_info_211` checklist cell; the settling fact is whether 211 Toronto/Findhelp is already carried elsewhere as the province-wide 211 entity.
SOURCE_SECTION: 01_municipal_sub_ops.md — "FINDS" → TCCS; "VERIFIED ABSENCES" item 3

---

## CONTRADICTIONS

1. **Homebound vaccination.** 01_municipal_sub_ops.md (Community Paramedicine record) says Toronto Paramedic Services runs a Homebound Vaccination stream — "This program is seasonal and runs from October to March each year," with homevaccination@toronto.ca and 416-397-4322 option 2. 01_municipal_sub_tpl_tph.md ("VERIFIED ABSENCES") says there is "No current TPH at-home / mobile immunization service for medically fragile or homebound people," established by TPH index enumeration plus targeted search. Both may be true (different divisions) but the second is stated as an absence without reference to the first.

2. **Adult Day Programs population.** 01_municipal.md (finder's own, MEDIUM CONFIDENCE) says the unsettled question is "whether a 45-year-old with an acquired brain injury or early-onset dementia can be admitted" and does not exclude it. 01_municipal_sub_ops.md says "it is likely de-facto 65+." Neither resolves it.

3. **Adult Day Programs cost.** 01_municipal.md says "Cost / value: not published on the page." 01_municipal_sub_ops.md adds "A search summary states 'There is usually a fee to participate, and subsidies may be available' — unverified against a City fee schedule."

4. **Adult Day Programs eligibility quotes.** 01_municipal.md quotes "Have assessed needs which can be met by the program" and "Be self-medicating" among the bullets; 01_municipal_sub_ops.md quotes a different opening framing ("individuals living in the community who are physically frail, have a cognitive impairment or are socially isolated") and does not include the self-medicating bullet. Same page, two partial transcriptions.

5. **Front or Side Door Collection confidence.** 01_municipal.md (finder's own) rates it "high that it exists and is disability-gated; medium on the exact published eligibility wording." 01_municipal_sub_ops.md rates the same entity "LOW-MEDIUM." The consolidated header counts it once but the two confidence ratings were never reconciled.

6. **Front or Side Door Collection — physician signature.** 01_municipal.md (finder's own) states as fact "An application must be signed by your physician." 01_municipal_sub_ops.md states the physician-signature claim comes only from a third-party (Senior Toronto) summary and that "I could not load a toronto.ca page carrying the eligibility prose verbatim" — and that seniortoronto.ca does not even resolve (DNS ENOTFOUND).

7. **311 knowledge base blocked vs not blocked.** 01_municipal_hunt.md says "toronto.ca 311 knowledge-base articles are JS-only … Not solved — routed to NEEDS BROWSER." 01_municipal_sub_ops.md says one 311 article (kb=kA06g000001cwQ6CAI) "did render — so it is inconsistent, not uniformly blocked," and sub-agent A separately loaded kb=kA06g000001cwFuCAI successfully.

8. **r.jina.ai as a workaround.** 01_municipal_hunt.md says r.jina.ai "returned the same shell" for 311 articles, i.e. did not work. 01_municipal_sub_ops.md records r.jina.ai as a working standing workaround for secure.toronto.ca and tps.ca, and partially working for parking.greenp.com. Both are true of different hosts but the files state the workaround's reliability differently.

9. **Candidate count.** 01_municipal.md header states "~34 candidates … 12 verified absences · 19 NEEDS BROWSER (20 raw, 1 shared)". 01_municipal_hunt.md closing line states "Combined municipal-modality total across the three files: ~30 candidate entities, 1 required verified absence settled, 20 NEEDS BROWSER items (19 after de-duplicating the shared 311 article)." 34 vs ~30 candidates.

10. **Sub-agent B absence count.** 01_municipal_hunt.md summarises sub-agent B as "5 high · 4 medium · 3 low · 7 verified absences · 11 NEEDS BROWSER" (12 candidate blocks + 5 recorded non-rows). 01_municipal.md's own header attributes different aggregate confidence bands; the per-file arithmetic does not reconcile with the consolidated "15 high · 3 medium-high · 8 medium · 2 low-medium · 6 low".

11. **Accessible Parking Permit issuer.** 01_municipal_sub_ops.md asserts "The permit itself is provincial (ServiceOntario)" while simultaneously stating "neither City page states an issuer … that half is inference from the absence plus the Reg. 581 citation." The record both asserts and disclaims the same fact.

12. **Mobile Dental Clinic scope.** The sweep brief's premise (as quoted by sub-agent A) describes a "Mobile Dental Clinic … for eligible clients who have difficulty accessing dental services in a customary manner"; the live City pages describe only a Long-Term Care Homes staff-facing pilot. Brief says A; live pages say B.

13. **Toronto sidewalk snow clearing vs any carried row.** 01_municipal_sub_ops.md says the City provides sidewalk clearing "without the need for a separate assistance program"; the same file warns "If our dataset carries a Toronto seniors/disability sidewalk snow clearing registration program, it is stale" — i.e. an unreconciled conflict against Layer 1 that neither file could check.

14. **inventory.md vs the sweep on `home_accessibility_repair`.** inventory.md states this cell is "currently undispositioned … Establish it either way." The sweep establishes it as a verified absence — no conflict of fact, but the inventory's coverage checklist will still show an unfilled cell until the absence is recorded as the disposition.

15. **Surrey Place status.** inventory.md carries Surrey Place as an organisation with no program roles; 01_municipal_sub_tpl_tph.md establishes it as the Toronto delivery agent for three provincial programs and 01_municipal.md establishes it as Toronto's SmartStart Hub. The inventory's representation is materially incomplete rather than wrong.

16. **Holland Bloorview scope.** inventory.md carries "Holland Bloorview Kids Rehabilitation Hospital" as one org; 01_municipal.md names two distinct Every Child Belongs delivery sites (Play and Learn site, Scarborough site). One row vs two named sites.

## NEEDS BROWSER / UNSETTLED

1. `https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cw0zCAA` — JS-only. Unknown: the City's verbatim Toronto Renovates discontinuation statement and its publication date (would convert leg (d) of the absence from search-derived to source-loaded).
2. `https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cvfgCAA&searchTerm=side%20door` AND the static mirror `.../solid-waste-management-services/collections-operations/daytime-collections/front-or-side-door-garbage-collection-applications-not-picked-up.html` — JS-only (one shared item, both finders blocked). Unknown: Front or Side Door Collection eligibility wording, whether a physician signature is required, and the application form URL.
3. `https://www.toronto.ca/community-people/employment-social-support/financial-social-support-for-me/programs-benefits/` — JS-only, flagged "the highest-value browser item." Unknown: the City's own complete enumeration of every Toronto benefit and subsidy with eligibility filters.
4. `https://www.toronto.ca/community-people/employment-social-support/financial-social-support-for-me/support-service-map/` — not fetched. Unknown: the City's mapped service inventory.
5. `https://www.toronto.ca/311/knowledgebase/kb/docs/articles/transportation-services/district-transportation-services/road-operations/Snow-clearing-summer-and-spring-maintenance-private-property-seniors-or-disabled-persons.html` — JS-only (also JS-only via r.jina.ai). Unknown: the verbatim brokered private-property maintenance article.
6. `https://www.toronto.ca/311/knowledgebase/kb/docs/articles/transportation-services/district-transportation-services/road-operations/Sidewalk-snow-clearing-required-seniors-or-disabled-persons-City-property.html` — JS-only. Unknown: whether any residual registration-based sidewalk clearing accommodation survives.
7. `http://www.toronto.ca/311/knowledgebase/kb/docs/articles/municipal-licensing-and-standards/bylaw-enforcement/licensing-enforcement/taxis-taxicabs-vehicle-for-hire-accessible-taxis-fares-city-of-toronto.html` — JS-only. Unknown: rider-facing accessible taxi booking route and fare rules.
8. `https://www.toronto.ca/legdocs/municode/toronto-code-546.pdf` — PDF 2.4MB, text not extractable by WebFetch (saved locally at `~/.claude/projects/-Users-michaelkovacs-Developer-Antonio/c864a0a8-1540-44b4-bf22-a734b18ad49d/tool-results/webfetch-1787072853294-rfzls5.pdf`). Unknown: accessible taxicab definitions, wait-time and fare parity clauses, driver duties, service-animal duties.
9. `https://www.toronto.ca/legdocs/municode/1184_903.pdf` (Ch. 903, Parking for Persons with Disabilities) — not fetched. Unknown: the authoritative municipal exemption list and the definition of a designated on-street accessible space.
10. `https://www.toronto.ca/legdocs/mmis/2025/di/bgrd/backgroundfile-254931.pdf` ("Accessibility and snow clearing", 2025 Disability Advisory Committee) — not fetched. Unknown: whether any accommodation replaced the retired seniors/disability sidewalk program.
11. `https://www.toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261037.pdf` (2026 Budget Notes, Toronto Paramedic Services) — not fetched (PDF). Unknown: currency corroboration for Community Paramedicine.
12. `https://www.toronto.ca/legdocs/mmis/2024/ex/bgrd/backgroundfile-251312.pdf` (2024 Review of the Vehicle-for-Hire By-law) — not fetched.
13. `https://www.toronto.ca/legdocs/mmis/2025/te/bgrd/backgroundfile-254580.pdf` (Accessible Parking Space — Riverdale Avenue) — not fetched.
14. `https://www.toronto.ca/wp-content/uploads/2018/10/8ea4-EPIC_Summary_Report_AODA.pdf` — not fetched.
15. `https://secure.toronto.ca/council/agenda-item.do?item=*` — 403 to WebFetch; works via r.jina.ai. Standing workaround, recorded not fought.
16. `https://www.tps.ca/*` — 403 to WebFetch; works via r.jina.ai. Standing workaround.
17. `https://parking.greenp.com/about/accessibility/` — blank on direct fetch (JS-only); r.jina.ai returned partial. Unknown: whether accessible spaces are reserved and how payment accommodation works.
18. `https://cmhato.org/programs/home-for-good-innovative-housing/` — not attempted. Unknown: Home For Good intake route, age band confirmation, funder.
19. `https://tpl.ca/accessibility/accessibility-supports/formats/` — not individually fetched. Unknown: the format menu, turnaround commitment, any eligibility attestation.
20. `https://tpl.ca/accessibility/accessibility-supports/programs-and-events/` — not individually fetched. Unknown: the accommodation menu, the 2-week notice field, the cancellation terms.
21. `https://tpl.ca/accessibility/aoda-compliance/` — not fetched. Unknown: the dated multi-year accessibility plan PDF and feedback route.
22. `https://tpl.bibliocommons.com/v2/list/display/2862188857/2931551577` — BiblioCommons JS SPA, will not render via fetch. Unknown: TPL "Deaf and Disability Book Lists" contents (low priority).
23. `https://tph.icon.ehealthontario.ca/` — React/SPA behind a login. Unknown: the individual immunization-record and exemption submission flows; would confirm or refute any medically-fragile immunization pathway.
24. `https://www.surreyplace.ca/programs/inquire/3d67f33e-3929-f111-88b4-002248af7c9d/infant-hearing-program-ihp` — GUID/CRM route, not fetched. Unknown: live registration form, current intake status, labour-disruption impact. Finder marks this "Worth doing."
25. `anc.ca.apm.activecommunities.com/toronto/activity/search?...activity_category_ids=56|49|79|80|120` — not fetched. Unknown: the live list of adapted activities, camps and inclusive-support slots with fees.
26. `https://seniortoronto.ca/content/front-or-side-door-garbage-collection` — DNS failure (ENOTFOUND) from this environment; content seen only in a search snippet, so the physician-signature claim is unverified.
27. `https://www.toronto.ca/services-payments/grants-incentives-rebates/housing-homelessness-grants/client-case-management-street-outreach/` — not fetched. Unknown: the Streets to Homes funded-partner list in the City's own words.
28. `https://211central.ca/record/69795770/` (Habitat Services) — not fetched.
29. `https://tngcommunityto.org/Programs-Services/Programs/Clinical-and-Case-Management/The-Eviction-Prevention-Intervention-in-the-Commun?cat=8578` — not fetched. Unknown: whether an EPIC delivery agency publishes a disability stream (the fact that would flip EPIC into scope).
30. **"One call settles it" items:** Adult Day Programs minimum age — call Bendale Acres 416-397-7020 / Cummer Lodge 416-392-9502 / Kipling Acres 416-392-2299. TTC "Please Offer Me a Seat" — one confirmation call that buttons/cards are still actively distributed.
31. **Unsettled by search alone:** whether a Personal Needs Allowance top-up exists under CHPI in Toronto — sub-agent B calls this "an absence-of-evidence, not proof, and is the one item I would re-check with a browser."
32. **Unsettled:** whether the TTC Community Bus route 406 Scarborough-Guildwood nine-month pilot (from June 24, 2025) is still running after its ~March 2026 expiry.

## VERIFIED ABSENCES

1. **`home_accessibility_repair` — no municipal home-repair/accessibility-modification program in Toronto.** Four independent legs: (a) live `curl -L -w` shows the program URL 301s away today (a redirect, not a fetch failure); (b) Wayback CDX status timeline over plain curl for that exact URL — 200 through 2023-06-14 → 302 on 2024-02-04 → 301 on 2024-09-27; (c) the successor parent page, Date Modified 2026-03-23, enumerates homeowner supports and contains no repair/accessibility program; (d) the City's own 311 article states the discontinuation, retrieved identically by two independent searches. Caveat recorded by the finder: leg (d) is search-snippet-derived because the article is JS-only.
2. **No City recreation fee subsidy other than the Welcome Policy.** Method: the recreation and disability trees were enumerated in full; AIS and Welcome Policy are the only two, both already carried.
3. **The City's homeowner financial-support page carries no disability-gated benefit other than Property Tax & Utility Relief.** Method: full enumeration of the page list, Date Modified 2026-03-23.
4. **No City of Toronto sidewalk snow clearing program for seniors and people with disabilities.** Method: loaded the City's Sidewalk Clearing page (LOADED-OK, mod. 2026-07-16) stating clearing reaches "residents, including seniors and persons with disabilities … without the need for a separate assistance program"; corroborated by the City news release on mechanical sidewalk clearing expansion and committee item 2021.IE22.13. Un-checked leg: the 2025 staff report backgroundfile-254931.
5. **Windrow clearing is universal, not disability-gated.** Method: the same City page plus CP24 reporting (2026-01-30) on ~262,000 households in North York, Scarborough and Etobicoke. No application, no disability test.
6. **No City yard/lawn assistance program.** Method: the 311 article "Private Property Maintenance for Seniors or Disabled Persons" (search-surfaced text; the page itself is JS-only) states the City "does not clear snow or maintain grass on private property," directs residents to 211, and describes a paid brokered program.
7. **No Toronto "Residential Care Subsidy," "Domiciliary Hostel" or standalone "Personal Needs Allowance."** Method: exact-term searches across toronto.ca and Ontario policy directives; Ontario-side hits were Ottawa's Residential Services Homes and OW directive 6.11 / ODSP directive 8.1. Functional equivalent identified as Habitat Services. Explicit caveat: the CHPI PNA question is absence-of-evidence, not proof.
8. **Green P gives accessible parking permit holders no free or discounted off-street parking.** Method: the City's own 311 exemptions article (LOADED-OK) limits free parking to on-street meters/machines/mobile-only zones; search-surfaced City text states there is no off-street exemption; the Green P accessibility page (blank direct, partial via r.jina.ai) shows only AODA commitments and no fare concession.
9. **No Toronto Paramedic Services "Vulnerable Persons Registry" or "Special Needs registry."** Method: targeted search resolved only to the Toronto Police Service VPR; the paramedic-side equivalent function is the referral-gated Complex Care Cases Emergency Information Sheet.
10. **The City runs no medical-alert or check-in subscription service of its own.** Method: searched MedicAlert Connect Protect + Toronto; Connect Protect is a MedicAlert Foundation Canada product with a $75 activation fee and paid plans, recommended but not run by TPS.
11. **No Toronto Public Health "Peer Nutrition Program" currently published.** Method: two independent modalities agree — targeted WebSearch returned only Student Nutrition Program pages, and the full TPH program A–Z (LOADED-OK, ~118 programs enumerated) contains no Peer Nutrition entry. Explicitly "Not a fetch-only absence."
12. **No current TPH at-home / mobile immunization service for medically fragile or homebound people.** Method: index enumeration (TPH A–Z lists only "Immunization & Vaccines" and "Report Student Vaccination (ISPA)") plus targeted search, which returned only the ISPA medical-exemption paperwork route and a 2021 pandemic-era CBC article. (See CONTRADICTIONS item 1.)
13. **No public-facing (family-facing) Healthy Babies Healthy Children page on toronto.ca.** Method: guessed URL 404'd; the pregnancy-and-parenting hub (LOADED-OK) lists only four children, none HBHC; the Healthy Parenting page (LOADED-OK) does not mention HBHC, developmental screening, home visiting or special needs. HBHC is documented only on the health-professional referral page.
14. **TPL publishes no booking procedure, cost or contact for assistive equipment.** Method: `https://tpl.ca/accessibility/branch-equipment/` loaded in full — the inventory is complete, the operational layer is absent from that page.
15. **No 18-month well-baby visit page in the expected toronto.ca tree.** Method: guessed path 404'd and the healthy-child-development page (LOADED-OK) carries no screening/disability wording; the finder classes this as one of two 404s that "turned out to be real absences from the expected tree."
16. **Third-party directories still list Toronto Renovates as live** (disabilityresources.ca, rexdalechc.com, VHA) — recorded as a negative routing fact paired with absence 1.

## NO-ELIGIBILITY-PROSE QUEUE

Front or Side Door Garbage/Waste Collection · AIS — Snoezelen multi-sensory room · AIS — Sledge (adaptive skating) loan · AIS — Aquatic chairs, lift chairs, portable lift with sling; warm-water pools · AIS membership prerequisite — annual renewal + four-week registration lead time · TTC Community Bus (routes 400–406) · Emergency Energy Fund (EEF) · Ontario Works home-cost reimbursements · Applying for ODSP through Ontario Works · Toxic Taxi · Accessible Park Washrooms Map · City of Toronto community-organisation grant streams · Centennial Infant and Child Centre · Silver Creek Centre for Early Learning & Development · Yes I Can Nursery School · Holland Bloorview — Play and Learn / Scarborough sites · Community Referrals by Emergency Medical Services (CREMS) · Toronto Paramedic Services — Homebound Vaccination · Community Paramedicine — Targeted Street Outreach · The Access Point · TAIBU Community Health Centre · 2-Spirits · CMHA Toronto (as TCCS partner) · Gerstein Crisis Centre · Albion Neighbourhood Services · Salvation Army Gateway · Agincourt Community Services Association · YMCA (S2H youth) · NaMeRes · SHARC · Eviction Prevention in the Community (EPIC) · TNG Community Services · John Howard Society of Toronto — Homes for Good (H4G) · Accessibility Fund Program for Taxicab Owners and VFH Drivers · Warming Centres / 24-Hour Respite Sites · MedicAlert Connect Protect · TPL Envoy Connect 2 device lending pilot · CELA / Bookshare · TPL Social and Crisis Support Services · TPL tpl:map / Museum + Arts Pass · TPL Adult Literacy Program · TPL Library Settlement Partnerships / New to Canada · TPL Sunnybrook Hospital Service · Toronto Public Health "Investing in Families" · TPH Student Nutrition Program · TPH School Dental Screening · TPH Mobile Dental Care Pilot · TPH Seniors Dental / OSDCP / Dental Screenings in Seniors' Facilities · TPH Liaison Public Health Nurse · TPH Nurse-Family Partnership · ISPA Statement of Medical Exemption · United for Literacy · CORRECTION — TPH no longer delivers IHP/BLV/PSL · CORRECTION — torontopubliclibrary.ca 301s · CORRECTION — toronto.ca housing IA reorganisation · Toronto sidewalk snow clearing program — RETIRED · Toronto windrow clearing is universal · No City yard/lawn assistance program · No Toronto Residential Care Subsidy / Domiciliary Hostel / PNA · Green P offers no accessible-permit concession · No Paramedic Services VPR · No TPH Peer Nutrition Program · No TPH at-home/mobile immunization · No public-facing HBHC page · TPL publishes no equipment booking procedure · No City recreation fee subsidy other than Welcome Policy · City homeowner page carries no other disability benefit · No 18-month well-baby visit page · TPH Free Dental Care page carries no disability wording · CORRECTION — no rider-facing "Toronto Accessible Taxi program" · CORRECTION — "Home for Good" is a provincial funding stream · CORRECTION — third-party directories still list Toronto Renovates as live · City of Toronto "City Services for People with Disabilities" index page · Human Services Integration benefits picker + Support Service Map · ActiveNet adapted-activity catalogue · Surrey Place labour disruption · Hospital for Sick Children Complex Care team · The Housing Help Centre · Findhelp | 211

Count in queue: **79** of 111 records.

## SELF-COUNT

Total records emitted: **111**

By SUGGESTED_DISPOSITION (verified by machine count over the file):
- NEEDS-VERIFICATION — **32**
- DEPTH — **24**
- SHIP — **19**
- OUT-OF-SCOPE — **19**
- ABSENCE — **15**
- PHONE — **2**
- ALREADY-SHIPPED — **0**
Total = **111**.

Records with DISABILITY_HOOK = NO-ELIGIBILITY-PROSE: **79** of 111.

Contradictions logged: **16**.

**Completeness attestation:** I read lines 1–945 of `findings/01_municipal.md`, lines 1–178 of `findings/01_municipal_hunt.md`, lines 1–387 of `findings/01_municipal_sub_ops.md`, and lines 1–364 of `findings/01_municipal_sub_tpl_tph.md` — every line of all four files, plus lines 1–53 of `inventory.md` for context only. (Note: `wc -l` reports 945 for `01_municipal.md`, not the 946 stated in the task; the file has no trailing newline.)

**Merges performed within this file family (the consolidated 01_municipal.md re-prints sub-agent finds verbatim):** Homemakers and Nurses Services (main file + 01_municipal_sub_ops.md) · Front or Side Door Garbage/Waste Collection (main file + sub_ops; one shared NEEDS BROWSER item, not two) · Adult Day Programs (main file + sub_ops) · Surrey Place / 1-833-575-KIDS reached from two directions (main file via child care/SmartStart; sub_tpl_tph via the Toronto Public Health transfer) · every sub_ops and sub_tpl_tph FIND that is reprinted verbatim in 01_municipal.md's "MERGED: SUB-AGENT RETURNS" section is emitted once with both source files named.
