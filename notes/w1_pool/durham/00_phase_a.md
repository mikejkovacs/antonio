# Durham — Phase A geography

Area: **Durham** (slug `durham`) · CMSM service area · population 696,867 · 8 lower-tier
municipalities. Compiled 2026-08-21.

## Method note that changes trap 1 (measured this session)

The Ontario Health atHome router `hccss-prod-func.azurewebsites.net/api/FindMyRegion`
**requires a full six-character postal code.** A bare FSA returns `HTTP/2 404` with
`content-length: 0` — a zero-byte body that reads exactly like a dead endpoint (trap 5's
fourth variant, arriving on the trap-1 tool).

**Second, larger correction: the router is SUFFIX-SENSITIVE, not FSA-level.** Measured on
Durham's rural FSAs — inside a single FSA the answer changes with the last three characters:

```
L0K1A0 => Central East              L0K1B0 => North Simcoe Muskoka
L0K1W0 => Central East              L0K1E0 => North Simcoe Muskoka
L0K2B0 => Central East              L0K1G0 => North Simcoe Muskoka
L0C1A0 => Central East              L0C1H0 => Central
L0E1T0 => Central East              L0E1E0 => Central
```

So "run one FSA per municipality" is not enough for any rural L0* FSA: one arbitrary suffix
inside L0K would have put Beaverton in North Simcoe Muskoka. Use a REAL postal code taken
from a page you loaded.

---

## Delivery structure

Durham is a **two-tier region**: the Regional Municipality of Durham (upper tier) plus eight
lower-tier municipalities — Ajax (Town), Brock (Township), Clarington (Municipality),
Oshawa (City), Pickering (City), Scugog (Township), Uxbridge (Township), Whitby (Town).

**Trap 2 INVERTS here, and it inverts harder than expected.** The Peel/Halton default is
"region does social, city does transit and rec." In Durham the Region does social AND ALL OF
TRANSIT — conventional, specialized, and the income-based fare subsidy — leaving the eight
municipalities only recreation, local roads/snow and their own tax-relief administration.
**None of the eight runs a transit system.** DRT's own words: "We are one of Ontario's largest
regional transit systems, serving eight unique area municipalities: **Ajax, Brock, Clarington,
Oshawa, Pickering, Scugog, Uxbridge, and Whitby**… Durham Region Transit operates an innovative
suite of services, including scheduled, On Demand and Specialized."
(https://www.durhamregiontransit.com/about-us/about-drt/) The former municipal systems
(Ajax–Pickering, Oshawa, Whitby, Clarington) no longer exist as separate operators — I did not
find a first-party page stating the merger year, so **do not assert a date**.

| service | who actually delivers it | varies by municipality? |
|---|---|---|
| Conventional transit | **Durham Region Transit (DRT)** — the Region, all 8 | no |
| Specialized / para transit | **DRT Specialized Services** — the Region, all 8 | no |
| Income-based fare subsidy | **DRT Transit Assistance Program (TAP)** — the Region | no |
| Recreation fee assistance | the **area municipality**, program by program | ⚠ YES — see per-municipality |
| Property-tax relief (low-income seniors / disabled) | **Region** runs a deferral (currently dormant); the **area municipality** runs the grant and takes the application | ⚠ YES — four different amounts, four deadlines, three with none |
| Snow clearing | Region = Regional Roads (+ transit shelters/stops) · municipality = all remaining public roads · MTO = the 400-series and numbered provincial highways (7, 7A, 12, 48) | ⚠ the *assistance* programmes vary sharply |

### Transit, in detail (all first-party, loaded 2026-08-21)

- **Durham Region Transit**, 110 Westney Road South, Ajax L1S 2C8 (just south of Ajax GO).
  311 inside the Region, 1-866-247-0055, TTY 1-866-247-0055. Call centre Mon–Fri 07:00–18:00,
  Sat/Sun 08:00–16:30.
- **DRT Specialized Services** — region-wide. Eligibility is the AODA Integrated Accessibility
  Standard's three categories (Unconditional · Temporary · Conditional). The page states
  eligibility is **NOT** based on "a particular disability", "income level", "age", "lack of
  public transit in an applicant's area", or "solely the recommendation of a health care
  provider." ⚠ **That "lack of public transit in an applicant's area" exclusion matters in
  rural Brock/Scugog/Uxbridge** — living somewhere with no bus is explicitly not a
  qualification. Source: `/routes-and-schedules/on-demand-and-specialized-services/eligibility/`
- **Family of Services / integrated trips**: a Specialized vehicle takes a Conditional-eligible
  customer to a transfer stop, they ride a scheduled bus (e.g. PULSE 900 Highway 2), then a
  Specialized vehicle completes the trip. Triggered when the destination is **more than seven
  kilometres** from origin. Source: `/routes-and-schedules/specialized-services/`
- **DRT On Demand** covers the low-density and rural areas instead of fixed routes. DRT's own
  2021 committee release records "**The Municipality of Clarington recorded 33 per cent of all
  On Demand ridership in the month of January**" — On Demand is not a rural footnote in Durham,
  it is how a third of that service is used.
- **Support Person Card** — "While correct fare is to be paid by the customer, the support
  person travels for free when a Support Person Card is presented upon boarding." Valid three
  years. **Reciprocal with TTC and YRT** ("Your DRT Support Person Card is accepted by the TTC
  and YRT... If you have a TTC or YRT Support Person Card, these are accepted by DRT") and more
  broadly across GTHA agencies. Source: `/fares-passes/support-person-card/`
- **Transit Assistance Program (TAP)** — the income-based fare subsidy, run by DRT, not by any
  town. For people receiving **ODSP or Ontario Works**; "All family members listed on an ODSP or
  OW statement can qualify." Two options: pay-as-you-go (pay your first 14 trips each month, up
  to **$53.76**, then free for the rest of the month) or a **$53.76** monthly pass. Valid in
  six-month periods on a PRESTO card. Apply in person with your monthly social assistance
  statement at one of only **four** counters — Oshawa Centre Guest Services (419 King St W,
  Oshawa) · Durham Region Headquarters (605 Rossland Rd E, Whitby) · DRT Customer Service
  Centre (110 Westney Rd S, Ajax) · **Scugog Municipal Office (181 Perry St, Port Perry)**.
  ⚠ Note what that list means for the north: the only counter north of Whitby is in Port Perry.
  A Beaverton or Uxbridge family has no local TAP counter. OW/ODSP recipients can instead ask
  their caseworker for a PRESTO card pre-loaded with the TAP concession.
  Source: `/fares-passes/fares/`
- **Hidden Disabilities Sunflower** — DRT records partnering with the programme "to make
  travelling on DRT more accessible for individuals with **non-visible disabilities**", and a
  DRT release notes MiWay and DRT were recognised together for this. Worth carrying: a Durham
  rider with a non-visible disability has a recognised on-vehicle signal.
  Source: https://www.durhamregiontransit.com/about-us/about-drt/
- Scale, for context (DRT's own 2025 figures): 200 buses over 36 routes, 900,000–1.2 million
  customers a month on scheduled service plus 25,000–30,000 on On Demand; ~615,000 hours of
  fixed-route and ~200,000 hours of On Demand **including Specialized Transit**.
- Other fare facts worth carrying: **children 12 and under ride free**; seniors 65+ $2.53 PRESTO
  single / $55.30 monthly; adult $3.84 / $138.24 (rates effective 1 July 2026). GO co-fare is
  free-on-DRT when connecting. One Fare with GO/TTC/Brampton/MiWay/YRT. ⚠ TAP works with One
  Fare **only when the trip starts on DRT**.

### Home care (`oh_athome_region`) — the answer, and the router bug behind it

**ANSWER: all eight Durham municipalities are Ontario Health atHome — CENTRAL EAST.**
The Durham office is **920 Champlain Court, Whitby, ON L1N 6K9**. Information and Referral
1-833-515-1234 · toll-free 1-800-263-3877 · fax 1-855-352-2555 · TTY 711. Complaints:
CE.patientrelations@ontariohealthathome.ca / 1-800-263-3877 ext. 2273.
Other Central East offices: Scarborough, Port Hope, Lindsay, Campbellford, Peterborough,
Haliburton. Source: https://ontariohealthathome.ca/region/central-east (HTTP 200, real body).

⚠ **BUT THE OFFICIAL POSTAL-CODE ROUTER MIS-ROUTES TWO OF BROCK'S THREE TOWNS.** Measured on
real postal codes taken from the Township of Brock's own fire-station page:

| postal code | address it belongs to (source) | router returned |
|---|---|---|
| L0K 1A0 | Beaverton Fire Station, 360 Bay St., Beaverton | `Central East` ✅ |
| L0E 1E0 | Cannington Fire Station, 30 Laidlaw St. S., Cannington (also the Township office, 1 Cameron St E) | **`Central`** ❌ |
| L0C 1H0 | Sunderland Fire Station, 217 River St., Sunderland | **`Central`** ❌ |

Source for all three addresses:
`https://www.townshipofbrock.ca/resident-services/emergency-services/fire-services/fire-stations-and-apparatus/`

**This is a router data error, not a real boundary.** Three independent first-party checks say
Central East:
1. **Central East Healthline** — the Healthline the Central East region page itself links to
   ("Visit Central East Healthline") — lists its own sub-regions as: Scarborough North ·
   Scarborough South · **Durham West** · **Durham North East** · Northumberland County ·
   Peterborough City and County · Haliburton County and City of Kawartha Lakes.
   "Durham North East" IS Brock/Scugog/Uxbridge/Clarington.
   (`https://www.centraleasthealthline.ca/`)
2. **Central Healthline's** own sub-region list contains NO Durham at all: North York ·
   Etobicoke · York–Toronto · York Region · South Simcoe. (`https://www.centralhealthline.ca/`)
3. Central's offices are Markham, Newmarket and North York — **there is no Ontario Health
   atHome office in or near Durham on the Central side.** A Cannington family following the
   router is sent to Newmarket rather than to the Whitby branch that actually serves them.
4. Within the SAME FSA, a Durham address on the Uxbridge side comes back correctly:
   Zephyr Public Library, 13000 Durham Road 39, Zephyr, ON **L0E 1T0** → `Central East`
   (`https://uxlib.com/hours-and-locations/`). So L0E is not wholesale mis-assigned — the
   Cannington record specifically is wrong.

**Downstream instruction: carry Central East for all eight, and carry the caveat that the
official lookup contradicts itself for Cannington and Sunderland.** A Brock family who checks
the website will be told "Central" and should be told to call 1-833-515-1234 anyway — the
central line routes correctly.

Every router response recorded this session (real, sourced codes only):

```
L1S2H9 Ajax Town Hall, 65 Harwood Ave S           => {"name":"Central East",...}
L1S2H5 Ajax OW office, 140 Commercial Ave         => {"name":"Central East",...}
L1S2C8 DRT Customer Service, 110 Westney Rd S     => {"name":"Central East",...}
L0K1A0 Beaverton Fire Station, 360 Bay St         => {"name":"Central East",...}
L0E1E0 Cannington Fire Station, 30 Laidlaw St S   => {"name":"Central",...}       ⚠ WRONG
L0C1H0 Sunderland Fire Station, 217 River St      => {"name":"Central",...}       ⚠ WRONG
L1C3A6 Clarington MAC, 40 Temperance St, Bowmanville => {"name":"Central East",...}
L1H3Z7 Oshawa City Hall, 50 Centre St S           => {"name":"Central East",...}
L1J2B4 Oshawa OW office, 200 John St W            => {"name":"Central East",...}
L1V6K7 Pickering City Hall, One The Esplanade     => {"name":"Central East",...}
L9L1A7 Scugog Township, 181 Perry St, Port Perry  => {"name":"Central East",...}
L9P1T1 Uxbridge Township, 51 Toronto St S         => {"name":"Central East",...}
L9P1P7 Uxbridge Public Library, 9 Toronto St S    => {"name":"Central East",...}
L9P1H6 Uxbridge OW office, 2 Campbell Dr          => {"name":"Central East",...}
L0E1T0 Zephyr Public Library, 13000 Durham Rd 39  => {"name":"Central East",...}
L1N2M8 Whitby Town Hall, 575 Rossland Rd E        => {"name":"Central East",...}
L1N6A3 Whitby / Durham Region HQ, 605 Rossland Rd E => {"name":"Central East",...}
L1N6K9 OH atHome Whitby branch, 920 Champlain Ct  => {"name":"Central East",...}
```
(All returned `"map":""` and `"site":"https://ontariohealthathome.ca/region/<slug>"`.)
⚠ `L1T0R3` (Grandview Kids HQ, 1461 Harwood Ave N, Ajax) returns **404** — a real, in-use
postal code the router does not know. A 404 from this router is not "no region"; it is
"not in my table".

### The CMSM, the DSO and the CTC

- **`cmsm` = Regional Municipality of Durham** for all eight. Durham Region delivers Ontario
  Works, the child-care fee subsidy and social housing region-wide. HQ 605 Rossland Road East,
  Whitby, ON L1N 6A3.
  - Ontario Works: 905-666-6239 · toll-free 1-888-721-0622 · Bell Relay 905-660-6223 ·
    interpreter line 1-800-523-1786. Provincial intake 1-888-999-1142.
    ⚠ **Only four OW offices for eight municipalities**: Ajax (140 Commercial Ave, L1S 2H5) ·
    Oshawa (200 John St W Unit C1A, L1J 2B4) · Whitby (605 Rossland Rd E, L1N 6A3) ·
    **Uxbridge (2 Campbell Dr Unit 301/305, L9P 1H6 — open MONDAY 8:30–4 and THURSDAY
    8:30–4:30 ONLY)**. Nothing in Brock, Scugog, Clarington or Pickering.
    Source: https://www.durham.ca/living-here/ontario-works-social-assistance/
  - Social housing waitlist: **Durham Access to Social Housing (DASH)**; the regional housing
    corporation is branded **Housing Durham** (Durham Regional Local Housing Corporation).
  - Child care fee subsidy: "Child care fee help (subsidy)", Region of Durham.
  - Adult Protective Service Workers sit inside **Family Services Durham** (the Region's own
    Adult Protective Services programme, no fee, entered via DSO — apply on 1-855-277-2121).
    Source: https://www.durham.ca/living-here/counselling/adults-with-developmental-disabilities-services/
- **`dso_region` = Developmental Services Ontario Central East Region (DSO Central East /
  DSO CER)**, operated by Your Support Services Network (YSSN). Covers Durham, Haliburton,
  Kawartha Lakes, Northumberland, Peterborough, Port Severn, Simcoe and York.
  1-855-277-2121 / 905-953-0796 · dsocentraleast@yssn.ca.
  Source: https://www.dsontario.ca/find-your-area-dso/ (HTTP 200; Durham listed under
  "DSO Central East Region"). Already carried in Layer 1 as `loc_dso_central_east`.
- **`ctc_name` = Grandview Kids** (Grandview Children's Centre) — the Children's Treatment
  Centre for all of Durham Region. **Six sites, and the geography of them matters:**
  - Ajax — Headquarters, "Grandview Kids – The Jerry Coughlan Building", 1461 Harwood Ave N,
    Ajax, ON L1T 0R3 · 905-728-1673
  - Grandview School, 1461 Harwood Ave N, Building B, Ajax · 905-576-8403
  - Bowmanville Health Centre, 222 King Street East Suite 201, Bowmanville (Clarington)
  - Oshawa — Dwyer, 590 Rossland Rd W, Oshawa (shares a driveway with Msgr. Paul Dwyer
    Catholic High School; **you cannot enter from the school's Stevenson Rd entrance**)
  - Port Perry, at S.A. Cawker Public School, 16200 Old Simcoe Road, Port Perry (Scugog)
  - Whitby — Abilities Centre, 1 Jim Flaherty Street, Whitby
  ⚠ **No Grandview site in Brock, Uxbridge or Pickering.** North-Durham families go to Port
  Perry; Pickering families go to Ajax.
  Source: https://grandviewkids.ca/contact/

### School boards — identical for all eight municipalities

| stream | board | evidence |
|---|---|---|
| English public | **Durham District School Board (DDSB)** — 400 Taunton Road East, Whitby, ON L1R 2K6 | ddsb.ca; Brock Township's own schools page: "The Township of Brock is part of the Durham District School Board (DDSB) and the Durham Catholic District School Board (DCSB)" |
| English Catholic | **Durham Catholic District School Board (DCDSB)** — 650 Rossland Road West, Oshawa, ON L1J 7C4 | dcdsb.ca; same Brock page |
| French public | **Conseil scolaire Viamonde** | Brock's page lists the "French Language School Board (Durham)" trustee with an **@csviamonde.ca** email. Viamonde's own description: "le seul conseil scolaire laïque de langue française du Centre-Sud-Ouest ontarien… un territoire qui va de Windsor, à l'ouest, jusqu'aux frontières de Trenton, à l'est" — Durham sits inside. Durham school: **École élémentaire / secondaire Ronald-Marion, 2235 chemin Brock, Pickering, ON L1X 0K2**. |
| French Catholic | **Conseil scolaire catholique MonAvenir (Csc MonAvenir)** | Brock's page lists a "French Language Catholic School Board (Durham)" trustee. MonAvenir's own school directory lists **École élémentaire catholique Corpus-Christi (Oshawa)**, **École élémentaire catholique Jean-Paul II (Whitby)** and **École secondaire catholique Saint-Charles-Garnier (Whitby)**; a MonAvenir release records it "acquiert des terrains pour de nouvelles écoles à **Brooklin et Bowmanville**". |

⚠ **Francophone reality check for north Durham.** The four boards are the same on paper for all
eight, but the nearest French-language school for a Brock, Scugog or Uxbridge family is in
Pickering/Whitby/Oshawa — an hour or more each way. Say the board; do not imply a local school.

Brock's own school list (useful as an everyday-name corroborator too): DDSB — Beaver River
Public School, McCaskill's Mills Public School, Sunderland Public School; DCDSB — Holy Family
Catholic School; secondary — Brock High School ("the only high school in the Township of
Brock"). DDSB trustee ward is **Brock–Uxbridge**; DCDSB trustee ward is **Brock–Uxbridge–
Scugog**. Source: https://www.townshipofbrock.ca/resident-services/schools/

---

## The recreation / property-tax / snow layer — it diverges town by town

E0c's measured warning held: this layer is NOT region-wide, and Durham's eight diverge more
than Halton's four did. Two region-wide scaffolds sit under everything:

- **AAARD — Advancing Access to Affordable Recreation in Durham**, a committee of all eight
  municipalities plus the Region (Social Services + Health), Jumpstart, Grandview, Abilities
  Centre, Boys & Girls Club, both English school boards and Their Opportunity.
- The **Durham Region Recreation Program Card** (Ontario Works recipients, via caseworker,
  905-428-7400) and the **Grade 5 Action Pass** (free drop-in swim/skate/gym for every Durham
  grade-5, valid at any participating centre region-wide).
- The Region's own crosswalk page enumerating each municipality's program:
  https://www.durham.ca/health-and-wellness/healthy-living/low-cost-and-subsidized-recreation-programs/

### Recreation fee assistance

| municipality | program | basis |
|---|---|---|
| Ajax | **Recreation Financial Assistance** (34% off, income-tested by NOA) · **FAIR Pass** (free designated swim/skate/gym/pickleball, one week per quarter) · **Durham Region Social Service Assistance Program** (50% off) | 50% stream accepts OW/ODSP proof **incl. a CPP-Disability letter or a T4A showing disability income** |
| Brock | **NONE municipal.** Region states: "Brock: No municipal program currently in place. Other partners' subsidy programs are available." Contact Alicia Bagshaw 705-432-2355 x243. Jumpstart for Brock residents is delivered **by the Township of Scugog**. | — |
| Clarington | **Fee Assistance Program** — **$300 credit** per person (**$200** if within 25% of LICO); full LICO table published | OW, ODSP, LICO, or CUAET resident. Must be approved BEFORE registering; 15 business days. subsidy@clarington.net |
| Oshawa | **Recreation Fee Assistance Program** (income ≤25% above LICO) · **R.A.M.P. — Recreation Access Membership Program** (disability-specific) · 55+ 35% off | R.A.M.P. = free annual Level 1 Swim/Skate/Walk membership + 35% off fitness; automatic on ODSP, CPP-D, CNIB card, **Access 2 Entertainment Card** or Disability Travel Card. **Family R.A.M.P.** extends to spouse and children ≤17. Policy SRV-14-01 "Access to Recreation Policy" |
| Pickering | **Financial Assistance** under its Access to Recreation Policy | OW/ODSP recipients bring details to the Registration Desk; otherwise NOA + financial need. ⚠ **Rate/amount not published anywhere.** 905-420-4621 |
| Scugog | **No township-run income-tested subsidy** — brokered partner access only (Their Opportunity ≤$45,000 household; Jumpstart — Scugog is the delivery partner **for both Scugog and Brock**; OW Recreation Cards; Grade 5 Action Pass; Inclusion Services) | — |
| Uxbridge | **Discretionary, unpublished.** Region: "Funding for Township of Uxbridge recreational programs is available upon request. Eligibility is based on financial need." (Amanda Ferraro 905-852-9181 x400). Uxbridge's own page shows only Grade 5 Action Pass + Jumpstart. | ⚠ functionally invisible to a resident browsing uxbridge.ca |
| Whitby | **Access Program** (policy MS-410) — **two tiers, 100% or 50% coverage**, full published table | within 25% of LICO. Caps: ages 0–14 one program/membership per session to $125 (fall/winter/spring) or $225 (summer); 14+ to $150. **55+ approved applicants get the 55+ Recreation Services Membership included.** Proof = NOA or an OW/ODSP statement. subsidy@whitby.ca |

**Support person / attendant free admission — only two of eight publish a policy.**
- **Clarington — explicit.** Accepts Access 2 (Easter Seals): "Access 2 card holders can have a
  support person attend these activities with them, free of charge," at all municipal
  recreation facilities and community buildings — and, critically, "**People with disabilities
  who do not have an Access 2 card can still bring a support person with them, free of
  charge**, however, those who have it will not have to disclose any additional information."
  Separately an **Inclusion Membership Discount**: adults 18+ with a permanent or temporary
  disability pay the senior rate (currently 50% off adult); youth 13–17 and seniors 55+ with a
  disability get 20% off; permanent disability = no re-application.
- **Oshawa — via R.A.M.P.** "If you are a caregiver accompanying a participant for supportive
  purposes, you may do so at no extra cost. Caregivers who wish to take part fully… are
  required to pay applicable program or admission fees." Also accepts the Access 2 card as
  proof of disability.
- **Ajax, Whitby, Pickering, Scugog, Uxbridge, Brock — nothing published either way.** Ajax,
  Whitby, Oshawa, Scugog and Clarington all run *Inclusion Services* (1:1 support inside a
  registered program, external support worker permitted with vulnerable-sector checks) — that
  is staffing support, NOT free admission for an attendant. ⚠ This is an **unpublished-policy
  gap, not a verified absence**; several may honour Access 2 at the counter.

### Property-tax relief — it is BOTH regional and local, and the amounts are NOT uniform

The Region runs a region-wide **deferral**; each area municipality runs its own **grant/rebate
by-law**. **In every case the resident applies to their own local municipality, not the
Region.** Region of Durham, verbatim: "Durham Region offers several property tax rebate
programs, **administered by local municipalities**. Program eligibility requirements and
rebates are the same in all local area municipalities, but the application processes may be
different for each of them. In addition to the region-wide programs listed below, your local
area municipality may have **additional** property tax rebate programs available."
(https://www.durham.ca/regional-government/property-taxes/)

- **Region-wide deferral**: seniors 65+ receiving federal **GIS**, *or* low-income persons with
  a disability eligible for **ODSP**; defers reassessment-related tax increases **in excess of
  five per cent or $100** on the personal residence. ⚠ Whitby notes the deferral "is currently
  closed and will re-open when the next Province wide re-assessment takes place with MPAC" —
  **presently dormant.**
- **Local grants — four different dollar figures, four different deadlines:**

| municipality | local grant | amount | window |
|---|---|---|---|
| Pickering | Tax Grant for Low Income Seniors (65+) and Low Income Persons with Disabilities | **$620 (2026)**, form FIN 1701 | due **Aug 19**; credited against the late-Sept instalment |
| Oshawa | Low-income seniors / persons with a disability rebate (Municipal Act **s.319**) | **$535** | **Jan 1 – Apr 30**; 1 year prior occupancy |
| Whitby | By-law **#7856-22** (enacted under **s.365**) | **$462.00**, pro-rated if owned <12 months | due **Dec 31** |
| Scugog | Low Income Property Tax Rebate | **$375** | due **Aug 31** |
| Brock | **Low-income SENIORS rebate only — no disability stream published** | not published | **Jan 1 – Sep 30**, online Senior Grant Application |
| Ajax | **none published** | — | — |
| Clarington | **none published** | — | — |
| Uxbridge | **none published** (its Tax Rebates page carries only the 40% registered-charity rebate; "Taxes on residential properties are not eligible") | — | — |

⚠ Two things a reader will trip on. (a) The Region's "rebates are the same in all local area
municipalities" sentence describes the *deferral and charity rebate*, not the local grants —
the published local amounts are $620 / $535 / $462 / $375. (b) The statutory hook is not
uniform either: Whitby's by-law is under **s.365** ("unduly burdensome"), Oshawa's policy cites
**s.319**. A **sickness or extreme poverty** route (Municipal Act s.357(1)(d.1)) exists in at
least Whitby and Oshawa — relevant to a person with a disability who receives neither GIS nor
ODSP.

### Snow clearing

**Who plows** — the same three-way split everywhere: **MTO** does the 400-series and numbered
highways (7, 7A, 12, 48); the **Region of Durham** does all Regional Roads *and* transit
shelters and bus stops (905-579-2471, or myDurham311.ca / 311); the **area municipality** does
all remaining public roads. Canada Post clears super-mailbox areas. ⚠ Some segments in Brock
are maintained by the **City of Kawartha Lakes**.

**Seniors / disability snow-clearing assistance — 5 of 8 have one, and the terms differ hard.**

| municipality | program | cost | what it covers |
|---|---|---|---|
| **Whitby** | Snow and Windrow Clearing | **FREE** — "There is no fee charged for this service." | windrow (≥10 cm) + adjacent public sidewalks (≥5 cm), ~36 h after snowfall. No salt/sand, no ice. 65+ **or** certified in writing by a doctor as physically unable; nobody under 65 in the home able to assist. Apply **Sept 14 – Nov 1** |
| **Clarington** | Snow Clearing Program for Seniors and Persons with Disabilities | **$105.99 incl. HST** (2025-26) | municipal sidewalks (≥7.5 cm, within 24 h) + driveway windrow up to 3 ft of apron (≥15 cm). Urban single-family only. 65+ or doctor-certified disability; no able-bodied person under 65 in the home. **Temporary disability = new certificate each year.** Apply **Sept 8 – Oct 31 IN PERSON at a community centre, not Town Hall** |
| **Pickering** | Seniors and Persons with Disabilities Snow Clearing | **income-scaled**: GAINS recipient **$0.00** · net income <$90,997 **$128.82** · $90,997–$148,065 **$186.45** · $148,065–$199,900 **$240.69** · over $199,900 **not eligible** | Nov 1 – Apr 30. **Capped at 750 applicants**, electronic lottery if oversubscribed. Over 65, or under 65 with proof of permanent physical **or cognitive** disability. **"Priority will be given to residents with proof of permanent disability."** Fee set from line 260 of the tax assessment |
| **Oshawa** | Snow Clearing Assistance Program | fee **not published** | city sidewalks (cleared **and salted**) + driveway windrows ≥20 cm; starts after >2.5 cm. 65+ or disabled with nobody without disabilities under 65 in the household. **Broadest proof list in the region**: Access 2 card, MTO Accessible Parking Permit, CPP-D card, CNIB client card, Disability Travel Card, doctor's note, **or an ODSP receipt**. Applications open **Sept 1**, annual renewal |
| **Ajax** | Snow Removal Program for Qualified Residents | fee-based, **price not published** (905-683-2951) | broader than a windrow programme — two options: "snow removal of driveway, path to front door and windrows" OR "sidewalk and windrow only"; no salting; ~24 h after >5 cm. 65+ with no able-bodied person under 65 at the address, or unable due to physical disability per a doctor's note. Re-apply annually |
| **Brock** | **NONE** | — | Winter Maintenance page: "Who is responsible for clearing residential windrows? **Homeowners are responsible for clearing windrows.**" Overnight parking ban Nov 15 – Apr 15 |
| **Scugog** | **NONE** | — | On assistance it says only: "We encourage you to help a neighbour, friend or family member and assist those who are not able to clear snow and ice." Owners must clear adjacent sidewalks within 24 h |
| **Uxbridge** | **NONE** | — | "If snow is not cleared within 24 hours, the Township will remove it and **you are responsible for the costs**" |

⚠ **The sharpest edge for a caregiver:** Ajax runs an assistance programme but **expressly
refuses windrow clearing as a general service** — "Windrow clearing is the responsibility of
the home/property owner." In Ajax the windrow is cleared only if you are enrolled and paying.
And **the three northern rural townships — Brock, Scugog, Uxbridge — have no snow assistance
at all**, which is exactly the inversion of need: longest driveways, oldest population,
thinnest service.

### One more transit divergence that IS geographic (added after reading the On Demand page)

Even though one body runs everything, **the service level splits urban vs rural inside Durham**:

> "DRT provides **24-hour transit service seven days a week in the urban area**, and service
> from **06:00 to 24:00 on weekdays and 07:00 to 21:00 on weekends in rural areas**."

"On Demand operates throughout the **rural areas** of Durham Region, and at urban bus stops
more than a **10-minute walk** from an operating bus route. On Demand is not available at bus
stops with a bus scheduled to arrive within 30 minutes."

**Specialized Transit is integrated within On Demand** — same vehicles and dispatch. Booking:
On Demand trips up to **3 days** ahead; **Specialized-eligible customers must call a booking
agent** (not the app) and may book up to **4 days** ahead. Pick-up windows are 20 minutes and
the vehicle waits **five minutes**. Recurring-trip subscriptions exist from 10 Dec 2025, capped
at 40% of weekday capacity. Daily booking pause 17:30–18:30 for next-day trips.
Booking agents: 311 in-Region or 1-866-247-0055, weekdays 05:00–24:00, Sat 07:00–24:00,
Sun 07:00–22:00.
Source: https://www.durhamregiontransit.com/routes-and-schedules/on-demand-and-specialized-services/

So the honest per-municipality transit statement is: **the same operator, but Brock, Scugog,
Uxbridge and rural Clarington/Pickering get On Demand within a shorter service day, while
Ajax/Pickering-south/Whitby/Oshawa/Bowmanville get 24-hour scheduled service.**

### North-Durham transit, as the townships themselves describe it

- **Uxbridge**: "Durham Region Transit currently offers **Route 905** in the Township of
  Uxbridge." GO Transit runs bus service **along Toronto Street in Uxbridge and Highway 47 in
  Goodwood — "Passengers must flag the driver to board."** Nearest GO *train* is **Old Elm /
  Lincolnville in Stouffville**, outside Durham. Bus tickets sold at the Shoppers Drug Mart,
  232 Toronto St. S. Source: https://www.uxbridge.ca/living-here/transit
- **Brock**: "Starting May 5, 2025, New **Route 618** operates between **Port Perry and
  Beaverton via Sunderland and Cannington**, replacing On Demand service. Service operates
  Monday to Friday from 06:00 and 19:00 and run about every 90 minutes. On Demand service will
  continue to operate during the hours when Route 618 is not running." Stops listed include
  **Brock High School** and **Lakeview Manor** (the long-term-care home in Beaverton) — worth
  knowing when a caregiver asks how to visit.
  Source: https://www.townshipofbrock.ca/resident-services/transportation-and-transit/
- **Scugog**: `https://www.scugog.ca/home-property-roads/transit/` **404s** on the rebuilt site;
  Scugog's transit content now sits under DRT. Not a verified absence of service — Route 618
  demonstrably serves Port Perry.

**No Durham municipality operates its own transit system, its own para-transit, or its own fare
subsidy.** All three are DRT. That is the trap-2 inversion, stated plainly.

### Child care fee subsidy (Region), for the record

"The Regional Municipality of Durham's Child Care Fee Subsidy Program helps families who live
in the Durham Region pay for licensed child care **and approved full-day recreation
programs**. **There is no waitlist for Child Care Fee Subsidy in the Region of Durham**,
however waitlists for licensed child care are growing." Qualifying activity = working, in
school, **or "have a special or social need (parent or child)"**, or on Ontario Works with a
worker's referral. 905-666-6239 / 1-800-372-1102.
Source: https://www.durham.ca/living-here/child-care-and-early-years/child-care-fee-help-subsidy/

---

## Per-municipality table

**Constant across all eight** (stated once so the blocks below stay readable):
- `service_area` = **Regional Municipality of Durham** · `cmsm` = **Regional Municipality of
  Durham** (605 Rossland Rd E, Whitby, ON L1N 6A3)
- `dso_region` = **Developmental Services Ontario Central East Region (DSO Central East /
  DSO CER)**, operated by YSSN · 1-855-277-2121
- `oh_athome_region` = **Central East** (branch office: 920 Champlain Court, Whitby L1N 6K9)
- `ctc_name` = **Grandview Kids** (Grandview Children's Centre), HQ 1461 Harwood Ave N, Ajax
  L1T 0R3, 905-728-1673
- `school_boards` = **Durham DSB · Durham Catholic DSB · Conseil scolaire Viamonde · Conseil
  scolaire catholique MonAvenir**
- Passport agency = **Canopy Support Services**, Peterborough (not in Durham)
- Transit (conventional · specialized · fare subsidy) = **Durham Region Transit** for all eight

### AJAX — Town, lower tier
- cmsm · dso_region · oh_athome_region · ctc_name · school_boards: as constant above.
- **oh_athome evidence**: `L1S2H9` (Town Hall, 65 Harwood Ave. S. — ajax.ca root, 200) →
  `{"name":"Central East","map":"","site":"https://ontariohealthathome.ca/region/central-east"}`.
  Second code `L1S2H5` (Region of Durham OW office, 140 Commercial Ave) → same. Third,
  `L1S2C8` (DRT Customer Service Centre, 110 Westney Rd S) → same. ⚠ `L1T0R3` (Grandview Kids
  HQ, 1461 Harwood Ave N) **404s** — the router does not know it.
- **Local layer**: recreation = Recreation Financial Assistance (34%) + FAIR Pass + the 50%
  Durham Region Social Service Assistance discount. Property-tax grant: **none published**.
  Snow: fee-based Snow Removal Program for Qualified Residents (price unpublished,
  905-683-2951); **general windrow clearing is refused** — "Windrow clearing is the
  responsibility of the home/property owner."
- Ajax hosts **Grandview Kids' headquarters and Grandview School**, and **DRT's customer
  service counter** — a Durham family's two most important in-person disability counters are
  both in Ajax.
- ALIASES: see the alias section below.
- Confidence: **high** on every sourced column.

### BROCK — Township, lower tier
- **oh_athome evidence — THE SPLIT.** Three sourced codes, from the Township's own fire-station
  page: `L0K1A0` (Beaverton Fire Station, 360 Bay St) → **Central East** ✅ ·
  `L0E1E0` (Cannington Fire Station, 30 Laidlaw St. S. — also the Township office) →
  **Central** ❌ · `L0C1H0` (Sunderland Fire Station, 217 River St) → **Central** ❌.
  **Carry Central East for the whole township** on the Healthline + office-list evidence above,
  and carry the caveat that the official lookup says otherwise for two of the three towns.
- **Local layer**: recreation = **NO municipal programme** ("Brock: No municipal program
  currently in place" — Region of Durham). Jumpstart for Brock residents is administered **by
  the Township of Scugog**. Property tax: low-income **seniors** rebate only (amount not
  published, applications Jan 1 – Sep 30); **no disability stream published**. Snow:
  **no assistance programme** — "Homeowners are responsible for clearing windrows." Some roads
  are maintained by the **City of Kawartha Lakes**.
- Transit: DRT **Route 618** Port Perry ↔ Beaverton via Sunderland and Cannington, Mon–Fri
  06:00–19:00, ~every 90 minutes; On Demand outside those hours.
- Schools: DDSB — Beaver River PS, McCaskill's Mills PS, Sunderland PS; DCDSB — Holy Family
  Catholic School; Brock High School is the only secondary school in the township.
- Confidence: **high**, with the router disagreement explicitly flagged.

### CLARINGTON — Municipality, lower tier
- **oh_athome evidence**: `L1C3A6` (Municipal Administrative Centre, 40 Temperance St,
  Bowmanville — clarington.net, 200) → **Central East**. Rural corroboration: `L0B` codes
  return Central East throughout.
- **Local layer**: recreation = **Fee Assistance Program, $300 credit** ($200 within 25% of
  LICO) — the richest in the region — plus the only **explicit Access 2 / free support-person
  admission policy** in Durham and an **Inclusion Membership Discount** (50% off adult fitness
  for adults 18+ with a disability). Property-tax grant: **none published**. Snow:
  **$105.99 incl. HST**, apply Sept 8 – Oct 31 **in person at a community centre**.
- Grandview Kids has a Clarington site: **Bowmanville Health Centre, 222 King Street East,
  Suite 201**.
- ⚠ Clarington recorded **33% of all DRT On Demand ridership** in a measured month — the
  single heaviest On Demand user in the region.
- Confidence: **high**.

### OSHAWA — City, lower tier
- **oh_athome evidence**: `L1H3Z7` (City Hall, 50 Centre St. S. — oshawa.ca, 200) →
  **Central East**; `L1J2B4` (OW office, 200 John St W) → same.
- **Local layer**: recreation = Recreation Fee Assistance Program (LICO+25%) **plus R.A.M.P.,
  the only disability-specific recreation membership in Durham** — free annual Level 1
  Swim/Skate/Walk membership + 35% off, automatic on ODSP/CPP-D/CNIB/Access 2/Disability
  Travel Card, with a **Family R.A.M.P.** extension to spouse and children ≤17. Caregivers
  accompanying for support enter at no extra cost. Policy SRV-14-01.
  Property tax: **$535** rebate (s.319), Jan 1 – Apr 30. Snow: assistance programme with the
  **broadest disability-proof list in the region** (an ODSP receipt suffices); sidewalks are
  **salted**, not just cleared; applications open Sept 1.
- Grandview Kids — Oshawa (Dwyer), 590 Rossland Rd W. ⚠ enter from the shared driveway off
  Rossland Rd W, **not** the school's Stevenson Rd entrance.
- Confidence: **high**.

### PICKERING — City, lower tier
- **oh_athome evidence**: `L1V6K7` (City Hall, One The Esplanade — pickering.ca, 200) →
  **Central East**. Corroboration: `L1V2R6` (Pickering Public Library, pickeringlibrary.ca)
  is in the same FSA; `L1X`/`L1Y` synthetic probes also returned Central East but are not
  sourced and are not relied on.
- **Local layer**: recreation = Financial Assistance under an Access to Recreation Policy —
  ⚠ **the only one of the eight that publishes no rate, credit or income table**; OW/ODSP
  recipients "bring details to the Registration Desk". Property tax: **$620 (2026)** grant for
  low-income seniors AND low-income persons with disabilities, form FIN 1701, due **Aug 19** —
  the largest local grant in Durham. Snow: **income-scaled** ($0 for a GAINS recipient up to
  $240.69), **capped at 750 applicants with a lottery**, and — uniquely — "**Priority will be
  given to residents with proof of permanent disability**", with **cognitive** disability
  named alongside physical.
- ⚠ **No Grandview Kids site in Pickering** — Pickering families use the Ajax HQ.
- Confidence: **high** on tax/snow; **medium** on the recreation subsidy amount, which is
  genuinely unpublished.

### SCUGOG — Township, lower tier
- **oh_athome evidence**: `L9L1A7` (Township of Scugog, 181 Perry St, Port Perry — scugog.ca,
  200) → **Central East**.
- **Local layer**: recreation = **no township-run income-tested subsidy**; Scugog brokers
  Their Opportunity (household ≤ $45,000), Jumpstart (**Scugog is the Jumpstart delivery
  partner for both Scugog and Brock**), OW Recreation Cards and the Grade 5 Action Pass.
  Property tax: **$375** rebate, due **Aug 31**. Snow: **no assistance programme** — the page
  offers only "We encourage you to help a neighbour."
- **Port Perry punches above its weight**: it holds a Grandview Kids site (at S.A. Cawker
  Public School, 16200 Old Simcoe Road) **and** one of only four DRT Transit Assistance
  Program counters (Scugog Municipal Office, 181 Perry St) — the only TAP counter north of
  Whitby.
- Confidence: **high**.

### UXBRIDGE — Township, lower tier
- **oh_athome evidence**: `L9P1T1` (Township office, 51 Toronto St S — uxbridge.ca, 200) →
  **Central East**; `L9P1P7` (Uxbridge Public Library, 9 Toronto St S) → same;
  `L9P1H6` (Region of Durham OW office, 2 Campbell Dr) → same; and the rural corner
  `L0E1T0` (Zephyr Public Library, 13000 Durham Road 39, Zephyr) → **Central East**, which is
  the code that proves the Cannington anomaly is a record-level error rather than an FSA-wide
  one.
- **Local layer**: recreation = **discretionary and unpublished** — the Region says "available
  upon request… based on financial need" (905-852-9181 x400) but uxbridge.ca publishes no
  criteria, amount or form. Property tax: **none published** (only the 40% charity rebate;
  "Taxes on residential properties are not eligible"). Snow: **no assistance programme**, and
  the page warns that if you don't clear your sidewalk in 24 hours "the Township will remove it
  and **you are responsible for the costs**."
- Transit: DRT **Route 905**; GO buses **flag-stop** on Toronto Street and on Highway 47 in
  Goodwood; nearest GO train is **Old Elm/Lincolnville in Stouffville (York Region)**.
- ⚠ The Region's **Uxbridge OW office is open Monday and Thursday only** — the sole OW counter
  in north Durham.
- Confidence: **high** on geography; **low** on the recreation subsidy, which is real but
  undocumented.

### WHITBY — Town, lower tier
- **oh_athome evidence**: `L1N2M8` (Town Hall, 575 Rossland Rd E — whitby.ca, 200) →
  **Central East**; `L1N6A3` (Region of Durham HQ, 605 Rossland Rd E) → same; and
  **`L1N6K9` — the Ontario Health atHome Central East branch itself, 920 Champlain Court** →
  Central East. Brooklin probe `L1M1B1` also returned Central East but is synthetic and is
  recorded as unsourced.
- **Local layer**: recreation = **Access Program** (policy MS-410), two tiers (**100% or 50%**
  coverage) with published caps, and 55+ approved applicants get the 55+ Recreation Services
  Membership included. Property tax: **$462.00** under by-law **#7856-22** (enacted under
  **s.365**, not s.319), due **Dec 31**; a **sickness or extreme poverty** route also exists.
  Snow: **the only FREE seniors/disability snow-and-windrow service in Durham** — "There is no
  fee charged for this service" — apply Sept 14 – Nov 1.
- Whitby holds the **OH atHome Central East branch**, **Durham Region headquarters**, the
  **DDSB head office** (400 Taunton Rd E, L1R 2K6), and a Grandview Kids site at the
  **Abilities Centre, 1 Jim Flaherty Street**.
- Confidence: **high**.

---

## Aliases — `former_municipalities` and `everyday_names`

Trap 3 says the validator checks nothing here, so **every set below carries its own source.**
The backbone is a first-party GIS layer plus each municipality's own Official Plan / zoning
schedules:

- **[DR-GIS]** Region of Durham open GIS layer **"Durham Communities"** —
  `https://maps.durham.ca/arcgis/rest/services/Open_Data/Durham_OpenData/MapServer/5`
  (portal: `https://opendata.durham.ca/datasets/DurhamRegion::durham-communities`). Service
  layer `COMMUNITY_Durham_Communities`, fields `OBJECTID, NAME, COMMUNITY_TYPE, MUNICIPALITY,
  SHAPE`; **189 rows**, each typed Hamlet / Village / Town / Community / Neighbourhood.
  This is the single best everyday-names source in Durham and it is the Region's own.

### AJAX
- **former_municipalities**: Town of Ajax (pre-existing) · **Village of Pickering
  ("Pickering Village")** · **part of the Township of Pickering**.
  Source: Town of Ajax, *Founding of Pickering Village* —
  `https://ajax.ca/wp-content/uploads/2026/05/Town-of-Ajax-History-Founding-of-Pickering-Village.pdf`
  — "Known as Pickering from the late 1870's, it became a police village in 1900… **In 1953 it
  was made an incorporated Village and in 1974 amalgamated with the Town of Ajax.**"
  Corroborated by the Ajax Official Plan: "With the inception of the Region of Durham in 1974,
  the geographical boundaries of Ajax were expanded to include Pickering Village and lands at
  the north and east end of the municipality."
  ⚠ **The police-village rule cuts the OTHER way here.** Pickering Village *was* a police
  village from 1900 — but it was **incorporated as a Village in 1953**, so it counts. Compare
  Sunderland, which never was. Don't apply the rule mechanically.
- **everyday_names**: Applecroft · Audley North · Audley South · Carruthers Creek ·
  Clover Ridge · Deer Creek · Discovery Bay · Downtown (Ajax) · **Duffins Bay** (no
  apostrophe — the Town writes it that way) · Duffins Crossing · Hermitage · Lake Vista ·
  Lakeside · Meadow Ridge · Memorial Village · Midtown · Nottingham · **Pickering Beach** ·
  **Pickering Village** · Riverside · Salem Heights · South Greenwood · Southwood ·
  Westney Heights.
  Source: Town of Ajax open GIS "Neighbourhoods" —
  `https://ajaxmaps.ajax.ca/gisernie/rest/services/Public/Ajax_Open_Data/MapServer/17`
  (28 rows). **Four rows dropped** as employment-land labels, not places people write:
  Audley Road Business Area, Carruthers Creek Business Area, Central Employment Area,
  Salem Business Area. Corroborated by [DR-GIS] (Audley, Pickering Beach, Pickering Village,
  Riverside) and by ajax.ca's own by-law records, which carry a **Pickering Village Heritage
  Conservation District By-law (102-2013)** and a **Pickering Village Community Improvement
  Project Area (67-2023)** — independently confirming it as a live, written place name.
- **Sourced: yes, both sets.**

### BROCK
- **former_municipalities**: Township of Brock · Township of Thorah · Village of Beaverton ·
  Village of Cannington.
  Source: `https://www.townshipofbrock.ca/resident-services/about-brock-township/` — "Brock's
  municipal structure was created through the Regional Municipality of Durham Act, S.O. 1973,
  which amalgamated the former Townships of Brock and Thorah, the Village of Beaverton, the
  Village of Cannington, and the former **Police Village of Sunderland**."
  ⚠ **SUNDERLAND EXCLUDED** — a police village was a service district inside a township with no
  corporate existence. The township's own page names it as such, so the exclusion is sourced,
  not inferred.
- **everyday_names**: Beaverton · Cannington · Sunderland · Gamebridge · Manilla · Port Bolster
  · Sonya · Wilfrid · Blackwater · Vroomanton · Victoria Corners · Wick · Derryville · Layton ·
  Saginaw · Vallentyne · and the Lake Simcoe shoreline communities Alsops Beach · Cedar Beach ·
  Cedarhurst Beach · Ethel Park · Maple Beach · Pinedale · Thorah Beach.
  Source (urban + hamlets): Brock Official Plan §5.1.2 —
  `https://www.townshipofbrock.ca/media/xpgpbbib/section4-6.pdf` — "a) the Urban Areas of
  Beaverton, Cannington and Sunderland; b) the Hamlets of Gamebridge, Manilla, Port Bolster,
  Sonya and Wilfrid; c) the Shoreline Residential Areas along the shores of Lake Simcoe."
  Source (the rest): [DR-GIS], 23 Brock rows.
  Independent corroboration from Township facility and school pages: Manilla Hall (16990
  Simcoe St, Manilla); Beaver River PS, McCaskill's Mills PS, Sunderland PS; the Beaver River
  Wetlands Trail "travels north to Cannington and south to **Blackwater**."
- **Sourced: yes, both sets.**

### CLARINGTON
- **former_municipalities**: Town of Bowmanville · Village of Newcastle · Township of Clarke ·
  Township of Darlington — amalgamated 1974 as the **Town of Newcastle**, **renamed Clarington
  in 1993**.
  Source: Clarington Official Plan (2024 consolidation) §1.1 —
  "This included the creation of the Town of Newcastle through the amalgamation of the former
  Town of Bowmanville, the Village of Newcastle and the Townships of Clarke and Darlington.
  **In 1993**, the Municipality was renamed Clarington, a blending of the names of the original
  Townships of Clarke and Darlington." Corroborated on
  `https://www.clarington.net/planning-and-development/official-plan-and-zoning/current-zoning-by-laws/zoning-by-law-84-63/`.
  ⚠ The task brief said "1993/1994" — **the Municipality's own plan says 1993**.
- **everyday_names**: Bowmanville · Courtice · Newcastle (Newcastle Village) · Orono ·
  Brownsville/**Brownsdale** · Burketon · Enfield · Enniskillen · Hampton · Haydon · Kendal ·
  Kirby · Leskard · Maple Grove · Mitchell Corners (also *Mitchells Corners*) · Newtonville ·
  Solina · Tyrone · Bond Head · Port Darlington · Port Granby · Wilmot Creek · Starkville ·
  Crooked Creek.
  Source: Clarington open GIS "Clarington Urban and Hamlet Areas" —
  `https://services6.arcgis.com/rtNHzl5XDmZaetYm/arcgis/rest/services/Clarington_Urban_and_Hamlet_Areas/FeatureServer/0`
  (18 rows, `Area_Name` / `Area_Type`), plus zoning by-law 84-63 schedule index and the
  Official Plan (§12.4.6 "minor rounding-out of the hamlet boundaries of Newtonville, Leskard,
  Maple Grove, Kendal, Hampton and Solina"; heritage section "Historic areas of Enniskillen,
  Hampton, Newtonville, Solina, Bondhead and Tyrone").
  ⚠ **Two spelling conflicts inside Clarington's own sources.** (a) *Mitchell Corners*
  (Clarington GIS + zoning) vs *Mitchells Corners* ([DR-GIS]) — carry both. (b) The zoning
  schedule index says **Brownsville**, but clarington.net's community-halls page (read
  directly this session) says "**Brownsdale Community Centre**" in a list of "nine community
  halls and centres in Clarington" alongside Hampton, Kendal and Newcastle Village. Two
  municipal sources, two spellings — **carry both, flag as unresolved.**
- **Sourced: yes, both sets** (with the two spelling conflicts noted).

### OSHAWA
- **former_municipalities**: City of Oshawa · **Township of East Whitby** — the *whole*
  township.
  Source: Oshawa Official Plan, `https://www.oshawa.ca/media/2s0fbomf/official-plan.pdf` —
  "the Regional Municipality of Durham Act established the present City of Oshawa on January 1,
  1974, through the amalgamation of the former municipalities of the City of Oshawa and the
  Township of East Whitby."
  ⚠ Correction to the brief's lead: it was **not** "parts of" East Whitby Township — it was all
  of it. (East Whitby had separated from Whitby Township in 1858 and was its own municipality.)
- **everyday_names**: Beaton · **Cedar Dale** · Central · Centennial · Columbus · Donevan ·
  Eastdale · Farewell · Harmony · Kedron · Lakeview · McLaughlin · Mount Carmel · Northglen ·
  North Oshawa · Northwood · O'Neill · Pinecrest · Raglan · Samac · Stevenson · Taunton ·
  Vanier · Windfields.
  Source: City of Oshawa open GIS "Community Boundaries" —
  `https://map.oshawa.ca/arcgis/rest/services/Operational/OpenData/MapServer/2` (20 rows;
  `COMMNAME`). "RURAL AREA" dropped — not a place name. Supplemented by [DR-GIS] Oshawa rows
  (Cedar Dale, Columbus, Harmony, Mount Carmel, North Oshawa, Raglan, Taunton) and the Oshawa
  OP's Part II Planning Areas (City Centre, Five Points, East Bond, Kingsway, Lake Vista,
  Samac, Eastdale, Pinecrest, Taunton, Windfields, Kedron, Columbus) and "The Hamlet of Raglan
  is designated as Hamlet ORM – Rural Settlement Area."
  ⚠ **"Cedar Valley" is WRONG and must not ship.** No source carries it. The real Oshawa name
  is **Cedar Dale**. The brief's own lead list contained the corruption.
- **Sourced: yes, both sets.**

### PICKERING
- **former_municipalities**: **Township of Pickering only.** Township (1811–1973) → Town of
  Pickering (1974) → City of Pickering (2000).
  Source: City of Pickering —
  `https://www.pickering.ca/news/posts/pickering-celebrates-25-years-as-a-city-a-journey-of-celebration-reflection-and-community/`
  — "From its transformation from a Township (1811–1973), to Town (1974–2000), and now City
  (2000–present)…"
  ⚠ **The Village of Pickering did NOT go to Pickering — it went to AJAX.** Pickering's 1974
  town was the Township minus the land transferred to Ajax. This is the single most likely
  error in the whole area and both halves of it are sourced above.
- **everyday_names**: neighbourhoods 1–21 — Rosebank · West Shore · Bay Ridges ·
  Brock Industrial · Rougemount · Woodlands · Dunbarton · City Centre · Village East ·
  Highbush · Amberlea · Liverpool · Brock Ridge · Rouge Park · Duffin Heights · Lamoreaux ·
  Brock-Taunton · Mount Pleasant · Wilson Meadows · Thompson's Corners ·
  Pickering Innovation Corridor — plus **Seaton** (an urban area, not a neighbourhood), the
  rural settlements Balsam · Brougham · Cherrywood · Claremont · Green River · Greenwood ·
  Kinsale · Whitevale, and the localities Altona · Fairport · Dixie · Mount Zion ·
  Clarkes Hollow · Deckers Hill · Squires Beach.
  Sources: City of Pickering open GIS "Pickering Neighbourhoods"
  `https://maps.pickering.ca/arcgisinter/rest/services/public/OpenData/MapServer/7` (21 rows)
  and "Pickering Rural Settlements" `.../MapServer/10` (15 rows); Official Plan Edition 9 —
  "The designated Rural Hamlets in Pickering are Cherrywood, Whitevale, Green River, Brougham,
  Greenwood, Kinsale, Balsam, and the south part of Claremont" and "The Seaton Urban Area,
  extending northerly from the C.P. (Belleville) rail line to Highway 7."
  **DROPPED per the granularity rule** — the OP itself types these as country-residential
  *subdivisions*, not places: Barclay Estates, Birchwood Estates, Forest Creek Estates,
  Spring Creek, Staxton Glen; also the sub-clusters Cherrywood East and Cherrywood West.
  Altona is in [DR-GIS] as a Pickering neighbourhood but is not an OP rural settlement — keep
  it as a locality.
- **Sourced: yes, both sets.**

### SCUGOG
- **former_municipalities**: Township of Cartwright · Township of Reach · Township of Scugog ·
  **Port Perry**.
  Source: Township of Scugog *2026 Fire Master Plan*,
  `https://www.scugog.ca/media/qc1b00f4/2026-scugog-fire-master-plan.pdf` — "On January 1,
  1974, the current Corporation of the Township of Scugog was incorporated, following the
  amalgamation of the Townships of Cartwright, Reach, and Scugog with the **Town** of Port
  Perry."
  ⚠ **UNRESOLVED LABEL**: Scugog's Fire Master Plan says "Town of Port Perry"; [DR-GIS] types
  Port Perry as `Village`; general references say "Village of Port Perry". The *entity* is
  solid; the *designation word* is not. Scugog's own Downtown Port Perry Heritage Conservation
  District Plan is worse — it lists only "Reach Township and Cartwright Township", omitting
  both Scugog Township and Port Perry.
- **everyday_names**: Port Perry · Blackstock · Caesarea · Epsom · Greenbank · Manchester ·
  Nestleton · Nestleton Station · Seagrave · Utica · Saintfield · Cadmus · **Prince Albert** ·
  Marsh Hill · Prospect · Purple Hill · Shirley · Burton · Viewlake · Scugog Point · and the
  Lake Scugog shoreline communities Aldreds Beach · Carnegie Beach · Cedar Shores ·
  Fralicks Beach · Highland Beach · Honeys Beach · Lakeside Beach · Pine Point ·
  Port View Beach · Sunrise Beach · Sunset View · Williams Point · St Christopher.
  Source: Scugog Official Plan §5.3 — "The Hamlet designation applies to lands within the
  boundaries of Blackstock, Caesarea, Epsom, Greenbank, Manchester, Nestleton, Nestleton
  Station, Seagrave and Utica" — and §5.4 — "Residential Clusters… include Saintfield and
  Cadmus." Rest from [DR-GIS], 33 Scugog rows. **Prince Albert** is sourced ([DR-GIS]
  `Neighbourhood`) and is not an OP hamlet only because it now sits inside the Port Perry
  Urban Area. Independently corroborated this session from Scugog's own facility-rental page:
  **Blackstock Arena, Blackstock Hall, Caesarea Hall, Greenbank Hall, Prince Albert Hall,
  Scugog Island Hall**.
  ⚠ **"Scugog Island" — weak.** [DR-GIS] has *Scugog Point*, not Scugog Island; the name
  otherwise appears only inside "Mississaugas of Scugog Island First Nation" and the museum's
  Island Road address. **BUT** Scugog's own facility list names a "**Scugog Island Hall**",
  which the sub-agent did not have — that upgrades it from unsourced to municipally attested.
  Ship it, confidence medium.
- **Sourced: yes, both sets** (Port Perry's designation word unresolved).

### UXBRIDGE
- **former_municipalities**: **Town of Uxbridge · Township of Uxbridge · Township of Scott.**
  Source: `https://www.uxbridge.ca/explore-and-play/heritage-and-culture/history` — "In 1973,
  Uxbridge Town became a part of Uxbridge Township, along with Scott Township, in the new
  Region of Durham." Same page: "Uxbridge became a village in 1872, and reached town status in
  1885."
  ⚠ **The brief's "Village of Goodwood(?)" is WRONG** — no source shows Goodwood ever
  incorporated; Uxbridge's own history names only Uxbridge Town and Scott Township, and both
  [DR-GIS] and the Township's zoning schedules treat Goodwood as a hamlet. Whether Goodwood was
  ever a *police village* is unverified either way — and it would not qualify regardless.
- **everyday_names**: Uxbridge (urban area) · Coppins Corners · Glasgow · Goodwood ·
  Leaskdale · Sandford · Sandy Hook · Siloam · Udora · Zephyr · Wagner Lake · Brown Hill ·
  Glen Major · Roseville.
  Source: Township of Uxbridge Zoning By-law 81-19 Schedule A index
  (`https://www.uxbridge.ca/doing-business/development-and-planning/zoning`) — "Schedule A1 and
  A2 - Uxbridge Urban Area · Schedule A3 – Township South · Schedule A4 – Details of Coppins
  Corner Area · Schedule A4 – Detail of Goodwood Area · Schedule A4 – Detail of Siloam Area ·
  Schedule A5 – Township North · Schedule A6 – Details of Leaskdale Area · Schedule A6 – Detail
  of Sandford Area · Schedule A6 – Detail of Udora Area · Schedule A6 – Detail of Wagner Lake
  Area · Schedule A6 – Detail of Zephyr Area." Glasgow, Sandy Hook, Brown Hill, Glen Major and
  Roseville from [DR-GIS] (13 Uxbridge rows); Coppins Corners is additionally named in the
  Durham Regional Official Plan. **Zephyr** is independently corroborated this session by the
  Zephyr Public Library, 13000 Durham Road 39, Zephyr, ON L0E 1T0 (uxlib.com), which is also
  the postal code that proved the home-care router anomaly.
- **Sourced: yes, both sets.**

### WHITBY
- **former_municipalities**: **Town of Whitby · Township of Whitby**, merged **in 1968** — six
  years before Durham — and that merged Town carried into Durham on 1 January 1974.
  Source: Town of Whitby heritage designation report, 9455 Baldwin Street North (Brooklin),
  `https://pub-whitby.escribemeetings.com/filestream.ashx?documentid=9393` — "In 1855, the
  south-west part of the Township was incorporated as the Town of Whitby. The eastern portion
  of the Township separated in 1858 and formed the Township of East Whitby. **In 1968, the Town
  of Whitby and the Township amalgamated to form the Town of Whitby.** In 1974, this
  amalgamation was incorporated in the newly created Regional Municipality of Durham…"
  ⚠ Three corrections to the brief's lead: the date is **1968**, not 1974; it was the **whole**
  Township of Whitby, not part; and **East Whitby Township was separate from 1858 and went to
  OSHAWA**, not to Whitby.
- **everyday_names**: Brooklin · Port Whitby · Downtown Whitby · West Whitby · Taunton North ·
  Brock/Taunton · Lynde Shores · Ashburn · Macedonian Village · Myrtle · Myrtle Station ·
  West Lynde · Coronation Gardens · Dagmar.
  Source: Whitby Official Plan §4.11.3.1 — "Ashburn, Macedonian Village, Myrtle, and Myrtle
  Station are historical [hamlets]…" — plus Part 2 secondary plans (Port Whitby Community,
  Lynde Shores, Downtown Whitby Community, Brooklin Community, Brock/Taunton Major Central
  Area, Taunton North Community, West Whitby). West Lynde, Coronation Gardens and Dagmar from
  [DR-GIS] (9 Whitby rows). **Brooklin** independently corroborated this session by whitby.ca's
  own room-rental page ("Brooklin Community Centre") and by Csc MonAvenir's land acquisition
  "pour de nouvelles écoles à Brooklin et Bowmanville".
  ⚠ **"Williamsburg" — DROP.** Absent from the Whitby Official Plan, from [DR-GIS]'s nine
  Whitby rows, from whitby.ca's sitemap, and from Whitby's ArcGIS service list. It reads as a
  subdivision/builder brand in north Whitby.
  ⚠ **Bare "Taunton" — AMBIGUOUS, do not ship unqualified.** Whitby sources support only
  *Taunton North* and *Brock/Taunton*; unqualified "Taunton" is an **Oshawa** community name in
  [DR-GIS] and is also a Regional Road running through several municipalities. Needs
  disambiguation downstream.
- **Sourced: yes, both sets** (with two names rejected).

### Alias sets that are UNSOURCED or contested — say it plainly

| item | status |
|---|---|
| Oshawa "**Cedar Valley**" | **WRONG.** No source. Replace with **Cedar Dale**. |
| Whitby "**Williamsburg**" | **UNSOURCED.** Not in the OP, not in [DR-GIS], not in Whitby's GIS. Drop unless separately evidenced. |
| Whitby bare "**Taunton**" | **AMBIGUOUS.** Sourceable only as *Taunton North* / *Brock–Taunton*; also an Oshawa name and a Regional Road. |
| Brock "**Thorah Island**" | **UNSOURCED as a place name.** Not a `NAME` in [DR-GIS]; the Brock OP labels only "Shoreline Residential Areas". *Thorah* is solid as a former township and as *Thorah Beach*. |
| Scugog "**Scugog Island**" | **MEDIUM** — [DR-GIS] has *Scugog Point*, but Scugog's own facility list names a **Scugog Island Hall**, which carries it. |
| Scugog "**Port Perry**" — Town or Village? | **CONTESTED.** Fire Master Plan says Town; [DR-GIS] types it Village. Entity certain, designation not. |
| Uxbridge "**Goodwood**" pre-1974 status | **NOT a municipality** (positively established). Police-village status unverified — and irrelevant, since a police village would not qualify anyway. |
| Clarington "**Brownsville**" vs "**Brownsdale**" | **CONTESTED between two Clarington sources.** Zoning schedule 19 = Brownsville; the community-halls page = Brownsdale Community Centre. Carry both. |
| Clarington "**Mitchell Corners**" vs "**Mitchells Corners**" | Clarington GIS/zoning vs [DR-GIS]. Carry both. |
| Pickering country-residential subdivisions | Barclay Estates, Birchwood Estates, Forest Creek Estates, Spring Creek, Staxton Glen — **municipally sourced but deliberately EXCLUDED** as sub-hamlet subdivision brands. |
| Ajax employment areas | Audley Road / Carruthers Creek / Central / Salem Business Areas — in the Town's own GIS, **deliberately EXCLUDED** as employment-land labels. |

---

## The Passport agency

⚠ **Durham's Passport agency is NOT in Durham.**

**Canopy Support Services** — 150 O'Carroll Avenue, Peterborough, Ontario K9H 4V3.
Tel **705-876-9245** · Toll-free **1-888-616-3456** · https://www.canopysupport.ca/
Passport page: https://www.canopysupport.ca/passport

Area served, as the province states it: **"Durham, Haliburton, Kawartha Lakes, Northumberland,
Peterborough"**. Source: ontario.ca's own Passport Agencies table —
https://www.ontario.ca/page/passport-program-adults-developmental-disability (§ Passport
Agencies → Central Eastern Ontario). Corroborated by Canopy's own contact page, whose title
reads "Contact us - Serving Northumberland, Peterborough, Kawartha Lakes, Durham, and
Haliburton".

**This is a new agency for Layer 1** — the repo currently carries YSSN (York), Catulpa
(Simcoe), CWSDS (Central West), Contact Hamilton (Hamilton-Niagara) and Family Service Toronto.
Canopy is the sixth and it is the one Durham families need. Note the split inside DSO Central
East: one DSO, but THREE different Passport agencies (YSSN for York, Catulpa for Simcoe,
Canopy for Durham + the Kawartha/Peterborough/Northumberland/Haliburton belt). A Durham family
told "your Passport agency is YSSN because your DSO is Central East" is being sent to the
wrong place.

Full provincial Passport agency table as read on 2026-08-21 (for the record — the project
carries only some of these):
York → Your Support Services Network, 240 Edward St Unit 3, Aurora L4G 3S9, 905-898-6455 ·
Simcoe → Catulpa Community Support Services, 165 Ferris Lane, Barrie L4M 2Y1, 705-733-3227
x235 · **Durham/Haliburton/Kawartha Lakes/Northumberland/Peterborough → Canopy Support
Services** · Dufferin/Halton/Peel/Waterloo/Wellington → Central West Specialized Developmental
Services, 53 Bond St, Oakville L6K 1L8 · Cornwall/Ottawa-Carleton/Prescott-Russell/Renfrew →
March of Dimes Canada, Ottawa · Toronto → Family Service Toronto · Brantford/Haldimand-Norfolk/
Hamilton-Wentworth/Niagara → Contact Hamilton · Cochrane/Muskoka/Nipissing/Parry Sound/
Timiskaming/eastern Kenora → HANDS The Family Help Network · Algoma/Kenora/Manitoulin/Sudbury/
Rainy River/Sault Ste. Marie/Thunder Bay → Lutheran Community Care Centre · Kingston/Frontenac/
Lennox & Addington/Leeds & Grenville/Prince Edward/Hastings → Extend-A-Family (Kingston) ·
Middlesex/Oxford/Elgin/Huron/Bruce/Perth/Grey/Essex/Chatham-Kent/Lambton → Community Services
Coordination Network, London.

---

## Sources

Every URL loaded this session, with what it actually returned. "200/real body" means I read
prose from it, per trap 5.

**Ontario Health atHome**
- `https://hccss-prod-func.azurewebsites.net/api/FindMyRegion?postalCode=<6-char>` — first-party
  routing API. 200 + JSON for real codes; **404 with content-length 0** for a bare FSA, for a
  fabricated code, and for at least one real code (L1T0R3). 18 real Durham codes queried; all
  responses transcribed above.
- https://ontariohealthathome.ca/region/central-east — 200, real body; office list, phone, fax.
- https://ontariohealthathome.ca/region/central — 200, real body; office list (Markham,
  Newmarket, North York — no Durham).
- https://www.centraleasthealthline.ca/ — 200, real body; sub-region list incl. "Durham West"
  and "Durham North East".
- https://www.centralhealthline.ca/ — 200, real body; sub-region list with no Durham.
- https://www.centraleasthealthline.ca/index.aspx?region=DurhamNorthEast — 200 but the body
  rendered no community list without a session; **not used as evidence.**
- https://www.ontario.ca/laws/regulation/220187 — 200 but JS-only shell via curl; re-fetched
  through r.jina.ai and read. O. Reg. 187/22 defines home and community care *services*, **not**
  branch geography. Dead end, recorded so nobody repeats it.

**Region of Durham (CMSM)**
- https://www.durham.ca/living-here/ontario-works-social-assistance/ — 200, real body; four OW
  offices with addresses, postal codes and hours.
- https://www.durham.ca/living-here/child-care-and-early-years/child-care-fee-help-subsidy/ —
  200, real body.
- https://www.durham.ca/living-here/counselling/adults-with-developmental-disabilities-services/
  — 200, real body; Adult Protective Services via DSO.
- https://www.durham.ca/discovering-durham/about-durham-region/ — 200, real body; eight area
  municipalities named, "North Durham is mostly rural".
- https://www.durham.ca/regional-government/property-taxes/ — read via sub-agent; region-wide
  deferral + "administered by local municipalities".
- https://www.durham.ca/health-and-wellness/healthy-living/low-cost-and-subsidized-recreation-programs/
  — read via sub-agent; the Region's own eight-municipality recreation-subsidy crosswalk.
- https://www.durham.ca/sitemap.xml — 200, 2,407 URLs; enumerated instead of searching.
- ⚠ `https://www.durham.ca/en/living-here/...aspx` legacy paths **404 but still render the whole
  site footer and navigation** — trap 5's "404 that looks like a page". The live site is now
  path-style with no `/en/` and no `.aspx`.

**Durham Region Transit**
- https://www.durhamregiontransit.com/sitemap.xml — 200, 192 URLs.
- https://www.durhamregiontransit.com/routes-and-schedules/specialized-services/ — 200, real body.
- https://www.durhamregiontransit.com/routes-and-schedules/on-demand-and-specialized-services/ — 200.
- https://www.durhamregiontransit.com/routes-and-schedules/on-demand-and-specialized-services/eligibility/ — 200.
- https://www.durhamregiontransit.com/fares-passes/fares/ — 200; TAP, senior, child-free fares.
- https://www.durhamregiontransit.com/fares-passes/support-person-card/ — 200.
- https://www.durhamregiontransit.com/about-us/about-drt/ — 200, real body; the eight-municipality statement, the Hidden Disabilities Sunflower partnership, and the 2025 service figures.
- https://www.durhamregiontransit.com/news/posts/transit-executive-committee-fare-incentives-on-demand-ridership-transit-assistance-program-and-paper-transfers/ — 200; TAP pilot history, Clarington On Demand share.

**Developmental services / Passport**
- https://www.dsontario.ca/find-your-area-dso/ — 200, real body; Durham listed under DSO Central East.
- https://www.dsontario.ca/dso-agencies/ — **404** (path does not exist); the working path is
  `/find-your-area-dso/`.
- https://www.ontario.ca/page/passport-program-adults-developmental-disability — via r.jina.ai;
  full provincial Passport-agency table. ⚠ the plural URL
  `.../passport-program-adults-developmental-disabilities` **404s** — one letter apart.
- https://www.canopysupport.ca/passport and /contact — via r.jina.ai; page titles carry the
  served-area list including Durham.
- https://www.cldn.ca/ — 200 via r.jina.ai. Community Living Durham North is a Durham
  developmental-services provider but **its site shows no Passport administration**; it is NOT
  the Passport agency. Recorded so the guess is not repeated.
- https://www.dscentraleast.ca/ — **does not resolve** (connection failure, HTTP 000).

**Children's Treatment Centre**
- https://grandviewkids.ca/contact/ — 200, real body; all six sites with addresses.
- https://grandviewkids.ca/wp-sitemap-posts-location-1.xml + `/wp-json/wp/v2/location` — 200;
  the WordPress REST route confirmed the six locations at no search cost.
- https://grandviewkids.ca/contact-us/ — **404**, but the 404 page renders the full site nav
  including the six location names. Another trap-5 instance.

**School boards**
- https://www.townshipofbrock.ca/resident-services/schools/ — 200, real body. The single best
  four-board source in this area: names DDSB, DCDSB, a French public trustee at
  @csviamonde.ca, and a French Catholic trustee, all for Durham's northernmost township.
- https://www.ddsb.ca/ — 200; head office postal code L1R 2K6.
- https://www.dcdsb.ca/ — 200; head office postal code L1J 7C4.
- https://cscmonavenir.ca/repertoires-des-ecoles/ — 200, real body; Oshawa and Whitby schools.
- https://cscmonavenir.ca/wp-json/wp/v2/search?search=... — 200 JSON; found the Brooklin and
  Bowmanville land-acquisition release. WordPress REST beat site search, as the brief predicted.
- https://csviamonde.ca/nos-ecoles/nous-sommes-viamonde — via r.jina.ai; territory statement
  "de Windsor, à l'ouest, jusqu'aux frontières de Trenton, à l'est".
- csviamonde.ca is **TYPO3, not WordPress** — `wp-json` 404s with a TYPO3 error page, and the
  plain-curl text extractor returns nothing because the content is JS-hydrated. r.jina.ai works.

**Municipal sites (postal codes and structure)**
- https://www.ajax.ca/ — plain curl 403 on deep paths **and r.jina.ai returns the same 403**;
  the root with full browser headers returns 200 and carries "Town Hall / 65 Harwood Ave. S. /
  Ajax, Ontario / L1S 2H9". `ajax.ca/sitemap.xml` returned **0 `<loc>` entries** to me (the
  sub-agent reached it as a sitemap index).
- https://www.townshipofbrock.ca/ — 200; `/sitemap.xml` 318 URLs; `/resident-services/about-brock-township/`,
  `/contacts-directory/`, `/recreation-and-events/facilities-and-rentals/`,
  `/resident-services/emergency-services/fire-services/fire-stations-and-apparatus/` all 200
  with real bodies.
- https://www.clarington.net/ — 200; footer "40 Temperance Street, Bowmanville, ON L1C 3A6".
- https://www.oshawa.ca/ — 200; "Oshawa City Hall, 50 Centre St. S., Oshawa, ON L1H 3Z7".
- https://www.pickering.ca/ — 200; "One The Esplanade, Pickering, Ontario, Canada L1V 6K7".
- https://www.scugog.ca/ — 200; "Township of Scugog, 181 Perry Street, PO Box 780, Port Perry,
  ON L9L 1A7".
- https://www.uxbridge.ca/ — 200; "51 Toronto Street South, PO Box 190, Uxbridge, ON L9P 1T1".
- https://www.whitby.ca/ — 200; "Town of Whitby, 575 Rossland Road East, Whitby, ON L1N 2M8".
- https://uxlib.com/hours-and-locations/ — 200; Uxbridge Public Library L9P 1P7 and **Zephyr
  Public Library, 13000 Durham Road 39, Zephyr, ON L0E 1T0**.
- https://pickeringlibrary.ca/locations/ — 200; L1V 2R6.
- clarington-library.on.ca, whitbylibrary.ca, scugoglibrary.ca, brocktownshiplibrary.ca — all
  returned **nothing readable** to the plain probe (JS-only or wrong host). Not treated as
  absences; simply unused.

**Auxiliary**
- https://api.zippopotam.us/CA/<FSA> — used only to understand which places share a rural FSA
  (L0E → "Lake Simcoe Southeast Shore (Sutton West)"; L0C → "West Durham Regional Municipality
  (Sunderland)"; L0K → "Lake Simcoe North Shore (Coldwater)"; L0B → "East Durham Regional
  Municipality (Orono)"). Third-party; used for orientation only, never as an authority.
- https://geocoder.ca/?postal=<code>&geoit=xml — rate-limited to 2/sec and mostly throttled;
  the one clean answer (L0C1A0 → Goodwood) is consistent with the router. Third-party.

**Loaded by sub-agent 1 (recreation / property tax / snow)** — all read as bodies, not statuses:
- https://www.durham.ca/health-and-wellness/healthy-living/low-cost-and-subsidized-recreation-programs/
- https://www.durham.ca/regional-government/property-taxes/
- https://ajax.ca/explore/parks-recreation/sports-recreation/recreation-financial-assistance/
- https://ajax.ca/life-in-ajax/town-services/property-tax-services/
- https://ajax.ca/life-in-ajax/town-services/aging-well-in-ajax/senior-financial-assistance-benefits/
- https://ajax.ca/life-in-ajax/town-services/winter-roads-maintenance/
- https://www.townshipofbrock.ca/recreation-and-events/recreation/
- https://www.townshipofbrock.ca/resident-services/property-taxes/tax-rebates-and-reductions/
- https://www.townshipofbrock.ca/resident-services/roads-parking-and-parking-permits/winter-maintenance/
- https://www.clarington.net/parks-and-recreation/financial-assistance/
- https://www.clarington.net/parks-and-recreation/accessible-recreation/inclusion-membership-discount/
- https://www.clarington.net/news/posts/clarington-is-now-accepting-access-2-cards/
- https://www.clarington.net/homes-and-property/property-taxes-and-assessments/
- https://www.clarington.net/community-and-people/roads-and-transportation/sidewalk-snow-removal/snow-clearing-program-for-seniors-and-persons-with-disabilities/
- https://www.oshawa.ca/explore-play/recreation/assistance-and-support/
- https://www.oshawa.ca/media-manager/media-pages/policy-library/access-to-recreation-policy/ (SRV-14-01)
- https://www.oshawa.ca/city-hall/diversity-equity-and-reconciliation/accessibility/accessible-programs-and-services/
- https://www.oshawa.ca/living-here/property-taxes/tax-rebates-and-reductions/ + policy PDF
- https://www.oshawa.ca/getting-around/snow-clearing/snow-clearing-help/
- https://www.pickering.ca/parks-recreation-culture/recreation-programs/financial-assistance/
- https://www.pickering.ca/property-roads-safety/property-taxes/tax-deferrals-grants-and-rebates/
- https://www.pickering.ca/property-roads-safety/parking-roads-and-driveways/snow-removal-and-clearing/seniors-and-persons-with-disabilities-snow-clearing/
- https://www.scugog.ca/parks-recreation-culture/recreation/accessible-recreation/
- https://www.scugog.ca/home-property-roads/property-taxes/tax-incentive-and-rebate-programs/
- https://www.scugog.ca/home-property-roads/roads-and-sidewalks/snowplowing-and-winter-operations/
- https://www.uxbridge.ca/explore-and-play/recreation/recreation-subsidies · /living-here/property-taxes/tax-rebates · /living-here/roads-and-sidewalks/snow-removal
- https://www.whitby.ca/explore-and-enjoy/parks-and-recreation/register-for-a-recreation-program/subsidized-programs/
- https://www.whitby.ca/media-manager/media-pages/by-laws/cancellation-reduction-or-refund-of-property-taxes/ + by-law 7856-22 PDF
- https://www.whitby.ca/services-and-payments/property-taxes/tax-rebate-and-relief-programs/{low-income-seniors,low-income-homeowner-with-disabilities,sickness-or-extreme-poverty}/
- https://www.whitby.ca/services-and-payments/parking-roads-and-transportation/snow-and-windrow-clearing-services/
- https://www.durham.ca/regional-government/report-an-issue/snow-clearing-issue/
- https://www.centraleasthealthline.ca/displayservice.aspx?id=50038 (Ajax snow service detail)
- ⚠ **Blocked/false-negative results it recorded**: the Ajax senior-snow application PDF on the
  legacy site **404s with an HTML error page**, and r.jina.ai returns a **Cloudflare
  interstitial** for that host. whitby.ca, scugog.ca and pickering.ca `/search/?q=` all return
  **HTTP 200 with navigation chrome only** (JS-rendered) — discarded rather than read as
  absences. Both are textbook trap-5 variants.

**Loaded by sub-agent 2 (aliases and history)**:
- https://maps.durham.ca/arcgis/rest/services/Open_Data/Durham_OpenData/MapServer/5 (189 rows)
  and https://opendata.durham.ca/datasets/DurhamRegion::durham-communities
- https://ajaxmaps.ajax.ca/gisernie/rest/services/Public/Ajax_Open_Data/MapServer/17 (28 rows)
- https://maps.pickering.ca/arcgisinter/rest/services/public/OpenData/MapServer/7 and /10
- https://map.oshawa.ca/arcgis/rest/services/Operational/OpenData/MapServer/2 (20 rows)
- https://services6.arcgis.com/rtNHzl5XDmZaetYm/arcgis/rest/services/Clarington_Urban_and_Hamlet_Areas/FeatureServer/0 (18 rows)
- https://ajax.ca/wp-content/uploads/2026/05/Town-of-Ajax-History-Founding-of-Pickering-Village.pdf
- https://ajax.ca/wp-content/uploads/2026/05/Ajax-OP_Consolidation_Oct-14-2022_Accessible.pdf
- https://www.townshipofbrock.ca/media/xpgpbbib/section4-6.pdf (Brock OP §5.1.2)
- Clarington OP 2024 consolidation PDF (govstack CDN) and zoning by-law 84-63 schedule index
- https://www.oshawa.ca/media/2s0fbomf/official-plan.pdf
- https://www.pickering.ca/news/posts/pickering-celebrates-25-years-as-a-city-… and Pickering OP Edition 9 PDF
- https://www.scugog.ca/media/qc1b00f4/2026-scugog-fire-master-plan.pdf and Scugog OP PDF
- https://www.uxbridge.ca/explore-and-play/heritage-and-culture/history and Uxbridge zoning schedule index
- Whitby OP PDF (govstack CDN) and https://pub-whitby.escribemeetings.com/filestream.ashx?documentid=9393
- ⚠ **Note for the next area**: `https://www.uxbridge.ca/explore-and-play/heritage-and-culture/history`
  returned **only navigation** to my own plain-curl extractor AND to r.jina.ai, but the
  sub-agent read real prose from it. Same URL, different result — do not record a JS-hydrated
  page as empty on one probe.

---

## What I could not settle

1. **Whether Ontario Health atHome's router is wrong, or the boundary really is.** I have
   strong triangulation that Cannington and Sunderland belong to **Central East** (both Durham
   Healthline sub-regions, no Central office anywhere near Durham, Central's own sub-region
   list has no Durham, and the neighbouring Durham code L0E1T0 returns Central East). What I
   could NOT do is get Ontario Health atHome to state its own boundary in prose — it publishes
   no FSA list and O. Reg. 187/22 does not define branch geography. **The honest statement is:
   the boundary evidence says Central East; the body's own lookup contradicts it for two Brock
   towns.** Worth a phone call to 1-833-515-1234 before Phase B ships a row.
2. **Ajax's and Oshawa's snow-programme fees** — neither is published. Ajax's application PDF
   404s and its host serves a Cloudflare interstitial to the text proxy. Oshawa's page renders
   no fee while applications are closed.
3. **Brock's low-income seniors rebate amount** — the programme is described in full but the
   dollar figure is omitted.
4. **Brock's disability property-tax stream** — Brock publishes a seniors-only rebate. Whether
   a Brock resident on ODSP can get an equivalent local grant, or only the (currently dormant)
   regional deferral, is unresolved from published sources.
5. **Pickering's recreation subsidy amount** — the only one of the eight publishing neither a
   percentage nor a dollar credit nor an income table.
6. **Uxbridge's recreation subsidy** — the Region says it exists "upon request"; the Township
   publishes no criteria, amount or form. Real but undocumented.
7. **Support-person / Access 2 admission in six of eight municipalities** — Ajax, Whitby,
   Pickering, Scugog, Uxbridge and Brock publish nothing either way. Accessibility landing
   pages, inclusion-services pages and drop-in/aquatics/skating/membership admission pages were
   all checked. **This is an unpublished-policy gap, NOT a verified absence.**
8. **Whether Ajax, Clarington and Uxbridge administer the regional s.319 deferral** — the
   Region says local municipalities administer it and Whitby, Pickering and Oshawa publish it;
   those three publish no deferral page at all.
9. **Port Perry's pre-1974 designation** — "Town" (Scugog's Fire Master Plan) vs "Village"
   ([DR-GIS], general references).
10. **Clarington: Brownsville or Brownsdale** — two Clarington sources, two spellings.
11. **Thorah Island** as a written place name — unsourced; *Thorah* survives as a former
    township and as Thorah Beach.
12. **Grandview Kids' Bowmanville and Port Perry postal codes** — the contact page gives street
    addresses only for four of six sites; only the Ajax HQ carries a postal code (L1T 0R3), and
    that code **404s** in the home-care router.
13. **Durham's 211 operator** — not established this session. A Durham record surfaced under
    `211central.ca` while Simcoe's Layer 1 row uses Community Connection (211 Central East
    Ontario). Do not assume Durham inherits Simcoe's 211 provider; check it in Phase B.

I did **not** run out of WebSearch. Total across the tree: **4 by me + 3 (sub-agent 1) + 5
(sub-agent 2) = 12 searches.** Everything else was direct URL probing, sitemap enumeration,
WordPress `wp-json`, and ArcGIS REST.

---

## Tool calls + sub-agents

- **My own calls: ≈75.** Roughly 45 `curl`/fetch invocations (many batching several URLs),
  ~50 individual queries against the Ontario Health atHome router, 4 WebSearch/WebFetch, and
  the file writes.
- **Sub-agents: 2, one level deep, both declared:**
  1. *"Durham rec/tax/snow layer"* — asked for recreation fee assistance (+ support-person /
     Access 2), s.319-style property-tax relief, and snow clearing (+ seniors/disability
     assistance programmes) for all eight municipalities, each claim carrying a URL and a
     quoted phrase, plus an explicit gap list. **Returned**: the full eight-municipality table
     reproduced above, the AAARD committee, the Region's own subsidy crosswalk, the four
     different local tax-grant amounts, the 5-of-8 snow-assistance finding, and eight named
     gaps. 48 tool uses, 3 web searches.
  2. *"Durham aliases and history"* — asked for `former_municipalities` (with the police-village
     rule) and `everyday_names` (with the keyboard test and the granularity rule) for all
     eight, each list separately sourced, plus an explicit list of what it could not source.
     **Returned**: the Region's own "Durham Communities" GIS layer as a backbone plus five
     municipal GIS layers and seven Official Plans / zoning schedules; four corrections to the
     brief's own leads (Village of Pickering went to Ajax not Pickering · Whitby merged in 1968
     and East Whitby went to Oshawa · Oshawa took ALL of East Whitby · Goodwood was never
     incorporated); and nine flagged/contested alias items. 85 tool uses, 5 web searches.
- I cross-checked both sub-agents against sources I loaded myself: Clarington's community-halls
  page (which produced the Brownsdale/Brownsville conflict), Scugog's facility-rental page
  (which upgraded Scugog Island Hall from unsourced to attested), Brock's own history, schools
  and fire-station pages, Whitby's room-rental page, and ajax.ca's by-law records for Pickering
  Village.
