# Ottawa — Phase A geography

Single-tier City · population 1,017,449 · service area `ottawa` · read 2026-08-21.
One municipality: **Ottawa** — single_tier, designation City, no upper tier (MMAH facts given,
not re-derived).

## Ontario Health atHome — router result (85 probes, no split)

**Ottawa is ONE home-care region: Champlain. No split found.**

**⚠ CORRECTION TO THE SHARED BRIEF (trap 1 tooling):** the router does **not** accept a
3-character FSA. `?postalCode=K1S` returns `HTTP/2 404` with `content-length: 0` — a
zero-body 404, which is exactly the trap-5 shape (looks like "no region", is actually a
malformed request). It requires a **full 6-character postal code**; `K1S5B6` and `K1S 5B6`
both return 200 with JSON. It also validates against a real postal-code table, not just the
FSA prefix: `K1S9Z9`, `K1C1A1`, `K2T1A1`, `K4B1A1` all 404 as non-existent codes while
`K1S5B6`, `K1C1T1` return 200. So a 404 from this endpoint means "bad/unknown postal code",
NOT "no region".

Exact JSON returned for every valid Ottawa probe (identical byte-for-byte):

```json
{"name":"Champlain","map":"","site":"https://ontariohealthathome.ca/region/champlain"}
```

### Address-anchored probes (per the coordinator's correction — real codes, sourced addresses)

33 Ottawa Public Library branch postal codes read off
`https://about.biblioottawalibrary.ca/en/library` (HTTP 200, 18,358 bytes; branch identified
by the image filename next to each address block), plus 6 City of Ottawa Client Service
Centre / facility codes from `ottawa.ca/en/recreation-and-parks/facilities/place-listing/*`,
plus the two Ontario Health atHome office codes read off the Champlain page itself.
**42 probes; 41 returned `Champlain`; 1 (K1P 2J1, City Hall) 404s as an unknown code.**

| place (why it is in Ottawa) | postal code | router result |
|---|---|---|
| Alta Vista br., 2516 Alta Vista Dr | K1V 7T1 | Champlain |
| Beaverbrook br., 2500 Campeau Dr (**Kanata**) | K2K 2W3 | Champlain |
| Blackburn Hamlet br. (**Gloucester**) | K1B 5B8 | Champlain |
| Carlingwood br., 281 Woodroffe Ave | K2A 3W4 | Champlain |
| Carp br., 3911 Carp Rd (**West Carleton**) | K0A 1L0 | Champlain |
| Centennial br., 3870 Old Richmond Rd (**Bells Corners/Nepean**) | K2H 5C4 | Champlain |
| Constance Bay br. (**West Carleton**) | K0A 3M0 | Champlain |
| Cumberland br. (**Cumberland**) | K1E 3E8 | Champlain |
| Elmvale Acres br. | K1G 1A4 | Champlain |
| Emerald Plaza br. (**Nepean**) | K2G 4V3 | Champlain |
| Fitzroy Harbour br. (**West Carleton**) | K0A 1X0 | Champlain |
| Greely br. (**Osgoode**) | K4P 1B1 | Champlain |
| Greenboro br. (**Gloucester**) | K1T 3P8 | Champlain |
| Hazeldean br. (**Kanata/Stittsville**) | K2L 2N5 | Champlain |
| Main br., 120 Metcalfe St (**downtown**) | K1P 5M2 | Champlain |
| Manotick br., 5499 South River Dr (**Rideau**) | K4M 1J3 | Champlain |
| Metcalfe br. (**Osgoode**) | K0A 2P0 | Champlain |
| Munster br. (**Goulbourn**) | K0A 3P0 | Champlain |
| Nepean Centrepointe br., 101 Centrepointe Dr | K2G 5K7 | Champlain |
| North Gloucester br. | K1J 7N8 | Champlain |
| North Gower br. (**Rideau**) | K0A 2T0 | Champlain |
| Orléans br. (**Gloucester/Orléans**) | K1C 4W2 | Champlain |
| Osgoode br. (**Osgoode**) | K0A 2W0 | Champlain |
| Richmond br. (**Goulbourn**) | K0A 2Z0 | Champlain |
| Rideau br., 377 Rideau St (**Sandy Hill**) | K1N 5Y6 | Champlain |
| Rockcliffe Park br. (**Rockcliffe Park**) | K1M 0L7 | Champlain |
| Rosemount br. (**Hintonburg**) | K1Y 1P4 | Champlain |
| Ruth E. Dickinson br., 100 Malvern Dr (**Barrhaven**) | K2J 2G5 | Champlain |
| St-Laurent br. | K1K 0Z8 | Champlain |
| Stittsville br., 1637 Stittsville Main St | K2S 1A9 | Champlain |
| Sunnyside br. (**Old Ottawa South**) | K1S 3W9 | Champlain |
| Vanier br. (**Vanier**) | K1L 7L5 | Champlain |
| Vernon br. (**Osgoode**) | K0A 3J0 | Champlain |
| **Ontario Health atHome Ottawa office, 4200 Labelle St, Ste 100** | K1J 1J8 | Champlain |
| **Ontario Health atHome Bells Corners office, 301 Moodie Dr, Ste 105** | K2H 9C4 | Champlain |
| Kanata Client Service Centre, 580 Terry Fox Dr | K2L 4C2 | Champlain |
| Nepean Client Service Centre, 101 Centrepointe Dr | K2G 5K7 | Champlain |
| Orléans Client Service Centre, 255 Centrum Blvd | K1E 3V8 | Champlain |
| Navan Memorial Centre (**Cumberland**) | K4B 1N1 | Champlain |
| François Dupuis Recreation Centre (**Orléans**) | K4A 0X3 | Champlain |
| Richelieu-Vanier Community Centre | K1L 7L5 | Champlain |
| Laurier Client Service Centre / City Hall, 110 Laurier Ave W | K1P 2J1 | **404 — code not in the router's table** (K1P 5M2, two blocks away, returns Champlain) |

An earlier unsourced sweep of 43 invented-LDU codes across every Ottawa FSA (K0A, K1A, K1B,
K1C, K1E, K1G, K1H, K1J, K1K, K1L, K1M, K1N, K1P, K1R, K1S, K1T, K1V, K1W, K1Y, K1Z, K2A,
K2B, K2C, K2E, K2G, K2H, K2J, K2K, K2L, K2M, K2P, K2R, K2S, K2V, K2W, K4A, K4B, K4C, K4M,
K4P) returned Champlain for every valid one. Two independent sweeps, same answer.

**Corroboration (an office IN the city, per the brief):** the Champlain region page lists TWO
Ottawa offices — 4200 Labelle St (east, Gloucester) and 301 Moodie Dr, Bells Corners (west,
Nepean). No other Ontario Health atHome region page claims an Ottawa office. The page's own
JavaScript calls exactly this endpoint (`xhttp.open("GET",
"https://hccss-prod-func.azurewebsites.net/api/FindMyRegion?postalCode=" + postieMenu`),
so the router is first-party, not a third-party mirror.

**VERDICT: `oh_athome_region` = Champlain, uniform across the whole City of Ottawa. NO SPLIT.**
Champlain intake: 1-833-515-1234 (information & referral); 613-745-5525 / 1-800-538-0520 to
request home and community care services.

---

## Delivery structure

Ottawa is a **single-tier City** — there is no upper tier and no two-tier bridge. The former
upper tier, the **Regional Municipality of Ottawa-Carleton (RMOC)**, was dissolved into the
new City on 2001-01-01 along with eleven lower-tier municipalities. The City of Ottawa is its
own Consolidated Municipal Service Manager / Service System Manager, so it delivers BOTH the
"regional" bundle (Ontario Works, child-care subsidy, social housing/RGI) and the "local"
bundle (transit, recreation, property-tax relief, snow) itself. Trap 2 for Ottawa is
therefore not "which tier" but **which internal department or contracted agency**, and
Ottawa's answer is unusual in two ways: several services are **funded by the City but
delivered by neighbourhood non-profits on a geographic zone map that is NOT the ward map**,
and there is a **parallel city-wide francophone delivery channel**.

### Who actually delivers the six trap-2 services

| service | delivering body | notes |
|---|---|---|
| conventional transit | **OC Transpo** (a City of Ottawa department, not an arm's-length agency) | bus + O-Train Lines 1/2/4 |
| specialized / para transit | **Para Transpo**, run by OC Transpo | same organisation as conventional — no separate authority, no upper tier to pull it up to. ParaPay/ParaPass is a distinct ticket-free payment system that **cannot** be used on conventional buses or the O-Train, and conversely Presto works on Para Transpo. There is a separate **rural zone** flat fare of $11.00 one-way between a rural zone and the urban area. |
| income-based fare subsidy | **OC Transpo / City of Ottawa** — THREE distinct products, not one | see below |
| recreation fee assistance | **City of Ottawa — "Ottawa Hand in Hand"** | $185/person/year; applicant encouraged to pay ≥25% of program cost; approvals happen **only at a recreation or cultural facility**, not online; an OW caseworker can complete the application for a recipient; a parent can transfer their entitlement to a child |
| property-tax relief | **City of Ottawa (Revenue Services)** — deferral programs | see "could not settle" |
| snow clearing (driveways/walks) | **City-funded, delivered by NINE community agencies on a postal-code zone map** — Snow Go (matching service) and Snow Go Assist (subsidy) | this is the surprising one; table below |

**The three fare products are genuinely different doors and a caregiver can pick the wrong one.**
Read from octranspo.com 2026-08-21:
- **Community Pass** — "available to Ontario Disability Support Program (ODSP) recipients".
  $43.25/month, $1.75/ride. Valid on bus, O-Train **and Para Transpo** (excluding the rural
  zone, where a flat $11.00 applies). Notably: "You no longer need to renew your pass every
  two years. Once issued, your Community pass will remain valid for as long as you qualify
  for ODSP or until you turn 65." Applied for by phone with an ODSP number (9 digits) + a
  Presto card number registered in the applicant's name and/or a Para Transpo ID.
- **EquiPass** — low income, not disability. $58.25/month, $1.75/ride. Threshold is the
  federal low-income threshold; "In 2026, the 2024 threshold is used". Assessed from the CRA
  Notice of Assessment, with alternatives accepted for newcomers / non-filers.
  **The page explicitly warns against the wrong door:** "You should not apply for an EquiPass
  if: You receive Ontario Disability Support Program (ODSP) benefits. The Community pass is a
  better value for you."
- **Access Pass** — $43.25/month, for **registered Para Transpo customers who ALSO ride
  conventional**. It is full fare on bus/train and saves one third on a Para Transpo single
  ride, but holders "are required to pay a $2.75 top-up charge per ride to use Para Transpo".
  The page warns the opposite way: "If you are a Para Transpo customer who never uses OC
  Transpo, you should not buy the Access pass."
- All discounted fares **require a Presto card** — "Discounted fares are not available when
  paying cash. This includes Senior, Community, EquiPass, Pre-Teen and Access passes."

⚠ The OC Transpo reduced-fares page carried a live banner when read: "For the health and
safety of our customers and staff, Customer Service Centres are closed until further notice
starting April 8." Discounted monthly passes normally must be set **at a Customer Service
Centre or by calling OC Transpo Customer Service**. Whether that banner is current or a stale
pandemic-era artefact is unresolved — flagged for Phase B, since it changes the only
in-person channel for setting a Community/EquiPass/Access discount.

### Snow Go / Snow Go Assist — City-funded, agency-delivered, zoned by FSA

Source: `ottawa.ca/en/family-and-social-services/financial-and-social-assistance/other-supports-and-community-resources/get-help-clearing-snow`
(HTTP 200, 4,019 bytes, read 2026-08-21). Snow Go = a matching service to hire a contractor
at an affordable rate; Snow Go Assist = a subsidy toward the cost. Eligibility (per the City):
60+ or a person with a disability, single income below $46,500 or household below $56,000,
and nobody in the home physically able to do the work. Apply via 3-1-1 → language → 4 (Social
Services) → 3.

| agency | zone served | FSAs |
|---|---|---|
| **Montfort Renaissance – Centre de services Guigues** | **entire city, for FRANCOPHONE residents** | city-wide |
| The Glebe Centre | Glebe, Old Ottawa East/South, Carleton Heights, Heron Park, Riverside Park, West Hunt Club | K1G(part), K1H(part), K1S, K1V(part), K2C(part) |
| The Olde Forge CRC | Ottawa R. to Baseline, Woodroffe N of the Queensway / Clyde S of it | K2B, K2C(part) |
| Ottawa West Community Support | Ottawa R. to Baseline, E of Woodroffe, W of Preston | K1Y, K1Z, K2A, K2C(part) |
| South-East Ottawa CHC | Industrial Ave to Hunt Club, St. Laurent to Bank | K1B(part), K1G(part), K1H(part), K1V(part) |
| The Good Companions | Queensway to Ottawa R., Blair Rd to Preston, incl. the Avenues | K1G(part), K1K, K1L, K1M, K1N, K1P, K1R, K2P |
| **Eastern Ottawa Resource Centre (EORC)** | eastern Ottawa incl. **Cumberland and Gloucester** | K1B(part), K1C, K1E, K1J, K1T, K1W, K2G, K4A, K4B, K4C, K4R, K0A(part) |
| **Western Ottawa CRC (WOCRC)** | W of Fisher, S of Baseline, incl. **Bells Corners, Barrhaven, Kanata, Carp, West Carleton, Goulbourn** | K2E, K2G, K2H, K2J, K2K, K2L, K2M, K2R, K2S, K2T, K2V, K2W, K0A(part) |
| **Rural Ottawa South Support Services (ROSSS)** | **Osgoode and Rideau-Goulbourn wards, incl. Manotick, North Gower, Richmond** | K1X, K4M, K4P, K0A(part) |

**This is the Ottawa analogue of the Peel/Halton trap.** A caregiver in Ottawa does not reach
one City number for these supports; the same City program routes to a different non-profit
depending on where in the city they live, and to a *different one again* if they want service
in French. Naming "the City of Ottawa" alone is not enough to get someone to the right desk.

### French-language service — the francophone axis

Ottawa is Ontario's largest bilingual municipality and the francophone axis materially
changes how a family reaches a service:

1. **A city-wide francophone delivery channel exists in parallel to the geographic one.** The
   City's own snow-clearing page lists Montfort Renaissance – Centre de services Guigues as
   serving the "Entire city area for Francophone residents" while every other agency is
   boxed into an FSA zone. So the delivery map has TWO overlays: geography for anglophones,
   language for francophones.
2. **Two of the four school boards are French**, and unlike Toronto/Hamilton (where CS
   Viamonde and CSC MonAvenir are region-wide boards administered from elsewhere), Ottawa is
   the **head-office city** for both eastern French boards — CEPEO and CECCE are Ottawa-based
   and Ottawa-centred, which makes the French school option a real, locally-staffed one here
   rather than a satellite.
3. **DSO Eastern Region's administering agency runs a French-language complaint channel** —
   Service Coordination Support publishes a dedicated "French Language Services – Complaint
   Form" page (`scsonline.ca/french-language-services-complaint-form/`), which is the
   signature of an agency designated or identified under the French Language Services Act.
   (See "What I could not settle" — I did not verify the FLSA designation instrument itself.)

---

## Per-municipality table

Ottawa has exactly one municipality, so this section is one block.

### Ottawa — single_tier, City, no upper tier

Service area name to write: **`Ottawa`** (bare — Hamilton/Toronto convention for a single-tier
city that manages itself). Official MMAH SSM name: City of Ottawa.

| column | value |
|---|---|
| `cmsm` | **City of Ottawa (Consolidated Municipal Service Manager / Service System Manager)** |
| `dso_region` | **Eastern Region (DSOER)** — Developmental Services Ontario Eastern Region |
| `oh_athome_region` | **Champlain** |
| `ctc_name` | **Children's Hospital of Eastern Ontario (CHEO)** — the CTC function sits inside CHEO |
| `school_boards` | **OCDSB \| OCSB \| CEPEO \| CECCE** |
| `former_municipalities` | Ottawa (old City) \| Nepean \| Kanata \| Gloucester \| Cumberland \| Vanier \| Rockcliffe Park \| Goulbourn \| Osgoode \| Rideau \| West Carleton |
| `everyday_names` | see the sourced list below |
| confidence | **high** on cmsm, dso_region, oh_athome_region, school_boards, former_municipalities; **high** on everyday_names (every name below is sourced to a City of Ottawa document); **medium** on ctc_name only in the sense that the *name to display* is a judgement call — see below |

**`cmsm` — sourced, provincial instrument, not a municipal self-description.**
O. Reg. 367/11 under the *Housing Services Act, 2011*, **Schedule 2 "Service Managers and
Service Areas (Section 6)", item 24**, read verbatim on ontario.ca 2026-08-21:
`24. City of Ottawa | City of Ottawa`. Column 1 (Service Manager) and Column 2 (Service Area)
are **identical** — the service area is exactly the city, no annexed counties, unlike e.g.
item 19 (City of London → London *and* Middlesex) or item 27 (City of Peterborough → County
*and* City). This is the cleanest possible CMSM row in the wave.

**`dso_region` — sourced.** dsontario.ca's "Find your area DSO" lists *DSO Eastern Region*
covering "Embrun · **Ottawa Region** · Prescott-Russell · Renfrew · Stormont, Dundas &
Glengarry". Its single office is **507 – 1400 boul. St. Laurent Blvd., Ottawa ON K1K 4H4**;
phone **1-855-DSO-ERDS / 1-855-376-3737**, TTY 1-855-777-5787, admin@dsoer.ca. Read verbatim
from the DSO page: "DSOER is funded by the Ministry of Children, Community and Social
Services, and is administered by Service Coordination for People with Developmental
Disabilities (SCS)." SCS's public brand is **Service Coordination Support**, scsonline.ca —
so a family may meet three names (DSO / DSOER / SCS) for one door.

**`oh_athome_region` — sourced, 42 address-anchored probes + 43 FSA-spanning probes, no split.**
See the router section at the top of this file. Champlain also covers Cornwall, Hawkesbury,
Pembroke and Renfrew — Ottawa is the anchor city, not an edge case, which is part of why it
does not split the way Peel/Halton/Simcoe do.

**`ctc_name` — the naming decision.**
The Ottawa Children's Treatment Centre (OCTC) **amalgamated into CHEO on 2016-10-01** and no
longer exists as a separate corporation. CHEO now runs the CTC function from the Smyth Road
campus plus satellite sites. Read from the Champlain Healthline (the region's own service
directory) 2026-08-21: the entry is titled "CHEO - Development and Rehabilitation -
**Children's Treatment Centre - West Ottawa**", sited at *Western Ottawa Community Resource
Centre, 2 MacNeil Court, 3rd Flr, Kanata ON K2L 4H7*, Access Team **613-737-2757**, toll-free
**1-866-391-2914**, services = Infant and Child Development Program, social work,
physiotherapy, technical services, occupational therapy, speech-language pathology, ages 18
and under. The entry carries the Healthline's French-language-services flag.
CHEO is also mid-build on a six-storey **Integrated Treatment Centre** at 401 Smyth Road
(groundbreaking 2025-04-24) that will "provide integrated and coordinated care under one
roof" — so the site list will change before it stabilises. **Recommendation: write
`ctc_name` = "Children's Hospital of Eastern Ontario (CHEO)" and keep "Ottawa Children's
Treatment Centre (OCTC)" as a legacy alias**, exactly the Hamilton pattern (Ron Joyce inside
HHS). Families and older referral letters still say OCTC.

**`school_boards` — sourced, first-party, all four in one place.**
`ottawa.ca/en/city-hall/elections/ward-maps-and-school-board-zones/school-board-zones`
(HTTP 200, 7,875 bytes, read 2026-08-21) lists exactly four boards with trustee zones mapped
to City wards:
- **Ottawa-Carleton District School Board (OCDSB)** — English public, 12 trustee zones
- **Ottawa Catholic School Board (OCSB)** — English Catholic, 10 trustee zones
- **Conseil des écoles publiques de l'Est de l'Ontario (CEPEO)** — French public
- **Conseil des écoles catholiques du Centre-Est (CECCE)** — French Catholic

⚠ **Ottawa breaks the Hamilton/Toronto/Peel/Halton pattern on the French boards.** In every
area onboarded so far the French pair was *CS Viamonde + CSC MonAvenir*, region-wide boards
run out of Toronto/Welland. **Neither serves Ottawa.** Ottawa's French pair is CEPEO and
CECCE, both headquartered in Ottawa. Any downstream rule, prompt line or default that assumes
"the French boards are Viamonde and MonAvenir" will be wrong for Ottawa — and will be wrong
for every eastern-Ontario area added after it.

### `former_municipalities` — SOURCED

Source: **City of Ottawa Archives**, *Research Guide — Civic Records* (first-party),
`https://documents.ottawa.ca/sites/default/files/Civic%20Records_EN.pdf`, HTTP 200, 3,409
bytes of extracted text, read 2026-08-21. Quoted verbatim: the Archives holds "Minutes of
Council and By-laws, including the City of Ottawa and all former municipalities at the time
of amalgamation in 2001", then lists:

> Cumberland · Gloucester · Goulbourn Township · Kanata · Nepean · Osgoode Township ·
> Ottawa · RMOC / Regional Municipality of Ottawa-Carleton · Rockcliffe Park Village ·
> Vanier · West Carleton Township

Corroborated by the Archives' own mandate page
(`ottawa.ca/en/arts-heritage-and-events/city-ottawa-archives/about-archives/mandate`,
HTTP 200, 4,223 bytes): "The Archives' mandate includes responsibility for the archival
records of the **12 former municipalities** preceding amalgamation in 2001, Ottawa Transition
Board records…" — 12 = the 11 lower-tier municipalities plus the RMOC upper tier.

So `former_municipalities` = **Ottawa · Nepean · Kanata · Gloucester · Cumberland · Vanier ·
Rockcliffe Park · Goulbourn · Osgoode · Rideau · West Carleton**. (The RMOC is the dissolved
upper tier, not a place name a family types; carry it in notes, not in the alias list.)

Bonus historical fact from the same guide, worth carrying: **Rideau Township's own
predecessors were North Gower and Marlborough Township** — so "Marlborough" is a
pre-pre-amalgamation municipality name, one layer deeper than the 2001 set.

### `everyday_names` — SOURCED, three first-party City sources

**Source A — City of Ottawa Zoning By-law 2008-250, Part 13 (Rural Zones), s.211-236**,
`https://documents.ottawa.ca/sites/default/files/documents/zoning_bylaw_part13_en.pdf`
(HTTP 200, 85,974 bytes). Line 1288 names villages verbatim (as amended by By-law 2013-359):
> "…in the villages of **Ashton, Burritt's Rapids, Carlsbad Springs, Cumberland, Dunrobin,
> Fallowfield, Fitzroy Harbour, Galetta, Kars, Kenmore, Kinburn, Marionville, Metcalfe,
> Munster, Navan, Notre Dame des Champs, Osgoode, Sarsfield, Vars, and Vernon.**"
The same document separately names **Carp, Greely, Manotick, North Gower, Richmond** and
**Constance Bay**.

**Source B — City of Ottawa ward list**,
`ottawa.ca/en/city-hall/council-committees-and-boards/how-city-government-works/city-wards`
(HTTP 200, 6,040 bytes). The 24 ward names are themselves the names residents use:
Orléans East-Cumberland · Orléans West-Innes · Barrhaven West · Kanata North ·
West Carleton-March · Stittsville · Bay · College · Knoxdale-Merivale · Gloucester-Southgate ·
Beacon Hill-Cyrville · Rideau-Vanier · Rideau-Rockcliffe · Somerset · Kitchissippi · River ·
Capital · Alta Vista · Orléans South-Navan · Osgoode · Rideau-Jock ·
Riverside South-Findlay Creek · Kanata South · Barrhaven East.

**Source C — Ottawa Public Library branch list**,
`https://about.biblioottawalibrary.ca/en/library` (HTTP 200, 18,358 bytes) — the OPL names
branches after the community they sit in: Alta Vista · Beaverbrook · Blackburn Hamlet ·
Carlingwood · Carp · Centennial (Bells Corners) · Constance Bay · Cumberland · Elmvale Acres ·
Emerald Plaza · Fitzroy Harbour · Greely · Greenboro · Hazeldean · Manotick · Metcalfe ·
Munster · Nepean Centrepointe · North Gloucester · North Gower · Orléans · Osgoode ·
Richmond · Rideau · Rockcliffe Park · Rosemount · Ruth E. Dickinson (Barrhaven) ·
St-Laurent · Stittsville · Sunnyside · Vanier · Vernon.

**Source D — the City's own snow-clearing zone descriptions** (see delivery structure above)
add: Glebe · Old Ottawa East · Old Ottawa South · Carleton Heights · Heron Park ·
Riverside Park · West Hunt Club · Bells Corners · Barrhaven · Kanata · West Carleton ·
Goulbourn · the Avenues.

**Proposed `everyday_names` set (union of A–D, all sourced):**

Kanata · Nepean · Orléans · Barrhaven · Stittsville · Gloucester · Cumberland · Vanier ·
Rockcliffe Park · Goulbourn · Rideau · West Carleton · Osgoode · Manotick · Greely ·
Metcalfe · Richmond · Carp · Dunrobin · Constance Bay · North Gower · Munster · Navan ·
Sarsfield · Vars · Vernon · Kars · Kenmore · Kinburn · Galetta · Fitzroy Harbour · Ashton ·
Burritt's Rapids · Carlsbad Springs · Marionville · Notre-Dame-des-Champs · Fallowfield ·
Riverside South · Findlay Creek · Blackburn Hamlet · Beacon Hill · Cyrville · Alta Vista ·
Elmvale Acres · Greenboro · Carlingwood · Bells Corners · Hazeldean · Beaverbrook ·
Kitchissippi · Hintonburg (Rosemount) · Westboro · Somerset · The Glebe · Old Ottawa East ·
Old Ottawa South · Sandy Hill · Carleton Heights · Heron Park · Riverside Park ·
Knoxdale · Merivale · Innes · March · Jock · Centrepointe · St-Laurent · Sunnyside ·
Marlborough

⚠ Two caveats I am flagging rather than hiding:
- **Westboro** and **Sandy Hill** are in my proposed set on the strength of the OPL "Rideau"
  branch address (377 Rideau St, Sandy Hill) and general Kitchissippi-ward usage, but I did
  **not** find either name printed as a community name in a City document I loaded. Treat
  these two as the weakest members of the set. Everything else traces to A, B, C or D.
- **"Ottawa-Carleton"** should probably be carried as an alias too — it is still how people
  and older documents name the area (March of Dimes' own Passport page says it serves "the
  communities of Ottawa-Carleton…"), but it names the dissolved RMOC, not a neighbourhood.
- Names that are ordinary words and will need the downstream cue gate: **Richmond, Osgoode,
  Vernon, Vars, Kars, Capital, River, Bay, College, Somerset, Innes, March, Jock**.
  Per the brief these are kept, not dropped.

## The Passport agency

**March of Dimes Canada — Eastern Region Passport Office.**

- Address: **117 Centrepointe Drive, Suite 250, Ottawa, ON K2G 5X3**
- Telephone: **613-596-3463** · Toll-free: **1-877-695-7999**
- URL: https://www.marchofdimes.ca/en-ca/programs/ddlsp/passport
- Catchment, quoted verbatim: "In Eastern Ontario the Passport Program is administered by
  March of Dimes Canada, serving the communities of **Ottawa-Carleton,
  Stormont-Dundas-Glengarry, Prescott-Russell, and Renfrew County.**"

**⚠ This is a NEW agency for our data — it is not one of the four we already carry, and it is
not the DSO.** The routing is two-hop and a caregiver will hit the wrong door if we collapse
it: they must apply through **DSO Eastern Region (1-855-376-3737)** first; "Once the
application/assessment process is complete, **the DSO will transfer your application for
Passport funding to March of Dimes Canada** where it is reviewed and the applicant is placed
on a wait list." March of Dimes cannot take the application directly; the DSO cannot answer
allocation questions. Note also the trap that March of Dimes is nationally better known for
its *own* disability programs — a caregiver told "call March of Dimes" without "Eastern
Region Passport Office" will land in the wrong queue.

Corroboration on the model: Service Coordination Support's own Passport FAQ
(`scsonline.ca/en/passport/`, HTTP 200) states "There are **eleven Passport agencies** across
the province who provide funding and directly administer and deliver the Passport program"
and that "Local Passport agencies will contact people who are eligible to receive a Passport
approval."

---

## Sources

Every URL loaded, with what it returned. All read 2026-08-21.

**First-party / authoritative**
| URL | result |
|---|---|
| `https://hccss-prod-func.azurewebsites.net/api/FindMyRegion?postalCode=<6-char>` | Ontario Health atHome's own router (the Champlain page's JS calls this exact endpoint). 41× `{"name":"Champlain",...}`; 404 zero-body on FSA-only and on unknown codes |
| `https://ontariohealthathome.ca/region/champlain/` | 200, 24,111 b via r.jina.ai. Office list (Ottawa 4200 Labelle St K1J 1J8; Bells Corners 301 Moodie Dr K2H 9C4; Cornwall; Hawkesbury; Pembroke; Renfrew). Intake numbers. Direct curl without `-L` gives a **301 with a 0-byte body** — the trap-5 shape |
| `https://www.ontario.ca/laws/regulation/110367` (O. Reg. 367/11, Housing Services Act) | e-Laws is a JS SPA — **curl and r.jina.ai both return a 200 carrying only chrome**; rendered in Chrome. Schedule 2 item 24: `City of Ottawa \| City of Ottawa` |
| `https://documents.ottawa.ca/sites/default/files/Civic%20Records_EN.pdf` | 200 via r.jina.ai, 3,409 b text. The 11 former municipalities + RMOC, verbatim |
| `https://ottawa.ca/en/arts-heritage-and-events/city-ottawa-archives/about-archives/mandate` | 200, 4,223 b. "the archival records of the 12 former municipalities preceding amalgamation in 2001" |
| `https://documents.ottawa.ca/sites/default/files/documents/zoning_bylaw_part13_en.pdf` | 200, 85,974 b. Village names verbatim at line 1288 |
| `https://ottawa.ca/en/city-hall/council-committees-and-boards/how-city-government-works/city-wards` | 200, 6,040 b. All 24 ward names |
| `https://ottawa.ca/en/city-hall/elections/ward-maps-and-school-board-zones/school-board-zones` | 200, 7,875 b. All four school boards + trustee-zone→ward mapping |
| `https://ottawa.ca/en/city-hall/elections/ward-maps-and-school-board-zones` | 200, 6,624 b — **ward boundaries only, no boards.** The child page above is the one that carries them |
| `https://ottawa.ca/en/living-ottawa/laws-licences-and-permits/laws/laws-z/bilingualism-law-no-2001-170` | 200, 6,431 b. By-law text incl. the FLSA s.14 recital |
| `https://ottawa.ca/en/city-hall/creating-equal-inclusive-and-diverse-city/french-language-services/about-us` | 200, 2,646 b. FLS branch, 613-580-2424 x21000, dsf-flsd@ottawa.ca |
| `https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/other-supports-and-community-resources/get-help-clearing-snow` | 200, 4,019 b. The nine snow agencies + FSA zones + the francophone city-wide agency |
| `https://ottawa.ca/en/recreation-and-parks/register-courses-and-camps/registration-terms-and-cancellations/financial-support-ottawa-hand-hand` | 200, 2,990 b. $185/person/yr; OW/ODSP/ACSD evidence accepted; LICO means test; approval only at a rec/culture facility |
| `https://ottawa.ca/en/living-ottawa/taxes/property-taxes/tax-adjustments-rebates-and-deferrals/full-property-tax-deferral-program` | 200, 7,050 b. 55+ on a pension **or** a person living with a disability receiving disability benefits; household gross ≤ **$59,397.64 (2026)**, CPI-indexed; owned ≥1 yr; principal residence; renew by Sept 30; 5%/yr interest; non-refundable application + renewal fees |
| `https://ottawa.ca/en/client-services` | 200, 7,980 b. Six Client Service Centres (Laurier, Nepean, Orléans daily; Metcalfe Tue, West Carleton Wed, North Gower Thu) |
| `ottawa.ca/en/recreation-and-parks/facilities/place-listing/{north-gower,kanata,metcalfe,nepean,laurier,orleans}-client-service-centre` etc. | 200 each. Postal codes for the router probes |
| `https://about.biblioottawalibrary.ca/en/library` | 200, 18,358 b. 33 branch addresses + postal codes |
| `https://www.octranspo.com/en/fares/` (Chrome) | 200. Full fare table incl. EquiPass/Community/Access prices |
| `https://www.octranspo.com/en/fares/reduced-fares/{,community-pass,equipass,access-pass}` (curl + browser UA) | 200 each. Eligibility and the two explicit wrong-door warnings |
| `https://www.octranspo.com/en/sitemap-en.xml` | 200, 18,004 b. Used to find the fare pages after the guessed URLs 404'd |
| `https://www.dsontario.ca/find-your-area-dso` | 200, 6,570 b. DSO Eastern Region area list |
| `https://www.dsontario.ca/agencies/dso-eastern` | 200, 13,126 b. Office address, phones, "administered by … (SCS)" |
| `https://scsonline.ca/en/passport/` | 200, 4,667 b. "eleven Passport agencies across the province" |
| `https://scsonline.ca/wp-json/wp/v2/pages` | 200, JSON. Page inventory incl. the "French Language Services – Complaint Form" page |
| `https://www.marchofdimes.ca/en-ca/programs/ddlsp/passport` | 200, 4,174 b. Eastern Region Passport Office address/phones/catchment + the DSO→MoDC transfer |
| `https://www.champlainhealthline.ca/displayService.aspx?id=211262` | 200, 2,489 b. CHEO CTC West Ottawa site, Kanata, Access Team numbers |
| `https://www.cheo.on.ca/en/about-us/integrated-treatment-centre.aspx` | 200, 5,322 b. ITC on the 401 Smyth Rd campus |
| `https://www.cheo.on.ca/en/news/cheo-ontario-government-break-ground-on-new-integrated-treatment-centre.aspx` | 200, 5,197 b. Groundbreaking 2025-04-24 |

**Blocked, dead, or misleading — recorded because a later agent will hit them too**
| URL | what actually happened |
|---|---|
| `hccss-prod-func…?postalCode=K1S` (bare FSA) | **HTTP/2 404, content-length 0.** Reads as a dead endpoint; is a malformed request |
| `https://ottawa.ca/sitemap.xml` (direct curl) | 200 carrying an **Incapsula bot-block stub**, 212 bytes, `<META NAME="robots" CONTENT="noindex,nofollow">` + an `_Incapsula_Resource` script. A fifth measured variant of the blocked-200. **r.jina.ai gets through ottawa.ca fine** — use it for every ottawa.ca URL |
| `https://www.ontario.ca/laws/statute/99c14` (City of Ottawa Act, 1999) | e-Laws SPA. curl/jina/Chrome all render "Oops. Something went wrong!" — the Act is not on current e-Laws. Went to the City Archives instead |
| `https://www.canlii.org/…/so-1999-c-14-sch-e…` | **403** to curl, 403 to WebFetch, and in Chrome the page loaded but yielded no extractable text. Not used |
| `https://www.octranspo.com/**` | **403 to both curl-without-UA and r.jina.ai.** Works with a browser User-Agent, and works in Chrome |
| `https://ottawa.bibliocommons.com/v2/locations` | 503 via r.jina.ai |
| `https://www.scsottawa.on.ca/services/passport/` | `ERR_CONNECTION_REFUSED` — the old SCS domain is dead; scsonline.ca is live |
| `https://www.cteo.ca/about.html` | 422 via r.jina.ai; TLS failure (exit 000) on direct curl. **Not treated as a verified absence** — the OCTC→CHEO fact is sourced from CHEO/Healthline instead |
| `https://www.ontario.ca/page/service-manager-and-indigenous-program-administrator-contact-information` | 404 |
| `https://www.ontario.ca/page/passport-program` | 200 but 7,608 b of pure navigation chrome, zero Passport content — the trap-5 "proxy 200 carrying only chrome" variant, measured again |
| several guessed `ottawa.ca` and `cheo.on.ca` paths | 404 with a real 404 page. ottawa.ca's 404 is honest and identifiable ("Sorry, the page you are looking for cannot be found") |

## What I could not settle

1. **Whether the OC Transpo Customer Service Centre closure banner is current.** The reduced-
   fares page carries "For the health and safety of our customers and staff, Customer Service
   Centres are closed until further notice starting April 8" with no year. Discounted monthly
   passes must normally be set at a Customer Service Centre or by phone. If that banner is
   live, the in-person channel for Community/EquiPass/Access is shut and phone is the only
   route; if it is a stale pandemic artefact, it will mislead a caregiver. **Phase B should
   phone OC Transpo and settle it.** I did not, because it is a program-depth question.
2. **The exact FLSA designation instrument for Ottawa.** I established the *legal shape*
   correctly and from a first-party source — By-law 2001-170's own recital says "Section 14
   of the French Language Services Act permits the Council of a municipality **in a designated
   area** to pass a by-law providing that the administration of the municipality shall be
   conducted in both English and French" — which means Ottawa is in an FLSA designated area
   and the *municipal* French-service right flows from the City by-law, not from the FLSA
   directly. What I did **not** load is the FLSA Schedule itself (`ontario.ca/laws/statute/90f32`)
   naming the designated area, because e-Laws kept failing me. The practical consequence for
   us: **provincial** offices in Ottawa (ODSP, DSO, ServiceOntario) owe French service by
   statute; the **City** owes it by its own by-law. Both are true, but they are different
   instruments and I would not want a downstream answer to conflate them.
3. **Two everyday_names (Westboro, Sandy Hill) are the weakest in the set** — inferred from a
   branch address and ward usage rather than printed as community names in a City document I
   loaded. Every other name traces to a City by-law, ward list, library branch list or the
   City's own snow-zone descriptions. **No alias set is unsourced.**
4. **Whether `everyday_names` should carry "Ottawa-Carleton".** It is the dissolved RMOC, not
   a neighbourhood, but it is live in current usage — March of Dimes' Passport page still
   defines its catchment as "the communities of Ottawa-Carleton…". I lean yes; flagging it
   rather than deciding it unilaterally.
5. **Recreation fee assistance beyond Hand in Hand.** There are hints of a separate
   "Inclusive Recreation / financial options" track and a "My Rec Pass" initiative on
   engage.ottawa.ca. I did not chase either — Phase B territory, but worth knowing they exist
   so Hand in Hand is not assumed to be the only door.

## Tool calls + sub-agents

- **Sub-agents: ZERO.** I spawned none. Everything above is first-hand.
- **Approximate tool calls: ~72** — ~50 Bash (each running 1–42 curls; ~110 individual HTTP
  requests, of which 85 were router probes), 6 WebSearch, 2 WebFetch, 8 Chrome MCP, 1
  ToolSearch pair, 6 file writes.
- **I did NOT run out of WebSearch.** 6 of ~200 used. Direct URL probing, `wp-json`, and the
  two sitemaps (`octranspo.com/en/sitemap-en.xml` worked; `ottawa.ca/sitemap.xml` was
  Incapsula-blocked) carried nearly all of it, exactly as the brief advises.
