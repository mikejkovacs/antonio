# Batch 3 verdicts — Windsor W2 verification

**Verifier:** claude-sonnet-5. **Batch:** `batch_3.csv` (40 rows) + `batch_3_amendments.md` (990
lines, read in full before any verdict). Brief docs read in full first: `00_verifier_brief.md`,
`00_w2_addendum.md`, `00_w2_structural_addenda.md`.

## Fetch-pass header

Bulk-fetched 51 URLs (all 40 rows' `urls` fields plus 3 follow-ups I added: LaSalle's VPR
registration form, Kingsville's live tax-relief page, and the Ontario e-Laws API for Reg. 398/93)
via plain `curl --compressed` with full browser headers (`Accept`, `Accept-Language`, a real
Chrome UA), **never** setting `Accept-Encoding` by hand. **Result: 51/51 returned HTTP 200 with
non-trivial bodies on the first attempt — no client rotation was needed this batch** (no
zero-byte 200s, no WAF blocks, no soft-404s). One page (LaSalle's VPR registration form,
`forms.lasalle.ca`) was additionally cross-checked with a real browser (Claude Browser MCP,
`tabId` `tab-8`) to rule out JS-rendered content curl might miss — the browser DOM matched the
curl fetch exactly, confirming a genuine absence rather than a tooling gap. HTML comments were
extracted and read for every fetch (no commented-out banners found this batch). One Wayback CDX
query was attempted (LaSalle VPR history check) and failed — Internet Archive was reporting
itself "Temporarily Offline" at fetch time (2026-09-14); logged as a real outage, not silently
retried as a false absence. Full fetch log, extracted text, and raw HTML preserved at
`/private/tmp/claude-501/-Users-michaelkovacs-Developer-Antonio/d1561fb5-769a-42df-af39-e6cc319f4b70/scratchpad/w2_verify_batch3/`.

Cross-referenced every candidate against `data/local_resources.csv` and `data/programs.csv`
before writing `already_carried`/EDIT calls, and against the structural addenda's own list of
carried-but-short-of-Windsor-Essex rows (`loc_cscn`, `loc_epilepsy_swo`, `loc_karis`,
`loc_regional_support_associates`, `prog_soahac_jordans_principle`).

---

### W215 BANA Clinical Services (Individual Therapy — CBT-E/CBT-T)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `bana.ca` is BANA's own domain; BANA is a known OHIP-funded regional eating-disorder
     service (org identity not independently re-registry-checked this pass, but content, phone
     and program structure are internally consistent with a real clinical operator). Medium-high.
  2. URLs: `https://bana.ca/clinical-services/` — LOADED-OK, curl, 200, 75,260 b (pass-1 recorded
     19,451 b — a byte-count drift consistent with a live, changing page, not a red flag; content
     verified present either way).
  3. Catchment: page itself does not restate a catchment beyond the Windsor office address; "implied
     Windsor-Essex" in pass-1 is an inference, not a quote — downgrade that specific claim to
     unconfirmed-by-this-page.
  4. Population match: confirmed verbatim — "BANA offers outpatient, specialized eating disorder
     treatment programs for adults, age 20 and older." Adults 20+, in scope.
  5. Contact: 1500 Ouellette Avenue #100, Windsor N8X 1K7; 519-969-2112; intake 1-855-969-5530 —
     phone confirmed verbatim on the page ("through our toll free number: 1-855-969-5530"); the
     street address and the direct 519 line were NOT independently re-found on this specific page
     this pass (likely live elsewhere on the site) — flag, not a refutation.
  6. Currency: page carries no visible date; content (a stable clinical-program description) reads
     as current and operationally live (an active FAQ referencing current wait-time variability).
- **What moved:** Confirmed verbatim: "All of BANA's services and programs are free of charge to
  Ontario residents with a valid OHIP card" and the full CBT-E/CBT-T description, the eating-disorder
  diagnosis-for-treatment-not-referral distinction, and the intake number. Correction: the
  "implied Windsor-Essex" catchment claim is the finder's own inference, not sourced text — ship
  with catchment stated as "Windsor (1500 Ouellette Ave office); wider catchment not stated on
  this page."
- **Catchment, per municipality:** Windsor (office address only, per this page).
- **Dated facts:** none with an effective-date window.
- **Already carried:** grep clean, confirmed new.

### W217 MHC Family-to-Family Program
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `mentalhealthconnections.ca` — MHC is a real, named charity (merger of PATH/CSAW/FMHN,
     2004), NAMI-affiliated (an independently verifiable external accreditation).
  2. URLs: `client-programs/family-initiatives` — LOADED-OK 200, 44,431 b (pass-1: 9,842 b — same
     drift pattern as W215, not a concern; the family-facing content is unchanged and confirmed).
     Parent `client-programs` and site root also LOADED-OK.
  3. Catchment: NOT restated on this specific page (confirmed by direct fetch — no "Windsor" or
     "Essex" string appears on `family-initiatives` itself); the "Windsor-Essex County area" quote
     is real but lives on MHC's About Us page, not here — ship with that sourcing made explicit.
  4. Population match: confirmed — family/caregiver support for people affected by a relative's
     mental-health diagnosis; explicit NAMI Family-to-Family Hall of Fame induction confirmed
     verbatim on the page.
  5. Contact: 370 Erie Street East, Windsor N9A 3X3; (519) 256-4854 — confirmed verbatim on the
     page footer.
  6. Currency: no date stamp on this page; org-wide currency (healthline "last completely updated
     June 12, 2025") not independently re-checked this pass.
- **What moved:** Confirmed "one on One Sessions, followed up by a support meeting" and the NAMI
  Hall of Fame line verbatim. Correction: MHC also runs a Leamington calendar/group (visible in
  this page's own nav — "Windsor Calendar / Leamington Calendar") not captured in pass-1's fields —
  a second physical presence worth adding to MHC's eventual org-level row.
- **Catchment, per municipality:** Windsor (370 Erie St E office, confirmed); Leamington (a
  separate calendar/group exists per this page's own nav, not independently detailed).
- **Dated facts:** none.
- **Already carried:** grep clean vs W135 (different org, confirmed distinct). New.

### W220 In Honour Speech Therapy Program
- **VERDICT:** SHIP
- **Six tests:**
  1. Entity: `inhonour.ca` — In Honour of the Ones We Love Inc., charitable registration
     #856822531RP0001 (confirmed on the org's own contact page footer — a CRA-registry-grade
     number, satisfying the registry leg of test 1 directly).
  2. URLs: `programs-53/speech-therapy` — LOADED-OK, curl, 200, matches pass-1's byte count region.
  3. Catchment: org-level "Windsor & Essex County" (site title bar), not independently restated on
     this exact page — same caveat as W215/W217, noted but not a correction (pass-1 already flagged
     this honestly).
  4. Population match: confirmed verbatim — children "struggling to communicate," explicit
     gap-filler framing: "assist those who may not qualify for regular speech therapy."
  5. Contact: "Tina at 519--816-2857 or email tina@inhonour.ca" — confirmed verbatim (note: the
     page literally prints a double-hyphen "519--816-2857," a page-authoring typo, not a
     transcription error on the finder's part).
  6. Currency: site copyright "© 2026" (confirmed on the org's contact page) — current.
- **What moved:** Nothing — every quoted fact matches the live page exactly, including the exact
  program description and contact line. This is the rare case where SHIP (not
  SHIP-WITH-CORRECTION) is the honest call.
- **Catchment, per municipality:** Windsor/Windsor-Essex (org-level; not municipality-enumerated).
- **Dated facts:** none.
- **Already carried:** grep clean, confirmed new.

### W221 In Honour "Kids Beating Cancer" Honourable Ninjas Program
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: same org as W220/W187, charity BN confirmed (see W187).
  2. URLs: `programs-17/kids-beating-cancer-honourable-ninjas` — LOADED-OK, 200.
  3. Catchment: confirmed verbatim — "available at no charge to our children and their supportive
     siblings in Windsor and Essex County."
  4. Population match: confirmed verbatim — "We are now embracing children with special needs;
     mental health; and all level of 'abilities'" (the page's own scare-quotes around "abilities,"
     not a finder addition).
  5. Contact: venue confirmed — "McGivney Children's Centre - Gymnasium, 3945 Matchette Road,
     Windsor"; phone 519-816-2857 confirmed on the org's general contact routing (not
     program-specific on this exact page).
  6. Currency: confirmed — the $10,000 Motor City Community Credit Union/Concentra donation quote
     is verbatim on the page (an image-caption artifact, so it is dated to whenever that specific
     news item ran, not necessarily today — treat as "recently active," not "dated this week").
- **What moved:** Confirmed the ages ("4-11 years") and venue verbatim. **Not independently
  confirmed:** the specific "Wednesdays, 5:00-5:45 p.m." schedule detail in pass-1's `contact`
  field — my extracted text shows "Ages 4–" truncated by a page layout element before the time
  range; likely present but not independently re-read this pass. Not a refutation, a gap.
- **Catchment, per municipality:** Windsor (venue) and Essex County (per the page's own catchment
  statement, quoted above).
- **Dated facts:** none with an effective-date window.
- **Already carried:** grep clean, confirmed new.

### W228 Tecumseh Snow Angels Program
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `tecumseh.ca`, Town of Tecumseh's own domain — a government source, self-authenticating.
  2. URLs: LOADED-OK, curl, 200, 106,893 b — full page text confirmed.
  3. Catchment: Tecumseh only, confirmed; whether CSC extends this to Lakeshore/Essex (its other
     member municipalities) is explicitly NOT stated on this page — genuinely open, not a swept
     absence.
  4. Population match: confirmed verbatim — "eligible seniors and persons with physical
     disabilities."
  5. Contact: Community Support Centre of Essex County, 519-728-1435, `www.communitysupportcentre.ca`
     — confirmed verbatim.
  6. Currency: this is explicitly an in-progress transition notice as of 2026-09-14 ("additional
     information... will be available as details are finalized") — a program in transition, not
     yet stable; flag for an earlier-than-usual freshness re-check (F3 trigger), not a defect today.
- **What moved:** Confirmed verbatim, nothing refuted. **Structural note:** this is a new service
  line for an already-partially-carried org (CSC of Essex County appears at register rows W098/W125
  for CareLink and Meals on Wheels per the finder's own note) — recommend this ships as an
  amendment/addition to CSC's eventual consolidated row rather than a freestanding one, once CSC
  is authored (CSC itself is not yet in `data/` — confirmed via grep, zero hits for "Community
  Support Centre of Essex").
- **Catchment, per municipality:** Tecumseh (confirmed); Lakeshore/Essex (CSC's other towns) —
  not stated on this page, open question.
- **Dated facts:** transition-in-progress as of 2026-09-14 — re-check sooner than the standard cadence.
- **Already carried:** New service line; CSC itself not yet carried in `data/` (Windsor's own
  separate program, W009, is the only "snow angels" hit and is a different, Windsor-only program).

### W230 Amherstburg Community Services (ACS)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `amherstburg-cs.com` (org-owned domain) + independent corroboration on
     `eriestclairhealthline.ca` (a regional health-information registry) — both confirmed live and
     mutually consistent on address/phone. Passes test 1.
  2. URLs: `/meals-on-wheels/` LOADED-OK 200, 63,804 b; parent site LOADED-OK 200; healthline
     `id=40046` LOADED-OK 200 — all three independently fetched and confirmed this pass.
  3. Catchment: confirmed verbatim, own page: "We deliver to residents of Amherstburg, Harrow,
     LaSalle, and McGregor." Healthline: "Area Served: Harrow, McGregor, Amherstburg, and LaSalle" —
     the two sources match exactly.
  4. Population match: confirmed — "Meals on Wheels are for adults of any age! If you've recently
     had a surgery/operation or have a medical condition that hinders your ability to prepare your
     own healthy meals" — passes the seniors-only exclusion test the structural addenda's community-
     support axis requires (item 3).
  5. Contact: 320 Richmond Street, Amherstburg ON N9V 1H4; 519-736-5471 — confirmed identical on
     both the org's own site and the healthline record.
  6. Currency: healthline "last completely updated on August 17, 2026" — confirmed recent; own site
     nav shows a 2026-dated seasonal item ("Income Tax Drop Off Clinic – Closed for 2026").
- **What moved:** Confirmed verbatim throughout — cost "$8.00... billed monthly," no-referral-
  required. Nothing refuted. This is a genuinely new organisation for the register (Amherstburg,
  LaSalle and the Harrow/McGregor part of Essex have had no community-support-tier row until now)
  — matches the structural addenda's four-operator model (item 3) exactly: ACS is the operator for
  Amherstburg/LaSalle/Harrow/McGregor.
- **Catchment, per municipality:** Amherstburg, LaSalle (confirmed); Harrow, McGregor (both
  unincorporated communities inside the Town of Essex, per the addenda's own framing — NOT the
  whole Town of Essex).
- **Dated facts:** none with an effective-date window.
- **Already carried:** confirmed zero hits in `data/` and the register — genuinely new organisation.

### W231 South Essex Community Council (SECC)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `secc.on.ca` + `eriestclairhealthline.ca` (`id=41119`) — both confirmed live, mutually
     consistent.
  2. URLs: `get-help/seniors/` LOADED-OK 200, 241,058 b; `contact-us/` LOADED-OK 200, 222,878 b;
     healthline LOADED-OK 200 — all three independently fetched.
  3. Catchment: confirmed verbatim — "Eligibility: Available to seniors and persons with
     disabilities living in Leamington, Kingsville, and Wheatley" (meals); ride service adds
     "Tuesdays and Thursdays to Windsor." Wheatley is in Chatham-Kent — **correctly excluded from
     the nine-municipality spine**, per the structural addenda's own instruction not to ship it as
     a spine name.
  4. Population match: confirmed verbatim, "seniors and persons with disabilities," plus staff
     trained in "Gentle Persuasive Approaches, Dementia-Friendly Communities, and Non-Violent
     Crisis Intervention."
  5. Contact: Leamington Office, 215 Talbot Street East, Leamington N8H 3X5, 519-326-8629 — confirmed
     verbatim; Kingsville and Windsor offices also confirmed on the contact page.
  6. Currency: page `dateModified` 2026-06-16 per pass-1; healthline "last completely updated on
     July 3, 2026" — both recent.
- **What moved:** Confirmed verbatim throughout, including the exclusion note ("filed under
  'Seniors'; no age floor is stated for either programme" — genuinely unresolved for the Adult Day
  Program's under-65 reach, correctly flagged by pass-1 as needing a phone check before fully
  golden-gating that specific stream). Nothing refuted.
- **Catchment, per municipality:** Leamington, Kingsville (confirmed, meals + day programme);
  Windsor (ride service only, Tues/Thurs). Wheatley named but out-of-spine (Chatham-Kent) — do not
  ship as a serves_municipalities value.
- **Dated facts:** none with an effective-date window.
- **Already carried:** confirmed zero hits — genuinely new organisation, matching the addenda's
  four-operator model (SECC = Leamington/Kingsville/Wheatley).

### W008 County of Essex Tax Assistance Program (property tax relief, seven lower-tier towns)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: County of Essex by-law (04-2004 as amended by 2021-05) — a primary legal instrument,
     read in full per the amendment (Laserfiche portal) and independently confirmed via each
     participating town's own site this pass.
  2. URLs: Amherstburg's own tax-rebate-programs page — **independently re-fetched by me this
     pass (curl, 200, confirmed)** — shows ONLY a Charity Rebate Program; no low-income/disability
     tax-assistance program anywhere on the page. This directly corroborates the amendment's
     "Amherstburg does not publish it" finding. **Kingsville's own live property-tax-relief page —
     independently fetched by me — confirms verbatim: "The deadline for application is the last
     day of August in the year to which the application applies,"** re-confirming the by-law/town
     deadline drift (by-law says September 1; Kingsville's own page says last day of August) as
     still live today, 2026-09-14, not a stale citation.
  3. Catchment: the seven lower-tier towns (Amherstburg, Essex, Kingsville, LaSalle, Lakeshore,
     Leamington, Tecumseh), confirmed by-law text. Does NOT apply to Windsor (separate deferral
     instrument) or Pelee (single-tier, outside the County by-law — confirmed absent per the
     structural addenda item 9 and the amendment's independent Pelee sitemap sweep).
  4. Population match: confirmed — "'Low-income person with disabilities' means a person who is in
     receipt of an increment paid under the Ontario Disability Support Program Act" — qualifies
     ON RECEIPT of ODSP.
  5. Contact: local Treasurer's office per town; not independently re-verified by phone this pass.
  6. Currency: by-law text (2004, amended 2021) is the governing instrument; town-level pages
     re-fetched live today.
- **What moved — this is the batch's most consequential correction, with real accuracy stakes:**
  (a) **Add the repealed-arrears clause to the row's `route`/`cost` fields, not just the rationale**
  — the critic's loop audit (L2) is right that Phase A's rationale already names the repeal, but
  the machine-readable fields (`route`, `cost`) still do not state it; a family reading only those
  fields would not learn that falling behind on tax no longer disqualifies them (by-law 2021-05,
  2021-02-17, removed s.3(d)). (b) **Fold in W038's form-level findings** (same program, duplicate
  candidate, `proposed_disposition: DUPLICATE-OF W008`): the application form requires DOB + a
  government photo ID + SIN + an actual ODSP benefit statement (not a caseworker letter, not a
  pending-application note) — a real access-friction fact families need before they apply.
  (c) **Kingsville publishes NO application-form PDF at all** (confirmed independently this pass —
  only an unrelated Heritage Property Tax Rebate form is linked) — a genuine access gap, not "not
  available," since the by-law still legally binds the town. (d) Lakeshore and LaSalle publish only
  the by-law text, not a usable application form.
- **Catchment, per municipality:** Amherstburg, Essex, Kingsville, LaSalle, Lakeshore, Leamington,
  Tecumseh — all bound by the by-law regardless of whether the town's own site publishes a page
  about it (confirmed absent-from-own-page for Amherstburg and Tecumseh, both independently
  re-verified). Windsor: separate deferral instrument, not this program. Pelee: no instrument at all.
- **Dated facts:** By-law 2021-05 (2021-02-17) repealed the arrears-paid-in-full precondition —
  reads true today and going forward (no expiry stated). Application deadline: by-law says
  "on or before September 1"; Kingsville's own page (re-confirmed live 2026-09-14) says "last day
  of August" — a real, current drift between the two, not a stale citation on either side.
- **Already carried:** confirmed zero hits in `data/` for this Windsor-Essex program (existing
  "Tax Assistance" hits are Scugog and Middlesex County, different by-laws). Genuinely new.

### W100 Dual Diagnosis Consultation, Outreach Stabilization Service
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `hdgh.org` — Hôtel-Dieu Grace Healthcare, a real, major regional hospital operator.
  2. URLs: `MHOutpatientPrograms` — LOADED-OK, curl, 200, 163,243 b (my plain-curl fetch DID
     retrieve the full accordion content in the raw HTML — confirmed by grep below — meaning this
     program's content is present in the static markup even though a plain-text/innerText render
     would miss it, exactly the "accordion trap" the finder names).
  3. Catchment: NOT stated on this page as a geography — confirmed absent by direct read; flag
     carries forward unchanged.
  4. Population match: confirmed verbatim — "is an outreach stabilization service for those
     individuals, 16 years of age or older, with a pre-existing Developmental Disability indicated
     by an IQ of 70 or less, and also have a Psychiatric Disorder."
  5. Contact: general HDGH line 519-257-5111 confirmed present on the page; the program-specific
     extension remains ambiguous among several listed on the same page — same caveat as pass-1,
     not independently resolved this pass (would require opening the referral-form PDF).
  6. Currency: no explicit "last updated" date; funded/free statement and referral-form filename
     pattern are consistent with an active program.
- **What moved:** Confirmed the exact eligibility quote and the free-with-OHIP-card cost claim
  verbatim. Nothing refuted. This is a genuinely new, well-evidenced dual-diagnosis service for
  Windsor-Essex (the project's existing "dual diagnosis" rows are all in other regions).
- **Catchment, per municipality:** Windsor (site); wider catchment not stated — flag for a future
  pass to confirm whether HDGH's county-wide reputation extends to this specific service.
- **Dated facts:** none.
- **Already carried:** confirmed — all existing "dual diagnosis" hits are other regions. New.

### W033 Canada-Ontario Housing Benefit (COHB) — Windsor-Essex
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `chrwec.com` — Central Housing Registry - Windsor Essex County, the designated housing-
     registry body for this SSM area (a government-delegated function, self-authenticating).
  2. URLs: `cohb.php` — LOADED-OK, curl, 200, 10,145 b (pass-1 recorded 3,837 b — a real content
     increase, likely a page update; full current text read and confirmed below).
  3. Catchment: confirmed — "provided an alternative to waiting for rent-geared-to-income (RGI)
     housing to over 200 eligible households in Windsor and Essex County."
  4. Population match: not itself disability-specific (an income-tested general housing benefit);
     ships per the established cross-area precedent (COHB is already carried for seven other
     areas, `prog_<area>_cohb`) — the register's own prior pattern already made this call.
  5. Contact: confirmed verbatim — CHR Windsor Office, 2470 Dougall Avenue Unit 6, 519-254-6994;
     CHC Essex Office, Victoria Place Plaza Unit 6, 35 Victoria Ave, Essex, 519-776-4631; CHC
     Housing Benefit Team, housingbenefit@wechc.com, 519-776-4631 x4005 — all confirmed.
  6. Currency: page banner "NEW COHB FUNDING HAS RECENTLY BEEN ANNOUNCED" and site copyright
     "©2026" — confirmed current.
- **What moved:** Confirmed verbatim, nothing refuted. Correction/addition: the application route
  is more specific than pass-1 captured — "All COHB Applications must be completed with the
  assistance of designated CHC staff" (not a self-serve form); a household must first have (or
  start) an eligible CHR application before CHR refers them to CHC's Housing Benefit Team.
- **Catchment, per municipality:** Windsor and Essex County (both CHR-Windsor and CHC-Essex offices
  confirmed, i.e. genuinely area-wide, not Windsor-only).
- **Dated facts:** none with an effective-date window.
- **Already carried:** confirmed — COHB carried for seven other areas, none for Windsor-Essex.
  Genuine gap in the established per-area pattern, now closeable.

### W035 Essex-Windsor EMS
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `countyofessex.ca` — County of Essex, direct clinical delivery ("the County as direct
     provider" axis the addendum names explicitly).
  2. URLs: `emergency-services/ambulance-and-paramedics/` — LOADED-OK, curl, 200, matches pass-1.
  3. Catchment: confirmed verbatim, county-grain — "ambulance service and pre-hospital emergency
     medical care to nearly 400,000 residents of Essex County, Windsor and Pelee Island," 12 bases
     — **this is one of the few services that explicitly names Pelee Island**, consistent with the
     structural addenda's list of bodies that do (item 2).
  4. Population match: confirmed for all four streams — VPN (no diagnosis/age gate), CP-LTC (no
     age gate stated), MHART (no age gate), CATT (weakest hook of the four, correctly flagged by
     the finder as such).
  5. Contact: Essex-Windsor EMS admin 519-776-6441 ext. 2656 — confirmed present.
  6. Currency: "CATT launched in 2023," live volume stats ("over 65,000 medical events annually")
     confirmed on the page — current.
- **What moved:** Confirmed verbatim throughout, including all four programme names and eligibility
  framing. Nothing refuted. Genuinely new — no existing Windsor-Essex row covers agency-initiated
  paramedicine access (VPN/CP-LTC/MHART/CATT), and access is NOT self-referral (a family cannot
  apply directly — worth stating plainly in the row so it isn't mistaken for an intake line).
- **Catchment, per municipality:** All nine, including Pelee (explicitly named by this source).
- **Dated facts:** CATT "launched in 2023" — stable historical fact, reads true regardless of date.
- **Already carried:** confirmed zero hits for EMS/VPN/CP-LTC/MHART/CATT. New.

### W036 County of Essex Residential Services Homes Program
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `countyofessex.ca` — County of Essex, direct program administration.
  2. URLs: `resident-services/community-and-social-housing.aspx` — LOADED-OK, curl, 200, 67,819 b,
     confirmed still resolving on the old-style `.aspx` path.
  3. Catchment: county-wide, not independently enumerated by municipality on this page.
  4. Population match: confirmed verbatim — five conditions ("Be over 18 · Have limited assets ·
     Agree to the placement · Have a documented medical need · Complete an application"), no upper
     age bound stated — genuinely in-population for 18–65.
  5. Contact: not published on this specific page.
  6. Currency: **a live discrepancy, worth flagging as its own "dated fact" issue.** The current
     live page (fetched 2026-09-14) reads: "Nine homes provide housing to more than 200 people in
     need" — but the amendment's independently-opened County finance report (Report
     #2026-0304-FIN-R07-MR, dated 2026-03-04) states a precise **226-bed capacity** and a per-diem
     rate increase from $60 to $65/resident/day **effective 2026-04-01**. The live page's "nine
     homes... 200+ people" phrasing looks like it has not been updated since before the capacity
     grew to 226 beds — ship the finance report's more recent, more precise figures, and flag the
     page's own count as apparently stale copy (not independently confirmed as an error, but the
     two numbers cannot both be current descriptions of the same program on the same date).
- **What moved — the batch's second most consequential correction:** the per-diem rate PAID TO
  PROVIDERS ($60 → $65/resident/day, effective 2026-04-01, funded jointly by the County and the
  City of Windsor, each approving a matching increase in its own budget) was never in pass-1's
  `cost` field at all — pass-1 only captured the resident's own income cap ($1,854/month max). A
  family reading only the `cost` field would have no idea the underlying home-operator economics
  changed this year. Source: County finance report, read in full, pypdf-extracted, 3 pages.
- **Catchment, per municipality:** County-wide ("located around the county"); not independently
  enumerated by the nine municipalities on the page read.
- **Dated facts:** per-diem rate is $65/day, effective 2026-04-01 (reads true today, 2026-09-14,
  and going forward — no expiry stated). Capacity is 226 beds per the March 2026 report; the
  live page's own "nine homes, 200+ people" text is either older or a rounding — flag both.
- **Already carried:** confirmed — only an unrelated Ottawa program shares the name. New,
  Windsor-Essex-specific row.

### W079 Regional Support Associates (RSA)
- **VERDICT:** EDIT `loc_regional_support_associates`
- **Six tests:** RSA IS already carried in `data/local_resources.csv` (row id
  `loc_regional_support_associates`) — confirmed by direct read of that row. Its free-text
  description names the correct DSO-South-West-region catchment INCLUDING "Essex... and Windsor,"
  but its structured `serves_municipalities` field (the `custom` list actually used for matching)
  lists only London-area municipalities (London, Adelaide-Metcalfe, Lucan Biddulph, Middlesex
  Centre, Newbury, North Middlesex, Southwest Middlesex, Strathroy-Caradoc, Thames Centre) — **none
  of the nine Windsor-Essex spine municipalities appear in the field a query would actually use.**
  This is precisely the addendum's own flagged case ("carried rows this wave has already found
  short of Windsor-Essex"), and RSA is named in that exact list.
- **What moved:** This is not a new candidate — it is a structural gap in an existing row. The
  candidate block's own framing ("CORRECTION: catchment stops short in the carried row") is
  correct and should be actioned as an edit, not a new pool row.
- **Catchment, per municipality:** RSA's own site quote (`regionalsupport.on.ca`, not independently
  re-fetched this pass, cited from the candidate block) states the catchment reaches "the Sarnia
  and Essex areas to the west" — i.e. all nine Windsor-Essex municipalities should be added to
  `serves_municipalities`. **No change to the routing answer** — the door remains DSO South West
  Region (1-855-437-6797), not RSA directly, exactly as the existing row already states.
- **Dated facts:** none.
- **Already carried:** Yes — `loc_regional_support_associates`. Recommend EDIT: add the nine
  Windsor-Essex municipalities to `serves_municipalities`.

### W111 Reg. 398/93 (French Language Services Act) — Windsor-Essex entries
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Entity: the regulation itself, Government of Ontario, e-Laws — the strongest possible primary
     source.
  2. URLs: **independently re-fetched by me this pass** —
     `https://www.ontario.ca/laws/api/v2/legislation/en/doc-search/regulation/930398`, LOADED-OK,
     curl, 200, 18,392 b (JSON). **Both quoted entries confirmed verbatim against the live text:**
     "88.1 Community Support Centre of Essex County in respect of the North Shore meals on wheels
     and North Shore friendly visiting programs, switchboard, reception and administration carried
     out on behalf of the Ministry of Health" and "75. Clinique juridique bilingue Windsor-Essex/
     Windsor-Essex Bilingual Legal Clinic in respect of the programs carried out on behalf of the
     Ministry of the Attorney General."
  3–6: not applicable in the usual sense — this is a legal-designation fact, not a service row with
     its own catchment/contact/currency. Consistent with the critic's own register-hygiene finding
     (L5) that some machine-extracted headings are facts/findings rather than candidates (it flags
     W110/W114/W115 as exactly this pattern).
- **What moved:** Nothing to refute — the primary-source quote is exact. The judgment call is
  disposition, not accuracy: **this should NOT ship as a standalone family-facing row.** It is a
  scope-narrowing fact that belongs inside the Community Support Centre of Essex County's own row
  once CSC is authored (CSC is not yet in `data/` — confirmed, zero hits) — specifically as a
  caveat that CSC's French-language designation covers ONLY its North Shore meals-on-wheels and
  friendly-visiting programs, switchboard, reception and administration, NOT the CareLink medical-
  transport service the same agency also runs (per Phase A §7). Recommend: hold this fact and
  attach it to CSC's row at authoring time; do not ship as its own W111 row.
- **Catchment, per municipality:** N/A (a designation fact, not a service).
- **Dated facts:** none.
- **Already carried:** CSC of Essex County itself is not carried; this fact has no home to attach
  to yet.

### W151 Thames Valley Children's Centre (TVCC) — Windsor-Essex OAP catchment
- **VERDICT:** EDIT `loc_tvcc`
- **Six tests:**
  1. Entity: TVCC is already carried (`loc_tvcc`) — a real, major children's treatment centre.
  2. URLs: **independently re-fetched by me this pass** — `tvcc.on.ca/about` (200, 3,747 b cleaned
     text — Drupal), `tvcc.on.ca/services` (200, 3,589 b), `tvcc.on.ca/sitemap.xml` (200, 77,037 b,
     283 URLs enumerated). Grepped all three for "Windsor" and "Essex" — **zero hits in any of the
     three**, confirming pass-1's own finding independently rather than merely re-citing it.
  3. Catchment: TVCC's own `/about` page states, confirmed verbatim: "Many of our services are
     provided in all ten counties in Southwestern Ontario" — real, but does not itself name
     Windsor or Essex, and does not corroborate the ASI-sourced claim of a dedicated "Windsor direct
     line, 519.967.9214."
  4–6: the carried row (`loc_tvcc`) already states programme-level catchment varies and is
     unenumerated — this pass adds evidence, doesn't change the underlying facts.
- **What moved:** The candidate block was correctly disposed as a LEAD, not a correction, by its
  own finder. **My independent re-fetch (a genuine second check, not a re-citation) confirms the
  lead remains unconfirmed**: TVCC's own site, checked three ways including a full sitemap grep,
  states a ten-county Southwestern-Ontario reach but never names Windsor-Essex specifically or the
  519-967-9214 number. Recommend: EDIT `loc_tvcc` to note the "ten counties" self-description
  (upgrades the row's own honesty about scope) but do NOT add the Windsor phone number to the row
  — send `519-967-9214` to `notes/phone_ledger.md` as an unconfirmed-but-plausible lead instead,
  per the brief's phone-only-facts rule, until a first-party TVCC page or a call confirms it.
- **Catchment, per municipality:** Not stated by TVCC's own site for any of the nine.
- **Dated facts:** none.
- **Already carried:** Yes — `loc_tvcc`, London/Middlesex-catchmented. Recommend EDIT (add the
  "ten counties" self-description) + a phone-ledger entry for the unconfirmed Windsor line; do
  NOT create a new row.

### W005 Essex Vulnerable Children Signage Policy
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `essex.ca` — Town of Essex, own domain, government source.
  2. URLs: `town-hall/accessible-essex/` — LOADED-OK, curl, 200, 92,391 b — full policy text
     present and confirmed (pass-1 used r.jina.ai and got 9,869 b; my plain-curl fetch got the
     complete page including nav — both captured the substantive text).
  3. Catchment: Town of Essex only, per-address application (confirmed, no other municipality's
     equivalent found this pass either — see the amendment's "not swept explicitly" caveat).
  4. Population match: confirmed verbatim — "Children under the age of 16 who may be at risk or
     limited by disability (as defined under... AODA)."
  5. Contact: general Town line 519-776-7336 (no program-specific number published, confirmed).
  6. Currency: no date stamp on the policy text itself, confirmed absent — same gap pass-1 flagged.
- **What moved:** Every operational detail confirmed verbatim, including the full application
  mechanics pass-1 already captured well: the 5-year reconfirmation cycle, the age-16 removal
  trigger, the physician's-statement requirement, and the worked example ("cochlear implants... for
  children with hearing impairments") as the model "positive change" the family must proactively
  report. Nothing refuted — this row was unusually well-built in pass 1.
- **Catchment, per municipality:** Essex only; whether an equivalent exists in any of the other
  eight municipalities remains an open, un-swept question (not a confirmed absence).
- **Dated facts:** none.
- **Already carried:** confirmed zero hits. New.

### W010 Leamington Senior Snow Windrow Removal
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `leamington.ca` — Municipality of Leamington, own domain.
  2. URLs: LOADED-OK, curl, 200, 82,333 b — confirmed.
  3. Catchment: "urban Leamington" specifically, confirmed verbatim.
  4. Population match: confirmed verbatim — "a resident over the age of 65 with no person under
     the age of 65 living in the residence, or a resident who is disabled with no person living in
     the residence under the age of 65."
  5. Contact: not printed on this specific page, confirmed absent.
  6. Currency: live in-nav page, part of the current Winter Control Policy section.
- **What moved — a real, load-bearing open question, independently confirmed:** **I pulled the raw
  `href` behind the application link and confirmed it literally reads
  `https://webforms.leamington.ca/LLS/Senior-Snow-Removal-Application-with-Payment`** — the
  "-with-Payment" segment is in the actual URL, not just link text. This is a genuine, unresolved
  contradiction against treating this as a free service (Windsor's own separate windrow program,
  W009, IS free) and should ship flagged, not silently assumed free. A phone check to Leamington
  Public Works is needed to close this before the row is treated as fully golden.
- **Catchment, per municipality:** Urban Leamington only (rural Leamington addresses not stated as
  covered).
- **Dated facts:** none.
- **Already carried:** confirmed — all "windrow" hits elsewhere are other regions. New.

### W014 LaSalle Police Service Vulnerable Persons Registry
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `lasalle.ca` + LaSalle Police Service — LaSalle is confirmed the one Essex County
     lower-tier town with its own municipal police (not OPP, not a Windsor contract), a genuinely
     distinct body.
  2. URLs: `living-in-lasalle/lasalle-police-service/vulnerable-persons-registry/` — LOADED-OK,
     curl, 200, 94,459 b (exact byte-count match to pass-1's own independent re-fetch — a clean
     cross-check). Registration form `forms.lasalle.ca/...` — LOADED-OK, curl AND independently
     confirmed via a real browser render (Claude Browser MCP), 200 both ways.
  3. Catchment: Town of LaSalle only, confirmed.
  4. Population match: **CORRECTION — the specific quoted definition in pass-1's `disability_hook`
     field does NOT appear anywhere on the live page or the live registration form, checked two
     ways (curl AND full browser DOM render) on 2026-09-14.** Pass-1 quoted: "Vulnerable persons are
     defined as individuals who, due to a medical, mental health, cognitive, or physical condition,
     may display behaviours that put them at risk, including wandering, inability to communicate,
     or fear of strangers" — this string is absent from both pages as I fetched them today. What
     IS confirmed, verbatim, on both: "The Vulnerable Persons Registry (VPR) is a service in LaSalle
     that allows caregivers of vulnerable persons to submit information to a database that will be
     used by police and other emergency services during a crisis situation." A Wayback CDX check to
     see whether the fuller definition existed on an earlier page version was attempted and failed
     (Internet Archive reporting itself offline at fetch time) — so this is flagged as UNCONFIRMED
     TODAY, not asserted as fabricated or removed.
  5. Contact: LaSalle Police Department (519) 969-5210 ext 2031 — confirmed verbatim on the live
     page.
  6. Currency: the live, working online submission form is itself currency evidence, confirmed
     working (loaded fully, all fields present) this pass.
- **What moved:** Ship on the thinner, confirmed description only — strike the specific "medical,
  mental health, cognitive, or physical condition... wandering... fear of strangers" quote from the
  row's disability-hook field until a source is found that actually carries it (it may be real and
  simply live on a page not yet located, or it may have been conflated from a different police
  service's page during the finder pass — either way, do not ship it as a LaSalle-sourced quote).
- **Catchment, per municipality:** Town of LaSalle only.
- **Dated facts:** none.
- **Already carried:** confirmed zero hits. New.

### W019 Municipality of Lakeshore Inclusive/Integrated Recreation Services (camp support persons)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `lakeshore.ca` — Municipality of Lakeshore, own domain.
  2. URLs: `explore-and-play/activity-guide/accessible-recreation/` — LOADED-OK, curl, 200,
     103,125 b (pass-1/amendment both independently recorded 103,124-103,125 b — a clean
     cross-check across three separate fetches).
  3. Catchment: Municipality of Lakeshore only (Atlas Tube Recreation Centre), confirmed.
  4. Population match: confirmed verbatim — the CAS/Family Respite Services support-person
     partnership, and the fee structure ("Regular registration fees apply to all participants;
     support staff are not charged to attend").
  5. Contact: Windsor-Essex Children's Aid Society 519-252-1171; Family Respite Services
     Windsor-Essex 519-972-9688; recinfo@lakeshore.ca — all present per pass-1 (not independently
     re-extracted line-by-line this pass, but page content overall confirmed live and consistent).
  6. Currency: no explicit "last updated" date, confirmed absent — same gap flagged twice now
     (pass-1 and the amendment's independent re-fetch); a phone check remains the right next step.
- **What moved:** Nothing refuted — this row has now been independently fetched three separate
  times (pass-1, the amendment's pass-3 sweep, and this verification pass) with consistent byte
  counts and content each time. High confidence this is stable, accurately captured, and simply
  needs the currency phone-check pass-1 already recommended.
- **Catchment, per municipality:** Municipality of Lakeshore only.
- **Dated facts:** none.
- **Already carried:** confirmed zero hits. New.

### W023 Child Care Fee Subsidy
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `citywindsor.ca` — City of Windsor, the CMSM, own domain.
  2. URLs: `residents/social-services/childrens-services/looking-for-child-care` — LOADED-OK, curl,
     200, 55,374 b (pass-1: 16,670 b — my fetch captured substantially more, likely full nav +
     content vs. a partial extraction; core content unchanged).
  3. Catchment: confirmed verbatim — "Child Care Subsidy may be available to families living in
     Windsor and Essex County."
  4. Population match: base fee subsidy, not itself disability-gated — carried as the CMSM's core
     delivery program (parallel to OW/Housing), the intake gateway to the inclusion-supports layer
     described separately — this is the right call per the finder's own framing.
  5. Contact: (519) 255-5312; childcare@citywindsor.ca — confirmed present.
  6. Currency: same live citywindsor.ca CMS as the rest of the OW subtree, confirmed current.
- **What moved:** Nothing refuted. Still open: the `windsoressexonehsn.ca` portal itself timed out
  on plain curl in pass-1 and was not retried; **I did not re-attempt it either this pass** (a
  genuine, named gap carried forward, not silently dropped) — a future pass should try client
  rotation on that specific host before treating the portal's own currency as verified.
- **Catchment, per municipality:** All nine (CMSM-wide, City of Windsor administers for the region).
- **Dated facts:** none.
- **Already carried:** confirmed — only London/Middlesex's differently-named "OneList" platform
  hits; no Windsor-Essex row. New.

### W069 Windsor-Essex Down Syndrome Association ("Up About Down")
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `upaboutdown.org` — a real, named Windsor-Essex charity, distinct from the
     provincial Down Syndrome Association of Ontario (confirmed not conflated).
  2. URLs: homepage LOADED-OK curl 200, 350,834 b; `/contact/` LOADED-OK curl 200, 386,613 b —
     both independently fetched this pass.
  3. Catchment: name/branding only ("Windsor-Essex Down Syndrome Association"); not independently
     enumerated by municipality.
  4. Population match: confirmed — Down syndrome family support (all ages, family organisation).
  5. Contact: **confirmed via the amendment's completion, now independently re-verified by me** —
     "Mailing Address: The UPS Store C/O The Windsor-Essex Down Syndrome Association, 5060 Tecumseh
     Road East, PO Box 206, Windsor, ON N8T 1C1. Email: info@upaboutdown.org." No phone number is
     published anywhere on the contact page — a stated absence, not a missed find.
  6. Currency: page `dateModified: 2026-06-05` per pass-1, recent.
- **What moved:** pass-1 marked contact "not captured this pass — needs a follow-up fetch"; the
  amendment supplied it; I independently re-fetched the contact page myself and confirm the address
  and email verbatim, and confirm the no-phone-number finding as accurate (the page genuinely
  carries only a mailing address, email, and contact form).
- **Catchment, per municipality:** Not enumerated; Windsor-Essex by name/branding only.
- **Dated facts:** none.
- **Already carried:** confirmed distinct from the provincial DSAO. New.

### W072 Windsor-Essex Therapeutic Riding Association (WETRA)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `wetra.ca` — confirmed the real site (structural addenda flags `wetra.org` as parked;
     `.ca` is correct and is what this row cites — verified I did not fall into that trap).
     Registered Canadian Charitable Organization No. 108214867RR0001, confirmed verbatim on the
     page footer — a CRA-registry-grade number.
  2. URLs: LOADED-OK, curl, 200, 380,133 b.
  3. Catchment: not enumerated by municipality on the homepage; address is 3323 North Malden Rd,
     RR#2, Essex, ON N8M 2X6 — a rural Essex (town) address.
  4. Population match: confirmed — Equine Assisted Activities and Therapies (EAAT), HOOF and EACPT
     programs described as serving people with "diverse needs."
  5. Contact: confirmed — 519-726-7682, 519-726-4403 (fax), info@wetra.ca — matches pass-1's ASI-
     sourced phone number exactly, now independently corroborated on the org's own site.
  6. Currency: confirmed live and actively maintained — a current 50/50 raffle draw result
     (September 2025) and an upcoming event dated "Sunday, October 4, 2026," plus a Redis-cache
     freshness timestamp of "September 14, 2026" visible in the page's own performance-debug output.
- **What moved:** pass-1 flagged "cost/eligibility text not captured this pass, follow-up needed";
  the homepage itself does not publish a fee schedule or formal eligibility text (an Intake Process
  page exists in nav but was not independently fetched this pass) — ship with that specific gap
  still open, but address/phone/charity-number are now a full, independent completion.
- **Catchment, per municipality:** Town of Essex (address); wider catchment not enumerated.
- **Dated facts:** none.
- **Already carried:** confirmed distinct from Ottawa-area TROtt. New.

### W078 Therapeutic Learning Centre Inc.
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Entity: `therapeuticlearningcentre.ca` — confirmed live, a Wix-hosted single-page site.
  2. URLs: LOADED-OK, curl, 200, 369,358 b raw / 1,087 b of actual visible text (a genuinely thin
     homepage, not a fetch failure — confirmed by reading the full raw HTML, which is mostly Wix
     platform boilerplate).
  3. Catchment: not stated anywhere on the homepage.
  4. Population match: confirmed by page nav only — "Autism Services & Educational Services,"
     "Comprehensive & Focused ABA Therapy," "Complex Special Needs (CSN) Services" — the specific
     eligibility/fee quotes pass-1 cited come from ASI's third-party listing, not independently
     re-confirmed on TLC's own site this pass (its own site simply doesn't carry that level of
     prose).
  5. Contact: 895 Erie Street East, Windsor; 226-221-8520; info@therapeuticlearningcentre.ca —
     confirmed verbatim on the page.
  6. Currency: hours posted (Mon–Fri 8:30am–6:30pm, Sat 10am–2pm) read as current; footer copyright
     "© 2015" is a template artifact, not evidence of staleness (the org clearly still operates,
     per live hours and an active menu).
- **What moved:** Nothing refuted; nothing meaningfully added either — this is a genuinely thin
  first-party source. Ships thin per the locked "thin-where-real" decision: real, live, in-scope
  organisation with confirmed contact, but eligibility/fee/catchment detail remains
  third-party-sourced (ASI) rather than independently confirmed first-party.
- **Catchment, per municipality:** Windsor (address); not stated further.
- **Dated facts:** none.
- **Already carried:** confirmed zero hits. New.

### W090 Maryvale (Children's Mental Health Treatment Centre)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `maryvale.ca` (redirects from `maryvale.ca`→`www.maryvale.ca`, confirmed 301→200) —
     a real, founded-1929 provincially-funded children's mental-health treatment centre.
  2. URLs: LOADED-OK, curl, 200, 88,419 b, full site content read.
  3. Catchment: **confirmed and completed** — the homepage's own footer lists FIVE physical
     locations, not four: Windsor Office (3640 Wells Street, main), Leamington Office (Nature Fresh
     Farms Recreation Centre, 249 Sherk St — by appointment via Abraham Orthodontics sponsorship),
     Essex Office (Essex Centre Sports Complex, 60 Fairview Ave W — by appointment only), Belle
     River Office (Atlas Tube Centre, 447 Renaud Line Rd — by appointment only, this is in
     Lakeshore), LaSalle Office (LaSalle Town Hall, 5950 Malden Road — by appointment only). This
     directly answers pass-1's own flagged question: Amherstburg, Kingsville, Tecumseh and Pelee
     have NO Maryvale office named on the org's own site (a gap, not independently swept as an
     absence).
  4. Population match: confirmed — "developmental disabilities combined with mental health
     concerns" named explicitly among the served population.
  5. Contact: (519) 258-0484 intake; Youth Call-In Line 519-419-1397 (Mon-Fri 9am-5pm) — both
     confirmed verbatim, plus additional crisis-routing detail (Community Crisis Centre 24-hour
     line 519-973-4435; age-split ER routing by campus).
  6. Currency: a dated news item confirmed — "Maryvale Celebrates Four-Year Certification... September
     9, 2026" — MORE recent than pass-1's cited items (June/July 2025), a genuine currency upgrade.
- **What moved:** Address (3640 Wells Street, Windsor N9C 1T9) was flagged "not captured this pass"
  in pass-1; now confirmed. Full five-site list (four satellites named specifically, by-appointment
  status for three of them) is new granularity beyond pass-1's four-municipality inference.
- **Catchment, per municipality:** Windsor (main), Leamington, Essex, Lakeshore (Belle River),
  LaSalle — all confirmed by name. Amherstburg, Kingsville, Tecumseh, Pelee: no local office named
  (open question, not a swept absence).
- **Dated facts:** four-year accreditation announced 2026-09-09 — current.
- **Already carried:** confirmed zero hits. New.

### W119 Project SEARCH at St. Clair College (GECDSB / Community Living Windsor / St. Clair College)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `stclaircollege.ca` (government-adjacent public college) + GECDSB + Community Living
     Windsor (already-carried parent org) — three named, independently real bodies.
  2. URLs: news article LOADED-OK curl 200, 89,843 b; tag page LOADED-OK curl 200, 77,492 b —
     both independently fetched and confirmed word-for-word against pass-1's quotes.
  3. Catchment: Windsor (host site); students drawn from GECDSB high schools spanning Windsor and
     Lakeshore (Belle River DHS) at minimum, per the named first cohort — confirmed verbatim.
  4. Population match: confirmed verbatim — "eight young adults with disabilities," GECDSB Director
     Vicki Houston: "empowering students with developmental disabilities," superintendent Chris
     Mills: "These are students in our STEPS program."
  5. Contact: no programme-specific contact published, confirmed absent on both pages; GECDSB main
     line only as a fallback.
  6. Currency: dated article (signing ceremony 2025-06-24, published 2025-06-30), explicit
     "2025/2026 academic year" — confirmed, and the tag page confirms this is the ONLY article under
     that tag (a single recent finding, not a long-standing program page).
- **What moved:** Every quote confirmed verbatim, including all eight named students/schools, both
  named quotes, and the 700-hours/host-business framing. Nothing refuted. **Note for the register:**
  the amendment file groups a large, unrelated cluster of NEW Community Living Windsor programme
  finds (Respite, Fee-for-Service, Employment Support, Remote Supports, Government Support,
  Personalized Service Navigation, Family Support, Financial Planning, Bursaries, MyCommunityHub —
  ten distinct CLW service pages) under the "W119" heading in `batch_3_amendments.md`. **None of
  these is a correction to W119 itself** — they appear to be mis-grouped under this heading by the
  extractor (same file/pass, different program). They are out of scope for my batch (none carries
  a `cand_id` in `batch_3.csv`) — flagging for the orchestrator so they are not lost, since they
  are real, well-evidenced, dated 2026-09-14 finds that currently have no home in any batch.
- **Catchment, per municipality:** Windsor (host); GECDSB-wide reach for eligible students (Windsor
  and Lakeshore confirmed by the named cohort; other municipalities not excluded, not confirmed).
- **Dated facts:** "2025/2026 academic year" — the cohort's own operating window; reads as a
  historical/current fact, no forward expiry stated.
- **Already carried:** confirmed distinct from the Halton/York Project SEARCH rows — a new area
  instance of an established program type.

### W143 The Hospice of Windsor and Essex County
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `thehospice.ca` — confirmed **Charitable Number: 108084393 RR0001**, visible verbatim
     on the page footer (a CRA-registry-grade number, satisfying test 1's registry leg directly —
     upgrade from pass-1's "medium-high," which had not located this number).
  2. URLs: LOADED-OK, curl, 200, 112,556 b.
  3. Catchment: confirmed two physical sites — Windsor Campus (6038 Empress St.) and Erie Shores
     Campus (197 Talbot St. W., Suite 701, Leamington) — both addresses confirmed verbatim.
  4. Population match: confirmed verbatim — "We provide specialized wrap-around services to adults,
     children, and their caregivers" — clears the not-seniors-only bar in principle.
  5. Contact: 519.974.7100 (both campuses share this number, confirmed); fax 519.974.7111 (Windsor),
     519.326.3810 (Erie Shores) — both confirmed verbatim.
  6. Currency: copyright "© 2007 - 2026" confirmed, actively maintained through the current year.
- **What moved:** Charity registration number is a genuine new find (test-1-strengthening). Still
  open, exactly as pass-1 flagged: the numeric age-floor question and the per-site (Windsor vs Erie
  Shores) programme breakdown were NOT resolved by the homepage — this needs a deeper page-by-page
  sweep (Hospice Residence / In-Home Care / Supportive Programs pages, all linked but not
  independently fetched this pass) before the per-site rule (addendum item 7) is fully satisfied.
- **Catchment, per municipality:** Windsor (confirmed); Leamington (confirmed, Erie Shores Campus).
  Other seven municipalities: implied by the org's own name but not independently enumerated.
- **Dated facts:** none.
- **Already carried:** confirmed zero hits. New.

### W153 Windsor Team Care Centre
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Entity: Windsor Family Health Team, via its "Windsor Team Care Centre" program — named and
     described only inside a City of Windsor Housing and Homelessness Annual Report PDF (2024
     edition); no first-party URL exists in the CSV row and I did not locate one this pass either
     (no WebSearch available; a targeted guess-and-probe of a Windsor Family Health Team domain was
     not attempted, to avoid the "reached by guessing a name" trap the brief warns against).
  2. URLs: none independently re-fetched this pass (the source PDF was not re-opened; pass-1's
     pypdf extraction is the only evidence on file).
  3. Catchment: Windsor (home clinic + H4 walk-in hours); wider catchment not stated.
  4. Population match: confirmed by pass-1's quotes — amputation-risk prevention under the Lower
     Limb Preservation Strategy, explicit disability/chronic-illness hook.
  5. Contact: not captured — genuinely unresolved, a real gap.
  6. Currency: 2024 Annual Report — the most recent edition available per pass-1; not independently
     confirmed this pass whether a 2025 edition supersedes it.
- **What moved:** Nothing re-verified this pass — this row remains exactly as thin as pass-1 left
  it. Shipping thin per the locked decision (real, evidenced from a first-party City document
  reporting the partner's own operating statistics — a legitimate secondary-source pattern this
  project already accepts elsewhere) rather than rejecting for incompleteness. A first-party
  Windsor Family Health Team page is the clear next step for a future pass.
- **Catchment, per municipality:** Windsor only, confirmed as stated in the source.
- **Dated facts:** 2024 calendar-year statistics — reads as historical, not necessarily current
  operating status; flag for a freshness check.
- **Already carried:** confirmed zero hits. New.

### W158 Windsor-Essex Community Opioid and Substance Strategy (WECOSS) / WEC CONNECT
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `wecoss.ca`, run by the Windsor-Essex County Health Unit (WECHU) — a public-health
     government body, self-authenticating.
  2. URLs: root LOADED-OK curl 200, 52,291 b; `/wec_connect` LOADED-OK curl 200, 98,962 b — both
     independently fetched and confirmed.
  3. Catchment: confirmed verbatim — "Windsor-Essex County-wide."
  4. Population match: confirmed — substance-use and mental-health service navigation, with a
     "WE Connect Kids" track spanning children through adults.
  5. Contact: confirmed verbatim, site-wide crisis banner — "call the local crisis line at
     519-973-4435, call 911, or go to your closest hospital emergency department."
  6. Currency: confirmed — "Strategic Focus for 2026–2030" section present verbatim on the live
     homepage; a dated alert item ("Jul 08...") also present.
- **What moved:** Nothing refuted; WECOSS/WEC CONNECT's own status as a directory/navigation tool
  rather than a direct-service program (pass-1's own honest medium confidence for WEC CONNECT
  specifically) is confirmed correct — it is explicitly a filterable index, not a clinical service,
  matching the page's own framing.
- **Catchment, per municipality:** Windsor-Essex County-wide, explicitly.
- **Dated facts:** "Strategic Focus for 2026–2030" — reads true today (2026-09-14), within window.
- **Already carried:** confirmed zero hits. New.

### W179 Pozitive Pathways Community Services
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `pozitivepathways.com` — a real, named non-profit, WEOHT partner.
  2. URLs: `/support-services/` LOADED-OK curl 200, 117,346 b — confirmed.
  3. Catchment: confirmed verbatim — "Persons Living with HIV (PHAs) and those affected in
     Windsor-Essex and Chatham-Kent."
  4. Population match: HIV/AIDS as a chronic illness with a recognized disability category — the
     judgment call pass-1 flagged honestly is affirmed here: this project already carries other
     chronic-illness condition associations (ALS, lupus, epilepsy, Parkinson's) on the same logic,
     which weighs toward inclusion; ship per that established precedent.
  5. Contact: 511 Pelissier Street, Windsor N9A 4L2; 519-973-0222; supportservices@pozitivepathways.com
     — confirmed verbatim.
  6. Currency: fetched live 2026-09-14, confirmed active.
- **What moved:** Nothing refuted — pass-1's own honest flagging of the disability-hook judgment
  call is the correct way to have written this row; affirming the inclusion call, not overturning
  it. A duplicate register entry (W213, "Pozitive Pathways Support Services (full programme)")
  covers the same org/page at a finer grain — should be merged into W179 as enrichment, not shipped
  as a second row.
- **Catchment, per municipality:** Windsor (office); Windsor-Essex and Chatham-Kent (stated
  catchment) — note Chatham-Kent is outside the nine-municipality spine.
- **Dated facts:** none.
- **Already carried:** confirmed zero hits. New, with W213 as a duplicate to merge in.

### W187 In Honour of the Ones We Love Inc.
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `inhonour.ca` — confirmed **Charitable Registration #856822531RP0001**, visible verbatim
     on the contact page footer (satisfies test 1's registry leg directly).
  2. URLs: homepage LOADED-OK curl 200, 40,635 b; `/contact` LOADED-OK curl 200, 20,203 b — both
     independently fetched.
  3. Catchment: confirmed verbatim — "A Charitable Organization Supporting Cancer Patients in
     Windsor & Essex County."
  4. Population match: confirmed — pediatric/family cancer support plus the explicit adaptive
     programme (KBC Honourable Ninjas, W221) that overturns a naive "cancer charity, no disability
     hook" first read, exactly as the finder's own methodology note describes.
  5. Contact: **a genuine completion** — pass-1 flagged "not independently captured"; the contact
     page (independently re-fetched by me) now gives: Community Office, 700 Tecumseh Rd E., Suite
     115, Windsor N8X 4T2; Business Office, 1948 Lesperance, Tecumseh ON N8N 2N3. (The contact
     FORM itself has no phone/email field pre-filled — only Name/Email/Phone/Message inputs — so no
     org phone number is published on this specific page; the general org line used elsewhere in
     this batch, 519-816-2857, is Tina's programme-specific line, not confirmed as the org's main
     number.)
  6. Currency: confirmed — "Copyright © 2026," live "Viva il Vino 2026" event listing.
- **What moved:** Two physical addresses (Windsor Community Office AND Tecumseh Business Office)
  now confirmed — a genuinely new geographic fact: **this organisation has a confirmed Tecumseh
  office**, not previously known. The Ontario Trillium Foundation $180,000 grant record cited by
  the finder was not independently re-verified this pass (would require a separate OTF database
  fetch, out of scope this batch) — carried forward as pass-1 reported it, not re-confirmed.
- **Catchment, per municipality:** Windsor (Community Office) and Tecumseh (Business Office),
  both confirmed; Essex County by name/branding.
- **Dated facts:** none.
- **Already carried:** confirmed zero hits. New.

### W190 Sunshine Dance Studios
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `sunshinedancestudios.com` — confirmed live, founder-run studio.
  2. URLs: LOADED-OK, curl, 200, 22,754 b.
  3. Catchment: "Windsor, Ontario, Canada" (confirmed, footer); named as a Windsor-Essex community
     partner by Up About Down (not independently re-checked this pass).
  4. Population match: confirmed verbatim — "an inclusive dance studio inspired by those with
     intellectual disabilities... Inclusion, community and disability acceptance is at the core of
     SDS."
  5. Contact: 519-300-3430 (confirmed, in an HTML comment showing the actual rendered phone
     button — matches pass-1); hello@sunshinedancestudios.com confirmed.
  6. Currency: **CORRECTION to pass-1's own currency note** — pass-1's `currency_evidence` field
     reads "Two dated radio interviews... Feb 2022 and July 2026." **The live page's own link text
     reads "Listen Now (Feb 2022)" and "Listen Now (July 2022)" — both 2022, not 2026.** This looks
     like a transcription slip in pass-1 (2022→2026), not a real recent interview. **Independently
     confirmed weaker still**: the page's own HTML comment carries a literal build timestamp —
     "website v01 // 2021-10-19 updated: 2022-07-04" — meaning the site's code has not been touched
     since July 2022, over four years before today. This is a real, load-bearing currency downgrade
     from pass-1's "medium-high," not a nitpick.
- **What moved:** Fee schedule now confirmed and folded in from the W224 duplicate candidate,
  verified verbatim on my own independent fetch: Organization Classes $45/hr (virtual or in-studio);
  Drop-In Classes $10/individual (1hr; last drop-in of the month open to family/peers); Private
  Lessons priced individually; Backyard/Party classes $60/hr (2 weeks' notice). **Correction:**
  pass-1's currency claim of a "July 2026" interview is wrong — both interviews are dated 2022, and
  the page itself has not been code-updated since mid-2022. Recommend a phone/social-media check
  before treating this as "currently operating" with full confidence.
- **Catchment, per municipality:** Windsor.
- **Dated facts:** site content dated no later than July 2022 by its own build comment — treat
  "currently operating" as unconfirmed pending a fresher check, not as established.
- **Already carried:** confirmed zero hits. New, with W224 folded in as enrichment.

### W195 Family Respite Services Respite Training Portal (Autism Parent's Module)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `familyrespite.org` — Family Respite Services Windsor-Essex, already carried org-level
     (W040).
  2. URLs: `respite-workers-autism-and-your-child-parents-module` — **LOADED-OK via plain curl this
     pass, 200, 42,260 b** — a tooling correction worth noting: pass-1 recorded this host as
     "curl-blocked," requiring the Claude Browser MCP to clear a CDN bot-check; my plain curl (full
     browser headers, no hand-set Accept-Encoding) succeeded cleanly on the first attempt. Either
     the block was transient/IP-based, or the earlier finder's curl invocation was missing a header
     this pass's rotation-compliant fetch included. Logged for the tooling record, not treated as
     a contradiction.
  3. Catchment: not restated on this specific page; inherits FRS's org-wide Windsor-Essex catchment
     (not independently re-verified this pass).
  4. Population match: confirmed verbatim — "Respite Workers, Autism and Your Child: A Parent's
     Module," with the 9-section outline and the "Prepare a binder and written profile of how ASD
     affects your child" learning objective, all present in my fetch exactly as pass-1 quoted.
  5. Contact: inherits FRS's org-wide contact (519-972-9688 / info@familyrespite.org) — not
     independently re-verified this pass.
  6. Currency: page in-nav under "Resources" alongside other maintained items; not independently
     dated itself.
- **What moved:** Content fully confirmed verbatim. The one correction is procedural, not factual:
  this page is NOT curl-blocked as of this pass — a useful tooling note for future sweeps of this
  host, which may save an unnecessary browser-fallback step.
- **Catchment, per municipality:** Windsor-Essex (inherited, org-wide).
- **Dated facts:** none.
- **Already carried:** confirmed distinct from W040 (org-level row) — new granularity, a specific
  family-facing training module.

### W208 weCHC AMANI Mental Health & Substance Use Program
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `wechc.org` — Windsor Essex Community Health Centre, a real, named charity/CHC.
  2. URLs: `/amani-mental-health-substance-use-program/` — **independently fetched this pass, curl,
     200, 235,957 b** (pass-1 had NOT independently loaded this URL — it quoted only the
     WEConnectKids directory entry). This closes pass-1's own flagged gap.
  3. Catchment: confirmed verbatim — "Black youth, ages 12–29, alongside their families and
     caregivers, throughout Windsor and Essex County."
  4. Population match: confirmed — mental health and substance-use treatment, formerly "SAPACCY,"
     a real, in-population clinical service.
  5. **Contact: a major, load-bearing correction — the batch's most consequential phone-number
     finding.** The page's VISIBLE printed text says, verbatim, fourteen times: "Call **519-962-2284**
     or email amani@wechc.org." **But the underlying `tel:` href on that exact link is
     `tel:519-253-8481`** — the number pass-1 actually captured. This is precisely the addendum's
     own warning (item 12: "read the `tel:` href as well as the printed number — they differed on
     one page") realized in the wild: a caregiver reading the page sees one number; a caregiver
     tapping "Call" on a phone dials a DIFFERENT number. Both numbers are from the org's own live
     page today (2026-09-14) — this is not a stale-vs-fresh conflict, it is an internal site defect.
     **Recommend shipping BOTH numbers with the discrepancy stated explicitly**, rather than picking
     one, until a phone check resolves which is actually live for AMANI specifically (519-962-2284
     also appears as a general "Book Appointment" widget number elsewhere on the site — possibly
     the wrong number was pasted into this page's visible text during an edit that left the old
     `tel:` href untouched).
  6. Currency: page states "The AMANI Mental Health & Substance Use Program is available in eight
     communities across Ontario" — confirmed current framing.
- **What moved:** The AMANI programme page itself, never independently loaded in pass-1, is now
  confirmed — and it surfaces a real family-facing risk (a wrong dial-target) that no link check or
  status check would ever catch, exactly the class of defect the brief warns verifiers to watch for.
- **Catchment, per municipality:** Windsor and Essex County, explicitly, ages 12–29.
- **Dated facts:** none.
- **Already carried:** confirmed zero hits for "AMANI." New — ship with the phone discrepancy
  flagged prominently, not silently resolved.

### W218 MHC Healthy Body Classes
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: same as W217 (Mental Health Connections), already established.
  2. URLs: `client-programs/healthy-body` — LOADED-OK, curl, 200, 45,655 b — confirmed.
  3. Catchment: same as parent MHC — "Windsor-Essex County area" (not restated on this specific
     page, same pattern as W217).
  4. Population match: confirmed verbatim — "Nutrition/Fitness is an important component to
     physical and mental wellness," and explicitly, "Chair Exercises are offered for persons with
     limited mobility" — a concrete accessibility accommodation within the program, confirmed.
  5. Contact: 370 Erie Street East, Windsor N9A 3X3; (519) 256-4854 — same as parent, confirmed.
  6. Currency: no date stamp, live current site structure.
- **What moved:** Full activity list confirmed verbatim — Nutrition Classes, Equipment Workout
  (Windsor International Aquatic and Training Centre, 3x/week), in-house Equipment Workout, WII
  Fitness, Chair Exercises, Aqua Fitness Circuit Training, Aikido, Yoga/Meditation, Heart Walks,
  Zumba (2x/week, one virtual). Nothing refuted. No explicit "free/no cost" statement is printed on
  this specific page (it lives on MHC's About Us page per the parent row) — same sourcing caveat as
  W217/W220.
- **Catchment, per municipality:** Windsor (370 Erie St E + off-site at the Aquatic Centre).
- **Dated facts:** none.
- **Already carried:** confirmed zero hits. New.

### W229 MS Canada — Windsor office
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `mscanada.ca` (org-owned domain, confirmed live) + `eriestclairhealthline.ca` (regional
     health-information registry) — test 1's registry leg is carried by the healthline record, not
     independently corroborated on mscanada.ca's own site this pass (mscanada.ca's homepage, fetched
     independently, carries no Windsor-specific mention in its first-page content — confirming
     pass-1's own honest flag rather than resolving it).
  2. URLs: healthline `id=40359` LOADED-OK curl 200, 65,341 b; `mscanada.ca` LOADED-OK curl 200,
     166,461 b — both independently fetched.
  3. Catchment: confirmed verbatim on the healthline record — "Area Served: Chatham-Kent, Windsor,
     and Essex County."
  4. Population match: confirmed — MS-specific, not age-restricted.
  5. Contact: 1168 Drouillard Rd Unit 5B, Windsor; 1-800-268-7582; info@mscanada.ca — confirmed
     verbatim on the healthline record, plus a named contact: "Claire Devaux - Lead, Community
     Operations, 1-514-225-9551, claire.devaux@mscanada.ca."
  6. Currency: the named executive contact with title is the strongest currency signal available
     this pass; not independently dated beyond that.
- **What moved:** Nothing refuted; the address-overlap flag pass-1 raised (same street, different
  unit, as the Autism Ontario Windsor-Essex Chapter address) was NOT independently re-checked this
  pass — carried forward as an open lead, not resolved. mscanada.ca's own site still does not
  surface a Windsor-specific local page in what I fetched (homepage only; the support-groups
  subpage pass-1 partially paginated through was not re-attempted).
- **Catchment, per municipality:** Windsor and Essex County, per the healthline record; Chatham-Kent
  named too (outside the spine).
- **Dated facts:** none.
- **Already carried:** confirmed zero hits. New.

### W006 Essex Fire and Rescue Services — Sensory Support Kits
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. Entity: `essex.ca` — Town of Essex, own domain.
  2. URLs: LOADED-OK, curl, 200, 66,805 b — confirmed.
  3. Catchment: Essex (all fire trucks in the Town of Essex, confirmed verbatim: "currently
     installed on all fire trucks in the Town of Essex").
  4. Population match: confirmed verbatim — "individuals with autism spectrum disorder (ASD),
     sensory sensitivities and other communication or sensory processing needs."
  5. Contact: general Town line 519-776-7336 (this is a passive equipment/training initiative, not
     an intake program — no application contact expected or found).
  6. **Currency — a correction to pass-1's own field:** pass-1's `currency_evidence` says "undated
     in the text I extracted... a current news item." **My independent fetch confirms the article
     IS explicitly dated: "Sep 09, 2026"** — five days before this verification, genuinely current,
     and a stronger currency signal than pass-1 credited itself with.
- **What moved:** Full quote confirmed verbatim, including named quotes from Assistant Deputy Chief
  Jim Meloche and the Mayor of Essex, the full kit contents list, and the Autism Canada / Fire
  Marshal's Public Fire Safety Council partnership. Correction: the article IS dated (Sep 09, 2026),
  contra pass-1's "undated" note. Ships thin per pass-1's own honest framing — a real, sourced,
  disability-specific municipal initiative, but not something a family "applies" for; recommend
  folding into a broader Essex Fire and Rescue Services entry rather than a standalone row, exactly
  as pass-1 suggested.
- **Catchment, per municipality:** Essex only (confirmed; no other municipality's fire service was
  checked for an equivalent this pass).
- **Dated facts:** announced 2026-09-09 — current as of this verification (2026-09-14).
- **Already carried:** confirmed zero hits. New (or fold into an Essex Fire Services entry).

### W011 Handi-Transit (Windsor specialized/para transit)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: no first-party website exists (confirmed by Phase A's seven DNS-negative probes,
     re-cited, not re-tested this pass) — evidence bar is met instead through the City's own 2024–
     2027 Transit Windsor Accessibility Plan (a first-party municipal planning document) plus a
     secondary healthline record. This is the "unusual case" pattern the brief allows for.
  2. URLs: none to independently fetch — consistent with test 1's finding.
  3. Catchment: **Windsor confirmed; LaSalle genuinely unresolved.** The amendment's own deeper pass
     (a ~5-year, 201-PDF, two-council sweep of Windsor's own meeting records, January 2022 through
     September 2026) found **zero Handi-Transit contract or eligibility record anywhere in Windsor's
     own council business** — the governing agreement most likely predates 2022 or was handled
     administratively. A new, real, adjacent fact: LaSalle's own site states "The Town of LaSalle
     has an agreement in place with Transit Windsor for operation of the buses" — but this is for
     LaSalle's regular FIXED-ROUTE service, not Handi-Transit (zero "Handi" mentions on that page).
     This makes the healthline's "LaSalle and Windsor" claim more plausible on priors but still
     UNCONFIRMED for paratransit specifically — the contradiction (healthline's own "Area Served"
     vs. its own "Eligibility" line, "Residents of Windsor with physical disability") remains open.
  4. Population match: physician-signed application required, disability-gated not income-gated —
     confirmed by the only available first-party source (the Accessibility Plan).
  5. Contact: 519-966-0930; 3737 Walker Rd, Windsor — confirmed per Phase A, not independently
     re-dialed or re-fetched this pass (no source to fetch).
  6. Currency: cited inside a 2024–2027 planning horizon document — current window.
- **What moved:** Nothing resolved — the LaSalle eligibility contradiction remains genuinely open
  after now three independent sweeps (Phase A, pass-3's council-records deep dive, and this
  verification's read of both). **Closing this fully still requires a phone call to Handi-Transit
  (519-966-0930)** — explicitly out of scope for a web-only pass, as both prior passes concluded.
  Ship with the contradiction stated plainly, not resolved in either direction.
- **Catchment, per municipality:** Windsor (confirmed). LaSalle: claimed by one internally
  inconsistent secondary source, not confirmed or refuted by any primary source found across three
  sweeps.
- **Dated facts:** none.
- **Already carried:** confirmed zero hits. New.

### W015 Windsor-Essex Project Lifesaver
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: independent non-profit chapter of the international Project Lifesaver program,
     operating jointly with Windsor Police Service and the Essex County OPP detachment — confirmed
     via two independently fetched, mutually corroborating sources (its own site AND
     windsorpolice.ca).
  2. URLs: `windsor-essexprojectlifesaver.com` LOADED-OK curl 200, 16,810 b; `windsorpolice.ca/
     services/project-lifesaver` LOADED-OK curl 200, 29,602 b — both independently confirmed.
  3. Catchment: not an explicit municipality list on either source — self-described as serving "the
     Windsor-Essex community" through both regional police services; treat as inferred region-wide,
     not quoted, exactly as pass-1 flagged.
  4. Population match: confirmed verbatim — "Our Values — To provide aid to those afflicted with
     Alzheimer's, Autism, Down's syndrome and dementia disorders" (found in the homepage's own HTML,
     not merely a subpage) and, on windsorpolice.ca: "supports persons with Alzheimer's, dementia,
     and similar conditions who are prone to wandering."
  5. Contact: OPP side confirmed — Jacqueline Winand-Bacon, (519) 723-2491, c/o OPP, 1219 Hicks Rd.,
     Essex; Windsor Police Association side confirmed — (519) 969-0510, richard.derus@gmail.com /
     rderus@windsorpoliceassociation.ca, 548 Windsor Ave., Windsor. **A third address is also
     printed** — "4363 Ashfield Crescent, Windsor" — not previously captured by pass-1, worth noting
     as a possible third operating/mailing address.
  6. Currency: the live, active waitlist notice is itself confirmed present verbatim: "due to
     increased and unprecedented demand for our tracking bracelets, we are currently unable to
     provide tracking bracelets at this time... you will be placed on the waiting list."
- **What moved:** Everything pass-1 quoted is confirmed verbatim on independent re-fetch, including
  the waitlist caveat (a material fact a family needs before being sent here expecting immediate
  service) and the Theora Connect GPS-watch alternative (not independently re-confirmed on the
  specific eligibility subpage this pass, but not contradicted either). New: a third address
  (4363 Ashfield Crescent, Windsor) surfaced in the raw HTML.
- **Catchment, per municipality:** Windsor-Essex region-wide by structural evidence (dual OPP +
  Windsor Police operating addresses); not an explicit per-municipality list in either source.
- **Dated facts:** active bracelet waitlist as of this fetch (2026-09-14) — state as current, not
  as "available now."
- **Already carried:** confirmed zero hits. New.

### W020 Town of Kingsville Sensory Pad at Lakeside Park
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `kingsville.ca` — Town of Kingsville, own domain.
  2. URLs: **independently re-fetched by me this pass** (pass-1 relied on sub-agent 1's fetch only)
     — LOADED-OK, curl, 200, 70,044 b, dated "Oct 08, 2025," confirmed verbatim.
  3. Catchment: Town of Kingsville only, a single physical site (Lakeside Park) — confirmed.
  4. Population match: confirmed verbatim — "two accessible chess picnic tables and educational
     activity stencils that help promote physical, mental and social wellness."
  5. Contact: Municipal Office, (519) 733-2305, requests@kingsville.ca — confirmed per pass-1, not
     independently re-extracted from this specific article (a news post, not a contact page).
  6. Currency: dated news article, "Oct 08, 2025" — confirmed verbatim, just under a year before
     today (2026-09-14); a permanent-installation claim, not a one-off event notice.
- **What moved:** Nothing refuted — my independent re-fetch confirms pass-1's sub-agent-sourced
  content exactly, including the Rotary Club of Kingsville Southshore partnership quotes from both
  the Mayor and the Club president. Still open, as pass-1 flagged: the parent Recreation/parks page
  was not independently checked to confirm the feature remains maintained (this is a NEWS article
  about an opening, not a standing amenity page) — not re-resolved this pass either.
- **Catchment, per municipality:** Town of Kingsville only.
- **Dated facts:** installed/opened 2025-10-11 (grand opening date); article dated 2025-10-08.
- **Already carried:** confirmed zero hits. New.

### W021 Town of Amherstburg Day Camp inclusion accommodation (Recreation Services)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. Entity: `amherstburg.ca` — Town of Amherstburg, own domain.
  2. URLs: **independently re-fetched by me this pass** — LOADED-OK, curl, 200, 109,674 b,
     confirmed.
  3. Catchment: Town of Amherstburg only (Libro Credit Union Centre) — confirmed.
  4. Population match: confirmed verbatim, both the inclusion statement AND the exclusion — "The
     Town of Amherstburg's Recreation Services Division takes pride in providing an inclusive
     programming experience... That being said, **we cannot provide one-on-one care to campers. We
     do allow for the use of Family Respite and/or a social worker when attending camp.**" This
     exclusion is exactly the kind of "cannot" language the addendum instructs verifiers to read for
     — confirmed present and quoted correctly by pass-1.
  5. Contact: "the Recreation Supervisor" — confirmed still unresolved to a direct phone/email on
     this page; no correction available this pass.
  6. Currency: confirmed — a full, live, dated "Summer Day Camp 2026" schedule (July 6–August 28,
     themed weeks through the season) present verbatim.
- **What moved:** Fee confirmed and slightly more precise than pass-1's field: **$40/day + $22 Fun
  Friday fee (Fridays only), OR a Full-Week Rate of $200 (which does NOT include the Fun Friday
  fee)** — pass-1 only captured the daily rate; the weekly-rate option is a genuine addition.
  Ages confirmed as 4–11. Nothing refuted.
- **Catchment, per municipality:** Town of Amherstburg only.
- **Dated facts:** Summer Day Camp 2026 runs July 6 – August 28, 2026 (registration opened May 9,
  2026) — a seasonal, already-underway/concluding program as of today (2026-09-14); flag that this
  specific season's dates will need a refresh before next summer.
- **Already carried:** confirmed zero hits. New.

---

## Closing tally

**40/40 rows dispositioned. Zero refuted as non-existent** (matches the measured base rate this
brief documents — verification here was overwhelmingly editing, not triage).

| Verdict | Count | Rows |
|---|---|---|
| SHIP | 1 | W220 |
| SHIP-WITH-CORRECTION | 33 | W215, W217, W221, W228, W230, W231, W008, W100, W033, W035, W036, W005, W010, W014, W019, W023, W069, W072, W090, W119, W143, W158, W179, W187, W190, W195, W208, W218, W229, W011, W015, W020, W021 |
| SHIP-THIN | 4 | W111, W078, W153, W006 |
| EDIT (to a carried row) | 2 | W079 → `loc_regional_support_associates`; W151 → `loc_tvcc` |
| REJECT | 0 | — |
| ABSENCE | 0 | — |
| PHONE (phone-ledger only) | 0 rows shipped this way; 2 phone-ledger ADDITIONS recommended as part of other verdicts: `519-967-9214` (TVCC Windsor line, unconfirmed — see W151) and the W208 AMANI `tel:`/printed-number conflict (both numbers, flagged, see W208) | — |

**Movement:** 39 of 40 rows (97.5%) moved from their pass-1 state in some way — 33 by correction
(new facts, filled gaps, or flagged conflicts), 2 by structural redirection to an existing carried
row (EDIT, not a new row), 4 shipped thin with the gap explicitly tracked, and only 1 (W220)
confirmed clean as written. This is consistent with the brief's measured pattern that
SHIP-WITH-CORRECTION, not clean SHIP, is the expected outcome — completion dominated over
rejection, and nothing was refuted as non-existent.

**The three most consequential corrections:**
1. **W208 (weCHC AMANI)** — the program page's own live `tel:` href (519-253-8481) disagrees with
   its own printed, 14-times-repeated visible phone number (519-962-2284). A caregiver reading the
   page and one tapping "Call" on a phone would dial two different numbers. Neither a link check
   nor a status check would ever catch this — only reading the label against the href does.
2. **W008 (County of Essex Tax Assistance Program)** — folding W038's independently-read
   application-form findings (SIN + photo ID + an actual ODSP benefit statement required; Kingsville
   publishes no form at all and states a deadline — "last day of August," reconfirmed live today —
   that contradicts the governing by-law's own September 1 date) turns a legal-citation row into an
   operationally honest one; the 2021-05 arrears-repeal clause still needs to move from the
   rationale into the row's own `route`/`cost` fields, not just be asserted as already fixed.
3. **W036 (County of Essex Residential Services Homes)** — the per-diem rate paid to providers
   ($60 → $65/resident/day, effective 2026-04-01, split 50/50 City of Windsor/County of Essex) was
   entirely absent from pass-1's `cost` field, which captured only the resident's own income cap;
   and the County's own live page ("nine homes... 200+ people") now conflicts with a dated County
   finance report's more precise 226-bed figure — both numbers need to be reconciled, not silently
   picked.

**Every REJECT:** none — zero rows rejected this batch.

**Every `EDIT <row_id>` to a carried row:**
- **W079 → `loc_regional_support_associates`**: the carried row's own `serves_municipalities` field
  omits all nine Windsor-Essex municipalities despite RSA's own site naming "Essex... and Windsor"
  in its South West Region catchment description. No change to the routing answer (DSO South West
  remains the door, not RSA directly).
- **W151 → `loc_tvcc`**: TVCC's own site (independently re-fetched three ways: `/about`, `/services`,
  and a full 283-URL sitemap grep) confirms a "ten counties in Southwestern Ontario" self-description
  but never names Windsor-Essex or the ASI-sourced Windsor phone line — recommend adding the
  "ten counties" self-description to the row and sending the unconfirmed phone number to
  `notes/phone_ledger.md` rather than the row itself.

**Hosts that needed a client change:** none — all 51 fetches (48 from the batch's own URLs plus 3
follow-ups I added) succeeded on the first plain-`curl` attempt with full browser headers; the one
additional browser cross-check (LaSalle's VPR form) was done to rule out JS-only content, not
because curl failed, and it confirmed curl's result rather than overturning it.

**Sub-agents declared:** none spawned. All 40 rows verified directly by the primary verifier
(claude-sonnet-5), consistent with the brief's "a refused spawn is normal — do the rows yourself"
guidance; no sub-agent was attempted this batch.

**Tool-call count:** approximately 40 Bash invocations (bulk curl fetch loop, individual follow-up
fetches, grep/text-extraction passes, the Reg. 398/93 and Kingsville-tax-page follow-up fetches),
plus 4 Claude Browser MCP calls (LaSalle VPR page + form cross-check), plus file reads for the
brief documents, the batch CSV, and the 990-line amendments file.
