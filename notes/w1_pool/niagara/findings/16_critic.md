# Niagara — adversarial critic pass 1 — FINDINGS (finder block format)

Critic: fresh agent, 2026-08-21. Pool frozen at ec08e011cc86 (verified at start).
These are the candidates I can evidence that are in NO finder file (finds 1–2), plus two
finder-surfaced items I completed to the six-test bar (finds 3–4). The ~25 finder-authored
candidates that exist in the corpus but NOT in the frozen pool are in `16_critic_hunt.md`
(loop audit) — they are dropped work, not new finds, and are counted separately.

### Community Integration through Co-operative Education (CICE) — Niagara College
- **What it is:** A two-year Ontario College Certificate program for students with intellectual
  disabilities — academics plus field placement, with learning-facilitator support.
- **Who runs it:** Niagara College (public college — an "institution as provider surface").
- **Which municipality/municipalities:** Niagara-on-the-Lake (Daniel J. Patterson Campus) —
  NOTE: this lands a real service in the municipality the W1 brief flagged as thinnest.
- **Catchment:** open enrolment; students from across Niagara (and beyond) attend.
- **Disability hook:** verbatim — serves *"individuals with intellectual disabilities and
  significant learning challenges"*. Admission requires *"a level of independence that does not
  require constant support or supervision"* and the ability to manage own transportation — a
  real exclusion, read per test 4.
- **Ages:** post-secondary (OSSD/OSSC/Certificate of Accomplishment or mature student).
- **Cost / value:** tuition-based (2026–2027 tuition estimates published).
- **How to apply:** ontariocolleges.ca application + interview; program contact 905-641-2252
  ext. 4113.
- **URLs:** `https://www.niagaracollege.ca/liberal/program/cice/` — LOADED-OK (page title
  "Community Integration Through Co-operative Education (CICE) Program | Niagara College").
  ⚠ `…/ceat/program/cice/` 404s — the program moved divisions; store the `/liberal/` path.
- **Contact:** 905-641-2252 ext. 4113 (program page).
- **Currency evidence:** 2026–2027 intake terms (Fall 2026 → Winter 2028) and 2026–27 tuition
  on the live page; the CICE Experiential Learning Lab at the NOTL campus was dedicated after a
  $100K Ontario Paper Thorold Foundation gift (local news, 2025–26).
- **Confidence:** high.
- **Modality + provenance:** critic pass — Niagara College was named NOT SWEPT by
  `08_axes.md`/`08_axes_subC` (institutions axis, partial); repo precedent
  `prog_georgian_college_cice` shows CICE is a carried row class; own-site read confirmed.
- **Already carried?** `grep -i CICE data/*.csv` → `prog_georgian_college_cice` only (Barrie).
  Niagara College CICE is NEW. Corpus grep: 0 mentions in all 15 Niagara finder files.

### Special Olympics Ontario — Niagara communities (St. Catharines–Thorold, Niagara Falls, Welland, Port Colborne, West Niagara)
- **What it is:** Volunteer-run community sport clubs for people with intellectual disabilities —
  the adapted-sport per-municipality layer beyond Brock Niagara Penguins (which is
  physical-disability parasport; these are the intellectual-disability counterpart).
- **Who runs it:** Special Olympics Ontario, South Central district, via per-community councils.
- **Which municipality/municipalities:** SOO's own district register names FIVE Niagara
  communities: **St. Catharines, Niagara Falls, Welland, Port Colborne, West Niagara** (the
  St. Catharines council states it covers St. Catharines–Thorold).
- **Catchment:** per community; the district page assigns each a Community Coordinator.
- **Disability hook:** verbatim — programs for *"individuals with intellectual disabilities"*.
- **Ages:** youth and adult streams (St. Catharines lists age-specific young-children programs).
- **Cost / value:** community sport club fees (varies by club).
- **How to apply:** via the community coordinator / club registration
  (stcatharines.specialolympicsontario.ca "Get Involved").
- **URLs:** `https://stcatharines.specialolympicsontario.ca/about-us` — LOADED-OK (sports list:
  5- and 10-pin bowling, basketball, bocce, figure skating, golf, powerlifting, softball,
  swimming, speedskating); `https://www1.specialolympicsontario.com/districts/south-central-ontario/`
  — LOADED-OK (the five Niagara communities enumerated).
- **Contact:** community coordinators via the district page; St. Catharines site contact form.
- **Currency evidence:** live registration surfaces and a current fundraising page
  (crowdchange team); the partner page at Niagara United Soccer Club describes an active
  partnership. ⚠ The About page itself is undated — verifier should confirm the current season
  with one call; confidence marked accordingly.
- **Confidence:** medium-high — existence, structure and hook are first-party from SOO's own
  register; season currency is the weak leg.
- **Modality + provenance:** critic pass — `06_snowball_hunt.md` declared Special Olympics
  Ontario's Niagara communities **UNRESOLVED (blocked source, "the largest single gap in my
  leg")**; settled here with one WebSearch + two fetches.
- **Already carried?** `grep -i 'Special Olympics' data/*.csv` → 0. Corpus: hunt-file mention
  only (as the unresolved block). NEW.

### Vision Loss Rehabilitation Canada — St. Catharines clinic (first-party completion of a dropped finder item)
- **What it is:** The vision-loss rehabilitation provider's Niagara-side clinic (orientation and
  mobility, independent-living skills for people with sight loss).
- **Who runs it:** Vision Loss Rehabilitation Canada (VLRC, the CNIB-affiliated healthcare arm).
- **Which municipality/municipalities:** St. Catharines; serves the Niagara side (the carried
  row `loc_vlro_halton_peel` is the wrong catchment for Niagara).
- **Catchment:** the locations page lists a dedicated St. Catharines clinic; regional catchment
  wording not stated on that page — verifier to confirm the twelve-municipality reach.
- **Disability hook:** vision loss rehabilitation — population-definitional.
- **Ages:** all ages (VLRC standard); confirm at verify.
- **Cost / value:** OHIP-funded/no-charge rehabilitation services (VLRC standard); confirm.
- **How to apply:** by referral or self-referral via 1-844-887-8572.
- **URLs:** `https://visionlossrehab.ca/en/locations` — LOADED-OK: **"245 Pelham Rd, Unite 204C,
  St. Catharines ON, L2S 1X8"** (sic, "Unite"), 1-844-887-8572, "Services by Appointment,
  Monday to Friday, 8:30 - 4:30".
- **Contact:** as above, from the locations page.
- **Currency evidence:** live locations register on the org's own site, read 2026-08-21.
- **Confidence:** medium-high (own-site; catchment prose thin).
- **Modality + provenance:** `02_211index.md` surfaced "Vision Loss Rehabilitation Canada –
  St Catharines" in its lower-priority in-scope list; the item never became a pool row (see
  loop audit); critic completed the first-party leg.
- **Already carried?** `grep -iE 'CNIB|Vision Loss' data/*.csv` → `loc_vlro_halton_peel` and
  library/CELA rows only. The Niagara clinic is NEW.

### March of Dimes Canada — After Stroke / SOS Niagara (currency assist on a dropped finder item)
- **What it is:** MODC's After Stroke navigation program plus the in-person **"Survivors of
  Stroke (SOS) Niagara"** peer support group.
- **Who runs it:** March of Dimes Canada.
- **Which municipality/municipalities:** Niagara Region (group listing); After Stroke intake is
  national/virtual with local delivery.
- **Catchment:** Niagara Region per the afterstroke.ca peer-support directory.
- **Disability hook:** stroke survivors and their caregivers — population-definitional.
- **Ages:** adults.
- **Cost / value:** free.
- **How to apply:** afterstroke.ca intake; peer-group directory listing.
- **URLs:** `https://www.afterstroke.ca/support-groups-2/` (directory naming SOS Niagara) ·
  `https://www.marchofdimes.ca/en-ca/programs/afterstroke` — surfaced by search; directory
  page is the evidence for the Niagara limb.
- **Contact:** via afterstroke.ca.
- **Currency evidence:** live 2026 peer-support directory — this closes the currency gap
  `06_snowball_subA_funders.md` flagged ("2021 is the only dated evidence — currency unproven").
- **Confidence:** medium — the SOS Niagara listing was read via search-result synthesis; the
  verifier should load the directory page body directly.
- **Modality + provenance:** funder-leg finding (NCF grantee, $40,000 "expanding the After
  Stroke program throughout Niagara Region") that never became a pool row; critic added the
  currency leg.
- **Already carried?** 13 March of Dimes hits in data/, none Niagara
  (`prog_modc_hamilton_young_stroke` is Hamilton-only). NEW as a Niagara delivery point.
