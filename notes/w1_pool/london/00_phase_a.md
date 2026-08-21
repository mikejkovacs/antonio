# City of London (London + Middlesex County) — Phase A geography

STATUS: COMPLETE (2026-08-21). Open items are in "What I could not settle" — they are named
gaps, not unfinished work.

Service area name to be written: `City of London` (slug `london`). CMSM service area,
population 500,434. 9 municipalities across TWO tiers: the single-tier City of London plus
the eight lower-tier municipalities of the County of Middlesex.

---

## ⚠ Three corrections to method, recorded so the next area does not lose time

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
(`www.middlesexcentre.ca/sitemap.xml` **404s** — enumerate that one from the homepage nav.)

**3. A 403 from `london.ca` is transient rate-limiting and means nothing.** The identical
request that 403'd with a 17-byte body returned **200 / 48,986 bytes** on retry with the same
default User-Agent. It is not UA-gated and not path-gated. **Retry, or use r.jina.ai.** Three
agents on this task derived three different, all-wrong rules for it before a retest settled it
— which is trap 5 ("a fetch-only 'not found' is NOT a verified absence") wearing a new coat.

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

**And the City of London's own Ontario Works page is entirely London-facing** — it never
claims Middlesex. It speaks of "Londoners", and its front counters are all in the city:
"Front counters are located at **Citi Plaza, London East, South London Community Centre,
Northland Mall, and Westmount Shopping Centre**." Local contact is the City's **Life
Stabilization team, 519-661-4520** or toll-free **1-833-932-2297**, socialservices@london.ca.
(`https://london.ca/living-london/community-services/ontario-works` — ⚠ london.ca returns
**intermittently 403s to curl** — see the note on london.ca in Sources; retry before
concluding anything, and r.jina.ai always works.)

**A Middlesex resident's OW file sits with Middlesex County. A London resident's sits with the
City of London.** Telling a Strathroy-Caradoc family to go to the City of London for Ontario
Works sends them to the wrong counter.

⚠ **One shared number that will mislead if taken as evidence of a shared service.** Both
pages give **1-888-999-1142** to apply. That is not London serving Middlesex — it is the
**provincial Centralized Ontario Works Intake**. The City's page explains it: "The City of
London is now participating in the Ministry of Community and Social Services **Centralized
Ontario Works Intake Expansion**. The Ministry now assumes responsibility for making initial
eligibility decisions and issuing the initial payment … Payments will be issued **through the
local office**." So intake is provincial and common; the **local office that carries the file
afterwards is the thing that differs**, and that is the County for Middlesex residents.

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

**The City of London's own side says the same thing, which is what makes this one solid.**
Its community-housing FAQ is explicitly two-county:
- "There is a high demand for community housing **in London and Middlesex County**. Most
  applicants wait several years … and some households may wait longer than **10 years**."
- The public housing provider is named "**London Middlesex Community Housing**".
- The income-limits document is titled "Household Income Limits **in London and Middlesex**".
- "**City of London staff** cannot predict how long you will wait"; "**Housing Access Centre**
  staff can refer you to community resources".
- Homelessness route: **Coordinated Access, 519-661-4663**.
(`https://london.ca/frequently-asked-questions-community-housing`, via r.jina.ai)

Also load-bearing for a caregiver: "applicants will only receive **one offer** of RGI housing.
If you do not accept this offer, you will be removed from the centralized community housing
waitlist." (Housing Services Act, 2011, O. Reg 367/11 ss. 32.2 and 38, effective 2021-01-01.)

### Child care subsidy — delivered by the COUNTY, on a joint waitlist
Middlesex County Children's Services runs its own **Childcare Fee Subsidy Program**:

> "**The County of Middlesex** offers a Fee Subsidy Program … You may be eligible for
> childcare fee subsidy if: … **You are a resident of Middlesex County** … Families must
> submit a childcare Fee Subsidy application and all required documents to **Middlesex
> Children's Services department** where it will be reviewed."

Contact **519-434-7321 ext. 2289** — the same extension the province lists for County of
Middlesex Social Services. There is also a Childcare Subsidy Calculator.
(`https://middlesex.ca/departments/human-services/childrens-services/childcare-fee-subsidy-program`)

**The waitlist, though, is shared**: the "Middlesex and London Child Care Waitlist" runs on
**OneHSN** — "To be placed on the list for a licensed child care space, you must create an
account within OneHSN. If you contact a program directly to be placed on their waitlist, you
will be redirected to OneHSN."

### The pattern, stated plainly
For the eight Middlesex municipalities:

| service | who a Middlesex family actually deals with |
|---|---|
| Ontario Works | **County of Middlesex** Human Services (offices Strathroy · London · Parkhill · Glencoe) |
| Child-care fee subsidy | **County of Middlesex** Children's Services (waitlist shared with London via OneHSN) |
| Social housing / community housing application | **City of London** — Housing Access Centre (County provides a Community Navigator, 519-930-1012) |
| Homelessness prevention (HPP), Ontario Renovates, discretionary benefits, LEAP | **County of Middlesex** |

For the City of London, all four are the **City of London**.

So the task-brief expectation ("Ontario Works / child-care subsidy / social housing come from
the City of London") is **right for social housing and wrong for the other two**. London holds
the designation; Middlesex County does most of the delivering.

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

Two County-tier services worth carrying into Phase B because a caregiver will hit them:

- **Strathmere Lodge** — a not-for-profit long-term-care home **owned by the County of
  Middlesex**, rebuilt 2006, on a five-acre site outside Strathroy, "provides care to **160
  residents**". **599 Albert Street, Box 5000, Strathroy, ON N7G 3J3 · 519-245-2520.** Staff
  roster includes a **Resident & Family Liaison**, a **Nurse Practitioner**, and **Behavioural
  Supports Ontario** workers — all three are things a family actually needs a name for.
  (`https://www.middlesex.ca/departments/long-term-care`)
- **Middlesex-London Paramedic Service** — joint City/County service; the County runs a
  **community paramedicine** program extending into long-term care (County news, 2026).

That same LTC page also links "**VON Accessible Transportation Program** and Dental Hygiene
Services" — a lead on the rural medical-transportation question, handed to the services agent.

### The six services of trap 2

⚠ **The headline: trap 2 fires here in the opposite direction from Peel.** In Peel the region
pulled transit UP from the cities. Here, the **upper-tier County of Middlesex delivers
inter-community transit** that none of its eight lower tiers could run alone — so "the lower
tier delivers transit" is **wrong for this county**. Meanwhile recreation and property-tax
relief are genuinely lower-tier and **wildly uneven**: of the eight Middlesex municipalities,
**three** publish a recreation subsidy, **one** publishes property-tax relief, and **one**
runs a snow program. A County-wide claim would be false for most of them.

#### 1. Conventional transit

**City of London — London Transit Commission (LTC), City only. CONFIRMED.** A commission of
the City. ~23M passengers/yr, 217 buses, all conventional routes low-floor accessible. Cash
$3.50; children 12 and under ride free with an LTC FOB (City-funded). LTC also runs a
**Community Bus** (routes 51–56) "specially designed to serve the needs of seniors and persons
with mobility challenges" — door service to seniors' residences, medical facilities and
shopping centres; 51–55 need advance booking on **519-451-1347**, 56 is a fixed loop.

**The eight Middlesex municipalities — the COUNTY delivers.** **Middlesex County Connect**,
operated under contract by **Voyago**, funded by the provincial Ontario Transit Investment
Fund ($3.4M approved Dec 2025 through March 2030) plus the County, City of London, City of
St. Thomas and City of Sarnia. Booking/info **1-888-465-0783** (9–5 daily), Blaise Transit app.
County contact: Demetri Makrakos, Community Transportation Project Manager, 519-434-7321
ext. 2231.

| Route | Corridor | Days | Middlesex lower tiers touched |
|---|---|---|---|
| 1 | Lucan – Ilderton – Arva – London | Mon–Fri, peak only | Lucan Biddulph, Middlesex Centre |
| 2 | Woodstock – Ingersoll – Putnam – Dorchester – London | Mon–Fri | Thames Centre |
| 3 | Dorchester – London – St. Thomas – Southwold (incl. Thorndale) | Mon–Sat | Thames Centre |
| 4 | London – Komoka – Mount Brydges – Strathroy – Sarnia | Mon–Sun, 3 round trips | Middlesex Centre, Strathroy-Caradoc |

⚠ **VERIFIED ABSENCE — four of the eight are touched by no route at all: Adelaide-Metcalfe,
Newbury, North Middlesex, Southwest Middlesex.** No lower tier runs its own conventional
transit.

⚠ **North Middlesex's old fallback is GONE, and two municipal pages still advertise it.**
Parkhill and Ailsa Craig were served by Huron Shores Area Transit Route 4
(Grand Bend–Parkhill–Ailsa Craig–Strathroy). HSAT's current site lists **three** routes, no
Route 4, and names its partners as Lambton Shores, South Huron, Bluewater, Plympton-Wyoming
and Kettle & Stony Point First Nation — **no Middlesex municipality is a partner**. HSAT Route
2 (London–Grand Bend) now runs Centralia → London direct with **no Lucan stop**. But
`lucanbiddulph.on.ca/transit` still advertises Route 2 through Lucan with a **2023** brochure,
and North Middlesex still carries a Feb-2022 news item describing Route 4. **Both will
mislead a caregiver; neither should become a Layer 1 row.**

#### 2. Specialized / para transit

**City of London — LTC Specialized Transit.** Shared-ride door-to-door for Londoners whose
disability prevents conventional use. Application Sections A–C by applicant, Section D by a
health professional; 450 Highbury Ave N. Brokerage 519-451-1340 ext. 381; **bookings
519-453-3444**. Same fare as conventional; companions pay full fare, a support person with
confirmed eligibility rides **free**. Includes travel training and **workshop and medical
shuttles** ("dedicated trips … from locations such as sheltered workshops or dialysis"). All
approved registrants get a free **Off Peak Pass** for conventional service.

⚠ **All eight Middlesex municipalities — VERIFIED ABSENCE. No municipal or county
specialized/para transit exists.** The South West regional directory's complete
"Transportation – Accessible" list contains no Middlesex municipal operator; the only
Middlesex-area entries are LTC Specialized, LTC Community Bus and Four Counties Community
Transit. **What exists instead is in §7 below — and that is the answer a family needs.**

#### 3. Income-based transit fare subsidy

**City of London — "Income Related Transit Pass Program", delivered by the CITY (Social
Services), not by LTC.** $72/month vs $112 Citipass. Eligibility: **resident of London**, 18+,
household income below Statistics Canada After-Tax LICO (2024: 1 person $25,909 · 2 $31,533 ·
3 $39,265 · 4 $48,986 · 5 $55,781 · 6 $61,862 · 7+ $67,944). Low-income seniors explicitly
eligible. Help line **519-661-5910**.

⚠ **Middlesex residents cannot access it** — the program requires proof of address **in
London** (lease, utility bill, licence).

⚠ **Middlesex equivalent — VERIFIED ABSENCE. No income-tested fare concession anywhere in the
county.** County Connect's concessions are categorical only: children 5 and under, veterans
and support persons free; $120 30-day pass. The nearest low-income mechanism is the
**Library Bus Pass Loan Program** — a free 7-day unlimited pass for Routes 1–3 borrowable at
the **Dorchester, Lucan and Ilderton** branches (individual, or family = 2 adults + up to 4
children; max 3 borrows/family). Province-wide, the Ontario Seniors' Public Transit Tax Credit
applies to LTC senior tickets, Citipass and the Income-Related pass with a receipt.

#### 4. Recreation fee assistance — three of nine publish one

| municipality | program | body | detail |
|---|---|---|---|
| **City of London** | **Play Your Way Fund** | City (Recreation) | up to **$300/person/yr**; 100% of fees at/below LICO, **50%** on a second band; covers recreation, aquatics, golf, day camp, Storybook Gardens, seniors recreation; re-apply annually; refugees explicitly covered |
| **Middlesex Centre** | **Affordable Access to Recreation** | Municipality (Community Services) | **$300 credit**, once/yr, residents only. Courtney Godfrey, Director of Community Services, 519-666-0190 ext. 5227 |
| **Strathroy-Caradoc** | **"Can I Play, Too?" / "Play It Forward"** | Municipality, **with assistance of the County of Middlesex** + Dairy Farmers of Ontario | recreation@strathroy-caradoc.ca, 519-245-1105. Paid to the provider, not the family |
| **Southwest Middlesex** | **"Can I Play, Too?"** | Municipality | apply to the office or treasurer@southwestmiddlesex.ca; percentage not published |
| Thames Centre · Lucan Biddulph · North Middlesex · Adelaide-Metcalfe · Newbury | **none published** | — | sitemaps enumerated and relevant pages read |

⚠ **Strathroy-Caradoc's rate is self-contradictory:** the web pages say "up to 50% of
registration costs"; the linked application PDF (dated Jan 2020) says **up to 75%, max $500 per
child/yr and $1,000 per family/yr**. One is stale and I cannot tell which. **Do not ship a
number** — ship the phone line.

#### 5. Property-tax relief for low-income seniors / persons with disabilities

The s.319 obligation attaches to the upper/single tier, but the County puts **property-tax
administration at the lower tier**, and the published picture is thin.

**City of London — a program exists but is NOT published on london.ca.** The full 3,573-URL
sitemap, the by-law index and the council-policy index carry no relief/deferral page and no
form; the only tax-relief by-law London publishes is for Royal Canadian Legion branches. The
terms come from a council document: created **1988** under s.319; assessed value must be
**under $300,000** and the owner on a provincial support program such as **ODSP**; **only the
portion of tax triggered by a recent assessment increase** is deferrable — so "there were no
assessment increases from 2022 to 2024, so no one qualified for those years"; **two people
enrolled** as of 2024, highest deferral $4,400. A March 2025 report, "Considerations for an
updated low-income seniors and low-income persons with disabilities Tax Deferral Program", was
tabled. (`https://pub-london.escribemeetings.com/filestream.ashx?DocumentId=114831`)

⚠ **This is a program that mostly does not pay out.** Saying "London has property-tax relief"
without the assessment-increase mechanic would badly mislead.

⚠ **Middlesex — only ONE of the eight publishes it; the County publishes nothing.**
Middlesex Centre's tax page, verbatim: *"If your property is assessed at $150,000 or less and
you receive either the Guaranteed Income Supplement for seniors or if you have a disability,
and you receive support through the Ontario Disability Support Program, you may be eligible
for property tax assistance. Please contact the municipal office for information."*
The other seven tax pages return **zero** hits on senior / disab / defer / relief / low-income.
**Practical read: a resident of the other seven must phone their municipal office and ask by
name** — the gate is assessed value ≤ $150,000 plus GIS or ODSP.

#### 6. Snow clearing for seniors / persons with disabilities — one of nine

| municipality | finding |
|---|---|
| **Strathroy-Caradoc** | **The only real municipal program** — "Snow Angels", municipality-run volunteer matching, register by form or **519-245-1070**. Explicitly *not guaranteed*: "we are unable to guarantee that you will receive assistance… The Municipality will not be able to use their own snow removal resources as a substitute." Volunteers are usually students, so clearing is often evening |
| **City of London** | **No City program.** The winter-maintenance FAQ answers "I need help shovelling my driveway" by linking off-site to **snowangelscanada.ca** — a national volunteer site run by Blue Goose, not a City service, no eligibility screen, no guarantee |
| Middlesex Centre · Lucan Biddulph · Southwest Middlesex | VERIFIED ABSENCE — only "be a good neighbour, help those who may not be able to shovel" text |
| North Middlesex | VERIFIED ABSENCE — service standards only (8–12 h priority roads, 24 h all roads) |
| Adelaide-Metcalfe | VERIFIED ABSENCE — snow section is a liability warning about depositing snow on the road allowance |
| Thames Centre · Newbury | VERIFIED ABSENCE — full sites read |

#### 7. ⚠ "No transit" is NOT "no way to get to a medical appointment"

This is the section that matters most for the four municipalities with zero County Connect
service, and for anyone needing door-to-door rather than a bus stop.

**VON Accessible Transportation Program** — linked by the County itself from its Long Term
Care page. Operator **VON Canada, Middlesex-Elgin**, 274 Head St N, Strathroy N7G 4L7.
Book **519-245-3170** or **1-800-265-7058**, ask for "Accessible Transportation."
Registration required; **48 hours / two business days minimum notice** or the request is
refused. Fees: **under 10 km round trip $6.30 flat; over 10 km $0.60/km** from 274 Head St N;
driver waiting free for the first hour then **$15/hr**; client pays parking; invoiced monthly.
Medical appointments get priority; shopping/errands/social accommodated (max 3 stops).
⚠ **Critical for caregivers: if the appointment involves an anaesthetic, a caregiver MUST ride
along — VON will refuse the booking otherwise.**
⚠ Area served "Elgin and Middlesex", but *"most vehicles non-accessible — wheelchair accessible
van available in some communities"*, with the accessible van named for **Strathroy-Caradoc and
Thames Centre** specifically. Coordinator Liz Dupuis, ext. 248.

**Four Counties Community Transit System** — Four Counties Health Services (Middlesex Hospital
Alliance), c/o Municipality of West Elgin, 22413 Hoskins Line, Rodney.
**519-358-8129 / 1-800-724-3401**. **Wheelchair accessible vehicle.** $8 one-way / $16 return.
Pre-booking required. Eligibility: older adults, people with disabilities, anyone needing
transport to a medical appointment. Area served: "Rodney and area (Parts of Western Middlesex,
Elgin, Kent and Lambton)" — **the Newbury / Southwest Middlesex corner**. Newbury's own
Community Listings page confirms it: *"Four Counties Transit Bus — Moderate fare transportation
to and from the hospital for appointments or day programs."* **This is the only transportation
of any kind listed for Newbury.**

**London Middlesex Community Support Services Network — the single front door.** Central
intake for community support providers across London and Middlesex: **519-673-6617**,
lmcssintake@cheshirelondon.ca, c/o Cheshire Independent Living Services. **No referral
required.** Eligibility: 55+, **or under 55 with a disability, dementia, acquired brain injury
or palliative** — and "supports are also available for caregivers." Transportation is one of
eight streams ("Rides to medical and wellness appointments"). Members include Alzheimer Society
Southwest Partners – Middlesex, VON London/Middlesex, Four Counties Health Services, Cheshire
Independent Living, Dale Brain Injury Services, Hutton House, McCormick Dementia Services,
Meals on Wheels London, Spinal Cord Injury Ontario, Third Age Outreach.

**County of Middlesex Community Navigator** — free, no referral, no eligibility test, any
Middlesex resident; helps with applications, referrals and documentation. **519-930-1012**
(also 519-434-7321 ext. 4030), 34B Frank St, Strathroy.

Also in the regional volunteer/non-accessible list (a mix of charity and paid private):
Dial A Daughter (Strathroy) 519-245-4547 · At Your Service for Seniors (London) 519-872-0875 ·
BGC London Seniors' Transit 519-434-9119 · Meals on Wheels London – Wheels for Wellness
519-660-1430 · Seniors for Seniors / Spectrum Health Care London 519-433-5000 · Shuttle Me
Health 226-503-4487 · Care Ride Mobility 519-281-3351 (accessible).

⚠ **Flag for the data model: the County's own "Community Supports" directory lists County
Connect as the ONLY transportation option** — it does not mention VON, Four Counties, or the
CSS Network. **A caregiver relying on the County's own directory would conclude there is no way
to get a non-ambulatory person to an appointment.** That is precisely the gap this product
exists to close, and it is a strong Phase B row candidate.

---

## Per-municipality table

### Ontario Health atHome — ⚠ THE AREA SPLITS

Every municipality returns **South West** except **Newbury**, which returns **Erie St. Clair**.

| municipality | postal code (and the address it came from) | exact JSON |
|---|---|---|
| London | N6B 1Z2 (City Hall, 300 Dufferin Ave, per london.ca/contact-us) | `{"name":"South West","map":"","site":"https://ontariohealthathome.ca/region/south-west"}` |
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
artifact.

**I swept the surrounding rural codes to check whether this was a bulk FSA rule or a
deliberate per-code assignment.** N0L 1Z0 is the ONLY N0L code that returns Erie St. Clair:
N0L 1E0 · 1G0 · 1J0 · 1K0 · 1M0 · 1N0 · 1R0 · 1W0 · 1Y0 · 2A0 · 2N0 all return South West
(N0L 1L0 returned an empty body — not a live code). Every N0P code probed (1A0, 1C0, 2C0 —
Chatham-Kent) returns Erie St. Clair. **An isolated single-code assignment inside an
otherwise-South-West FSA is a deliberate mapping, not a rounding error.**

**Corroboration from the region pages' own office lists** (brief: "an office IN a town is
strong evidence"):
- **South West** area offices: **London — 356 Oxford Street West, London, ON N6H 1T3**, plus
  Owen Sound, St. Thomas, Stratford, Woodstock. South West's own forms treat "London
  Middlesex" as a single internal sub-area: the hospice referral form routes "**London
  Middlesex: 519-472-3257**", and the assessment referral form says "London: 519-472-4045
  (patients living in **London/Middlesex** and Elgin)".
  (`https://ontariohealthathome.ca/region/south-west`)
- **Erie St. Clair** area offices: **Chatham (N7M 5Z8)**, Sarnia, Windsor — **no office in
  Middlesex County**. A Newbury family's branch would be **Chatham**.
  (`https://ontariohealthathome.ca/region/erie-st-clair`)

⚠ **These two pieces of evidence pull in opposite directions and I am flagging that rather
than smoothing it over.** The router — the brief's authoritative, first-party, per-code test —
says Newbury is Erie St. Clair. South West's own form language ("London Middlesex") implies it
regards all of Middlesex as its own, but it never enumerates municipalities, so it is weaker
evidence than the router. **Confidence: high that the router returns Erie St. Clair for
Newbury's own postal code; medium that Erie St. Clair/Chatham is where a Newbury family is
actually served.** See "What I could not settle" for the one call that would close it.

### Columns that are UNIFORM across all nine municipalities

These four take the same value everywhere in the area. Each is sourced.

**`cmsm` = `City of London`** for all nine — that is the designated Service System Manager.
See the two provincial sources above. ⚠ Carry the delivery split in Phase B as a routing
note, because the designation and the counter a family walks into are different bodies for
eight of the nine.

**`dso_region` = `Developmental Services Ontario South West Region (DSO SWR)`** for all nine.
Its own agency page lists "Middlesex" and "London" among the areas it serves. Administered by
**Community Services Coordination Network (CSCN)**.
Main office: **171 Queens Ave, Ste. 750, London, ON N6A 5J7**.
Phone **1-855-437-6797** (toll-free) or 1-519-963-1891 ext. 3 · Fax 519-673-1509 ·
Mon–Fri 8:30 a.m.–4:30 p.m.
(`https://www.dsontario.ca/agencies/dso-southwest` — "DSO SWR is funded by the Ministry of
Children, Community and Social Services, and is administered by Community Services
Coordination Network (CSCN).")

**`ctc_name` = `Thames Valley Children's Centre (TVCC)`** for all nine.
**779 Base Line Road East, London, Ontario N6C 5Y6.**
First-party catchment statement: "TVCC provides School Therapy Services in publicly funded
schools in **London, Middlesex**, Elgin, Oxford, Huron, Perth, Grey and Bruce counties."
(`https://www.tvcc.on.ca/program/school-therapy-services`, read via r.jina.ai)

**`school_boards`** — all four, same across all nine municipalities:

| | board | source |
|---|---|---|
| English public | **Thames Valley District School Board (TVDSB)** | tvdsb.ca home page: "TVDSB is the fourth largest school board in Ontario. Our inclusive and diverse board serves students across the **City of London, Elgin, Middlesex and Oxford Counties**." |
| English Catholic | **London District Catholic School Board (LDCSB)** | LDCSB's own elementary school-boundary map index lists schools in six of the eight Middlesex municipalities: "Our Lady Immaculate, **Strathroy**" · "Holy Cross, **Strathroy**" · "Our Lady of Lourdes, **Delaware**" (Middlesex Centre) · "Sacred Heart, **Parkhill**" (North Middlesex) · "St. Charles, **Glencoe**" (Southwest Middlesex) · "St. David, **Dorchester**" (Thames Centre) · "St. Patrick, **Lucan**" (Lucan Biddulph). (`https://www.ldcsb.ca/apps/pages/index.jsp?uREC_ID=1076461&type=d&pREC_ID=1360087`) |
| French public | **Conseil scolaire Viamonde** | École secondaire Gabriel-Dumont, 2463 boulevard Evans, London ON N6M 0B1 — page JSON-LD carries `"legalName":"Conseil scolaire Viamonde"`, `"areaServed":"London"` (`https://gabrieldumont.csviamonde.ca/`) |
| French Catholic | **Conseil scolaire catholique Providence (Csc Providence)** | cscprovidence.ca: "Le Csc Providence englobe les régions de Windsor-Essex, Chatham-Kent, Lambton/Sarnia, **London-Middlesex-Elgin**, Woodstock/Oxford, Huron-Perth et Grey-Bruce." |

### Crosswalk-ready values (matching `data/geography_crosswalk.csv` conventions)

All nine rows currently exist in the crosswalk as **spine rows** (`covered` not set,
`service_area` and every regional-body column empty, `last_verified_date` 2026-08-12). This
onboarding fills them. Following the Hamilton/Bradford West Gwillimbury formatting already in
the file:

- `service_area` = `City of London` (all nine)
- `cmsm` = `City of London (Consolidated Municipal Service Manager / Service System Manager)`
- `dso_region` = `South West Region (DSO SWR, operated by CSCN)`
- `oh_athome_region` = `South West` for eight — **`Erie St. Clair` for Newbury**
- `ctc_name` = `Thames Valley Children's Centre (TVCC)`
- `school_boards` = `Thames Valley DSB|London District Catholic DSB|CS Viamonde|CSC Providence`

### Per-municipality alias blocks

⚠ The crosswalk **already carries** `former_municipalities` for eight of the nine (London and
Newbury are empty); `everyday_names` is empty for all nine. So List A is a verify-and-extend
job, not a fresh derivation. Existing committed values:

| municipality | committed `former_municipalities` |
|---|---|
| Adelaide-Metcalfe | Adelaide \| Metcalfe |
| London | *(empty)* |
| Lucan Biddulph | Biddulph \| Lucan |
| Middlesex Centre | Delaware \| Lobo |
| Newbury | *(empty)* |
| North Middlesex | Ailsa Craig \| East Williams \| McGillivray \| Parkhill \| West Williams |
| Southwest Middlesex | Ekfrid \| Glencoe \| Mosa \| Wardsville |
| Strathroy-Caradoc | Caradoc \| Strathroy |
| Thames Centre | North Dorchester \| West Nissouri |

**The single best source for List A across the whole area** turned out to be the County's own
history page, which carries a "Historic Annexations" + "Amalgamation of Middlesex County's
Townships" section covering all eight county municipalities AND London's annexations with
dates: `https://middlesex.ca/living-here/history-middlesex-county`.

#### ⚠ CONFIRMED GAP — Middlesex Centre is missing `London Township`

The suspicion was right, and it is double-sourced:

> "formed on January 1, 1998, with the amalgamation of the former Townships of **Delaware,
> Lobo, and London**." — `https://www.middlesexcentre.ca/about-middlesex-centre`

> "Delaware Township, Lobo Township and **London Township (note that this does not include
> City of London)** were combined to form the Municipality of Middlesex Centre" — County
> history page

The County's own parenthetical is doing exactly the disambiguation we need. Corroboration that
the collision is real: `en.wikipedia.org/wiki/London_Township,_Ontario` **redirects to
Middlesex Centre**. **`London Township` must be added to Middlesex Centre and must NOT resolve
to the City of London.**

#### ⚠ The police-village trap fired, and its name is `Lambeth`

The brief warned that a police village was not a municipality. London's list contains one:

> London annexed "nearly the entire township of Westminster … including the **police village
> of Lambeth**." (`en.wikipedia.org/wiki/London,_Ontario`)

The County history page's looser phrasing — "the Village of Lambeth" — is what would have
misled us. **Lambeth belongs in `everyday_names` only, never in `former_municipalities`.**
Same exclusion for **London South** ("Never incorporated").

#### List A — `former_municipalities` (verdicts)

| municipality | value to ship | verdict |
|---|---|---|
| **London** | London East \| London West \| Petersville \| Broughdale \| Westminster Township \| Town of Westminster | **NEW** (cell was empty) |
| Adelaide-Metcalfe | Adelaide \| Metcalfe | ✅ verified, unchanged |
| Lucan Biddulph | Biddulph \| Lucan | ✅ verified, unchanged |
| **Middlesex Centre** | Delaware \| Lobo \| **London Township** | ⚠ **GAP FIXED** |
| Newbury | *(none)* | ✅ **sourced absence** — incorporated as a village 1873, never amalgamated, absorbed nobody: "The Village of Newbury became its Municipality surrounded by Southwest Middlesex." |
| North Middlesex | Ailsa Craig \| East Williams \| McGillivray \| Parkhill \| West Williams | ✅ verified, unchanged |
| Southwest Middlesex | Ekfrid \| Glencoe \| Mosa \| Wardsville | ✅ verified, unchanged |
| Strathroy-Caradoc | Caradoc \| Strathroy | ✅ verified, unchanged |
| Thames Centre | North Dorchester \| West Nissouri | ✅ double-sourced (own OP §1.2) |

Every one of the eight county rows was checked verbatim against the County history page. **None
of the existing committed values turned out to be wrong** — the only defect was the one
omission.

London detail: London East village 1872 → incorporated 1874 → town 1881 → annexed 1885.
London West incorporated 1874 **as the municipality of Petersville**, renamed London West 1880,
annexed 1897. Broughdale incorporated as a village 1930, annexed 1961. Westminster Township →
Town of Westminster (created 1988 to resist annexation) → ceased to exist 1993-01-01.

**Deliberately NOT in London's List A:** Lambeth (police village) · London South (never
incorporated) · Masonville / Westmount / Oakridge / Pond Mills / White Oaks (communities
annexed 1961, not municipalities) · **London Township and West Nissouri Township** — only
*parts* were annexed in 1993 and both corporations survived into Middlesex Centre and Thames
Centre respectively, **so those two names must resolve there, not to London.**

⚠ **The one unsourced item in List A across all nine: `Byron`.** Annexed 1961-03-07 and
universally written "the Village of Byron", but no source found states it was an *incorporated*
village rather than another police village in Westminster Township. Wikipedia says only that it
"first became a village in 1804", which is settlement language, not incorporation. **Left out
of List A, carried in `everyday_names`.** This is the one to chase.

#### List B — `everyday_names`

All nine were empty in the repo, so this half is entirely new. County-wide backstop:
**Middlesex County Official Plan §2.3.2** lists 13 Urban Areas, 6 Community Areas and ~37
Hamlets — but does not attribute them to municipalities, which is why the local Official Plans
were pulled instead.

**London — confidence HIGH.** The city's 42 official **Planning Districts**, which the city's
own dataset description says "the City of London uses for neighbourhood profiling":
Airport, Argyle, Bostwick, Bradley, Brockley, Byron, Carling, Central London, Crumlin,
East London, Fanshawe, Fox Hollow, Glanworth, Glen Cairn, Hamilton Road, Highbury, Highland,
Huron Heights, Hyde Park, Jackson, Lambeth, Longwoods, Masonville, Medway, North London,
Oakridge, Old Victoria, River Bend, Sharon Creek, South London, Southcrest, Stoney Creek,
Stoneybrook, Sunningdale, Talbot, Tempo, Uplands, West London, Westminster, Westmount,
White Oaks, Woodhull. Plus separately sourced: **Wortley Village**, **Pond Mills**,
**Broughdale**, **Whitehills**.
Source: `https://maps.london.ca/server/rest/services/OpenData/OpenData_Community/MapServer/18`
(landing page `https://opendata.london.ca/datasets/5e086120a5c54832b7aa358887f388a8_18`).
Judgement call left open: Tempo, Jackson, Bradley, Brockley, Woodhull and Sharon Creek read as
planning labels more than spoken names — a matcher-precision decision, not a sourcing one.

**Adelaide-Metcalfe — MEDIUM-HIGH.** Kerwood (the only Community Area), Adelaide, Napier,
Walkers, Cairngorm, Napperton, Hickory Corner.
Source: `https://www.adelaidemetcalfe.on.ca/sites/default/files/2024-04/AM%20OP%20April%202024_Consolidation.pdf`
(Schedule A-1; §3.3 confirms Kerwood). LOW tail, not recommended: Crathie, Dejong, Keyser,
Mullifarry, Springfield, Wrightmans Corners (Wikipedia only).

**Lucan Biddulph — HIGH.** Lucan, Granton ("includes the urban settlements of Lucan and
Granton" — `https://www.lucanbiddulph.on.ca/about`), Clandeboye (the only designated Hamlet).
MEDIUM tail: Mooresville, Elginfield, Whalen Corners, Prospect Hill. **Historical only, do not
ship as current:** Marystown and Wilberforce (former names of Lucan itself).

**Middlesex Centre — HIGH.** OP §5.1 names exactly these settlement areas: Ilderton, Komoka,
Kilworth, Arva, Delaware, Ballymote, Birr, Bryanston, Denfield, Lobo, Melrose, Poplar Hill,
Coldstream. Source: `https://www.middlesexcentre.ca/documents/official-plan` (that path serves
the PDF itself). **Delaware and Lobo correctly appear in BOTH lists** — former townships and
current community names. Excluded per the granularity rule: Kilworth Heights, Lansdowne Park,
Uplands Subdivision, Oriole Park Resort, Lockwood Park.

**Newbury — HIGH. `Newbury` only.** 1.77 km², the single Urban Area in the county OP; it has no
sub-communities. **The brief's instruction not to skip Newbury for its size paid off in two
traps:** "Newbury Station" is in **Southwest Middlesex**, not the village; and the village's own
homepage tagline is "A Full Service Community, in the Heart of Skunks Misery" — **Skunk's
Misery is a nearby woodland tract, not part of the village.** Ship neither.

**North Middlesex — HIGH.** OP §5.1 classifies exactly 13: Ailsa Craig, Parkhill (urban);
Nairn (community); Brinsley, Carlisle, Clandeboye, Corbett, Greenway, Hungry Hollow, Lieury,
Mount Carmel, Sylvan, West McGillivray.
Source: `https://www.northmiddlesex.on.ca/sites/default/files/2024-05/NM_OP_ConsolidatedApril2024.pdf`.
MEDIUM tail: Beechwood, Bornish, Bowood, Moray, Sable, Springbank.

**Southwest Middlesex — HIGH.** "The two major urban centres … are the communities of
**Glencoe and Wardsville**. We also have four hamlet areas including **Appin, Melbourne,
Middlemiss and Pratt Siding**."
(`https://www.southwestmiddlesex.ca/town-hall/about-southwest-middlesex`)
MEDIUM/LOW tail: Ekfrid, North Ekfrid, Strathburn, Tait's Corners, Woodgreen, Newbury Station,
Mayfair, Macksville, Lewis Corners, Riverside.

**Strathroy-Caradoc — HIGH for the core.** Strathroy, Mount Brydges, Melbourne (the about
page's Maps section links Google Maps for exactly these three), plus Campbellvale and Delaware
West (OP: "strictly residential communities", designated Hamlet), plus Cairngorm.
Sources: `https://www.strathroy-caradoc.ca/living-in-strathroy-caradoc/about-strathroy-caradoc/`
and the OP consolidation PDF on `media-001-ca.cdn.govstack.com`.
⚠ **Muncey** is real and significant (site of the Mount Elgin Indian Residential School) but sits
on **Chippewas of the Thames First Nation** territory, not a municipal community — flag it,
do not treat it as an ordinary locality. **Recommended DROP:** Falconbridge, Glen Oak, Christina
— Wikipedia lists them as communities but the OP has them **only as road names**, which is the
likely origin of the Wikipedia entries.

**Thames Centre — HIGH.** OP §1.2: "the urban centres of **Dorchester and Thorndale**, as well
as the smaller settlement areas of **Avon, Crampton, Gladstone, Harrietville, Mossley,
Nilestown, Putnam, Waubuno, and Wellburn**."
⚠ **The OP misspells it "Harrietville" — the correct form is Harrietsville** (county OP and
Wikipedia agree). **Carry both**, since the misspelling is in the municipality's own plan.
MEDIUM/LOW tail: Belton, Cherry Grove, Cobble Hill, Derwent, Devizes, Evelyn, Friendly Corners,
Kelly Station, Oliver, Salmonville, Silvermoon, Three Bridges.

#### ⚠ Boundary-straddlers — one name, two municipalities

These need deliberate handling rather than letting first-match win:
- **Clandeboye** — claimed by both the North Middlesex and Lucan Biddulph OPs
- **Melbourne** — Southwest Middlesex *and* Strathroy-Caradoc (Wikipedia writes "Melbourne (part)")
- **Cairngorm** — on Adelaide-Metcalfe's OP schedule *and* in Strathroy-Caradoc's community list
- **Delaware / Delaware West** — Middlesex Centre community vs Strathroy-Caradoc's "Delaware West"
- **London Township / West Nissouri** — must resolve to Middlesex Centre / Thames Centre, **never London**

---

### Consolidated per-municipality blocks

Four columns are identical across all nine and are stated once above rather than repeated
nine times: `cmsm` = City of London (CMSM/SSM) · `dso_region` = South West Region (DSO SWR,
operated by CSCN) · `ctc_name` = Thames Valley Children's Centre (TVCC) ·
`school_boards` = Thames Valley DSB | London District Catholic DSB | CS Viamonde | CSC
Providence. Only what VARIES is repeated below.

---

**London** — single_tier, City, no upper tier
- `oh_athome_region`: **South West** · **N6B 1Z2** (London City Hall, 300 Dufferin Avenue — sourced from london.ca/contact-us) → `{"name":"South West","map":"","site":"https://ontariohealthathome.ca/region/south-west"}`. Also sourced-address confirmations, all South West: N6A 4L9 (City Hall PO Box 5035), N6A 2P1 (Middlesex County admin, 399 Ridout St N), N6A 5J7 (CSCN/DSO SWR, 171 Queens Ave), N6C 5Y6 (TVCC, 779 Base Line Rd E), N6H 1T3 (the atHome branch itself, 356 Oxford St W). Plus 18 London FSAs probed with filler suffixes, all South West
- `former_municipalities`: London East | London West | Petersville | Broughdale | Westminster Township | Town of Westminster — **NEW**, county history page + Wikipedia
- `everyday_names`: the 42 city Planning Districts + Wortley Village, Pond Mills, Broughdale, Whitehills — maps.london.ca open data
- Social services: **City of London** for all four (OW, child-care subsidy, housing, discretionary)
- Confidence: **high**
- Unresolved: `Byron`'s incorporation status (kept out of List A); whether six planning-district labels are worth shipping as everyday names

**Adelaide-Metcalfe** — lower_tier, Township, County of Middlesex
- `oh_athome_region`: **South West** · N7G 3H6 (township office) → South West
- `former_municipalities`: Adelaide | Metcalfe — ✅ verified unchanged
- `everyday_names`: Kerwood, Adelaide, Napier, Walkers, Cairngorm, Napperton, Hickory Corner — AM Official Plan Schedule A-1 / §3.3
- Social services: **County of Middlesex** for OW + child-care subsidy; **City of London** for housing
- Confidence: **medium-high** (weakest `everyday_names` of the nine — see below)
- Unresolved: Napperton and Hickory Corner rest partly on an OP search snippet; Cairngorm is also claimed by Strathroy-Caradoc

**Lucan Biddulph** — lower_tier, Township, County of Middlesex
- `oh_athome_region`: **South West** · N0M 2J0 (Lucan; Lucan Library, 270 Main St) → South West
- `former_municipalities`: Biddulph | Lucan — ✅ verified unchanged
- `everyday_names`: Lucan, Granton, Clandeboye (+ MEDIUM: Mooresville, Elginfield, Whalen Corners, Prospect Hill)
- Social services: County for OW + subsidy; City of London for housing. OW mailbox at Lucan Library
- Confidence: **high**
- Unresolved: Clandeboye is claimed by North Middlesex too; Marystown/Wilberforce are historical names of Lucan and must not ship as current

**Middlesex Centre** — lower_tier, Municipality, County of Middlesex
- `oh_athome_region`: **South West** · N0M 2A0 (municipal office, Ilderton Rd, Ilderton) → South West; also N0L 1R0 (Komoka) and N0L 1E0 (Delaware) → South West
- `former_municipalities`: Delaware | Lobo | **London Township** ← ⚠ **GAP FIXED**, double-sourced
- `everyday_names`: Ilderton, Komoka, Kilworth, Arva, Delaware, Ballymote, Birr, Bryanston, Denfield, Lobo, Melrose, Poplar Hill, Coldstream — OP §5.1
- Social services: County for OW + subsidy; City of London for housing
- Confidence: **high**
- Unresolved: **`London Township` must resolve HERE, never to the City of London** — the highest-consequence alias in the area

**Newbury** — lower_tier, Village, County of Middlesex · pop. **439** (village's own site)
- `oh_athome_region`: ⚠ **Erie St. Clair** · **N0L 1Z0** (22910 Hagerty Rd, P.O. Box 130 — village office, first-party) → `{"name":"Erie St. Clair","map":"","site":"https://ontariohealthathome.ca/region/erie-st-clair"}` · nearest branch **Chatham**, not London
- `former_municipalities`: **none** — ✅ *sourced absence*, incorporated 1873, never amalgamated
- `everyday_names`: **Newbury only** — 1.77 km², no sub-communities
- Social services: County for OW + subsidy; City of London for housing
- Confidence: **high** on the router result; **medium** that Erie St. Clair is where a Newbury family is operationally served
- Unresolved: the South West / Erie St. Clair tension (see item 1 below). ⚠ Do NOT ship "Newbury Station" (that is Southwest Middlesex) or "Skunk's Misery" (a woodland tract, not part of the village)

**North Middlesex** — lower_tier, Municipality, County of Middlesex
- `oh_athome_region`: **South West** · N0M 2K0 (Parkhill Library, 229 Main St) → South West; N0M 1A0 (Ailsa Craig) → South West
- `former_municipalities`: Ailsa Craig | East Williams | McGillivray | Parkhill | West Williams — ✅ verified unchanged
- `everyday_names`: Ailsa Craig, Parkhill, Nairn, Brinsley, Carlisle, Clandeboye, Corbett, Greenway, Hungry Hollow, Lieury, Mount Carmel, Sylvan, West McGillivray — OP §5.1
- Social services: County for OW + subsidy (OW office **in Parkhill**); City of London for housing
- Confidence: **high**
- Unresolved: Clandeboye shared with Lucan Biddulph

**Southwest Middlesex** — lower_tier, Municipality, County of Middlesex
- `oh_athome_region`: **South West** · N0L 1M0 (Glencoe Library, 123 McKeller St) → South West; N0L 2N0 (Wardsville) → South West
- `former_municipalities`: Ekfrid | Glencoe | Mosa | Wardsville — ✅ verified unchanged
- `everyday_names`: Glencoe, Wardsville, Appin, Melbourne, Middlemiss, Pratt Siding — municipality's own about page
- Social services: County for OW + subsidy (OW office **in Glencoe**); City of London for housing
- Confidence: **high**
- Unresolved: Melbourne shared with Strathroy-Caradoc; note this municipality **surrounds Newbury** but is South West while Newbury is Erie St. Clair

**Strathroy-Caradoc** — lower_tier, Municipality, County of Middlesex
- `oh_athome_region`: **South West** · N7G 2R4 (52 Frank Street, Strathroy) → South West; N0L 1W0 (Mount Brydges) → South West
- `former_municipalities`: Caradoc | Strathroy — ✅ verified unchanged
- `everyday_names`: Strathroy, Mount Brydges, Melbourne, Campbellvale, Delaware West, Cairngorm
- Social services: County for OW + subsidy (**the County's main OW office is in Strathroy**, 34-B Frank St); City of London for housing. County LTC home **Strathmere Lodge** is here
- Confidence: **high**
- Unresolved: **Muncey** is on Chippewas of the Thames First Nation territory — flag, do not treat as an ordinary municipal locality. Recommend DROPPING Falconbridge / Glen Oak / Christina (road names in the OP, not communities). ⚠ Do not propagate the County page's "N7H 2R4" — not a live postal code

**Thames Centre** — lower_tier, Municipality, County of Middlesex
- `oh_athome_region`: **South West** · N0L 1G3 (municipal office, Dorchester) → South West; N0L 1G0 (Dorchester) and N0M 2P0 (Thorndale) → South West
- `former_municipalities`: North Dorchester | West Nissouri — ✅ double-sourced (own OP §1.2)
- `everyday_names`: Dorchester, Thorndale, Avon, Crampton, Gladstone, Harrietsville (**and the OP's misspelling "Harrietville" — carry both**), Mossley, Nilestown, Putnam, Waubuno, Wellburn
- Social services: County for OW + subsidy (OW mailbox at Dorchester Library); City of London for housing
- Confidence: **high**
- Unresolved: **`West Nissouri` must resolve here, never to the City of London** (only part of it was annexed in 1993)

---

## The Passport agency

**Community Services Coordination Network (CSCN)** — the same organisation that runs DSO SWR
(DSO South West Region is a division of CSCN).

- **Name:** Community Services Coordination Network (CSCN)
- **Address:** 171 Queens Ave, Suite 750, London, Ontario N6A 5J7
- **Passport phone:** **1-519-438-4783, extension 1** — "please leave us your contact
  information and a detailed message … and one of our Passport Coordinators will contact you"
- **Hours:** Monday to Friday, 8:30 a.m. to 4:30 p.m.
- **URL:** `https://passportfunding.ca/agencies/dso-south-western-ontario-region`
  (also `https://www.cscn.ca/passport-program-1`)

First-party quote: "CSCN is the Passport agency in the South West portion of the Ministry of
Children, Community and Social Services, West Region. As the Passport Agency, we work with
recipients and families in the following counties: **London-Middlesex**, Elgin, Oxford, Huron,
Perth, Chatham-Kent, Sarnia-Lambton, Windsor-Essex, Grey and Bruce."

Application route: you do **not** apply to CSCN for Passport directly — you apply through
**DSO SWR** (1-855-437-6797). The same page says so: "If you are interested in applying to the
Passport Program and live in one of the ten county areas … please contact the DSO South West
Region (DSO-SWR)."

Confidence: **high** — CSCN is one Passport agency serving all nine municipalities, so this
area adds a single agency, not nine.

---

## Sources

Every URL loaded, with what it returned.

**Ontario Health atHome router (first-party, per-postal-code)**
- `https://hccss-prod-func.azurewebsites.net/api/FindMyRegion?postalCode=<6-char>` — 200 +
  JSON for a live code; **404 + zero-length body for a 3-char FSA** and for a non-existent
  code. ~45 codes probed; results tabulated above.

**Province**
- `https://www.ontario.ca/page/service-system-managers-child-care-and-early-years-programs` —
  200, full SSM list. Definitive: one "City of London" entry, two contact bodies, nine
  municipalities.
- `https://www.msdsb.net/images/ADMIN/Governance/CONSOLIDATED-MUNICIPAL-SERVICES-MANAGERS.pdf`
  — read via r.jina.ai; PDF→text OK. Row 18: "London C | London C, Middlesex CO".

**County of Middlesex** (Drupal; `sitemap.xml` 200, 30,215 bytes — use it, the menu paths lie)
- `https://www.middlesex.ca/` — 200, 35,713 bytes. Nav + footer (399 Ridout St N, London,
  ON N6A 2P1, Tel 519-434-7321).
- `https://www.middlesex.ca/who-does-what` — 200. County-vs-local service split, quoted above.
- `https://middlesex.ca/socialservices/ontarioworks` — 200. OW is County-delivered; offices
  Strathroy/London/Parkhill/Glencoe; 1-888-999-1142.
- `https://middlesex.ca/housing-and-homelessness` — 200. HPP + Housing Access Centre links.
- `https://middlesex.ca/departments/human-services/housing-and-homelessness/housing-access-centre`
  — 200. "The County of Middlesex works in partnership with the City of London…"
- `https://middlesex.ca/departments/human-services/childrens-services` — 200.
- `https://middlesex.ca/departments/human-services/childrens-services/childcare-fee-subsidy-program`
  — 200. County-delivered subsidy; 519-434-7321 ext. 2289; OneHSN waitlist.
- `https://middlesex.ca/departments/human-services` — 200. Department overview.
- ⚠ `https://www.middlesex.ca/departments/human-services/ontario-works` and
  `…/housing-and-homelessness` — **200 carrying a "Page not found" body.** Menu label ≠ URL.

**City of London** — ⚠ **`london.ca`'s 403 is TRANSIENT, not a permanent or UA-based block.**
Worth stating carefully, because three of us got three different answers and all three
"rules" are wrong:
- My first pass: every path 403'd with a 17-byte body, including `/sitemap.xml`.
- The services agent concluded a browser User-Agent fixes it and only `/sitemap.xml` 403s.
- **I then re-tested both.** `…/community-services/ontario-works` returned **200, 48,986
  bytes with curl's DEFAULT User-Agent** — the same request that had 403'd earlier — and
  identically 200/48,986 with a browser UA. So the UA theory is wrong too;
  **london.ca rate-limits, and the 403 clears on retry.**
- **Rule to carry forward: on london.ca, a 403 is not evidence of anything. Retry it, or go
  through r.jina.ai (which never failed).** `london.ca/sitemap.xml` does serve — 200, but only
  299 bytes, i.e. a sitemap *index*; the services agent paginated it via `?page=1..2` to
  3,573 URLs.
- `https://london.ca/` — 200 to curl for the footer only ("300 Dufferin Avenue", 519-661-CITY,
  3-1-1 within London).
- `https://london.ca/living-london/community-services/ontario-works` — via r.jina.ai, full
  text. London-facing only; five named front counters; Life Stabilization 519-661-4520.
- `https://london.ca/frequently-asked-questions-community-housing` — via r.jina.ai, full text.
  "London and Middlesex County"; London Middlesex Community Housing; Coordinated Access
  519-661-4663.

**Ontario Health atHome region pages**
- `https://ontariohealthathome.ca/region/south-west` — via r.jina.ai. Offices: **London, 356
  Oxford Street West, N6H 1T3**; Owen Sound; St. Thomas; Stratford; Woodstock. Forms use the
  sub-area label "London Middlesex".
- `https://ontariohealthathome.ca/region/erie-st-clair` — via r.jina.ai. Offices: **Chatham
  (N7M 5Z8)**, Sarnia, Windsor. **No Middlesex office.**

**Developmental services / Passport**
- `https://www.dsontario.ca/agencies/dso-southwest` — via r.jina.ai. DSO SWR; serves London
  and Middlesex; 171 Queens Ave Ste. 750, London N6A 5J7; 1-855-437-6797; administered by CSCN.
- `https://passportfunding.ca/agencies/dso-south-western-ontario-region` — via r.jina.ai.
  CSCN is the Passport agency for London-Middlesex + 9 other counties; 1-519-438-4783 ext. 1.

**Children's treatment centre**
- `https://www.tvcc.on.ca/program/school-therapy-services` — via r.jina.ai. "TVCC provides
  School Therapy Services in publicly funded schools in London, Middlesex, Elgin, Oxford,
  Huron, Perth, Grey and Bruce counties."
- `https://www.tvcc.on.ca/about-us` — via r.jina.ai. Address 779 Base Line Road East, London,
  Ontario N6C 5Y6. (Body otherwise thin — footer only.)

**School boards**
- `https://www.tvdsb.ca/` — 200. "serves students across the City of London, Elgin, Middlesex
  and Oxford Counties."
- `https://www.ldcsb.ca/apps/pages/index.jsp?uREC_ID=1076461&type=d&pREC_ID=1360087` — via
  r.jina.ai. Elementary boundary-map index naming schools in Strathroy, Delaware, Parkhill,
  Glencoe, Dorchester, Lucan.
- `https://www.cscprovidence.ca/` — 200. "englobe les régions de … London-Middlesex-Elgin …"
- `https://gabrieldumont.csviamonde.ca/` — 200. JSON-LD `"legalName":"Conseil scolaire
  Viamonde"`, `"areaServed":"London"`, 2463 boulevard Evans, London N6M 0B1.
- `https://csviamonde.ca/…` and `https://www.ldcsb.ca/about` — reachable but JS-rendered /
  empty to both curl and r.jina.ai; **not** used as evidence.

**Municipal sites — all nine reachable, HTTP 200, verified by body**
adelaidemetcalfe.on.ca (15,008 b) · lucanbiddulph.on.ca (18,663 b) · middlesexcentre.on.ca →
redirects to **middlesexcentre.ca** (16,272 b) · newbury.ca (192,733 b, **Wix/JS — homepage
scrape yields renderer JSON, use r.jina.ai**) · northmiddlesex.on.ca (17,804 b) ·
southwestmiddlesex.ca (15,724 b) · strathroy-caradoc.ca (100,475 b) · thamescentre.on.ca
(86,263 b) · middlesex.ca (35,713 b).
- `https://www.newbury.ca/contact` — via r.jina.ai. "Village of Newbury, Ontario, 22910
  Hagerty Rd., P.O. Box 130, **N0L 1Z0**", office@newbury.ca, 519-693-4941, "Population 439".

**Alias sources** (loaded by the alias sub-agent; all returned real bodies)
- `https://middlesex.ca/living-here/history-middlesex-county` — **the highest-value single
  source in this area.** "Historic Annexations" + "Amalgamation of Middlesex County's
  Townships" covers all eight county municipalities' List A *and* London's annexations.
- `https://www.middlesexcentre.ca/about-middlesex-centre` — the three-township amalgamation.
- `https://www.middlesexcentre.ca/documents/official-plan` — serves the **OP PDF itself** at
  that path, despite the `/documents/` shape.
- `https://www.adelaidemetcalfe.on.ca/sites/default/files/2024-04/AM%20OP%20April%202024_Consolidation.pdf`
- `https://www.lucanbiddulph.on.ca/about` and its OP PDF (`…/2026-04/Lucan%20Biddulph%20Offical%20Plan%20-%20October%202024.pdf`)
- `https://www.northmiddlesex.on.ca/sites/default/files/2024-05/NM_OP_ConsolidatedApril2024.pdf`
- `https://www.southwestmiddlesex.ca/town-hall/about-southwest-middlesex`
- `https://www.strathroy-caradoc.ca/living-in-strathroy-caradoc/about-strathroy-caradoc/` and
  the OP consolidation PDF on `media-001-ca.cdn.govstack.com`
- Thames Centre OP consolidation PDF on `media-001-ca.cdn.govstack.com`
- `https://www.middlesex.ca/sites/default/files/2026-06/Middlesex%20County%20Official%20Plan%20June%205%2C%202025_FINAL%20consolidated.pdf` — county OP §2.3.2
- `https://maps.london.ca/server/rest/services/OpenData/OpenData_Community/MapServer/18` —
  London's 42 Planning Districts. `maps.london.ca` never 403s.
- Wikipedia: `London,_Ontario` · `Westminster,_Middlesex_County,_Ontario` ·
  `London_Township,_Ontario` (redirects to Middlesex Centre — corroborates the collision).

**Repo**
- `data/geography_crosswalk.csv` — all nine already present as spine rows (2026-08-12).

---

## What I could not settle

Stated plainly rather than papered over.

1. **⚠ Whether Newbury is operationally served by Erie St. Clair (Chatham) or by South West
   (London).** The router says Erie St. Clair for N0L 1Z0, and the isolated-single-code sweep
   says that is deliberate. But South West's own forms group "London Middlesex" as one
   sub-area without enumerating municipalities, and Erie St. Clair has no Middlesex office.
   **The one call that would close it:** phone Ontario Health atHome South West
   (1-877-900-5667) or Erie St. Clair (Chatham) and ask which branch takes a referral for a
   patient at a Newbury N0L 1Z0 address. I did not place it — out of scope for a research
   pass, but it is a five-minute question with a definitive answer.
   **Interim recommendation:** write `Erie St. Clair` for Newbury (the first-party router is
   the brief's designated authority) and carry a note naming the tension, so an answer to a
   Newbury family says which branch AND that Chatham is the office.
2. **A second-order consequence of #1 I could not check:** whether the *rest* of Newbury's
   health-system routing (hospital, OHT, community support services) also runs to
   Chatham-Kent rather than London. Newbury's OW, child care, library, paramedics and
   planning all run to Middlesex/London, so a Newbury family may straddle two health systems
   and one social-services system. Worth a Phase B look.
3. **`N7H 2R4` on the County's Ontario Works page is almost certainly a typo.** It gives
   "34 - B Frank Street, Strathroy, Ontario **N7H 2R4**", but Strathroy's FSA is **N7G**
   (the municipal office at 52 Frank Street is N7G 2R4), and probing `N7H2R4` against the
   router returns an **empty 404** — i.e. not a live code, whereas `N7G2R4` resolves fine.
   **Do not propagate N7H 2R4 into Layer 1.** I could not confirm the correct code for
   34-B Frank Street specifically from a second source.
4. **Middlesex County's child-care subsidy vs the City's** — I confirmed both bodies run a
   subsidy and share the OneHSN waitlist, but I did not establish what happens for a family
   that moves across the London/Middlesex line mid-subsidy, or whether a Middlesex child can
   use a London centre on a County subsidy. Likely yes given the joint waitlist; unverified.
5. **LDCSB has no first-party catchment statement I could load.** The board's own site is
   JS-rendered and its "about" pages returned nothing to curl or r.jina.ai. I substituted
   something stronger for our purposes — its own school-boundary map index naming schools in
   six of the eight Middlesex municipalities — but the tidy sentence "LDCSB serves London,
   Elgin, Middlesex and Oxford" rests on secondary sources.
6. **Alias sourcing.** Every alias set across all nine municipalities is sourced — this area
   does **not** repeat Halton's unsourced-set finding. Three residuals, named plainly:
   - **`Byron` (London) — the one genuinely unsourced item.** Annexed 1961-03-07, universally
     written "the Village of Byron", but nothing found establishes it was an *incorporated*
     village rather than a police village in Westminster Township. Kept out of
     `former_municipalities`, carried in `everyday_names`. Given that Lambeth — annexed in the
     same Westminster sweep — **was** a police village, the prior should be that Byron was too.
     I probed this myself after the agent reported. Wikipedia's infobox does carry
     "Incorporated (village) | **1804** (as Hall's Mill)" — but **1804 predates the legal
     framework for incorporating villages in Canada West by about forty-five years** (the
     Baldwin Act is 1849), so that field is using "incorporated" loosely for "became a
     settlement", not as a municipal-status claim. The body text agrees: it says only that
     Byron "first became a village in 1804". **Treat as unsourced and do not ship in List A.**
     A definitive answer is likely in Grainger, *Vanished Villages of Middlesex* (Dundurn,
     2002), p. 293 — the citation Wikipedia itself hangs the annexation on.
   - **Adelaide-Metcalfe's `everyday_names` is the weakest of the nine.** Its OP names hamlets
     on a schedule map rather than in an enumerated policy section, so **Napperton** and
     **Hickory Corner** rest partly on a search snippet of that OP rather than on extracted
     text. A re-read of the AM OP schedules would bring it to parity.
   - **Adelaide-Metcalfe and Southwest Middlesex do not expose their Official Plans at the
     `/documents/official-plan` path** the other Drupal municipal sites use — recorded so a
     future pass doesn't retread it.
7. **The six services of trap 2** — six residuals, all from the services pass:
   - **The legal instrument behind the s.319 property-tax relief in Middlesex.** Middlesex
     Centre publishes concrete terms (≤$150,000 assessment + GIS or ODSP), but the by-law text
     could not be located — the County sitemap exposes only five by-laws and its `/laws`,
     `/by-laws` and `/departments/legislative-services` paths all 301. **Unresolved: whether it
     is a COUNTY by-law that all eight administer (likely, given s.319 attaches upper-tier) or
     a Middlesex Centre by-law.** This matters a lot: if it is a County by-law, the other seven
     municipalities have the program and simply do not publish it, and the right answer to a
     Strathroy-Caradoc family is "phone your office and ask", not "you don't have this."
     Needs the County Clerk or an agenda-archive search.
   - **The City of London deferral by-law number and current application route.** Terms come
     from a 2024/25 council submission; nothing on london.ca, no by-law in the published index.
     Whether the March 2025 report changed anything by Aug 2026 is unknown.
   - **Strathroy-Caradoc's actual "Can I Play Too" rate** — site says 50%, its own form (Jan
     2020) says 75% / $500 / $1,000. One is stale; cannot tell which. Ship the phone number.
   - **Whether the six municipalities with no published recreation subsidy genuinely have
     none.** Sitemaps were complete and the relevant pages were read, so this is a solid "not
     published" — but Thames Centre's and Strathroy-Caradoc's site search is JS-rendered and
     Lucan Biddulph / North Middlesex / Adelaide-Metcalfe have no site search at all, so an
     unlinked page or a counter-only program cannot be excluded. **Same caveat on the snow
     findings for those municipalities.** Per runbook v1.9, a fetch-only absence is not a
     verified absence — these are "not published", which is weaker, and I am labelling them so.
   - **Whether North Middlesex or Adelaide-Metcalfe is pursuing replacement transit.** North
     Middlesex ran public meetings about public transit (undated notices in its sitemap) but
     has no current transit page; outcome unknown.
   - **County Connect Route 4 accessibility parity.** The `/ct` page says all buses are
     wheelchair accessible with lift and two spaces, but names the bike rack for Routes 1 and 2
     only; no Route-4-specific accessibility statement found.
8. **A process note worth keeping.** The services agent tried to reply to the alias agent
   directly and got "No agent named 'general-purpose' is reachable" — sub-agents in this
   topology cannot address each other by type name. Both reported to me instead and nothing was
   lost, but a fan-out design that assumes peer-to-peer messaging would silently drop findings.

---

## Tool calls + sub-agents

**Me (lead):** ~55 tool calls. Roughly 60 postal-code probes against the Ontario Health
atHome router (batched into ~8 Bash calls), ~25 direct URL fetches (curl or r.jina.ai), 8
WebSearch calls, and the file writes. **I did not run out of WebSearch budget.**

**WebSearch total across the whole agent tree: ~10 calls** — 8 mine, 2 from the alias agent,
plus whatever the services agent used (declared below). Well under the ~200 ceiling. Direct
URL probing plus `sitemap.xml` enumeration did nearly all the work, exactly as the brief
advises; search was used only for disambiguation (the CMSM list, the DSO/Passport agency
names, the French school boards, the Byron question).

**Sub-agent 1 — alias research (declared).**
*Asked:* `former_municipalities` and `everyday_names` for all nine municipalities, each with a
source URL; explicit instruction that a police village is not a municipality; explicit
instruction to append "Ontario" to every search; explicit instruction to name unsourced sets
rather than pad them. Mid-task I sent it the nine committed spine values from
`data/geography_crosswalk.csv` and asked it to **verify-and-extend rather than re-derive**,
flagging one specific suspicion (Middlesex Centre missing "London Township").
*Came back:* 69 tool uses, 2 WebSearch calls. Confirmed the Middlesex Centre gap with two
independent sources; caught the Lambeth police-village trap in London's list; verified all
eight existing county values as correct and unchanged; produced sourced `everyday_names` for
all nine; identified four boundary-straddling names; and named `Byron` as the single item it
could not source. Its "sourced absence" finding for Newbury is a real answer, not a gap.

**Sub-agent 2 — service-delivery research (declared).**
*Asked:* which body actually delivers each of the six trap-2 services (conventional transit ·
specialized/para transit · income-based fare subsidy · recreation fee assistance ·
property-tax relief · snow clearing), named per municipality where they differ; plus the rural
medical-transportation question, with the explicit instruction that a verified absence is
valuable but that "no transit" and "no way to get to a medical appointment" are different
findings. Mid-task I sent it two leads I turned up incidentally — the VON Accessible
Transportation Program link on the County's LTC page, and the confirmed existence of
Middlesex County Connect — plus the three host-specific gotchas (middlesex.ca menu paths,
london.ca 403s, newbury.ca being Wix).
*Came back:* 118 tool uses, 7 WebSearch calls. A full six-service map naming the delivering
body per municipality; the County Connect route table with **four municipalities verified as
touched by no route**; two stale municipal transit pages that would mislead a caregiver; the
London income-pass LICO table and its London-residency gate; a three-of-nine recreation
picture and a one-of-nine result for both property-tax relief and snow clearing; the London
tax-deferral mechanic recovered from a council PDF because it is not on london.ca at all; and
the §7 medical-transportation answer (VON, Four Counties, the CSS Network front door). It also
corrected my london.ca claim — and its correction was itself wrong, which I only found by
retesting. See correction 3 at the top.

**Total across the tree: ~55 + 69 + 118 ≈ 240 tool calls, ~17 WebSearch calls.** No agent ran
out of WebSearch budget.

**Both sub-agents were one level deep and neither spawned children.** Two sub-agents is the
brief's cap and I did not exceed it.

---

## Bottom line for the orchestrator

1. **`cmsm` = `City of London` for all nine — but the designation and the counter are
   different bodies for eight of them.** OW and child-care subsidy for Middlesex residents are
   delivered by the **County of Middlesex**; only **social housing** routes to the City of
   London's Housing Access Centre. The task brief's expectation was right on one of three.
2. **`oh_athome_region` splits: Newbury is `Erie St. Clair` (Chatham office); the other eight
   are `South West` (London office).** Isolated single-postal-code assignment, swept and
   confirmed deliberate. One residual tension flagged, with the phone call that would close it.
3. **Trap 2 fires backwards here: the upper tier delivers transit.** And four of the eight
   Middlesex municipalities have no route at all — with a real medical-transportation answer
   (VON, Four Counties) that the County's own directory omits.
4. **One data gap fixed: Middlesex Centre was missing `London Township`** — double-sourced,
   and it must never resolve to the City of London. One police-village trap caught (`Lambeth`).
   **One item genuinely unsourced: `Byron`.** No alias set came back unsourced otherwise.
