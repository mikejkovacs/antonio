# Durham — modality 03_cmsm — findings

Agent: **Opus** (model named). Area: Durham (`durham`), CMSM = **The Regional Municipality of
Durham**, 605 Rossland Road East, Whitby, ON L1N 6A3 · 311 in-region · 905-668-7711 ·
toll-free 1-800-372-1102. Swept silo by silo on the Service System Manager's own surface.
Started 2026-08-21. _(written early and re-saved per finder-brief rule)_

Constant for every block below unless stated otherwise:
- **Who runs it:** The Regional Municipality of Durham (upper-tier / **regional** CMSM tier)
- **Which municipalities:** **all eight** — Ajax, Brock, Clarington, Oshawa, Pickering,
  Scugog, Uxbridge, Whitby (the Region is the single Service Manager for the whole area)
- **Modality + provenance:** `durham.ca` sitemap (`https://www.durham.ca/sitemap.xml`,
  HTTP 200, 66,161 bytes, 2,407 `<loc>` entries) enumerated, then each silo page fetched
  directly with a browser User-Agent and `--compressed`, and the **raw HTML** read (durham.ca
  is Umbraco and puts every accordion panel in the served HTML, so collapsed content is
  recoverable by grep — this is how the SNR agencies below were recovered).

---

## SILO 2 — HOUSING

### Housing Stability Program (HSP) — Region of Durham
- **What it is:** the Region's rent-bank / housing-stability fund — last month's rent deposit,
  up to two months of rent arrears, up to two months of heat-or-utility arrears plus connection
  fees and security deposits, and moving costs.
- **Catchment:** "The HSP is only available to residents of Durham Region who have lived here
  for 3 or more months."
- **Disability hook:** it does **NOT exclude ODSP — it explicitly contemplates ODSP recipients
  and has a built-in caseworker route**: *"For recipients of OW/ODSP the HSP Program Assistants
  will obtain this consent to connect with your OW or ODSP caseworker."* That is the
  distinction the brief asks for: this is an income-based fund an ODSP recipient can actually
  use, not one that excludes them. There is no disability-specific stream or priority.
- **Ages:** none published.
- **Cost / value:** free to apply. Benefits, verbatim: "Rent arrears to a maximum of two
  months. Heat or utility arrears to a maximum of two months, as well as connection fees and
  security deposits. Last month's rent deposit. Moving costs based on the size of the
  household." Income test, verbatim (net household income, low-income measure): **1 person
  <$31,317 · 2 <$43,149 · 3 <$52,847 · 4 <$61,023**; larger households by the StatCan LIM
  table (table 11-10-0232-01, linked from the page).
- **The limit a family will hit:** *"You may only access HSP assistance once in a 3-year period
  for the application you have been approved for. This means that if you have been approved
  for Last Month's Rent, you are still eligible to receive Rental or Utility Arrears within
  that time."* And: **"HSP approvals are subject to funding availability."**
- **How to apply:** online form
  `https://forms.durham.ca/IEHSD/Homelessness/Housing-Stability-Program-Application`
  (savable part-way). "Service providers can complete the application on behalf of you clients
  however contact will be required directly with the client."
- **URLs:**
  - `https://www.durham.ca/living-here/housing-and-homelessness/housing-supports/` — LOADED-OK
    (200, 146,502 b, real body)
  - `https://www.durham.ca/living-here/living-with-low-income/housing-outreach-eviction-prevention-and-utility-and-rent-arrears-resources/`
    — LOADED-OK (200, 151,921 b)
  - Rental Information Form PDF `/media/yikhnakk/housing-stability-program-rental-information-form-2.pdf`
- **Contact:** ⚠ **the Region publishes TWO DIFFERENT extensions for the same programme, and
  both were read first-party this session** — housing-supports page: "contact our Housing
  Stability Program at **905-666-6239 ext. 3474**"; low-income page: "Email
  HousingStabilityProgram@durham.ca or call **905-666-6239, ext. 1803**." Carry the email and
  both extensions; do not silently pick one.
- **Currency evidence:** the linked COHB FAQ on the sibling page is dated **July 2026**
  (`/media/1utfgrkb/cohb-faq_approved-jul_2026.pdf`); the HSP application is a live
  `forms.durham.ca` workflow.
- **Confidence:** **high** — first-party, amounts and income table published verbatim.
- **Already carried?** `grep -i "Housing Stability" data/` → 4 rows in `programs.csv`
  (`prog_york_housing_stability`, `prog_peel_housing_stability`,
  `prog_halton_housing_stability_fund`, plus `prog_hamilton_housing_emergency_fund`), **none
  for Durham**. NEW row; same coverage-grid cell as the four carried areas.

### Durham Access to Social Housing (DASH) — the RGI / community-housing waitlist
- **What it is:** the single centralised waiting list and application for rent-geared-to-income
  community housing across Durham Region; the Region is the Service Manager that runs it.
- **Catchment:** Durham Region; DASH is also the gate for the two portable benefits below
  ("be on the Durham Access to Social Housing (DASH) wait list or eligible to be on the wait
  list").
- **Disability hook:** the accessible-modified-housing stream and the COHB disability priority
  below both run through DASH; see those two blocks.
- **URLs:** `https://www.durham.ca/living-here/housing-and-homelessness/housing-supports/durham-access-to-social-housing-dash/`
  — LOADED-OK (200, 145,899 b) · applicant login child page `/dash-login/` in sitemap ·
  market-vacancy listing app `https://apps.durham.ca/applications/social/DASHExternalListing/`
- **Already carried?** `grep -i "Durham Access to Social Housing" data/programs.csv
  data/local_resources.csv` → **0 hits. NEW.**
- **Confidence:** high.

### Housing Durham (Durham Regional Local Housing Corporation)
- **What it is:** the Region's own housing corporation — "We also operate Housing Durham. It is
  the **largest community housing provider in the region**."
- **URLs:** `https://www.durham.ca/living-here/housing-and-homelessness/housing-supports/community-housing/housing-durham/`
  — LOADED-OK (200, 182,460 b)
- **Already carried?** `grep -i "Housing Durham" data/` → **0 hits. NEW.**
- **Confidence:** high.

### Canada-Ontario Housing Benefit (COHB) — Durham's local administration, with a named disability priority
- **What it is:** the federal-provincial portable housing benefit, administered locally through
  the Region's DASH list.
- **Disability hook — quoted:** *"Priority for the Canada-Ontario Housing Benefit will be given
  to applicants who are homeless or at risk of homelessness, **people with disabilities**,
  survivors of domestic violence or human trafficking, Indigenous people and seniors."*
- **Eligibility, verbatim:** "be on the Durham Access to Social Housing (DASH) wait list or
  eligible to be on the wait list · not be receiving rent-geared-to-income (RGI), the Durham
  Housing Benefit, another portable housing benefit, a housing allowance, rent supplement or
  other housing benefit · **not be a homeowner**."
- **URLs:** `https://www.durham.ca/living-here/housing-and-homelessness/` — LOADED-OK (200,
  165,586 b) · FAQ PDF `/media/1utfgrkb/cohb-faq_approved-jul_2026.pdf`
- **Currency evidence:** the FAQ filename carries **jul_2026**.
- **Already carried?** COHB itself is carried (5 rows in `programs.csv`); what is new is the
  **Durham delivery fact** — DASH is the gate and the disability priority is named.
- **Confidence:** high.

### Durham Portable Housing Benefit (Durham PHB) — a LOCAL benefit distinct from COHB
- **What it is:** a Region-funded monthly portable benefit bridging affordable rent (~30% of
  income) to average market rent, **portable within Durham Region only**.
- **Eligibility, verbatim:** on the DASH wait list or eligible to be; reside in Durham Region;
  not already receiving RGI, the Durham Housing Benefit, another PHB, a housing allowance,
  rent supplement or other housing benefit.
- **Cost / value:** the AMRs the Region uses to compute it — **$1,576 (1 bed) · $1,672 (2) ·
  $1,851 (3) · $2,040 (4+)**.
- **URLs:** as above, plus `/media/r0zfjj5h/durham-phb-guidelines.pdf` and
  `/media/g15p1fn2/phb-faq-for-applicants.pdf`
- **Disability hook:** ⚠ **none published** — no disability stream or priority is stated for
  the Durham PHB (unlike COHB on the same page). Recorded honestly: an income-based benefit an
  ODSP household can use, with no disability gate and no disability priority.
- **Already carried?** 0 hits. **NEW.**
- **Confidence:** high.

### Accessible (modified) community housing — the disability stream inside DASH
- **What it is:** "Some community and affordable housing providers have units that are modified
  to make them accessible for people **using a wheelchair or with other special needs**."
- **URLs:** `https://www.durham.ca/living-here/accessibility/accessible-modified-housing/`
  — LOADED-OK (200, 137,740 b)
- **Confidence:** high on existence; detail extracted below.

### Supportive and alternative housing — the named provider set
- **Supportive housing providers with agency agreements (the Region's own list):**
  Consideration Co-op · Cormack Station · New Hope Dwellings · Northview Meadows Co-op ·
  Durham Region Non-Profit Housing Corporation. "You may be eligible for rent-geared-to-income
  (RGI) or you may have to pay market rent depending on the agreement that the housing provider
  has with your agency."
- **Alternative housing (all three published with address + phone on durham.ca):**
  - **Cornerstone Community Association Durham Inc.**, 454 Bloor St. E., Oshawa, 905-433-3807 —
    "Houses single transient men and women." Also holds units at Cormack Station and Northview
    Meadow Co-op.
  - **John Howard Society**, 298-300 Anderson St., Oshawa, 905-579-8482 — "Houses youth aged
    16 to 22 years."
  - **YWCA of Oshawa**, 55 McGrigor St., Oshawa, 905-728-5227 — ⭐ **disability hook, quoted:**
    "Houses women with a history of **emotional or psychiatric problems**, woman-led
    sole-support parent households, **physically disabled women**, and abused women." Also
    holds units at Cormack Station.
- **Confidence:** high (Region-published address + phone for each).

### Housing outreach and eviction-prevention workers — the per-municipality delivery map
The Region names a different agency per part of the region. This is routing knowledge a north-
Durham family will not otherwise find:
| area | agency | phone |
|---|---|---|
| Ajax–Pickering | Community Development Council Durham (cdcd.org) | 905-686-2661 · 1-866-746-3696 |
| Clarington | John Howard Society (Durham) | 905-623-6814 |
| Oshawa–Whitby | John Howard Society (Durham) | 905-579-8482 |
| **Scugog, Uxbridge and Brock** | **Community Living Durham North** (cldn.ca) · **North House** | 905-852-5919 · 705-432-8654 / 1-877-406-8723 |
⭐ **Community Living Durham North is the housing-outreach agency for the three northern
townships** — that answers sibling finding `04_provlocal.md` §H4, which left CLDN's service
menu as an open lead. And **North House** serving Brock/Scugog/Uxbridge is a body based
outside Durham (705 area code) whose catchment includes this area — in scope per the brief.

### Three named housing-stability services with explicit disability hooks (Region-published)
- **Brain Injury Association of Durham — Homelessness Prevention Program.** Region's words:
  *"The BIAD Homelessness Prevention Program helps people who have experienced a **cognitive
  disability** and are struggling with housing issues."* `https://biad.ca/services`
- **Durham Hoarding Support Services** (delivered by VHA Home HealthCare) — "helps people with
  hoarding behaviour stay housed and safe." `https://www.vha.ca/services/hoarding-support/`
- **Extreme Clean(ing) Program** (VHA Home HealthCare) — "may be able to help if you are being
  evicted because your unit is very unclean or cluttered… provides an intensive cleaning
  service and follow-up care to meet public health standards and prevent evictions."
  1-888-314-6622 ext. 4218. ⚠ **The Region publishes two different VHA URLs for this on two of
  its own pages** — `https://www.vha.ca/services/extreme-cleaning/` and
  `https://www.vha.ca/services/clutter-hoarding-support/` — and a third, visibly corrupted one
  in the link text (`.../extensionreme-cleaning/`, an "ext."→"extension" find-and-replace
  accident). Verify the live VHA path before shipping.

### Durham Affordable Housing Rent (DAHR) Program — currently open, and it is NOT RGI
- **What it is:** a new Region programme partnering with landlords; "The Region of Durham will
  bridge the affordability gap between market rent set by the landlord and a more affordable
  rent for tenants." Region's own emphasis: **"This is not a rent-geared-to-income program."**
- **Cost / value:** 1-bed affordable rent **$1,309**, net household income **$45,000–$64,000**;
  2-bed **$1,357**, **$45,000–$67,000**. 10 one-bedroom + 10 two-bedroom units, at **80 Bond
  Street East, Oshawa** (hydro/water excluded, parking/storage excluded, mandatory internet
  charge) and **100 Bond Street East, Oshawa** (hydro/water included).
- **⚠ Disability relevance — read the eligibility, not the label:** there is **no disability
  stream and no ODSP route, and the MINIMUM income is $45,000**. A single ODSP recipient
  cannot reach that floor. This is a genuine *exclusion* finding, and the opposite of the HSP
  case: record it as **routing knowledge, not a family row**.
- **Currency evidence:** front-of-page banner, "Currently accepting registrations."
- **Confidence:** high.

### DASH wait-list reality — the numbers a family needs before applying (Region's own council report)
Report **#2025-COW-14**, *Housing and Homelessness Service and Financing Strategy 2025-2034*,
36 pages, read in full this session (see hunt record for the retrieval route — the live URL
**404s after the durham.ca relaunch**, recovered from Wayback). The Region's own words:
- "At the end of 2024, there were **10,785 low-income applicants** on the DASH wait list. This
  number increased from **8,920** applicants at the end of 2023."
- "In 2024, **182 DASH applicants were housed** from the waitlist… consistent with… 2023 (183)."
- ⭐ "it is **not uncommon for non-special priority, non-senior applicants to wait for ten years
  or longer** to be housed as most applicants housed from the DASH wait list are either seniors
  or provincially legislated **Special Priority** applicants."
- "Although the RGI wait list has more than tripled since 2006, the number of available RGI
  units has not meaningfully increased."
- PiT count Nov 2024: "at least **1,345 individuals** experienced homelessness"; +134% vs 2021.
  "more than **400 Durham residents on the By-Name List**."
- Rent supplement programme: "agreements with landlords in private market rental buildings.
  Tenants pay RGI and the Region bridges the gap." (A **third** affordability instrument
  alongside RGI and the two portable benefits.)
- **Confidence: high.** This is the single most decision-relevant housing fact in Durham and it
  is on none of the public service pages.

### Region-run transitional / supportive housing with on-site supports (from the same report)
- **Beaverton Heights Transitional Supportive Housing** (Brock Township) — "**47** supported
  transitional housing units and an associated hub building… residents are provided with
  **meals prepared on-site**… on-site wrap around supports, skills development and benefits
  from an **individualized support plan**… health services, life skills training, education and
  employment opportunities." ⭐ This is in **Beaverton**, the northern-most and thinnest-served
  part of the region.
- **Oshawa Micro-Homes Transitional Housing** — 10 modular transitional units on Regional land
  in central Oshawa (Olive Ave / Drew St / Banting Ave). Launched start of 2022.
- **1635 Dundas Street East, Whitby** — a former long-term-care home the Region bought in 2023;
  a **45-bed low-barrier shelter with wraparound supports** opened within six months. Phase 2
  renovates floors 2–3 into **70 units**, single and double occupancy, construction to begin
  after the senior-government funding agreement.
- **Regional Street Outreach Team** — operating since December (year given in the report body);
  "trauma-informed care, harm reduction… housing as a solution."
- **Confidence: high** (Region's own council report). Note the shelter/homelessness layer is
  only in scope where it carries a disability hook; recorded here as the Region-operated
  supportive-housing set, which is the class an adult with a mental-health or cognitive
  disability is routed into.

### ⚠ HOME-ACCESSIBILITY RENOVATION GRANT (the standing coverage-grid cell) — Durham appears NOT to run one
This is the cell the brief flagged. **Finding: no Ontario-Renovates-class homeowner repair or
accessibility-modification grant is published by the Region of Durham.** Method and grain:
- **Grain:** the Service Manager (Region of Durham) for all eight municipalities. This is the
  correct grain — homeowner repair programmes are a Service-Manager instrument everywhere we
  carry one (`prog_hamilton_ontario_renovates_pwd`, `prog_peel_renovates`,
  `prog_simcoe_ontario_renovates`, `prog_york_home_repair_program`).
- **Method 1 — full sitemap enumeration**, not a keyword search: all 2,407 `<loc>` entries from
  `https://www.durham.ca/sitemap.xml` pulled and scanned; **no page matching
  renovat|repair|forgivable|homeowner** in the housing tree.
- **Method 2 — full-text of every housing page fetched** (9 housing pages + the two
  `doing-business/housing` pages, all HTTP 200 with real bodies): the only "renovation" prose
  anywhere is **Housing Durham's TENANT-relocation policy** (N13 notices when DRLHC renovates
  its own buildings) — a landlord obligation, not a homeowner grant.
- **Method 3 — the Region's own ten-year strategy.** Report **#2025-COW-14** enumerates every
  housing programme the Region funds (RGI, rent supplement, Durham PHB, COHB, At Home Incentive
  Program, DRLHC capital, shelters, transitional/supportive housing). **No homeowner repair or
  accessibility-modification programme appears anywhere in its 36 pages.**
- **Method 4 — the OPHI subdomain.** `https://ophi.durham.ca/en` (HTTP 200, 5,907 b, real body)
  is the Region's Ontario Priorities Housing Initiative surface and it is **developer-facing
  only**: "financial support to non-profit, municipal, and co-operative housing organizations,
  as well as private sector companies"; "forgivable loan, covering up to **75 per cent of the
  capital costs** for eligible affordable units"; **"Applications for OPHI have now closed."**
  In several other Ontario service areas Ontario Renovates is funded out of exactly this
  envelope — in Durham the envelope goes to developers, not to homeowners.
- **What would refute this:** a council report authorising a homeowner repair stream, or an
  intake that only opens seasonally. I did **not** phone the Region. **Confidence: medium-high
  on absence** — four independent methods, three of them enumerations rather than searches, but
  no first-party sentence saying "we do not offer one."
- **Already carried?** the *cell* is carried for Hamilton, Peel, Simcoe and York; **nothing for
  Durham**, and this finding says there is nothing to carry.
