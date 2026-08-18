# Toronto W0 Part 2 — modality 05 (NEWS / COUNCIL RECORD) — structured extract
Source family: findings/05_news.md · 05_news_hunt.md · 05_news_sub_agency.md · 05_news_sub_council.md
Context read (not extracted from): inventory.md · corrections.md
Duplicates merged WITHIN this family only. No cross-family dedup attempted.

---

### 1. Toronto Renovates Homeowners Program
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: "65+ or a household member with a disability, sole and primary residence, no other property" (archived 2023-06-14 page); disability verified in writing by a health-care professional
AGES: no age floor published; 65+ OR disability route
COST: was up to ~$20,000 (~$15,000 forgivable repair/accessibility loan + ~$5,000 accessibility modification grant); income limits $42,667 / $54,857 / $76,800 / $96,000 by household size; home value ≤ $957,539 MPAC
ROUTE: was Housing Secretariat — TorontoRenovates@toronto.ca, 416-392-7620, assessment-request form → home visit
URLS: toronto.ca/.../housing-support/toronto-renovates-homeowners/ 404; toronto.ca/.../financial-support-for-homeowners/toronto-renovates-homeowners-program/ 301→parent; 311 KB ?kb=kA06g000001cw0zCAA JS-only per 05_news / 301→generic per sub_council; web.archive.org/web/20230614190621id_/... LOADED-OK; toronto.ca/.../financial-support-for-homeowners/ LOADED-OK (mod 2026-03-23)
CONTACT: 416-392-7620 (still advertised on stale Rexdale CHC directory)
CURRENCY_EVIDENCE: 311 KB article posted 2024-03-27 ("discontinued and is not expected to be reactivated"); parent page date modified 2026-03-23 omitting it; Wayback CDX last HTTP-200 capture 2023-06-14, 301 from 2024-09-27 through 2025-08-19
FINDER_CONFIDENCE: HIGH on "not currently available"; MEDIUM-HIGH on the exact quoted sentence
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Disposes the one undispositioned inventory cell `home_accessibility_repair` as a source-stated absence with positive enumeration; corrections.md is silent on Toronto Renovates by name but its "no live Toronto row" pattern is consistent.
SOURCE_SECTION: 05_news.md §A1 + 05_news_hunt.md VERIFIED ABSENCES + 05_news_sub_council.md §(d)

### 2. Toronto Renovates — residual ambiguity: Housing Secretariat routinely-disclosed-records listing
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — record category title names "Seniors and Persons with Disabilities"
AGES: —
COST: —
ROUTE: —
URLS: toronto.ca/city-government/.../housing-secretariat/housing-secretariat-routinely-disclosed-records/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: page date modified 2025-11-03; lists "Toronto Renovates — Homeowners Grant & Loan Programs for Seniors and Persons with Disabilities"
FINDER_CONFIDENCE: finder explicitly says do NOT read as operating
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A records-retention listing that will look like a live program to any future sweep — worth an explicit "do not re-chase" note; corrections.md is silent.
SOURCE_SECTION: 05_news_sub_council.md §(d) residual ambiguity

### 3. Stale third-party directory still advertising Toronto Renovates as live
KIND: correction
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — third-party directory copy of a dead City program
AGES: —
COST: —
ROUTE: phone (416) 392-7620
URLS: communityresources.rexdalechc.com/.../toronto-renovates-homeowners-program LOADED-OK (stale); disabilityresources.ca/ontario/toronto/... 404; lifecaremobility.ca/about-home-healthcare-products-toronto/funding-options/ mirrors the City 311 sentence
CONTACT: (416) 392-7620
CURRENCY_EVIDENCE: fetched 2026-08-18, still advertising a program discontinued 2024
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Third-party directory, not a program or provider — recorded as evidence that the ending has not propagated; corrections.md silent.
SOURCE_SECTION: 05_news.md §A1 URLs

### 4. Sidewalk Snow Clearing Program for Seniors or Persons with Disabilities
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: former program was gated on seniors OR persons with disabilities; current City words: "residents, including seniors and persons with disabilities, receive sidewalk snow-clearing directly through City operations, without the need for a separate assistance program"
AGES: —
COST: universal service, free; private-property snow help is NOT free (211 referral)
ROUTE: no application; private property → 211 Ontario
URLS: toronto.ca/.../winter-maintenance/clearing-snow-and-ice-from-your-property/ LOADED-OK; legacy application PDF 950a-TS_Sidewalk-Snow-Clearing-Program-for-Seniors.pdf circulating on third-party mirrors; toronto.ca/legdocs/mmis/2021/te/bgrd/backgroundfile-159539.pdf (old program, snippet only)
CONTACT: 211 Ontario
CURRENCY_EVIDENCE: page date modified 2026-07-16; ~98% of sidewalks cleared citywide
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Disposes checklist cell `snow_or_yard_assistance` as an absence stated by the source; corrections.md ALREADY COVERS this ("Toronto snow clearing is now universal… do not add one from an older source").
SOURCE_SECTION: 05_news.md §A2 + 05_news_sub_council.md §A4

### 5. Canada-Ontario Housing Benefit (Toronto administration) — allocation cut ~80%
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — carried row; the correction is a funding/availability fact, not an eligibility change
AGES: —
COST: allocation $38M (2024) → $19.75M (2025) → $7.95M (2026)
ROUTE: existing Toronto COHB administration; Mayor: "only 40 more households to move into housing between now and March 2026", "all funds will be spent by the end of October"
URLS: toronto.ca/legdocs/mmis/2025/ex/bgrd/backgroundfile-258825.pdf LOADED-OK (binary, extracted with pypdf)
CONTACT: —
CURRENCY_EVIDENCE: Mayor Olivia Chow letter to Executive Committee, 2025-09-26, "Cuts to Federal and Provincial Support for Housing"
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (prog_toronto_cohb)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: corrections.md ALREADY COVERS and calls it "the most consequential correction in the Toronto sweep" — difference between "apply" and "the allocation is committed"; note sub_council §(c) records COHB as a GAP it did not separately re-verify.
SOURCE_SECTION: 05_news.md §A3 + Part C table

### 6. Interim Housing Assistance Program (federal) — Toronto cut
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — refugee shelter funding, no disability hook
AGES: —
COST: City projected to receive funding for only 26% of projected refugee shelter spend; $107M in-year cut
ROUTE: —
URLS: toronto.ca/legdocs/mmis/2025/ex/bgrd/backgroundfile-258825.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: same Mayor's letter, 2025-09-26
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic shelter/refugee funding with no disability hook — excluded by the generic-low-income rule; corrections.md silent.
SOURCE_SECTION: 05_news.md §A3 (context)

### 7. Multi-Year Accessibility Plan 2020-2024 → Disability Inclusion Action Plan 2025-2029
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — corporate accessibility commitment plan, not a benefit
AGES: —
COST: —
ROUTE: —
URLS: toronto.ca/city-government/.../multi-year-accessibility-plan/ LOADED-OK (mod 2026-01-20); toronto.ca/wp-content/uploads/2025/10/9665-Disability-Inclusion-Action-Plan2025-2029.pdf LOADED-OK (60pp); toronto.ca/wp-content/uploads/2025/08/96d0-MYAP-Status-Report-2024Final-August-21-2025.pdf LOADED-OK (37pp); toronto.ca/legdocs/mmis/2025/ex/bgrd/backgroundfile-256809.pdf LOADED-OK; toronto.ca/legdocs/mmis/2024/di/bgrd/backgroundfile-248034.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: DIAP adopted by Council July 2025 (item 2025.EX25.16), 85 actions; MYAP final status report 2025-08-21
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Naming/authority document a caregiver or verifier will hit; all 60 pages grepped and NO new resident-facing City disability benefit was created — a useful negative; corrections.md ALREADY COVERS it as "Reference only".
SOURCE_SECTION: 05_news.md §A4 + §D1 + 05_news_sub_council.md §A12

### 8. Wheel-Trans fare media — tokens, tickets and day passes ended
KIND: correction
CATCHMENT: Toronto (TTC service area)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — applies to Wheel-Trans customers, which is itself a disability determination
AGES: —
COST: accepted after change: cash, PRESTO, debit/credit, digital wallets; no refunds for unused tokens
ROUTE: —
URLS: ttc.ca/wheel-trans/newsletter/Access---Winter-2025 LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: "December 31, 2025, will be the last day Wheel-Trans customers can pay their fare with a TTC token, youth/senior ticket, or day pass" — Access Winter 2025
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (prog_ttc_wheel_trans)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: corrections.md ALREADY COVERS as "Depth on prog_ttc_wheel_trans".
SOURCE_SECTION: 05_news.md §A5

### 9. Wheel-Trans mall pick-up restrictions + holiday subscription auto-cancellation
KIND: depth
CATCHMENT: Yorkdale, Scarborough Town Centre, Fairview Mall, Cloverdale Mall, Sherway Gardens
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — operational detail for Wheel-Trans customers
AGES: —
COST: —
ROUTE: from 2025-12-07 pick-up/drop-off restricted to specific entrances; over 2025-12-21 → 2026-01-03 recurring subscription trips auto-cancelled EXCEPT dialysis trips
URLS: ttc.ca/wheel-trans/newsletter/Access---Winter-2025 LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: Access Winter 2025 newsletter
FINDER_CONFIDENCE: HIGH (finder flags "likely not row-level")
ALREADY_CARRIED: partial
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Operational tail on a carried row; corrections.md mentions "mall pickup restricted from 2025-12-07" but not the dialysis-exception detail.
SOURCE_SECTION: 05_news.md §A5

### 10. Wheel-Trans Legacy re-registration — nearly complete, live eligibility risk
KIND: correction
CATCHMENT: Toronto (TTC service area)
DISABILITY_HOOK: re-registration into the three IASR categories (unconditional / conditional / temporary) under O. Reg. 191/11
AGES: —
COST: —
ROUTE: all customers registered before 2017-01-01 must re-register; ~1,000 active customers still outstanding
URLS: cdn.ttc.ca/-/media/.../December-3/4_2024_2028_TTC_5_Year_Accessibility_Plan_and_WT_Transformation_Program_Update.pdf LOADED-OK (73pp); ttc.ca/wheel-trans/newsletter/Access---Winter-2025 LOADED-OK; ttc.ca/wheel-trans/eligibility-re-registration-program LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: TTC Board 2024-12-03 report — 38,439 active customers: 18,685 (49%) unconditional, 16,202 (42%) conditional, 3,552 (9%) temporary; Access Winter 2025 "approximately 1,000 active customers still need to re-register"
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (prog_ttc_wheel_trans)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: corrections.md ALREADY COVERS — "a live failure moment for exactly our population and nothing in our row warns about it".
SOURCE_SECTION: 05_news.md §A6

### 11. Wheel-Trans — proposed automatic downgrade to "conditional" after 90 days (ACAT position)
KIND: correction
CATCHMENT: Toronto (TTC service area)
DISABILITY_HOOK: "The Subcommittee supported eligibility being changed to conditional for customers who do not re-register within 90 days and encouraged clear consequences, including a phased approach with possible suspensions for noncompliance."
AGES: —
COST: —
ROUTE: —
URLS: secure.toronto.ca/council/agenda-item.do?item=2025.TTC7.2 LOADED-OK via r.jina.ai; ttc.ca/wheel-trans/eligibility-re-registration-program LOADED-OK (still says "two months to submit", no stated consequence)
CONTACT: —
CURRENCY_EVIDENCE: ACAT General Monthly Meeting minutes 2025-05-29, to TTC Board July 2025 (item 2025.TTC7.2)
FINDER_CONFIDENCE: finder explicit — advisory committee position, NOT adopted policy
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = whether the TTC Board adopted the 90-day auto-downgrade; corrections.md is SILENT on this specific item (it carries the Legacy re-registration risk but not the 90-day rule).
SOURCE_SECTION: 05_news_sub_council.md §A8

### 12. TTC Wheel-Trans Family of Services
KIND: depth
CATCHMENT: Toronto (TTC service area)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — tied to Wheel-Trans conditional eligibility; page framed as optional
AGES: —
COST: regular fare
ROUTE: —
URLS: ttc.ca/wheel-trans/Family-of-Services LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: most recent date on page is a Jan 2022 handbook; TAAC saw "Wheel-Trans Service Model Update" at 2024.DI9.4 (2024-10-17) consulting on "Potential changes to the design and implementation of The Family of Services program" — no decision text
FINDER_CONFIDENCE: MEDIUM — "remains live and optional"
ALREADY_CARRIED: partial
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The mechanism by which a "conditional" rider is routed onto conventional transit; corrections.md silent.
SOURCE_SECTION: 05_news_sub_council.md §A8 + 05_news_sub_agency.md out-of-window items

### 13. TTC Community Bus route 403 — renamed "Don Mills South" → "South Don Mills"
KIND: correction
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — naming correction only
AGES: —
COST: —
ROUTE: —
URLS: ttc.ca/wheel-trans/learn-more-about-community-bus LOADED-OK; TTC Board 2024-12-03 PDF LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: Dec 2024 board report lists "403 Don Mills South"; current TTC page lists "403 South Don Mills"
FINDER_CONFIDENCE: MEDIUM (naming inconsistency between two TTC sources)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: corrections.md ALREADY COVERS ("Community Bus route 403 renamed").
SOURCE_SECTION: 05_news.md §A7

### 14. Canadian Dental Care Plan became primary payer over ODSP / OW / Healthy Smiles Ontario dental
KIND: correction
CATCHMENT: Ontario (affects Toronto delivery)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — interaction/coordination rule between a federal plan and ODSP/OW dental
AGES: —
COST: HSO/ODSP may top up to their schedule; balance-billing not permitted when used to supplement
ROUTE: —
URLS: toronto.ca/community-people/health-wellness-care/health-programs-advice/dental-and-oral-health-services/ LOADED-OK (mod 2026-02-12)
CONTACT: 416-338-7600
CURRENCY_EVIDENCE: effective 2024-08-01
FINDER_CONFIDENCE: MEDIUM on the CDCP/ODSP coordination detail (came from provincial/RCDSO-level sources, not the City page)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: corrections.md ALREADY COVERS — "CDCP became primary payer 2024-08-01… Interaction-tier".
SOURCE_SECTION: 05_news.md §A8

### 15. Toronto Public Health Dental Care — now enrolling adults 18-64 under CDCP
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — income-only adult route; finder explicitly notes the page does NOT state a disability/ODSP eligibility route for adults
AGES: 18-64 (CDCP stream); 0-17 free; 65+ via OSDCP (out of scope)
COST: free for household incomes under $70,000
ROUTE: "We're now accepting eligible adults aged 18–64 for the Canadian Dental Care Plan, offering free dental care for residents with incomes under $70,000"; enquiries 416-338-7600
URLS: toronto.ca/.../dental-and-oral-health-services/ LOADED-OK (mod 2026-02-12); sibling toronto.ca/.../free-dental-care/ LOADED-OK but mod 2024-07-12 and contradicts it
CONTACT: 416-338-7600
CURRENCY_EVIDENCE: page date modified 2026-02-12
FINDER_CONFIDENCE: HIGH on page contents
ALREADY_CARRIED: yes (prog_toronto_public_health_dental)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: corrections.md ALREADY COVERS, including the sibling-page self-contradiction and the instruction to use the 2026 page.
SOURCE_SECTION: 05_news.md §A8 + 05_news_sub_council.md §A7

### 16. Welcome Policy recreation fee subsidy — amounts $683.04 / $314.60
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: "recipients of ODSP, Ontario Works, or the Toronto Children's Services Child Care Fee Subsidy need only provide their program identification number — no income documentation"
AGES: $683.04/yr children and youth up to age 24; $314.60/yr adults 25+; main applicant 18+ and a Toronto resident
COST: subsidy amounts above; everyone else income-tested against LIM-AT ($30,255 for 1 person; $42,787 for 2)
ROUTE: online portal; phone 416-338-8888 (social assistance recipients); in person at Regent Park Community Centre, Keele Community Hub, Scarborough Civic Centre; or mail to City of Toronto, 55 John Street, Toronto ON M5V 3C6
URLS: toronto.ca/community-people/employment-social-support/child-family-support/welcome-policy-recreation-fee-subsidy/ LOADED-OK (mod 2026-06-24)
CONTACT: Human Services Integration Office 416-338-8888; Recreation Client Services 416-396-7378 (option 1)
CURRENCY_EVIDENCE: page date modified 2026-06-24
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (Welcome Policy)
SUGGESTED_DISPOSITION: ALREADY-SHIPPED
RATIONALE: corrections.md CONTRADICTS the finder's framing — it says our row already carries ~$683/~$314 verified 2026-06-03 and is current, so "No edit" (only a last_verified_date bump plus the exact cents $683.04 / $314.60).
SOURCE_SECTION: 05_news.md §A9

### 17. Welcome Policy — no support-person provision published
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the absence IS the finding; support-person cost falls under the AIS external-support rule instead
AGES: —
COST: family bears the support-person cost
ROUTE: —
URLS: toronto.ca/.../welcome-policy-recreation-fee-subsidy/ LOADED-OK (mod 2026-06-24)
CONTACT: —
CURRENCY_EVIDENCE: page date modified 2026-06-24
FINDER_CONFIDENCE: HIGH; finder calls it "a real gap a caregiver will hit"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A published-absence fact worth carrying on the Welcome Policy and AIS rows; corrections.md silent.
SOURCE_SECTION: 05_news.md §A9

### 18. Welcome Policy — 2026 budget volume adjustment and utilization figures
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — currency/budget evidence for a carried row
AGES: —
COST: "Welcome Policy volume adjustment of $0.5 million net, reflecting higher program utilization and associated costs"; 12.5% of residents qualify; 14% of fee-paying registrations projected to use it; 39 Free Centres
ROUTE: —
URLS: toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261733.pdf LOADED-OK (39pp, extracted locally)
CONTACT: —
CURRENCY_EVIDENCE: 2026 Parks & Recreation budget notes
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Confirms the program is growing not being cut — dated currency for a carried row; corrections.md silent.
SOURCE_SECTION: 05_news.md §A9 + Part C + 05_news_sub_council.md §(c)

### 19. 2026 City user-fee inflationary increase (2%)
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — general fee context
AGES: —
COST: 2% inflationary increase to all user fees and permits in 2026
ROUTE: —
URLS: toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261733.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: 2026 Parks & Recreation budget notes
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic fee change with no disability hook; corrections.md silent.
SOURCE_SECTION: 05_news.md §A9 (context)

### 20. Ontario employment-services transformation — six organisations ended disability employment programs
KIND: correction
CATCHMENT: Ontario (province-wide); Toronto relevance unsettled
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the closed programs were disability-focused employment services
AGES: —
COST: Community Living Oshawa and Clarington ended a program running since the 1980s on 2025-02-28 after "a 67 per cent funding cut"
ROUTE: —
URLS: thetrillium.ca/.../10256821 403 direct; r.jina.ai/https://www.thetrillium.ca/... LOADED-OK; baytoday.ca/.../10264147 403
CONTACT: —
CURRENCY_EVIDENCE: The Trillium, 2025-02-19
FINDER_CONFIDENCE: HIGH on the province-wide fact; LOW on any Toronto-specific row edit
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Named orgs (Abilities to Work, CL Upper Ottawa Valley, CL Grimsby, CL Oshawa & Clarington, CL Brant, DSB Niagara, Sheridan, Mohawk, Collège La Cité, St. Lawrence) are all outside Toronto — the local-delivery-agent rule puts them out of the Toronto build; corrections.md silent.
SOURCE_SECTION: 05_news.md §A10

### 21. Humber College Community Employment Services (Toronto) — closure unsettled
KIND: correction
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named in a list of disability-focused employment programs that ended
AGES: —
COST: —
ROUTE: —
URLS: r.jina.ai/https://www.thetrillium.ca/.../10256821 LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: The Trillium 2025-02-19 names Humber's "Community Employment Services" as ending but does not date it or specify Toronto sites
FINDER_CONFIDENCE: LOW — flagged UNSETTLED; the settling query "Humber College Ontario Community Employment Services closed Toronto" was NOT RUN (search budget)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = whether Humber's Toronto Community Employment Services sites actually closed and when; corrections.md silent.
SOURCE_SECTION: 05_news.md §A10 + 05_news_hunt.md NOT RUN #7

### 22. City of Toronto Homemakers and Nurses Services
KIND: program
CATCHMENT: Toronto residents living in a self-contained unit within the City of Toronto
DISABILITY_HOOK: "Physical disability or mental condition confirmed by physician as non-improving; OR 65+ with sustained/periodic impairment"; also "unable to carry out homemaking tasks that are necessary to maintain independence, health and well-being" and "unable to access homemaking assistance through other formal or informal supports"
AGES: 18+ (seniors prioritised but not required) — fully in the 0-65 scope for adults
COST: income and liquid-asset tested (financial assessment); fee schedule not published on the page
ROUTE: phone referral → telephone screening → in-home assessment → approval → agency coordination (5 steps); delivered through contracted community agencies
URLS: toronto.ca/community-people/children-parenting/seniors-services/seniors-health-services/homemakers-and-nurses-services/ LOADED-OK; toronto.ca/community-people/housing-shelter/support-for-seniors/homemakers-and-nurses-services/ LOADED-OK; parent toronto.ca/city-government/accessibility-human-rights/.../city-services-for-people-with-disabilities/ LOADED-OK
CONTACT: 416-392-8579
CURRENCY_EVIDENCE: page date modified 2026-01-21
FINDER_CONFIDENCE: HIGH (both finders independently; sub_council calls it a STRONG CANDIDATE ROW)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Fills the inventory cell `homemaking_support` with explicit under-65 disability eligibility prose, found only because the City cross-lists it on its disability-services index; corrections.md is SILENT on it.
SOURCE_SECTION: 05_news.md §B1 + 05_news_sub_council.md §N2 + 05_news_hunt.md VERIFIED ABSENCES

### 23. TTC Wheel-Trans Travel Training Program
KIND: program
CATCHMENT: Toronto (TTC service area)
DISABILITY_HOOK: "a free Travel Training program for all Wheel-Trans customers who are required to take conventional transit" — tied to Wheel-Trans conditional eligibility, a disability determination under O. Reg. 191/11 s.63(1)
AGES: not age-limited on the page
COST: free
ROUTE: "up to four 1:1 sessions travelling with the customer on the route of their choice"; covers trip planning with accommodations, wayfinding, PRESTO, boarding, requesting accessible features, handling disruptions; participants receive a Travel Training Handbook
URLS: ttc.ca/wheel-trans/family-of-services/travel-training LOADED-OK; ttc.ca/wheel-trans LOADED-OK; ttc.ca/wheel-trans/travel-training 404 (do not use); ttc.ca/wheel-trans/newsletter/Access---Winter-2025 and Access---Summer-2026 both LOADED-OK
CONTACT: traveltraining@ttc.ca / 416-472-2393
CURRENCY_EVIDENCE: TTC Board 2024-12-03 (700+ trained since rollout, 164 in 2023, three additional travel-training specialists funded in the 2024 Wheel-Trans budget, target 600 sessions/yr, promo campaign from May 2024); promoted again Access Winter 2025 and Access Summer 2026 (new instructional videos)
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The direct remedy for the conditional-reclassification failure moment in the Legacy re-registration correction; corrections.md is SILENT on it.
SOURCE_SECTION: 05_news.md §B2

### 24. TTC Travel Training for organizations — "Train the Trainer"
KIND: program
CATCHMENT: Toronto (disability-serving community agencies)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — agency-facing stream of the Travel Training program
AGES: —
COST: free (implied, same program)
ROUTE: traveltraining@ttc.ca / 416-472-2393
URLS: ttc.ca/wheel-trans/newsletter/Access---Winter-2025 LOADED-OK
CONTACT: traveltraining@ttc.ca / 416-472-2393
CURRENCY_EVIDENCE: named as newly available in the Access Winter 2025 newsletter
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Agency-facing rather than family-facing — belongs as a sub-detail on the Travel Training row; corrections.md silent.
SOURCE_SECTION: 05_news.md §B2

### 25. TTC Community Bus (routes 400, 402, 403, 404, 405)
KIND: program
CATCHMENT: 400 Lawrence Manor · 402 Parkdale · 403 South Don Mills · 404 East York · 405 Etobicoke
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the TTC page says "Anyone can ride a Community Bus — not just Wheel-Trans customers"; the board report says it "is great for seniors and persons with disabilities due to the vehicle type used and the strategic placement of stops"; purpose is disability/senior access but there is NO disability eligibility test
AGES: none
COST: regular TTC fare
ROUTE: accessible fixed-route buses with community-oriented stops that can be hailed or waved down between stops; run out of Wheel-Trans
URLS: ttc.ca/wheel-trans/learn-more-about-community-bus LOADED-OK; TTC Board 2024-12-03 PDF LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: 2023 total Community Bus ridership 35,680; board report marks the Community Bus Enhancements initiative "now complete"
FINDER_CONFIDENCE: MEDIUM-HIGH on facts; MEDIUM on whether it clears the disability-relevance inclusion rule — finder explicitly flagged it for the verifier rather than deciding
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Borderline under the disability-relevance rule (accessible vehicle + hail-anywhere + Wheel-Trans-operated, but no eligibility gate) — settling fact is whether "disability-relevant" is satisfied without eligibility prose; corrections.md silent except for the route-403 rename.
SOURCE_SECTION: 05_news.md §B3

### 26. TTC Community Bus route 406 Scarborough-Guildwood (nine-month pilot)
KIND: program
CATCHMENT: Scarborough Centre Station ↔ Guildwood GO
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — same as the Community Bus family; launched "to better meet the needs of customers in the east end of Toronto"
AGES: none
COST: regular TTC fare
ROUTE: Tue/Wed/Thu ~9:30 a.m.–6 p.m., every 60 minutes
URLS: ttc.ca/wheel-trans/learn-more-about-community-bus LOADED-OK; ttc.ca/routes-and-schedules/406 and .../406/ JS-only, no route content — NEEDS BROWSER
CONTACT: —
CURRENCY_EVIDENCE: launched Tuesday 2025-06-24 as "a nine-month pilot" — i.e. due to lapse around March 2026; extension/end NOT confirmed
FINDER_CONFIDENCE: MEDIUM-HIGH on launch; UNSETTLED on current status
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = whether the 406 pilot was extended past March 2026 (page copy may be stale); corrections.md silent.
SOURCE_SECTION: 05_news.md §B3 + 05_news_hunt.md NOT RUN #3

### 27. TTC Wheel-Trans Self-Registration / Self-Serve Portal + online eligibility appeals
KIND: depth
CATCHMENT: Toronto (TTC service area)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — operational access route for Wheel-Trans applicants and appellants
AGES: —
COST: —
ROUTE: register, re-register, and appeal an eligibility decision online, "eliminating the need for customers to fax or mail a paper application"
URLS: portal.ttc.ca/ not fetched — login wall, NEEDS BROWSER; ttc.ca/wheel-trans/how-to-appeal-a-decision not fetched (budget); ttc.ca/wheel-trans/eligibility-re-registration-program LOADED-OK (loaded by sub_council)
CONTACT: —
CURRENCY_EVIDENCE: facts from the TTC Board report of 2024-12-03
FINDER_CONFIDENCE: MEDIUM — child pages unfetched
ALREADY_CARRIED: partial
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The appeal route is the operational knowledge a caregiver needs when a re-registration downgrades someone; corrections.md silent.
SOURCE_SECTION: 05_news.md §B4

### 28. TTC Accessible Flashcard
KIND: depth
CATCHMENT: Toronto (TTC service area)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a card a rider shows the operator to request the bus ramp without speaking
AGES: —
COST: free
ROUTE: —
URLS: ttc.ca/wheel-trans/newsletter/Access---Summer-2026 LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: named in Access Summer 2026
FINDER_CONFIDENCE: MEDIUM — finder calls it small, listed for completeness
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Small accommodation aid, best carried as a detail on a TTC accessibility row; corrections.md silent.
SOURCE_SECTION: 05_news.md §B5

### 29. TTC "Please Offer Me a Seat" Program
KIND: program
CATCHMENT: Toronto (TTC service area)
DISABILITY_HOOK: "The Please Offer Me a Seat Program provides assistance to customers with accessibility needs in finding or obtaining a seat when travelling on TTC vehicles"; explicitly includes non-visible disabilities, pregnant customers and older passengers; "They will not be required to give reasons or explain why they may need a seat" — no eligibility test, no disclosure requirement
AGES: none
COST: free
ROUTE: ask any Customer Service Agent or collector booth at any TTC station
URLS: ttc.ca/accessibility/Easier-access-on-the-TTC/TTCs-Please-Offer-Me-a-Seat-Program LOADED-OK; parent ttc.ca/accessibility LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: WEAK — page ties the program to the TTC's 2018-2022 Corporate Plan and shows no launch or review date; live and linked from the current accessibility index
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Free, disability-facing, on a live official page and it is the Toronto counterpart of the sunflower-lanyard pattern; corrections.md is SILENT on it.
SOURCE_SECTION: 05_news.md §B7

### 30. TTC Support Person Assistance Card — link rot claim
KIND: correction
CATCHMENT: Toronto (TTC service area)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — URL/link-rot claim against a carried row
AGES: —
COST: —
ROUTE: —
URLS: ttc.ca/accessibility/Support-Person-Assistance-Card 404 (two attempts); TTC accessibility index points at legacy CMS path /TTC/DevProto/Home/Fares-and-passes-old/Other passes/Support Person Assistance Card (not resolvable); ttc.ca/Fares-and-passes/Support-Person-Assistance-Card LOADED-OK (sub_council)
CONTACT: —
CURRENCY_EVIDENCE: fetched 2026-08-18
FINDER_CONFIDENCE: HIGH that the linked path is broken
ALREADY_CARRIED: yes (prog_ttc_support_person_card)
SUGGESTED_DISPOSITION: ALREADY-SHIPPED
RATIONALE: corrections.md CHECKED AND REFUTED this — our stored ttc.ca/Fares-and-passes/Support-Person-Assistance-Card returns 200 with no redirect and the cdn.ttc.ca application PDF also 200; the rot is on TTC's own index page, not on our row, and our row's note already records the /Other-passes/ 404. No edit.
SOURCE_SECTION: 05_news.md §B8 + 05_news_hunt.md BLOCKED/FAILED

### 31. TTC Support Person Assistance Card — PRESTO-enabled replacement card
KIND: correction
CATCHMENT: Toronto (TTC service area)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — form-factor change to a carried card program
AGES: —
COST: —
ROUTE: TTC board commitment to "Rollout a new PRESTO-enabled Support Person Card"
URLS: cdn.ttc.ca/.../4_2024_2028_TTC_5_Year_Accessibility_Plan_and_WT_Transformation_Program_Update.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: TTC Board report 2024-12-03
FINDER_CONFIDENCE: MEDIUM on rollout status
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = whether the PRESTO-enabled card has actually launched and whether existing cards remain valid; corrections.md is SILENT on this.
SOURCE_SECTION: 05_news.md §B8

### 32. TTC Support Person Assistance Card — reciprocity with other GTA and Ottawa transit agencies
KIND: correction
CATCHMENT: Toronto + other GTA transit agencies + Ottawa
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — reciprocity rule on a carried card program
AGES: —
COST: —
ROUTE: support person cards from other Greater Toronto Area and Ottawa transit agencies are valid on the TTC
URLS: ttc.ca/Fares-and-passes/Support-Person-Assistance-Card LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: undated on the page; corroborated by Durham Region Transit ("Your DRT Support Person Card is accepted by the TTC and YRT") and Metrolinx; page loaded 2026-08-18
FINDER_CONFIDENCE: HIGH on the statement; the change date is undated
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: corrections.md ALREADY COVERS and calls it "a genuinely cross-area fact".
SOURCE_SECTION: 05_news_sub_council.md §(c)

### 33. TTC Support Person Assistance Card — operational detail (expiry, certification, processing, child fare)
KIND: depth
CATCHMENT: Toronto (TTC service area)
DISABILITY_HOOK: certified by a listed regulated health professional
AGES: children ≤12 travel free with the support person
COST: no charge for the card; support person rides free, cardholder pays
ROUTE: expires "every five years, on the cardholder's birthday"; 2–4 week processing
URLS: ttc.ca/Fares-and-passes/Support-Person-Assistance-Card LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: loaded 2026-08-18
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: partial
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Operational tail for a carried row; corrections.md silent on these specific fields.
SOURCE_SECTION: 05_news_sub_council.md §(c)

### 34. City of Toronto Home Healthcare Waste collection + certified dialysis-waste exemption
KIND: program
CATCHMENT: City of Toronto (house collection)
DISABILITY_HOOK: "To be eligible for this exemption, an application form must be filled out and certified by your Physician, Nurse or Home Dialysis Associate."
AGES: none published
COST: free; Toxic Taxi pickup for 10–50 L/kg quantities also free
ROUTE: call 311 for the application form
URLS: toronto.ca/services-payments/recycling-organics-garbage/houses/what-goes-in-my-garbage/home-healthcare-waste/ LOADED-OK (mod 2024-04-22)
CONTACT: 311
CURRENCY_EVIDENCE: page date modified 2024-04-22 — the oldest page date in this finder's set
FINDER_CONFIDENCE: MEDIUM-HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Explicit clinician-certified eligibility prose, free, on a live City page — a real cost relief for home-dialysis and heavy incontinence-product households; corrections.md is SILENT on it.
SOURCE_SECTION: 05_news.md §B9

### 35. Garbage bin-size fee — no medical or disability volume exemption
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the finding is that no medical/volume exemption is published; the only relief is income-based
AGES: —
COST: —
ROUTE: —
URLS: toronto.ca/services-payments/recycling-organics-garbage/houses/garbage-bin-sizes-fees/ LOADED-OK (mod 2026-06-29)
CONTACT: —
CURRENCY_EVIDENCE: page date modified 2026-06-29
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: A published negative that prevents a wrong answer to a family with high medical-waste volume; corrections.md silent.
SOURCE_SECTION: 05_news.md §B9 related negative + 05_news_hunt.md

### 36. Single-Family Residential Low-Income Relief Program (solid waste / garbage bin rebate)
KIND: program
CATCHMENT: City of Toronto single-family residential
DISABILITY_HOOK: "assistance to seniors or persons living with a disability who have a household income of $62,000 or less and either a small, medium or large Garbage Bin or bag-only collection"
AGES: seniors OR persons with a disability — no age floor for the disability route
COST: rebate $72.41–$227.01/yr depending on bin size; income threshold $62,000
ROUTE: —
URLS: toronto.ca/services-payments/recycling-organics-garbage/houses/garbage-bin-sizes-fees/ LOADED-OK (mod 2026-06-29)
CONTACT: —
CURRENCY_EVIDENCE: dollar figures and threshold current as of page date modified 2026-06-29
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: partial — the umbrella "Property Tax, Water and Solid Waste Relief Program" row exists but the finder notes the rebate name differs from the umbrella row name
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Named sub-detail of a carried row with its own dollar figures and its own name a family would search for; corrections.md is SILENT on this sub-program name.
SOURCE_SECTION: 05_news.md Part C + 05_news_sub_council.md §A3

### 37. Adapted & Inclusive Recreation Services — program catalogue and eligibility gate
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: "Participants must be able to follow verbal and visual instructions and function independently within the activity ratio."
AGES: per-program — Adapted Active8 (19+), Adapted Recreation (6-12, 13-29), Adapted Social (13-29, 19+), Adapted Cooking (6-12, 13-29), ParaSport Wheelchair Basketball (13-29)
COST: registration requires an AIS membership; Adapted Leisure Swim is FREE; fee route otherwise is the Welcome Policy
ROUTE: call 416-395-6128 at least 4 weeks before registration → Participant Information Package → in-person assessment meeting
URLS: toronto.ca/city-government/accessibility-human-rights/.../accessible-recreation/ LOADED-OK (mod 2025-09-25); toronto.ca/explore-enjoy/parks-recreation/program-activities/register-for-recreation-activities/ LOADED-OK (mod 2026-08-13)
CONTACT: 416-395-6128 · aiscw@toronto.ca
CURRENCY_EVIDENCE: catalogue page modified 2025-09-25; registration page modified 2026-08-13
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (AIS) — but the row is thin
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Programs published: Adapted Arts, Dance, CampTO Explore, CampTO Plus, Virtual CampTO, Active8, Recreation, Social, Cooking, Sports, ParaSport Sledge Hockey, ParaSport Wheelchair Basketball, Fitness, Leisure Swim (free), Ultra Swim (1:3), SPLASH Swim Team, Aquatic Games, Virtual Adapted Activities, Adapted Ski; corrections.md silent on the catalogue.
SOURCE_SECTION: 05_news.md §B6 + 05_news_sub_council.md §(c)

### 38. AIS inclusive-services limits and the external support agreement (1:1 is the family's cost)
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: "Inclusive services cannot be provided for evenings and weekends in the summer, for museum camps…or in cases where participants require 1:1 support for behavioural, personal or medical care."
AGES: volunteer support person must be minimum 14 years old
COST: family bears the 1:1 support cost — agency staff, family member, or volunteer; must complete an external support agreement
ROUTE: max 2 weeks per child for summer camps; one activity per season
URLS: toronto.ca/city-government/accessibility-human-rights/.../accessible-recreation/ LOADED-OK (mod 2025-09-25)
CONTACT: 416-395-6128
CURRENCY_EVIDENCE: page date modified 2025-09-25
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: partial
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A hard operational limit that determines whether the program is usable at all for a high-support child; corrections.md silent.
SOURCE_SECTION: 05_news.md §B6

### 39. Adapted & Inclusive Recreation — staffing and Adapted Integrated Management System modernisation
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — capacity/currency evidence
AGES: —
COST: —
ROUTE: —
URLS: toronto.ca/wp-content/uploads/2025/08/96d0-MYAP-Status-Report-2024Final-August-21-2025.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: MYAP 2024 Status Report (2025-08-21) — "The A&I team delivered training to 147 full-time programmers and over 200 senior part-time staff"; Adapted Integrated Management System being modernised under the Registration and Booking Transformation Project; DIAP action to "Review current gaps and identify opportunities for improving and/or expanding" AIS
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Dated currency evidence plus a signalled future change to registration mechanics; corrections.md silent.
SOURCE_SECTION: 05_news.md Part C + 05_news_sub_council.md §(c)

### 40. Toronto Rent Bank — 2026 funding expansion
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — budget currency for a carried row
AGES: —
COST: $10.8M total for 2026, up $2.6M year over year; ~2,800 families, expected to help 600 more households (3,000+ in 2026); "nearly doubled since 2023"
ROUTE: —
URLS: Mayor's 2026 budget release + CBC Toronto (cited, not URL-listed)
CONTACT: —
CURRENCY_EVIDENCE: 2026 budget
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (prog_toronto_rent_bank)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Dated currency evidence; corrections.md covers only the Rent Bank URL repoint, and is silent on the funding figures.
SOURCE_SECTION: 05_news.md Part C

### 41. Toronto Rent Bank — operational mechanics (grants not loans, caps, exclusion of social assistance recipients)
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — but the exclusion of social assistance recipients is load-bearing for ODSP families
AGES: —
COST: arrears up to $5,000; deposits $2,000–$3,500 by unit size; grants, not loans (pre-2020 loans still repayable with possible forgiveness)
ROUTE: delivered by Neighbourhood Information Post (NIP); social assistance recipients are excluded and routed to the Housing Stabilization Fund instead
URLS: toronto.ca/.../housing-shelter/financial-support-for-housing/financial-support-for-renters/toronto-rent-bank/ LOADED-OK (mod 2026-08-17)
CONTACT: —
CURRENCY_EVIDENCE: page date modified 2026-08-17
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: partial
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The ODSP-recipient exclusion is exactly the routing fact our population needs; corrections.md covers only the URL repoint for this row.
SOURCE_SECTION: 05_news_sub_council.md §(c)

### 42. Neighbourhood Information Post (NIP)
KIND: provider
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named as the delivery agent for the Toronto Rent Bank
AGES: —
COST: —
ROUTE: delivers Toronto Rent Bank on behalf of the City
URLS: toronto.ca/.../toronto-rent-bank/ LOADED-OK (mod 2026-08-17)
CONTACT: —
CURRENCY_EVIDENCE: page date modified 2026-08-17
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A named local delivery agent for a carried program, but no disability-specific service established — settling fact is whether NIP warrants its own provider row or belongs only as the Rent Bank's administering body; corrections.md silent.
SOURCE_SECTION: 05_news_sub_council.md §(c)

### 43. Housing Stabilization Fund — currency and mechanics
KIND: depth
CATCHMENT: City of Toronto (moving costs anywhere in Ontario; arrears in Toronto)
DISABILITY_HOOK: eligibility explicitly includes ODSP income support recipients, OW recipients, and Emergency Assistance issued to migrants
AGES: —
COST: covers rental/moving costs, rental/energy arrears, bed bug treatment, residence set-up; no reimbursement for items already paid for
ROUTE: apply via OW/ODSP caseworker; decision "within 4 business days of receiving all required documentation"
URLS: toronto.ca/.../housing-shelter/financial-support-for-housing/financial-support-for-renters/housing-stabilization-fund/ LOADED-OK (mod 2026-01-07)
CONTACT: —
CURRENCY_EVIDENCE: page date modified 2026-01-07; no suspension notice
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (Housing Stabilization Fund)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Dated currency plus the 4-business-day decision window and the no-reimbursement rule; corrections.md silent on HSF content.
SOURCE_SECTION: 05_news.md Part C + 05_news_sub_council.md §(c)

### 44. Toronto Hardship Fund — currency
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: for OW or ODSP recipients — "help if you need to pay for special health-related items"
AGES: —
COST: —
ROUTE: OW/ODSP recipients via caseworker; non-recipients call 416-338-8888
URLS: toronto.ca/community-people/employment-social-support/support-for-people-in-financial-need/hardship-fund/ LOADED-OK (mod 2026-05-13)
CONTACT: 416-338-8888
CURRENCY_EVIDENCE: page date modified 2026-05-13; no suspension notice
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (Toronto Hardship Fund)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Dated currency for a carried row plus the non-recipient phone route; corrections.md silent except for the air-conditioner addition.
SOURCE_SECTION: 05_news.md Part C + 05_news_sub_council.md §(c)

### 45. Toronto Medical Items, Devices and Supplies (TESS) — institutional-residence exclusion
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: "There is no funding available through Employment & Social Services for any medical benefits or supplies to persons residing in institutions such as Long-Term Care Homes, Homes for the Aged, Jails, Convalescent Homes, Treatment and Special Care Facilities, Group Homes, Long Term, or Chronic Care Facilities."
AGES: —
COST: —
ROUTE: OW/ODSP apply via caseworker; low-income non-recipients may also qualify
URLS: toronto.ca/community-people/employment-social-support/health-support/medical-supplies-and-devices/ LOADED-OK (mod 2026-06-30)
CONTACT: —
CURRENCY_EVIDENCE: page date modified 2026-06-30
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (Toronto Medical Items, Devices and Supplies)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The group-home exclusion is a high-consequence eligibility fact for our population and is exactly the operational layer usually missed; corrections.md silent on it.
SOURCE_SECTION: 05_news_sub_council.md §(c)

### 46. Air conditioners standardised as a medically-based item via the Hardship Fund, OW and ODSP (Council item EX31.2)
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: standardised AC distribution across three pathways including "City Hardship Fund recipients (medically-based cooling devices)" and "Ontario Works and Ontario Disability Support Program beneficiaries"
AGES: no age gate on this pathway (unlike the standalone AC program)
COST: 2026 Operating Budget for Environment, Climate and Forestry increased by $1,060,000 from the Corporate Extreme Weather Reserve; up to 2,400 ACs installed in summer 2026; contractor CLEAResult Canada Inc., blanket contract raised $1,092,200 → $2,133,867
ROUTE: via Hardship Fund / OW / ODSP; a doctor's note is required
URLS: secure.toronto.ca/council/agenda-item.do?item=2026.EX31.2 LOADED-OK via r.jina.ai; nationalobserver.com/2025/12/16/news/toronto-air-conditioning-fund-struggles 403 (uptake figures from snippet only)
CONTACT: —
CURRENCY_EVIDENCE: Executive Committee 2026-05-12, Council 2026-05-20/21; historical uptake 3 units in 2024, 22 in 2025
FINDER_CONFIDENCE: HIGH on the Council decision; snippet-only on the uptake numbers
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: corrections.md ALREADY COVERS — "Belongs on the Hardship Fund and TESS Medical Items rows".
SOURCE_SECTION: 05_news_sub_council.md §N3

### 47. Air Conditioner Assistance Program (standalone City program)
KIND: program
CATCHMENT: City of Toronto, apartment buildings 3+ storeys with no existing in-suite cooling
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — two streams only: "Be 65 years of age or older as of December 31, 2026" with "a self-identified medical need for air conditioning"; or pregnant / "the parent or legal guardian of an infant under 1 year old at the time of application"
AGES: 65+ or pregnancy/infant only
COST: income $30,255 (1 person) → $95,675 (10 persons); ~1,500 units in 2026
ROUTE: applications CLOSED for 2026
URLS: toronto.ca/community-people/employment-social-support/support-for-people-in-financial-need/air-conditioning-assistance-for-low-income-seniors/ LOADED-OK (mod 2026-08-10); AC news release 2026-04-07 LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: page date modified 2026-08-10
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Seniors-only (65+) or pregnancy/infant — excluded by the seniors-only rule; under-65 disabled residents do not qualify; corrections.md ALREADY COVERS this exclusion explicitly.
SOURCE_SECTION: 05_news_sub_council.md §N3

### 48. Property Tax, Water and Solid Waste Relief — 2026 threshold $62,000 and deadline 2026-11-02
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: "low-income seniors or low-income persons with disabilities"; disability route to eligibility = "Receipt of disability benefits"
AGES: seniors OR persons with disabilities — no age floor on the disability route
COST: "Combined household income must not exceed $62,000" (2026 tax year); raised 5% to $60,000 in 2025
ROUTE: deadline to apply for the 2026 tax year 2026-11-02; separate 2025 tax-year deadline 2026-03-02; 2025 deadline was October 31
URLS: toronto.ca/services-payments/property-taxes-utilities/property-tax/property-tax-water-solid-waste-relief-and-rebate-programs/property-tax-and-utility-relief-program/ LOADED-OK (mod 2026-07-22); toronto.ca/news/city-of-torontos-property-tax-utility-relief-programs... LOADED-OK (2025-07-14); toronto.ca/wp-content/uploads/2026/05/9047-2026PropertyTaxWater-ReliefApplication.pdf snippet only; .../property-tax-utility-applications-and-deadlines/ snippet only
CONTACT: —
CURRENCY_EVIDENCE: page date modified 2026-07-22; news release 2025-07-14
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (prog_toronto_property_tax_relief)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: corrections.md ALREADY COVERS — our note's "income capped ~$62k" is correct for 2026, so what to APPLY is the 2026-11-02 deadline plus the 2026-03-02 prior-year deadline.
SOURCE_SECTION: 05_news_sub_council.md §A3

### 49. Co-Operative Housing Grant Program / Co-Operative Grant Program
KIND: program
CATCHMENT: City of Toronto — residents of non-profit housing co-operatives
DISABILITY_HOOK: "Low-income seniors and low-income person(s) with disabilities who reside in a non-profit housing co-operative may be eligible for relief grant(s)."
AGES: seniors OR persons with disabilities — no age floor on the disability route
COST: relief grant(s), amount not captured
ROUTE: unresolved — follow the link from the parent relief-and-rebate-programs page
URLS: toronto.ca/services-payments/property-taxes-utilities/property-tax/property-tax-water-solid-waste-relief-and-rebate-programs/ LOADED-OK (names it); guessed detail URL .../co-operative-grant-program/ 404 — NEEDS A CORRECT URL; DuckDuckGo site: search returned ZERO RESULTS
CONTACT: —
CURRENCY_EVIDENCE: named on the parent page loaded 2026-08-18; no page date captured
FINDER_CONFIDENCE: finder: "Disability hook is explicit → in scope. Probably a small row"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Explicit disability eligibility prose but the detail page was never located — settling fact is the correct program URL and grant amount; corrections.md is SILENT on it.
SOURCE_SECTION: 05_news_sub_council.md §N4

### 50. Fair Pass Transit Discount Program — TTC monthly pass discontinued 2026-08-31, replaced by fare capping
KIND: correction
CATCHMENT: Toronto (TTC service area)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — income-tested program with an ODSP fast-track documented separately (record 51)
AGES: —
COST: from 2026-09-01 Fair Pass customers paying with the same PRESTO card / mobile wallet / Interac debit / credit card "ride free after 47 paid trips in a calendar month"; a paid trip is the first tap of a two-hour transfer window; the ~36% single-fare discount survives
ROUTE: —
URLS: ttc.ca/news/2026/August/TTC-monthly-fare-capping-launches-September-1 LOADED-OK (2026-08-13); ttc.ca/riding-the-ttc/Updates/Monthly-fare-capping-coming-to-the-TTC NOT LOADED — one confirming load recommended; ttc.ca/news/2026/May/Fare-capping-coming-to-the-TTC-in-September cited; toronto.ca/.../assistance-through-ontario-works/transit-discount/ LOADED-OK (mod 2026-07-22) still says 21% monthly
CONTACT: —
CURRENCY_EVIDENCE: TTC news release 2026-08-13: "Youth, Adult and Senior TTC Monthly Passes, as well as the Youth and Senior 12-Month Passes will be discontinued as of Aug. 31"; corroborated by CBC 2026 and CP24 2026-08-13
FINDER_CONFIDENCE: HIGH on Adult/Youth/Senior from the TTC's own release; the Fair Pass-specific line comes from the May release and news coverage
ALREADY_CARRIED: yes (prog_toronto_fair_pass)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: corrections.md ALREADY COVERS and escalates it — VERIFIED DIRECTLY at ttc.ca 2026-08-18, TIME-CRITICAL, "goes stale in 13 days", with our served prose ("21% off the monthly pass", "~$32.75/month") wrong from 2026-08-31.
SOURCE_SECTION: 05_news_sub_council.md §A1

### 51. Fair Pass — eligibility review process restarts 2026-08-01, thresholds $22,691 / $32,090
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: "OW/ODSP/child-care-subsidy recipients do not need to provide any proof of income documents"
AGES: Phase 3 opened the program to all low-income residents 20–64 (2023-07-27, before the window)
COST: below 75% LIM-AT — single person $22,691; two persons $32,090; "The LIM-AT was updated in February 2026 to reflect LIM-AT 2023 data"
ROUTE: "Starting August 1, 2026, the Fair Pass Transit Discount Program will return to the eligibility review process of the program."
URLS: toronto.ca/community-people/employment-social-support/support-for-people-in-financial-need/assistance-through-ontario-works/transit-discount/ LOADED-OK (mod 2026-07-22); toronto.ca/news/city-of-toronto-expands-fair-pass-transit-discount-program-eligibility... LOADED-OK (2023-07-27)
CONTACT: —
CURRENCY_EVIDENCE: page date modified 2026-07-22
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (prog_toronto_fair_pass)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: corrections.md ALREADY COVERS — thresholds and the 2026-08-01 review restart, and notes it "changes the answer's shape".
SOURCE_SECTION: 05_news_sub_council.md §A2

### 52. Fair Pass — canonical toronto.ca URL unresolved by the parent finder
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — data-hygiene finding
AGES: —
COST: —
ROUTE: —
URLS: toronto.ca/.../support-for-people-in-financial-need/fair-pass-transit-discount-program/ 404; .../fair-pass-program/ 404; .../employment-support/fair-pass/ 404; the working path is toronto.ca/.../assistance-through-ontario-works/transit-discount/ LOADED-OK (found by sub_council)
CONTACT: —
CURRENCY_EVIDENCE: fetched 2026-08-18
FINDER_CONFIDENCE: HIGH — parent finder declared it UNRESOLVED; sub-agent resolved it
ALREADY_CARRIED: yes
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The Fair Pass canonical URL lives under the Ontario Works navigation, not under a Fair Pass slug — worth recording so it is not re-guessed; corrections.md silent on the URL.
SOURCE_SECTION: 05_news_hunt.md BLOCKED/FAILED + 05_news_sub_council.md §A2

### 53. SPIDER → STAR (Situation Table for Housing at Risk)
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — SPIDER was the City's inter-divisional table for residents with complex vulnerability, "very often disability / mental health" per the finder
AGES: —
COST: —
ROUTE: "Formerly known as the Specialized Program for Inter-Divisional Enhanced Responsiveness to Vulnerability (SPIDER), STAR will provide the same services as SPIDER"; "STAR will provide enhancements to SPIDER, a new focus on housing, eviction prevention, and displacement"
URLS: toronto.ca/legdocs/mmis/2025/hs/bgrd/backgroundfile-258249.pdf LOADED-OK via r.jina.ai; toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261138.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: "Tenant Support Programs Overview", September 2025, Housing Rights Advisory Committee 2025-09-16 (cites HS6.3 of 2025-06-03 and Council item PH20.2 of 2025-04-23/24); launch July 2025 per 2026 Social Development budget notes
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no (finder says "If we carry SPIDER anywhere, rename it")
SUGGESTED_DISPOSITION: SHIP
RATIONALE: corrections.md ALREADY COVERS — "SPIDER → STAR (Situation Table for Housing at Risk), launched July 2025".
SOURCE_SECTION: 05_news_sub_council.md §A5

### 54. SSHA → Toronto Shelter and Support Services (TSSS); social housing centralised under the Housing Secretariat
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — administering-body rename affecting carried housing rows
AGES: —
COST: —
ROUTE: "Shelter, Support and Housing Administration has been renamed Toronto Shelter and Support Services (TSSS) to better reflect its role as the shelter service system manager in Toronto."; "Funding and oversight of social housing has been centralized under the Housing Secretariat Division."
URLS: toronto.ca/city-government/.../toronto-shelter-support-services/ LOADED-OK (mod 2026-05-15); toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261532.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: division page date modified 2026-05-15; 2026 budget notes filed under the new name; no effective date given on the page
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: corrections.md ALREADY COVERS — "Any 'SSHA' administering-body string is stale".
SOURCE_SECTION: 05_news_sub_council.md §A6

### 55. Toronto OW employment services moved from TESS to Employment Ontario (March 2025)
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — routing change affecting the carried Toronto Employment & Social Services row
AGES: —
COST: $38.591M over three years, $10.713M in 2026, final $1.070M in 2027
ROUTE: "Implemented the province's Integrated Employment Services (IES) system in March 2025, which transitioned the responsibility for delivering employment services for residents receiving OW assistance from TESS to Employment Ontario (EO)"; income/benefit administration stays with TESS
URLS: toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261683.pdf LOADED-OK via r.jina.ai
CONTACT: —
CURRENCY_EVIDENCE: 2026 Budget Notes, Toronto Employment & Social Services
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (City of Toronto — Toronto Employment & Social Services)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: corrections.md ALREADY COVERS, adding that the Purchase of Employment stream ended 2025-06-30.
SOURCE_SECTION: 05_news_sub_council.md §A9

### 56. MyAccesstoHousingTO — widening to Affordable Rental homes Q3 2026 + "live independently" clause
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: "Applicants must be able to live independently with or without supports"
AGES: —
COST: —
ROUTE: "Once Affordable Rental homes are integrated in the System, applicants will be able to apply through MyAccesstoHousingTO for two distinct types of housing" (effective Q3 2026); "There is one application form"; "Choice-Based Housing Cycles run every two weeks with new batches of available RGI homes"; supports include "Case Management offered to high needs applicants" and an "Enhanced Support System for applicants requiring greater support"
URLS: toronto.ca/legdocs/mmis/2026/ph/bgrd/backgroundfile-285673.pdf LOADED-OK via r.jina.ai
CONTACT: —
CURRENCY_EVIDENCE: "Advancing the City's Affordable Housing Access System", Planning and Housing Committee, 2026-03-27
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (prog_toronto_access_to_housing)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: corrections.md ALREADY COVERS, including the explicit independence clause — which is itself an eligibility barrier for high-support applicants.
SOURCE_SECTION: 05_news_sub_council.md §A10

### 57. toronto.ca housing-program URL migration
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — data hygiene, not a program change
AGES: —
COST: —
ROUTE: /community-people/employment-social-support/housing-support/... → /community-people/housing-shelter/financial-support-for-housing/...; old paths 301
URLS: verified new paths LOADED-OK — .../financial-support-for-renters/housing-stabilization-fund/, .../financial-support-for-renters/toronto-rent-bank/, .../financial-support-for-homeowners/
CONTACT: —
CURRENCY_EVIDENCE: curl verified 301 on the Toronto Renovates path 2026-08-18
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (affects prog_toronto_rent_bank and prog_toronto_cohb)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: corrections.md ALREADY COVERS with the exact two rows and their 301 destinations confirmed by curl 2026-08-18; the finder adds the warning that the redirect "has already silently swallowed one dead program".
SOURCE_SECTION: 05_news_sub_council.md §A11

### 58. Toronto Community Crisis Service (TCCS)
KIND: program
CATCHMENT: City of Toronto — city-wide since 2024-09-26
DISABILITY_HOOK: "Free, confidential, in-person mental health supports city-wide from mobile crisis worker teams"; "non-police-led, community-based, client focused, and trauma-informed response to mental health crisis calls"
AGES: 16+
COST: free
ROUTE: call 211 (dispatch by 211 Central Region); 24/7
URLS: toronto.ca/community-people/public-safety-alerts/community-safety-programs/toronto-community-crisis-service/ LOADED-OK (no date-modified surfaced); toronto.ca/news/more-resources-and-supports-for-mental-health-coming-via-expansion... LOADED-OK (2024-03-06); cbc.ca/news/canada/toronto/toronto-community-crisis-service-fourth-emergency-service-1.7335208 search snippet only; secure.toronto.ca/council/agenda-item.do?item=2026.EX33.2 EMPTY BODY via r.jina.ai — retry needed
CONTACT: 211
CURRENCY_EVIDENCE: city-wide launch 2024-09-26; council trail 2025.EC25.2, 2026.EX33.2, 2026.CC38.1 ("approximately 40,000 crisis calls responded to… since launching in 2022"); 2026 projection of 25,000–29,000 annual calls by 2031
FINDER_CONFIDENCE: finder marks it a STRONG CANDIDATE ROW
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: City-operated, free, 24/7, ages 16+, squarely disability-relevant (mental health crisis) and squarely in the 0-65 band; corrections.md is SILENT on it.
SOURCE_SECTION: 05_news_sub_council.md §N1

### 59. TCCS partner agencies — Taibu Community Health Centre, 2-Spirits, CMHA Toronto, Gerstein Crisis Centre
KIND: provider
CATCHMENT: City of Toronto (quadrant-based TCCS delivery)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named as TCCS delivery partners
AGES: 16+ (via TCCS)
COST: free
ROUTE: reached through 211 / TCCS dispatch
URLS: toronto.ca/.../toronto-community-crisis-service/ LOADED-OK
CONTACT: 211
CURRENCY_EVIDENCE: named on the live TCCS page, loaded 2026-08-18
FINDER_CONFIDENCE: HIGH that they are named partners
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Four named local delivery agents for an in-scope City program — settling fact is whether each warrants its own provider row or belongs as TCCS sub-detail; corrections.md silent.
SOURCE_SECTION: 05_news_sub_council.md §N1

### 60. TCCS — TTC station pilot (2026)
KIND: depth
CATCHMENT: TTC stations with high person-in-crisis volumes
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — expansion of the TCCS delivery footprint
AGES: 16+ (via TCCS)
COST: "$1,803.5" thousand new funding
ROUTE: crisis teams deployed at TTC stations
URLS: toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261138.pdf LOADED-OK
CONTACT: 211
CURRENCY_EVIDENCE: 2026 Social Development budget notes
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Enriches the TCCS row with a 2026 service-location expansion; corrections.md silent.
SOURCE_SECTION: 05_news_sub_council.md §N1

### 61. RespiteServices.com / SupportYourWay.ca — ceased 2025-04-01, Toronto has NO successor host
KIND: absence
CATCHMENT: was province-wide; Toronto region host role vacated
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — respite-worker matching registry for families of people with developmental disabilities
AGES: —
COST: —
ROUTE: dead — no central Toronto registry; the route is agency by agency
URLS: r.jina.ai/https://www.respiteservices.com/ LOADED-OK; r.jina.ai/https://respiteservices.com/index.html LOADED-OK; supportyourway.ca/Toronto/respiteservices and /aboutus/members HTTP 422; r.jina.ai/https://www.genevacentre.ca/ LOADED-OK — no mention of respiteservices at all
CONTACT: —
CURRENCY_EVIDENCE: notice effective 2025-04-01 — "effective April 1, 2025, this site no longer operational"; "The Geneva Centre in Toronto, which has hosted the site since its launch, has made the difficult decision to end their role as owner and host."
FINDER_CONFIDENCE: HIGH — primary source, still-live notice, two URLs
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: corrections.md ALREADY COVERS and RE-CLASSIFIES it — checked against data/, no row of ours routes to respiteservices.com, so it is a Toronto verified absence for the `respite_provider` cell plus a routing fact, not a four-area correction; it also notes Surrey Place's current DSO referral list still sends families there.
SOURCE_SECTION: 05_news_sub_agency.md §A1

### 62. Surviving regional respite host agencies (cross-area register)
KIND: correction
CATCHMENT: Algoma, Chatham Kent, Frontenac-Lenox-Addington, Halton, Muskoka/Parry Sound & Nipissing, Ottawa, Peel, Perth, Hamilton, Simcoe, York, Durham, Sudbury & Manitoulin, Thunder Bay, Kenora, Windsor-Essex
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — host-agency register for respite matching
AGES: —
COST: —
ROUTE: Halton = Central West Specialized Developmental Services (CWSDS) · Peel = Child Development Resource Connection Peel · York = Your Support Services Network · Simcoe = Empower Simcoe + Catulpa · Hamilton = Rygiel Supports for Community Living · Ottawa = Service Coordination Support · Durham = Durham Family Resources · Algoma = THRIVE CDC · Chatham Kent = CL Wallaceburg · Frontenac-L&A = CL Kingston & District · Muskoka/Parry Sound & Nipissing = CL North Bay / CL South Muskoka · Perth = Family Service Perth-Huron · Sudbury & Manitoulin = Children's Community Network · Thunder Bay = Wesway · Kenora = Wesway Rainy River · Windsor-Essex = Family Respite Services Windsor-Essex
URLS: r.jina.ai/https://www.respiteservices.com/ LOADED-OK (static surviving-host list)
CONTACT: —
CURRENCY_EVIDENCE: list served on the retired site as of 2026-08-18
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: partial (Halton/Peel/York/Simcoe/Hamilton are launch-set areas)
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Out of the Toronto build's geography — but corrections.md CONFIRMS the cross-area relevance and flags one real error to fix: our note on `loc_rygiel_supports` says respiteservices.com was "formerly Rygiel-hosted" when the province-wide host was Geneva Centre.
SOURCE_SECTION: 05_news_sub_agency.md §A1

### 63. Griffin Community Support Network → Lumenus Community Support Network (LCSN)
KIND: correction
CATCHMENT: Toronto Region
DISABILITY_HOOK: "Griffin Community Support Network (GCSN) is now called Lumenus Community Support Network (LCSN)."
AGES: 16+
COST: free
ROUTE: self-referral, or DSO Toronto Region 1-855-372-3858; direct 416-222-3563 (9am–6pm weekdays); after-hours 416-929-9897
URLS: r.jina.ai/https://www.lumenus.ca/programs-services/lcsn/ LOADED-OK; r.jina.ai/https://www.lumenus.ca/programs-services/ LOADED-OK ("LCSN (formerly GCSN)"); lumenus.ca/programs-services/griffin-community-support-network/ 404 — the 404 is itself the rename evidence; lumenus.ca/programs-and-services/lcsn-formally-known-as-gcsn/ returns 200 (corrections.md curl)
CONTACT: 416-222-3563 · after-hours 416-929-9897 · DSO 1-855-372-3858
CURRENCY_EVIDENCE: rename asserted on the operator's own page with NO date stated
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (loc_lumenus_griffin)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: corrections.md PARTLY REFUTES the finder's URL claim (our stored URL already returns 200 and the finder's URL 301s to it) but CONFIRMS the substantive improvement — rename the row to LCSN and keep "Griffin"/"GCSN" as everyday names.
SOURCE_SECTION: 05_news_sub_agency.md §A2

### 64. Lumenus Community Support Network (LCSN) — program facts
KIND: depth
CATCHMENT: Toronto Region
DISABILITY_HOOK: "adults with developmental disabilities incl. dual diagnosis (DD + mental health and/or behavioural), plus their families"
AGES: 16+
COST: free
ROUTE: self-referral accepted; services = specialized assessments, crisis response, consultation and treatment, short-term case management, day programming, residential safe beds, temporary supports for family emergencies, urgent response for at-risk situations or homelessness
URLS: r.jina.ai/https://www.lumenus.ca/programs-services/lcsn/ LOADED-OK
CONTACT: 416-222-3563 · after-hours 416-929-9897
CURRENCY_EVIDENCE: live page loaded 2026-08-18
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: partial
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The safe-beds and after-hours crisis line are operational details the finder says are worth confirming we carry; corrections.md is silent on program content.
SOURCE_SECTION: 05_news_sub_agency.md §A2

### 65. Community Living Toronto — Lawson site (1710–1712 Ellesmere Road, Scarborough) VACATED
KIND: correction
CATCHMENT: Scarborough / Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — address change on a carried provider
AGES: —
COST: —
ROUTE: "Lawson was vacated in October 2025."; "A relocation plan for existing programmes and services was developed and communicated in 2025." — destination addresses NOT published
URLS: r.jina.ai/https://cltoronto.ca/programs-and-services/lawson-redevelopment/ LOADED-OK; r.jina.ai/https://cltoronto.ca/lawson/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: CLTO's own page, explicit date October 2025
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (Community Living Toronto)
SUGGESTED_DISPOSITION: PHONE
RATIONALE: If we carry any CLTO program at 1710–1712 Ellesmere Rd that address is dead; the receiving locations were communicated to families, not posted, so only a call settles it; corrections.md is SILENT on the Lawson vacancy.
SOURCE_SECTION: 05_news_sub_agency.md §A3

### 66. CLTO Lawson redevelopment — ~50–60 inclusive housing units, first occupancy 2030
KIND: depth
CATCHMENT: Scarborough / Toronto
DISABILITY_HOOK: "~50–60 units (20%) reserved for people with intellectual disabilities"
AGES: —
COST: 280 rental units in CLTO's building; ~20,000 sq ft of CLTO program and office space
ROUTE: CLTO + Tridel partnership; 5 residential towers, 28–55 storeys, 2,200+ total units
URLS: r.jina.ai/https://cltoronto.ca/programs-and-services/lawson-redevelopment/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: partnership announced 2023 → vacated Oct 2025 → City Council decision Spring 2026 → construction 2028 → first occupancy 2030
FINDER_CONFIDENCE: HIGH; finder explicitly says "a future row, not a current one"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Not available to any family before 2030 — a watch-item, not a shippable row; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §A3

### 67. Surrey Place — website relaunch with partial URL breakage
KIND: correction
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — URL/currency correction on a carried provider
AGES: —
COST: —
ROUTE: new structure /programs, /programs/inquire, /register, /resources, /publications-statistics, /wellness-services; individual /services/<slug>/ pages DO still resolve
URLS: 404s observed — /news-stories/, /news-and-stories/, /news, /annual-report24-25, /services/ index, /surrey-place-to-lead-speech-language-hearing-and-vision-programs-in-the-toronto-region/, /surrey-place-launches-ontarios-first-harm-reduction-program-.../, /innovative-community-based-program-expands-.../, /strike-information; LOADED-OK — /services/safer-steps-my-way/, /services/dso-toronto-region/; retired staging host splacedev.wpenginepowered.com still serves old article bodies but MUST NOT be stored as a source URL
CONTACT: —
CURRENCY_EVIDENCE: 404 body text — "We recently launched an updated Surrey Place website, so some older saved links now have a new location."
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (Surrey Place)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Partial breakage means a one-URL spot-check falsely clears the org — every stored Surrey Place URL needs re-verification; corrections.md is SILENT on the relaunch (it covers Surrey Place only as a strike refresh-trigger).
SOURCE_SECTION: 05_news_sub_agency.md §A4

### 68. Community Living Toronto — website relaunched July 2026, partial URL breakage
KIND: correction
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — URL/currency correction on a carried provider
AGES: —
COST: —
ROUTE: new structure /programs-and-services/<slug>/
URLS: 404s — /category/news-releases/ (use /news-and-events/media/), /supports-and-services/, /respite/, /research-and-evaluation/, /myjobmatch/; LOADED-OK — /programs-and-services/cps-and-respite/, /supported-living/, /employment-services/, /lawson-redevelopment/, /news-and-events/stories/
CONTACT: —
CURRENCY_EVIDENCE: "Community Living Toronto Launches New Website", 2026-07-21
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (Community Living Toronto)
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Same partial-breakage trap as Surrey Place; corrections.md is SILENT on the CLTO relaunch.
SOURCE_SECTION: 05_news_sub_agency.md §A5

### 69. cpsandrespite.ca — CLTO community participation and respite moved to its own domain
KIND: correction
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — intake-route indirection for a carried provider's respite service
AGES: —
COST: —
ROUTE: registration via MyCommunityHub
URLS: cpsandrespite.ca/ LOADED-OK; cltoronto.ca/respite/ 404; cltoronto.ca/programs-and-services/cps-and-respite/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: fetched 2026-08-18
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: partial
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Directly relevant to the Toronto `respite_provider` gap left by the respiteservices.com shutdown; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §A5

### 70. MyJobMatch (Community Living Toronto employment program) — NOT terminated
KIND: correction
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — CLTO employment program for people with intellectual disabilities
AGES: —
COST: —
ROUTE: operating at myjobmatch.ca
URLS: cltoronto.ca/myjobmatch/ 404; cltoronto.ca/programs-and-services/employment-services/ LOADED-OK confirming it operates; myjobmatch.ca
CONTACT: CLTO Employment Services 416-750-0666
CURRENCY_EVIDENCE: 2026 employment-services page; the stories page references a "final evaluation of the MyJobMatch employment program" which reads like a terminated pilot but is not
FINDER_CONFIDENCE: HIGH — finder flags it as a near-miss fabricated correction it deliberately did not record
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Recorded as an anti-finding: a 404 after a site relaunch means "URL moved" until proven otherwise, not "program ended"; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §A5

### 71. Toronto community legal clinics — NO mergers, closures or renames in the 2024-08→2026-08 window
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — negative result on the six carried clinic rows
AGES: —
COST: —
ROUTE: all six carried clinics present in the March 2026 CLEO directory — Neighbourhood Legal Services (163 Queen St E #101, M5A 1S1) · West Toronto CLS (1032 Bloor St W, M6H 1M2) · Scarborough CLS (695 Markham Rd #9, M1H 2A5) · Willowdale CLS (245 Fairview Mall Dr #106, M2J 4T1) · Rexdale CLC (21 Panorama Ct #24, M9V 4E3) · West Scarborough CLS (2425 Eglinton Ave E #201, M1K 5G8)
URLS: r.jina.ai/https://www.cleo.on.ca/wp-content/uploads/ontario.pdf LOADED-OK (March 2026 edition); r.jina.ai/https://aclco.org/news/ LOADED-OK; aclco.org/find-a-clinic/ 404; nlstoronto.org LOADED-OK (thin); willowdalecls.ca and willowdalecls.org both 422
CONTACT: —
CURRENCY_EVIDENCE: CLEO directory edition March 2026; ACLCO news 2024→2026 carries no merger/closure item; Rexdale award nomination 2025-11-07 and Willowdale 2024-11-08 incidentally confirm operation
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (all six)
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: The LAO-merger hypothesis in the brief does NOT hold for this window — the Toronto clinic mergers on record (Don Valley = East Toronto + Flemingdon, 2019-04-12; the 2014 GTA Legal Clinics Transformation Project that did not proceed) are older than the window; corrections.md is SILENT on clinics.
SOURCE_SECTION: 05_news_sub_agency.md §A6

### 72. Kensington-Bellwoods Community Legal Services
KIND: provider
CATCHMENT: Toronto (Kensington / Bellwoods catchment)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — community legal clinic; disability relevance is the ODSP-appeals function common to clinics
AGES: —
COST: free (clinic model)
ROUTE: —
URLS: r.jina.ai/https://www.cleo.on.ca/wp-content/uploads/ontario.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: listed in the CLEO directory, March 2026 edition
FINDER_CONFIDENCE: HIGH that it exists and operates; finder explicitly names it as one of "two to check against our rows"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Itself a pre-window merger (Kensington-Bathurst + Bellwoods) so an old name in our data would be wrong — settling fact is whether it does ODSP/disability casework; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §A6

### 73. Unison Health and Community Services — legal clinic hosted inside a community health centre
KIND: provider
CATCHMENT: Toronto — 1651 Keele St
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a legal clinic delivered inside a CHC
AGES: —
COST: free (clinic model)
ROUTE: —
URLS: r.jina.ai/https://www.cleo.on.ca/wp-content/uploads/ontario.pdf LOADED-OK
CONTACT: 1651 Keele St
CURRENCY_EVIDENCE: listed in the CLEO directory, March 2026 edition
FINDER_CONFIDENCE: HIGH; finder flags it as "easy to miss if we only look for entities with 'legal' in the name"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A structurally invisible clinic that a name-based sweep would never find — settling fact is whether it does ODSP/disability casework; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §A6

### 74. Don Valley Community Legal Services
KIND: provider
CATCHMENT: Toronto (East Toronto + Flemingdon catchments)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — community legal clinic
AGES: —
COST: free (clinic model)
ROUTE: —
URLS: r.jina.ai/https://www.cleo.on.ca/wp-content/uploads/ontario.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: CLEO directory March 2026; formed by amalgamation of East Toronto CLS + Flemingdon CLS on 2019-04-12
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: The finder warns that if our data reflects the pre-2019 clinic map it is wrong — settling fact is which clinic names we carry; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §A6

### 75. Downsview Community Legal Services
KIND: provider
CATCHMENT: Toronto (Downsview catchment)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — community legal clinic
AGES: —
COST: free (clinic model)
ROUTE: —
URLS: r.jina.ai/https://www.cleo.on.ca/wp-content/uploads/ontario.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: CLEO directory March 2026
FINDER_CONFIDENCE: HIGH it exists
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Named in the finder's full Toronto clinic list as a completeness check against our six rows; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §A6

### 76. Jane Finch Community Legal Services
KIND: provider
CATCHMENT: Toronto (Jane-Finch catchment)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — community legal clinic
AGES: —
COST: free (clinic model)
ROUTE: —
URLS: r.jina.ai/https://www.cleo.on.ca/wp-content/uploads/ontario.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: CLEO directory March 2026
FINDER_CONFIDENCE: HIGH it exists
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Completeness-check candidate against our six carried clinics; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §A6

### 77. Parkdale Community Legal Services
KIND: provider
CATCHMENT: Toronto (Parkdale catchment)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — community legal clinic
AGES: —
COST: free (clinic model)
ROUTE: —
URLS: r.jina.ai/https://www.cleo.on.ca/wp-content/uploads/ontario.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: CLEO directory March 2026
FINDER_CONFIDENCE: HIGH it exists
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Completeness-check candidate; Parkdale CLS is a well-known ODSP-appeals clinic but no disability prose was captured by this finder; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §A6

### 78. South Etobicoke Community Legal Services
KIND: provider
CATCHMENT: Toronto (South Etobicoke catchment)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — community legal clinic
AGES: —
COST: free (clinic model)
ROUTE: —
URLS: r.jina.ai/https://www.cleo.on.ca/wp-content/uploads/ontario.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: CLEO directory March 2026
FINDER_CONFIDENCE: HIGH it exists
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Completeness-check candidate against our six carried clinics; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §A6

### 79. Downtown Legal Services (University of Toronto student clinic)
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — student legal clinic
AGES: —
COST: free (clinic model)
ROUTE: —
URLS: r.jina.ai/https://www.cleo.on.ca/wp-content/uploads/ontario.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: CLEO directory March 2026
FINDER_CONFIDENCE: HIGH it exists
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Student clinic with no catchment gate and no disability prose — settling fact is whether it takes ODSP/disability matters; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §A6

### 80. CLASP (York University student legal clinic)
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — student legal clinic
AGES: —
COST: free (clinic model)
ROUTE: —
URLS: r.jina.ai/https://www.cleo.on.ca/wp-content/uploads/ontario.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: CLEO directory March 2026
FINDER_CONFIDENCE: HIGH it exists
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Same as Downtown Legal Services — settling fact is disability/ODSP casework; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §A6

### 81. Services d'aide juridique du CFTS (francophone legal clinic)
KIND: provider
CATCHMENT: Toronto — francophone
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — francophone community legal clinic
AGES: —
COST: free (clinic model)
ROUTE: —
URLS: r.jina.ai/https://www.cleo.on.ca/wp-content/uploads/ontario.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: CLEO directory March 2026
FINDER_CONFIDENCE: HIGH it exists
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Language-specific access route not covered by our six rows; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §A6

### 82. Community Legal Clinic of York Region (Richmond Hill)
KIND: provider
CATCHMENT: York Region — Richmond Hill
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — community legal clinic
AGES: —
COST: free (clinic model)
ROUTE: —
URLS: r.jina.ai/https://www.cleo.on.ca/wp-content/uploads/ontario.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: CLEO directory March 2026
FINDER_CONFIDENCE: HIGH it exists
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Catchment is York Region, not Toronto — outside this build's geography; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §A6

### 83. Safer Steps My Way: Community Outreach for Drug and Alcohol Use (Surrey Place)
KIND: program
CATCHMENT: Toronto and Kenora–Rainy River
DISABILITY_HOOK: "Adults with intellectual or developmental disabilities who use substances deserve support that respects their dignity, autonomy, and right to be safe"; eligibility = confirmed OR suspected intellectual/developmental disability, plus current drug and/or alcohol use
AGES: 18+
COST: free at point of use; funder Health Canada; four-year initiative
ROUTE: referral by self, family, agency or provider — no gatekeeper; online inquiry form or 1-855-DS ADULT (372-3858); mobile/community-based team of intensive case managers with lived experience, registered behaviour analysts, harm reduction counsellors, social workers, wellness counsellors
URLS: newswire.ca/news-releases/surrey-place-launches-ontario-s-first-harm-reduction-program-for-adults-with-intellectual-or-developmental-disabilities-856627294.html LOADED-OK (2026-01-26); r.jina.ai/https://www.cbc.ca/news/canada/toronto/harm-reduction-people-with-disabilities-9.7131651 LOADED-OK (2026-03-22); r.jina.ai/https://www.surreyplace.ca/services/safer-steps-my-way/ LOADED-OK
CONTACT: 1-855-372-3858
CURRENCY_EVIDENCE: launched January 2026; newswire 2026-01-26; CBC 2026-03-22; live service page
FINDER_CONFIDENCE: HIGH — three independent sources
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Free, self-referral, Toronto, explicit IDD eligibility prose, and it sits on the seam between two systems that each turn these clients away; corrections.md mentions it only in passing as one of the five Surrey Place front doors affected by the strike — it is SILENT on shipping it as a row.
SOURCE_SECTION: 05_news_sub_agency.md §B1

### 84. Surrey Place — Mobile Family Support & Behaviour Stabilization Program (MBTT), four-agency expansion
KIND: program
CATCHMENT: Toronto — families involved with child welfare
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — reported as in-home behavioural and family support for children/youth with IDD, ASD and other complex needs whose families are involved with child welfare
AGES: children/youth
COST: —
ROUTE: reportedly expanded from Children's Aid Society of Toronto (CAST) to include Catholic Children's Aid Society of Toronto, Jewish Child and Family Service of Toronto, and Native Child and Family Services of Toronto — all four Toronto child-welfare agencies; delivered via the Mobile Behaviour Treatment Team
URLS: r.jina.ai/https://www.surreyplace.ca/innovative-community-based-program-expands-.../ 404; r.jina.ai/https://splacedev.wpenginepowered.com/innovative-community-based-program-expands-.../ 404
CONTACT: —
CURRENCY_EVIDENCE: reported date 2026-01-20; partial corroboration from the 2024/25 annual report crediting expanded delivery through "mobile teams"
FINDER_CONFIDENCE: MEDIUM — primary article unreachable at both known hosts; relying on a search-result summary
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Finder explicitly says the four-agency list is unconfirmed and it must be re-verified before it becomes a row; corrections.md is SILENT on it.
SOURCE_SECTION: 05_news_sub_agency.md §B2

### 85. Family Service Toronto — "Pathways to Counselling – Youth"
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: "counselling for youth with autism, ages 12–17"; created "in response to the need for accessible, specialized, and developmentally appropriate mental health services… to help address gaps in counselling support for youth with autism"
AGES: 12–17
COST: not stated on the announcement; FST is an Ontario Autism Program (OAP)-eligible service provider so OAP funds can be applied
ROUTE: delivered by a registered psychotherapist or social worker; assessment + up to 12 sessions
URLS: r.jina.ai/https://familyservicetoronto.org/fst-launches-youth-program/ LOADED-OK (2026-06-30); r.jina.ai/https://familyservicetoronto.org/news/ LOADED-OK (index corroborates)
CONTACT: —
CURRENCY_EVIDENCE: operator's own news post dated 2026-06-30
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Named, OAP-fundable psychotherapy for autistic teens — a recognised gap since most OAP spend goes to ABA; cost/subsidy should be resolved from the program page before shipping; corrections.md is SILENT on it.
SOURCE_SECTION: 05_news_sub_agency.md §B3

### 86. Surrey Place — Community Pantry
KIND: program
CATCHMENT: Toronto (Surrey Place clients, caregivers and staff)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — food security attached to a disability agency; served "clients, caregivers, and staff"
AGES: —
COST: free
ROUTE: —
URLS: r.jina.ai/https://www.surreyplace.ca/annual-report-2024-25 LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: launched November 2024; "provided essential support to over 190 visitors"; monthly visits rising from 8 in January to over 60 in April 2025
FINDER_CONFIDENCE: HIGH; finder calls it "a real but small support"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Real and dated but restricted to an existing agency's client base — better as a Surrey Place row detail than a standalone program; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §B4

### 87. Surrey Place — respite services now available in Etobicoke
KIND: depth
CATCHMENT: Etobicoke (Toronto)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — homepage "new" flag, no eligibility prose captured
AGES: Respite Care listed at ages 3–12 in the fee schedule
COST: Respite Care (3–12, 1 wk) $98+
ROUTE: —
URLS: r.jina.ai/https://www.surreyplace.ca/ LOADED-OK; surreyplace.ca/programs LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: homepage "new" flags loaded 2026-08-18; "Full Day ABA therapy available", "Fall Services now booking", ABA summer camps booking for 2026
FINDER_CONFIDENCE: finder says the Etobicoke respite line is "a new service location worth confirming"
ALREADY_CARRIED: partial
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Directly relevant to the Toronto `respite_provider` gap — settling fact is the Etobicoke location's address and intake; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §B4

### 88. Surrey Place — "Discover Your ABA Journey"
KIND: program
CATCHMENT: Toronto (Online, North York, Downtown Toronto, Scarborough, Etobicoke, GTA, Northern Ontario)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — ABA orientation product, autism-facing by context
AGES: 2–18
COST: $50+, 1 week
ROUTE: private pay; the on-ramp to services priced at $3,960+
URLS: r.jina.ai/https://www.surreyplace.ca/programs LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: live programs page loaded 2026-08-18
FINDER_CONFIDENCE: HIGH on the listing
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A cheap intake product from a carried provider — useful as pricing detail rather than a benefit row; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §B4

### 89. Surrey Place — published private-pay fee schedule
KIND: depth
CATCHMENT: Online, North York, Downtown Toronto, Scarborough, Etobicoke, GTA, Northern Ontario
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — fee schedule for autism/IDD social and skills programs
AGES: 2–18 across programs
COST: Conversation Starters / Conversation Builders / Social Time / PEERS / Coding & Robotics (6–18, 12 wks) $3,960+; Children's Friendship Training (9–13) $3,960+; Working Together (10–18) $4,290+; City Explorers (10–13, 1 wk) $4,200+; Respite Care (3–12, 1 wk) $98+; Discover Your ABA Journey (2–18, 1 wk) $50+
ROUTE: private pay; OAP funds may apply
URLS: r.jina.ai/https://www.surreyplace.ca/programs LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: live programs page loaded 2026-08-18
FINDER_CONFIDENCE: HIGH; finder notes private-pay pricing "is rarely written down anywhere"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Exactly the operational cost layer a family finds out too late; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §B4

### 90. Reena — Frankfort Family Reena Residence (Toronto)
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "intentional community" residence for people with developmental disabilities
AGES: —
COST: —
ROUTE: marked "[coming soon]" on Reena's residential-programs page
URLS: r.jina.ai/https://reena.org/reena-welcomes-ontarios-investment-in-developmental-services/ LOADED-OK (2026-03-26); r.jina.ai/https://reena.org/programs-housing/residential-programs/ LOADED-OK (503 then OK)
CONTACT: —
CURRENCY_EVIDENCE: March 2026 release points to 2026 openings; not yet open at sweep date
FINDER_CONFIDENCE: MEDIUM — press release confirms the opening; capacity figure ambiguous
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Finder warns "Do not ship 168 as the capacity of the Toronto residence" — the 168 figure covers both Frankfort and Tansley and is stated loosely; settling fact is whether Frankfort has opened; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §B5

### 91. Reena — Tansley home for complex care
KIND: provider
CATCHMENT: not stated (not named on Reena's residential-programs page)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — complex-care home for people with developmental disabilities
AGES: —
COST: —
ROUTE: 2026 opening cited in the March 2026 release
URLS: r.jina.ai/https://reena.org/reena-welcomes-ontarios-investment-in-developmental-services/ LOADED-OK (2026-03-26)
CONTACT: —
CURRENCY_EVIDENCE: 2026 Provincial Budget 3% increase for developmental services agencies cited in the same release
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Location unstated and the home is not on Reena's own residential page — settling fact is whether Tansley is in Toronto at all; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §B5

### 92. Reena — existing residential stock and Thornhill Community Health Centre investment
KIND: depth
CATCHMENT: Vaughan / York Region (Sandy Keshen Reena Residence, Lou Fruitman Reena Residence, Thornhill CHC); 32 group homes and 140 SIL units across the GTA
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — residential stock for people with developmental disabilities
AGES: —
COST: $1.9M provincial investment toward a Thornhill Community Health Centre
ROUTE: —
URLS: r.jina.ai/https://reena.org/programs-housing/residential-programs/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: 2026 pages
FINDER_CONFIDENCE: HIGH on the stock counts
ALREADY_CARRIED: yes (Reena is a carried org)
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Thornhill is York Region, outside V1 Toronto scope per the finder; the group-home/SIL counts are depth on a carried org; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §B5 + §(c)

### 93. SAAAC Autism Centre
KIND: provider
CATCHMENT: Scarborough (Toronto)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — autism centre; runs SAAAC CARES (caregiver support) and a social enterprise, Goodness Gift
AGES: —
COST: —
ROUTE: one of seven OAP caregiver-mediated providers in Toronto; TASN member
URLS: saaac.org LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: operating since 2008; active blog July 2026; Walk-A-Thon August 2026; corrections.md adds news to 2026-08-06
FINDER_CONFIDENCE: finder calls it "likely a real coverage gap"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A long-operating Toronto autism provider absent from the inventory's 24 orgs; corrections.md CORROBORATES it independently (freshest of the ten orgs a 211 sub-agent checked) and separately attributes the $120/day Living'N'Learning adult-day fee to SAAAC.
SOURCE_SECTION: 05_news_sub_agency.md §B6

### 94. Strides Toronto
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — TASN member; runs What's Up Walk-In and Intensive Child and Family Services
AGES: children/youth
COST: —
ROUTE: —
URLS: — (named only; not fetched)
CONTACT: —
CURRENCY_EVIDENCE: named as a TASN member (TASN formed 2021-06-25)
FINDER_CONFIDENCE: LOW-MEDIUM — surfaced incidentally, "none verified as new"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Named TASN member absent from the inventory — settling fact is whether its services carry disability eligibility prose; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §B6

### 95. Brighton Launch
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — described as a Toronto day program for adults with intellectual disabilities
AGES: adults
COST: —
ROUTE: —
URLS: brightonlaunch.ca — NOT CHECKED (search budget exhausted)
CONTACT: —
CURRENCY_EVIDENCE: none captured
FINDER_CONFIDENCE: LOW — "Not checked; search budget gone"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = one page load of brightonlaunch.ca for eligibility, catchment and cost; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §B6

### 96. Kohai LIFE (Kohai Educational Centre)
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — described as an adult program attached to the long-standing Kohai Educational Centre
AGES: adults
COST: —
ROUTE: —
URLS: kohai.ca — NOT CHECKED
CONTACT: —
CURRENCY_EVIDENCE: none captured
FINDER_CONFIDENCE: LOW — "Not checked"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = one page load of kohai.ca; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §B6

### 97. CLTO social enterprises — Sunrise Janitorial and The Social Brew Café
KIND: depth
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — employment pathways attached to a carried provider
AGES: —
COST: —
ROUTE: via Community Living Toronto employment services
URLS: cltoronto.ca/programs-and-services/employment-services/ LOADED-OK
CONTACT: 416-750-0666
CURRENCY_EVIDENCE: 2026 employment-services page
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: partial (CLTO carried)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Employment pathways belonging on the CLTO row rather than standalone rows; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §B6

### 98. Shadow Lake Centre (Community Living Toronto camp, Stouffville)
KIND: provider
CATCHMENT: Stouffville — serves Toronto families but sits outside Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — CLTO year-round camp
AGES: —
COST: —
ROUTE: via Community Living Toronto
URLS: — (named only)
CONTACT: —
CURRENCY_EVIDENCE: operating since 1965
FINDER_CONFIDENCE: MEDIUM
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Respite/camp row candidate for the `camp_subsidy` and `respite_provider` cells; settling fact is whether an out-of-Toronto site serving Toronto families counts under the catchment rule; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §B6

### 99. THE MIX (Community Living Toronto social/music nights)
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — CLTO social program; page is thin
AGES: not published
COST: not published
ROUTE: under cpsandrespite.ca
URLS: cpsandrespite.ca/the-mix/ LOADED-OK but thin — no address, no ages, no open date
CONTACT: —
CURRENCY_EVIDENCE: page live 2026-08-18, otherwise undated
FINDER_CONFIDENCE: LOW
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Too thin to ship — settling facts are address, ages and schedule; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §B6

### 100. Judy's Beach Café
KIND: provider
CATCHMENT: 2188 Queen St E, Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — employs 10 staff with intellectual and developmental disabilities
AGES: —
COST: —
ROUTE: run by two retired teachers, no disability-agency affiliation
URLS: beachmetro.com item LOADED-OK (2025-08-19)
CONTACT: —
CURRENCY_EVIDENCE: grand opening 2025-09-01; Beach Metro 2025-08-19
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Private fee-for-service business with no agency affiliation — excluded by the private-business rule; recorded so it is not re-chased; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §B6

### 101. Surrey Place — OPSEU strike since 2026-05-25 (LIVE at sweep date)
KIND: correction
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — labour disruption, explicitly NOT a row fact
AGES: —
COST: —
ROUTE: therapy services for children with developmental, auditory and visual disabilities PAUSED; published 6–8 week Urgent Response delay (per corrections.md)
URLS: r.jina.ai/https://www.surreyplace.ca/ LOADED-OK (site-wide banner); /programs LOADED-OK; /services/dso-toronto-region/ LOADED-OK; /strike-information 404 (linked from the banner but does not resolve); r.jina.ai/https://toronto.citynews.ca/2026/07/03/families-looking-for-answers-as-strike-continues-for-staff-at-surrey-place/ LOADED-OK; opseu.org/news/?s=Surrey+Place BLOCKED (bot-detection) — NEEDS BROWSER
CONTACT: —
CURRENCY_EVIDENCE: site banner "NOTICE: Surrey Place OPSEU members began strike action on May 25, 2026."; CityNews 2026-07-03 — "Most families they support have experienced significant changes to their services"; strike ongoing six weeks at that date; ~4,000 public sector workers on strike; OPSEU cites Bill 124 wage caps
FINDER_CONFIDENCE: HIGH on the facts; explicit "do NOT edit rows"
ALREADY_CARRIED: yes (Surrey Place)
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: corrections.md ALREADY COVERS as a REFRESH TRIGGER, not a row edit (dossier §7c-bis), noting the reach — one dispute degrades SmartStart Hub, DSO Toronto Region, three lead-agency designations, OAP core clinical services and Safer Steps My Way at once; E2 re-checks it.
SOURCE_SECTION: 05_news_sub_agency.md §D1

### 102. CUPE Local 79 strike threat, February–March 2025 — AVERTED
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — labour disruption that did not occur
AGES: —
COST: —
ROUTE: services that would have stopped: all City early learning and child care centres, all recreation programming including March Break camps, public health, employment & social services, shelters, 311, long-term care
URLS: toronto.ca/news/city-of-toronto-begins-to-outline-labour-disruption-service-impacts... (2025-02-28); cupelocal79.org posts 2025-02-21, CityNews 2025-02-28, CTV 2025-03-01, chrismoise.ca 2025-03-03 — all via search snippets, none loaded directly
CONTACT: —
CURRENCY_EVIDENCE: strike mandate >90%; City service-impact notices 2025-02-28; tentative 4-year agreement reached 2025-03-08; no strike occurred
FINDER_CONFIDENCE: MEDIUM — snippets only
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: An averted disruption is not a persistent state change — recorded so a future sweep does not mistake the coverage for an actual strike; corrections.md silent.
SOURCE_SECTION: 05_news_sub_council.md §(e)

### 103. DSO province-wide service interruption, 2025-01-16 to 2025-01-21
KIND: correction
CATCHMENT: all DSO offices in Ontario
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — planned technical interruption, long resolved
AGES: —
COST: —
ROUTE: "The DSOs will be very limited in the service they can provide during this upgrade period." Cause: MCCSS provincial database upgrade
URLS: r.jina.ai/https://splacedev.wpenginepowered.com/dso-service-interruption/ LOADED-OK (2025-01-16)
CONTACT: —
CURRENCY_EVIDENCE: dated 2025-01-16
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Resolved technical interruption, not a strike and not a row fact — recorded only so a future sweep does not misread it; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §D2

### 104. Pegasus Community Project — "Polaris" program
KIND: program
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — reported as a program for aging adults with developmental disabilities
AGES: aging adults
COST: —
ROUTE: —
URLS: beachmetro.com article 2025-08-21 LOADED-OK — does NOT mention Polaris; Pegasus's own services page does not list it
CONTACT: —
CURRENCY_EVIDENCE: appeared in ONE search-engine summary only; no primary source
FINDER_CONFIDENCE: UNVERIFIED — finder explicitly says "do not create a row"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Finder deliberately did not report it as a finding; the settling fact is a Pegasus page or phone call naming Polaris; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §(e) Claims I could NOT substantiate

### 105. Family Service Toronto — Yelp "CLOSED" flag on 355 Church St
KIND: correction
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — third-party directory error against a carried provider
AGES: —
COST: —
ROUTE: FST confirmed operating at 355 Church St plus partner sites
URLS: familyservicetoronto.org/news/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: contradicted by FST's own May–July 2026 posts and service volumes
FINDER_CONFIDENCE: HIGH — "Yelp is wrong; FST is operating"
ALREADY_CARRIED: yes (Family Service Toronto)
SUGGESTED_DISPOSITION: ALREADY-SHIPPED
RATIONALE: A refuted closure claim recorded so nobody acts on the Yelp flag; corrections.md is SILENT on it.
SOURCE_SECTION: 05_news_sub_agency.md §(e)

### 106. Front or Side Door Garbage Collection Program (311 KB)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — listed by the City under "City Services for People with Disabilities", so it almost certainly carries a disability/medical eligibility test, but the article could not be rendered
AGES: —
COST: —
ROUTE: —
URLS: toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cvfgCAA&searchTerm=side%20door — JS-only, NEEDS BROWSER; DuckDuckGo site: search for it returned ZERO RESULTS
CONTACT: 311
CURRENCY_EVIDENCE: named on the City's disability-services index (LOADED-OK, no date stamp)
FINDER_CONFIDENCE: unresolved candidate
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settling fact = one browser render of the 311 KB article to capture the eligibility test; corrections.md is SILENT on it.
SOURCE_SECTION: 05_news_hunt.md JS-ONLY #2 + 05_news_sub_council.md §(d) item 6

### 107. Private Property Maintenance for Seniors or Disabled Persons (311 KB)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — title names "Seniors or Disabled Persons"; article body unrendered
AGES: seniors OR disabled persons
COST: —
ROUTE: —
URLS: toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001UtYzCAK — JS-only, NEEDS BROWSER
CONTACT: 311
CURRENCY_EVIDENCE: none — unrendered
FINDER_CONFIDENCE: unresolved candidate; finder suspects it is "the successor/remnant of the old snow-clearing assistance route"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Potentially qualifies the `snow_or_yard_assistance` verified absence — settling fact is a browser render; corrections.md is SILENT and its snow-clearing note ("do not add one from an older source") may be premature if this article is live.
SOURCE_SECTION: 05_news_hunt.md JS-ONLY #3

### 108. City of Toronto interactive benefit picker (financial-social-support-for-me/programs-benefits)
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — an enumeration surface, not a program
AGES: —
COST: —
ROUTE: —
URLS: toronto.ca/community-people/employment-social-support/financial-social-support-for-me/ and /programs-benefits/ LOADED-OK but content is JS-built; server HTML carries no program list — NEEDS BROWSER
CONTACT: —
CURRENCY_EVIDENCE: fetched 2026-08-18
FINDER_CONFIDENCE: both finders independently; sub_council calls a browser pass over it "the single highest-value follow-up from this modality"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A cheap independent enumeration of every City benefit that would close the breadth question for Toronto; corrections.md silent.
SOURCE_SECTION: 05_news_hunt.md FETCHED BUT LOW-YIELD + 05_news_sub_council.md NEEDS BROWSER

### 109. Vehicle-for-Hire Accessibility Fund Program
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — industry grant recognising higher operating costs of accessible vehicles
AGES: —
COST: in 2024 the City "disbursed over $1 million dollars to 175 wheelchair accessible taxicab owners and vehicle-for-hire drivers"; funded by a regulatory charge on industry members who do not provide accessible service
ROUTE: —
URLS: toronto.ca/wp-content/uploads/2025/08/96d0-MYAP-Status-Report-2024Final-August-21-2025.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: MYAP 2024 Status Report (2025-08-21)
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Operator subsidy, not a resident benefit — no family-facing route; corrections.md silent.
SOURCE_SECTION: 05_news.md §D2 + 05_news_sub_council.md §N6

### 110. Eviction Prevention in the Community (EPIC)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — page publishes NO disability-specific stream
AGES: —
COST: funding term 2025-04-01 to 2028-03-31
ROUTE: six City-funded agency programs — Agincourt Community Services Association, Albion Neighbourhood Services, Good Shepherd Ministries, Midaynta Community Services, The Neighbourhood Group, The Housing Help Centre
URLS: toronto.ca/services-payments/grants-incentives-rebates/housing-homelessness-grants/homelessness-prevention/ LOADED-OK (mod 2026-04-13)
CONTACT: —
CURRENCY_EVIDENCE: page date modified 2026-04-13
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic homelessness prevention with no disability hook — routing knowledge, not rows, per the disability-relevance inclusion rule; corrections.md silent.
SOURCE_SECTION: 05_news.md §D3

### 111. Emergency Energy Fund (EEF)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — low income, no disability hook published
AGES: —
COST: energy arrears / disconnection
ROUTE: —
URLS: toronto.ca/.../financial-support-for-homeowners/ LOADED-OK (mod 2026-03-23) lists it; guessed direct URL .../emergency-energy-fund/ 404
CONTACT: —
CURRENCY_EVIDENCE: listed on the financial-support-for-homeowners page dated 2026-03-23
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic low-income with no disability hook; corrections.md silent.
SOURCE_SECTION: 05_news.md §D4

### 112. FitnessTO
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — announcement contains no disability or support-person provision; discounts are age-based (60+, youth 13-18)
AGES: age-based discounts only
COST: —
ROUTE: —
URLS: mayoroliviachow.ca/news_release_city_of_toronto_announces_new_fitnessto_membership_program... LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: announced 2023-09-23 — outside the sweep window
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: No disability hook and outside the window; corrections.md silent.
SOURCE_SECTION: 05_news.md §D5

### 113. Billy Bishop Toronto City Airport Hidden Disabilities Sunflower Program
KIND: program
CATCHMENT: Billy Bishop Toronto City Airport
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — free lanyards/stickers, airport-operator courtesy scheme
AGES: —
COST: free
ROUTE: —
URLS: — (search result only)
CONTACT: —
CURRENCY_EVIDENCE: launched 2025-01-15
FINDER_CONFIDENCE: HIGH; the TTC has only "explored the feasibility of a new pilot, such as the Hidden Disabilities Sunflower Program" — no TTC launch found
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Airport-operator courtesy scheme, not a benefit program; recorded so it is not re-chased; corrections.md silent.
SOURCE_SECTION: 05_news.md §D6

### 114. Ontario Seniors Dental Care Program (Toronto delivery)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — age-gated at 65+
AGES: 65+
COST: —
ROUTE: 416-916-0204 / 1-833-207-4435
URLS: toronto.ca/.../dental-and-oral-health-services/ LOADED-OK (mod 2026-02-12)
CONTACT: 416-916-0204 / 1-833-207-4435
CURRENCY_EVIDENCE: page date modified 2026-02-12
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Seniors-only (65+), outside the V1 age bound; contacts recorded anyway; corrections.md silent.
SOURCE_SECTION: 05_news.md §D7

### 115. Toronto Adult Day Programs / Supportive Housing Program for Seniors
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — published under seniors services; finder explicitly did NOT disposition them (unlike Homemakers & Nurses, which publishes an explicit 18+ disability route)
AGES: presumed seniors; unverified
COST: —
ROUTE: —
URLS: — (not fetched)
CONTACT: —
CURRENCY_EVIDENCE: none captured
FINDER_CONFIDENCE: flagged for a future age-scope check
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Homemakers & Nurses proved that a seniors-URL City program can carry an 18+ disability route, so these two need the same check — settling fact is the published eligibility prose; corrections.md is SILENT, and note the separate $120/day adult-day-program contradiction it records for CALC vs SAAAC is about non-City programs.
SOURCE_SECTION: 05_news.md §D8

### 116. Toxic Taxi (free household hazardous waste pickup)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — no disability eligibility prose found; listed by the City under "Home-Related Support" on its disability-services index
AGES: —
COST: free
ROUTE: arranged via 311
URLS: toronto.ca/.../home-healthcare-waste/ LOADED-OK; toronto.ca/city-government/.../city-services-for-people-with-disabilities/ LOADED-OK
CONTACT: 311
CURRENCY_EVIDENCE: home-healthcare-waste page date modified 2024-04-22
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Universal service with no disability eligibility test; corrections.md silent.
SOURCE_SECTION: 05_news.md §D9

### 117. PATHS (Priority Access to Housing and Supports) / Coordinated Access
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "Coordinated Access is not a program in itself and members of the public cannot apply to it directly"; homelessness-prioritised, no disability hook in the stated prioritisation
AGES: —
COST: 2026 TSSS budget notes — "Allocating 25% of all new housing opportunities through the Priority Access to Housing with Supports program to Indigenous people"
ROUTE: not publicly applicable
URLS: toronto.ca/community-people/housing-shelter/building-affordable-homes/housing-initiatives/coordinated-access-to-housing-supports/ LOADED-OK (mod 2026-01-06)
CONTACT: —
CURRENCY_EVIDENCE: page date modified 2026-01-06
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Not applicable-to by the public and no disability hook — routing knowledge, not a row; corrections.md silent.
SOURCE_SECTION: 05_news_sub_council.md §N6

### 118. Emergency Family Shelter Support program
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — family shelter, no disability hook
AGES: —
COST: —
ROUTE: —
URLS: secure.toronto.ca council item 2025.EC25.9 (Council-authorised continuation per a 2025-11-28 report)
CONTACT: —
CURRENCY_EVIDENCE: 2025.EC25.9; report 2025-11-28
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic shelter program with no disability hook; corrections.md silent.
SOURCE_SECTION: 05_news_sub_council.md §N6

### 119. Toronto Community Crisis Service Training Centre
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — internal capacity, not a resident benefit
AGES: —
COST: —
ROUTE: —
URLS: secure.toronto.ca council item 2025.EC25.2 "Establishing a Toronto Community Crisis Service Training Centre to Strengthen Toronto's Fourth Emergency Service"
CONTACT: —
CURRENCY_EVIDENCE: council item 2025.EC25.2
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Internal training capacity with no family-facing route; corrections.md silent.
SOURCE_SECTION: 05_news_sub_council.md §N6

### 120. Universal Camp Nutrition Program / CampTO Nutrition Program
KIND: program
CATCHMENT: City of Toronto — up to 185 camp locations citywide
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — low-income equity measure with no disability hook
AGES: camp-age children
COST: —
ROUTE: expanded to all sites in 2026
URLS: toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261733.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: 2026 Parks & Recreation budget notes
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Generic low-income measure with no disability hook — the finder recorded it explicitly so it is not re-chased; corrections.md silent.
SOURCE_SECTION: 05_news.md §A9 + 05_news_sub_council.md §N6

### 121. L'Amoreaux Kidstown Water Park reopening with accessibility upgrades
KIND: depth
CATCHMENT: Scarborough (Toronto)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "featuring safety and accessibility upgrades"
AGES: —
COST: —
ROUTE: —
URLS: toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261733.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: 2026 Parks & Recreation budget notes
FINDER_CONFIDENCE: HIGH; finder judged it "generic"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: A capital accessibility upgrade to a facility, not a program or benefit; corrections.md silent.
SOURCE_SECTION: 05_news_sub_council.md §N6

### 122. City talent-management pilot for hiring candidates with autism
KIND: program
CATCHMENT: City of Toronto (City as employer)
DISABILITY_HOOK: "aimed at hiring and supporting successful candidates with autism"
AGES: —
COST: —
ROUTE: a DIAP action with no target date
URLS: toronto.ca/wp-content/uploads/2025/10/9665-Disability-Inclusion-Action-Plan2025-2029.pdf LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: DIAP 2025-2029, adopted July 2025
FINDER_CONFIDENCE: finder: "not yet a program"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: A City employment-practice commitment with no target date and no application route — not yet a program; corrections.md silent.
SOURCE_SECTION: 05_news_sub_council.md §N6

### 123. New Multi-Tenant Houses Renovation Program (2024)
KIND: program
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — eligible applicants are "eligible multi-tenant house operators ('Operators')" / property owners, not tenants
AGES: —
COST: $2M for 2024; fee waivers for up to 250 rooms (~$359,384)
ROUTE: effective with the Multi-Tenant Houses Framework on 2024-03-31
URLS: toronto.ca/legdocs/mmis/2024/ph/bgrd/backgroundfile-243077.pdf LOADED-OK via r.jina.ai (2024-02-13)
CONTACT: —
CURRENCY_EVIDENCE: Planning and Housing Committee report 2024-02-13
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Landlord-facing capital grant, not a resident benefit; it is the functional successor to the old Toronto Renovates rooming-house component ("Between 2013-2015, the Toronto Renovates program (Rooming House component) supported the renovation of several multi-tenant houses"); corrections.md silent.
SOURCE_SECTION: 05_news_sub_council.md §N5

### 124. Seaton House closure and refugee-response shelter program closures
KIND: correction
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — homelessness capacity, no disability hook
AGES: —
COST: closure of refugee-response shelter programs worth $33.058M
ROUTE: Seaton House closing for the George Street Redevelopment
URLS: toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261532.pdf LOADED-OK (2026 TSSS budget notes)
CONTACT: —
CURRENCY_EVIDENCE: 2026 TSSS budget notes
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Excluded by the finder per the no-disability-hook rule; corrections.md silent.
SOURCE_SECTION: 05_news_sub_council.md §A12

### 125. March of Dimes Canada Home & Vehicle Modification Program — the routing answer for Toronto home mods
KIND: depth
CATCHMENT: Ontario (including Toronto)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named by the City's own archived Toronto Renovates page as where to refer people
AGES: —
COST: —
ROUTE: what to tell a Toronto caregiver instead of Toronto Renovates, alongside Housing Help Centres, the Hardship Fund / TESS Medical Items route for devices, and Property Tax & Utility Relief
URLS: web.archive.org/web/20230614190621id_/... LOADED-OK (the archived City page making the referral)
CONTACT: —
CURRENCY_EVIDENCE: archived City page capture 2023-06-14
FINDER_CONFIDENCE: HIGH — the finder verified the referral chain
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The substitute route that makes the `home_accessibility_repair` absence answerable, plus the cross-jurisdiction asymmetry the finder flags — Halton and Hamilton still run Ontario Renovates and Toronto does not; corrections.md is SILENT on this routing.
SOURCE_SECTION: 05_news_sub_council.md §(d)

### 126. Housing Help Centres (Toronto)
KIND: provider
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the City's own financial-support-for-homeowners page now says support for low-income seniors and homeowners with disabilities is available "through Housing Help Centres"
AGES: —
COST: —
ROUTE: —
URLS: toronto.ca/.../financial-support-for-homeowners/ LOADED-OK (mod 2026-03-23)
CONTACT: —
CURRENCY_EVIDENCE: page date modified 2026-03-23
FINDER_CONFIDENCE: HIGH that the City points here
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: The City's stated substitute route for disabled homeowners — settling fact is which entities the Housing Help Centre network comprises in Toronto; corrections.md silent.
SOURCE_SECTION: 05_news_sub_council.md §(d) item 5

### 127. Toronto Accessibility Advisory Committee (TAAC) — accessibility and snow clearing letter
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — advocacy letter, no program
AGES: —
COST: —
ROUTE: —
URLS: toronto.ca/legdocs/mmis/2025/di/bgrd/backgroundfile-254931.pdf LOADED-OK (binary, extracted locally)
CONTACT: —
CURRENCY_EVIDENCE: TAAC letter dated 2025-04-25, from member Luke Anderson; TAAC's legdocs committee code is `di`, path toronto.ca/legdocs/mmis/YYYY/di/; TAAC meets 6×/year (secure.toronto.ca/pa/decisionBody/321.do)
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Advocacy correspondence, not a program — recorded for the reusable committee-code method note; corrections.md silent.
SOURCE_SECTION: 05_news_hunt.md LOADED-OK + 05_news_sub_council.md tooling notes

### 128. Surrey Place designated lead agency for Preschool Speech & Language, Infant Hearing and Blind-Low Vision (transferred from Toronto Public Health)
KIND: correction
CATCHMENT: Toronto Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — delivery-agent designation for three provincial early-intervention programs
AGES: infants and preschool children
COST: —
ROUTE: Toronto delivery agent is Surrey Place, not Toronto Public Health
URLS: splacedev.wpenginepowered.com/surrey-place-to-lead-speech-language-hearing-and-vision-programs-in-the-toronto-region/ LOADED-OK (staging host); live-host equivalent 404
CONTACT: —
CURRENCY_EVIDENCE: effective 2022-04-01 — pre-window, flagged by the finder as worth confirming our data reflects Surrey Place
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: partial (three provincial rows exist naming MCCSS and "regional lead agencies")
SUGGESTED_DISPOSITION: SHIP
RATIONALE: corrections.md ALREADY COVERS — no row is wrong today, but `loc_surrey_place` should carry the three designations and "any answer that routes a Toronto family to TPH for these is wrong".
SOURCE_SECTION: 05_news_sub_agency.md out-of-window items + §(c)

### 129. Surrey Place — lead agency for Blind-Low Vision in Southeastern Ontario (2025-10-29)
KIND: correction
CATCHMENT: Southeastern Ontario
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — lead-agency designation outside Toronto
AGES: —
COST: —
ROUTE: —
URLS: splacedev.wpenginepowered.com news pages LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: 2025-10-29 — real and in-window
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Geography is Southeastern Ontario, not Toronto — finder explicitly says "not Toronto"; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md out-of-window items

### 130. Toronto Autism Services Network (TASN)
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a network of seven autism-serving Toronto agencies
AGES: —
COST: —
ROUTE: members named — Geneva Centre for Autism, Holland Bloorview, Kerry's Place, Lumenus, SAAAC, Strides Toronto, Surrey Place
URLS: splacedev.wpenginepowered.com/toronto-autism-services-network.../ LOADED-OK (staging host)
CONTACT: —
CURRENCY_EVIDENCE: formed 2021-06-25 — pre-window
FINDER_CONFIDENCE: HIGH on membership
ALREADY_CARRIED: no (five of the seven members are carried; SAAAC and Strides are not)
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: The membership list doubles as a coverage checklist and is how SAAAC and Strides surfaced as gaps — settling fact is whether TASN itself is an intake route or only a coordinating body; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md out-of-window items

### 131. Lumenus Community Services — 2020 four-agency amalgamation (pre-window context)
KIND: correction
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — organisational history
AGES: —
COST: —
ROUTE: Adventure Place + Etobicoke Children's Centre + Griffin Centre + Skylark, April 2020
URLS: lumenus.ca/about-lumenus/ LOADED-OK
CONTACT: 1-833-LUMENUS; HQ 1124 Finch Ave West Unit 1, M3J 2E2
CURRENCY_EVIDENCE: amalgamation April 2020 — pre-window; 26 programs live as of 2026
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (Lumenus)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Legacy names families still use (Adventure Place, Etobicoke Children's Centre, Griffin Centre, Skylark) belong as everyday-name aliases; corrections.md addresses only the GCSN→LCSN rename.
SOURCE_SECTION: 05_news_sub_agency.md out-of-window items + §(c)

### 132. TTC Annual Public Forum on Accessible Transit
KIND: depth
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — public accessibility forum with captioning, ASL and attendant care provided
AGES: —
COST: free
ROUTE: Tue 2026-11-10, MaRS, 101 College St, hybrid
URLS: ttc.ca/wheel-trans/newsletter/Access---Summer-2026 LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: Access Summer 2026 newsletter
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A dated, accessible participation route worth carrying as a Wheel-Trans row detail; corrections.md silent.
SOURCE_SECTION: 05_news.md Part C

### 133. Community Living Toronto — supported-living program set
KIND: depth
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — supported living for adults with intellectual disabilities; access via DSO, "ideally at age 16"
AGES: LifeShare 18+; STEP UP for transition-age youth
COST: LIGHTS is self-funded (no DSO needed); TIFS is fee-for-service (1 yr)
ROUTE: Group Living · SIL (~6 hrs/wk) · LifeShare (host family, 18+) · STEP UP (with COTA Health, up to 3 yrs) · Specialized Resource Homes · LIGHTS · TIFS "Trying-It-On-For-Size"
URLS: cltoronto.ca/programs-and-services/supported-living/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: 2026 live page
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: partial (CLTO carried)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: LIGHTS (self-funded, no DSO gate) and TIFS (fee-for-service trial) are exactly the non-obvious routes families miss; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §(c)

### 134. COTA Health
KIND: provider
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — named as CLTO's STEP UP delivery partner
AGES: transition-age youth (via STEP UP)
COST: —
ROUTE: partner on CLTO STEP UP (up to 3 yrs)
URLS: cltoronto.ca/programs-and-services/supported-living/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: 2026 CLTO page; corrections.md records Cota as the weakest of ten orgs for freshness — "nothing newer than 2025, a COVID-era notice still up"
FINDER_CONFIDENCE: HIGH that it is a named partner
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: corrections.md CORROBORATES Cota's existence (it was one of the ten orgs a 211 sub-agent checked) but flags its site as stale — settling fact is its current disability service set.
SOURCE_SECTION: 05_news_sub_agency.md §(c)

### 135. Community Living Toronto — Employment Services (4 offices)
KIND: depth
CATCHMENT: Downtown/Annex, Scarborough, Etobicoke, North York
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — employment services for people with intellectual disabilities
AGES: —
COST: —
ROUTE: Mon–Fri 8:30–5:00, 416-750-0666; MyJobMatch operating
URLS: cltoronto.ca/programs-and-services/employment-services/ LOADED-OK
CONTACT: 416-750-0666
CURRENCY_EVIDENCE: 2026 live page; 353 volunteers in 2024-25; AMI "Our Community" feature 2025-10-25
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: partial
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Four named service locations and a phone number for a carried org; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §(c)

### 136. Geneva Centre for Autism — currency
KIND: depth
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — "Accepting New Clients!"; adult programs accept DSO Passport funding
AGES: —
COST: Passport-fundable
ROUTE: —
URLS: genevacentre.ca LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: Symposium Nov 12–13 2026; golf tournament 2026-09-16; Summer 2026 Resource Guide published
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (Geneva Centre for Autism)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Dated currency plus the Passport-funding route; note the finder's observation that Geneva Centre's own site makes NO mention of its exit from the respiteservices.com host role; corrections.md silent on Geneva Centre's own currency.
SOURCE_SECTION: 05_news_sub_agency.md §(c)

### 137. Family Service Toronto — currency and Passport volumes
KIND: depth
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — Passport program administration volumes
AGES: —
COST: —
ROUTE: 355 Church St plus partner sites
URLS: familyservicetoronto.org/news/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: 5,125 clients through core programs and 12,740 through Passport in 2025-2026 (2026-05-06); 2025-26 Annual Report + Audited Financial Statements released 2026-07-16; membership structure revised for ONCA compliance effective Sept 2024 (posted 2026-05-19)
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (Family Service Toronto)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Dated currency for the Toronto Passport agency, and the 12,740 figure sizes the route; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §(c)

### 138. Kerry's Place Autism Services — accreditation and CEO transition
KIND: depth
CATCHMENT: Toronto + York (per inventory)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — organisational currency
AGES: —
COST: —
ROUTE: —
URLS: kerrysplace.org/news/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: Qmentum Global Accreditation with Exemplary Standing 2024-12-20; Sue VanDeVelde-Coke retiring end of June 2026 (announced 2025-12-16), Normandie Wragg appointed President & CEO from July 2026 (2026-04-29)
FINDER_CONFIDENCE: HIGH; no closures or mergers found
ALREADY_CARRIED: yes (Kerry's Place)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Dated currency for a carried org; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §(c)

### 139. Kerry's Place "Building Belonging" inclusive-housing partnership (Brampton)
KIND: provider
CATCHMENT: Brampton — NOT Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — inclusive-housing partnership
AGES: —
COST: —
ROUTE: —
URLS: kerrysplace.org/news/ LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: 2025-07-08
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Brampton, not Toronto — outside this build's geography; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §(c)

### 140. Vita Community Living Services / Vita Mens Sana — currency
KIND: depth
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — organisational currency
AGES: —
COST: —
ROUTE: now branded "Vita Mens Sana"
URLS: vitacls.org LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: celebrating a 40-year milestone in 2026; Vita CLS est. 1986, Mens Sana est. 1991; NO dated announcements 2024-2026
FINDER_CONFIDENCE: MEDIUM — "no dated announcements", so "no news" is not "no change"
ALREADY_CARRIED: yes (Vita Community Living Services incl. Mens Sana)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The combined brand string "Vita Mens Sana" is worth carrying as an everyday name; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §(c)

### 141. Mary Centre — currency and offices
KIND: depth
CATCHMENT: Toronto / Peel / York
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — organisational currency
AGES: —
COST: —
ROUTE: Toronto office 842 Wilson Ave, 2nd Floor, 416-630-5533; Peel 1 Bartley Bull Pkwy Ste 18, Brampton, 905-866-6300
URLS: marycentre.com LOADED-OK
CONTACT: 416-630-5533 · 905-866-6300
CURRENCY_EVIDENCE: April 2026; FOCUS accreditation registered 2025; strategic goals 2023–2025 reported complete
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (Mary Centre)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Current addresses and phones for a carried org, plus its tri-region catchment; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §(c)

### 142. New Visions Toronto — currency and capacity
KIND: depth
CATCHMENT: GTA (15 homes)
DISABILITY_HOOK: serves "people with complex physical and developmental disabilities"
AGES: —
COST: —
ROUTE: office 222 The Esplanade, Lower Level Unit 10, M5A 4M8
URLS: newvisionstoronto.ca LOADED-OK
CONTACT: 222 The Esplanade, Lower Level Unit 10, M5A 4M8
CURRENCY_EVIDENCE: 15 homes across the GTA (2–6 residents each), 57+ people; events booked into Oct 2026
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (New Visions Toronto)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Capacity and address detail for a carried org; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §(c)

### 143. Springboard (Springboard Services) — currency
KIND: depth
CATCHMENT: national; head office 800-2 Carlton St, M5B 1J3, Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — Developmental Services, Employment (15+), Justice, Community Learning Hub streams
AGES: Employment stream 15+
COST: —
ROUTE: —
URLS: springboardservices.ca LOADED-OK; springboardservices.ca/news/ 404
CONTACT: 800-2 Carlton St, M5B 1J3
CURRENCY_EVIDENCE: 40 programs nationwide; 10,000+ served in 2024-25; "51 Years"
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (Springboard)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Stream list and address for a carried org; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §(c)

### 144. Pegasus Community Project — Saturday respite and access routes
KIND: depth
CATCHMENT: Toronto (Beach/east end)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — day programs for adults with developmental disabilities
AGES: adults
COST: Passport / fee-for-service
ROUTE: day programs Mon–Fri plus Saturday respite; access via DSO or Passport/fee-for-service; 416-691-6835
URLS: pegasustoronto.ca LOADED-OK; beachmetro.com items LOADED-OK
CONTACT: 416-691-6835
CURRENCY_EVIDENCE: 7th annual film festival 2025-09-27 at Parkdale Hall; "Pajamas With A Purpose" Nov 2025
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (Pegasus Community Project)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Saturday respite is directly relevant to the Toronto `respite_provider` gap; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §(c)

### 145. Corbrook Awakening Abilities — three campuses
KIND: depth
CATCHMENT: Toronto + York Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — campus/address currency
AGES: —
COST: —
ROUTE: 581 Trethewey Dr (West), 931 Progress Ave Units 1-3 (East), 300 Supertest Rd Unit 4 (North West)
URLS: corbrook.com LOADED-OK (thin, no dated news); corbrook.com/about-us/ 422
CONTACT: —
CURRENCY_EVIDENCE: confirmed via 211/Ontario.ca listings; corrections.md notes Corbrook's own site has no dated news at all
FINDER_CONFIDENCE: MEDIUM — no dated news on the org's own site
ALREADY_CARRIED: yes (Corbrook Awakening Abilities)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Three campus addresses for a carried org, sourced from directories rather than the org — worth a source note; corrections.md silent on Corbrook specifically.
SOURCE_SECTION: 05_news_sub_agency.md §(c)

### 146. Holland Bloorview Kids Rehabilitation Hospital — no dated currency evidence obtained
KIND: absence
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the finding is a coverage gap in the sweep, not a program
AGES: —
COST: —
ROUTE: —
URLS: hollandbloorview.ca/news-stories, /stories-news-events, /stories-news-events/news, .../newsroom — all 404 or nav-only; content is JS-injected — NEEDS BROWSER
CONTACT: —
CURRENCY_EVIDENCE: NONE obtained — "no news here is not no change"
FINDER_CONFIDENCE: explicit GAP
ALREADY_CARRIED: yes (Holland Bloorview)
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: A carried org with zero dated currency evidence from this sweep — a browser pass is the settling action; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §(c) + NEEDS BROWSER

### 147. Extend-A-Family Toronto — site unreachable at three domains
KIND: absence
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the finding is unreachability, not a closure
AGES: —
COST: —
ROUTE: —
URLS: extendafamilytoronto.org, www.extendafamilytoronto.org, eaftoronto.com — all HTTP 422 through the proxy — NEEDS BROWSER
CONTACT: —
CURRENCY_EVIDENCE: NONE obtained
FINDER_CONFIDENCE: explicit GAP; finder did NOT claim closure
ALREADY_CARRIED: yes (Extend-A-Family Toronto)
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Per the project's bot-block rule a 422 through a proxy is not evidence of a dead org — confirm in a real browser before touching the row; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §(c) + NEEDS BROWSER

### 148. L'Arche Toronto — no operational change disclosed
KIND: depth
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — currency check only
AGES: —
COST: —
ROUTE: —
URLS: larchetoronto.org/news LOADED-OK
CONTACT: —
CURRENCY_EVIDENCE: newsletters/spotlights April 2025, December 2025, July 2026; no operational change disclosed
FINDER_CONFIDENCE: HIGH that nothing changed
ALREADY_CARRIED: yes (L'Arche Toronto)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Dated evidence of continued operation for a carried org; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §(c)

### 149. Surrey Place — annual report volumes and CEO
KIND: depth
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — organisational currency for a carried provider
AGES: —
COST: no cost for DSO Toronto Region; no referral required
ROUTE: DSO Toronto Region 1-855-DS ADULT (372-3858), entry point for adults 18+
URLS: surreyplace.ca/annual-report-2024-25 LOADED-OK; /publications-statistics LOADED-OK; /services/dso-toronto-region/ LOADED-OK
CONTACT: 1-855-372-3858
CURRENCY_EVIDENCE: FY2024/25 — 13,551 unique clients+caregivers, 26,060 infants screened (Infant Hearing), 143 children in Blind-Low Vision, 121 in FASD Clinic, 380 online wellness events, 539 staff (387 client-facing); 2026 Financial Statement and 2025/26 Operational Plan posted; CEO Terri Hewitt (Jan 2026)
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: yes (Surrey Place, DSO Toronto Region)
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: Dated currency plus the CEO name for the org record and the FASD Clinic, which is a service line not named in the inventory; corrections.md silent on these.
SOURCE_SECTION: 05_news_sub_agency.md §(c)

### 150. Ontario developmental services funding increase 2026 (MCCSS)
KIND: correction
CATCHMENT: Ontario
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — provincial funding envelope, not a program
AGES: —
COST: $407M over 3 years + 3% agency uplift + $965M OAP; Reena's release cites the 3% increase from the 2026 Provincial Budget
ROUTE: —
URLS: communitylivingontario.ca budget release LOADED-OK; reena.org/reena-welcomes-ontarios-investment-in-developmental-services/ LOADED-OK (2026-03-26)
CONTACT: —
CURRENCY_EVIDENCE: 2026 Provincial Budget
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: A provincial funding envelope, not a local delivery agent — excluded by the provincial/federal-programs rule; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §(e) query 14

### 151. Ontario Works Family Support Program — ended 2025-08-06
KIND: correction
CATCHMENT: Ontario / Toronto delivery
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — generic Ontario Works service, no disability hook
AGES: —
COST: —
ROUTE: —
URLS: — (search result only)
CONTACT: —
CURRENCY_EVIDENCE: ended 2025-08-06
FINDER_CONFIDENCE: MEDIUM — search result only
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Finder marked it out of scope as generic OW with no disability hook; corrections.md silent.
SOURCE_SECTION: 05_news_sub_agency.md §(e) query 8

### 152. Salvation Army Broadview Village — expired TLS certificate and gated eligibility
KIND: correction
CATCHMENT: Toronto
DISABILITY_HOOK: gates Residential / SIL / Respite / CEPE on "over 18 AND receiving ODSP" — a hard condition on top of having a developmental disability
AGES: 18+
COST: —
ROUTE: —
URLS: Broadview Village site — TLS certificate EXPIRED; plain curl fails and a browser shows a full-page security interstitial; "Update Notices" channel last published 2023-03-01
CONTACT: phone, don't fetch
CURRENCY_EVIDENCE: org's own "Update Notices" last published 2023-03-01, so its silence on the claimed OPSEU strike advisory proves nothing either way
FINDER_CONFIDENCE: not from this file family — recorded in corrections.md from a 211-finder sub-agent
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: PHONE
RATIONALE: NOT found by the 05-news family — logged here only because corrections.md raises it and this family is SILENT on Broadview, which is itself notable given the news modality should have caught a live TLS defect and a strike advisory.
SOURCE_SECTION: corrections.md org-level verification (cross-check only; absent from all four 05_news files)

### 153. Labour disruption sweep — parent finder's thin negative
KIND: absence
CATCHMENT: Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — a declared non-absence
AGES: —
COST: —
ROUTE: —
URLS: — ; the query "Toronto Ontario disability agency strike lockout 2025 2026 CUPE OPSEU developmental services" was NOT RUN (WebSearch budget 200/200 exhausted)
CONTACT: —
CURRENCY_EVIDENCE: none
FINDER_CONFIDENCE: explicitly "a thin negative, not a verified absence"
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: The parent finder found nothing and said so honestly — and both sub-agents then found live disruptions (Surrey Place OPSEU strike, CUPE Local 79 threat), which is the proof the negative was thin; corrections.md carries the Surrey Place strike as a refresh trigger.
SOURCE_SECTION: 05_news.md Part E + 05_news_hunt.md NOT RUN #1

### 154. Accessible parking (municipal) — promised Council enforcement report never located
KIND: absence
CATCHMENT: City of Toronto
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — checklist cell `accessible_parking_municipal` left unsettled
AGES: —
COST: —
ROUTE: —
URLS: — ; query "Toronto Ontario 'accessible parking permit' council report 2025 enforcement" NOT RUN (search budget)
CONTACT: —
CURRENCY_EVIDENCE: a Council report on accessible-parking permit enforcement was promised for late 2025; never located
FINDER_CONFIDENCE: unsettled
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: An open inventory cell this modality could not settle — settling fact is the late-2025 enforcement report; corrections.md silent.
SOURCE_SECTION: 05_news_hunt.md NOT RUN #4 + VERIFIED ABSENCES "Not settled by me"

### 155. Toronto Renovates — Wayback CDX and archived design record
KIND: depth
CATCHMENT: City of Toronto
DISABILITY_HOOK: "Due to high volumes and pending confirmation from the Province of Ontario on Toronto Renovates funding allocation, the Toronto Renovates Homeowners Program has suspended acceptance of assessment requests since January 2019."
AGES: 65+ or a household member with a disability
COST: income limits $42,667 / $54,857 / $76,800 / $96,000 by household size; home value ≤ $957,539 (MPAC)
ROUTE: assessment-request form → home visit; disability verified in writing by a health-care professional
URLS: web.archive.org/web/20230614190621id_/https://www.toronto.ca/.../toronto-renovates-homeowners-program/ LOADED-OK; archive.org/wayback/available returned no snapshot for the shorter path and HTTP 429 twice, but the CDX endpoint worked
CONTACT: TorontoRenovates@toronto.ca · 416-392-7620
CURRENCY_EVIDENCE: archived capture 2023-06-14; CDX shows last HTTP-200 2023-06-14, 302 at 2024-02-04, 301 from 2024-09-27 through 2025-08-19
FINDER_CONFIDENCE: HIGH
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: The archived design is what makes the absence explainable to a family who has heard the program exists — and note it says SUSPENDED since January 2019, which is a different claim from the 311 article's DISCONTINUED; corrections.md silent.
SOURCE_SECTION: 05_news_sub_council.md §(d) items 2-3
