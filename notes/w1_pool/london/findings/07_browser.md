# London / Middlesex — 07_browser findings
Modality: `07_browser` (real browser, Opus). **Only browser finder in this area.**
Status: IN PROGRESS — written early per brief rule, re-saved as work proceeds.

## KEY METHOD RESULT (closes a deferred item)
**`london.ca` 403 is USER-AGENT GATED, CONFIRMED — and it is now fully open to us.**
Loaded `https://london.ca` in a real browser: HTTP 200, title `Home | City of London`, full body.
The whole of london.ca is therefore reachable. Better still, **same-origin `fetch()` executed from
inside the london.ca page clears the Akamai edge WAF on every path** (the WAF filters on client
fingerprint, not path), so the site is enumerable at near-zero cost.
- Platform: **Drupal** (`Simple XML Sitemap` module).
- `/sitemap.xml` = a sitemap INDEX with 2 pages -> **3,568 URLs enumerated** (brief predicted ~3,570 ✅).
- `/robots.txt` 200, 2,515 bytes.
- `/wp-json/` **403** (Akamai "Access Denied", 375 bytes) — expected, it is not WordPress.
- `/media/1/download` **404 carrying 198,514 bytes of Drupal chrome** — a live instance of the
  brief's "true 404 with 34–157 KB of chrome" trap. A byte-floor check would have passed it.

---

## Candidates

### Ontario Renovates — Home Repair & Accessibility Funding (City of London)
- **What it is:** A forgivable loan of up to $25,000 for home repairs and/or accessibility modifications for low-to-moderate-income homeowners who are seniors 60+ **or persons with disabilities**; if approved for accessibility modifications **the first $5,000 is an outright grant**.
- **Who runs it:** City of London (Housing Services) — the Service Manager; federal/provincially funded. Tier: municipal / provincially-funded-locally-delivered.
- **Which municipality/municipalities:** City of London **AND all of Middlesex County** — this single row covers both halves of the service area.
- **Catchment (source's words):** "The property must be the sole and principal residence located **within London or Middlesex County**."
- **Disability hook (quoted):** "provide financial assistance to low-to-moderate income seniors aged 60 or older **and individuals with disabilities** to increase accessibility and/or complete essential repairs in their home." Eligibility criteria: "Seniors aged 60 or older **and/or persons with disabilities**." Eligible accessibility modifications: "Ramps, Fire alarms, Chair and bath lifts, Handrails, Grab bars, Raised toilets, Levered handles, Accessible shower stalls, Personal emergency response systems, Height adjustable countertops." Note: "Additional documentation, such as a **medical form**, may be requested for accessibility modification eligibility assessment."
- **Ages:** No lower age bound on the disability stream (the 60+ bound applies to the SENIORS stream only — a disabled homeowner of any adult age qualifies). In scope 0–65.
- **Cost / value:** "A one-time 10-year forgivable loan up to $25,000 for home repairs and/or accessibility modifications. If approved for accessibility modifications, the first $5,000 is a one-time grant."
- **⚠ READ FOR EXCLUSIONS (per brief test 4).** Verbatim ineligible list includes: work started or completed before approval; construction without permits; cosmetic renovations; landscaping/maintenance/solar; central air conditioning; **"Accessibility modifications to commercial or non-residential properties"**; **"Supportive care, nursing care or therapeutic equipment"**; **"Projects receiving funding from the Ministry of Health, Ministry of Community and Social Services, or other capital support programs"** (⚠ this is a real interaction — an ADP- or MCCSS-funded item is EXCLUDED here); "Community or Social Housing as defined under the Housing Services Act 2011"; previous Ontario Renovates recipients; prior Affordable Housing Program / Off-Reserve Aboriginal Housing (Trust) recipients.
- **Other hard gates:** "Annual gross household income at or below $95,000 (based on previous year Notice of Assessment line 15000)"; "Total household liquid assets at or below $30,000 (including TFSA's, GIC's, bonds, mutual funds, savings accounts)"; "**Property tax assessment value at or below $320,000** (not fair market value/resale value)"; mortgage and property taxes up to date; insurance in place for the full value.
- **How to apply:** 2026 Application Package (a "2026 Homeowner Application" document is linked on the page). Requires 3 estimates, photos, 2025 CRA Notice of Assessment, property tax assessment, photo ID for all homeowners, liquid-asset list for household members 18+. "Applications are processed on a first-come, first-served basis until funds are depleted."
- **URLs:** parent `https://london.ca/living-london/building-renovating/home-repair-accessibility-funding` — **LOADED-OK (200, full body read in-browser)**. Child: "2026 Homeowner Application" document link on the same page (Drupal media node) — to pin.
- **Contact:** `housingprograms@london.ca`, **519-661-2489 x 7831** — both taken from the page above.
- **Currency evidence:** the page's own live banner "**Ontario Renovates Now accepting applications for 2026!**", and it asks for a **2025** CRA Notice of Assessment. Corroborated by a second, independent london.ca page in the sitemap: `/newsroom/applications-now-open-2026-ontario-renovates-home-repair-accessibility-funding`.
- **Confidence:** HIGH — six tests all met, dated, first-party, disability hook explicit, exclusions read.
- **Modality + provenance:** `07_browser`. Found by enumerating london.ca's Drupal sitemap (3,568 URLs) from inside the page, keyword-filtering, then in-page `fetch()` of the page body.
- **Already carried?** `grep -i 'renovates' data/local_resources.csv data/programs.csv` → **5 rows, NONE of them London/Middlesex**: `prog_hamilton_ontario_renovates_pwd`, `prog_peel_renovates`, `prog_york_home_repair_program`, `prog_simcoe_ontario_renovates`, and a mention in `loc_county_simcoe_social`. **NEW — and note it is a DIFFERENT Service Manager, not a catchment extension of a carried row.**

### Financial Assistance for Program Activity Fees — City of London recreation (Council Policy CPOL.-140(b)-200)
- **What it is:** A council-policy fee-assistance system that pays up to $300 per person per 12 months toward City of London recreation and sport registration fees, memberships, pass plans and admissions — and explicitly toward **assistive devices and related supports**.
- **Who runs it:** City of London — Service Area Lead: **Director, Recreation and Sport**. Tier: municipal.
- **Which municipality:** City of London.
- **Catchment (source's words):** "London residents who consider themselves or their families unable to pay the full registration fee can apply for financial assistance (self-declaration)."
- **Disability hook (quoted):** the applicability clause — "This policy provides financial assistance with the cost of registration fees, identified program materials, supplies and equipment costs, **assistive devices and related supports**." Plus clause 4.11, which begins "Applicants currently receiving Ontario Works (OW) or **Ontario Disability Support Program (ODSP)** benefits are …" (⏳ TAIL TRUNCATED IN MY FIRST READ — being resolved; this is almost certainly an auto-qualification and is the strongest hook on the row).
- **Ages:** not age-gated in the policy text.
- **Cost / value:** "Financial assistance is limited to a maximum value of **$300 per individual per 12 month period** (from date of approval)." Amount is scaled by "a policy fee schedule based on Statistics Canada's Low-Income Cut Offs (LICO)".
- **How to apply:** "Requests to determine eligibility for financial assistance can be made in person, by telephone, mail or email. In person requests can be made at **any Recreation Customer Service counter** during regular business hours." Documents: ID for each eligible family member, proof of family income, proof of residency. Note the privacy line: "No supporting documentation is copied or retained, and application documents are maintained securely for 1 year after which point they are destroyed."
- **⭐ APPEAL RIGHT (rare and answer-changing):** "4.10 All applicants are to be advised at the time of the request that **an appeal process exists** and of the terms of the process (see Appeal Process)." ⏳ Appeal terms being extracted.
- **URLs:** `https://london.ca/council-policies/financial-assistance-program-activity-fees` — **LOADED-OK (200, in-browser)**. Applies to programs booked through "PlayYourWay Online".
- **Currency evidence:** dated legislative history on the page — "Enacted September 19, 2017 (By-law No. CPOL.-140-392); Amended June 26, 2018 (CPOL.-291-282); Amended August 10, 2021 (CPOL.-140(a)-250); Amended By-law CPOL.-140(b)-200. **Last Review Date: July 25, 2023**."
- **Confidence:** HIGH on existence/terms; MEDIUM pending the 4.11 tail + appeal terms.
- **Modality + provenance:** `07_browser`, via the london.ca Drupal sitemap enumeration.
- **Already carried?** `grep` → no London recreation fee-assistance row. **NEW.**

### Income Related Transit Pass Program (City of London)
- **What it is:** A subsidised monthly London Transit bus pass at a flat $72/month for low-income London residents 18+.
- **Who runs it:** City of London — Social Services / **Discretionary Benefits**. Tier: municipal.
- **Which municipality:** City of London (London Transit Commission service area).
- **Catchment (source's words):** must "Be a resident of London".
- **Disability hook:** ⚠ MEDIUM AND HONEST — the eligibility prose is **income-only** ("Have a current income below the 'Low Income Cut Off After Tax'"). The disability door is indirect: accepted income verification is listed as "**Statement of Assistance**" (the OW/ODSP document), and the program is administered by the same **Discretionary Benefits** desk at 519-661-5910 that serves ODSP/OW recipients. ⏳ Whether ODSP receipt auto-qualifies is NOT stated on this page and is unresolved.
- **Ages:** "Be 18 years of age of older. Seniors with low-income will be eligible to purchase a subsidized transit pass through this program." (18+ — in scope to 65.)
- **Cost / value:** "If you are eligible for the program, your monthly bus pass will be **$72 per month**."
- **How to apply:** online (encouraged, with a login to review an existing application); or printable application mailed/delivered to Social Services drop boxes. "If you would like an application mailed to you or need assistance filling out your application, please call **519-661-5910**."
- **Contact + addresses (all from the page):** Discretionary Benefits **519-661-5910**. Drop boxes: Citi Plaza, 355 Wellington St Suite 248, 2nd Floor South Wing, N6A 3N7 · Social Services London East, 1835 Dundas St Unit 1, tel 519-661-4520 · Social Services Northland Mall, 1275 Highbury Ave N (at Huron St), N5Y 1A8, tel 519-661-4520 · Social Services Westmount Shopping Centre, 785 Wonderland Rd S, N6K 1M6, tel 519-661-4520 · South London Community Centre, 1119 Jalna Blvd, N6E 3B3.
- **Purchase locations + hours (from the page):** City Hall, 300 Dufferin Ave, Mon–Fri 8:30–4:30 · Citi Plaza, Mon–Fri 8:30–4:30 · Canada Games Aquatic Centre, 1045 Wonderland Rd N, Mon–Fri 8–8, Sat/Sun 12–5 · East Lions Community Centre, 1731 Churchill Ave, daily 8–8 · South London Community Centre, 1119 Jalna Blvd, Mon–Fri 8:30–4:30 · North London Optimist Community Centre, 1345 Cheapside St, daily 8–9.
- **Currency evidence:** live application portal with login; a companion live application node at `london.ca/application/transit-subsidy`.
- **Confidence:** HIGH on the program; **MEDIUM on in-scope status** pending the ODSP-auto-qualification question.
- **Modality + provenance:** `07_browser`, london.ca sitemap enumeration.
- **Already carried?** `grep -i 'income related transit'` → 0 hits. **NEW.**

## Also surfaced from the sitemap, pending read
- `/living-london/community-services/homeless-prevention-housing/directory-affordable-supportive` — a City directory of **affordable + supportive** housing.
- `/living-london/community-services/homeless-prevention-housing/community-housing` + `/community-housing/frequently-asked` — where "special needs housing" eligibility should sit.
- `/living-london/community-services/homeless-prevention-housing/coordinated-access` and `/coordinated-informed-response`.
- `/living-london/community-services/homeless-prevention-housing/canada-ontario-housing-benefit-cohb`.
- `/stoptolerhating/experienced-hate/resources-londoners-disabilities` — the ONLY url in 3,568 containing "disab".
- `/living-london/parking/accessible-veterans-parking`; `/accessibility`; `/council-policies/accessibility-policy`.
- `/living-london/community-services/city-london-community-grants-program` (+ 3 child nodes).
- `/living-london/community-services/child-care-early-learning-programs/child-care-fee-subsidy-program`.
- `/living-london/community-services/ontario-works` + `/ontario-works-application-support-drop`.
