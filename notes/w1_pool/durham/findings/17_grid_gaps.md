# Durham — W1 grid gaps: `home_accessibility_repair`, `homemaking_support`, and D052

Run 2026-08-26. Verifier format, six-test bar (`00_verifier_brief.md`), DURHAM northern rule
(`w1_structural_addenda.md § DURHAM`).

**Headline, three lines:**
1. `home_accessibility_repair` — **VERIFIED ABSENCE at the Region grain, re-established on the
   CURRENT year's documents** (2026 budget), plus a **new municipal-grain absence** across all
   eight lower tiers. The near-miss the pool could have shipped wrong — Whitby's Accessibility
   Improvement Grant — is **not for homes**: it funds non-profits and small businesses.
   The instrument a Durham family actually uses is the **provincial HVMP**, which is carried
   (`prog_hvmp`), is **OPEN today**, and carries a seasonal gate we do not carry.
2. `homemaking_support` — **NOT absent. Two candidates, one of them statutory and funded in the
   2026 budget**: the Region's **Homemakers Services** (Homemakers and Nurses' Act, "low-income
   persons in need", "ill/disabled") and **Community Care Durham's In-Home Respite**, which has
   fully-subsidised hours. The Region programme has **no public page anywhere on durham.ca**.
3. **D052 Durham Community Legal Clinic → SHIP-WITH-CORRECTION.** Real, corroborated three ways,
   and the pool row omits the two facts that matter most: **ODSP is an automatic financial
   qualifier and ODSP is a named practice area**, and there is a **toll-free line** — the only
   affordable route for a Brock or Beaverton caller.

**Northern test:** one region-wide claim **FAILED** — see §4. It is not on any of the three items
above; it is Community Care Durham's own "our offices are located… in Brock".

---

## 1. `home_accessibility_repair` — VERIFIED ABSENCE (regional + municipal), with the live
##    provincial instrument named

### 1a. Region of Durham — VERDICT: **ABSENCE**, grain = Service Manager (all eight municipalities)

`03_cmsm.md` recorded this absence at **medium-high** and named exactly what would refute it:
*"a council report authorising a homeowner repair stream, or an intake that only opens
seasonally"*, and flagged that it had **no first-party sentence**. Both gaps are now closed, and
the Niagara trap (an index record fresher than the programme's real status) is answered by dating
the evidence to the **current budget year**.

**What I loaded, and what it returned:**

| # | Method | Result |
|---|---|---|
| 1 | `https://www.durham.ca/sitemap.xml` re-enumerated — **2,420 `<loc>` entries**, grepped `homemak\|renovat\|repair\|accessib\|modif\|handy\|home-support\|adult-day` | Zero homeowner-repair or accessibility-modification page. Only accessibility *policy/AAC/news* pages, `accessible-modified-housing` (RGI units, a different cell), and the LTC/ADP tree. |
| 2 | **eSCRIBE full-text corpus** (`POST /GetSearchData.asmx/GetSearchMeetingData` at `pub-durhamregion.escribemeetings.com`, corpus ~2019→Aug 2026), term `renovates` | **5 documents, total.** Read the two most recent in full: COW **13 May 2026** (DocumentId 10184, 7,998,590 b, 153 pp) and F&A **13 May 2025** (6976, 4,614,596 b, 126 pp). Every hit is the Region renovating **its own buildings** — AAC terms of reference *"buildings… that the Region purchases, constructs, significantly renovates, leases or funds"*, Durham Standard, Orono Arena. **Not one homeowner grant.** |
| 3 | Same endpoint, term `forgivable` | 7 documents; none a homeowner stream. |
| 4 | ⭐ **The 2026 budget's own programme enumeration.** DocumentId **8666**, *Agenda Package — Special Meeting of Committee of the Whole, 11 December 2025*, 53,869,471 b, **1,247 pp**, `pypdf`-extracted. Pages 248–250, *"Major Programs and Services"* for **Housing Services** and **Social Assistance** | The Region lists **every** housing instrument it funds. The only line containing "Repairs" is: *"**Community Housing Repairs** — Flow both Regional and Canada-Ontario Community Housing Initiative (COCHI) funds to **partner housing providers** to address urgent capital repairs to help sustain the community housing stock…"* — **provider capital, not homeowner grant.** The rest: Affordable Housing Development and Renewal · Community Housing Administration · Regional Transitional Housing · Housing Durham Property Management · Community Housing Provider Payments · Durham Region Rent Supplements · Provincial Rent Supplements. **No Ontario Renovates. No homeowner repair. No accessibility-modification grant.** |
| 5 | ⭐ **The Region's own dated resource guide.** *Guide to Community Resources for Seniors and Older Adults*, **2025 Edition, "Published December 2025"**, file `…-jan-26-26.pdf`, 3,928,932 b, 44 pp, linked from `durham.ca/living-here/age-friendly-durham/` | The **Housing** section (pp. 21–25) lists even marginal supports — VHA *Safer Spaces: Hoarding Support*, VHA *Restored Homes: Extreme Cleaning*, North House, Ontario Health atHome — and on repair says only: *"**Snow Clearing Services** — Contact your local municipality for information about snow clearing services for seniors and persons with disabilities."* **A guide that lists extreme cleaning would list a repair grant if one existed.** Zero hits for `homemak\|home help\|home maint\|housekeep\|repair\|renovat\|ramp\|modificat\|handy` in the whole 44 pages. |

**Grain:** Region of Durham as Service Manager for Ajax, Brock, Clarington, Oshawa, Pickering,
Scugog, Uxbridge and Whitby. That is the correct grain — every Ontario-Renovates-class row we
carry sits at Service Manager (`prog_hamilton_ontario_renovates_pwd`, `prog_peel_renovates`,
`prog_simcoe_ontario_renovates`, `prog_york_home_repair_program`).

**Dated fact, phrased to survive its date:** the *Proposed 2026 Business Plan and Budget*, tabled
11 December 2025 and covering the 2026 programme year, **contains no homeowner repair or
accessibility-modification programme** in its Housing Services or Social Services enumerations.
This is a statement about the 2026 budget year, not about a moment.

**What would still refute it:** a mid-2026 council report creating one (the eSCRIBE corpus is
current to **31 July 2026**, DocumentId 10845, and shows none), or an unpublished internal stream.
**I did not phone the Region** — this remains an enumeration absence, not a spoken denial.
→ `notes/phone_ledger.md`: *"Region of Durham 905-668-7711 / 1-800-372-1102 — confirm no homeowner
accessibility-modification or repair grant exists under any name."*

### 1b. All eight lower-tier municipalities — VERDICT: **ABSENCE**, own-site leg

Enumerated the **complete page set of all eight municipal sites from their own sitemaps**, not a
search: `ajax.ca` (page + A–Z services sitemaps, 215 URLs), `townshipofbrock.ca` (291),
`clarington.net` (760), `oshawa.ca` (758), `pickering.ca` (687), `scugog.ca` (681),
`uxbridge.ca` (`/sitemap-xml/pages`, 179), `whitby.ca` (850) — **4,435 distinct URLs**, grepped
`renovat|repair|grant|accessib|modif|handyman|home-help|homemak|housekeep|rebate|forgivab|retrofit`.

**Not one municipal home-repair or home-accessibility-modification grant exists.** What the grep
surfaced instead, and why each fails:

- ⚠ **CORRECTION — Whitby "Accessibility Improvement Grant" (policy A-020) is NOT a home grant.**
  This is the pool's `D004`, carried at `SHIP-THIN`, and it is the row most likely to be read as
  filling this cell. **Both sides quoted.** The pool row says only *"Whitby Accessibility
  Improvement Grant (policy A-020)"* with no beneficiary class. The Town's own policy register
  says, verbatim: *"The program will provide matching dollars to assist with the costs of making
  accessibility improvements to applicant's **facilities, programs and services**… Accessibility
  Improvement Grant funds are allocated… to Whitby **non-profit groups, not-for-profit
  organizations, and small businesses**."*
  (`whitby.ca/media-manager/media-pages/policies/accessibility/a-020-accessibility-improvement-grant-policy/`,
  200; procedure page A-020-001 also 200 and consistent.) **A homeowner cannot apply.** D004
  should ship with that beneficiary class stated, and must not be indexed under
  `home_accessibility_repair`.
- **Whitby `…/tax-rebate-and-relief-programs/low-income-homeowner-with-disabilities/`** — a
  property-tax deferral/relief instrument. Real and in-population, but a **different cell**
  (tax relief), not repair funding.
- **Brock news, "free weather-ready home assessment and rain barrels plus low-interest home
  energy retrofit loan now available"** — this is **Durham Greener Homes**: energy retrofit,
  no disability hook, not accessibility.
- Clarington's Community Improvement Grants / heritage incentive, Scugog's heritage-conservation
  and business grants, Oshawa/Pickering community grants — organisational or heritage streams.
- Oshawa **StopGap ramp pilot** (pool `D026`) is a **commercial-storefront** ramp programme run
  out of `…/accessibility/stopgap-ramp-pilot-project/`, not a private-residence programme.

**Grain:** each of the eight lower-tier municipalities, at whole-site page-inventory grain.
**Method named:** own-site sitemap enumeration per provider, per the brief's "own-site leg over
the named-and-checked list". No site-search was trusted — `durham.ca`'s front-door search returns
an **empty results container for every query including control terms**, both by URL parameter and
by typing into the box in a real browser; it is broken, not empty of matches. (Host note
reconfirmed: `durham.ca` 404s are ~55,159 bytes with a full body.)

### 1c. ⭐ The service that is NOT absent — and its dated gate

Per the brief's rule that *"a universal service is not an absence"*: the instrument a Durham
family with a mobility disability actually uses for ramps, stairlifts and bathroom modification is
the **Home and Vehicle Modification Program (HVMP)** — already carried as **`prog_hvmp`**,
`last_verified_date 2026-05-27`. Because Niagara's equivalent turned out closed for the year
against a fresher index record, I re-checked it **first-party today**, in a browser
(`marchofdimes.ca` serves **212-byte 200s to curl** — a body is not a status, in both directions).

- **Status: OPEN.** `…/hvmp/Pages/modchvmp.aspx` and `…/hvmp/Pages/HVMP-How-to-Apply.aspx` both
  render live application instructions with **no closure or "reopens in 2027" notice** anywhere.
  Both of our typed child URLs (`eligibility_url`, `apply_url`) resolve to real, distinct pages.
- **Funder named, current:** *"Funded by the Ontario Government **Ministry for Seniors and
  Accessibility**"*; amounts unchanged (**$15,000 lifetime home / $15,000 per 10 years vehicle**).
- ⭐ **DATED FACT WE DO NOT CARRY, and it is the one that bites:** *"**Applications for outdoor
  lifts and ramps (with concrete work) are only accepted from April 1 to October 31.**"*
  Phrased to survive its date: **the outdoor-ramp window is OPEN now and closes 31 October 2026,
  reopening 1 April 2027.** Today is 2026-08-26 — a family that waits until November loses six
  months. This belongs on `prog_hvmp` as a funding-period rule.
- **Also not carried:** *"There is **no guarantee for funding** upon application… Funding will
  depend on the dollars available… Applications will be prioritized based on assessed needs"*;
  renters need **written landlord approval** for a stairlift, modular ramp, tub cut-out,
  automatic door opener or ceiling track lift; condo owners need a **condo-board letter** (s. 98,
  *Condominium Act*) and **board-imposed fees are not covered**; homeowners applying for a
  stairlift/ramp/VPL/tub cut-out/ceiling lift must supply a **Notice of Assessment for every
  homeowner on the property-tax bill**.
- **Contact, label read:** `hvmp@marchofdimes.ca`, **1-877-369-4867** (labelled *"If you have
  question about the Application forms, please call us… before you apply"* — an applicant help
  line, correctly), mailing address **595 Bradley Ave, Unit 202, London, ON N6E 3Z8**.
- **OT route stated first-party:** *"ask your family doctor or contact **Ontario Health at Home at
  310-2222** (no area code required) who can recommend publicly funded OT services"*, or
  `otontario.ca/find-an-ot/`.

**Net for the grid cell:** Durham has **no local or regional** home-accessibility/repair
instrument, and that is now evidenced at both tiers on current-year documents. The cell is
answered **provincially**, and the honest answer to a Durham caregiver is HVMP + the
1 April–31 October outdoor-ramp window — not "there is nothing".

---

## 2. `homemaking_support` — NOT ABSENT. Two candidates.

### 2a. ⭐⭐ **Homemakers Services — Region of Durham** · VERDICT: **SHIP-THIN (new row)**

`03_cmsm.md` had this at *"HIGH that it exists… **LOW on every operational detail**"* from a
headings-only council slide, and told the next reader not to ship from that alone. It is now
first-party, current-year and quotable.

**Six tests:**
1. **Real entity** — a Region of Durham programme, named as a **budget line** in the
   *Proposed 2026 Business Plan and Budget* (eSCRIBE DocumentId 8666, p. 252 of 1,247) **and**
   the *Proposed 2024 Business Plan and Budget* (DocumentId 3486, HSSC 7 March 2024, 4,865,108 b,
   p. 94 of 162). Two independent budget years, one authority. ✅
2. **URLs** — ⚠ **there is no page.** The full 2,420-URL `durham.ca` sitemap contains nothing for
   it; a domain-wide enumeration, not a search. The only live surfaces are the two eSCRIBE PDFs.
   **This is the single most important fact about the row: the programme is funded and running in
   2026 and is invisible to a family on the Region's website.** `low` on typed URLs → thin.
3. **Documented catchment** — Region of Durham as delivery agent under the *Homemakers and Nurses
   Services Act*; statutorily the whole service area. ⚠ **No municipality-level evidence exists
   in either budget document**, and the programme is a **purchase-of-service** ("*Purchase*
   homemaking services"), so which agency covers Brock/Scugog/Uxbridge is **unevidenced**. Per
   the DURHAM rule I am recording the catchment as *"Region-wide by statute; northern delivery
   agent not evidenced"* rather than asserting eight municipalities.
4. **In-population** — quoted verbatim, 2026 budget: *"**Homemakers Services** — Purchase
   homemaking services for **low-income persons in need**, as determined by, and in accordance
   with, the **Homemakers and Nurses' Act**, to facilitate the **frail, elderly and ill/disabled**
   persons remaining in their own homes."* ⭐ **"ill/disabled" is disjunctive from "elderly" — this
   is not a seniors-only stream**, which is exactly what the grid cell asked for. Identical
   wording in the 2024 budget, so the framing is stable across two years, not a one-off drafting. ✅
5. **Verifiable contact** — ⚠ **none published.** The programme sits under **Long-Term Care
   Administration** in the budget's divisional structure (its budget line is grouped with
   *LTC Administration* and *Adult Day Program*, p. 266). The sibling programme in the same
   division routes intake through **Ontario Health atHome, 1-800-263-3877**; general Region lines
   are **905-668-7711 / 1-800-372-1102 / 311**. **I am not asserting either as the intake number
   — the label is not published.** → `notes/phone_ledger.md`. `low` on contact → thin.
6. **Current operation** — ✅ **dated, current year.** *Key Targets for 2026*, p. 258:
   *"**Provide 5,000 hours of homemaking services for low-income persons in need — consistent
   with 2025 levels.**"* The 2024 budget gave the same 5,000 hours "consistent with 2023 levels",
   and reported delivery of *"community support services to **46 clients** through the Homemaker
   Program"* in 2023. **Phrasing that survives its date:** the Region has budgeted 5,000 hours of
   homemaking for 2026 and describes that as unchanged from 2025 — a continuing programme, not one
   with an end date.

**What moved:** the finder had a name on a slide and nothing else, and correctly refused to ship
it. It now has: the **statutory basis** (*Homemakers and Nurses Services Act*), the **eligibility
sentence verbatim**, the **disability hook** ("ill/disabled", not seniors-only), the
**administering division** (LTC Administration, not the Social Services unit the finder guessed),
a **current-year volume target** (5,000 hours for 2026) and a **client count** (46 in 2023). It
also gains its most decision-relevant defect: **no public page and no published intake number.**

**Ships thin, with the gap tracked.** `low` on URL and contact; `high` on existence, eligibility
and 2026 currency.

### 2b. **Community Care Durham — In-Home Respite (and Home to Stay)** · VERDICT: **SHIP-WITH-CORRECTION**

The subsidised, disability-inclusive, actually-reachable homemaking-adjacent service.
CCD's own site **403s to plain `curl`**; it serves normally over `--http1.1` with a real UA, and
its `robots.txt` sets `Content-Signal: search=yes, ai-train=no, use=reference` — reading for
reference is within its terms. I enumerated its **`page-sitemap1.xml`, 117 pages**, which is how
the homemaking layer was found at all: **the public "Services" menu does not list homemaking**,
but the sitemap exposes `/ccd-housekeeping-application-form/`, `/ccd-housekeeper-application-form/`
and `/homemaker-hts-application-form/` — CCD **hires homemakers and housekeepers**. Following that
to the service pages and their fact-sheet PDFs:

1. **Real entity** ✅ — own domain + **CRA registered charity #11888 9955 RR0001** (published in
   its own footer) + listed twice in the **Region of Durham's** December-2025 seniors guide
   (Health, p. 9; Mental Health, p. 14). Three witnesses, one governmental.
2. **URLs, parent and child, each checked** ✅ — `/services/` (200),
   `/services/personal-support-caregiver-relief/` (200), `/home-to-stay/` (200),
   `/services/assisted-living-supportive-housing/` (200), and three fact-sheet PDFs fetched and
   `pypdf`-extracted: `Fact-Sheets-In-Home-Respite-May-2025.pdf` (337,283 b, 4 pp),
   `Fact-Sheets-HTS-May-17.pdf` (267,234 b, 3 pp),
   `Fact-Sheets-Assisted-Living-Seniors-Housing.pdf` (166,648 b, 2 pp, uploaded under `2025/12`).
3. **Catchment, per municipality** — see §4. Offices evidenced in **Pickering & Ajax · Whitby &
   Oshawa · Clarington · Port Perry (Scugog) & Uxbridge**. **Brock is claimed and not evidenced.**
4. **In-population** ✅ — *"individuals over the age of **16** and their caregivers"*; In-Home
   Respite serves people *"with needs related to **aging, physical and/or mental health**"*.
   **Not seniors-only**, and the 16+ floor covers the transition-age population.
5. **Verifiable contact, label read** ✅ — Central Intake **1-888-255-6680**, and the fact sheet
   states the routing precisely: *"Inquiries may be directed to Central Intake Team, please call
   1-888-255-6680 and select **menu option 1**."* Home to Stay is **option 2**; after-hours
   cancellations are **option 2 then option 3**. Administration and invoicing is the *different*
   number **905-668-6223** — the label distinguishes them, so a family must not be given 905-668-6223
   as intake. North Durham offices: Port Perry **905-985-8461**, Uxbridge **905-852-7222**,
   both `northdurham@communitycaredurham.on.ca`.
6. **Current operation** ✅ — dated fact sheets (May 2025 / May 2024 / Dec 2025 upload path), and a
   fee schedule stamped *"As of December 2024"*.

**⭐ The correction that matters — this cell is subsidised, but conditionally.** The In-Home
Respite fact sheet is blunt in both directions:
> *"Community Care Durham's In-Home Respite is a **full fee for service** program… Base rate for
> first ten (10) hours per week: **$32.50 per hour**… each additional hour weekly above that:
> **$42.00**… Statutory holidays: **$48.75** (2-hour minimum)… Minimum request: **two and a half
> (2.5) hours per shift**."*
> *"**Please note: A limited number of fully subsidized In-Home Respite hours are available.
> Clients must qualify based on income and Notice of Assessment, which is reviewed on an annual
> basis. Once approved, clients will be onboarded with subsidy as per capacity or be placed on a
> waitlist.**"*

So: **means-tested, capacity-capped, waitlisted** — a `waitlisted` benefit-structure row, not a
guaranteed one, and a caregiver must be told that up front. Also dated and load-bearing:
*"**As of December 2024**, there will be a maximum service capacity of **10 hours weekly, per
client**"*, above which the higher rate applies. **Cancellation: 2.5 hours charged on under-48-hours
notice.** What is delivered includes *"client centered **light housekeeping**"* alongside personal
care, meal preparation and social interaction — the homemaking content the grid cell is asking for.

**Two more first-party facts worth carrying:**
- **A free route exists through partners.** *"In-Home Respite collaborates with the **Alzheimer's
  Society of Durham Region, Veterans Affairs, and the Brain Injury Association**… **The cost of
  services is covered by the partner agency**, and you must be a client of the partner agency to
  qualify."* A family already attached to BIAD or the Alzheimer Society can get respite hours
  paid — that is a routing fact no fee schedule reveals.
- **Home to Stay** (`/home-to-stay/`) is the non-caregiver variant: **$42.00/hr regular,
  $63.00/hr statutory holiday, 2.5-hour minimum**, 16+, and its fact sheet adds
  *"**Limited subsidies are available based on client assessment and eligibility**"* — the web
  page says only *"full fee for service"* and omits the subsidy. **Both sides quoted; the PDF is
  the more complete source and the web page is the one a family reads.**

### 2c. Adjacent, and deliberately NOT counted as this cell

- **CCD Assisted Living / Supportive Housing** does say *"**Homemaking Services**: Includes
  shopping, light meal preparation and light, client-centered housecleaning"* and **"There is no
  fee"** — but it is **55+**, referral-gated through the health system, and geographically
  bounded: *"Clients must live **within a 5km radius of the Assisted Living office**"* (hubs in
  Pickering-Ajax, Whitby-Oshawa, Clarington) *"or reside in… **Sunrise Seniors Place**"* in Oshawa.
  **Seniors-only and south-Durham-only. It does not fill a disability, region-wide cell**, and
  reading it as free region-wide homemaking would be the classic "true in Oshawa, false in Brock".
  ⚠ **Stale naming, flagged not fixed:** that fact sheet (uploaded `2025/12`) still routes through
  *"Home and Community Care Support Services Central East… **1-800-263-3877**… healthcareathome.ca"*,
  a body renamed **Ontario Health atHome**; the Region's own December-2025 guide uses the current
  name. Number appears unchanged; the agency name on CCD's PDF is out of date.
- **VHA Home HealthCare** *Restored Homes: Extreme Cleaning* and *Safer Spaces: Hoarding Support*
  (**1-888-314-6622 ext. 1868**, both in the Region's Dec-2025 guide) — crisis cleaning to prevent
  eviction/institutionalisation, not ongoing homemaking. Different cell; already surfaced by
  `03_cmsm`.
- **Ontario Health atHome** (310-2222) PSW hours — the universal system, correctly not a local row.

---

## 3. **D052 — Durham Community Legal Clinic** · VERDICT: **SHIP-WITH-CORRECTION**

The pool row is a single 211/Information Durham record (`211central.ca/…?id=69806245`, an
**8-digit id = the 211 backend**, so one witness however many skins it appears on),
confidence `medium`, cut from the verified subset. It is right about the entity and thin about
everything a caregiver needs.

**Six tests, one line each:**

1. **Real, independently verifiable** ✅ — **three witnesses, two of them non-211.**
   (a) own domain `durhamcommunitylegalclinic.ca` (200, 27,089 b), footer *"Copyright © 2026"*;
   (b) ⭐ **the Region of Durham publishes a page about it** —
   `durham.ca/living-here/living-with-low-income/durham-community-legal-clinic/` (200) — a
   governmental witness; (c) ⭐ **Association of Community Legal Clinics of Ontario member list**,
   `aclco.org/about/aclco-member-clinics/` (200) — a recognised-federation listing, and the only
   Durham-named clinic on it. Its own site states *"**Funded by Legal Aid Ontario**"*.
   ⚠ Legal Aid Ontario's own clinic locator (`legalaid.on.ca/legal-clinics/`) is **JS-rendered and
   its postal-code search does not execute in-browser** — all seven list pages return zero
   occurrences of "Durham" in the HTML. **Not evidence of absence; the LAO surface is simply
   unreadable.** ACLCO carries the federation leg instead.
2. **Every typed URL, parent and child** ✅ — sitemap-enumerated (`page-sitemap.xml`, `lastmod`
   2026-06-02, 27 pages) and each fetched on its own: `/` · `/services/` ·
   `/services/dclc-legal-specific-services/` · `/services/financial-eligibility/` ·
   `/services/intake-process/` · `/intake/` · `/services/dclc-community-services/` ·
   `/partners-projects/durham-access-to-justice-hub/` — all 200 with real bodies.
   ⚠ `/services/` and `/about/` are **empty hub shells** (content lives only in their children) —
   do **not** use `/services/` as `overview_url`; use `/` as parent and
   `/services/dclc-legal-specific-services/` as the eligibility/service child.
3. **Documented catchment** ✅ *(region-wide, and it passes the northern test — see §4)* —
   first-party: *"**DCLC is funded by Legal Aid Ontario and can only help Durham Region
   residents**."* Single office, **Oshawa**. Northern corroboration is in §4.
4. **In-population service match** ✅ — ⭐ **and this is the correction.** The pool row's hook is
   only *"Low income residents of Durham who meet financial eligibility guidelines"* and its topic
   tags are *housing / community legal services / legal education*. The clinic's own service page
   names, verbatim: **"Ontario Disability Support Program Benefits (ODSP)"**, **"Canada Pension
   Plan (CPP)"**, "Ontario Works (OW)", "Tenant Rights, including Tenant Representation (tenants
   only)", "Power of Attorney and Guardianship", "Provincial Offences", "Immigration",
   "Employment Law", "Sexual Harassment in the Workplace", "Intimate Partner Violence & Sexual
   Assault", "Legal Aid Certificates (Domestic Violence)", notarizing and commissioning —
   and *"DCLC does **not** provide legal representation for **criminal or family law**."*
   ⭐ And the financial gate: *"**If your main source of income is one of the following, then you
   automatically qualify financially for our service: Ontario Works (OW) · Ontario Disability
   Support Program (ODSP) ·** Old Age Security Pension with GIS · War Veterans' Allowance ·
   Canada Pension Plan (if a CPP application where CPP is the primary source of family income) ·
   WSIB…"* — **an ODSP recipient is automatically financially eligible.** For a row whose entire
   reason to exist is that legal clinics run ODSP appeals, the pool version omits both halves.
   Also carried first-party: *"DCLC may offer **summary advice to any person, regardless of income
   levels**"*, and the documents to bring — *"proof of income; photo ID; and the most recent letter
   pertaining to your claim"* (i.e. the ODSP decision letter).
5. **Verifiable contact, label read** ✅ + **corrections.** Pool has **905-728-7321** and the
   Oshawa address, both confirmed. **Missing from the pool and load-bearing:**
   **Toll-free 1-888-297-2202** (published by the clinic *and independently by the Region of
   Durham* — the only affordable line for a Beaverton, Cannington or Sunderland caller), and
   **fax 905-728-6362**. Address confirmed on both first-party surfaces: **Midtown Centre,
   200 John Street West, Unit B1, Oshawa, ON L1J 2B4**.
   ⭐ **Hours, and the trap inside them:** *"Walk-In Legal Advice\* Monday–Thursday: 8:30–3:00…
   Document Notarizing & Commissioning Monday–Thursday 8:30–4:00… Phones Open Monday–Friday:
   8:30–4:30"* with the asterisk defined as *"\***Tenant Rights, ODSP, Ontario Works**"* —
   **walk-in advice is limited to those three areas**, and ODSP is one of them. The footer
   simultaneously states *"**Mon-Thur 8:30-4:30, closed Fridays**"*, which contradicts the
   sidebar's "Phones Open Monday–Friday". **Both sides quoted; the contradiction is on their own
   site and I could not settle it without phoning.** → `notes/phone_ledger.md`.
6. **Evidence of current operation** ✅ — 2026 copyright line; a `lastmod` of **2026-06-02** on the
   page sitemap; a site-wide banner *"**We are now accredited!**"* with an `/accreditation/`
   project page; **Homelessness Prevention Program** *"Ongoing since June 2022"*; and the Region
   of Durham describing the clinic in the present tense on a live durham.ca page.

**What moved:** the entity did not move. **Five things did.** (i) The **ODSP double hook** —
named practice area *and* automatic financial qualifier — was entirely absent from the pool row.
(ii) The **toll-free number**, without which the row is unusable from north Durham.
(iii) **Walk-in advice is restricted to tenant rights, ODSP and OW** — a family walking in about
guardianship will be turned away from the walk-in and must book. (iv) The apply route: the pool
said *"Fill out intake form"*; the clinic's own intake page says *"DCLC receives requests through
**referrals, phone-ins, walk-ins or appointments**"*, and the online form at `/intake/` is shared
with the **Durham Access to Justice Hub**, asks for **1–3 primary concerns** from a fixed list
that includes *"Social Assistance (OW, ODSP)"*, and requires a **date of birth and address** —
i.e. it is not a light-touch form. (v) **Scope exclusion**: no criminal or family law
representation — the single most common reason a caregiver is bounced.
**Corroboration audit:** the pool's one witness was a **211-backend record (8-digit id)**. Its
two new witnesses (durham.ca, ACLCO) are on **different backends**, so this row now has genuine
multi-backend corroboration rather than one dataset published twice.

**Catchment, per municipality:** Ajax · Brock · Clarington · Oshawa · Pickering · Scugog ·
Uxbridge · Whitby — region-wide, on the clinic's own words plus the northern corroboration in §4.
Service is delivered from **one Oshawa office**; northern residents reach it by the toll-free line,
not in person.

**Dated facts:** none with an end date. The accreditation and the 2026 copyright are the currency
evidence; the Homelessness Prevention Program is *"ongoing since June 2022"*, which reads true in
both windows.

---

## 4. The northern test — one region-wide claim FAILED

**FAILED — Community Care Durham's own office claim.** CCD's `/who-we-are/` page states:
> *"Our offices are located throughout Durham Region in the communities of **Ajax, Brock,
> Clarington, Oshawa, Pickering, Scugog, Uxbridge and Whitby**."*

**All eight named.** CCD's own **`/contact-us/`** page lists, exhaustively, **five** locations:
**Pickering & Ajax** (1420 Bayly St Unit 6, Pickering, 905-837-0017) · **Whitby & Oshawa**
(20 Sunray St Unit 1, Whitby, 905-668-6223) · **Clarington** (2440 Hwy 2 Unit 1, Bowmanville,
905-623-2261) · **Port Perry** (16100 Old Simcoe Rd, 905-985-8461) and **Uxbridge**
(2 Campbell Dr Suite 104, 905-852-7222), both `northdurham@` · plus a Food & Nutrition building
in Whitby. **There is no Brock address.** The Adult Day Program page confirms the same shape from
another angle: sites at **Whitby (under renovation), Uxbridge, Pickering, Clarington** — no Brock,
no Port Perry.

This is precisely the addendum's failure mode, from the provider's own two pages: *true in Oshawa,
Scugog and Uxbridge; unevidenced in Brock.* It is also consistent with the measured ground truth
(CCD reaches **Brock with hot meals on Wednesdays only**, published in a PDF and on no web page):
CCD's Brock presence is a **service run**, not an office. **Any CCD row must say Brock service is
delivered without a local office**, and must not repeat the eight-community office sentence.

**PASSED — D052 Durham Community Legal Clinic.** The northern evidence is not from Oshawa:
**North House**, the north-Durham anti-poverty agency (*"a north Durham where no person experiences
poverty"*, office at **B-2 Elgin Park Drive, Uxbridge**, founded in Beaverton, and described by the
Region's own guide as *"Assists low-income individuals and families in **Uxbridge, Brock and Scugog
townships**"*) publishes a **Legal Services** page whose first entry is *"**Durham Legal Clinic**"*,
linking to `http://www.durhamcommunitylegalclinic.ca/`. A northern agency naming DCLC as the legal
route for northern residents is the northern-side corroboration the rule asks for. Reinforcing it:
DCLC and North House are **co-partners in the Homelessness Prevention Program** (with the Region,
CDCD, Community Living Durham, BIAD, Durham Youth Services, John Howard Society, VHA), and DCLC
maintains a **toll-free line**, which exists because Brock and Beaverton are long-distance from
Oshawa.

**UNEVIDENCED, recorded as such rather than asserted — Region Homemakers Services.** Region-wide
by statute (*Homemakers and Nurses Services Act*), but the 2026 and 2024 budgets name no delivery
agent and no municipality, and the programme is a *purchase* of service. **No northern evidence
exists; the row must say so** rather than claim eight municipalities.

**Incidental northern oddity, reconfirmed** (first seen by `03_cmsm_sub_ow`): the Region's
*Supports in the Community* page lists its **Uxbridge** outreach at *"Nourish and Develop
Foundation, 16 York Street, **Cannington**"* — Cannington is in **Brock**, not Uxbridge — and
lists the same address again under **Brock**. A north-Durham resident reading it is told to travel
to a different township. Scugog's is genuinely in Scugog (Scugog Memorial Public Library, Port
Perry, Tuesdays 10–4).

---

## 5. Method notes for the next Durham run

- **`durham.ca`'s front-door search is broken, not empty.** `?q=` returns an empty results
  container for control terms as well as target terms, by URL and by typing into the box in a real
  browser. **Use the 2,420-URL sitemap.** (The by-law Umbraco endpoint and the eSCRIBE `.asmx`
  endpoint recorded by `03_cmsm_hunt` both still work; the `.asmx` one is reproduced verbatim in
  this file's method column and is the way into Durham council business.)
- **eSCRIBE ids in the search index still 404 on FileStream** — of the five ids returned for
  `homemakers`, **8425, 8503 and 8586 are 404 and 8666, 8535 are 200.** `HEAD` before `GET`,
  every time. The 200 ids are the ones worth the 50 MB.
- **`communitycaredurham.on.ca` 403s plain `curl` and serves normally over `--http1.1` with a
  browser UA.** Its `robots.txt` sets `Content-Signal: search=yes, ai-train=no, use=reference`.
- **`marchofdimes.ca` serves 212-byte 200s to `curl`** — a shell, not a page. Browser required.
  Same shape as the "body is not a status" note, in the opposite direction from durham.ca's 55 KB
  404s.
- ⭐ **The careers sitemap found the service.** CCD's public Services menu omits homemaking
  entirely; `/homemaker-hts-application-form/` and `/ccd-housekeeping-application-form/` in the
  page sitemap are what proved the service line exists. **Job-application pages are a service
  inventory.** Worth adding to the shared method list.
- **A Region's seniors resource guide is a strong negative witness.** Durham's December-2025 guide
  lists VHA extreme cleaning and hoarding support; a guide that granular would list a home-repair
  grant. Absence there is meaningful in a way a website absence is not.

## 6. Open, and what closes it

| Open question | What closes it |
|---|---|
| Homemakers Services intake number and eligibility threshold | Phone Region 905-668-7711 / 1-800-372-1102 (or LTC Administration) — `phone_ledger.md` |
| Which agency delivers Region-purchased homemaking in Brock / Scugog / Uxbridge | Same call, or a purchase-of-service schedule in a council report |
| DCLC: footer says "closed Fridays", sidebar says phones open Mon–Fri | Phone 905-728-7321 — `phone_ledger.md` |
| Whether CCD has any Brock service point at all | Phone Central Intake 1-888-255-6680 option 1 — `phone_ledger.md` |
| Whether the Region has an unpublished homeowner-repair stream | The only refutation left is a spoken denial or a mid-2026 council item; eSCRIBE is clean to 31 July 2026 |

**WebSearch spend: 1 call** (domain-restricted to `durham.ca`, to test for a public Homemakers
application page — it confirmed there is none). **Not exhausted.** Everything else in this file
came from sitemap enumerations, the eSCRIBE full-text endpoint, direct fetches and a browser.
