# Niagara — Phase A geography

**STATUS: COMPLETE** (written early per the brief and re-saved throughout; both sub-agents merged)

Area: Regional Municipality of Niagara (CMSM service area), pop. 477,941, 12 lower-tier municipalities.

## Router correction (measured this session)
The Ontario Health atHome postal router requires a FULL SIX-CHARACTER postal code.
A bare FSA returns `HTTP/2 404`, `content-length: 0` — indistinguishable from a dead endpoint.
Verified both directions:
- `GET .../api/FindMyRegion?postalCode=L2N` -> 404, zero-length body
- `GET .../api/FindMyRegion?postalCode=L2N%205V5` -> 200
  `{"name":"Hamilton Niagara Haldimand Brant","map":"","site":"https://ontariohealthathome.ca/region/hamilton-niagara-haldimand-brant"}`
- Control (Burlington, known HNHB): `L7R 2M1` -> HNHB. Control (Mississauga): `L5B 3C2` -> Mississauga Halton.
- Negative controls: `ZZZ 9Z9` and `L2N 9Z9` (valid FSA, invalid LDU) BOTH return an empty body.
  => an invented postal code yields silence, not a wrong answer. Only real codes were used below.

### Router results — ALL TWELVE MUNICIPALITIES (run 2026-08-21)
Every postal code below is a REAL code taken from a first-party page I loaded (municipal office
addresses), except where noted. `HNHB` = the exact JSON
`{"name":"Hamilton Niagara Haldimand Brant","map":"","site":"https://ontariohealthathome.ca/region/hamilton-niagara-haldimand-brant"}`

| municipality | postal code | address it belongs to (source) | router JSON |
|---|---|---|---|
| Fort Erie | L2A 2S6 | Town Hall, 1 Municipal Centre Drive (forterie.ca contact page, 200) | HNHB |
| Grimsby | L3M 1P3 | West Lincoln Memorial Hospital, 169 Main St E (see note) | HNHB |
| Grimsby | L3M 1A1 / L3M 4E8 / L3M 5N9 | (LDU probes across the Grimsby FSA) | HNHB (all three) |
| Lincoln | L0R 1B1 (Beamsville) | Beamsville general delivery FSA/LDU | HNHB |
| Lincoln | L0R 1B8 | "Beamsville, ON L0R 1B8" — lincoln.ca/facilities (200) | HNHB |
| Lincoln | L0R 2C0 (Vineland) | Vineland | HNHB |
| Lincoln | L0R 1S0 (Jordan) | Jordan | HNHB |
| Niagara Falls | L2E 6X5 | City Hall, 4310 Queen Street (niagarafalls.ca, footer) | HNHB |
| Niagara-on-the-Lake | L0S 1T0 | Town Administration Bldg, 1593 Four Mile Creek Rd, Virgil (notl.com) | HNHB |
| Pelham | L0S 1E0 | Town of Pelham, 20 Pelham Town Square, Fonthill (pelham.ca) | HNHB |
| Port Colborne | L3K 3C8 | City Hall, 66 Charlotte St (portcolborne.ca footer, 200) | HNHB |
| St. Catharines | L2R 7C2 | City Hall, 50 Church St (stcatharines.ca contact page, 200) | HNHB |
| St. Catharines | L2N 5V5 | (LDU probe, north St. Catharines FSA) | HNHB |
| Thorold | L2V 4A7 | 3540 Schmon Parkway, PO Box 1044 (thorold.ca, 200) | HNHB |
| Wainfleet | L0S 1V0 | 31940 Highway #3, PO Box 40 (wainfleet.ca, footer) | HNHB |
| Welland | L3B 3X4 | Civic Square, 60 East Main St (welland.ca, 200) | HNHB |
| West Lincoln | L0R 2A0 (Smithville) | 318 Canborough St, Box 400 (westlincoln.ca, 200) | HNHB |
| West Lincoln | L0R 2J0 (Wellandport) | Wellandport | HNHB |

**FINDING: `oh_athome_region` DOES NOT SPLIT IN NIAGARA. All twelve are HNHB.**
This is the negative the brief asked me to test for, and it is a real negative, not an absence
of evidence: the three at-risk municipalities (Grimsby, Lincoln, West Lincoln — the Hamilton
end of the region) were each probed with 2–4 separate real codes and every one returned HNHB.

**Router-table gap worth recording, so nobody re-reads it as a boundary:**
- `L3M 0J5` (Grimsby Town Hall, 160 Livingston Ave — a NEW building) returned an EMPTY body.
- `L3J 1L3` (Lincoln Town Hall, 4800 South Service Rd, Beamsville) returned an EMPTY body, and
  so did every other L3J probe (`L3J 0S4`, `L3J 1P7`, `L3J 2C1`) — the whole L3J FSA is missing
  from the router's table. L3J is a recently-created FSA.
- `L3M 2A2` empty while `L3M 1A1`/`1P3`/`4E8`/`5N9` all answer.
=> The router keys on a table of REAL postal codes and returns an empty body for anything not in
it. **Silence is "code not in table", NOT "no region".** Grimsby and Lincoln are answered by
their older codes, which is why I chased them rather than reporting a split.

## The shared-with-Hamilton bodies — VERIFIED 2026-08-21

Niagara shares its DSO, its Passport agency and its home-care region with Hamilton, which this
project already covers. All three existing rows carry the literal token "Niagara" in their
catchment; **all three are confirmed correct, and each gained a detail we did not carry.**

### DSO — `loc_dsohnr` — CONFIRMED, and the Niagara direct line is real
`https://dsohnr.ca/contact-us/` — HTTP 200, full body read 2026-08-21. Verbatim:
> "Toll-Free Phone: 1-877-DSO-HNR4 / 1-877-376-4674 · Hamilton: 905-297-5604 · Brant:
> 905-512-0010 · **Niagara: 289-477-5305** · Haldimand, Norfolk, Six Nations, New Credit:
> 905-296-0104 · Email: info@dsohnr.ca · Address: 140 King Street East, Suite 4, Hamilton, ON,
> L8N 1B2 · TTY: 905-667-0672 · Toll-Free Fax: 1-844-777-6663 · Hours: Monday – Friday: 8:30 am
> – 4:30 pm"

**`289-477-5305` is verified as DSOHNR's Niagara direct line.** A Niagara family does not have to
go through the Hamilton regional line. The office ADDRESS is still Hamilton only (140 King St E)
— DSOHNR publishes no Niagara street address, so `dso_region` is Hamilton Niagara Region
(DSOHNR) for all twelve, with the Niagara direct-dial as the local affordance.

The same page also carries the **Niagara mobile crisis line: COAST Niagara 1-866-550-5205**
(distinct from COAST Hamilton 905-972-8338). Flagging for Phase B — this is a Niagara-specific
resource we do not currently carry.

### Home care — `loc_oh_athome_hnhb` — CONFIRMED, and the Niagara office has a postal code
`https://ontariohealthathome.ca/region/hamilton-niagara-haldimand-brant/` — HTTP 200, read
2026-08-21. Under "Hamilton Niagara Haldimand Brant Area Local Offices", four offices, verbatim:
- Hamilton — 211 Pritchard Road, Unit 1, Hamilton, ON, L8J 0G5
- **Niagara — 149 Hartzel Road, St. Catharines, ON, L2P 1N6**
- Haldimand-Norfolk / Brant — 195 Henry Street, Unit 4, Building 4, Brantford, ON, N3S 5C9
- Burlington — 440 Elizabeth Street, 4th Floor, Burlington, ON, L7R 2M1

**149 Hartzel Road, St. Catharines VERIFIED**, and the postal code **L2P 1N6** is new to us — our
existing row records the Niagara office in a note without one. Intake remains 1-833-515-1234
(auto-routes by calling location). Do NOT publish 1-866-790-4642 as intake — it is HNHB patient
relations, a correction already established in this project's Hamilton pass and reconfirmed here.

### Passport — `loc_passport_hn` — CONFIRMED, Niagara's Passport agency IS Passport HN
`https://passporthn.ca/` and `https://passporthn.ca/contact-us/` — both HTTP 200, read
2026-08-21. See "The Passport agency" section below.

## The Passport agency
**Hamilton Niagara Passport Funding Program ("Passport HN"), c/o Contact Hamilton.**
- Address: 140 King Street East, Suite 4, Hamilton, ON L8N 1B2 (the ONLY office — first-party
  pages publish no Niagara street address for Passport; the Hamilton office serves Niagara)
- Phone: Toll-free **1-866-288-9659**; local **905-529-5100**
- URL: https://passporthn.ca/
- Site self-describes as "Welcome to the Hamilton/Niagara Passport Funding Website!" and
  "Hamilton Niagara Passport Funding Program"; footer "© Copyright 2024 Contact Hamilton."
- **Direct extensions, new to us** (from /contact-us/, read 2026-08-21):
  - ext. **380** — approval-package help — approvals@passporthn.ca
  - ext. **381** — client support, AGENCY-administered funding — agencysupport@passporthn.ca
  - ext. **383** — client support, SELF-administered funding — clientsupport@passporthn.ca
- Its own routing, verbatim: "If you are not currently receiving Passport funding and are
  interested in applying for Passport Funding, please contact Developmental Services Ontario
  Hamilton-Niagara Region at 1-877-376-4674 or info@dsohnr.ca."
  => DSO first (eligibility), Passport HN second (the money). Same as Hamilton.

## Children's Treatment Centre
**Niagara Children's Centre** — 567 Glenridge Avenue, St. Catharines, ON L2T 4C2.
Reception 905-688-3550 · Toll-free 1-800-896-5496 · Referrals (Intake) fax 905-688-9181 ·
info@niagarachildrenscentre.com · https://www.niagarachildrenscentre.com/ (200, read 2026-08-21)
Self-description, verbatim: "supporting more than 5,900 children and youth in Niagara every year."
It also runs a **School Authority** — "individualized education and therapeutic programming in
small group settings to children and youth 4 to 21 years of age with multi-learning and physical
exceptionalities" — i.e. a Section 68 school authority inside the CTC. Worth a Phase B row; it is
a schooling option that is neither of the four boards.
NOTE: **Niagara is its own CTC catchment — it does NOT use Hamilton's Ron Joyce Children's Health
Centre as its CTC**, even though it shares DSO/Passport/home-care with Hamilton. Catchment
wording still being confirmed against the Centre's own "who we are" page.

### CTC catchment IN ITS OWN WORDS — settled
`https://www.niagarachildrenscentre.com/referrals` — HTTP 200, read 2026-08-21. Under
"General Eligibility", verbatim:
> "The child/youth is a resident of the **Regional Municipality of Niagara**. Programs/services
> are available from birth to age 21, depending on the specific program"

**The CTC catchment is exactly coextensive with the service area — all twelve municipalities,
no split, no shared catchment with Hamilton.** `ctc_name` = `Niagara Children's Centre` for all
twelve. This is a clean divergence from the DSO/Passport/home-care picture, which IS shared with
Hamilton — worth saying out loud in the row notes, because a Niagara family's adult-DD door is in
Hamilton while their child's treatment door is in St. Catharines.
The same page names Niagara's referral partners: **Pathstone Mental Health**, **Bethesda**,
Niagara Parents, Niagara Region Public Health (Healthy Babies Healthy Children), CAS. Bethesda is
already a row (`loc_bethesda`); **Pathstone Mental Health is not, and is Niagara's child/youth
mental-health lead — flag for Phase B.**

## The CMSM
**Niagara Region is the Consolidated Municipal Service Manager / Service System Manager for all
twelve municipalities.** Confirmed from its own Social Assistance page
(`https://www.niagararegion.ca/social-services/default.aspx`, 200, read 2026-08-21), which carries
the full CMSM signature at the regional tier: Ontario Works intake, discretionary benefits,
housing and homelessness / shelters, Community Services Offices, and (from the menu) "Child Care,
Assistance". Regional social-assistance line: **905-984-6900**.
Regional HQ: **1815 Sir Isaac Brock Way, Thorold, ON L2V 4T7** · 905-980-6000 ·
toll-free 1-800-263-7215. (Worth noting the regional seat is in **Thorold**, not St. Catharines.)
`cmsm` value for all twelve: `Niagara Region (Consolidated Municipal Service Manager / Service
System Manager)`.

### ⚠ A NEW VARIANT OF TRAP 5, measured here — pass this to the other areas
`niagararegion.ca` returns **HTTP 200 carrying a body whose `<title>` is
"Page not Found - 404 Error"** for any wrong path — including `/sitemap.xml`. Two different wrong
paths returned byte-identical 9,913-byte bodies. This is a sixth measured false-200 variant
alongside the four in the brief (chrome-only 200, Cloudflare interstitial, zero-byte, wp-json
shortcodes) and it is the most dangerous of them, because **the status says success and the length
is non-trivial.** Detection that worked: two different wrong URLs produced identical bodies
(`cmp` them), and the `<title>` said 404. The real paths are `/<section>/default.aspx`; use
`robots.txt` (which IS served, 1,106 bytes) to learn the section names, since sitemap.xml is fake.
Also note several MUNICIPAL sites in Niagara return a true HTTP 404 while still serving full site
chrome including the footer address — so in Niagara the status code is uninformative in BOTH
directions.

## School boards — all four, verified, uniform across all twelve
`school_boards` = `DSBN|Niagara Catholic DSB|CS Viamonde|CSC MonAvenir` for every municipality.

| | board | evidence (read 2026-08-21) |
|---|---|---|
| English public | **District School Board of Niagara (DSBN)** | dsbn.org/about, 200 — "the District School Board of Niagara"; board is named for and coextensive with the region |
| English Catholic | **Niagara Catholic District School Board (NCDSB)** | niagaracatholic.ca, 200 — footer: "Niagara Catholic District School Board, 427 Rice Road, Welland, ON L3C 7C1, Phone: 905.735.0240, Fax: 905.734.8828" |
| French public | **Conseil scolaire Viamonde** | csviamonde.ca/nos-ecoles/trouver-une-ecole, 200 — its own school list carries **"École élémentaire Franco-Niagara"** and **"École secondaire Franco-Niagara"** |
| French Catholic | **Conseil scolaire catholique MonAvenir** | cscmonavenir.ca/ecole/, 200 — see the eight Niagara schools below |

**MonAvenir's own list, with the municipality it prints beside each school** (this is the strongest
single artifact I found for a French board's Niagara footprint — the board publishes
`Municipalité : <name>` per school):
- École élémentaire catholique Immaculée-Conception — **St. Catharines**
- École élémentaire catholique Sainte-Marguerite-Bourgeoys — **St. Catharines**
- École élémentaire catholique Notre-Dame-de-la-Jeunesse — **Niagara Falls**
- École élémentaire catholique Saint-Antoine — **Niagara Falls**
- École élémentaire catholique du Sacré-Coeur — **Welland**
- École élémentaire catholique Saint-François-d'Assise — **Welland**
- École secondaire catholique Saint-Jean-de-Brébeuf — **Welland**
- École élémentaire catholique Saint-Joseph — **Port Colborne**

Caveat worth carrying: the two FRENCH boards are region-wide in ENTITLEMENT (a rights-holder
family anywhere in Niagara may enrol) but their BUILDINGS sit in only four of the twelve
municipalities — St. Catharines, Niagara Falls, Welland and Port Colborne. A family in Wainfleet,
West Lincoln or Grimsby has the right but not a local school. Do not write the four boards in a
way that implies four local buildings. MonAvenir HQ: 110 avenue Drewry, Toronto M2M 1C8,
416-397-6564 / 1-800-274-3764.

### Note on two boards' own postal codes (new detail)
NCDSB HQ is **427 Rice Road, Welland, ON L3C 7C1** — i.e. Niagara's English Catholic board is
headquartered in Welland, not St. Catharines, the same way the Region is seated in Thorold.

### ⚠ A real per-municipality affordance found in the DSBN contact page
`https://www.dsbn.org/contact` — HTTP 200, read 2026-08-21. Verbatim:
> "191 Carlton Street, St. Catharines, ON L2R 7P4 · Email: communications@dsbn.org ·
> **Phone: 905-641-1550 (for free local calling from Grimsby, West Lincoln, please call
> 905-563-0909)**"

Two things follow. First, a practical one: **a Grimsby or West Lincoln family should dial
905-563-0909, not 905-641-1550.** Second, a structural one worth carrying into the row notes —
**west Niagara (Grimsby / Lincoln / West Lincoln) is in a different local calling area from the
St. Catharines end of the region.** That is a telephone-exchange fact, NOT a service boundary,
and I want it on the record precisely so nobody later mistakes it for one: I tested those three
municipalities hard against the home-care router and they are HNHB like everywhere else. The
region is telephonically split and administratively whole.

DSBN head office: **191 Carlton Street, St. Catharines, ON L2R 7P4**, 905-641-1550.
DSBN's own school-name list independently corroborates a number of the everyday place names —
it carries Smithville, Stevensville, St Davids, Gainsborough, Caistor Central, Twenty Valley,
Jacob Beam (Beamsville), Lincoln Centennial, West Niagara, Greater Fort Erie, Prince of Wales
Thorold and Welland Centennial as school names.

### Where the CMSM actually has a counter — FIVE offices for TWELVE municipalities
`https://www.niagararegion.ca/social-services/work-locations.aspx?q=Community+Service+Office`
HTTP 200, real body, read 2026-08-21. The complete list as published:

| office | address | phone | hours |
|---|---|---|---|
| Administration | 1815 Sir Isaac Brock Way (Thorold) | 905-984-6900 | 8:30 a.m. – 4:30 p.m. |
| Fort Erie | 1264 Garrison Rd. Unit 12 | **905-354-3561** | 8:30 – 4:30 |
| Niagara Falls | 5853 Peer St. | **905-354-3561** | 8:30 – 4:30 |
| Port Colborne | 92 Charlotte St. | **905-734-7975** | 8:30 – 4:30 |
| St. Catharines | 234 Bunting Rd. | **905-641-9960** | 8:30 – 4:30 |
| Welland | 250 Thorold Rd. West | **905-734-7975** | 8:30 – 4:30 |

Two things the raw list does not say out loud but the numbers do:
1. **The phones pair up.** Fort Erie and Niagara Falls share 905-354-3561; Port Colborne and
   Welland share 905-734-7975; St. Catharines is alone on 905-641-9960. So there are effectively
   **three intake catchments**, not five offices — a family phoning "their" office reaches a
   shared desk. Worth knowing before we publish five numbers as if they were five doors.
2. **Seven of the twelve municipalities have NO Community Service Office at all** — Grimsby,
   Lincoln, West Lincoln, Wainfleet, Pelham, Niagara-on-the-Lake and Thorold (the HQ in Thorold
   is the administration office, not a walk-in service counter for those residents). The whole
   **west end of the region — Grimsby, Lincoln, West Lincoln — has no OW counter anywhere in it**,
   and it is also the end that is in a different local calling area. The nearest office to
   Grimsby is St. Catharines, roughly 30 km away.
   This is the single most useful per-municipality fact I found on the social-services side, and
   it is invisible from the Region's programme pages, which describe everything region-wide.
   `cmsm` is the same string for all twelve; **the access reality is not.**

## Delivery structure — and the transit answer, which is NOT the one the shape predicts

Two-tier. Niagara Region is the upper tier and the CMSM; twelve lower-tier municipalities.
**But the usual "region does social, city does transit and rec" default is wrong here in both
directions, and the transit half is wrong in an unusual way.**

### Conventional transit — REGIONAL, one operator, five route networks, and gaps
**Niagara Transit** (legal/brand: Niagara Region Transit, `nrtransit.ca`, © 2026 Niagara Transit)
is now the single operator. The consolidation of the former St. Catharines Transit, Niagara Falls
Transit and Welland Transit is DONE — there is one website, one customer-service line
(**1-833-678-5463**, Mon–Sat 7 a.m.–7 p.m., Sun/holidays 10 a.m.–6 p.m.), one fare system, one
board ("NT Board"), and one Public Advisory Committee.
Its own route menu (read 2026-08-21) is: **Regional Routes · Niagara Falls · St. Catharines and
Thorold · Welland · Fort Erie**, plus **Niagara Navigator** and **Microtransit**.
=> Fixed-route local networks exist in **Niagara Falls, St. Catharines, Thorold, Welland and Fort
Erie only**. The other seven — Grimsby, Lincoln, West Lincoln, Wainfleet, Pelham, Port Colborne,
Niagara-on-the-Lake — have **no local fixed-route network of their own**; they are served by
Regional Routes and/or on-demand Microtransit. Do not tell a family in Wainfleet to "take the bus."

### ⚠⚠ SPECIALIZED TRANSIT — the single most important finding in this area
`https://www.nrtransit.ca/specialized-transit/` — HTTP 200, real body, read 2026-08-21.
(Note the nav label is "Specialized" but the URL is `/specialized-transit/`; `/specialized/` 404s.)

Its own framing sentence, verbatim:
> "Niagara Transit offers various specialized transit services across different areas of Niagara.
> **A unique provider serves each area with varying operating hours and features.**"

So specialized transit is **regionally branded and coordinated under Niagara Transit, but
DELIVERED PER-MUNICIPALITY BY A DIFFERENT PROVIDER IN EACH.** There are twelve named services —
"Fort Erie Specialized", "Grimsby Specialized", "Lincoln Specialized", and so on for all twelve.
This is neither the Peel pattern (fully regional) nor the Halton pattern (fully municipal). It is
a **regional umbrella over twelve municipal deliveries.** Naming "Niagara Transit" alone as the
para-transit provider would be true-but-useless; the operating body, hours and features differ
per municipality and the page says so in its own first sentence.

**AND THE ENTITLEMENT ITSELF DIFFERS PER MUNICIPALITY.** Each municipality's block lists its
"Direct Service Zones". For SEVEN of the twelve the page adds an explicit sentence:

| municipality | can you take specialized transit WITHIN your own municipality? |
|---|---|
| Fort Erie | **YES** — Fort Erie is in its own zone list |
| Niagara Falls | **YES** |
| St. Catharines | **YES** |
| Thorold | **YES** |
| Welland | **YES** |
| **Grimsby** | **NO** — "You cannot travel within Grimsby." |
| **Lincoln** | **NO** — "You cannot travel within Lincoln." |
| **Niagara-on-the-Lake** | **NO** — "You cannot travel within Niagara-on-the-Lake." |
| **Pelham** | **NO** — "You cannot travel within Pelham." |
| **Port Colborne** | **NO** — "You cannot travel within Port Colborne." |
| **Wainfleet** | **NO** — "You cannot travel within Wainfleet." |
| **West Lincoln** | **NO** — "You cannot travel within West Lincoln." |

That table is quoted from the page, not inferred. **This is exactly the trap-2 divergence the
brief warned about, and it is severe**: a disabled resident of Grimsby can book door-to-door
specialized transit to St. Catharines or Niagara Falls, but the same service will not take them
to their own doctor across town. Seven of twelve municipalities — every one of them a town or
township without a fixed-route network — are in this position.

⚠ **UNRESOLVED, and I want it flagged rather than smoothed over.** I do NOT know what fills the
in-town gap in those seven. The most likely reading is that the page describes the INTER-municipal
specialized layer and each town's in-town trips are handled by that town's own on-demand service —
the Grimsby tab's image file is literally named `grimsby-ondemand.png`, which hints at exactly
that. But a filename is not a source. **Do not write "there is no in-town specialized transit in
Grimsby"; write what the page says and treat the in-town option as an open Phase B question.**
A second agent was researching this layer independently; see the cross-check note at the end.

Other first-party specialized-transit facts worth carrying: shared-ride; up to 60 minutes travel
time; 15-minute pick-up window; driver waits 5 minutes before a no-show; **accounts DEACTIVATE
after 24 months of non-use and require a new application with updated medical information**;
one-hour gap required between bookings; no destination changes in transit.

### The income-based fare subsidy — REGIONAL, and it is an Ontario Works product
`https://www.nrtransit.ca/fares/transit-benefit-pass/` — HTTP 200, read 2026-08-21.
**Niagara Transit Benefit Pass — a $50 monthly bus pass**, described as "a partnership between
**Niagara Region and Niagara Transit**."
- Eligibility: a Niagara resident who is either receiving **OW or ODSP**, or qualifies as
  low-income. Full-time post-secondary students are NOT eligible.
- **DATED FACT: "OW and ODSP recipients automatically qualify for the Niagara Transit Benefit Pass
  starting July 1, 2025."** ODSP recipients prove it with their monthly payment statement or
  MyBenefits; no separate income test.
- Low-income (non-OW/ODSP) applicants apply at **owbenefits.niagararegion.ca**, or phone
  **905-641-9960 ext. 6072**, fax 905-984-6759, or mail the **Ontario Works Discretionary Benefit
  Team, 234 Bunting Rd., St. Catharines, L2R 6Z4**.
- ⚠ Note 905-641-9960 is the **St. Catharines Community Service Office** number from the CMSM
  table above — the fare subsidy is administered by regional Ontario Works, not by transit.
- ⚠ **Reimbursement is not available**: "Requests for reimbursement for transit passes which have
  already been purchased are not an eligible item." Approval must precede purchase.
- Collection requires an IN-PERSON verification at the **St. Catharines or Welland bus terminal**
  (for the app option) or a Transit Benefit Pass outlet. **Only two terminals for twelve
  municipalities**, both at the eastern/central end — another west-Niagara access cost.
=> `income-based fare subsidy` = **REGIONAL for all twelve** (the Peel pattern), delivered jointly
by Niagara Region Ontario Works and Niagara Transit. No municipality runs its own.

### A disability benefit we do not carry — the Universal Support Person Pass
From the accessibility page, verbatim:
> "**Universal support person pass** — This pass is provided to those riders who require an
> attendant while riding on conventional or specialized transportation, **across the Niagara
> region**. Applicants must apply for the pass and have a medical professional confirm the
> requirement for a support person. **The support person rides for free and there is no charge for
> the pass.**"
Region-wide, covers BOTH conventional and specialized, free, medically gated. This is a real
Layer 1 row for Phase B and it is exactly the kind of thing a caregiver never finds on their own.

### Microtransit — on-demand, booked through the NT+ app
`https://www.nrtransit.ca/microtransit/` (200, read 2026-08-21). Fare **$3.50**, two hours of
unlimited transfers, children 12 and under free. Booked via the **Niagara Transit Plus (NT+)** app,
up to 7 days ahead — **or by phone on 1-833-678-5463 ext. 1 for people without a smartphone**
(carry that; it is the accessibility affordance). Vehicles include wheelchair-accessible vans.
Cancel at least 4 hours ahead.
⚠ **NAMING TRAP: "Niagara Transit Plus / NT+" is the MICROTRANSIT booking app, NOT the specialized
transit service.** They are different products with confusable names, and specialized transit
lives at `/specialized-transit/` with per-municipality providers. I nearly conflated them; anyone
reading a news headline about "Niagara Transit Plus" will too.
Dated corroboration that both are live and operating: a service notice titled "Niagara Transit
Plus Multimodal Issues", **dated 24 April 2026**, about Fort Erie and Niagara Falls microtransit
legs not showing bus connections in the app.

⚠ **Phone-number discrepancy to resolve before publishing**: every page's visible customer-service
number is **1-833-678-5463**, but the site's own embedded schema.org Organization block carries
`"telephone":"1-833-825-3678"`. Publish the visible one; flag the other.

### ⚠ Do not mistake this for residential snow clearing
`nrtransit.ca/rider-information/snow-clearing/` exists but is **BUS STOP** snow clearing — a
transit-operations page. It is not snow-clearing assistance for a disabled resident's driveway.
The residential question is still open per municipality (see below).

### ✅ CORRECTION to my own naming caution above — NT+ *IS* the specialized service
I flagged a possible naming trap between "Niagara Transit Plus" and specialized transit. Chasing
it settled the question the other way, and the settled version is the one to use.

Source: `niagara-transit-plus-specialized-eligibility-decision-appeal-form.pdf`, linked from the
specialized-transit page, retrieved as text via `r.jina.ai` (200). The PDF's own
`Published Time: Tue, 28 Apr 2026` — a dated first-party artifact, which is what the brief asked
for on the transit question. Verbatim:
> "**Niagara Transit Plus (NT+) provides specialized transit services for customers who, because
> of a disability, cannot consistently use conventional transit services.**"

So **NT+ is the umbrella brand for BOTH on-demand products** — the specialized (disability,
pre-approved) service and the general microtransit service, sharing one app and one phone tree.
Write "Niagara Transit Plus (NT+)" as the specialized transit service for all twelve
municipalities, with the per-municipality provider/hours caveat and the seven in-town exclusions
above.

**New first-party operational detail from that PDF** — this is the layer that is usually missing:
- **Niagara Transit — Specialized Transit Office, 8208 Heartland Forest Road, Niagara Falls, ON
  L2H 0L7.** A real street address for specialized transit; the site does not surface it.
- Apply / appeal online at **niagaratransit.ca** (this is a SECOND live domain that 301s to
  nrtransit.ca — both work, and the PDF cites the niagaratransit.ca one; note
  `www.niagaratransit.ca` does NOT resolve, only the bare host).
- Forms by email to **applications@niagaratransit.ca**, or phone **1-833-678-5463, option 1**.
- **APPEALS — an eligibility decision can be appealed, free, within 60 CALENDAR DAYS of the date
  on the eligibility decision letter.** Grounds: found ineligible, granted only *conditional*
  eligibility, or granted only *temporary* eligibility.
- The appeal panel is **three members: a third-party medical professional, a member of the Joint
  Accessibility Advisory Committee or an NT+ customer, and a Niagara Transit Plus representative**
  — an independent review under AODA 2005 and the Integrated Accessibility Standards.
Deadlines, appeal rights and the body that decides are exactly the operational facts a caregiver
needs and never gets from a landing page. Carry all of it.

## Per-municipality table

**Four columns are IDENTICAL across all twelve** and are stated once here rather than repeated:

| column | value for all twelve | confidence |
|---|---|---|
| `cmsm` | `Niagara Region (Consolidated Municipal Service Manager / Service System Manager)` | **high** |
| `dso_region` | `Hamilton Niagara Region (DSOHNR)` — Niagara direct line **289-477-5305** | **high** |
| `oh_athome_region` | `Hamilton Niagara Haldimand Brant (HNHB)` — Niagara office 149 Hartzel Rd, St. Catharines L2P 1N6 | **high** (router-tested per municipality) |
| `ctc_name` | `Niagara Children's Centre` | **high** (catchment quoted from the Centre) |
| `school_boards` | `DSBN\|Niagara Catholic DSB\|CS Viamonde\|CSC MonAvenir` | **high** |

The columns that genuinely vary are the alias sets and the six service-delivery facts. Those are
below, per municipality. Everything upper-tier is `Regional Municipality of Niagara`; the service
area string to write is `Regional Municipality of Niagara`.

**Service-delivery summary — who delivers what, across the twelve:**

| service | delivering body | varies by municipality? |
|---|---|---|
| conventional transit | **Niagara Transit** (regional) | **YES** — local networks only in Niagara Falls, St. Catharines, Thorold, Welland, Fort Erie; the other seven have Regional Routes / Microtransit only |
| specialized / para transit | **Niagara Transit Plus (NT+)** (regional brand) | **YES, twice over** — "a unique provider serves each area"; and 7 of 12 cannot travel WITHIN their own municipality |
| income-based fare subsidy | **Niagara Region (Ontario Works) + Niagara Transit** — Niagara Transit Benefit Pass, $50/mo | **NO** — regional, uniform |
| recreation fee assistance | **MUNICIPAL** — and only 3 of 12 have one | **YES, sharply** — Niagara Falls (two programmes), St. Catharines (FAIR), Welland (Wellness for All). The other nine have none; four of those refer residents to charities |
| property-tax relief | **Niagara Region** by-law 87-2001, **administered by your own town's Treasurer** | eligibility NO (uniform), counter YES (twelve). **Niagara Falls alone adds a second, mutually exclusive City deferral** |
| snow clearing assistance | **MUNICIPAL** — only 4 of 12 offer anything | **YES** — Fort Erie (windrow), Niagara Falls (windrow + sidewalk), St. Catharines (sidewalk only), NOTL (volunteers, not guaranteed). The other eight have none, two of them explicitly |

### Property-tax relief — REGIONAL RULES, MUNICIPAL COUNTER (settled)
`https://www.niagararegion.ca/government/budget-taxes/default.aspx` — 200, real body, read
2026-08-21. Under "Tax relief programs":

**"Low-income seniors and low-income disabled persons"** — an annual **deferral of all or part of
your property tax INCREASES** (note: increases, not the whole bill — do not overstate it).
Eligibility, verbatim:
> "65 years of age or older and in receipt of the monthly Guaranteed Income Supplement provided
> under Part II of the Old Age Security Act (Canada) **- or - Disabled and in receipt of on-going
> benefits under the Ontario Disability Support Program.**"
Plus: must own and occupy the property in Niagara as principal residence; **must have owned a
residential property in Niagara for one or more years preceding the application**; current taxes
only, not arrears, and taxes must be current; **eligibility must be re-established every taxation
year**; a successful assessment appeal can change the deferral amount.
> "**Applications for a tax year are to be submitted by February 28 of the following year.**"

And the structural line, verbatim:
> "To determine your eligibility to receive a property tax deferral, **contact the tax office of
> your local city / town.**"

=> `property-tax relief` is **one regional programme with uniform eligibility across all twelve,
administered at the twelve municipal tax offices.** So the ANSWER to "am I eligible" is the same
everywhere and the ANSWER to "who do I phone" is different in all twelve. Both halves matter.
The **ODSP branch** is the one that matters for this project's population (V1 serves care
receivers 65 and under) — this is a disability tax measure, not only a seniors one, and it is
easy to miss because the heading leads with seniors. **Deadline February 28, annually, and it
does not roll over.**

Two more from the same page, both worth Phase B rows:
- **"Homes built for people with disabilities"** — a PROVINCIAL property tax **exemption** for a
  portion of the assessed value of *new homes built to accommodate seniors and people with
  disabilities who would otherwise require care in an institution*. Historically only alterations
  or additions to existing homes were exempt; this extends it to new builds. Contact
  **1-866-296-6722** (the Assessment Office / MPAC). This is genuinely obscure and materially
  valuable to a family building or buying an accessible home.
- **Senior Homeowners' Property Tax Grant** — provincial, up to **$500** for low-to-moderate
  income seniors. Out of V1's population band but note it for the 65+ deferral.
- Charitable rebate: Council must rebate **at least 40%** of taxes payable by a charity, with
  discretion from 0–100% for charity-like organisations; also applied at the local municipal tax
  office. Relevant to disability non-profits, not to families directly.

## Sources — every URL I loaded myself, with what it returned
(The two sub-agents' sources are listed inside their sections below.)

**Ontario Health atHome postal router** — `https://hccss-prod-func.azurewebsites.net/api/FindMyRegion?postalCode=<full code>`
- 404 + zero-length for any bare FSA (L2A, L3M, L0R, L2E, L2G, L2H, L2J, L0S, L3K, L2M, L2N, L2P,
  L2R, L2S, L2T, L2V, L3B, L3C — all eighteen)
- 200 + JSON for real full postal codes; empty body for codes absent from its table
- 31 router calls in total, including controls

**Municipal sites** (all read for BODY, not status; several serve a true 404 with full site chrome)
- forterie.ca/pages/ContactUs — 200 — "Town Hall: 1 Municipal Centre Drive, Fort Erie ON L2A 2S6"
- grimsby.ca/en/contact-us.aspx — 404 body w/ chrome — "Town of Grimsby 160 Livingston Avenue Grimsby ON, L3M 0J5"
- lincoln.ca/contact-us — 200 — "4800 South Service Road Beamsville, ON L3J 1L3"
- lincoln.ca/facilities — 200 — "Beamsville, ON L0R 1B8"
- niagarafalls.ca/city-hall/contact/default.aspx — 404 body w/ chrome — "4310 Queen Street, Niagara Falls, ON, Canada, L2E 6X5"
- notl.com/contact — 404 body w/ chrome — "Town Administration Building 1593 Four Mile Creek Road P.O. Box 100 Virgil, ON L0S 1T0"
- pelham.ca/en/contact-us.aspx — 404 body w/ chrome — "Town of Pelham 20 Pelham Town Square P.O. Box 400 Fonthill ON L0S 1E0"
- portcolborne.ca — 200 — "© 2020 City of Port Colborne, 66 Charlotte St, Port Colborne ON, L3K 3C8"
- stcatharines.ca/en/contact-us.aspx — 200 — "City of St. Catharines 50 Church St., PO Box 3012, St. Catharines ON L2R 7C2"
- thorold.ca — 200 — "3540 Schmon Parkway, PO Box 1044, Thorold ON, L2V 4A7"
- wainfleet.ca/en/contact-us.aspx — 404 body w/ chrome — "31940 Highway #3 PO Box 40 Wainfleet, ON L0S 1V0"
- welland.ca — 200 — "City of Welland Civic Square, 60 East Main St., Welland, ON L3B 3X4"
- westlincoln.ca — 200 — "Township of West Lincoln 318 Canborough St. Box 400 Smithville, ON L0R 2A0"

**Niagara Region** (`niagararegion.ca` — serves a 404 BODY under HTTP 200 for wrong paths)
- /robots.txt — 200, 1,106 B, real — used to learn section names
- /sitemap.xml — 200 but FAKE (404 body) — do not trust
- / — 200 — links out to `https://www.nrtransit.ca/`
- /social-services/default.aspx — 200 real — CMSM signature, OW line 905-984-6900
- /social-services/work-locations.aspx?q=Community+Service+Office — 200 real — the five-office list
- /living/seniors/default.aspx — 200 real — LTC, assisted living, seniors community programs
- /living/accessibility/default.aspx — 200 real
- /government/budget-taxes/default.aspx — 200 real — the tax relief programmes
- /social-services/ontario-works.aspx, /housing-homelessness/default.aspx — enumerated, not read in full

**Niagara Transit** (`nrtransit.ca`; `niagaratransit.ca` 301s to it — bare host only, `www.` fails)
- / — 200 — nav + route structure
- /rider-information/accessibility/ — 200 — specialized vehicles, Universal Support Person Pass
- /fares/transit-benefit-pass/ — 200 — the $50 pass, eligibility, July 1 2025 auto-qualify
- /specialized-transit/ — 200 — the twelve per-municipality services + Direct Service Zones (`/specialized/` 404s)
- /microtransit/ — 200 — NT+ app, $3.50, phone booking on ext. 1
- /news/niagara-transit-plus-multimodal-issues/ — 200 — dated 24 April 2026
- /media/byqisncq/niagara-transit-plus-specialized-eligibility-decision-appeal-form.pdf via r.jina.ai — 200, Published Time Tue 28 Apr 2026 — NT+ = specialized; office address; 60-day appeal

**Shared bodies**
- dsohnr.ca/contact-us/ — 200 — the full per-area direct-dial list incl. Niagara 289-477-5305; COAST Niagara 1-866-550-5205
- ontariohealthathome.ca/ — 200 — region index
- ontariohealthathome.ca/region/hamilton-niagara-haldimand-brant/ — 200 — four offices incl. Niagara 149 Hartzel Rd L2P 1N6
- passporthn.ca/ — 200 — "Hamilton/Niagara Passport Funding Website"
- passporthn.ca/contact-us/ — 200 — extensions 380/381/383, local line 905-529-5100
- niagarachildrenscentre.com/ — 200 — address, phones, School Authority
- niagarachildrenscentre.com/sitemap.xml — 200 real — path enumeration
- niagarachildrenscentre.com/referrals — 200 — **the catchment sentence**
- niagarachildrenscentre.com/who-we-are — 200 — board/bio content only, no catchment statement

**School boards**
- dsbn.org/about — 200; dsbn.org/contact — 200 — HQ 191 Carlton St L2R 7P4; the Grimsby/West Lincoln line 905-563-0909
- niagaracatholic.ca/ — 200 — HQ 427 Rice Road, Welland L3C 7C1, 905.735.0240
- csviamonde.ca/nos-ecoles/ — 200; /nos-ecoles/trouver-une-ecole — 200 — Franco-Niagara elementary + secondary
- cscmonavenir.ca/ecole/ — 200 — eight Niagara schools with `Municipalité :` printed per school
- csviamonde.ca/wp-json/... — 404 (TYPO3, not WordPress — wp-json does not apply here)
- cscmonavenir.ca/sitemap.xml — 404 body

**Dead ends worth recording so they are not re-tried**
- hhsc.ca/west-lincoln-memorial-hospital — 404 direct; via r.jina.ai a 200 with no postal code in it
- grimsbypubliclibrary.ca/contact/ via r.jina.ai — 200 with an 82-byte EMPTY markdown body (a
  clean example of the brief's chrome-only false-200, seen through jina)
- lincoln.library.on.ca/hours-locations/ via r.jina.ai — **422** (this is the r.jina.ai failure the
  brief describes, hit here on an https inner scheme, so the 422 is not only a http:// artifact)

## Impacts on rows we already carry (for the Phase B / merge step)
- `loc_dsohnr` — catchment token "Niagara" CONFIRMED real. **Add the Niagara direct line
  289-477-5305** (we carry only the toll-free and the Hamilton direct). Add COAST Niagara
  1-866-550-5205 as the Niagara mobile crisis line.
- `loc_oh_athome_hnhb` — catchment CONFIRMED. **Add the postal code L2P 1N6** to the Niagara office
  (149 Hartzel Road, St. Catharines), which the row currently carries in a note without one.
- `loc_passport_hn` — CONFIRMED as Niagara's Passport administrator. **Add the local line
  905-529-5100 and extensions 380 / 381 / 383**, none of which we carry. Its `last_verified_date`
  is 2026-06-02, the oldest of the three — this pass re-verifies it to 2026-08-21.
- `loc_bethesda` — our note says Bethesda "serves the Hamilton area from a Niagara base" and rates
  MEDIUM on a Hamilton-local contact. **For Niagara it is a PRIMARY local provider, not an
  out-of-area one**, and Niagara Children's Centre names it as a referral partner. Its Niagara
  address should be sourced in Phase B and its confidence revisited for this area.
- **NOT a row yet, and should be: Pathstone Mental Health** — named by Niagara Children's Centre
  as a referral partner; Niagara's child/youth mental-health lead agency.
- **NOT rows yet, all first-party sourced above, all Niagara-wide:** Niagara Transit Plus (NT+)
  specialized transit incl. its 60-day appeal right · the Niagara Transit Benefit Pass ($50/mo,
  OW/ODSP auto-qualify since 2025-07-01) · the Universal Support Person Pass (free attendant
  travel, medically gated) · the Niagara Region low-income senior / ODSP property-tax deferral
  (Feb 28 deadline) · the provincial tax exemption for homes built to accommodate disability ·
  Niagara Children's Centre's Section 68 School Authority.

## Open questions from my own pass (superseded by the consolidated list at the end)
1. **What fills the in-town specialized-transit gap in the seven municipalities that "cannot
   travel within" themselves** (Grimsby, Lincoln, NOTL, Pelham, Port Colborne, Wainfleet, West
   Lincoln). The exclusion sentence is quoted first-party and is certain; the remedy is not. A
   filename (`grimsby-ondemand.png`) hints at a local on-demand service but that is not evidence.
   **This is the highest-value open question in the area** and should be Phase B's first call to
   1-833-678-5463.
2. **The identity of the "unique provider" per municipality** for specialized transit. Niagara
   Transit states one exists per area but names none, and publishes only the central number
   1-833-678-5463 (option 1). No per-municipality booking line was found.
3. **The two Niagara Transit phone numbers** — visible 1-833-678-5463 vs schema.org 1-833-825-3678.
   I did not establish what the second one is. Publish the first.
4. **Whether the L3J FSA (Beamsville/Lincoln) and L3M 0J5 (Grimsby town hall) gaps in the Ontario
   Health atHome router are a data-staleness artifact or something else.** The home-care ANSWER for
   those two municipalities is settled (HNHB, via multiple other real codes), so nothing downstream
   is blocked — but the router will silently fail for a Lincoln family who types their own new
   postal code, and that is worth knowing if we ever call this API in production.
5. **Recreation fee assistance and residential snow-clearing assistance per municipality** —
   delegated to a sub-agent; see its section. Where that section is silent for a municipality,
   treat it as unknown, not as absent.

### The fifth schooling option — Niagara Children's Centre School Authority
`https://www.niagarachildrenscentre.com/contactschoolauthority` — 200, read 2026-08-21.
It is a real, separately-governed school, not a programme inside the Centre: it has its own
**School Board Trustees**, **School Council**, strategic priorities, financial statements,
careers, **School Applications** and staff directory, and **its own phone line 905-688-1890**
(distinct from the Centre's reception on 905-688-3550).
- General school inquiries — School Secretary, **905-688-1890 ext. 231**,
  schoolsecretary@niagarachildrenscentre.com
- **Admission / transition inquiries — Special Education Consultant, 905-688-1890 ext. 232** —
  this is the door for a family asking "can my child go here?"
- A Principal is listed.
Per the main site it provides "individualized education and therapeutic programming in small
group settings to children and youth 4 to 21 years of age with multi-learning and physical
exceptionalities."
**Why this matters for Layer 1:** a Niagara family choosing a school has FIVE options, not four,
and the fifth is the one relevant to a child with significant physical and learning disabilities.
`school_boards` lists four boards because that is what the column means; the School Authority
should be carried as a local resource so it can be surfaced alongside them. (Prefer the
role-based extensions and addresses over the named individuals, which will churn.)

### Snow clearing — one municipality settled first-party, as a VERIFIED ABSENCE
I spot-checked Grimsby myself (it is one of the seven with no in-town specialized transit, so the
stakes are highest there). `https://www.grimsby.ca/living-in/roads-and-sidewalks/snow-removal/` —
HTTP 200, real body, read 2026-08-21. Verbatim:
> "Road snow pushed by the plow into your driveway cannot be avoided. **The Town will not clean
> off snow from your driveway entrance. If you have a medical condition, please contact family,
> neighbours, or contractors that are able to assist with snow removal.**"

**Grimsby operates NO windrow-clearing or snow-removal assistance programme for residents with a
disability or medical condition, and says so explicitly**, directing them to family, neighbours or
private contractors. This is a *verified absence* — a first-party statement of policy, not a
failed fetch — and it is the right kind of answer to give a caregiver, because the useful reply is
"there is no programme, here is what people actually do" rather than silence.
Grimsby's own site carries no transit page at all (only a "Transportation" page under Living In),
consistent with transit having moved to the Region.

⚠ **Do not generalise this to the other eleven.** Grimsby's explicit "no" is evidence about
Grimsby. The remaining eleven were delegated; where the sub-agent section below is silent, the
answer is unknown, not "no".

### St. Catharines — the opposite pole from Grimsby, and the divergence is now MEASURED
St. Catharines publishes a whole **"Disability Assistance Programs"** section that has no
counterpart in Grimsby. Index page (200, read 2026-08-21):
`https://www.stcatharines.ca/community-services-and-supports/disability-assistance-programs/`
> "At the City of St. Catharines, we are committed to providing supports to individuals with
> disabilities. Review the eligibility requirement and learn how to apply to each program:
> **Boulevard Grass Cutting Service · Payment Extension Program · Property Tax Deferrals for
> Homeowners · Snow Removal Program**"
City contact for all of them: 50 Church St., PO Box 3012, St. Catharines ON L2R 7C2 ·
CitizensFirst@stcatharines.ca · **905.688.5600** · TTY: type 711.

**Snow Removal Program** (200, read 2026-08-21) — and read the exclusions before quoting it:
> "The program includes the removal of snow from **City sidewalks that border the home** of an
> eligible individual with a disability… **Applications are due annually by November 30**…
> You will need a **statement of physician** from your family doctor to apply."
Eligibility, verbatim: have a disability that in your physician's opinion makes you incapable of
carrying out snow removal; **have no person who is physically capable of carrying out snow removal
living in your home**; reside in a single family, semi-detached or duplex dwelling **in the city's
urban area, and be the OWNER** of it; sign a waiver of claims.
> "The program does **not** include the removal of snow from: **Windrows created by the snowplow ·
> Driveways or walkways leading to your home**"

⚠ **The nuance that would otherwise produce a wrong answer:** St. Catharines clears the SIDEWALK,
not the driveway or the windrow. Grimsby explicitly declines to clear the windrow. **Neither
municipality solves the problem a caregiver actually describes** ("the plough buried the end of
the driveway and my mother can't get her wheelchair out"). Saying "St. Catharines has a snow
removal programme" without the exclusion list would send a family to an application that cannot
help with the thing they asked about. Also note it **excludes renters** (owner-occupier only) and
**excludes the rural area** (urban area only).

**Fee Assistance in Recreation (FAIR)** (200, read 2026-08-21) — St. Catharines' recreation fee
assistance, and a well-specified one:
- **50 per cent subsidy** on: all registered pre-school / child / youth / teen programs; all
  registered adult programs; **an individual swim pass for up to 12 months**; an **Older Adult
  Centre Membership**.
- Criteria: live in the City of St. Catharines, and have a **household income below the BEFORE-TAX
  Low Income Cut-off (LICO)** for your family size.
- Apply with: the FAIR form, proof of residency (driver's licence, property tax bill or utility
  bill), and **last year's CRA Notice of Assessment for each adult in the household**.
- Submit to **fair@stcatharines.ca**, or in person at City Hall (50 Church St.), Kiwanis Aquatics
  Centre (425 Carlton St.) or Seymour-Hannah Sports and Entertainment Centre (240 St. Paul St. W.).
- **"We will contact you within two weeks of receiving your application."**
- Note it is an INCOME test, not a disability test — a disabled resident qualifies via income, not
  via disability. That matters for how we phrase eligibility.

**So trap 2 is confirmed at the extremes, first-party, both directions:**
Grimsby publishes an explicit refusal and no disability-assistance suite; St. Catharines publishes
a four-programme suite plus FAIR. **No regional page states either fact.** The ten municipalities
in between were delegated — see the sub-agent section.

---

# The six services, per municipality (sub-agent 1 result, merged)

**Declared sub-agent #1** — asked: for each of the twelve, which body delivers conventional
transit · specialized transit · the income-based fare subsidy · recreation fee assistance ·
property-tax relief · snow clearing assistance; establish the current transit-consolidation state
from dated first-party sources; append "Ontario" to every search; never let a regional page answer
a municipal question; no sub-agents of its own. ~50 tool calls, **4 WebSearch — did NOT exhaust
the budget.**

**Cross-check against my own independent reads: it agrees on every point we both touched** — the
"You cannot travel within X" set of seven, the Grimsby snow refusal (verbatim identical quote),
St. Catharines FAIR and the sidewalk-only snow programme with its Nov 30 deadline, the $50 Benefit
Pass with the 2025-07-01 OW/ODSP auto-qualify, NT+ as the specialized service, and the regional
tax deferral with municipal intake. Two independent paths, same answers. Confidence is high.

## What it adds that I did not have

**The operator and the corporate vehicle.** The body is the **Niagara Transit Commission** (public
brand *Niagara Transit*), created by Regional Council **27 May 2022**. Specialized transit is
operated under contract by **Voyago (Transdev Canada)** — contract awarded **21 May 2024**,
$14,975,908 incl. HST, term **1 Jul 2024 – 31 Aug 2026**, one-year extension option (NTC Specialty
Service Contract Award Report, `pub-ntc.escribemeetings.com/filestream.ashx?DocumentId=275`).

**Dated consolidation timeline** (all nrtransit.ca first-party unless noted):
| date | event |
|---|---|
| 27 May 2022 | Regional Council creates the Niagara Transit Commission; board seats all 12 municipalities |
| **1 Jan 2023** | consolidation live — Niagara Region Transit + Niagara Falls Transit + St. Catharines Transit + Welland Transit + Fort Erie Transit become one operator |
| **1 Mar 2024** | NRT assumes **Chair-A-Van** (Niagara Falls specialized) from **St. John Ambulance** after 45 years — the last municipal specialized service to move |
| 21 May 2024 | Voyago specialty-services contract awarded |
| 2 Jul 2024 | NRT OnDemand + Niagara Specialized Transit + FAST unified under one contract; booking moves to the NT+ app; customer service brought in-house |
| 12 Mar 2025 | rebrand to **"Niagara Transit — We're Going Your Way"**, retiring the five legacy brands |
| **1 Jul 2025** | OW/ODSP recipients auto-qualify for the $50 Benefit Pass |
| 10 Feb 2026 | NT+ permits child restraint systems on the Voyago service (confirms Voyago is the current operator) |
| 26 Apr 2026 | NT+ **expands in Niagara Falls beyond the urban boundary** (Mon–Sat 6 a.m.–midnight; Sun/hol 7 a.m.–9 p.m.) |
| 27 Apr 2026 | **Route 751 Fort Erie Community Bus** launches (first change under the 10-Year Investment and Growth Strategy) |
| 3 May 2026 | Morrison Dorchester Hub counter closes, Niagara Falls |
| 31 Jul 2026 | *"Grimsby hasn't had fixed bus service before"*; a St. Catharines→Winona/Grimsby GO line sought **for 2027** |

**⚠ TIME-SENSITIVE:** the Voyago contract term ends **31 Aug 2026 — ten days after this pass**.
No first-party extension or re-award notice was found. Continuity is likely (the extension option
exists and Feb 2026 notices still name Voyago) but **this must be re-checked within weeks**, and
nothing we publish should name Voyago to a family.

## The per-municipality grid

Legend: **CT** conventional transit · **ST** specialized · **FS** fare subsidy · **REC** recreation
fee assistance · **TAX** property-tax relief · **SNOW** snow-clearing assistance.
FS is **the Niagara Transit Benefit Pass ($50/mo, Region + Niagara Transit) in all twelve** — no
municipality runs its own, so it is not repeated below.
ST is **Niagara Transit Plus (NT+) in all twelve**; the only variable is whether you may travel
WITHIN your own town.
TAX is **the Region's By-law 87-2001 deferral in all twelve** (Fort Erie's page cites 96-2006;
both numbers appear), applied to the **Municipal Treasurer of your own town**, **deadline Feb 28**,
deferring the year-over-year increase above $200, accumulated deferral capped at 50% of CVA.

| | CT | ST within own town | REC | SNOW |
|---|---|---|---|---|
| **Fort Erie** | ✅ Route 751 Community Bus (launched 27 Apr 2026), interlined with regional Rte 22 | ✅ YES (former FAST folded in) | ❌ none found | ✅ **Driveway Snow Windrow Clearing Program** |
| **Grimsby** | ❌ none — no route has ever served it | ❌ **NO** | ❌ none found | ❌ **explicit refusal** |
| **Lincoln** | ❌ none (microtransit only) | ❌ **NO** | ❌ none — points to Jumpstart / KidSport | ❌ pilot **discontinued** |
| **Niagara Falls** | ✅ 100-series + 6 regional routes | ✅ YES (ex Chair-A-Van) | ✅ **TWO** City programmes | ✅ **Sidewalk and Windrow Assistance** (pilot) |
| **Niagara-on-the-Lake** | ~ regional 40/45/34 to Glendale only | ❌ **NO** | ❌ none found | ~ **volunteer matching**, not a service |
| **Pelham** | ❌ none (microtransit only) | ❌ **NO** | ❌ none — refers to **Pelham Cares** | ❌ none |
| **Port Colborne** | ✅ regional Rte 25 only | ❌ **NO** | ❌ none found | ❌ none |
| **St. Catharines** | ✅ 300/400-series + 6 regional | ✅ YES | ✅ **FAIR** | ✅ **sidewalks only** |
| **Thorold** | ✅ shares the St. Catharines network | ✅ YES (ex Thorold Paratransit) | ❌ none found | ❌ none |
| **Wainfleet** | ❌ none (microtransit to Welland) | ❌ **NO** | ❌ none found | ❌ none |
| **Welland** | ✅ 200-series + 5 regional | ✅ YES | ✅ **Wellness for All** | ❌ none |
| **West Lincoln** | ❌ none — *"Niagara Region Transit does not provide local transportation within West Lincoln"* | ❌ **NO** | ❌ none — refers to **YMCA Helping Hands** | ❌ **explicit refusal** |

**Only THREE of twelve municipalities run a recreation fee-assistance programme** (Niagara Falls,
St. Catharines, Welland) and **only FOUR offer any snow help at all** (Fort Erie, Niagara Falls,
St. Catharines, and NOTL's volunteer matching). This is the divergence trap 2 predicted, and it is
much sharper than the transit picture.

### The four snow programmes, and what each actually clears — they are NOT interchangeable
- **Fort Erie — Driveway Snow Windrow Clearing Program.** Clears **the windrow**. For *"people with
  physical disabilities or medical conditions who cannot clear the windrow on their own"*; Nov 1 –
  Mar 31; **no non-disabled person may live at the address**; GIS or Low Income Measure.
  vschultz@forterie.ca, 905-871-1600 x2467. **This is the only pure windrow programme in Niagara.**
- **Niagara Falls — Sidewalk and Windrow Assistance Program.** Clears **BOTH** windrow and sidewalk
  — the most complete in the region. New **pilot for the 2026–2027 winter**; 65+ with GIS **or** a
  person with a disability receiving **ODSP**; owner-occupied single/semi/duplex only (no condos or
  high-rises); triggered at ~8 cm; pre-qualified contractors. ⚠ **the 2026-27 application period is
  CURRENTLY CLOSED.** Separately, a **Sidewalk Snow Clearing By-law** adopted 4 Feb 2025 comes
  **into force 1 Oct 2026**, putting sidewalk clearing on residents within 24 hours.
- **St. Catharines — Snow Removal Program.** Clears **the CITY SIDEWALK only**; windrows,
  driveways and walkways explicitly excluded. Physician's statement; **Nov 30 deadline**.
- **NOTL — Volunteer Talent Bank snow shovelling.** Not a service and not means- or
  disability-tested: *"A willing volunteer will contact you directly"*, and the Town states
  *"assistance cannot be guaranteed."* 905-468-3266 ext. 0.
=> A caregiver asking "who will clear the end of my mother's driveway?" gets a YES only in **Fort
Erie and Niagara Falls**. Everywhere else the honest answer is no, or a maybe from a volunteer.

### The three recreation programmes
- **Niagara Falls — TWO.** (a) **Municipal Fee Assistance Program**: 50% off registered City
  programs for children 17 and under, up to four per year, plus a **free family Activity Pass** for
  open swims and public skates; household income below federal **LICO** (2024 before-tax, 1 person
  $26,759 … 7+ $70,815); **apply by end of January**, subsidy year May–April. (b) **Activity
  Subsidy Fund** (formerly the ALiVE Fund), policy RCF-RC-1, **last revised 15 Mar 2026** — funds
  soccer, baseball, music, dance, skating; **excludes school sports, summer camps and gym
  memberships**; requires a **Confirmation of Financial Needs form from a social service agency**
  (FACS, Community Living, Project SHARE, ODSP).
- **St. Catharines — FAIR.** (details above, from my own read.)
- **Welland — Wellness for All.** *"an assistance program helping those with limited financial
  resources to participate in quality recreation and culture programs"*; Welland resident;
  demonstrate financial limitation; **funding must be available in the applicant's age bracket**;
  application form **plus a follow-up interview**. Donation-funded, **matched dollar for dollar by
  the City**. ⚠ *"Grants cannot be awarded in conjunction with other subsidy programs."*
  recreation@welland.ca, 905-735-1700 x4000. Also routes to KidSport Niagara (≤18) and Jumpstart
  (4–18, via **The Hope Centre**).
- Charity fallbacks named on municipal pages elsewhere: **KidSport Niagara · Canadian Tire
  Jumpstart · YMCA of Niagara "Helping Hands" · Pelham Cares**.

### Tax — the local wrinkles
- **Niagara Falls is the only municipality with a SECOND, City-run deferral**, and the two are
  **mutually exclusive**: *"Choose one program when you apply because you cannot apply to both in
  the same tax year."* City programme: **$500/yr, max 10 years, cap $5,000**, GIS or **ODSP**,
  applications **Aug 1 – Oct 31** (note: a different window from the Region's Feb 28), mandatory
  pre-authorized payment plan, **$150 one-time discharge fee**. Also a **$102 water rebate for
  GIS/ODSP TENANTS** — rare, because it reaches non-owners.
- **Lincoln** additionally offers **Compassionate Relief Due to Sickness or Extreme Poverty**
  (application to the **Assessment Review Board**, deadline Feb 28 of the following year).
- **Fort Erie** additionally runs a **Seniors Utility Relief Fund (SURF)** — $140/yr credit to a
  water account, 65+ and receiving GIS.
- **Welland** additionally runs a water/wastewater **low-income senior rebate** ($531/yr credit;
  65+, GIS, owner ≥1 yr, ≤100 m³/yr, **apply by May 1**) and a **Special assistance program**
  through **The Hope Centre** (905-788-0744 x221) alongside the Niagara Region Emergency Energy Fund.
- ⚠ **NOTL, Pelham, Thorold and Welland do NOT advertise the regional deferral on their own tax
  pages at all**, though all four are named on the Region's application form. A resident of those
  four reading only their town's website would never learn the programme exists. **This is a
  proactivity opportunity: for those four we know something their own municipality does not tell
  them.**

### Stale municipal pages — do NOT ingest their details
- **Lincoln's transit page** still describes "NRT OnDemand", "uLinc has been discontinued",
  ridewithvia contacts and **2022-era fares** ($3 within Lincoln / $6 elsewhere).
- **Wainfleet's transit page** still reproduces the **January 2023** launch announcement verbatim.
- **Lincoln's "Affordable Access" page** still lists **ProKids** as live; it is not.
- **Thorold's specialized page** still carries legacy eligibility wording ("unable to board a
  regular bus… or walk 175 metres") though it routes applications correctly.
- **The Region's own Niagara Kids Benefit page** (`/social-services/discretionary-benefits/kids.aspx`)
  now returns a 404 body. ProKids (Region + YMCA of Niagara) was rebranded the **Niagara Kids
  Benefit** and moved to the Region on 1 May 2023; reporting says it ended 31 Dec 2023, but **no
  first-party dated wind-down notice was found — treat "no regional recreation subsidy" as MEDIUM
  confidence.**

### Application intake points worth carrying
- Specialized transit applications in person: **St. Catharines Downtown Terminal, 70 Carlisle St**
  and **Welland Transit Terminal, 160 E Main St**. By email: applications@niagaratransit.ca
  (Thorold's page gives applications@nrtransit.ca and 1-833-678-5463 **opt 2 → 1**).
- **Port Colborne City Hall (66 Charlotte St, 1st floor, Mon–Fri 8:30–4:30)** sells microtransit,
  10-ride and monthly passes (cash/debit/cheque) — a **sales counter, not a subsidy**, and City
  Hall is a designated NT+ hub.

### Sub-agent 1's open items (carried forward, not resolved)
1. Voyago contract expiry 31 Aug 2026 — no extension/re-award found.
2. Whether the seven "no recreation fee assistance" findings are true absences or merely
   unpublished. Verified by full sitemap enumeration (260–717 URLs each), keyword grep, and
   link-scans of every recreation landing page — but these sites use **client-side Google
   Programmable Search**, so no server-side site search was possible. **Strong, not certain**;
   a phone call to each recreation office would settle Fort Erie, Grimsby, Port Colborne, Thorold
   and Wainfleet.
3. The Niagara Kids Benefit end date (no first-party artifact).
4. Whether NOTL, Pelham, Thorold and Welland process Region tax-deferral applications in practice.
5. Whether "Chair-A-Van" survives as an internal name (no explicit retirement notice found).
6. 500-series route numbers could not be attributed to a named network.

---

# Aliases — `former_municipalities` and `everyday_names` (sub-agent 2 result, merged)

**Declared sub-agent #2** — asked: for each of the twelve, produce set A (former incorporated
municipalities — excluding police villages, which had no corporate existence) and set B (everyday
names people type), **each with its own separate source URL and a verbatim quote**; name plainly
every set it could not source; append "Ontario" to every search; no sub-agents of its own.
**~62 tool calls, 6 WebSearch — did NOT exhaust the budget.**

## The spine that makes set A checkable
`https://www.niagararegion.ca/about/history.aspx` — the Region's own history page. Verbatim:
> "Niagara Region is the successor government to the former counties of Lincoln and Welland
> created in the late 1860s… On June 26, 1969, the provincial legislature enacted The Regional
> Municipality of Niagara Act. On Jan. 1, 1970, **12 area municipal governments and one regional
> government replaced the two counties and 26 municipal structures.**"

It carries a table, **"26 original municipalities in 1966"**: Beamsville, Bertie Township, Caistor,
Chippawa, Clinton, Crowland, Crystal Beach, Fonthill, Fort Erie, Gainsborough, Grimsby, Grimsby
North, Grimsby South, Humberstone, Louth, Niagara, Niagara Falls, Pelham, Port Colborne, St.
Catharines, Thorold, Township of Niagara, Township of Thorold, Wainfleet, Welland, Willoughby.

This is a **negative check as well as a positive one** — a name absent from the 26 was not an
incorporated municipality, which is how Ridgeway, Smithville, Virgil, St. Davids, Queenston,
Fenwick and Port Robinson were correctly kept OUT of set A and put in set B. That is the right
handling of the police-village rule the brief calls out.

## The twelve

**1. Fort Erie** — A: Town of Fort Erie · Village of Crystal Beach · **Township of Bertie**.
Source: Town OP consolidation Sept 2021 §11 — *"In 1850 Bertie Township was incorporated… In 1970
it was amalgamated with the Town of Fort Erie and the Village of Crystal Beach becoming the Town of
Fort Erie as it exists today."* **Ridgeway deliberately excluded** (absent from the 26).
B: Fort Erie (Old Town) · Crystal Beach · Ridgeway · Thunder Bay · Stevensville · Douglastown ·
Snyder · Bridgeburg · Black Creek · Point Abino · Crescent Park · Gilmore · Bowen · Kraft.
Source: same OP §4.7 — *"four urban areas… The largest urban area is the Old Town of Fort Erie…
The next largest urban area is the Crystal Beach, Ridgeway, and Thunder Bay area… The remaining
two urban areas are Stevensville and Douglastown."* · *"The Hamlet of Snyder…"*
**A high · B high** (last four are neighbourhood-plan names — medium).

**2. Grimsby** — A: **Township of North Grimsby** (merged into the pre-existing Town of Grimsby).
Source: Region 26-table ("Grimsby", "Grimsby North") + The Canadian Encyclopedia — *"First
incorporated as a town in 1921, it was reincorporated in 1970 after it merged with the township of
North Grimsby."* ⚠ **NOT sourced from grimsby.ca** — the Town's own history page stops at *"The
Village of Grimsby was incorporated in 1876 and became a town in 1922"* and never mentions North
Grimsby. B: Grimsby Beach · Grassie · Kemp and Mountain Road (hamlet).
Source: Town OP Nov 2025 §2.3.3.1 — *"Two hamlets exist… the Kemp and Mountain Road Hamlet…
and the Grassie Hamlet…"* **A medium (off-domain) · B LOW — SEE THE GAP LIST.**

**3. Lincoln** — A: **Town of Beamsville · Township of Clinton · Township of Louth**.
Source: lincoln.ca/careers-volunteering-0/who-we-are — *"The Town of Lincoln came into existence on
January 1, 1970, amalgamating the Town of Beamsville, with the Townships of Clinton and Louth."*
(Louth was SPLIT — its eastern part went to St. Catharines.)
B: Beamsville · Vineland · Vineland East · Vineland Station · Jordan · Jordan Station · Jordan
Harbour · Campden · Prudhommes · Tintern · Rockway · Bartlett · Cave Springs.
Source: Town OP §1.5 — *"The Urban Area comprises… Beamsville, Vineland, Vineland East,
Prudhommes, Jordan, Jordan Station and Campden."* + §2.2.1 on Tintern. **A high · B high**

**4. Niagara Falls** — A: Village of Chippawa · Township of Willoughby · part of Township of
Crowland; earlier Township of Stamford (1963) and the villages of Elgin and Clifton (1856/1881).
Sources: City history page — *"Originally called Elgin, the area merged with Clifton in 1856 before
becoming Niagara Falls in 1881. The city was officially incorporated in 1904 and expanded in 1963
after merging with Stamford Township."* · Niagara Falls History Museum — *"the Township of
Willoughby was amalgamated with the City of Niagara Falls…"* · City OP repeatedly reads *"Former
Township of Willoughby, now in the…"* and *"Former Township of Crowland."*
⚠ **Chippawa is sourced only indirectly**, via the Region's 26→12 table.
B: Chippawa · Stamford · Drummondville · Clifton Hill · Fallsview · Lundy's Lane · Willoughby ·
Montrose · Elgin · Crowland. Source: City OP — *"The Chippawa Satellite District shall function as
a historical village…"* + its named nodes (Downtown, Drummondville, Stamford, Morrison/Dorchester).
**A medium-high · B high**

**5. Niagara-on-the-Lake** — A: **Town of Niagara · Township of Niagara · easterly portion of the
Township of Grantham (1961)**. Source: Town OP p.1 — *"It comprises the whole of the former Town of
Niagara and the former Township of Niagara and the easterly portion of the former Township of
Grantham (January 1, 1961) all in the former County of Lincoln…"*
B: Old Town (Niagara) · Virgil · St. Davids · Queenston · Glendale · Homer · McNab.
Source: same OP — *"The municipality consists of five urban communities: Virgil, St. Davids,
Queenston, Glendale and the Old Town of Niagara, all in an agricultural setting."* + Appendices 8–9
on Homer and McNab. **A high · B high** — the cleanest pair in the area.

**6. Pelham** — A: **Township of Pelham · Village of Fonthill · a small part of the Township of
Thorold**. Source: Pelham Historical Society — *"1970 – Township of Pelham, the Village of Fonthill
and a small part of the Township of Thorold adjacent to Fonthill merged to form the Town of
Pelham."* ⚠ **Fenwick correctly EXCLUDED from set A** — the same source records *"1920 Fenwick
became a Police Village"*, and a police village had no corporate existence. Fonthill WAS a police
village from 1915 but was genuinely incorporated as a village in 1922, so it qualifies. **This is
the police-village rule applied exactly as the brief specifies, on the one municipality in Niagara
where it actually bites.**
B: Fonthill · Fenwick · Ridgeville · North Pelham · Effingham · Pelham Centre · Pelham Corners ·
Pelham Union · South Pelham · St. Johns · Riceville · Chantler. Sources: the Historical Society's
crossroads list + the OP's "Schedule A1 Fonthill Settlement Area" / "Schedule A2 Fenwick Settlement
Area". (Brown's Bridge, Cook's Corners, Osborne's Corners, Reilly's Bridge and Sanderson's Corners
were dropped as historical crossroads nobody types — correct call.) **A high · B high**

**7. Port Colborne** — A: **Town of Port Colborne · Township of Humberstone**. Source: City OP §3.6
— *"…historic core areas and central business districts of the former Town of Port Colborne and
Township of Humberstone."* B: Humberstone · Bethel · Gasline · Sherkston (incl. Sherkston Shores).
Source: same OP Hamlet designation — *"These areas represent clusters known historically as;
Bethel; Gasline; and Sherkston."* **A high · B high**

**8. St. Catharines** — A: **Town of Merritton · Village of Port Dalhousie · Grantham Township**
(all 1961) · **Louth Township** (1970). Source: City history page — *"The Town of Merritton, Village
of Port Dalhousie and Grantham Township were all incorporated as part of St. Catharines in 1961. In
1970… Louth Township on the west side of the city was amalgamated, extending the city's boundary to
Fifteen Mile Creek."* B: Merritton · Port Dalhousie · Grantham · Louth · Power Glen · Martindale ·
Lakeport · Vansickle · Glendale · St. Andrew's · St. George's · St. Patrick's.
Source: the City's six WARDS (Merritton, St. Andrew's, St. George's, St. Patrick's, Grantham, Port
Dalhousie) + heritage conservation districts (Port Dalhousie District, Power Glen District).
⚠ Assembled from a ward table + heritage districts, not a settlement schedule — St. Catharines' OP
has none. **Western Hill, Facer and Secord Woods, which residents genuinely use, went unsourced and
were OMITTED rather than guessed.** **A high · B medium**

**9. Thorold** — A: **Town of Thorold · Township of Thorold**. Source: the Region's 26-table lists
"Thorold 8,843" and "Township of Thorold 8,111" separately, both among the 26 replaced; City status
followed via *The City of Thorold Act, 1975*, SO 1975 c 32. ⚠ **PARTIAL — see the gap list.**
B: Thorold (Thorold Proper) · Thorold South · Port Robinson (East and West) · Allanburg ·
Beaverdams · DeCew Falls. Source: City OP Nov 2025 — *"The Rural Settlement designation applies to
the historic community of Port Robinson East."* + schedules "Thorold Proper", "Urban Area East of
the Welland Canal", "Thorold South". **A medium (composition inferred) · B high**

**10. Wainfleet** — A: **EMPTY — none, positively verified.** Source: wainfleet.ca history —
*"In 1970, many townships in the Niagara Peninsula lost their township status… The townships of
Crowland, Humberstone, and Willoughby were annexed by larger communities such as Welland, Port
Colborne, and Niagara Falls. **Wainfleet, however, retained its township status** and the year 2000
marked Wainfleet's 200th birthday."* Confirmed by the Region's table ("Wainfleet 5,121", same name,
still exists). **An empty set that is a finding, not a failure — exactly what the brief asks for.**
B: Wainfleet (formerly **Marshville**) · Winger · Burnaby · Long Beach · Morgan's Point · Sugar
Loaf. Source: same page, incl. *"The name Marshville was later changed to Wainfleet when the
inhabitants discovered that flour sales dropped because prospective buyers refrained from buying
from an obviously marshy area."* **A high · B high**

**11. Welland** — A: **Township of Crowland · portions of the Township of Humberstone · portions of
the Township of Thorold**. Source: City OP §1.1.2–1.1.3 — *"On April 17, 1961, Official Plan
Amendment No. 6, providing land use designations and policies for the former Township of Crowland,
was approved… Amendments 67 and 68 assigned land use designations… for those areas of the City of
Welland formerly in portions of the Townships of Humberstone and Thorold respectively."* ·
*"…approximately 300 acres of Thorold Township were annexed to the City."*
B: Dain City · Cooks Mills · Crowland. Sources: same OP (*"the partially serviced area known as
Cooks Mills"*) + a City news release on the Forks Road bridge (*"reconnects the Dain City community
with the rest of Welland"*); Crowland persists in the Welland-Crowland War Memorial and Crowland
Avenue. ⚠ Welland's OP has **no settlement-area schedule**. **A high · B medium**

**12. West Lincoln** — A: **Township of South Grimsby · Township of Caistor · Township of
Gainsborough**. Source: Region 26-table ("Caistor 1,822", "Gainsborough 2,852", "Grimsby South
2,669") + West Lincoln Chamber of Commerce — *"The Township is an amalgamation of the former
Townships of South Grimsby, Caistor, and Gainsborough."* ⚠ **NOT sourced from westlincoln.ca.**
**Smithville is absent from the 26** → correctly in set B, not set A.
B: Smithville · Grassie · St. Ann's · Wellandport · Caistorville · Abingdon · Boyle · Boyle East ·
Silverdale · Kimbo · Attercliffe · Caistor Centre · Bismark · Fulton · Grimsby Centre · Canborough ·
Winslow · Warner. Source: Township OP §7.2 "Hamlets" — *"The four original hamlets in the Township
of West Lincoln are: Grassie, St. Ann's, Wellandport, Caistorville. The following are now
considered as Hamlets: Abingdon, Boyle, Silverdale, Boyle East, Regional Road 12, Kimbo,
Attercliffe, Caistor Centre, Bismark, Fulton, Grimsby Centre"* + About page naming Smithville as
*"the largest urban centre in the Township."* ("Regional Road 12" appears in the OP list but was
correctly dropped as a road, not a place.) **A medium (off-domain) · B high**

⚠ **Watch the collision:** **Grassie** is a hamlet in BOTH Grimsby and West Lincoln, and **Glendale**
sits in BOTH St. Catharines and Niagara-on-the-Lake. Neither can be a unique locale cue on its own.

## ⚠ ALIAS SETS THAT ARE NOT FULLY SOURCED — the unguarded column, named plainly
The validator checks municipality name, designation and service area; it checks **nothing** here.
These are findings to chase, not sets to ship as-is:
1. **Grimsby set B — THE WEAKEST RESULT IN THE AREA.** Only three names (Grimsby Beach, Grassie,
   Kemp/Mountain Road). Grimsby's OP enumerates just two hamlets and the Town has no
   communities/settlement-areas page. **Three names is not plausibly the whole answer for a town of
   ~28,000. Treat as INCOMPLETE, not verified.**
2. **Grimsby set A** — factually solid but sourced to the Region table + The Canadian Encyclopedia,
   **not to grimsby.ca**.
3. **Thorold set A** — **no municipal or statutory document states the Town and Township of Thorold
   merged with each other.** Two slivers of Thorold Township are documented as going elsewhere (to
   Pelham, and ~300 acres to Welland). The residue-to-Thorold step is **inferred from the Region's
   26→12 arithmetic**, not quoted.
4. **Niagara Falls set A — the Village of Chippawa specifically.** Willoughby, Stamford, Crowland,
   Elgin and Clifton are directly sourced; Chippawa rests only on the Region's 26→12 table.
5. **West Lincoln set A** — sourced to the **Chamber of Commerce**, not the Township. The Township's
   own OP and About page never state the 1970 composition.
6. **Welland set B** — assembled from an OP passage, a news release and a war-memorial name.
7. **St. Catharines set B** — from a ward table + heritage districts, no settlement schedule;
   Western Hill, Facer and Secord Woods omitted as unsourced.
8. **Fort Erie** — whether a portion of Willoughby Township came to Fort Erie in 1970 is
   unverified; left out of set A.

**Independent corroboration I can add from my own work:** the DSBN school-name list (dsbn.org/contact,
200) independently carries **Smithville, Stevensville, St Davids, Gainsborough, Caistor Central,
Twenty Valley, Jacob Beam (Beamsville), Lincoln Centennial, West Niagara, Greater Fort Erie, Prince
of Wales Thorold and Welland Centennial** as school names — a second, unrelated modality agreeing
with the alias sets. It does NOT help Grimsby, which remains the gap.

## Two more measured false-200 variants from this sub-agent
- **Ten guessed municipal history-page URLs returned HTTP 404 carrying 34–157 KB of full site
  chrome** — large enough to look like a real page to any length heuristic.
- **`r.jina.ai` returned HTTP 200 carrying only an "iframe currently hidden" warning** for the Port
  Colborne Official Plan. A jina 200 is not a read.
Both would have passed a status-only check. Added to the trap-5 catalogue.

---

# Final: what I could not settle (consolidated)

Ranked by how much it would cost us to get it wrong.

1. **What fills the in-town specialized-transit gap in the seven municipalities that cannot travel
   within themselves** (Grimsby, Lincoln, NOTL, Pelham, Port Colborne, Wainfleet, West Lincoln).
   The exclusion is quoted first-party and certain; the remedy is not. NOTL's own page says
   in-town travel is **curb-to-curb Microtransit**, and the Grimsby news item says Grimsby riders
   *"currently rely on Niagara Transit Plus, a pre-booked service"* — so **Microtransit is very
   likely the answer for all seven**, but that was directly stated only for NOTL and implied for
   Grimsby. **One phone call to 1-833-678-5463 settles it for all seven.** Until then, do not write
   "there is no in-town option"; write what the pages say.
2. **The Voyago specialized-transit contract expires 31 Aug 2026 — ten days from this pass.** No
   extension or re-award notice found. Re-check within weeks. Never name the contractor to a family.
3. **Grimsby's `everyday_names` is incomplete** (three names for a town of ~28,000) and Grimsby's
   `former_municipalities` is sourced off-domain. Grimsby is the weakest municipality in this area
   on aliases — and, separately, the one with the fewest services. It deserves a targeted second
   pass.
4. **Thorold `former_municipalities` is inferred, not quoted** — nothing states the Town and
   Township of Thorold merged with each other. Same class of gap, smaller.
5. **Whether the nine "no recreation fee assistance" and eight "no snow assistance" findings are
   true absences or merely unpublished.** Verified by full sitemap enumeration (260–717 URLs per
   site) plus link-scans, but these municipal sites use client-side Google Programmable Search, so
   no server-side site search was possible. Grimsby, West Lincoln, Pelham, Port Colborne, Thorold
   and Welland state their snow position explicitly (strong); the recreation absences are strong
   but not certain.
6. **The Niagara Kids Benefit (ex-ProKids) end date.** The Region's page 404s; no first-party dated
   wind-down notice. "No regional recreation subsidy" is **MEDIUM** confidence.
7. **Whether NOTL, Pelham, Thorold and Welland actually process the regional tax deferral in
   practice** — all four are named on the Region's form but none advertises it.
8. **The two Niagara Transit phone numbers** (visible 1-833-678-5463 vs schema.org 1-833-825-3678).
9. **The Ontario Health atHome router's missing L3J FSA and L3M 0J5.** The home-care ANSWER is
   settled for those municipalities via other real codes, so nothing is blocked — but the API
   fails silently for a Lincoln family typing their own new postal code.
10. Whether a portion of Willoughby Township came to Fort Erie in 1970; whether "Chair-A-Van"
    survives as an internal name; which towns the 500-series routes serve.

**I did NOT run out of WebSearch.** Across the whole agent tree: **0 by me, 4 by sub-agent 1, 6 by
sub-agent 2 = 10 of roughly 200.** The area was resolved almost entirely by direct URL probing,
sitemap/robots enumeration, Official Plan PDFs, and `r.jina.ai` for blocked hosts and PDFs.

# Tool calls + sub-agents
- **Me: ~75 tool calls** (curl/bash probes, python extraction, 2 ToolSearch, file writes). **0 WebSearch.**
- **Sub-agent 1 — "Niagara 12-muni service layer"** (declared above): the six services × twelve
  municipalities plus the dated transit-consolidation state. ~50 tool calls, 4 WebSearch. Returned
  a complete grid; **independently reproduced every finding I had reached on my own** (the seven
  in-town exclusions, Grimsby's snow refusal verbatim, St. Catharines FAIR and the sidewalk-only
  snow programme, the $50 Benefit Pass and its 2025-07-01 auto-qualify, NT+ as the specialized
  service, the regional-rules/municipal-counter tax split).
- **Sub-agent 2 — "Niagara 12-muni alias sourcing"** (declared above): `former_municipalities` and
  `everyday_names` × twelve, each with a separate source and a verbatim quote, plus an explicit
  unsourced list. ~62 tool calls, 6 WebSearch. Returned all twelve and **named eight partially- or
  un-sourced sets rather than papering over them.**
- Total tree: **~187 tool calls, 10 WebSearch.**

# Trap-5 catalogue additions from this area (worth propagating to the other W1 areas)
The brief lists four measured false-200 variants. Niagara produced **three more**:
5. **`niagararegion.ca` serves HTTP 200 with a body whose `<title>` is "Page not Found - 404
   Error"** — including for `/sitemap.xml`. Two wrong paths gave byte-identical 9,913-byte bodies.
   Detect by `cmp`-ing two different wrong URLs, and read the title. `robots.txt` IS real and is
   the way in.
6. **Municipal sites returning a TRUE HTTP 404 with 34–157 KB of full site chrome** — including the
   footer address, which is genuinely usable content. In Niagara **the status code is uninformative
   in both directions**: 200 can be a 404, and 404 can carry the fact you need.
7. **`r.jina.ai` 200 carrying only an "iframe currently hidden" warning** (Port Colborne OP), and
   separately an **82-byte empty markdown body** (Grimsby library). A jina 200 is not a read.
Also re-confirmed: **`r.jina.ai` can 422 on an `https` inner scheme too** (lincoln.library.on.ca),
so the 422 is not exclusively the `http://` artifact the brief describes.
