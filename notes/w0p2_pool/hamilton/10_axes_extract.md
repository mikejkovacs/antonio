# Hamilton W0P2 — FINDER 10 — STRUCTURED EXTRACT
STATUS: COMPLETE 2026-08-19 (written early per brief; re-saved as work proceeded)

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
URLS: https://glanbrookcommunityservices.ca/services/meals-on-wheels-hot/ — LOADED-OK 200 (body read) · https://glanbrookcommunityservices.ca/services/ — LOADED-OK 200 (full services index, 9 lines) · https://glanbrookcommunityservices.ca/services/meals-on-wheels-frozen/ — the critic's record · https://redbook.hpl.ca/node/2061 · ⚠ the three subsidy documents ("Learn More about the Subsidization Process", "Subsidy Application", and the menu) are **Adobe Acrobat cloud viewer links** (`https://acrobat.adobe.com/id/urn:aaid:sc:VA6C2:…` ×3) — **JS-only**, no direct PDF route; a verifier will need a browser to read the actual income thresholds.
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
COST: **"Good Shepherd Square offers rental units at 20% below the average market rental costs"** (own page). Red Book FEES_FEE = "Service".
ROUTE: own page — "To apply for housing please **download the application form** (APPLICATION FOR HOUSING — GOOD SHEPHERD NON-PROFIT HOMES) and **fax it to 905.525.2366** or mail to: Good Shepherd Non-Profit Homes, 15 Ray Street, Box A1, Hamilton ON L8R 2X5." **A separate application from the City's Access to Housing registry** — i.e. a door a family will miss if they only join the municipal waitlist.
URLS: https://goodshepherdcentres.ca/services/good-shepherd-non-profit-homes-hamilton/ — **LOADED-OK 200** (body read, 2026-08-19) · https://redbook.hpl.ca/node/5146
CONTACT: **15 Ray Street North, Hamilton ON L8R 2X5** · **905-525-5188** · fax 905-525-2366 · Director of Tenant and Housing Services: **Jillian Bennett** (all from the own page)
CURRENCY_EVIDENCE: own page footer "**© 2026 Good Shepherd**", live application form link and named current director; Red Book LAST_UPDATED **2025-09-15**.
FINDER_CONFIDENCE: **high** (upgraded — own page loaded and it corroborates the eligibility).
ALREADY_CARRIED: NO. The pool carries Good Shepherd's Barrett Centre (02 #38) and Youth Community Mental Health (02 #39 / 04 #15) — both crisis/mental-health, not housing.
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The own page states the population plainly — "**Tenants are typically those with mental or physical disabilities** and victims of domestic violence" — and names **nine Hamilton housing sites**: Brennan House · Emmaus Place · Taylor Apartments · Aberdeen Avenue · Mathias Place · Emmanuel House · John Street North · Simcoe Street · Good Shepherd Square. Directly relevant to 01 #15's VERIFIED ABSENCE (Hamilton's social-housing waitlist has **no** disability priority category): this is disability-oriented supportive-housing supply reached by a **separate application**, which is exactly what a family denied a municipal priority needs to know.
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

### 16. Lynwood Charlton Centre — Forest Avenue Program (youth DUAL DIAGNOSIS out-of-home respite)
KIND: live-in treatment / out-of-home respite for youth with a dual diagnosis, MCCSS-funded charity
CATCHMENT: Red Book 34646 AREAS_SERVED_AREA "Hamilton".
DISABILITY_HOOK: Red Book 34646 ELIGIBILITY, verbatim — "Open to all **youth ages 10 to 18 with a dual diagnosis**." Description: "The Forest Program serves youth ages 10 to 18 with a **dual diagnosis** and is part of the service array available through the **Guiding Partnerships and Solutions (GPS) Program**. Provides **out of home respite for the youth and their families** and provides services to help develop and support the capacity of youth to reside within their own family homes."
AGES: own page, "Program Details" block — "**Ages: 10-18 years**". Squarely in-population.
COST: own page — "**Fees: Free**".
ROUTE: "Referrals to the Forest Avenue Program are made through **Contact Hamilton**" — 905-570-8888 / info@contacthamilton.ca; a body we already carry (`loc_contact_hamilton`).
SIZE AND MODEL (own page): "a **6-bed**, intensive out of home treatment program for youth aged 10-18". Respite is "**Short-term stays designed to prevent burnout for families** · Consistent, scheduled breaks tailored to each family's needs". Staffing: "Child and youth workers, **on site Occupational Therapist**, and collaboration with consultative resources such as a nurse practitioner and social worker". Frequency: "**Each famil[y] receive[s] services 1x/month on a rotating basis.**" School: "We will support children attending their current school placement."
⚠ **NAME CHANGE, worth carrying:** the Red Book calls the parent service array the "**Guiding Partnerships and Solutions (GPS) Program**"; the own page calls it the "**Children with Complex Needs Partnership**" service array. Same array, two names live in two current sources.
URLS: https://www.lynwoodcharlton.ca/live-in-treatment/forest-avenue — **LOADED-OK 200** (body read, 2026-08-19) · https://redbook.hpl.ca/node/34646
CONTACT: **135 Forest Ave, Hamilton ON L8N 1X6** · **905-527-3396** (own page, Location block)
CURRENCY_EVIDENCE: Red Book 34646 LAST_UPDATED **2026-05-06**; own page live with current programme details, bed count and staffing model.
FINDER_CONFIDENCE: **high** (upgraded — own page loaded, every field corroborated).
ALREADY_CARRIED: NO. Lynwood Charlton is carried only as `loc_lynwood_charlton` [intake_routing] and as the CYMH Lead Agency (04 #12) / CSP host (04 #6). **This service line is absent, and so is the whole GPS programme.**
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Two zero-coverage axes at once — **dual diagnosis in children/youth**, and **free out-of-home respite for a family**, on the `respite_provider` cell that 06 #18 left in a bad state (respiteservices.com dead, supportyourway.ca unreachable). It was invisible to the sweep because the title is a street name.
SOURCE_SECTION: J2 (found by extending the target-population enumeration past my assigned condition list)

### 17. The amputation axis — checked, and it is COVERED at the provincial tier (no local row)
KIND: axis check / negative result
CATCHMENT: War Amps records carry AREAS_SERVED_AREA "**Ontario**", HQ 2827 Riverside Dr., Ottawa.
DISABILITY_HOOK: (quoted, for the record) Child Amputee Program — "Open to Canadian **children under 18 years old who are born without a limb or have lost a limb** due to an accident or medical causes"; the service includes "**financial assistance for artificial limbs**, regional seminars, advocacy and peer support."
AGES: <18 (CHAMP) and adult (Adult Amputee Program).
COST: None; "Registration required."
ROUTE: 1-800-267-4023 / online enrolment form.
URLS: https://www.waramps.ca/ways-we-help/child-amputees/ — record URL · https://redbook.hpl.ca/node/32886 (+ 32891, 32896, 32901, 32906)
CONTACT: 1-800-267-4023 · 1-866-235-0350
CURRENCY_EVIDENCE: Red Book LAST_UPDATED 2025-12-08.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: **YES at the provincial tier** — `notes/provincial_funder_register.md` returns 5 matches for War Amps/amputee. `data/programs.csv` and `data/local_resources.csv` return **0** for `amput`, which is correct: there is **no Hamilton chapter, office or named Hamilton programme** — all five War Amps records are Ontario-wide from an Ottawa address.
SUGGESTED_DISPOSITION: OUT-OF-SCOPE (provincial, no Hamilton presence — the scoping rule applied)
RATIONALE: Recorded so the next area does not re-sweep it, and as a worked example of the scoping rule: a real, valuable, disability-specific financial benefit that is nonetheless **not a local row**.
SOURCE_SECTION: J1 (axis extension)

---

# JOB 2, PART B — the SILENT SET, measured index-wide

**The measurement that generalises S2.** Of the 1,563 records, **153 carry a disability hook in
their ELIGIBILITY prose**, and **56 of those 153 (37%) have NO disability keyword anywhere in
their name, their AIRS classification, OR their target-population tag.** A keyword-driven sweep
of a community index — however the keywords are applied — is structurally blind to **more than a
third** of the disability-relevant records in it. **That number is the transferable finding for
Peel, York and Simcoe.** Method: regex over the complete grouped export; hook net applied to
ELIGIBILITY only, keyword net applied to NAME + CLASSIFICATIONS_TERM_NAME + CLASS_TARGET_POP_NAME.

I read all 56. Most resolve to rows the pool already holds (Fare Assist, Snow Clearing Subsidy,
Special Supports, RCF Subsidy, Home Management, ADP, Able Sail, the adult day programmes, the
CNIB lines, COAST…) — which is itself reassuring. **Nine are new**, and one of them closes a
residual the critic recorded as unresolvable.

### 18. Stoney Creek Seniors Outreach Services — the FIFTH former-municipality body (closes critic S7's residual)
KIND: community support services, charity — the Stoney Creek counterpart to Ancaster/Dundas/Glanbrook CS and Flamborough Connects
CATCHMENT: Red Book 2236 ELIGIBILITY, verbatim — "Seniors and people with disabilities who live in **Stoney Creek and Winona**."
DISABILITY_HOOK: **confirmed by TWO independent sources, which matters because the title says "Seniors".** (a) Red Book record — "Seniors and **people with disabilities** who live in Stoney Creek and Winona." (b) The org's **own** Our Services page, verbatim — "**Seniors and disabled residents must register with SOS to make use of our services.**" and "Senior residents **and disabled residents** are offered a number of services to accomplish that goal." ⚠ Read carefully: the own page's history paragraph says "we assist senior residents **60 years of age and older**" — that 60+ figure attaches to the *seniors* stream; the **disabled-residents clause is separate and carries no age gate**, in both sources. (Contrast #5 Dundas, where the own page silently dropped the clause — here it holds up.)
AGES: not published; the disability stream is **not age-gated** in the eligibility prose.
WHAT IT ACTUALLY DOES (record page, verbatim): "Non-profit community organization that assists **seniors and disabled persons** to remain independent and in their homes. Services include: **Transportation services** — volunteer drivers will provide transportation to medical appointments, shopping, hair appointments, etc. **within the Greater Hamilton Area**; **Household services** — assistance with **minor home repairs, yard work, or housekeeping**; **Snow removal**." AIRS classifications: Non-Emergency Medical Transportation · Senior Ride Programs · Housekeeping Assistance · **Residential Snow Shovelling** · Yard Maintenance.
COST: "Fee: Service — **fees vary by service, contact for details**."
ROUTE: "**Registration is required** to make use of services, contact for registration information. **Transportation must be booked two days in advance.**" Office hours **Mon–Fri 9:00–12:00** only.
FEE MECHANIC (own page): transportation and snow removal are "provided on a **pre-determined reimbursement fee set by SOS**" — a volunteer-reimbursement model, not a market rate. "A reimbursement fee is pre-determined based on the loc[ation]." Yard work, housekeeping and minor home repairs are **information/referral only**, not delivered services — a distinction the Red Book record blurs.
URLS: **https://redbook.hpl.ca/node/2236 — LOADED-OK 200** (individual record pages are not behind the WAF; full record read 2026-08-19) · **http://seniorsoutreach.net/ — LOADED-OK 200** · **http://seniorsoutreach.net/pagefiles/aboutus.html — LOADED-OK 200** (the Our Services page; source of the disability quotes) · **http://seniorsoutreach.net/pagefiles/contact.html — LOADED-OK 200** · ⚠ **`https://seniorsoutreach.net/` returns curl exit 000 — the site is HTTP-ONLY, no TLS.** Store the `http://` URL or it will read as a dead link on the next freshness pass. (DNS resolves fine: 107.180.46.162.)
CONTACT: **777 Highway #8, Stoney Creek ON L8E 5J4** (the Red Book renders the same address as "777 Hamilton Regional Rd 8", at the **Stoney Creek Municipal Service Centre**) · **905-643-1919** · **seniorsoutreach608@gmail.com** · office **Mon–Fri 9:00–12:00, excluding holidays** — from the own contact page and the record page, agreeing.
CURRENCY_EVIDENCE: Red Book record page states "**Last Full Update: April 7, 2026**". ⚠ The org's own site is dated "**©2016**" and is a three-page static site — **currency rests entirely on the Red Book's April 2026 full update**, exactly the softness pattern flagged for Epilepsy SCO. Founded **1990** by the late William Mitchell; funders named on the site: **City of Hamilton**, Winona Men's Club, volunteers.
FINDER_CONFIDENCE: **high** on the entity, catchment, eligibility, services, route, address, phone, email and hours — all corroborated across two independent loaded sources. **Medium on currency** (the org's own site is stale; the dated evidence is third-party).
ALREADY_CARRIED: NO — and the pool has **nothing** under this name.
SUGGESTED_DISPOSITION: SHIP
CROSS-ROW NOTE: it delivers **snow removal** and **household/yard help** — the same needs as `prog_hamilton_snow_clearing_subsidy` and Flamborough's Snow Angels, on a **third** delivery footprint (Stoney Creek + Winona). Together with 03 #26 ("community snow-removal bodies named by the City (3)") this looks like a coherent city-wide patchwork the pool has only ever seen in pieces — worth assembling once.
RATIONALE: **This directly answers critic S7.** S7 said each of Dundas, Ancaster, Glanbrook and Flamborough "has a community-services body in the pool", while **Stoney Creek** carried only HBIA, a soccer club and Trans-Cab. Stoney Creek has a community-support body too, with a disability clause in its eligibility, and the sweep missed it **because its title says "Seniors"** — the exact failure the seniors-framed carve-out in my brief warns about. Verify contact + currency, then ship.
SOURCE_SECTION: J2-B

### 19. Hamilton Police Service — Text with 911 (T9-1-1)
KIND: municipal emergency-services accessibility programme
CATCHMENT: Red Book 6306 AREAS_SERVED_AREA "Hamilton" (Hamilton Police Service jurisdiction).
DISABILITY_HOOK: verbatim — "**The deaf, deafened, hard of hearing, or speech impaired (DHHSI) community** in Canada; must have an active wireless subscription and a 3G, 4G, or GSM cell phone meeting minimum requirements."
AGES: none.
COST: "**no fee for service**; an active wireless subscription is required."
ROUTE: "**Pre-registration with a wireless service provider is a prerequisite** to access this service." — i.e. you must register BEFORE an emergency; a family that has not registered cannot use it when they need it. Instructional videos in **ASL** at textwith911.ca.
URLS: **https://redbook.hpl.ca/node/6306 — LOADED-OK 200** (full record read 2026-08-19) · https://hamiltonpolice.on.ca/report-crime/text-9-1-1 — the Service's own page, **not loaded** · `www.textwith911.ca` — the national T9-1-1 site named by the record, **not loaded**
CONTACT: Hamilton Police Service **Central Station, 155 King William St, Hamilton ON L8R 1A7** · open **Mon–Sun, 24 hours** · hamiltonpolice.on.ca
CURRENCY_EVIDENCE: record page states "**Last Full Update: March 13, 2026**". AIRS classification: **911 Services**.
FINDER_CONFIDENCE: medium-high — every field from a loaded record page; the Service's own page still needs one load to confirm the programme is live on Hamilton's side.
ALREADY_CARRIED: NO. `text with 911` / `T9-1-1` returns **0** across the entire pool.
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A zero-coverage axis nobody named: **emergency access for deaf and speech-impaired people**. The pre-registration requirement is the whole point of carrying it — it is only useful if a family sets it up in advance, which is exactly the kind of unasked-for thing worth surfacing.
SOURCE_SECTION: J2-B

### 20. Salvation Army Lawson Ministries — D.A.R.E. (Determined Adults Reading and Education)
KIND: free one-to-one adult literacy/numeracy/computer tutoring for adults with developmental disabilities, charity
CATCHMENT: Red Book 12666 AREAS_SERVED_AREA "Hamilton".
DISABILITY_HOOK: verbatim — "Open to **adults with a developmental disability**." Description: "individualized one-on-one lessons for adults with developmental disabilities looking to learn and enhance skills in **reading, math, computers, or spelling**."
AGES: adults.
COST: **None** (FEES_FEE = None).
ROUTE: "Contact the program manager for information about joining the program or becoming a volunteer." 905-527-6212.
URLS: https://lawsonministries.org/our-services/d-a-r-e-and-learning-for-life/ — record URL, not independently loaded · https://redbook.hpl.ca/node/12666
CONTACT: **533 Main St E, Hamilton ON L8M 1H9** · 905-527-6212
CURRENCY_EVIDENCE: Red Book 12666 LAST_UPDATED **2026-02-02**.
FINDER_CONFIDENCE: medium-high
ALREADY_CARRIED: **The ORG is carried** (`loc_lawson_ministries`, The Salvation Army Lawson Ministries Hamilton) — **this service line is not.** Textbook S2 shape: a carried multi-service agency whose service list was never walked.
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Free adult education for people with a developmental disability is a rare, concrete thing to offer, and the URL slug names a second programme ("**and Learning for Life**") the record does not describe — worth one page load to catch both.
SOURCE_SECTION: J2-B

### 21. De dwa da dehs nye>s Aboriginal Health Centre — Wheels for Seniors (medical transportation)
KIND: free non-emergency medical transportation, Indigenous health centre
CATCHMENT: "Clients can be picked up and dropped off to any medical appointments within **Hamilton, Niagara, Haldimand, and Brant** areas." Red Book AREA "Hamilton".
DISABILITY_HOOK: verbatim — "Open to all Indigenous seniors, those with **early on-set aging**, and those with **complex physical disabilities**."
AGES: not age-gated for the disability stream (the "early on-set aging" clause exists precisely to reach people below the seniors threshold).
COST: **None**.
ROUTE: "Call **905-544-4320 x234 or x212 at least 48 hours prior** to the appointment to book a ride. Drivers will connect directly with clients regarding time and location."
URLS: https://aboriginalhealthcentre.com/wheels-for-seniors-medical-transportation/ — record URL, not independently loaded · https://redbook.hpl.ca/node/12981
CONTACT: **678 Main St E, Hamilton ON L8M 1K2** · 905-544-4320
CURRENCY_EVIDENCE: Red Book 12981 LAST_UPDATED **2026-02-17**.
FINDER_CONFIDENCE: medium-high
ALREADY_CARRIED: **The ORG is in the pool** (02 #68, Healthy Living Department incl. FASD) — **this transportation line is not.** S2 shape again.
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The `specialized_transit` cell for an Indigenous family is a different door from DARTS, it is free, and the eligibility explicitly reaches under-65 people with complex physical disabilities despite the "Seniors" in the title. Another seniors-framed title hiding an in-population clause.
SOURCE_SECTION: J2-B

### 22. HART Hub Hamilton — Hamilton Urban Core Community Health Centre
KIND: provincially-funded Homelessness and Addiction Recovery Treatment (HART) hub, delivered by a CHC
CATCHMENT: Red Book 41328 AREAS_SERVED_AREA "Hamilton".
DISABILITY_HOOK: verbatim — "**Adults 18+ who are navigating complex and overlapping challenges such as homelessness, substance use, mental health concerns**, and the need for social service supports." Named services include "**Mental health and addiction care, counseling, and supports**" and "**Bed-based inten[sive]**" treatment.
AGES: **18+**.
COST: **None**.
ROUTE: "**No appointment or ID required. Walk-ins and self-referrals are welcome.**" 905-522-3233.
URLS: https://hucchc.com/hart-hub — record URL, not independently loaded · https://redbook.hpl.ca/node/41328
CONTACT: **430 Cannon St E, Hamilton ON L8L 2C8** · 905-522-3233
CURRENCY_EVIDENCE: Red Book 41328 LAST_UPDATED **2026-07-23** — one of the freshest records in the whole export, consistent with a recently-stood-up provincial programme.
FINDER_CONFIDENCE: medium-high
ALREADY_CARRIED: NO — **and neither is the host body.** `urban core` returns **0** across the entire Hamilton pool and **0** in `data/local_resources.csv`. **Hamilton Urban Core Community Health Centre is a whole Hamilton CHC the sweep never reached**, alongside Compass and CSCHN which it did.
SUGGESTED_DISPOSITION: SHIP (the hub) + DEPTH (the CHC as an org row)
RATIONALE: The bigger find here is the **missing agency**, not the programme. A CHC is a primary-care door with wrap-around supports; the pool caught two of Hamilton's and missed this one. Also: "no appointment or ID required" is exactly the low-barrier detail a family in crisis needs.
SOURCE_SECTION: J2-B

### 23. PAWS (Progressive Animal Welfare Services) — Vet Care Subsidies
KIND: veterinary-cost subsidy with an explicit ODSP/CPP-Disability eligibility door, charity
CATCHMENT: verbatim — "Open to people who live in **Hamilton, Brant, Middlesex, or Waterloo counties**". Red Book AREA "Hamilton". (A regional body whose catchment includes Hamilton — IN scope per the brief.)
DISABILITY_HOOK: verbatim, from the eligibility list — "…who meet at least one of the following criteria: meet the CRA's low income cutoff criteria · be a resident of a temporary shelter · be a person in crisis, including homelessness, fleeing violence, temporary care in a medical facility (**including mental health**), addiction treatment in a residential facility · **receiving government assistance, including GIS, ODSP, CPP Disability, OW, OSAP**."
AGES: none.
COST: **None** (it IS the subsidy). Covers "spays/neuters, vaccinations, and parasite controls, as well as **essential and urgent medical care**".
ROUTE: "Application form is available online. **Proof of income and/or government assistance programs are required.** A pet owner may apply for a **maximum of two animals**, and a separate form is required for each animal."
URLS: **https://redbook.hpl.ca/node/41206 — LOADED-OK 200** (full record read 2026-08-19) · https://pawscanada.ca/vet-care-subsidies/ — the org's own page, **not loaded**
CONTACT: ⚠ **none published** — the record's contact block reads only "PAWS Website / Contact for information. / Website: pawscanada.ca". No phone, no address, no email. The route is the online form.
CURRENCY_EVIDENCE: record page states "**Last Full Update: December 18, 2025**". AIRS classification: **Veterinary Care Expense Assistance**.
FINDER_CONFIDENCE: medium — eligibility, catchment, route and fee confirmed from a loaded page; **contact fails the six-test bar** (test 5) because the body publishes none in this source.
ALREADY_CARRIED: NO. `PAWS` / `pawscanada` returns 0 across the pool, the repo, and `notes/provincial_funder_register.md`.
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: **ODSP-recipient auto-qualification is an explicit in-scope pattern in the brief** ("Income-based programs WITH a disability hook … an ODSP-recipient auto-qualification"). Vet costs are a real reason ODSP households lose a service animal or a companion animal; the axis has zero coverage anywhere in Antonio. Load the page for contact + current subsidy caps before shipping.
SOURCE_SECTION: J2-B

### 24. Farley Foundation — Subsidized Veterinary Services
KIND: province-wide veterinary-cost subsidy administered through veterinary clinics, charity
CATCHMENT: Red Book 6561 AREA "**Hamilton | Ontario**" — province-wide, applied for locally through your own vet.
DISABILITY_HOOK: verbatim eligibility list — "seniors receiving the Guaranteed Income Supplement (GIS) · **recipients of the Ontario Disability Support Payment (ODSP) or Canada Pension Plan Disability Payment (CPP Disability)** · Ontario Works (OW) recipients · persons with an annual household income of less than $25,000 · pets owned by care facilities for seniors."
AGES: none.
COST: **None** — "subsidizing the cost of **non-elective veterinary care** for their sick or injured pets."
ROUTE: ⚠ the mechanic that makes this worth carrying — "**Applications for funding must be made by veterinary clinics, not directly from pet owners.** Call your regular veterinarian."
URLS: https://www.farleyfoundation.org/ — record URL, not independently loaded · https://redbook.hpl.ca/node/6561
CONTACT: no phone or address published in the record (route is via your own vet).
CURRENCY_EVIDENCE: Red Book 6561 LAST_UPDATED **2025-12-12**.
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: NO — **0 hits in `notes/provincial_funder_register.md`**, so it is not covered at the provincial tier either. This is a genuine hole in the register, not just in Hamilton.
SUGGESTED_DISPOSITION: OUT-OF-SCOPE **as a Hamilton row** (province-wide, no Hamilton chapter) — **but ESCALATE to the provincial funder register**, which does not have it.
RATIONALE: The scoping rule says this is not a local row. It also says the provincial tier should already carry it, and the standing fact says the register is built — **it isn't carrying this one.** The "your vet applies, not you" mechanic is precisely the operational detail a family cannot guess.
SOURCE_SECTION: J2-B

### 25. Two more service lines at agencies the pool already carries (a depth block)
- **Hamilton and District Extend-A-Family — Buddy Program** (node 36676, LAST_UPDATED
  **2026-01-07**). ELIGIBILITY: "Open to all **youth with special needs**." Free. **1022 Barton St
  E, Hamilton ON L8L 3E4 · 905-383-2885.** Three streams described: Buddy Program (volunteer takes
  the child or teen on outings **6–8 hours each month**), **1:1 Buddy Program** ("For youth who
  wish to attend the ASD/Recreation group programs but do best with 1:1 support"), and a Virtual
  Buddy Program. **The respite hook is explicit: "the caregivers benefit from additional
  respite."** Apply via online form. ALREADY_CARRIED: the org is (`loc_extend_a_family`); this
  programme is not. SUGGESTED_DISPOSITION: **SHIP** — it is free 1:1 support and respite in one,
  on a cell (`respite_provider`) the pool left in a bad state at 06 #18.
- **L'Arche Hamilton — Day Program** (node 37336, LAST_UPDATED **2026-07-31**). ELIGIBILITY: "Open
  to all **adults with developmental disabilities**." "A day program in the **Creative Hands Art
  Studio** … candle making, painting, puzzles, pottery, music, and gathering for meals."
  **664 Main St E, Hamilton ON L8M 1K2 · 905-312-0162.** Fees vary. ALREADY_CARRIED: the org is
  (`loc_larche_hamilton`); this programme is not. SUGGESTED_DISPOSITION: **SHIP**.

### 26. Heritage Green Seniors Apartments — a disability door inside a "Seniors" building
KIND: rental housing
CATCHMENT: Hamilton (Stoney Creek).
DISABILITY_HOOK: Red Book 5641 ELIGIBILITY, verbatim — "Open to **individuals with disabilities** or adults 59 years of age or older."
AGES: the disability stream carries **no age floor** — the "or" is disjunctive.
WHAT IT IS (record page, verbatim): "Seniors' apartment building offering one and two bedroom apartments, as well as **apartments suitable for individuals with disabilities**." Part of the Heritage Green Seniors Complex / Heritage Green Long Term Care Centre. Open 24 hours.
COST: ⚠ **the load-bearing line** — "Fee: Service — **Rental rates are as directed by the City of Hamilton**, contact for details."
ROUTE: "**Call for information.**" Contact: **Fina Lizondro, Superintendent**.
URLS: **https://redbook.hpl.ca/node/5641 — LOADED-OK 200** (full record read 2026-08-19) · `hgseniorcare.ca` — own site, **not loaded**
CONTACT: **353 Isaac Brock Dr, Stoney Creek ON L8J 2J3** · **905-573-7177** · **info@hgseniorcare.ca**
CURRENCY_EVIDENCE: record page states "**Last Full Update: July 6, 2026**".
FINDER_CONFIDENCE: **medium-high** (upgraded — full record loaded; the City-rate relationship still needs confirming from the City side).
ALREADY_CARRIED: NO
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Two reasons, and the second is the bigger one. (1) The *shape*: a building named "Seniors Apartments" whose published eligibility opens a disability door with **no age floor** — a title-level seniors filter discards it. Same shape as #18 and #21. (2) **"Rental rates are as directed by the City of Hamilton"** means this is very likely a **City-administered rent-geared-to-income building** — which would put it inside the Access to Housing registry we already carry (`prog_hamilton_access_to_housing`), and it has **accessible units**. That matters against 01 #14/#15: Hamilton's waitlist has **no disability priority category**, but it does have a **Modified Unit Request form** (03 #20) — and this is a named building with units to request. Verify the City relationship before shipping; if confirmed, it belongs attached to the Access to Housing row, not as a standalone.
SOURCE_SECTION: J2-B

### 27. Checked and DISPOSED — the silent-set records that are NOT candidates
- **Advocacy Centre for the Elderly** (11801) — the eligibility does reach "younger persons with
  cognitive deficits or physical disabilities", but only those "**who reside in long term care or
  retirement homes**", and AREAS_SERVED_AREA is "**GTA**" from a **Toronto** address
  (55 University Ave). **OUT-OF-SCOPE: not Hamilton.**
- **Hamilton Occupational Health Clinic / OHCOW** (38316) — 21 Hunter St E, Hamilton, free. But
  its published exclusion list explicitly rules out our population's needs: "OHCOW does **not**
  address … **Disability Claims (such as CPP, STD, LTD, EI, ODSP)** … WSIB case management …
  Fitness for work or modified work determinations." **OUT-OF-SCOPE** — and the pool already
  carries the Hamilton & District Injured Workers' Group (02 #59) for that need.
- **Access Personal Support Ltd.** (10211) — a **private business** selling home support.
  OUT-OF-SCOPE per the brief.

---

# JOB 1 — the condition-specific axis (candidate records)

Verdicts and methods for all 24 conditions are in `10_axes_hunt.md` §1a.
**11 HAMILTON-LOCAL · 12 PROVINCIAL-ONLY · 4 NOT FOUND.**

### 28. Epilepsy South Central Ontario — CURRENCY **NOT HARDENED**; it stays soft
KIND: condition-specific charity — counselling, peer support, cognitive coaching, youth programme, camp
CATCHMENT: own site `/about/areas-served/` — "Halton Region, Peel Region, **Hamilton**, Brantford, Haldimand/Norfolk, Kitchener/Waterloo, Guelph, Cambridge". A body serving Hamilton **from outside it** (HQ 250-A Lakeshore Rd E, Mississauga) — in scope per the brief, but store CATCHMENT as the match, never address.
DISABILITY_HOOK: "**People with epilepsy and their families**" (hnhbhealthline 60584); "kids with epilepsy — **and their siblings**" (own site, Sunny Days Camp).
AGES: children, teens/young adults, adults — 0–65 served; a seniors stream exists but is not the door.
COST: not published per programme.
ROUTE: main 905-450-1900 · info@epilepsysco.org · **Hamilton-specific line 289-639-8393**.
URLS: `https://epilepsysco.org/` 200 · `/programs-services/` LOADED-OK · `/contact-us/` LOADED-OK · `/about/areas-served/` LOADED-OK · `epilepsyontario.org/agency/epilepsysco-halton-peel-hamilton/` LOADED-OK (the slug preserves the former name **Epilepsy Halton Peel Hamilton**) · hnhbhealthline **60584** LOADED-OK
CONTACT: 250-A Lakeshore Rd E, Mississauga ON L5G 1G9 · 905-450-1900 · **289-639-8393 (Hamilton)** · info@epilepsysco.org
CURRENCY_EVIDENCE: ⚠ **STILL ONLY THE THIRD-PARTY RECORD.** hnhbhealthline 60584 — "last completely updated **September 15, 2025**". The sub-agent hunted specifically for a 2025/2026 event, newsletter, annual report, CRA T3010, job posting, funder announcement or dated social post and **found none**; the org's own `/contact-us/` still shows "**© 2022**".
FINDER_CONFIDENCE: **high on existence, catchment and the Hamilton phone line; LOW on current operation.**
ALREADY_CARRIED: NO — `Epilep` returns **0** in `programs.csv` and `local_resources.csv`, and 0 across the whole Red Book export (extract #13).
SUGGESTED_DISPOSITION: **PHONE** (not SHIP)
RATIONALE: The critic asked for this to be hardened or refuted. **It is neither — it stays soft, and the honest answer is to say so.** Per my brief, "a phone number goes to the ledger rather than a row shipping on soft currency." **Ship nothing; put 289-639-8393 in `notes/phone_ledger.md`.** Two further facts that make the softness matter more, not less: (a) the export carries **zero** epilepsy records, so nothing corroborates locally; (b) the sub-agent's HNHB A–Z sweep found **no other epilepsy body sited in Hamilton** — Epilepsy Ontario is in Concord, Epilepsy Niagara serves Niagara. **If this org is dormant, Hamilton has no epilepsy body at all**, and that is itself the answer a caregiver needs.
SOURCE_SECTION: J1

### 29. SAM Aphasia Program — Good Shepherd Centres ⇒ SETTLES the critic's named thin spot
KIND: community aphasia programme (adult acquired-communication support), charity
CATCHMENT: hnhbhealthline 189495 — Hamilton.
DISABILITY_HOOK: an aphasia programme; the population is people with acquired communication impairment after stroke or brain injury (quote to be lifted verbatim at build from 189495 / the Good Shepherd own page).
AGES: adult.
COST / ROUTE: per the record and the own page.
URLS: hnhbhealthline **189495** LOADED-OK · `goodshepherdcentres.ca` own programme page LOADED-OK
CONTACT: via Good Shepherd Centres (905-528-3655 is the SAM/Steps-to-Health switchboard in the Red Book).
CURRENCY_EVIDENCE: live hnhbhealthline record + a live own page on a site whose footer reads "© 2026 Good Shepherd" (confirmed by me at extract #11).
FINDER_CONFIDENCE: medium-high.
ALREADY_CARRIED: NO. `aphasia` greps to **0** across the entire pool — the critic's own measurement.
SUGGESTED_DISPOSITION: SHIP
RATIONALE: **The critic explicitly named "adult acquired-communication support (aphasia/stroke peer programmes)" as a candidate thin spot it could NOT establish either way and asked for one targeted sweep. This is that sweep's answer, and it is positive.** It also sits at Good Shepherd — an agency already in the pool whose service list nobody had walked, so it is a JOB 1 and JOB 2 find at once.
SOURCE_SECTION: J1

### 30. March of Dimes Canada — Hamilton Young Stroke Survivors
KIND: peer support group for **younger** stroke survivors, national charity delivered locally
CATCHMENT: Hamilton (hnhbhealthline 181070).
DISABILITY_HOOK: stroke survivors — and the "**Young**" in the name is the point: it self-selects the under-65 population Antonio serves.
AGES: younger adults (the group exists precisely because the default stroke cohort is 65+).
URLS: hnhbhealthline **181070** LOADED-OK
CURRENCY_EVIDENCE: live hnhbhealthline record.
FINDER_CONFIDENCE: medium-high.
ALREADY_CARRIED: NO. `After Stroke` and `Young Stroke` both grep to 0 in the repo. March of Dimes is carried only as `loc_modc_employment` (employment services).
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Our population bound is **0–65**, and stroke supports skew to seniors. A group explicitly for *young* survivors is unusually well-matched to who we serve. Note the relationship to Red Book 40641 (MODC **After Stroke**, AREA Hamilton) — establish at build whether this group IS the Hamilton delivery of After Stroke or a separate offering.
SOURCE_SECTION: J1

### 31. Hamilton-Wentworth Stroke Recovery Association
KIND: local peer-support association, independent charity
CATCHMENT: Hamilton-Wentworth (the pre-amalgamation regional name — families still use it).
DISABILITY_HOOK: stroke survivors and their families (quote verbatim at build from 180518).
URLS: `hamiltonstrokerecovery.ca` LOADED-OK · hnhbhealthline **180518** LOADED-OK
CURRENCY_EVIDENCE: live own site + live hnhbhealthline record.
FINDER_CONFIDENCE: medium-high.
ALREADY_CARRIED: NO.
SUGGESTED_DISPOSITION: SHIP
RATIONALE: A genuinely **local** body (not a provincial charity's local tag) on an axis the pool measured at zero. With #29 and #30 this makes the stroke/aphasia axis three finds deep, from one targeted sweep.
SOURCE_SECTION: J1

### 32. Spinal Cord Injury Ontario — Hamilton and Region office
KIND: provincial charity **with a real Hamilton office**
CATCHMENT: "Hamilton and Region" (SCIO's own regional naming).
DISABILITY_HOOK: Red Book 38441 ELIGIBILITY, verbatim — "Adults **16 years and older, who have a physical disability that affects their mobility — and their families**." The "and their families" clause makes it caregiver-facing, not only care-receiver-facing.
AGES: **16+**.
COST: **None** (Red Book FEES_FEE = None).
URLS: `sciontario.org/contact-us/regions/` LOADED-OK (the regional office list — this is what makes it local) · `sciontario.org/services/` · hnhbhealthline **181015** LOADED-OK · Red Book **38441**
CURRENCY_EVIDENCE: Red Book 38441 LAST_UPDATED **2026-05-19** — the freshest condition-specific record in the entire export — plus a live regional-office listing.
FINDER_CONFIDENCE: high.
ALREADY_CARRIED: NO. `Spinal Cord` greps to 0 in both data files.
SUGGESTED_DISPOSITION: SHIP
RATIONALE: This is the clean case of the scoping rule resolving **in favour** of a local row: a provincial charity that has a staffed regional office with a Hamilton address. Contrast #34 (Scleroderma), where a Hamilton *head office* still does not make a local row.
SOURCE_SECTION: J1

### 33. Arthritis Society Canada — AREP (Arthritis Rehabilitation and Education Program), Hamilton
KIND: **OHIP-funded** occupational therapy and physiotherapy — a benefit, not a support group
CATCHMENT: hnhbhealthline 212759 — "Area Served: **Hamilton and area**". Red Book 41431 — "Burlington | Hamilton | Niagara".
DISABILITY_HOOK: Red Book 41431 — "Open to all with a **confirmed diagnosis of arthritis**."
AGES: not age-gated.
COST: Red Book, verbatim — "**None. Services are funded by OHIP.**"
ROUTE: 1-800-321-1433.
URLS: hnhbhealthline **212759** LOADED-OK · `arthritis.ca/support-education/local-support/arthritis-rehabilitation-education-program/` · Red Book **41431**
CURRENCY_EVIDENCE: hnhbhealthline 212759 updated **2026-04-08**; Red Book 41431 LAST_UPDATED **2026-03-18**. **Two independent dated sources four months apart** — the strongest currency on this axis.
FINDER_CONFIDENCE: high.
ALREADY_CARRIED: NO. `Arthritis` greps to 0 in both data files.
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The one condition-specific record that is *rehabilitation*, not peer support, and it is free at point of use because OHIP pays. Companion record: **McMaster Children's Hospital Rheumatology Clinic** (HAMILTON-LOCAL, own page LOADED-OK) covers **juvenile** arthritis — worth carrying as the paediatric door alongside AREP's adult one.
SOURCE_SECTION: J1

### 34. The two Hamilton-phone-number leads — one REFUTED, one CONFIRMED-but-still-not-a-row
KIND: method finding (and two dispositions)
**(a) Hemophilia Ontario — the South Central Ontario Region chapter is GONE. Lead REFUTED.**
The export publishes **905-522-2545**, a Hamilton exchange, against a provincial charity — the strongest available tell for a chapter. It is wrong. `hemophilia.on.ca` LOADED-OK states the org is "**headquartered in Toronto with outreach across all of Ontario**", and its contact page shows **905-522-2545 belongs to a named staff member (Luke Chasse) who is leaving in August 2026** — a personal desk line, not a chapter office. Wayback CDX for `hemophilia.on.ca/*region*` returns captures only from **1998–2003**. Hamilton's real hemophilia presence is the **HHS treatment centre** (a hospital clinic, not a charity chapter). VERDICT: **PROVINCIAL-ONLY**. DISPOSITION: **OUT-OF-SCOPE** as a local row.
**(b) Scleroderma Society of Ontario — head office IS in Hamilton. Lead CONFIRMED. Still not a row.**
`hardword.ca` LOADED-OK + hnhbhealthline **112346** (updated **2025-11-11**): **41 King William St, Unit 202, Hamilton ON L8R 1A2**, Executive Director John Malcolmson, 905-544-0343 — a genuine Hamilton head office. **But the record's "Area Served" is "Ontario"** and there is **no Hamilton-specific programme, chapter or clinic**. VERDICT: **PROVINCIAL-ONLY with a Hamilton head office**. DISPOSITION: **OUT-OF-SCOPE** as a local row — the scoping rule is about *service delivery*, not about where the filing cabinet sits.
SUGGESTED_DISPOSITION: OUT-OF-SCOPE (both)
RATIONALE: **The transferable rule: a Hamilton-exchange phone number on a provincial charity is a LEAD, never evidence.** These two split in opposite directions from identical-looking signals, and neither produced a row. Do not promote a phone-number tell without loading the contact page. Record both so the next area does not re-chase them.
SOURCE_SECTION: J1

### 35. VERIFIED ABSENCE — there is NO Learning Disabilities Association chapter for Hamilton
KIND: absence
CATCHMENT: n/a · DISABILITY_HOOK: NO-ELIGIBILITY-PROSE (absence record) · AGES / COST / ROUTE: n/a
URLS: **`ldao.ca/contact-us/ldao-chapters/` — LOADED-OK**, full chapter list parsed: Chatham-Kent · Durham · London · Niagara · Ottawa-Carleton · Peel · Toronto District · Wellington · Windsor-Essex · York-Simcoe. **Zero occurrences of "Hamilton" and zero of "Halton" on the page.** Domain probes: `ldahamilton.ca` · `ldahamilton.org` · `ldahh.ca` · `ldawentworth.ca` — **all DNS-fail (HTTP 000)**. `ldahalton.ca` is live but its own text scopes it to "the **Halton Region**".
CURRENCY_EVIDENCE: the live LDAO chapter index is itself the dated evidence.
FINDER_CONFIDENCE: **high** — an absence stated by the responsible provincial body's own chapter list, plus four independent negative domain probes.
ALREADY_CARRIED: n/a
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: This was flagged as the highest-priority item on the condition list and it resolves cleanly to a **verified absence with a named method** — the strongest kind, because the absence is *stated by a source* rather than inferred from a failed fetch. Hamilton's answer for learning disabilities is the **Centre for Diverse Learners** and the **Dyslexia Resource Centre**, both already carried (02 #53, #54). Note for routing: an LDAO-shaped question from a Hamilton family should route to those two, **not** to LDA Halton, which scopes itself out.
SOURCE_SECTION: J1

### 36. Three further HAMILTON-LOCAL bodies, with the caveats that keep them off the ship list
- **Parkinson Canada — Hamilton Support Group.** `parkinson.ca/care-finder/hamilton-support-group/` LOADED-OK: "**Type: in-person**", "Address: **Hamilton, ON L8P 2B6**", "**Cost: free**". A genuinely in-person local group inside a national charity. ⚠ Our population is 0–65 and Parkinson's is predominantly later-onset — in scope only for **young-onset** Parkinson's. DISPOSITION: **DEPTH** (attach to a Parkinson's route; do not build a standalone row).
- **Crohn's and Colitis Canada — Hamilton Chapter.** hnhbhealthline **181024** LOADED-OK, updated **2026-02-04**. ⚠ **WEAK**: the mailing address on the record is **Toronto**, and the charity's own chapter index **404s**. DISPOSITION: **NEEDS-VERIFICATION** — a chapter that exists only in a third-party directory is the uwhh shape.
- **Cystic Fibrosis Canada — Hamilton Chapter.** `linktr.ee/cfcanada_hamilton` LOADED-OK → a Facebook page, an Instagram page (**both login-walled, not readable**) and `walk.cysticfibrosis.ca`. The charity's own chapter index **404s**; hnhbhealthline carries only the **Halton-Peel** chapter. **Everything reachable is fundraising**, not service delivery. DISPOSITION: **OUT-OF-SCOPE** — a fundraising chapter is not a family-facing service, and the brief's standing fact says do not sweep funders.
SOURCE_SECTION: J1

### 37. Hospital clinics found on the condition axis — real, but a different KIND
- **McMaster Children's Hospital Rheumatology Clinic** (juvenile arthritis) — own page LOADED-OK.
- **HHS Hemoglobinopathy Clinic** (sickle cell / thalassemia) — own page LOADED-OK. **The only Hamilton presence on that axis**; SCAGO (North York) and the Thalassemia Foundation (Vaughan) are provincial-only.
- **Central South Regional Stroke Network**, 237 Barton St E — hnhbhealthline 223588.
SUGGESTED_DISPOSITION: DEPTH (all three)
RATIONALE: These are clinical services, not benefits, so they are not rows in the sense the pool builds. But they are the **correct local answer** for three conditions whose charity layer is provincial-only, and the pool already carries hospital clinics of exactly this kind (RJCHC Technology Access Clinic 04 #4, Adult Complex Wheelchair Clinic 04 #31, St. Joseph's Hearing Aid Clinic 04 #34). Treat consistently with those.
SOURCE_SECTION: J1
