# 07_browser sub-agent — REGISTRY leg (Waterloo Region, W1)
Model: claude-opus-5. Run 2026-08-21. **IN PROGRESS — re-saved as work proceeds.**

---

## DUNARA HOMES VERDICT

**VERDICT: MERGED/RENAMED INTO — Dunara Homes for Recovery Inc. (Guelph) amalgamated with
Thresholds Homes and Supports Inc. (Kitchener) EFFECTIVE 1 MAY 2020, announced 18 Nov 2020. The
surviving organisation is THRESHOLDS HOMES AND SUPPORTS, and it is alive, Kitchener-headquartered,
and serving Waterloo Region today (site pages modified 2026-08-19 and 2026-08-20).**

### How it was settled — the domain probe was chasing the wrong domain
The previous agent probed `dunara.ca` and `dunarahomes.ca` and got `curl 000` on both. **Neither
domain has ever existed** — Wayback CDX returns **0 rows** for `dunara.ca` and a parse-empty
(no-such-host) for `dunarahomes.ca`, `dunarahomes.com`, `dunara.org`, `dunarahome.ca` and
`dunarahomesforrecovery.ca`. The real domain was **`dunara.com`** (a `.com`, not a `.ca`).

- `https://web.archive.org/cdx/search/cdx?url=dunara.com&matchType=domain&…` → **2,000 rows**,
  earliest capture **2006-03-24**, content captures by year:
  2006(2) 2007(6) 2008(2) 2011(24) 2012(8) 2013(41) 2014(32) 2015(85) 2016(182) 2017(54) 2018(75)
  **2019(1,322) 2020(148)** — then **2021(3) 2022(3) 2023(3) 2024(7) 2025(3), all of them `301`s
  or `404`s on `robots.txt`/`favicon.ico`.**
- **Last successful content capture: `20200815112603` → `https://dunara.com/events/friday-music-group-2019-10-25/` (200).**
  Every root capture from `20210323194550` onward is a **301**. The site stopped being a site in
  the autumn of 2020 — which matches the announcement date exactly.
- **The 301 resolves to the successor and names the merger in its own URL.**
  `curl -sL http://www.dunara.com/` today follows to
  `https://www.thresholdssupports.ca/blog/guelph-and-waterloo-region-mental-health-charities-merge/`.
  That path now **404s** on the live site (Thresholds relaunched on WordPress ~Oct 2025 — asset
  paths are `/wp-content/uploads/2025/10/`), **but the 404 page's AIOSEO JSON-LD still echoes the
  requested URL**, which is how the redirect target was recovered. Per the brief, a 404 after a
  relaunch means "URL moved", not "program ended" — and Wayback has the article.
- **The announcement itself, read in full** —
  `https://web.archive.org/web/20220625075702id_/https://www.thresholdssupports.ca/blog/guelph-and-waterloo-region-mental-health-charities-merge/`
  **LOADED-OK (200, 11,295 b)**, article dated **November 18, 2020**:
  > *"**Dunara Homes for Recovery of Guelph and Thresholds Homes and Supports Inc. have announced
  > an amalgamation of the two charities effective May 1, 2020**, the board of directors of both
  > organizations announced today. The newly merged organization will operate as Thresholds Homes
  > and Supports."*
  > *"Dunara Homes for Recovery supports the **Guelph-Wellington communities** with residential
  > rehabilitation programming for individuals living with significant mental health diagnoses. The
  > organization has **operated in Guelph for 35 years**."*
  > *"**The Dunara Homes residential property on Dean Avenue in Guelph will be renamed Dunara
  > House** to honour the legacy of the original charity."*
  > *"There will be **no disruption or change in service** for the clients of either organization."*
  > Executive Director quoted: **Lisa Voll-Leggo** (Thresholds); Dunara's ED **Yvonne Bowes**
  > "elected to pursue new opportunities once the transition is complete."
- **Successor is live and current.** `https://www.thresholdssupports.ca/wp-json/wp/v2/pages?per_page=100`
  **LOADED-OK (200)** → 30 pages, most recent `modified` values **2026-08-20** (Recreation and
  Wellness), **2026-08-19** (Crisis Support), **2026-08-12** (Home; Client Feedback Form),
  2026-08-11, 2026-07-27, 2026-07-13, 2026-07-10 (*2025 Impact Report*). This is a first-party
  dated artifact, not a registry echo.

### The scope consequence, stated plainly
**Dunara itself was never a Waterloo Region body** — it was Guelph/Wellington, and the archived
`dunara.com` document paths confirm it (`/gov/Wellington%20Duffering%20Homes%20Agreement%20Multi%20Sector%20SAA%20CMHA%20FINAL%202009.pdf`).
So CMHA WW's supportive-housing partner list, which `06_snowball_subA` correctly read as
**Wellington-only**, is corroborated from a second direction: its third partner was a Guelph
charity. **The Waterloo value in this thread is the SUCCESSOR, not the deceased.** Thresholds is
Kitchener-headquartered and explicitly serves Waterloo Region; it is not carried in `data/`; and
three of its programmes are Waterloo-tagged on its own live pages. Those are written up as
candidates below.

- **`grep -ic "Dunara" data/local_resources.csv data/programs.csv` → 0 / 0.** No dissolution row
  to write and no stale row to correct. Recorded so nobody re-sweeps it.
- **`grep -ic "Thresholds" data/…` → 0 / 15 — but all 15 are the COMMON NOUN**
  ("income thresholds", "thresholds and rates with the City", "thresholds (York Catholic District
  School Board)"). Verified by `grep -io "thresholds[^,\"]\{0,40\}" | sort -u`. **The organisation
  Thresholds Homes and Supports is NOT carried. NEW.**

---

## WELLESLEY HOSPICE VERDICT

_(pending — in progress)_

---

## CANDIDATES

### Thresholds Homes and Supports — Crisis Stabilization Beds Program
- **What it is:** A voluntary, non-medical short-stay bed programme with 24-hour supportive care for
  adults in mental-health crisis, offered as an alternative to a hospital emergency room.
- **Who runs it:** Thresholds Homes and Supports Inc. (charity; Charitable Registration Number
  **130399801RR0001**) — the amalgamated Thresholds + Dunara entity. Provincially funded.
- **Which municipality:** **Kitchener** (site: 298 Lawrence Avenue, at the rear of the property).
- **Catchment:** the page tags the programme **"Waterloo Region"**; eligibility says individuals who
  *"are in the **Region of Waterloo or County of Wellington**."*
- **Disability hook (quoted):** *"offers voluntary and non-medical short terms stays with 24-hour
  supportive care for those in crisis… serves as an alternate to a hospital emergency room for
  people who are able to keep themselves and others safe"*; eligibility: *"are experiencing a
  **mental health and/or psychosocial crisis**"*; *"are able to maintain safety of self and others
  (in a congregate setting)."*
- **Ages:** *"are **18 years of age and older**."* (In-scope band 18–65; over-65s also served but
  the programme is not seniors-only.)
- **Cost / value:** no fee published. Average stay ~5 days: *"The average length of stay is
  approximately five (5) days."* Same-day admission: *"they can be admitted on the same day."*
- **How to apply:** *"Individuals or referring partners can complete a **telephone screening by
  calling (519) 579-0751**."* Self-referral is explicitly permitted.
- **URLs:** parent `https://www.thresholdssupports.ca/programsandservices/` **LOADED-OK** (200,
  80,152 b) · child `https://www.thresholdssupports.ca/crisissupport/` **LOADED-OK** (200,
  84,242 b).
- **Contact:** 519-579-0751 (programme screening line, from `/crisissupport/`); head office Unit 2A,
  236 Victoria Street North, Kitchener ON N2H 5C8, 519-742-3191, fax 519-742-5232,
  info@thresholdssupports.ca (footer, every page).
- **Currency evidence:** `/crisissupport/` `modified` **2026-08-19** via `wp-json` — two days ago.
- **Confidence:** **high.**
- **Modality + provenance:** the Dunara registry chase — `dunara.com` 301 → thresholdssupports.ca →
  `wp-json` page enumeration. No web search used.
- **Already carried?** No — `grep` result above; the org is absent from `data/`.

### Thresholds Homes and Supports — HSS | Housing Support Services ⚠⚠ CARRIES A DEVELOPMENTAL-DISABILITY EXCLUSION
- **What it is:** Affordable housing (independent units or staffed shared homes) with personalised
  mental-health support, from weekly check-ins to nursing support.
- **Who runs it:** Thresholds Homes and Supports Inc. (charity, provincially funded).
- **Which municipalities:** Kitchener-based; the page tags HSS **"Guelph Wellington · Waterloo
  Region · Dufferin Caledon"** — a three-area catchment.
- **Catchment:** in the source's words, clients must *"live in the area where the program is being
  provided or have a plan to move there."*
- **Disability hook (quoted) — AND THE EXCLUSION, WHICH IS THE POINT:**
  > *"have a primary diagnosis or clinical impression of one or more of the following serious and
  > persistent mental health illnesses for at least two years: Schizophrenia spectrum or other
  > psychotic disorders · Bipolar or related disorders · Anxiety or Depressive disorders"*
  > *"meet at least 3 of the 5 categories of functional disability, as a result of mental illness
  > **not primarily relating an to acquired brain injury or developmental disability**"* (sic —
  > the grammatical slip is the source's).

  ⚠ **This is the brief's test-4 trap live in Waterloo: a supportive-housing programme that looks
  ideal for this population EXCLUDES acquired brain injury and developmental disability as a
  primary cause.** A caregiver of an adult with a developmental disability must not be routed here.
  The exclusion is invisible from the title, the URL and the first two screens of the page.
- **Ages:** *"be **18 years of age or older**."* Also *"voluntarily agree to enter the program"* and
  *"be able to live safely in community with available supports."*
- **Cost / value:** "affordable housing" — no rent scale published on the page.
- **How to apply:** *"Referrals for this program are made through **1-844-HERE247
  (1-844-437-3247)**"*; a downloadable **HSS referral package** is linked on the page.
- **URLs:** `https://www.thresholdssupports.ca/housingsupport/` **LOADED-OK** (200, 87,153 b);
  parent `/programsandservices/` **LOADED-OK**.
- **Contact:** Here 24/7 1-844-437-3247 for referral; head office as above.
- **Currency evidence:** page `modified` **2026-07-06** (`wp-json`); org-wide *2025 Impact Report*
  page modified 2026-07-10; site states *"works with 885 clients."*
- **Confidence:** **high** for existence and eligibility; the exclusion clause is quoted verbatim.
- **Modality + provenance:** as above.
- **Already carried?** No.

### Thresholds Homes and Supports — ENP | Extraordinary Needs Program
- **What it is:** A fully staffed shared-residence programme that moves people with complex mental
  health and other needs **out of hospital** (Alternate Level of Care) into a long-term home.
- **Who runs it:** Thresholds Homes and Supports Inc.
- **Which municipality:** *"THS's dedicated ENP homes are located in **Kitchener** or Guelph."*
  Tagged **"Guelph Wellington · Waterloo Region."**
- **Catchment:** Waterloo Region and Guelph-Wellington (page tags + general criteria: live in the
  area or have a plan to move there).
- **Disability hook (quoted):** *"live with a **mental illness and/or addiction**; have complex
  issues, including but not limited to: **acquired brain injury, dual diagnosis, concurrent
  disorder, difficult to support behaviour, fluctuating needs, and complex medical needs**"*.
  ⚠ **Note the inversion against HSS:** ABI and dual diagnosis are EXCLUDED from HSS and are
  EXPLICITLY IN for ENP. Two programmes on the same agency's site, opposite on the same axis.
  Its own exclusion: *"have primary barrier(s) to housing stability that are **not related to a
  diagnosis of dementia or a physical disability or an acute medical condition**."*
- **Ages:** 18+ (general criteria at the top of the page).
- **Cost / value:** not published.
- **How to apply:** referral package by post/fax/email to **Amber Krulicki, Team Lead**,
  519-742-3191 ext. 1471, fax 519-742-5232, **akrulicki@thresholdssupports.ca** — a named-person
  route, not a central line. Requires the person to be *"currently in hospital and designated
  Alternate Level of Care (ALC) and/or has had 6+ hospital admissions."*
- **URLs:** `https://www.thresholdssupports.ca/housingsupport/` **LOADED-OK** (200).
- **Contact:** as above, from `/housingsupport/`.
- **Currency evidence:** page `modified` **2026-07-06**.
- **Confidence:** **high.**
- **Modality + provenance:** as above.
- **Already carried?** No.

### Thresholds Homes and Supports — CHO | Community Homes for Opportunities
- **What it is:** Administrative, advocacy and recreational oversight for residents of privately
  owned, Ministry-funded shared homes — Thresholds holds the funding and acts as the resident's
  advocate on meal quality, standards and housing concerns.
- **Who runs it:** Thresholds Homes and Supports Inc., on Ministry funding.
- **Which municipality:** tagged **"Waterloo Region"** only (not Guelph-Wellington).
- **Catchment:** Waterloo Region; general criteria require living in the service area or planning to
  move there.
- **Disability hook (quoted):** *"provides administrative, advocacy, and recreational support for
  individuals experiencing mental health issues and living in select privately owned and Ministry
  funded affordable shared homes"*; eligibility: *"have **diagnosed severe and persistent mental
  illness**, are compliant with prescribed medication and follow-up; **do not require complex care
  normally associated with Long-Term Care facilities**; do not have a history of behaviour that
  poses a serious fire hazard."*
- **Ages:** 18+.
- **Cost / value:** not published (the homes are privately owned and Ministry-funded).
- **How to apply:** *"Referrals for this program are made through **1-844-HERE247
  (1-844-437-3247)**."* CHO referral package downloadable from the page.
- **URLs:** `https://www.thresholdssupports.ca/housingsupport/` **LOADED-OK** (200).
- **Contact:** Here 24/7; head office as above.
- **Currency evidence:** page `modified` **2026-07-06**.
- **Confidence:** **high.**
- **Modality + provenance:** as above.
- **Already carried?** No.

### Thresholds Homes and Supports — FACTT / ACTT (Community Treatment Teams)
- **What it is:** Two multidisciplinary community treatment teams — Flexible ACT (1–3 contacts a
  week) and ACT (daily) — with social work, housing support, substance-use treatment, occupational
  therapy, nursing and psychiatry.
- **Who runs it:** Thresholds Homes and Supports Inc.
- **Which municipalities:** Kitchener-Waterloo and Cambridge (the 2020 announcement names
  *"Kitchener-Waterloo, Cambridge, and Guelph"*), plus Guelph-Wellington.
- **Catchment (quoted):** *"live in the **Waterloo Region or Guelph-Wellington** or have a plan to
  move there."*
- **Disability hook (quoted):** *"have a **primary psychotic disorder, bipolar disorder, or severe
  treatment resistant depression/anxiety**"*, plus *"high service needs, such as: high use of
  hospital, crisis, or emergency services · involvement with the criminal justice system"* and
  *"have **not had success with lower intensity services**."*
- **Ages:** *"are 18 years of age or older."*
- **Cost / value:** free (provincially funded clinical service); not stated as a fee.
- **How to apply:** *"Referrals for this program are made through **1-844-HERE247
  (1-844-437-3247)**"*; FACTT/ACTT referral package downloadable.
- **URLs:** `https://www.thresholdssupports.ca/communitysupport/` **LOADED-OK** (200, 82,575 b).
- **Contact:** Here 24/7 1-844-437-3247; head office as above.
- **Currency evidence:** `/communitysupport/` `modified` **2026-04-21**; org membership stated in
  the live footer: *"Proud member of the **Cambridge North Dumfries OHT, Guelph Wellington OHT, and
  KW4 OHT**"* — three Ontario Health Teams, two of them Waterloo Region.
- **Confidence:** **high** for existence/eligibility; **medium** on whether ACT teams are worth a
  row versus routing knowledge (they are clinician-referred, not family-applied).
- **Modality + provenance:** as above.
- **Already carried?** No.

### Thresholds Homes and Supports — Recreation and Wellness (client-only)
- **What it is:** A monthly programme of outings, trips, music therapy and gardening groups for
  Thresholds clients, published as a dated activities calendar.
- **Who runs it:** Thresholds Homes and Supports Inc.
- **Which municipality:** Kitchener-based, delivered across the agency's homes.
- **Catchment:** Thresholds clients only — *"options that are available to every client in the
  organization, as well as home-specific programming."*
- **Disability hook (quoted):** *"As part of our role to improve the quality of life and mental
  health of our clients, we are pleased to offer a variety of recreation and wellness programming."*
- **Ages:** adult clients (18+).
- **Cost / value:** free to clients. Includes **Camp Ki-Wi-Y** attendance (client testimonial on the
  page).
- **How to apply:** not open to the public — *"Clients who provide their email address to THS will
  receive our monthly activities calendar, or clients can ask their worker."*
- **URLs:** `https://www.thresholdssupports.ca/recreationandwellness/` **LOADED-OK** (200,
  82,787 b).
- **Contact:** via primary worker; head office 519-742-3191.
- **Currency evidence:** the strongest on the site — page `modified` **2026-08-20 (yesterday)** and
  it links an **August** and a **September Recreation and Wellness Calendar**.
- **Confidence:** **medium** — real and current, but **client-gated**, so it is a reason-to-engage
  detail rather than a standalone family-facing row.
- **Modality + provenance:** as above.
- **Already carried?** No.

### ⚠ Recorded but OUT of scope — Thresholds Warming Centre (Kitchener)
298 Lawrence Avenue, Kitchener, front of the property; *"open to anyone needing a warm place to
spend the night… daily throughout the winter season from 7 pm to 7 am"*; eligibility is only
*"18 years of age and older"* and *"live in the Region of Waterloo"*; call First Connect
519-624-9133 or the centre 519-579-5009, walk-ins welcome. **No disability hook in the eligibility
prose** — generic homelessness response. Under the scope rule this is routing knowledge, not a row.
Recorded so no one re-sweeps it. (Source `/crisissupport/`, `modified` 2026-08-19.)

### ⚠ Recorded but OUT of Waterloo — Thresholds Transitional Housing
*"Our only transitional housing site currently is located in **Guelph**"*; referrals via
**Wellington County's Housing Stability Department's Housing Stability Working Group**; eligibility
requires being *"chronically homeless"* and *"registered on the by-name data."* Wellington, not
Waterloo. Recorded so no one re-sweeps it. (Source `/housingsupport/`.)
