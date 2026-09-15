# batch_1 — AMENDMENTS from passes 2–3 and the critic, per row

**Read this before any verdict.** The batch CSV carries each row's PASS-1 values. Every block
below was written later, against that row, and quotes both sides. Where the two disagree,
the LATER block is the claim to test — and your 'what moved' line says which of the two the
source actually supports.

## W056 — March of Dimes Canada
### from `11_pass2_gapfill.md` — Windsor After Stroke (March of Dimes Canada) — weekday RESOLVED
**What pass 1 recorded (in `04_provlocal.md`'s sub-agent A hunt record, not written as its own
register row):** a conflict between a directly-fetched page ("Second Tuesday of each month,
2-4pm") and an earlier WebSearch-engine paraphrase that said "Thursday" — flagged as
unresolved, not silently picked.

**Re-fetched this pass, same page, same quote confirmed verbatim:**
> "Dates & Times: Second Tuesday of each month, from 2 pm – 4 pm. Who would benefit from this
> group? Anyone living in Windsor Essex and the surrounding area who has been impacted by
> stroke."

**Resolution: TUESDAY is correct** — the org's own current page is unambiguous and was read
twice, by two different agents, on two different passes, with the same result. The "Thursday"
value was a WebSearch-engine artifact and should not be carried anywhere.
- **What it is / Who runs it:** A peer support group for stroke survivors, operated by March of
  Dimes Canada (already carried org, W056) under its "After Stroke" program brand.
- **Which municipality/municipalities:** Windsor (meeting location not captured this pass).
- **Catchment:** "Anyone living in Windsor Essex and the surrounding area who has been impacted
  by stroke" (org's own words).
- **Disability hook:** stroke-impact peer support, explicit.
- **URL:** `https://www.afterstroke.ca/supportgroups/windsor-after-stroke/` — LOADED-OK (curl,
  200).
- **Confidence:** high on the weekday; the venue/registration route was not re-captured this pass
  (out of scope for this specific gap).
- **Modality + provenance:** 11_pass2_gapfill, pass-2 brief item 8 ("the Windsor After Stroke
  weekday").
- **Already carried?** Parent org March of Dimes Canada is W056; this specific support-group
  detail is a sub-fact of that row, not a separate candidate.

---

## W002 — Affordable Pass Program (APP)
### from `11_pass2_gapfill.md` — Affordable Pass Program (APP) — CORRECTION to W002 (fee figures)
**What pass 1 recorded (W002, `cost` field):** "Windsor: adult 30-day pass $63.00 (vs full
~$123.50 at 49% off), youth $43.50 (Phase A figures, not re-verified this session — flag for the
extractor/verifier to re-check against a live fare page)."

**What the City's own council-approved 2025 fee schedule says, verbatim (extracted from
`council_pdfs/Council_2025_02-24_ConsolidatedAgenda.pdf`, the 2025 User Fees By-law schedule
tabled and carried at the Feb 24, 2025 Council meeting):** "Transportation City Service Adult 30
Day Affordable Pass Program (APP) N $60.18 30 Days" and "Transportation City Service Youth 30
Day Affordable Pass Program (APP) N $41.31 30 Days."

**Both sides, reconciled:** the figures differ by a few dollars ($63.00 vs $60.18 adult; $43.50
vs $41.31 youth) and are NOT simply a stale-vs-current split — the council fee schedule is
council-APPROVED but the citywindsor.ca fare page Phase A read may reflect a subsequent in-year
adjustment (HST-inclusive vs ex-HST presentation is one plausible explanation; the by-law
schedule's "N" flag in the HST column for this line was not resolved this pass) or the two
sources may simply be for different pass-cycle years. Recorded as an open discrepancy, not
silently resolved either direction — a verifier should pull the CURRENT (2026) fee by-law
schedule and reconcile before this ships.
- **URLs:** `council_pdfs/Council_2025_02-24_ConsolidatedAgenda.pdf`, from
  `https://www.citywindsor.ca/documents/city-hall/city-council-meetings/Council%202025/02-24/ConsolidatedAgenda.pdf`
  — LOADED-OK (curl, 200, 5,675,230 b; pypdf-extracted, fee schedule appears mid-document).
- **Confidence:** medium — the by-law text is unambiguous; the reconciliation with the fare page
  is not yet resolved.
- **Modality + provenance:** 11_pass2_gapfill via the council-business sweep (pass-2 brief item
  1), an unplanned bonus find from the same PDF batch, not one of the brief's named gaps.

---

### from `16_critic.md` — Loop audit — claims in the pool that do not check out
**L1. Pass-2 and pass-3 corrections were written correctly and never landed (W2 audit 1).** Sample of nine correction/amendment blocks — W002 (APP fee), W049 (Children First Kingsville office), W117 (PSRC self-referral), W008 (by-law 2021-05), W011 (Handi-Transit/LaSalle), W054 (CNIB suite/phone), W186 (Crown ODSP billing), W036 (RSH per-diem), W113 (CCÉS rosters): **9/9 quote both sides; 9/9 name a row that exists; 0/9 changed the named row.** The frozen register still says W002 "$63.00" (council schedule: "$60.18"), W049 contact "105-2565 Ouellette Ave" only (home page: "1620 Jasperson Drive in Kingsville"), W186 cost "private-pay, fee not stated" (Crown: "DIRECT BILLING … FOR THE ONTARIO DISABILITY SUPPORT PROGRAM"), W036 cost with no per-diem ($60→$65 from 2026-04-01), W054 contact still flagged "not independently corroborated" (pass 3 corroborated it three ways). `windsor_verify_selected.csv` (214 rows) inherits every stale value — the verifiers will re-verify pre-correction numbers. Mechanism: the extractor's `clean_name` drops the "— CORRECTION to Wnnn" tail and `already_present` then suppresses the block as a duplicate of the row it was meant to amend; no one folded corrections by hand. The commit message's "+44 → +36" counts blocks that survived that filter, so amendments are invisible to the curve too.

**L2. One correction is itself half-refuted.** 15_pass3_records says W008 "does not carry this amendment at all". W008's `rationale` reads "By-law 04-2004 as amended by By-law 2021-05", and Phase A line 114 already states "2021-05 removed the old rule that all arrears be paid first". What the register genuinely lacks is the arrears CLAUSE in `route`/`cost`. The correction's claim of difference is overstated — the brief's "a difference cannot be evidenced from one side" rule, in its mild form.

**L3. A finished, evidenced find was lost at ingest and the extractor reports nothing missing.** 09_axes_b `### MS Canada — Windsor office` (full six-field block, medium-high) is in no register row. Reproduced with the script's own functions: `clean_name("MS Canada — Windsor office")` → "MS Canada" → `tokens` → `['canada']` (the 2-letter "MS" is dropped) → `already_present` against the name+urls haystack (line 463) is True because "canada" occurs in "Kidney Foundation of Canada", "March of Dimes Canada", "Vision Loss Rehabilitation Canada". The dry run printed "extractor found 0 candidate blocks not represented" — a well-formed zero. Defect class: any name whose only ≥3-character non-stop token is a generic word is silently suppressed. Same rule suppressed 11's "Windsor After Stroke (March of Dimes Canada)" under W056.

**L4. Phase-A-named leads that no finder wrote.** Phase A's extractor note lists eleven Phase-B leads "to be written as `### <Name>` blocks by the finder". Written: P2P (W001), Snow Angels (W009), windrow (W010), County tax by-law (W008/W038), Sun Parlor (W163), community paramedicine (inside W035), RSH (W036), WEC CONNECT (W158), Caldwell health (W104), CSC CareLink (W097). **Not written: ACS CareLink and SECC Erie Shore transit (2 of "CareLink ×3") and Access County T.H.R.I.V.E.** I checked Access County (healthline id 41341, `accesscounty.ca`): youth outreach + transitional housing, "Children and youth", no disability hook — correctly droppable, but it was never dispositioned, and the other two are the finds above.

**L5. Register hygiene.** (a) `proposed_disposition` is `VERIFY-FIRST` for 228/228 rows — the finders' own dispositions (lead / scope-out / contrast / absence) were flattened; (b) non-candidate headings ingested as rows: W110 "Legal finding", W114 "Contrast", W115 "Lead, not evidenced as a fee-for-service FI" (the finder's disposition became the NAME), W113 "Csc Providence & Viamonde" (two boards, one row), W155 (flagged "likely scope-out") — W110 and W114 are in `windsor_verify_selected.csv`; (c) seven names truncated at an em-dash inside a parenthesis (W032, W080, W130, W135, W138, W156, W168); (

### from `16_critic_hunt.md` — Loop audit — method
- **Audit 1 (corrections quote both sides / row exists / landed):** located every "CORRECTION|amendment|enrichment" heading in files 11–15 by grep; read nine blocks in full (W002, W049, W117, W008, W011, W054, W186, W036, W113); checked each named id exists in the register (python); checked the named field for the corrected value by regex (`60\.18`, `Jasperson`, `2021-05|arrears`, `laserfiche`, `253-1900|Suite 200`, `ODSP|direct billing`, `\$65|per diem`, `self-referral`, `CCÉS|roster`). Result: 9/9 both-sided, 9/9 rows exist, 0/9 landed. Same regex on windsor_verify_selected.csv W002: stale.
- **Extractor:** ran `python3 scripts/w1_extract_pool_candidates.py --area windsor --pool-dir notes/w2_pool --dry-run` (flags as documented; output: "selftest OK … register has 228 rows; extractor found 0 candidate blocks not represented in it"). Imported the script as a module and called `clean_name` / `tokens` / `already_present` on "MS Canada — Windsor office", "Windsor After Stroke (March of Dimes Canada) — weekday RESOLVED", "Amherstburg Community Services", "South Essex Community Council", "Erie Shores HealthCare" against (a) register names, (b) name+urls haystack (script line 463). MS Canada: False vs names, True vs haystack → the suppression. Read lines 53–133, 163–210, 418–470, 560–575 of the script.
- **Heading-vs-register reconciliation:** my own python over every non-hunt finder file — every block with a `**What it is / Catchment / Disability hook**` field, name cleaned at the em-dash, token-matched to register names. Six unmatched: Karis edit (present as W115 under a label name), WEEG (unreachable lead), PSAP statement (scope fact), Windsor After Stroke, UWindsor SAS (students only — out of scope), IndustryMOVERS special-needs classes (present as W190). ⚠ My first version of this check treated an empty token set as present — the same bug as the extractor's; caught by grepping the register for "MS Canada" directly. MS Canada was then confirmed missing by three independent greps.
- **Duplicates:** Jaccard/containment over cleaned names → 9 exact-org pairs + 6 org/programme-list pairs (listed in the report). False pairs rejected by reading: COHB/WEHB, CLEC/CLW, WPS VPR/LaSalle VPR.
- **Audit 2 (absences after the search wall):** grep of all 24 hunt files for "ran out of search|budget|200 of 200|exhaust"; read the surrounding sections in 03, 04 (lines 170–200, 295–325, 555–575), 05, 06, 06_sub_seac, 06_sub_healthline, 08, 09, 10 (15–60, 200–260), 13, 14 (1–130). Traced each named post-wall absence to its later disposition (report L6).

## W003 — Kingsville Youth Recreation and Culture Fund
### from `01_municipal.md` — Sub-agent 1 — verified absences and unresolved leads (not written as candidates)
Carried forward into the hunt record verbatim (see `01_municipal_hunt.md`); summarized here for
the register:

- **Verified absences, grain + method stated per municipality:** Windsor's and Essex's own
  dedicated "accessibility" pages are AODA-compliance-only (the real family-facing services sit
  elsewhere, under Recreation — already captured above); Essex's Emergency Planning page has no
  vulnerable-person/registry content; Kingsville and LaSalle have no accessible-parking
  enhancement beyond a townwide free-parking policy that already covers everyone; LaSalle's and
  Tecumseh's own day-camps pages have no disability-specific inclusion content beyond generic
  staff training; Tecumseh's and Leamington's own "accessibility" pages are AODA-only; Tecumseh
  and Leamington have no discoverable accessible-parking program page at all (sitemap-verified);
  **Pelee: all four axes absent, confirmed via a full 91-page WordPress sitemap enumeration plus
  a full-text keyword sweep of the four most topically relevant pages** — consistent with, and
  independently corroborating, sub-agent 2's separate by-law-register-level Pelee sweep above.
- **Leads that did NOT clear the evidence bar (handed off, not written as candidates):**
  (1) **Lakeshore Sensory Friendly Skates** at the Atlas Tube Recreation Centre — a real 2023
  program (Belle River District Minor Hockey Association) with no corroboration on the current
  activity-guide page; needs a phone check before it's golden-gate-ready. (2) Leamington's camp
  readiness language implies family-arranged 1:1 support is accepted, but no dedicated
  application route or contact was found. (3) **Town of Essex vulnerable-persons registry** — a
  May 2024 CTV News story reported council "moving toward establishing" one (framed around
  power-outage emergency preparedness, not clearly disability-specific); the current Essex
  Emergency Planning page shows no trace of it today — status genuinely unresolved (stalled,
  renamed, or absorbed elsewhere), not a confirmed absence. (4) City of Windsor's "Children
  First" Resource Consultant program (0–6 special needs via licensed child care) and the CMSM
  "Inclusion Network" advisory committee — found but not fully investigated; may already exist
  in Layer 1 as a CMSM/regional row and should be checked there before being re-added.
  (5) **Not swept, explicitly time-boxed rather than silently skipped:** Lakeshore's own
  accessible-parking and vulnerable-persons-registry pages; a full keyword sweep of Kingsville's
  camps page (only partially read); five more citywindsor.ca sitemap hits
  (`accessible-playgrounds`, aquatics-centre accessibility, special-needs housing, Transit
  Windsor's own accessible-service page, and an emergency-preparedness "consider special needs"
  page) were identified but not fetched.
- **"I ran out of search":** sub-agent 1 used 6 WebSearch calls (VPR/LaSalle/OPP-detachment
  disambiguation) before hitting the same tree-wide "200 of 200" exhaustion sub-agent 2 hit; all
  work after that point (the bulk of the sweep — 6 more municipal hosts plus all of Pelee) used
  direct curl + sitemap enumeration only, which it reports as being at least as effective for
  small municipal sites.

---

## W007 — City of Windsor Property Tax Deferral Program (Low Income Seniors or Persons with Disabilities)
### from `11_pass2_gapfill.md` — City of Windsor Tax Relief Program — Extreme Poverty or Sickness (Section 357(1)(d.1))
⚠ **Promotion, not a fresh find.** W007's own `already_carried` field already named this exact
program in passing ("Same page, worth flagging alongside — not a separate row — see note: the
s.357(1)(d.1) 'Extreme Poverty or Sickness' relief..."), and pass 1 deliberately declined to
author it as its own row. Because W007's row text already contains "tax", "relief" and
"program", the extractor's own `already_present()` token-containment check will (correctly, by
its own stated logic) match this heading against W007 and NOT list it as a new candidate in a
dry-run — this is flagged here explicitly so a human verifier reads this block rather than
assuming the extractor's silence means nothing changed. What follows is the full six-test
evidence pass 1 chose not to gather; a verifier should decide whether this ships as its OWN row
(distinct eligibility, distinct application window, distinct outcome — cancellation, not
deferral) or as an expanded note on W007. This project's own judgment: it should ship separately
— a deferral and a cancellation are different benefits with different forms and different
outcomes for a family, and conflating them under one row would bury the sickness/disability
stream a caregiver searching "tax relief disability Windsor" needs to find.

- **What it is:** An annual property-tax cancellation/reduction program for owner-occupiers in
  extreme poverty or sickness, run alongside (but distinct from) the Tax Deferral program
  (already carried as W007). Two eligibility streams: Category 1 (income below a published
  low-income table) and Category 2 (sickness, via an optional Attending Physician's Form), both
  requiring Category 3 (asset ceiling) and Category 4 (home CVA ceiling).
- **Who runs it:** City of Windsor, Office of the City Treasurer / Property Valuation &
  Administration (municipal, direct administration; adjudicated by City Council itself, not
  delegated).
- **Which municipality/municipalities:** City of Windsor only (this is the City's own s.357
  instrument, distinct from the County of Essex's s.319 by-law that the seven lower-tier towns
  administer — already carried as W008/W038).
- **Catchment:** City of Windsor property owners, "City Wide" per the council report title.
- **Disability hook:** Category 2 (Sickness) requires "a completed Compassionate Appeal –
  Attending Physician's Form"; the Financial Disclosure Form's income-type checklist explicitly
  lists "Accident/Disability Benefits" as a recognized income source; the Attending Physician's
  Form asks whether "the illness/accident and/or treatment prescribed seriously affected the
  patient's ability to work and perform" and whether the patient will ever be able to resume
  work — i.e. this is explicitly built to accommodate a disabling illness or accident, not only
  poverty.
- **Ages:** Not age-restricted (unlike the Tax Deferral program's senior/GIS stream, this
  application form carries no age test — Category 1/2/3/4 apply to "a single residential
  property owner" of any age).
- **Cost / value:** CVA (Current Value Assessment) ceiling $168,000, confirmed maintained for a
  third consecutive cycle by council motion: "maintaining the home assessment value threshold at
  $168,000 for the 2026 Tax Relief Program – for 2025 taxes" (Sept 8, 2025 minutes) and again
  "for the 2027 Tax Relief Program; for 2026 taxes" (July 27, 2026 minutes). Real dollar
  outcomes, quoted: "approval of five (5) applications for total tax relief of $10,905" and
  "denial of thirteen (13) applications" (Sept 8, 2025, Decision CR346/2025); "approval of seven
  (7) applications for total tax relief of $16,479" and "denial of fourteen (14) applications"
  (July 27, 2026, Decision CR335/2026). Income thresholds (Category 1, family size 1–7):
  $30,526 / $38,002 / $46,720 / $56,724 / $64,336 / $72,560 / $80,784.
- **How to apply:** Submit the "Tax Relief Application - Sec 357 - 2026" form plus the
  "Compassionate Appeal – Financial Disclosure Form" (both sign

## W009 — City of Windsor "Snow Angels" Volunteer Snow Removal Program
### from `15_pass3_records_hunt.md` — My own direct work (lead)
1. **Register lookups** (W160, W184, W098, W125, W019, W021, W009, W036) via Python `csv.DictReader`
   — used to confirm what's already carried before treating anything as new, and to locate the
   reconciliation note pass 2 had already left on W184 pointing at W160.
2. **`grep -i` sweeps of `data/local_resources.csv` and `data/programs.csv`** for MHCSEA/Ten
   Friends/consumer-survivor, CNIB, CS Viamonde CCÉD/CCÉS, CSC Providence, snow angels, and
   Community Support Centre of Essex — all zero-hit or irrelevant-hit (confirmed genuinely new
   or already-register-only, never confused with a `data/` row).
3. **Item 9 (W160/W184 reconciliation)** — no new tool calls needed; both existing write-ups were
   read in full from the register CSV and merged into one candidate block per pass 2's own
   cross-modality note left on W184. See findings file.
4. **Item 8 (four thinnest municipalities), direct sitemap + page sweep, no WebSearch:**
   - **Pelee** (`pelee.org`): `page-sitemap.xml` fetched (curl, 200, 53,843 b, 102 URLs
     extracted with a Python regex against the CDATA-wrapped `<loc>` tags — a first attempt with
     a plain `<loc>...</loc>` regex returned zero matches because the real tags are
     `<loc><![CDATA[...]]></loc>`, caught and fixed). Note: `pelee.org/community/` (the URL Phase
     A/earlier passes might have guessed) 301-redirects to a JPEG image
     (`wp-content/uploads/2015/06/Community.jpg`) — a dead/repurposed slug, not a content page;
     the live page is `/community-2/`. Fetched `/community-2/`, `/community-2/accessibility/`,
     `/community-2/emergency-services/`, `/community-2/community-pride/`,
     `/community-2/community-improvement-plan/` (all curl, 200). The Emergency Services page
     names Footcare/Meals on Wheels/Mental Health Support/Mental Health Workshops at the Pelee
     Island Medical Clinic (Erie Shores Healthcare) as a one-line "Additional Services" list —
     written up as a new low-confidence candidate (the page gives no further detail; recorded at
     that grain deliberately, not inflated). The Accessibility page is pure ODA/AODA boilerplate,
     not a programme — not written up. **Verified absence: no library page or reference anywhere
     in Pelee's 102-URL page sitemap** — the Township appears to have no dedicated library branch
     (not independently cross-checked against Essex County Library's own branch list this
     session — flagged as a limitation, not a certainty).
   - **Lakeshore** (`lakeshore.ca`): `sitemap.xml` fetched (curl, 200, 163,085 b — a flat,
     non-indexed sitemap unlike Pelee's, all `<loc>` in plain, not CDATA-wrapped, tags),
     keyword-grepped for library/fire/recreation/inclusion/access/senior/vulnerable terms.
     Fetched `explore-and-play/activity-guide/accessible-recreation/` (curl, 200, 103,122 b) —
     confirmed this is already register row **W019** (Inclusive/Integrated Recreation Services,
     Windsor-Essex CAS + Family Respite Services support persons at Atlas Tube Recreation
     Centre), byte count and content verbatim-consistent with the existing row — no new
     write-up, corroboration only. Also fetched `explore-and-play/libraries/` and
     `living-here/fire-department/smoke-alarms/` (both curl, 200) — both nav-boilerplate only,
     no disability-specific content found (smoke-alarm page is generic install/test/replace
     guidance, no free-install-for-seniors-or-disabled program stated) — a verified absence at
     the grain of these two specific pages, not the whole site.
   - **Amherstburg** (`amherstburg.ca`): `sitemap.xml` fetched (curl, 200, 111,055 b),
     keyword-grepped, filtered out `/news/` posts for the recreation/library/inclusion path list.
     Fetched `recreation-and-culture/recreation-and-activities/day-camps/`,
     `recreation-and-culture/library/`, `recreation-and-culture/senior-active-living-centre/`
     (all curl, 200). Day-camps page's inclusion language ("we cannot provide one-on-one care...
     We

## W013 — Windsor Police Service Autism Registry
### from `01_municipal.md` — Sub-agent 1 — verified absences and unresolved leads (not written as candidates)
Carried forward into the hunt record verbatim (see `01_municipal_hunt.md`); summarized here for
the register:

- **Verified absences, grain + method stated per municipality:** Windsor's and Essex's own
  dedicated "accessibility" pages are AODA-compliance-only (the real family-facing services sit
  elsewhere, under Recreation — already captured above); Essex's Emergency Planning page has no
  vulnerable-person/registry content; Kingsville and LaSalle have no accessible-parking
  enhancement beyond a townwide free-parking policy that already covers everyone; LaSalle's and
  Tecumseh's own day-camps pages have no disability-specific inclusion content beyond generic
  staff training; Tecumseh's and Leamington's own "accessibility" pages are AODA-only; Tecumseh
  and Leamington have no discoverable accessible-parking program page at all (sitemap-verified);
  **Pelee: all four axes absent, confirmed via a full 91-page WordPress sitemap enumeration plus
  a full-text keyword sweep of the four most topically relevant pages** — consistent with, and
  independently corroborating, sub-agent 2's separate by-law-register-level Pelee sweep above.
- **Leads that did NOT clear the evidence bar (handed off, not written as candidates):**
  (1) **Lakeshore Sensory Friendly Skates** at the Atlas Tube Recreation Centre — a real 2023
  program (Belle River District Minor Hockey Association) with no corroboration on the current
  activity-guide page; needs a phone check before it's golden-gate-ready. (2) Leamington's camp
  readiness language implies family-arranged 1:1 support is accepted, but no dedicated
  application route or contact was found. (3) **Town of Essex vulnerable-persons registry** — a
  May 2024 CTV News story reported council "moving toward establishing" one (framed around
  power-outage emergency preparedness, not clearly disability-specific); the current Essex
  Emergency Planning page shows no trace of it today — status genuinely unresolved (stalled,
  renamed, or absorbed elsewhere), not a confirmed absence. (4) City of Windsor's "Children
  First" Resource Consultant program (0–6 special needs via licensed child care) and the CMSM
  "Inclusion Network" advisory committee — found but not fully investigated; may already exist
  in Layer 1 as a CMSM/regional row and should be checked there before being re-added.
  (5) **Not swept, explicitly time-boxed rather than silently skipped:** Lakeshore's own
  accessible-parking and vulnerable-persons-registry pages; a full keyword sweep of Kingsville's
  camps page (only partially read); five more citywindsor.ca sitemap hits
  (`accessible-playgrounds`, aquatics-centre accessibility, special-needs housing, Transit
  Windsor's own accessible-service page, and an emergency-preparedness "consider special needs"
  page) were identified but not fetched.
- **"I ran out of search":** sub-agent 1 used 6 WebSearch calls (VPR/LaSalle/OPP-detachment
  disambiguation) before hitting the same tree-wide "200 of 200" exhaustion sub-agent 2 hit; all
  work after that point (the bulk of the sweep — 6 more municipal hosts plus all of Pelee) used
  direct curl + sitemap enumeration only, which it reports as being at least as effective for
  small municipal sites.

---

## W016 — City of Windsor Inclusive Recreation Programming
### from `01_municipal.md` — Sub-agent 1 — verified absences and unresolved leads (not written as candidates)
Carried forward into the hunt record verbatim (see `01_municipal_hunt.md`); summarized here for
the register:

- **Verified absences, grain + method stated per municipality:** Windsor's and Essex's own
  dedicated "accessibility" pages are AODA-compliance-only (the real family-facing services sit
  elsewhere, under Recreation — already captured above); Essex's Emergency Planning page has no
  vulnerable-person/registry content; Kingsville and LaSalle have no accessible-parking
  enhancement beyond a townwide free-parking policy that already covers everyone; LaSalle's and
  Tecumseh's own day-camps pages have no disability-specific inclusion content beyond generic
  staff training; Tecumseh's and Leamington's own "accessibility" pages are AODA-only; Tecumseh
  and Leamington have no discoverable accessible-parking program page at all (sitemap-verified);
  **Pelee: all four axes absent, confirmed via a full 91-page WordPress sitemap enumeration plus
  a full-text keyword sweep of the four most topically relevant pages** — consistent with, and
  independently corroborating, sub-agent 2's separate by-law-register-level Pelee sweep above.
- **Leads that did NOT clear the evidence bar (handed off, not written as candidates):**
  (1) **Lakeshore Sensory Friendly Skates** at the Atlas Tube Recreation Centre — a real 2023
  program (Belle River District Minor Hockey Association) with no corroboration on the current
  activity-guide page; needs a phone check before it's golden-gate-ready. (2) Leamington's camp
  readiness language implies family-arranged 1:1 support is accepted, but no dedicated
  application route or contact was found. (3) **Town of Essex vulnerable-persons registry** — a
  May 2024 CTV News story reported council "moving toward establishing" one (framed around
  power-outage emergency preparedness, not clearly disability-specific); the current Essex
  Emergency Planning page shows no trace of it today — status genuinely unresolved (stalled,
  renamed, or absorbed elsewhere), not a confirmed absence. (4) City of Windsor's "Children
  First" Resource Consultant program (0–6 special needs via licensed child care) and the CMSM
  "Inclusion Network" advisory committee — found but not fully investigated; may already exist
  in Layer 1 as a CMSM/regional row and should be checked there before being re-added.
  (5) **Not swept, explicitly time-boxed rather than silently skipped:** Lakeshore's own
  accessible-parking and vulnerable-persons-registry pages; a full keyword sweep of Kingsville's
  camps page (only partially read); five more citywindsor.ca sitemap hits
  (`accessible-playgrounds`, aquatics-centre accessibility, special-needs housing, Transit
  Windsor's own accessible-service page, and an emergency-preparedness "consider special needs"
  page) were identified but not fetched.
- **"I ran out of search":** sub-agent 1 used 6 WebSearch calls (VPR/LaSalle/OPP-detachment
  disambiguation) before hitting the same tree-wide "200 of 200" exhaustion sub-agent 2 hit; all
  work after that point (the bulk of the sweep — 6 more municipal hosts plus all of Pelee) used
  direct curl + sitemap enumeration only, which it reports as being at least as effective for
  small municipal sites.

---

## W017 — City of Windsor On-Street Residential Accessible Parking Space
### from `01_municipal.md` — Sub-agent 1 — verified absences and unresolved leads (not written as candidates)
Carried forward into the hunt record verbatim (see `01_municipal_hunt.md`); summarized here for
the register:

- **Verified absences, grain + method stated per municipality:** Windsor's and Essex's own
  dedicated "accessibility" pages are AODA-compliance-only (the real family-facing services sit
  elsewhere, under Recreation — already captured above); Essex's Emergency Planning page has no
  vulnerable-person/registry content; Kingsville and LaSalle have no accessible-parking
  enhancement beyond a townwide free-parking policy that already covers everyone; LaSalle's and
  Tecumseh's own day-camps pages have no disability-specific inclusion content beyond generic
  staff training; Tecumseh's and Leamington's own "accessibility" pages are AODA-only; Tecumseh
  and Leamington have no discoverable accessible-parking program page at all (sitemap-verified);
  **Pelee: all four axes absent, confirmed via a full 91-page WordPress sitemap enumeration plus
  a full-text keyword sweep of the four most topically relevant pages** — consistent with, and
  independently corroborating, sub-agent 2's separate by-law-register-level Pelee sweep above.
- **Leads that did NOT clear the evidence bar (handed off, not written as candidates):**
  (1) **Lakeshore Sensory Friendly Skates** at the Atlas Tube Recreation Centre — a real 2023
  program (Belle River District Minor Hockey Association) with no corroboration on the current
  activity-guide page; needs a phone check before it's golden-gate-ready. (2) Leamington's camp
  readiness language implies family-arranged 1:1 support is accepted, but no dedicated
  application route or contact was found. (3) **Town of Essex vulnerable-persons registry** — a
  May 2024 CTV News story reported council "moving toward establishing" one (framed around
  power-outage emergency preparedness, not clearly disability-specific); the current Essex
  Emergency Planning page shows no trace of it today — status genuinely unresolved (stalled,
  renamed, or absorbed elsewhere), not a confirmed absence. (4) City of Windsor's "Children
  First" Resource Consultant program (0–6 special needs via licensed child care) and the CMSM
  "Inclusion Network" advisory committee — found but not fully investigated; may already exist
  in Layer 1 as a CMSM/regional row and should be checked there before being re-added.
  (5) **Not swept, explicitly time-boxed rather than silently skipped:** Lakeshore's own
  accessible-parking and vulnerable-persons-registry pages; a full keyword sweep of Kingsville's
  camps page (only partially read); five more citywindsor.ca sitemap hits
  (`accessible-playgrounds`, aquatics-centre accessibility, special-needs housing, Transit
  Windsor's own accessible-service page, and an emergency-preparedness "consider special needs"
  page) were identified but not fetched.
- **"I ran out of search":** sub-agent 1 used 6 WebSearch calls (VPR/LaSalle/OPP-detachment
  disambiguation) before hitting the same tree-wide "200 of 200" exhaustion sub-agent 2 hit; all
  work after that point (the bulk of the sweep — 6 more municipal hosts plus all of Pelee) used
  direct curl + sitemap enumeration only, which it reports as being at least as effective for
  small municipal sites.

---

## W018 — City of Windsor Accessible Parking Permit Privileges (free/discounted municipal parking)
### from `01_municipal.md` — Sub-agent 1 — verified absences and unresolved leads (not written as candidates)
Carried forward into the hunt record verbatim (see `01_municipal_hunt.md`); summarized here for
the register:

- **Verified absences, grain + method stated per municipality:** Windsor's and Essex's own
  dedicated "accessibility" pages are AODA-compliance-only (the real family-facing services sit
  elsewhere, under Recreation — already captured above); Essex's Emergency Planning page has no
  vulnerable-person/registry content; Kingsville and LaSalle have no accessible-parking
  enhancement beyond a townwide free-parking policy that already covers everyone; LaSalle's and
  Tecumseh's own day-camps pages have no disability-specific inclusion content beyond generic
  staff training; Tecumseh's and Leamington's own "accessibility" pages are AODA-only; Tecumseh
  and Leamington have no discoverable accessible-parking program page at all (sitemap-verified);
  **Pelee: all four axes absent, confirmed via a full 91-page WordPress sitemap enumeration plus
  a full-text keyword sweep of the four most topically relevant pages** — consistent with, and
  independently corroborating, sub-agent 2's separate by-law-register-level Pelee sweep above.
- **Leads that did NOT clear the evidence bar (handed off, not written as candidates):**
  (1) **Lakeshore Sensory Friendly Skates** at the Atlas Tube Recreation Centre — a real 2023
  program (Belle River District Minor Hockey Association) with no corroboration on the current
  activity-guide page; needs a phone check before it's golden-gate-ready. (2) Leamington's camp
  readiness language implies family-arranged 1:1 support is accepted, but no dedicated
  application route or contact was found. (3) **Town of Essex vulnerable-persons registry** — a
  May 2024 CTV News story reported council "moving toward establishing" one (framed around
  power-outage emergency preparedness, not clearly disability-specific); the current Essex
  Emergency Planning page shows no trace of it today — status genuinely unresolved (stalled,
  renamed, or absorbed elsewhere), not a confirmed absence. (4) City of Windsor's "Children
  First" Resource Consultant program (0–6 special needs via licensed child care) and the CMSM
  "Inclusion Network" advisory committee — found but not fully investigated; may already exist
  in Layer 1 as a CMSM/regional row and should be checked there before being re-added.
  (5) **Not swept, explicitly time-boxed rather than silently skipped:** Lakeshore's own
  accessible-parking and vulnerable-persons-registry pages; a full keyword sweep of Kingsville's
  camps page (only partially read); five more citywindsor.ca sitemap hits
  (`accessible-playgrounds`, aquatics-centre accessibility, special-needs housing, Transit
  Windsor's own accessible-service page, and an emergency-preparedness "consider special needs"
  page) were identified but not fetched.
- **"I ran out of search":** sub-agent 1 used 6 WebSearch calls (VPR/LaSalle/OPP-detachment
  disambiguation) before hitting the same tree-wide "200 of 200" exhaustion sub-agent 2 hit; all
  work after that point (the bulk of the sweep — 6 more municipal hosts plus all of Pelee) used
  direct curl + sitemap enumeration only, which it reports as being at least as effective for
  small municipal sites.

---

## W065 — Mental Health and Addictions Urgent Crisis Centre (MHAUCC), Hôtel-Dieu Grace Healthcare
### from `01_municipal.md` — Sub-agent 1 — verified absences and unresolved leads (not written as candidates)
Carried forward into the hunt record verbatim (see `01_municipal_hunt.md`); summarized here for
the register:

- **Verified absences, grain + method stated per municipality:** Windsor's and Essex's own
  dedicated "accessibility" pages are AODA-compliance-only (the real family-facing services sit
  elsewhere, under Recreation — already captured above); Essex's Emergency Planning page has no
  vulnerable-person/registry content; Kingsville and LaSalle have no accessible-parking
  enhancement beyond a townwide free-parking policy that already covers everyone; LaSalle's and
  Tecumseh's own day-camps pages have no disability-specific inclusion content beyond generic
  staff training; Tecumseh's and Leamington's own "accessibility" pages are AODA-only; Tecumseh
  and Leamington have no discoverable accessible-parking program page at all (sitemap-verified);
  **Pelee: all four axes absent, confirmed via a full 91-page WordPress sitemap enumeration plus
  a full-text keyword sweep of the four most topically relevant pages** — consistent with, and
  independently corroborating, sub-agent 2's separate by-law-register-level Pelee sweep above.
- **Leads that did NOT clear the evidence bar (handed off, not written as candidates):**
  (1) **Lakeshore Sensory Friendly Skates** at the Atlas Tube Recreation Centre — a real 2023
  program (Belle River District Minor Hockey Association) with no corroboration on the current
  activity-guide page; needs a phone check before it's golden-gate-ready. (2) Leamington's camp
  readiness language implies family-arranged 1:1 support is accepted, but no dedicated
  application route or contact was found. (3) **Town of Essex vulnerable-persons registry** — a
  May 2024 CTV News story reported council "moving toward establishing" one (framed around
  power-outage emergency preparedness, not clearly disability-specific); the current Essex
  Emergency Planning page shows no trace of it today — status genuinely unresolved (stalled,
  renamed, or absorbed elsewhere), not a confirmed absence. (4) City of Windsor's "Children
  First" Resource Consultant program (0–6 special needs via licensed child care) and the CMSM
  "Inclusion Network" advisory committee — found but not fully investigated; may already exist
  in Layer 1 as a CMSM/regional row and should be checked there before being re-added.
  (5) **Not swept, explicitly time-boxed rather than silently skipped:** Lakeshore's own
  accessible-parking and vulnerable-persons-registry pages; a full keyword sweep of Kingsville's
  camps page (only partially read); five more citywindsor.ca sitemap hits
  (`accessible-playgrounds`, aquatics-centre accessibility, special-needs housing, Transit
  Windsor's own accessible-service page, and an emergency-preparedness "consider special needs"
  page) were identified but not fetched.
- **"I ran out of search":** sub-agent 1 used 6 WebSearch calls (VPR/LaSalle/OPP-detachment
  disambiguation) before hitting the same tree-wide "200 of 200" exhaustion sub-agent 2 hit; all
  work after that point (the bulk of the sweep — 6 more municipal hosts plus all of Pelee) used
  direct curl + sitemap enumeration only, which it reports as being at least as effective for
  small municipal sites.

---

## W066 — Essex Recreation Complex
### from `01_municipal.md` — Sub-agent 1 — verified absences and unresolved leads (not written as candidates)
Carried forward into the hunt record verbatim (see `01_municipal_hunt.md`); summarized here for
the register:

- **Verified absences, grain + method stated per municipality:** Windsor's and Essex's own
  dedicated "accessibility" pages are AODA-compliance-only (the real family-facing services sit
  elsewhere, under Recreation — already captured above); Essex's Emergency Planning page has no
  vulnerable-person/registry content; Kingsville and LaSalle have no accessible-parking
  enhancement beyond a townwide free-parking policy that already covers everyone; LaSalle's and
  Tecumseh's own day-camps pages have no disability-specific inclusion content beyond generic
  staff training; Tecumseh's and Leamington's own "accessibility" pages are AODA-only; Tecumseh
  and Leamington have no discoverable accessible-parking program page at all (sitemap-verified);
  **Pelee: all four axes absent, confirmed via a full 91-page WordPress sitemap enumeration plus
  a full-text keyword sweep of the four most topically relevant pages** — consistent with, and
  independently corroborating, sub-agent 2's separate by-law-register-level Pelee sweep above.
- **Leads that did NOT clear the evidence bar (handed off, not written as candidates):**
  (1) **Lakeshore Sensory Friendly Skates** at the Atlas Tube Recreation Centre — a real 2023
  program (Belle River District Minor Hockey Association) with no corroboration on the current
  activity-guide page; needs a phone check before it's golden-gate-ready. (2) Leamington's camp
  readiness language implies family-arranged 1:1 support is accepted, but no dedicated
  application route or contact was found. (3) **Town of Essex vulnerable-persons registry** — a
  May 2024 CTV News story reported council "moving toward establishing" one (framed around
  power-outage emergency preparedness, not clearly disability-specific); the current Essex
  Emergency Planning page shows no trace of it today — status genuinely unresolved (stalled,
  renamed, or absorbed elsewhere), not a confirmed absence. (4) City of Windsor's "Children
  First" Resource Consultant program (0–6 special needs via licensed child care) and the CMSM
  "Inclusion Network" advisory committee — found but not fully investigated; may already exist
  in Layer 1 as a CMSM/regional row and should be checked there before being re-added.
  (5) **Not swept, explicitly time-boxed rather than silently skipped:** Lakeshore's own
  accessible-parking and vulnerable-persons-registry pages; a full keyword sweep of Kingsville's
  camps page (only partially read); five more citywindsor.ca sitemap hits
  (`accessible-playgrounds`, aquatics-centre accessibility, special-needs housing, Transit
  Windsor's own accessible-service page, and an emergency-preparedness "consider special needs"
  page) were identified but not fetched.
- **"I ran out of search":** sub-agent 1 used 6 WebSearch calls (VPR/LaSalle/OPP-detachment
  disambiguation) before hitting the same tree-wide "200 of 200" exhaustion sub-agent 2 hit; all
  work after that point (the bulk of the sweep — 6 more municipal hosts plus all of Pelee) used
  direct curl + sitemap enumeration only, which it reports as being at least as effective for
  small municipal sites.

---

## W068 — Windsor-Essex Family Network (WEFN)
### from `register row W135 (duplicate)` — Windsor-Essex Family Network (general disability family-to-family peer support — not cerebral-palsy-specific)
cand_id: W135
name: Windsor-Essex Family Network (general disability family-to-family peer support — not cerebral-palsy-specific)
kind: resource
modality: WebSearch "Windsor Essex cerebral palsy association Ontario" surfaced this org (not a CP-specific hit — the search engine's own summary conflated it with CP, but the org's own pages describe a broad cross-disability mandate).
catchment: Windsor-Essex region generally; not municipality-enumerated. · Self-described "Windsor-Essex region."
disability_hook: *"parents, grandparents, brothers, sisters, and friends who believe in the inclusion and well-being of children and adults who have different abilities and challenges."* Broad, cross-disability — not cerebral-palsy specific (this org surfaced under the cerebral-palsy search but is NOT a CP organization; no CP-specific org was found for Windsor-Essex — see verified absence below).
ages: "Early childhood through to adulthood."
cost: $20/person/year membership; bursaries available for those unable to afford it; charitable tax receipts issued.
route: Contact for membership; office open by appointment.
urls: https://windsoressexfamnet.ca/ — LOADED-OK (WebFetch). https://windsoressexfamnet.ca/family-to-family-support/ — LOADED-OK (WebFetch).
contact: 519-974-1008; info@windsoressexfamnet.ca.
currency_evidence: Live membership/fee structure and appointment-based office access described in present tense; no dated item independently captured (flag for lead to find one before shipping).
confidence: medium-high
already_carried: No hit for "Windsor-Essex Family Network" or "windsoressexfamnet" in data/. ---
proposed_disposition: DUPLICATE-OF W068
provenance: 09_axes_b.md :: Windsor-Essex Family Network (general disability family-to-family peer support — not cerebral-palsy-specific)

