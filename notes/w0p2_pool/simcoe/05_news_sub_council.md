# FINDER 05 — SUB-AGENT A — County of Simcoe / Barrie / Orillia / SMDHU COUNCIL + STAFF-REPORT layer

STATUS: IN PROGRESS (re-saved as work proceeds)

Scope: council/committee agendas + staff reports + budget/business-plan documents ONLY.
Not swept here: news outlets, municipal service webpages.

Agenda system found: **County of Simcoe uses CivicWeb, not eScribe** — `https://simcoe.civicweb.net/filepro/documents/`.
`https://pub-simcoe.escribemeetings.com/` does NOT resolve (curl exit 6, DNS). Barrie DOES have eScribe
(`https://pub-barrie.escribemeetings.com/` → 200). Orillia eScribe does not resolve.

---

## Q1 — ONTARIO RENOVATES: **STILL FUNDED AND IN THE 2026-2027 INVESTMENT PLAN**

### Ontario Renovates — County of Simcoe — funded $250,000 for FY 2026-2027
- **What:** The County's OPHI Investment Plan for April 1 2026 – March 31 2027, approved by Council on June 23 2026, allocates $250,000 to Ontario Renovates. The programme is live, not discontinued.
- **Body + document:** Committee of the Whole / Joint Council and Committee of the Whole, **Item CCW 2026-182, "Canada-Ontario Community and Ontario Priorities Housing Initiatives Investment Plan 2026-2027", meeting date June 23, 2026**. Prepared by John Connell, Manager, Housing Programs; approved up the chain to CAO Mark Aitken June 16, 2026.
- **Quote (allocation table, OPHI section):** "Ontario Renovates | Urgent homeowner/multi-unit repairs | $250,000"
- **Quote (recommendation, load-bearing on it being an operating programme with live agreements):** "That the Warden and County Clerk be authorized to enter into any agreements and sign any documents necessary to give effect to the Investment Plan, and, in the case of **Ontario Renovates**, Homeownership, and Rent Supplement agreements, that the General Manager of Social and Community Services, or designate, be authorized to sign any documents necessary to give effect to the Investment Plan"
- **Quote (funding confirmation):** "In a letter dated May 25, 2026, the Province confirmed funding allocations to the County for April 1, 2026 to March 31, 2027 under the Canada-Ontario Community Housing Initiative (COCHI) and the Ontario Priorities Housing Initiative (OPHI). The COCHI allocation is $6,578,600 and the OPHI allocation is $1,826,100."
- **Quote (cycle position — relevant to a future sunset risk):** "This year's allocation is the **penultimate year of a nine-year cycle of funding**. The confirmed allocation for 2026-2027 is the same as the planned allocation previously announced."
- **URL:** https://simcoe.civicweb.net/document/161054/CCW%202026-182%20Canada-Ontario%20Community%20and%20Ontario%20.pdf?handle=4CDF6CC7ADEC4070AC0D980262DDE273 — **LOADED-OK, PDF-extracted (6pp)**. Parent agenda: https://simcoe.civicweb.net/document/161171 (Joint Council and Committee of the Whole — 23 Jun 2026 — Agenda — Html) LOADED-OK.
- **Bearing on our data:** **CONFIRMS carried row `prog_simcoe_ontario_renovates`** — it is NOT a Toronto-style zombie page. Simcoe is in the Halton/Hamilton camp.
- **Caveat worth carrying:** the budget line's descriptor is "**Urgent homeowner/multi-unit repairs**" — it does not name accessibility modifications. The Investment Plan line does not by itself prove the accessibility-modification stream is open for intake, only that the programme envelope is funded. Nothing in the report says the intake is closed or waitlisted.
- **Confidence:** HIGH that the programme is funded for 2026-2027 (dated allocation table in an approved staff report, two months old). MEDIUM that the *accessibility* stream specifically is taking applications — the report does not break the $250K down by stream, and no staff report in the corpus states an intake open/closed date.
- **Sunset risk to record:** 2026-2027 is the penultimate year of the nine-year NHS cycle; the cycle's final year is 2027-2028. Worth a re-verify trigger in mid-2027.

### Supporting context from the same report (useful Layer-1 facts)
- COHB (Canada-Ontario Housing Benefit) year seven: **"an allocation of $1,345,000 to assist 160 households"**; "Currently, across the County of Simcoe, there are over 823 households that are in receipt of the COHB benefit."
- A **HPP-funded two-year rent supplement programme ENDED**: "A former rent supplement program funded through the Homelessness Prevention Program (HPP) offered two-year rent subsidies that **concluded on March 31, 2026**. Through strategic planning, staff transitioned eligible clients to COHB prior to the program ending".
- **Municipal Rent Supplement Program (MRSP)** exists as a County-run programme: "Through the support of COHB and the Municipal Rent Supplement Program (MRSP), 150 households in the past 12 months have received extended rent supplement support and housing stability."
- OPHI also funds: Homeownership down payments $700,000; Housing Supports — "Lillian Crescent, Barrie, family rapid rehousing project (Salvation Army, 12 units)" $182,610; Rent Supplements $602,185.
- Governing strategy: **"Building Up Simcoe County: Our Community Blueprint for Affordable Housing and Homelessness Prevention Strategy 2025-2035"**.

---

## Q2 — LINX / LINX PLUS+

### LINX PLUS current fare and eligibility — CONFIRMED from a council document
- **What:** LINX PLUS runs Mon–Fri 05:30–19:00, eligibility "Persons with disabilities", zone-based fare $2–$6 — the same fare band as conventional LINX.
- **Body + document:** Committee of the Whole, **Item CCW 2025-310 Schedule 1, "County-wide Transit Service Delivery Review — Existing Conditions and Engagement Report", Joint Council and Committee of the Whole, November 25, 2025** (87 pp).
- **Quote (Table 9, Transit Providers within Simcoe County – Service Features):** "Simcoe County LINX PLUS | Mon-Fri: 5:30-19:00 | Persons with disabilities | Zone based $2-$6"
- **Quote (service description):** "LINX PLUS is a specialized transit service provided by Simcoe County, designed to offer accessible transportation for individuals with mobility challenges. LINX PLUS operates within the same areas as the LINX routes, ensuring coverage within 1 km of existing LINX routes for eligible residents who are unable to use conventional transit."
- **URL:** https://simcoe.civicweb.net/document/153754/CCW%202025-310%20Schedule%201.pdf?handle=4015840B4A5F4DD8B35024E6D1471DCA — **LOADED-OK, PDF-extracted**
- **Bearing on our data:** **CONFIRMS carried row `prog_simcoe_linx_plus`** (1 km catchment, functional not diagnostic eligibility, zone fare). Adds a precise service window (Mon–Fri 05:30–19:00) and the zone fare band $2–$6.
- **Confidence:** HIGH.

### Specialized-transit fragmentation across Simcoe (routing knowledge)
- **Quote:** "Passengers must register for each local specialized transit provider and LINX PLUS separately. While Barrie and Orillia's OWLS service shares eligibility criteria with LINX PLUS (promoting a more integrated approach), the application form and eligibility are different on BWG Transit, Community Reach, and Transit PLUS. Providing a single approach to eligibility and the application process would not only save the customer time but could also reduce time required by staff."
- **Quote (booking windows):** "The trip booking periods also vary, with Community Reach allowing bookings up to four days in advance, while Transit PLUS, Barrie, and OWLS operate on a first-come, first-served basis."
- **Other specialized providers named in the same table:** **Transit Plus** (Town of Wasaga Beach, Collingwood and Township of Clearview — door-to-door specialized); **Community Reach** (North Simcoe — door-to-door specialized); **Barrie Transit** (door-to-door specialized, 9 fixed routes + on-demand); **Orillia Transit** (6 fixed routes + door-to-door specialized).
- **Bearing on our data:** **NEW CANDIDATES** — Transit Plus (Wasaga Beach/Collingwood/Clearview) and Community Reach (North Simcoe) are separate specialized-transit registrations a Simcoe family would need; we appear to carry only LINX PLUS + the LINX Support Person Card.
- **Confidence:** HIGH (from the County's own consultant-authored existing-conditions inventory).

### LINX operator changes hands July 1, 2026 — LINX PLUS continues, expansion planned
- **What:** TOK Transit replaces First Canada ULC as LINX operator on July 1 2026; specialized service continues and LINX PLUS expansion is anticipated.
- **Body + document:** Committee of the Whole, **Item CCW 2026-088, "New Service Provider for LINX Transit", March 24, 2026**.
- **Quote:** "TOK Transit will be well positioned to continue to provide the existing six fixed routes and specialized service as well as planned expansion for routes 7 and 8. This vendor recognises the Transit Service Delivery Review Study is currently underway and is prepared for potential service growth including new LINX routes and **expanded LINX PLUS service**."
- **URL:** https://simcoe.civicweb.net/document/157516/CCW%202026-088%20-%20New%20Service%20Provider%20for%20LINX%20Trans.pdf?handle=8893E388C62543A49C3DED67BFB18B50 — **LOADED-OK, PDF-extracted**
- **Bearing on our data:** context/watch item; no change to eligibility or fare. Phone booking may change hands — worth a re-verify trigger after July 1 2026.
- **Confidence:** HIGH.

### No fare change decided; a County-wide transit review is live
- **What:** The County-wide Transit Service Delivery Review (started 2025, reported May 2026) has NOT changed fares. Income-based fares are only a raised public theme, not a decision.
- **Body + document:** CCW 2025-153 (May 27 2025, study scope) and CCW 2025-310 (Nov 25 2025, existing conditions + vision); "Simcoe County Transit Service Delivery Review Presentation", Transit Planning Workshop — Special Council, **May 12, 2026**.
- **Quote (CCW 2025-310):** "Affordability was another priority, with many residents' supporting income-based fare programs to ensure transit remains accessible to low-income households."
- **Quote (CCW 2025-310):** "Fare structures and trip planning tools are not unified across the County. This can create barriers for riders who need to transfer between different transit services. Specialized transit eligibility and booking processes also vary across municipalities, sometimes leading to confusion and inequitable access."
- **Bearing on our data:** **ABSENCE** — no fare change, no route cut, no eligibility change for LINX PLUS in the 2023-2026 County corpus.
- **Confidence:** HIGH for the absence within the corpus searched (see hunt record).

---

## Q3 — Housing-stability / homelessness funds a FAMILY can apply to

### Housing Retention programme + a RENT BANK + energy arrears — $1,740,000 for 2026-2027
- **What:** The County funds a Housing Retention programme that pays first and last month's rent, moving costs, and rental and energy arrears — and the allocation table names a **rent bank** as a distinct line.
- **Body + document:** Committee of the Whole, **Item CCW 2026-045, "Homelessness Services Funding Allocations 2026-2027", February 10, 2026** + its Schedule 1.
- **Quote (report body):** "…and the **Housing Retention program, which provides assistance with first and last month's rent, moving costs, and rental and energy arrears**."
- **Quote (Schedule 1, HPP Funding 2026-2027 table):** "**Housing Retention, rent bank, energy arrears $1,740,000.00**"
- **Quote (envelope totals):** "Homelessness Prevention Program (HPP) $21,084,300.00 / Reaching Home (RH) $4,657,281.00 / Seniors at Home (SAH) $165,860.00 / Municipal Homelessness Funds (MHF) $1,108,031.00 / Total $27,015,472.00"
- **Quote (HPP still unconfirmed at time of writing — a real operational risk):** "The Ministry of Municipal Affairs and Housing (MMAH) has not yet confirmed the HPP allocation for 2026-2027, although the program fiscal year begins April 1. Confirmation from MMAH for 2025 funding was not confirmed until July 2025."
- **URL:** https://simcoe.civicweb.net/document/155930/CCW%202026-045%20-%20Homelessness%20Services%20Funding%20Alloc.pdf?handle=A07F634E004C497A95C24CCB4EB6B89C and https://simcoe.civicweb.net/document/155929/CCW%202026-045%20Schedule%201.pdf?handle=96261040D2E04AE4A5089C52D21A9CC5 — **LOADED-OK, PDF-extracted**
- **Bearing on our data:** **NEW CANDIDATES** — (a) Housing Retention programme / rent bank / energy arrears; (b) **Temporary Family Shelter Program** (explicitly "formerly referenced as the 'Motel Voucher Program'"); (c) **Housing Stability Fund** delivered by Empower Simcoe.
- **Confidence:** HIGH that these programmes are funded and named; MEDIUM on the family-facing application route (the staff report does not state where a family applies — Housing Retention is typically accessed through the County's Ontario Works / Housing offices and through the funded agencies).

### Housing Stability Fund — delivered by Empower Simcoe
- **Quote (Schedule 1, HPP contracts):** "Empower Simcoe | Housing Assistance | **Housing Stability Fund (previously Landlord Partnership and Landlord Damage Fund)** | 210,000.00"
- **Bearing on our data:** **NEW CANDIDATE** and a name correction — a Simcoe search for "Landlord Partnership Fund" / "Landlord Damage Fund" now points at the Housing Stability Fund.
- **Confidence:** HIGH on the rename and the delivery agent.

---

## Q4 — The County's funding-recipient list IS a programme index

Full 2026-2027 delivery-agent list from **CCW 2026-045 Schedule 1** (Feb 10 2026). Disability-relevant / family-facing entries flagged:

**Empower Simcoe** (developmental-services agency — the strongest disability hook in the list)
- Housing Resource Services — $931,171
- **Regional Housing First Program — $1,000,000**
- Housing Stability Fund (prev. Landlord Partnership and Landlord Damage Fund) — $210,000
- Temporary Family Shelter Program after hours service — $37,000

**Waypoint Centre for Mental Health Care** — "Assertive Street Outreach program — 2,800,000.00" (largest single HPP contract; mental-health hook)

**Human Services Navigators, library-based** (MHF envelope) — a walk-in navigation service in five libraries:
- Barrie Library $120,000 · Innisfil Library $120,000 · Collingwood Library $70,000 · Midland Library $70,000 · Orillia Library $70,000
- **Bearing on our data:** NEW CANDIDATE — a free, non-clinical, walk-in human-services navigator in five Simcoe libraries is directly relevant to a caregiver.

**Indigenous-specific**
- Barrie Area Native Advisory Circle (BANAC) — "Naadamaadiwag- Helping Each Other" $462,242
- Biminaawzogin Regional Aboriginal Women's Circle (BRAWC) — Transitional Housing – Indigenous $130,587; "Bagosenim-To Have Hope Project" $200,000

**Family / women-and-children facing**
- Salvation Army – Barrie — **Emergency Family Shelter $297,000**
- Redwood Park — Transitional Housing – Women and Children $136,000; Jubilee House $68,000; Rent Supplements – Lucy's Place $185,834.88
- Elizabeth Fry Society — Emergency Shelter – Women $845,868; Paula's Place rent supplements $65,958.48; Oxford Transitional Program $18,415; Supportive Rapid-Rehousing Orillia (14 units) $426,000; Re-Integration – Release from Provincial Institutions $257,362
- Huronia Transition / Rosewood Shelter — Emergency Shelter – Women $205,528
- Home Horizon — Transitional Housing – Youth $170,000
- Youth Haven Barrie — Emergency Shelter – Youth $514,165; Morton House Transitional Housing Youth $175,000
- SHIFT (Support & Hope for Individuals & Families) — Emergency Shelter $430,000
- The Busby Centre — Barrie $1,613,450; Collingwood $430,000; Lucy's Place supportive housing $660,000; **Barrie Breakfast Program $200,000**
- The Guesthouse Shelter — $527,563
- Lighthouse – Orillia Christian Centre — $1,560,000 + Supportive Housing $550,000
- Shelter Now — Transitional Housing $170,000
- Contact Community Services — Housing Resource Services $186,272; Housing First Case Management $238,728; Supportive Rapid Rehousing Collingwood (13 units) $431,470.08
- Community Connection — "Coordinated Access Virtual Access Point" $104,650 (this is 211-style access)
- One Community Solutions — Community Safety Teams (monthly billing)
- County + various providers — **Warming Centres $458,031**

**Domiciliary care homes funded monthly** (relevant to `prog_simcoe_discretionary_benefits`' Domiciliary Care element): Bayview Retirement Home, Blue Mountain Residence, Kayla House, Pine Villa Retirement, Residence of Lafontaine, Simcoe Terrace (×2), Windermere Gardens. **Seniors at Home** programme runs at Simcoe Terrace ($165,860).

**Confidence:** HIGH — this is the County's own approved allocation schedule, dated Feb 10 2026.

---

(sections Q5–Q7 and the HUNT RECORD follow; file is being extended)

ran out of search: no
