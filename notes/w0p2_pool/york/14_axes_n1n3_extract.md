# York W0P2 — STRUCTURED EXTRACT — FINDER 14, axes N1 / N2 / N3 (final sweep)
Source files: `14_axes_n1n3.md` · `14_axes_n1n3_hunt.md` · `14_sub_a_n2.md` (sub-agent A, axis N2) ·
`14_sub_b_n3.md` (sub-agent B, axis N3) · corrections in `00_corrections_14_axes.md`.
Judged ALREADY_CARRIED against `00_inventory_york.md` **and** a direct read of `data/local_resources.csv`
+ `data/programs.csv` (2026-08-19 ~21:15). No cross-family dedup attempted beyond a pool grep.

**Currency rule applied throughout:** every SHIP below carries at least one FIRST-PARTY dated
signal. Records resting only on a registry "Last Updated" are marked NEEDS-VERIFICATION, per the
Y080 lesson and critic S2-1.

---

## AXIS N1 — ATTENDANT SERVICES / PHYSICAL-DISABILITY SUPPORTIVE HOUSING, LOCAL DELIVERY

### 1. March of Dimes Canada — Attendant Outreach Services, York Region and South Simcoe
KIND: program (local delivery of a funded provincial service)
CATCHMENT: "Offers services throughout York Region (South to Steeles Avenue, North to Pefferlaw, East to Stouffville, West to Nobleton) and South Simcoe." (ASAC Application Guide, rev. 2026-06). Registry corroboration: "Area Served: York Region and South Simcoe" (centralhealthline 131079). Covers all nine municipalities.
DISABILITY_HOOK: QUOTED — "You are **16 years of age or older** · You have a **PERMANENT PHYSICAL DISABILITY** · You require ongoing **PHYSICAL ASSISTANCE** with activities of daily living such as bathing, dressing, transferring and toileting · **You must be able to direct your own services** · valid Ontario Health Card (OHIP)." Registry: "Adults 16 years and older living with a permanent physical disability."
AGES: 16+, no upper limit
COST: "Free" (registry) — Ontario Health funded. **SERVICE CEILING, quoted: "The monthly maximum number of Attendant Outreach Service hours available is 90 (Approximately 3 hours daily)."** Hours 6 am–midnight, pre-scheduled only; "Outreach cannot provide service on an on-call basis."
ROUTE: "Complete the Centre for Independent Living, Toronto ASAC application" — i.e. through `loc_cilt`, already carried. MoD's own site: "Ontario Residents in Toronto and York Region — March of Dimes Canada works closely with the Centre for Independent Living Toronto (CILT) and the Attendant Service Application Centre (ASAC), who created the form." Residents OUTSIDE Toronto/York use a different MoD-direct form.
URLS: https://cilt.ca/programs-and-services/asac/asac-application-and-guide/ — LOADED-OK (browser pane only) · https://cilt.ca/wp-content/uploads/2026/07/ASAC-Application-Guide-2026-06.pdf — LOADED-OK (browser + base64 + pypdf, 22 pp) · https://www.marchofdimes.ca/en-ca/programs/acsh/attendantcare — LOADED-OK via r.jina.ai · https://www.marchofdimes.ca/en-ca/programs/acsh — LOADED-OK via r.jina.ai (direct WebFetch returned EMPTY body — Incapsula) · https://www.centralhealthline.ca/displayservice.aspx?id=131079 — LOADED-OK · https://www.centrallhin.on.ca/aboutus/sub-regions.aspx — DEAD (do not store)
CONTACT: 13311 Yonge St, **Suite 203**, Richmond Hill ON L4E 3L6 · 905-773-7758 ext. 6216 · fax 905-773-5176 · Lyndsy Moffitt, Community Services Navigator, ext. 6216 · info@marchofdimes.ca · toll-free **CONFLICTED — see N1-C1**
CURRENCY_EVIDENCE: FIRST-PARTY ×2 — ASAC guide stamped "Revised: 2026 06"; marchofdimes.ca's own current regional contact list names York Region, and states "This program is funded by Ontario Health and is ISO 9001:2015 registered". Registry leg (131079, updated 2026-05-19) is corroboration only.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no (only `loc_modc_employment` = **Hamilton** employment services exists for MoD)
SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: Antonio carries the ASAC door (`loc_cilt`) and nothing behind it. This is the only in-your-own-home funded attendant service in York Region — the answer for a family that wants to stay put — and the 90-hour ceiling is the number that tells them whether that is possible.
SOURCE_SECTION: 14_axes_n1n3.md N1-0, N1-1

### 2. March of Dimes Canada — York Region Supportive Housing Program (3 sites)
KIND: program + facilities
CATCHMENT: the three buildings; applicants apply region-wide via ASAC
DISABILITY_HOOK: QUOTED — the ASAC gate (16+, permanent physical disability, self-directing). Richmond Hill site registry record (131080) adds: "Adults **16 years or older living with the effects of an acquired brain injury or a permanent physical disability**." Markham site registry record (131077, "Kin Village") adds: "Adults 16 years and older with **severe physical or multiple disabilities, acquired brain injury, and high care needs**" (e.g. multiple sclerosis, cerebral palsy).
AGES: 16+
COST: support services free. Rent — QUOTED, 2026-06: "**Rent subsidies may be available through an application for Rent-Geared-to-Income (RGI) housing for York region.**" (2021 guide said flatly "Rent subsidies are available" — the claim WEAKENED and the route became explicit.)
SITES (quoted unit counts, ASAC guide rev. 2026-06):
 · **Richmond Hill — 25 Marshall Street, L4C 0A3** — "2 two-bedroom apartments · 13 one-bedroom apartments". Registry name: **"Marshall Supportive Housing"** (131080).
 · **Markham — 65 Founders Way, L6C 1R6** — "3 three-bedroom accessible townhome units · 11 one-bedroom accessible townhome units". Registry name: **"Kin Village Supportive Housing Program"** (131077), area served "Markham and area", "assistance is offered up to 24 hours per day".
 · ⭐ **Thornhill — 919 Clark Avenue West, L4J 8C1** — "3 two-bedroom accessible townhome units · 6 one-bedroom accessible townhome units". **ABSENT from the 2021 guide, from the pool, and from every registry record the sweep touched.** See record 3 below for what this building is.
ROUTE: ASAC for the attendant service **+ a separate York Region RGI application** for the rent
URLS: ASAC guide 2026-06 — LOADED-OK · https://www.centralhealthline.ca/displayservice.aspx?id=131080 — LOADED-OK · https://www.centralhealthline.ca/displayservice.aspx?id=131077 — LOADED-OK (updated 2026-05-19) · https://www.marchofdimes.ca/en-ca/programs/acsh/nphl — LOADED-OK via r.jina.ai
CONTACT: as record 1; Kin Village record gives 65 Founders Way, Markham L6C 1R6 · 905-773-7758 · toll-free 1-800-567-0315
CURRENCY_EVIDENCE: ASAC guide revised 2026-06 (first-party; the only source that reveals the Thornhill site); MoD nphl page current (links a 2024-2025 NPHC Annual Report); registry records updated 2026-05-19.
FINDER_CONFIDENCE: high (existence, gate, route); medium on the Thornhill site's operational status
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **SHIP** — with the Thornhill site flagged **PHONE** for an open-and-taking-referrals confirm
RATIONALE: The building-tied half of the attendant answer, and the half a family most often confuses with the in-home half. The RGI split is a carried-program interaction (`prog_york_housing_subsidy`).
SOURCE_SECTION: 14_axes_n1n3.md N1-0, N1-2; corrections N1-C2, N1-C6

### 3. ⭐ Lou Fruitman Reena Residence (919 Clark Ave W, Thornhill/Vaughan) — ASAC attendant care INSIDE a Reena building
KIND: facility + interaction
CATCHMENT: Thornhill (City of Vaughan), L4J
DISABILITY_HOOK: QUOTED (CMHC/Reena release) — houses "adults and seniors with developmental disabilities, mental health challenges, and physical disabilities"; "**18 units designed for individuals with complex health needs**, featuring built-in ceiling tracks, specialized kitchens, washrooms, door openers and more"; "Tenants will have access to **24-hour-a-day supports**". The 9 units in the ASAC guide carry the ASAC physical-disability gate on top.
AGES: adults (ASAC stream 16+)
COST: 136 units bachelor→4-bedroom; CMHC National Housing Co-Investment Fund, "more than $17.9 million investment". Attendant service free; rent via RGI.
ROUTE: **two doors** — tenancy through Reena, attendant service through ASAC. A York family can obtain ASAC-funded attendant care *inside* a Reena building; nothing in the pool or `data/` says so.
URLS: https://www.newswire.ca/news-releases/creating-more-housing-for-those-who-need-it-in-thornhill-808231364.html — LOADED-OK (dated **2021-07-07**) · ASAC guide 2026-06 — LOADED-OK (lists MoD attendant service at this address)
CONTACT: via Reena (already carried) and MoD York (record 1)
CURRENCY_EVIDENCE: MIXED — the CMHC release is 2021-07-07 (opening); the **2026-06 ASAC guide** independently places a live MoD attendant-service allocation at the address, which is the current leg.
FINDER_CONFIDENCE: medium-high
ALREADY_CARRIED: **Reena YES** (`data/local_resources.csv` carries Reena; the pool has extensive Reena work). **This building and the MoD-attendant-service-inside-it: NO.**
SUGGESTED_DISPOSITION: **DEPTH** — attach to the carried Reena row, plus a `program_interactions` entry
RATIONALE: Not a new organisation, but a genuine multi-hop fact of exactly the kind the product exists for: the developmental-disability agency's building also hosts the physical-disability attendant system, reached through a completely different application.
⚠ OPEN: the ASAC guide gives **L4J 8C1**; property listings for 919 Clark Ave W give **L4J 3C8 / L4J 0A6**. Also unresolved whether the 9 ASAC townhome units are inside the 136-unit building or a separate townhome component. PHONE.
SOURCE_SECTION: 14_axes_n1n3.md N1-2; hunt record §N1 registry cross-check

### 4. March of Dimes Canada — Vaughan Congregate Care Program
KIND: program + facility
CATCHMENT: "Location: 49 Lebovic Campus Drive, Vaughan, ON L6A 4V4 (Bathurst St. & Carrville Rd.)"
DISABILITY_HOOK: QUOTED — "Vaughan Congregate Care program for **young adults aged 18-35 with complex medical needs. Applicants must have a physical disability with medical complexity.** Desire to live independently and to participate in the direction of their care needs to the best of his/her ability."
AGES: **18–35** — a hard published band, unchanged 2021→2026, entirely inside 0–65
COST: "2 three-bedroom apartments with private bedrooms and shared living areas and shared bathroom · 1 one-bedroom apartment"; rent via York Region RGI
ROUTE: ASAC. 24/7 shared-service model with home-and-community-care nursing.
URLS: ASAC guide 2026-06 — LOADED-OK. No first-party MoD page for this site (absent from the nphl locations page); no registry record found.
CONTACT: as record 1
CURRENCY_EVIDENCE: present in the 2026-06 first-party guide **with an updated cross-street** (2021 said "Bathurst Street and 16th Avenue"; 2026 says "Carrville Rd.") — evidence the entry is maintained, not carried forward.
FINDER_CONFIDENCE: medium-high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **SHIP**, with the 3-apartment capacity stated so a family knows the odds
RATIONALE: The only congregate/shared-living option in York for medically complex young adults with physical disability; the 18–35 band makes it precisely targetable.
⚠ The guide still names "Community Care Access Centre (Home and Community Care Support Services)" — a body twice-renamed; answer with **Ontario Health atHome (Central)**, already modelled.
SOURCE_SECTION: 14_axes_n1n3.md N1-3

### 5. ⭐ Participation House Markham (PHM) — organisation
KIND: provider (organisation)
CATCHMENT: QUOTED — "Participation House Markham offers a home to **more than 100 adults with disabilities in York Region.** We have **three group homes and four assisted living locations in Markham, Ontario.**"
DISABILITY_HOOK: QUOTED (own site) — "empowering **adults with physical and developmental disabilities**"; "creates a home for **adults living with disabilities** and their families." NOTE: broader than the ASAC gate; only the assisted-living buildings route through ASAC.
AGES: adults 18+ (Tony Wong Place 30+, see record 7)
COST: rent via York Region RGI; support services funded
ROUTE: **TWO DOORS.** Assisted living — QUOTED: "For more information, or to apply, please visit **https://cilt.ca/programs-and-services/asac/asac-application-and-guide**" (⭐ a York delivery agency's own live page confirming the carried `loc_cilt` route is current). Group homes — 24-hour nursing/PSW support, contact kim.peak@participationhouse.net; **no ASAC mention** → DSO/direct.
SITES (own contact page): *Group homes* — Butternut Lane Residence, 9 Butternut Lane, Markham L3P 3M1, 905-294-0944 · Farintosh House, 7811 Kennedy Rd, Markham L3R 2C8, 905-477-9925 · Frances DiCarlo House, 113 Henderson Ave, Thornhill L3T 2L3, 905-881-5155. *Assisted living* — Cedarcrest Manor, 225-20 Water St, Markham L3P 7P7, 905-472-5261 (8 one-bed) · Hagerman Corners, 205-4460 14th Ave, Markham L3R 1H1, 905-947-0547 (8 one-bed) · St. Luke's Lodge, 205-49 Green Lane, Thornhill L3T 7M9, 905-731-0792 (20 one-bed) · Tony Wong Place, 106-25 Deverill Ct, Markham L6G 0C7, 905-513-9660.
URLS: https://www.participationhouse.net/ — LOADED-OK (thin) · /whatwedo — LOADED-OK via r.jina.ai (curl returned Squarespace shell only — JS-rendered) · /contact — LOADED-OK via r.jina.ai · /sitemap.xml — LOADED-OK (27 URLs with lastmod) · centralhealthline 131388 (org), 131382, 131384, 131385, 131387, 143823, 174111 — listed in the taxonomy walk
CONTACT: 402–379 Church St, Markham L6B 0T1 · 905-294-1008 · fax 905-294-4471. **Placement/programs: 9 Butternut Lane, Markham L3P 3M1 · 905-294-0944 · postmaster@participationhouse.net** ("all general inquiries, including placement and programs"). Charity #118848738 RR0001.
CURRENCY_EVIDENCE: FIRST-PARTY, DATED, MULTIPLE — sitemap lastmod /getinvolved 2026-06-26, /news 2026-06-12, /contact 2026-05-28, /whatwedo 2026-05-11, /whoweare 2026-04-21; news items 2026-06-12, 2026-02-12, 2025-11-19 (new ED Ross Ste-Croix), 2025-11-18 (50th anniversary); live Acuity booking calendar. Plus listed in CILT's 2026-06 guide.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: **no** — and see N1-C3: `loc_participation_house_toronto` is a **different charity** (Scarborough M1H 1B4, no website)
SUGGESTED_DISPOSITION: **SHIP** as a `service_provider`, with the two-door intake split as the load-bearing fact
RATIONALE: The second of only two attendant-service organisations in York Region, an entirely uncarried 50-year-old charity with 7 residences, and the source of the strongest first-party confirmation that the ASAC route is live.
SOURCE_SECTION: 14_axes_n1n3.md N1-4; correction N1-C3

### 6. ⭐ Participation House Markham — Accessible Transportation Service
KIND: program
CATCHMENT: QUOTED — "**Area Served: York Region (and any address located within 10 km of York Region).**"
DISABILITY_HOOK: QUOTED — "a transportation service open to **any individual with a disability or mobility challenge in York Region who requires accessible transportation**"; "Transportation is open to **individuals of any age/ability**."
AGES: **any age, explicitly** — children included
COST: QUOTED — "**$30/trip** (one-way; destination must be within a **30-minute drive** of the pick-up location)"
ROUTE: Acuity Scheduling calendar (app.acuityscheduling.com/schedule/e0b9238e/appointment/92211670/calendar/13973338) **or** transportation@participationhouse.net. Hours "Monday-Friday (excluding holidays) from 9 am to 4 pm."
KEY CLAUSES, quoted: "Minors, individuals who require care during transport, and individuals who may exhibit disruptive behaviours during transport **must be accompanied by a caregiver. There will be no extra charge for a caregiver.**" · "**We cannot transport individuals who demonstrate aggressive behaviours.**" · driver is "a **certified Personal Support Worker (PSW)**… trained in safely securing and transporting individuals with disabilities" · "accessible vehicle".
URLS: https://www.participationhouse.net/whatwedo — LOADED-OK via r.jina.ai (lastmod 2026-05-11; section labelled "**NEW**")
CONTACT: transportation@participationhouse.net · 905-294-1008
CURRENCY_EVIDENCE: first-party page lastmod 2026-05-11, labelled NEW, live third-party booking system attached
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **SHIP**
RATIONALE: A completely different shape from the carried `prog_york_mobility_on_request` (YRT paratransit): no eligibility application, no registration, any age, caregiver rides free, priced. It is the answer for a family that does not qualify for or cannot wait out paratransit registration — and **for a child**, where registration is a real barrier. Charity-run, so the private-business exclusion does not apply. Flag as a possible Passport/SSAH spend route (PHM administers Passport for residents).
SOURCE_SECTION: 14_axes_n1n3.md N1-5

### 7. Participation House Markham — Tony Wong Place (Aging at Home)
KIND: facility
CATCHMENT: 25 Deverill Court, Markham L6G 0C7
DISABILITY_HOOK: QUOTED (rev. 2026-06) — "Tony Wong Shared Assisted Living is an aging at home program for adults **30 years of age and older**. Applicants must require support care services and have a desire to live independently and willingness to participate in directing their care to the best of their ability. **24-hour PSW care is provided on site.**" **PLUS a municipally-imposed gate, quoted: "(Due to Markham fire safety bylaws, applicants to this project must be able to independently transfer or be able to complete a supervised pivot transfer for safe evacuation in case of emergency)."**
AGES: **30+** ⭐ — the **2021 guide said 55+**. The band moved by 25 years between editions.
COST: rent via York Region RGI
ROUTE: ASAC
CAPACITY, quoted: "3 three-bedroom shared living apartments… for total **9 male clients** · 1 three-bedroom shared living apartment… for total **3 female clients**" — **gender-segregated, 12 places**
URLS: ASAC guide 2026-06 — LOADED-OK · centralhealthline 143823 — listed in taxonomy walk
CONTACT: 106-25 Deverill Court, Markham L6G 0C7 · 905-513-9660 · fax 905-470-1422
CURRENCY_EVIDENCE: ASAC guide rev. 2026-06, first-party
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **SHIP**, with 30+, the fire-bylaw transfer gate and the gender split all stated. **PHONE** to confirm 30+ is current.
RATIONALE: ⭐ **This record is the axis's proof of the currency rule.** Shipping from the 2021 mirror alone would have published a 55+ gate and told most in-scope families they were ineligible. It is the strongest concrete argument for the critic's S2-1 backfill of the ~20–25 registry-only SHIP rows.
SOURCE_SECTION: 14_axes_n1n3.md N1-7

### 8. Victoria House (Keswick, Georgina)
KIND: provider / residential care facility
CATCHMENT: QUOTED — "Keswick and surrounding area"
DISABILITY_HOOK: QUOTED — "Individuals **ages 30 and older with a mental illness** or senior citizens that need daily assistance". Service: "Home offering special care for people with mental health problems and for seniors * also provides accommodation for anyone who needs assistance with day-to-day living skills **on a private pay basis**".
⚠ **CATEGORY-TITLE TRAP:** the registry files this under "Assisted Living for Adults with **Physical Disabilities**". **Its eligibility prose contains no physical-disability gate at all.** Recorded exactly as the brief's test 4 demands — the prose, not the category, is the filter.
AGES: 30+ (plus a seniors stream)
COST: "Call for fee information; **subsidies available**" — private pay with subsidy
ROUTE: "Call for information"
URLS: https://www.centralhealthline.ca/displayservice.aspx?id=214467 — LOADED-OK
CONTACT: 961 Metro Rd N, Keswick ON L4P 3E9 · 905-989-1016. Accessibility: "Partially Accessible". Hours: daily 24 hours.
CURRENCY_EVIDENCE: **registry only** — "Last Updated: August 18, 2026" (one day before this sweep). **NO first-party leg found; no website located.**
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no (zero hits in `data/` or the pool)
SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION** — registry-only currency, exactly the Y080 shape. Also confirm whether the "subsidies" are York Region's residential-care subsidy.
RATIONALE: Worth pursuing because **Georgina is York's thinnest municipality in the pool** and this is a 24-hour supported residential setting there with a 30+ mental-health gate. If the subsidy is the Region's, it attaches to the `residential_care_subsidy` checklist cell.
SOURCE_SECTION: hunt record §N1 registry cross-check

### 9. Botsford Place (Newmarket)
KIND: provider / residential care facility
CATCHMENT: "Newmarket and surrounding area"
DISABILITY_HOOK: QUOTED — "**Males over the age of 18** with mental health problems or need assistance with activities of daily living". Service: "**Dual Licensed Housing with Supports and Home for Special Care for males 18 and over**" — life-skills programs, 24-hour supervision, medication management, meals, **16 beds**.
⚠ Same category-title trap as record 8 (filed under ABI and physical-disability assisted living; prose gates on mental health / ADL). ⚠ **"Not wheelchair accessible"** — stated by the record, and directly contradicts the category it is filed under.
AGES: 18+, **males only**
COST: not published
ROUTE: "Call to arrange appointment and to fill out application"
URLS: https://www.centralhealthline.ca/displayservice.aspx?id=130216 — LOADED-OK
CONTACT: 445 Botsford St, Newmarket ON L3Y 1T2 · 905-895-3983
CURRENCY_EVIDENCE: **registry only** — "Last Updated: April 1, 2026". No first-party leg found.
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION**
RATIONALE: A "Home for Special Care" is a provincial Ministry of Health residential designation — worth one check against the `residential_care_subsidy` cell. The male-only gate and the not-wheelchair-accessible note are both facts a family needs before they call.
SOURCE_SECTION: hunt record §N1 registry cross-check

### 10. York University–Seneca College Attendant Care Program
KIND: program
CATCHMENT: "on campus and in residence at York University Keele Campus and Seneca@York Campus"
DISABILITY_HOOK: QUOTED — "only open to **students, staff and faculty with a physical disability**"
AGES: 16+ (ASAC gate)
COST: free
ROUTE: ASAC
URLS: ASAC guide 2021-02 — LOADED-OK · centralhealthline 131081 — indexed under the org label "March of Dimes Canada - **Richmond Hill**" (which is how it read as a York Region record)
CURRENCY_EVIDENCE: ⚠ **present in the 2021 guide, ABSENT from the 2026-06 guide** as a separate supportive-housing entry
FINDER_CONFIDENCE: high (that it is not a York Region entity)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: **OUT-OF-SCOPE**
RATIONALE: **4700 Keele Street, North York, M3J 1P3 — an `M` postal code, i.e. TORONTO.** The critic listed it as "a third record… lead for the row build". "York University" and "North York" both contain the word York; neither is York Region. **Sixth M/L collision caught on this sweep.** Keep one line as routing knowledge for a York Region family whose young adult enrols at York U; do not build a York Region row. PHONE item logged on whether it still runs at all.
SOURCE_SECTION: 14_axes_n1n3.md N1-6

### 11. VERIFIED ABSENCE — no third attendant-service ORGANISATION in York Region behind the ASAC door
KIND: absence
METHOD: complete sequential read of all 22 pages of the **first-party, current (rev. 2026-06)** CILT ASAC Application Guide, whose provider sections are **geography-labelled by service class** ("– YORK REGION" vs "– TORONTO"). Not a keyword search. York-labelled blocks: Attendant Outreach (MoD); Supportive Housing (MoD ×3 sites, PH Markham ×3 sites); Shared Living (MoD Vaughan, PH Markham Tony Wong). Toronto-labelled: Access Independent Living Services, Bellwoods Centres, PACE Independent Living, Vibrant Community Health, North Yorkers for Disabled Persons, Participation House Toronto, MoD Meynell House, MoD Maple House, Gage Transition to Independent Living.
SUGGESTED_DISPOSITION: **ABSENCE** (high confidence, first-party, current)
RATIONALE: Closes the axis. **Two organisations, nine York programs/sites — that is the whole network behind the door Antonio already carries.**

### 12. VERIFIED ABSENCE — no transitional / life-skills attendant program, no Specialized Project, no Housing Hub in York Region
KIND: absence
METHOD: same read. "TRANSITIONAL AND LIFE SKILLS PROGRAMS" (pp. 20–21) = Bellwoods **MILE** (3 Concorde Gate, Toronto M3C 3N7) and **Gage Transition to Independent Living** (100 Merton St, Toronto M4S 3G1; now `uhn.ca/West_Park/…`, intake gtilintake@westpark.org) — both Toronto. "SPECIALIZED PROJECT" (p. 17) = MoD **Maple House**, 131/151/181 Mill St, Toronto **M5A** (ALC-discharge-funded, TCHC RGI). "HOUSING HUBS" (pp. 18–19) = **Deauville Place**, 5 Deauville Lane, Toronto M3C 0J8 and the **Sudbury Site**, 180 Sudbury St, Toronto M6J 0A8. All `M` postal codes.
SUGGESTED_DISPOSITION: **ABSENCE** — and worth shipping as a routing fact
RATIONALE: A York family who wants the "learn to direct attendants before you live alone" step **must travel to Toronto**. GTIL's gate, quoted: "18 years or above; have a physical disability requiring attendant services for personal care; motivated to learn skills for independent living… be able to return to the community with established discharge supports." That is a real, nameable hole in York's landscape and a useful answer in itself.

### 13. VERIFIED ABSENCE — March of Dimes owns no supportive housing in York Region
KIND: absence
METHOD: MoD's own **Non-Profit Housing Corporation** locations page enumerates its complete owned portfolio — Bishop Alexander Carter House (Sudbury), Jason's House (Hamilton), Jean and Howard Caine Apartments (Oakville), Standing Oaks (Sarnia), Wade Hampton House (Sudbury). No York entry. First-party and current (links a 2024-2025 annual report).
SUGGESTED_DISPOSITION: **ABSENCE**
RATIONALE: Corrects the critic's "Marshall Supportive Housing" framing (N1-C2). At all three York addresses MoD delivers the *service*; it is not the landlord — and 919 Clark Ave W is a **Reena** building (record 3).

### 14. NOT ESTABLISHED — whether any attendant/physical-disability supportive-housing provider serves York OUTSIDE the ASAC system
KIND: open item
WHAT I DID: cross-checked centralhealthline's taxonomy (not keyword search) — node **402596** "Assisted Living for Adults with Physical Disabilities" (14 records: 12 York + 2 outside), node **402594** "Assisted Living for Adults with Acquired Brain Injuries" (8 records), node **10363** "In-Home Personal Support" (**123 records: 73 York + 50 outside**), node **10276** "Respite Care Facilities for Adults with Disabilities" (14 records). This surfaced records 8, 9 and the Kin Village/Marshall building names — i.e. **the registry is NOT a subset of the ASAC guide**, which is the axis brief's "one index is not the network" warning landing.
WHAT REMAINS OPEN: node 10363's 73 York records are almost entirely **private home-care agencies** (out of scope per the brief) and I did not open them individually; a funded non-ASAC provider hiding among them cannot be ruled out. **211central.ca was NOT independently walked** — see the hunt record.
SUGGESTED_DISPOSITION: **DEPTH** for a later pass; does not block the build.

---

## AXIS N2 — SCHOOL/BOARD-MEDIATED TRANSITION-TO-EMPLOYMENT
*(Sub-agent A, `14_sub_a_n2.md`, 792 lines — COMPLETED; declared ~60 tool calls / ≈110 HTTP fetches
/ 1 WebSearch / no sub-agents. **I read the file back myself**, in full for the Project SEARCH,
PEAK, WEP, PEP, symposium and yorkworks blocks. Summary below; full evidence in that file.)*

**Headline: the axis was NOT a one-find axis.** The critic found Project SEARCH; the sweep found
**six SHIP, one NEEDS-VERIFICATION, three DEPTH, two verified ABSENCES and one live CORRECTION**.
Both boards run named, gated, in-scope transition-to-employment programs, and **not one of them was
carried**.

### 15. Project SEARCH — York Region (YRDSB × March of Dimes Canada × Markham YMCA)
KIND: program · DISABILITY_HOOK: QUOTED — "a one-year transition-to-work program designed to provide **young adults with intellectual and developmental disabilities** the skills and experience necessary to achieve competitive, integrated employment" ⚠ flagged **NO-ELIGIBILITY-PROSE (partial)** — that is the *purpose* statement; no admission criteria are published by YRDSB, MoDC, YMCA GTA **or** projectsearch.us.
**THE FOUR UNSETTLED FACTS — two settled, two genuinely unpublished:**
· **Host site — SETTLED: Markham Family YMCA, 101 YMCA Blvd, Unionville, ON L6G 0A1** (recovered from Project SEARCH's store-locator **JSON feed**, `cdn.storelocatorwidgets.com/json/…`, 792 sites — the map itself is JS-only). **L6G ✓.**
· **Cohort size — SETTLED: FOUR interns**, quoted "Meet the **four** student interns…" (YRDSB news 2026-01-15 / ENC 1180026 2026-01-20). **Say four, not "a cohort".**
· **Age band — NOT SETTLED.** Nobody publishes one. ⚠ **Do not infer it from WEP's 15–21 or PEAK's "last two years"** — the sub-agent explicitly refused the inference and so should the build.
· **Intake route — NOT SETTLED.** No family-facing door exists on any published page. Ship as "no published application route — ask your school's Special Education department / Work Experience Transition Coordinator."
· **2026-27 cohort — SETTLED AS "NOT ANNOUNCED"** (method: full text of both program pages + ~300 headlines across `/newsroom/news` pages 0–29 + the directory record). **An absence of announcement, not evidence of ending** — the one-year model started Oct 2025, so it is mid-cycle.
COST: internships are "three **volunteer** internship rotations" — **unpaid**. CURRENCY_EVIDENCE: three dated first-party signals (signing ceremony 2025-10-22; "four interns" 2026-01-15; a Board of Trustees Applause award) plus a live international-directory record.
ALREADY_CARRIED: no — **and Antonio carries the Halton analogue `prog_halton_project_search`**
SUGGESTED_DISPOSITION: **SHIP**, with the unknowns stated and no age band published. PHONE for age band + intake.

### 16. ⭐ YRDSB PEAK — Pathways to Employment and Applied Knowledge
DISABILITY_HOOK: QUOTED — "Ideal candidates… **having an identification of a Mild Intellectual Disability or Developmental Disability or Autism**; …typically entering their last two years of secondary school; able and willing to work 4-5 hours per day 5 days per week." SITES: "PEAK West - Thornhill SS / PEAK Central - Richmond Green SS / PEAK North - Huron Heights SS" — south, central and north York. ROUTE: teacher referral + interview; ⭐ **hard deadline, quoted: "A student profile must be completed by the teacher and forwarded to the Student Services Coordinator no later than November 15 for the following school year."** **Families cannot self-refer** — the lever is the classroom teacher and that date. ⚠ MEASURED-TRAP: the brochure's "able to work and transit **independently**" is a functional-independence screen that excludes a student needing a support person or door-to-door transit — carry the caveat. CURRENCY: brochure hosted under `/sites/default/files/2025-01/`; live page; three current schools.
SUGGESTED_DISPOSITION: **SHIP** — *the highest operational value on this axis.* A published deadline a caregiver will otherwise miss.

### 17. YRDSB Work Experience Program (WEP)
DISABILITY_HOOK: QUOTED — "an opportunity for **students in Special Education Programs**…"; "hands-on experience for students **(15 to 21 years of age) in non-credit earning Secondary School Community Class**". **AGES SETTLED: 15–21, published.** CURRENCY: YRDSB news **2025-09-24** — "a program that has been running for **40 years**", with staff, a student and an employer on the record.
SUGGESTED_DISPOSITION: **SHIP** — the feeder program families need named *before* PEAK or Project SEARCH.

### 18. YRDSB Transitions Hub + Transition Navigators
KIND: resource / intake-routing. Includes a "Skill Development for Day Program Pathway" track. CONTACT: **`transition.strategy@yrdsb.ca`** — the only published channel that reaches the right team.
SUGGESTED_DISPOSITION: **SHIP** as intake-routing, not a benefit.

### 19. ⭐ YCDSB Pathways to EmployABILITY Program (PEP)
DISABILITY_HOOK: QUOTED — "**Ideal student candidates for the PEP are: at least 16 years old; typically participating in non-credit programs; identified with a Mild Intellectual Disability (MID), Developmental Disability (DD) or Autism Spectrum Disorder (ASD)**…" **AGES: 16+, published.** ⭐ **A NAMED FUNDED SUPPORT, quoted: "Providing funding for transit as a means to travel to and from the workplace"** — plus transit/pedestrian training, AAC devices and assistive tech. ROUTE: "Admission into this program is via application in consultation with the Itinerant Work Experience Teacher and Special Education teacher." CONTACT: 320 Bloomington Rd W, Aurora **L4G 0M1** (L-postal ✓), 905-713-1211. Found inside a **`javascript:void(0)` JS accordion** — recovered from raw HTML.
CURRENCY: flyer "Revised Jan 2022" (outside the 6-month window) **but upgraded by record 20's live 2026 `pep@ycdsb.ca`**.
SUGGESTED_DISPOSITION: **SHIP.** ⭐ **E0c's measurement held again: the Catholic board publishes the eligibility, ages and funded supports the public board does not.**

### 20. YCDSB "Life After High School: Transition Planning Symposium"
DISABILITY_HOOK: QUOTED — "designed for **parents/guardians of students with developmental or intellectual disabilities**". Free. Dated **2026-05-07**, register by 2026-05-05, inquiries **pep@ycdsb.ca**.
SUGGESTED_DISPOSITION: **SHIP** as a recurring family event — and it is the leg that gives PEP a live 2026 contact. Treat as annual; re-check each spring.

### 21. March of Dimes Canada — Employment Services, York Region
DISABILITY_HOOK: QUOTED — "18 years and older with a disability or barrier"; Area Served: York Region; fees none. ⚠ **Three-way address/phone conflict** (Newmarket 25 Millard Ave W vs Richmond Hill 13311 Yonge) and **registry-only currency**.
SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION** (the Y080 shape). NB Antonio carries only `loc_modc_employment` = **Hamilton**.

### 22. DEPTH (3)
· **YCDSB Secondary Transition resource set** — 7-year plans + a named local-partner list. · **MoDC "Paving the Path to Work"** — **virtual only, absence stated by the operator**; not a York row. · **CS MonAvenir — Classe d'apprentissage alternatif (CAA), École catholique Pape-François, Stouffville** — ⭐ the **only French-language school-mediated work-placement route in York** (from the board's June-2026 annual report); reached via the CIPR, so DEPTH not a program.

### 23. ⭐ CORRECTION — `yorkworks.ca` closed **2021-03-31** and is still linked from every live YRDSB page
Quoted from its own front page: "**closing our offices permanently, effective March 31, 2021**." The URL returns **HTTP 200 (44 KB)** and looks like a working employment service; it appeared in the footer of **all 12 YRDSB pages the sub-agent fetched**, including the 2026 Transitions Hub. A placeholder "Toll-Free: 1-888-888-8888" sits in its header.
⚠ **This is the second `ldayr.org`-shaped case on this sweep** (200 serving a casino page) — and YRDSB **still publishes `info@ldayr.org`** too. **HTTP 200 is not liveness**, twice over, on the same board's site.
SUGGESTED_DISPOSITION: **ABSENCE / CORRECTION.** If any Antonio row or prose ever points at yorkworks.ca, remove it. Its closure notice does contain YRDSB's own municipality-by-municipality Employment Ontario referral list — but those are **generic EO providers with no disability hook** = routing knowledge, not rows, and the numbers are 2021-vintage.

### 24. VERIFIED ABSENCES on N2 (methods named)
1. **Project SEARCH is absent from YRDSB's entire Special Education / Transitions Hub tree** — METHOD: grep of raw HTML across 16 pages; the Adulthood page names only WEP and PEAK. **A real navigation gap: the board runs the program and its own transition tree does not mention it.**
2. **Exactly ONE Project SEARCH site in York Region** — METHOD: full enumeration of the operator's **792-record** directory JSON (26 Ontario sites). Toronto's M4G/M5G sites correctly excluded by the M-postal rule. ⭐ **The 26-site Ontario list is reusable by the Halton, Hamilton, Peel and Durham pools.**
3. **"Paving the Path to Work" is not offered in person in York** — absence stated by the operator.
4. **Conseil scolaire Viamonde publishes no disability-specific transition-to-employment program** — METHOD: sitemap enumeration; its co-op/PAJO eligibility is age/credit-based with no disability hook.

## AXIS N3 — DISABILITY CAMPS BY FACILITY GEOGRAPHY, OPERATOR-BLIND
*(Sub-agent B, file `14_sub_b_n3.md`. Same.)*
