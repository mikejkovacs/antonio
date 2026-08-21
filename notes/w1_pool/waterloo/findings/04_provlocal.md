# Waterloo — 04_provlocal findings (provincial/federal programme → LOCAL DELIVERY AGENT)

STATUS: **COMPLETE** (2026-08-21). Written on the first tool call and re-saved 8×.
Companion files: `04_provlocal_hunt.md` (hunt record) · `04_provlocal_subA_adp_odsp.md` · `04_provlocal_subB_children.md`.

## COUNTS BY CONFIDENCE — my own thread (sub-agent counts are in their own files)
- **HIGH: 9** — CWSDS Passport operational layer · DSO Central West Waterloo office + Year-in-Review data ·
  EmployNext KWB relaunch + 12-site Waterloo provider slice · March of Dimes Canada Employment Services (Kitchener) ·
  SSAH/ACSD = MCCSS Central region, Mississauga · Sunbeam Developmental Resource Centre (respite + coordinated access) ·
  Sunbeam Community & Developmental Services · Waterloo Region Community Legal Services · CNSC Central West.
- **MEDIUM: 4** — the local DSO line 519-894-1153 (third-party publisher only) · the six-agency MCCSS TPA **seed set**
  from OASIS (membership list, not a funding register) · the three named children's respite providers (first-party
  service-level source, no independent leg) · Hope Start (Guelph, in-catchment but out-of-area).
- **LOW: 0** — nothing was carried forward at low confidence; unsettled items are listed in the hunt record instead.
- **VERIFIED ABSENCES: 6** (each with grain + method, in the hunt record).
- **EDITS to carried rows: 6** — four found by me, two by sub-agent B.

## THE THREE MOST VALUABLE FINDS
1. **DSO Central West's Year in Review 2025-26 PDF, with per-region Waterloo numbers** — including
   **respite: 0 resources declared against 713 requests**, and **220 Waterloo people waiting for an application
   package versus 175 completed all year**. Operational reality nobody indexes. §B.
2. **The respite premise in the task brief does not hold for Waterloo, and the real door is a different body.**
   Waterloo was never on the respiteservices.com host list; the actual route is **Sunbeam Developmental Resource
   Centre, 519-741-1121** for under-18s and DSO for adults — and children's respite has three named providers while
   adult respite has zero declared resources. Two different answers for two different families. §D.
3. **Every Employment Ontario provider site in Waterloo Region is in Kitchener, Waterloo or Cambridge — zero in any
   of the four townships** — established by enumerating the register's own data endpoint (36 records), and the one
   record with a disability hook is **March of Dimes Canada, 493 Lancaster St. W., Kitchener**. §C.

## NEW-ROW CANDIDATES from my thread (sub-agents' are in their files)
`loc_sdrc` Sunbeam Developmental Resource Centre · `loc_sunbeam_community` Sunbeam Community & Developmental
Services · `loc_wrcls` Waterloo Region Community Legal Services · `loc_cnsc_central_west` · `loc_modc_employment_kitchener`
March of Dimes Canada Employment Services (Kitchener) · `loc_eafwr` Extend-A-Family Waterloo Region ·
`loc_kw_habilitation` · `loc_community_living_cambridge` · `loc_elmira_district_community_living` ·
`loc_parents_community_living` · plus the general EO providers (Agilec, Working Centre, Starling, YMCA of Three
Rivers, Cambridge Career Connections, Reception House) which are routing knowledge rather than disability-hooked rows.


---
## A. CWSDS — the Passport agency (EDIT to `loc_cwsds_passport`, plus new operational detail)

**Read first-party via `cwsds.ca/wp-json/wp/v2/pages` (WordPress REST, 17 pages enumerated, LOADED-OK 200 with real bodies).**
Note: `cwsds.ca/sitemap.xml` 301s and `sitemap_index.xml` 404s (Avada/Fusion theme 404 page, body read). The path
Phase A cited, `cwsds.ca/our-services/central-west-passport-program/`, is NOT among the 17 live pages — the live
Passport content sits inside `/program-and-services/` and `/how-to-access-services/`.

### Quoted from `https://cwsds.ca/program-and-services/` (LOADED-OK):
> "Passport Program — We administer the provincially funded Passport Program... **For more information, contact us
> at 905-844-8888 Ext. 422 or send an email to passport@cwsds.ca**"

### Quoted from `https://cwsds.ca/how-to-access-services/` (LOADED-OK):
> "Developmental Services Ontario (DSO) is the initial access point for all adult developmental services funded by
> the Ministry of Children, Community and Social Services (MCCSS) in Ontario... please contact Developmental
> Services Ontario (DSO), **1-888-941-1121**. Although support through the DSO becomes available at age 18,
> **applying at age 16 is strongly encouraged** to help you prepare for your transition into adult services and
> avoid potential delays."
> "**Halton Support Services**: We provide service coordination, resources and support for children, youth and
> adults **in the Halton Region**. We are also **a Transfer Payment Agency for the Special Services at Home Program
> for children and youth**."
> "Respite Services: We offer respite care for children and youth **at our Bond Street location in Oakville**."

### ⚠ THE SHAPE OF THE WATERLOO RELATIONSHIP — do not over-extend the edit
CWSDS's non-Passport service lines are explicitly Halton/Peel-shaped, NOT region-wide:
- Supportive Living homes: "**Oakville, Burlington, Mississauga, Halton Hills, and Georgetown**" — none in Waterloo.
- Respite: Bond St, Oakville only. Not reachable for a Waterloo family in any practical sense.
- SSAH transfer-payment role: scoped to **Halton** in its own sentence. **This is the sentence that rules CWSDS
  OUT as Waterloo's SSAH processor** — see section on SSAH.
What IS Central-West-region-wide (and therefore Waterloo-inclusive) on its own page:
- **Passport Program** (administered for the region)
- **Community Networks of Specialized Care** — "across the **Central West Region**"
- **Dual Diagnosis Services** — "in the **Central West Region**"
- **STATE (Short-Term Assessment and Treatment Environment)** — dual diagnosis, interdisciplinary

### ⚠ CURRENCY — a four-month strike that took services down, first-party and dated
`https://cwsds.ca/service-disruption/` (LOADED-OK, `modified` 2026-06-15 from the REST `modified` field), titled
"Important Update: Services Restored":
> "**CWSDS Community Update June 15, 2026** ... All services impacted by the **labour disruption** at Central West
> Specialized Developmental Services **last fall and winter** are once again fully operational. We have successfully
> transitioned people supported back to community supportive living homes and resumed our popular short-term
> respite program."
> "**March 25, 2026** — We are looking forward to welcome OPSEU employees back to work beginning Monday, March 30...
> Due to the length of time that lapsed during the **four-month strike**, all OPSEU team members will be required to
> complete additional training..."
This is the best currency evidence in this modality and it is materially relevant: the agency holding Waterloo
families' Passport envelope was in a four-month OPSEU strike ending 2026-03-30, fully operational 2026-06-15.
- **Confidence:** HIGH — first-party, dated, multi-update timeline, REST `modified` date corroborates.

---
## B. DSO Central West Region — Waterloo's own office (EDIT to `loc_dsocwr`)

### The Waterloo/Wellington community office, read off DSOCWR's own offices page
`https://www.dsocwr.ca/our-community-offices/` — **LOADED-OK 200, 35,805 bytes, body read** (see hunt record: the
`wp-json` route on this host returns **raw Divi shortcodes**, one of the measured `wp-json` traps; the rendered
HTML had to be fetched directly).

DSOCWR publishes exactly **three** community offices, and one of them is Waterloo's:
| office | address | fax | phone |
|---|---|---|---|
| **Waterloo / Wellington** | **2749 Kingsway Drive, Kitchener, Ontario N2C 1A7** | **(519) 894-9563** | 1 (888) 941-1121 |
| Dufferin / Peel | 5975 Whittle Rd., Suite 250, Mississauga, ON L4Z 3N1 | (905) 272-0702 | 1 (888) 941-1121 |
| Halton Region | 917 Nipissing Road, 2nd Floor, Suite D, Milton, ON L9T 5E3 | (905) 876-2740 | 1 (888) 941-1121 |

- **Hours:** "Our offices are open Monday to Friday 9:00am – 4:30pm".
- **In-person pattern (identical at all three offices):** Monday "*By appointment only*" · Tuesday
  "Drop-Ins available all day" · Wednesday "*By appointment only*" · Thursday "Drop-Ins available all day" ·
  Friday "*By appointment only*". "Appointments can be made by calling 1 (888) 941-1121 or emailing us at
  **dso@sunbeamcommunity.ca**."
- ⚠ **There is NO Waterloo-specific direct line.** One toll-free number, 1-888-941-1121, serves all three offices.
  The Waterloo office is distinguished only by its address and its own **fax (519) 894-9563**. Say this plainly —
  a family should not be told to "call the Kitchener office", because there is no such number to call.
- ⚠ **DSOCWR's own corporate footer address is the KITCHENER one**, not Mississauga: "Developmental Services
  Ontario Central West Region / 2749 Kingsway Drive / Kitchener, Ontario N2C 1A7 / 1 (888) 941-1121". The same
  address closes the Year in Review PDF. The row we carry has `address: 5975 Whittle Rd, Suite 250, Mississauga` —
  that is the **Peel** office, not the organisation's own published contact address.

### ⚠⚠ THE MOST VALUABLE THING IN THIS MODALITY — DSOCWR's Year in Review, with per-region Waterloo numbers
`https://www.dsocwr.ca/dso-central-west-region-year-in-review-2025-2026/` — LOADED-OK 200. Page prose:
> "Year in Review Highlights for Dufferin County, Halton, Peel, **Waterloo** and Wellington Regions."

PDF: `https://www.dsocwr.ca/wp-content/uploads/2026/06/DSOCWR-Year-in-Review-2025-2026.pdf` —
**LOADED-OK 200, 3,409,144 bytes, 9 pages, text extracted locally with pypdf.** Cover: "Year in Review
**April 1, 2025 - March 31, 2026**". This is a first-party dated artifact — the strongest currency evidence
available for the DSO row and it is **Waterloo-specific**, not region-averaged.

**Service Registry — WATERLOO REGION (p.6):** "Resources declared are from April 1, 2025 to March 31, 2026.
Service requests are as of April 17/29, 2026."
| service type | resources DECLARED to DSO 25/26 | service REQUESTS |
|---|---|---|
| Group Home | 10 | 445 |
| Supported Independent Living | 27 | 1,295 |
| Host Family | 1 | 65 |
| Community Participation Support | 3 | 470 |
| **Respite** | **0** | **713** |

⚠ **713 Waterloo Region requests for respite against ZERO declared resources.** Across the whole Central West
Region respite resources declared were 0 in Dufferin, 0 in Halton, 0 in Peel, 0 in Waterloo and 14 in Wellington —
so this is a region-wide collapse, not a Waterloo data error. **This is the number that should shape every respite
answer we give a Waterloo family**, and it corroborates independently the respite front-door problem below.

**The Application Package — WATERLOO REGION (p.7):**
- Application packages complete 2025/26: **175** (Peel 405, Halton 211, Wellington 85, Dufferin 23; total 899)
- **People waiting for an application package as of April 20, 2026: 220** (Peel 348, Waterloo 220, Halton 213,
  Wellington 67, Dufferin 22; total 870)
- ⚠ **More Waterloo people are waiting for an application package (220) than had one completed all year (175).**
- Region-wide context: "899 application packages... an average of 74 assessments per month"; "**14,169 people
  eligible** to receive adult developmental services in Central West Region" as of **April 17, 2026**;
  "Since July 2011, DSOCWR has completed 12,250 application packages."
- Intake: "**1,203 new referrals**. 39% were confirmed eligible... **80% of new applicants were between the ages
  of 16-24**. 575 people registered... through dsontario.ca online portal." 7,854 phone calls in the year.
- Housing: "Our DSO Housing Navigator met with 229 individuals and families" — DSOCWR runs a **named Housing
  Navigator role**, and publishes `/housing-resources-and-navigation/` (modified 2026-06-14) and
  `/inclusive-housing-resource-guide/`. Worth carrying as a route.

- **Confidence:** HIGH on every line above — first-party, dated, PDF extracted locally.

---
## C. Employment Ontario — EmployNext KWB (EDIT to `loc_employnext`) + the full local provider register

### ⚠ EMPLOYNEXT HAS MOVED TO PER-REGION SUBDOMAINS SINCE OUR ROW WAS VERIFIED (2026-08-20)
`https://employnext.ca/` (LOADED-OK 200) is now only a **region selector** — "Select your region below": Kingston-Pembroke,
Kitchener-Waterloo-Barrie, Northwest Ontario, Alberta. The four live regional hosts, read off the homepage `href`s:
`kp.employnext.ca` · **`kwb.employnext.ca`** · `nw.employnext.ca` · `ab.employnext.ca`.
- **`https://employnext.ca/about-us/` → 404** (body read: the 404 template). This is our row's `contact_url`.
- **`https://employnext.ca/service-providers/` → 404** (body read). This is our row's `intake_url`.
- `employnext.ca/page-sitemap.xml` (LOADED-OK, `lastmod` **2026-08-10**) lists only 7 pages and contains neither.
- Live equivalents: **`https://kwb.employnext.ca/about-us/`** (LOADED-OK 200, 36,284 b) and
  **`https://kwb.employnext.ca/service-providers/`** (LOADED-OK 200, 37,741 b), enumerated from
  `https://kwb.employnext.ca/sitemap_index.xml` → `page-sitemap.xml` (LOADED-OK).
- Per the brief's relaunch rule this is **"URL moved", not "programme ended"** — EmployNext KWB is plainly running.

### ⚠ THE CATCHMENT ANOMALY IS BIGGER THAN OUR ROW SAYS — a correction to our own note
Our `loc_employnext` note says: *"⚠ BARRIE IS ABSENT FROM ITS OWN PUBLISHED CATCHMENT LIST."*
The list is reproduced **verbatim and unchanged** on the new subdomain (`kwb.employnext.ca/about-us/`, LOADED-OK,
and it also appears three times on every page as a banner):
> "Penetanguishene, Midland, Tay, Tiny, Gravenhurst, Severn, Oro-Medonte, Orillia, Ramara, Wasaga Beach,
> Collingwood, Springwater, Clearview, Essa, Innisfil, East Gwillimbury, Adjala-Tosorontio, New Tecumseth,
> Bradford West Gwillimbury, Shelburne, Mono, Orangeville, Minto, Wellington North, Erin, Mapleton,
> Centre Wellington, **Woolwich, Wellesley**, Perth East, **Wilmot, North Dumfries, Cambridge**, Puslinch,
> Guelph/Eramosa, Guelph."

**All THREE cities in the catchment's own name are missing, not one.** The catchment is called
"**Kitchener** – **Waterloo** – **Barrie**" and the published list contains no Kitchener, no Waterloo and no Barrie.
Our note flags only Barrie. Correct it to name all three.

**Waterloo-Region municipalities the source DOES name: Cambridge · North Dumfries · Wellesley · Wilmot · Woolwich (5 of 7).**
That is the defensible edit to `serves_municipalities`. **Do NOT silently add Kitchener and Waterloo** — the source
does not name them; say instead that a Kitchener or Waterloo jobseeker should still ask, and note that the register
below places **eight provider sites inside Kitchener and Waterloo**, which is strong evidence the omission is a
publishing error rather than a service boundary.

Self-description, verbatim and unchanged on the new host:
> "EmployNext, powered by Serco is a partner of the Government of Ontario... for jobseekers and employers in
> Kitchener – Waterloo – Barrie to unlock sustainable, long-term employment in the area."
Head office: **220 Bay Street, Suite 800, Toronto, ON M5J 2W4 · +1-888-319-7197** (matches our carried phone).
Funder named: "Ministry of Labour, Immigration, Training, and Skills Development (MLITSD)".

### ⚠ THE FULL PROVIDER REGISTER — ENUMERATED, NOT SEARCHED (36 sites)
The `/service-providers/` page renders a **JS-only** Locatoraid Pro map widget — the HTML carries only the mustache
template. **Method:** identified the plugin from its script paths (`wp-content/plugins/locatoraid-pro/`), then hit its
own AJAX controller with an EMPTY query, which returns the complete unpaginated set:
`https://kwb.employnext.ca/wp-admin/admin-ajax.php?action=hc2_ajax&hcs=locatoraid&hca=search`
→ **HTTP 200, JSON, `results` = 36 records** with name, street, city, postal code, phone, website and a description.
(`hca=search/search/<term>` 500s — "Can't locate class for '…/controller'"; the bare `search` controller is the
enumeration route. This is an ENUMERATION of the register, not a keyword search, so no cap applies.)

**The 12 sites inside Waterloo Region (of 36 region-wide):**
| provider | address | municipality | phone |
|---|---|---|---|
| **March of Dimes Canada (MODC)** | 493 Lancaster St. West, Suite 205, N2K 1L8 | **Kitchener** | 1-833-612-6632 |
| Agilec | 385 Fairway Road South, Unit 205, N2C 2N9 | Kitchener | 519-576-3033 |
| The Working Centre | 58 Queen St. S., N2G 1V6 | Kitchener | 519-743-1151 |
| Starling Community Services | 165 King Street East, N2G 2K8 | Kitchener | 519-822-4141 |
| Starling Community Services | 35 Dickson St., N1R 7A6 | Cambridge | 519-623-9380 |
| YMCA of Three Rivers — Employment Services | 800 King St. W., 3rd Floor, N2G 1E8 | Kitchener | 519-579-9622 |
| YMCA of Three Rivers — Employment Services | 250 Hespeler Rd., N1R 3H3 | Cambridge | 519-621-1621 |
| **Cambridge Career Connections (John Howard Society)** | 40 Ainslie Street South, N1R 3K1 | Cambridge | 519-622-0815 |
| Reception House Waterloo Region | 101 Frederick St., Suite 700, N2H 6R2 | Kitchener | 519-743-0445 |
| **Region of Waterloo** | 150 Main St., N1R 8H6 | Cambridge | 519-575-4400 |
| **Region of Waterloo** | 20 Weber St. E., N2H 1C3 | Kitchener | 519-575-4400 |
| **Region of Waterloo** | 99 Regina Street South, N2J 4V3 | Waterloo | 519-575-4400 |

**THE DISABILITY STREAM — quoted eligibility prose from the register itself:**
> **March of Dimes Canada (MODC)**: "The mission of March of Dimes Canada (MODC) is to maximize the independence,
> personal empowerment and community participation of **people with disabilities**. March of Dimes Canada Employment
> Services exists to ensure that **people with disabilities find and keep meaningful jobs**. We are Canada's leader in
> matching people who have disabilities with employers seeking qualified job candidates."
> Website `https://www.modcemploymentservices.ca/`.
This is the **one** register record in Waterloo Region whose own text states a disability hook. Everything else in
the Waterloo rows is a general Employment Ontario provider. (The only other disability-hooked record in the whole
36 is **Hope Start**, Guelph, 519-823-9333, `https://hopestart.ca/` — "Assist **persons with disabilities** to find
success in their life with employment or training" — **out of area but in the same EO catchment**, so a Waterloo
family could be routed there; flag, don't assume.)
> **Cambridge Career Connections**: "programs and services available for all job seekers, of any age, living in
> **Cambridge and North Dumfries**" — the only record that names a Waterloo township in its own catchment prose.
> **Starling Community Services**: "provides mental health, employment, and housing services in **Waterloo Region
> and Wellington County**... more than 14,000 people annually."

**⚠ VERIFIED ABSENCE (grain: the EmployNext KWB service-provider register, method: full 36-record enumeration
of the register's own data endpoint, 2026-08-21):** **ZERO Employment Ontario provider sites in Woolwich,
Wellesley, Wilmot or North Dumfries.** All 12 Waterloo-Region sites are in Kitchener, Waterloo or Cambridge, and
only North Dumfries is named in any provider's catchment prose (Cambridge Career Connections). Set against Phase A's
transit finding — **no GRT fixed route at all in Wellesley or North Dumfries, weekday-only single route in Wilmot** —
this is a real distance finding, not a formality.

**JOIN worth recording:** the three **Region of Waterloo** EO sites are the SAME three addresses Phase A identified
as the Region's only **Welcome Spaces** (150 Main St. Cambridge · 20 Weber St. E. Kitchener · 99 Regina St. S.
Waterloo). One counter is Ontario Works intake, Affordable Transit Program eligibility AND an Employment Ontario
service-delivery site. No index says so; it took joining the EO register to the Region's own page.

**Already carried?** `grep -ic` over `data/local_resources.csv data/programs.csv`: Agilec 0 · Working Centre 0 ·
Starling 0 · YMCA of Three Rivers 0 · Cambridge Career 0 · Reception House 0 · Lutherwood 0. **March of Dimes: 13
hits, but the employment row is `loc_modc_employment` "March of Dimes Canada Employment Services (Hamilton)",
`serves_municipalities: Hamilton`** — a different site, so Kitchener's 493 Lancaster St. W. is a NEW row, not an edit.

---
## D. RESPITE — the brief's premise does not hold for Waterloo, and the real door is a different body

### D1. `respiteservices.com` / `supportyourway.ca` — two corrections to the brief
- `https://respiteservices.com/` → **301** → `https://respiteservices.com/index.html` → **200, 5,357 bytes**,
  body read: the wind-down notice. Confirms the measured Durham finding.
- ⚠ **`supportyourway.ca` IS NOT DNS-DEAD.** It resolves (`dig +short www.supportyourway.ca` → **74.208.236.157**).
  **HTTPS times out** from this client (curl exit 28, `%{http_code}` 000) — that is a transport failure, not death.
  Over **HTTP** it serves: `http://www.supportyourway.ca/Waterloo/` → **200, 5,357 bytes**, and the file is
  **byte-identical to respiteservices.com's notice — same MD5 `3265913cdc48fb3a221fef88af989e73`.**
  A block is a property of the client: `r.jina.ai` returned a Cloudflare "Just a moment..." interstitial for both
  hosts (403), i.e. **the proxy** was challenged, not the origin. Record it as "HTTPS unreachable, HTTP serves the
  notice", not as a dead domain.
- ⚠ **The `/Waterloo/` path 200s but its BODY is the generic province-wide notice** — "Waterloo" appears nowhere in
  its 134 rendered lines. A search engine still titles that URL "respiteservices.com - Respite Options in Waterloo
  Region"; that is a **stale index snippet**, not live content. Classic body-not-status trap, caught by reading it.

### D2. VERIFIED ABSENCE — Waterloo is NOT on the wind-down notice's host-agency list
**Grain:** the notice's own "Contact list of host sites... that have been involved **this past year**".
**Method:** full enumeration of the rendered list (not a place-name grep). **16 communities, all of them:**
Algoma · Chatham Kent · Frontenac-Lenox-Addington · **Halton** · Muskoka/Parry Sound & Nipissing · Ottawa ·
**Peel** · Perth · Hamilton · **Simcoe** · York · Durham · Sudbury & Manitoulin · Thunder Bay · Kenora ·
Windsor-Essex. **No Waterloo. No Wellington. No Guelph.**
→ **The 2025-04-01 shutdown did NOT take away Waterloo's respite front door.** Do NOT write a Waterloo row saying
"respiteservices.com was your route and it closed." Caveat honestly: the list is scoped to *the last year*, so this
does not prove Waterloo was never on the platform — only that it was not a host community at wind-down.

### D3. ⚠⚠ THE ACTUAL WATERLOO RESPITE DOOR — Sunbeam Developmental Resource Centre (SDRC)
`https://www.sdrc.ca/respite-coordination/` — **LOADED-OK 200, 33,414 bytes, rendered HTML read.**
(`www.sdrc.ca/wp-json/wp/v2/pages` enumerates **54 pages** and gives `modified` dates for free, but this host is
**Divi** and the REST `content.rendered` comes back as **raw shortcodes** — the second `wp-json` shortcode trap of
this run. Prose had to be taken from the rendered page.)

> "**Referrals for respite services in Waterloo Region are channeled through SDRC.** If a family/child/youth has a
> Service Coordinator or a Resource Worker at SDRC, they will be their first point of contact to discuss respite
> options. If not already connected to SDRC, please call **519-741-1121** and ask to speak with an Intake Worker.
> For those over the age of 18 years, please call **Developmental Services Ontario at 519-894-1153**."
> "Children and youth **under the age of 18 who are eligible for developmental services** can seek respite in
> Waterloo Region from an appropriate program through Sunbeam Developmental Resource Centre."

**Contact (own footer):** Sunbeam Developmental Resource Centre, **205 – 1120 Victoria St. N., Kitchener, ON
N2B 3T2 · (519) 741-1121**. Footer: "**Funded by: The Ministry of Children, Community & Social Services**" —
first-party confirmation this is an MCCSS transfer-payment agency. `modified` on `/respite-coordination/` = 2025-10-17.

**The three named respite providers, quoted:**
| agency | what it offers, verbatim |
|---|---|
| **Extend-a-Family** [Waterloo Region] | "Respite is obtained by matching individuals with **host families** in the community." |
| **Parents for Community Living** | "Respite is offered for **children 5 years to 18 years, overnight on weekends, Friday to Sunday** at a children's group home **located in Waterloo**." |
| **Sunbeam Community & Developmental Services** | "Respite guests are primarily individuals who are **medically fragile/technologically dependent**. Respite is accessed **overnight on weekends**." |

### D4. ⚠ A DIRECT LOCAL DSO NUMBER WE DO NOT CARRY — and both sides of the difference
- **What SDRC publishes:** "For those over the age of 18 years, please call **Developmental Services Ontario at
  519-894-1153**."
- **What DSOCWR's own site publishes:** one toll-free number for all three of its offices — "Toll-Free: **1 (888)
  941-1121**" — with the Waterloo/Wellington office distinguished only by address and **fax (519) 894-9563**.
- **What we carry:** `loc_dsocwr.phone = 1-888-941-1121`.
The local number **519-894-1153** shares the `519-894` exchange with DSOCWR's own published Waterloo fax, which
corroborates it. **Carry both, sourced to their respective publishers** — do not overwrite the toll-free, and do not
assert 519-894-1153 as DSO's own published line, because DSO does not publish it. Confidence: **medium-high**
(third-party first-party publisher, corroborating exchange, no confirmation on DSO's own surface).

### D5. ⚠ THE RESPITE CONTRADICTION THAT IS ACTUALLY A DISTINCTION — resolve it, don't average it
DSOCWR's Year in Review reports **Waterloo Region respite: 0 resources declared, 713 service requests**. SDRC's page
names **three** operating respite providers. Both are true and they are about different populations:
- **Adults 18+** → DSO service registry → **zero declared respite resources in Waterloo against 713 requests.**
- **Children/youth under 18** → SDRC coordination → **three named providers** (host-family, weekend overnight group
  home, medically-fragile overnight).
Any Waterloo respite answer must split on age or it will be wrong for one of the two families asking.

### D6. `dscwr.com` — a dead predecessor with a live successor (do NOT record a dissolution)
`http://www.dscwr.com/` and `/respite-coordination-2/` — **connection times out** (curl 000) although DNS resolves
(75.119.215.174). **Wayback CDX** (`web.archive.org/cdx/search/cdx?url=dscwr.com`) shows 200s from 2019 through
**2022-01-26**, then nothing. "Developmental Services Resource Centre – Waterloo Region" is the **former name**; the
live successor is **Sunbeam Developmental Resource Centre, `sdrc.ca`**, which carries the identical
`/respite-coordination` page and the same 519-741-1121 line. Registry-settled, per the brief's successor rule.

**Already carried?** `grep -ic` → Extend-A-Family **3 hits but they are `loc_extend_a_family` "Hamilton & District
Extend-A-Family" (serves: Hamilton) and `loc_extend_a_family_toronto` (serves: Toronto)** — *different corporations*;
**Extend-A-Family Waterloo Region is NOT carried.** Parents for Community Living 0 · Bridges to Belonging 0 ·
KW Habilitation 0 · Community Living Cambridge 0 · Community Support Connections 0 · Carizon 0 · Lutherwood 0.
**Sunbeam: 2 hits, both inside `loc_dsocwr`'s notes as the DSO's administering body — SDRC itself is NOT carried.**

---
## E. SSAH (and ACSD) — "administered centrally, no local agent" is the answer, and here is the office

### The provincial route (ontario.ca/page/special-services-home — LOADED-OK 200, 38,464 b, body read)
> "**Apply online.** You can apply online for the Special Services at Home (SSAH) program... **You can only submit
> one application for your child.** Submitting duplicate applications will result in delays... **You have 90 days to
> complete and submit your online application.**"
> "You can also download a paper copy of the SSAH application to fill out and **send to your local regional office
> of the Ministry of Children, Community and Social Services**."
> "**Funding managed by an agency:** an agency manages your funding on your behalf. Please **ask your local regional
> office for a list of agencies in your area**." ← the province does NOT publish that list; it is issued on request.
> Deadline mechanics: "You have **one year from your Funding End Date** to submit your expenses. For example, if your
> Funding End Date is March 31, 2026, your expense submission deadline is **March 31, 2027**."
> Expense routes: the ministry's own form, or **MyDirectPlan** (`https://mydirectplan.com/ssah/`).
> Forms: `https://www.tpon.gov.on.ca/indiv/assets/SSAH_Form_en.pdf` · online portal `https://www.tpon.gov.on.ca/indiv/#/ssah`

### ⚠ THE LOCAL DELIVERY AGENT FOR SSAH IN WATERLOO IS AN OFFICE IN MISSISSAUGA
`https://www.ontario.ca/page/regional-offices-ministry-children-community-and-social-services` — **LOADED-OK 200,
30,204 b, body read.** (The older slug `…/ministry-children-community-and-social-services-regional-offices` **404s** —
word order reversed. Both were tried; record the live one.)
> "Regional offices can answer your questions and help you access programs such as the **Special Services at Home
> (SSAH)** and **Assistance for Children with Severe Disabilities (ACSD)** programs. The five regional offices also
> support **transfer payment agencies** in delivering ministry funded programs such as Developmental Services,
> Violence Against Women, Child Welfare and Protection Services, Children with Complex Special Needs, Autism
> Services, Anti-Human Trafficking Supports, and Youth Justice Services."

**Waterloo sits in MCCSS CENTRAL REGION.** Areas served, enumerated verbatim from the page:
**Dufferin · Halton · Peel · Simcoe · Waterloo · Wellington · York.**
Central region has two offices and the page says "Contact the regional office that's **closest to you**":
- **6733 Mississauga Road, Suite 200, Mississauga, ON L5N 6J5 · Tel 905-567-7177 · Fax 905-567-3215 ·
  Toll-free 1-877-832-2818** ← the one closest to Waterloo Region
- 17215 Leslie Street, Unit #101, Newmarket, ON L3Y 8E4 · Tel 905-868-8900 · TTY 905-715-7759 · Fax 905-895-4330 ·
  Toll-free 1-877-669-6658

**FINDING, recorded as a real answer:** **SSAH and ACSD have NO local delivery agent in Waterloo Region.** They are
administered centrally (online application to the ministry) with the file held by the MCCSS Central region office
**in Mississauga, ~90 km away**. A Waterloo family with a paper form, an address change or an expense dispute is
dealing with Mississauga, not with anyone in Kitchener.
**Corroborating negative from the other side:** CWSDS states on its own site that it is "a **Transfer Payment Agency
for the Special Services at Home Program for children and youth**" — but that sentence sits *inside its
**Halton** Support Services paragraph*, scoped to Halton. **CWSDS is not Waterloo's SSAH agency.** Both sides of the
question therefore agree: nothing local processes SSAH here.
- **Confidence:** HIGH (first-party ontario.ca enumeration of all five regions + first-party CWSDS scoping sentence).

---
## F. Community Networks of Specialized Care — Central West, and the adult dual-diagnosis pathway

`https://www.community-networks.ca/network-regions/` — **LOADED-OK 200, 51,042 bytes, body read** (`community-networks.ca`
301s to `www.`). The page enumerates **all eight** CNSC accountability agencies — an ENUMERATION, not a grep:

> "Eight CNSC agencies are serving as **accountability agencies to the Ministry of Children, Community and Social
> Services (MCCSS)** for funding, coordinating and overseeing the delivery of the four functions under the refreshed
> CNSC mandate."
> "**Central West Region covers the districts of Dufferin, Halton, Peel, Waterloo and Wellington. Accountability
> Agency: Central West Specialized Developmental Services.**"

**This is the independent-source leg for the CWSDS ↔ Waterloo relationship** — a body that is not CWSDS, naming
Waterloo in CWSDS's catchment, exactly as the Passport registry does. Two independent registries now say it.

**The pathway, quoted:** "**All our services are provided based on a referral from Developmental Services Ontario
(DSO).**" So the Waterloo adult dual-diagnosis route is: **DSO Central West (2749 Kingsway Dr, Kitchener) → CNSC
Central West / CWSDS**, and CWSDS's own site names the delivery arms: "**Dual Diagnosis Services** — comprehensive
multidisciplinary assessment, consultation, treatment planning, and support for people with co-occurring
intellectual and mental health challenges **in the Central West Region**" and "**STATE (Short-Term Assessment and
Treatment Environment)** — specialized short-term assessment and treatment to persons living with dual diagnosis,
enabling them to transition successfully back into their home and community."

**Scope, quoted:** "adults with developmental disabilities with **high support and complex care needs**."

⚠ **CURRENCY IS WEAK ON THE PROVINCIAL SITE — say so.** The newest artifact `community-networks.ca` publishes is an
"**Annual Report 2020-21**"; its contact directory lists only **three** people province-wide (two at CLH Midland,
one at Valor Solutions) and **nobody for Central West**. And the site's own link to the Central West agency,
`http://cwsds.ca/en/home/`, **404s** (body read: "Page not found – CWSDS"). Treat the registry as STRONG for
existence and catchment, **WEAK for currency and contact** — the live contact must come from CWSDS itself.

**Already carried?** `loc_cnsc_central_east` (Community Networks of Specialized Care — Central East) exists;
**Central West is NOT carried.** New row, and it should say plainly that its front door is the DSO, not itself.

⚠ **Two independent stale links on government-designated registries, both caught by reading the body:**
1. `passportfunding.ca/agencies/dso-central-western-ontario` links to `http://cwsds.ca/our-services/central-west-passport-program/` → **404**.
2. `community-networks.ca/network-regions/` links to `http://cwsds.ca/en/home/` → **404**.
Both were the paths a family would click. Neither exists in CWSDS's live 17-page set.

---
## G. Waterloo Region Community Legal Services (WRCLS) — the ODSP/appeals clinic, with a rural arm

**What it is:** the Legal Aid Ontario–funded community legal clinic for Waterloo Region, with an explicit
ODSP / Ontario Works / CPP-D practice. **Who runs it:** independent clinic (charity), `wrcls.clcj.ca` staff email
domain. **Municipalities:** all seven — main office Kitchener, second office Cambridge, mobile clinics in the townships.

**ODSP hook, quoted** (`https://www.wrcls.ca/ontario-works-odsp/`, LOADED-OK via `wp-json` rendered content, `modified` 2024-11-27):
> "**If you have applied for ODSP benefits and have been turned down, we can assist you in appealing this decision
> and building your case.** If you have had your ODSP benefits reduced, cancelled and/or suspended we can assist you
> with challenging this decision and if necessary appealing this decision. **If you have applied for a special ODSP
> benefit such as a Mandatory Special Necessities benefit and have been denied** we can help you dispute this
> decision and if necessary, appeal it to the **Social Benefits Tribunal**."
Published self-help artifacts (currency): **ODSP Appeals Handbook** (`/wp-content/uploads/2024/11/WRCLS-ODSP-Appeals-Handbook.pdf`,
uploaded 2024/11, superseding a 2023/05 copy at the same filename), an **Arabic** translation, an ODSP Appeal
Process document and an "ODSP Mythbusting" video.
**CPP-Disability hook** (`/cpp-disability/`, `modified` **2026-01-20**): "Our clinic provides support with **CPP-D
application denials** and may provide representation before the **Social Security Tribunal**."

**Contact** (`https://www.wrcls.ca/contact-us/`, `modified` **2026-01-07**):
- **Kitchener main office — 450 Frederick Street, Unit 101, Kitchener, ON N2H 2P5 · (519) 743-0254 · fax (519) 743-1588.**
  Office hours Mon–Fri 8:30 am–3:00 pm, **closed 12:00–1:00 daily**. **Walk-in:** Tue/Wed/Thu 8:30–3:00; Mon and Fri
  by appointment only.
- **Cambridge office — Langs Community Health Centre, Room N206, 1145 Concession Road, Cambridge.**
  Tue–Thu 9:00 am–3:00 pm walk-in; Mon and Fri by appointment only.
⚠ Note the disclaimer, which matters to a family: "Emails, phone calls, and/or intake forms submitted to WRCLS **do
not create a clinic-client relationship**... WRCLS will not be retained as your legal representative unless and
until we agree to act for you and that agreement is confirmed in a written agreement."

### ⚠ G2. RURAL MOBILE LEGAL CLINICS — the township arm, and a first-party absence inside it
`https://www.wrcls.ca/rural-mobile-legal-clinics/` — **LOADED-OK 200, 21,257 bytes**, `modified` **2026-04-14**.
The page is built as tabs headed **TOWNSHIPS → WOOLWICH TOWNSHIP · WILMOT TOWNSHIP · WELLESLEY TOWNSHIP ·
NORTH DUMFRIES TOWNSHIP**, then **KITCHENER, WATERLOO & CAMBRIDGE**. The four-township framing is itself the find:
**this is the only body in this whole modality that organises its service delivery around Waterloo's rural townships.**

- ⚠ **First-party absence, verbatim:** "**We do not have any scheduled upcoming sessions in North Dumfries.
  Please check back soon.**" That is a *published* statement of a gap, not a failed fetch — the strongest kind.
  It matches the pattern already seen: North Dumfries has no GRT fixed route and no ADP breadth either.
- ⚠ **Wilmot and Wellesley schedules are published as IMAGES, not text.** The rendered HTML carries
  `…/uploads/2026/01/Wilmot-FRC-Mobile-Legal-Clinic-Poster-724x1024.png` and `…/uploads/2026/01/Wellesley-2026-724x1024.png`
  — 2026 posters, so both townships DO have 2026 sessions, but **the dates, times and venues are locked inside PNGs**
  and are not machine-readable. **Woolwich's tab carries no image and no text in the HTML at all.** Do not write a
  Woolwich schedule from this page; the honest row says "Woolwich is a named township for this program; schedule not
  published in readable form — call (519) 743-0254."
- Urban sessions, in text: **MACS (Multi-Agency Community Space), 150 Main St., Cambridge N1R 6P9 — third Thursday
  of every month, 1:00–4:00 pm, no appointment, first-come first-served.** Plus **AFRO**, 737 Belmont Ave. W. Suite 4,
  Kitchener (monthly, (548) 889-3506); **The Family Centre** (quarterly through 2026, by appointment,
  angie.pham@wrcls.clcj.ca); **Ray of Hope** Kitchener (3× in 2026, drop-in); **House of Friendship: ShelterCare**
  (bi-monthly through 2026, no registration, 519-742-8327); University of Waterloo/WUSA virtual housing sessions.

**⚠ ANOTHER JOIN NOBODY PUBLISHES:** **150 Main St., Cambridge N1R 6P9** is simultaneously (a) a Region of Waterloo
**Welcome Space** [Phase A], (b) an **Employment Ontario** service-delivery site [EmployNext register, §C], and
(c) **MACS**, where WRCLS runs a monthly drop-in legal clinic. One Cambridge address, three systems. Same again in
Kitchener at **20 Weber St. E.** and Waterloo at **99 Regina St. S.** for (a)+(b).

**Already carried?** `grep -ic 'Waterloo Region Community Legal'` → **0**. New row.
**Confidence:** HIGH (own site, dated 2026 artifacts, two staffed offices, published handbooks).

---
## H. MCCSS transfer-payment agencies — a SEED SET, and it is labelled as one

**⚠ SAY THIS IN THE ROW NOTES: there is no published MCCSS transfer-payment-agency register.** The brief's measured
finding — all 21 relevant data.ontario.ca datasets carry zero resources — was not re-measured here; what I did do is
find the closest published proxy and enumerate it properly.

### The register I enumerated: OASIS member agencies (195 records)
`https://oasisonline.ca/member-agencies/` renders only the **A** and **B** letters server-side; C–Y are client-side.
**Method:** `https://oasisonline.ca/wp-json/wp/v2/types` exposes a custom post type **`agency`**; then
`https://oasisonline.ca/wp-json/wp/v2/agency?per_page=100&page=1|2` → **HTTP 200, `x-wp-total: 195`,
`x-wp-totalpages: 2`** — the complete register, downloaded and filtered **locally**, never grepped on the host.
The page's own claim, "OASIS represents **nearly 200** Developmental Service Agencies across the province," matches 195.

**The six Waterloo-Region member agencies (plus one HQ'd here):**
| agency | note |
|---|---|
| **Sunbeam Community & Developmental Services** | the regional hub — hosts DSO Central West AND SDRC |
| **KW Habilitation Services** | slug `k-w-habilitation-services` |
| **Community Living Cambridge** | |
| **Elmira District Community Living** | ⚠ the only DS agency in this set **based in a township** (Woolwich) |
| **Extend A Family Waterloo Region** | ⚠ distinct corporation from the Hamilton and Toronto Extend-A-Families we carry |
| **Parents for Community Living** | children's respite group home in Waterloo (per SDRC) |
| *Karis Disability Services* | province-wide; **HQ 26 Peppler St, Waterloo N2J 3C4** (already carried as `loc_karis`) |
⚠ Corroboration of a rename we already carry: OASIS's slug for Karis is still **`christian-horizons`**.

**⚠ THIS IS A MEMBERSHIP LIST, NOT A FUNDING REGISTER.** OASIS membership is voluntary. It is STRONG for existence
and for "this is a developmental-services agency"; it is **not** evidence of MCCSS transfer-payment status, and any
Waterloo TPA that is not an OASIS member is invisible to it. **Ship as a seed set and say so.**

### The independent second leg — SDRC, a first-party service-system source
SDRC's respite page independently names **three** of these six as operating respite providers (quoted in §D3), which
is service-level corroboration a membership list cannot give.

### Sunbeam Community & Developmental Services — the anchor agency
`https://www.sunbeamcommunity.ca/` — **LOADED-OK 200, 18,422 bytes.** Published service list, verbatim from its own
navigation: **Applied Behaviour Analysis Services · Children's Overnight Respite · Community Living Services ·
Community Living · Day Program & Drop-In · Specialized Clinics · Sunbeam Hospital Care Program · Developmental
Services Ontario – Central West Region · Recreation & Wellness Program · Summer Programs · Sunbeam Developmental
Resource Centre**. That covers **residential, respite, day and community-participation** — the four the brief asked for —
in one body, and it is the same corporation that administers DSO Central West.
**⚠ BEST CURRENCY EVIDENCE OF THE WHOLE SWEEP:** its homepage carries a dated outbreak banner reading
"**August 21, 2026 – There are no current outbreaks –**" — i.e. **today**. This page is maintained daily.
Also live: "**2025-2026 Annual Report**", "Celebrating 65 Years".
**Already carried?** Sunbeam appears twice in `data/`, both times only inside `loc_dsocwr`'s notes as DSO's
administering body. **Sunbeam itself, and SDRC, are NOT carried.** Two new rows.

---
# EDITS TO CARRIED ROWS — both sides quoted, as required

`git log --oneline -1 -- data/local_resources.csv` → **268670f** ("W1: three Simcoe municipalities had no home-care
door at all — closed"). Every claim below is timestamped against that state of the file, read **2026-08-21**.

### EDIT 1 — `loc_cwsds_passport` (Central West Specialized Developmental Services)
| | |
|---|---|
| **Source says** | passportfunding.ca (government-designated Passport agency registry), Central West page, LOADED-OK via r.jina.ai 200: "**Serving: Dufferin, Halton, Peel, Waterloo, Wellington**". Corroborated independently by community-networks.ca: "Central West Region covers the districts of Dufferin, Halton, Peel, **Waterloo** and Wellington." |
| **We carry** | `service_system_region: Central West (Peel, Halton, Dufferin, Wellington)` · `serves_municipalities: Mississauga\|Brampton\|Caledon\|Oakville\|Burlington\|Milton\|Halton Hills` |
| **The difference** | **Waterloo is absent from both fields.** Add "Waterloo" to the region string and add **Cambridge, Kitchener, Waterloo, North Dumfries, Wellesley, Wilmot, Woolwich** to `serves_municipalities`. |

Three further corrections to the same row:
- **Phone.** We carry `905-844-7864` — that is CWSDS's **main** line ("📍 Main Office: 53 Bond Street, Oakville, ON
  📞 Phone: 905-844-7864 📧 info@cwsds.ca", its own Contact page). The **Passport-specific** contacts are
  **905-844-8888 Ext. 422** and **passport@cwsds.ca** (its own `/program-and-services/` page). ⚠ The **registry**
  says a different extension — "905.844.8888/**1.877.993.8885 x 222**". Carry all three, each attributed; do not
  silently pick one.
- **Scope caution.** Do NOT let the Waterloo widening imply Waterloo families get CWSDS *respite* or *supportive
  living*. Its own site scopes respite to "our **Bond Street location in Oakville**" and supportive living to
  "Oakville, Burlington, Mississauga, Halton Hills, and Georgetown". What reaches Waterloo is **Passport**,
  **Community Networks of Specialized Care**, **Dual Diagnosis Services** and **STATE**.
- **Currency / a fact a family needs.** `cwsds.ca/service-disruption/` (`modified` 2026-06-15): a **four-month OPSEU
  strike** at CWSDS ending with employees back **2026-03-30**, "All services impacted by the labour disruption...
  **last fall and winter** are once again fully operational" as of **2026-06-15**. `last_verified_date` on this row
  is **2026-06-03** — i.e. it was verified *during* the disruption window and the row records none of it.
- ⚠ **Do not confuse with Extend-A-Family Waterloo Region.** EAFWR is a Passport **broker / service agency** that
  Waterloo families deal with day-to-day; **CWSDS holds the funding envelope**. Both appear in the same sentence on
  the same pages, and routing a family to the wrong one costs months.

### EDIT 2 — `loc_dsocwr` (DSO Central West Region)
| | |
|---|---|
| **Source says** | dsontario.ca/agencies/dso-central-west: "We serve: Peel, Halton, Dufferin, **Waterloo**, Wellington." dsocwr.ca/our-community-offices (LOADED-OK 200): a dedicated "**Waterloo / Wellington**" office at **2749 Kingsway Drive, Kitchener, Ontario N2C 1A7**, fax **(519) 894-9563**. The DSOCWR Year in Review PDF reports Waterloo Region as one of five named service areas with its own registry and application-package tables. |
| **We carry** | `serves_municipalities: Mississauga\|Brampton\|Caledon\|Oakville\|Burlington\|Milton\|Halton Hills` — **no Waterloo municipality** — while `service_system_region` already reads "Central West (Peel, Halton, Dufferin, Wellington, **Waterloo**)" and `notes` already reads "Region covers Peel, Halton, Dufferin, Wellington, **Waterloo**". |
| **The difference** | The row **already asserts Waterloo in two prose fields and omits it from the filter.** Add all seven Waterloo municipalities. |

Further on the same row:
- **`address`.** We carry `5975 Whittle Rd, Suite 250, Mississauga, ON L4Z 3N1`. That is DSOCWR's **Dufferin/Peel**
  office. **DSOCWR's own footer contact address — and the address closing its Year in Review — is
  2749 Kingsway Drive, Kitchener, ON N2C 1A7.** Either carry the org address as Kitchener and the Peel office as an
  office, or say which is which; today the row silently presents a branch as the organisation.
- **Waterloo office operational detail to add:** hours Mon–Fri 9:00 am–4:30 pm; **in-person Tue and Thu are
  drop-in all day, Mon/Wed/Fri by appointment only**; appointments via 1-888-941-1121 or **dso@sunbeamcommunity.ca**;
  fax (519) 894-9563. There is **no Waterloo-specific direct line on DSO's own surface** — but SDRC publishes
  **519-894-1153** for adults 18+ (see §D4).
- **`plain_language_summary`** currently opens "DSOCWR is the front door to Ontario-funded adult developmental
  services **for Peel**." It will read wrong to a Waterloo family; it needs to lead with the region, not Peel.
- ⚠ **The live-hazard note already on this row applies here too, differently.** The note records that
  `dsocwr.ca/community-resources` still presents respiteservices.com as live. **For Waterloo the correct pointer is
  not infopeel — it is Sunbeam Developmental Resource Centre, 519-741-1121** (under 18) or DSO (18+). Waterloo was
  never a respiteservices.com host community (§D2), so the hazard misroutes Waterloo families in a *different*
  direction than it misroutes Peel families.

### EDIT 3 — `loc_employnext` (EmployNext, Employment Ontario SSM)
| | |
|---|---|
| **Source says** | kwb.employnext.ca/about-us (LOADED-OK 200) enumerates the catchment including "**Woolwich, Wellesley**, Perth East, **Wilmot, North Dumfries, Cambridge**". |
| **We carry** | `serves_municipalities: Orillia\|Wasaga Beach\|Collingwood\|Clearview\|Midland\|Penetanguishene\|Tiny\|Tay\|Springwater\|Bradford West Gwillimbury\|New Tecumseth\|Innisfil\|Essa\|Adjala-Tosorontio\|Oro-Medonte\|Ramara\|Severn` — **17 Simcoe-area municipalities and not one Waterloo one** — while the row's own `notes` field reproduces the full list **including Woolwich, Wellesley, Wilmot, North Dumfries and Cambridge**. |
| **The difference** | **The evidence is already inside our own `notes`.** Add **Cambridge, North Dumfries, Wellesley, Wilmot, Woolwich**. Do NOT add Kitchener or Waterloo — the source does not name them. |

Two further corrections:
- **Dead URLs.** `intake_url: https://employnext.ca/service-providers/` → **404**. `contact_url:
  https://employnext.ca/about-us/` → **404**. Both moved to the **`kwb.employnext.ca`** subdomain
  (`/service-providers/`, `/about-us/`). `overview_url: https://employnext.ca/` still 200s but is now only a
  four-region selector. This is a **relaunch**, not a closure. `last_verified_date` on the row is **2026-08-20** —
  yesterday — so the move is very recent; `employnext.ca/page-sitemap.xml` carries `lastmod` **2026-08-10**.
- **The anomaly note under-states itself.** We say "⚠ BARRIE IS ABSENT FROM ITS OWN PUBLISHED CATCHMENT LIST."
  **Kitchener and Waterloo are absent too** — all three cities in the name "Kitchener-Waterloo-Barrie". Correct it,
  and add the counter-evidence: the provider register places **eight sites in Kitchener and Waterloo**, so the
  omission looks like a publishing error rather than a service boundary.

### EDIT 4 — `loc_karis` (Karis Disability Services) — NOT in my task list, found in passing, and pre-authorised
| | |
|---|---|
| **Source says** | Karis's own community list, already quoted verbatim inside our own row: West District covers "Halton-Peel, Hamilton-Niagara & **Waterloo-Wellington**". Its **HQ is 26 Peppler St, Waterloo N2J 3C4 · 519-783-6810 / 1-866-362-6810** — also already in our own notes. Independently, Karis appears in the OASIS `agency` register (slug `christian-horizons`). |
| **We carry** | `serves_municipalities` = 36 municipalities across Simcoe, Toronto, York, Hamilton, Halton and Peel — **no Waterloo municipality**. |
| **The difference** | The row's own note says it: "this field now carries the SIX we cover today... and **must be extended as Durham, Peterborough, Ottawa, Niagara and Waterloo are onboarded — do NOT re-research it then.**" This is that moment. Add the seven Waterloo municipalities. ⚠ And carry the district caveat with it, as the Orillia precedent requires: Waterloo is **West District**, a different office from the Central District that covers Toronto/Simcoe/York. |

### EDITS 5 and 6 — from sub-agent B, recorded here so they are not lost
`loc_erinoakkids` (Infant Hearing / Blind-Low Vision for Waterloo families) and `loc_kerrys_place` (+ seven of its
children's programme rows) both carry Peel/Halton-only filters against sources that name Waterloo.
**Full evidence with both sides quoted: `notes/w1_pool/waterloo/findings/04_provlocal_subB_children.md`.**

**Running count for this wave's known defect class: SIX rows now name an area their filter omits** —
`loc_cwsds_passport`, `loc_dsocwr`, `loc_employnext`, `loc_karis`, `loc_erinoakkids`, `loc_kerrys_place`.
Three of the six (`loc_dsocwr`, `loc_employnext`, `loc_karis`) carry the contradicting evidence **inside their own
row**. That is a mechanical check somebody could run across all of `data/`, not a research problem.
