# FINDER 05 — SUB-AGENT A — County of Simcoe / Barrie / Orillia / SMDHU: COUNCIL + STAFF-REPORT layer

STATUS: COMPLETE

Scope: council/committee agendas, staff reports, by-laws and budget documents ONLY.
Not swept here: news outlets (Finder 05 lead), municipal service webpages (other finder).

**Agenda systems (measured, corrects the brief's guess):**
- **County of Simcoe = CivicWeb**, not eScribe. `https://simcoe.civicweb.net/filepro/documents/`. `pub-simcoe.escribemeetings.com` does NOT resolve (curl exit 6, DNS). There is no separate Human Services Committee any more — its folder is empty and Human Services items run through **Committee of the Whole** (agenda sections "Human Services – Housing and Homelessness", "– Early Learning and Child Care", "– Community Support and Wellbeing").
- **City of Barrie = eScribe** (`pub-barrie.escribemeetings.com`). Past meetings are NOT in the HTML; they load from a JSON endpoint: `POST /MeetingsCalendarView.aspx/PastMeetings?Year=YYYY` with body `{"type":"<Committee Name>","pageNumber":1}` → meeting GUIDs + `/FileStream.ashx?DocumentId=NNNN` links. **Reusable finding.**
- **City of Orillia = CivicWeb** (`orillia.civicweb.net`). `pub-orillia.escribemeetings.com` does not resolve. Orillia's HTML agendas carry item titles but **no attachment links** — the staff reports are only inside the PDF agenda package, so you must download the package and page-slice it.
- **SMDHU** publishes only the *current* board agenda as a link, but past agendas follow a guessable path: `https://www.simcoemuskokahealth.org/docs/default-source/hu-aboutus/Board-of-Health/boh-mtgitems/boh<YYMMDD>ag.pdf?sfvrsn=0`.

---

# Q1 — ONTARIO RENOVATES: **FUNDED, IN SCOPE FOR ACCESSIBILITY, AND DEMAND-PRESSURED — NOT A TORONTO-STYLE ZOMBIE**

### A. Current fiscal year: $250,000 allocated for April 1 2026 – March 31 2027
- **What:** The County's OPHI Investment Plan for FY 2026-2027, approved by Council June 23 2026, allocates $250,000 to Ontario Renovates. Simcoe is in the Halton/Hamilton camp, not Toronto's.
- **Body + document:** Joint Council and Committee of the Whole, **Item CCW 2026-182, "Canada-Ontario Community and Ontario Priorities Housing Initiatives Investment Plan 2026-2027", meeting date June 23, 2026**. Prepared by John Connell, Manager, Housing Programs; signed off by Andrew Scavarelli (Director, Housing and Homelessness Services) June 10 2026, Mina Fayez-Bahgat (GM, Social and Community Services) June 14 2026, CAO Mark Aitken June 16 2026.
- **Quote (OPHI allocation table):** "Ontario Renovates | Urgent homeowner/multi-unit repairs | $250,000"
- **Quote (recommendation — proves live agreements are still being signed):** "That the Warden and County Clerk be authorized to enter into any agreements and sign any documents necessary to give effect to the Investment Plan, and, in the case of **Ontario Renovates**, Homeownership, and Rent Supplement agreements, that the General Manager of Social and Community Services, or designate, be authorized to sign any documents necessary to give effect to the Investment Plan"
- **Quote (funding confirmation):** "In a letter dated May 25, 2026, the Province confirmed funding allocations to the County for April 1, 2026 to March 31, 2027 under the Canada-Ontario Community Housing Initiative (COCHI) and the Ontario Priorities Housing Initiative (OPHI). The COCHI allocation is $6,578,600 and the OPHI allocation is $1,826,100."
- **Quote (cycle position — sunset watch):** "This year's allocation is the **penultimate year of a nine-year cycle of funding**. The confirmed allocation for 2026-2027 is the same as the planned allocation previously announced."
- **URL:** https://simcoe.civicweb.net/document/161054/CCW%202026-182%20Canada-Ontario%20Community%20and%20Ontario%20.pdf?handle=4CDF6CC7ADEC4070AC0D980262DDE273 — **LOADED-OK, PDF-extracted (6 pp)**. Parent agenda https://simcoe.civicweb.net/document/161171 LOADED-OK.
- **Bearing on our data:** **CONFIRMS carried row `prog_simcoe_ontario_renovates`.**
- **Confidence:** HIGH. Dated, approved, two months old.

### B. The programme's own definition — accessibility modifications ARE the point, and there IS a waitlist
The 2026-27 line item says only "urgent homeowner/multi-unit repairs". The definitional report says what that covers.
- **Body + document:** Committee of the Whole, **Item CCW 2023-062, "2023-24 and 2024-25 Planned Funding Allocations for Provincially Delivered Housing Programs", February 28, 2023.**
- **Quote (scope):** "The Ontario Renovates Program assists low-income homeowners with **urgent home repairs and accessibility modifications** and allows for creation of a secondary suite."
- **Quote (the $500K→$250K halving and the redirection to accessibility):** "It is recommended to reduce the historic annual allocation by half and **dedicate the yearly allocation to urgent repairs and accessibility modifications**. This program is **perpetually popular with significant demand**."
- **Quote (allocation table):** "Planning Allocation / Administration / Ontario Renovates / Rental Development — OPHI Year 5 2023/24 $2,776,800 $40,000 **$250,000** $2,486,800 — OPHI Year 6 2024/25 $2,679,300 $40,000 **$250,000** $2,389,300"
- **Quote (there is a waitlist, and a revolving fund exists to relieve it):** "It is recommended that the **Ontario Renovates Revolving Fund (ORRF)**, established at the inception of the program, be utilized as necessary to augment current and future in-year allocation(s) for the Ontario Renovates component **to address program waitlist pressures and emergency requests** so long as ORRF funds are available at the time."
- **Quote (who it serves, from the County's own words):** "Over the past ten years, it has allowed low-income homeowners, especially senior citizens, to address urgent repairs and accessibility needs within their home, thus ensuring their home is safe and adequate for their needs and allowing them to remain in their existing homes."
- **URL:** https://simcoe.civicweb.net/document/119478/CCW%202023-062%20-%202023-24%20and%202024-25%20Planned%20Funding.pdf?handle=DA50534E05064B34875E3654CB874AC5 — **LOADED-OK, PDF-extracted**
- **Bearing on our data:** **CONFIRMS + DEEPENS the carried row.** Three things to add: (1) accessibility modifications are an explicitly funded stream, not an inference; (2) the annual envelope is $250K county-wide, so demand exceeds supply; (3) there is a **waitlist**, relieved by the ORRF — a caregiver should be told to apply early and that a wait is normal, not that funding is guaranteed.
- **Confidence:** HIGH.

### C. Secondary suites have MOVED OUT of Ontario Renovates
- **Quote (CCW 2023-062):** "Due to the occupancy restrictions in the OPHI program guidelines, many applicants decline the offer of OPHI funding, instead choosing the more flexible **Municipally Funded Second Suite Program (MFSSP)**. The MFSSP provides more flexibility than the OPHI-funded program and allows a property owner to create up to six units with program funding."
- **Bearing on our data:** **NEW CANDIDATE — Municipally Funded Second Suite Program (MFSSP), County of Simcoe.** Relevant to families building an accessible/independent unit for an adult child. Also a **caution**: OPHI-funded secondary-suite work carries a 15-year affordability period and an owner-occupancy requirement.
- **Confidence:** HIGH on existence, MEDIUM on current-year terms (2023 report; not re-verified in 2026 documents — note that CCW 2026-151 says $650,000 was reallocated *out of* the municipal secondary suites program into the Housing Opportunities Fund in 2024, so MFSSP's budget has been cut; verify before shipping a row).

### D. Verdict on Q1 in one line
**Funded for FY 2026-2027 at $250,000 under OPHI, accessibility modifications explicitly in scope, no closure or suspension anywhere in the record, but a standing waitlist and a nine-year funding cycle whose final year is 2027-2028.** Re-verify trigger: mid-2027.

### Supporting facts from CCW 2026-182 (useful Layer-1 material)
- COHB year seven: "an allocation of $1,345,000 to assist 160 households"; "Currently, across the County of Simcoe, there are over **823 households** that are in receipt of the COHB benefit."
- **A rent-supplement programme ENDED:** "A former rent supplement program funded through the Homelessness Prevention Program (HPP) offered two-year rent subsidies that **concluded on March 31, 2026**. Through strategic planning, staff transitioned eligible clients to COHB prior to the program ending".
- **Municipal Rent Supplement Program (MRSP)** is a live County programme: "Through the support of COHB and the Municipal Rent Supplement Program (MRSP), **150 households in the past 12 months** have received extended rent supplement support and housing stability."
- OPHI 2026-27 also funds: Homeownership down payments $700,000; Housing Supports — "Lillian Crescent, Barrie, family rapid rehousing project (Salvation Army, 12 units)" $182,610; Rent Supplements "Targeted households: centralized waitlist and homelessness support services" $602,185.
- Governing strategy document: **"Building Up Simcoe County: Our Community Blueprint for Affordable Housing and Homelessness Prevention Strategy 2025-2035"**.

---

# Q2 — LINX and LINX PLUS+

### LINX PLUS current service window, eligibility and fare — from a council document
- **What:** LINX PLUS runs Mon–Fri 05:30–19:00, eligibility "Persons with disabilities", zone-based fare **$2–$6** — the same band as conventional LINX.
- **Body + document:** **CCW 2025-310 Schedule 1, "County-wide Transit Service Delivery Review — Existing Conditions and Engagement Report"**, Joint Council and Committee of the Whole, **November 25, 2025** (87 pp, consultant-authored for the County).
- **Quote (Table 9 — Transit Providers within Simcoe County – Service Features):** "Simcoe County LINX PLUS | Mon-Fri: 5:30-19:00 | Persons with disabilities | Zone based $2-$6"
- **Quote (service definition):** "LINX PLUS is a specialized transit service provided by Simcoe County, designed to offer accessible transportation for individuals with mobility challenges. LINX PLUS operates within the same areas as the LINX routes, ensuring coverage **within 1 km of existing LINX routes** for eligible residents who are unable to use conventional transit."
- **URL:** https://simcoe.civicweb.net/document/153754/CCW%202025-310%20Schedule%201.pdf?handle=4015840B4A5F4DD8B35024E6D1471DCA — **LOADED-OK, PDF-extracted**
- **Bearing on our data:** **CONFIRMS `prog_simcoe_linx_plus`** and adds the exact service window and fare band.
- **Confidence:** HIGH.

### Simcoe's specialized transit is FRAGMENTED — three more registrations a family may need
- **Quote:** "Passengers must **register for each local specialized transit provider and LINX PLUS separately**. While Barrie and Orillia's OWLS service shares eligibility criteria with LINX PLUS (promoting a more integrated approach), the application form and eligibility are different on BWG Transit, Community Reach, and Transit PLUS. Providing a single approach to eligibility and the application process would not only save the customer time but could also reduce time required by staff."
- **Quote (booking windows differ):** "The trip booking periods also vary, with **Community Reach allowing bookings up to four days in advance**, while **Transit PLUS, Barrie, and OWLS operate on a first-come, first-served basis**."
- **Other specialized providers named in Table 8/9:** **Transit Plus** — Town of Wasaga Beach, Collingwood and Township of Clearview, door-to-door specialized; **Community Reach** — North Simcoe, door-to-door specialized; **BWG Transit** (Bradford West Gwillimbury); **Barrie Transit** door-to-door specialized; **Orillia Transit** door-to-door specialized.
- **Bearing on our data:** **NEW CANDIDATES** — Transit Plus (Wasaga Beach / Collingwood / Clearview) and Community Reach (North Simcoe) are separate registrations; we appear to carry only LINX PLUS + the LINX Support Person Card. This is also high-value *routing* knowledge: a Simcoe family crossing municipal lines must register more than once, and the LINX PLUS card does not travel.
- **Confidence:** HIGH.

### LINX operator changes hands July 1 2026; LINX PLUS continues and is slated to EXPAND
- **Body + document:** Committee of the Whole, **Item CCW 2026-088, "New Service Provider for LINX Transit", March 24, 2026.**
- **Quote:** "TOK Transit will be well positioned to continue to provide the existing six fixed routes and specialized service as well as planned expansion for routes 7 and 8. This vendor recognises the Transit Service Delivery Review Study is currently underway and is prepared for potential service growth including new LINX routes and **expanded LINX PLUS service**."
- **Quote (contract mechanics):** "The initial 5-year contract was awarded to First Canada ULC in 2018 and, through an optional extension, was extended to June 30, 2026… TOK Transit has been identified as the successful proponent for a new 5-year contract".
- **URL:** https://simcoe.civicweb.net/document/157516/CCW%202026-088%20-%20New%20Service%20Provider%20for%20LINX%20Trans.pdf?handle=8893E388C62543A49C3DED67BFB18B50 — **LOADED-OK, PDF-extracted**
- **Bearing on our data:** watch item. Booking phone numbers / registration handling may have changed on July 1 2026 — worth a live re-check of the LINX PLUS booking channel.
- **Confidence:** HIGH.

### No fare change, no route cut, no eligibility change — but a review is live
- **What:** The County-wide Transit Service Delivery Review (scoped CCW 2025-153, May 27 2025; existing conditions CCW 2025-310, Nov 25 2025; presented to a Transit Planning Workshop — Special Council, **May 12 2026**) has not changed anything yet. Income-based fares are a raised public theme only.
- **Quote (CCW 2025-310):** "Affordability was another priority, with many residents' supporting income-based fare programs to ensure transit remains accessible to low-income households."
- **Quote (CCW 2025-310):** "Fare structures and trip planning tools are not unified across the County… **Specialized transit eligibility and booking processes also vary across municipalities, sometimes leading to confusion and inequitable access.**"
- **Bearing on our data:** **ABSENCE** — nothing in 140 County agendas 2023-2026 changes the LINX PLUS fare, eligibility or catchment.
- **Confidence:** HIGH for the absence within the searched corpus.

---

# Q3 — Housing-stability money a FAMILY can actually reach

### Housing Retention programme + a named RENT BANK + energy arrears — $1,740,000 for 2026-2027
- **Body + document:** Committee of the Whole, **Item CCW 2026-045, "Homelessness Services Funding Allocations 2026-2027", February 10, 2026**, and its Schedule 1.
- **Quote (what it pays for):** "…and the **Housing Retention program, which provides assistance with first and last month's rent, moving costs, and rental and energy arrears**."
- **Quote (Schedule 1, HPP Funding 2026-2027 table):** "**Housing Retention, rent bank, energy arrears $1,740,000.00**"
- **Quote (four envelopes):** "Homelessness Prevention Program (HPP) $21,084,300.00 / Reaching Home (RH) $4,657,281.00 / Seniors at Home (SAH) $165,860.00 / Municipal Homelessness Funds (MHF) $1,108,031.00 / Total $27,015,472.00"
- **Quote (a real operational caveat — the money is approved before the province confirms it):** "The Ministry of Municipal Affairs and Housing (MMAH) has **not yet confirmed the HPP allocation for 2026-2027**, although the program fiscal year begins April 1. Confirmation from MMAH for 2025 funding was not confirmed until July 2025."
- **Quote (the motel voucher rename):** "…the **Temporary Family Shelter Program (formerly referenced as the 'Motel Voucher Program')**…"
- **URLs:** https://simcoe.civicweb.net/document/155930/CCW%202026-045%20-%20Homelessness%20Services%20Funding%20Alloc.pdf?handle=A07F634E004C497A95C24CCB4EB6B89C and https://simcoe.civicweb.net/document/155929/CCW%202026-045%20Schedule%201.pdf?handle=96261040D2E04AE4A5089C52D21A9CC5 — both **LOADED-OK, PDF-extracted**
- **Bearing on our data:** **NEW CANDIDATES** — (a) **Housing Retention programme / rent bank / energy arrears**, County of Simcoe, ~$1.74M/yr; (b) **Temporary Family Shelter Program** (with the "Motel Voucher Program" alias so a caregiver's own words match); (c) **Housing Stability Fund** (below).
- **Confidence:** HIGH that these exist and are funded. **MEDIUM on the application route** — the staff report names no intake channel. Do not ship an apply_url from this document; it needs a service-page confirmation.

### Housing Stability Fund — renamed, delivered by Empower Simcoe
- **Quote (Schedule 1, HPP contracts):** "Empower Simcoe | Housing Assistance | **Housing Stability Fund (previously Landlord Partnership and Landlord Damage Fund)** | 210,000.00"
- **Bearing on our data:** **NEW CANDIDATE + alias correction** — anyone searching "Landlord Partnership Fund" or "Landlord Damage Fund" in Simcoe should now be routed to the Housing Stability Fund at Empower Simcoe.
- **Confidence:** HIGH.

### Other housing-money decisions in the period
- **Housing Opportunities Fund (HOF)** — CCW 2026-151, May 26 2026: "That Council approve the use of up to **$1.9 million from the social housing reserve** for allocation of funds for affordable rental housing development through a Request for Proposals process in 2026". Developer-facing, **not** family-facing — record so we do not mis-surface it. Same report notes "$650,000 was reallocated from the **municipal secondary suites program** to the newly created Housing Opportunities Fund (HOF)" (per AHA 2024-145, June 4 2024).
- **HART Hub Simcoe County** — CCW 2026-174, June 23 2026: "Since receiving provincial approval in January 2025, the County of Simcoe, along with its primary partners, have advanced the HART Hub Simcoe County as an integrated, community-based model of care supporting individuals experiencing homelessness, substance use, and complex needs." Council approved "$100,000 from the Social Services Reserve to fund a temporary full-time equivalent position for up to 12 months". **NEW CANDIDATE** (mental-health/substance-use hook).
- **113 Tiffin St., Barrie** — CCW 2026-045: a "40-unit modular facility… will operate as a **pilot bridge supportive housing project**", start-up funded by the federal Homelessness Reduction Initiative Fund (HRIF). **NEW CANDIDATE / watch item.**

---

# Q4 — The funding-recipient lists ARE a programme index

There are **two** County grant machines. Both were located and read.

## 4a. Social and Community Investment Fund (SCIF) — the County's community grant programme
- **Body + documents:** CCW **2025-300** "2026 Social and Community Investment Fund Automatization and Realignment" (Joint Council and CoW, **Nov 25 2025**) + Schedule 1; and CCW **2026-097** "Social and Community Investment Fund (SCIF) Program Realignment and Micro-Grant Allocations" (CoW, **April 28 2026**) + Schedule 1.
- **Quote (structure, CCW 2026-097):** "The Social and Community Investment Fund now includes two funding streams: 1) Social and Community Investment Fund **Microgrants, which provide up to $20,000** for smaller community initiatives or pilot projects, and 2) **Standard Social and Community Investment Fund Grants, which provide up to $100,000** for larger programs with broader community impact."
- **Quote (funding source):** "Funds for this project have been allocated in the 2026 Operating Budget. Specifically, **up to $1,200,000 from the municipally-funded Poverty Reduction Fund (formerly Social Assistance Restructuring Reinvestment (SARR))**."
- **Quote (2026 micro-grant intake dates):** "The 2026 SCIF Micro-grant intake opened on **February 23, 2026, and closed on March 16, 2026**. A total of 36 applications were received, representing $631,381 in funding requests. The County allocated $179,000 for this intake."
- **URLs:** https://simcoe.civicweb.net/document/158752/CCW-2026-097%20Social%20and%20Community%20Investment%20Fund%20.pdf?handle=A1FA22D8B1CD4E7780E8203FB165ABDF · https://simcoe.civicweb.net/document/153678/CCW-2025-300%202026%20Social%20and%20Community%20Investment%20.pdf?handle=82043464F0D84A6485932445009633FF · Schedule 1 https://simcoe.civicweb.net/document/153677/CCW%202025-300%20Schedule%201.pdf?handle=7AF23722BB034DF8A018E5AB3D737117 — all **LOADED-OK, PDF-extracted**

**2026 SCIF standard grant recipients ($1,020,900 total) — disability / family relevance flagged:**
| Organization | Project | $ | Area |
|---|---|---|---|
| **Catulpa** | **Next Step Program** | 60,000 | Simcoe County | ← Catulpa is Simcoe's Passport agency; strongest disability hook in the list |
| **Canadian Mental Health Association (CMHA)** | Urban Pantry Program | 40,000 | Barrie |
| **Simcoe Muskoka Family Connexions (SMFC)** | **Beds for Kids** | 40,000 | County-wide |
| **Redwood Park** | **Furniture Bank** | 55,000 | County-wide |
| Catholic Family Services | Spark'd | 75,000 | Simcoe County |
| Barrie Families Unite | Project: Cover Up! | 50,000 | Barrie |
| Warm and Cozy Children's Charity | Clothing for Children and Youth | 40,000 | Midland/Penetanguishene |
| The Gilbert Centre | QT Youth Connection | 60,000 | County-wide |
| Askennonia Senior Centre | Reach Out and Touch Someone | 70,000 | Midland/Penetanguishene |
| Huronia Transition Homes | Operation Grow | 70,000 | Midland/Penetanguishene |
| BANAC | Bebminot Family Wellness | 80,000 | Simcoe County |
| Orillia Native Women's Group | Ambe Tigadaw | 35,000 | Orillia |
| Bradford Immigrant and Community Services | Integration to Canadian Society | 40,000 | Bradford/Innisfil |
| John Howard Society | Finding Employment with a Criminal Record | 50,000 | Simcoe County |
| Parents Against Racism | Harambee | 50,000 | County-wide |
| The Karma Project | The Seeds Program | 70,000 | Midland/Penetanguishene |
| The Sharing Place | Healthy Food Experience Project | 65,000 | Orillia |
| Alliston Food Bank / Barrie Food Bank / Grace United Church / Ontario SPCA | food + veterinary | 33,500 / 10,000 / 17,400 / 10,000 | various |

**2026 SCIF micro-grant recipients ($179,000, 11 projects):** Barrie Food Bank (Project Corner Store–Emergency Food Supports) · Chadbad Innisfil · **Community Reach North Simcoe — "Transportation Linking Communities"** · Georgian Bay Food Network · Helping Hands Orillia · Mobile Soup Kitchen Collingwood · South Georgian Bay Community Health Centre (Primary Care Outreach) · SCDSB Nutrition Programs · WOW Living · The Karma Project Community Food Co-Operative (SEED) · **Information Orillia — "Extended Hours Pilot"**.

- **Bearing on our data:** **NEW CANDIDATES** — Catulpa Next Step Program; Redwood Park Furniture Bank; SMFC Beds for Kids; Warm and Cozy Children's Charity; Community Reach's transportation programme; Information Orillia as an I&R access point.
- **Confidence:** HIGH (approved allocation schedules).

## 4b. Homelessness Services delivery agents — the operational service index (CCW 2026-045 Schedule 1, Feb 10 2026)
**Empower Simcoe** (developmental-services agency — the biggest disability hook in the County's contracted network): Housing Resource Services $931,171 · **Regional Housing First Program $1,000,000** · Housing Stability Fund $210,000 · Temporary Family Shelter Program after-hours service $37,000.
**Waypoint Centre for Mental Health Care** — "Assertive Street Outreach program $2,800,000" (the single largest HPP contract).
**Library-based Human Services Navigators (MHF envelope)** — Barrie Library $120,000 · Innisfil Library $120,000 · Collingwood Library $70,000 · Midland Library $70,000 · Orillia Library $70,000. **NEW CANDIDATE:** a free, non-clinical, walk-in navigator in five Simcoe libraries — directly useful to a caregiver, and exactly the kind of thing that never appears on a "benefits" page.
**Indigenous-specific:** BANAC "Naadamaadiwag – Helping Each Other" $462,242 · BRAWC Transitional Housing – Indigenous $130,587 and "Bagosenim – To Have Hope Project" $200,000.
**Family / women-and-children:** Salvation Army Barrie **Emergency Family Shelter $297,000** · Redwood Park Transitional Housing – Women and Children $136,000, Jubilee House $68,000, Lucy's Place rent supplements $185,834.88 · Elizabeth Fry Society Emergency Shelter – Women $845,868, Paula's Place $65,958.48, Oxford Transitional $18,415, Supportive Rapid-Rehousing Orillia (14 units) $426,000, Re-Integration from Provincial Institutions $257,362 · Huronia Transition/Rosewood Shelter $205,528 · Home Horizon Transitional Housing – Youth $170,000 · Youth Haven Barrie $514,165 + Morton House $175,000 · SHIFT $430,000 · The Busby Centre Barrie $1,613,450, Collingwood $430,000, Lucy's Place supportive housing $660,000, **Barrie Breakfast Program $200,000** · The Guesthouse Shelter $527,563 · Lighthouse–Orillia Christian Centre $1,560,000 + supportive housing $550,000 · Shelter Now $170,000 · Contact Community Services Housing Resource Services $186,272, Housing First Case Management $238,728, Supportive Rapid Rehousing Collingwood (13 units) $431,470.08 · **Community Connection — "Coordinated Access Virtual Access Point" $104,650** (this is the 211-style front door) · One Community Solutions Community Safety Teams · County + partners **Warming Centres $458,031**.
**Domiciliary care homes on monthly billing** (relevant to the Domiciliary Care element of `prog_simcoe_discretionary_benefits`): Bayview Retirement Home · Blue Mountain Residence · Kayla House · Pine Villa Retirement · Residence of Lafontaine · Simcoe Terrace (×2) · Windermere Gardens. **Seniors at Home** programme runs at Simcoe Terrace ($165,860).

- **Confidence:** HIGH.

## 4c. Negative finding on the "Grant Program Task Force"
The County's **Grant Program Task Force** is NOT a community/social grant body — it administers tourism money.
- **Quote (Grant Program Task Force minutes, March 17 2026):** "7.1. GTF 2026-059 - 2026 **Experience Simcoe County Partnership Fund** … That the disbursement of the 2026 fund, as outlined in Schedules 1 and 2, be approved. CARRIED"
- **Bearing on our data:** **ABSENCE** — do not mine the Grant Program Task Force for disability programmes.

---

# Q5 — Ontario Works DISCRETIONARY HEALTH-RELATED BENEFITS: **NOT FOUND IN THE COUNCIL LAYER**

- **What:** No staff report in the searched corpus states the County's discretionary-benefit schedule, item list, or dollar caps.
- **Method:** grep for `discretionary`, `dental`, `eyeglass`, `denture`, `funeral`, `burial`, `domiciliary` across 93 downloaded County staff reports/schedules **and** across all 140 County agenda texts 2023-2026. Zero hits on "discretionary" in any Human Services document (the one hit was CCW 2026-223, an unrelated transit-station charge report). The full **2024 Ontario Works Service Plan (CCW 2024-123, May 28 2024, + a 55-page Schedule 1)** was downloaded and read: it is entirely about the Employment Services Transformation to Integrated Employment Services and contains no benefit schedule.
  - **Quote (what the OW Service Plan is actually about):** "Effective January 1, 2024, the County of Simcoe Ontario Works Department ('OW Department') transitioned to an **integrated employment services (IES) model**… Social assistance will no longer provide employment-related supports and programming. EO service providers now deliver employment supports."
  - **URL:** https://simcoe.civicweb.net/document/135267/CCW%202024-123%202024%20Ontario%20Works%20Service%20Plan.pdf?handle=32E6558C7D464D5E848F6AAEC7090731 — LOADED-OK, PDF-extracted
- **Only OW-related items 2023-2026:** CCW 2024-139 (Ontario Works Lease Orillia), CCW 2024-244 (Ontario Works Lease Bradford), CCW 2025-294 (Appointment of Ontario Works Administrator, Nov 25 2025) — all administrative.
- **Bearing on our data:** **ABSENCE.** `prog_simcoe_discretionary_benefits` cannot be sharpened from the council layer; the discretionary-benefit schedule is a departmental policy document, not a council decision. Route this question to the service-page finder or to a direct request to the County's Ontario Works office.
- **Confidence:** HIGH in the absence (stated method, 233 County documents covered).
- **Consistent with the measured Peel rule:** agendas only see what needs MONEY or a BY-LAW. A benefit schedule set inside an existing budget envelope needs neither.

---

# Q6 — Barrie and Orillia

## 6a. ORILLIA — the "affordable transit initiative" is a 15-month PILOT, and its fate is a 2027-Budget decision
- **What:** Orillia cut fares for **all** riders on both conventional **and specialized** transit from **January 1 2026 to March 31 2027**, funded from a one-time provincial payment. It is not permanent, and it is not means-tested.
- **Body + document:** **Report MC-25-24, "Providing Affordable Transit – Helping the Most Vulnerable", from Mayor Don McIsaac, dated August 26 2026 [sic: August 26, 2025]**, to Council Committee September 8 2025; ratified September 8 2025; enacted as **By-law 2025-086** on September 22 2025 ("A by-law to amend Chapter 458 of the City of Orillia Municipal Code - User Fees - Transit").
- **Quote (the decision):** "THAT Schedule 'A' of Chapter 458 of the City of Orillia Municipal Code - User Fees - Transit be amended as set out in Schedule 'A' to this report, effective January 1, 2026, to implement a **15-month pilot program aimed at reducing transit fares for all riders**; AND THAT the 15-month pilot program be funded through an allocation of **$444,000 from the Transitional Mitigation Payment**; AND THAT staff be directed to prepare a report evaluating the outcomes of the pilot program for consideration as part of the **2027 Budget deliberations**."
- **Quote (the fare table, and that specialized transit is included):** "It is recommended that the following fare products be offered on a 15-month trial basis **for both conventional and specialized transit services** beginning January 1, 2026 and ending March 31, 2027: **$2 single ride fare** (current rate $3.10, a 35.5% discount) · **$10 7-day pass** · **$30 30-day pass** (current rate $68.50, a 56% reduction) · **$10 per day group pass** (valid for up to 30 children age 12 and younger and up to 5 adults)."
- **Quote (what survives unchanged):** "The following fare options will remain as is: Lakehead University U-Pass… **Teen Pass** — Youth aged 13 to 19 will continue to travel aboard Orillia Transit **free of charge** with a cOnnect pass transit card… **Canadian National Institute for the Blind (CNIB)** — CNIB cardholders will continue to **ride Orillia Transit for free**… **Kids ride free** — Two children age 12 or under ride free with a paying adult."
- **Quote (two products KILLED — correction material):** "If Council chooses Option 1, two fare products will no longer be available: **Seniors discount** — As the $2 single ride fare is the same as the current fare paid by transit riders over the age of 65, no further discount would be applied. **Simcoe Linx Transfer Cash Fare Discount** — Transit riders transferring from Simcoe Linx to Orillia Transit currently receive a $1 discount on Orillia Transit fares. As the $2 single ride fare provides a discount exceeding the previous value, the transfer discount would no longer be offered."
- **URL:** agenda package https://orillia.civicweb.net/document/365340 (Regular Council Meeting – 08 Sep 2025 – Agenda – Pdf, 158 pp) — **LOADED-OK, PDF-extracted, report at pp. 14–21**. By-law listing in https://orillia.civicweb.net/document/366219 (22 Sep 2025 agenda HTML) LOADED-OK.
- **Bearing on our data:** **NEW CANDIDATE + two CORRECTIONS.** (1) Carry the Orillia fare pilot with its hard end date of **March 31 2027** and the fact that it covers **specialized** transit too. (2) The **CNIB free-ride** and **Teen Pass free 13–19** are standing Orillia entitlements worth their own rows. (3) The **Simcoe LINX → Orillia Transit $1 transfer discount is GONE** as of Jan 1 2026 — if we carry it, remove it.
- **Confidence:** HIGH.

### Orillia: a NO-CHARGE ODSP transit pass was studied and DEFERRED (not implemented)
- **What:** Council asked for it in Sept 2025; staff came back in April 2026 recommending deferral to the 2027 Budget. **No free ODSP pass exists in Orillia today.**
- **Body + document:** **Report DSE-26-17, "No-Charge Monthly Transit Passes - ODSP", Development Services and Engineering Department, dated March 17 2026**, to Council Committee **April 27 2026**; arose from a Council enquiry adopted September 8 2025.
- **Quote (what Council adopted):** "THAT as recommended in Report DSE-26-17 dated March 17, 2026 from the Development Services and Engineering Department, the implementation of no-charge transit passes for recipients of the Ontario Disability Support Program be **referred to the Mayor for consideration as part of the proposed 2027 Budget**."
- **Quote (scale of the population):** "There are over **2,270 ODSP benefit units residing in Orillia**. A benefit unit is defined as a single individual, a couple or a family. If surrounding communities that are serviced by the Orillia ODSP office are included, the number more than doubles to approximately **5,050**."
- **Quote — HIGH VALUE for our ODSP row, an operational rule stated plainly:** "**ODSP does not include public transportation in its monthly payments.** Recipients may be eligible for reimbursement of some fares for medical travel, however a **Medical Statement of Needs form signed by a qualified health professional** would be required. Upon completion, recipients could be eligible for single fares **or a monthly pass if they have attended 11 medical appointments in a month**."
- **Quote (benchmarking — useful comparative fact):** "Transit fares in seven neighbouring and comparable municipalities were investigated. Of those, **only one offered reduced fares for ODSP recipients, and none provide free transit** to those who qualify. The City of Stratford's affordable transit option provides a 14% discount to ODSP clients… Peterborough's discount on monthly passes for ODSP recipients is 51%."
- **Quote (what happens after March 31 2027):** "A report back to Council is required for 2027 Budget deliberations on the 15-month affordable transit initiative. As part of this report, staff would provide recommendations on fare products beginning **April 1, 2027**. Options could include (but are not limited to) any one or more of the following: Continuing affordable transit for all riders; **Implementing a transit fare discount for residents of Orillia who receive ODSP benefits.**"
- **URL:** https://orillia.civicweb.net/document/380368 (Regular Council Meeting – 27 Apr 2026 – Agenda – Pdf, 230 pp) — **LOADED-OK, PDF-extracted, report at pp. 82–89**
- **Bearing on our data:** **NEW CANDIDATE (deferred, do NOT ship as a live benefit)** + a genuinely useful **ODSP medical-transportation** detail (Medical Statement of Needs; 11 appointments/month threshold for a monthly pass). Also a firm date to watch: Orillia's 2027 Budget.
- **Confidence:** HIGH.

### Orillia: OWLS specialized transit — ABSENCE in the council layer
- **Method:** grep for `OWLS`, `specialized`, `accessib`, `disabilit` across 83 Orillia council agendas 2024-2026. **`OWLS` = 0 hits.** `specialized` appears only in transit-finance context ("to operate conventional and specialized transit services"). No eligibility, fare or service change to OWLS reached council in three years.
- **Bearing on our data:** OWLS's eligibility/booking rules must come from a service page or a phone call, not agendas. What the council layer DOES give us: OWLS shares eligibility criteria with LINX PLUS (per County CCW 2025-310), operates first-come first-served for booking, and its fares are inside the Jan 2026 – Mar 2027 reduced-fare pilot.
- **Confidence:** HIGH in the absence.

## 6b. BARRIE — ABSENCE across the board
- **Method:** enumerated Barrie's past meetings via the eScribe `PastMeetings` JSON endpoint for 2025 and 2026 across five streams (**Affordability Committee, General Committee, City Council, Community Safety and Well-Being Committee, Finance and Corporate Services Committee**) and downloaded **82 full agenda packages**. Grepped every one for: `transit fare`, `fare`, `low-income`, `low income`, `affordable transit`, `ODSP`, `tax relief`, `section 319`, `specialized transit`, `fee assistance`, `recreation subsidy`, `disabilit`, `rent bank`, `Ontario Renovates`.
- **Result: ZERO hits on every one of those terms.** The only transit decisions in the period are a Georgian College campus route pilot (**Staff Report ACC-003-2026**, "That the pilot project, Georgian College Campus Connection, to commence service on January 4, 2027… be approved and staff to report back to General Committee with the results of the pilot program in Q1 of 2028") and parking-permit administration.
- **Barrie's "Affordability Committee" is a red herring for us:** its agendas are zoning by-law amendments, Community Improvement Plans and Major Transit Station Area planning — housing *supply* affordability, not household affordability. No social-benefit items.
- **Bearing on our data:** **ABSENCE.** No Barrie transit affordability programme, no low-income pass, no disability property-tax measure, no recreation-inclusion budget item reached Barrie council in 2025-2026.
- **Confidence:** HIGH in the absence for those two years and those five committees. MEDIUM as a claim about whether such programmes *exist* — a long-standing programme funded inside a base budget would never re-appear on an agenda (the measured Peel rule).

## 6c. COUNTY-WIDE: property tax relief for LOW-INCOME PERSONS WITH DISABILITIES — a real, live, ODSP-keyed benefit
This is the strongest **new** Q6-adjacent find and it is not a Barrie/Orillia programme — it is a County by-law administered by the 16 member municipalities.
- **What:** Any homeowner (or their spouse) eligible for ODSP, at **any age**, whose principal residence is in the County of Simcoe, can have a year-over-year property tax increase **cancelled** — up to $250 a year. Cancelled, not deferred; no lien, no repayment.
- **Body + document:** Committee of the Whole, **Item CCW 2024-087, "Low-Income Seniors and Persons with Disabilities Tax Relief", March 26, 2024** + Schedule 1 (draft by-law). **Enacted as Bill No. 7071-24 by County Council on April 9, 2024**, repealing By-law 5022.
- **Quote (the by-law's passage):** "15.4. Bill No. 7071-24 - A By-Law to Provide for Cancellation of Tax Increases for the Purposes of Relieving Financial Hardship and to repeal By-law No. 5022… That Bills No. 7068-24, 7069-24, 7070-24 and 7071-24 be enacted as By-laws of the County of Simcoe." (Council – 09 Apr 2024 agenda)
- **Quote (eligibility, disability stream — note NO age requirement):** "**Low-Income Persons with Disabilities** — To be eligible for relief under this program as a low-income person with disabilities, an applicant or the applicant's spouse must be eligible to receive financial assistance under the Ontario Disability Support Program (ODSP) Act. **There is no age requirement for such applicants.**"
- **Quote (the by-law's own wording):** "b) A low-income person with disabilities who is eligible to receive financial assistance under the Ontario Disability Support Program Act, 1997 **during the base year or the subject year**. ii) And, is making application in regard to an eligible property that is currently and has been their **principal residence… for no less than 12 consecutive months** immediately preceding the date an application is submitted."
- **Quote (amount and form):** "The attached by-law provides for the **absolute cancellation** of an eligible tax increase **up to a maximum of $250**. For example: 1. If the taxes levied for an eligible person's home increased by $200 from one year to the next, the total amount of that increase would be cancelled. 2. If the taxes levied increased by $400, relief would be limited to $250."
- **Quote (WHERE to apply — the operational bit):** "All applications made under this by-law shall be made **to the treasurer of the local municipality**… An eligible person may make application to the local treasurer **during a taxation year**… All applications shall be made in a form as set out and provided by the local municipality".
- **Quote (a trap worth surfacing):** "An application shall be **deemed abandoned** and no relief will be provided in respect of the subject year if a request to provide any of the following is not satisfied **within 60 days**".
- **Quote (why it was rewritten — the old scheme was dead):** "The County's program has been in place since 1998 and provides a **deferral** of taxes but only applies when someone's taxes increase by more than $300… Based on feedback from member municipal finance staff, **program participation is non-existent**. Municipalities who reported receiving enquiries stated that applicants did not meet the $300 minimum tax increase and were deterred by the implications of a deferred tax debt."
- **URLs:** report https://simcoe.civicweb.net/document/133882/CCW%202024-087%20Low-Income%20Seniors%20and%20Persons%20with%20D.pdf?handle=9216B9B07CC542A394FB5FD6CDAFCB34 · Schedule 1 (draft by-law) https://simcoe.civicweb.net/document/133883/CCW%202024-087%20Schedule%201.pdf?handle=B5B28C9A54D04B36856A904A64D3C0F2 — both **LOADED-OK, PDF-extracted**.
- **Bearing on our data:** **NEW CANDIDATE ROW — high value.** Small dollars ($250 max) but a genuine, ODSP-keyed, no-age-limit, cancellation-not-deferral benefit that almost nobody claims, applied for at the *lower-tier* treasurer (Wasaga Beach, Collingwood, Midland, New Tecumseth, Innisfil, Bradford West Gwillimbury, etc.), not at the County.
- **JURISDICTION CAUTION (must be resolved before shipping):** the by-law is limited to "property **within the County of Simcoe**". **Barrie and Orillia are separated cities and are NOT part of the County of Simcoe for municipal-government purposes**, even though the County is their Service Manager for housing and Ontario Works. So this by-law almost certainly does **not** cover a Barrie or Orillia homeowner; those cities must each have their own Section 319 programme, and neither surfaced in this council sweep. Flag as an open question for the service-page finder.
- **Confidence:** HIGH on the County-area programme (by-law text + enactment record). HIGH on the jurisdiction caution as a *risk*; MEDIUM on the underlying assertion that Barrie/Orillia are excluded — not verified from a document in this sweep.

---

# Q7 — What is NEW since mid-2025

1. **HART Hub Simcoe County** — provincial approval January 2025; now "transitioning from initial implementation to sustained service delivery and program expansion" (CCW 2026-174, June 23 2026). Homelessness + substance use + complex needs, integrated community-based care.
2. **113 Tiffin St., Barrie — 40-unit modular pilot bridge supportive housing project**, start-up funded by the federal **Homelessness Reduction Initiative Fund (HRIF)** (CCW 2026-045, Feb 10 2026).
3. **SCIF was rebuilt** — two streams (micro up to $20K, standard up to $100K), a new scoring matrix, and "The application process has been **fully automated through a new online portal**" (CCW 2026-097, April 28 2026). Micro-grant intake ran Feb 23 – Mar 16 2026; expect a comparable window in early 2027.
4. **LINX operator changed to TOK Transit on July 1 2026**, with "expanded LINX PLUS service" anticipated and LINX routes 7 and 8 planned (CCW 2026-088, Mar 24 2026).
5. **County-wide Transit Service Delivery Review** is live and explicitly aimed at unifying specialized-transit eligibility and booking across Simcoe — a structural change to watch for our LINX PLUS / Transit Plus / Community Reach rows (CCW 2025-310 Nov 2025; workshop presentation May 12 2026).
6. **Orillia reduced all transit fares Jan 1 2026 – Mar 31 2027**, including specialized (By-law 2025-086), and **deferred** a free ODSP pass to the 2027 Budget (DSE-26-17, Apr 27 2026).
7. **The HPP two-year rent-subsidy stream ended March 31 2026**; clients were migrated to COHB and MRSP (CCW 2026-182).
8. **New County housing strategy in force:** "Building Up Simcoe County: Our Community Blueprint for Affordable Housing and Homelessness Prevention Strategy **2025-2035**."
9. **Housing Opportunities Fund** re-tendered for 2026 with up to $1.9M — developer-facing, and the 2025 RFP produced **no award** (CCW 2026-151, May 26 2026).
10. **Barrie: Georgian College Campus Connection transit pilot** starts January 4 2027 (ACC-003-2026).

---

# SMDHU (Simcoe Muskoka District Health Unit) Board of Health

- **Healthy Babies Healthy Children is running and was publicly recognised.** Board of Health agenda **January 21, 2026**, item 1.4: "**Catulpa Community Partnership Award** Recognition of **Healthy Babies Healthy Children and Healthy Growth & Development programs**. C. Shoreman, Vice President Community & Family Health with staff." — note the Catulpa link (Simcoe's Passport agency) appearing again.
  - **URL:** https://www.simcoemuskokahealth.org/docs/default-source/hu-aboutus/Board-of-Health/boh-mtgitems/boh260121ag.pdf?sfvrsn=0 — LOADED-OK, PDF-extracted
- **Dental: advocacy only, no local programme change.** Jan 21 2026 agenda item 8.1.2 is correspondence "to… The Honourable Sylvia Jones, Minister of Health, Ontario Ministry of Health re: **Coordination of Provincial and Federal Dental Programs**"; June 17 2026 agenda item 7.1.4 is a forwarded Algoma BOH letter "Re: **Healthy Smiles Ontario Fee Schedule and Access to Dental Care for Children and Youth**".
- **Bearing on our data:** **CONFIRMS** HBHC is operating in Simcoe Muskoka; **ABSENCE** of any local dental programme change. The dental signal is a *provincial* one — HSO fee-schedule adequacy and CDCP/HSO coordination are contested at the board level, which is a freshness risk for our HSO/CDCP rows rather than a Simcoe row.
- **Confidence:** HIGH for what was read; MEDIUM coverage — 7 of the ~11 board agendas in the window were retrievable (see hunt record).

---

# HUNT RECORD

## Agenda systems reached, and how
| Body | System | Entry point | How |
|---|---|---|---|
| County of Simcoe | **CivicWeb** | `https://simcoe.civicweb.net/filepro/documents/` | Walked the folder tree by regex on `/filepro/documents/<id>` links. Committee of the Whole = folder 3523 (Agendas 10154), Council = 22386 (Agendas 22387), Human Services Committee = 8989 (**empty — defunct**), Bylaws = 13669, SCHC Board = 3537, Affordable Housing Advisory Committee = 7852, Accessibility Advisory Committee = 3525, Grant Program Task Force = 3533. Year folders → "Agenda - Html" documents. Attachment URLs are `/document/<id>/<filename>.pdf?handle=<GUID>`. |
| City of Barrie | **eScribe** | `https://pub-barrie.escribemeetings.com/` | Past meetings only via `POST /MeetingsCalendarView.aspx/PastMeetings?Year=YYYY`, JSON body `{"type":"<Committee>","pageNumber":1}`. Returns meeting GUIDs, `/FileStream.ashx?DocumentId=NNNN` PDFs and `/Meeting.aspx?Id=<guid>&Agenda=Merged&lang=English` HTML packages. |
| City of Orillia | **CivicWeb** | `https://orillia.civicweb.net/filepro/documents/` | Agendas folder = 52 → Council = 91 → year folders (2026 = 372529, 2025 = 351105, 2024 = 328454). HTML agendas carry item titles only; **staff reports live only in the PDF package**, sliced by the page range printed in the agenda. |
| SMDHU | static PDFs | `simcoemuskokahealth.org` | The Agendas page links only the current meeting. Past agendas retrieved by the path pattern `.../boh-mtgitems/boh<YYMMDD>ag.pdf?sfvrsn=0`, dates taken from the "Date of Next Meetings" block of each agenda. |

## Documents actually opened
- **County of Simcoe:** 140 agenda HTML documents (Committee of the Whole + Council + Joint Council/CoW, 2023–2026) → text-indexed; an attachment index of **2,454 links / 2,260 unique document names** built from them; **93 staff reports, schedules, by-laws and committee minutes downloaded and extracted** (PDF via pypdf, "docx" files that are actually HTML parsed as HTML).
- **City of Barrie:** 82 full agenda packages (2025–2026; Affordability Committee, General Committee, City Council, Community Safety and Well-Being Committee, Finance and Corporate Services Committee), all text-extracted.
- **City of Orillia:** 83 council agenda HTML documents (2024–2026) text-extracted, plus 2 full PDF agenda packages downloaded and page-sliced (08 Sep 2025, 158 pp; 27 Apr 2026, 230 pp).
- **SMDHU:** 9 board agenda URLs probed, **7 retrieved and extracted** (260617, 260520, 260318, 260218, 260121, 251119, 250917).
- **Total documents opened: ~320** (140 + 93 + 82 + 83 + 2 + 7, minus overlap).

## Keyword sweeps run (and what they returned)
- County agenda corpus (140 docs): `renovates` 1 · `Ontario Priorities Housing` 6 · `COCHI` 5 · `Homelessness Prevention Program` 8 · `Age-Friendly` 10 · `LINX` 4 · `Housing Benefit` 2 · **`rent bank` 0 · `discretionary` 0 · `fare` 0** (agenda listings carry titles + recommendations only, not report bodies — the attachment-title index is the real search surface).
- County staff-report corpus (93 docs): `discretionary` 1 (unrelated transit report) · `dental`/`eyeglass`/`denture` 1 (unrelated) · `linx plus` 6 · `fare` 6.
- Barrie corpus (82 packages): `transit fare` 0 · `fare` 0 · `low-income` 0 · `low income` 0 · `affordable transit` 0 · `ODSP` 0 · `tax relief` 0 · `section 319` 0 · `specialized transit` 0 · `fee assistance` 0 · `recreation subsidy` 0 · `disabilit` 0 · `rent bank` 0 · `Ontario Renovates` 0.
- Orillia corpus (83 agendas): `transit` 31 · `accessib` 19 · `subsid` 6 · `disabilit` 5 · `fare` 2 · `affordable transit` 1 · **`OWLS` 0 · `tax relief` 0**.

## URLs that blocked or failed
- `https://pub-simcoe.escribemeetings.com/` — **DNS failure (curl exit 6)**. The County does not use eScribe.
- `https://pub-orillia.escribemeetings.com/` — **DNS failure (curl exit 6)**.
- `https://barrie.civicweb.net/portal/` — **DNS failure (curl exit 6)**. Barrie is eScribe-only.
- `https://simcoe.civicweb.net/search/?q=...` — **404**. `https://simcoe.civicweb.net/document/search?q=...` — 200 but returns a JS shell with no results (**a 200 that is not a page**). CivicWeb full-text search is not reachable without a browser; the folder-walk + attachment-title index was used instead and was sufficient.
- `https://pub-barrie.escribemeetings.com/MeetingsPublicCalendarView.aspx` — **404**. The correct endpoint is `MeetingsCalendarView.aspx` + the `PastMeetings` POST.
- `https://www.smdhu.org/AboutUs/BoardofHealth` and `https://www.smdhu.org/sitemap.xml` — **404**; smdhu.org redirects content to `simcoemuskokahealth.org` (the sitemap in robots.txt names the other host).
- `https://www.simcoemuskokahealth.org/.../boh260415ag.pdf` and `.../boh251015ag.pdf` — **404** (no meeting on those dates, or a different date; not a removal).
- `SMDHU Annual Report` PDF attached to the County's 11 Aug 2026 agenda — downloaded OK but **extracted to 248 characters**: it is an image-only PDF. Not OCR'd (out of budget); no claims drawn from it.
- Four County "…docx" attachments (Accessibility Advisory Committee minutes ×3, Grant Program Task Force minutes) are **HTML mislabelled as .docx** — `pypdf`/`zipfile` both fail; parse them as HTML.

## Coverage gaps a follow-up should close
1. Whether Barrie and Orillia have their own Section 319 low-income-disability property-tax programmes (the County by-law appears not to reach them).
2. The County's Ontario Works discretionary-benefit schedule — not obtainable from the council layer at all.
3. Whether Ontario Renovates intake is *currently open* (as opposed to funded): only a service page or a phone call can settle that; the ORRF/waitlist language says demand exceeds the $250K envelope.
4. Orillia OWLS eligibility and booking rules — never reached council in three years.
5. The County's Business Plan and Budget PDF was not separately mined; CCW 2026-182 and CCW 2023-062 made it unnecessary for Q1, but a budget scan could still surface line items that never became a standalone report.

**ran out of search: no** — zero WebSearch calls were used. Everything here was reached by direct URL probing, sitemap/robots inspection, folder-tree walking, and one undocumented JSON endpoint.
