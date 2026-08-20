# Finder 14 — York axes N1 / N2 / N3 — CANDIDATES

Written early, re-saved as the hunt ran. Companion files: `14_axes_n1n3_extract.md` (structured
extract + dispositions), `14_axes_n1n3_hunt.md` (queries, blocks, absences, method),
`00_corrections_14_axes.md` (row corrections diffed against `data/`).
Sub-agent files: `14_sub_a_n2.md` (axis N2), `14_sub_b_n3.md` (axis N3).

---

# AXIS N1 — ATTENDANT SERVICES AND PHYSICAL-DISABILITY SUPPORTIVE HOUSING, LOCAL DELIVERY

## N1-0 ⭐ THE ASAC PROVIDER ENUMERATION — the deliverable the axis was created for

**The question:** Antonio carries `loc_cilt` (ASAC — the door, `serves_municipalities` already
lists all nine York municipalities) and **zero delivery agencies**. ASAC's own words: one
application covers every attendant-service agency in Toronto and York Region. **That list is
finite and CILT publishes it.** Here it is.

**Source of the enumeration:** the **ASAC Application Guide**, published by CILT, obtained via
March of Dimes Canada's hosted copy (`marchofdimes.ca/en-ca/programs/acsh/yorkusenecaacp/Documents/ASAC-Application-Guide-2021-02.pdf`)
through `r.jina.ai` — **HTTP 200, 38,429 bytes, all 20 pages of text**. See the hunt record for
why the CILT-hosted 2026-04 copy could not be obtained (Cloudflare defeats curl AND r.jina.ai).
⚠ **This guide is stamped "Revised: 2021 02".** It is authoritative for the STRUCTURE of the
door and for WHO IS BEHIND IT; it is **not** a currency leg. Currency is carried per-record below
from first-party 2026 sources.

**The guide's own scope statement, quoted:**
> "ASAC is the centralized point of access for individuals with physical disabilities applying
> for Attendant Services in the city of Toronto and the York Region. With a single application,
> applicants can apply to a variety of projects and programs offered by different attendant
> service providers including supportive housing attendant services, attendant outreach services,
> transitional and life skills programs. ASAC manages the centralized waiting list for attendant
> services in Toronto and York Region. **ASAC receives and assesses applications for basic
> eligibility and forwards applicant information to Attendant Service Providers. ASAC does not
> provide Attendant Services or housing.**"

**The single eligibility gate for EVERYTHING behind this door, quoted verbatim:**
> "AM I ELIGIBLE FOR ATTENDANT SERVICES? Yes if… You have a valid Ontario Health Card (OHIP) ·
> You are **16 years of age or older** · You have a **PERMANENT PHYSICAL DISABILITY** · You
> require ongoing **PHYSICAL ASSISTANCE** with activities of daily living such as bathing,
> dressing, transferring and toileting. · **You must be able to direct your own services.** ·
> You must be able to have any medical/professional needs met by the existing community health
> network on a visitation basis. **IF YOU DO NOT MEET THE ABOVE ELIGIBILITY REQUIREMENTS YOUR
> APPLICATION FOR ATTENDANT SERVICES WILL NOT BE ACCEPTED.**"

And the guide's explicit warning to referrers — **the single most useful sentence for a family**:
> "Attendant Services are designed to meet the needs of adults with physical disabilities. While
> there are no upper age limits for applicants, the organizations listed in this Application Guide
> **specialize in providing a service (as directed by the consumer; doing with the consumer) and
> not in providing 'care' (as in caretaking; doing to the consumer) or 'supervision'.**"

Explicitly NOT provided (quoted): "Professional Services such as nursing care, physiotherapy,
occupational therapy, physician services; **respite care**; short term temporary services;
**supervision**; 'care' or taking responsibility for the person with a disability."

### THE YORK-SERVING PROVIDER LIST (complete, from the guide's own section headings)

Only **TWO organisations** deliver attendant services in York Region behind the ASAC door:
**March of Dimes Canada** and **Participation House Markham**. Everything else in the guide
(PACE Independent Living, Bellwoods Centres, North Yorkers for Disabled Persons, Participation
House Toronto, NABORS, Gage Transition to Independent Living, and MoD's own Meynell House) is
**Toronto-located**. Verified by the guide's own service-class headings, which are
geography-split — "ATTENDANT OUTREACH SERVICE – YORK REGION AND SOUTH SIMCOE", "SUPPORTIVE
HOUSING ATTENDANT SERVICE – YORK REGION", "SHARED LIVING ATTENDANT SERVICE -- YORK REGION" —
against "…– TORONTO" for the rest.

| # | Provider | Programme | Service class | Facility address | Postal |
|---|---|---|---|---|---|
| 1 | March of Dimes Canada | Attendant Outreach — York Region and South Simcoe | **Outreach — in YOUR OWN home** | (office) 13311 Yonge St, Suite 202, Richmond Hill | L4E 3L6 |
| 2 | March of Dimes Canada | York Region Supportive Housing — Richmond Hill | Supportive housing (designated building) | **25 Marshall Street, Richmond Hill** | L4C 0A3 |
| 3 | March of Dimes Canada | York Region Supportive Housing — Markham | Supportive housing (designated building) | **65 Founders Way, Markham** | L6C 1R6 |
| 4 | March of Dimes Canada | Vaughan Congregate Care Program | Shared living | **49 Lebovic Campus Drive, Vaughan** | L6A 4V4 |
| 5 | Participation House Markham | Cedarcrest Manor | Supportive housing, 24-hr on-site | **20 Water Street, Markham** (unit 225) | L3P 7P7 |
| 6 | Participation House Markham | Hagerman Corners | Supportive housing, 24-hr on-site | **4460 14th Avenue, Markham** (unit 205) | L3R 1H1 |
| 7 | Participation House Markham | St. Luke's Lodge | Supportive housing, 24-hr on-site | **49 Green Lane, Thornhill** (unit 205) | L3T 7M9 |
| 8 | Participation House Markham | Tony Wong Place — Aging at Home | Shared living, 24-hr PSW | **25 Deverill Court, Markham** (unit 106) | L6G 0C7 |

**All eight postal codes are `L`.** M-postal rule applied and it caught one — see N1-6.

⚠ **THE DISTINCTION THAT DECIDES THE ANSWER FOR A FAMILY, and that is routinely flattened:**
row 1 is attendant care **in your own home, anywhere in York Region, on a pre-scheduled basis
between 6 a.m. and midnight** — you keep your housing. Rows 2–8 are attendant care **only if you
move into that specific building**. The guide, quoted: "Attendant Outreach Services are provided
on a pre-scheduled basis **between the hours of 6 a.m. and midnight in the consumer's home**,
place of employment or place where consumers are pursuing adult education… **Services cannot be
provided on an on-call basis or as emergency services.**" versus "Traditional Supportive Housing
providers offer several accessible apartments integrated throughout a larger apartment building.
Attendant Services are offered on a pre-scheduled and **on-call 24-hour** basis."

---

## N1-1 ⭐ March of Dimes Canada — Attendant Outreach Services, York Region and South Simcoe
- **What it is:** free, funded, in-your-own-home attendant care (personal grooming, transferring, dressing, bathing, toileting, meals, ventilator and tracheotomy support) for adults with a permanent physical disability living anywhere in York Region — you do not have to move.
- **Who runs it:** March of Dimes Canada (national charity), local delivery arm; **funded by Ontario Health**.
- **Catchment, in the source's words (ASAC guide):** "Offers services throughout **York Region (South to Steeles Avenue, North to Pefferlaw, East to Stouffville, West to Nobleton); South Simcoe.**" ⚠ That boundary description is drawn on the **former Central LHIN** sub-region map, and the guide's boundary-map link (`centrallhin.on.ca/aboutus/sub-regions.aspx`) is **dead** — the LHINs were dissolved into Ontario Health. The four corners still describe the geography correctly and cover all nine municipalities; do not cite the LHIN URL.
- **Disability hook, quoted (ASAC guide, the gate for the whole door):** "You are **16 years of age or older** · You have a **PERMANENT PHYSICAL DISABILITY** · You require ongoing **PHYSICAL ASSISTANCE** with activities of daily living such as bathing, dressing, transferring and toileting · **You must be able to direct your own services.**" Corroborated by centralhealthline 131079 (critic's leg): "Adults 16 years and older living with a permanent physical disability."
- **Ages:** 16+, no upper limit published. **Inside the 0–65 band from 16 up.**
- **Cost:** free (Ontario Health funded). Rent is not involved — you stay in your own home.
- **How to apply:** the **ASAC application at CILT** — the door Antonio already carries. MoD's own page, quoted: "**Ontario Residents in Toronto and York Region** — March of Dimes Canada works closely with the Centre for Independent Living Toronto (CILT) and the Attendant Service Application Centre (ASAC), who created the form." Applicants outside Toronto/York use a *different*, MoD-direct form — a routing fact worth carrying.
- **URLs:** `https://www.marchofdimes.ca/en-ca/programs/acsh/attendantcare` — **LOADED-OK via r.jina.ai (200, 3,784 b)**; direct WebFetch of `/acsh` returned an EMPTY body (Incapsula) · `https://www.marchofdimes.ca/en-ca/programs/acsh` — **LOADED-OK via r.jina.ai (200, 9,114 b), Published Time header 2026-08-20** · ASAC guide PDF — **LOADED-OK via r.jina.ai (200, 20 pp)** · `https://www.centrallhin.on.ca/aboutus/sub-regions.aspx` — **DEAD (LHIN dissolved); do not store.**
- **Contact:** 13311 Yonge Street, Suite 202, Richmond Hill ON **L4E 3L6** · 905-773-7758 ext. 6216 · fax 905-773-5176 · **York Region toll-free 1-800-567-0315** (taken from marchofdimes.ca's own regional contact list, not from a registry — see correction N1-C1) · second site 351 Crowder Blvd, Suite 414, Newmarket (registry leg only, unverified first-party).
- **Currency evidence:** **FIRST-PARTY and dated** — marchofdimes.ca's attendant-care page names "York Region: 1-800-567-0315" in its current regional contact list and states "This program is **funded by Ontario Health** and is **ISO 9001:2015 registered**"; the `/acsh` fetch carried a `Published Time: Thu, 20 Aug 2026` header. Plus centralhealthline 131079 "last completely updated 2026-05-19" (registry leg, secondary).
- **Confidence:** HIGH.
- **Modality + provenance:** axis N1; found by pulling the ASAC provider enumeration out of the CILT application guide via the MoD-hosted copy.
- **New?** YES. `data/local_resources.csv` carries only `loc_modc_employment` (**Hamilton employment services**) for March of Dimes. No York attendant row exists.

## N1-2 ⭐ March of Dimes Canada — York Region Supportive Housing (Richmond Hill + Markham)
- **What it is:** accessible apartments in two designated York buildings with attendant services on a pre-scheduled **and on-call 24-hour** basis.
- **Who runs it:** March of Dimes Canada.
- **Catchment:** the two buildings themselves (you must live there). Applicants apply region-wide through ASAC.
- **Disability hook, quoted:** the ASAC gate above (16+, permanent physical disability, self-directing). Critic's registry leg for the Richmond Hill site (centralhealthline 131080): "Adults **16 years or older living with the effects of an acquired brain injury or a permanent physical disability**" — note the ABI branch, which the ASAC guide's blanket gate does not mention.
- **Ages:** 16+.
- **Cost:** "Rent subsidies are available." Support services free.
- **Sites and unit counts, quoted from the ASAC guide:**
  - **Richmond Hill — 25 Marshall Street, L4C 0A3** (Yonge St & 16th Ave): "2 two bedroom apartments · 13 one bedroom apartments" = **15 units**.
  - **Markham — 65 Founders Way, L6C 1R6** (Woodbine Ave & 16th Ave): "3 three bedroom accessible townhome units · 11 one bedroom accessible townhome units" = **14 units**.
- **How to apply:** ASAC.
- **URLs:** ASAC guide — LOADED-OK · `https://www.marchofdimes.ca/en-ca/programs/acsh/nphl` — **LOADED-OK via r.jina.ai (200, 10,695 b)**.
- **⚠ A CORRECTION TO THE CRITIC'S FRAMING (see N1-C2):** the critic named this "Marshall Supportive Housing" as though MoD owned it. **MoD's own Non-Profit Housing Corporation locations page lists exactly five buildings — Bishop Alexander Carter House (Sudbury), Jason's House (Hamilton), Jean and Howard Caine Apartments (Oakville), Standing Oaks (Sarnia), Wade Hampton House (Sudbury) — and NO York site.** So 25 Marshall St and 65 Founders Way are buildings where MoD delivers *attendant service*, not buildings MoD owns. Do not tell a family to apply to MoD for the apartment; the attendant service comes via ASAC and the tenancy is a separate landlord relationship.
- **Currency evidence:** the nphl page is first-party and current (it links a **2024-2025 NPHC Annual Report**); the two York sites' *current* unit counts rest on the 2021 guide → **NEEDS-VERIFICATION on unit counts specifically.** Existence and route are solid.
- **Confidence:** MEDIUM-HIGH (existence/route high; unit counts and the exact building relationship 2021-dated).
- **New?** YES.

## N1-3 March of Dimes Canada — Vaughan Congregate Care Program (shared living)
- **What it is:** a shared-living congregate-care site in Vaughan for young adults with physical disability plus medical complexity, with 24/7 attendant care.
- **Catchment:** the site — **49 Lebovic Campus Drive, Vaughan L6A 4V4** (Bathurst St & 16th Ave).
- **Disability hook + AGE BAND, quoted:** "Vaughan Congregate Care program for **young adults aged 18-35 with complex medical needs. Applicants must have a physical disability with medical complexity.** Desire to live independently and to participate in the direction of their care needs to the best of his/her ability."
- **Ages:** **18–35** — a hard, narrow, published band. Entirely inside 0–65.
- **Cost / units, quoted:** "2 three shared living apartments with private bedrooms and shared bathroom · 1 one bedroom apartment · **Apartments are rent-assist** … Rent subsidies are available."
- **Service model, quoted:** "Care needs can be met within the community through the delivery of **24/7 services and supports including March of Dimes Canada (MODC) attendant care, Community Care Access Centre (CCAC) nursing** and other CCAC professional services in a shared service model." ⚠ "CCAC" is a **defunct** body name (CCACs → LHINs → Ontario Health atHome). The 2021 guide's language is stale here; the current partner is **Ontario Health atHome (Central)**, which Antonio already models.
- **How to apply:** ASAC.
- **URLs:** ASAC guide — LOADED-OK. **No first-party MoD page for this site found** (it is not on the nphl locations page).
- **Currency evidence:** **NONE first-party.** 2021 guide only, with two stale institutional names inside its own description.
- **Confidence:** LOW-MEDIUM.
- **Disposition:** **NEEDS-VERIFICATION** — a tiny (≈3-unit) site whose only evidence is a five-year-old guide. Exactly the shape the currency rule was written for.
- **New?** YES.

## N1-4 ⭐ Participation House Markham (PHM) — the second York attendant provider, and a whole uncarried organisation
- **What it is:** a Markham charity (charity reg. **#118848738 RR0001**) that has run housing and support for adults with disabilities in York Region for over 50 years — **three group homes and four assisted-living buildings**, plus adult day services, an adult literacy program, a Passport-spend route, and a **new accessible transportation service** (N1-5).
- **Who runs it:** Participation House Markham — an independent charity. ⚠ **NOT the same organisation as `loc_participation_house_toronto`**, which Antonio already carries (Participation House Toronto Parent Association, 1 Burnview Crescent, Scarborough M1H 1B4, no website). Different charity, different site, different domain (`participationhouse.net`), different intake. **This is a live name-collision trap** — see correction N1-C3.
- **Catchment, in the source's own words:** "Participation House Markham offers a home to **more than 100 adults with disabilities in York Region.** We have **three group homes and four assisted living locations in Markham, Ontario.**"
- **Disability hook, quoted (own site):** "empowering **adults with physical and developmental disabilities**" · "creates a home for **adults living with disabilities** and their families." ⚠ Note this is BROADER than the ASAC gate — PHM serves developmental disability too, but **only its four assisted-living buildings route through ASAC** (which is physical-disability-only). The **group homes route through DSO**, not ASAC. That split is the operative fact.
- **Ages:** adults (18+). Tony Wong Place is 55+ (see N1-7).
- **How to apply — TWO DIFFERENT DOORS, quoted from the org's own page:**
  - **Assisted living:** "We support independent living with assistance in four rental buildings… For more information, or to apply, please visit **https://cilt.ca/programs-and-services/asac/asac-application-and-guide**." ⭐ **This is the first-party, 2026-dated confirmation that the ASAC route is CURRENT** — a York delivery agency's own live page pointing at CILT's application. It also confirms the current CILT URL path.
  - **Group homes:** "Our group homes offer a caring environment with **24-hour support from our skilled nursing staff and Personal Support Workers (PSWs)**." Contact `kim.peak@participationhouse.net`; nursing `nelya.kotlyarova@participationhouse.net`. (No ASAC mention → DSO/direct.)
  - Assisted-living vacancies: `amanda.hammond@participationhouse.net`.
- **The seven residences, from the org's own contact page (addresses + direct phones):**
  - *Group homes:* **Butternut Lane Residence**, 9 Butternut Lane, Markham L3P 3M1, 905-294-0944 · **Farintosh House**, 7811 Kennedy Road, Markham L3R 2C8, 905-477-9925 · **Frances DiCarlo House**, 113 Henderson Avenue, Thornhill L3T 2L3, 905-881-5155.
  - *Assisted living:* **Cedarcrest Manor**, 225-20 Water Street, Markham L3P 7P7, 905-472-5261 · **Hagerman Corners**, 205-4460 14th Avenue, Markham L3R 1H1, 905-947-0547 · **St. Luke's Lodge**, 205-49 Green Lane, Thornhill L3T 7M9, 905-731-0792 · **Tony Wong Place**, 106-25 Deverill Court, Markham L6G 0C7, 905-513-9660.
  - ⚠ **The three group homes appear NOWHERE in the ASAC guide** — the guide only lists what is behind the ASAC door. Anyone who enumerated the ASAC roster alone would carry 4 of PHM's 7 sites. **Both enumerations were needed.** (This is the axis's own "one index is not the network" lesson landing.)
- **URLs:** `https://www.participationhouse.net/` — **LOADED-OK (WebFetch, thin Squarespace homepage)** · `https://www.participationhouse.net/whatwedo` — **LOADED-OK via r.jina.ai; curl returned Squarespace shell HTML only (JS-rendered)** · `https://www.participationhouse.net/contact` — **LOADED-OK via r.jina.ai** · `https://www.participationhouse.net/sitemap.xml` — **LOADED-OK (curl, 27 URLs with lastmod dates)** · `https://www.participationhouse.net/s/PHM_StrategicPlan.pdf` — linked, not fetched.
- **Contact:** 402 – 379 Church Street, Markham ON L6B 0T1 · 905-294-1008 · fax 905-294-4471. **Administration and all placement/program enquiries: 9 Butternut Lane, Markham ON L3P 3M1 · 905-294-0944 · postmaster@participationhouse.net** ("For information and all general inquiries, **including placement and programs**"). Media: media@participationhouse.net.
- **Currency evidence:** **FIRST-PARTY, DATED, MULTIPLE.** The sitemap's own `lastmod` values: `/getinvolved` **2026-06-26**, `/news` **2026-06-12**, `/contact` **2026-05-28**, `/whatwedo` **2026-05-11**, `/whoweare` **2026-04-21**; news items "PHM Resident a Published Author" (2026-06-12), "PHM Partnering with BIG" (2026-02-12), "Welcome Ross Ste-Croix" (new Executive Director, 2025-11-19), "50th Celebration" (2025-11-18). A live Acuity booking calendar for the transport service. **No registry leg needed.**
- **Confidence:** HIGH.
- **New?** YES — entirely uncarried, and the pool contains only a passing mention.

## N1-5 ⭐ Participation House Markham — Accessible Transportation Service (region-wide, any age, any disability)
- **What it is:** a booked accessible-vehicle ride service with a PSW driver, open to anyone in York Region with a disability or mobility challenge. **PHM's own page labels it "NEW".**
- **Who runs it:** Participation House Markham (charity).
- **Catchment, quoted:** "**Area Served: York Region (and any address located within 10 km of York Region).**"
- **Disability hook, quoted:** "a transportation service open to **any individual with a disability or mobility challenge in York Region who requires accessible transportation**" · "Transportation is open to **individuals of any age/ability**."
- **Ages:** **any age** — explicitly. Children included (with the caregiver rule below).
- **Cost, quoted:** "**$30/trip** (one-way; destination must be within a **30-minute drive** of the pick-up location)."
- **The caregiver provision (the disability hook that makes this a row, quoted):** "Minors, individuals who require care during transport, and individuals who may exhibit disruptive behaviours during transport **must be accompanied by a caregiver. There will be no extra charge for a caregiver.**" Exclusion, quoted: "**We cannot transport individuals who demonstrate aggressive behaviours.**"
- **Service guarantees, quoted:** "Transportation shall be provided in an **accessible vehicle**" · "PHM will provide a driver who is a **certified Personal Support Worker (PSW)** and who has been trained in safely securing and transporting individuals with disabilities."
- **Hours, quoted:** "Monday-Friday (excluding holidays) from **9 am to 4 pm**."
- **How to book:** an **Acuity Scheduling** calendar (`app.acuityscheduling.com/schedule/e0b9238e/appointment/92211670/calendar/13973338`) **or** `transportation@participationhouse.net`.
- **URLs:** `https://www.participationhouse.net/whatwedo` — LOADED-OK via r.jina.ai (lastmod **2026-05-11**) · the Acuity booking URL — present and linked (a live third-party booking system is itself an operation signal).
- **Currency evidence:** first-party page lastmod **2026-05-11**, labelled NEW, with a live external booking calendar.
- **Confidence:** HIGH.
- **Why it matters:** Antonio carries `prog_york_mobility_on_request` (YRT paratransit, eligibility-gated, region-run). **This is a different shape entirely** — no eligibility application, any age, any disability, same-day-bookable, caregiver rides free, priced. It is the answer for the family who does not qualify for or cannot wait for Mobility On-Request, and for a child (paratransit registration is a barrier for kids). **It also sits in `snow_or_yard_assistance`-adjacent territory of things families ask for constantly and Antonio has one answer to.**
- **New?** YES.
- **⚠ Scope check:** PHM is a **charity**, not a private business — the brief's private-business exclusion does not bite. It charges a fee, but so do carried recreation programs.

## N1-6 ⚠ York University–Seneca College Attendant Care Program — **OUT OF SCOPE FOR YORK REGION** (the M-postal rule firing)
The critic listed centralhealthline record **131081** as "a third record… students; lead for the row build."
**It is not a York Region entity.** The ASAC guide, quoted: "**York University / Seneca College@York** — **4700 Keele Street, North York, M3J 1P3**; 70 The Pond Road (Finch Avenue W. & Keele Street) — Providing service on campus and in residence at York University Keele Campus and Seneca@York Campus; **only open to students, staff and faculty with a physical disability**."
- **`M3J` is a TORONTO postal code.** "York University" and "North York" both contain the word York and neither is York Region. This is the sixth collision the M-postal rule has caught on this sweep.
- **Disposition: OUT-OF-SCOPE for the York Region build** (it is a Toronto-located, campus-membership-gated program). Worth one line as *routing knowledge* for a York Region family whose young adult enrols at York U — but it is not a York Region row. **Do not build it as one.**

## N1-7 Participation House Markham — Tony Wong Place (Aging at Home), 55+ — PARTIAL scope
- **Quoted:** "Tony Wong Shared Assisted Living is an **aging at home program for adults 55 years of age and older**. Applicants must require support care services and have a desire to live independently and willingness to participate in directing their care… **24 hour PSW care provided on site.**" Units: "3 three bedroom shared living apartments… – male clients (9 clients) · 1 three bedroom shared living apartment… – female clients (3 clients)" = **12 clients**, and the units are **gender-segregated** — an operative fact.
- **Ages:** 55+, **no upper limit**. V1's population bound is ≤65, so the **55–64 slice is IN scope** and 65+ is not. Same partial shape as Whitchurch-Stouffville's 55–64 tax-deferral stream.
- **Disposition:** SHIP with the age band and the gender split stated explicitly; flag that most of its intake is outside V1's band.

## N1-8 VERIFIED ABSENCES on axis N1 (method named)
- **There is no third York attendant-service organisation behind the ASAC door.** METHOD: complete read of all 20 pages of the ASAC Application Guide, whose sections are **geography-labelled by service class** ("– YORK REGION" vs "– TORONTO"); every provider block in the document was read, not keyword-searched. York-labelled blocks: Attendant Outreach (MoD), Supportive Housing (MoD + PH Markham), Shared Living (MoD Vaughan + PH Markham Tony Wong). Toronto-labelled blocks: PACE, Bellwoods (MILE + Housing Hub), North Yorkers for Disabled Persons, Participation House Toronto, NABORS (Chord Co-op, Courtyards Co-op), Gage Transition to Independent Living (West Park), MoD Meynell House, PACE Bello Horizonte. ⚠ **Caveat that keeps this honest: the guide is 2021.** A provider added 2022–2026 would not appear. The 2026-04 guide exists at `cilt.ca/wp-content/uploads/2026/04/ASAC-Application-April-2026.pdf` and **could not be retrieved** (Cloudflare defeats curl AND r.jina.ai) — **this is the single highest-value open item on the axis.**
- **No MoD-OWNED supportive housing exists in York Region.** METHOD: MoD's own Non-Profit Housing Corporation locations page enumerates its complete portfolio — Sudbury ×2, Hamilton, Oakville, Sarnia. No York entry. First-party, current (links a 2024-2025 annual report).
- **No transitional / life-skills attendant program is delivered in York Region.** METHOD: the guide's "TRANSITIONAL AND LIFE SKILLS PROGRAMS" section contains exactly two entries — Bellwoods MILE (3 Concorde Gate, Toronto M3C 3N7) and Gage Transition to Independent Living (100 Merton St, Toronto M4S 3G1). Both Toronto. A York family wanting the "learn to direct attendants before you live alone" step must travel to Toronto. **That is itself a shippable routing fact and a real gap in York's landscape.**

---

# AXIS N2 — school/board-mediated transition-to-employment
See `14_sub_a_n2.md` (sub-agent A) and the roll-up in `14_axes_n1n3_extract.md`.

# AXIS N3 — disability camps by facility geography, operator-blind
See `14_sub_b_n3.md` (sub-agent B) and the roll-up in `14_axes_n1n3_extract.md`.
