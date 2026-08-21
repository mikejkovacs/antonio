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

### Accessible (modified) community housing — full mechanics, incl. the trap that disqualifies people
- **What it is:** modified RGI/community-housing units — "wider doorways, roll-in showers, grab
  bars, and lowered countertops to support independent living."
- **Disability hook — quoted, and it is a HARD gate:** "applicants must submit **medical
  documentation confirming the presence of a disability or medical condition** and outlining
  the **specific modifications required**… completed by a **regulated health practitioner**."
- ⭐ **The trap, in the Region's own words:** *"Please note that **using a mobility aid such as
  a walker, scooter, or wheelchair does not automatically qualify** a household for a modified
  unit. To be considered for a modified unit, a medical professional must confirm that a
  household member requires specific accessibility features."* This is exactly the
  read-eligibility-not-the-label case: a wheelchair user is NOT automatically eligible.
- **How to apply:** BOTH forms together — DASH Waitlist Application
  `/media/w2lpf2ld/durham-access-to-social-housing-dash-waitlist-application.pdf` **and**
  Medical Request for Modified Unit Application `/media/i5mhzntx/modified-unit-application-form.pdf`
  (downloaded, `file`-verified as a real PDF v1.7, 359,697 bytes).
- **Interaction:** "If you are also eligible for rent-geared-to-income (RGI) assistance, you
  will begin paying RGI rent once you move into a modified unit."
- **URLs:** `https://www.durham.ca/living-here/accessibility/accessible-modified-housing/` —
  LOADED-OK. ⚠ the page carries a **stale legacy link** to the pre-relaunch
  `https://www.durham.ca/en/living-here/durham-access-to-social-housing-dash.aspx`.
- **Confidence:** high.

---

## SILO 3 — CHILDREN'S SERVICES

### ⭐⭐ Child Care Fee Subsidy — the SPECIAL/SOCIAL NEED route, which is the disability hook and is not on the front of the page
- **What it is:** the Region's child-care fee subsidy for licensed child care **and approved
  full-day recreation programs**.
- **Disability hook — the qualifying-activity list, quoted:** "you and your spouse (if
  applicable) must live in Durham Region and meet **one** of the following approved
  activities: Be working. Be going to school. **Have a special or social need (parent or
  child).** Receive Ontario Works (with a referral from your Ontario Works worker)."
- ⭐ **The operative document, pulled and read (PDF, 1 page, 140,157 bytes, HTTP 200):**
  `/media/owbpepue/2025_09_01_fee_subsidy_page_for_website_special_or_social_need.pdf` —
  *"If you or your child has a special/social need, contact the office to request a Special and
  Social Needs Form. This can be completed by a doctor or qualified professional… The doctor or
  professional must describe the need as it relates to: • **The child's special or social need**,
  or • **The parent's illness or disability that limits their ability to care for the child**…
  **Completion of this form does not guarantee eligibility. If you have paperwork that details
  your child's diagnosis, the form may not be required.**"*
  **Why this matters:** it is a **parent-disability** route as well as a child-disability route
  — a disabled parent who is neither working nor in school can still qualify for subsidised
  child care. The web page shows only the four-word phrase "special or social need"; the actual
  test lives in a PDF a family will never open. And the form is **request-only** — you must
  phone to get it; it is not downloadable.
- **Ages:** as published, licensed child care ages; no age stated on the subsidy page itself.
- **Cost / value:** parent portion estimated by the Region's own calculator,
  `http://apps.durham.ca/Applications/Social/SubsidyCalculator`. **"There is no waitlist for
  Child Care Fee Subsidy in the Region of Durham, however waitlists for licensed child care are
  growing."**
- **How to apply:** the four gating questions (need care within 3 months · space already
  secured · confirmed start date · working/school/special-or-social-need · NOA or CCB notice —
  "An NOA/CCB is not required if you are a new immigrant"). Online application is on an
  **external vendor host**: `https://www.missioninc.com/cso/durham/en-ca/`.
- **Contact:** 905-666-6239 · toll-free 1-800-372-1102 · CCEYD accessible-format line
  **1-800-387-0642**.
- **Currency evidence:** supporting PDFs dated **2025-09-01**; Parent Handbook
  `/media/03oghegp/2025-09-01_fee_subsidy_parent_information_handbook_rev01.pdf` (382,839 b,
  real PDF).
- **URLs:** `https://www.durham.ca/living-here/child-care-and-early-years/child-care-fee-help-subsidy/`
  — LOADED-OK (200, 144,620 b).
- **Confidence:** **high.**
- **Already carried?** `grep -i "Special Needs Resourcing" data/` → 3 programme rows + 4 local
  rows exist for other areas; the **Durham fee-subsidy delivery fact is NEW.**

### ⭐ Special Needs Resourcing (SNR) in Durham — FOUR agencies, and durham.ca hides three of them
- **What it is:** the funded stream that puts a resource consultant into a licensed child-care
  setting. Region's words: "The Region of Durham partners with **four agencies**… **All children
  in licensed child care have the right to access special needs resourcing services, at no cost
  to families.**"
- ⚠ **The measured trap, confirmed:** the page renders the first agency and collapses the other
  three plus the OAP-D paragraph into accordions. **All four ARE in the served HTML** — durham.ca
  is Umbraco and ships every accordion panel in the raw body, so `curl --compressed` + grep
  recovers them. A rendered-text or screenshot read would have found one.
- **The four, with the direct contacts — from the Region's own SNR Caregiver Infographic PDF,
  `/media/jvlgd3ve/2026-03-27_snr_caregiver_infographic_final.pdf` (real PDF, 1,012,974 b,
  dated in the filename **2026-03-27**), which the web page does NOT reproduce:**
  | agency | programme | contact |
  |---|---|---|
  | **Resources for Exceptional Children and Youth – Durham (RFECY)** | Early Learning Inclusion Program | **905-427-8862 ext. 357** · info@rfecydurham.com |
  | **The Regional Municipality of Durham itself** | **Children's Developmental and Behavioural Supports (CDBS)** | **905-668-7711 ext. 2829** (web page gives **1-800-387-0642 ext. 2829**) · behaviouralsupports@durham.ca |
  | **Grandview Kids** | Preschool Outreach Program (POP) | **905-728-1673 ext. 4** · Service.Navigation@grandviewkids.ca |
  | **Surrey Place** | Blind-Low Vision Early Intervention Program | **416-925-5141 ext. 2444** |
- **What each actually does** (from the same PDF — this is the part that lets a family pick):
  RFECY = onsite consultation, coaching, **Individual Support Plans**, referrals to SNR
  partners, family resource linkage · CDBS = room or child-specific **behaviour** consultation
  and educator coaching · Grandview POP = communication, fine/gross motor, **sensory
  processing**, activities of daily living; **"Referrals in POP can only be initiated by the
  resource consultant in childcare centres"** (a family cannot self-refer) · Surrey Place =
  transition from home to child care, **children with a diagnosed visual impairment**.
- **Catchment:** "SNR agencies support educators in licensed child care programs **across
  Durham Region**."
- **Cost:** "**at no cost to families**."
- **Confidence:** high.
- **Already carried?** Surrey Place is carried as `loc_surrey_place`, Toronto-scoped — sibling
  finding `04_provlocal.md` §F4 already flags the catchment edit; this is independent
  corroboration **from a dated Region PDF**, which is the stronger currency evidence.

### ⭐ Children's Developmental and Behavioural Supports (CDBS) — a REGION-RUN service parents can enter DIRECTLY
Separating this out, because it is the Region's own programme and the direct-to-parent door is
easy to miss inside the SNR framing:
- **Disability hook, quoted:** *"**If you have a child under the age of seven with a
  developmental disability**, behaviour consultation is offered to support skill development
  and to reduce challenging behaviours."*
- **How to apply:** **Parent Caregiver Referral for Consultation**,
  `https://forms.durham.ca/CSD/CDBS/CDBS-Parent-Caregiver-Referral-for-Consultation` — a
  parent-initiated form, no child-care centre required. (Educator routes are separate: Child
  Care Room Consultation and Child Specific Consultation forms, the latter requiring a
  **Child Specific Consultation Referral Consent Form** uploaded first —
  `/media/aevnkwjt/2026-08-10-child_specific_consultation_referral_consent_form.pdf`.)
- **Ages:** **under 7** for the parent/developmental-disability stream.
- **Cost:** free.
- **Contact:** 1-800-387-0642 ext. 2829 / 905-668-7711 ext. 2829 · behaviouralsupports@durham.ca
- **Currency evidence:** the consent form is dated **2026-08-10** in its filename — eleven days
  before this sweep. Caregiver flyers dated 2025-08.
- **Also published:** free downloadable behaviour tip sheets (Behaviour Basics, Understanding
  Behaviour, Pairing, Encouraging Cooperation, Effective Instructions, Visual Supports,
  First-Then, Tantrums, Aggression, Biting, Reinforcement, Token Boards) and two e-learning
  modules ("Introduction to Behaviour", "Preventing the Storm") — **"created for child care
  educators; however, the information is relevant for all parents and caregivers."**
- **Confidence:** high. **Already carried?** `grep -i "Behavioural Supports" data/` → **0 hits.
  NEW.**

### The PLAY Project — the Region is itself an OAP-Durham delivery partner
- **What it is:** "The Regional Municipality of Durham offers **The PLAY Project**" — one of the
  three caregiver-mediated programmes under the Ontario Autism Program, Durham.
- **Consortium, quoted:** "**The OAP-D is led by Grandview Kids in partnership with The Regional
  Municipality of Durham, Lake Ridge Community Support Services and Resources for Exceptional
  Children and Youth, Durham.**" (This paragraph is HTML-only — inside the collapsed region.)
- **Ages:** "children **up to 48 months** of age who are communicating at a variety of levels,
  from no words up to and including sentences."
- **How to apply:** ⚠ **not self-referral** — "Eligible families are contacted by the Ministry of
  Children, Community and Social Services **by a written invitation** to join a caregiver-
  mediated program."
- **Confidence:** high. Corroborates sibling `04_provlocal.md` §C2 from the Region's side.

---

## SILO 6 — LONG-TERM CARE, ADULT DAY PROGRAMS AND RESPITE

### ⭐ Durham Region Adult Day Programs — $23/day, and the eligibility has NO age bar
- **What it is:** "three Adult Day Programs that provide **supervised therapeutic, social and
  recreational programming** in a safe setting"; "part-of-the-day supervised programming in a
  group setting for **dependent adults**."
- ⚠ **Read the eligibility, not the label.** The programme sits under a `/long-term-care-and-…/`
  URL inside the Region's "Long-Term Care and **Services for Seniors** Division" — but the
  published eligibility names **no age at all**, and one of the three sites is explicitly for
  "adults living with a wide range of **physical and cognitive abilities**." This is the
  seniors-URL trap the finder brief warns about, and it points **into** scope, not out of it.
- **Disability hook, quoted eligibility:** "willing to participate in the program · **able to
  maintain activities of daily living with support and guidance** (example: control of bowel
  and bladder, **transfer with help from 1 person**, maintain hygiene, minimal feeding support
  required) · is able to participate in a group setting **without compromising the safety of
  themselves or others**." Hillsdale Estates "**specializes in programs for adults living with
  dementia**"; the two Lakeview Manor programmes "offer integrated programs for adults living
  with a wide range of physical and cognitive abilities."
- **Explicit caregiver-respite framing:** "The programs also **offer a break for caregivers and
  family members**, so they can enjoy personal time while professional and experienced staff
  care for their loved one."
- **Cost / value:** **"Daily Fee: $23 (Fee includes a hot lunch and snacks during the day.)"**
- **Sites, hours and phones (all Region-published):**
  | site | address | days | phone |
  |---|---|---|---|
  | **Lakeridge Health Port Perry** (Scugog) | 451 Paxton Street, Port Perry | **Tue & Thu** 9:00–15:00 | 705-426-7388 ext. 5327 |
  | **Lakeview Manor** (Beaverton, Brock) | 133 Main Street, Beaverton | **Mon, Wed, Fri** 9:00–15:00 | 705-426-7388 ext. 5327 |
  | **Hillsdale Estates** (Oshawa) | 590 Oshawa Boulevard North, Oshawa | **Mon–Fri** 9:00–15:00 | 905-579-1777 ext. 6318 |
  ⭐ **Two of the three are in north Durham** (Port Perry and Beaverton) — the inverse of every
  other Durham service pattern, where the north is the thinnest-served.
- **How to apply:** ⚠ **not directly to the Region** — "Contact **Ontario Health atHome**
  toll-free at **1-800-263-3877**." (So the DARS/atHome route is the gate even for a
  Region-operated programme.)
- **Currency evidence:** the Hillsdale Estates activity calendar is
  `/media/ymgp5qc3/hde-adp-activity-calendar-list-online-aug-2026.pdf` — **August 2026**.
- **URLs:** `https://www.durham.ca/living-here/long-term-care-and-adult-day-programs/adult-day-programs/`
  — LOADED-OK (200, 153,149 b).
- **Confidence:** **high.**
- **Already carried?** `grep -i "adult day" data/` — no Durham row. **NEW.**

### Region-operated long-term care homes — FOUR today, FIVE from late 2026
The Region owns and operates its homes (a municipal LTC operator, which most areas are not):
| home | address | beds | phone | email |
|---|---|---|---|---|
| **Hillsdale Estates** | 590 Oshawa Blvd N, Oshawa | **300** | 905-579-1777 | hillsdaleestatesinfo@durham.ca |
| **Hillsdale Terraces** | 600 Oshawa Blvd N, Oshawa | **200** | 905-579-3313 | hillsdaleterracesinfo@durham.ca |
| **Fairview Lodge** | Whitby | **198** | 905-668-5851 | fairviewlodgeinfo@durham.ca |
| **Lakeview Manor** | 133 Main St, Beaverton (Brock) | **149**, incl. **one short-stay bed** | 705-426-7388 | lakeviewmanorinfo@durham.ca |
| ⭐ **Seaton Village** | **1550 Alexander Knox Road, Pickering** | **200** | — (under construction) | seatonvillageinfo@durham.ca |
- **Seaton Village, quoted:** "a **new** long-term care home, owned and operated by The Regional
  Municipality of Durham, that is **projected to open in late 2026**. This 200-bed home is
  located in the Seaton community, between Brock Road and Whites Road in Pickering. The home
  has a **dementia-friendly design**, 24/7 nursing care and offers social spaces, a store, hair
  salon, bank, worship centre and fitness area." Named services include **counselling and
  psychosocial support to residents AND caregivers through a Social Worker**.
- **Regulator + accreditation:** "The Ministry's **Fixing Long-Term Care Act (FLTCA), 2021**
  regulates them"; all four accredited by Accreditation Canada.
- **Visiting:** "There are **no restricted visiting hours**"; check with staff for 20:00–07:00.
  An **Essential Caregiver** registration route is named (via each home's receptionist).
- **Rates:** "basic rooms, semi-private rooms and private rooms. **Subsidized rates may be
  offered for basic rooms, based on the resident's annual income.** Accommodation rates are set
  each July by the Ministry of Health and Long-Term Care."
- **How to apply:** Ontario Health atHome – Central East, **310-2222 (no area code)** or
  1-800-263-3877.
- **Currency evidence:** 2026 Continuous Quality Improvement Reports per home
  (`/media/r0ihetfd/…`, `/media/cmce54kf/…`); 2026 divisional newsletters (Issue 2, June 2026);
  LTC Strategic Plan 2023–June 2027 revised **Jan 16 2026**; **Caring Connections Durham**, an
  emotion-based model of care "launching in January 2024 at Lakeview Manor".
- **URLs:** `.../long-term-care-homes/` — LOADED-OK (200, 195,946 b).
- **Confidence:** high. **Already carried?** no Durham LTC rows. **NEW.**

### Respite Care — Region-operated short-stay LTC, and there is only ONE bed
- **What it is:** "The Respite Care program helps families that are caring for elderly relatives
  by providing them with relief through vacation or rest… **Residents typically stay in the home
  for one week to two months.** While in the home, short-stay residents have access to the same
  range of care and services provided to long-stay residents."
- ⚠ **Capacity:** the LTC-homes page states Lakeview Manor's 149 beds are "**including one
  short-stay bed**". So the Region's entire in-region LTC respite capacity is **one bed, in
  Beaverton**. Say that plainly to a family before they plan around it.
- **Cost:** "Respite Care rates are set each July by the Ministry of Health and Long-Term Care."
- **How to apply:** Ontario Health atHome – Central East, **905-430-3308** or 1-800-263-3877.
  (⚠ a third atHome number, distinct from the 310-2222 and 1-833-515-1234 numbers elsewhere.)
- **Ages:** framed as "elderly relatives", but LTC short-stay eligibility is the provincial LTC
  eligibility (18+), not 65+. **Recorded as framing, not as an age rule** — do not assert an
  age bar the Region does not state.
- **Confidence:** high on the facts; **medium** on whether an under-65 adult is admitted in
  practice — unsettled, see the open list.

---

## SILO 1 — ONTARIO WORKS / SOCIAL SERVICES (my own leg; a sub-agent went deeper — see `03_cmsm_sub_ow.md`)

### Ontario Works Additional Benefits (Durham) — eight discretionary categories, ZERO published amounts
- **What it is:** the Service Manager's discretionary/mandatory special-supports layer.
- **Gate, quoted:** "**To receive additional benefits, you must already be an Ontario Works
  client.**" ⚠ That sentence, read literally, **excludes ODSP recipients** from this page's
  benefits — which contradicts the s.59 discretionary-benefits framework everywhere else in
  Ontario. Flagged, not resolved here; the sub-agent's file carries the deeper hunt.
- **The eight categories, verbatim from the accordions (all recovered from raw HTML):**
  1. **Dental** — "Dependent children ages 17 and under are automatically enrolled in the
     **Healthy Smiles Ontario** dental care program. **Adults more than 18 years of age who are
     receiving Ontario Works may qualify for assistance with dental coverage.**"
  2. **Prescription medication** — "coverage for prescription drugs prescribed by an approved
     health care professional."
  3. **Vision** — ⭐ the one hard entitlement on the page: "OHIP covers eye examinations for
     people who are **under 20** or **65 or older**. **If you are between the ages of 20 to 64,
     Ontario Works will cover the costs for routine eye examinations once every 24 months.**"
     Plus "assistance to help pay for your vision care expenses, such as **prescription
     eyeglasses and eyeglass repairs**."
  4. **Diabetic supplies, surgical supplies or dressings** — "If you have a prescription for
     these items **and do not have any other coverage** (e.g. from the Canadian Diabetes
     Association), you may qualify."
  5. **Education** — "registration fees and college/university application fees."
  6. **Recreation subsidy programs** — "**Recreation cards** are available to cover funding for
     recreational activities **through the municipality where you live**." (The Region-side
     confirmation of the municipal recreation layer the `01_municipal` finders swept.)
  7. ⭐ **Travel and transportation for medical purposes** — "If you need transportation funds to
     attend appointments for medical reasons, such as **rehabilitation, routine medical
     appointments, counselling**, etc., you may qualify."
  8. ⭐ **Extended health benefits** — "**If you no longer qualify for Ontario Works**, but you
     require financial support with medical expenses, extended health benefits may be available
     for you." (The post-exit benefit almost nobody knows about.)
- **⚠ WHAT IS ABSENT FROM THE PAGE, and it matters:** **no dollar amounts, no eligibility
  thresholds, no forms, and no route other than "Contact your Ontario Works Caseworker"** —
  that phrase appears in **seven of the eight** panels. There is **no mention of prosthetics or
  orthotics, no ADP co-payment top-up, no funeral or burial, no moving costs, and no hearing
  aids** on this page.
- **URLs:** `https://www.durham.ca/living-here/ontario-works-social-assistance/additional-benefits/`
  — LOADED-OK (200, 141,175 b).
- **Confidence:** **high** that these eight are offered; **the amounts are genuinely
  unpublished** on the public site.

### ⚠ Funeral and burial — the Region names it as a benefit and then links NOWHERE
On `https://www.durham.ca/living-here/ontario-works-social-assistance/` (LOADED-OK, 200,
181,902 b), the "Other government benefits and supports" list contains, as raw HTML:
`<li …>Funeral and burial</li>` — **a bare list item with no anchor**, while **every other item
in that same list is a hyperlink**. There is no funeral or burial page anywhere in durham.ca's
2,407-URL sitemap (`grep -iE 'funeral|burial|bereav|cemeter'` → **zero hits**). A bereaved
Durham family on social assistance is told the benefit exists and given no route to it. Deeper
hunt delegated — see `03_cmsm_sub_ow.md`.

### Ontario Works offices — the per-office EMAIL addresses, which Phase A did not have
| office | address | fax | email | hours |
|---|---|---|---|---|
| Ajax | 140 Commercial Ave, L1S 2H5 | 905-428-7401 | **AjaxOW@durham.ca** | Mon–Fri 8:30–16:30 |
| Oshawa | 200 John St W, Unit C1A, L1J 2B4 | 905-436-7361 | **OshawaOW@durham.ca** | Mon–Fri 8:30–16:30 |
| Uxbridge | 2 Campbell Dr, Unit 301/305, L9P 1H6 | 905-852-4573 | **UxbridgeOW@durham.ca** | **Mon 8:30–16:00 · Thu 8:30–16:30 only** |
| Whitby | 605 Rossland Rd E, L1N 6A3 | 905-666-6218 | **WhitbyOW@durham.ca** | Mon–Fri 8:30–16:30 |
General: 905-666-6239 · toll-free 1-888-721-0622 · **Bell Relay 905-660-6223** · **Interpreter
Language Line 1-800-523-1786**. Provincial intake 1-888-999-1142 (Mon–Fri 8:30–17:00, "will
take approximately one hour"). Temporary Care Assistance / 16-17-year-old intake: 905-666-6239,
toll-free **1-877-678-6333**, Bell Relay **1-800-855-0511**.
**Also published:** a *Client Guide: Using Microsoft Teams for Virtual Meetings*
(`/media/dbwpelkd/using-microsoft-teams-for-virtual-meetings-client-guide-accessible.pdf`) —
Durham OW appointments can be virtual, which matters enormously in Brock/Scugog/Clarington/
Pickering where there is **no OW office at all**.

### ⭐ Community Support outreach — Region OW staff in five community locations, including the north
"Staff are available in community locations… Assist with completion of paperwork and/or
applications where feasible (i.e., referrals to **ID clinics**, online applications, creating
accounts, etc.)."
| municipality named | host site | address | when |
|---|---|---|---|
| Ajax | **Ajax HUB** | 158 Harwood Ave S, Suite 203, Ajax | Tuesdays 13:30–16:30 |
| Oshawa | **Back Door Mission** | 66 Simcoe St S, Oshawa | Mon–Fri 10:00–15:00 |
| **Uxbridge** | The Nourish and Develop Foundation | **16 York Street, Cannington** | 2nd and 4th Monday, 09:00–16:00 (staff rotate) |
| Brock | The Nourish and Develop Foundation | **16 York Street, Cannington** | 2nd and last Monday, 09:00–16:00 |
| Scugog | **Scugog Memorial Public Library** | 231 Water St, Port Perry | every Tuesday 10:00–16:00 |
⚠ **The Uxbridge row gives a CANNINGTON address** — the same site as Brock's, ~35 km from
Uxbridge, with different Mondays. Either a shared north-Durham site labelled by catchment, or a
copy error on the Region's page. **Unresolved; do not ship "Uxbridge outreach is in Uxbridge".**
⭐ Also: this page independently answers `01_municipal_rural_subagent.md`'s open item — **Scugog
Memorial Public Library is live and hosts a weekly Regional social-services counter.**
- **URL:** `.../ontario-works-social-assistance/supports-in-the-community/` — LOADED-OK (200,
  137,292 b). **Confidence:** high.

### Adult Protective Services (APS) — Region-run, and the eligibility is narrower than the name
- **Who runs it:** **Family Services Durham**, a division of the Region. "The Ministry of
  Community and Social Services funds this program. **There is no fee for service.**"
- **Disability hook, quoted:** "These services are for adults who are **age 18 or older with
  diagnosed developmental disabilities**." (Not "any adult needing protection" — the label
  invites that reading.)
- **What you get:** advocacy · help finding resources to meet basic needs · case management ·
  service co-ordination · healthy-living strategies · individual assessment and goal-setting ·
  individual and family education · life-skills development · supportive counselling ·
  information and referral. "We match each person… with an **Adult Protection Service Worker
  (APSW)**… Appointments take place at the **client's home** or at other locations in the
  community." Short- or long-term.
- **How to apply:** ⚠ **not to the Region** — "You must apply with **Developmental Services
  Ontario**… **Call 1-855-277-2121 to apply.**" Any of: the person, family members, physicians,
  or other community agencies can start it.
- **URL:** `https://www.durham.ca/living-here/counselling/adults-with-developmental-disabilities-services/`
  — LOADED-OK (200, 134,039 b). **Confidence:** high.

### ⭐ ID and Benefits Access Hubs (Region of Durham) — and the per-area ID-clinic map
- **What it is:** Region-run mobile hubs that bring Service Canada, banks and tax-filing
  volunteers into one room. "there are more than 40 government credits and benefits that could
  boost your income… To unlock benefits, you need to file your taxes, even if you have low
  income or no income."
- **Disability hook, quoted:** attendees can "Learn about benefits that can boost your income,
  such as… **Disability Benefits**", and can **"Sign up for the new Canadian Dental Care Plan
  (CDCP)… Eligible seniors, children under 18, and **adults with a valid Disability Tax Credit
  certificate** who have received a letter in the mail… can get help at a hub to sign-up for
  this benefit. **Bring your Social Insurance Number and the letter to the hub.**"
  ⭐ For an adult with a DTC certificate this is a staffed, in-person CDCP enrolment desk — a
  genuinely hard task made concrete.
- **Also at a hub:** SIN, Ontario Health Card, Photo Card and Driver's Licence, birth
  certificates; a free RESP opened on-site with a bank present and the **Canada Learning Bond**
  ("Eligible children can receive up to **$2,000**"); free tax filing at some events (CVITP).
- ⭐ **The standing ID-clinic map — different agency in each part of the region:**
  | area | who | when / how |
  |---|---|---|
  | **Whitby, Oshawa, Clarington** | **John Howard Society** offices | last Monday of each month, **08:30–11:00**; bring a completed Birth Certificate application + proof of income |
  | **Ajax, Pickering** | **Community Development Council Durham (CDCD)** | **every Thursday**; book on **905-686-2661 ext. 147** or outreachservices@cdcd.org |
  | **Uxbridge, Scugog, Brock** | **North House** | **year-round** ID replacement, birth certificates and Ontario Photo Cards; service navigator **289-640-1929** or **705-432-8654 ext. 103** |
- **URL:** `https://www.durham.ca/living-here/living-with-low-income/id-and-benefits-access-hubs/`
  — LOADED-OK (200, 161,831 b). **Confidence:** high.
- **Already carried?** `grep -i "North House\|ID and Benefits Access" data/` — no Durham row.
  **NEW**, and North House is again a body based outside Durham (705/289) serving into it.

### ⭐ Community Paramedicine for Long-Term Care (Durham) — found ONLY in the by-law register
Not on the paramedic services page, not in the LTC tree, not in the sitemap's service pages.
It exists as **By-law 014-2022**, adopted **23 February 2022**, in the Region's by-law register
(`https://www.durham.ca/media-manager/media-pages/bylaw/community-paramedicine-for-long-term-care-prgoram/`
— LOADED-OK, 200, 14,002 b; note the Region's own typo "Prgoram" in the slug and title).
Region's description, verbatim: *"A by-law to authorize the Regional Chair and Regional Clerk to
execute an agreement with respect to the **Community Paramedicine for Long-Term Care Program**…
with the Province of Ontario – **Ministry of Long-Term Care** to provide funding for paramedics
and resources to support the **High Intensity Supports at Home Program** to assist **individuals
with high care needs at home or in a community setting**."*
- **Why it matters:** this is a Region-delivered in-home clinical support programme for people
  with high care needs — exactly the class a family caring for someone at home needs — and the
  public Paramedic Services page (LOADED-OK, 143,754 b, full text read) describes **only**
  emergency response, a Tactical Paramedic Unit, a Public Safety Unit, a Peer Support Team,
  contract event coverage and careers. **There is no public-facing page for it at all.**
- **Confidence:** **medium** — the by-law is first-party and dated, but I could not establish
  from Durham sources whether the programme is still running in 2026 or how a family refers in.
  Flagged as unsettled; **do not ship an intake route we do not have.**
- **Method note:** the by-law register is **enumerable** — 813 `media-pages/bylaw/` entries in
  the sitemap. I enumerated it rather than searching it, per the brief's register rule.

### Durham Greener Homes — ⚠ NOT the home-accessibility grant, and worth saying so explicitly
Region-backed retrofit programme (`https://durhamgreenerhomes.ca/`, LOADED-OK 200, 26,603 b;
loan page LOADED-OK 200, 10,943 b; enabling **By-law 2026-001**, adopted **28 January 2026**).
- **What it is:** a **local improvement charge LOAN** — "up to a **$125,000** loan"; "low-interest
  rate of only **2%**"; 15-year fixed repayment; initial disbursement up to 50%.
- ⚠ **Why it is not the grid cell:** "**At least 80 percent of project costs must be for
  energy-efficiency**"; the remaining 20% is limited to "weather resiliency measures (flooding,
  heat, wind)" and water efficiency. **There is no accessibility, mobility, disability or
  low-income stream, and it is a loan, not a grant.** It also requires a pre- and post-retrofit
  EnerGuide evaluation and **"Mandatory participation in case studies"** and **"Mandatory data
  sharing — at least 24 months of energy and utility data"**.
- ⚠ **Municipal exception, Region's own words:** "The Durham Greener Homes Loan Program is
  **currently not available for properties located in the City of Pickering**." Also live:
  a **Brock** free rain-barrel programme, and **Whitby Weather-Ready rebates "up to $5,000"**.
- **Recommendation:** **routing knowledge, not a family row** — but it must be recorded, because
  it is what a Durham search for "home renovation help" will surface, and a caregiver could
  reasonably mistake it for an accessibility grant. **Already carried?** 0 hits. 
- **Confidence:** high.

### ⭐ The Region is itself an MCCSS-funded developmental-services agency — "Adult Community Support Services"
From the **`dsontario.ca/funded-services` county register** (LOADED-OK, 200, 18,337 b), which
publishes MCCSS-funded agencies under 45 county/region headings. Durham's heading is
**"Durham Region:"** and carries **10 entries**, enumerated in full:
Community Living Ajax, Pickering and Whitby · Community Living Durham North ·
**Community Living Oshawa/Clarington** · Durham Association for Family Resources and Support ·
**Karis Disability Services** · **Kerry's Place** · Lake Ridge Community Support Services ·
Ministry of Children, Community and Social Services · Participation House ·
⭐ **"The Regional Municipality of Durham, Adult Community Support Services"**.
- **The find in my silo:** the register names the Region's own service line
  **"Adult Community Support Services"** — a name that appears **nowhere on durham.ca's current
  pages**, where the same service is titled "Adults with Developmental Disabilities - Services"
  and attributed to Family Services Durham. Carry the alias; a family told "call Adult Community
  Support Services" will not find it on durham.ca.
- ⚠ **A CORRECTION I made against myself, both sides quoted.** The register's link is the
  pre-relaunch legacy URL
  `https://www.durham.ca/en/living-here/adults-with-developmental-disabilities---services.aspx`,
  and I first wrote it up as a stale dead pointer. **I then loaded it: HTTP 200, 23,920 bytes,
  and the body really does contain the Adult Protective Services prose (3 matches).** The same
  is true of `.../en/living-here/durham-access-to-social-housing-dash.aspx` (200, 26,862 b, 10
  matches). **Durham's legacy `/en/*.aspx` PAGE URLs still resolve after the relaunch; it is the
  legacy `/en/resources/*.pdf` paths that 404** (measured: the 2025-COW-14 report PDF). Do not
  record a legacy durham.ca page link as dead without loading it.
- **Already carried?** "Adult Community Support Services" → **0 hits in `data/`. NEW alias.**
  Community Living Oshawa/Clarington → 0 in `data/` (4 sibling files mention it); Karis (3) and
  Kerry's Place (18) are already carried.
- **Register currency caveat, per the brief:** a registry is STRONG for existence and catchment,
  **WEAK for currency** — and this one proves it by carrying a URL that 404s.

### ⚠ A NAME COLLISION IN DURHAM THAT WILL PRODUCE WRONG ANSWERS — two different "LEAP"s
Both are live in Durham and they have nothing to do with each other:
- **LEAP = Learning, Earning and Parenting** — the Region's own Ontario Works programme, on
  `https://www.durham.ca/living-here/ontario-works-social-assistance/income-and-employment-supports-division-programming/`
  (LOADED-OK, 200, 141,100 b). Region's words: *"Young and expectant parents **ages 16 to 25**
  are eligible… This program is available if you **do not have your Ontario Secondary School
  Diploma and receive financial assistance through Ontario Works**. LEAP assists participants in
  obtaining their high school diploma; provides parenting support and resources; and help
  finding and preparing for employment."* Delivered by the Region's **Income and Employment
  Supports Division (IESD)** through "our Community Resource Centre, workshops and support
  groups."
- **LEAP = Low-income Energy Assistance Program** — the utility shut-off grant, whose Durham
  intake agent is **Community Development Council Durham** (found by the `01_municipal` finder
  off a Town of Ajax page, and independently confirmed on durham.ca's own
  `/living-here/living-with-low-income/housing-outreach-…/` page, which lists LEAP among the
  utility-arrears routes).
**Both sides quoted above.** Any Durham row or answer using the bare string "LEAP" is
ambiguous; disambiguate on the expansion, not the acronym.
- **Disability hook on the OW LEAP:** ⚠ **none** — it is an OW + no-diploma + age-16-to-25 gate.
  **Routing knowledge, not a family row.** Recorded because of the collision, not for its own
  sake.

### IESD employment routing set (recorded as routing knowledge, no disability gate published)
The Region names these as the Durham job-help set: Agilec · **Centre D'Emploi Francophone De
Durham** · Durham College (Oshawa Community Employment Services) · Durham Region Unemployed
Help Centre · Employment Ontario · Global Experience Ontario · John Howard Society · **META
(Making Employment Transitions Attainable)** · Second Career · Service Canada · VPI Working
Solutions · YMCA Durham Employment and Community Services. Education/upgrading: Archbishop
Anthony Meagher Catholic Continuing Education Centre · Clarington Centre for Individual Studies ·
**Durham Alternative Secondary School (DASS), 16–20** · **Durham Continuing Education (E.A.
Lovell), 21 and older** · Durham College · UOIT.
⚠ **No disability gate is published for any of them on this page** — this corroborates sibling
`04_provlocal_sub1.md`'s finding that only one Durham employment provider carries a real
disability gate, and it corroborates it **from the Service Manager's own side**. Recorded as a
universal service, not an absence.

### ⭐ Two Region-run outreach teams with an explicit mental-health hook (MHOP and PCOP)
Both from `https://www.durham.ca/living-here/housing-and-homelessness/homelessness-supports/homelessness-support-services/`
— LOADED-OK (200, 137,387 b).
- **Mental Health Outreach Program (MHOP)** — "**Family Services Division** provides outreach
  **mental health and addiction counselling**, and service navigation and coordination to
  individuals who are homeless or who are **newly housed and at risk of homelessness**. MHOP
  consists of **two Social Workers** who work with community partners to deliver outreach
  services and support in Durham Region."
- **Primary Care Outreach Program (PCOP)** — "The **Health and Social Services Departments** of
  the Region of Durham partner together… The PCOP team consists of an **Advanced Care Paramedic
  and a Social Worker**. They provide outreach medical care, service navigation and referrals,
  and counselling services to at-risk populations… including those who are homeless/under-housed
  and **struggling with mental health, addictions, and physical health challenges**."
  ⭐ PCOP is the only *public-facing* community-paramedic service I found on durham.ca, and it
  is the counterpart to the by-law-only Community Paramedicine for LTC programme above.
- **Regional Street Outreach Team** — "works on a **24/7 basis**"; connects people to the
  **By-Name List (BNL)** and the **Coordinated Access System**; "encampment wellness and
  relocation supports, referrals to community agencies, **transportation support** and wellness
  checks."
- **Contact for all three:** **Homelesshelp@durham.ca** · **905-668-4113 ext. 5510** ·
  toll-free **1-800-372-1102 ext. 5510** · **311 ext. 5510**.
- **Printables:** *Homelessness Outreach Teams – Contact Information*
  `/media/di2lkjkp/ss-outreach-teams-handout-revised-002.pdf` · *How Can I Help?*
  `/media/uuakmdvn/how-can-i-help-digital.pdf`.
- **Ages / catchment:** not published; "in Durham Region" is the stated catchment.
- **Confidence:** high. **Already carried?** 0 hits in `data/` for any of the three. **NEW.**
- ⚠ Two links on this page still point at legacy `/en/…aspx` paths (the By-Name List resources
  page and the emergency-shelters page) — which, per the correction above, still resolve.

## Swept and deliberately NOT claimed (recorded so a later sweep does not redo them)
- `/living-here/living-with-low-income/disability-tax-credits-and-benefits/` (LOADED-OK, 200,
  143,173 b) — a well-maintained but **entirely federal** routing page: DTC, **Canada Disability
  Benefit** (18–64, DTC-gated, Service Canada), Child Disability Benefit, RDSP + Canada
  Disability Savings Bond ($1,000/yr to $20,000) and Grant ($3,500/yr to $70,000). All already
  carried. **Its one useful contribution is currency**: it carries live 2026-27 CDB re-review
  prose ("Starting in June, Service Canada will review clients' information to confirm they are
  still eligible… must file their tax return before the April 30 deadline"), which shows the
  Region maintains this page. No Durham-specific delivery fact on it.
- `/living-here/emergency-social-services/` (LOADED-OK, 200, 144,080 b) — evacuation and
  reception centres, Canadian Red Cross registration, pets ("No animals, **except for service
  animals**, are permitted in the public areas"). Emergency-management, **no disability hook and
  no benefit**. Out of scope as a row.
- `/living-here/housing-and-homelessness/housing-supports/renters-toolkit/`,
  `/regional-review-panel/`, `/affordable-housing-development/`, `/doing-business/housing/*` —
  landlord/developer/self-help surfaces, no family-facing disability benefit.
- **Water and sewer relief** and the **regional property-tax instrument** were delegated to
  sub-agent 2 and are written up in `03_cmsm_sub_tax.md` — not repeated here.
- **The OW/ODSP discretionary rates, the funeral-and-burial rate, and the
  domiciliary-hostel / residential-care class** were delegated to sub-agent 1 and are written up
  in `03_cmsm_sub_ow.md` — not repeated here.

### ⭐ Transitional Support Program (TSP) — Region-run Intensive Case Management, found only in a news release
Source: `https://www.durham.ca/news/posts/no-one-left-behind-durham-region-s-transitional-support-program-helps-those-in-crisis/`
— LOADED-OK (200, 15,629 b), **dated 10 October 2025**. There is **no service page for the TSP
anywhere in durham.ca's 2,407-URL sitemap.**
- **What it is, Region's words:** "the Region of Durham supports **Intensive Case Management**
  support across the system. The Region's **Transitional Support Program (TSP)** of dedicated
  **case co-ordinators** connect individuals with essential **financial, health, wellness and
  housing resources** through Intensive Case Management."
- **Four named streams:** case management for the **Oshawa Micro-homes** residents to transition
  into permanent housing · a **Veterans Homelessness Program** ("case management for confirmed
  veterans experiencing homelessness in Durham Region") · **By-Name List housing support** ·
  and email intake — "The TSP team responds to inquiries from community members who email
  **HomelessHelp@durham.ca**."
- **How to apply:** the only published route is that email address. No phone, no form, no page.
- **Currency evidence:** dated release; "There are **more than 1,000 people** on Durham Region's
  By-Name List **as of August** [2025]"; "This year, **293 individuals** on the By-Name list have
  moved into housing." (Compare Report #2025-COW-14's "more than 400" — the list roughly
  doubled between the report and the release. Both sides quoted; do not carry one number alone.)
- **Role statement worth carrying verbatim:** "As the **Service System Manager** of local
  homelessness supports, the Region of Durham establishes policies that promote affordable
  housing development; manages social housing; creates local housing and homelessness plans;
  contributes and co-ordinates housing funding; develops and administers housing and
  homelessness programs; and reports on progress."
- **Disability hook:** ⚠ **none published** for the TSP itself. Recorded because Intensive Case
  Management is the mechanism an adult with a cognitive or mental-health disability actually
  reaches housing through in Durham, and because MHOP/PCOP (above) sit alongside it. **Row only
  if a verifier can find a disability gate; otherwise routing knowledge.**
- ⚠ **A stale link inside this 2025 release:** it points at
  `/living-here/ontario-works-social-assistance/homeless-shelters/#abouthomelessness`
  (the `durham.ca/AboutHomelessness` vanity path), which **now returns HTTP 404** — the content
  moved to `/living-here/housing-and-homelessness/homelessness-supports/`. Loaded and confirmed.
- **Confidence:** high on existence and mechanics; medium on current staffing.
- **Already carried?** `grep -i "Transitional Support Program" data/` → **0 hits. NEW.**

### Poverty Response Program (PRP) — announced, not yet a programme
`https://www.durham.ca/news/posts/region-of-durham-to-develop-a-poverty-response-program/`
(LOADED-OK, 200, 14,375 b), **17 October 2024**: "the Regional Municipality of Durham announces
the **creation of a Poverty Response Program**… being developed by Durham Region Social Services
and the Health Department, in collaboration with **Davis Pier Consulting**… **There will be
engagement opportunities… shared publicly when available.**" **No benefit, no intake, no
eligibility.** Recorded as a **forward signal** only — a family cannot apply for anything today,
and this is precisely the kind of announcement that later reads like a live programme. Re-check
at the next freshness pass.

### ⭐⭐ DASH's THREE disability-specific provisions — the highest-value housing find in this modality
All from `https://www.durham.ca/living-here/housing-and-homelessness/housing-supports/durham-access-to-social-housing-dash/`
(LOADED-OK, 200, 145,899 b), **all three inside collapsed accordions** — invisible to a rendered
read of the page.

**(a) Modified Housing Request.** "If you or someone in your household needs a unit with
accessibility features **due to a disability or medical condition**, you can apply through
DASH." Submit the **Medical Request for Modified Unit Application Form**
(`/media/i5mhzntx/modified-unit-application-form.pdf`) completed by a **regulated health care
provider**, with the DASH Waitlist Application. Examples: "Widened doorways · Roll-in showers ·
Lowered counters · **Automatic doors**".
⚠ **A gate the front page does not state:** "**Applicants must be able to live independently,
with or without support.**" And: "Submitting this form **does not guarantee a unit**, but it
helps the Region of Durham assess and **prioritize** your request."

**(b) ⭐ Medical Request for an ADDITIONAL BEDROOM — a provision almost no family knows exists.**
Region's words: "If you or someone in your household needs an **extra bedroom due to a medical
condition or disability**, you can apply through DASH." Form:
`/media/iggbgwkg/medical-request-for-additional-bedroom-application-form.pdf`, completed by a
regulated health care provider. Eligible examples, quoted:
  - "**A spouse needing a separate room due to a chronic condition or disability**"
  - "**A room required to store large medical equipment**"
And the exclusions, quoted — these are the ones that will bite:
  - "Conditions like **snoring or sleep apnea alone don't qualify** unless part of a broader
    medical issue"
  - "**Live-in caregiver requests must include a contract confirming the need for a separate
    room; caregivers with other housing are not eligible**"
  - "The form must clearly explain **why** the extra bedroom is needed to support your
    household's health and well-being."
**Why it matters:** RGI unit size is set by occupancy standards, and an extra bedroom is the
difference between a workable and an unworkable tenancy for a family with medical equipment or
a live-in caregiver. **`grep -i "additional bedroom" data/` → 0 hits. NEW, and it is a
coverage-grid cell we do not currently have for ANY area.**

**(c) Special Priority (SPP) — the legislated fast-track, and its exact terms.** "You may be
eligible for Special Priority on the DASH wait list if: You are or have been a **victim of human
trafficking** · You are **living with someone who is abusing** you or your children · You
**recently stopped living** with someone who was abusing you or your children · Your
**immigration sponsor** is abusing you or your children." Conditions: "**You must be willing to
live apart from this person forever**" and "You must give us **proof of the abuse from someone
that is working with you professionally**. We also need proof that you live with or used to
live with the person who is abusing you." Application package:
`/media/pcum13wz/spp-application-package.pdf`.
⚠ **Read against Report #2025-COW-14's finding** that "most applicants housed from the DASH wait
list are either **seniors or provincially legislated Special Priority applicants**" — SPP is not
a nicety, it is one of the two routes that actually reaches housing in Durham. A disabled adult
who is neither a senior nor an SPP applicant is in the ten-years-or-longer cohort.

**Also on the page:** an **Overhoused** rule (RGI tenants in too-large units "must transfer to a
smaller unit, and will be offered a transfer **before** other applicants on the DASH wait list")
and an **appeal right** — "If you disagree with a decision about your placement on the DASH wait
list, you can appeal to the **Regional Review Panel**"
(`/living-here/housing-and-homelessness/housing-supports/regional-review-panel/`).
**Currency evidence:** a banner announcing "**Coming soon:** A new way to apply and manage your
DASH waitlist application online" — the current login is
`https://apps.durham.ca/applications/social/housingwaitlist/Login.aspx`.

⚠ **One thing I checked rather than asserted.** The site serves the DASH Waitlist Application
PDF under **two different media GUIDs** — `/media/l3glfg1g/…` and `/media/w2lpf2ld/…`. That
looks like a stale-duplicate risk, so I pulled both: **HTTP 200, 342,032 bytes each, identical
MD5 `0235b18b30974a92e500b73dbecf0cb6`.** Same file, duplicated upload. **Not a defect** —
recorded so nobody else spends the calls.

### ⭐⭐ Rent-Geared-to-Income (RGI) in Durham — the full eligibility, and FOUR disability provisions inside it
`https://www.durham.ca/living-here/housing-and-homelessness/housing-supports/community-housing/rent-geared-to-income-housing-rgi/`
— LOADED-OK (200, 144,966 b). Everything below is inside collapsed accordions.
- **What it is:** "Rent-geared-to-income (RGI)… lets you pay about **30 per cent of your income**
  for rent. There are RGI units at **all** social housing providers in Durham Region. Some
  private landlords offer RGI."
- **Basic eligibility, verbatim:** "You are **able to live independently with or without support
  services**. You are **over 16 years old**. You are a Canadian citizen, a permanent resident…
  or a refugee claimant, or you are applying to become a permanent resident. You are not under a
  removal order… You **do not owe money to any social housing provider in Ontario**, or you have
  an agreement to repay… Your income and assets are within the allowable limits."
- ⭐ **Asset limits — and the disability-relevant exclusion:** "you cannot have assets of more
  than **$50,000** if you are a single person or more than **$75,000** if you are a family. Some
  assets are not considered. These include personal items, such as clothing and furniture,
  vehicles, RRSPs, Retirement Income Funds, Life Income Funds, life annuities, and **assets as a
  result of pain and suffering awards**." (That last clause matters enormously to anyone with a
  personal-injury or accident-benefits settlement — it does **not** disqualify them.)
- **Income limits:** "**$64,000** for a one bedroom or bachelor · **$67,000** two bedroom ·
  **$74,000** three bedroom · **$83,500** four or five bedroom. Your income limit applies to the
  **largest unit that you are allowed to move into**, even if you move to a smaller unit."
- ⭐⭐ **Occupancy standards, and THREE grounds for an additional bedroom — one of which is not on
  the DASH page:** "Normally you cannot live in an RGI unit that has more than one bedroom per
  person; spouses are expected to share a bedroom. You cannot normally live in an RGI unit
  smaller than one bedroom for every two people. **You can request an additional bedroom if:**
  you and your spouse are **unable to share a room because of a disability or medical
  condition** · you need an **extension room to store medical or disability-related equipment** ·
  ⭐ **you are disabled and looking for a roommate**."
  The third ground — *disabled and looking for a roommate* — appears **only here**, not on the
  DASH page's additional-bedroom accordion. Read both pages or you will miss it.
- ⭐ **How RGI is calculated, and the ODSP/OW rule:** "RGI is normally about 30 per cent of your
  monthly **adjusted family net income (AFNI)**… the amount on **Line 23600** of your most recent
  income tax return… **If you receive Ontario Works or ODSP, you will normally pay a SET AMOUNT
  of RGI based on the size of your family.**" (So an ODSP household pays a scale rent, not 30%
  of income — a materially different answer.)
- **Governing rules named:** the **Housing Services Act**, the **Durham Social Housing
  Directives** (`/doing-business/housing/resources-for-community-housing-providers/`) and the
  Region's own **RGI Guide** (`/media/ox3jvy0o/rgi-guide.pdf`).
- **Duties that lose you the subsidy:** "You must tell your housing provider **right away** if
  your income or assets change or if someone moves in or out… If you do not tell your housing
  provider right away you could **become ineligible for RGI and have to start paying the full
  market rent**."
- **Transfers:** Application for transfer `/media/jpfdkbyk/application-for-transfer.pdf`, given
  to your housing provider; you go back on the DASH list; "**If you owe arrears for missed rent
  payments, you will not be eligible for a transfer.**"
- **Confidence:** **high** — every figure quoted from the Region's own page.
- **Already carried?** no Durham RGI row in `data/`. **NEW.**

### Coordinated Access + the By-Name List — the Region's single door, with the full Community Access Point map
`https://www.durham.ca/living-here/housing-and-homelessness/homelessness-supports/coordinated-access/`
— LOADED-OK (200, 181,397 b).
- **What it is:** "Durham Region's community-wide approach to connecting individuals experiencing
  or at risk of homelessness with appropriate housing and support services… matched to the right
  supports at the right time." The **By-Name List (BNL)** is "a real-time, up-to-date list of
  individuals known to be experiencing homelessness."
- **How you get on it:** "you can be connected to the following **Community Access Points**, in
  order to complete a **vulnerability assessment** and be added to the Durham Region By-Name
  List." **The Region publishes the full set with addresses and phones** — this is the
  operational map a caregiver actually needs:
  | area | access points |
  |---|---|
  | **Ajax** | Christian Faith Outreach Centre – **Ajax Hub**, 158 Harwood Ave S, 905-619-1918, info.ahub@cfoc.ca · **Durham Youth Services**, 82 Kings Cres, 905-239-9477 · **Community Development Council Durham – Settlement Outreach**, 458 Fairall St Unit 4, 905-686-2661 · **CFOC**, 158 Harwood Ave S, doc@cfoc.ca |
  | **Clarington** | **John Howard Society**, 132 Church St, Bowmanville, 905-623-6814 |
  | ⭐ **North Durham** | **North House**, **B-2 Elgin Park Drive, Uxbridge L9P 0B1** — **289-640-1929 (Uxbridge and Scugog)** or **705-432-8654 (Brock)**, info@northhouse.ca |
  | **Oshawa** | Boys & Girls Club Durham, 433 Eulalie Ave, 905-728-5121 x0 · **Back Door Mission**, 66 Simcoe St S, 905-728-4664 (entrance on **Debwewin Mikan**, formerly Bagot St) · **The Denise House**, 24-hour crisis line **905-728-7311 / 1-800-263-3725** · **The Refuge**, 357 Simcoe St S, 905-404-2420 · **Durham Community Health Centre**, 115 Grassmere Ave, 905-723-0036 · **Cornerstone**, 133 Simcoe St S, 905-433-0254 / 1-844-433-0254 |
  | **Pickering** | **Dedicated Advocacy Resource Services (DARS)**, 1915 Denmar Rd, 289-314-2261 |
  | **Whitby** | **1635 Dundas St E**, 365-885-3173, docintake@cfoc.ca · **Muslim Welfare Centre**, 425 Dundas St E, 905-665-0424 |
  | **Mobile** | PCOP · Durham Region Street Outreach Team · Mental Health Outreach Program |
  ⚠ A second, shorter Community Access Point list further down the same page adds **Community
  Living Durham North** — so CLDN is a BNL access point as well as the north-Durham housing
  outreach agency. Two Region lists, two lengths; carry the union.
- **Documents:** Coordinated Access Guide `/media/wfmd1cjf/durham-region-coordinated-access-guide-2022.pdf` ·
  BNL Intake Checklist `/media/anyfrhhm/hifis-bnl-intake-checklist.pdf` ·
  `/media/hjridvgl/coordinated-access-and-durham-by-name-list.pdf` · a **Built for Zero-Canada**
  milestone confirmation letter `/media/2gzdign4/bfz-ca-confirmation-letter-durham-region.pdf`
  ("we are committed to ending chronic homelessness… **by 2025**" — a dated commitment now past;
  worth re-checking rather than quoting forward).
- **Disability hook:** ⚠ **not published** on this page; the hook is the mobile access points
  (MHOP/PCOP, both mental-health-and-disability-facing) and CLDN's presence in the access-point
  set. Recorded as the intake mechanism, not as a disability programme in itself.
- ⚠⚠ **A live defect on the Region's own page, quoted exactly.** All three Mobile Access Point
  links are written as
  `https://chrome-extension//efaidnbmnnnibpcajpcglclefindmkaj/https:/www.durham.ca/media/di2lkjkp/ss-outreach-teams-handout-revised-002.pdf`
  — someone pasted URLs out of Adobe Acrobat's Chrome extension into the CMS. **Those three
  links are broken for every visitor.** The real file is
  `https://www.durham.ca/media/di2lkjkp/ss-outreach-teams-handout-revised-002.pdf`.
- ⚠ **Naming inconsistency on the Region's own site:** this page calls it "Mental Health Outreach
  Program (**MCOP**)"; the homelessness-support-services page calls it "**MHOP**". Both sides
  quoted; **MHOP** is the expansion-consistent form.
- **Confidence:** high.

### ⭐ Beaverton Heights — the operator is BLUE DOOR, and the terms are NOT a tenancy
`https://www.durham.ca/living-here/housing-and-homelessness/new-transitional-and-supportive-housing-projects/`
— LOADED-OK (200, 160,446 b).
- **What it is:** "a **47-unit** transitional housing residence that provides accommodation and
  access to wraparound services to help promote life stabilization. A new **Community Hub** is
  located at the front of the property to facilitate services and activities for **all residents
  in north Durham**." (So the hub is open to the wider community, not only to residents.)
- ⭐ **Operator (not on any page I read earlier): `https://bluedoor.ca/`.** "**Blue Door** is the
  service operator for the residence. Blue Door provides wraparound supports, including
  **on-site meals in a dining hall**, rental and tenant support and support with life skills
  building, employment services, **mental health and addictions**, and other supports."
  ⚠ **Blue Door is a York-Region-based agency delivering into Durham** — in scope per the brief's
  "bodies serving it from outside it" rule, and it must be said explicitly.
- **Priority access, quoted:** "given to **residents of north Durham** experiencing — or at risk
  of — homelessness, who need extra support to overcome barriers to housing. Barriers… often
  include limited income, employment-related barriers, **past experiences of trauma and/or
  health-related barriers**."
- ⚠⚠ **The terms a family must understand before accepting a place — this is the sharpest thing
  on the page.** "program participants in transitional housing **don't sign a lease**", they sign
  three documents:
  1. **Occupancy Agreement** with the **Durham Regional Local Housing Corporation** — "**up to
     four years**"; covers housing charges, program participation, and "conditions that would
     lead to a **termination of occupancy**. Most occupancy terminations include a **72-hour
     notice**, however, there are terms that would result in an **immediate termination**."
     Includes the **DRLHC Crime-Free Community Housing Policy**, "used at **all DRLHC sites** in
     Durham Region."
  2. **Service Agreement** with Blue Door — "**participation in regular activities such as
     attending case management meetings** with staff."
  3. **Good Neighbour Agreement.**
  "While the program is designed to be supportive… it also **requires participation and holds
  participants accountable** if they are in violation of the agreements signed."
  **Why this matters to this population:** no lease means **no Residential Tenancies Act
  protection** and no Landlord and Tenant Board route — for an adult with a cognitive or
  mental-health disability, a 72-hour or immediate termination is a materially different risk
  from an eviction. State it plainly; do not describe this as "housing" without the caveat.
- **Currency evidence:** Community Liaison Committee minutes dated **Aug 2024, Oct 2024, Jan
  2025, May 2025**, next meeting **17 November 2025**; design won the **2021 Canadian Architect
  Award of Excellence**; runs on solar and electric power.
- **Confidence:** high. **Already carried?** `grep -i "Blue Door\|Beaverton Heights" data/` → no
  Durham row. **NEW.**

### ⚠ CORRECTION to my own earlier block — 1635 Dundas Phase 2 is 104 BEDS, not 70 units
**Both sides quoted.** Report **#2025-COW-14** (the Region's 2025 strategy, read above) says
Phase 2 "will involve renovating the second and third floors of 1635 Dundas into **70 units**,
including single and double occupancy units." The Region's **current service page** says: "On
**January 22, 2026**, the federal government announced a **$40 million** investment, through the
**Affordable Housing Fund**, to support Phase 2… the second and third floors… will become
supportive, transitional housing units, with a total of **104 beds** and wraparound supports…
It will include **addictions recovery, palliative care support for homeless seniors, a medical
clinic**, as well as administrative and service spaces."
**The page is nine months newer than the report and names a funding announcement the report
predates — carry 104 beds and the January 2026 date.** 70 units / 104 beds are also different
units of measure (single and double occupancy), so the two are not necessarily inconsistent.
**Also updated from the page:** the shelter "welcomed the first occupants… on **March 20, 2024**"
and "has provided a safe and supportive environment to **more than 300 unique individuals**. The
occupancy rate has been **at or near capacity since opening**."
Engagement surface: `https://yourvoice.durham.ca/helpaddresshomelessness`.

### Emergency shelters — the Region's own designation statement, and ONE medical-needs stream
`https://www.durham.ca/living-here/housing-and-homelessness/homelessness-supports/shelters-warming-centres-and-cooling-locations/`
— LOADED-OK (200, 27,311 b; a genuinely small durham.ca page, and its content is present).
- ⭐ **The Region's role, verbatim and worth carrying:** "The Region of Durham is **legislated by
  the province of Ontario as a Service System Manager for Housing and Homelessness** and
  **designated by the federal government as the Community Entity**." (That second designation —
  Reaching Home Community Entity — is not stated anywhere else I read.)
- ⭐ **The only medical/disability stream in the Durham shelter set, quoted:** **Cornerstone**,
  133 Simcoe St S, Oshawa, 905-433-0254 / 1-844-433-0254, **40 beds** — criteria: "Single men,
  men with children, couples with children, **seniors with extraordinary medical needs that
  cannot be accommodated in an emergency shelter**, no pets."
- **The rest of the published set:** CFOC – Doors of Compassion, 158 Harwood Ave S, Ajax
  (intake 365-885-3018, site 905-619-2670, **17 beds**, co-ed) · CFOC – Doors of Compassion,
  Sales Pavilion at Ajax Plaza, 27 Station St (intake 365-885-5174, site 289-923-2360) ·
  **Durham Youth Services**, 905-239-9477, **10 beds**, **ages 16–24** · CFOC – Doors of
  Compassion **1635 Dundas Shelter**, Whitby (intake 365-885-3173) · **Muslim Welfare Centre**,
  905-665-0424 / 1-866-666-1115, **45 beds**, "Single women, single women with children (boys
  under 12)".
- ⚠ **Every shelter's criteria line ends "no pets", and NONE of them says anything about service
  animals.** Under the AODA a service animal is not a pet, so the published criteria are almost
  certainly not the operative rule — but the Region publishes nothing either way. **This is an
  unpublished-policy gap, NOT a verified absence**, and it is exactly the kind of line that would
  stop a blind or assistance-dog-using person from calling. Flag for a verifier to phone.
- ⚠ **Two placeholders on a live page:** "Warming Centres — **Information to be provided Winter
  2026**", and the Cooling Locations panel is empty. Cooling locations matter to this population
  (heat intolerance with MS, spinal-cord injury, many medications). **Nothing to carry today;
  re-check seasonally rather than recording an absence.**
- **Also on the page:** the gender-based-violence route — "Call **Victim Services at
  905-721-4226**" or Ontario Works in Whitby at 905-666-6239 during business hours; and the fact
  that "**Shelter programs also act as Community Access Points** to our By-Name List and
  Coordinated Access System."
- **Confidence:** high on what is published.

### Federally-administered community housing in Durham — 13 providers OUTSIDE the DASH list
`.../housing-supports/apply-for-housing/other-community-housing-providers/` — LOADED-OK (200,
135,945 b). The Region's words: these providers "are **not funded by the Region of Durham**. They
keep their own wait lists and may offer market rent units, **subsidized or rent-geared-to-income
(RGI) units**, **units that have been modified for accessibility**. **Contact the federal housing
provider directly to apply.**"
⭐ **Why this is a real find:** a Durham family that applies through DASH and waits is on
**one** list. These 13 keep **separate** lists and some hold modified units — a second, parallel
route that the DASH pages do not surface. Region-published with address and phone:
| municipality | provider | address | phone |
|---|---|---|---|
| Ajax | Frazer Heights Co-op | 1 Hayward Lane | 905-428-6245 |
| Oshawa | Cordova Co-op | 650 Gladfern St | 905-728-8081 |
| Oshawa | Faith Place | 44 William St W | 905-576-8619 |
| Oshawa | Father Lawlor Co-op | 777 Oxford St | 905-576-5048 |
| Oshawa | Harmony Creek Co-op | 800 Rossland Rd E | 905-433-4791 |
| Oshawa | Marion Place | 600 Marion Ave | 905-436-1794 |
| Oshawa | Ormond Woods Co-op | 275 Ormond Dr | 905-436-6075 |
| Oshawa | Oshawa Creek Co-op | 233 Albert St | 905-436-8471 |
| Oshawa | Oshawa Valley Park Co-op | 420 Bristol Cres | 905-571-2370 |
| Oshawa | Rossland Ridge Co-op | 909 Rossland Rd W | 905-432-1567 |
| Whitby | Athol Green Co-op | 250 Dunlop St E | 905-668-9641 |
| Whitby | East Whitby Co-op | 101 Ribblesdale Dr | 905-430-0759 |
| Whitby | Pringle Creek Co-op | 95 Crawforth St | 905-666-2008 |
⚠ **Geographic fact worth stating:** **all 13 are in Ajax, Oshawa or Whitby.** There is **not
one** in Pickering, Clarington, Brock, Scugog or Uxbridge — so this parallel route is
unavailable to half the region, and to all of north Durham.
- **Disability hook:** only the generic "units that have been modified for accessibility"; which
  specific providers hold modified units is **not published**. Recorded as a routing set with an
  explicit unknown, not as 13 disability rows.
- **Confidence:** high on the list; **low** on which hold modified units.

---

## De-duplication check against `data/` — run for every body named above
Per the finder brief, the onboarding de-dup risk is a body already carried under a DIFFERENT
area. `grep -i '<name>' data/programs.csv data/local_resources.csv`, run this session:
| body | hits in `data/` | verdict |
|---|---|---|
| Blue Door | 0 | NEW (York-based, delivers Beaverton Heights in Durham) |
| Cornerstone (Community Association Durham) | 0 | NEW |
| North House | 0 | NEW (serves Uxbridge/Scugog/Brock from outside) |
| Community Development Council Durham | 0 | NEW (also surfaced by `01_municipal`) |
| John Howard Society (Durham) | 0 | NEW |
| Christian Faith Outreach Centre | 0 | NEW |
| Muslim Welfare Centre | 0 | NEW |
| Durham Youth Services | 0 | NEW |
| VHA Home HealthCare | 0 | NEW (Extreme Clean + Durham Hoarding Support) |
| Brain Injury Association of Durham | 0 | NEW |
| Housing Stability Program | 4 (York, Peel, Halton, Hamilton HEF) | **cell carried elsewhere, Durham row NEW** |
| Ontario Renovates / home repair | 5 (Hamilton, Peel, Simcoe, York, MHRTC) | **cell carried elsewhere; Durham appears to have none** |
| Domiciliary / residential care | 3 (incl. `prog_hamilton_rcf_subsidy`, `prog_peel_housing_with_supports`) | **cell carried elsewhere; Durham delegated to `03_cmsm_sub_ow.md`** |
| Canada-Ontario Housing Benefit / COHB | 5 / 4 | programme carried; **Durham delivery fact NEW** |
| Special Needs Resourcing | 3 prog + 4 local | programme carried; **Durham's four agencies NEW** |
| Karis Disability Services | 3 | already carried |
| Kerry's Place | 18 | already carried |
| Surrey Place | carried as `loc_surrey_place` (Toronto-scoped) | **catchment EDIT** — corroborates `04_provlocal.md` §F4 from a dated Region PDF |
| Community Living Oshawa/Clarington | 0 in `data/` (named in 4 sibling files) | NEW; leave to whichever finder claims it |
| "Adult Community Support Services" (the Region's own service-line name) | 0 | **NEW alias** |
| Durham Access to Social Housing (DASH) · Housing Durham · Durham PHB · Transitional Support Program · MHOP · PCOP · Street Outreach · Durham Greener Homes · Adult Day Programs · Beaverton Heights | 0 each | all NEW |

---

## Two silo-6 items my own leg MISSED and sub-agent 1 recovered from a council deck
Source: eSCRIBE **DocumentId 4298** — *"5.3 Community Supports.pdf"*, Health and Social Services
Committee, **3 October 2024**, 18 pp, LOADED-OK. Neither has a page on durham.ca; my sitemap
enumeration therefore could not have found them, and that is a method finding in itself.

### ⭐⭐ Homemakers Program — Region of Durham Social Services
- **What it is:** a Region-run **homemaking** service — the exact class the brief's silo 6 named
  ("any Region-funded community support, adult day programme or **homemaking service**") and the
  one item I would otherwise have recorded as absent.
- **Who runs it:** the Region's **Social Services Department, Community Support Programs** — the
  same unit that runs the Seniors' Safety Advisor (with DRPS OASIS) and the Adult Day Programs.
- **Status of the evidence:** the programme is **named** on the council deck. ⚠ **The eligibility
  and funding slide is a headings-only deck page — the substance is not in its text layer**, so
  neither of us has the eligibility prose, the fee, the age rule or the intake route.
- **Confidence:** **HIGH that a Region-run Homemakers Program exists and is current as of the
  3 October 2024 committee. LOW on every operational detail.** Do **not** ship a row from this
  alone — but do **not** record homemaking as absent in Durham either, which is what a durham.ca
  sweep alone would have produced.
- **Named next step:** the slide image (not the text layer) of DocumentId 4298, or a call to
  Region Social Services on 905-668-7711 / 1-800-372-1102.
- **Already carried?** `grep -i "Homemakers" data/` → no Durham row. **NEW.**

### ⭐ Adult Day Programs — THE AGE QUESTION IS SETTLED, and it is 18+
My own leg found the Region publishes **no age** in the public eligibility list, and flagged the
`/long-term-care-and-adult-day-programs/` URL and the "Services for Seniors Division" framing as a
label trap. The council deck settles it in the Region's own words:
> "supervised social and recreational group programming to **adults over 18 years** with
> Alzheimer's and related dementia … **provides respite and information for caregivers**."
- **So: 18+, explicitly, and explicitly caregiver-respite.** ⚠ Note the deck narrows the *clinical*
  framing to "Alzheimer's and related dementia", while the public page describes the two Lakeview
  Manor sites as "integrated programs for adults living with a **wide range of physical and
  cognitive abilities**." **Both sides quoted; the public page is broader and is the one a family
  will read.** Carry the 18+ figure from the deck and the broader clinical description from the
  page, and do not assert a dementia-only gate.
- **Confidence:** **high** on 18+.
