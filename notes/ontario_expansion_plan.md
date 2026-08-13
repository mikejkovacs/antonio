# Ontario-wide expansion — execution plan

**Written 2026-08-11.** Canonical execution plan for the arc briefed in `notes/spec_ontario_expansion_prereqs.md`.
**End state:** (1) the cross-area architecture change SHIPPED, (2) **all 47 Ontario service-system areas live in
Layer 1**, (3) the **refresh method DEFINED** in runbook §8 (documented, not executed).
**Session sequence:** **E0 (architecture) → E0b (manifest + collision measurement + wave tooling) → E0c (blind
protocol validation) → W1…W~7 (the waves) → E2 (refresh method; runs after wave 3).**
Each `SESSION` block below is pasted VERBATIM into a fresh session and is self-contained. Sessions close out by
updating this file (their block → DONE record; the wave tracker; anything later blocks must know).

**Canonical references every session grounds in:** `notes/spec_ontario_expansion_prereqs.md` (feasibility + the
architecture change), `landscape_onboarding_runbook.md` (§4 Phases A–H = the method; §4A = gate scope),
`scripts/shard_classify.py` (authoritative classification rules), `notes/retrieval_design.md` §10 (shipped
sharding record), memories `retrieval-sharding-decision` · `golden-suite-variance-floor` ·
`model-and-runtime-config` · `proactivity-is-the-product`.

---

## Locked owner decisions (2026-08-11 — do not re-litigate)

1. **Ordering: population-descending** across the remaining 41 areas (manifest derived in E0b, not recalled).
2. **Wave size: 5–7 to start; may grow to 10–12 only after the first two waves prove out, with owner sign-off.**
3. **Counts-out-of-core ships in Phase 0** (E0 Arm B), before any wave.
4. **Thin-where-real + phone ledger:** rows missing phone-only facts ship thin with the gap tracked in
   `notes/phone_ledger.md`; consolidated call batches on the owner's cadence. `low` confidence still ≠ ship.
5. **Locale collisions (decided 2026-08-12 on E0b's measurement): drop-on-ambiguity stays the
   DEFAULT, plus two changes so it almost never fires** — a `designation` column on the crosswalk so
   the matcher stops generating forms a place does not have (removes 6 of 26 collisions
   mechanically), and a declared `AMBIGUOUS_TOKEN_RESOLUTIONS` map, one reasoned entry per token.
   Ask-on-ambiguity was NOT built: measured, the irreducible set is 7 tokens province-wide.
   Both changes are store-only. Full reasoning in `notes/ontario_wave_manifest.md`.
6. **Retro-completeness passes on the existing six:** Halton via E0c (free — the blind validation IS its
   adversarial pass); the other five interleave one per wave in usage order **Toronto → Hamilton → Peel → York →
   Simcoe**. Retro pass = critic + convergence + verified-absence grid backfill, NOT a
   freshness refresh (that's E2's method). **Cost corrected 2026-08-13: the old "~¼ of an onboarding"
   figure is refuted by measurement — E0c effectively WAS a Halton retro at full-area cost.** Retro scope is
   therefore the GAP-YIELDING modality subset (per the Halton dossier's modality-attribution table) + the
   critic, SKIPPING the saturated enumerable layer — estimated (ASSUMED) 40–50% of an area; verify on the
   Toronto retro in W1 and record it in the tracker.

## Standing constraints (from the briefing §7 — every session inherits these)

- **Paid golden runs need explicit owner approval with a spend estimate.** Never launch one unprompted.
- **One change per gate arm.** Bundled changes are unattributable.
- **The attribution protocol (`golden-suite-variance-floor`):** never attribute a regression from one sample per
  arm — `scripts/diff_golden_arms.py --resample` / `--b-resample`; read the failing item, then the answer;
  program-mention diffs are diagnostic, never a gate. Both arms always `--thinking disabled`, confirmed from the
  **stamped config inside the results files**, never the invocation.
- **The renderer is the only reader of the store.** No hand-edited artifacts. `sh scripts/regenerate_artifacts.sh`
  is the final step after any data edit; commit every generated artifact (root + `web/prompt/`).
- **Six-test quality bar, non-negotiable:** independently verifiable entity · every typed URL live, parent AND
  child · documented catchment · in-population service match · verifiable contact · evidence of current
  operation. `low` confidence = does not ship.
- **Disability-relevance scope:** generic low-income programs with no disability hook are routing knowledge, not rows.
- **Multi-province is OUT OF SCOPE. Do not design for it.**
- **Verify config and coverage by OBSERVATION, never by reading source** — wire bodies, Neon usage rows, rendered
  diffs. Coldness is read from the row (`cw>0, cr=0`), never from deploy freshness.

## Replanning protocol (how this plan absorbs reality without owner-synthesis round trips)

Plans meeting measurement WILL produce corrections — the last arc's replans were almost all ASSUMED→MEASURED
transitions, and this arc schedules its own revision points (E0c go/no-go, the collision decision, W2's
wave-size review). Every session close-out classifies its discoveries:

- **LOCAL** — affects only the *details* of later blocks (file names, sizes, flag spellings, calibration
  weights). The executor updates those blocks in THIS file itself, as part of close-out. No escalation.
- **STRUCTURAL** — any of: a later block's PREMISE is refuted · an architecture trigger crossed (core >280K,
  any slice >45K, matcher-collision policy invalidated) · a gate regression sustained through the resample
  protocol · a budget or scope breach. The session writes a **replan brief** (self-contained, measured-vs-
  assumed tagged, like `session1_learnings_for_replan.md`) and commits it. The owner then pastes ONE line into
  a frontier-model (Fable) session: *"read `<brief path>`, update `notes/ontario_expansion_plan.md`"* — the
  planner replans from the brief + repo; the owner never synthesizes.

**Model assignment:** executor sessions run Opus-class. **Frontier capability (Fable) is used where judgment
concentrates, not where labor concentrates:** (a) the per-wave adversarial-critic subagents, (b) the gate
attribution read whenever a regression survives the first resample, (c) structural replans per the above.
Escape hatch: if the owner judges W1's critic/verification quality insufficient from the dossier, W2 runs
Fable end-to-end and the two waves are compared before deciding the remainder.

## OPTION W0 — front-load the five remaining retro passes (OWNER DECISION PENDING, raised 2026-08-13)

The independent review of E0c recommends running all five remaining retro passes (Toronto, Hamilton, Peel,
York, Simcoe) as a **W0 before W1**, instead of interleaved one per wave. The argument: each covered area
likely holds ~40 real gaps (E0c measured Halton's); the covered areas contain **all of today's actual
families**; under [[proactivity-is-the-product]] every gap there is a live failure moment happening now —
versus a new area serving zero current users. Cost at the corrected retro scope: ~2–2.5 area-equivalents
total. Trade: launch regions reach the genuine bar first; expansion starts one wave later. **If activated:**
W0 = five retro passes + one slice-only ship + narrow gates; W1 then drops its Toronto retro (keeps the
Halton gap batch). If declined, the interleave stands. One word from the owner either way; a session should
not start W1 while this is undecided.

## Milestones and measurables

| Milestone | Measurable definition of done |
|---|---|
| **M-E0** architecture shipped | Duplication + absolute budgets + counts-out-of-core live; two clean gate arms, zero content regressions each; post-deploy Neon rows show the new core size; runbook §4A + memories updated |
| **M-E0b** pre-wave kit | Verified 47-area manifest with populations + wave partition committed; collision count MEASURED on projected full-Ontario names + owner policy decision recorded; grid/dossier/ledger templates + symmetry-audit + decline-by-area instruments committed; control arm redefined in harness |
| **M-E0c** protocol validated | Blind Halton run scored: **≥95% row recovery AND 100% template cells dispositioned** → GO for W1. Below either bar → protocol fixed, re-validated on Peel before any wave |
| **M-W1…W~7** coverage | Per wave: every area's grid 100% dispositioned (row or verified absence — never fetch-only), convergence recorded (2 consecutive dry passes), **critic-yield acceptance: the critic pass surfaces ≤2 shippable finds, else disposition them, run another finder pass, and re-run a fresh critic** (recovery-% is retired as a bar — saturated, per E0c), gate clean under the attribution protocol, core ≤ absolute budget and deepest slice ≤ 50K re-measured, dossiers committed, tracker row (incl. **areas/week**) filled. Sprint ends at **47/47 areas**, with a named **owner checkpoint after W3**: population share reached (from the manifest) + measured areas/week decide the tail's pace |
| **M-E2** refresh defined | Runbook §8 filled: prioritization rule · per-field cadence · fetchability register · gate consequence per refresh type · **capacity model built from measured wave dossier timings** |

## ⚠ SPEND — CORRECTED 2026-08-12 (the original forecast counted the wrong thing)

**The forecast below used to read ~$90–100 for the whole sprint. That number only ever counted PAID GOLDEN
RUNS. It never counted the research — which is where almost all the money actually goes.**

**Golden-gate API spend** (unchanged, and still the only thing needing per-run owner approval):
E0 **$14.12** actual · E0b $0 · E0c $0 · waves ~**$10 each** (~$70 at 7 waves) · E2 $0 → **~$85 total**.

**Research/usage spend — MEASURED on E0c, from the session transcripts:**

| | |
|---|---|
| Effective tokens for one area, blind, to convergence-attempted depth | **71.1M** |
| Agents | **25** (12 launched by the executor, **13 spawned by the agents themselves**) |
| Tool calls | 2,715, of which **1,977 web fetches** |
| Split | research agents **74%** · orchestrator **25%** · adversarial critic **1.5%** |
| Mechanism | **~89% of agent cost is INPUT** — about half of everything is agents *re-reading* pages they already fetched. Only 9% is generation |

**At that rate 41 areas is roughly 30× the written forecast.** Halton is on the expensive side (four
municipalities, two tiers, a split home-care boundary); Ottawa is single-tier and simpler, Niagara's twelve
municipalities and Durham's eight will be worse.

**OWNER DECISION (2026-08-12): pace the cost, do not cut the depth.** Usage-plan upgrade plus overage off,
letting sessions stop at the limit and resume — converting money into wall-clock, which is the cheaper
currency here. Rationale, and it is evidence-based rather than cautious: **Halton had already been through
three passes before E0c and still yielded ~40 gaps.** Depth is what produces the value; the measured false
absences show what thinning it costs.

**⚠ NOTHING ABOUT THE GO-FORWARD METHOD IS CHANGED ON THIS EVIDENCE.** The numbers above are a measurement,
not a mandate. Four cost levers are **PROPOSED and UNVALIDATED** — they are listed here so E0d can test them,
NOT so a wave can adopt them:

1. **Bound the agent fan-out.** Tempting (25% of the run, unobserved) — but the one thing it demonstrably did
   was find a community foundation's disability endowment that nothing else reached. **Capping it is a
   hypothesis, not a saving.** What E0c *does* justify unconditionally is **declaration** — a finder reports
   what it spawned and what came back — because that costs nothing and is what lets a later wave decide the
   cap on evidence instead of instinct. That, and only that, is in runbook v1.9.
2. **Orchestrator works from persisted findings files** rather than holding every report in context.
3. **Report caps** — the hunt records ran long.
4. **The national/provincial funder register built ONCE**, province-wide, instead of per area (~10% — and
   ONLY that genuinely invariant slice: the local-funder sweep must stay per-area, because local chapters,
   their actual offers, and the *absences* are area-specific facts a province-wide pass cannot produce. See
   the E0c DONE record; an earlier, broader version of this idea was wrong and was withdrawn).

**Every one of those is a candidate for E0d to measure. W1 runs the E0c method until something is measured
to be as good.** The one decision already taken is the owner's: **pace the cost, do not cut the depth.**

---

## SESSION E0 — The architecture change ✅ DONE (2026-08-11) — SHIPPED + LIVE

**Milestone M-E0 met.** Both changes shipped as separately-gated arms in one session, one batched deploy
(`3c84a4a` Arm A · `b814ad8` Arm B · `dbd160f` the gate record). Canonical write-up:
`notes/retrieval_design.md` §10.7. Runbook **v1.6** §4A carries the new gate-scope rule.

**Arm A — cross-area local resources duplicate into slices; never promoted to core.** `classify_resource()`
returns a destination SET; `classify_all()` is set-shaped for every table; the module docstring is rewritten as
the authoritative rule statement (with why duplication beats promotion, and why INTERACTIONS deliberately did
not change — a cross-area rule is province-wide and must reach un-onboarded areas). Size warns converted from
corpus ratios to **absolute real tokens**: core warn 280K / fail 300K, slice warn 45K / fail 50K.

**Arm B — the three derived-count sites left core.** Schema-summary counts (only for the four tables a local
change can move), the COVERAGE INDEX per-area tail, the hand-written Scope totals. **The area list stayed.**
`check_coverage_sync.py`'s count check was INVERTED — it now fails if a count reappears.

**MEASURED sizes** (exact `count_tokens`; reproduces the Neon cache-write rows to ~5 tokens):

| | before | after A | **after A+B (LIVE)** |
|---|---:|---:|---:|
| **core** | 235,652 | 231,050 | **230,908** |
| hamilton | 28,041 | 29,193 | **29,193** |
| simcoe | 24,884 | 26,567 | **26,567** |
| toronto | 23,953 | 24,349 | **24,349** |
| york | 20,987 | 23,066 | **23,066** |
| halton | 15,973 | 18,553 | **18,553** |
| peel | 13,436 | 14,864 | **14,864** |

Warm per-area prefix **245,772–260,101** (was 249K–264K). **Core at 77% of the 300K trigger; deepest slice at
58% of 50K.** 10 resources duplicate, 20 renderings. The spec's ASSUMED projection (core shrinks ~10 rows,
slices +1–4K each) held.

**Gate: zero sustained content regressions, both arms.** 3 full 49-scenario sharded runs + 3 resamples,
`--thinking disabled` verified from the config stamped inside each results file. Runs banked in
`notes/gate_runs/`. **Spend $14.12** against a $12.12 + ~$2 estimate (resamples each rewrite their arm's core
from cold, ~$0.58). Gate A: 5 raw → #27/#29 fail the control's own re-run, #10/#16 pass the treatment's own
re-run, #41 fails Arm A 2/2 but passes the shipping build. Gate B: 3 raw → #8 passes its own re-run; #37 and
#38 survived and went to a **Fable attribution read** (per the model-assignment rule above), both adjudicated
NOT-a-regression and independently re-verified.

### What E0b and E0c must know

1. **The gate-scope rule changed — E0b/E0c/waves inherit it.** A local row add/remove to an ALREADY-COVERED
   area is **slice-only → narrow gate** (measured: dummy Hamilton program + dummy Toronto resource each left
   core byte-identical). **Onboarding a NEW area still rewrites core → full gate, and cannot be fixed** — the
   area list must stay in core to answer "do you cover Ottawa?". Three core lines move: the local-tier header
   list, the `geography_crosswalk (…)` municipality enumeration, that area's COVERAGE INDEX line. **So wave
   gates stay full-arm, but E0c's Halton gap-adds are genuinely narrow.**
2. **Extending a shared regional body is now CHEAP** (runbook Phase B inverted). Extend
   `serves_municipalities` on an existing DSO/CTC/Passport/legal-clinic row rather than duplicating the row —
   it now grows only the slices of the areas it serves. Read the validator's **duplication manifest** after
   regenerating and confirm the area set; that manifest is what `check_shard_reconstruction.py` holds the
   artifacts to.
3. **`scripts/measure_context_tokens.py` (new)** is how you get an exact size. `validate_data.py`'s numbers are
   the calibrated offline estimate (+0/+6%, errs high) for the hook and CI. **Every wave tracker row wants core
   tokens + deepest slice**, and per-area row counts now come from `validate_data.py`, not the served prompt.
4. **`context_digest` is now stamped into golden results** — a hash of the exact served bytes per call. E0's
   two arms were both `sharded` and differed by ARTIFACT, and `diff_golden_arms`' context-mode guard cried
   "nothing was compared" on a valid gate while it would sit silent on the real accident (one arm run twice).
   **E0b's control-arm redefinition (`core + areas under test`) should assert on digests, not on mode.**
5. **`test_shard_reconstruction_negatives.py` (new)** runs inside `regenerate_artifacts.sh` (~0.6s). If a wave
   ever needs to touch the reconstruction check, that file is the thing that proves it still bites.
   **Under-duplication is the failure mode this change created** — a body in only some of the areas it serves
   looks exactly like a correct single-area row unless the manifest is consulted.
6. **Two assertion residuals logged to the roadmap, deliberately NOT fixed at the gate** (loosening an
   assertion against the run it grades launders the failure): #38's "reassures a denial isn't the end" regex
   under-matched for the **third time in five days** and should stop being a regex; #37 now straddles the 3500
   cap (3222 · 3432 · 3453 · 3543 · 3711) — re-read at ≥5 samples per arm at the next gate, don't decide it on
   two. **Pay both down against a run that is not a gate** — E0b is a no-paid-run session and is the natural
   place.

---

## SESSION E0b — Wave manifest + collision measurement + wave tooling ✅ DONE (2026-08-12)

**Milestone M-E0b met.** No paid runs, no served byte moved (regenerated and diffed after every
change). Five deliverables landed; one owner decision taken; **two structural findings the waves
must absorb, both scheduled into E0c**.

**1. The manifest — `notes/ontario_wave_manifest.md`.** The 47 derived live from the MCCSS page
(2026-08-12; the parser asserts it yields exactly 47 and fails loudly if the layout changes), joined
to the MMAH 444-municipality list and StatCan 2021 census populations. **The MCCSS municipality
lists are stale in 13 of the 47 entries** — Haileybury, New Liskeard, Dymond, Michipicoten, Toronto's
five pre-1998 boroughs — plus typos (*Smith Falls*, *Fort Francis*, *Township Essa*). So MCCSS is the
ASSIGNMENT authority and MMAH is the NAME authority. **A wave must not copy municipality names off
the MCCSS page.**

- **6 covered = 50.3% of Ontario's municipal population.** 41 remaining, population-descending,
  **5 / 6 / 7 / 7 / 7 / 7 / 2** (the tail is short because the sequence runs out).
- **W1** ottawa · durham · waterloo · london · niagara (3.28M) — retro **Toronto**
- **W2** windsor · wellington · greater_sudbury · kingston · peterborough · brantford — retro **Hamilton**
- **W3** hastings · thunder_bay · lambton · oxford · norfolk · cornwall · renfrew — retro **Peel**
- **W4** leeds_grenville · chatham_kent · grey · kawartha_lakes · prescott_russell · st_thomas ·
  northumberland — retro **York** · **the collision wave**
- **W5** stratford · nipissing · lanark · sault_ste_marie · cochrane · bruce · lennox_addington — retro **Simcoe**
- **W6** muskoka · dufferin · huron · parry_sound · kenora · algoma · timiskaming — no retro
- **W7** manitoulin_sudbury · rainy_river — no retro

**2. Collisions MEASURED — risk R4 is closed.** `scripts/build_projected_ontario_names.py` writes a
projected province-wide name table (444 municipalities + 628 former names) as a **side fixture, never
rows in `data/`**; `scripts/measure_locale_collisions.py` replays `build_locale_matcher.build()`'s own
exclusion rules over it, importing the constants rather than restating them.

| | areas | tokens | ambiguous | population losing its own current place name |
|---|---:|---:|---:|---|
| Today | 6 | 425 | 3 | 1,187,917 (8.40%) — bare `york` |
| Full Ontario | 47 | 2,759 | 26 | 2,276,289 (16.10%) |
| Full Ontario, designation-aware | 47 | 1,787 | 20 | 2,276,289 (16.10%) |

**Only 2 of the 406 live tokens break, both Hamilton's** (`hamilton`, `city of hamilton`), because
Northumberland contains a Township of Hamilton — 11,000 people against the City's 569,353.
**W1, W2 and W3 break nothing.** W4 breaks `hamilton`, `city of hamilton`, `haldimand`; W6 breaks
`algoma`, `nipissing`; W7 breaks `sudbury`. Of the 23 new ambiguities only 7 are a place's own
current name, and 6 of those 7 are naming/curation choices rather than facts about Ontario.

**OWNER DECISION (2026-08-12): keep drop-on-ambiguity as the default, plus (a) a `designation` column
on the crosswalk so `municipality_forms()` stops emitting forms a place does not have, and (b) a
declared `AMBIGUOUS_TOKEN_RESOLUTIONS` map, one reasoned entry per token.** Ask-on-ambiguity was NOT
built — measured, it would have been a runtime conversational mechanism serving ~1 token. Both
changes are **store-only** (`COMPACT_FIELDS["geography_crosswalk"]` is a render allowlist, so a column
not added to it moves no served byte). **Nothing is needed before W1.**

**3. Wave tooling, committed and exercised against live data.**
- `scripts/fixtures/coverage_grid.json` — **28 cells derived from the six built areas**, machine-readable
  so the doc and the audit cannot drift; `notes/coverage_grid_template.md` explains it;
  `notes/coverage_grid_dispositions.csv` holds the decisions.
- `scripts/audit_coverage_symmetry.py` — flags a cell filled in ≥k areas and undispositioned in
  another. **Run today it flags 11 cells across the six built areas** (Toronto and Halton no
  home-accessibility repair grant; York no discretionary health benefits, no public-health dental;
  Simcoe no housing-stability fund, no property-tax relief, no low-income transit fare; Peel no
  support-person transit card; Hamilton no 211 body; Halton and Simcoe no adapted recreation).
  **That is the retro passes' seed work list** — each is a row or a verified absence nobody has
  written down. `--strict` exits 1 so a wave cannot close with an open flag.
- `notes/evidence_dossier_template.md` · `notes/phone_ledger.md` (seeded with the two standing
  Burlington/Milton support-person-card lines).
- `web/scripts/gaps_by_area.mjs` (`npm run gaps:areas`) — demand for un-onboarded areas read out of the
  place names families use in the Neon turn log, plus an advisory in-area gap-language signal.
  **Against the live log it finds a Mount Forest family — Wellington, W2.** Writing it re-taught the
  matcher lesson: without longest-first consumption, "Mount Forest" also fired bare "Forest" and
  invented a second area's demand out of one family.

**4. The wave control arm.** `run_golden_tests.py --context-mode wave --wave-areas <slugs>` serves core
plus the areas under test as ONE cached block. Every record stamps `wave_areas`; `context_digest`
covers the exact bytes. `diff_golden_arms.py` now hard-fails when **the control did not hold an area
the treatment attached** — a control thinner than the treatment inverts the gate, and the
"regression" is then the control failing, backwards. Wire-probed (1 block, 1 breakpoint); the
unknown-slug, empty-set and wrong-mode guards all fire.

**5. Runbook v1.7.** "Two sweeps" (a count) becomes a **stopping rule**: per-modality finder passes,
each blind to the others, until **two consecutive dry passes**, with the convergence curve recorded —
a flat curve from pass 1 is a finding about the sweep, not about the area. The **adversarial critic
becomes Phase B2** with its own exit condition and a mandatory hunt record. **Phase C2** is the
coverage grid. Phase G's control arm is now `--context-mode wave`. Grid + dossier + ledger are
Definition-of-Done items.

**6. E0's two assertion residuals, paid down away from a gate** (as E0 scheduled). #38's "reassures a
denial isn't the end" **stops being a regex** — it under-matched a correct answer three times in five
days, each on a different true phrasing, and it cost E0 a frontier-model attribution read to conclude
it was never a regression; it moves to `human` on test 3's warmth-beat precedent, with the machine
floor keeping the 90-day window, the objection route and the fabricated-window guard. Re-graded
against all five banked E0 runs: PASS on every one. **#37's 3500-char cap is deliberately NOT moved** —
its five samples (3222·3432·3453·3543·3711) span three artifacts plus two resamples, at most two per
arm, and two per arm attributes nothing; the samples and the reasoning are now in the file so W1
decides it at ≥5 per arm.

### TWO STRUCTURAL FINDINGS — both scheduled into E0c, both must land before W1

**(a) The service-area derivation does not survive contact with the province.**
`shard_classify.service_area_of()` infers a municipality's area from `upper_tier`, with a two-entry
hand map for exceptions. That is right for all six covered areas and **wrong for 26 of the 47**:
**153 single-tier municipalities whose SSM is not themselves** (every municipality in the nine
northern DSSABs is single-tier, so the rule would create 153 one-municipality "areas" instead of 9
district slices) and **40 lower-tier municipalities whose upper tier is not the SSM** (Middlesex →
City of London, Essex → Windsor, Elgin → St. Thomas, Perth → Stratford, Frontenac → Kingston, SD&G →
Cornwall, Brant → Brantford, Haliburton → Kawartha Lakes, Prince Edward → Lennox & Addington,
Haldimand → Norfolk). **W1 hits it immediately, via London.** Fix: an explicit service-area column on
the crosswalk that `service_area_of()` reads, collapsing `SEPARATED_CITY_SERVICE_AREA` into data.
Store-only, and the acceptance test is that today's six areas render **byte-identical**.

*Classified LOCAL, not STRUCTURAL, and here is the reasoning so the owner can overrule it: no later
block's premise is refuted, no architecture trigger is crossed, and the plan's shape and sequence do
not move. It adds one bounded, provably-no-op task to a session that already rebuilds the crosswalk
mechanically. If that reads as too generous, the escalation is a replan brief — say so and it gets
written.*

**(b) An SSM's name is often not the name families use.** Ten areas are named for a city but serve a
county: a Strathroy family says **"Middlesex"**, not "London". Every area's detail block in the
manifest carries the `area-name aliases to carry` line. Skipping them is a silent recall loss for
exactly the rural families the local tier exists to reach.

### What E0c must now do, in addition to its own block

1. **Add `designation` and an explicit service-area column to `data/geography_crosswalk.csv`**, teach
   `service_area_of()` to read the latter and `municipality_forms()` the former, and add
   `AMBIGUOUS_TOKEN_RESOLUTIONS` (empty at first — its first entry is W4's). **Prove byte-identical**:
   `sh scripts/regenerate_artifacts.sh` then diff `alpha_context_core.txt` and every slice. Store-only
   → no gate. If it is NOT byte-identical, stop: that means the derivation was doing something the
   column does not reproduce, and that is worth understanding before 41 areas depend on it.
2. **Make Phase A require `designation` and the service area for every new municipality**, and require
   the area-name aliases from the manifest.
3. The blind Halton run should exercise **runbook v1.7**, not v1.6 — the dry-pass stopping rule, Phase
   B2's critic, and Phase C2's grid. The audit already flags **2 Halton cells** (no home-accessibility
   repair grant, no adapted recreation): a blind run that finds them is evidence the protocol works.

---

## SESSION E0c — Blind protocol validation on Halton ✅ DONE (2026-08-12) — **GO**

**Milestone M-E0c met. Measured row recovery: 25/25 = 100%. Coverage grid: 28/28 dispositioned.
Both bars cleared → GO for W1.** No paid run; no served byte moved. Canonical record:
`notes/dossiers/halton.md`. Runbook is now **v1.9**.

**The two crosswalk columns shipped first** (`6cce778`). `designation` and `service_area` are now data on
`geography_crosswalk`, seeded from the committed MMAH snapshot and checked against it on every commit.
`service_area_of()` and `area_groups()` read the column, so an area can hold municipalities of different
tiers — which is exactly what London + Middlesex is. `municipality_forms()` emits only the real designation:
**live tokens 406 → 288 with zero bare names lost**, province-wide ambiguities at 47 areas **26 → 20**, and
the live tokens the whole expansion breaks **2 → 1** (`hamilton`, W4). `AMBIGUOUS_TOKEN_RESOLUTIONS` added,
empty, with its rules written down. **Acceptance test passed: core and all six slices byte-identical**; only
the unserved full-mode artifact gained the columns. Writing the seeder surfaced the hazard immediately — a
name-keyed lookup handed the City of Hamilton the *Township* of Hamilton's designation.

**Recovery, by class** (answer key = the strip diff, opened only after the candidate set was frozen):

| Class | Key | Recovered | |
|---|---:|---:|---|
| Local programmes | 14 | 14 | 100% |
| Local resources | 5 | 5 | 100% |
| Single-area interactions | 2 | 2 | 100% |
| Crosswalk rows | 4 | 4 | 100% — **geography spine ASSISTED** by the validator's MMAH check, declared |
| Cross-area catchment extensions | 6 | 6 | 100%, and **no duplicate body was authored** |
| Former-municipality alias tokens | 28 | 28 | 100% (Burlington's six came back **unsourced** — re-source them) |

**⚠ THE SWEEP DID NOT CONVERGE, AND THAT IS THE FINDING.** Three passes, none dry; the frontier-model critic
then found **20 holes, 7 genuinely new**. Pass 2's angles were not more of pass 1 — they produced whole
categories pass 1 could not structurally reach. **The modality table was incomplete, not the diligence.**
Runbook v1.9 adds three modalities and tightens the stopping rule to *two dry passes across the full table*.

**Three FALSE ABSENCES were measured** — the most valuable output of the run:
1. A competent fetch-only agent wrote *"the Town of Halton Hills has no recreation fee-assistance programme
   of its own."* It has one, inside a **collapsed JavaScript accordion** on a different page, reachable only
   by driving a browser. → **a fetch-only "not found" is no longer a verified absence** (runbook Phase B step 0).
2. The community index reported **no Down syndrome association** for Halton; the school boards' SEAC lists
   have one.
3. The community index reported **no adult dual-diagnosis provider**; there is one — on the *neighbouring
   region's* healthline (St. Joseph's Hamilton), invisible to a "Halton"-scoped sweep.

**Modality calibration the waves should weight** (measured yield, not opinion):
- **Agency snowball is the highest-yield modality** — organisations list each other, and the small ones exist
  only on a bigger one's resource page. Its three richest artefacts were unreachable by directory search.
- **Provincial programme → local delivery agent** produced an entire layer (lead-agency designations, the
  ODSP-ES provider list from open data, ADP authorizers) that seven pass-1 modalities never touched.
- **Local news + council/staff reports** is the only modality that sees *change* — and the only one that
  could settle whether a programme with a dead public page was still running.
- **School-board guides beat government pages** for naming small local agencies. Run both boards: Halton's
  Catholic board publishes a transition guide naming agencies with addresses; the public board names none.
- Low relative yield for effort: service clubs and fraternal orders (near-total verified absence), and
  wish/dream charities (zero new area-specific rows).

**Two hard operational limits found:** the **WebSearch 200-call session cap bound in six of thirteen agents**
(this will bite hard at 5–7 areas per wave), and **direct PDF fetches return unparsed binary** —
`r.jina.ai` clears both that and most 403s, **but only if the inner scheme stays `https`**.

**Free finds — real Halton gaps, ~15 programme-class and ~25 provider-class**, listed in the dossier §7.
They close **both** symmetry-audit flags for Halton (home-accessibility repair, adapted recreation) and add
the elopement-safety, crisis-line, transition-internship and public-health-dental cells. **Not shipped this
session — batched into W1** (see the W1 block; they are slice-only and gate narrow, but they ride W1's full
gate anyway, so there is nothing to gain from a separate $2–5 run).

**Freshness corrections the run produced against LIVE rows:** Burlington's rec fee assistance widened to
LICO+25% with two-year approvals; `prog_milton_access_plus`'s explicit "re-verify the fare" is **resolved**
(conventional fare, cash $4.25 from 2026-01-02, SPLIT covers 100% for eligible Milton residents);
**United Way Halton & Hamilton dissolved 2026-04-01** (permanent — the body no longer exists under that name).

**OWNER RULING (2026-08-12) — labour disruption does NOT go into rows.** The run also surfaced real turmoil
(CWSDS emptied five group homes Oct 2025 and was struck Nov 2025 – Mar 2026; a province-wide community-services
strike was still running on 2026-08-10; Community Living Oakville was in a legal strike position in May).
**Layer 1 records the persistent state of the landscape — the agency exists.** Do not withhold a row,
downgrade confidence, or hedge prose because of a strike; a caregiver reading that row in 2027 would be told
about a dispute that ended a year earlier. **The dividing line is permanence, not severity:** a dissolution,
closure or rename is corrected now; a strike or a paused intake is not a row edit; an **ambiguous-but-dated**
event like the group-home consolidation is carried as a **refresh trigger** for E2 to re-verify, and the rows
change only if it has not reversed by then. Full statement: `notes/dossiers/halton.md` §7c-bis. **Every wave
inherits this.**

**Also fixed on main:** the shard-reconstruction negative tests could pass *vacuously* — the "stranger slice"
was only required to be foreign to the multi-area fixture, so when it landed on the single-area row's own
area the corruption was a no-op. Removing Halton made them collide immediately; any wave that reorders
`local_resources` could have done the same.

**Instruments committed:** `scripts/strip_area_for_blind_validation.py` (mechanical, refuses to run anywhere
with a `.git`), `notes/dossiers/halton.md`, 28 Halton rows in `notes/coverage_grid_dispositions.csv`,
3 new locale fixtures, 3 new phone-ledger lines (HARP status · APSW delivery agent · the ActiVan cash fare).

---

## SESSION E0c — original block (superseded by the DONE record above)

*Kept for provenance. Do not re-run.*

**FIRST ACTION: read `notes/ontario_expansion_plan.md` — this block's own plan — in FULL** (locked owner decisions, standing constraints, the replanning protocol, milestones, and every DONE record above this block). This block is one session of that plan and inherits all of it.

**Operate autonomously end-to-end.** Stop points: (1) a small paid gate ONLY if shipping found Halton gaps this
session (estimate ~$2–5; alternatively batch them into W1's gate — say which in the close-out); (2) push if
shipping; (3) judgment fork. **Ground truth is the repo, not this prompt.** Prereqs: E0 + E0b DONE.

You're picking up **Antonio**. Job: prove the onboarding protocol finds what exists, against ground truth we
already own — BEFORE 41 unknown areas inherit its blind spots.

0. **First, the two crosswalk columns E0b's measurement made necessary** (full statement in E0b's DONE
   record above — read it): add `designation` and an explicit **service-area** column to
   `data/geography_crosswalk.csv`; have `shard_classify.service_area_of()` read the service-area column
   instead of inferring from `upper_tier` (the inference misfiles 193 municipalities across 26 of the 47
   areas, and **W1 hits it via London/Middlesex**); have `build_locale_matcher.municipality_forms()` emit
   only the real designation; add an empty `AMBIGUOUS_TOKEN_RESOLUTIONS` map per the collision decision.
   **Both are store-only** — `COMPACT_FIELDS["geography_crosswalk"]` is a render allowlist. **Acceptance
   test: `sh scripts/regenerate_artifacts.sh`, then diff `alpha_context_core.txt` and every slice —
   byte-identical, or stop and understand why before 41 areas depend on it.** Also make runbook Phase A
   require both columns, plus the area-name aliases the manifest lists per area.
1. **Prepare the blind fixture.** Do this AFTER item 0 is committed to main — item 0's acceptance test is
   byte-identical artifacts, and a stripped Halton changes them, so the two cannot be in flight together.
   In an isolated worktree, strip every Halton-classified row (programs, resources, joins, single-area
   interactions, its scenarios/fixtures) from `data/` — mechanically, via `shard_classify` (commit the
   stripping script; the diff is the answer key). The blind session must have no access to the real Halton
   rows, the Halton slice artifact, or git history of them.
   - **⚠ STRIP `scripts/fixtures/projected_ontario_crosswalk.csv` TOO — it leaks part of the answer key.**
     E0b merged the six covered areas' hand-curated aliases into that fixture so the collision measurement's
     "today" arm matched the live token set, which means Halton's Burlington row carries *Aldershot, Alton
     Village, Brant Hills, Headon Forest, Roseland, Tyandaga* in plain sight. Blank the
     `former_municipalities` cell for Halton's four municipalities in the worktree copy. Leave the rest of
     the fixture: the municipality names, tiers and SSM assignment are public MMAH facts the blind session is
     entitled to, and `validate_data.py`'s geography-authority check needs them to run at all.
   - **Because of that check, Phase A geography is partly ASSISTED, not blind.** The validator will refuse a
     wrong municipality spelling or a wrong service area. That is correct behaviour and worth keeping — but
     **score crosswalk facts as their own class in item 3 and say they were assisted**, so the headline
     recovery rate is not flattered by a check doing the work.
2. **Run the full updated runbook §4 (Phases A–H incl. dry-pass rule + critic) for "Halton" as if new**, with
   the wave-grade fan-out: multi-modal finder agents (CMSM program list · 211 · funding aggregators · CTC and
   hospital family-resource guides · regional legal clinics · municipal sites), convergence to two dry passes,
   then the adversarial critic. Chrome MCP for robot-blocked hosts. Produce the candidate set, the dispositioned
   grid, and the dossier — the full wave deliverable, blind.
3. **Score it against the answer key.** Report: row recovery % overall and by class (programs / resources /
   interactions / crosswalk facts); template cells dispositioned %; which modality found each recovered row
   (this calibrates which sources are load-bearing); every miss with a root cause (source not swept? swept but
   not surfaced? surfaced but wrongly rejected?); and any **genuine finds the real data lacks** (the free
   adversarial-pass payoff — these are real Halton gaps).
4. **Go/no-go: ≥95% row recovery AND 100% template cells dispositioned → GO for W1.** Below either bar: fix the
   protocol (not the output) in runbook §4, then re-validate blind on **Peel** before any wave. Record the
   measured recovery rate in this plan and the runbook — it is the sprint's quality constant.
5. **Ship Halton's found gaps** as slice-only adds (post-E0 they gate narrow) — this session or batched into W1;
   log phone-only facts to the ledger; add any new Halton fixtures.

**Close-out:** update this plan (block → DONE; recovery rate; GO/NO-GO; modality calibration notes the waves
should weight), runbook §4 fixes committed, memory `layer1-comprehensiveness-model` updated with the measured
recovery rate. **Do the memory and plan updates from the MAIN checkout, not the blind worktree** — memory
`multi-session-worktree-workflow` records that the memory store × worktree interaction is unverified, and the
blind worktree is throwaway by design. **On GO: write `## SESSION W1` into this plan as a concrete block — the W‹n› template with wave
number, W1's areas, and retro area (Toronto) filled in from the manifest — so the owner pastes it verbatim,
editing nothing.**

---

> **⚠ AN INDEPENDENT REVIEW OF THIS PLAN IS IN FLIGHT (2026-08-12).** Brief:
> `notes/e0c_learnings_for_review.md` — self-contained, measured-vs-assumed tagged, and it asks seven
> questions including whether the E0c go/no-go bar was sound, whether E0d is worth running at all, and
> whether 47 areas is still the right target. **Do not start E0d or W1 until that review lands.**

## SESSION E0d — The candidate cheap configuration ✅ DONE (2026-08-13) — **VIABLE; SECOND SAMPLE REQUIRED**

**Full record: `notes/e0d_results.md`. Brief-adaptation diff: `notes/e0d_brief_adaptation.md`.**
No paid run; no served byte moved; no data rows.

| Measure | E0c (control) | E0d (candidate) | |
|---|---:|---:|---|
| **Known-row recovery** (25-row answer key) | 25/25 | **25/25** | **gate 1 cleared** |
| **Adjudicated shippable novel finds** | 36 | **102** | **2.83×** |
| Research tool calls | 2,715 | **1,547** | 0.57× |
| Shippable finds per 100 tool calls | 1.3 | **6.6** | **5.0×** |
| Alias tokens | 28/28 | **11/28** | **the one regression** |
| Overlap with E0c §7 (diagnostic only) | — | ~30/35 | ~86% |

**Decision-rule branch: yield ≥85% → configuration VIABLE → run a second cheap sample before acting.**
Not adopted on one sample. A false "cheap works" is still costlier than a false "cheap doesn't".

**Yield method.** E0c pool = dossier §7a+§7b+§7c (39, curated). E0d pool = its 273 candidates minus the 25
live rows (247, deliberately uncurated and tagged). All 286 shuffled under a fixed seed, blinded, split
four ways, adjudicated by four judges blind to arm. **The shippable COUNTS are the apples-to-apples number;
the precision rates (92.3% vs 41.3%) are a curation artifact and must not be read as noise.** The 2.83× is
an **upper bound** — but even if E0c's true shippable count were double what it recorded, E0d still clears
the bar. NOT-REAL: E0c 2.6% · E0d 5.3%; all four judges independently found the failure mode is *"surfaced
an intention or misfiled a place, not hallucinated programmes"*. Both arms lost HARP to the same ruling.

**⚠ THE PER-MODALITY TABLE — the first time any modality has been scored for PRECISION** (full table in the
results file). **Read it alongside, not against, E0c's calibration: E0c ranked modalities by *unique
contribution*, this ranks them by *adjudicated shippability*.** Both runs agree snowball contributes the most
unique finds; what is new is how much of that is out of scope. No cross-arm modality claim is available —
E0c's modalities were never adjudicated this way.
1. **Municipal sites are the cleanest source measured — 18/18, zero losses.** Never skip or thin this one.
2. **211/community index is the single biggest shippable contributor (31).**
3. **Snowball: highest volume, 32% precision.** Keep it; don't treat its output as rows without a scope filter.
4. **Funding aggregators are the worst precision measured — 4 shippable of 33**, the rest service clubs,
   fraternal orders and hospital foundations with no family-facing fund. **Replicates E0c's own "low yield
   for effort" finding** with a number. E0c weighted the modality up on one rich artifact (Holland Bloorview);
   one rich document is not a reason to weight a whole sweep.

**The one regression — alias tokens 11/28, and it is BRIEF-FIT, not capability.** The brief asks for
"historic villages, hamlets and well-known **neighbourhoods**"; E0c served the neighbourhood reading
(Glen Abbey, Tyandaga, Beaty), E0d the historic reading (Campbellville, Nelson, Nassagaweya) — correctly
sourced and honestly self-flagged. Halton Hills scores 7/7 because there the readings coincide. The
verbatim-brief rule forbade the one-word fix. **Fix the instruction before any wave runs this config** —
an unmatched Glen Abbey family is E0b structural finding (b) happening for real.

**Where the cheap arm BEAT the expensive one** (recorded so this is not read as a negative result):
`insidehalton.com`, which E0c recorded as *"effectively unsearched"*, was cracked via DuckDuckGo-through-
r.jina.ai → five finds E0c lacks · **HARP resolved out of the 331-page 2026 Budget PDF** via local PyMuPDF
scanning, a technique in neither arm's briefs · the CIOC `STerms` parameter recovered from OpenCIOC's public
GitHub source · the JS-accordion row and `oakcl.org` both recovered · **ActiVan companions ride free**,
closing a phone-ledger line · novel finds incl. MagnusCards, SMILE Canada's Accessibility Fund, care-A-van
free to all riders since 2025-05-01, and Halton Hills replacing physical-only ActiVan forms.

**Cost levers, measured:** the **≤2 fan-out cap barely bound** (12 finders → 16 sub-agents; E0c's 12 → 13).
Capping breadth saves almost nothing — **E0c's unobserved 25% came from THREE-LEVEL recursion, so the
one-level rule is the clause doing the work**. Fetch-persistence did **not** lose cross-report connections
(791 digests on disk), though finders needed nudging to read their own sub-agents' files back.
**No token ratio is claimed against E0c's 71.1M** — the harness counts on a different basis and quoting
across two metrics is the error the corrected spend section exists to prevent. Tool calls are comparable.

**Confounds, all biasing AGAINST the candidate:** I over-parallelised (10 concurrent vs E0c's 7→3→2),
producing a 20-concurrent-subagent spawn block, WebSearch exhaustion, and **Chrome tab contention two agents
independently reported and correctly refused to work through**. My mid-run nudges are an intervention E0c
lacked and slightly *raise* E0d's yield — twice I wrongly called a slow sub-agent dead (one finished at 16.7
min / 169 tool calls) and both agents corrected me in writing. **The adversarial critic could not run on
Fable — four launches died on immediate 529 — so it was re-run on Opus as a declared substitution and its
finds are excluded from BOTH arms' yields. This run therefore has NO convergence evidence.** The
adjudication also ran on Opus, blind and symmetric. E0d's pool is Sonnet-finders-only while E0c's 39
includes its Fable critic's 7 finds — making the comparison conservative.

**What W1 must do with this:** W1 still runs the **E0c configuration** — one sample does not change the
waves. But W1 **should** adopt the corrected per-modality weighting above, and **must** carry the alias fix.

### Next actions, in order
1. **Fix the alias instruction** (one clause naming current neighbourhood/subdivision names as in scope).
2. **Second sample on a DIFFERENT area** — Ottawa or Durham, not Halton; a same-area re-run cannot separate
   configuration from area. **Run it sequentially, not 10-wide.**
3. If it holds → adopt for the waves with corrected modality weights; **re-validate at the first
   sparse/DSSAB-class area (~W5)** before trusting the tail.
4. Keep the **one-level** sub-agent rule; the ≤2 cap is optional.
5. Orchestrator stays Opus; critic stays frontier and **remains unmeasured on this fixture**.

---

## SESSION E0d — original block (superseded by the DONE record above)

*Kept for provenance. Do not re-run.*

*Paste from here. Runs BEFORE W1. No paid golden run, no data rows, no served bytes.*

**FIRST ACTION: read `notes/ontario_expansion_plan.md` in FULL**, then
**`notes/dossiers/halton.md` §0, §3, §4.1 and §7** — the E0c dossier is the fixture's answer key and this
experiment's benchmark. **PREREQUISITE: `notes/e0c_finder_briefs.md` must exist** (the 12 executor briefs,
verbatim, exported from the E0c session — a fresh session cannot read another session's transcript). If it
does not exist, STOP and tell the owner to have the E0c session commit it.

**What this tests (reframed 2026-08-13 after independent review): not "is the model good enough" but
"is the configuration we would actually run good enough."** One arm, three deliberate changes bundled:
**Sonnet-5 finders + capped declared fan-out + fetch-persistence — scored on YIELD.** Bundling is
intentional: if the combined configuration preserves yield, we adopt it and attribution between its parts
does not matter; attribution only matters on failure, and the third-arm contingency below covers that.
**Under the owner's pace-don't-cut decision the payoff is denominated in THROUGHPUT (areas per usage
window), not dollars** — which is why token *count* reduction (hygiene) rides along with token *price*
reduction (model): E0c measured that ~half of all cost was agents re-reading pages already fetched.

**⚠ THE SCORING TRAP — TWO LAYERS, avoid both:**
1. *Do not score on the 25 answer-key rows* (saturated, ~4 modalities each; no discriminating power).
2. **Do not score on OVERLAP with E0c's ~40 gap finds either.** Those finds averaged ~1.1 modalities each —
   near-singular events — which means a FRONTIER re-run of the same briefs would itself overlap poorly with
   its own first draw. There is no measured same-model overlap baseline (too expensive to buy), so any
   overlap threshold floats on an unknown denominator. This is [[golden-suite-variance-floor]] transposed to
   research: one sample per arm, and here even the control is one sample. **Overlap is recorded as a
   DIAGNOSTIC only.**

**Score on YIELD, via blind pooled adjudication:** pool this run's beyond-answer-key candidate finds with
E0c's ~40, strip the arm labels, and have the frontier critic adjudicate every item (real-and-shippable /
real-but-out-of-scope / not-real). The arms are compared on **count × adjudicated quality of novel finds**.
Two runs can be equally good and overlap at 40%; yield measures discovery power, overlap measures agreement
with one lucky draw.

**Method:**
1. Rebuild the blind fixture: `scripts/strip_area_for_blind_validation.py --area halton`. Deterministic —
   identical fixture and answer key to E0c. (Web state has drifted a day or two; log fetch failures rather
   than chasing them.)
2. Re-run the **12 briefs from `notes/e0c_finder_briefs.md`** — and read that file's caveats first:
   briefs 8–12 carry findings from the passes before them (the `r.jina.ai` note, snowball seeds), so they
   are NOT independent of pass 1. That is fine for this A/B — both arms share the identical dependency —
   but do not read pass-2+ results as evidence of unaided discovery, and note the 13 sub-agent briefs are
   not in the file (finder-authored, never captured; the declaration requirement exists because of this). **One mechanical brief-adaptation pass is
   allowed** — clarifications only, no new content, diff committed — because the briefs were implicitly
   tuned against frontier finder behaviour and Sonnet 5's documented trait on this project is more literal
   instruction-following; without this, a "Sonnet finds less" result partly measures brief-fit, not
   capability. Brief-fit is hereby the **third declared suspect** alongside model and fan-out cap.
3. **Finders on Sonnet 5.** Not Haiku — Sonnet beat Opus on this project's own golden suite at 0.40×
   ([[sonnet5-solo-golden-eval]]); that eval measured answering from cached context, not web research, so it
   is a prior, not a result.
4. **Fan-out capped AND declared:** ≤2 sub-agents per finder, one level deep, distinct source class, model
   named explicitly on every spawn (a sub-agent may inherit the *session* model — unstated, it silently runs
   Opus and invalidates the arm).
5. **Fetch-persistence (the hygiene half of the candidate config):** finders persist fetched-page digests
   and findings to files; the orchestrator works from the files, not from full reports held in context;
   report caps apply. **This is itself under test, not assumed lossless** — persisted-file orchestration
   could lose the cross-report connections in-context reading enabled. It shares the arm; the third-arm
   rule covers it.
6. **Critic stays on Fable** (1.5% of E0c's cost, 7 of its new findings — nothing to gain by testing it).
   **Orchestrator stays Opus.** The honest claim is *cheap hygienic finders under an expensive orchestrator*.
7. Capture per-agent tokens and tool calls; verify from transcripts that every agent ran on the intended
   model; record effective tokens for the arm and the ratio vs E0c's 71.1M.

**Decision rule — fixed BEFORE the run:**

| Result | Reading | Action |
|---|---|---|
| **<95%** of the 25 known rows | clearly worse — even saturated rows are being missed | stop; keep the E0c configuration |
| Known rows fine, **adjudicated yield <70%** of E0c's (count × quality) | cheap config saturates the easy layer, misses the valuable one — **the expected outcome** | keep the E0c configuration; pace the cost |
| Yield **≥85%** of E0c's | candidate config viable | **run a second cheap sample before acting** — one sample cannot separate configuration from run-to-run variance; if the second holds, adopt, AND schedule a re-validation on the first sparse/DSSAB-class area (~W5) before trusting it on the tail, where the modality mix shifts toward exactly the judgment-heavy classes a cheap model would degrade on. Halton is the friendliest terrain in the province |
| Yield **70–85%** | ambiguous | **split by modality** — the per-modality yield table (mandatory deliverable, every branch: finds are modality-attributable for free) decides which sweeps go cheap (mechanical: municipal-site walks, directory enumeration, alias harvesting) and which stay on the current model (snowball, news/council, anything judgment-heavy) |
| Any failing/ambiguous result where the suspect matters | — | name the suspect (model vs fan-out cap vs brief-fit vs fetch-persistence) and, only if the answer would change the waves, run the third arm: current model + the same cap/hygiene |

Run **one** sample first. A false "cheap works" is far more costly than a false "cheap doesn't."

**Validity limits, stated up front so the close-out can't oversell:** (a) verbatim briefs = the pre-v1.9
modality table, so the result licenses only the relative claim ("this configuration vs E0c's on the same
method"), never "X% of what a v1.9 wave would find"; (b) nothing here answers whether EITHER configuration
is sufficient — gap finds at ~1.1 modalities each imply the true set is larger than anything measured; that
is what the per-wave critic and convergence bar exist for.

**Close-out:** record in this block — known-row recovery, adjudicated yield ratio, the per-modality yield
table, overlap (diagnostic), effective tokens per arm and the cost/throughput ratio, the decision taken, and
the resulting model/config assignment for the waves. Update runbook §4 only if the result changes the
method. If the answer is "keep the E0c configuration", say so plainly — a negative result is worth as much
as a positive one and must not be reported as a failure.

---

## SESSION W1 — Ottawa · Durham · Waterloo · London · Niagara (retro: Toronto)

*Paste from here. Nothing to edit — the parameters are already filled.*

**FIRST ACTION: read `notes/ontario_expansion_plan.md` — this block's own plan — in FULL** (locked owner decisions, standing constraints, the replanning protocol, milestones, and every DONE record above this block). This block is one session of that plan and inherits all of it.

**Operate autonomously end-to-end.** Stop points: (1) the paid wave gate (estimate ~$10; get go-ahead);
(2) the production push (one batched deploy for the whole wave); (3) a judgment fork — including any
recall/proactivity regression the attribution protocol sustains, and any cross-area interaction candidate
that resists the allowlist decision. **Ground truth is the repo + project memory, not this prompt** — ground
in `notes/ontario_wave_manifest.md` (this wave's rows), `landscape_onboarding_runbook.md` **v1.9** §4/§4A
(the method — follow it, don't reinvent it), **`notes/dossiers/halton.md` (E0c's measured modality
calibration — read §2, §3 and §5 before briefing a single finder agent)**, and the wave tracker's prior rows.
Prereqs: E0, E0b, E0c GO. **This is the first wave; there are no prior waves to inherit from.**

You're picking up **Antonio**. Job: onboard **Ottawa, Durham, Waterloo, London and Niagara** end-to-end to
the six-test bar, run the retro pass on **Toronto**, ship **E0c's Halton gap batch**, gate, ship. **The bar is
the world's best understanding of these areas' disability benefits landscape — comprehensiveness is proven by
receipts, not asserted.**

**W1-specific hazards, already known — do not rediscover them:**
- **London is the first area where `service_area` earns its keep.** The City of London is single-tier and is
  also the Service System Manager for **Middlesex County's** lower-tier municipalities. They are ONE service
  area holding municipalities of two different tiers. E0c's `area_groups()` handles it; write the column
  correctly and read the rendered lead-in, which will describe London as a two-tier area.
- **Carry the area-name aliases.** A Strathroy family writes **"Middlesex"**, never "London". The manifest
  gives the `area-name aliases to carry` line per area; W1 has several.
- **Collisions: W1 breaks nothing** (measured, E0b + re-measured E0c). Confirm from the exclusion-list diff
  anyway — that is the check, not the prediction.
- **Ottawa and Durham are large single/two-tier areas with their own transit and recreation tiers;
  Niagara has 12 lower-tier municipalities.** Budget the per-municipality symmetry work accordingly — E0c
  showed the four-town recreation/tax/snow layer diverges *within* a region in ways no regional page states.

**Per area (fan out the research — parallel agents per the runbook; verification is never diluted):**
1. **Geography first (Phase A):** crosswalk rows with correct `municipality_type`, **`designation`** and
   **`service_area`** (both required, both checked against the MMAH snapshot — the validator quotes the
   official value at you); CMSM sourced per-municipality from the official list, never inferred from the
   region name; separated-city handling per Phase A step 5; the manifest's area-name aliases; then regenerate
   the matcher and **read the exclusion-list diff**, dispositioning every newly-ambiguous token per the E0b
   policy (`AMBIGUOUS_TOKEN_RESOLUTIONS`, one reasoned entry, or drop).
2. **Multi-modal finder passes, each modality blind to the others — run the FULL v1.9 table**, which now
   includes **agency snowball**, **provincial programme → local delivery agent**, and **local news +
   council/staff reports**. E0c measured those three as the highest-yield and they did not exist in v1.7.
   **Continue until two consecutive passes across the full table surface zero new candidates** — record the
   convergence curve. E0c's Halton run needed more than three passes and still had holes; plan for four.
3. **Adversarial critic pass:** a FRESH agent on the **frontier model (`model: fable` via the Agent tool)**,
   different search angles, scored solely on holes found, **and asked for structural criticisms as well as
   rows** — E0c's critic found that one municipality sits on the neighbouring region's side of every health
   boundary, which changed how every Burlington row had to be written. **Acceptance threshold: an area is not
   done until a critic pass surfaces ≤2 shippable finds** — more means disposition them, run another finder
   pass, and re-run a FRESH critic. (Recovery-style bars are retired: E0c measured them saturated.)
4. **Verification to the six-test bar** per candidate. **A fetch-only "not found" is NOT a verified absence**
   — it must survive a browser check, and the disposition names the method. Use the Phase B step 0 toolkit
   (`r.jina.ai` with the inner scheme kept as `https`; CIOC `results.asp?STerms=`). **Budget the WebSearch
   allowance — the 200-call cap bound six of thirteen agents in E0c and this wave has five areas.**
   Thin-where-real allowed; every phone-only fact → `notes/phone_ledger.md`. `low` confidence = does not ship.
5. **Depth:** the deep-dive rubric on each shipped programme, or an explicit thin-flag — never silently shallow.
6. **The grid:** every template cell dispositioned — a row, or a **verified absence with source and date**.
   Municipal-tier cells need a disposition **per lower-tier municipality**. No blank cells.
7. **Golden scenarios (≥2 per area, `area` slug set, at least one local must-include) + locale fixtures.**
8. **Interactions:** local gateway/auto-qualify/reuse edges; any cross-area candidate goes through the
   allowlist decision consciously.

**Per wave:**
9. **Ship E0c's Halton gap batch** — `notes/dossiers/halton.md` §7 lists ~15 programme-class and ~25
   provider-class finds, plus three corrections to live rows and three new phone-ledger lines. They close
   both of Halton's symmetry-audit flags. Verify each to the six-test bar before shipping; **HARP and the
   APSW question are phone-first, not web-first.**
10. **Retro pass on Toronto** — critic + convergence top-up + verified-absence grid backfill against the
    existing rows. **Scope = the GAP-YIELDING modality subset per the Halton dossier's attribution table +
    the critic; skip the saturated enumerable layer** (locked decision 6, corrected cost). Record Toronto's
    measured retro cost in the tracker — it calibrates the remaining four. NOT a freshness refresh.
11. **Symmetry audit** across this wave + all covered areas; every flag resolved.
12. **Regenerate + measure:** `sh scripts/regenerate_artifacts.sh`; validators green; **report core tokens and
    the deepest slice** vs the absolute budgets (core warn 280K/fail 300K; slice warn 45K/fail 50K) in the
    tracker row. A budget warn = flag to the owner at the gate stop point; a fail = stop.
13. **Gate (STOP POINT):** control = `--context-mode wave --wave-areas ottawa,durham,waterloo,london,niagara,toronto`;
    treatment = the wave build. Both arms `--thinking disabled`, verified from the stamped results config.
    New areas' scenarios + the standing suite subset per §4A. Attribution protocol strictly: resample before
    believing any regression, and any regression surviving the first resample gets its attribution read done
    by a frontier-model (Fable) subagent; canaries #3/#7/#28 hand-read. **Also settle test #37's 3500-char
    cap here at ≥5 samples per arm** — E0b left it deliberately undecided with its five banked samples in the
    file. Zero sustained content regressions to ship.
14. **Ship (STOP POINT):** one batched deploy (five new slices + the Halton slice + the core rewrite).
    Post-deploy: one real conversation in a NEW wave area — locale lands, slice attaches, the Neon row shows
    the exact core+slice sum; `npm run verify:turns` clean.
15. **Close-out:** dossiers committed per area (`notes/dossiers/<slug>.md`); phone ledger updated; tracker row
    filled in `notes/ontario_wave_manifest.md`; **update this plan with anything W2 must inherit — especially
    a measured per-area cost in wall-clock and agent count, since E2's capacity model is built from it.**
    **Finally, write the `## SESSION W2` block into this plan** (W2's areas and retro area from the manifest)
    so the owner pastes a ready block. **After W2:** include a one-paragraph wave-size recommendation
    (stay 5–7 vs go 10–12) with the evidence.

---

## SESSION W‹n› — Wave template (paste once per wave; fill the ‹parameters› from the manifest)

*Paste from here, after filling: wave number ‹n›, this wave's areas from `notes/ontario_wave_manifest.md`, and
its retro area (W1 Toronto · W2 Hamilton · W3 Peel · W4 York · W5 Simcoe · W6+ none).*

**FIRST ACTION: read `notes/ontario_expansion_plan.md` — this block's own plan — in FULL** (locked owner decisions, standing constraints, the replanning protocol, milestones, and every DONE record above this block). This block is one session of that plan and inherits all of it.

**Operate autonomously end-to-end.** Stop points: (1) the paid wave gate (estimate ~$10; get go-ahead);
(2) the production push (one batched deploy for the whole wave); (3) a judgment fork — including any
recall/proactivity regression the attribution protocol sustains, and any cross-area interaction candidate that
resists the allowlist decision. **Ground truth is the repo + project memory, not this prompt** — ground in
`notes/ontario_wave_manifest.md` (this wave's rows), `landscape_onboarding_runbook.md` §4/§4A (the method —
follow it, don't reinvent it), the E0c recovery report (modality weights), and the wave tracker's prior rows.
Prereqs: E0, E0b, E0c GO, and all prior waves DONE.

You're picking up **Antonio**. Job: onboard this wave's areas end-to-end to the six-test bar, run the retro
pass on ‹retro area›, gate, ship. **The bar is the world's best understanding of these areas' disability
benefits landscape — comprehensiveness is proven by receipts, not asserted.**

**Per area (fan out the research — parallel agents/Workflow per the runbook; verification is never diluted):**
1. **Geography first (Phase A):** crosswalk rows with correct `municipality_type`/`upper_tier`; CMSM sourced
   per-municipality from the official list (never inferred from the region name); separated-cities map entry if
   the manifest flags one; then regenerate the matcher and **read the exclusion-list diff** — every
   newly-ambiguous token reviewed and dispositioned per the E0b policy decision.
2. **Multi-modal finder passes** (each modality blind to the others): CMSM/DSSAB program pages · 211 Ontario ·
   funding aggregators · CTC/hospital family-resource guides · regional legal clinic · municipal sites ·
   anything E0c's calibration weighted up. **Continue until two consecutive passes surface zero new candidates**
   — record the convergence curve in the dossier.
3. **Adversarial critic pass:** a FRESH agent on the **frontier model (`model: fable` via the Agent tool — per
   the plan's replanning-protocol section)**, different search angles, scored solely on holes found.
   **Acceptance threshold: ≤2 shippable critic finds, else another finder pass + a fresh critic.** A
   fetch-only "not found" is never a verified absence. Its
   findings are dispositioned like any candidate. An empty critic report after a genuine hunt is itself
   evidence; a lazy one is not — the critic must document where it hunted.
4. **Verification to the six-test bar** per candidate: two independent sources, parent+child URLs live (Chrome
   MCP for robot-blocked hosts), catchment documented, in-population match, verifiable contact, current
   operation. Thin-where-real allowed; every phone-only fact → `notes/phone_ledger.md`. `low` confidence = row
   does not ship. Disability-relevance rule applies.
5. **Depth:** the deep-dive rubric on each shipped program (fund mechanics, payee rules, deadlines, appeals) or
   an explicit thin-flag — never silently shallow.
6. **The grid:** every template cell dispositioned — a row, or a **verified absence with source and date**
   ("no municipal recreation subsidy; routes to Jumpstart per ‹source›"). No blank cells.
7. **Golden scenarios (≥2 per area, `area` slug set, at least one local must-include) + locale fixtures** into
   `scripts/locale_fixtures.json`.
8. **Interactions:** model local gateway/auto-qualify/reuse edges (the ODSP-auto-qualifies-transit class);
   any cross-area candidate goes through the allowlist decision consciously.

**Per wave:**
9. **Retro pass on ‹retro area›** (W1–W5): critic + convergence top-up + verified-absence grid backfill against
   the existing rows. Found gaps ship as slice-only adds in this wave's deploy (narrow-gate class, but they ride
   the wave's full gate anyway). NOT a freshness refresh.
10. **Symmetry audit** across this wave + all covered areas; every flag resolved (row, verified absence, or
    explained structural difference).
11. **Regenerate + measure:** `sh scripts/regenerate_artifacts.sh`; validators green; **report core tokens and
    the deepest slice vs the absolute budgets** (core warn 280K/fail 300K; slice warn 45K/fail 50K) in the
    tracker row. A budget warn = flag to owner at the gate stop point; a fail = stop.
12. **Gate (STOP POINT):** control = core + this wave's areas + the retro area (E0b's redefinition); treatment =
    the wave build. Both arms `--thinking disabled`, verified from stamped results config. New areas' scenarios
    + the standing suite subset per §4A. Attribution protocol strictly: resample before believing any
    regression — and any regression that SURVIVES the first resample gets its attribution read done by a
    frontier-model (Fable) subagent before it is either accepted or escalated; canaries #3/#7/#28 hand-read. Zero sustained content regressions to ship.
13. **Ship (STOP POINT):** one batched deploy (slices + core rewrite together). Post-deploy observation: one
    real conversation in a NEW wave area — locale lands, slice attaches, Neon row shows the exact core+slice
    sum; `npm run verify:turns` clean.
14. **Close-out:** dossiers committed per area; phone ledger updated; tracker row in
    `notes/ontario_wave_manifest.md` filled (areas · gate spend · core size · deepest slice · recovery/critic
    notes · date); memories touched only if something structural changed; update THIS plan file with anything
    the next wave must inherit. **Finally, write the NEXT
    wave's block into this plan** — the W‹n› template with that wave's number, areas, and retro area filled from
    the manifest (after wave 3, the next block is E2, already written) — so the owner always pastes a ready
    block, never edits a template. **After W2:** include a one-paragraph wave-size recommendation (stay 5–7 vs
    go 10–12) for the owner — with the evidence.

---

## SESSION E2 — The refresh method, DEFINED (docs-only; run after wave 3)

*Paste from here.* **Prereq: ≥3 waves shipped** — the capacity model must be built from measured dossier
timings, not guesses; that is why this session runs mid-sprint, not first or last.

**FIRST ACTION: read `notes/ontario_expansion_plan.md` — this block's own plan — in FULL** (locked owner decisions, standing constraints, the replanning protocol, milestones, and every DONE record above this block). This block is one session of that plan and inherits all of it.

**Operate autonomously end-to-end.** No stop points (docs only; no data rows, no served bytes, no paid runs).
**Ground truth is the repo** — the wave dossiers (measured per-row verification times and per-source
fetchability), `notes/phone_ledger.md`, runbook §4A, memories `layer-one-freshness-commitment`,
`url-freshness-bot-block-false-negatives`, `layer1-url-freshness-pass-2026-07`.

You're picking up **Antonio**. Job: fill `landscape_onboarding_runbook.md` **§8** (currently a stub) so that
keeping 47 areas current is a described, repeatable operation. Required content, at minimum:

1. **Prioritization rule:** oldest `last_verified_date` first + event triggers (the data's
   `re_verification_trigger` rows with dated changes; program-rename/rate-change news).
2. **Per-field cadence:** action-source URLs (year-stamped PDFs, JS/Salesforce portals) rot fastest — tightest
   cadence; explainer pages slowest. Derive cadences from the measured URL-failure history, not intuition.
3. **The fetchability register:** per source, WebFetch vs curl+PDF vs in-browser (Chrome MCP) — seeded from the
   wave dossiers' source registers, so refresh never rediscovers fetchability.
4. **Gate consequence per refresh type, from §4A:** field-level corrections → narrow (that area); row
   add/remove → slice-only post-E0-Arm-B but still gated; reclassifying edits → full. Include the mechanical
   check (regenerate, diff core).
5. **The capacity model for 47 areas:** from measured wave timings — rows/hour verified by class, the phone-tail
   rate, the browser-verification rate — compute what quarterly re-verification of high-volatility fields +
   6-month full passes actually costs, and name what must be automated (URL liveness sweeps, PDF year-stamp
   detection, decline-by-area review) for it to be sustainable. **This is the piece most likely to be
   under-planned; stale data destroys the trust the local tier exists to earn.**
6. **Schedule the first cycle:** the original six areas' verification dates start aging out first — put dates
   against the first refresh pass and its gate class.

**Close-out:** runbook §8 filled; `layer1-refresh` skill pointed at it; memories
(`layer-one-freshness-commitment`, `landscape-onboarding-runbook-plan`) updated; this plan updated.

---

## Wave tracker

Lives at the foot of `notes/ontario_wave_manifest.md` (created by E0b) — wave · areas · retro area ·
gate spend · sustained regressions · core tokens · deepest slice · recovery notes · shipped date). This plan
file tracks only session status:

| Session | Status |
|---|---|
| E0 — architecture (duplication + budgets + counts) | ✅ DONE 2026-08-11 — shipped + live; core 230,908 tok, deepest slice 29,193; $14.12 |
| E0b — manifest + collisions + tooling | ✅ DONE 2026-08-12 — 41 areas partitioned 5/6/7/7/7/7/2; collisions measured (2 of 406 live tokens lost, W4) + policy decided; tooling + wave control arm committed; $0 golden |
| E0d — candidate cheap configuration (Sonnet finders + capped fan-out + fetch-persistence), scored on YIELD via blind pooled adjudication | ✅ **DONE 2026-08-13 — VIABLE, second sample required before adoption.** Known rows **25/25**; adjudicated shippable novel finds **102 vs 36 = 2.83×** at **0.57× the tool calls** (5.0× per call). One regression: alias tokens 11/28, diagnosed as brief-fit. **Per-modality table revises E0c's calibration** — municipal sites 18/18, 211 index 31 shippable, snowball high-volume/32%-precision, funding aggregators 4-of-33. Critic could not run (Fable 529 ×4) → Opus substitute, excluded from both yields; **no convergence evidence this run.** $0 golden. Record: `notes/e0d_results.md` |
| E0c — blind Halton validation | ✅ DONE 2026-08-12 — **GO. Row recovery 25/25 = 100%; grid 28/28 dispositioned.** Crosswalk columns shipped store-only (core + all slices byte-identical); tokens 406→288. Sweep did NOT converge → runbook v1.9/v1.10. **$0 golden, but ~71M effective tokens of research — see the corrected spend section.** |
| W1 — Ottawa · Durham · Waterloo · London · Niagara (retro Toronto) | **READY — block written, paste verbatim.** Carries E0c's Halton gap batch |
| W2 … W~7 — the waves | PENDING — partition set, see `notes/ontario_wave_manifest.md` |
| E2 — refresh method (after wave 3) | PENDING |
