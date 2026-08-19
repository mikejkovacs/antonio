# Simcoe W0P2 — corrections to rows we already carry

**APPEND ONLY.** Every finder on this sweep writes here. Never edit `data/` — the orchestrator
adjudicates and a later build session applies.

Record shape: what we carry · what is actually true · the evidence · the method · who found it.

**⚠ THE DIFF RULE (cross-area, from the Hamilton sweep, 2026-08-19): every correction claim in this
file is diffed against the carried row in `data/` BEFORE it is written down. Hamilton had 5 of 15
finder "corrections" REFUTED by the rows as they already stand** — the finder had corrected the
world, not us. Toronto measured the same thing (its §2b lists five "corrections" where our row was
already right, including one whose "correct" URL 301'd to the one we already store).

**Status of the three orchestrator entries below: all three were derived FROM `data/` rather than
checked against it afterwards** — ORCHESTRATOR-01 from `loc_oh_athome_nsm.serves_municipalities`
read directly, ORCHESTRATOR-02 from that row's own `notes` field, ORCHESTRATOR-03 from
`data/geography_crosswalk.csv` plus the built `alpha_context_slice_simcoe.txt`. The direction of
the check is the point: read the row first, then the world.

**Every finder appending here must state, per entry, which row id it diffed against and what that
row currently says.** An entry without that line is a lead, not a correction.

---

## ORCHESTRATOR-01 — `loc_oh_athome_nsm` omits Barrie and Orillia from its catchment
**Found by:** orchestrator, 2026-08-19. **Confidence: HIGH.** **Disposition: CORRECTION (row edit).**

**What we carry.** `loc_oh_athome_nsm.serves_municipalities` =
`Wasaga Beach|Collingwood|Clearview|Midland|Penetanguishene|Tiny|Tay|Springwater|Innisfil|Essa|Oro-Medonte|Ramara|Severn`
— the 13 lower-tier members. **Barrie and Orillia are absent**, even though the row's own
`address` is *15 Sperling Drive, Suite 100, Barrie* and the two separated cities are in the
service area this row is served into.

**What is true.** Barrie and Orillia are both in the **North Simcoe Muskoka** home-care region.

**Evidence — Ontario Health atHome's own postal-code region lookup**, the API behind
`https://ontariohealthathome.ca/find-my-local-office/`. The page is JS-only; the endpoint was read
off the page body in a real browser (`document.body.textContent`, per method finding 2) and then
queried directly:

```
GET https://hccss-prod-func.azurewebsites.net/api/FindMyRegion?postalCode=<pc>
  (Referer: https://ontariohealthathome.ca/ — a bare FSA returns an empty body; send the full 6-character code)
```

| postal code | place | API `name` |
|---|---|---|
| L4M 6K9 | **Barrie** (the OH atHome office's own address) | **North Simcoe Muskoka** |
| L4N 1A1 | **Barrie** | **North Simcoe Muskoka** |
| L3V 5B9 | **Orillia** | **North Simcoe Muskoka** |
| L3V 1T5 | **Orillia** (the community legal clinic's address) | **North Simcoe Muskoka** |

**Proposed edit:** add `Barrie|Orillia` to `loc_oh_athome_nsm.serves_municipalities` (13 → 15).
Store-only by the store-vs-served rule? **No — `serves_municipalities` is a served field**, so this
goes through the gate with the rest of the batch.

**Why it matters.** A Barrie or Orillia family asking about home care does not match the one row
that routes them, in the largest and second-largest population centres of the service area.

---

## ORCHESTRATOR-02 — the 13/3 OH atHome split is CONFIRMED, not corrected
**Found by:** orchestrator, 2026-08-19. **Confidence: HIGH.** **Disposition: NO EDIT — confirmation.**

`loc_oh_athome_nsm.notes` says the three south municipalities — Bradford West Gwillimbury, New
Tecumseth, Adjala-Tosorontio — fall under Ontario Health atHome **Central**, and the other 13 under
North Simcoe Muskoka. Independently re-verified against the same lookup API:

| postal code | place | API `name` |
|---|---|---|
| L3Z 2A6 / L3Z 0B4 | Bradford West Gwillimbury | Central |
| L0G 1A0 (Beeton) / L0G 1W0 (Tottenham) | New Tecumseth | Central |
| L9R 1E7 / L9R 1W1 / L9R 1S1 / L9R 0A1 (Alliston) | New Tecumseth | Central |
| L0M 1J0 (Everett) | Adjala-Tosorontio | Central |
| L9Z 1A1 Wasaga Beach · L9Y 1A1 Collingwood · L0M 1S0 Stayner · L4R 1A1 Midland · L9M 1A5/2G8/1G1 Penetanguishene · L0L 2T0 Wyevale · L0K 2A0 Victoria Harbour · L0L 1P0 Elmvale · L9S 1A1 Innisfil · L0M 1B0 Angus · L0L 2L0 Shanty Bay · L0K 1B0 Brechin · L0K 1E0 Coldwater | the 13 | **North Simcoe Muskoka** |

**Recorded because a confirmation is a result.** This is the pattern the Toronto critic named: a
finder called the County's 2018-dated directives "almost certainly superseded" and the figures were
current. Expect confirmation, not correction.

**One noisy data point, deliberately NOT written as a correction.** `L9R 1V1` (Alliston) returned
**Central West** while four other L9R codes returned Central. One disagreeing LDU against four is a
boundary artefact in the lookup, not a finding. New Tecumseth stays **Central**. Noted so the next
sweep does not re-derive it and mistake the outlier for a discovery.

---

## ORCHESTRATOR-03 — ⚑ STRUCTURAL: Barrie and Orillia are bare spine rows in the crosswalk
**Found by:** orchestrator, 2026-08-19. **Confidence: HIGH (read from our own repo).**
**Disposition: STRUCTURAL GAP — the largest single thing this sweep has found so far.**

**The matcher routes them correctly.** `scripts/locale_match.py` → `areas_in_text("I live in
Barrie")` returns `['simcoe']`; so does Orillia. The slice header lists **18** municipalities and
the slice prose says in three separate places that the County still delivers their social services.
**So a Barrie family does reach the Simcoe slice.** That part works.

**But `data/geography_crosswalk.csv` carries Barrie and Orillia as SPINE ROWS from session S1:**

```
Barrie,single_tier,City,,,,,,,,,,2026-08-12,high,"Spine row (session S1) …",false
Orillia,single_tier,City,,,,,,,,,,2026-08-12,high,"Spine row (session S1) …",false
```

`upper_tier` · `service_area` · `cmsm` · `dso_region` · `oh_athome_region` · `ctc_name` ·
`school_boards` · `everyday_names` are **all empty**, and `covered` is **false**.

**Measured consequence in the served artefact.** `alpha_context_slice_simcoe.txt` renders
`# geography_crosswalk (16 rows)` — the 16 lower-tier members. **Barrie and Orillia have no
per-municipality routing record at all**, in the service area's two largest cities.

So for a Barrie or Orillia family the model has the Simcoe programme list and the narrative prose,
but **no crosswalk row telling it their DSO is Central East, their Passport agency is Catulpa, their
children's treatment network is CTNSY, their home-care region is North Simcoe Muskoka (per
ORCHESTRATOR-01), or which school boards serve them.** Every other municipality in the area has all
of that. It is a silent asymmetry: nothing errors, the answer is just thinner for the two places
most families live.

**Proposed fix (for the build session, NOT applied here):** fill both spine rows the way the 16
members are filled — `service_area` = County of Simcoe, `cmsm` = County of Simcoe (SSM),
`dso_region` = Central East Region (DSO CER, operated by YSSN), `oh_athome_region` = North Simcoe
Muskoka, `ctc_name` = CTNSY, `school_boards` = Simcoe County DSB|Simcoe Muskoka Catholic DSB|CS
Viamonde|CSC MonAvenir, `covered` = true — while keeping `municipality_type` = single_tier and
`upper_tier` empty, because **they are genuinely not county members**. The bridge sentence differs
from the members': not "the County of Simcoe, which Barrie is part of", but the separated-city
form the slice prose already uses.

**⚠ Gate consequence.** `covered` flips drive the derived area enumerations in
`build_alpha_context.py` (`_local_area_breakdown`), and those render into **CORE**. Flipping Barrie
and Orillia to `covered=true` therefore rewrites every user's prefix → **FULL gate**, not a narrow
one. Batch it with any other core-touching work rather than paying for it twice. Flag to the owner
before the build: it is also a **coverage-count change** (the covered-municipality count moves),
which `check_coverage_sync.py` will enforce against the prompt's hand-written coverage prose.

**Open question for the build, not settled here:** whether `covered=true` is the right encoding at
all, or whether the two cities should stay `covered=false` with their regional-body columns filled.
The columns being empty is unambiguously wrong; the `covered` flag is a judgement call about what
the flag means, and it belongs to the owner.

---

## ORCHESTRATOR-04 — ⚑ CROSS-AREA STRUCTURAL: we carry ZERO epilepsy and ZERO home-delivered-meals rows, province-wide
**Found by:** orchestrator, 2026-08-19, acting on the Hamilton Fable critic's cross-area alert.
**Confidence: HIGH (measured against `data/`).** **Disposition: STRUCTURAL — escalate beyond Simcoe.**

Hamilton's critic reported both axes as zero-coverage in that sweep. Checked here against the whole
of Layer 1, not just Simcoe:

```
grep -inE "epilep|meals on wheels|meal delivery|home-delivered" data/local_resources.csv data/programs.csv
→ ONE hit, and it is a false positive: loc_woodgreen, matched on the substring "meal" inside
  ordinary prose. No epilepsy agency. No meal-delivery row. In any area.
```

So this is **not a Simcoe gap and not a Hamilton gap — it is a Layer 1 gap in all six covered
areas.** Two consequences:

1. **Simcoe's sweep must not "fix" it for Simcoe alone.** Assigned explicitly to finder 02 (the
   community index owns both surfaces). But whatever Simcoe finds, the same two axes need running
   against Toronto, Hamilton, Peel, Halton and York before any of them is called converged.
2. **The meals axis is a scope trap, and that is probably why it is empty.** "Meals on Wheels" reads
   as a seniors programme, so a disability-shaped sweep skips it — the same failure that hid three
   in-scope 18+ Toronto programmes under `/seniors-services/` URLs. Many Ontario community-support
   agencies gate meals on *"adults with a physical disability or a chronic condition"* with **no age
   floor**, which is squarely our 0–65 population. The filter is the eligibility sentence, never the
   programme's name — the single most-repeated finding in this project.
3. **The epilepsy axis is a catchment trap.** Ontario's epilepsy agencies are independent regional
   chapters with hard catchment lines and real gaps between them; "Epilepsy Ontario" is a
   federation, not a service. Naming the wrong chapter is worse than naming none, so the catchment
   must be quoted from the agency's own page.

**Not fixable in this sweep** — recorded so W1/W2 inherit it rather than rediscovering it a third
time. This is the same class of finding as the Toronto critic's four zero-coverage categories,
which is why this sweep has a finder assigned to those four by name.
