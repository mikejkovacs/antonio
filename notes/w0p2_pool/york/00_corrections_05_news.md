# York — CORRECTIONS proposed by Finder 05 (local news + council/staff reports)

Corrections only. **No files under `data/` have been edited by this finder.**
Each item names the carried row, the live source, and what changes.

---

## C1. ⭐⭐ `prog_york_tap` — Transit Assistance Program (YRT): TWO corrections, one of them an inverted eligibility gate

**Source:** `https://www.yrt.ca/en/fares-and-passes/tap-transit-assistance-program.aspx` — **LOADED-OK** (WebFetch, 2026-08-19).
Corroborating: `https://www.yrt.ca/en/news/yrt-fare-changes-coming-july-1-2026.aspx` — **LOADED-OK**.

### C1a. ⚠ TAP EXCLUDES people already receiving OW/ODSP transit assistance — this is a NEGATIVE gate

**Quoted from the program page:** *"Applicants must not currently receive transit assistance through Ontario Works or the Ontario Disability Support Program."*

This is the measured trap the finder brief names — **eligibility prose, not the title, is the filter.** A low-income transit program in a disability knowledge base reads as "for ODSP recipients"; the published rule is the **opposite** for anyone whose ODSP already includes transit assistance. If our `prog_york_tap` row presents TAP as an open route for ODSP recipients, a York family on ODSP with a transit benefit is being sent to a door that will refuse them, and — worse — may be steered away from the ODSP transit benefit they should be claiming instead.

**Note the clause is narrower than "ODSP recipients are excluded":** it excludes those *currently receiving transit assistance through* OW/ODSP, not all ODSP recipients. The row must carry that distinction precisely or it will over-correct.

**Also to be carried, quoted:**
- Catchment/age: *"York Region residents between the ages of 18 to 64 years old"* — plus Ukrainian arrivals with CUAET status, and refugees, may apply. **18–64 sits inside our 0–65 population.**
- Income test: limits by family size from **$40,025** (one person) to **$126,569** (ten persons), stated as based on **"2023 Low Income Measure +15%"**.
- Benefit: *"50% discount on regular adult single ride York Region Transit (YRT) fare"* via PRESTO; *"After 40 trips, rides are free for unlimited travel for the remainder of the calendar month."*
- Route: *"Call York Region at 1-877-464-9675 ext. 75581 (Open Monday to Friday from 8:30 a.m. to 4:30 p.m.)"*; documents required include a **2025 Notice of Assessment**, Canada Child Benefit statement if applicable, proof of York Region residence. Acceptance materials arrive *"approximately six to eight weeks after applying."*
- Accessible formats: ContactUs@york.ca.

**The six-to-eight-week lag and the 2025 Notice of Assessment requirement are both operational facts that burn families and neither is likely in our row.**

### C1b. ⚠ TAP CARRIES A PUBLISHED SUNSET DATE — four months out

**Quoted:** *"The program will run until December 31, 2026."*

We carry TAP as an open-ended program. It is published with an end date. **This is exactly the class of thing this modality exists to catch: a live-looking page for a program with a scheduled ending.** Whether Regional Council extends it is a live, dated, checkable question — and the answer will land before the end of this calendar year.

**Disposition:** the sunset date should be carried in the row NOW, phrased to stay true in both windows ("published to run until December 31, 2026; extension is a Regional Council decision not yet made as of 2026-08-19"). The extension decision → **NEEDS-VERIFICATION**, and it is a standing freshness trigger.

### C1c. Fare figures change 2026-07-01 (already in effect)
York Regional Council approved a **3% transit fare increase effective July 1, 2026** in the November 2025 budget. Adult PRESTO single ride **$4.12 → $4.24**; cash/credit/debit **$4.50 → $4.65**; Youth (13–19) **$3.19 → $3.29**; Child (6–12) and Senior (65+) **$2.52 → $2.60**. Children five and under ride free. **The TAP benefit is 50% of the adult PRESTO fare, so the TAP fare moved with it.** Any dollar figure in our row predating 2026-07-01 is stale.
Also quoted from the fare-change notice: *"There will not be any changes to the Fare Capping program at this time."*

**Confidence:** HIGH — all of the above is quoted from YRT's own current pages, two of them, loaded this session.

---

## C2. ⭐ `prog_york_housing_stability` — the program is NOT gone, but it is now ONE HALF of a two-stream pair split on OW/ODSP receipt

**Source:** `https://www.york.ca/support/housing/rent-and-utility-assistance` — **LOADED-OK** (WebFetch). Reached by following a redirect: `…/support/financial-assistance/rent-and-utility-assistance` **301s to** `…/support/housing/rent-and-utility-assistance`.

The Region now presents rent/utility help under the banner **"Rent and Utility Assistance"**, containing **two programs split by whether you receive social assistance**:

| | **Housing Stability Program** | **Homelessness Prevention Program** |
|---|---|---|
| Who | those **receiving Ontario Works or ODSP** who are behind on payments | quoted: *"eligible York Region residents, who are homeless or at risk of homelessness **not receiving Ontario Works or Ontario Disability Program benefits**, to stabilize their housing"* |
| Contact | **1-888-256-1112** (TTY 711) | Access York **1-877-464-9675** (TTY 711), Mon–Fri 8:30 a.m.–4:30 p.m. |
| Income test | — | limits by household size, **1 person $47,952 → 7+ persons $126,870** |

⚠ **Two corrections follow, and the second is the load-bearing one:**
1. **The phone number.** The Housing Stability Program has its **own** line, **1-888-256-1112** — *not* the general Access York number. An ODSP family sent to Access York is in the wrong queue.
2. **The pairing must be carried, or we will mis-route people in both directions.** These two programs are **mutually exclusive by design**: ODSP/OW receipt is the switch. Our row carries the ODSP-side program alone. A York caregiver who is *not* on OW/ODSP — very common where the care receiver is a child, or the adult is on CPP-D or working — is eligible for the **Homelessness Prevention Program** and would be told by our current data that they are out of luck.

**Scope ruling on the Homelessness Prevention Program itself:** it has **NO disability hook** — its gate is an *exclusion* of ODSP/OW recipients. On the disability-relevance inclusion rule it is **routing knowledge, not a row**. But it is exactly the routing knowledge that makes the Housing Stability row correct, so it belongs **in that row's prose**, not as a row of its own.

**What the Homelessness Prevention Program covers, quoted:** *"First and last month's rent"* · *"Rental arrears"* · *"Utility arrears"* · *"Utility security deposit"* · *"Utility reconnection fees"* · *"Moving costs"* · *"Assistance with mortgage payments or arrears"* · *"Landlord and tenant mediation"*. Follow-up support is provided at **2 weeks, 1 month, 3 months and 6 months** after the benefit.

**Confidence:** HIGH on the two-stream structure, the exclusion clause, the distinct phone line and the income limits — all quoted from the Region's page. MEDIUM on the Housing Stability Program's own dollar maximums, which that page does not publish.

---

## C3. ⚠⚠ `prog_york_home_repair_program` — ALL FOUR stored URLs point to a page that does not mention the program, and no live York Region page names it

**This is the sharpest correction in this finder's set, and it is the class the modality exists to catch: a row that looks healthy and whose evidence has quietly evaporated.**

**What our row stores** (read from `data/programs.csv`; **no data file was edited**): `overview_url`, `eligibility_url`, `apply_url` and `action_url` are **all four** `https://www.york.ca/support/housing/`. `confidence: medium`, `last_verified_date: 2026-06-23`.

**What is actually there now:**
- `https://www.york.ca/support/housing/` — **LOADED-OK**, and I enumerated every program it names: Apply for Subsidized Housing · Find Emergency Housing · Find Affordable Housing · Long-term Care Homes · **Rent and Utility Assistance** · Housing Developments · Information for Housing Providers · Housing and Homelessness Actions · Housing York Inc. · **Housing with Supports** · Non-profit Housing · Co-operative Housing · Rent Supplement · Market Rent · Federal Co-operatives · 10-Year Housing and Homelessness Plan. **No Home Repair Program, and no home-repair or accessibility-modification content of any kind.**
- Direct URL probes, all **404** (via `curl -L` with a browser UA): `/support/housing/home-repair` · `/support/housing/home-repair-and-accessibility` · `/support/financial-assistance/home-repair` · `/homerepair`.
- **Wayback CDX** (`web.archive.org/cdx/search/cdx?url=york.ca/homerepair`): the only two captures of the vanity URL, both **2024-05-18**, are both already **404**.

⚠ **I am NOT asserting the program has ended.** Per the finder brief, a fetch-only "not found" is not a verified absence, and a 404 on a guessed URL proves nothing. What IS established is narrower and still serious: **the row's cited evidence no longer supports the row.** A family following our link lands on a page that offers them nothing.

**What the archived record DOES firmly establish** (and this ratifies our row's notes rather than overturning them) — from **"Updating the York Region Home Repair Program", Clause No. 1 in Report No. 2 of the Commissioner of Community and Health Services, adopted by York Regional Council November 13, 2014** (`https://www.york.ca/media/67956/download` — downloaded via curl + UA, extracted with `pypdf`):
- Our row's note that **York declined provincial Ontario Renovates for homeowners is CORRECT and now has its source**, quoted: *"The Region informed Council in June 2012 that the Ontario Renovates program would be administratively complex and onerous for the Region to implement, and declined to participate."* Instead Council approved a **$500,000 Home Repair and Rehabilitation Pilot** on 2012-11-15. **Our row's caution that the $50,000 forgivable loan online is the unrelated housing-PROVIDER stream is also confirmed** — I loaded that provider guide separately (`https://www.york.ca/media/77936/download`, OPHI/Ontario Renovates Capital Repairs, *"A maximum of $50,000 per unit… as a forgivable loan"*, ~$3.9M allocated 2020–2022, applications to `housingproviderinfo@york.ca`).
- **An eligibility BROADENING our row does not carry.** Effective **November 2014** Council approved adjustments so that *"qualifying low-income homeowners who are not seniors or people with disabilities to apply for repair grants"*. Our row is framed as seniors-and-disability; since 2014 it has been open to low-income homeowners generally, **with seniors and people with disabilities as named priority groups rather than the only groups**.
- **The indexing mechanism, which explains why no current figures are published:** the $400,000 home-value cap was replaced by the Regional Official Plan affordable-ownership threshold **plus 5%** (*"households applying this year will be eligible with homes valued at $424,175 or lower"* — 2014 figure), and the income test moved from **double LICO** to the **40th percentile** of the income range. Council also *"delegate[d] authority to the Commissioner… to make minor adjustments to the program delivery and eligibility criteria from time to time"* — i.e. **the criteria can change without a further Council decision, so there is no reliable council-report trail for later changes.** That is why this row cannot be settled from documents.
- Pilot outcome data: **168 households applied, 98 received assistance**; accessibility modifications **66%** of grants, critical repairs **31%**, both **3%**; the top refusal reason was **home value over $400,000 (46%)**.

**Disposition: PHONE.** One call to Access York settles it and nothing else will. Logged to `notes/phone_ledger.md`. Until then the row should be **downgraded from `medium` confidence** and its URLs corrected to the housing hub *as a hub*, not as an eligibility or apply URL.

---

## C4. `prog_york_mobility_on_request` — name is CORRECT; add the legacy alias
No correction needed to the name: the Feb 5 2026 staff report and the live YRT pages both use **Mobility On-Request**. The rename ran the other way — the service was formerly **Mobility Plus** — so *Mobility Plus* should be carried as a **search alias**, since families, 211 records and older documents still use it. Recorded so a later pass does not "discover" a rename that already happened.

---

## C5. ⭐⭐ `prog_york_property_tax_deferral_pwd` — the program is UNDER FORMAL COUNCIL REVIEW, and we attribute it to the wrong tier

**Sources, both LOADED-OK (WebFetch, 2026-08-19):**
`https://www.york.ca/newsroom/campaigns-projects/property-tax-discount-reviews` · `https://www.york.ca/york-region/regional-property-taxes`

### C5a. ⚠ It is under review — a dated, live process against a program we present as settled
Quoted: **York Regional Council approved a review of the Region's Low-Income Seniors and Persons with Disabilities Tax Relief Program on March 27, 2024**, and *"Initial findings from survey results will be reported to York Regional Council in 2025."* The Region states survey data collection has concluded and **final council decisions are pending**. The program has run *"Since 1998"*.

This is the same class as the TAP sunset: a program a family would read as permanent, with an open council process that could change it. It belongs in the row, phrased to stay true in both windows, and it is a standing freshness trigger.
(For completeness — the same review covers two items that are **out of our scope**: the Vacant and Excess Land Discount (commercial 30% / industrial 35%; York is *"currently the only Regional municipality still providing this discount"*) and a new Multi-Residential subclass adopted **May 23, 2024 by by-law 2024-19**. Recorded so nobody re-hunts them.)

### C5b. ⚠ THE ROUTING IS WRONG — applications go to the LOCAL municipality, not the Region
Quoted from the Region's own page: local municipalities handle applications, and applicants are directed to *"contact the tax office of your city or town."*

Our row is `prog_york_property_tax_deferral_pwd`, administered by York Region. **The Region sets the program; the nine local tax offices run intake.** A caregiver told to call the Region will be redirected. This is the same two-tier trap as the Housing Stability phone line (C2) and it needs the same fix: name the local tax office as the route.

**Consequence the row must carry: the DEADLINE IS LOCAL, and the Region does not publish one.** The Region's page states **no application deadline**. Richmond Hill's own application PDF (`https://www.richmondhill.ca/en/shared-content/resources/documents/Tax-Deferral-Application.pdf`, surfaced by search, not separately loaded) gives **September 30 of the taxation year**, and Aurora publishes its own form (`aurora.ca/media/n22nfhli/property-tax-deferral-program-form-for-seniors.pdf`). **Never state a single York-wide deadline.** ⚠ Also note King Township publishes a *"Tax relief available for seniors, pre-seniors and people with disabilities"* notice — the local terms may not be uniform either.

### C5c. The eligibility figures, quoted (to check against the row)
- Disability definition: *"Person with a disability eligible to claim a disability amount as defined in the Income Tax Act"* — i.e. **DTC-linked**, which is a hard, checkable gate and a natural cross-link to our DTC data.
- Income: **1-person household up to $23,000**; **household of two or more up to $40,000**.
- Senior limb (out of our population): *"Senior (age 65 or older) and receiving the Guaranteed Income Supplement"*.
- Property: in York Region, *"owned by the applicant or the applicant's spouse as of January 1 of the taxation year"*, and *"must be the applicant's principal residence"*.
- The catch that must be in the plain-language summary: *"All deferred taxes must be repaid in full upon the sale or transfer of the property's title, unless that transfer is to a spouse."* **This is a deferral, not a discount** — the debt survives.

⚠ **Note for the row build:** the $23,000 / $40,000 pair is the *same* threshold pair Newmarket uses for its windrow pilot's senior stream. Two York programs share one income test; that is worth knowing but must not be generalised without checking each source.

**Confidence:** HIGH on the review, the local-administration routing, and the quoted criteria.

---

## C6. ✅ `prog_york_homemakers_services` — CONFIRMED, no correction (recorded so it is not re-hunted)
`https://www.york.ca/support/financial-assistance/homemakers-services` — **LOADED-OK**. Quoted: *"York Region can help cover the cost of an in-home homemaker for people who have a temporary or permanent illness or disability."* Eligibility, quoted: *"Be temporarily or permanently ill or disabled"* and *"Meet financial need requirements"*. Services: *"laundry, meals and light housekeeping."* Apply via Access York **1-877-464-9675**.
**No age limit is published — the row should NOT carry one.** No fee schedule and no date stamp on the page (weak on test 6). The program is live and named on the Region's current financial-assistance hub.

---

## C7. ✅ `prog_york_play` — name CONFIRMED current, no rename
The live page gives the full name **"Positive Leisure Activities for Youth (PLAY)"**. No correction. See the findings file for its two uncarried sibling camp-funding streams.

---

## C8. Sub-agent A's corrections — 13 items against the LOWER-TIER rows
Sub-agent A (nine local municipalities) returned 13 corrections, in
`notes/w0p2_pool/york/05_news_sub_a_councils.md` §"SUMMARY OF CORRECTIONS TO EXISTING ANTONIO ROWS`.
**Read that table directly — it is not duplicated here.** The three that matter most:
1. **`prog_vaughan_recassist` — our stacking claim is REFUTED by the City's own form** (*"will not be considered for clients who are currently receiving subsidy funding through other organizations, such as York Region Recreation Subsidies"*), while **Richmond Hill's page explicitly permits the same stacking**. We repeat one blanket "PLAY sits on top" sentence across Vaughan / Newmarket / Aurora / King. **Stacking is municipality-specific and every instance needs its own source.**
2. **`prog_newmarket_care` — the $250 cap is a conflation** with York Region PLAY's figure printed beside it; CARE is *"up to a maximum of 50%"* off with no dollar ceiling. The stored contact is the **Canadian Tire Jumpstart Chapter** line, not CARE's. Name is *"**Creating** Accessible Recreation for Everyone"*. The same conflation hit **`prog_king_cap`** ($600 → published max **$300 per 12 months**).
3. **`prog_east_gwillimbury_fair_eg` — all four stored URLs 404**, Wayback shows 200 as recently as **2026-02-10**, and the page is absent from the Town's 284-URL sitemap — **yet the Town's live recreation page still links to it.** Correctly recorded as a **broken link, not a terminated program**.

**⚠ One of sub-agent A's open questions is SETTLED by this finder's own fetch.** A logged as unsettled "which programs trigger Aurora's windrow fee waiver". The Town's page names them: *"Guaranteed Income Supplement (GIS)"* and *"Ontario Disabilities Support Program monthly statement, or Drug Benefit Eligibility Card (ODSP)"*. **ODSP receipt waives Aurora's $200 windrow fee in full.**

---

(end of this finder's corrections)
