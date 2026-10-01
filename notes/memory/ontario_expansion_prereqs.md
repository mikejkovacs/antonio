---
name: ontario-expansion-prereqs
description: "SCOPE WAS 12 AREAS AND **THE ONBOARDING ARC IS COMPLETE — 12/12 LIVE 2026-10-01 at 76.1% of Ontario (10,818,649 people; = 76.5% against the municipal-only denominator). Only E2, the docs-only refresh-method session, remains.** W0 ✅ · W1 ✅ 2026-09-14 (Ottawa · Durham · Waterloo · London · Niagara; 769 rows, two gates $49, deploy 1c79140, London 382,554 on the wire) · **W2 ✅ Windsor/Essex/Pelee SHIPPED + LIVE + WIRE-VERIFIED 2026-10-01** — 170 rows (202 verdicts, 72% moved, 15.1:1, 0 refuted), THREE gates all ship-bar-met ($59.46; eleven areas would not fit one control), core 240,953 / windsor slice 153,749 / prefix 394,719, live Kingsville turn 394,695 vs 394,702 predicted = 7 tokens. W2 was also the gate for W1's ungated cap lift. Owner ruling: 34 out-of-population rows HELD rather than breach the 400K prefix (my first list of 44 was wrong; 1 was disability-specific). Runbook v1.16. **Per-area core cost is only ~135 tokens, so the architecture is NOT near a wall on area count — the gate is, and it scales with TOTAL coverage: W1 $9.80/area vs W2 $59.46/area, which is why any re-entry should run waves of 7+.** Anchors: notes/dossiers/windsor.md, notes/w2_gate_record.md, notes/w2_runbook_items.md, ontario_expansion_plan.md (E2 go-ahead + wave-size recommendation)."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8d91929e-400b-4587-b88f-6d21a5a59441
  modified: 2026-10-01T19:00:00.000Z
---

## ✅ TERMINAL STATE (2026-10-01) — read this first

**The arc is done.** Twelve areas live: toronto · hamilton · peel · halton · york · simcoe (W0) ·
ottawa · durham · waterloo · london · niagara (W1) · windsor (W2). **10,818,649 people = 76.1% of all
Ontarians** (76.5% against the 444-municipality denominator — say which you mean; the ~77,000 in
unorganized territory are Ontarians and all live in uncovered northern districts). 35 areas remain,
3,316,032 people, **out of scope since 2026-08-14; re-entry is a new owner decision.**

Three measurements that should govern any re-entry decision:
1. **Per-area core cost is ~135 tokens** (coverage bullet ~43 + prompt prose ~90). All 35 remaining
   areas would add ~4,700 tokens to a 240,953 core. **Area count is not the constraint.**
2. **The served prefix is per-family** (core + ONE slice), so it is set by the deepest single area,
   not by how many exist. Windsor sits 5.3K under the 400K line because Windsor is deep.
3. **The gate is the cost, and it scales with TOTAL coverage, not wave size** — W1 $49 for five areas
   ($9.80/area), W2 $59.46 for one ($59.46/area), because the control arms must cover everything
   already carried. **One area at a time is the most expensive possible schedule.** Recommendation
   written into the plan: waves of 7+, with the per-area dossier as a blocking deliverable (W1 wrote
   none, so E2's capacity model has timings for the six W0 areas only — unrecoverable).

**Design target (owner, 2026-08-11): every resident of Ontario.** Federal + provincial-ON apply to every user
and stay in core; local content is sliced per service area. **Multi-province is a future plan with NO design
work now** — don't spec it. Full analysis: **`notes/spec_ontario_expansion_prereqs.md`**.

## The verdict

**YES — Ontario-wide coverage works on this architecture, and per-turn cost does NOT rise with coverage**
(warm prefix ~261K tokens at 47 areas vs 249K–264K today). **But one rule must change first, and it is not the
one we were worried about.**

**The blocker (R1):** a local resource serving >1 *covered* area is currently **promoted into core**. Written
when 6 areas were covered and ~10 rows spanned them; it **inverts at scale**, because Ontario's region systems
are all far coarser than the SSM partition — 9 DSO regions (~5.2 SSMs each), 14 OH atHome branches (~3.4), 21
CTCs (~2.2), ~9 Passport agencies (~5.2) = **~53 infrastructure rows multi-SSM by construction**, plus regional
legal clinics and providers. Projected core: **278K–334K tokens against the ~300K trigger** that reopens
agentic retrieval — the sprint walking into the architecture decision sharding won.

**The fix:** render a cross-area resource into **each covered area's slice (duplicated)**, never promote to
core. Then **core is flat in geography** (~241K; only fed/prov depth grows it, as designed), deepest slice
28.0K → 31.8K (64% of the ~50K/area trigger). Recall is unchanged — a family sees every body serving *their*
area — and it deletes real waste (today a Thunder Bay family carries Toronto's DSO office). Touches
`shard_classify.classify_resource` (returns a SET), slice assembly, and **`check_shard_reconstruction.py`**,
where declared duplication must become expected without weakening "no row silently lost or misfiled".
Served-bytes change → full gate, own clean arm.

## Sizing (measured vs projected)

**Measured:** 47 SSMs = 37 CMSM + 10 DSSAB (`region_structure_audit` §6, MCCSS) — we have **6**. Core 235,650
tok; slices 13.4K–28.0K; 10 cross-area resources today; ~372 real tokens/resource row, ~810/local program row.
**Projected at 47 areas:** ~634 local programs, ~682 local resources; full-context artifact ~1.18M tokens.

**Two thresholds, opposite directions — never confuse them.** The **70% ratio warn** (core ÷ the whole rendered
Layer 1, 67.2% today) measures *sharding effectiveness* and adding areas pushes it **DOWN**. The one that binds
is the **absolute core, ~300K tokens** (235,650 today, ~27% headroom). **R3: both warns are ratios and go blind
at scale** — at 47 areas the 8% slice warn ≈ 94K, so a slice could breach its 50K trigger silently. Convert
both to absolute token budgets.

## Duplication is NOT a serving cost — the intuition is inverted

Duplication lands in the **stored** artifacts; a user reads `core + their own slice`. At 47 areas, per turn:
**current rule 306K core + 16K slice = 322K** vs **fix 241K + 20K = 260K** — the fix is **~61K tokens SMALLER
per turn (19% less, ~$0.064 → ~$0.052)**, because a Toronto family stops carrying every other region's DSO
office, CTC and home-care branch. **Duplication never increases what one user reads; it strictly reduces it.**
Latency follows the prefix, so it improves too. What grows is repo/artifact size and aggregate cold-write
bytes across 47 cache entries — neither on the serving path, and only exercised areas are ever written.

## Risk ranking (probability × impact, AFTER the fixes we know) — REVISED 2026-08-11

**1. R7 data labour** — certain, sets the schedule; the under-planned piece is the permanent ~8× freshness
obligation that *outlasts* the sprint. **2. R4 locale collisions** — unmeasured and **fails silently** (a
family's town name stops reaching their slice, nothing errors). **3. R1 cross-area flood** — fix is specified;
residual is **execution**: `check_shard_reconstruction.py` must admit *declared* duplication without weakening
"no row silently lost or misfiled". **4. R5 control arm** — **downgraded from #1**: now conditional AND fixable
(below). **5. R3 warns go blind** — hides R1/R2 but the fix is two constants; do it inside R1. **6. R2 slice
budget**, **7. R6 fed/prov growth** — watch items.
**Worry about the human constraint, the unmeasured silent failure, and executing R1's delicate check. The scary
token numbers all have answers.**

## R5 is conditional, and batching does NOT solve it

**The 1.18M projection assumed the remaining 41 areas are as big as our 6. They aren't** — we did the biggest
first, and the remainder includes the 10 northern DSSABs and many small counties. Our 6 average **21,231
tok/slice**. Total corpus at 47: remaining at **50% → 803K · 60% → 890K · 70% → 977K (all survive the 1M
window) · 80% → 1,064K · 100% → 1,239K (die)**. **It straddles, on a variable we control. Track corpus size per
wave.**

**Batching solves labour/cost/approvals, NOT R5** — 41 areas make the same corpus however they're gated.
**R5's fix: redefine the control arm as `core + the areas under test in this wave`.** Full-vs-sharded proves a
slice answers as well as a context holding everything the *scenarios* touch; the other 40 areas were never
needed. Stays under the window forever, and is a better control (no padding with regions no scenario names).
The strong all-areas claim was already proven once at 6 areas in the sharding gate.

**Batching arithmetic:** 1/wave → 41 waves, ~$410, 41 approvals · **5/wave → 9 waves, ~$90, 9 approvals** ·
**7/wave → 6 waves, ~$60, 6 approvals**. **5–7 is right**: ~85% less serial human loop, still small enough that
a regression is attributable (beyond ~7 there are too many candidate causes, and the variance floor already
makes attribution the hard part). Pair each wave with the redefined control arm.

## Fan-out works; four things don't compress

Parallel research is **proven here** — Simcoe used 4 agents for 16 municipalities without serial passes
(runbook v1.4). Discovery, the index-wide sweep, URL harvesting, first-pass classification all parallelize.
What doesn't: (1) **the gate loop is serial and human** — per wave: owner approval + paid run + attribution
read; waves of 5 ⇒ ~10 gates, ~$100, 10 decision points; (2) an **irreducible phone-call tail** (six-test #5
verifiable contact; the roadmap already carries "verify by phone" items); (3) **robot-blocked sources** needing
in-browser checks; (4) **scrutiny doesn't scale with output** — fan-out multiplies candidates faster than
verification, and the failure mode is silent quality drift across ~682 resources, not slowness. Use adversarial
verification per wave, not just more finders.

**The part that outlasts the sprint: a permanent ~8× freshness obligation** (quarterly + event triggers,
non-negotiable — stale data destroys the trust the local tier exists to earn). Don't plan the sprint without
the refresh capacity behind it; this is the strongest argument for landing counts-out-of-core *before* the
sprint, since it makes a field-level refresh slice-only and therefore cheap.

## The other prereqs, and the real constraint

- **Counts out of core — NOT a blocker, and before-vs-after costs the same** (corrected after owner pushback).
  It makes a row **add/remove** in an *already-covered* area slice-only; it does **NOT** make onboarding a new
  area slice-only (the area list must stay in core for "do you cover Ottawa?"), and a *field* edit is already
  slice-only today. So it saves little **during** a sprint whose dominant activity is new areas — the payback
  is **post-sprint** maintenance across 47 areas, and it arrives whenever the change lands. **The only genuine
  "before" argument is validation quality**: attributing "does the model get vaguer about local depth?" is much
  easier against 6 areas / 44 scenarios than 47 areas and a bigger suite. All three count sites or nothing
  narrows. ~$10–12, own clean arm. **§3 (cross-area rule) is the blocker; this one is not.**
- **R4 locale collisions — MEASURED AND CLOSED 2026-08-12 (E0b).** At 47 areas: 2,759 tokens, **26 ambiguous**,
  and **only 2 of the 406 live tokens break — both Hamilton's** (`hamilton`, `city of hamilton`), because
  Northumberland contains a Township of Hamilton (11K people vs the City's 569K). **W1–W3 break nothing**; the
  first break is W4. Of 23 new ambiguities only 7 are a place's own current name, and 6 of those are naming or
  curation choices, not facts about Ontario. **DECISION: keep drop-on-ambiguity as the default**, plus a
  `designation` column so `municipality_forms()` stops emitting forms a place does not have (2,759 → 1,787
  tokens, −6 collisions, no judgement calls) and a declared `AMBIGUOUS_TOKEN_RESOLUTIONS` map, one reasoned
  entry per token. **Ask-on-ambiguity was NOT built** — it would be a runtime conversational mechanism serving
  ~1 token. Both changes are store-only. Reproduce: `python3 scripts/measure_locale_collisions.py --by-wave`.
- **R5 the golden control arm — FIXED IN THE HARNESS 2026-08-12 (E0b).**
  `run_golden_tests.py --context-mode wave --wave-areas <slugs>` serves core + the areas under test as one
  cached block, so the control is bounded by the wave and survives to 47 areas. Every record stamps
  `wave_areas`; `diff_golden_arms.py` **hard-fails when the control did not hold an area the treatment
  attached** — a control thinner than the treatment inverts the gate.
- **R7 — the actual binding constraint is DATA LABOUR**, not architecture: 41 more areas of six-test contact
  verification, the long pole in every onboarding record since Hamilton. No architecture change relieves it.

**Sequencing:** cross-area rule (+ absolute budgets) → counts out of core → the two policy decisions → sprint,
re-measuring core and the deepest slice each wave. The first two both touch served bytes and **must not share
a gate arm**.

**How to apply.** `layer1-onboard-area` points here, so a request to add areas surfaces it. **One** area: run
the runbook normally — this governs the sprint. Related: [[landscape-onboarding-runbook-plan]],
[[retrieval-sharding-decision]], [[store-only-vs-served-gate]], [[golden-suite-variance-floor]],
[[gated-opus-run-approval]], [[region-structure-audit]], [[warmer-cost-discipline]].

## E0b's two structural findings (2026-08-12) — both land in E0c, before W1

1. **`shard_classify.service_area_of()` misfiles 193 municipalities across 26 of the 47 areas.** It infers the
   service area from `upper_tier`, which is right for all six covered areas and wrong province-wide: **153
   single-tier municipalities whose SSM is not themselves** (every municipality in the nine northern DSSABs, so
   the rule would make 153 one-municipality "areas" instead of 9 district slices) and **40 lower-tier
   municipalities whose upper tier is not the SSM** (Middlesex → City of London, Essex → Windsor, Elgin → St.
   Thomas, Perth → Stratford, Frontenac → Kingston, SD&G → Cornwall, Brant → Brantford, Haliburton → Kawartha
   Lakes, Prince Edward → Lennox & Addington, Haldimand → Norfolk). **W1 hits it via London.** Fix: an explicit
   service-area column the classifier reads, collapsing `SEPARATED_CITY_SERVICE_AREA` into data. Store-only;
   acceptance test is byte-identical artifacts on today's six.
2. **Ten areas are named for a city but serve a county** — a Strathroy family says "Middlesex", not "London".
   Every area's block in the manifest lists the area-name aliases to carry. Skipping them is a silent recall
   loss for exactly the rural families the local tier exists to reach.

**Also from E0b: the MCCSS page's municipality lists are stale in 13 of 47 entries** (Haileybury, New Liskeard,
Dymond, Michipicoten, Toronto's five pre-1998 boroughs) plus typos. **MCCSS is the ASSIGNMENT authority; MMAH's
`municipalities` dataset is the NAME authority. Never copy municipality names off the MCCSS page.**

**EXECUTION PLAN WRITTEN 2026-08-11: `notes/ontario_expansion_plan.md`** — E0 (duplication + absolute budgets + counts-out-of-core, two arms one deploy) → E0b (derived 47-area manifest + measured collision decision + wave tooling + control-arm redefinition) → E0c (blind Halton validation, ≥95% recovery = GO) → W1–W~7 (population-descending waves of 5–7, dry-pass convergence + adversarial critic + verified-absence grid + dossier per area; retro passes Toronto→Hamilton→Peel→York→Simcoe interleaved) → E2 (refresh method after wave 3, capacity model from measured dossier timings). Owner decisions locked in the plan header; ~$90–100 total gate spend, ~9 approvals.
**E0 ✅ DONE 2026-08-11** (shipped + live; core 230,908 tok, deepest slice 29,193; $14.12).
**E0b ✅ DONE 2026-08-12, $0** — **`notes/ontario_wave_manifest.md` is now the sprint's single source of
ordering**: 47 SSMs derived live, 6 covered (50.3% of Ontario's municipal population), **41 remaining
partitioned 5 / 6 / 7 / 7 / 7 / 7 / 2**, retro areas Toronto→Hamilton→Peel→York→Simcoe on W1–W5. Tooling
committed: coverage grid (28 cells, machine-readable) + `audit_coverage_symmetry.py` (**flags 11 cells across
the six built areas today — the retro passes' seed list**), evidence-dossier template, `notes/phone_ledger.md`,
`npm run gaps:areas` (Neon demand-by-area; found a Mount Forest / Wellington family in the live log). Runbook
**v1.7**: dry-pass stopping rule, adversarial critic as Phase B2, coverage grid as Phase C2.


## SESSION S1 ✅ DONE 2026-08-17 — the municipality spine (gate pending owner go-ahead)

**Scope changed first: 47 areas → 12** (owner, 2026-08-14) = the six covered + Ottawa, Durham,
Waterloo, London, Niagara, Windsor = **76.1% of Ontario**. Population per area falls off a cliff
after W1. The north is out, which also removes the unorganized-territory problem structurally.

**The spine: `data/geography_crosswalk.csv` 34 rows → 414 — every Ontario municipality — at ZERO
served cost** (core and all six slices byte-identical when it landed). 380 rows carry
`covered=false` and nothing but a name, designation, tier and upper tier. `covered` reads true only
where a local tier exists TODAY; onboarding flips it. `service_area` stays EMPTY on a spine row —
populating it would create phantom areas in `area_groups()`. Names are never typed:
`scripts/build_municipality_spine.py` reads the committed MMAH snapshot and `validate_data.py`
checks completeness in BOTH directions.

**The alias prune: 233 → 46.** Keep a name only if the place was its own incorporated municipality.
The rule turns on one distinction the research surfaced repeatedly: **a POLICE VILLAGE was not a
municipality** — which is what drops Malton, Unionville, Oak Ridges, Hawkestone and Thornton
despite their names. Per-name evidence: **`notes/former_municipality_prune.md`**. Measured cost is
not zero — five Malton-class names go (Bramalea, Keswick, Malton, Aldershot, **King City**, the
last flagged to the owner because bare "King" is 4 chars and excluded, so King City was that
municipality's only everyday name). **The relief valve is `RE_ADMITTED_NAMES` in `build_locale_matcher.py` — never the
crosswalk's `former_municipalities` column**, which means "was its own incorporated municipality";
writing a non-municipality there corrupts the rule and gets the name re-pruned by whoever applies
it next. **King City was re-admitted 2026-08-17**, the other four were not: the bar is not fame but
whether the rule's safety net exists — a dropped name almost always sits inside a municipality
whose current name families also write, and King City had none, because bare "King" is 4 chars and
excluded. Otherwise re-admission needs MEASURED demand: dropped names stay countable via
`scripts/fixtures/pruned_former_names.csv` + the DROPPED NAMES section of `npm run gaps:areas`
(which skips any name the valve has since put back, so it self-corrects).

**R4 is now fully closed, better than E0b left it.** `york` → **York Region** by declared
resolution (owner 2026-08-14) — 1,173,334 people getting their own region's name back — and
**served-beats-unserved** (a token claimed by one covered and one uncovered area goes to the
covered one) closes E0b's Hamilton collision before W4 could reach it. **MEASURED: 0 of 144 live
tokens are lost across the entire remaining arc** (`measure_locale_collisions.py` gained a 12-area
IN-SCOPE arm and now separates declared-resolved from actually-lost). Exclusion diff: covered
tokens 288 → 144, 146 removed, 2 added (`york`, `clearview`), 0 moved, ambiguous 3 → 0, **zero
newly-ambiguous tokens to disposition**.

**The ask shipped.** `web/lib/locale.ts` returns `{areas, signal}`: recognised-but-unserved,
ambiguous-between-named-places, or a probable speech-to-text mangling. The signal rides in the
MESSAGE STREAM (appended to the last user message), never the cached prefix — cascade invariant.
Fuzzy matching PROPOSES and only attaches at 0.92 with the runner-up 0.08 behind, **plus a
place-position guard the negative fixtures forced**: "the waiting list is the barrier" scores 0.86
against Barrie, a better near-miss than "Missisaga" at 0.82 — no threshold separates them, because
the difference is grammatical position, not spelling.

**W1 must know: AJAX IS FOUR CHARACTERS.** `MIN_BARE_ALIAS_CHARS` drops bare "ajax" even once
Durham is covered (126,666 people reachable only as "Town of Ajax"). Fix it with a declared
exemption at onboarding — **not** by changing the constant, which would re-admit bare
king/tiny/tay/essa as a side effect and needs its own gate.


## The S1 gate refuted a plan assumption — read this before dropping any place name again

**Decision 4 assumed a dropped name yields a clean "I don't know, which city?". It does not.**
Golden test 51 put a family in Bramalea with no slice attached; the model named **TransHelp**, a
Peel slice-only row it could not see, from its own training knowledge. It was RIGHT — which is the
problem, because nothing separates the times recall is right from the times it is not.

**The fix is at the GROUNDING layer, never the alias list.** The first instinct — re-admit the
well-known dropped names — has no stopping rule: "the model knows this name" is most of the 187,
and it is the judgement call decision 4 exists to eliminate. The failure is identical for names
that were never aliases ("the Beaches") and for all 380 uncovered municipalities. Prompt **v0.9.4**:
grounding rule 7's two enumerations now lead with `program` (a program was on neither list — the
model went through the hole, not around the rule), plus a **fifth pre-send scan** in the proven
scan-and-delete shape. ⚠ **Measured on ONE scenario** — treat as unsettled.
**⚠ SUPERSEDED BY W0 (2026-08-17): the "unsettled" flag was right.** W0 measured v0.9.4 leaking
4/10 on the same scenario; the owner reversed decision 4 and the names came back as DATA (see the
W0 section below). The grounding scans stay, but the durable fix was giving the model the data,
not prohibiting recall of what we hid.

**Relief-valve stopping rule = a query, not a judgement.** `check_reachability()` fails the matcher
build if a covered municipality is unreachable, or reachable only by a qualified form without a
declared reason. Today {King, Tiny, Tay, Essa}. **Trips on Ajax at W1.**

**Gate spend $14.66 vs a $10–13 estimate** — the overrun was discovery. The plan's ~$10/wave
assumes a wave finds nothing real.


## SESSION W0 Part 1 ✅ DONE + SHIPPED 2026-08-17 (Part 2 — five research retros — NOT started)

**Halton complete and live: 25 → 83 local rows; grid 9 unbacked cells → 1 honest phone-pending
(HARP). Two gates, 0 sustained regressions, ≈$19–20** (corrected 2026-08-18 from banked token
stamps; an earlier "$26" record transposed S1's gate total).

**LOCKED DECISION 4 IS REVERSED (owner, 2026-08-17).** W0 measured that prompt v0.9.4 never closed
the Bramalea leak (4/10 on its own scenario). The real bug: S1 pruned 187 names on a fact about
municipal incorporation, then told the model the place and hid the data. Fix is DATA: a new
`everyday_names` crosswalk column (180 names; 178/184 tokens resolve to exactly one area), fuzzy
attach decided by the GAP not an absolute score, risky bare names (Maple, Rugby, Scott…)
**cue-gated, not dropped** — `tokensInText` had no positional check while `PLACE_CUES` existed for
fuzzy since day one. `former_municipalities` keeps the incorporation rule; the columns stay
separate so the rule is not corrupted.

**Slice budget raised 45K/50K → 60K/80K + a new served-prefix (core+slice) budget 320K/350K** — a
completed area is ~3× an incomplete one (Halton 19,127 → 54,216 tok at LOWER per-row cost). A
REASONED raise, not measured-safe; Niagara (12 municipalities) is the real test. Constants in
`validate_data.py` (canonical) and `measure_context_tokens.py` (now also prints the served prefix).

**W1/W2 inherit:** budget verification as work (~25% of a curated backlog moved; two defunct
programmes caught incl. Project Lifesaver) · commit the POOL not the scorecard (`notes/e0d_pool/`,
runbook v1.12) · a quiet assertion looks like a passing one (splice deleted 7 scenarios; gate diff
read clean — harness guard SHIPPED in Part 2: every scenario must produce a machine verdict, runs
inside `regenerate_artifacts.sh`) · phrasing-vs-behaviour assertions ×4 → paired negative
probes (`scripts/test_grounding_assertion_negatives.py`, 16 probes) · the province-wide funder
register (`notes/provincial_funder_register.md`) — reuse, never re-sweep aggregators · the
re-admission gate bundled THREE changes as a declared one-time exception to one-change-per-arm
(ruling in the plan's W0 DONE record; not precedent) · the permanent grounding canary must be an
OUT-OF-PROVINCE real city (data can never fix it; an invented town has no training knowledge to
leak) — SHIPPED in Part 2 as scenario 61 (Vancouver) with paired negative probes.


## SESSION W0 Part 2 ⏸ HALF-DONE 2026-08-18 *(interim — superseded by the TERMINAL section at the end)*

**Toronto swept to convergence; 7 verified corrections SHIPPED + LIVE** (5 programs + 2 resources;
narrow gate $3.34, 15 matcher-computed scenarios, 0 regressions, core byte-identical) — led by
Fair Pass (monthly pass ends 2026-08-31, fare capping at 47 trips replaces it), COHB (allocation
cut ~80%, referral-only), TPH dental (adults 18–64 under CDCP — the City's own two pages
contradict each other). **Stopped by the monthly agent spend limit**, not a finding: the Toronto
ROW BUILD (166 SHIP candidates, 508 records lacking eligibility prose in `notes/w0p2_pool/`) and
the Hamilton · Peel · York · Simcoe sweeps were never started.

**Measured, inherit everywhere:** retro cost ~29% of a full area — **a FLOOR, not an estimate**
(four finders hit the search ceiling) · **the WebSearch 200 cap is per AGENT-TREE** — sub-agents
drain their parent finder's budget, inverting how E0c/E0d costed fan-out · a source's own
disability tag is not a scope filter (Toronto's picker: 41 programs, its disability filter
returns 6) · a correction can be a correction to the WORLD, not to us (3 of the flagged fixes
would have damaged already-correct rows) · **a row can be right and wrong on the day it's read** —
"ENDED Aug 31" told an August family the pass was gone; both versions graded PASS, only the hand
read caught it (future-dated edits must read true in both windows — runbook item 11).

**Frontier review 2026-08-19 (applied + committed `c20052f`):** the **≤2-critic-finds bar now
also requires the critic to name category axes with ZERO finder coverage** — Toronto converged
with four axes never swept (Indigenous-specific · francophone · EarlyON specialized ·
fee-for-service); such an axis is swept before an area counts done · **corrections-pass shipping
RATIFIED as a standing rule** (verified edits to existing rows, core byte-identical, narrow gate —
may ship ahead of a row build; row builds still ship area-complete) · the brief's "no canary rode
the gate" was REFUTED from the repo (canaries 54/56 attach hamilton/toronto by design and rode
both arms; no canary-per-gate rule needed) · the deferred **ODSP-ES core encoding** ("only for
First Nations sites"; Halton's row stands) is assigned to ride W1's full gate ·
`notes/w0p2_runbook_items.md` holds **11** findings awaiting ONE versioned runbook edit. **The
Part 2 paste block in the plan was updated and now pastes clean.**

## W0 Part 2 RESUMED 2026-08-19 *(interim — superseded by the TERMINAL section below)*

**Shipped to main (not deployed):** runbook **v1.13** (the 11 items, one edit) · the four areas'
inventories regenerated mechanically from `data/` · the **ODSP-ES core encoding applied**
(`1498e4e`) · **the TORONTO ROW BUILD (`291dae1`): 37 → 58 local rows** — 13 slice programs
(Guide Dog · Medical Transportation · OW Dental/Accerta · Extended Health · Funeral & Burial ·
Cooling Device · Homemakers · Every Child Belongs · Travel Training · TCCS · Habitat subsidy ·
HB Family Support Fund · accessible parking) + **SMILE Canada as a CORE/federal row** + 7
resources (Habitat, Broadview, The Access Point, Neighbours/Houselink, LOFT, Findhelp/211
Central, OH atHome Toronto) + 9 depth edits + **Toronto grid 1/28 → 28/28** + scenarios 62–63.
Toronto slice 24,692 → **39,384 tok** (49% of budget); core 233,376 (78%).

**Verification kept moving facts:** the governing TESS quote is a CLOSED DOOR not an extension;
Guide Dog + Medical Transportation are MANDATORY (appealable, 416-397-0292); the AC item was TWO
programmes (one in scope, one 65+/pregnancy out); Snoezelen closed since Aug 2025; A-Way + Fresh
Start REJECTED on scope with quotes (owner check flagged); camp_subsidy closed INSIDE carried
rows (Welcome Policy explicitly covers camps). Surrey Place RELAUNCHED its site — old deep links
404; DSO Toronto URL repointed; SmartStart-Hub-is-Surrey-Place now confirmed on a loaded page.

~~**Waiting on the owner:** the FULL gate · the spend-limit reset · the V2 cluster · the live
probe.~~ *(All resolved — see the terminal section below.)*

## W0 TERMINAL — ✅ COMPLETE ACROSS ALL SIX AREAS (2026-08-20), reviewed + ratified

**Three wire-verified deploys:** Toronto corrections (narrow gate $3.34) · Toronto row build
37→84 local rows + 2 core rows (w0p2b, ≈$14–16, 7 improvements) · **the four-area TIER-1 wave**
— 178 rows + 7 interactions + ~79 verified edits across Hamilton/Peel/York/Simcoe + the
**Healthy Smiles × CDCP core fix** (our row denied CDCP during HSO — wrong in the harmful
direction; now coordination, both sides quoted) — w0p2c PASSED, 0 sustained regressions,
5 improvements, ≈$15.1; Barrie probe cold-wrote cw=301,321 vs local 301,328. **W0 total
≈$52–54 across five gates** (the interim "~$23" counted only the first two).

**Convergence labels are HONEST AND NON-UNIFORM — "all six at the bar" is NOT the claim:**
Hamilton CONVERGED at the ≤2 bar · Peel accepted by coordinator ruling on BREAKER grounds
(3 finds declared residue; its dossier §15a records the ruling's stale-premise correction) ·
Simcoe accepted by ruling on the TREND (5→3→3) · York SWEPT, NOT CONVERGED (3 critics). The
2026-08-20 frontier review ratified all four closures; Simcoe's is the weakest and an optional
cheap re-critic rides the R1 shelf build. **Retro cost is a RANGE: 29–79% of a full area**
(cheap end = bounds, expensive end = critic loops); breaker (2,400 calls) never tripped.
**Verification movement measured FOUR times: 32–64% of a curated SHIP pile (not ~25%).**

**The STRUCTURAL trigger + fork A:** the full verified batch projected three slices over the
80K fail line → owner chose tier-1-inside-budgets + **~193 verified items shelved as TIER-2**
(`notes/w0p2_pool/*/tier2_shelf.md`; York's shelf has explicit BUDGET/EVIDENCE/UNVERIFIED
classes — its §C is NOT verified). Measured now: hamilton/peel/simcoe slices at 82–84% of fail;
prefixes ≤303K. **Symmetry audit ends at 2 DELIBERATE flags** (Halton HARP phone-pending ·
peel/oh_athome_branch open until the shelf ships); runbook **v1.14** (44 findings); suite =
**70 scenarios** (ids 1–71, #31 retired).

## DECIDED (owner 2026-08-20): RETRIEVAL BEFORE W1 — SESSION R1 IS NEXT

The tier-2 shelf is the forcing function. **SESSION R1** block in
`notes/ontario_expansion_plan.md` is paste-ready (hardened by the 2026-08-20 review: #52 watch
rides its diff, Barrie/Orillia flag decision carried, budget-retirement mechanics named).
Sequence now **R1 → W1 → W2 → E2; W1 unblocks when the full-vs-retrieval diff is green.**
Anchor: `notes/w0p2b_session_state.md`.

## R1 DONE 2026-08-20 — SHIPPED + LIVE + WIRE-VERIFIED. W1 IS UNBLOCKED.

**Retrieval was measured and NOT built** (see [[cost-to-serve-efficiency-plan]]): 27% of served
bytes and cost-NEGATIVE. What shipped instead: the declared **budget raise** (slice 90K/120K,
prefix 360K/400K) and the **whole ~193-item tier-2 shelf** — 218 rows + 1 interaction + 14 edits,
plus 5 sibling-analogue gap rows and two live-wrongness crosswalk corrections.
**Layer 1: 337 → 508 programs, 192 → 244 local resources.**

**Gate PASS**, 0 sustained regressions, ≈$36. Probe wire-verified to **7 tokens**
(cw=354,040 vs a local 354,047). Symmetry audit → **one** honest phone-pending (Halton HARP);
`peel/oh_athome_branch` CLOSED.

**Three things W1 must carry:**
1. **The budgets are 90K/120K and 360K/400K**, and they are now MEASURED safe at +16.7% context.
   Hamilton (113,668) and Simcoe (117,850) have ~2K headroom each — a further depth pass there
   needs a tier-3 shelf, not another raise.
2. **W1's gate CANNOT have a full arm.** Compact is 737,032 and reaches ~1.06M after five areas,
   past Sonnet's window. R1's full-vs-sharded result is the standing evidence W1 inherits —
   it was the last runnable one ([[retrieval-sharding-decision]], `retrieval_design.md` §11.5).
3. **Run `scripts/audit_sibling_analogues.py` per area.** It found 5 real gaps in the six covered
   areas that every prior sweep missed — and its own first version had a false-absence blind spot,
   now fixed, which is why it prints the nearest-named local rows under every flag.

---

## W1 STATE, 2026-08-28 (this supersedes the "retrieval before W1" line above)

**R1 ran and decided NOT to build retrieval.** It measured index+fetch at **$0.088/warm turn
against today's $0.061** — the second pass re-reads the cached prefix, and that read is larger
than everything the split removed — and **retired the 50K slice-size trigger**. The live trigger
is core past ~300K from fed/prov depth; core is ~233K. So W1 was never blocked on a retrieval
diff, and the budget question was resolved by de-duplication instead.

**Done:** 895 verdicts / 776 SHIP-class rows · grid 150/150 · scenarios 72-81 with paired probes
(52 probes all behaving) · URL de-duplication shipped, proven lossless across 2,630 rows, worth
43 tok/row and 6,285 tokens off core · every area inside the 120K slice budget (ottawa 128 rows,
durham 159, waterloo 161, niagara 161, london 167).

**Not done:** the rows are still in `notes/w1_pool/<area>/<area>_pool_v2.csv` and **not in
`data/`**. Also outstanding: the 21 (area × service-system) symmetry cells, Hamilton's missing
`cmsm` body row, and the ~469 deliberately-deferred rows.

**Measured, and load-bearing for planning:** verification costs **7,629 agent tokens/row**; two
gates cost **~$45-54**, not the brief's ~$10; ~380-469 verified rows stay deferred under the
ship-157-per-area option. See [[verification-is-editing]] and [[ingest-shape-blindness]].

## W1 status 2026-09-14 — merged, ceiling raised, gate next

769 authored rows merged into `data/` and validated; served artifacts regenerated. Four slices
sat past the 120K line and the owner chose to **raise the ceiling (120K warn / 145K fail) and ship
every verified row** rather than apply the 52-row spine-first hold-back (`w1_trim_proposal.py`,
kept as the measured fallback if the gate degrades). Rationale and the pattern it establishes:
`notes/w1_runbook_items.md` §137 and the block above `SIZE_FAIL_SLICE_TOKENS` in
`scripts/validate_data.py`. **The binding number is now prefix headroom** (niagara ~18K under
400K), not slice size; that is what reopens retrieval, per [[retrieval-cache-interaction]].

## W1 SHIPPED + LIVE 2026-09-14 — the record in one place

Deploy `1c79140` (gated build `045a637`; the cap-lift rode ungated by owner decision). Gate cost
$49.29 at sticker across 9 arm files. What the read found: **5 of 7 gate-B regressions were
assertions firing on correct answers** (71's must_not matched the denial for the second time
since R1; acronym dots ending a regex window; a markdown link splitting a name from its
acronym) — the [[assertion-phrasing-vs-behaviour]] rate holds. **Gate A's 834K control missed
the guide-dog proactivity canary that the sharded arm caught** — bigger context did not mean
more proactivity; keep this in mind when reading the next run on the un-truncated bytes.
**Scenario 72 failed in both arms because its correction lived only in store-only `notes`** —
a correction that is not in a served field does not exist (method item 139 rule 4).

**Wire (real tokenizer) vs validator estimate:** london slice 142,036 real vs 154,447
estimated; the estimate runs ~3.5% high on W1 content. Real London prefix 382,554 — 17.5K of
headroom, not the 3.3K the estimate implied. Recalibrate `validate_data`'s token estimate before
the next budget decision.
