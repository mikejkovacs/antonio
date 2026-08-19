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

(further corrections appended as the hunt proceeds)
