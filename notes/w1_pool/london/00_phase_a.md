# City of London (London + Middlesex County) — Phase A geography

STATUS: IN PROGRESS — written early, re-saved as work proceeds.

Service area name to be written: `City of London` (slug `london`). CMSM service area,
population 500,434. 9 municipalities across TWO tiers: the single-tier City of London plus
the eight lower-tier municipalities of the County of Middlesex.

---

## ⚠ Two corrections to method, recorded so the next area does not lose time

**1. The Ontario Health atHome postal router 404s on a bare 3-character FSA.**
`?postalCode=N6A` returns `HTTP/2 404, content-length: 0` — which reads exactly like a dead
endpoint and is not one. A **full six-character postal code** is required:
`?postalCode=N6A3K7` → 200 + JSON. Every code used below was taken from a page I actually
loaded (a municipal office address), not invented.

**2. `middlesex.ca` menu paths are not URL paths.** The nav shows
`Departments > Human Services > Ontario Works`, but `/departments/human-services/ontario-works`
returns a **200 carrying a "Page not found" body** — a fifth variant of the blocked/empty 200
to add to the brief's four. The real URL is `/socialservices/ontarioworks`. Enumerate
`https://www.middlesex.ca/sitemap.xml` (200, 30,215 bytes) rather than guessing paths.

---

## Delivery structure

**This one service area holds municipalities of two different tiers, and the social-services
answer is a two-body answer.** Getting this wrong in either direction is the headline risk.

**The City of London is the designated CMSM / Service System Manager for the City of London
AND the County of Middlesex.** Sourced twice:

- The provincial CMSM list renders the pairing as a single row:
  `18.  London C     London C, Middlesex CO`
  (CONSOLIDATED MUNICIPAL SERVICES MANAGERS AND AREAS SERVED,
  `https://www.msdsb.net/images/ADMIN/Governance/CONSOLIDATED-MUNICIPAL-SERVICES-MANAGERS.pdf`,
  read via r.jina.ai.)
- Ontario's own Service System Managers list for child care and early years carries **one
  entry headed "City of London"** whose service area is all nine municipalities:
  "City of London · Municipality of North Middlesex · Municipality of Southwest Middlesex ·
  Municipality of Thames Centre · Township of Adelaide Metcalfe · Township of Lucan Biddulph ·
  Township of Middlesex Centre · Township of Strathroy–Caradoc · Village of Newbury".
  (`https://www.ontario.ca/page/service-system-managers-child-care-and-early-years-programs`)

**But that single entry lists TWO contact bodies, and this is the crux of the area:**

> City of London contact information: Neighbourhood and Children's Services, 355 Wellington
> Street, Suite 248, P.O. Box 5045, London, Ontario N6A 4L6, Tel: 519-661-4834,
> childcare@london.ca
>
> County of Middlesex contact information: County of Middlesex Social Services, 399 Ridout
> Street North, London, Ontario N6A 2P1, Tel: 519-434-7321 ext. 2289, ksmith@middlesex.ca

So: **London is the Service System Manager on paper; the County of Middlesex Human Services
department is the body a Middlesex family actually deals with for most of it.** The
task brief's expectation — that London delivers OW / child-care subsidy / social housing
directly to Middlesex residents — is **only true for social housing**. Service by service:

### Ontario Works — delivered by the COUNTY, not the City
Middlesex County's own Ontario Works page is unambiguous:

> "Middlesex County provides financial and employment assistance to people in need through
> the Ontario Works program. … **To qualify for financial assistance from Middlesex County,
> you must be a resident of Middlesex County.**"

and it names its own offices: "you will be booked for an in-person interview at one of our
offices in **Strathroy, London, Parkhill or Glencoe**". Support line **1-888-999-1142**
(Mon–Fri 8:30–17:00). (`https://middlesex.ca/socialservices/ontarioworks`)

**A Middlesex resident applies for OW to Middlesex County. A London resident applies to the
City of London.** Telling a Strathroy-Caradoc family to go to the City of London for Ontario
Works sends them to the wrong counter.

Middlesex County also runs, under the same department: Discretionary Benefits (incl. burial
assistance, a reusable hygiene product initiative), Employment Supports, and LEAP (Learning,
Earning and Parenting).

### Social housing — application goes to the CITY OF LONDON, for Middlesex residents too
Middlesex County's Housing Access Centre page says so in its own words:

> "**The County of Middlesex works in partnership with the City of London** to provide
> alternative housing options. To apply, visit the **City of London's Homeless Prevention and
> Housing** webpage and complete an application. … A **City of London staff member** will help
> by reviewing your application … Once you have selected where you would like to live the
> **Housing Access Centre** will put your name on the appropriate housing provider's waiting
> lists."

with a County-side **Community Navigator at 519-930-1012** as the local help point.
"Social Housing Providers are located throughout London & Middlesex."
(`https://middlesex.ca/departments/human-services/housing-and-homelessness/housing-access-centre`
and `https://middlesex.ca/housing-and-homelessness`)

The County separately runs the **Homelessness Prevention Program (HPP)**, which "may be
available to OW and ODSP recipients as well as low-income residents of Middlesex County",
plus Ontario Renovates, a Home Ownership Assistance Program and Urgent and Immediate
Assistance. (Same host; sitemap URLs under `/departments/human-services/housing-and-homelessness/`.)

### Child care subsidy — county-delivered, joint waitlist
Middlesex County Children's Services runs a **Childcare Fee Subsidy Program** and a childcare
subsidy calculator; the waitlist is the **joint "Middlesex & London Child Care Waitlist
(OneHSN)"**. (`https://middlesex.ca/departments/human-services/childrens-services`)
[detail still being confirmed — see "What I could not settle"]

### What the County of Middlesex itself delivers to the eight
From the County's own "Who Does What?" page — "The County of Middlesex provides services
across 8 local municipalities, including":
Economic Development and Tourism · Emergency Management · **Paramedic Services** ·
County Planning and Development · County Roads, Bridges, Traffic Signals and Controls ·
**Human Services** · **Long Term Care Services** · Forestry and Natural Heritage · **Library**.
(`https://www.middlesex.ca/who-does-what`)

### What each lower-tier municipality delivers on its own
Same page, "Local Municipality": Animal Control · By-law Enforcement · Building Services
(Permits) · Drainage · Municipal Elections · Fire Protection and Prevention · Policing ·
Licensing · **Local Road Services (Streets and Sidewalks)** · Local planning and zoning ·
**Parks and Recreation** · **Property Tax Administration** · Waste and Recycling ·
Water and Wastewater Services.

Note what that list implies and what it does not: **recreation and property-tax administration
sit at the lower tier**, so recreation fee assistance and any tax-relief by-law must be checked
town by town — a County page is not evidence for Newbury.

### The six services of trap 2
[being verified per municipality — sub-agent running; see below]

Already established first-party: **Middlesex County Connect** is a **County-run inter-community
transit service** (County news items reference "Middlesex County Connect", Route 3, a
"new inter-community transit route connecting Dorchester, London and St Thomas", holiday
service and service alerts). The County also has a `/community-transportation` page and a
**Community Transportation Grant Program**. This matters enormously for the eight
municipalities and is NOT a "no transit" answer.

---

## Per-municipality table

### Ontario Health atHome — ⚠ THE AREA SPLITS

Every municipality returns **South West** except **Newbury**, which returns **Erie St. Clair**.

| municipality | postal code (and the address it came from) | exact JSON |
|---|---|---|
| London | N6A 3K7 | `{"name":"South West","map":"","site":"https://ontariohealthathome.ca/region/south-west"}` |
| Adelaide-Metcalfe | N7G 3H6 (township office, per adelaidemetcalfe.on.ca) | `{"name":"South West",…}` |
| Lucan Biddulph | N0M 2J0 (Lucan; Lucan Library 270 Main St, Lucan N0M 2J0) | `{"name":"South West",…}` |
| Middlesex Centre | N0M 2A0 (municipal office, Ilderton Road, Ilderton) | `{"name":"South West",…}` |
| **Newbury** | **N0L 1Z0** (22910 Hagerty Rd, P.O. Box 130 — village office) | **`{"name":"Erie St. Clair","map":"","site":"https://ontariohealthathome.ca/region/erie-st-clair"}`** |
| North Middlesex | N0M 2K0 (Parkhill Library, 229 Main St, Parkhill) | `{"name":"South West",…}` |
| Southwest Middlesex | N0L 1M0 (Glencoe Library, 123 McKeller St, Glencoe) | `{"name":"South West",…}` |
| Strathroy-Caradoc | N7G 2R4 (52 Frank Street, Strathroy) | `{"name":"South West",…}` |
| Thames Centre | N0L 1G3 (municipal office, Dorchester) | `{"name":"South West",…}` |

Corroboration for the London codes — every London FSA probed returned South West:
N5V 0A1/1A2/2S8, N5W 1A1, N5X 0A1/1B1/3X5, N5Y 0A1/2B4/4M9, N5Z 0A1/2B7/4Y3, N6A 3K7,
N6B 1A1, N6C 1A1, N6E 1L3, N6G 1H1, N6H 1T3, N6J 1A1, N6K 1G6, N6L 1A1, N6M 1A1, N6N 1A1,
N6P 1A1 — all `South West`. (Those last-three-character values are fillers on a real London
FSA; the FSA is what the router keys on. The municipal-office codes in the table above are
the sourced ones.)

Corroboration for the Newbury split — neighbouring probes:
- N0L 2N0 (Wardsville, Southwest Middlesex) → South West
- N0L 1M0 (Glencoe, Southwest Middlesex) → South West
- N0L 1P0 → South West
- N0P 1C0 (Bothwell, Chatham-Kent — just across the county line) → **Erie St. Clair**

So Newbury sits on the Erie St. Clair side of a boundary that otherwise tracks the
Middlesex/Chatham-Kent line. Newbury is the far-southwest corner of Middlesex County and
physically abuts Chatham-Kent, so the result is geographically coherent rather than a router
artifact. **Confidence: high on the router output; medium-high that it is the operationally
right answer** — see "What I could not settle".

[per-municipality blocks with cmsm / dso_region / ctc_name / school_boards /
former_municipalities / everyday_names to be filled in]

---

## The Passport agency
[in progress]

---

## Sources
[running list — see inline URLs above; consolidated before completion]

---

## What I could not settle
[in progress]

---

## Tool calls + sub-agents
[in progress]
