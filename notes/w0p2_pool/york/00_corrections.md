# York — CONSOLIDATED CORRECTIONS, adjudicated against the rows as they actually stand

**Why this file exists and why it is not just a merge of the finders' correction files.**
Hamilton's Fable critic measured that **5 of 15** of that area's correction claims were **refuted by the
carried row itself** — the finder had corrected the world, not us, and applying it blind would have
damaged a correct row. Toronto measured the same failure mode (dossier §2b, five "corrections" that
did not apply). So every claim below has been **diffed against `data/programs.csv` and
`data/local_resources.csv` as they stand today** before being passed to the build.

**Nothing under `data/` has been edited by this sweep.** This is a recommendation register.

| verdict | meaning |
|---|---|
| **APPLY** | a real defect in a carried row; the fix is stated |
| **APPLY (NEW ROW)** | the claim is true but the fix is a new row, not an edit to the row named |
| **CONFIRMS** | the row is already right; record as verification, change nothing |
| **REFUTED** | the claim is wrong about our row; do NOT apply |
| **PENDING** | not yet diffed — finder still running |

---

## Adjudicated so far

### ⚠ REFUTED — `prog_york_tap` "TAP excludes OW/ODSP recipients — an inverted eligibility gate" (finder 05, C1a)

Finder 05 flags this as a headline correction with two stars. **Our row already carries it, more
precisely than the correction states it.** From `prog_york_tap` as it stands:

- `plain_language_summary`: *"IMPORTANT: TAP is for low-income residents who are NOT already getting
  transit help through Ontario Works or ODSP. If you already receive a transit benefit through OW/ODSP
  (their Transit Discount Program), you keep using that — you can't claim both — so OW/ODSP recipients
  aren't shut out of transit help; they just get it through that benefit instead of TAP."*
- `diagnosis_gate_notes`: *"NB this excludes ONLY those already getting OW/ODSP transit help — being on
  OW/ODSP per se does NOT exclude you; it is an anti-double-dip rule, the inverse of the Peel/Halton
  OW/ODSP auto-qualify bypass."*
- `notes` records the cross-area contrast and explains why it is not encoded as a `program_interaction`:
  *"the interaction taxonomy has no clean mutual-exclusion kind (honesty over coverage)."*

**Verdict: REFUTED. Do not apply.** This is a correction to the world, not to us — and note the row is
actually *more* careful than the finder's framing, because it says being on OW/ODSP does not by itself
exclude you, which a reader of the finder's "TAP EXCLUDES people receiving OW/ODSP" line could get wrong.

### ⚠ CONFIRMS (not a correction) — `prog_york_tap` "carries a published sunset date, four months out" (finder 05, C1b)

Already carried, with a tracked interaction: *"Program currently authorized through **2026-12-31**
(re-verify continuation — see `int_york_tap_program_sunset_dec_2026`)."* **Verdict: CONFIRMS.** Record
the re-verification date; change nothing. ⚠ Worth saying plainly, because this is the Toronto Fair Pass
shape: the sunset is now **~4 months out**, and Toronto's lesson was that *a note in a field nobody
serves is not a plan*. Check that the sunset reaches served prose before December.

### ✅ APPLY — YRT fare figures, where a forward-looking phrase has gone stale (finder 05, C1c)

`prog_york_mobility_on_request` says *"$4.12 PRESTO / $4.50 cash adult, as of 2026; **YRT fares increase
July 1, 2026**"*. Today is **2026-08-19**, so the increase is in the past and the row still describes it
as upcoming. **Verdict: APPLY** — restate with the current fare and phrase it so it is true in both
windows. This is precisely the failure the Toronto sweep caught 13 days early on Fair Pass; here it has
already happened. ⚠ The build must take the post-increase figure from yrt.ca, not from this file.

### ✅ APPLY — `loc_findhelp_211_central`, extend catchment to York (finder 02, C1)

**The row anticipates this change in its own notes:** *"CATCHMENT IS BROADER THAN THIS ROW: 211 Central
also serves Durham, Peel and York — extend `serves_municipalities` when those areas' retro passes
disposition their `community_info_211` cells, rather than authoring duplicates."* Finder 02 then
verified the platform's own banner live: *"211 Central Serving Toronto and Durham, Peel and York
Regions"*, and confirmed there is no separate York 211 hostname or operator.

**Verdict: APPLY**, exactly as the row's own note prescribes — extend, never duplicate.
1. Add York Region and its nine municipalities to `serves_municipalities`.
2. Reword `plain_language_summary`, which currently opens *"Toronto's 211 service"*.
3. **⚠ FENCE THE CRISIS SENTENCE.** The row says it *"is also the dispatch line for the Toronto
   Community Crisis Service."* That is **Toronto-only**. York's crisis routing is `loc_yssn_crisis`
   (1-855-310-COPE). Extending the catchment without scoping this sentence manufactures a wrong answer
   for a York caregiver — the single highest-risk edit in this batch.
4. ⚠ Note this row is **shared across covered areas**, so under the sharding rule it renders into each
   of their slices. Confirm the manifest after regeneration.

### ⚠ PARTLY REFUTED — "the YSSN row is scoped to Passport only" (finder 02, C2)

**We carry three YSSN rows, not one**, and one of them already states the multi-role fact:
`loc_yssn_passport` (Passport), `loc_yssn_crisis` (24/7 crisis, 1-855-310-2673), and
`loc_dso_central_east`, whose notes read *"**YSSN is a triple-hat agency in York (DSO + Passport +
Crisis)**"* and which already carries the Aurora address and the DSO phones.

**Verdict on the framing: REFUTED.** **Verdict on the substance: APPLY as DEPTH**, because two genuinely
uncarried functions were established — and the orchestrator's browser pass (§B1–B3) upgraded them from
the finder's "medium, pending YSSN's own site" to high confidence with contacts:
- **Developmental Services Access / respite access** — 905-953-8354, `DSAccess@yssn.ca`; York is the
  named surviving respiteservices.com host agency; the successor matching platform is **Respite Now**
  with a named YSSN facilitator (905-898-6455 ext. 2265). **This fills `respite_provider` for York.**
- **Streamlined Access** — 289-340-0348 / 1-844-660-6602, the coordinated access point for mental
  health, addiction, dual diagnosis and supportive housing, 16+, York **and South Simcoe**.
  Not a YSSN-row edit so much as a **new `intake_routing` row** (see below).

### ✅ MUST-FIX-AT-BUILD (not a live failure) — `loc_loft_community_services` routing is wrong for York (orchestrator §B4)

The carried row's notes say *"Toronto/York applications route via The Access Point."* **LOFT's own site
routes them differently**: its two buttons resolve to `theaccesspoint.ca` (Toronto) and
`yssn.ca/access-services/` (York).

⚠ **Severity, stated correctly: this is DORMANT, not live.** The shipped row's
`serves_municipalities` is **Toronto only**, so no York family reads it today and nobody is currently
being misrouted. The wrong half of the sentence only becomes reachable at the moment the catchment is
extended. My earlier framing ("a York family is sent to a Toronto intake") overstated it.

**Verdict: MUST-FIX-AT-BUILD.** Extend the catchment to York as the row's own notes already invite
(*"Also delivers in YORK REGION and SIMCOE/MUSKOKA … extend this row rather than duplicating"*) **and fix
the routing sentence in the same edit** — the extension is what arms the defect, so the two must not be
separated. Plus a new `intake_routing` row for **YSSN Streamlined Access** (Y001), which is the body the
York half should point at.

### ✅ APPLY (NEW ROW), not an edit — "L'Arche: the carried row is Toronto-scoped; L'Arche Daybreak is in Richmond Hill" (finder 02, C4)

Half-right, and the half that is wrong changes the fix. We carry `loc_larche_toronto` — *"L'Arche
Toronto… 186 Floyd Avenue, Toronto"*, `serves_municipalities = Toronto`. **L'Arche Daybreak is a
separate L'Arche community with its own site and address in Richmond Hill**, not a wider catchment of
the Toronto one. **Verdict: APPLY (NEW ROW).** Do **not** extend `loc_larche_toronto`'s catchment — that
would tell a York family to call Floyd Avenue.

### ✅ CONFIRMS — `loc_karis` catchment: the fix HAS landed. York is covered.

⚠ **This entry previously said the fix was NOT in `data/`. That was wrong, and the error is instructive:
I read `data/local_resources.csv` at ~15:13 and the Toronto V2 batch committed it at 15:23
(`b9f55f0`, "W0 Part 2 Toronto V2: providers cluster authored — 2 programs, 24 resources, 3
catchment/routing edits"). A row diff is only as current as the moment you read it, and on a day when
several areas are writing to the same repo, "not in `data/`" needs a timestamp beside it.**

Re-read after the correction, `loc_karis` now carries `serves_municipalities` = all **33** municipalities
across the six covered areas — Hamilton, Toronto, the nine York municipalities, Simcoe, Halton and Peel —
`geography_type = custom`, `last_verified_date = 2026-08-19`. Its notes quote Karis's own community list
verbatim from `/our-services` and `/find-services/community` (loaded 2026-08-19), including Central
District *"Toronto, Simcoe & York"*, and record that the agency hits eleven of our twelve in-scope areas
with instructions to extend as Durham, Peterborough, Ottawa, Niagara and Waterloo are onboarded.

**Verdict: CONFIRMS. York needs no Karis action.** Also already carried in the shipped row: the negative
finding that Karis does **not** deliver respite in Toronto. Do not re-report either.

### ✅ CONFIRMS — `loc_dso_central_east` (finder 02, C6) and "OH atHome: Central" (finder 04, C3)
Both corroborated with no defect found. Record the verification date; change nothing.

### ⭐ APPLY — `prog_york_home_repair_program` is an UNVERIFIABLE ROW (finder 05)

**The most serious defect this sweep found in a carried row.** All four stored URLs — `overview_url`,
`eligibility_url`, `apply_url` — point at the same generic landing page, `https://www.york.ca/support/housing/`.
Finder 05 enumerated that page: **16 programs are named on it and none of them is home repair.** Four
guessed deep paths 404, and Wayback shows `york.ca/homerepair` 404 since at least 2024-05.

Meanwhile the row asserts specifics — *"Council-set grants up to $5,000 for accessibility modifications
or critical home repairs"*, a home-value cap and an income threshold — that **no live URL on the row
supports**. The row's own notes already concede it: *"Current indexed figures not published — confirm
with Housing Services."*

**⬆ UPGRADED 2026-08-19 by the gap-filler and the critic, independently — this is now the highest-severity
row defect in the sweep.** The original verdict below ("downgrade + phone, NOT an ending") was correct on
the evidence then available. Three further enumerations, **none of them a guessed URL**, have since made
the absence positive rather than merely unevidenced:

1. **The Region's own sitemap** (`york.ca/sitemap.xml` → `?page=1`/`?page=2`, **3,292 URLs, `lastmod`
   2026-08-19T10:00**) does not contain it.
2. **The Region's 582-document `/resource/` policy library** does not contain it.
3. **Council's own Subject Index under "H", for the entire November 2022 – June 2026 term**, does not
   contain it. An exact-phrase eSCRIBE search finds the program in **one** document — the Committee of
   the Whole package of **2023-04-13** — and nothing after.
4. Independently, the critic drove york.ca's Solr search (`?search="Home Repair Program"`) and got **5
   results, all council/committee records dated April 2016 and November 2014, and zero live pages.**

**Verdict: the program is gone, and we present it as live.** Our row tells a York homeowner there are
**$5,000 accessibility grants with year-round intake**. ⚠ **No termination date was found**, and the
delegated-authority clause explains why — *"the Commissioner… approves all projects and allocations"* —
so a quiet wind-down leaves no paper. **The phone item therefore stands, but it is now a confirm-the-date
call, not an open question.**

**Required edit, and it is not just a confidence downgrade: empty the `overview_url`, `eligibility_url`
and `apply_url` or repoint them at Access York.** Every URL the row carries actively misdescribes what a
family will find — they resolve to a hub page naming 16 programs, none of them this one. A wrong URL on a
dead program is worse than no URL, because it looks like verification.

**What still stands from the original assessment**, and is worth keeping: the 2014 Council report
ratifies two of the row's hardest-won notes — York **declined** Ontario Renovates for homeowners, and the
$50,000 forgivable loan is the housing-**provider** stream, not a homeowner benefit.
- Corroborating and worth keeping: the 2014 Council report finder 05 recovered **ratifies two of the
  row's notes** — York declined Ontario Renovates for homeowners, and the $50,000 forgivable loan is the
  housing-*provider* stream, not a homeowner benefit. So the row's hardest-won distinction is sound.
- → phone ledger: Access York 1-877-464-9675 / Housing Services — does the Home Repair Program still run,
  what are the current indexed thresholds, and what is its live URL?

### ⚠ PARTLY REFUTED — `prog_york_property_tax_deferral_pwd` "attributed to the wrong tier" (finder 05)

**On the tier: REFUTED.** The row already carries local administration in all three places a reader
would look. `administering_body` = *"York Region (lower-tier municipal tax offices administer)"*;
`plain_language_summary` = *"You apply through your local city or town tax office"*; notes =
*"Administered by the LOWER-TIER municipality (apply at your city/town tax office)."*

**On the deadline: ⛔ MY INSTRUCTION HERE WAS ITSELF WRONG AND IS NOW SUPERSEDED — see the folded
finder-12 findings below.** I wrote, from finder 05, that *"the Region publishes no deadline at all"*,
that Sept 30 was Richmond Hill's alone, and that the fix was to scope the date **or drop it**.

**Finder 12 checked all nine municipalities and refuted the premise. Sept 30 is not one town's fact — it
is the REGIONAL BY-LAW's date, published independently by EIGHT of nine towns on their own pages or
forms** (Vaughan · Richmond Hill · Newmarket · East Gwillimbury · Whitchurch-Stouffville · Markham ·
Aurora · King). The legal anchor, which no earlier finder had, is quoted from East Gwillimbury's own
page: *"Tax Deferral Program Persuant to Regional Municipality of York **By-Law No. A-0399-2004-026**
and its amendments."* [sic]

**Georgina is the only exception — it publishes no deadline on its page or on its 2026-07 fillable form.**

**⚠ "Drop the date" would have been a SECOND error**, and a costly one: it would have removed a correct,
by-law-anchored deadline from eight municipalities because one town is silent. **Correct fix:** *"September
30 in eight of York's nine municipalities, under York Region By-Law A-0399-2004-026 — confirm with
Georgina (revenue@georgina.ca), which publishes no deadline on its page or its form."*

**Also new, and a freshness trigger:** Council approved a **review of the program on 2024-03-27** with
findings still pending. Record it; do not restate the thresholds as settled without a re-check.

### ⭐ APPLY — the PLAY "sits above" stacking claim is false in at least one municipality, and its municipal list is wrong (finder 05 sub-agent A + orchestrator)

`prog_york_play`'s notes make a blanket claim across five municipal programs: *"Sits ABOVE the optional
municipal recreation programs (Vaughan RecAssist, Richmond Hill Fee Assistance, Newmarket CARE, Aurora
F.A.I.R. Access, King CAP)."* Finder 05's sub-agent read the municipalities' own forms: **Vaughan's form
contradicts stacking while Richmond Hill's page permits it.** A single sentence asserted across five
programs is provably false on at least one. **Fix: state stackability per municipality, or not at all.**

**⚠ And a contradiction inside our own data, which no finder flagged because it needs two rows read
together.** The same notes field says: *"Markham, East Gwillimbury, Georgina and Whitchurch-Stouffville
have no own-municipal program and route here."* But:
- **East Gwillimbury has one and we already carry it** — `prog_east_gwillimbury_fair_eg`, right there in
  the York inventory. The PLAY row denies the existence of a program in our own dataset.
- **Markham has one too** — an unpublished discretionary recreation fee-assistance line, 905.477.7000
  ext. 6258 (finder 01; orchestrator §B11 disposition note). "No own-municipal program" is wrong there as
  well, though "unpublished" is a fair caveat.
- Georgina and Whitchurch-Stouffville **are** correct — both verified absences in a browser (Y012, Y015).

So the sentence is right on two of four and wrong on two. **Verdict: APPLY.** This is the strongest
argument in the batch for the standing rule below: the defect was invisible to every finder because each
was looking at one row, and visible immediately from the inventory.

### ⚑ APPLY (verify first) — `loc_ysan` says the network has 10 agencies; a member says 11 (orchestrator §B15)

Our row's notes: *"10-agency ASD coordinated-access network (Catulpa, CTN, CLH Developmental Support,
Empower Simcoe, Kerry's Place, Kinark, Mackenzie Health, Oak Valley Health, Royal Victoria RHC, YSSN)."*
Mackenzie Health, itself a member, publishes: *"the York Simcoe Autism Network (YSAN), a group of **11
organizations** providing autism services within York Region and Simcoe County."*

**Verdict: APPLY, but identify the eleventh from YSAN's own membership page before editing the count** —
one member's number against another's is not decisive, and this project has been burned by applying a
correction that was itself wrong. The row's substantive claim (CTN is the OAP centralized-intake lead) is
not in question. A membership count is a quietly-ageing field: it is right when written and nobody
re-checks it.

### ⛔ REFUTED — STRIKE THIS BEFORE THE BUILD: finder 08's "York's Passport agency is Catulpa, not YSSN" (critic C-CRIT-2)

`08_sub_a_grants.md` §5 carries the aside: *"Also York Region's Passport agency is Catulpa, not YSSN —
see existing memory note."* **This is inverted, and applying it would damage a correct row.**

- `loc_yssn_passport` as it stands: *"YSSN administers Passport funding for **York Region**"*, with the
  explicit warning *"the DSO CER region uses 3 Passport agencies by sub-area — YSSN (York), Canopy
  (Durham/Haliburton/Kawartha/Northumberland/Peterborough), **Catulpa (Simcoe)** — so this row is
  York-scoped, do NOT extend it."*
- `loc_catulpa_passport`: *"Catulpa is the agency that runs the Passport program for **Simcoe County**."*
- YSSN's own site lists the Passport Program under its Coordination Services (orchestrator §B3).
- The memory note finder 08 half-remembered is the **Simcoe** fact — "Passport = Catulpa not YSSN" was
  recorded about *Simcoe's* onboarding, where the surprise was that Simcoe does **not** use YSSN.

**Verdict: REFUTED. Strike the sentence from `08_sub_a_grants.md`'s findings before consolidation and do
not carry it into the pool.** This is the fifth correction claim on this run refuted by the carried row.

⚠ **And note the failure mode, because it is new and nastier than the others.** The previous four were
finders correcting the world rather than us. This one is a finder **misapplying our own memory** — a
true fact about a neighbouring area, recalled without its scope. Our memory notes are compressed by
design, and a compressed fact retrieved without its geography inverts cleanly. **A memory citation is
not a source; re-read the row before acting on a remembered fact.**

### ✅ APPLY — `snow_or_yard_assistance` is 9 of 9, not 8 of 9, and Vaughan's shape is the opposite of what was reported (critic C-CRIT-3)

Finder 02 reported *"Vaughan is the one York municipality with no record in this network"*; finder 01's
sub-agent A recorded a **verified absence** — *"Vaughan has NO municipal windrow / snow-clearing program
keyed to disability"* — and presented a paid CHATS referral as the only assistance the City lists.

**The absence is literally true and produces the wrong caregiver answer.** The critic found
`centralhealthline.ca/displayService.aspx?id=222816` — *"York Region Snow Removal Assistance Network -
Vaughan"*, last updated 2025-11-11: **"Windrow-clearing service for all residential driveways"**, ~80% of
the windrow cleared **within four hours of plowing**, eligibility *"Residents of Vaughan"*, **Fees:
None**, *"Application: Not applicable"*. The child page
`vaughan.ca/residential/roads-and-traffic/roads/winter-maintenance/windrow-clearing` was never loaded —
sub-agent A keyword-scanned the parent, saw `windrow=true`, and stopped.

**Verdict: APPLY.** (1) Vaughan needs **no** disability-keyed program because it clears every driveway's
windrow automatically and free — the Richmond Hill shape, not the "paid CHATS or nothing" shape.
(2) The network count is **9 of 9**; the ninth record lives in the healthline index rather than
211central. (3) ⚠ Registry data error to carry, not propagate: that healthline record gives Vaughan City
Hall's address as *"2141 Major Mackenzie Dr, **Newmarket**"* — right street, wrong city.

**The lesson is the sharpest in this file: "no program keyed to disability" and "no help available" are
different findings, and only one of them is an answer.** A universal service is not an absence.

### ⛔⛔ BUILD-BLOCKING — KINARK: three services discontinued agency-wide, and the closed site is IN YORK

**This is the single most dangerous fact in the York pool, because finder 02 named Kinark "the single
largest miss" (four York offices, MCCSS Lead Agency for child and youth mental health) and the build will
almost certainly add it. A row written from any Kinark page dated before 2026-02-18 would ship three dead
services.**

Source: Kinark's own post, *"Kinark Autism Services Update"*, `kinarkautismservices.ca/news/kinark-autism-services-update/`,
dated **2026-02-18**, recovered by the Simcoe sweep's agency-news finder
(`notes/w0p2_pool/simcoe/05_news_sub_agency.md` §(a)). Quoted:

> *"Kinark Child and Family Services is announcing changes to our service delivery model, including the
> **discontinuation of several clinical services** and the **closure of our Thornhill ABA Centre**.
> **Effective immediately, we are closing our Speech-Language Pathology (SLP), Occupational Therapy (OT),
> or Psychological Assessment services.** … In addition, **Thornhill ABA Centre will close by the end of
> March 2026.** … Individuals and partners seeking SLP, OT, or assessment services are encouraged to
> connect with community-based providers offering these supports. … **All other Kinark sites and programs
> remain operational.**"*

**⚠ The York-specific point the cross-area note understates: Thornhill is IN YORK REGION** (it straddles
Markham and Vaughan). So this is **not** a Simcoe fact that happens to touch York — **it is a York site
closure**, and it lands directly on one of the four York offices our candidate record is built from. Any
Kinark candidate that lists four York locations must be re-checked against this before it ships.

**Three consequences for the build:**
1. **The discontinuation is AGENCY-WIDE, not site-specific** — *"effective immediately"*, not "at
   Thornhill". So SLP, OT and Psychological Assessment are gone from **every** Kinark location, York's
   included.
2. **Psychological Assessment is the one that hurts most.** It is directly adjacent to the
   psychoeducational-assessment area this project treats as its most-leveraged clinical paperwork.
   **Anything in our data or answers that routes a family to Kinark for an assessment is now wrong.**
3. **Carry Kinark's own redirection advice**, because it is the honest answer to "then who?" —
   *"connect with community-based providers offering these supports"*, `autisminfo@kinark.on.ca`,
   **1-800-283-3377**.

**Method note: this is a VERIFIED PROGRAMME ENDING of the strongest kind** — an absence *stated by the
provider*, dated, in the provider's own words, with its own redirection advice. It needs no registry leg.

#### ⚠⚠ AND IT HAS ALREADY CONTAMINATED THE POOL — candidate **Y080**, disposition SHIP

`york_pool.csv` Y080, *"Kinark Child and Family Services — York Region"*, is proposed **SHIP**, and its
`currency_evidence` reads:

> *"the OAP Provider List carries 32 Markham + 32 Oak Ridges + **30 Thornhill** clinician listings plus
> Concord and Richmond Hill sites — roughly **95 currently-listed clinicians**, which is live-operation
> evidence of an unusually strong kind"*

**The single strongest piece of currency evidence in that record is partly evidence for a site that shut
five months ago.** Thornhill ABA Centre closed end of March 2026; the OAP Provider List still lists 30
clinicians there. Nearly **a third of the "unusually strong" evidence is stale**, and the record's
confidence was built on the total.

This is worth naming as a method finding, because it is a new shape for this project:
**⚑ A PROVIDER REGISTRY IS NOT CURRENCY EVIDENCE.** We have long treated "a live intake page" or "a
current fee schedule" as proof a programme runs. A *third-party provider list* fails that test in a way a
first-party page does not — **it is updated on the registry's schedule, not the provider's**, so it
outlives closures by months and reads as freshest exactly when it is most wrong. The same caution applies
to the healthline and 211 records this sweep leaned on elsewhere: they are excellent for **existence** and
**catchment**, and weak for **currency**.

**Required before Y080 ships:** drop Thornhill from the site list, remove the clinician count as a
currency leg (or re-derive it excluding Thornhill), delete SLP / OT / Psychological Assessment from any
service list, and re-verify the remaining four York sites against Kinark's own pages rather than the
provider list. **Its disposition should move SHIP → NEEDS-VERIFICATION until that is done.**

**⚠ And what NOT to carry.** Kinark's OPSEU Local 355 strike (Simcoe CYMH, 2026-05-25 → **ended
2026-08-07**) is **not a row fact** under the standing owner ruling: Layer 1 records the persistent state
of the landscape, and a strike is not a row edit while a discontinuation is. Do not let the two travel
together into the build — the strike is resolved and was never in York anyway.

**Also worth capturing while this record is open, and it is province-wide rather than York-specific:**
Kinark reports that **Registered Behaviour Analysts were added to the CRA's list of eligible medical
practitioners in July 2025, retroactive to services rendered from 2024-07-01** — claimable as a medical
expense **only for private out-of-pocket payments, not for services paid with OAP funding**, and only
with proof-of-payment invoices. That is a federal-tier fact affecting every OAP family in the province,
not a York row. → flag to the owner for the federal/core tier, not this batch.

---

## From the axis sweeps (10 · 11 · 12) — the critic's zero-coverage axes

### ⭐ APPLY (NEW ROWS, not a widening) — the two French school-board rows are scoped to Hamilton and their own notes say they are region-wide (finder 10, C-10-1)

`loc_csviamonde_specialed` and `loc_cscmonavenir_specialed` both carry `serves_municipalities: Hamilton`
while their own fields say otherwise — `service_system_region` reads *"Region-wide (Ontario peninsula /
Greater Golden Horseshoe)"* and *"Region-wide (Niagara to Peterborough)"*, and both `notes` say Hamilton
is *within* the territory rather than being it. **York sits inside both descriptions on the rows' own
words**, so a geography-matched retrieval for a York francophone family misses them.

**This is C-CRIT-1's failure mode one level down**, and worth stating that way: the critic showed a
*place-name scan* cannot answer *"does any designated agency serve York?"*; these rows answer *"is this
Hamilton's board?"*, not *"whose board is this?"* Same shape, different artefact.

**Verdict: APPLY — but as NEW YORK ROWS, not by widening the Hamilton ones**, for two reasons the finder
was right to insist on: widening `serves_municipalities` is a **reclassifying edit and a full gate under
§4A** (the precedent is `loc_centre_diverse_learners`, which carries exactly that note), and new rows keep
each board's address, phone and satellite-office facts locally true. ⚠ **Flagged, not settled** — the
finder did not load either board's York pages; read `10_sub_a_boards.md` before acting.

### ⛔ SAFETY — never store `ldayr.org`; the domain is squatted and YRDSB still publishes it (finder 10, C-10-2)

`https://ldayr.org/` returns **HTTP 200 and 11,338 bytes of a Turkish online-casino page**. The live
organisation is **`https://ldays.org/`** — Learning Disabilities Association of York-Simcoe — 100,159
bytes, events dated August 2026.

**The live failure moment is not ours, it is the school board's:** YRDSB's own family-facing directory
publishes *"The Learning Disabilities Association of York Region … 9040 Leslie Street, Suite 208,
Richmond Hill … **info@ldayr.org**"*. **A caregiver following their school board's own index reaches a
squatted casino domain.** If we ship an LDAYS row it must carry `ldays.org` **plus the LDAYR alias**, so
old referral lists resolve — the treatment C-CRIT-9 prescribed for Blue Hills → York Hills.

⚠ **A 200 is not liveness.** This is the third distinct currency trap the sweep has produced, after the
provider-registry trap (Y080/Kinark) and the relaunch-404 trap. **HTTP 200 tells you a server answered,
not that the organisation did.** Our nearest carried row already records the identical hazard for Halton
(*"Do NOT cite ldahalton.ca — it 403s and is frozen at 2016 content"*), which suggests LDA chapter domains
are a systematic weak point worth checking wherever we carry one.

### ✅ APPLY — YRT fare figures, now with the numbers (finder 11 A-1, corroborating critic C-CRIT-7)

Independently confirmed by two agents: **adult PRESTO $4.12 → $4.24, cash/credit/debit $4.50 → $4.65, a
3% increase effective 2026-07-01**, approved in the Region's 2026 budget. `prog_york_mobility_on_request`
still phrases this as upcoming (*"YRT fares increase July 1, 2026"*) seven weeks after it happened.
⚠ Also repoint any stored fare URL: `yrt.ca/en/fares/fare-prices.aspx` **404s** — the tree moved to
`/en/fares-and-passes/`.

### ⛔ MY OWN CLAIM, REFUTED BY THE ROW — `loc_cilt` already carries the gate, prominently (fourth instance)

**I wrote, as this sweep's headline finding, that we point York families at the ASAC door "and do not say
who it shuts out". That is false, and the row refutes it in the first field a reader sees.**
`loc_cilt.plain_language_summary`, as committed:

> *"**Read the gate before you invest time:** attendant services here are for people **16 and older with a
> permanent physical disability who can direct their own care** and have an OHIP card. **Despite the words
> 'Independent Living' in the name, this is not the route for someone whose disability is only
> developmental.**"*

And its `notes` carry the title-trap with **three independent quotes** (Direct Funding, the ASAC healthline
record, and PACE), plus the explicit finding *"the 0-15 band is NOT served"* and an honest limit marking
CILT's non-attendant programmes as publishing no eligibility prose in either direction.

**So the row is not merely adequate here — it is one of the better-written rows we ship, and it already
encodes the exact trap I claimed it missed.**

⚠ **This is the FOURTH instance of the same failure on this sweep, and the first one is mine.** The
previous three were finders: the TAP "inverted gate", the property-tax "wrong tier", and finder 08's
Catulpa/Passport inversion. **I wrote Standing Rule 1 — "diff before you apply" — and then filed a
headline correction without reading the row.** The rule is not hard to follow; it is hard to *remember to
follow when the finding feels important*, which is precisely when it matters. Recorded rather than quietly
deleted, because a rule the rule's author broke is better evidence for the rule than four finder examples.

---

### ✅ WHAT FINDER 14's N1 WORK GENUINELY ADDS — all of it DEPTH on `loc_cilt`, not a defect

The evidence is excellent and none of it is in the row. Four build items:

**(1) The respite exclusion, by name — the one gap the row genuinely has.** The row warns off
developmental-only applicants; it says nothing to a **caregiver seeking respite**, who is excluded
explicitly. Add verbatim, from the ASAC Application Guide *"Revised: 2026 06"*:
> *"Professional Services such as nursing care, physiotherapy, occupational therapy, physician services;
> **respite care**; short term temporary services; **supervision**; 'care' or taking responsibility for the
> person with a disability."*
And the guide's warning to referrers:
> *"the organizations listed in this Application Guide **specialize in providing a service (as directed by
> the consumer; doing with the consumer) and not in providing 'care' (as in caretaking; doing to the
> consumer) or 'supervision'.**"*
**A caregiver arriving at this door for respite is the single likeliest wrong-turn our data can currently
produce here**, because the row's existing warning is about the *applicant's diagnosis*, not the
*service sought*.

**(2) The delivery layer, enumerated first-party — we carry ZERO of it.** **Exactly two organisations
deliver attendant services in York: March of Dimes Canada and Participation House Markham**, across
**nine sites, every postal code `L`**. Every other provider in the guide is Toronto-located. `data/` holds
only `loc_modc_employment` (Hamilton employment) for March of Dimes and nothing for Participation House
Markham.

**(3) The 90-hour cap, and the distinction that decides a family's answer.** MoD **Attendant Outreach** is
care **in your own home anywhere in York — you keep your housing** — but *"the monthly maximum number of
Attendant Outreach Service hours available is **90** (Approximately 3 hours daily)"*, pre-scheduled only,
6 am–midnight, *"cannot provide service on an on-call basis"*. The other eight sites give *"pre-scheduled
and **on-call 24-hour**"* care **only if you move into that specific building**. **The cap is NEW in the
2026 guide** — dated by diffing against a 2021 copy mirrored on March of Dimes' own site, which is the
method finding here. ⚠ That 2021 guide also framed the catchment via the **Central LHIN** with a now-dead
URL; the 2026 guide drops it and renames the block "CENTRAL ONTARIO HEALTH". **Never store the LHIN URL.**

**(4) The phrasing anchor for the served answer.** The guide states the gate in capitals —
*"**IF YOU DO NOT MEET THE ABOVE ELIGIBILITY REQUIREMENTS YOUR APPLICATION FOR ATTENDANT SERVICES WILL
NOT BE ACCEPTED.**"* The row's current warning is well-judged and gentle; this sentence is the source's
own register, and it is worth carrying because the cost of a wrong application here is a wait, not just a
refusal.

**Supporting evidence, quoted from the same guide** (context for the four items above, not a defect claim):

> *"AM I ELIGIBLE FOR ATTENDANT SERVICES? Yes if… You have a valid Ontario Health Card (OHIP) · You are
> **16 years of age or older** · You have a **PERMANENT PHYSICAL DISABILITY** · You require ongoing
> **PHYSICAL ASSISTANCE** with activities of daily living such as bathing, dressing, transferring and
> toileting · **You must be able to direct your own services** · You must be able to have any
> medical/professional needs met by the existing community health network on a visitation basis.
> **IF YOU DO NOT MEET THE ABOVE ELIGIBILITY REQUIREMENTS YOUR APPLICATION FOR ATTENDANT SERVICES WILL
> NOT BE ACCEPTED.**"*

And the guide's own warning to referrers:

> *"the organizations listed in this Application Guide **specialize in providing a service (as directed by
> the consumer; doing with the consumer) and not in providing 'care' (as in caretaking; doing to the
> consumer) or 'supervision'.**"*

Explicitly **not** provided, quoted: *"Professional Services such as nursing care, physiotherapy,
occupational therapy, physician services; **respite care**; short term temporary services;
**supervision**; 'care' or taking responsibility for the person with a disability."*

**⚠ This is the project's most-measured trap, hit for the THIRD time, and this time on a row we ship.**
The prior two were *"Developmental Disabilities Employment Skills"* (required working without a support
worker) and *"Independent Living"* (required a permanent physical disability). Here the same gate sits on
a door our data recommends. **"Must be able to direct your own services" and "not supervision, not care"
exclude a large share of the developmental-disability population Antonio primarily serves** — and a
caregiver seeking *respite* is excluded by name.

**Required edit: `loc_cilt` must carry the gate, not just the door.** A row that routes a family to an
application that *"WILL NOT BE ACCEPTED"* is worse than no row — it costs them the wait as well as the
answer. State the four gates (16+, permanent physical disability, self-direction, no respite/supervision)
in served prose.

**And the delivery layer behind the door is now enumerated, first-party** — the thing we had zero of.
**Exactly two organisations deliver attendant services in York**: **March of Dimes Canada** and
**Participation House Markham**, running **nine York sites** between them, all `L`-postal. Every other
provider in the guide is Toronto-located.

⚠ **The distinction that decides the answer and is routinely flattened:** MoD's **Attendant Outreach** is
care **in your own home anywhere in York — you keep your housing** — but is capped at *"a monthly maximum
of **90** Attendant Outreach Service hours (Approximately 3 hours daily)"*, pre-scheduled only, 6 am to
midnight, **no on-call**. The other eight are attendant care **only if you move into that specific
building**, where it is *"pre-scheduled and **on-call 24-hour**"*. **The 90-hour ceiling is the number
that tells a family whether staying at home is even possible, and it is NEW in the 2026 guide** — absent
from the 2021 edition the finder diffed against.

⚠ Also: the 2021 guide framed the catchment via the **Central LHIN** and linked a now-dead LHIN URL; the
2026 guide drops it and renames the block "CENTRAL ONTARIO HEALTH". **Never store the LHIN URL.**

---

## Finder 12 — FOLDED IN (this fold was twice announced before it existed; see the note at the end)

`prog_york_property_tax_deferral_pwd` turns out to be the most-corrected row of the sweep, and the
deadline was the least of it.

### ⭐ APPLY — the row carries ONE eligibility test; the municipalities publish THREE (C-12-2)
Carried: *"a person with a disability eligible to claim the disability amount under the Income Tax Act
(DTC-eligible); ODSP payment slip accepted as proof."* On the towns' own pages:
- **East Gwillimbury and Georgina** publish a **receipt** test — ODSP / SARA / GAINS, **no DTC mention**;
- **Whitchurch-Stouffville** publishes a **conjunctive** test — ODSP/GAINS receipt **AND** DTC-eligible,
  which is **stricter than our row**.

So our single formulation is right in one town's version, looser than another's, and absent from two.
**A family denied in Whitchurch-Stouffville on a test our row does not mention has been mis-advised.**
Fix: state the test at the by-law level with the municipal divergences flagged, or per municipality.

### ⭐ APPLY (NEW STREAM) — a whole in-population stream is missing: the 55–64 partial deferral (C-12-3)
Whitchurch-Stouffville publishes a **55–64 partial-deferral** stream our row does not carry at all. That
band sits **inside** V1's 0–65 population, so this is not a seniors carve-out we can ignore.

### ⭐ APPLY (NEW ROW) — a second, separate deferral on the WATER bill (C-12-4)
East Gwillimbury runs a **water/wastewater** deferral distinct from the property-tax one. We carry nothing.

### ✅ APPLY — the row's URLs point at the Region, which is not where a family applies (C-12-5)
All stored URLs resolve to york.ca; **applications are made at the lower-tier tax office**. Same defect
shape as `prog_york_home_repair_program`: the URLs describe the wrong body.

### Pool corrections from the same finder (not `data/`)
- **C-12-6** — East Gwillimbury's snow-grant cap is **75, not 150** (pool error).
- **C-12-7** — the Richmond Hill Y077-vs-Y064 contradiction **resolves to one service, not two**.
- **C-12-8 ⚠ RUNBOOK CORRECTION** — the standing *"vaughan.ca is browser-lane-only"* rule is **wrong**;
  finder 12 got it another way. Fix the rule before it wastes another agent's budget.

### ⛔ A NOTE ON THIS FOLD, because the failure is mine and it happened twice
**I annotated `13_critic2.md` stating that finder 12's content "is folded into `00_corrections.md`". It
was not.** Critic #3 re-checked at 21:36 and found it still absent — so my annotation, written to correct
a stale criticism, was itself an over-claim, and the register went on carrying the superseded "drop the
date" instruction that C-12-1 calls *"a second error"*. **This fold is that claim finally made true.**

That is now **twice** I have asserted something about disk without checking it (the Karis fix, and this),
plus once about a carried row (the ASAC gate). **The pattern is not carelessness about facts I doubt — it
is confidence about facts I expect to be true.** Every one of these would have been caught by the cheapest
possible check, run at the moment of writing rather than remembered from earlier.

### ⏳ PENDING — the remaining claims
Finder 04's C1–C2, C4–C11 (CTNSY's six provincial designations, the Preschool Speech and Language
attribution, YSAN's delivery roles and a misleading contact, Catulpa's three York designations,
Kinark-not-York-Hills as child and youth mental health lead, the ADP ODSP/ACSD uplift), finder 02's
C3 and C5, and finder 05's remaining items are **not yet diffed against the carried rows**. Two are
already known to need care:
- **C10 (Kinark is the child and youth mental health lead agency, not York Hills)** — we carry **neither**
  body, so this is not a correction to a carried row at all; it is a new-row claim. `loc_ysan`'s notes do
  already list Kinark among the ten member agencies.
- **C4 (do NOT attribute the Preschool Speech and Language Program to York Region)** — check what, if
  anything, we currently attribute before recording this as a correction.

---

## Standing rules for whoever finalises this

**1. Diff before you apply.** Three of the first nine claims adjudicated here were refuted or re-aimed by
the row as it stands — the same rate Hamilton measured. A correction that arrives without the carried
row quoted beside it has not been checked.

**2. Timestamp the diff.** My own Karis entry was wrong for ten minutes' worth of reason: I read
`data/` at ~15:13 and the fix committed at 15:23. When several areas are writing to one repo in the same
session, **re-read `data/` immediately before finalising**, and treat any "not in `data/`" claim older
than the last commit as unverified. `git log --oneline -- data/` is the cheap check.

**3. Separate dormant defects from live ones.** A wrong sentence inside a row whose catchment does not
yet include this area harms nobody today. Label those **MUST-FIX-AT-BUILD** and bind the fix to the edit
that arms it, rather than reporting them as families currently being misrouted.

**4. Diff rows against EACH OTHER, not only against the world.** The PLAY row denies the existence of
`prog_east_gwillimbury_fair_eg`, a row we already ship. No finder could see it: each was checking one row
against live sources, and the contradiction only exists between two of our own rows. **Any row that
enumerates "the municipalities with no program of their own" must be re-read against the inventory
whenever the inventory changes** — that sentence shape goes stale silently every time an area is
onboarded. Worth a validator check, not just a habit.

**5. A blanket sentence across N municipalities is a claim about N things.** "Sits above the municipal
programs" and "these four have no program" were each asserted once and are each wrong somewhere.
Within-region divergence is the norm; if a note names several municipalities in one breath, verify it
several times or scope it to the ones actually checked.
