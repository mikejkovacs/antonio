# Toronto — Council & Committee Material Sweep (2024-08 → 2026-08)

Modality: council/committee material (TMMIS), City staff reports, budget notes, City program pages used as dated corroboration.
Swept: 2026-08-18. Population filter: Toronto residents, disability-relevant, ages 0–65.

Tooling notes for whoever repeats this:
- `secure.toronto.ca` (TMMIS) returns **403 to WebFetch and to curl** (Akamai). It loads fine through `https://r.jina.ai/https://secure.toronto.ca/...`. TMMIS JSON API paths (`/council/api/...`) are 403 to everything.
- Meeting agendas are reachable as `https://r.jina.ai/https://secure.toronto.ca/council/report.do?meeting=YYYY.XX##&type=agenda|decisions|minutes`; items as `.../agenda-item.do?item=YYYY.XX##.#`.
- The session's WebSearch budget was exhausted partway through (200/200, shared session budget). Substitute used: `https://r.jina.ai/https://html.duckduckgo.com/html/?q=...`, which worked well including `site:` filters. Bing via r.jina.ai ignored `site:` and returned tourism junk — do not use.
- Committee codes seen: EC = Economic and Community Development; EX = Executive; PH = Planning and Housing; HL = Board of Health; DI = **Toronto Accessibility Advisory Committee**; HS = Housing Rights Advisory Committee; TTC = TTC Board; BU = Budget; CC = City Council.
- Calibration: 2024.EC15 = 2024-09-18 · 2025.EC20 = 2025-05-06 · 2026.EC28 = 2026-05-05 · 2026.EC30 = 2026-07-14 · 2024.DI9 = 2024-10-17 · 2025.DI11 = 2025-05-09 · 2025.DI13 = 2025-09-08 · 2026.DI16 = 2026-02-27.

---

## (a) CHANGES / ENDINGS / RENAMES — corrections to data we may already carry

### A1. Fair Pass Transit Discount Program — **fare structure changed; monthly pass abolished** (CARRIED PROGRAM)
- **Fair Pass monthly passes are discontinued as of 2026-08-31**, replaced by monthly fare capping from 2026-09-01.
- Source: `https://www.ttc.ca/news/2026/August/TTC-monthly-fare-capping-launches-September-1` — LOADED-OK, TTC news release dated **2026-08-13**. Quote: "Youth, Adult and Senior TTC Monthly Passes, as well as the Youth and Senior 12-Month Passes will be discontinued as of Aug. 31". Cap mechanic: customers "ride free after 47 paid trips in a calendar month" using the same PRESTO card / mobile wallet / Interac debit / credit card each time.
- The TTC's own release text names Adult/Youth/Senior; the Fair Pass monthly pass is confirmed discontinued and Fair Pass riders confirmed in the capping cohort by the corroborating coverage (`https://www.ttc.ca/riding-the-ttc/Updates/Monthly-fare-capping-coming-to-the-TTC`, `https://www.ttc.ca/news/2026/May/Fare-capping-coming-to-the-TTC-in-September`, plus CBC 2026 and CP24 2026-08-13). **Recommend one confirming load of the "Monthly fare capping coming to the TTC" page before editing the row** — I did not load it directly (the August release was loaded instead).
- **Impact on our row:** any Fair Pass field describing a discounted *monthly pass* ("21 per cent discount on adult monthly passes", "$32.75 monthly saving") is stale after 2026-08-31.

### A2. Fair Pass — **eligibility review process resumes 2026-08-01** (CARRIED PROGRAM)
- `https://www.toronto.ca/community-people/employment-social-support/support-for-people-in-financial-need/assistance-through-ontario-works/transit-discount/` — LOADED-OK, **Date modified: 2026-07-22**.
- Quote: "Starting August 1, 2026, the Fair Pass Transit Discount Program will return to the eligibility review process of the program."
- Current thresholds on the same page: below 75% LIM-AT; single person **$22,691**; two persons **$32,090**. "The LIM-AT was updated in February 2026 to reflect LIM-AT 2023 data." Discount stated as "a 36 per cent discount on adult single fares and a 21 per cent discount on adult monthly passes" — i.e. the page had not yet been updated for A1 as of 2026-07-22.
- OW/ODSP/child-care-subsidy recipients "do not need to provide any proof of income documents."
- (Phase 3 — opening the program to all low-income residents 20–64 regardless of programme participation — was 2023-07-27, **before** this window: `https://www.toronto.ca/news/city-of-toronto-expands-fair-pass-transit-discount-program-eligibility-to-make-transit-more-affordable-for-more-low-income-residents/`, LOADED-OK, dated 2023-07-27.)

### A3. Property Tax, Water & Solid Waste Relief — **income threshold raised twice in window** (CARRIED PROGRAM)
- 2025: `https://www.toronto.ca/news/city-of-torontos-property-tax-utility-relief-programs-provide-support-for-low-income-seniors-and-low-income-people-living-with-disabilities/` — LOADED-OK, release dated **2025-07-14**. Quote: "This year, the City has expanded the Property Tax & Utility Relief programs, increasing the deferral and cancellation household income threshold for seniors and persons with disabilities by five per cent to $60,000". 2025 deadline: October 31.
- 2026: `https://www.toronto.ca/services-payments/property-taxes-utilities/property-tax/property-tax-water-solid-waste-relief-and-rebate-programs/property-tax-and-utility-relief-program/` — LOADED-OK, **Date modified 2026-07-22**. Quote: "Combined household income must not exceed $62,000" (2026 tax year); "Deadline to apply for the 2026 tax year: November 2, 2026". Disability route to eligibility = "Receipt of disability benefits".
- Also confirmed on the 2026 application PDF `https://www.toronto.ca/wp-content/uploads/2026/05/9047-2026PropertyTaxWater-ReliefApplication.pdf` (seen via search snippet only; not loaded).
- **Impact:** our threshold and deadline fields need the 2026 values ($62,000 / 2026-11-02). A separate deadline exists for the 2025 tax year: **2026-03-02** (`.../property-tax-utility-applications-and-deadlines/`, snippet only).
- Related, same family: **Single-Family Residential Low-Income Relief Program** (garbage bin fee) — "assistance to seniors or persons living with a disability who have a household income of $62,000 or less and either a small, medium or large Garbage Bin or bag-only collection" (`https://www.toronto.ca/services-payments/recycling-organics-garbage/houses/garbage-bin-sizes-fees/`, snippet only, not loaded).

### A4. City sidewalk snow-clearing assistance for seniors/persons with disabilities — **PROGRAM NO LONGER EXISTS**
- `https://www.toronto.ca/services-payments/streets-parking-transportation/road-maintenance/winter-maintenance/clearing-snow-and-ice-from-your-property/` — LOADED-OK, **Date modified 2026-07-16**.
- Quote: "This expanded city-wide service means residents, including seniors and persons with disabilities, receive sidewalk snow-clearing directly through City operations, without the need for a separate assistance program." Also: "The City of Toronto now clears approximately 98% of all sidewalks across the city".
- The old registration-based program is documented in `https://www.toronto.ca/legdocs/mmis/2021/te/bgrd/backgroundfile-159539.pdf` ("The City has a sidewalk snow clearing program for seniors and persons with disabilities residing in areas where mechanical snow clearing is not possible", snippet only).
- **Action:** if Layer 1 or any directory we mirror carries a "Toronto snow clearing assistance for seniors and people with disabilities" row, it is dead. Residents are now referred to "211 Ontario for community supports".

### A5. SPIDER → **STAR** (rename + refocus)
- `https://www.toronto.ca/legdocs/mmis/2025/hs/bgrd/backgroundfile-258249.pdf` — LOADED-OK via r.jina.ai. "Tenant Support Programs Overview", **September 2025**, Housing Rights Advisory Committee meeting **2025-09-16** (report also cites HS6.3 HRAC directive of 2025-06-03 and Council item PH20.2 of 2025-04-23/24).
- Quote: "Formerly known as the Specialized Program for Inter-Divisional Enhanced Responsiveness to Vulnerability (SPIDER), STAR will provide the same services as SPIDER"; "STAR will provide enhancements to SPIDER, a new focus on housing, eviction prevention, and displacement".
- Launch date corroborated in the 2026 Social Development budget notes: "launched the Situation Table for Housing at Risk (STAR) in **July 2025**" (`https://www.toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261138.pdf`, LOADED-OK via r.jina.ai).
- SPIDER was the City's inter-divisional table for residents with complex vulnerability (very often disability / mental health). If we carry SPIDER anywhere, rename it.

### A6. Division rename: Shelter, Support and Housing Administration (SSHA) → **Toronto Shelter and Support Services (TSSS)**; social housing moved to Housing Secretariat
- `https://www.toronto.ca/city-government/accountability-operations-customer-service/city-administration/staff-directory-divisions-and-customer-service/toronto-shelter-support-services/` — LOADED-OK, **Date modified 2026-05-15**.
- Quotes: "Shelter, Support and Housing Administration has been renamed Toronto Shelter and Support Services (TSSS) to better reflect its role as the shelter service system manager in Toronto." / "Funding and oversight of social housing has been centralized under the Housing Secretariat Division."
- No effective date given on the page; the 2026 budget notes are filed under the new name (`https://www.toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261532.pdf`, LOADED-OK).
- **Impact:** any "SSHA" administering-body string in our data is stale; and any housing-program row whose administrator we recorded as SSHA should now be Housing Secretariat.

### A7. Toronto Public Health dental — **now enrolling adults 18–64 under the Canadian Dental Care Plan** (CARRIED PROGRAM)
- `https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/dental-and-oral-health-services/` — LOADED-OK, **Date modified 2026-02-12**.
- Quote: "We're now accepting eligible adults aged 18–64 for the Canadian Dental Care Plan, offering free dental care for residents with incomes under $70,000." Enquiries: 416-338-7600.
- Note the sibling page `.../free-dental-care/` — LOADED-OK but **Date modified 2024-07-12**, and it does NOT mention CDCP; it still describes the old structure (children/youth 0-17, "adults", seniors 65+ via OSDCP). The City's own two pages disagree; use the 2026-02-12 page.
- **Impact:** our Toronto Public Health dental row should record that TPH clinics are now a CDCP provider for 18–64 — that is the practical access route for a working-age disabled Torontonian.

### A8. Wheel-Trans — re-registration enforcement heading toward automatic downgrade to conditional (CARRIED PROGRAM — WATCH, not yet a confirmed policy)
- `https://secure.toronto.ca/council/agenda-item.do?item=2025.TTC7.2` — LOADED-OK via r.jina.ai. Item = "Approved Minutes of the Advisory Committee on Accessible Transit (ACAT) General Monthly Meeting of May 29, 2025", to the TTC Board July 2025.
- Quote: "The Subcommittee supported eligibility being changed to conditional for customers who do not re-register within 90 days and encouraged clear consequences, including a phased approach with possible suspensions for noncompliance."
- This is an **advisory committee position**, not an adopted TTC policy. The live TTC page `https://www.ttc.ca/wheel-trans/eligibility-re-registration-program` — LOADED-OK — still frames it as the 2023 requirement for pre-2017 registrants and gives only "two months to submit their application form", with no stated consequence. Treat as a pending change; do not write a downgrade rule into Layer 1 yet.
- Family of Services remains live and optional: `https://www.ttc.ca/wheel-trans/Family-of-Services` — LOADED-OK; most recent date on page is a Jan 2022 handbook. TAAC saw "Wheel-Trans Service Model Update" at **2024.DI9.4** (2024-10-17), which consulted on "Potential changes to the design and implementation of The Family of Services program" — no decision text in the item.

### A9. Employment services for Ontario Works clients moved off the City (routing change)
- `https://www.toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261683.pdf` (2026 Budget Notes, Toronto Employment & Social Services) — LOADED-OK via r.jina.ai.
- Quote: "Implemented the province's Integrated Employment Services (IES) system in **March 2025**, which transitioned the responsibility for delivering employment services for residents receiving OW assistance from TESS to Employment Ontario (EO)." Also: "The second year of moving provincial employment service funding for Ontario Works clients to the Ministry of Labour, Immigration, Training and Skills Development…" — $38.591M over three years, $10.713M in 2026, final $1.070M in 2027.
- **Impact:** if we tell anyone "your Toronto OW caseworker handles employment supports", that is wrong from March 2025. Income/benefit administration stays with TESS; employment services go to Employment Ontario.

### A10. Housing access system — MyAccesstoHousingTO widening to Affordable Rental homes, Q3 2026 (CARRIED PROGRAM)
- `https://www.toronto.ca/legdocs/mmis/2026/ph/bgrd/backgroundfile-285673.pdf` — LOADED-OK via r.jina.ai. "Advancing the City's Affordable Housing Access System", **2026-03-27**, Planning and Housing Committee.
- Quotes: "Once Affordable Rental homes are integrated in the System, applicants will be able to apply through MyAccesstoHousingTO for two distinct types of housing" (effective **Q3 2026**); "There is one application form"; "Choice-Based Housing Cycles run every two weeks with new batches of available RGI homes"; "Applicants must be able to live independently with or without supports"; supports include "Case Management offered to high needs applicants" and an "Enhanced Support System for applicants requiring greater support."
- **Impact:** our Access to Housing / MyAccesstoHousing row needs the Q3-2026 widening and the "must be able to live independently with or without supports" clause.

### A11. toronto.ca URL migration for housing programs (data hygiene, not a program change)
- Housing/financial-support pages moved out of `/community-people/employment-social-support/housing-support/...` into `/community-people/housing-shelter/financial-support-for-housing/...`. Old paths 301-redirect (verified by curl on the Toronto Renovates path: HTTP 301 → final `https://www.toronto.ca/community-people/housing-shelter/financial-support-for-housing/financial-support-for-homeowners/`).
- Live confirmed new paths: Housing Stabilization Fund `.../financial-support-for-renters/housing-stabilization-fund/`; Toronto Rent Bank `.../financial-support-for-renters/toronto-rent-bank/`; Financial Support for Homeowners `.../financial-support-for-homeowners/`.
- **Action:** re-point stored URLs; the old ones still resolve but through a redirect that has already silently swallowed one dead program (see (d)).

### A12. Not a program change, recorded for completeness
- **Multi-Year Accessibility Plan 2020–2024 → 2025–2029 Disability Inclusion Action Plan (DIAP).** MYAP's final status report is `https://www.toronto.ca/wp-content/uploads/2025/08/96d0-MYAP-Status-Report-2024Final-August-21-2025.pdf` (LOADED-OK, **2025-08-21**); DIAP adopted by Council **July 2025** (`https://www.toronto.ca/legdocs/mmis/2025/ex/bgrd/backgroundfile-256809.pdf`, LOADED-OK, report dated 2025-06-09; Council item 2025.EX25.16; full plan `https://www.toronto.ca/wp-content/uploads/2025/10/9665-Disability-Inclusion-Action-Plan2025-2029.pdf`, LOADED-OK, 85 actions). This renames the City's AODA plan, not any benefit.
- **Seaton House closing** for the George Street Redevelopment, and closure of refugee-response shelter programs worth $33.058M — 2026 TSSS budget notes. Homelessness capacity, no disability hook → excluded per scope.

---

## (b) NEW PROGRAMS — in the last 24 months, likely not in directories

### N1. **Toronto Community Crisis Service (TCCS)** — city-wide since 2024-09-26 · STRONG CANDIDATE ROW
- Not in the ALREADY-CARRIED list. This is a City-operated, non-police mobile mental-health crisis response — squarely disability-relevant and squarely in the 0–65 band.
- `https://www.toronto.ca/community-people/public-safety-alerts/community-safety-programs/toronto-community-crisis-service/` — LOADED-OK (no date-modified surfaced). Quotes: "Free, confidential, in-person mental health supports city-wide from mobile crisis worker teams"; "non-police-led, community-based, client focused, and trauma-informed response to mental health crisis calls." Access: **call 211**. Ages **16+**. 24/7. Partners: Taibu Community Health Centre, 2-Spirits, CMHA Toronto, Gerstein Crisis Centre; dispatch by 211 Central Region.
- Dated evidence of the city-wide launch: `https://www.toronto.ca/news/more-resources-and-supports-for-mental-health-coming-via-expansion-of-city-of-torontos-toronto-community-crisis-service/` — LOADED-OK, **2024-03-06**: "the service will expand city-wide by the end of 2024" and "provides…supports…to Toronto residents 16 years of age or older". Actual city-wide launch **2024-09-26** (CBC, `https://www.cbc.ca/news/canada/toronto/toronto-community-crisis-service-fourth-emergency-service-1.7335208`, search snippet only — not loaded).
- Council trail: 2025.EC25.2 "Establishing a Toronto Community Crisis Service Training Centre to Strengthen Toronto's Fourth Emergency Service"; 2026.EX33.2 (growth plan — "Analysis completed in 2026 projects annual Toronto Community Crisis Service call volumes from all sources will reach between 25,000 and 29,000 by 2031"); 2026.CC38.1 ("approximately 40,000 crisis calls responded to by the Toronto Community Crisis Service since launching in 2022"). **NOTE: `https://r.jina.ai/https://secure.toronto.ca/council/agenda-item.do?item=2026.EX33.2` returned an EMPTY BODY on my fetch — retry needed if you want the decision text.**
- 2026 expansion: TCCS **TTC pilot**, "$1,803.5" thousand new funding, deploying crisis teams at TTC stations with high person-in-crisis volumes (2026 Social Development budget notes, LOADED-OK).

### N2. **Homemakers and Nurses Services (HMNS)** — existing but not in our carried list · STRONG CANDIDATE ROW
- `https://www.toronto.ca/community-people/housing-shelter/support-for-seniors/homemakers-and-nurses-services/` — LOADED-OK, **Date modified 2026-01-21**. (Also lives at `.../children-parenting/seniors-services/seniors-health-services/homemakers-and-nurses-services/`.)
- City-operated, delivered through contracted community agencies: light housekeeping, laundry, shopping, meal prep. Eligibility per the page: **18+** (seniors prioritised), Toronto resident, limited income and liquid assets (financial assessment), and "Physical disability or mental condition confirmed by physician as non-improving; OR 65+ with sustained/periodic impairment", unable to do the tasks independently, no other formal/informal support, living in a self-contained unit. Intake 416-392-8579.
- **This is a City program that serves disabled adults under 65** even though it sits under the seniors navigation. Worth a row; note the mis-filing, because a caregiver browsing by age will never find it.
- It is listed as a disability service by the City itself: `https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/` (LOADED-OK; no date stamp).

### N3. **Air Conditioner Assistance Program** — NEW 2025, expanded 2026, but **OUT OF SCOPE as a standalone row**; it DOES change the Hardship Fund
- Program page `https://www.toronto.ca/community-people/employment-social-support/support-for-people-in-financial-need/air-conditioning-assistance-for-low-income-seniors/` — LOADED-OK, **Date modified 2026-08-10**. Two streams only: (i) "Be 65 years of age or older as of December 31, 2026" with "a self-identified medical need for air conditioning"; (ii) pregnant, or "the parent or legal guardian of an infant under 1 year old at the time of application". Common: apartment building 3+ storeys, no existing in-suite cooling, income $30,255 (1 person) → $95,675 (10 persons). ~1,500 units in 2026. **Applications closed for 2026.**
- → **Under-65 disabled residents do not qualify for this program.** Excluded per the seniors-only scope rule.
- **BUT:** `https://secure.toronto.ca/council/agenda-item.do?item=2026.EX31.2` — LOADED-OK via r.jina.ai. **EX31.2 "Standardizing the Air Conditioner Benefit (Pilot)"**, Executive Committee **2026-05-12**, Council **2026-05-20/21**. Council voted to "increase the 2026 Operating Budget for Environment, Climate and Forestry by $1,060,000" from the Corporate Extreme Weather Reserve, and standardised AC distribution across **three** pathways: the Air Conditioner Assistance Program, **City Hardship Fund recipients (medically-based cooling devices)**, and **Ontario Works and Ontario Disability Support Program beneficiaries**. Up to **2,400** ACs installed in summer 2026. Contractor CLEAResult Canada Inc., blanket contract raised $1,092,200 → $2,133,867. Council also directed staff to report back by 2026-06-24/26 with "a framework for implementation of a maximum heat bylaw".
- **This is the in-scope finding:** an air conditioner is an available Hardship Fund / OW / ODSP medically-based item in Toronto, standardised by Council in May 2026. That belongs on our Toronto Hardship Fund and TESS Medical Items rows. Uptake has been very low historically — 3 units in 2024, 22 in 2025 — reportedly because a doctor's note is required (National Observer, 2025-12-16, `https://www.nationalobserver.com/2025/12/16/news/toronto-air-conditioning-fund-struggles` — **403 to WebFetch**, figures from search snippet only).

### N4. **Co-Operative Grant Program** (property tax/utility relief for co-op residents) — candidate row, needs one more load
- Named on `https://www.toronto.ca/services-payments/property-taxes-utilities/property-tax/property-tax-water-solid-waste-relief-and-rebate-programs/` — LOADED-OK.
- Snippet from the relief program page: "Co-Operative Housing Grant Program Low-income seniors and low-income person(s) with disabilities who reside in a non-profit housing co-operative may be eligible for relief grant(s)."
- My guessed detail URL `.../co-operative-grant-program/` returned **404**. **NEEDS A CORRECT URL** — follow the link from the parent page.
- Disability hook is explicit → in scope. Probably a small row, but it is the co-op-tenant analogue of a program we already carry for homeowners.

### N5. New Multi-Tenant Houses Renovation Program (2024) — **out of scope, recorded so nobody re-finds it**
- `https://www.toronto.ca/legdocs/mmis/2024/ph/bgrd/backgroundfile-243077.pdf` — LOADED-OK via r.jina.ai, report dated **2024-02-13**, Planning and Housing Committee. $2M for 2024; effective with the Multi-Tenant Houses Framework on **2024-03-31**; fee waivers for up to 250 rooms (~$359,384).
- Eligible applicants are "eligible multi-tenant house operators ('Operators')" / property owners — **not tenants**. Landlord-facing capital grant → excluded.
- It is the functional successor to the old "Toronto Renovates program (Rooming House component)": "Between 2013-2015, the Toronto Renovates program (Rooming House component) supported the renovation of several multi-tenant houses using allocations from federal/provincial governments."

### N6. Other named items found and judged OUT OF SCOPE
- **Vehicle-for-Hire Accessibility Fund Program** — pays wheelchair-accessible taxicab *owners* ("the City disbursed over $1 million dollars to 175 wheelchair accessible taxicab owners", MYAP 2024 status report). Operator subsidy, not a resident benefit.
- **PATHS (Priority Access to Housing and Supports)** under Coordinated Access — `https://www.toronto.ca/community-people/housing-shelter/building-affordable-homes/housing-initiatives/coordinated-access-to-housing-supports/` LOADED-OK, **Date modified 2026-01-06**. Explicitly not applicable-to: "Coordinated Access is not a program in itself and members of the public cannot apply to it directly." Homelessness-prioritised, no disability hook in the stated prioritisation. 2026 TSSS budget notes add: "Allocating 25% of all new housing opportunities through the Priority Access to Housing with Supports program to Indigenous people". Record as routing knowledge, not a row.
- **Emergency Family Shelter Support program** (2025.EC25.9, Council-authorised continuation per a 2025-11-28 report) — family shelter, no disability hook.
- Toronto Community Crisis Service **Training Centre** (2025.EC25.2) — internal capacity, not a resident benefit.
- Universal Camp Nutrition Program (2026, 185 camp locations), L'Amoreaux Kidstown Water Park reopening "featuring safety and accessibility upgrades" — 2026 P&R budget notes; generic.
- Talent management pilot "aimed at hiring and supporting successful candidates with autism" (DIAP action) — City *employment* action, no target date, not yet a program.

---

## (c) CURRENCY EVIDENCE for programs we already carry

| Carried program | Dated evidence found | Date |
|---|---|---|
| Fair Pass Transit Discount Program | toronto.ca program page, thresholds + Aug-2026 review restart | page modified **2026-07-22** |
| TTC Support Person Assistance Card | `https://www.ttc.ca/Fares-and-passes/Support-Person-Assistance-Card` LOADED-OK — no charge; expires "every five years, on the cardholder's birthday"; certified by a listed regulated health professional; 2–4 week processing; support person free, cardholder pays; children ≤12 free with the support person. **Change noted on page: support person cards from other Greater Toronto Area and Ottawa transit agencies are now valid on the TTC** (undated on the page; corroborated by Durham Region Transit — "Your DRT Support Person Card is accepted by the TTC and YRT" — and Metrolinx). | loaded 2026-08-18; reciprocity **undated** |
| Wheel-Trans | Family of Services page live; re-registration page live; TTC Board 2025.TTC7.2 (Jul 2025), 2025.TTC8.6 (financials to 2025-06-28), 2025.TTC7.5 (105-bus purchase) | 2025 |
| Welcome Policy recreation fee subsidy | 2026 P&R budget notes `https://www.toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261733.pdf` LOADED-OK — "Welcome Policy volume adjustment of $0.5 million net, reflecting higher program utilization and associated costs"; target "14%" of registrations vs 12.5% population eligibility. **No rename, no closure.** | 2026 budget |
| Adapted and Inclusive Recreation Services | `https://www.toronto.ca/explore-enjoy/parks-recreation/program-activities/register-for-recreation-activities/` LOADED-OK — "To access Adapted and Inclusive Services (AIS) you need an AIS membership"; Adapted CampTO, Adapted Swim, Virtual Adapted CampTO, Adapted Inclusive Requests. Hotline 416-395-6128 / aiscw@toronto.ca. MYAP 2024 report: "The A&I team delivered training to 147 full-time programmers and over 200 senior part-time staff". DIAP action: "Review current gaps and identify opportunities for improving and/or expanding the City's Adapted and Inclusive recreation programming". | page modified **2026-08-13** |
| Access to Housing / MyAccesstoHousing | PH report 285673 (see A10); RGI maintenance page live | **2026-03-27** |
| Housing Stabilization Fund | `.../financial-support-for-renters/housing-stabilization-fund/` LOADED-OK — covers OW, ODSP income support, and Emergency Assistance issued to migrants; rental/moving costs anywhere in Ontario, rental/energy arrears in Toronto, bed bug treatment, residence set-up; apply via OW/ODSP caseworker; decision "within 4 business days of receiving all required documentation"; no reimbursement for items already paid for. | page modified **2026-01-07** |
| Property Tax / Water / Solid Waste Relief | see A3 | **2026-07-22** |
| Toronto Public Health Dental Care | see A7 | **2026-02-12** |
| Toronto Hardship Fund | `https://www.toronto.ca/community-people/employment-social-support/support-for-people-in-financial-need/hardship-fund/` LOADED-OK — OW/ODSP recipients via caseworker; non-recipients call 416-338-8888; "special health-related items". No suspension notice. Plus EX31.2 cooling-device standardisation (N3). | page modified **2026-05-13** |
| Toronto Medical Items, Devices & Supplies (TESS) | `https://www.toronto.ca/community-people/employment-social-support/health-support/medical-supplies-and-devices/` LOADED-OK — OW/ODSP apply via caseworker; low-income non-recipients may also qualify. Explicit exclusion quoted: "There is no funding available through Employment & Social Services for any medical benefits or supplies to persons residing in institutions such as Long-Term Care Homes, Homes for the Aged, Jails, Convalescent Homes, Treatment and Special Care Facilities, Group Homes, Long Term, or Chronic Care Facilities." | page modified **2026-06-30** |
| Toronto Rent Bank | `.../financial-support-for-renters/toronto-rent-bank/` LOADED-OK — **grants** (not loans; pre-2020 loans still repayable with possible forgiveness); arrears up to **$5,000**; deposits **$2,000–$3,500** by unit size; delivered by **Neighbourhood Information Post (NIP)**; **social assistance recipients are excluded and routed to the Housing Stabilization Fund instead**. | page modified **2026-08-17** |
| Canada-Ontario Housing Benefit (Toronto admin) | not separately re-verified in this modality — **GAP, see hunt record** | — |

---

## (d) THE HOME REPAIR / ACCESSIBILITY MODIFICATION GRANT QUESTION — ANSWERED

**Answer: Toronto does NOT currently run a home repair / home accessibility modification grant or loan for low-income or disabled homeowners. The program it used to run — "Toronto Renovates Homeowners Program" — is gone.**

Program identity: **Toronto Renovates Homeowners Program** (Toronto's delivery of the provincial "Ontario Renovates" class under IAH/COCHI/OPHI), administered by the Housing Secretariat, TorontoRenovates@toronto.ca, 416-392-7620.

Method and evidence, in the order I established it:

1. **The dedicated program page no longer exists.** `https://www.toronto.ca/community-people/employment-social-support/housing-support/financial-support-for-homeowners/toronto-renovates-homeowners-program/` — curl with a browser UA: **HTTP 301**, following to `https://www.toronto.ca/community-people/housing-shelter/financial-support-for-housing/financial-support-for-homeowners/` (HTTP 200). Same via r.jina.ai. Grep for "renovates" and "discontinu" in the delivered HTML: **zero hits**.
2. **Wayback CDX** on that URL: last HTTP-200 capture **2023-06-14**; **2024-02-04 = 302**; every capture from 2024-09-27 through 2025-08-19 = **301**. So the page came down between June 2023 and February 2024 and has stayed down through the whole sweep window.
3. **The archived page's own last words.** `https://web.archive.org/web/20230614190621id_/https://www.toronto.ca/.../toronto-renovates-homeowners-program/` — LOADED-OK. Quote: *"Due to high volumes and pending confirmation from the Province of Ontario on Toronto Renovates funding allocation, the Toronto Renovates Homeowners Program has suspended acceptance of assessment requests since January 2019."* The page still described the design: 65+ or a household member with a disability, sole and primary residence, no other property, household income limits $42,667 / $54,857 / $76,800 / $96,000 by household size, home value ≤ $957,539 (MPAC), disability verified in writing by a health-care professional, assessment-request form → home visit.
4. **The City's 311 knowledge-base article for the program now redirects to the generic page.** `https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cw0zCAA` — curl -L: **HTTP 301 → 200** at `.../financial-support-for-homeowners/`, `<title>Financial Support for Homeowners</title>`. Search engines still index that KB id under the title "Toronto Renovates Homeowners Program" with the City's own sentence: *"Due to insufficient provincial program funding, the Toronto Renovates Homeowners Program has been discontinued and is not expected to be reactivated."* That exact sentence is reproduced verbatim on two third-party sites that mirror the City's 311 text (`https://www.lifecaremobility.ca/about-home-healthcare-products-toronto/funding-options/` and one SEO mirror). **I could not load the sentence from a live toronto.ca URL — it survives only in the search index and in mirrors. Treat the wording as City-authored but second-hand; the removal itself is first-hand and verified above.**
5. **The page it now redirects to enumerates the surviving homeowner supports and contains no such program.** `https://www.toronto.ca/community-people/housing-shelter/financial-support-for-housing/financial-support-for-homeowners/` — LOADED-OK, **Date modified 2026-03-23**. Full list: Emergency Energy Fund; Property Tax and Water Relief; Toronto Hydro financial assistance; Ontario Electricity Support Program; saveONenergy Home Assistance Program; Ontario Works home energy conservation (one-time, up to $50 — caulking, weather-stripping, insulation); Ontario Works home safety (smoke alarms up to $25, CO detectors up to $50). **No home repair, renovation, or accessibility modification grant or loan.** The page's own opening line now points elsewhere: support for low-income seniors and homeowners with disabilities is available "through Housing Help Centres."
6. **The City's own disability-services index doesn't list one either.** `https://www.toronto.ca/city-government/accessibility-human-rights/accessibility-at-the-city-of-toronto/city-services-for-people-with-disabilities/` — LOADED-OK. Under "Home-Related Support" it lists Long-Term Care Homes, Snow Clearing, Toxic Taxi, Front/Side Door Garbage Collection; under "Financial Support" it lists Financial & Social Support For Me, ODSP, Financial Support for Renters, Financial Support for Homeowners, Property Tax & Utility Relief. **No home modification program.**
7. **Nothing in council material revives it.** `site:secure.toronto.ca "Toronto Renovates" OR "Ontario Renovates"` via DuckDuckGo → **zero results**. `site:toronto.ca "Toronto Renovates"` → only two historical hits: 2020.IE14.9 (lead pipe replacement, "assistance via the Toronto Renovates program") and the 2024 multi-tenant report's 2013–2015 backward reference. No 2024–2026 item creates or restores a homeowner repair program.

**Residual ambiguity to record, not to resolve:** the Housing Secretariat's routinely-disclosed-records page (`https://www.toronto.ca/city-government/.../housing-secretariat/housing-secretariat-routinely-disclosed-records/` — LOADED-OK, **Date modified 2025-11-03**) still lists a records category "Toronto Renovates — Homeowners Grant & Loan Programs for Seniors and Persons with Disabilities". That is a **records-retention listing**, not evidence of an open intake; the same page also lists the long-dead "Multi-Unit Programs for Rental Apartment Buildings and Rooming Houses". Do not read it as the program operating.

**What to tell a Toronto caregiver instead** (all verified above): March of Dimes Canada Home & Vehicle Modification Program (the archived City page itself referred people to March of Dimes); Housing Help Centres; the Hardship Fund / TESS Medical Items route for devices; Property Tax & Utility Relief for ongoing cost. Note that neighbouring service managers (e.g. Halton, Hamilton) **do** still run Ontario Renovates — Toronto does not, which is a genuine cross-jurisdiction asymmetry worth carrying explicitly so we don't answer "your municipality has a renovation grant" to a Toronto resident.

---

## (e) LABOUR DISRUPTION / PAUSED INTAKE — flagged separately, NOT data edits

- **CUPE Local 79 (inside workers) strike threat, Feb–Mar 2025 — averted.** Strike mandate voted (>90%); City published service-impact notices on **2025-02-28** (`https://www.toronto.ca/news/city-of-toronto-begins-to-outline-labour-disruption-service-impacts-affecting-families-while-continuing-to-bargain-with-the-union/`). Services that would have stopped: all City early learning and child care centres, all recreation programming including March Break camps, plus (per the union's own description of its 30,000 members) public health, **employment & social services**, shelters, 311, long-term care. **Tentative 4-year agreement reached 2025-03-08; no strike occurred.** Sources: cupelocal79.org posts (2025-02-21), CityNews 2025-02-28, CTV 2025-03-01, chrismoise.ca 2025-03-03 — all via search snippets, none loaded directly.
- **Air Conditioner Assistance Program intake is closed for 2026** (program page, 2026-08-10). Seasonal intake closure, not a program change — and out of our population scope anyway.
- **Wheel-Trans re-registration** creates individual-level service interruptions for legacy customers who don't return the form. Per A8 this is not yet an adopted policy; when it is, it is an eligibility rule (a data edit), not a disruption.
- No other paused intake found. Notably, the Hardship Fund, HSF, Rent Bank, Welcome Policy, Fair Pass and Property Tax Relief pages carried **no** suspension notices on the dates listed in (c).

---

## (f) HUNT RECORD — every query and URL, including the empty ones

### Search engines
WebSearch (until the 200-call session budget was exhausted):
1. `"Toronto Renovates" home repair accessibility grant Ontario City of Toronto` → SEO junk + the two toronto.ca URLs. HIT.
2. `City of Toronto Ontario home accessibility modification grant low-income homeowner 2025` → SEO junk only.
3. `site:toronto.ca "Toronto Renovates" Ontario` → the two toronto.ca URLs + the "discontinued" snippet. HIT.
4. `"Toronto Renovates" "discontinued" provincial funding program Ontario homeowners` → same snippet. HIT.
5. `Toronto City Council staff report "Toronto Renovates" program funding wind down Ontario Priorities Housing Initiative` → no council item; snippet says announcement "made in March 2024" (unverified).
6. `site:secure.toronto.ca council agenda item accessibility 2025 Ontario disability program` → 2025.DI11.2, 2025.DI11.6, 2025.IE22.11, 2024.PH15.6, 2025.HL21.5, 2025.TTC8.5, 2025.EY23.23.
7. `Toronto Ontario "Multi-Year Accessibility Plan" 2024-2029 staff report Toronto Accessibility Advisory Committee` → MYAP status report + DIAP. HIT.
8. `Toronto "Disability Inclusion Action Plan" 2025-2029 adopted Executive Committee report Ontario` → EX backgroundfiles 256808/256809, DI 256153, final plan PDF. HIT.
9. `Toronto Ontario Economic and Community Development Committee 2025 report disability program social development` → mostly DIAP again.
10. `TTC Wheel-Trans eligibility policy change 2025 board report Ontario Toronto conditional eligibility` → TTCriders advocacy + TTC pages.
11. `Toronto Ontario "Fair Pass" transit discount program 2025 2026 budget expansion Phase 3` → HIT (fare capping + monthly pass discontinuation + Aug-2026 review restart).
12. `TTC fare capping September 2026 monthly pass discontinued Fair Pass Ontario Toronto board decision` → HIT.
13. `Toronto Ontario 2026 budget notes Toronto Employment and Social Services program changes disability` → budget note PDFs. HIT.
14. `Toronto Hardship Fund Ontario 2025 changes eligibility council report medical items devices supplies` → HIT (AC uptake numbers).
15. `Toronto Ontario air conditioner program low-income council 2025 2026 heat relief strategy Board of Health report` → HIT (2026.EX31.2).
16. `Toronto Community Crisis Service city-wide expansion 2024 2025 Ontario 211 non-police mental health crisis` → HIT.
17. `site:toronto.ca/legdocs 2025 report Welcome Policy recreation fee subsidy Toronto Ontario` → budget notes.
18. `Toronto Ontario "Welcome Policy" recreation subsidy 2025 2026 changes renamed replaced` → no rename found.
19. `Toronto Public Health dental program 2025 2026 changes Ontario "Canadian Dental Care Plan" city clinics report Board of Health` → **BUDGET EXHAUSTED, not run.**

DuckDuckGo via `r.jina.ai/https://html.duckduckgo.com/html/?q=` (all LOADED-OK unless noted):
- `site:secure.toronto.ca 2025 "disability" program` → 2025.DI12.2, 2025.EX25.16.
- `site:secure.toronto.ca "Toronto Renovates" OR "Ontario Renovates"` → **ZERO RESULTS** (load-bearing negative).
- `site:toronto.ca legdocs "Ontario Renovates" home repair 2025` → **ZERO RESULTS**.
- `"Toronto Renovates" city of toronto housing secretariat report` → 1 result (routinely-disclosed-records page).
- `"Toronto Renovates Homeowners Program has been discontinued"` → 2 third-party mirrors of the City's 311 sentence.
- `site:toronto.ca "Toronto Renovates"` → 2020.IE14.9 and the 2024 multi-tenant report only.
- `site:secure.toronto.ca "Wheel-Trans" 2025 eligibility` → 9 TTC Board items incl. **2025.TTC7.2**.
- `site:secure.toronto.ca 2026 "disability" OR "accessibility" agenda item program funding` → 2 results only.
- `site:secure.toronto.ca 2025 OR 2026 "Board of Health" dental program Toronto report` → HL27 (2025-09-15), HL30 (2026-02-23), HL31 (2026-03-30), 2024.HL16.2 — **all budget/variance items, no dental program change**.
- `site:secure.toronto.ca 2025 OR 2026 "Toronto Employment and Social Services" benefit program report` → 2025.CC35.1 (Ombudsman, social assistance overpayments), 2025.EC25.9 (Emergency Family Shelter Support), 2026.CC38.
- `site:secure.toronto.ca 2026 "Toronto Community Crisis Service"` → 2026.EX33.2, 2026.CC38.1, 2025.EC25.2, 2025.EC25.3, 2025.EX23.4.
- `site:secure.toronto.ca "HS6" OR "Housing and Shelter Committee" 2025 Toronto` → **ZERO RESULTS**.
- `"Toronto Shelter and Support Services" renamed "Shelter, Support and Housing Administration" 2024 division` → HIT.
- `site:toronto.ca legdocs 2026 budget notes "Toronto Shelter and Support Services"` → backgroundfile-261532. HIT.
- `site:toronto.ca "Housing Stabilization Fund"` → current + legacy URLs. HIT.
- `site:toronto.ca "Rent Bank" eligibility apply` → HIT, incl. `.../toronto-tenant-grants-administration/` and HS backgroundfile-258249.
- `site:toronto.ca "Access to Housing" MyAccesstoHousing subsidized housing application special priority` → HIT (PH backgroundfile-285673, Coordinated Access page).
- `site:toronto.ca property tax water relief program low-income disability application` → HIT.
- `site:toronto.ca dental clinics public health eligibility low income adults` → HIT (CDCP line).
- `site:ttc.ca "Support Person Assistance Card"` → HIT.
- `site:ttc.ca Wheel-Trans re-registration legacy customers deadline 2026` → HIT.
- `TTC "support person" card reciprocity other transit agencies valid 2025 OR 2026 Ontario` → Metrolinx/DRT corroboration, no date.
- `site:toronto.ca "Adapted and Inclusive" recreation programs registration` → HIT.
- `site:toronto.ca "Adapted and Inclusive" recreation services support request form` → HIT.
- `site:toronto.ca "Homemakers and Nurses Services" eligibility` → HIT.
- `site:toronto.ca "Front or Side Door Garbage Collection" disability eligibility` → **ZERO RESULTS**.
- `site:toronto.ca garbage collection assistance seniors disabilities front door program` → HIT (Single-Family Residential Low-Income Relief Program).
- `site:toronto.ca snow clearing seniors persons with disabilities assistance program eligibility` → **HIT — the program-ended sentence (A4)**.
- `site:toronto.ca "Co-Operative Housing Grant" OR "Co-Operative Grant Program" relief disability` → **ZERO RESULTS**.
- `Toronto Ontario city strike 2025 CUPE Local 79 services affected recreation shelters` → HIT.
- Bing via r.jina.ai, `site:toronto.ca "Toronto Renovates" discontinued` → **`site:` ignored; returned tourism pages. Useless — don't repeat.**

### URLs loaded
LOADED-OK:
- toronto.ca/community-people/housing-shelter/financial-support-for-housing/financial-support-for-homeowners/ (mod 2026-03-23)
- toronto.ca 311 KB `?kb=kA06g000001cw0zCAA` (via curl -L → 301 → Financial Support for Homeowners; via r.jina.ai → same, "Last Updated: March 23, 2026")
- web.archive.org 20230614190621id_ Toronto Renovates page
- toronto.ca/.../housing-secretariat/housing-secretariat-routinely-disclosed-records/ (mod 2025-11-03)
- toronto.ca/legdocs/mmis/2024/di/bgrd/backgroundfile-248034.pdf (DIAP presentation, 2024-09-06, TAAC)
- toronto.ca/wp-content/uploads/2025/08/96d0-MYAP-Status-Report-2024Final-August-21-2025.pdf
- toronto.ca/legdocs/mmis/2025/ex/bgrd/backgroundfile-256809.pdf (DIAP report for action, 2025-06-09)
- toronto.ca/wp-content/uploads/2025/10/9665-Disability-Inclusion-Action-Plan2025-2029.pdf
- toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261683.pdf (TESS 2026)
- toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261138.pdf (Social Development 2026)
- toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261733.pdf (Parks & Rec 2026)
- toronto.ca/legdocs/mmis/2026/bu/bgrd/backgroundfile-261532.pdf (TSSS 2026)
- toronto.ca/legdocs/mmis/2026/ph/bgrd/backgroundfile-285673.pdf (housing access, 2026-03-27)
- toronto.ca/legdocs/mmis/2025/hs/bgrd/backgroundfile-258249.pdf (tenant supports, Sept 2025, HRAC 2025-09-16)
- toronto.ca/legdocs/mmis/2024/ph/bgrd/backgroundfile-243077.pdf (multi-tenant reno program, 2024-02-13)
- secure.toronto.ca/council/agenda-item.do?item=2026.EX31.2 (via r.jina.ai)
- secure.toronto.ca/council/agenda-item.do?item=2025.TTC7.2 (via r.jina.ai)
- secure.toronto.ca/council/agenda-item.do?item=2024.DI9.4 (via r.jina.ai — thin, presentation only)
- secure.toronto.ca/council/report.do?meeting=2025.DI11|2025.DI13|2026.DI16|2024.DI9|2024.EC15|2025.EC20|2026.EC28|2026.EC30 &type=agenda (via r.jina.ai)
- secure.toronto.ca/pa/decisionBody/321.do (TAAC profile — meets 6×/year, no meeting list)
- ttc.ca/news/2026/August/TTC-monthly-fare-capping-launches-September-1 (2026-08-13)
- ttc.ca/Fares-and-passes/Support-Person-Assistance-Card
- ttc.ca/wheel-trans/eligibility-re-registration-program
- ttc.ca/wheel-trans/Family-of-Services
- toronto.ca Fair Pass page (mod 2026-07-22); Fair Pass 2023 news release
- toronto.ca property-tax-and-utility-relief-program (mod 2026-07-22); relief-and-rebate-programs parent; 2025-07-14 news release
- toronto.ca hardship-fund (mod 2026-05-13); medical-supplies-and-devices (mod 2026-06-30)
- toronto.ca housing-stabilization-fund (mod 2026-01-07); toronto-rent-bank (mod 2026-08-17)
- toronto.ca coordinated-access-to-housing-supports (mod 2026-01-06)
- toronto.ca dental-and-oral-health-services (mod 2026-02-12); .../free-dental-care/ (mod 2024-07-12)
- toronto.ca air-conditioning-assistance-for-low-income-seniors (mod 2026-08-10); AC news release 2026-04-07
- toronto.ca toronto-community-crisis-service; TCCS news release 2024-03-06
- toronto.ca city-services-for-people-with-disabilities
- toronto.ca homemakers-and-nurses-services (mod 2026-01-21)
- toronto.ca clearing-snow-and-ice-from-your-property (mod 2026-07-16)
- toronto.ca register-for-recreation-activities (mod 2026-08-13)
- toronto.ca toronto-shelter-support-services division page (mod 2026-05-15)
- toronto.ca financial-social-support-for-me/programs-benefits/ (LOADED-OK but **content is JS-built** — it is an interactive picker and the server HTML carries no program list)

404 (URL guesses that failed — do not reuse):
- toronto.ca/community-people/employment-social-support/housing-support/homeowner-support/
- toronto.ca/community-people/employment-social-support/housing-support/rent-bank-housing-stabilization/
- toronto.ca/community-people/health-wellness-care/health-programs-advice/dental-services-and-oral-health/
- toronto.ca/services-payments/property-taxes-utilities/property-tax-relief-programs/
- toronto.ca/services-payments/.../property-tax-water-solid-waste-relief-and-rebate-programs/co-operative-grant-program/  ← **the one 404 that matters; N4 needs the real URL**
- toronto.ca/explore-enjoy/recreation/adapted-inclusive-programs/
- toronto.ca/services-payments/streets-parking-transportation/snow-clearing-and-winter-maintenance/sidewalk-clearing-and-windrow-removal/
- toronto.ca/community-people/employment-social-support/support-for-people-in-financial-need/emergency-energy-fund/
- ttc.ca/accessibility/Accessible-fares-and-passes

403:
- secure.toronto.ca/council/agenda-item.do?item=2026.EX31.2 (direct WebFetch) — fixed via r.jina.ai
- secure.toronto.ca/council/api/multiple/agenda-items.json, /api/agenda-items.json (curl) — Akamai "Access Denied"
- nationalobserver.com/2025/12/16/news/toronto-air-conditioning-fund-struggles
- archive.org/wayback/available (HTTP 429 twice; the CDX endpoint worked fine)

EMPTY BODY (retry candidates):
- r.jina.ai → secure.toronto.ca/council/agenda-item.do?item=**2026.EX33.2** (TCCS growth plan) — returned header only.

"Meeting is not available" (these meeting ids do not exist):
- 2025.DI10, 2026.DI14, 2026.DI15

### NEEDS BROWSER
None strictly required. The one JS-only page encountered is
`https://www.toronto.ca/community-people/employment-social-support/financial-social-support-for-me/programs-benefits/`
— the City's interactive benefit picker. Its program list is client-rendered; a browser pass over it would be a cheap independent enumeration of every City benefit and is the single highest-value follow-up from this modality.

### Known gaps in this sweep (be honest about what wasn't covered)
- **Canada-Ontario Housing Benefit (Toronto administration)** — not re-verified. No council item surfaced; needs its own load.
- **EC committee agendas were sampled, not enumerated.** I loaded EC15, EC20, EC28, EC30 to calibrate dates and spot-check; EC16–EC19, EC21–EC27, EC29, EC31 were not opened. Given that EC owns Social Development, TESS, Parks & Recreation and TSSS, a full EC enumeration for 2024-08 → 2026-08 is the right next pass.
- **Board of Health (HL) agendas** were only reached through search snippets; no HL agenda was loaded in full. Everything that surfaced was budget/variance.
- **Budget Committee (BU) detail pages and the 2025 budget notes** for TESS/P&R/TSSS were not loaded (only the 2026 set, plus search snippets from the 2025 set).
- **TAAC (DI)** meeting numbering is discontinuous — DI10, DI14, DI15 all report "not available", so either the numbering skips or those agendas are withdrawn. DI12 (2025-06-23) was identified by search but not loaded.
- The Fair Pass *monthly-pass* discontinuation is confirmed for Adult/Youth/Senior from the TTC's own August release; the Fair Pass-specific line comes from the May release and news coverage. One direct load of `ttc.ca/riding-the-ttc/Updates/Monthly-fare-capping-coming-to-the-TTC` would close that.

---

## (g) Approximate tool-call count

**~88 tool calls** — 1 ToolSearch, 5 Bash (mkdir, curl to toronto.ca ×2, Wayback CDX ×2, DDG probes, TMMIS API probe), 18 WebSearch (until the session budget ran out), and ~64 WebFetch (about half of them through `r.jina.ai`).
