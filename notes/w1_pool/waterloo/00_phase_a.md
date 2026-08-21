# Waterloo — Phase A geography

STATUS: COMPLETE (2026-08-21).

Area: **Regional Municipality of Waterloo** (CMSM service area), pop. 587,165.
Seven lower-tier municipalities: Cambridge (City), Kitchener (City), Waterloo (City),
North Dumfries (Township), Wellesley (Township), Wilmot (Township), Woolwich (Township).

## Router mechanics (correction confirmed independently, before the coordinator's message)
The Ontario Health atHome router needs a **full six-character postal code**. A bare FSA returns
HTTP 404 with a zero-length body — indistinguishable from a dead endpoint but not one. An
*invalid* full code (tested `N2H999`, `N2HXXX`) also 404s, so the endpoint validates against a
real postal table; a 200 therefore means the code is real.
Every postal code below was taken from a first-party page I actually loaded, with the street
address it belongs to recorded alongside it.

## FINDING — the atHome split inside Waterloo Region is REAL and it is RURAL
Six of seven municipalities' anchor addresses return **Waterloo Wellington**. But two rural
postal codes, both sourced to real Region of Waterloo Library branch addresses INSIDE the
region, return **South West**:

| place | municipality | postal code | sourced address | router says |
|---|---|---|---|---|
| Linwood | Wellesley | N0B 2A0 | 5279 Ament Line, Linwood | **South West** |
| New Dundee | Wilmot | N0B 2E0 | 1176 Queen St., New Dundee | **South West** |

Reproduced twice, hours-independent. Exact JSON both times:
`{"name":"South West","map":"","site":"https://ontariohealthathome.ca/region/south-west"}`

Neighbouring codes in the SAME townships return Waterloo Wellington (Wellesley village
N0B 2T0, St. Clements N0B 2M0, New Hamburg N3A 1K1, Baden N3A 2V4), so this is not a
township-wide reassignment — it is per-postal-code, and it lands on exactly the two rural
communities nearest the Perth and Oxford county lines.

**Why it is geographically plausible, not obviously a bug.** Ontario Health atHome South West
runs offices in **Stratford** (Perth County) and **Woodstock** (Oxford County) — read off the
South West region page. Linwood sits on the Wellesley/Perth East line, nearest South West office
Stratford. New Dundee sits near the Oxford County line, nearest South West office Woodstock. The
router's answer points each of these two rural communities at the branch that is genuinely
closest to them. Rural N0B delivery routes cross county lines, so this may reflect either a true
service boundary or a postal-centroid artifact — **I cannot distinguish the two from the router
alone, and I did not find a first-party boundary document that settles it.**

**How to treat it downstream:** Wellesley and Wilmot rows must NOT assert a flat "your home
care is Waterloo Wellington." A family in Linwood or New Dundee is routed by atHome's own
router to South West. Carry both, say the postal code decides, and give the family the number to
confirm rather than asserting one branch. The cost of being wrong here is a family arranging
care for someone who cannot manage at home being sent to a branch with no office for them.

## Delivery structure

**Two-tier.** The Regional Municipality of Waterloo is the upper tier and the CMSM; seven
lower-tier municipalities sit under it. **Waterloo inverts the Peel/Halton default on transit:
transit is REGIONAL here, not municipal.** There is no Kitchener Transit or Cambridge Transit —
Grand River Transit (GRT) is a Region of Waterloo service and runs the whole network, including
the ION light rail.

Per the six services in the brief's trap 2:

| service | who actually delivers it |
|---|---|
| conventional transit | **Region of Waterloo (Grand River Transit)** — everywhere it runs at all. Coverage is NOT uniform; see below. |
| specialized / para transit | **SPLIT.** Region (GRT MobilityPLUS) for Kitchener, Waterloo, Cambridge **and North Dumfries**. **Kiwanis Transit — a separate non-profit, not the Region —** for Wellesley, Wilmot and Woolwich. |
| income-based fare subsidy | **Region of Waterloo** — the Affordable Transit Program (ATP). Eligibility is run by the Region's Department of Community Services through its Welcome Spaces, not by GRT. |
| recreation fee assistance | **Lower-tier, and NOT everywhere.** Kitchener (Leisure Access, $400/person/yr), Waterloo (Fee Assistance, $400/person/yr) run their own. Woolwich runs no income-based subsidy of its own and points families at Canadian Tire Jumpstart. Cambridge, Wilmot, Wellesley and North Dumfries: nothing found (see gaps). |
| property-tax relief | **REGIONAL POLICY, LOCAL APPLICATION.** The low-income senior / disabled tax deferral is a *Region of Waterloo* program; you apply to your local municipality's revenue office. Both the City of Waterloo and the Township of Wellesley say so on their own pages. |
| snow clearing | **Lower-tier**, but the front door differs. Kitchener and Cambridge both hand intake and eligibility for their assisted programs to the SAME non-profit, **Community Support Connections (CSC), 519-772-8787**. Waterloo runs its own (`snowclearingassistance@waterloo.ca`, 519-886-1177 x27248). |

### Conventional transit coverage is the fact families actually need
GRT is regional, but "regional" does not mean "everywhere." From GRT's own route list:

- **Kitchener, Waterloo** — full network plus **ION**: route 301 ION light rail (Conestoga–Fairway)
  and route 302 ION Bus, which is how **Cambridge** connects to the LRT. Cambridge has the bus
  network and 302; the LRT itself does not reach Cambridge.
- **Woolwich** — **Route 21 Elmira** (Conestoga Station, Waterloo → St. Jacobs → Elmira) and
  **Route 79 Breslau**. Real fixed-route service.
- **Wilmot** — **Route 77 Wilmot**, Boardwalk → Baden (Snyder's Rd) → New Hamburg,
  **weekdays only**, no weekend service, plus on-request **Flex Stops** (call 519-585-7555,
  option 3, 8 a.m.–5 p.m., same day) including Wilmot Recreational Complex and Stonecroft.
- **Wellesley** — **no GRT fixed route at all.** No route serves Wellesley village, St. Clements,
  Linwood or Hawkesville.
- **North Dumfries** — **no GRT fixed route to Ayr.** Corroborated by the township's own
  "Transportation and Getting Here" page, which offers MobilityPLUS, bicycle and car and lists
  no bus — a first-party absence, not a failed fetch.

So for four of seven municipalities the honest answer to "can I get there by bus" is either
"only on a weekday, one route" or "no." Do not write a flat "Grand River Transit serves
Waterloo Region" row.

### The specialized-transit split is the one that will misroute a family
A family in Elmira, St. Jacobs, Wellesley, Linwood, Baden or New Hamburg who applies to
**MobilityPLUS** has applied to the wrong body. GRT's own township page says it plainly:
"Kiwanis Transit offers specialized transit service to Wellesley, Wilmot and Woolwich
townships." North Dumfries is the exception — it IS on MobilityPLUS, with its own separate
"MobilityPLUS North Dumfries" application form, and rides must have one end in North Dumfries.

- **Kiwanis Transit** — 13 Industrial Drive, Unit C, Elmira ON · 519-669-4533 ·
  info@k-transit.com · https://www.k-transit.com/ · vehicles Mon–Fri 6 a.m.–6 p.m., Sat/Sun
  7 a.m.–5 p.m.
- **MobilityPLUS** — booking 519-744-2241; North Dumfries service Mon–Fri 6 a.m.–6 p.m.,
  Sat 7 a.m.–5 p.m., **no Sunday or statutory-holiday service**.

### Old Order Mennonite communities — Woolwich and Wellesley
Woolwich and Wellesley contain a substantial Old Order Mennonite population, concentrated
around Elmira, St. Jacobs, Wallenstein, Linwood, Hawkesville and St. Clements. This is a
structural fact about how services are REACHED, and it should shape how every row for those two
townships is written:
- **Reachability.** Households may have no telephone in the home, no internet, and no car.
  "Apply online", "we will email you the form" and "call to book" are not neutral instructions
  here. Paper forms and in-person intake at the township office or the library branch matter
  disproportionately. Note that Woolwich's own PAL card page offers a paper application picked
  up at three named physical locations — that is the accessible path.
- **Transport.** Horse-and-buggy travel is common and GRT does not serve Wellesley at all, which
  compounds the transit gap above rather than sitting beside it.
- **Documentation and school.** Many children attend private Old Order parochial schools rather
  than a board school, so a school-board route to assessment or special-education support may
  simply not exist for that family. Do not assume a school board is the entry point.
**What is sourced and what is not.** The PRESENCE and scale are first-party sourced: the Township
of Woolwich's own pages state "With Woolwich's substantial population of Old Order Mennonite
families, it is also not unusual to see horse-drawn buggies and farm equipment alongside
suburban vehicles," and put the St. Jacobs Country population at "approximately 4000 Old Order
Mennonites who farm the surrounding countryside." The SERVICE-DELIVERY implications above are my
inference from that presence plus the transit and Welcome Space gaps — **I found no municipal or
provincial page stating them as policy.** Treat them as a writing instruction for Phase B, not as
a sourced fact, and see "What I could not settle."

### One more cross-municipal body worth carrying
The **Grand River Accessibility Advisory Committee (GRAAC)** is a single joint AODA advisory
committee. Quoting the Township of Wellesley's own page: "GRAAC advises the Councils of the
Region of Waterloo, the City of Kitchener, the City of Waterloo, the Township of North Dumfries,
the Township of Wellesley, Township of Wilmot and the Township of Woolwich." **Cambridge is not
on that list** — it runs its own accessibility route (accessibility@cambridge.ca). Not a benefit,
but it is the accessibility advisory and barrier-complaint route for six of the seven plus the
Region. Meets the fourth Thursday monthly, Kitchener City Hall.

## Per-municipality table

**Shared across all seven** (verified once, applies everywhere in the area):
- `cmsm` = **Regional Municipality of Waterloo** — delivers Ontario Works, child-care subsidy
  and social housing for all seven. HQ 150 Frederick St., Kitchener, ON N2G 4J3 · 519-575-4400.
  Community Services line 519-883-2100 · TTY 519-575-4608.
  **Named exactly this way by the province**: ontario.ca's Service System Managers list for child
  care and early years programs carries the heading "Regional Municipality of Waterloo" with
  Children's Services, 99 Regina Street South 5th Floor, Waterloo, ON N2J 4G6, Tel 519-883-2200,
  Chsadmin@regionofwaterloo.ca. Use the provincial form of the name.
- `dso_region` = **Developmental Services Ontario Central West Region (DSOCWR)** — serves Peel,
  Halton, Dufferin, Waterloo and Wellington; hosted by Sunbeam Community. Its
  **Waterloo/Wellington office is 2749 Kingsway Drive, Kitchener, ON N2C 1A7** · 1-888-941-1121 ·
  dso@sunbeamcommunity.ca. Drop-ins Tuesday and Thursday; Mon/Wed/Fri by appointment.
- `ctc_name` = **KidsAbility Centre for Child Development** — the CTC for the whole region (and
  Guelph-Wellington). Three sites inside Waterloo Region: Waterloo 500 Hallmark Dr. (N2K 3P5),
  Kitchener 4273 King St. E. Unit B (N2P 2E9), Cambridge 887 Langs Dr. (N3H 5K4).
  519-886-8886 / 1-888-372-2259. **No site in any of the four townships** — township families
  travel to Waterloo, Kitchener or Cambridge.
- `school_boards` (all four, region-wide):
  - English public — **Waterloo Region District School Board (WRDSB)**
  - English Catholic — **Waterloo Catholic District School Board (WCDSB)**
  - French public — **Conseil scolaire Viamonde** (École élémentaire L'Harmonie, Waterloo;
    École secondaire David-Saint-Jacques)
  - French Catholic — **Conseil scolaire catholique MonAvenir** (Cardinal-Léger, Kitchener;
    Mère-Élisabeth-Bruyère, Waterloo; Saint-Noël-Chabanel and École secondaire
    Père-René-de-Galinée, Cambridge)
  - Practical note: every French-language school in the region sits in Kitchener, Waterloo or
    Cambridge. A francophone family in Wellesley, Wilmot, Woolwich or North Dumfries has a
    board but no local school.

### Cambridge — City, lower tier
- cmsm: Regional Municipality of Waterloo
- dso_region: DSO Central West Region (DSOCWR)
- oh_athome_region: **Waterloo Wellington**
  - FSA/code **N1R 5W8** = 50 Dickson Street (Cambridge City Hall, from cambridge.ca) →
    `{"name":"Waterloo Wellington","map":"","site":"https://ontariohealthathome.ca/region/waterloo-wellington"}`
  - **N1R 6P9** = 150 Main St. (Region Welcome Space) → Waterloo Wellington
  - **N3H 5K4** = 887 Langs Dr. (KidsAbility Cambridge) → Waterloo Wellington
  - **N1R 7L6** = 73 Water St. N. Suite 501 → Waterloo Wellington. This IS an Ontario Health
    atHome office — the region page lists it, and labels its fax line
    "519-623-5068 (Cambridge – North Dumfries)", i.e. atHome runs Cambridge and North Dumfries
    as one internal service pairing, distinct from the rest of the region.
- ctc_name: KidsAbility (Cambridge site, 887 Langs Dr.)
- transit: GRT full network + **route 302 ION Bus** (ION light rail does not reach Cambridge)
- specialized transit: **MobilityPLUS** (Region/GRT)
- rec fee assistance: **Activities for Less** — permanent Cambridge residents, income-tested,
  must be approved BEFORE registering (519-623-1340 ext. 4531). Plus a **PAL card**
  (accessibility@cambridge.ca), Leisure Buddy, adapted camps (Sunblast / Imagination Station),
  inclusion facilitators at no cost (inclusion@cambridge.ca).
- snow clearing: Snow Removal Assistance Program, free, **capped at 50 residents**, waitlist
  after that. Intake and eligibility run by **Community Support Connections, 519-772-8787**,
  not the City. CSC also sells a pay-for-service alternative to those who don't qualify.
- property-tax relief: Region of Waterloo tax-relief program, applied locally (519-623-1340)
- former_municipalities / everyday_names: see the alias section
- confidence: **high** on every column above

### Kitchener — City, lower tier
- cmsm: Regional Municipality of Waterloo
- dso_region: DSO Central West Region (office is IN Kitchener, 2749 Kingsway Dr.)
- oh_athome_region: **Waterloo Wellington**
  - **N2G 4G7** = 200 King Street West (Kitchener City Hall, from kitchener.ca) → Waterloo Wellington
  - **N2H 1C3** = 20 Weber St. E. (Region Welcome Space) → Waterloo Wellington
  - **N2G 4J3** = 150 Frederick St. (Region HQ) → Waterloo Wellington
  - **N2E 3M6** = 250 Strasburg Rd. (GRT) → Waterloo Wellington
  - **N2C 1A7** = 2749 Kingsway Dr. (DSOCWR) → Waterloo Wellington
  - **N2P 2E9** = 4273 King St. E. (KidsAbility) → Waterloo Wellington
  - Six sourced codes across six different FSAs, all identical. No split found in Kitchener.
- ctc_name: KidsAbility (Kitchener site)
- transit: GRT full network + **route 301 ION light rail** (Conestoga–Fairway)
- specialized transit: **MobilityPLUS**
- rec fee assistance: **Leisure Access**, $400 per person per year, income cut-off = LICO + 30%
  (family of one $34,177 → family of seven+ $90,442); 519-741-2892. Refugees and qualifying
  newcomers may apply within 365 days **without proof of income**. Plus PAL, Every Kid Counts,
  inclusion support, assistive devices, TextNet.
- snow clearing: assisted sidewalk + windrow clearing. **From fall 2025 the application,
  eligibility assessment and home visit are run by Community Support Connections (CSC)**, not
  the City; the City and its contractors still do the clearing. Both new and existing clients
  must reapply through CSC.
- property-tax relief: Region of Waterloo tax-relief program, applied locally
- confidence: **high**

### Waterloo — City, lower tier
- cmsm: Regional Municipality of Waterloo
- dso_region: DSO Central West Region
- oh_athome_region: **Waterloo Wellington**
  - **N2J 4A8** = 100 Regina Street South (Waterloo City Hall, from waterloo.ca) → Waterloo Wellington
  - **N2J 2A9** = 141 Weber St. S. → Waterloo Wellington. This is the **Ontario Health atHome
    Waterloo Wellington main office** and the patient-relations address; its fax line is labelled
    "519-883-5555 (Waterloo Region)".
  - **N2J 4V3** = 99 Regina St. S. (Region Welcome Space) → Waterloo Wellington
  - **N2K 3P5** = 500 Hallmark Dr. (KidsAbility) → Waterloo Wellington
- ctc_name: KidsAbility (Waterloo site, 500 Hallmark Dr.)
- transit: GRT full network + **route 301 ION light rail**
- specialized transit: **MobilityPLUS**
- rec fee assistance: **Fee Assistance / Leisure Access**, $400 credit per person per year,
  credit year runs 1 December – 30 November, must reapply annually, non-refundable and
  non-transferable. Income limits **before tax**: 1 person $26,926 · 2 $33,519 · 3 $41,208 ·
  4 $50,032 · 5 $56,744. Separate **PAL card** application.
- snow clearing: **Assisted Snow Clearing Program** — free, for 65+ or people with a disability,
  applicant must OWN and live in the home and the property must not generate rental income;
  income limits $32,894 single / $46,000 for two or more. Clears sidewalk, driveway apron and
  windrow but **not** the driveway itself, paths, porches or decks. Space is limited; meeting
  the criteria does not guarantee a spot. Run by the City directly
  (snowclearingassistance@waterloo.ca, 519-886-1177 ext. 27248).
  **NOTE for freshness: the page I read says "Applications for the 2025–2026 program are now
  closed."** Do not write a row implying it is open year-round.
- property-tax relief: tax deferral for seniors receiving GIS and people receiving ODSP; apply
  to the City (revenue@waterloo.ca) but the program document is the **Region of Waterloo**
  policy — regional policy, local application.
- confidence: **high**

### North Dumfries — Township, lower tier
- cmsm: Regional Municipality of Waterloo
- dso_region: DSO Central West Region
- oh_athome_region: **Waterloo Wellington**
  - **N0B 1E0** = 106 Earl Thompson Road, Ayr (Township office, from northdumfries.ca) →
    `{"name":"Waterloo Wellington",...}`
  - **N0B 1E0** also = 137 Stanley St., Ayr (Region of Waterloo Library, Ayr Branch) → same
  - Corroborated structurally: atHome's Cambridge office fax is labelled
    "Cambridge – North Dumfries", so this township is served out of the Cambridge office.
- ctc_name: KidsAbility (nearest site is Cambridge, 887 Langs Dr.)
- transit: **NO GRT fixed route.** The township's own "Transportation and Getting Here" page
  offers MobilityPLUS, bicycle and car and lists no bus service — a first-party absence.
- specialized transit: **MobilityPLUS**, and North Dumfries is the ONE township on it (not
  Kiwanis). Separate "MobilityPLUS North Dumfries" application. Eligibility as the township
  states it: 65+, CNIB-registered, physical disability, cognitive disability, or temporary /
  seasonal disability affecting mobility. Visitor registration exists. Either pick-up or
  drop-off must be a North Dumfries address. Booking 519-744-2241. **No Sunday or statutory
  holiday service.**
- rec fee assistance: **none found.** No fee-assistance, Leisure Access, Activities for Less,
  PAL or Jumpstart page in the township's sitemap or on its recreation pages, and North Dumfries
  is absent from Woolwich's published PAL partner list. Treat as probable absence — two
  independent signals, but not a first-party statement of absence.
- seniors: township points to **Porchlight Counselling & Addiction Services (519-621-5090)** and
  **North Dumfries Community Health Centre (519-632-1229)** as the local seniors-program route.
  Both are worth carrying into Phase B.
- property-tax relief: Region of Waterloo tax-relief program, applied locally (519-632-8800)
- confidence: **high** on the routing columns; **medium** on the rec-fee absence

### Wellesley — Township, lower tier
- cmsm: Regional Municipality of Waterloo
- dso_region: DSO Central West Region
- oh_athome_region: **SPLIT — mostly Waterloo Wellington, but Linwood returns South West**
  - **N0B 2M0** = 4639 Lobsinger Line, St. Clements (Township admin office, from wellesley.ca) →
    `{"name":"Waterloo Wellington",...}`
  - **N0B 2M0** also = 3605 Lobsinger Line, St. Clements (RWL St. Clements Branch) → same
  - **N0B 2T0** = 1401 Queens Bush Rd, Wellesley (Township Recreation Complex) → Waterloo Wellington
  - **N0B 2T0** also = 1137 Henry St., Wellesley (RWL Wellesley Branch) → Waterloo Wellington
  - **N0B 2A0** = 5279 Ament Line, Linwood (RWL Linwood Branch) →
    `{"name":"South West","map":"","site":"https://ontariohealthathome.ca/region/south-west"}`
  - **Do not write a single atHome answer for Wellesley.**
- ctc_name: KidsAbility (nearest site Waterloo, 500 Hallmark Dr.)
- transit: **NO GRT fixed route at all.** No route in GRT's published list serves Wellesley
  village, St. Clements, Linwood or Hawkesville.
- specialized transit: **Kiwanis Transit** (13 Industrial Dr. Unit C, Elmira · 519-669-4533 ·
  info@k-transit.com), NOT MobilityPLUS
- rec fee assistance: **none found.** The township's "Help Corner" is a contact page only
  (recreation@wellesley.ca, 519-656-2222) and the "Grants and Special Assistance" page carries
  only non-profit grants plus links to the **Regional** property-tax relief program. Wellesley is
  also absent from Woolwich's PAL partner list.
- property-tax relief: the township's own page names it explicitly — "Tax relief for low income
  seniors and/or disabled persons from the **Regional** tax relief program". Best single
  first-party confirmation in the area that this is a Region program.
- confidence: **high** on routing; **medium** on the rec-fee absence

### Wilmot — Township, lower tier
- cmsm: Regional Municipality of Waterloo
- dso_region: DSO Central West Region
- oh_athome_region: **SPLIT — mostly Waterloo Wellington, but New Dundee returns South West**
  - **N3A 1A1** = 60 Snyder's Road West, Baden (Township office, from wilmot.ca) →
    `{"name":"Waterloo Wellington",...}`
  - **N3A 2V4** = 115 Snyder's Rd. E., Baden (RWL Baden Branch) → Waterloo Wellington
  - **N3A 1K1** = 145 Huron St., New Hamburg (RWL New Hamburg Branch) → Waterloo Wellington
  - **N3A 3H4** = 2017 Nafziger Rd., New Hamburg (Region of Waterloo Library HQ) → Waterloo Wellington
  - **N0B 2E0** = 1176 Queen St., New Dundee (RWL New Dundee Branch) →
    `{"name":"South West","map":"","site":"https://ontariohealthathome.ca/region/south-west"}`
  - **Do not write a single atHome answer for Wilmot.**
- ctc_name: KidsAbility (nearest site Kitchener or Waterloo)
- transit: **Route 77 Wilmot only** — The Boardwalk → Baden → New Hamburg, **weekdays only**,
  roughly hourly 6:25 a.m.–7:30 p.m. with a midday gap, plus on-request **Flex Stops**
  (519-585-7555 option 3, 8 a.m.–5 p.m., same day) at Stonecroft, Morningside, Wilmot
  Recreational Complex and others.
- specialized transit: **Kiwanis Transit**, NOT MobilityPLUS
- rec fee assistance: **none found** on the township's recreation pages or in its sitemap;
  Wilmot is also absent from Woolwich's PAL partner list. Probable absence.
- property-tax relief: Region of Waterloo tax-relief program; township publishes tax rates and
  a rebates page (519-634-8444)
- confidence: **high** on routing; **medium** on the rec-fee absence

### Woolwich — Township, lower tier
- cmsm: Regional Municipality of Waterloo
- dso_region: DSO Central West Region
- oh_athome_region: **Waterloo Wellington** (no split found)
  - **N3B 2Z6** = 24 Church Street West, Elmira (Township office, from woolwich.ca) →
    `{"name":"Waterloo Wellington",...}`
  - **N3B 2M6** = 65 Arthur St. S., Elmira (RWL Elmira Branch) → Waterloo Wellington
  - **N3B 1Y9** = 24 Snyder Ave. S., Elmira (Woolwich Memorial Centre) → Waterloo Wellington
  - **N0B 2N0** = 29 Queensway Dr., St. Jacobs (RWL St. Jacobs Branch) → Waterloo Wellington
  - **N0B 1M0** = 100 Andover Dr., Breslau (RWL Breslau Branch) → Waterloo Wellington
  - **N0B 1K0** = 860A Sawmill Rd., Bloomingdale (RWL Bloomingdale Branch) → Waterloo Wellington
  - Six sourced codes, no split. Note this is the township with the MOST N0B codes tested and
    none of them flipped — which is why Linwood and New Dundee flipping is a real signal, not noise.
- ctc_name: KidsAbility (nearest site Waterloo, 500 Hallmark Dr.)
- transit: **Route 21 Elmira** (Conestoga Station, Waterloo → St. Jacobs → Elmira) and
  **Route 79 Breslau**. Best-served township by a wide margin.
- specialized transit: **Kiwanis Transit** — headquartered in Woolwich itself, 13 Industrial Dr.
  Unit C, Elmira
- rec fee assistance: **no municipal income-based subsidy.** The township's own assistance page
  routes families to **Canadian Tire Jumpstart** for registration and equipment costs. What
  Woolwich DOES run is a **PAL card** (personal assistance for leisure activities): free
  attendant admission, age 4+, disability lasting more than six months not correctable by a
  technical aid, attendants 15+, temporary cards available, two references required, paper
  applications at the Township office (24 Church St. W.), Woolwich Memorial Centre (24 Snyder
  Ave. S.) and Breslau Community Centre (100 Andover Dr.). **Woolwich's PAL card is honoured by
  Kitchener, Waterloo, Cambridge, Guelph and Thunder Bay.**
- property-tax relief: Region of Waterloo tax-relief program, applied locally (519-669-1647)
- confidence: **high**

## Aliases — former_municipalities and everyday_names

Researched by a sub-agent (declared below). **Every set has a source URL or is explicitly marked
unsourced.** Five of the task brief's own starting assumptions turned out to be wrong; they are
flagged as corrections.

### The pivotal legal fact
Region of Waterloo Archives' authority record for Waterloo Township
(https://www.archeion.ca/waterloo-ont-township): the Township was incorporated 1 January 1850 and
"was annexed by the Cities of Cambridge, Kitchener and Waterloo under the terms of The Regional
Municipality of Waterloo Act, Ontario Statutes 1972, Chapter 105." Same record: "Between 1852 and
1859 Preston, Berlin, Waterloo and New Hope, later known as Hespeler, left the Township and became
… 'incorporated villages'."

**The 1972 Act's own text could not be read** — CAPTCHA-gated at Osgoode Digital Commons (not
bypassed) and 403 at CanLII. All restructuring facts below rest on municipal history pages and
Archeion authority records maintained by the Archives of Ontario, the Region of Waterloo Archives
and the City of Kitchener Corporate Archives.

### Cambridge
- **former_municipalities:** City of Galt · Town of Preston (village 1852) · Town of Hespeler
  (village 1859) · parts of Waterloo Township and North Dumfries Township.
  Source: https://www.cambridge.ca/business-building-development/building-planning/history-heritage/local-history/
  — "the three municipalities of Galt, Preston and Hespeler along with parts of Waterloo and North
  Dumfries Townships were amalgamated". Dates from archeion.ca/preston-ont and archeion.ca/hespeler-ont.
- **everyday_names:** Galt, Preston, Hespeler, Blair, Dickson Hill, Main Street, Preston Heights,
  Hespeler Village, Silverheights, Alison, Southwood, Christopher Champlain, Langs Farm,
  Greenway-Chaplin, Blair Road. Sources: the heritage-conservation-district page and
  https://www.cambridge.ca/recreation-culture/community-associations/
- **⚠ CORRECTION: Blair was NOT a municipality.** Cambridge's own page calls it "the settlement of
  Blair" and says it was amalgamated into **Preston in 1969** — four years before restructuring.
  Wikipedia and other secondary sources call it "the village of Blair"; the City contradicts them.

### Kitchener
- **former_municipalities:** Bridgeport · part of Waterloo Township.
  Source: https://www.archeion.ca/bridgeport-ont (City of Kitchener Corporate Archives; there is a
  "Village of Bridgeport fonds") — "Bridgeport would become part of Kitchener as of January 1, 1973."
- **⚠ Caveat on Bridgeport:** the fonds series reads "Board of Trustees/Council. – 1932-1972".
  A Board of Trustees is police-village governance; a Council is an incorporated village. The record
  shows Bridgeport later held municipal elections, passed by-laws, ran a Court of Revision and a
  Planning Board and appeared before the OMB — consistent with an incorporated village by the end.
  **The date it converted from police village to incorporated village is UNSOURCED.** Ship it as a
  former municipality at dissolution; do not assert it was one throughout.
- Kitchener was **Berlin** until 1916 — a rename of a continuing corporation, not an absorption.
  It belongs in everyday_names, not former_municipalities.
- **everyday_names:** Bridgeport, Doon, Lower Doon, Pioneer Park, Centreville, Chicopee, Stanley
  Park, Forest Heights, Kingsdale, Rockway, Victoria Park, Victoria Hills, Westmount, Williamsburg,
  Huron, Alpine, Cedar Hill, Central Frederick, Cherry Park, Country Hills, Eastwood,
  Highland-Stirling, Mill-Courtland, Auditorium, Laurentian, Downtown / Olde Berlin Towne.
  Source: https://www.kitchener.ca/living-in-kitchener/in-your-neighbourhood/neighbourhood-associations/
  plus the community-centre set enumerated from kitchener.ca's sitemap.
- **UNSOURCED: "Freeport."** A real Kitchener place name (Freeport Bridge, the Freeport hospital
  site) but absent from every kitchener.ca page reached. **Reported unsourced — chase it, do not ship it.**

### Waterloo
- **former_municipalities:** part of Waterloo Township. **That is all.** Waterloo's own corporate
  line: "incorporated as the Village of Waterloo in 1857, became a town in 1876, and achieved city
  status in 1948." Source:
  https://www.waterloo.ca/arts-culture-and-events/museum-and-cultural-heritage/waterloos-history/
- Bridgeport was contested between Kitchener and Waterloo and went to **Kitchener**.
- **everyday_names:** Uptown (Uptown North, Uptown West), Beechwood, Lakeshore North, Lakeshore
  South (formerly Sunnydale), Westvale, Laurelwood, Clair Hills, Vista Hills, Eastbridge, Colonial
  Acres, Lincoln Village, Lincoln Heights, Northdale, Mary Allen, MacGregor-Albert, Glasgow Heights,
  Carriage Crossing, Conservation Meadows, Waterloo Park. Source:
  https://www.waterloo.ca/community-support/neighbourhoods/connect-with-your-neighbourhood/find-your-neighbourhood/
  plus the City's 2024 neighbourhood-association map PDF. Home-association entries (Beechwood II,
  Upper Beechwood Phase I, Glasgow II) were filtered out as too granular — correct per the brief.
- **⚠ CORRECTION: Conestogo is in WOOLWICH, not Waterloo.** It is §7.20 "Conestogo Settlement Area"
  in the Woolwich Official Plan.

### North Dumfries
- **former_municipalities:** Village of Ayr (incorporated 1884) · **a portion of Beverly Township**,
  including the Village of Clyde. Source:
  https://www.northdumfries.ca/id-like-to/learn-about/township-history/ — "On January 1, 1973, Ayr
  was amalgamated with North Dumfries Township… the Township of North Dumfries got a portion of
  Beverly Township, including the Village of Clyde."
- **⚠ ADDITION to the task brief's list:** the Beverly Township transfer was not in the brief. The
  municipality transferred was **Beverly Township**; Clyde was a settlement inside it, not a
  municipality in its own right.
- **everyday_names:** Ayr, Branchton, Roseville, Black Horse Corners, Reidsville, Clyde. Same
  source, which is literally headed "The Township of North Dumfries consists of:". Historic
  precursor names absorbed into Ayr: **Jedburgh** and **Nithvale** (merged and renamed Ayr, 1840).
- **UNVERIFIED: Sheffield.** In the former Beverly Township, but apparently the portion that went
  to Flamborough / now Hamilton, not the portion transferred to North Dumfries. **Do not ship
  Sheffield as a North Dumfries name.** (Note this cuts against my own earlier observation that the
  RWL Clyde satellite at 1459 Sheffield Rd. carries a Cambridge mailing address — a mailing address
  is not a municipal boundary.)
- **NOT IN WATERLOO REGION: Plattsville** — Blandford-Blenheim, Oxford County.

### Wellesley
- **former_municipalities: NONE.**
- **⚠ CORRECTION, and the most important one in this area: Wellesley village was a POLICE VILLAGE,
  never an incorporated municipality.** "Wellesley was established as a police village in 1908 by
  By-Law 588 of the County of Waterloo. Three trustees were appointed at their first meeting on
  February 17, 1908." Source: https://www.wellesleyhistory.org/police-village-of-wellelsey-minutes.html
  (Wellesley Township Heritage & Historical Society, which holds the 1908–1961 minutes). The same
  record shows the police village arbitrating with the *Township* over its share of township funds —
  exactly the police-village pattern: a service district with no corporate existence and no
  independent tax base. Per the brief's rule this belongs in everyday_names, not former_municipalities.
- No other place in Wellesley Township was ever separately incorporated, as far as could be sourced.
- **everyday_names:** Wellesley (village), Bamberg, Dorking, Kingwood, Paradise Lake, Crosshill,
  Hawkesville, Heidelberg, Linwood, St. Clements, Wallenstein. Source: **Township of Wellesley
  Official Plan Chapter 2 §2.8.1.2–2.8.1.3**, https://www.wellesley.ca/media/ikchgt4e/chapter-2.pdf,
  with settlement-area maps 5.1–5.10. This is a **closed, authoritative list** — the best-sourced
  alias set in the area. Also attested: **Macton** (wellesleyhistory.org/linwood.html).

### Wilmot
- **former_municipalities:** New Hamburg — Village 1857, Town 1966. Source:
  https://www.wilmot.ca/living-here/about-wilmot/history-of-wilmot-township/ — "New Hamburg was
  incorporated as a Village in 1857 and as a Town in 1966."
- **⚠ CORRECTION: Baden was NOT incorporated.** The same township page gives Baden a founding date
  (1855) but conspicuously no incorporation language, in contrast to the explicit sentence it gives
  New Hamburg. **Baden belongs in everyday_names only.** Its police-village status is unverified.
- **everyday_names:** New Hamburg, Baden, St. Agatha, Petersburg, Mannheim, New Dundee, Philipsburg,
  Shingletown, Wilmot Centre, Haysville, Luxemburg, Lisbon, Sunfish Lake, Foxboro Green. Source:
  https://www.wilmot.ca/living-here/about-wilmot/ — verbatim list.
  Plus the eight signposted **Wilmot Heritage Communities**: Holland Mills, Josephsburg, New Prussia,
  Pinehill, Punkeydoodle's Corners, Rosebank, Victoriaburg, Waldau (township history page).
- Note: **Shingletown was originally Victoriaburg** — near-duplicates, not two places.

### Woolwich
- **former_municipalities:** Elmira — Village 1886 (under the Baldwin Act), Town 1923. Source:
  https://www.archeion.ca/elmira-ont-town (Region of Waterloo Archives) — "With the establishment of
  regional government in 1973 the Town of Elmira as a municipal administrative unit was dissolved
  and incorporated into the administrative center of an enlarged Township of Woolwich."
- **⚠ CORRECTION: St. Jacobs was NEVER incorporated** — an unincorporated community throughout.
  everyday_names only.
- **everyday_names:** Elmira, St. Jacobs, Breslau, Conestogo, Bloomingdale, Winterbourne, Heidelberg,
  West Montrose, Floradale, Maryhill, Mundil, Weber, Shantz Station, Martin Grove, Crowsfoot Corner,
  Stockyards. Source: **Woolwich Official Plan Chapter 5, "Land Use Location Schedule"**,
  https://www.woolwich.ca/media/fencq0ky/hummingbird-65029-v4-2020_op_chapter_5.pdf — a complete
  enumeration of Urban Areas (Breslau, Stockyards), Township Urban Areas (Elmira, St. Jacobs) and all
  twelve Rural Settlement Areas. Corroborated by the township's own line that "Woolwich Township is
  made up of 10 small communities."
- **Ghost communities** — real names, no longer populated, probably exclude from a live product:
  Buehler's Corners (aka Wagner's Corners / Wakeford Corners), Colbornesburg, Crowsfoot Corners,
  Freiburg, Kossuth, Riverbank.
  Source: https://www.woolwich.ca/explore-play/heritage/ghost-communities-in-woolwich/
- **UNSOURCED: "Maryhill formerly New Germany / Rottenburg."** Maryhill is confirmed as a settlement
  area; the former-name claim is **not sourced. Do not ship it.**

### Straddling hamlets
| place | finding |
|---|---|
| **Heidelberg** | **Straddle CONFIRMED, Woolwich / Wellesley** — a settlement area in BOTH official plans (Woolwich OP §7.14; Wellesley OP Map 5.5 / §2.8.1.3). Independently: "on the border of Woolwich and Wellesley Townships". Include it under both. |
| **Wallenstein** | **⚠ CORRECTION — my own sub-brief was wrong.** Wallenstein is in **Wellesley only** (Wellesley OP Map 5.10); it does NOT appear in the Woolwich OP schedule. The line it sits near is the Wellesley / former Peel Township (Wellington County, now Mapleton) boundary. Not a Woolwich straddle. |
| **Punkeydoodle's Corners** | Three-way straddle — "shared by Waterloo Region, Perth and Oxford Counties" (Wilmot township history page). |
| **Macton** | On the Wellesley / former Peel Township northern boundary. |

### Alias sets I could NOT source — stated plainly
1. Kitchener **"Freeport"** — unsourced.
2. Maryhill's former names (**New Germany / Rottenburg**) — unsourced.
3. **Sheffield's** municipal lineage — unverified; successor municipality unconfirmed.
4. Police-village status of **Baden, St. Jacobs and New Dundee** — confirmed *unincorporated*, but
   no by-law found establishing or refusing police-village status. **Only Wellesley has a sourced
   police-village designation.**
5. **Bridgeport's** police-village → incorporated-village transition date.
6. **The 1972 Act text itself** — CAPTCHA-gated and 403.

Everything else above carries a source URL.

## The Passport agency
**Central West Specialized Developmental Services (CWSDS)** — the designated Central West
Region Passport agency, confirmed on the government Passport agency registry, whose page for
this agency reads "Serving: Dufferin, Halton, Peel, **Waterloo**, Wellington".
- Address: 53 Bond Street, Oakville, ON L6K 1L8
- Passport line: 905-844-8888 / 1-877-993-8885 x 222
- URL: https://cwsds.ca/our-services/central-west-passport-program/
- Registry entry: https://passportfunding.ca/agencies/dso-central-western-ontario

**We already carry this agency** as `loc_cwsds_passport` — but its stored service area reads
"Central West (Peel, Halton, Dufferin, Wellington)" and its `serves_municipalities` lists only
Peel + Halton towns. **Waterloo is missing from both.** This is an EDIT to an existing row, not
a new row: add Waterloo to the service area and add the seven Waterloo municipalities to
`serves_municipalities`.

Also locally relevant (Phase B, not the administering agency): **Extend-A-Family Waterloo
Region (EAFWR)** operates as a Passport broker / service agency in Waterloo Region
(https://www.eafwr.on.ca/programs/passport/). Families here often deal with EAFWR day to day
while CWSDS holds the funding envelope. Do not conflate the two.

## Sources

Every URL loaded, with what it returned. All 200s below were verified by reading their BODY,
not their status.

**Ontario Health atHome router** (first-party, `hccss-prod-func.azurewebsites.net/api/FindMyRegion`)
- FSA-only calls (`?postalCode=N2H`, `N1R`, `N0B`, …): **HTTP 404, zero-byte body** — 26 of them.
- Invalid full codes `N2H999`, `N2HXXX`: **404** — the endpoint validates against a real postal table.
- Wrong param case `?postalcode=`, path form `/FindMyRegion/N2H`, lowercase path `/api/findmyregion`: **404**.
- 29 valid full codes returned 200 with JSON. 27 → Waterloo Wellington; 2 → South West (Linwood N0B 2A0, New Dundee N0B 2E0).

**Municipal first-party pages (all 200, address + postal code read from the body)**
- https://www.cambridge.ca/en/index.aspx — "City of Cambridge 50 Dickson Street PO Box 669 Cambridge, ON, N1R 5W8"
- https://www.kitchener.ca/en/index.aspx — "200 King Street West, Kitchener, Ontario N2G 4G7"
- https://www.waterloo.ca/en/index.aspx — "100 Regina Street South … N2J 4A8"
- https://www.northdumfries.ca/en/index.aspx — "106 Earl Thompson Road, 3rd Floor, Ayr, Ontario N0B 1E0"
- https://www.wellesley.ca/en/index.aspx — "4639 Lobsinger Line St. Clements ON N0B 2M0"
- https://www.wilmot.ca/en/index.aspx — "60 Snyder's Road West Baden, ON N3A 1A1", T: 519-634-8444
- https://www.woolwich.ca/en/index.aspx — "24 Church Street West P.O. Box 158 Elmira ON, N3B 2Z6"

**Region of Waterloo Library — the source for every rural postal code**
- https://www.rwlibrary.ca/about-the-library/locations-hours/ — 200; 11 branches + HQ + Clyde satellite
- Branch pages (all 200, each carrying a street address and postal code): ayr-branch, baden-branch,
  bloomingdale-branch, breslau-branch, clyde-satellite-location, elmira-branch, linwood-branch,
  new-dundee-branch, new-hamburg-branch, st-clements-branch, st-jacobs-branch, wellesley-branch
- Note: `https://www.rwlibrary.ca/en/locations-and-hours.aspx` **404s** — the site is not on the
  `/en/*.aspx` pattern the other Waterloo municipal sites use.

**Ontario Health atHome**
- https://ontariohealthathome.ca/region/waterloo-wellington — 200. Office list: Waterloo 141 Weber
  St. S. N2J 2A9; Cambridge 73 Water St. N. Suite 501 N1R 7L6; Guelph 1 Stone Rd. W. Offices IN the
  area = strong corroboration. Fax labels reveal the internal split "(Waterloo Region)" vs
  "(Cambridge – North Dumfries)". Info & referral 1-833-515-1234, toll-free 1-888-883-3313.

**Developmental Services Ontario**
- https://www.dsontario.ca/find-your-dso — 200 but the region list is JS-driven; the useful content
  came from the page's own `<a href>` list of nine agency pages.
- https://r.jina.ai/https://www.dsontario.ca/agencies/dso-central-west — 200. "We serve: Peel,
  Halton, Dufferin, **Waterloo**, Wellington." Offices, phone, fax, drop-in schedule.

**Passport**
- https://passportfunding.ca/sitemap.xml — 200; nine agency URLs. The Central West slug is
  `dso-central-western-ontario`; `dso-central-west` and `dso-central-west-region` both **404**.
- https://r.jina.ai/https://passportfunding.ca/agencies/dso-central-western-ontario — 200.
  "Central West Specialized Developmental Services … Serving: Dufferin, Halton, Peel, **Waterloo**,
  Wellington … 53 Bond Street, Oakville, Ontario, L6K 1L8 … 905.844.8888/1.877.993.8885 x 222"
- https://r.jina.ai/https://passportfunding.ca/find-your-passport-agency — 200 but only renders
  3 of 11 regions; the rest are loaded client-side. Sitemap was the reliable route.
- https://r.jina.ai/https://www.ontario.ca/page/passport-program — 200 but contained nothing about
  agencies or regions. Not useful.

**Transit**
- https://www.grt.ca/en/index.aspx — 200
- https://www.grt.ca/mobilityplus/specialized-transit-services-for-township-residents/ — 200.
  "Kiwanis Transit offers specialized transit service to Wellesley, Wilmot and Woolwich townships."
  MobilityPLUS North Dumfries hours, booking 519-744-2241, one-end-in-North-Dumfries rule.
- https://www.grt.ca/fares-and-payment/affordable-transit-program/ — 200. ATP eligibility managed by
  Region of Waterloo Dept of Community Services; income table; covers MobilityPLUS tickets.
- https://www.grt.ca/schedules-and-maps/bus-and-train-schedules/ — 200. Full route list: 301 ION light
  rail, 302 ION Bus, 201–206 iXpress, routes 1–91. Only 21 Elmira, 77 Wilmot, 79 Breslau leave the cities.
- https://www.grt.ca/media/enmfr2dq/ptt_rt_077_20260907-web.pdf via r.jina.ai — 200, 2 pages. Baden and
  New Hamburg stops, weekday-only timetable, Flex Stops list.
- https://www.grt.ca/media/sgslnufn/ptt_rt_021_20260622-web.pdf via r.jina.ai — 200. Conestoga Station →
  St. Jacobs → Elmira stop list.
- https://www.k-transit.com/ — 200. Kiwanis Transit, 13 Industrial Drive Unit C, Elmira, 519-669-4533,
  info@k-transit.com, serving Woolwich/Wellesley/Wilmot, vehicle and office hours.
  **`kiwanistransit.ca` and `kiwanistransit.com` both fail to connect** (curl exit 7 / ERR_CONNECTION_REFUSED
  through r.jina.ai). The live domain is `k-transit.com`, found by reading the href out of GRT's page.
- https://www.grt.ca/schedules-and-maps/route-77-wilmot/ and route-21-elmira/ — **404**, "This is most
  likely because we've launched our new website." Route detail lives in the PDFs, not in pages.

**Region of Waterloo**
- https://www.regionofwaterloo.ca/sitemap.xml — 200, 1,249 URLs. Confirms Region delivers Ontario Works,
  child care and early learning, help paying for child care, housing and shelter, MobilityPLUS,
  accessible taxi services. Also a strong Phase B source list.
- .../employment-and-financial-supports/ontario-works/ — 200
- .../employment-and-financial-supports/welcome-spaces/ — 200. **Only three Welcome Spaces**, all in the
  cities: 150 Main St. Cambridge N1R 6P9 · 20 Weber St. E. Kitchener N2H 1C3 · 99 Regina St. S. Waterloo
  N2J 4V3. Community Services 519-883-2100, TTY 519-575-4608. Region HQ 150 Frederick St. N2G 4J3.

**Cities — the six services**
- https://www.waterloo.ca/recreation-and-sports/apply-for-financial-and-inclusion-support/apply-for-fee-assistance/ — 200
- https://www.waterloo.ca/water-and-tax-billing/tax-billing/check-if-you-qualify-for-a-tax-rebate-or-deferral/ — 200,
  "Read the Region of Waterloo policy document (PDF) for program details"
- https://www.waterloo.ca/home-and-property/snow-removal-and-leaf-collection/apply-for-snow-clearing-help/ — 200,
  including "Applications for the 2025–2026 program are now closed."
- https://www.kitchener.ca/recreation-and-sports/program-registration/leisure-access-fee-assistance/ — 200
- https://www.kitchener.ca/living-in-kitchener/leaves-snow-and-garbage/snow-removal/ — 200, CSC partnership from fall 2025
- https://www.cambridge.ca/resident-services/roads-sidewalks/snow-removal-assistance-program/ — 200, 50-resident cap, CSC intake
- https://www.cambridge.ca/recreation-culture/activities-guide-program-registration/ — 200, "Activities for Less"
- https://www.cambridge.ca/resident-services/equity-accessibility/support-accommodations/ — 200, PAL card,
  Leisure Buddy, adapted camps, inclusion facilitators
- https://www.cambridge.ca/resident-services/taxes/property-tax-account-billing/ — 200, but **no tax-relief
  content** — billing/portal only. Cambridge's relief route was confirmed from the Region-level pattern, not here.

**Townships — the six services**
- https://www.woolwich.ca/explore-play/recreation-programs/assistance-programs/ — 200. Jumpstart + full PAL card rules + partner list
- https://www.woolwich.ca/apply-register/grants-and-special-assistance/ — 200. Non-profit grants only; no individual fee subsidy
- https://www.wellesley.ca/home-property-and-roads/grants-and-special-assistance/ — 200. "Tax relief for low
  income seniors and/or disabled persons from the **Regional** tax relief program"
- https://www.wellesley.ca/recreation-parks-and-leisure/help-corner/ — 200; contact details only
- https://www.northdumfries.ca/play-and-explore/transportation-and-getting-here/ — 200. MobilityPLUS, bike, car — **no bus**
- https://www.northdumfries.ca/living-here/seniors-services/ — 200. Porchlight 519-621-5090; North Dumfries CHC 519-632-1229
- https://www.wilmot.ca/living-here/property-taxes/tax-rates-and-rebates/ — 200, tax rate table
- Sitemaps read in full: woolwich.ca, wilmot.ca, wellesley.ca, northdumfries.ca, kitchener.ca,
  waterloo.ca, cambridge.ca — used to test for the ABSENCE of fee-assistance pages in the townships.

**Children's Treatment Centre**
- https://www.kidsability.ca/ — 200; https://www.kidsability.ca/about-us/contact-us/ — 200, five sites with
  addresses and postal codes. `https://www.kidsability.ca/Our-Locations` and `/About-Us` are **404 / wrong** —
  the live paths are lower-case-hyphenated.

**School boards**
- https://www.wcdsb.ca/ — 200
- https://www.wrdsb.ca/ — **403 to curl**, 200 through r.jina.ai with the correct board title. Bot-blocking, not death.
- https://r.jina.ai/https://csviamonde.ca/nos-ecoles/elementaire — 200, names "L'Harmonie (Waterloo)"
- https://r.jina.ai/https://www.cscmonavenir.ca/ecole/ — 200, lists Cardinal-Léger (Kitchener),
  Mère-Élisabeth-Bruyère (Waterloo), Saint-Noël-Chabanel (Cambridge), Père-René-de-Galinée (Cambridge)
- **⚠ TRAP HIT: `viamonde.ca` is a PARKED DOMAIN FOR SALE.** `https://r.jina.ai/https://viamonde.ca/ecoles/`
  returns a clean 200 whose body is "This domain is for sale". The real board is **`csviamonde.ca`**.
  A status-only check would have recorded this as a successful verification.
- `https://www.cscmonavenir.ca/nos-ecoles/` — 200 carrying "Page non trouvée". The live path is `/ecole/`.
  Second body-not-status catch.

**Provincial designation**
- https://r.jina.ai/https://www.ontario.ca/page/service-system-managers-child-care-and-early-years-programs
  — 200. "Regional Municipality of Waterloo / Children's Services / 99 Regina Street South, 5th Floor /
  Waterloo, Ontario N2J 4G6 / Tel: 519-883-2200 / Chsadmin@regionofwaterloo.ca". This is the province
  naming the CMSM.
- https://r.jina.ai/https://www.ontario.ca/page/consolidated-municipal-service-managers-and-district-social-services-administration-boards
  — **404**. That page no longer exists; the live equivalents are the service-manager and
  service-system-manager lists.

**Old Order Mennonite presence (first-party)**
- https://www.woolwich.ca/explore-play/about-woolwich/ and
  https://www.woolwich.ca/learn-about/communities-and-landmarks/ — 200. "With Woolwich's substantial
  population of Old Order Mennonite families, it is also not unusual to see horse-drawn buggies and
  farm equipment alongside suburban vehicles"; "approximately 4000 Old Order Mennonites who farm the
  surrounding countryside"; and the restructuring date, "the Regional Municipality of Waterloo Act
  1972 … effective January 1, 1973."
- https://www.woolwich.ca/explore-play/the-mennonite-story/ — 200, but tourism content only. Not
  usable as a service-delivery source.

**Accessibility committee**
- https://www.wellesley.ca/council-and-administration/accessibility/grand-river-accessibility-advisory-committee/
  — 200, naming the seven councils GRAAC advises (Cambridge is not among them).

**Alias sources** — listed inline in the alias section above; the strongest are the Woolwich
Official Plan Chapter 5, the Wellesley Official Plan Chapter 2, and the Archeion authority records
for Waterloo Township, Elmira, Bridgeport, Preston and Hespeler.

**Existing repo data checked**
- `data/local_resources.csv` — `loc_cwsds_passport` exists; its service area omits Waterloo.

## What I could not settle

1. **Whether the Linwood / New Dundee → South West result is a true service boundary or a
   postal-centroid artifact.** The router is first-party and reproducible, and South West's
   Stratford and Woodstock offices make it geographically sensible, but I found no boundary
   document that confirms Ontario Health atHome actually serves those two communities out of
   South West. Carry both answers; do not resolve this by guessing.
2. **Recreation fee assistance in Wilmot, Wellesley and North Dumfries.** I found none, from two
   independent angles (their own recreation pages and full sitemaps; and their absence from
   Woolwich's published PAL partner list). But per the brief's trap 5 this is not a *verified*
   absence — no township page says "we do not offer this." Someone should phone: Wilmot
   519-634-8444, Wellesley 519-656-2222 (recreation), North Dumfries 519-632-8800.
3. **Whether the Affordable Transit Program discount applies to Kiwanis Transit fares.** ATP
   explicitly covers GRT products including MobilityPLUS tickets. Kiwanis is a separate
   non-profit with its own fares. If ATP does NOT cover Kiwanis, then the Region's income-based
   fare subsidy is worth nothing to a low-income family in Wellesley, Wilmot or Woolwich who
   needs specialized transit — which would be a significant equity finding. I could not confirm
   either way from the pages I read.
4. **Cambridge property-tax relief.** Cambridge's property-tax page is billing and portal content
   only. I inferred Cambridge participates in the Region's tax-relief program from the pattern
   confirmed at the City of Waterloo and the Township of Wellesley, both of which name it as a
   *Regional* program. Not directly confirmed on a Cambridge page.
5. **The Old Order Mennonite service-delivery implications** — presence is sourced, the
   consequences for how services are reached are my inference. See that section.
6. **The Region of Waterloo tax-relief policy document itself.** Both the City of Waterloo and
   Wellesley link to a Region PDF; I did not open it, so I do not have the income thresholds,
   the deferral-vs-rebate mechanics, or whether ODSP recipients of any age qualify or only
   seniors. This should be a Phase B deep-dive — it is the one genuinely region-wide,
   disability-gated municipal benefit in the area.
7. **`loc_cwsds_passport` needs an edit, not a new row.** Flagged rather than settled, because
   editing Layer 1 is not this phase's job.
8. **Six alias sets are unsourced or unverified** — Kitchener's "Freeport", Maryhill's former
   names, Sheffield's municipal lineage, the police-village status of Baden / St. Jacobs /
   New Dundee, Bridgeport's police-village-to-village transition date, and the 1972 Act text
   itself. Full detail in the alias section. Per the brief these are findings to chase, not sets
   to ship.
9. **I did not run out of WebSearch.** I used **4** WebSearch calls in total (Passport agency,
   Conseil scolaire Viamonde in Waterloo Region, the Old Order Mennonite claim restricted to gov
   domains, and the provincial CMSM designation). Everything else came from direct URL probing,
   sitemap enumeration and the postal router. My sub-agent used 61 tool calls and did not report
   exhausting search either.

## Tool calls + sub-agents

- Approximately **100 tool calls** by me: ~55 curl/probe batches (including ~55 distinct postal
  router calls across the FSA-404 discovery and the sourced-address battery), ~35 page fetches
  and text extractions, 4 WebSearch, plus file writes.
- **Sub-agents: 1**, one level deep.
  - **What I asked:** a general-purpose agent to research `former_municipalities` and
    `everyday_names` for all seven municipalities — the two alias columns — with a mandatory
    source URL per set, an explicit instruction that a police village is NOT a former
    municipality, an explicit instruction to report any set it could not source rather than
    ship it, the "append Ontario to every search" hazard, the r.jina.ai / `curl --compressed` /
    body-not-status fetching notes, and the shared WebSearch ceiling.
  - **What came back:** a fully sourced alias set for all seven, **plus five corrections to the
    task brief's own starting assumptions** — Wellesley village was a police village and therefore
    NOT a former municipality; Baden was never incorporated; St. Jacobs was never incorporated;
    Blair was absorbed into Preston in 1969 and was a settlement, not a municipality; and North
    Dumfries also absorbed part of **Beverly Township**, which the brief did not list. It also
    corrected my own sub-brief on Wallenstein (Wellesley only, not a Woolwich straddle) and
    confirmed Heidelberg as a genuine two-township straddle. It reported six sets it could not
    source rather than shipping them. Its usage: 61 tool calls, ~188K tokens. **It did not report
    running out of WebSearch.** It could not read the 1972 Act itself (CAPTCHA-gated at Osgoode,
    403 at CanLII) and said so rather than paraphrasing the statute from memory.
