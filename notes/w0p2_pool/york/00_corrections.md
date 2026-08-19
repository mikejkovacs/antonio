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
