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
