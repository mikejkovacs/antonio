# Finder 14 — York axes N1 / N2 / N3 — CANDIDATES

Companion files: `14_axes_n1n3_extract.md` (structured extract + dispositions),
`14_axes_n1n3_hunt.md` (queries, blocks, absences, method), `00_corrections_14_axes.md` (row
corrections diffed against `data/`). Sub-agents: `14_sub_a_n2.md` (N2), `14_sub_b_n3.md` (N3).

---

# AXIS N1 — ATTENDANT SERVICES AND PHYSICAL-DISABILITY SUPPORTIVE HOUSING, LOCAL DELIVERY

## N1-0 ⭐⭐ THE ASAC PROVIDER ENUMERATION — complete, first-party, and CURRENT (revision 2026-06)

**The question:** Antonio carries `loc_cilt` (ASAC — the door; `serves_municipalities` already
lists all nine York municipalities) and **zero delivery agencies**. ASAC's own words: one
application covers every attendant-service agency in Toronto and York Region. **That list is
finite, CILT publishes it, and here it is.**

**THE SOURCE — and how it was obtained, because it took four attempts and the last one is the
lesson.** The live document is the **ASAC Application Guide, "Revised: 2026 06", 22 pages**, at
`https://cilt.ca/wp-content/uploads/2026/07/ASAC-Application-Guide-2026-06.pdf`.
- cilt.ca is **Cloudflare-challenged**: curl (browser UA) → **403**; `r.jina.ai` → **200 but 482
  bytes of "Performing security verification"** (⚠ a 200 that is a BLOCKED fetch).
- **The browser pane cleared the challenge** (navigate → wait 6s → challenge auto-passes), which
  also revealed that the URL circulating in search results (`…/2026/04/ASAC-Application-April-2026.pdf`)
  is **superseded** — the page's own link is the **2026/07-hosted, 2026-06-revised** guide.
- The PDF could not be inflated in-page (the browser sandbox's CSP breaks `DecompressionStream`),
  and it downloads rather than renders. It was transferred out by base64 through the browser tool's
  **oversized-result-to-disk** path and reassembled with `pypdf`. **Full method in the hunt record —
  this is a reusable route for any Cloudflare-protected PDF.**
- A **2021-02** copy of the same guide is mirrored, unprotected, on March of Dimes' own site and is
  reachable via `r.jina.ai` (Incapsula yields where Cloudflare does not). **I diffed 2021 against
  2026 and the differences are where most of the value below came from.**

**The guide's scope statement, quoted (2026-06):**
> "ASAC is the centralized point of access for individuals with physical disabilities applying for
> Attendant Services in the city of Toronto and York Region… ASAC manages the centralized waiting
> list for attendant services in Toronto and York Region. ASAC receives and assesses applications
> for eligibility and forwards applicant information to Attendant Service Providers. **ASAC does
> not provide Attendant Services or housing.**"

**The single gate for EVERYTHING behind this door, quoted verbatim (2026-06, unchanged from 2021):**
> "AM I ELIGIBLE FOR ATTENDANT SERVICES? Yes if… You have a valid Ontario Health Card (OHIP) · You
> are **16 years of age or older** · You have a **PERMANENT PHYSICAL DISABILITY** · You require
> ongoing **PHYSICAL ASSISTANCE** with activities of daily living such as bathing, dressing,
> transferring and toileting · **You must be able to direct your own services** · You must be able
> to have any medical/professional needs met by the existing community health network on a
> visitation basis. **IF YOU DO NOT MEET THE ABOVE ELIGIBILITY REQUIREMENTS YOUR APPLICATION FOR
> ATTENDANT SERVICES WILL NOT BE ACCEPTED.**"

The guide's warning to referrers — the single most useful sentence for a family:
> "Attendant Services are designed to meet the needs of adults with physical disabilities. While
> there are no upper age limits for applicants, the organizations listed in this Application Guide
> **specialize in providing a service (as directed by the consumer; doing with the consumer) and
> not in providing 'care' (as in caretaking; doing to the consumer) or 'supervision'.**"

Explicitly NOT provided, quoted: "Professional Services such as nursing care, physiotherapy,
occupational therapy, physician services; **respite care**; short term temporary services;
**supervision**; 'care' or taking responsibility for the person with a disability."

### ⭐ THE COMPLETE YORK-SERVING PROVIDER LIST (ASAC guide 2026-06)

**Exactly TWO organisations deliver attendant services in York Region: March of Dimes Canada and
Participation House Markham.** Between them they run **nine York programs/sites**. Every other
provider in the guide — Access Independent Living Services, Bellwoods Centres, PACE Independent
Living, **Vibrant Community Health** (new in 2026), North Yorkers for Disabled Persons,
Participation House Toronto, MoD Meynell House, MoD Maple House, Gage Transition to Independent
Living — is **Toronto-located**.

| # | Provider | Programme | Service class | Facility address | Postal | Units |
|---|---|---|---|---|---|---|
| 1 | March of Dimes Canada | Attendant Outreach — York Region & South Simcoe | **Outreach — in YOUR OWN home, region-wide** | (office) 13311 Yonge St, **Suite 203**, Richmond Hill | L4E 3L6 | n/a — **90 hrs/month cap** |
| 2 | March of Dimes Canada | York Region Program — Richmond Hill | Supportive housing (designated building) | **25 Marshall Street, Richmond Hill** | L4C 0A3 | 2×2-bed + 13×1-bed = **15** |
| 3 | March of Dimes Canada | York Region Program — Markham | Supportive housing | **65 Founders Way, Markham** | L6C 1R6 | 3×3-bed + 11×1-bed townhomes = **14** |
| 4 | March of Dimes Canada | **York Region Program — Thornhill ⭐ NEW** | Supportive housing | **919 Clark Avenue West, Thornhill** | L4J 8C1 | 3×2-bed + 6×1-bed townhomes = **9** |
| 5 | March of Dimes Canada | Vaughan Congregate Care Program | Shared living, 24/7 | **49 Lebovic Campus Drive, Vaughan** | L6A 4V4 | 2×3-bed + 1×1-bed = **3 apts** |
| 6 | Participation House Markham | Cedarcrest Manor | Supportive housing, 24-hr on-site | **20 Water Street, Markham** | L3P 7P7 | **8** ×1-bed |
| 7 | Participation House Markham | Hagerman Corners | Supportive housing, 24-hr on-site | **4460 14th Avenue, Markham** | L3R 1H1 | **8** ×1-bed |
| 8 | Participation House Markham | St. Luke's Lodge | Supportive housing, 24-hr on-site | **49 Green Lane** ⚠ see N1-C4 | L3T 5W4 / L3T 7M9 | **20** ×1-bed |
| 9 | Participation House Markham | Tony Wong Place — Aging at Home | Shared living, 24-hr PSW | **25 Deverill Court, Markham** | L6G 0C7 | 12 clients (9M / 3F) |

**All nine postal codes are `L`.** The M-postal rule caught one collision — see **N1-6**.

⚠ **THE DISTINCTION THAT DECIDES THE ANSWER FOR A FAMILY, and that is routinely flattened.**
Row 1 is attendant care **in your own home, anywhere in York Region — you keep your housing**.
Rows 2–9 are attendant care **only if you move into that specific building**. Quoted (2026-06):
> "Attendant Outreach Services are provided in the consumer's home between the hours of **6 am and
> midnight** on a pre-scheduled basis. **Outreach cannot provide service on an on-call basis.**
> **The monthly maximum number of Attendant Outreach Service hours available is 90 (Approximately
> 3 hours daily).**"
versus supportive housing, where "Attendant Services are offered on a pre-scheduled and **on-call
24-hour** basis." **The 90-hour/month ceiling is the number that tells a family whether staying
home is even possible** — and it is new in the 2026 guide (absent from 2021).

---

## N1-1 ⭐ March of Dimes Canada — Attendant Outreach Services, York Region and South Simcoe
- **What it is:** free, Ontario-Health-funded attendant care delivered **in your own home** anywhere in York Region — personal grooming, transferring, dressing, bathing, toileting, meals, ventilator and tracheotomy support — capped at 90 hours a month. You do not have to move.
- **Who runs it:** March of Dimes Canada (national charity), York delivery arm. **Funded by Ontario Health; ISO 9001:2015 registered** (first-party).
- **Catchment, quoted (2026-06):** "Offers services throughout **York Region (South to Steeles Avenue, North to Pefferlaw, East to Stouffville, West to Nobleton) and South Simcoe.**" Those four corners cover all nine municipalities. ⚠ The 2021 guide framed this as the **Central LHIN** boundary and linked `centrallhin.on.ca/aboutus/sub-regions.aspx` (**dead — LHINs dissolved**); the **2026 guide has dropped the LHIN link and renamed the block "CENTRAL ONTARIO HEALTH"**. Cite the 2026 wording; never store the LHIN URL.
- **Disability hook, quoted:** the ASAC gate — "16 years of age or older · PERMANENT PHYSICAL DISABILITY · require ongoing PHYSICAL ASSISTANCE with activities of daily living · **must be able to direct your own services**." Corroborated by centralhealthline 131079: "Adults 16 years and older living with a permanent physical disability."
- **Ages:** 16+, no upper limit. In-scope from 16 up.
- **Cost:** free. **Service ceiling: 90 hours/month (~3 hrs/day), pre-scheduled only, 6 am–midnight, no on-call, no emergency service.**
- **How to apply:** the **ASAC application at CILT** — the door Antonio already carries. MoD's own page, quoted: "**Ontario Residents in Toronto and York Region** — March of Dimes Canada works closely with the Centre for Independent Living Toronto (CILT) and the Attendant Service Application Centre (ASAC), who created the form." Residents **outside** Toronto/York use a different MoD-direct form — a routing fact worth carrying.
- **URLs:** `https://cilt.ca/programs-and-services/asac/asac-application-and-guide/` — **LOADED-OK (browser pane only; 403 to curl, blocked-200 to r.jina.ai)** · `https://cilt.ca/wp-content/uploads/2026/07/ASAC-Application-Guide-2026-06.pdf` — **LOADED-OK (browser + base64 + pypdf), 22 pp, revised 2026-06** · `https://www.marchofdimes.ca/en-ca/programs/acsh/attendantcare` — **LOADED-OK via r.jina.ai (200, 3,784 b)**; direct WebFetch of `/acsh` returned an **EMPTY body** (Incapsula) · `https://www.marchofdimes.ca/en-ca/programs/acsh` — **LOADED-OK via r.jina.ai, `Published Time: 2026-08-20`**.
- **Contact:** 13311 Yonge Street, **Suite 203**, Richmond Hill ON **L4E 3L6** · 905-773-7758 ext. 6216 · fax 905-773-5176 · **toll-free: SEE N1-C1 — the two sources conflict and the 2026 guide contradicts itself.**
- **Currency evidence:** **FIRST-PARTY ×2, both 2026** — the ASAC guide is stamped "Revised: 2026 06", and marchofdimes.ca's own regional contact list names York Region with a live number and states the Ontario Health funding. Registry leg (centralhealthline 131079, updated 2026-05-19) is corroboration, not the load-bearing leg. **Passes the currency rule cleanly.**
- **Confidence:** HIGH. **Disposition: SHIP.**
- **New?** YES. `data/local_resources.csv` carries only `loc_modc_employment` (**Hamilton employment services**) for March of Dimes.

## N1-2 ⭐ March of Dimes Canada — York Region Supportive Housing Program (THREE sites, one of them new)
- **What it is:** accessible apartments and townhomes in three designated York buildings with attendant services on a pre-scheduled **and on-call 24-hour** basis.
- **Catchment:** the buildings themselves; applicants apply region-wide through ASAC.
- **Disability hook, quoted:** the ASAC gate (16+, permanent physical disability, self-directing). The registry leg for the Richmond Hill site (centralhealthline 131080) adds a branch the guide does not state: "Adults **16 years or older living with the effects of an acquired brain injury or a permanent physical disability**."
- **Ages:** 16+.
- **Sites, quoted from the 2026-06 guide:**
  - **Richmond Hill — 25 Marshall Street, L4C 0A3** (Yonge St & 16th Ave): "2 two-bedroom apartments · 13 one-bedroom apartments."
  - **Markham — 65 Founders Way, L6C 1R6** (Woodbine Ave & 16th Ave): "3 three-bedroom accessible townhome units · 11 one-bedroom accessible townhome units."
  - ⭐ **Thornhill — 919 Clark Avenue West, L4J 8C1** (Bathurst St & Clark Ave West): "3 two-bedroom accessible townhome units · 6 one-bedroom accessible townhome units." **THIS SITE DOES NOT EXIST IN THE 2021 GUIDE.** It is absent from the critic's find, from the whole York pool, and from every registry record the sweep touched. **It was added between 2021 and 2026 and is visible only in the current first-party guide** — the single clearest vindication of the currency rule on this axis. Its municipality is Vaughan/Markham-boundary Thornhill; L4J is **Vaughan**.
- **Cost, quoted (2026-06):** "**Rent subsidies may be available through an application for Rent-Geared-to-Income (RGI) housing for York region.**" ⚠ **This is a WEAKER and DIFFERENTLY-ROUTED claim than the 2021 guide's flat "Rent subsidies are available."** The 2026 wording routes the family to York Region's RGI process — i.e. to `prog_york_housing_subsidy`, **which Antonio already carries**. That is a program interaction worth writing: *attendant supportive housing does not come with its own subsidy; you apply for RGI separately, and being offered a unit is not being offered a subsidy.*
- **How to apply:** ASAC (for the attendant service) **+ York Region RGI (for the rent)** — two applications, a fact families reliably get wrong.
- **URLs:** ASAC guide 2026-06 — LOADED-OK · `https://www.marchofdimes.ca/en-ca/programs/acsh/nphl` — **LOADED-OK via r.jina.ai (200, 10,695 b)**.
- **⚠ CORRECTS THE CRITIC'S FRAMING (see N1-C2):** the critic called this "Marshall Supportive Housing" as though MoD owned the building. **MoD's own Non-Profit Housing Corporation page enumerates its entire owned portfolio — Bishop Alexander Carter House (Sudbury), Jason's House (Hamilton), Jean and Howard Caine Apartments (Oakville), Standing Oaks (Sarnia), Wade Hampton House (Sudbury) — and contains NO York site.** MoD delivers *attendant service* at 25 Marshall / 65 Founders Way / 919 Clark; it is not the landlord. Do not tell a family to apply to MoD for the apartment.
- **Currency evidence:** ASAC guide revised **2026-06** (first-party, and the source that reveals the Thornhill site) + the nphl page linking a **2024-2025 NPHC Annual Report**.
- **Confidence:** HIGH. **Disposition: SHIP** (the Thornhill site as a distinct, newly-surfaced fact).
- **New?** YES — all three sites; Thornhill is new to the sweep entirely.

## N1-3 March of Dimes Canada — Vaughan Congregate Care Program (shared living)
- **What it is:** a three-apartment shared-living congregate-care site in Vaughan for young adults with physical disability plus medical complexity, with 24/7 attendant care.
- **Location, quoted (2026-06):** "**49 Lebovic Campus Drive, Vaughan, ON L6A 4V4 (Bathurst St. & Carrville Rd.)**" — ⚠ the cross-street was "Bathurst Street and 16th Avenue" in 2021; the 2026 guide corrects it to Carrville Rd.
- **Disability hook + AGE BAND, quoted:** "Vaughan Congregate Care program for **young adults aged 18-35 with complex medical needs. Applicants must have a physical disability with medical complexity.** Desire to live independently and to participate in the direction of their care needs to the best of his/her ability."
- **Ages:** **18–35** — a hard, narrow, published band, entirely inside 0–65. **Unchanged between 2021 and 2026.**
- **Units, quoted:** "2 three-bedroom apartments with private bedrooms and shared living areas and shared bathroom · 1 one-bedroom apartment." **Rent: "may be available through an application for RGI housing for York region."**
- **Service model, quoted:** 24/7 supports "including March of Dimes Canada (MODC) attendant care, **Community Care Access Centre (Home and Community Care Support Services)**, nursing and other Home and Community Care Support professional services in a shared service model." ⚠ **Still a stale body name even in the 2026 guide** — CCAC → HCCSS → **Ontario Health atHome**, which Antonio already models as the Central branch. The guide has updated "CCAC" to "(Home and Community Care Support Services)" but HCCSS itself was folded into Ontario Health atHome. Answer with the current name.
- **How to apply:** ASAC.
- **URLs:** ASAC guide 2026-06 — LOADED-OK. **No first-party MoD page for this site** (absent from the nphl locations page).
- **Currency evidence:** present in the **2026-06** first-party guide with an updated cross-street — i.e. someone maintained this entry. **This resolves the doubt I recorded from the 2021-only draft.**
- **Confidence:** MEDIUM-HIGH (existence and gate solid; no operator page of its own). **Disposition: SHIP**, with the tiny capacity (3 apartments) stated so a family knows the odds.
- **New?** YES.

## N1-4 ⭐ Participation House Markham (PHM) — the second York attendant provider, and a whole uncarried organisation
- **What it is:** a Markham charity (**#118848738 RR0001**) that has run housing and support for adults with disabilities in York Region for over 50 years — **three group homes and four assisted-living buildings**, plus adult day services, an adult literacy program, a Passport-spend route, and a **new accessible transportation service** (N1-5).
- ⚠ **NOT the same organisation as `loc_participation_house_toronto`**, which Antonio already carries (Participation House Toronto Parent Association, 1 Burnview Crescent, Scarborough **M1H 1B4**, no website). Different charity, different city, different domain (`participationhouse.net`), different intake. **Both appear in the ASAC guide, in different sections.** See correction **N1-C3** — this is a live name-collision trap sitting in `data/` right now.
- **Catchment, in the org's own words:** "Participation House Markham offers a home to **more than 100 adults with disabilities in York Region.** We have **three group homes and four assisted living locations in Markham, Ontario.**"
- **Disability hook, quoted (own site):** "empowering **adults with physical and developmental disabilities**" · "creates a home for **adults living with disabilities** and their families." ⚠ **Broader than the ASAC gate** — PHM serves developmental disability too, but **only its assisted-living buildings route through ASAC** (physical-disability-only). **The group homes do not.** That split is the operative fact for a family.
- **How to apply — TWO DIFFERENT DOORS, quoted from the org's own page:**
  - **Assisted living:** "We support independent living with assistance in four rental buildings… For more information, or to apply, please visit **https://cilt.ca/programs-and-services/asac/asac-application-and-guide**." ⭐ **This is a York delivery agency's own live 2026 page pointing at the ASAC application — the first-party confirmation that the route Antonio's `loc_cilt` row describes is CURRENT**, and it independently confirms the exact CILT URL path.
  - **Group homes:** "Our group homes offer a caring environment with **24-hour support from our skilled nursing staff and Personal Support Workers (PSWs)**." Contact `kim.peak@participationhouse.net`; nursing `nelya.kotlyarova@participationhouse.net`. No ASAC mention → DSO/direct.
  - Assisted-living vacancies: `amanda.hammond@participationhouse.net`.
- **The seven residences, from the org's own contact page (addresses + direct phones):**
  - *Group homes (NOT in the ASAC guide):* **Butternut Lane Residence**, 9 Butternut Lane, Markham L3P 3M1, 905-294-0944 · **Farintosh House**, 7811 Kennedy Road, Markham L3R 2C8, 905-477-9925 · **Frances DiCarlo House**, 113 Henderson Avenue, Thornhill L3T 2L3, 905-881-5155.
  - *Assisted living:* **Cedarcrest Manor**, 225-20 Water Street, Markham L3P 7P7, 905-472-5261 · **Hagerman Corners**, 205-4460 14th Avenue, Markham L3R 1H1, 905-947-0547 · **St. Luke's Lodge**, 205-49 Green Lane, Thornhill L3T 7M9, 905-731-0792 · **Tony Wong Place**, 106-25 Deverill Court, Markham L6G 0C7, 905-513-9660.
  - ⚠ **The three group homes appear NOWHERE in the ASAC guide** — the guide lists only what is behind the ASAC door. **An agent who enumerated the ASAC roster alone would carry 4 of PHM's 7 sites.** The axis's own "one index is not the network" lesson, landing on its own seed source. **Both enumerations were required.**
- **Other PHM programs (all uncarried):** **Adult Day Services** — "engaging activities for residents of our group and assisted living homes, **as well as community members where space allows**" (pool therapy, gym, sensory, community outings) — the "where space allows" clause makes this a *community* day program, not just a resident amenity. **Adult Literacy Program** — "supports **graduates from high school** in building skills for community contribution" (numeracy, communication, computer, job skills, independent living); virtual delivery since 2020. **Passport:** "Participation House Markham ensures access to the Ontario Passport Program for all residents" — a named Passport-spend route.
- **URLs:** `https://www.participationhouse.net/` — **LOADED-OK (WebFetch; thin Squarespace homepage)** · `/whatwedo` — **LOADED-OK via r.jina.ai; curl returned Squarespace shell HTML only (JS-rendered — a fetch-only agent would have seen nothing)** · `/contact` — **LOADED-OK via r.jina.ai** · `/sitemap.xml` — **LOADED-OK (curl; 27 URLs with lastmod dates)** · `/s/PHM_StrategicPlan.pdf` — linked, not fetched.
- **Contact:** 402 – 379 Church Street, Markham ON L6B 0T1 · 905-294-1008 · fax 905-294-4471. **Administration, and the address for all placement and program enquiries: 9 Butternut Lane, Markham ON L3P 3M1 · 905-294-0944 · postmaster@participationhouse.net** (own words: "For information and all general inquiries, **including placement and programs**"). Media: media@participationhouse.net.
- **Currency evidence:** **FIRST-PARTY, DATED, MULTIPLE — no registry leg needed.** Sitemap `lastmod`: `/getinvolved` **2026-06-26** · `/news` **2026-06-12** · `/contact` **2026-05-28** · `/whatwedo` **2026-05-11** · `/whoweare` **2026-04-21**. News: "PHM Resident a Published Author" (2026-06-12), "PHM Partnering with BIG" (2026-02-12), "Welcome Ross Ste-Croix" — new Executive Director (2025-11-19), "50th Celebration" (2025-11-18). Plus a live Acuity booking calendar (N1-5). **And CILT's 2026-06 guide lists it.**
- **Confidence:** HIGH. **Disposition: SHIP** (as a `service_provider` resource, with the two-door intake split as the load-bearing fact).
- **New?** YES — entirely uncarried.

## N1-5 ⭐ Participation House Markham — Accessible Transportation Service (region-wide, ANY age, any disability)
- **What it is:** a booked accessible-vehicle ride service with a certified-PSW driver, open to anyone in York Region with a disability or mobility challenge. PHM's own page labels it "**NEW**".
- **Catchment, quoted:** "**Area Served: York Region (and any address located within 10 km of York Region).**"
- **Disability hook, quoted:** "a transportation service open to **any individual with a disability or mobility challenge in York Region who requires accessible transportation**" · "Transportation is open to **individuals of any age/ability**."
- **Ages:** **any age, explicitly.** Children included.
- **Cost, quoted:** "**$30/trip** (one-way; destination must be within a **30-minute drive** of the pick-up location)."
- **The caregiver provision — the clause that makes this a row, quoted:** "Minors, individuals who require care during transport, and individuals who may exhibit disruptive behaviours during transport **must be accompanied by a caregiver. There will be no extra charge for a caregiver.**" Exclusion, quoted: "**We cannot transport individuals who demonstrate aggressive behaviours.**"
- **Service guarantees, quoted:** "Transportation shall be provided in an **accessible vehicle**" · "PHM will provide a driver who is a **certified Personal Support Worker (PSW)** and who has been trained in safely securing and transporting individuals with disabilities."
- **Hours, quoted:** "Monday-Friday (excluding holidays) from **9 am to 4 pm**."
- **How to book:** an **Acuity Scheduling** calendar (`app.acuityscheduling.com/schedule/e0b9238e/appointment/92211670/calendar/13973338`) **or** `transportation@participationhouse.net`.
- **Currency evidence:** first-party page, lastmod **2026-05-11**, labelled NEW, with a live third-party booking system attached.
- **Confidence:** HIGH. **Disposition: SHIP.**
- **Why it matters:** Antonio carries `prog_york_mobility_on_request` (YRT paratransit — eligibility application, registration, regional). **This is a different shape entirely:** no eligibility application, any age, bookable directly, caregiver rides free, priced and predictable. It is the answer for the family who does not qualify for or cannot wait out Mobility On-Request registration, and **for a child**, where paratransit registration is a real barrier. It is also a plausible **Passport/SSAH-spendable** transport route (PHM administers Passport for residents) — flag for the build.
- **Scope check:** PHM is a **charity**, not a private business — the brief's private-business exclusion does not bite.
- **New?** YES.

## N1-6 ⚠ York University–Seneca College Attendant Care Program — **OUT OF SCOPE** (the M-postal rule firing, 6th catch)
The critic listed centralhealthline **131081** as "a third record… students; lead for the row build."
**It is not a York Region entity.** ASAC guide 2021, quoted: "**York University / Seneca College@York** — **4700 Keele Street, North York, M3J 1P3**; 70 The Pond Road — Providing service on campus and in residence at York University Keele Campus and Seneca@York Campus; **only open to students, staff and faculty with a physical disability**."
- **`M3J` is TORONTO.** "York University" and "North York" both contain the word York; neither is York Region.
- ⚠ **In the 2026-06 guide this program no longer appears as a separate supportive-housing entry at all** — worth one line at build: it may have been folded or discontinued. Either way it is not a York Region row.
- **Disposition: OUT-OF-SCOPE.** Keep one line as *routing knowledge* for a York Region family whose young adult enrols at York U. **Do not build it as a York Region row.**

## N1-7 Participation House Markham — Tony Wong Place (Aging at Home) — ⭐ THE AGE GATE MOVED
- **Quoted (2026-06):** "Tony Wong Shared Assisted Living is an aging at home program for adults **30 years of age and older**. Applicants must require support care services and have a desire to live independently and willingness to participate in directing their care to the best of their ability. **24-hour PSW care is provided on site.**"
- ⭐ **The 2021 guide said "55 years of age and older." The 2026 guide says 30.** Had I shipped from the 2021 mirror alone I would have written a 55+ row and told most in-scope families they were ineligible. **This is the currency rule paying for itself inside a single record**, and it is the strongest argument in this file for re-verifying the ~20–25 registry-only SHIP rows the critic flagged in S2-1.
- **Ages:** **30+**, no upper limit → the **30–65 band is fully in scope**.
- **⭐ A UNIQUE, MUNICIPALLY-IMPOSED ELIGIBILITY GATE, quoted:** "(**Due to Markham fire safety bylaws**, applicants to this project must be able to **independently transfer or be able to complete a supervised pivot transfer for safe evacuation** in case of emergency)." A fire-code-driven mobility floor — not in the 2021 guide, not in any registry record, and exactly the kind of gate that wastes a family's month if it is not stated up front.
- **Units, quoted:** "3 three-bedroom shared living apartments… for total **9 male clients** · 1 three-bedroom shared living apartment… for total **3 female clients**" — **gender-segregated, 12 places total.** Operative.
- **Confidence:** HIGH. **Disposition: SHIP**, with the 30+ band, the fire-bylaw transfer gate and the gender split all stated.

## N1-8 VERIFIED ABSENCES on axis N1 — method named, and now FIRST-PARTY CURRENT
- **There is no third attendant-service ORGANISATION in York Region behind the ASAC door.** METHOD: complete read of all 22 pages of the **2026-06** ASAC Application Guide — the authoritative roster, whose sections are **geography-labelled by service class** ("– YORK REGION" vs "– TORONTO"). Every provider block was read in sequence, not keyword-searched. **York-labelled:** Attendant Outreach (MoD), Supportive Housing (MoD ×3 sites, PH Markham ×3 sites), Shared Living (MoD Vaughan, PH Markham Tony Wong). **Toronto-labelled:** Access Independent Living Services, Bellwoods Centres, PACE Independent Living, Vibrant Community Health, North Yorkers for Disabled Persons, Participation House Toronto, MoD Meynell House, MoD Maple House, Gage Transition to Independent Living. ⚠ **This absence is now current, not 2021-stale** — that was the axis's biggest open risk and it is closed.
- **No transitional / life-skills attendant program is delivered in York Region.** METHOD: the 2026-06 guide's "TRANSITIONAL AND LIFE SKILLS PROGRAMS" section (pp. 20–21) contains exactly two entries — **Bellwoods MILE** (3 Concorde Gate, Toronto M3C 3N7) and **Gage Transition to Independent Living** (100 Merton St, Toronto M4S 3G1, now at `uhn.ca/West_Park/…`, intake `gtilintake@westpark.org`). Both Toronto. **A York family who wants the "learn to direct attendants before you live alone" step must travel to Toronto.** That is itself a shippable routing fact and a real, nameable hole in York's landscape.
- **No Specialized Project and no Housing Hub in York Region.** METHOD: same read. Specialized Project (p. 17) = MoD **Maple House**, 131/151/181 Mill St, Toronto **M5A** — ALC-discharge-funded, TCHC RGI. Housing Hubs (pp. 18–19) = **Deauville Place**, 5 Deauville Lane, Toronto M3C 0J8 and the **Sudbury Site**, 180 Sudbury St, Toronto M6J 0A8. All `M`.
- **No MoD-OWNED supportive housing exists in York Region.** METHOD: MoD's own Non-Profit Housing Corporation locations page enumerates its complete portfolio — Sudbury ×2, Hamilton, Oakville, Sarnia. No York entry. First-party and current (links a 2024-2025 annual report).
- **⚠ ONE ABSENCE I DID NOT ESTABLISH:** whether any attendant-care or physical-disability supportive-housing provider serves York **outside** the ASAC system. ASAC is the door for the funded system, but a non-ASAC provider would be invisible to this method. See the hunt record for the registry cross-check I ran and its limits.

---

## N1 CORRECTIONS (full diffs against `data/` in `00_corrections_14_axes.md`)
- **N1-C1** — the March of Dimes York toll-free number: **three sources, two numbers, and the 2026 guide contradicts itself.** PHONE.
- **N1-C2** — "Marshall Supportive Housing" is not an MoD-owned building; MoD's own portfolio page excludes York.
- **N1-C3** — `loc_participation_house_toronto` vs Participation House Markham: two distinct charities, one carried, and nothing in the row warns of the collision.
- **N1-C4** — St. Luke's Lodge: CILT's 2026 guide and PHM's own contact page disagree on **both municipality and postal code**.
- **N1-C5** — `loc_cilt`'s stored fetchability note and URLs can be improved: the browser pane DOES clear cilt.ca, and the guide URL is now stable and dated.

---

# AXIS N2 — school/board-mediated transition-to-employment
See `14_sub_a_n2.md` (sub-agent A) and the roll-up in `14_axes_n1n3_extract.md`.

# AXIS N3 — disability camps by facility geography, operator-blind
See `14_sub_b_n3.md` (sub-agent B) and the roll-up in `14_axes_n1n3_extract.md`.
