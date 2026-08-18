# Toronto — corrections to rows we ALREADY ship (apply during the build)

## URL repoints — CONFIRMED by curl 2026-08-18 (both 301, both still resolve)
toronto.ca reorganised its housing information architecture:
`/community-people/employment-social-support/housing-support/…` → `/community-people/housing-shelter/…`

| row | stored URL | 301 destination |
|---|---|---|
| `prog_toronto_rent_bank` (overview_url) | …/employment-social-support/housing-support/financial-support-for-renters/toronto-rent-bank/ | …/housing-shelter/financial-support-for-housing/financial-support-for-renters/toronto-rent-bank/ |
| `prog_toronto_cohb` (overview_url + contact_url) | …/employment-social-support/housing-support/rent-geared-to-income-subsidy/canada-ontario-housing-benefit/ | …/housing-shelter/access-community-housing/rent-geared-to-income-subsidy/canada-ontario-housing-benefit/ |

Not broken links — the redirects work — but the stored URL is no longer canonical, and a whole
IA moving is the kind of thing that breaks silently later. Repoint both.

## Also flagged by finder 01, to check during the build
- **All `torontopubliclibrary.ca` URLs now 301 to `tpl.ca`.** No live row carries one (checked),
  but any TPL row this batch adds must use tpl.ca.
- **Preschool Speech and Language, Blind-Low Vision Early Intervention and the Infant Hearing
  Program transferred from Toronto Public Health to Surrey Place effective 2022-04-01.** Our three
  provincial rows name MCCSS and delegate delivery to "regional lead agencies", so no row is wrong
  today — but `loc_surrey_place` should carry the three designations, and any answer that routes a
  Toronto family to TPH for these is wrong.
- **Toronto snow clearing is now universal** ("without the need for a separate assistance
  program", page modified 2026-07-16). No live Toronto row carries a snow-clearing registration —
  checked — but do not add one from an older source.

## ⚠ CORRECTIONS THAT TURNED OUT NOT TO APPLY — checked, and our row was already right
Recorded deliberately. Finding 2 of W0 Part 1 says expect ~25% of a backlog to be refuted by
verification; this is the mirror image, and it is just as real: **a finder's "correction" can be
a correction to the world, not to us.** Applying these blind would have damaged correct rows.

- **Welcome Policy amounts.** Finder 05 flagged that the amounts rose to $683.04 / $314.60 from
  the "$494/$230 still circulating". Our row already carries ~$683 / ~$314 (verified 2026-06-03)
  and is current. Confirmed independently 2026-08-18. **No edit.** (Worth a `last_verified_date`
  bump only, and the exact cents are worth carrying: $683.04 and $314.60.)
- **TTC Support Person Assistance Card link rot.** Finder 05 flagged link rot on a row we ship.
  Curl 2026-08-18: our stored `ttc.ca/Fares-and-passes/Support-Person-Assistance-Card` returns
  **200, no redirect**, and the stored application-form PDF on `cdn.ttc.ca` also returns 200. The
  rot is on **TTC's own index page**, which points at a dead legacy path — not on our row. Our
  row's own note already records that the `/Other-passes/` variant 404s. **No edit.**
- **`ttc.ca/wheel-trans`** — 200, no redirect. **No edit.**

## Real corrections from the news sweep, to APPLY (each still needs its own source read at build)
- **COHB Toronto allocation cut ~80%** — $38M (2024) → $19.75M (2025) → **$7.95M (2026)**, with
  only ~40 more households to March 2026 (Mayor's letter to Executive Committee, 2025-09-26).
  We ship `prog_toronto_cohb` and it currently reads as an open door. **This is the most
  consequential correction in the Toronto sweep** — it is the difference between "apply" and
  "the allocation is committed; here is what to do instead".
- **Wheel-Trans tokens/tickets/day passes ended 2025-12-31**; mall pickup restricted from
  2025-12-07. Depth on `prog_ttc_wheel_trans`.
- **Wheel-Trans Legacy re-registration nearly complete** (~1,000 riders left) — a Legacy rider can
  be re-assessed to "conditional" and lose door-to-door service. This is a live failure moment
  for exactly our population and nothing in our row warns about it.
- **CDCP became primary payer 2024-08-01**, ahead of ODSP/OW/Healthy Smiles dental. Interaction-tier.
- **Multi-Year Accessibility Plan 2020-2024 → Disability Inclusion Action Plan 2025-2029** (adopted
  July 2025). Reference only.
- **Community Bus route 403 renamed** "Don Mills South" → "South Don Mills".

## The respite registry — a real Toronto HOLE, and our data was already half-right
- **`respiteservices.com` / `supportyourway.ca` ceased 2025-04-01.** Geneva Centre (a carried
  Toronto org) gave up the host role. The retired site now serves a static list of the surviving
  REGIONAL hosts — Halton = CWSDS · Peel = CDRC Peel · York = YSSN · Simcoe = Empower Simcoe +
  Catulpa · Hamilton = Rygiel · Ottawa = Service Coordination Support · Durham = Durham Family
  Resources — **and Toronto is not on it.** Geneva Centre was both the province-wide host and the
  Toronto host; when it exited, Toronto's respite-matching registry went with it and was never
  reassigned. Surrey Place's *current* DSO referral list still sends families there with a phone
  number, so a Toronto caregiver following it today reaches nothing.
- **CHECKED against `data/`: no row of ours routes a family to respiteservices.com.** The only
  mention is a note on `loc_rygiel_supports` which ALREADY records the 2025-04-01 wind-down. So
  this is not a four-area correction — it is a **Toronto verified absence** for the
  `respite_provider` cell, and a routing fact worth carrying: there is no central registry; the
  route is agency by agency.
- **One real error in that note, though:** it says respiteservices.com was "formerly
  Rygiel-hosted". Rygiel is the HAMILTON regional host; the province-wide site was hosted by
  **Geneva Centre**. Fix the note.

## Lumenus / Griffin — already right, with one improvement available
`loc_lumenus_griffin` stores `lumenus.ca/programs-and-services/lcsn-formally-known-as-gcsn/`,
which returns **200** (curl 2026-08-18); the finder's `/programs-services/lcsn/` 301s to exactly
that URL. Our row already carries the merge in its notes. **The improvement is the NAME**: the row
still leads with "Griffin Community Support Network" while the operator now calls it Lumenus
Community Support Network (LCSN). Rename, and keep "Griffin"/"GCSN" as everyday names — referring
clinicians and families will say Griffin for years.

## Surrey Place — a REFRESH TRIGGER, not a row edit (standing ruling, dossier §7c-bis)
OPSEU members struck **2026-05-25** and the strike was still live at the time of this sweep
(site banner; CityNews 2026-07-03: "most families… have experienced significant changes to their
services"; a published 6–8 week Urgent Response delay). This is temporary, so **no row changes**.
It is recorded because of its REACH: Surrey Place simultaneously holds SmartStart Hub, DSO Toronto
Region, the Preschool Speech / Infant Hearing / Blind-Low Vision lead-agency designations, OAP core
clinical services, and now Safer Steps My Way. One dispute degrades five of Toronto's developmental
front doors at once. E2 re-checks it; if it resolves by closing or transferring a program, THAT is
a row edit.

## ⏰ TIME-CRITICAL — `prog_toronto_fair_pass` goes stale in 13 days
**VERIFIED DIRECTLY at ttc.ca 2026-08-18** (not from a finder's summary): the **Fair Pass Transit
Discount Program TTC Monthly Pass is discontinued as of 2026-08-31**, along with the Adult, Youth
and Senior monthly passes and the Youth/Senior 12-month passes. From **2026-09-01** it is replaced
by **monthly fare capping**: Fair Pass customers paying with the same PRESTO card (or PRESTO in a
mobile wallet, Interac debit, or credit card) **ride free after 47 paid trips in a calendar
month**; a "paid trip" is the first tap of a two-hour transfer window.

Our row currently says, in the field a family actually reads: *"about 36% off single rides and 21%
off the monthly pass"*, and `typical_annual_value_notes` carries *"21% off the adult monthly pass
(~$32.75/month)"*. **Both are wrong from 2026-08-31.** The single-fare discount (~36%) survives.

**Our row was already half-right**, and this is worth recording: its notes carry
*"RECENCY: all current clients must re-apply in 2026 to confirm eligibility; Sept 2026 TTC
fare-capping change."* Someone saw this coming. What did not happen is the follow-through into
the served prose — which is the whole argument for a scheduled refresh trigger rather than a note.

Also from the same page, and it changes the answer's shape: **Fair Pass eligibility review
restarts 2026-08-01** (page modified 2026-07-22), with thresholds below 75% LIM-AT —
**$22,691** single / **$32,090** two persons, updated February 2026 on LIM-AT 2023 data.
OW/ODSP/child-care-subsidy recipients still provide no income documents.

## Other verified corrections from the council sweep, to apply
- **`prog_toronto_property_tax_relief`** — our note already says "income capped ~$62k", which is
  correct for 2026. Add the **2026 deadline: 2026-11-02** (and note the 2025 tax year's separate
  2026-03-02 deadline). Threshold rose 5% to $60,000 in 2025 and to **$62,000** for 2026.
- **`prog_toronto_public_health_dental`** — TPH clinics are **now enrolling adults 18–64 under the
  Canadian Dental Care Plan**, free for incomes under $70,000 (page modified 2026-02-12,
  enquiries 416-338-7600). That is the practical access route for a working-age disabled
  Torontonian and our row does not have it. ⚠ The City's own sibling page `/free-dental-care/`
  (modified 2024-07-12) still describes the old structure — the City contradicts itself; use the
  2026 page.
- **SSHA → Toronto Shelter and Support Services (TSSS)**, and social-housing funding/oversight
  centralised under the **Housing Secretariat**. Any "SSHA" administering-body string is stale.
- **SPIDER → STAR** (Situation Table for Housing at Risk), launched July 2025.
- **`prog_toronto_access_to_housing`** — MyAccesstoHousingTO widens to Affordable Rental homes in
  **Q3 2026**, one application form, choice-based cycles every two weeks, and an explicit
  "applicants must be able to live independently with or without supports" clause.
- **`prog_ttc_support_person_card`** — TTC's own page now states that **support person cards from
  other GTA transit agencies and Ottawa are valid on the TTC** (corroborated by Durham Region
  Transit and Metrolinx; undated on the page). A genuinely cross-area fact.
- **Air conditioners are now a standardised medically-based item** through the Hardship Fund and
  for OW/ODSP recipients — Council item EX31.2, 2026-05-12, $1.06M added, up to 2,400 units in
  summer 2026. Belongs on the Hardship Fund and TESS Medical Items rows. (The standalone Air
  Conditioner Assistance Program itself is seniors/pregnancy/infant only — out of scope.)
- **Toronto OW employment services moved from TESS to Employment Ontario in March 2025** under
  Integrated Employment Services; the Purchase of Employment stream ended 2025-06-30. Telling a
  family "your Toronto OW caseworker handles employment supports" is wrong from that date.

## Org-level verification (a 211-finder sub-agent checked 10 orgs against their OWN sites, 2026-08-18)
This is the six-test bar applied properly, and it is where the directory-vs-source gap shows.

- **⚠ A `$120/day` adult-day-program fee is attributed to Community Access Learning Centre by the
  index, and CALC's own site publishes NO price, NO street address and NO catchment at all.** The
  identical figure IS published by SAAAC for its Living'N'Learning program. Both are Scarborough
  adult day programs. Not asserting a transposition — but the CALC figure has no independent
  corroboration and **must not ship**. The index's 4301 Weston Rd address for CALC is likewise
  absent from CALC's own site (zero hits for "4301", "Weston" or "M9L" across all seven pages).
- **Salvation Army Broadview Village's TLS certificate has EXPIRED.** Plain curl fails; a family
  in any normal browser hits a full-page security interstitial. A live defect, independent of
  anything else, and worth telling them.
- **The index's OPSEU strike advisory on Broadview could not be confirmed or refuted from the
  org's own site** — zero mentions of strike/OPSEU/labour across nine pages, BUT its own
  "Update Notices" channel last published **2023-03-01**, so the silence proves nothing in either
  direction. Phone, don't fetch.
- **Broadview gates Residential/SIL/Respite/CEPE on "over 18 AND receiving ODSP"** — a hard
  condition on top of having a developmental disability, and exactly the eligibility-prose trap.
- **DANI is substantially a VAUGHAN organisation** — two of three campuses in Vaughan, a 905
  number, only Magnetic Campus in Toronto. Scope it honestly or not at all.
- **"Rotary Cheshire Apartments" is a retained legacy name**, not a separate entity — it is the
  Canadian Helen Keller Centre's 16-unit building at 422 Willowdale Ave. CHKC's new 56-unit
  building at 150 Eighth St was "due to open Spring 2026" and the site has not been updated since;
  **do not record it as operating.**
- **Variety Village's membership subsidy is real and income-tested** (application + income
  documentation + a conversation with Membership Services), but the threshold, amount, term and
  whether it extends past membership to camp are NOT published — do not guess them. Separately:
  **camp 1:1 support is $690.00/week ON TOP of the camp fee** and is mandatory for any camper
  needing personal care. That is a large, easy-to-miss cost and exactly the kind of operational
  fact a family finds out too late.
- **PACE Independent Living contradicts itself** on the same page — "nine service providers" vs
  "the five participating agencies". Reported as found, not resolved. Its real front door is
  **not PACE**: applications go to the Attendant Service Application Centre at CILT, 416-599-2458.
- Freshness spread across the ten, worth carrying into E2: freshest are CHKC (a September 2026
  calendar already posted), SAAAC (news to 2026-08-06) and Variety Village (Fall 2026 guide);
  weakest are Cota (nothing newer than 2025, a COVID-era notice still up) and CALC (newest post
  2025-09).
