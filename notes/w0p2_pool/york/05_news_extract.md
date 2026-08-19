# York W0P2 — STRUCTURED EXTRACT of the 05-NEWS file family
Source files: `york/05_news.md` · `york/05_news_hunt.md` · `york/00_corrections_05_news.md` · `york/05_news_sub_a_councils.md`
Judged ALREADY_CARRIED against `00_inventory_york.md`. No cross-family dedup attempted.
Shape copied from `notes/w0p2_pool/01_municipal_extract.md`.

---

### 1. Transit Assistance Program (TAP) — York Region Transit — TWO CORRECTIONS
KIND: correction (to `prog_york_tap`)
CATCHMENT: "York Region residents between the ages of 18 to 64 years old"; plus Ukrainian arrivals with CUAET status and refugees
DISABILITY_HOOK: ⚠ INVERTED GATE — "Applicants must not currently receive transit assistance through Ontario Works or the Ontario Disability Support Program." This is a NEGATIVE eligibility clause. Note it is narrower than "ODSP recipients are excluded": it excludes those currently receiving transit assistance THROUGH OW/ODSP, not all ODSP recipients.
AGES: 18–64 (inside our 0–65 population)
COST: "50% discount on regular adult single ride York Region Transit (YRT) fare" via PRESTO; "After 40 trips, rides are free for unlimited travel for the remainder of the calendar month." Income limits $40,025 (1 person) → $126,569 (10 persons), stated as "2023 Low Income Measure +15%". Underlying adult PRESTO fare rose $4.12 → $4.24 on 2026-07-01 (3% increase approved in the Nov 2025 budget), so the TAP fare moved with it.
ROUTE: "Call York Region at 1-877-464-9675 ext. 75581 (Open Monday to Friday from 8:30 a.m. to 4:30 p.m.)"; requires 2025 Notice of Assessment, Canada Child Benefit statement if applicable, proof of York Region residence; acceptance materials arrive "approximately six to eight weeks after applying."
URLS: https://www.yrt.ca/en/fares-and-passes/tap-transit-assistance-program.aspx — LOADED-OK · https://www.yrt.ca/en/news/yrt-fare-changes-coming-july-1-2026.aspx — LOADED-OK · https://www.yrt.ca/en/fares-and-passes/programs.aspx — LOADED-OK (overview only, no eligibility)
CONTACT: 1-877-464-9675 ext. 75581; ContactUs@york.ca (accessible formats)
CURRENCY_EVIDENCE: ⚠ PUBLISHED SUNSET — "The program will run until December 31, 2026." Fare table effective 2026-07-01 live on the same site.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes (`prog_york_tap`) — but with, on the evidence, the wrong eligibility framing and no end date
SUGGESTED_DISPOSITION: SHIP (as correction) + PHONE
RATIONALE: Two independent corrections to a carried row. The sunset date is four months out and we present the program as open-ended; the exclusion clause may invert how we route an ODSP family. Phone question: is TAP extended into 2027, and does an ODSP recipient without a transit benefit qualify?
SOURCE_SECTION: 00_corrections_05_news.md — C1a/C1b/C1c

### 2. York Region Home Repair Program — EVIDENCE HAS EVAPORATED
KIND: correction (to `prog_york_home_repair_program`)
CATCHMENT: York Region homeowners (all nine municipalities)
DISABILITY_HOOK: historic and quoted from the 2014 Council report — grants "for seniors and people with disabilities to complete minor accessibility modifications or critical home repairs that are required to enable them to continue to live in their homes." ⚠ BROADENED effective Nov 2014 to also allow "qualifying low-income homeowners who are not seniors or people with disabilities to apply" — our row is framed as seniors-and-disability only.
AGES: no floor; our row carries age_max 65
COST: one-time grant, base $5,000. Home-value cap = Regional Official Plan affordable-ownership threshold +5% ($424,175 in 2014); income test moved from double-LICO to the 40th percentile. Both indexed annually and NOT published.
ROUTE: unknown today. Historically: application + contractor quotes → Region pre-approves → work done → grant pays. Pre-approval mandatory; no retroactivity.
URLS: https://www.york.ca/support/housing/ — LOADED-OK **but names 16 programs and none is home repair** (this is the row's overview_url, eligibility_url, apply_url AND action_url) · /support/housing/home-repair — 404 · /support/housing/home-repair-and-accessibility — 404 · /support/financial-assistance/home-repair — 404 · /homerepair — 404 (Wayback: only 2 captures, both 2024-05-18, both already 404) · https://www.york.ca/media/67956/download — DOWNLOADED+EXTRACTED (2014 Council report) · https://www.york.ca/media/77936/download — DOWNLOADED+EXTRACTED (the unrelated housing-PROVIDER stream)
CONTACT: Access York 1-877-464-9675
CURRENCY_EVIDENCE: ⚠ NONE FOUND for 2026. Newest supporting document is the 2014 Council report. Council delegated authority to the Commissioner to adjust delivery and eligibility "from time to time", so later changes leave no council-report trail.
FINDER_CONFIDENCE: high that the row's cited evidence no longer supports it; **NOT established that the program ended**
ALREADY_CARRIED: yes (`prog_york_home_repair_program`, confidence medium, last_verified 2026-06-23)
SUGGESTED_DISPOSITION: PHONE
RATIONALE: A family following our link lands on a page offering them nothing. A fetch-only "not found" is not a verified absence and every 404 was on a guessed URL, so this must not be recorded as ended — but the row should be downgraded and its URLs corrected pending one call. Positively, the 2014 report RATIFIES two of our row's notes (York declined Ontario Renovates for homeowners; the $50K forgivable loan is the housing-provider stream).
SOURCE_SECTION: 00_corrections_05_news.md — C3; phone_ledger.md york entry 1

### 3. Housing Stability Program / Homelessness Prevention Program — a two-stream pair split on OW/ODSP
KIND: correction (to `prog_york_housing_stability`) + routing knowledge
CATCHMENT: York Region
DISABILITY_HOOK: the SWITCH is social-assistance receipt. Housing Stability Program serves those receiving Ontario Works or ODSP who are behind on payments. Homelessness Prevention Program, quoted, serves "eligible York Region residents, who are homeless or at risk of homelessness **not receiving Ontario Works or Ontario Disability Program benefits**, to stabilize their housing." ⚠ The HPP has NO disability hook — its gate is an EXCLUSION of ODSP/OW receipt.
AGES: not published
COST: HPP income limits by household size, 1 person $47,952 → 7+ persons $126,870. HPP covers "First and last month's rent" · "Rental arrears" · "Utility arrears" · "Utility security deposit" · "Utility reconnection fees" · "Moving costs" · "Assistance with mortgage payments or arrears" · "Landlord and tenant mediation". HSP dollar maximums not published.
ROUTE: ⚠ DIFFERENT PHONE LINES — Housing Stability Program **1-888-256-1112** (TTY 711); HPP via Access York 1-877-464-9675, Mon–Fri 8:30–4:30. HPP follow-up at 2 weeks, 1 month, 3 months, 6 months.
URLS: https://www.york.ca/support/housing/rent-and-utility-assistance — LOADED-OK (reached via a 301 from /support/financial-assistance/rent-and-utility-assistance) · https://www.york.ca/support/housing — LOADED-OK
CONTACT: 1-888-256-1112 (HSP) · 1-877-464-9675 (HPP)
CURRENCY_EVIDENCE: live page under the current "Rent and Utility Assistance" banner
FINDER_CONFIDENCE: high on the two-stream structure, exclusion clause, distinct phone line and income limits; medium on HSP's own dollar maximums
ALREADY_CARRIED: partial — HSP is carried; the distinct phone line, the banner rename and the paired HPP are not
SUGGESTED_DISPOSITION: SHIP (as correction; HPP as prose inside the HSP row, NOT its own row)
RATIONALE: Mutually exclusive by design. A York caregiver not on OW/ODSP — common where the care receiver is a child, or the adult is on CPP-D or working — is eligible for HPP and our current data tells them they are out of luck. HPP fails the disability-relevance inclusion rule as a row but is exactly the routing knowledge that makes the HSP row correct.
SOURCE_SECTION: 00_corrections_05_news.md — C2

### 4. Low-Income Seniors and Persons with Disabilities Tax Deferral — UNDER COUNCIL REVIEW + WRONG TIER
KIND: correction (to `prog_york_property_tax_deferral_pwd`)
CATCHMENT: property "Located in York Region", "owned by the applicant or the applicant's spouse as of January 1 of the taxation year", "must be the applicant's principal residence"
DISABILITY_HOOK: "Person with a disability eligible to claim a disability amount as defined in the Income Tax Act" — DTC-linked, a hard checkable gate and a natural cross-link to our DTC data. (Senior limb, out of population: "Senior (age 65 or older) and receiving the Guaranteed Income Supplement".)
AGES: no floor on the disability limb
COST: annual deferral of property tax INCREASES. Income: 1-person household up to $23,000; household of two or more up to $40,000. ⚠ "All deferred taxes must be repaid in full upon the sale or transfer of the property's title, unless that transfer is to a spouse." — a deferral, not a discount; the debt survives.
ROUTE: ⚠ NOT the Region — "contact the tax office of your city or town." The Region sets the program; the nine local tax offices run intake. Deadline is LOCAL and the Region publishes none: Richmond Hill's form gives September 30 of the taxation year; Aurora and King publish their own.
URLS: https://www.york.ca/york-region/regional-property-taxes — LOADED-OK · https://www.york.ca/newsroom/campaigns-projects/property-tax-discount-reviews — LOADED-OK · https://www.richmondhill.ca/en/shared-content/resources/documents/Tax-Deferral-Application.pdf — surfaced by search, NOT loaded · https://www.aurora.ca/media/n22nfhli/property-tax-deferral-program-form-for-seniors.pdf — surfaced by search, NOT loaded
CONTACT: local municipal tax offices
CURRENCY_EVIDENCE: ⚠ OPEN COUNCIL REVIEW — Regional Council approved a review of the Low-Income Seniors and Persons with Disabilities Tax Relief Program on **March 27, 2024**; "Initial findings from survey results will be reported to York Regional Council in 2025"; survey collection concluded, final decisions pending. Program has run "Since 1998".
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes (`prog_york_property_tax_deferral_pwd`)
SUGGESTED_DISPOSITION: SHIP (as correction) — carry the review phrased to stay true in both windows; make it a standing freshness trigger
RATIONALE: Same two-tier routing trap as the Housing Stability phone line — a caregiver told to call the Region will be redirected. And a program we present as settled is under an open council process. Never state a single York-wide deadline.
SOURCE_SECTION: 00_corrections_05_news.md — C5a/C5b/C5c

### 5. Ontario Works Adult Dental Program — York Region
KIND: program
CATCHMENT: York Region social-assistance caseload; Accerta Group/Policy code "YOR"
DISABILITY_HOOK: "People receiving Ontario Works over the age of 17 are provided with dental coverage for themselves and the members of their families who are over the age of 17." AND the clause that makes it a disability row: "Ontario Works may also provide assistance for dentures to eligible ODSP clients and non-Social Assistance Recipients."
AGES: over 17
COST: free to client; dental and denture services on the MCCSS schedule with York Region handbook limitations; named exclusions include polishing (code 11107) and certain anaesthesia services
ROUTE: via the Ontario Works caseworker. For dentures the PROVIDER must pre-authorise: "Denture offices must obtain an authorization number from York Region Access York (1-877-464-9675) prior to providing denture treatment for Ontario Works adults." ODSP and non-assistance recipients need an eligibility letter. Providers verify via AccertaWorX and submit the Ontario Works Dental Claim Form.
URLS: https://www.york.ca/health/dental/information-dental-and-other-health-professionals-and-educators — LOADED-OK (⚠ the eligibility prose lives on the PROFESSIONALS page, not any family-facing page) · https://www.york.ca/health/dental — LOADED-OK · https://www.york.ca/support/financial-assistance — LOADED-OK (carries NO dental content — the reason this cell read as undispositioned)
CONTACT: York Region Access York 1-877-464-9675; Accerta 416-363-3377 / 1-877-258-2658; Health Connection 1-800-361-5653, TTY 711, 17150 Yonge St, Newmarket ON L3Y 8V3
CURRENCY_EVIDENCE: live claim form and current AccertaWorX process; Public Health report to Committee of the Whole dated 2026-05-07 confirms dental services operating
FINDER_CONFIDENCE: high on the program, ODSP denture clause, administrator and authorization line; medium on the full benefit schedule and dollar caps (in an unloaded handbook)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: **Settles `discretionary_health_benefits`, one of York's two undispositioned coverage cells, as PRESENT.** The ODSP denture clause is a cross-program hop a family would never find: an ODSP recipient's denture help comes from the Ontario Works dental program administered by the Region. The rest of the discretionary menu is NOT established for York → phone.
SOURCE_SECTION: 05_news.md — "Ontario Works Adult Dental Program"

### 6. Healthy Smiles Ontario + York Region Public Health dental clinics
KIND: program
CATCHMENT: York Region; Public Health serves "York Region's 1.3 million residents"
DISABILITY_HOOK: children "are automatically enrolled in HSO when they or their family receive: Ontario Works, Temporary Care Assistance, **Ontario Disability Support Program or Assistance for Children with Severe Disabilities**." ⚠ ACSD auto-enrolment means no income test for a family on ACSD.
AGES: 17 and under (HSO). The Ontario Seniors Dental Care Program, also Region-delivered, is 65+ and OUT of population.
COST: free
ROUTE: automatic for the categories above; otherwise online application then "print, sign and mail a Consent Form, within 30 days to: Healthy Smiles Ontario, 33 King Street West, PO Box 645, Oshawa, ON L1H 8X1."
URLS: https://www.york.ca/health/dental — LOADED-OK · https://www.york.ca/health/dental/regular-dental-coverage — indexed, not separately loaded · eSCRIBE DocumentId 50681 — DOWNLOADED+EXTRACTED
CONTACT: Health Connection 1-800-361-5653, TTY 711; York Region 1-877-464-9675 ext. 74388
CURRENCY_EVIDENCE: Commissioner's report to Committee of the Whole, **May 7, 2026**: "Screening over 40,000 children and youth for dental needs to ensure timely dental treatment is received"; "In 2025, Public Health Nurses and Family Resource Workers completed 5,007 face to face home visits with eligible families experiencing vulnerabilities."
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: **Settles `public_health_dental`, York's second undispositioned coverage cell, as PRESENT.** Cross-modality note for finder 04: this is the REGIONAL HBHC arm; the orchestrator's B9 established Georgina Island First Nation runs its own HBHC worker on-reserve — both true, and the answer differs by address.
SOURCE_SECTION: 05_news.md — "Healthy Smiles Ontario + York Region Public Health dental clinics"

### 7. Housing with Supports (formerly domiciliary hostels) — York Region
KIND: program
CATCHMENT: York Region. ⚠ All 22 homes are in Aurora, East Gwillimbury, Georgina and Newmarket — the four NORTHERN municipalities; none in Vaughan, Markham or Richmond Hill.
DISABILITY_HOOK: must be 18+, "require supervision in activities of daily living", not be eligible for long-term care, require financial help (assessed by York Region staff), AND meet one of: "Be the recipient of mental health services or have a mental health diagnosis"; have a physical or developmental disability verified by a medical doctor, hospital or referral source; be a frail elderly person. Two of the three qualifying routes are explicitly disability routes.
AGES: 18+, no published ceiling
COST: Region's assistance covers "Cost to stay at the home", "Monthly allowance for personal needs expenses", "Cost of special services offered". ⚠ No per-diem or personal-needs-allowance dollar figure published.
ROUTE: ⚠ REVERSED INTAKE — "Contact the home you are interested in and make an appointment to visit… When you choose a home, the home staff will contact York Region and set up an appointment for you." The family approaches the home first; a family told to "call the Region" will be bounced.
URLS: https://www.york.ca/support/housing/housing-supports — LOADED-OK · https://www.york.ca/support/housing — LOADED-OK
CONTACT: 1-877-464-9675; 17250 Yonge St, Newmarket ON L3Y 6Z1
CURRENCY_EVIDENCE: live list of 22 homes with phone numbers; site copyright 2022–2026. ⚠ No explicit date stamp — weaker on test 6 than the other finds.
FINDER_CONFIDENCE: high on entity, eligibility prose, route and catchment; medium on currency; dollar figures absent
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Fills the `residential_care_subsidy` checklist cell. Carry "domiciliary hostels" as an alias — the old term is still what many agencies and older documents use. The northern geographic skew belongs in the answer. Per-diem/PNA figures → NEEDS-VERIFICATION.
SOURCE_SECTION: 05_news.md — "Housing with Supports"

### 8. Residential Windrow Opening Pilot Program — Town of Newmarket
KIND: program
CATCHMENT: Town of Newmarket residential households on Town-plowed roads
DISABILITY_HOOK: "Person with a disability that demonstrates a financial limitation" — must provide "Ontario Disability Support Program (ODSP)" documentation or "disability amounts under the Social Assistance Reform Act". Household test: "All applicants must confirm there are no able-bodied persons aged 18 or older in the dwelling capable of clearing snow." Senior stream (65+, OUT of population): "Seniors (65 years or older) who demonstrate a financial limitation", income "$23,000 or less" single / "$40,000 or less" family of 2+.
AGES: disability stream — no age gate published
COST: no fee published (contrast Aurora's $200)
ROUTE: online form, or PDF submitted in person / emailed to info@newmarket.ca, during the September window (Sept 1–30). Cap 100 households, first-come first-served. Service Nov 15 – Mar 31, triggered after 6 cm+ snowfall once roads are plowed; ~75% of the windrow cleared.
URLS: https://www.heynewmarket.ca/windrows — LOADED-OK (page updated 2026-01-05) · https://www.newmarkettoday.ca/local-news/newmarket-may-pilot-windrow-clearing-for-another-winter-12305104 — 403 WebFetch, LOADED-OK via r.jina.ai · https://www.newmarket.ca/roads-transportation/roads-sidewalks/snow-removal — not loaded
CONTACT: 905-895-5193 · info@newmarket.ca
CURRENCY_EVIDENCE: program page updated 2026-01-05; Newmarket Today 2026-05-20 reporting a staff information report posted 2026-05-15. Season 1 uptake: cap 100, 27 applications, 16 approved. Costs: full service $1.4–1.6M/yr; limited pilot $550,000–650,000/yr; extension needs no additional town budget. Staff contact named: Mark Gregory, Manager of Operations.
FINDER_CONFIDENCE: high on the 2025/26 program, eligibility prose, contact and dollar figures (Town page + dated news on a staff report); **medium on 2026/27 operation** — staff intent published, council confirmation not
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP + PHONE
RATIONALE: ELIGIBILITY TIGHTENING is the row-relevant change — council added a means test to what had been an age/disability test: the pilot is "only being available for households of seniors or people who have a disability who demonstrate a financial limitation that means they could not easily hire a private option." 2026/27 status is time-critical: the application window opens within days of this sweep.
SOURCE_SECTION: 05_news.md — "Residential Windrow Opening Pilot Program"; phone_ledger.md york entry 3

### 9. Windrow Removal Pilot Program — Town of Aurora
KIND: program (found independently by this finder AND by sub-agent A — treat as ONE candidate)
CATCHMENT: Town of Aurora residential addresses
DISABILITY_HOOK: under-65 route, quoted — "all occupants of the address over the age of 16 are unable to remove snow. The applicant must provide a provincial disability permit or a note from a doctor (on doctors letterhead)." Senior route (65+, OUT): "all occupants of the household must be over 65 years of age and have no other able-bodied occupants residing at the subject property."
AGES: the disability route is explicitly the UNDER-65 route — squarely in population
COST: $200 non-refundable per household, with FULL EXEMPTION on proof of enrolment in an approved assistance program. ⚠ The programs are NAMED: "Guaranteed Income Supplement (GIS)" and "Ontario Disabilities Support Program monthly statement, or Drug Benefit Eligibility Card (ODSP)". **This settles the question sub-agent A left open.**
ROUTE: in person at three recreation locations or two Seniors Centre pop-up dates; window Oct 2 – Nov 1 2025; season Dec 1 2025 – Apr 1 2026; 8 cm accumulation trigger; one car width cleared
URLS: https://www.aurora.ca/town-services/roads-and-traffic/winter-maintenance/windrow-removal-pilot-program/ — LOADED-OK (published for 2025/2026) · https://www.newmarkettoday.ca/local-news/aurora-debates-future-of-snow-clearing-pilot-as-dissatisfaction-mounts-12152391 — 403 WebFetch, LOADED-OK via r.jina.ai · https://www.aurora.ca/news/posts/town-of-aurora-extends-windrow-removal-pilot-program-for-seniors-and-residents-with-disabilities/ — in sitemap, not loaded
CONTACT: windrows@aurora.ca · 905-727-3123
CURRENCY_EVIDENCE: 2025/26 season page live; Newmarket Today / Aurora Today **2026-04-16** reports council debate. ⚠ NOT ENDING — council voted to keep the program, "opting to refine rather than discontinue it", decision to be confirmed before next winter. Uptake: **276 households, including 100 receiving full financial assistance**; fees collected $35,200; incremental salary cost $37,882 (≈$135/household); full-implementation equipment cost >$3.3M; 196.5 cm snow. Satisfaction: of 174 survey responses, over 71% "not satisfied at all" or only "somewhat satisfied".
FINDER_CONFIDENCE: high on program, eligibility, fee and ODSP exemption; medium on the refined 2026/27 fee/criteria
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: 100 of 276 households — 36% — were fee-exempt, making the disability/low-income stream the largest identifiable cohort; that belongs in prose. Recorded as NOT ending precisely because a live-looking page is not evidence a program runs — here the news confirms it does.
SOURCE_SECTION: 05_news.md — "Windrow Removal Pilot Program — Town of Aurora"; 05_news_sub_a_councils.md

### 10. Summer Day Camp Funding + Youth Overnight Camp Funding — York Region
KIND: program (siblings of `prog_york_play`)
CATCHMENT: York Region
DISABILITY_HOOK: qualifies on receipt of "Ontario Works, Ontario Disability Support Program or Assistance for Children with Severe Disabilities"; alternatives are Rent Subsidy, living in Housing York Inc./non-profit/co-op housing, or Child Care Fee Subsidy with annual income $43,000 or less. ⚠ ACSD receipt is a named auto-qualifier — the SECOND York program in this set where ACSD is a direct key (the other is HSO). In York, ACSD unlocks dental, recreation and camp.
AGES: PLAY "children ages four to 18 and single parents"; youth overnight camp ages 12–17
COST: no per-child dollar amount published on the page
ROUTE: online form or Access York 1-877-464-9675. "Applications only need to be submitted once per calendar year."
URLS: https://www.york.ca/support/financial-assistance/recreation-subsidies — LOADED-OK · https://www.york.ca/support/financial-assistance — LOADED-OK
CONTACT: Access York 1-877-464-9675
CURRENCY_EVIDENCE: live notice on the page — "Applications for the 2026 PLAY period are now open. Please note that applications for Summer 2026 are now closed." (a seasonal deadline already passed at the time of this sweep)
FINDER_CONFIDENCE: high on existence, eligibility and open/closed status; dollar values unpublished
ALREADY_CARRIED: partial — PLAY is carried; the two camp streams are not
SUGGESTED_DISPOSITION: SHIP (as siblings/depth on `prog_york_play`)
RATIONALE: Fills the `camp_subsidy` checklist cell. Also confirms the full name "Positive Leisure Activities for Youth (PLAY)" — our row's name is current, NO rename correction needed.
SOURCE_SECTION: 05_news.md — "Summer Day Camp Funding + Youth Overnight Camp Funding"; 00_corrections_05_news.md — C7

### 11. Mobility On-Request Paratransit — eligibility and operational depth
KIND: depth (on `prog_york_mobility_on_request`)
CATCHMENT: across York Region; visitors admitted with proof of eligibility from their home jurisdiction
DISABILITY_HOOK: three categories, quoted — Unconditional: "A person with a disability that prevents them from using conventional transportation services." Conditional: "A person with a disability where an environmental or physical barrier limits their ability to consistently use conventional transportation services" (travel training required; if unsuccessful, upgraded to unconditional). Temporary: "A person with a temporary disability that prevents them from using conventional transportation services." Functional-limitation test (at least one): Cognitive · Physical ("unable to walk a distance of 175 metres/575 feet") · Sensory · Visual. ⚠ Eligibility is expressly case-by-case, NOT disability-specific, NOT income-based, and NOT based on whether conventional transit exists in the applicant's area.
AGES: no gate; under-18s must travel with a support person; children 12 and under cannot travel alone
COST: no application fee. Support persons ride free but a mandatory support person must accompany on ALL trips and "cannot be another registered MOR customer".
ROUTE: application package, no fee; "It can take up to 14 calendar days to process your application"; emergency/compassionate expedited; formal "Eligibility Appeal Process" for denials. Visitors from Toronto, Peel, Simcoe and Durham obtain a visitor form from their home agency (2–4 days); others email mobilityonrequest@york.ca.
URLS: https://www.yrt.ca/en/schedules-and-maps/registration-and-eligibility.aspx — LOADED-OK · https://yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=48851 — 403 WebFetch, retrieved via r.jina.ai AND curl+UA (782 KB, 14pp), extracted with pypdf
CONTACT: 1-888-762-2950, TTY 711, Mon–Fri 7 a.m.–7 p.m., closed weekends and holidays
CURRENCY_EVIDENCE: Committee of the Whole staff report **February 5, 2026** — ridership "from 21,035 in 2018 to 153,035 in 2025", 14.9% growth in 2025, "the fourth consecutive year of double digit growth"; 2026 operating budget $6.0M; 95% on-time vs 93% target; 34 Region-owned accessible vehicles + 130 contractor vehicles. Four named operators: Care Accessible Transportation, Tok Transit Limited, Mobility Transportation Specialists, Wheelchair Accessible Transit. "These multi-year contracts are in place until 2028"; procurement commences 2027.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes (row exists); this eligibility and operational layer is not carried
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: ⚠ NEGATIVE FINDING STATED EXPLICITLY so a thin result cannot read as "nothing changed": the Feb 2026 report contains NO change to eligibility, fares, booking, trip caps or continuation. The rename ran the OTHER way — formerly "Mobility Plus" — so our name is current; carry Mobility Plus as a search alias only.
SOURCE_SECTION: 05_news.md — "Mobility On-Request"; 00_corrections_05_news.md — C4

### 12. Subsidised-housing wait list — 22,074 households
KIND: depth (on `prog_york_housing_subsidy`)
CATCHMENT: York Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — this is an operational fact attached to a carried row, not an eligibility clause
AGES: —
COST: —
ROUTE: —
URLS: https://yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=49402 — downloaded via curl+UA, extracted with pypdf (9pp)
CONTACT: Monica Bryce, Director, Strategies and Partnerships Branch, 1-877-464-9675 ext. 72096
CURRENCY_EVIDENCE: *2025 York Region Health and Well-Being Review*, Committee of the Whole **April 9, 2026**, recommended by Commissioner Lisa Gonsalves, approved by CAO Erin Mahoney 2026-03-23. Quoted: "The number of households on the Region's subsidized housing waitlist increased by 49%, from 14,867 in 2022 to 22,074 households in 2025." Also: OW caseload +41% (15,348 Dec 2022 → 21,645 Dec 2025); "In April 2025, the Region reported a provincial funding shortfall of $77 million"; CHS tax levy +$87.5M 2020→2026 (+40%).
FINDER_CONFIDENCE: high
ALREADY_CARRIED: yes (the row); not this fact
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: We carry the program as a route a family can take. A 22,074-household wait list is the single most decision-relevant fact about that route, it is not on the program's public page, and it is the difference between an answer that helps and one that wastes a year. Per the standing owner ruling this is NOT a "paused intake" — it is the persistent state of the landscape.
SOURCE_SECTION: 05_news.md — "Subsidized-housing wait list"

### 13. York Region Homemakers Services — CONFIRMED, no change
KIND: depth / confirmation (on `prog_york_homemakers_services`)
CATCHMENT: York Region
DISABILITY_HOOK: "York Region can help cover the cost of an in-home homemaker for people who have a temporary or permanent illness or disability." Eligibility: "Be temporarily or permanently ill or disabled" and "Meet financial need requirements".
AGES: ⚠ none published — the row should NOT carry one
COST: not published; services are "laundry, meals and light housekeeping"
ROUTE: Access York 1-877-464-9675
URLS: https://www.york.ca/support/financial-assistance/homemakers-services — LOADED-OK · https://www.york.ca/support/financial-assistance — LOADED-OK (names it)
CONTACT: 1-877-464-9675
CURRENCY_EVIDENCE: live and named on the Region's current financial-assistance hub. ⚠ No date stamp on the page — weak on test 6.
FINDER_CONFIDENCE: high on existence and eligibility prose
ALREADY_CARRIED: yes
SUGGESTED_DISPOSITION: DEPTH (confirmation only)
RATIONALE: Recorded so it is not re-hunted. No correction needed.
SOURCE_SECTION: 00_corrections_05_news.md — C6

### 14. Georgina Island funding proposal to Ontario Health — UNRESOLVED
KIND: absence-of-finding (the named lead this finder could not close)
CATCHMENT: Chippewas of Georgina Island First Nation, inside the Town of Georgina, York Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — the Community Paramedicine Program's published eligibility prose was NOT obtained
AGES: —
COST: —
ROUTE: —
URLS: https://www.york.ca/newsroom/media-release/york-region-strengthening-health-care-support-chippewas-georgina-island — read by the orchestrator (B9), dated 2025-10-29, banner "You are viewing archived content"
CONTACT: Connie Foster, Health and Wellness Director / Nurse Practitioner Lead, CGIFN
CURRENCY_EVIDENCE: none newer than the 2025-10-29 release
FINDER_CONFIDENCE: n/a — not established
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: ⚠ The proposal for on-island ambulance, staffing, ice-water rescue equipment and satellite technology remains **submitted, not approved** — I could not establish an outcome and the council report behind the expansion was not located. **The land-ambulance funding that search surfaced (7% increase to $60,181,585; $2,779,840 Dedicated Offload Nurses) is a DIFFERENT, unrelated envelope and must not be reported as this proposal's outcome.** York Region Community Paramedicine cannot ship as a row until its eligibility prose is obtained.
SOURCE_SECTION: 05_news_hunt.md — NOT SETTLED items 1–2

### 15. Regional funding pressure — OUT under the standing owner ruling
KIND: context (deliberately not a row edit)
CATCHMENT: York Region
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: —
COST: $79.1M shortfall across four provincially-mandated services in the 2026 budget; CHS operating budget +105.3% 2020→2026; $77M shortfall reported April 2025; $4.9B estimated impact from provincial mandates; a community safety and well-being program's federal funding expired March 2026
ROUTE: —
URLS: newmarkettoday.ca items 12120814, 12336174, 9911409 — titles/summaries via WebSearch, NOT individually loaded · eSCRIBE DocumentId 49402 — loaded and extracted
CONTACT: —
CURRENCY_EVIDENCE: April 9 2026 Commissioner's report; 2026 budget coverage
FINDER_CONFIDENCE: high that the pressure is real; high that no carried program is shown to be dissolved, closed, renamed or permanently defunded
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Per the standing owner ruling, a funding shortfall is not a row edit; only dissolution, closure, rename or permanent funding change is. Recorded so nobody re-hunts it and so the row build knows the direction of travel. The one item that would qualify — expiring federal community-safety funding — does not touch a program we carry.
SOURCE_SECTION: 05_news.md — "Regional funding pressure"

---

## Sub-agent A's candidates — SUMMARISED ONLY, read `05_news_sub_a_councils.md` for the full blocks
Not re-extracted here to avoid a lossy second transcription of quoted eligibility prose.

**Corrections (13)** against `prog_newmarket_care` (×6), `prog_vaughan_recassist` (×4), `prog_king_cap`, `prog_east_gwillimbury_fair_eg`, `prog_richmond_hill_fee_assistance`, `prog_aurora_fair_access`, plus one cross-cutting. Highest-value three:
- **`prog_vaughan_recassist` — our "PLAY sits on top" stacking claim is REFUTED** by the City's own form; Richmond Hill's page permits the same stacking explicitly. **Stacking is municipality-specific; the blanket sentence appears on four rows and must be sourced per municipality.**
- **`prog_newmarket_care` — the $250 cap is a conflation** with York Region PLAY printed beside it; CARE is "up to a maximum of 50%" off with no dollar ceiling. Stored contact is the Canadian Tire Jumpstart Chapter line. Name is "**Creating** Accessible Recreation for Everyone". Same conflation hit `prog_king_cap` ($600 → published $300/12 months).
- **`prog_east_gwillimbury_fair_eg` — all four stored URLs 404**; Wayback shows 200 as recently as 2026-02-10; absent from the Town's 284-URL sitemap; **yet the Town still links to it.** Correctly recorded as a broken link, NOT a terminated program.

**New row candidates (7):** East Gwillimbury Snow Removal Financial Assistance ($150 grant, 75 available, quoted "or be an applicant with a permanent physical disability") · Aurora Windrow Pilot (= record 9 above) · Georgina Windrow Snow Clearing (under-65 limb requires "a formal doctor's note or Functional Abilities Form (FAF)") · Whitchurch-Stouffville Windrow Clearing (free, quoted "seniors and physically challenged residents") · Newmarket Inclusion and Support Services · Markham Inclusion Services · Richmond Hill Inclusion Services incl. Camp AdaptAbility.

**⚠ Cross-cutting structural finding: `snow_or_yard_assistance` is NOT absent for York.** FIVE of the nine municipalities run a snow/windrow program with an explicit quoted disability limb — Newmarket, Aurora, East Gwillimbury, Georgina, Whitchurch-Stouffville — and **Antonio carried no York snow program at all** (`data/programs.csv` had snow/windrow rows for Hamilton, Oakville, Burlington and Milton only). Richmond Hill's and Vaughan's are universal services and correctly stay out.

**Verified absences (4):** East Gwillimbury FAIR EG page · Whitchurch-Stouffville town-run fee subsidy · Markham named fee-assistance program (discretionary and phone-only: "If you can't afford a program, we may be able to help" + ext. 6258) · Richmond Hill and Vaughan windrow as universal not disability-gated.

**Named local disability organisations harvested (5):** York Support Services Network · Children's Treatment Network · CHATS (Community and Home Assistance to Seniors — 55+, seniors-scoped, routing knowledge not a row) · Canadian Tire Jumpstart Charities · the five municipal inclusion desks (inclusion@newmarket.ca · Inclusion@markham.ca · inclusion@richmondhill.ca · inclusion@georgina.ca · inclusion@townofws.ca).
