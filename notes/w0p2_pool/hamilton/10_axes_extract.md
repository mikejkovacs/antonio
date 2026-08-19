# Hamilton W0P2 — FINDER 10 — STRUCTURED EXTRACT
STATUS: IN PROGRESS (written early per brief; re-saved as work proceeds)

One record per candidate. `DISABILITY_HOOK` is QUOTED from eligibility prose or marked
`NO-ELIGIBILITY-PROSE`. Care Receiver age 0–65 unless stated.
Source sections: **J1** = JOB 1 (condition-specific axis) · **J2** = JOB 2 (full-service-list walk).

---

# JOB 2 — the full-service-list walk

### 1. VON Hamilton — Meals on Wheels (Hot and Frozen)
KIND: home-delivered meals, charity-delivered community support service
CATCHMENT: VON's own Hamilton site page: "VON services are available in these cities; Ancaster · Binbrook · Dundas · Flamborough · Stoney Creek · Waterdown". Red Book AREAS_SERVED_AREA: "Hamilton". VON's national programme page lists "Hamilton" among its Service Locations.
DISABILITY_HOOK: von.ca own page — "provides affordable, hot and nutritious meals to a range of clients, including older adults, **adults with disabilities** or those recovering from illness or surgery." Red Book 2091 ELIGIBILITY — "Older adults, adults with disabilities, or those recovering from illness or surgery."
AGES: not age-gated in the published eligibility; "adults with disabilities" is a named eligible class (in-population for 18–65).
COST: "Contact for meal pricing. Recipients are invoiced monthly." (Red Book 2091, FEES_FEE = Service). The critic's healthline read gave "$8 per hot meal includes dessert and soup" — the Red Book record does not publish a figure; treat the $8 as directory-sourced, not VON-sourced.
ROUTE: "Contact to register." — 905-522-1022 (Red Book lists ext 1 on the healthline record).
URLS: https://von.ca/en/von-care/Meals-on-Wheels-Hot — LOADED-OK 200 (curl UA-spoofed 2026-08-19, body read) · https://von.ca/en/von-care/meals-wheels-frozen — listed on the same Red Book record · https://von.ca/en/site/hamilton — LOADED-OK 200 (address, phone, hours, catchment cities) · https://redbook.hpl.ca/node/2091 — record in the open-data export
CONTACT: 414 Victoria Ave N, Hamilton ON L8L 5G8 · 905-522-1022 · (Red Book 2091 / von.ca/en/site/hamilton: office line 905-529-0700, fax 905-527-1919, Mon–Fri 8:30–16:30)
CURRENCY_EVIDENCE: Red Book record LAST_UPDATED **2026-04-23** (every VON Hamilton record carries the same stamp — a whole-agency refresh four months before this sweep); VON's own programme page live and listing Hamilton on 2026-08-19.
FINDER_CONFIDENCE: high — own-source eligibility prose + own-source catchment + dated third-party record.
ALREADY_CARRIED: NO. The pool holds VON respite ×2, caregiver supports and transportation (02 #19–#22); the meal line is absent, and `meals on wheels` greps to 0 across the whole pool.
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Confirms critic F2(a) from VON's own page rather than the directory alone. Note for the builder: the Hamilton Red Book record covers hot AND frozen under one node — do not split into two rows without checking whether Hamilton actually runs both.
SOURCE_SECTION: J2

### 2. Glanbrook Community Services — Meals on Wheels (Hot), and the LICO SUBSIDY
KIND: home-delivered meals with a means-tested fee subsidy, charity
CATCHMENT: own page — "Residents of this program must reside in the **Binbrook / Mt. Hope / Glanbrook** Areas". Red Book 2061 AREAS_SERVED_AREA: "Glanbrook | Hamilton". (A sub-municipal delivery zone a municipality list cannot express.)
DISABILITY_HOOK: own page, verbatim — "Meals on Wheels (MOW) delivers nutritious, delicious and affordable meals to seniors, **people living with physical disabilities and cognitive impairments**, individuals suffering from illnesses and recovering from surgeries, and those who need special dietary planning and assistance." Red Book 2061 ELIGIBILITY carries the same clause.
AGES: not age-gated; disabilities and cognitive impairments are named classes alongside seniors.
COST: **$8.00 per meal, delivery included** ("Prices subject to change without written notice"). **SUBSIDY** — own page: "we have streamlined the application process… **All applications will be reviewed by our Executive Director, utilizing a formula based on the Government of Canada's Low-Income Cut-Off (LICO) guidelines.**" Separate "Subsidy Application" and "Learn More about the Subsidization Process" links on the page.
ROUTE: new clients complete a New Client Form; call 905-692-3464 or email the form to carole@glanbrookcommunityservices.ca. **3-day wait period before meals start.** 24-hour cancellation notice or you are charged. Meals Mon–Fri (not holidays), delivered 11:00–13:00, dietitian-overseen, now supplied by Fortinos Stoney Creek Upper Centennial.
URLS: https://glanbrookcommunityservices.ca/services/meals-on-wheels-hot/ — LOADED-OK 200 (body read) · https://glanbrookcommunityservices.ca/services/ — LOADED-OK 200 (full services index, 9 lines) · https://glanbrookcommunityservices.ca/services/meals-on-wheels-frozen/ — the critic's record · https://redbook.hpl.ca/node/2061
CONTACT: 4280 Binbrook Rd, Binbrook ON L0R 1C0 · 905-692-3464 · carole@glanbrookcommunityservices.ca
CURRENCY_EVIDENCE: Red Book 2061 LAST_UPDATED **2026-02-12**; the own page names a current supplier change ("Now supplied by Fortinos Stoney Creek Upper Centennial") and a live winter-weather cancellation policy.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: NO (and the critic found only the FROZEN line — the hot line and the LICO subsidy are both new).
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The subsidy is the shippable part — a means-tested fee reduction on a service whose eligibility explicitly names physical disability and cognitive impairment. That is a benefit, not just a service listing.
SOURCE_SECTION: J2

### 3. Ancaster Community Services — Meals on Wheels (hot)
KIND: home-delivered meals, charity (former-municipality community-support body)
CATCHMENT: Red Book 631 ELIGIBILITY — "Open to **Ancaster residents (including Alberton, Lynden, Jerseyville, and Carluke)**". AREAS_SERVED_AREA: "Ancaster".
DISABILITY_HOOK: own page, the eligibility bullet list verbatim — "Seniors who are finding it challenging preparing their own meals · Adults who are chronically ill · **Adults living with a disability** · Adults recovering from surgery or illness · Adults undergoing medical treatment"
AGES: "Adults"; no upper or lower bound published for the disability stream.
COST: **$8.75 per meal**, invoiced at the end of every month. Delivery Mon–Fri 11:00–12:30; any combination of days; no weekend or holiday delivery. Meal = 10 oz soup + protein/vegetable/starch + dessert. "Specialty diets (e.g. diabetic, celiac) may be accommodated."
ROUTE: call Kristin Shuttleworth 905-648-6675 or email (address obfuscated on the page). 24 hours' notice to initiate or cancel.
URLS: https://ancastercommunityservices.ca/programs-services/meals-on-wheels/ — LOADED-OK 200 (body read) · https://ancastercommunityservices.ca/programs-services/ — LOADED-OK 200 (services index, 8 lines) · https://redbook.hpl.ca/node/631
CONTACT: 905-648-6675 (the agency's single published line, on every programme page)
CURRENCY_EVIDENCE: the page publishes its own dated impact figures — "**From April 2024 to March 2025** … 70 unique clients served · 4,068 meals delivered · 70+ volunteers · 8,537 KM driven". Red Book 631 LAST_UPDATED **2026-03-26**.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: NO (the pool carries only Ancaster's Assisted Volunteer Driving, 02 #60).
SUGGESTED_DISPOSITION: SHIP
SOURCE_SECTION: J2

### 4. Ancaster Community Services — Frozen Meals
KIND: frozen-meal ordering + pickup/delivery, charity
CATCHMENT: Red Book 2046 AREAS_SERVED_AREA "Ancaster"; delivery conditional ("Conditions apply for delivery. Give us a call at 905-648-6675 for details.")
DISABILITY_HOOK: Red Book 2046 ELIGIBILITY — "Ancaster residents who are seniors, **have a disability**, or are confined to home."
AGES: not published beyond "residents".
COST: **$7.25 entrée · $3.25 soup · $2.75 dessert** — "All items sold separately. No combos available." 35 entrées/desserts on a five-week rotation, seven soups weekly; sugar-free desserts; **a soft texture (pureed) menu is available**; meals keep 6 months frozen.
ROUTE: must be registered to order (call 905-648-6675 to register); then order online via the site form. Ordered Thursday before 15:00, pickup/delivery the following Wednesday after 11:00.
URLS: https://ancastercommunityservices.ca/programs-services/frozen-meals/ — LOADED-OK 200 · https://redbook.hpl.ca/node/2046
CONTACT: 905-648-6675 · Ancaster Community Services (pickup at the agency)
CURRENCY_EVIDENCE: page-published operational change dated forward — "**Beginning the week of August 17, 2026**, frozen meals will be ordered two weeks in advance"; downloadable "2026 Garden Frozen Meals Menu"; impact figures for April 2024–March 2025 (6,047 meals, 103 seniors, 19 volunteers). Red Book LAST_UPDATED **2026-06-17**.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: NO
SUGGESTED_DISPOSITION: SHIP
SOURCE_SECTION: J2

### 5. Dundas Community Services — Hot and Frozen Meal Programs ⚠ SOURCE CONFLICT
KIND: home-delivered meals, charity (former-municipality body)
CATCHMENT: Red Book 2056 — "Must be residents of Dundas and **do not live beyond the railway line at Sydenham and York Road or beyond the Conservation Area on Governor's Road**." (frozen: pickup open to all, delivery same zone, minimum 4 entrées)
DISABILITY_HOOK: ⚠ **CONFLICT.** Red Book 2056 ELIGIBILITY — "**Seniors or adults living with a disability.**" The agency's OWN live page FAQ ("Who is eligible to receive meals?") says only — "**Seniors or older adults** living in Dundas…". The disability clause is present in the directory and ABSENT from the responsible body's current page.
AGES: not published.
COST: **$7.50 (subject to change)**; invoiced monthly by mail; debit/credit/cash/cheque/e-transfer/phone credit accepted.
ROUTE: 905-627-5461, coordinator screens eligibility ("Ask the coordinator to see if you qualify"). Meals prepared at **Wentworth Lodge** (a Dundas long-term care home). Special diets: diabetic, vegetarian, gluten free, low salt, chopped/minced/pureed.
URLS: https://dundascommunityservices.on.ca/meals-on-wheels/ — LOADED-OK 200 (body read) · https://dundascommunityservices.on.ca/ — LOADED-OK 200 (services index, 10 lines) · https://redbook.hpl.ca/node/2056 · https://redbook.hpl.ca/node/2041 (frozen)
CONTACT: 905-627-5461 · Finance@dundascommunityservices.com
CURRENCY_EVIDENCE: Red Book records LAST_UPDATED **2026-01-12**; the own page is live with a current FAQ and payment options.
FINDER_CONFIDENCE: **medium** — the service is certainly running; the *disability* eligibility rests on the directory alone, against a silent own-page.
ALREADY_CARRIED: NO (the pool carries Dundas Assisted Transportation 02 #61 and the Caregiver Support Group 02 #62).
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: This is the uwhh failure shape running the other way — the third-party record is MORE generous than the responsible body's page. One phone call to 905-627-5461 settles it. Do not ship a disability hook on the Red Book alone.
SOURCE_SECTION: J2

### 6. Flamborough Connects — Snow Angels (the FULL eligibility, incl. an interaction with a carried row)
KIND: volunteer snow clearing, charity, delivered under the City of Hamilton's snow-removal by-law
CATCHMENT: own page — "Flamborough Connects delivers this program for **Waterdown residents only**." (The programme itself is described as "for low-income seniors and/or individuals with disabilities living in the **City of Hamilton**" — the city-wide framing with a Waterdown delivery agent.)
DISABILITY_HOOK: own page, verbatim eligibility — "Applicants must: Be a senior (65+) **or identify as a person with a disability** · Live on a low income (annual income of **$40,000 or less for an individual or $50,000 or less for a couple**) · Have no one in the household physically able to remove snow · Reside in the home throughout the winter months · **Not be receiving the City of Hamilton Snow Clearing Subsidy** · Live in Waterdown". Proof list: "a Notice of Assessment, **ODSP or CPP Disability statement, or Disability Tax Credit approval**."
AGES: the disability stream has **no age floor or ceiling** ("or identify as a person with a disability") — squarely in-population.
COST: **free**.
ROUTE: call 905-689-7880 or email admin@flamboroughconnects.ca to register as a client (or a volunteer). Season **November 1 to March 31**; volunteers clear sidewalk, windrow and path to the main door within 24 hours of a snowfall.
URLS: https://flamboroughconnects.ca/our-services/snow-angels/ — LOADED-OK 200 (body read) · https://flamboroughconnects.ca/our-services/ — LOADED-OK 200 (index, 14 service pages) · https://redbook.hpl.ca/node/41151
CONTACT: 163 Dundas Street East, Waterdown · 905-689-7880 · admin@flamboroughconnects.ca
CURRENCY_EVIDENCE: Red Book 41151 LAST_UPDATED **2026-02-09**; site carries a "2026 Rock-a-thon" page and a live 50/50 ticket banner.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: **PARTIALLY** — the pool has the programme (02 #64) but not the income test, not the Waterdown-only restriction, and not the mutual exclusion.
SUGGESTED_DISPOSITION: DEPTH (plus a cross-row interaction)
RATIONALE: The load-bearing new fact is the **mutual exclusion with `prog_hamilton_snow_clearing_subsidy`** — a family cannot hold both. That is an interaction we can only get right if we carry it. The ODSP/CPP-D/DTC proof list is also directly answerable.
SOURCE_SECTION: J2

### 7. Banyan Community Services — Grocer-Ease (grocery shopping and delivery)
KIND: community support service — personal grocery shopping and home delivery, charity
CATCHMENT: own page — "eligible seniors and adults with disabilities who live **within the City of Hamilton**". Red Book 401 AREAS_SERVED_AREA: "Hamilton".
DISABILITY_HOOK: own page, verbatim — "Grocer-Ease is a community support service for **eligible seniors and adults with disabilities** who live within the City of Hamilton." Red Book 401 ELIGIBILITY — "**Seniors and/or adults with disabilities.**" Banyan's stated mission for the stream: "To assist **seniors and adults with physical disabilities** live a safe, healthy and independent life in their own homes and community."
AGES: "adults" — no upper bound published; in-population for 18–65.
COST: "There is a service charge based on the amount of the grocery bill." Red Book: "Service fee chart available online." **Caregiver provision, quoted:** "If a client is in need of the service, but is not in charge of their finances, the program will work with **their caregiver** and shop for them and deliver. An extra charge is added to this service."
ROUTE: "Contact to register." 905-545-1175. Delivery Mon–Fri 8:30–16:30, not weekends or statutory holidays; "Services may be provided outside these parameters on a case-by-case basis." Shops at Fortinos, Metro, Sobeys, No Frills, Food Basics, Freshco, Shoppers Drug Mart.
URLS: https://banyancommunityservices.org/what-we-do/helping-adults/grocery-shopping-program-grocer-ease/ — LOADED-OK 200 (body read) · https://banyancommunityservices.org/page-sitemap.xml — LOADED-OK 200 (full page list, lastmod 2026-08-12) · https://redbook.hpl.ca/node/401
CONTACT: 688 Queensdale Ave E, Hamilton ON L8V 1M1 (Banyan corporate office) · 905-545-1175
CURRENCY_EVIDENCE: Red Book 401 LAST_UPDATED **2025-08-12**; Banyan's page-sitemap lastmod **2026-08-12**; programme running since **1986** per the page.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: NO — Banyan is carried as an org (`loc_banyan`) and its APSW programme is in the pool (08 #4/#10), but Grocer-Ease is absent and grocery delivery is a zero-coverage service class in the pool.
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A silent-truncation textbook case — the title is "Grocery Shopping Program" and the disability hook sits in the first sentence of the body. Also note ⚠ the page's funder line is **stale twice**: "Home and Community Care Support Services" (now Ontario Health atHome) and "United Way Halton & Hamilton" (now under UWGH per the standing fact).
SOURCE_SECTION: J2

### 8. St. Joseph's Home Care — Home Maintenance Program ⚠ AGE CONFLICT
KIND: fee-for-service home maintenance and repair at discounted rates, charity/health-system home-care provider
CATCHMENT: Red Book 5206 AREAS_SERVED_AREA "Hamilton".
DISABILITY_HOOK: own page — "This program is specially designed to meet the needs of **seniors and adults with disabilities** who are living independently in their own homes or apartments." Red Book 5206 ELIGIBILITY — "**Adults with permanent disabilities** or seniors ages 60 and older."
AGES: ⚠ **CONFLICT.** The own page's "Referral Process" says "**Clients must be 60 years of age or older to be eligible for this service.**" The Red Book reads the disability stream as an *alternative* to the 60+ stream; the own page reads 60+ as a hard gate on everyone. **If the own page is right, only 60–65 of our population qualifies.**
COST: "provided at **discounted rates**"; estimates available; **one hour minimum**; weekly/biweekly arrangements; automatic snow removal and grass cutting service.
ROUTE: 905-522-6887 ext. 2252 / vsheweli@stjhc.ca, Mon–Fri 8:30–16:00. Services: minor plumbing/electrical/carpentry · heavy cleaning incl. fridge and stove · organising closets, basements, garages · **snow removal** · landscaping (grass cutting, shrub trimming, gardening) · move/downsizing prep.
URLS: https://www.stjosephshomecare.ca/client-services/help-at-home/home-maintenance — LOADED-OK 200 (body read) · https://redbook.hpl.ca/node/5206
CONTACT: 905-522-6887 ext. 2252 · vsheweli@stjhc.ca
CURRENCY_EVIDENCE: Red Book 5206 LAST_UPDATED **2026-04-30**. ⚠ The own page's funding line names "Home and Community Care Support Services (HCCSS)" — a body renamed **Ontario Health atHome**; the page footer reads "Copyright © 2013". Directory-dated, not page-dated.
FINDER_CONFIDENCE: medium — the service is running; the age gate is unsettled and it decides whether this is in our population at all.
ALREADY_CARRIED: NO. St. Joseph's Home Care is not in the inventory as an org; the pool reaches it only via Gwen Lee supportive housing (01 #17).
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Settle the 60+ gate by phone before shipping. If the disability stream really is age-free this is a strong `snow_or_yard_assistance` / `homemaking_support` answer for under-65 adults with permanent disabilities; if not, it is a seniors row and out of scope.
SOURCE_SECTION: J2

### 9. Glanbrook Community Services — Foot Care Clinic
KIND: preventive foot-care clinic run by a nurse practitioner, charity
CATCHMENT: Red Book 13611 AREAS_SERVED_AREA "Hamilton"; clinic held at the GCS office in Binbrook.
DISABILITY_HOOK: Red Book 13611 ELIGIBILITY, verbatim — "Open to adults who are **unable to otherwise access footcare due to physical, mental, or financial limitations.** Some restrictions apply."
AGES: "adults".
COST: not published on the page (NO FEE STATED — the Red Book FEES field is unset for this record).
ROUTE: appointment only, first-come first-served; call 905-692-3464 or email Carole Taylor a few weeks in advance; new clients complete a health assessment form; confirmation call a week before.
URLS: https://glanbrookcommunityservices.ca/services/foot-care-clinic/ — LOADED-OK 200 (body read) · https://redbook.hpl.ca/node/13611
CONTACT: 4280 Binbrook Rd, Binbrook ON L0R 1C0 ("The office is wheelchair accessible") · 905-692-3464 · carole@glanbrookcommunityservices.ca
CURRENCY_EVIDENCE: ⚠ **SOFT.** The own page's posted schedule is **2025 dates only** (Feb 18, Apr 15, Jun 17, Aug 19, Oct 21, Dec 9 2025) with no 2026 schedule published, against a Red Book LAST_UPDATED of **2026-02-12**. The related "In-Home Foot Care" referral is marked "**Currently unavailable**" on the sibling page.
FINDER_CONFIDENCE: medium — clearly a real service, currency of the 2026 schedule unproven.
ALREADY_CARRIED: NO
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: **My disability-keyword regex missed this line and the manual read caught it** — "physical, mental, or financial limitations" contains no disability keyword. This is the strongest single argument in the sweep for the critic's S2 method fix: even a hook-keyword net over the eligibility prose under-recalls; the prose must be read.
SOURCE_SECTION: J2

### 10. VON Hamilton — six further hooked service lines (a depth block, not six rows)
KIND: home nursing, telephone assurance, volunteer visiting, hospice/palliative, adult day
CATCHMENT: as record 1 above.
DISABILITY_HOOK: quoted per line —
 · **Nursing at Home** (10221): "**Seniors and persons with disabilities**, or convalescing persons requiring home nursing support." ROUTE: "Get a referral from **Ontario Health atHome by calling 905-523-8600**." 905-529-0700. Fees vary.
 · **Telephone Assurance** (25701): "**Seniors and people with disabilities living alone.**" Free.
 · **Volunteer Visiting** (25706): "Persons coping with isolation, elderly, or those **with disabilities** living alone in their own home, with no or non-supportive relatives and an inadequate social support system. **Anyone can make a referral.**" Free.
 · **Hospice or Palliative Volunteer Visiting** (10226): "open to all Hamilton residents who are living with a life-threatening illness"; volunteers offer "**respite support for caregivers**". Free.
 · **Specialized Palliative Care Services and Programs** (10296): "People facing a life-threatening illness." Free.
 · **Adult Day Program** (25721): "Older adults **over 55 years old** who are living with long-term health conditions." Daily fee. — WEAK HOOK, seniors-framed.
AGES: as quoted per line; the Adult Day Program is the only age-gated one (55+).
COST: as quoted per line.
ROUTE: 905-529-0700 (core services) / 905-523-1055 (respite, caregiver, adult day).
URLS: each line's von.ca/en/von-care/… page is listed on its Red Book record; https://von.ca/en/site/hamilton — LOADED-OK 200
CONTACT: 414 Victoria Ave N, Hamilton ON L8L 5G8 · 905-529-0700 · Mon–Fri 8:30–16:30
CURRENCY_EVIDENCE: all VON Hamilton records LAST_UPDATED **2026-04-23**.
FINDER_CONFIDENCE: high on existence and eligibility; medium on fees (mostly "contact for details").
ALREADY_CARRIED: NO for all six.
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: **12 VON Hamilton service lines exist; the pool captured 4.** These six do not each need a row, but the free ones (telephone assurance, volunteer visiting) are exactly the low-salience supports a caregiver never finds, and Nursing at Home carries the OH atHome referral number.
SOURCE_SECTION: J2

### 11. Good Shepherd Centres — Non-Profit Homes (Hamilton)
KIND: non-profit / supportive rental housing, charity
CATCHMENT: Red Book 5146 AREAS_SERVED_AREA "Hamilton".
DISABILITY_HOOK: Red Book 5146 ELIGIBILITY, verbatim — "Open to all low income applicants, as well as those who have been homeless, **who are living with a mental illness and/or physical disabilities**, street youth, victims of domestic violence, the frail elderly, and individuals living with HIV/AIDS."
AGES: not published.
COST: FEES_FEE = "Service" (rent; no figure published in the record).
ROUTE: 905-525-5188.
URLS: https://goodshepherdcentres.ca/services/good-shepherd-non-profit-homes-hamilton/ — record URL, not independently loaded by me · https://redbook.hpl.ca/node/5146
CONTACT: 905-525-5188
CURRENCY_EVIDENCE: Red Book LAST_UPDATED **2025-09-15**.
FINDER_CONFIDENCE: medium — record-sourced only; I did not load the own page.
ALREADY_CARRIED: NO. The pool carries Good Shepherd's Barrett Centre (02 #38) and Youth Community Mental Health (02 #39 / 04 #15) — both crisis/mental-health, not housing.
SUGGESTED_DISPOSITION: DEPTH
RATIONALE: A `rgi_housing_registry`-adjacent supply the Access to Housing row does not name. Worth one own-page load before shipping.
SOURCE_SECTION: J2

### 12. Flamborough Connects — In-Home Help (a ROUTING page, and it is STALE)
KIND: information-and-referral page, charity
CATCHMENT: Flamborough (Waterdown, Carlisle, Freelton, Millgrove, Lynden, Greensville, Rockton, Beverly).
DISABILITY_HOOK: own page, verbatim — "Services to help individuals and families who are **frail, elderly or disabled** remain independent and in their own homes."
AGES: not published.
COST: n/a (referral page). Names three PRIVATE fee-for-service home-care firms with an explicit disclaimer: "**Flamborough Connects does not recommend or endorse the work of any private companies.**"
ROUTE: n/a
URLS: https://flamboroughconnects.ca/in-home-help/ — LOADED-OK 200 (body read)
CONTACT: 905-689-7880
CURRENCY_EVIDENCE: ⚠ **STALE.** It calls the Ontario Home and Vehicle Modification Program a programme of the "**Ministry of Community and Social Services**" (renamed MCCSS) and names "**Home and Community Care Support Services**" (renamed **Ontario Health atHome**) as the assessment body, with the parenthetical "(Previously known as LHIN…)" — i.e. it was updated once for the LHIN→HCCSS change and not again for HCCSS→OH atHome.
FINDER_CONFIDENCE: high that the page says this; low that the routing is current.
ALREADY_CARRIED: NO
SUGGESTED_DISPOSITION: OUT-OF-SCOPE (as a row) — record as routing knowledge with a currency warning.
RATIONALE: Recorded for two reasons. (1) It names the **Ontario Home and Vehicle Modification Program**, which the critic measured at `vehicle modification` = **0** across the whole pool — a genuine provincial-tier gap this local page surfaced. (2) It is a live instance of a stale-routing page a caregiver would act on.
SOURCE_SECTION: J2

### 13. VERIFIED ABSENCE — no epilepsy record anywhere in Hamilton's own community-information index
KIND: absence
CATCHMENT: Hamilton (the Red Book's whole coverage).
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE (absence record).
AGES: n/a · COST: n/a · ROUTE: n/a
URLS: the Red Book open-data export — `https://services.arcgis.com/rYz782eMbySr2srL/arcgis/rest/services/Red_Book_of_Community_Information/FeatureServer/13` (the complete 5,508-row pull, re-grouped locally to 1,563 records)
CONTACT: n/a
CURRENCY_EVIDENCE: the export's own mirror was last modified 2026-08-17; 1,005 records carry a 2026 LAST_UPDATED stamp.
FINDER_CONFIDENCE: high **for the export**, medium for the live index.
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: **METHOD: local case-insensitive regex `epilep` across every field of all 1,563 grouped records → 0 matches.** This is a complete enumeration of the export, not a paginated search, so no cap applies. ⚠ **SCOPE THE ABSENCE:** the export is a **subset** of the live index (HPL's 2018 announcement says "more than 4,000 records"; `Rygiel Supports` and `Woodview` are both missing from it although both plainly serve Hamilton), and `redbook.hpl.ca/search` sits behind a Sucuri human-verification interstitial I did not attempt to defeat. So the honest claim is: **absent from the Red Book open-data export**, not "absent from the Red Book". Same method, same caveat, for `cerebral palsy` · `spina bifida`/`hydroceph` · `muscular dystroph` · `sickle cell`/`thalassem` · `crohn`/`colitis` · `congenital heart` · `rare disease`/`rare disorder` — **all 0**.
SOURCE_SECTION: J1

### 14. Rygiel Supports — the agency publishes NO service list (recorded so nobody re-sweeps it)
KIND: negative result / method note
CATCHMENT: Hamilton (as carried).
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — there is no service page to quote.
AGES / COST / ROUTE: not published anywhere on the agency's own site.
URLS: `https://rygiel.on.ca/sitemap.xml` — **DNS does not resolve** (curl exit 000; the domain in the critic-era notes is wrong) · `https://rygiel.ca/wp-sitemap.xml` — **LOADED-OK 200** · `https://rygiel.ca/page-sitemap.xml` — **LOADED-OK 200**, 33 pages, **no services section**: home, who-we-are (+ image gallery ×12, accountabilities, meet-our-team), latest-news, events, resources, opportunities, contact-us, donate ×2, show-your-support, corporate-partners, accessibility, new-era, login, terms, privacy, two template stubs.
CONTACT: via rygiel.ca/contact-us/ (not loaded)
CURRENCY_EVIDENCE: page-sitemap lastmod **2026-07-20**; events sitemap lastmod **2026-07-16** — the org is plainly live and active.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: YES as an org (`loc_rygiel_supports`).
SUGGESTED_DISPOSITION: ABSENCE (of a service list, not of the agency)
RATIONALE: Rygiel returns **0 of 1,563** Red Book records AND publishes no service pages of its own. **METHOD: sitemap enumeration of the live host, not a keyword search.** Any Rygiel depth must come from DSOHNR, Passport, or a phone call. Also flags an unexplored page — `rygiel.ca/new-era/` — which may be a rebrand or programme relaunch worth one load.

### 15. Flamborough Connects — Seniors Social Connection Program: QUIETLY ENDED, live-looking page
KIND: ended programme (recorded per the brief's "what good looks like")
CATCHMENT: Flamborough.
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — seniors-framed throughout.
AGES: seniors · COST: was free
ROUTE: n/a
URLS: https://flamboroughconnects.ca/our-services/seniors-social-connection-program/ — **LOADED-OK 200**, still linked from the live services index.
CONTACT: 905-689-7880 · admin@flamboroughconnects.ca · 163 Dundas Street East, Waterdown
CURRENCY_EVIDENCE: the page states its own end — "**THIS PROGRAM IS CURRENTLY PAUSED** … At this time, the Seniors Social Connections Program is **not currently being offered as funding for the initiative has concluded**." Funder named: the **Province of Ontario's Seniors Community Grant**.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: NO
SUGGESTED_DISPOSITION: OUT-OF-SCOPE (seniors-only)
RATIONALE: Out of our population, so not a row — but it is a clean instance of the shape the brief hunts (a programme that has ended behind a live-looking page) and of a **grant-funded programme whose funding concluded**, which is the failure mode to expect across the four remaining areas.

---

*(JOB 1 candidate records — the condition-specific associations and the Epilepsy South Central
Ontario currency verdict — are appended below once the declared sub-agent returns.)*
