# York W0P2 — STRUCTURED EXTRACT of the FINDER 16 file family (axes Z1 + Z2)
Source files: `16_axes_z1z2.md` · `16_axes_z1z2_hunt.md` · `16_sub_a_z1_fire.md` (sub-agent A, Z1) ·
`16_sub_b_z2_ow.md` (sub-agent B, Z2 Ontario Works items).
Judged ALREADY_CARRIED against `00_inventory_york.md` **and** a live parse of
`notes/w0p2_pool/york/york_pool.csv` (**353 rows**) at the timestamp named in each record.
No cross-family dedup attempted.

---

### 1. CTN Family Fund — Children's Treatment Network of Simcoe York ⭐
KIND: program
CATCHMENT: quoted from CTN's own families page — *"We serve York Region and Simcoe County, but some of our services extend to Central and West Toronto, Dufferin, Halton, Peel, Waterloo and Wellington."*
DISABILITY_HOOK: QUOTED — *"The CTN Family Fund helps address some of these pressures by providing modest, financial support for essential needs not fully funded through other sources."* Population is CTN's own: families of children and youth with disabilities and developmental needs facing financial barriers. ⚠ **No explicit eligibility criteria and no cap are published** — the gate is the service provider's judgement plus an internal Family Fund Policy that lives on CTN's provider-only Network Hub.
AGES: CTN's population (children and youth; CTN is the 0–18 children's treatment centre for Simcoe-York). Not separately stated on the fund page.
COST: free to the family; the fund PAYS the family. Quoted use: *"Support may be used for items such as **transportation to appointments, therapeutic or safety equipment and some medications**."* No amounts or caps published.
ROUTE: ⚠ **THE OPERATIONAL TRAP — a family cannot apply directly.** Quoted: *"If you are a family that would like to apply for support from the CTN Family Fund, please **talk with one of your current service providers**."* The provider must read the Family Fund Policy and complete the Family Fund Application Form on the Network Hub. Same referral-is-made-by-the-professional shape as Inclusion Support Services / R.I.S.E. (Y139).
URLS: `https://www.ctnsy.ca/About-Us/CTN-Family-Fund.aspx` — **LOADED-OK** (21:50) · parent `https://www.ctnsy.ca/families.aspx` — **LOADED-OK** (WebFetch and curl+browser-UA, 200, 50,573 B) · sibling `https://www.ctnsy.ca/Online-Resource-Centre/Financial-Support.aspx` and `…/Funding-Finance-and-Planning.aspx` — enumerated from the parent's raw HTML, **not loaded**.
CONTACT: **CTNfamilyfund@ctnsy.ca** · 1-866-377-0286 · Children's Treatment Network, **13175 Yonge St., Richmond Hill, ON L4E 0G6** (L-postal ✓ York Region).
CURRENCY_EVIDENCE: first-party — CTN's own news items on the same site dated **June–July 2026**; live dedicated mailbox; the fund has its own permanent page in the About Us tree.
FINDER_CONFIDENCE: high on existence, route and contact; medium on operation (no cap, no criteria, no disbursement figures published).
ALREADY_CARRIED: **no** — `family support fund` = **0 hits** across all 353 pool rows (21:39:20); `family fund` = **1 hit** and it is a different entity (Jennifer Ashley Children's Charity, a diagnosis-gated charity fund from `03_cmsm`). Re-checked **21:50:36**. CTNSY itself is carried as `loc_ctn_simcoe_york` [intake_routing] — **this fund is not on that row**.
SUGGESTED_DISPOSITION: **SHIP** (as depth on `loc_ctn_simcoe_york`, or as its own program row).
RATIONALE: ⭐ **The direct York analogue of ErinoakKids' Family Support Fund** — the Z2 gap item that prompted the search, found on the first serious probe. Antonio carries CTN as a routing body and says nothing about the fact that CTN holds money for families. The three named uses (appointment transport, therapeutic/safety equipment, some medications) are precisely the out-of-pocket costs that fall between ADP, OAP and Passport, and the fund page's own framing is that it covers *"essential needs not fully funded through other sources."* The **provider-applies** rule is the fact that decides whether a family ever gets it.
SOURCE_SECTION: 16_axes_z1z2.md §Z2 Tier 2

### 2. myRide Travel Training — York Region Transit ⭐
KIND: program
CATCHMENT: York Region (YRT's service area); the programme also targets *"Newcomers to York Region"*, i.e. residency-framed.
DISABILITY_HOOK: QUOTED — *"The following groups are potential candidates for the myRide program: Seniors not familiar with taking transit; **Persons with disabilities**; Newcomers to York Region; Individuals preparing to enter the workforce."* And the purpose sentence: *"Travel training can empower people to use transit so they can travel spontaneously, become more independent and improve their quality of life."* ⚠ Disability is a **named candidate group, not a gate** — the programme is open: *"for customers of **all ages and abilities** who need additional knowledge and skills in order to use YRT independently."*
AGES: *"all ages"* — quoted. In-population 0–65 throughout.
COST: QUOTED — *"Note: there is **no cost** to participate in travel training, except for your own transit fare."*
ROUTE: *"For more information on myRide Travel Training, please call **1-844-727-2663** or email **myride@york.ca**."* Three delivery shapes published: *"Train-the-trainer presentations · Individual travel training · Transit overview presentations to community organizations"* — i.e. a school or agency can book it for a group, and a family can book 1:1.
URLS: `https://www.yrt.ca/en/travelling-with-us/myride-travel-training.aspx` — **LOADED-OK** (curl + browser UA, 200, 99,517 B, 21:48) · parent `https://www.yrt.ca/en/travelling-with-us/travelling-with-us.aspx` and sibling `…/accessibility-and-accommodation.aspx` — **LOADED-OK** (200, 109,691 B) · found by enumerating `https://www.yrt.ca/sitemap.xml` (**92 URLs**, LOADED-OK).
CONTACT: 1-844-727-2663 · myride@york.ca (both on the page).
CURRENCY_EVIDENCE: ⚠ **the row's weak point** — the page carries no date. First-party dated signals on the same site: the fare chart's *"Fares increased on July 1, 2026"* and the sitemap itself. **Recommend one dated confirmation before SHIP.**
FINDER_CONFIDENCE: high on existence/contact/cost; medium on current delivery volume.
ALREADY_CARRIED: **no.** `myride` = **1 hit** in the pool (21:47:53) and it is *inside Y269's rationale*, where the earlier finder wrote **"myRIDE TRAVEL TRAINING (myRide is new to the register)"** — i.e. **a named-but-never-worked lead**, precisely critic #3's S3-2 shape. This record works it to the bar.
SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION → SHIP** on one dated signal.
RATIONALE: ⭐ **York's functional analogue of the MagnusCards gap item** — and a better one. Halton Hills commissioned autism wayfinding *cards*; York Region Transit runs an actual **free, staffed, 1:1 travel-training service** with a named phone line and inbox. For a family whose young adult is learning to travel to a day programme or a first job, this is the single most actionable transit row York has after Mobility On-Request, and it was one line of an unworked lead.
SOURCE_SECTION: 16_axes_z1z2.md §Z2-7

### 3. Priority and Courtesy Seating — York Region Transit
KIND: program (a published accommodation, not an application)
CATCHMENT: all YRT and Viva vehicles, York Region.
DISABILITY_HOOK: QUOTED — *"In compliance with **Section 49 of Regulation 191-11 under the Accessibility for Ontarians with Disabilities Act (AODA)**, Ontario's public transit authorities must provide Priority seating designated for use by **passengers with disabilities**."* And *"Priority seating is for the use of passengers with a disability, and is **the designated securement location for persons using a wheelchair or other mobility device**."*
AGES: all.
COST: none.
ROUTE: no application. ⚠ **The operative limit, quoted, and it is what a family actually needs to know:** *"Bus operators will provide assistance by asking customers sitting in the Priority seating to move to another seat. **In the event the customer occupying the seat chooses not to move, the bus operator will NOT enforce the requirement.**"* Also quoted: *"A person with a disability occupying a Priority seat is **NOT required to move** for another customer with a disability"*, and use is *"on a first come-first served basis."* Courtesy seating is the separate, non-disability tier (*"seniors, expectant mothers, adults travelling with infants/small children or others"*).
URLS: `https://www.yrt.ca/en/travelling-with-us/priority-and-courtesy-seating.aspx` — **LOADED-OK** (200, 105,914 B, 21:48) · parent `…/accessibility-and-accommodation.aspx` — **LOADED-OK**, which adds the fleet facts: *"all buses are low-floor accessible and/or equipped with a ramp"*, *"More than 65% of all YRT stops are accessible"*, automated next-stop announcements 200 m ahead, and the **mandatory mobility-device securement + lap-belt rule under Highway Traffic Act s.106(3)**.
CONTACT: YRT Contact Us (no dedicated line for this).
CURRENCY_EVIDENCE: same-site first-party dated signal — *"Fares increased on July 1, 2026"*; the sibling Pass with Care page cites 2023 collision data, so the section is maintained.
FINDER_CONFIDENCE: high.
ALREADY_CARRIED: **no** — `priority seating` / `courtesy seating` = **0 hits** across all 353 rows (21:48:27).
SUGGESTED_DISPOSITION: **SHIP** as depth on the YRT rows.
RATIONALE: A sibling-area analogue in the strict sense — **Peel carries Priority/Courtesy Seating as its own record** (`peel/00_orchestrator_browser.md`), York has the identical AODA-mandated provision, and York's row is missing. The non-enforcement sentence is the honest, useful fact: a wheelchair user is told the securement space is theirs, and also told nobody will make an occupant move.

### 4. Vaughan Public Libraries — borrowable disability collections and assistive equipment
KIND: program
CATCHMENT: City of Vaughan (VPL cardholders).
DISABILITY_HOOK: QUOTED, four separate collections — ASD tools: *"Sensory-friendly arrivals on our shelves for you to borrow or use in the library"* (fidget toys, conversation cards, emotion games, mindfulness tools) · **Dyslexia Toolkits**: *"Equips adult caregivers with valuable information about dyslexia"*, published for **children aged 5–9 with dyslexia or related symptoms** · **Cognitive Care Kits**: for *"Alzheimer's, dementia, or stroke recovery"*, staged early/middle/later ⚠ **65+-weighted; only the stroke-recovery stream is reliably in-population** · CELA: *"Seniors and individuals with print disabilities. This includes visual, physical, and learning disabilities that impair the reading of printed materials"*, **no proof of disability required**.
AGES: not gated except the Dyslexia Toolkit's published 5–9 target.
COST: free with a library card. ⭐ **QUOTED: *"Program admission fees are waived for support persons."***
ROUTE: place a hold in the catalogue (`vaughanpl.bibliocommons.com`); assistive devices on **21-day loans** — Talking Book Players (Envoy Connect 2, Victor Reader Stratus4 M) and **C-Pen scanning devices (LingoPen, Secure Reader 2)**, published *"For dyslexia, sight loss, English language learners"*. Accommodations *"upon request, subject to availability"* include **sign language interpreters** and microphone amplification. **Hearing loops at three resource libraries.**
URLS: `https://www.vaughanpl.info/library_services` — **LOADED-OK** (21:42). ⚠ **Method note:** `vaughanpl.info` is a DIFFERENT host from `vaughan.ca` and is **not Akamai-blocked** — it answers WebFetch directly. Catalogue child links (`…/v2/search?query=autism+tools`, `…query=cognitive%20care%20kits`, `…/v2/record/S130C647861`) referenced on the page, **not individually loaded**.
CONTACT: not captured on this page — **gap**.
CURRENCY_EVIDENCE: ⚠ **NONE dated.** The services page carries no date and no catalogue record was opened.
FINDER_CONFIDENCE: high on existence, low on currency.
ALREADY_CARRIED: **no** for the kits and devices — pool 21:43:27: `sensory kit` 0 · `Library of Things` 0 · `Cognitive Care` 0 · `Dyslexia` 0 · `C-Pen` 0 · `hearing loop` 0. **Partly carried:** Y047 (VPL Home Library Service) and Y048 (VPL CELA + DAISY reader loan) already exist — **MERGE, do not duplicate.**
SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION** — per the binding currency rule, no first-party dated signal.
RATIONALE: The York equivalent of Halton's Library Sensory Kits, and it exists in **exactly one of nine** York library systems. The support-person fee waiver is the transferable family fact.

### 5. Markham Public Library — Work Experience Program for youth with a disability ⭐
KIND: program
CATCHMENT: City of Markham (MPL branches).
DISABILITY_HOOK: QUOTED in full, and it is the whole published text — *"**Work Experience Program** — A volunteer opportunity specifically designed to provide work experience to **youth with a disability**."*
AGES: "youth" — **not defined on the page.**
COST: none stated (a volunteer placement).
ROUTE: QUOTED — *"Contact your branch for more information."* No online application, no coordinator, no intake window.
URLS: `https://markhampubliclibrary.ca/accessible-library-services/` — **LOADED-OK** (curl + browser UA, 200, 450,481 B, 21:44) · parent `https://markhampubliclibrary.ca/` — **LOADED-OK** (200, 978,836 B) · `https://markhampubliclibrary.ca/dementiacarekit/` — enumerated from the home page, **not loaded** (65+, out of population).
CONTACT: **none published** — *"Contact your branch"* only. **`NO-ELIGIBILITY-PROSE` beyond the single sentence.**
CURRENCY_EVIDENCE: page live 2026-08-19; **no date on the page.**
FINDER_CONFIDENCE: medium — existence is certain, operation is not.
ALREADY_CARRIED: **no** — `supported employment` 0 · `employment placement` 0 · `job coach` 0 across 353 rows (21:47:06).
SUGGESTED_DISPOSITION: **PHONE** — the two operative unknowns (is it running, and who runs it) are only answerable by calling a branch.
RATIONALE: York's closest analogue to Halton's **Lunchbox Café training placements / GROW employment skills** cell — a supported work-experience placement run by a municipal body. It is invisible to every employment-shaped sweep because it lives on a library accessibility page, which is exactly the miss shape this sweep keeps finding.
ALSO ON THE SAME PAGE (quoted, all uncarried): One-on-One Tutorial *"customized to the learning needs and outcomes of each customer"* · **TTY Relay Service 711** · public-computer assistive tools *"NVDA (Screen reader), Easy Reader (Reading support), Magnifier … Narrator"* · Homebound Delivery · Assistive Equipment *"Victor Reader Stratus · Magnifier · Large print keyboard · Accessibility Monitors"*.

### 6. Newmarket Public Library — support-person no-charge rule + Visiting Library Service
KIND: program
CATCHMENT: Town of Newmarket.
DISABILITY_HOOK: QUOTED — *"If you have a disability you can bring your service animal to the library. If you have a **support person, that person may attend a program with you at no extra charge**."* CELA gate quoted: *"over 700,000 books, magazines and newspapers in a choice of accessible formats that **people with print disabilities** can read."*
AGES: not gated.
COST: free; the support-person waiver is the money fact.
ROUTE: Visiting Library Service — *"If you are unable to come to the library in person, we can provide delivery of books to your home"*; CELA registration via the Volunteer Coordinator.
URLS: `https://newmarketpl.ca/services/accessibility` — **LOADED-OK** (200, 58,683 B, 21:45).
CONTACT: Customer Service **905-953-5110 x4880** (on the page).
CURRENCY_EVIDENCE: **first-party dated** — the page's own alert banner reads *"Updated: **August 12, 2026** – 3:11pm"*.
FINDER_CONFIDENCE: high.
ALREADY_CARRIED: partly — Newmarket library home delivery + CELA is a `PROG (01)` cell in finder 12's class-2 table; **the support-person waiver is not carried** (`support person` = 8 pool hits, all recreation/transit, none a library).
SUGGESTED_DISPOSITION: **SHIP** as depth on the Newmarket library row.

### 7. YSSN Short-Term Crisis Bed Program — Aurora and Newmarket (TWO records)
KIND: program
CATCHMENT: Aurora record — *"Counties: Regional Municipality of York; South Simcoe County"*. Newmarket record — *"Counties: Simcoe ; York"*.
DISABILITY_HOOK: Newmarket record, quoted eligibility: **individuals 16+ with a mental disorder in crisis who can be safely supported in the community, are not at risk of harming themselves or others, and voluntarily agree to programme requirements**; purpose is *"voluntary community crisis accommodation and support"* to divert people in mental-health/addictions crisis from incarceration, the justice system or unnecessary hospitalisation. Aurora record: *"Provide a safe and supportive environment and assistance in stabilizing individuals in crisis and provides help accessing needed resources."* ⚠ **Aurora record states NO eligibility — `NO-ELIGIBILITY-PROSE` for that site.**
AGES: **16+** (Newmarket record). Aurora record: not specified.
COST: not specified on either record.
ROUTE: QUOTED — Aurora: *"Referral though the Community Crisis Response Service."* Newmarket: *"Access for the crisis beds is through Community Crisis Response Service. **Application is completed by a crisis worker**."* — i.e. **no self-referral**; the door is the crisis line.
URLS: `https://www.centralhealthline.ca/displayService.aspx?id=218934` (Aurora) — **LOADED-OK**, *"Last Updated: **January 28, 2026**"* · `…?id=207506` (Newmarket) — **LOADED-OK**, *"Last Updated: **February 22, 2023**"* ⚠ **stale by three years** · parent enumeration `centralhealthline.ca/listServices.aspx?id=10664&region=YorkRegion` — loaded by finder 07.
CONTACT: crisis line **1-855-310-2673**, daily 24 hours; Aurora site **3-240 Edward St, Aurora, ON L4G 3S9** (L-postal ✓), fax 905-898-1171, wheelchair accessible. Newmarket address published as *"Newmarket, ON N1N 1N1"* — **a placeholder postcode, i.e. a confidential address**; do not publish it as real.
CURRENCY_EVIDENCE: ⚠ **REGISTRY-ONLY on both.** Per the binding currency rule this is strong for existence and catchment and **weak for currency**. No first-party YSSN page for the beds was loaded.
FINDER_CONFIDENCE: medium.
ALREADY_CARRIED: **no** — `safe bed` = 0 hits, `crisis bed` = 1 hit and it is **Y237**, the record that named these two ids and explicitly says they *"WERE NOT OPENED"*. This record opens them.
SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION** (registry-only currency; needs one first-party dated YSSN signal).
RATIONALE: The York answer to the **Developmental Emergency Safe Bed Respite (Community Living North Halton)** gap item — **and the answer is a divergence, not a match.** York's safe beds are **mental-health** beds, gated at **16+ with a mental disorder**, reachable only through a crisis worker. There is **no developmental-disability emergency safe bed** named anywhere in York's residential enumeration. A family of an adult with a developmental disability in crisis is routed to YSSN Crisis Response (`loc_yssn_crisis`, carried) and to Streamlined Access, whose gate (Y001) does admit *"dual diagnosis (mental illness and developmental disability)"* — that dual-diagnosis limb is the bridge, and it is the thing to tell the family.

### 8. Mary Centre — a developmental-services provider whose published catchment includes York Region
KIND: provider
CATCHMENT: QUOTED from its own site — services in *"Toronto, Peel and York Region"*. ⚠ **No York office**: Toronto Region Office **842 Wilson Avenue, 2nd Floor, Toronto M3K 1E5** (M-postal = Toronto ✓ correctly excluded as a York location) and Peel Region Office **1 Bartley Bull Parkway, Suite 18, Brampton L6W 3T7**. **Day Programs are published as "(Toronto & Peel)" only** — so the York offer is the residential / community-connections / respite side, delivered into York from outside it. **In scope under the finder brief's out-of-area-body rule, stated explicitly.**
DISABILITY_HOOK: QUOTED — *"People with developmental disabilities are vital and integral members of our community life."* Services: *"residential and community connection support services"*, Community Connections Support, **Respite Care**, Faith Inclusion/Outreach.
AGES: not published on the pages read.
COST: not published.
ROUTE: QUOTED — families must first contact **Developmental Services Ontario (DSO)** for referral before Mary Centre can serve them (`loc_dso_central_east` is carried).
URLS: `https://www.marycentre.com/` — **LOADED-OK** (21:48) · `https://www.marycentre.com/services/` — **404** (a guessed path; the live tree differs).
CONTACT: support@marycentre.com · Toronto 416-630-5533 · Peel 905-866-6300. **No York phone published.**
CURRENCY_EVIDENCE: first-party — *"© Copyright 2012 – 2026 MARY CENTRE"* and an **Executive Director Update dated August 19, 2026** (the day of this sweep).
FINDER_CONFIDENCE: medium — catchment and currency are first-party and strong; the **York-specific service list is not established** (the services child page 404'd and no York-scoped page was found).
ALREADY_CARRIED: **no** — `Mary Centre` / `marycentre` = **0 hits** across 353 rows (21:47:53).
SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION** — do not build a York row until the York-side service list and any York address are established. Provenance: surfaced by the host-family / LifeShare analogue search, not by a York-scoped source.
RATIONALE: A DSO-referred developmental-services provider that publishes York in its catchment and appears nowhere in the register. Its presence also means the **LifeShare / host-family** gap item is not yet a verified absence — see record 10.

### 9. Accessible taxis at meter rate — City of Vaughan (routing knowledge, not a row)
KIND: resource
CATCHMENT: QUOTED — *"people with disabilities in **Vaughan, the Township of King and the City of Markham**"* — a three-municipality catchment published by one municipality.
DISABILITY_HOOK: QUOTED — *"the city of Vaughan was the first municipality in York Region to provide a wheelchair accessible taxi service at a meter rate"*; *"take a taxi on demand and pay the same rate of a non-accessible service"*; *"The accessible taxi can accommodate a passenger in a wheelchair or scooter"*; drivers trained *"as required by the Accessibility for Ontarians with Disabilities Act (AODA)"*.
AGES: n/a. COST: standard taxi meter rate — no subsidy.
ROUTE: **not published** — no broker, no booking number.
URLS: `https://www.vaughan.ca/business/business-licensing-and-permits/accessible-taxis` — **403 to WebFetch**; **LOADED-OK via `https://r.jina.ai/https://…`** (200, 197,652 B, full body + mega-nav). **The C-12-8 route reconfirmed a third time.**
CONTACT: **none on the page.** CURRENCY_EVIDENCE: **weak** — page image asset dated `2022-10`; no body date.
FINDER_CONFIDENCE: low-medium. ALREADY_CARRIED: no (`taxi` = 2 pool hits, both volunteer-driver transport).
SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION / attach as routing knowledge to the transit rows.** No application, no money, no contact, no date.

### 10. VERIFIED ABSENCE — no disability fare on York Region Transit conventional service ⭐
KIND: absence
CATCHMENT: York Region (YRT conventional + Viva).
DISABILITY_HOOK: n/a. AGES: n/a. COST: n/a. ROUTE: n/a.
URLS: `yrt.ca/en/fares-and-passes/fares-and-passes.aspx` — LOADED-OK (200, 105,384 B), **all 16 `/en/fares-and-passes/` child pages extracted from its HTML** · `…/fare-chart.aspx` LOADED-OK (200, 106,103 B) · `…/programs.aspx` LOADED-OK (200, 109,146 B) · `…/transit-fare-assistance.aspx` LOADED-OK.
CURRENCY_EVIDENCE: first-party dated — *"**Fares increased on July 1, 2026.** Learn more about the fare changes."* on the fare chart.
FINDER_CONFIDENCE: high.
ALREADY_CARRIED: no.
SUGGESTED_DISPOSITION: **ABSENCE (ship it — it is the answer to a question families will ask).**
RATIONALE: **METHOD NAMED — a section enumeration, not a fetch-only null.** YRT's own fare-category definitions, quoted in full: *"**Adult**: Ages 20 to 64 years. **Youth**: Ages 13 to 19 years. **Senior**: Ages 65+ years. **Children**: Ages six to 12 years. Children five years and under ride free."* Four categories, **none disability-based**; cash/credit/debit is **$4.65 flat for everyone**. The complete programme list is Fare Capping · Ride to GO · Transfers with TTC (One Fare) · Transit Fare Assistance, and Transit Fare Assistance says in its own words *"YRT offers **two** special discount programs: Transit Assistance Program (TAP) and YRT@Work Employer Pass Program."* The FAQ's only concession question is about seniors. **Milton and Oakville publish disability fare concessions and Antonio carries them; York has none.** The correct York answer is: no disability fare — apply to **TAP** on income (`prog_york_tap`), get the **Support Person Assistance Card** (`prog_york_yrt_support_person_card`), and use **Mobility On-Request** (`prog_york_mobility_on_request`).

### 11. VERIFIED ABSENCE — no taxi scrip programme in York Region, and the historical reason
KIND: absence
URLS/METHOD: (a) pool pre-check — `taxi scrip` 0 hits / 353 rows (21:39:20); (b) the complete YRT fares-and-passes section enumerated (record 10) contains **no scrip, voucher or taxi-subsidy programme**; (c) web search ("Ontario" appended) returned Ontario taxi-scrip programmes for **Hamilton** only, plus the historical fact that **Markham Transit ran a Taxi Scrip programme from the 1980s until it was folded into York Region Transit's Mobility Plus service** — York's scrip was *replaced by* the paratransit service Antonio already carries.
CURRENCY_EVIDENCE: the YRT section's July 1 2026 fare-change notice.
FINDER_CONFIDENCE: high for the regional tier; ⚠ **medium for the lower tier** — nine municipal transportation pages were not individually enumerated, though eight of nine have no municipal transit at all (YRT is regional).
SUGGESTED_DISPOSITION: **ABSENCE.**
RATIONALE: A York family told "ask about taxi scrip" — correct advice in Hamilton and Halton Hills — will find nothing. The York answer is Mobility On-Request + TAP.

### 12. VERIFIED ABSENCE — no borrowable sensory/disability kit in eight of nine York library systems
KIND: absence
METHOD (named, per system): **Richmond Hill** — the **complete category index** of `rhpl.ca/browse-the-library/formats/library-of-things` loaded in full (200, 191,602 B) and enumerated: Backpack Kits · Board Games · Experience Passes · Gardening · Hobbies and Crafts · Kitchen · Learning Kits · Meters and Monitors · Outdoor Equipment · Sports and Recreation · STEAM Kits · Technology and Game Consoles · Tools and Small Appliances — **no sensory, autism, dyslexia or adaptive category exists**. **King · Whitchurch-Stouffville · Georgina · Newmarket** — each system's own accessibility page loaded in full with a browser UA (200 / 83,692 · 304,032 · 66,154 · 58,683 B) and keyword-scanned; each publishes assistive *technology* (ReachDeck, ZoomText, JAWS, magnifiers, large-print keyboards, CELA, Braille) but **no borrowable sensory kit**. **Markham** — accessibility page loaded in full (200, 450,481 B); its kits are **Dementia Care Kits** (65+-weighted) and a Toy Library, not a disability sensory kit. **Aurora** — `aurorapl.ca/library-of-things/` loaded (200, 539,466 B); ⚠ **QUALIFIED — BiblioCommons-rendered and possibly paginated; record as *not found*, NOT as proven absent.** **East Gwillimbury** — a sensory kit exists but **has no disability hook**: quoted, *"**Busy Bins** — Borrow a kit filled with **sensory toys for preschool-aged kids**! Kits include a variety of shakers, touch & feel items, stacking shapes, and more"* → `NO-ELIGIBILITY-PROSE`, **out of scope on the standing disability-relevance rule**, recorded so it is not re-found and over-claimed.
SUGGESTED_DISPOSITION: **ABSENCE**, with Aurora flagged as *not found* rather than absent.
RATIONALE: The every-shape-represented divergence again — **telling a York family "your library lends sensory kits" is wrong in eight of nine.**

### 13. UNRESOLVED — playground AAC communication boards
KIND: open cell
METHOD SO FAR: pool pre-check (`communication board` 0 hits; `AAC` 3 hits, none a playground board — Y171 is CTN's clinical **Augmentative Communication Consultation Service**, already carried at DEPTH). The obvious enumeration source **failed**: `oarc.ca/playground-communication-boards` — **LOADED-OK but carries no municipality list at all** (two example photos from Manitoba school divisions; OARC is Winnipeg-based) — it is a how-to page, not a registry. Web search across the nine municipalities surfaced accessible **playgrounds** (Aurora Town Park's wheelchair-mountable swing; Boxgrove Community Park, Markham) but **no AAC board**; Y045 (Crosby Park, Richmond Hill) already covers the accessible-playground category.
SUGGESTED_DISPOSITION: **UNRESOLVED — leave the cell open.** ⚠ **This is NOT a verified absence**: nine parks departments were not individually enumerated and a board is a physical installation municipalities frequently do not web-publish.

### 14. CONFIRMED MATCHES — three gap items that are already carried (no new work needed)
KIND: coverage statements. Checked on disk 21:47:06 / 21:47:26.
- **Toronto's "Every Child Belongs" → York's Inclusion Support Services (ISS) / R.I.S.E.** — **Y139, SHIP**, whose own rationale already says *"York's analogue of Toronto's Every Child Belongs."* Eligibility quoted there: *"supports early learning and child care programs who care for children with special needs from birth to age 13 in licensed child care, home care and after-school programs in York Region."* Same referral trap (the CENTRE refers, not the parent). **No gap.**
- **Toronto's Habitat Services Boarding Home Subsidy → York's Housing with Supports** — **Y134, SHIP**, 21–22 licensed homes, with the three-limb gate quoted (*"Be the recipient of mental health services or have a mental health diagnosis; Have a physical and/or developmental disability verified by a medical doctor…; Be a frail, elderly person"*). The match is confirmed, not re-derived, exactly as instructed. ⚠ Carry its geographic finding: **all the homes sit in the four northern municipalities** — a Markham or Vaughan family is placed away from home.
- **Toronto's Homemakers and Nurses Services → `prog_york_homemakers_services`** — carried in `data/`. **No gap.**

### 15. PARTIAL — Caregiver-Mediated Early Years / Project ImPACT, and adapted-sport camps
KIND: coverage statements (worked to a stopping point, not to the bar).
- **CMEY:** `CMEY` = 2 pool hits (Y138 ICDS · Y177, the OAP care-coordination absence); finder 14 covered CMEY at Mackenzie Health (Y114). **No further CMEY provider was hunted by me** — declared, not claimed as absent.
- **Camp Unity (FASD) · Embracing Ability (Burlington Soccer Club) · CHAMPS Multi-Sport:** axis **A4 already swept charity adapted sport** (`11_sub_a_adaptedsport.md`), producing Y295 (Horses at Heart), Y297/Y298 (Special Olympics York North / Aurora); FASD coordination is carried at Y174 (Catulpa FASD Key Services). **The named sub-shapes — an FASD-informed day camp, a mainstream soccer club's inclusion stream, a multi-sport programme — were NOT individually hunted by me.** UNRESOLVED, declared.
- **The Lunchbox Café / GROW supported-employment placements:** partially answered by record 5 (Markham Public Library Work Experience Program); the employment layer otherwise carries Y100 (Achev Specialized Employment Services), Y187/Y188 (the Employment Ontario roster, 5 of 12 with a disability designation), Y213 (YorkWorks). ⚠ **`Project SEARCH` = 0 hits in the pool CSV** (21:47:26) even though critic #2 found it and finders 14/14-sub-A worked it to the bar in `14_sub_a_n2.md` / `14_axes_n1n3_extract.md` §15 — **it lives in the finder files and has not been folded into the CSV.** Flagged as a consolidation gap, not a research gap.

---

### 16. Personal Medical Information Kit — York Region Paramedic Services
KIND: resource (routing knowledge — see the disability-hook flag)
CATCHMENT: York Region residents (regional service; pickup at two Regional offices).
DISABILITY_HOOK: ⚠ **`NO-ELIGIBILITY-PROSE`** — the page names **no** disability or vulnerability criterion. Purpose quoted: *"The kit is designed to be **visible and easily accessible by paramedics or other emergency services**. It can assist with the speedy exchange of information to help enhance patient care."*
AGES: not gated.
COST: **free**. Contents: medical history, pre-existing conditions, current medications with dosages, allergies, emergency contacts, optionally **Power of Attorney and DNR** documentation. Magnetic — attaches to a fridge.
ROUTE: request through **Access York**, or pick up at **17150 Yonge Street (1st and 3rd floor)** or **50 High Tech Road, 3rd Floor, Richmond Hill**.
URLS: `https://www.york.ca/health/paramedic-services/personal-medical-information-kits` — **LOADED-OK** (21:54). Found by enumerating a `york.ca/search?search=…` Solr result set, **not by guessing a path**.
CONTACT: **1-877-464-9675**, Mon–Fri 8:30 a.m.–4:30 p.m.
CURRENCY_EVIDENCE: the replacement form is marked **Updated June 2024** — first-party but **older than the six-month trust window**.
FINDER_CONFIDENCE: high on existence, medium on current distribution.
ALREADY_CARRIED: no.
SUGGESTED_DISPOSITION: **NEEDS-VERIFICATION**, and **routing knowledge rather than a program row** (no disability hook — standing rule).
RATIONALE: ⭐ **A CROSS-TIER CORRECTION OF SUB-AGENT A'S OWN ABSENCE.** Sub-agent A established that File of Life / Vial of Life is absent in all seven municipalities it swept (zero hits across ~45 pages). That is true at the lower tier and **misleading if reported alone** — York Region runs the equivalent at the regional tier. Attach it to the vulnerable-persons-registry rows (critic #3's F3-1/F3-3): a family asking about a fire registry is asking the same underlying question, and this is a free thing they can get today.

### 17. Adult incontinence products go in the GREEN BIN — York Region's own region-wide instruction
KIND: depth fact (attaches to the waste rows Y320–Y329)
CATCHMENT: York Region, all nine municipalities (a Regional publication).
DISABILITY_HOOK: the material itself (incontinence supplies) — no eligibility gate; this is a disposal rule, not a programme.
COST/ROUTE: n/a.
URLS/METHOD: `https://www.york.ca/search?search=incontinence` — **LOADED-OK** (200, 198,054 B, 21:54), *"**Results 1 – 5 of 5**"* — a **complete, uncapped result set**. The Region's Bindicator entry, quoted: *"**Adult Incontinence Products** — Please place this item in the green bin."* Companion entries from `…?search=medical+waste` (LOADED-OK, 200, 217,599 B): *"**Dialysis Waste** — Please double bag this item and place in the garbage"*; *"**Medication** … household hazardous waste (HHW) … returned to a participating pharmacy or a York Region Household Hazardous Waste Depot."*
CURRENCY_EVIDENCE: site footer *"Copyright © 2022–2026"*; the Bindicator is a live tool.
FINDER_CONFIDENCE: high.
ALREADY_CARRIED: partially — finder 12 recorded a *"green-bin workaround"* for **King** as its substitute for a medical-waste exemption. **This is the same fact with a REGIONAL first-party source, and it applies region-wide.**
SUGGESTED_DISPOSITION: **SHIP** as depth on Y320–Y329.
RATIONALE: A family capped by a bag limit in Whitchurch-Stouffville (3 free / 6 max), East Gwillimbury (2 free + $2.30 tags) or Georgina can divert incontinence waste to the green bin **on the Region's own instruction** — the practical answer in the five municipalities that publish no exemption at all. It also settles the Tier-1 question "is there a York *regional* medical-waste exemption" in the negative, structurally: **collection is a lower-tier service in York; the Region runs processing and depots, so no regional exemption can exist.**

---

## RECORDS FROM SUB-AGENT A (axis Z1 — fire/emergency vulnerable-occupant registries)
File read back by me in full at **21:53** (219 lines), per the finder brief's sub-agent rule.

### 18. VERIFIED ABSENCE ×7 — no lower-tier fire/emergency vulnerable-occupant registry outside Vaughan
KIND: absence (seven municipalities, one record)
CATCHMENT: Markham · Newmarket · Aurora · King · Whitchurch-Stouffville · East Gwillimbury · Georgina.
DISABILITY_HOOK: n/a. AGES/COST/ROUTE: n/a.
METHOD (named, per municipality — **every absence rests on sitemap/nav enumeration, never on site search**): **Markham** whole-site sitemap → 13 fire child pages + every site-wide registration page, 6 loaded, and the **collapsed accordion "Fire Safety for People with Special Needs" opened from raw HTML** (two OFM brochures, no registry) · **Newmarket + Aurora** = one service, CYFS; whole `cyfs.ca` enumerated (40 URLs), 10 loaded · **King** full Fire & Emergency Services nav, 8 pages (**the sitemap under-enumerates it**), 5 loaded · **Whitchurch-Stouffville** sitemap + section nav, 13 pages, 8 loaded · **East Gwillimbury** whole-site sitemap + the education hub's **inline-JSON child list**, 6 loaded — its `emergency-planning.aspx` is **the exact Vaughan URL shape** and the only page anywhere using *"vulnerable persons"*, and it **links out to the provincial guide** · **Georgina** `sitemap.xml` genuinely 404s → the site's own `/sitemap` page → **complete 27-page Fire and Rescue section**, 6 loaded.
NEAREST SHAPES ENCOUNTERED, all failing test 4: Whitchurch-Stouffville and Georgina *"Home Safe Home"* (universal alarm assessment / door-to-door, **no disability eligibility**) · King's emergency-planning page names the population but offers only self-planning advice · CYFS's disability page tells residents to build a *personal* support network · Aurora's page **routes disability planning up to York Region**.
CURRENCY_EVIDENCE: all pages loaded live 2026-08-19.
FINDER_CONFIDENCE: high.
ALREADY_CARRIED: no (`vulnerable` = 3 pool hits, none a fire registry, 21:39:27).
SUGGESTED_DISPOSITION: **ABSENCE — ship it as routing knowledge.**
RATIONALE: ⭐ **Score across all nine lower tiers: 1 FIND (Vaughan) / 8 VERIFIED ABSENT — and the windrow pattern the brief predicted is NOT present.** Vaughan is a genuine one-off. The shippable knowledge is the negative and it is sharp: outside Vaughan the only registry available is **York Regional Police's regional Vulnerable Person Registry**, and **three of the seven hand the resident upward** (Aurora → York Region; East Gwillimbury → the Province; CYFS → build your own support network) **at exactly the point where Vaughan hands them a form.** ⚠ Sub-agent A cites YRP's superseded `.asp` URL — corrected at **C-16-3**.
ALSO ESTABLISHED: **File of Life / Vial of Life** and **free strobe / bed-shaker smoke alarms for the hard of hearing** — absent in all seven, zero hits across ~45 pages. ⚠ **See record 16: the File-of-Life shape exists at the REGIONAL tier.** **Aurora + Newmarket share one fire service (CYFS, since 2002-01-01)**, so the nine lower tiers have **eight** fire services — and there is a **tenth body, Georgina Island Fire Department, unswept by anyone** (both filed at **C-16-4**).
BLOCKS MEASURED (runbook value): **`r.jina.ai` does NOT clear a Cloudflare managed challenge** (`oafc.on.ca` → 403 with a **6,045-byte "Just a moment…"** body — a fourth measured costume) · **`211ontario.ca` returns 200 with ~1,760-byte JS shells** · ⚠ **municipal site-search endpoints are not enumeration on these platforms**: `georgina.ca/search?...=vulnerable` returned *"Showing 1 – 12 of **1038** results"* — **the whole site, keyword ignored**; Markham/Newmarket/King/Aurora/WS returned JS shells; EG's search 404s. **This is not a capped search — it is no search at all**, a failure mode distinct from the CIOC cap the finder brief warns about.
SUB-AGENT A's OWN OPEN ITEM: King staffs a **Community Resilience Officer** inside fire services — the role that would own a registry — and nothing public says one exists. Phone-shaped, low expected value.

## RECORDS FROM SUB-AGENT B (axis Z2 — York Ontario Works benefit items)
File read back by me in full at **21:59–22:02** (568 lines), per the finder brief's sub-agent rule.
B settled all five assigned items and produced three findings beyond its own axis.

### 19. ⭐ Extended health coverage on leaving Ontario Works — York Region
KIND: program
CATCHMENT: York Region Ontario Works caseload.
DISABILITY_HOOK: the benefit itself is the hook — what it carries forward is disability-relevant. QUOTED from **page 19 of the York Region Job Search Handbook**: *"**If you no longer qualify for Ontario Works because of your earnings, you may still be eligible to receive benefits for up to six months, which could include a drug card, dental and vision care. These benefits could only be available if your employer is not offering them.**"* Trigger obligation, quoted: *"Contact your case worker **right away** to let them know you have started a new job."*
AGES: not gated.
COST: free. **York publishes no local cap** — but York's own **dental and vision fee schedules are the caps** that apply to the adult riders (Finder 03 §1.1, §1.2).
ROUTE: through the assigned OW caseworker, on notification of employment.
URLS: `https://www.york.ca/media/80791/download` — **PDF-EXTRACTED** (curl + browser UA, HTTP 200, `application/pdf`, **1,973,790 bytes**, 21 pp, pypdf) · parent `https://www.york.ca/support/ontario-works/moving-towards-employment` — **LOADED-OK**, links the handbook in its *"Related Resources"* block · `https://www.york.ca/support/ontario-works/appealing-decisions` — **LOADED-OK** (the appeal rule) · provincial anchor `ontario.ca/document/ontario-works-policy-directives/73-extended-health-benefits` — **LOADED-OK**, 151,466 B, **"Updated: April 14, 2026"**.
CONTACT: Access York **1-877-464-9675**, TTY 711.
CURRENCY_EVIDENCE: ⚠ **honestly mixed, and B handled it correctly.** The handbook is **12 years old** (cover code *"6367 01_2014"*; PDF CreationDate 2014-01-27, ModDate 2014-12-10). **But** York links it *today* from a live OW page as current guidance (fetched 2026-08-19), **and B tested the prose against Directive 7.3 as updated 2026-04-14 rather than assuming either way — the health sentence SURVIVES.** Six months = the EEHB term; the employer bar = the non-recoverability rule.
FINDER_CONFIDENCE: **high** on the health-benefit sentence.
ALREADY_CARRIED: **no.** Antonio ships **`prog_toronto_extended_health_benefit`** with `serves_municipalities` = **Toronto** and `last_verified_date` = **2026-08-19** (read from `data/programs.csv` 21:59:59). **York has no analogue.**
SUGGESTED_DISPOSITION: **SHIP.**
RATIONALE: ⭐ **The only York publication of a mandatory, SBT-appealable benefit** — and every prior York finder recorded employment-related benefits as *"named only, no prose, no caps"*. **Three things York's handbook does NOT say, all quoted from Directive 7.3, and all of them change the answer:** (1) the employer bar is **benefit-by-benefit, not all-or-nothing** — *"if a recipient is only eligible for dental coverage through their employer plan, they would be eligible for all benefits under the EEHB except for dental"*; (2) there is a **discretionary SECOND six months** — *"if the Administrator is satisfied that not providing the benefit may … be harmful to the health of a member of the benefit unit"* — during which *"**recipients are no longer eligible for drug coverage**"*, converting to help with the **Trillium quarterly deductible**, so **the real horizon is 12 months, not 6**; (3) a **separate, open-ended benefit York mentions nowhere at all — the Extended Health Benefit (EHB)** — *"provided to recipients who have **high prescription drug or other health-related costs** … due to income from employment, business income, **or other income sources** (e.g., Canada Pension Plan, Old Age Security, Employment Insurance…)"*, running *"as long as their health costs remain higher than the difference between their earned income and the amount of income assistance they were receiving."* **That last one is the one that matters most for a disabled adult with high drug costs, and it is invisible in York.**
⚠ **APPEALABILITY, and it must be stated with the split intact:** extended health benefits sit in the **mandatory** column of Directive 7.1 → **appealable to the SBT** (after a 30-day internal review, per York's own rule *"You cannot appeal an eligibility decision for a benefit that is discretionary"*). **But the adult dental / eyeglasses / prosthetics riders inside EEHB are discretionary → NOT appealable, and so is the second six months.** *A family appealing a refused month-8 drug card is appealing the wrong thing.* **The CLASSIFICATION is provincial; the AMOUNTS are local.**

### 20. ⭐⭐ Full-Time Employment Benefit — QUIETLY ENDED IN YORK, and York still offers it
KIND: absence (a program that ended behind a live-looking page — the shape the finder brief prizes)
CATCHMENT: York Region OW caseload.
METHOD — three linked sources: **(1)** Directive **7.1** (LOADED-OK, **Updated: May 20, 2026**), footnote 3: *"**Effective March 1, 2025, the Full-time Employment Benefit is no longer available in Integrated Employment Services (IES) sites.**"* Directive **7.4** (LOADED-OK, 144,232 B): *"**The Full-Time Employment Benefit (FTEB) is not available in the IES sites.**"* and, for non-IES sites, *"up to **$500** in a 12-month period for each eligible recipient."* **(2)** *Integration of Employment Services, York Region* — WCG Canada to York Region's **Human Services Planning Board, 2022-09-16**, `yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=36897` — **PDF-EXTRACTED** (200, `application/pdf`, **1,016,288 B**, 12 pp, pypdf): *"Awarded the contract as Service System Manager for the Employment Services Transformation contract in the **York region catchment**"*; *"All 5 contracts combined into one Integrated Employment Service contract."* Stream volumes for York: *"Stream A: 2,872 · Stream B: 3,332 · **Stream C: 5,974** · Total: 12,178"*. **(3)** York's own live-linked handbook still offers it: *"If you will be working full time you may be eligible for a one-time benefit … uniforms, safety equipment, tools, etc."*
CURRENCY_EVIDENCE: both directives dated **2026-05-20**; the eSCRIBE report dated 2022-09-16; the handbook link live 2026-08-19.
FINDER_CONFIDENCE: **HIGH** on the provincial rule and on WCG holding the York SSM contract; **MEDIUM** on the composite, for one honest reason B stated itself — the contract term published is *"April 2022 – March 2024 + 2 years extension"*, i.e. **to March 2026, now past**, and no source confirms who holds the York catchment today. **The IES designation of a catchment does not lapse with a contract, so the footnote still bites.**
ALREADY_CARRIED: no York FTEB row exists in `data/`.
SUGGESTED_DISPOSITION: **ABSENCE — ship it**, worded as *"no longer available in York"* and **naming no current provider**.
RATIONALE: **Telling a York family "you can get help with work boots when you start the job" has been wrong since 2025-03-01.** What replaced it (Directive 7.4, quoted): the **Participation Benefit–OEEAAB**, *"up to **$253** in a 12-month period"*, tied to *"an approved employment assistance activity"* rather than to starting a job — **different trigger, different money, different name.** ⭐ **The sharper finding is that the SAME DOCUMENT is half-current** — its extended-health sentence survives the 2026 directive (record 19) while the sentence beside it is now false. **A builder must not treat the handbook as wholesale current or wholesale stale.** ⭐ **Cross-check I ran against disk (21:59:50):** B marked the SSM identity UNRESOLVED; **pool row Y187 already names WCG, from the identical eSCRIBE document** — but **Y187 shares the doubt rather than settling it**, recording *"base plus full extension runs to MARCH 2026, WHICH IS NOW PAST … must not be papered over."* Two agents, independently, hit the same wall on the same document.

### 21. Hardship Fund — VERIFIED ABSENT (York runs no equivalent)
KIND: absence · CATCHMENT: York Region.
METHOD: five named legs, including **York Council's own term subject index**.
FINDING: York runs **no** Toronto-style Hardship Fund (drug and medical-supply costs for people **not** on OW/ODSP). The nearest real routes are **Emergency Assistance** — 48 days, open to non-recipients, and **expressly NOT appealable** — and the **Trillium Drug Program**.
SUGGESTED_DISPOSITION: **ABSENCE.** ⚠ Open: whether Emergency Assistance is in practice used for drug costs (phone-shaped; B flagged it).

### 22. Guide Dog Benefit · Medical Transportation · Cooling devices — ABSENT FROM PUBLICATION (not from provision)
KIND: absence ×3 · CATCHMENT: York Region OW caseload.
METHOD: four named legs each, **one of them new — the `/media/` enumeration** that the sitemap and `/resource/` index cannot reach (see C-16-5).
- **Guide Dog Benefit** — provincially **$84/month per benefit-unit member**, filed under Directive **7.7**'s *"Mandatory benefits"* heading (`ontario.ca/document/ontario-works-policy-directives/77-other-benefits`, **LOADED-OK**, 137,609 B, **"Updated: April 14, 2026"**) → **MANDATORY, therefore appealable to the SBT.** York publishes no page, no document and no figure.
- **Medical Transportation** — provincially a **$15/month floor per benefit unit** and **40¢/km** (York falls in "rest of Ontario"), with a **monthly transit-pass equivalent** for ongoing appointments and meals/accommodation en route claimable → **mandatory above $15/month, therefore appealable.** York publishes nothing.
- **Cooling devices / air conditioner** — **absent as a benefit.** ⚠ **York's one air-conditioner document instructs housing providers to RESTRICT window units**, and York's only heat programme is a **homelessness supplies distribution** (water, sunscreen, ice packs, hats — **no appliance**). Provincially a **discretionary** Director-approved special item paid *"based on actual cost"*, gated narrowly as *"air conditioners for severe asthmatics"* → **NOT appealable.**
ALREADY_CARRIED: **`prog_toronto_guide_dog_benefit`** is carried with `serves_municipalities` = **Toronto** (read 21:59:59), complete with the $84 figure, the accreditation rule and the *Ontario v. Robinson-Cooke*, 2024 ONSC 3556 litigation layer. **York has no analogue.**
SUGGESTED_DISPOSITION: **ABSENCE-OF-PUBLICATION, shipped with the qualifier attached.**
RATIONALE: ⚠⚠ **The load-bearing distinction, and it must survive verbatim into any row: "York does not PUBLISH this" and "York does not PROVIDE this" are different claims.** Guide dog and medical transportation are **mandatory across Ontario and appealable**; a family told "York doesn't fund that" would be told something false about a benefit they can take to the Social Benefits Tribunal. Build the York rows from the provincial directives **with a "York publishes no local figure" qualifier**, rather than leaving the cells empty.

### 23. ⭐ REFUTATION — the Breast Pump Discretionary Benefit IS documented (Y238's "NOWHERE ELSE" is false)
KIND: correction to an existing pool record
THE POOL CLAIM (Y238, PHONE): *"the program is NAMED on the Region's own Ontario Works benefits page **AND NOWHERE ELSE**. No criteria, cap, form or child page exists anywhere on york.ca, checked against the COMPLETE 3,292-URL sitemap and the 582-item /resource/ index."* Finder 03 §5 and Finder 08 §3A carry the same conclusion.
WHAT B RECOVERED: `https://www.york.ca/media/113011/download?attachment` — **PDF-EXTRACTED** (curl + browser UA, HTTP 200, `application/pdf`, **132,793 bytes**, 2 pp, pypdf). PDF `/Title` = *"Breast Pump Discretionary Benefit Application"*, **CreationDate 2023-04-04**. It is the Region's **Breast Pump Discretionary Benefit Information Sheet**, carrying **eligibility prose, the assessors, a monthly-reassessment rule and a free collection kit**. **It is linked directly from the OW benefits page as the anchor text of the fourth bullet** — an anchor no prior finder followed.
WHY IT HAPPENED: **C-16-5 in action.** Y238's method was precisely the two index enumerations that cannot see the `/media/` space. *"Nowhere else on york.ca"* was **true of the indexes and false of the site.**
SUGGESTED_DISPOSITION: **Y238 moves from PHONE (everything unknown) to SHIP-with-one-gap** — only the **cap/amount** is still missing (phone item filed).
⚠ SUBSTANTIVE NUANCE: the benefit is **recipients-only**, which **cuts against** the open-door pattern Y164 establishes for York's dental and funeral benefits. **Do not generalise "York's door is open to non-recipients" across the whole benefit set.**

### 24. METHOD FINDINGS from sub-agent B (runbook value, no row)
1. ⭐⭐ **`york.ca`'s on-site Solr does NOT index PDF text.** Measured three ways — *"clergy honorarium"* and *"Bereavement Authority"* (both verbatim in `/media/96421`, the May-2025 Funerals handbook) and *"refractive error"* (verbatim in `/media/108786`, the Vision Care Fee Schedule) each return **0 results**. **Consequence: every York absence established by on-site search is an absence from the HTML estate only.** Filed as **C-16-5**; it qualifies Y240's stated method without overturning its substance.
2. ⭐ **eSCRIBE HAS a working full-text search API that indexes PDF bodies** — `POST https://yorkpublishing.escribemeetings.com/GetSearchData.asmx/GetSearchMeetingData` (200 JSON; 500 twice while learning the parameters), **validated against a control**: Finder 08's "Home Repair Program" query returns **1 record**, matching the known answer. **Refutes the prior finding on this pool that eSCRIBE has no search endpoint.** Filed as **C-16-8**. Pair with the standing rule that eSCRIBE **403s WebFetch and returns 200 to curl with a browser UA** — and note pool row **Y187** reached the same document via `r.jina.ai`, so **both routes work**.
3. **The `/media/<id>/download` space is only enumerable by following anchors out of raw HTML** — not by sitemap, not by `/resource/` index, not by site search. It is where the Funerals handbook, the Vision fee schedule, the children's oral-health leaflet, the 2016 Home Repair council clause, **the Job Search Handbook and the Breast Pump information sheet** all live. **Confirmed as the richest single source in this sweep, for the third time.**
