# Retrieval design + model-swap sequencing — go-forward plan

> **⚠️ CORRECTIONS 2026-08-10 (post-swap) — read before building to any number in this doc.**
> 1. **Token counts here are in chars/4 units and understate reality by ~54%.** Measured served prefix is
>    **358K real tokens**, not the "232K" used below; so core ≈ 236K real and per-area ≈ 254K real, not 165K.
>    The 0.71× *ratio* holds — the absolute targets do not. (See memory `golden-run-cost-forecasting`.)
>    This also matters for the §Null all-Ontario row: recompute it against the 1M window in *real* tokens.
> 2. **Every dollar figure below is at Opus 4.8 rates ($5/$25).** Live model is `claude-sonnet-5` at
>    $2/$10 (intro, → $3/$15 after 2026-08-31), so costs here are ~2.5× too high and the relative
>    attractiveness of the options changes.
> 3. **The thinking-off decision was validated on FULL context only.** Proactivity survives without
>    thinking because the reasoning is pre-structured in Layer 1 — but sharding removes ~30% of that from
>    any given request. Session 3's two-arm gate MUST run both arms at `thinking: disabled` (the shipped
>    config) and must not assume the full-context result carries over. If it degrades under sharding,
>    `effort: low` with thinking on is the next rung, not `effort: high`.
>
> Post-swap economics for reference: warm turn **$0.083**, cold write **$0.91** (was $0.205 / $2.24 on
> Opus). Sharding's remaining value is mostly **cold-write amortization** — the core becomes one entry
> shared by all users — not per-token savings.

**Date:** 2026-08-07 · **Status:** BUILT — renderer + classification (Session 2), seam + locale matcher +
two-arm harness (Session 3, 2026-08-10). §4.2's `assembleSystemPrompt` takes `areas: string[]` (the §9
amendment-1 shape) and lives in `web/lib/context.ts`; §4.3's matcher is `scripts/build_locale_matcher.py`
(build-time table) + `web/lib/locale.ts` (runtime) + `scripts/locale_match.py` (harness mirror, held in
lockstep by `scripts/check_locale_parity.py`). Ship status is recorded in memory
`retrieval-sharding-decision`, not here.
**Supersedes:** the "deterministic structured filter + join traversal" sketch floated in the efficiency thread — evaluated below as alternative (A) and rejected as the primary shape.

---

## 1. Decision summary

1. **Retrieval shape: locale-sharded context ("core + area slice"), assembled deterministically — not per-query retrieval.**
   The served prefix splits into a **stable core** (~153K tokens: behavior + all federal/provincial programs + all reasoning tables) that is byte-identical for every user, and a **per-area slice** (~10–15K tokens: that area's local programs, resources, joins, interactions, geography rows). Two cache breakpoints: end-of-core, end-of-slice. The only "retrieval decision" is *which area slice to attach*, keyed on the user's locale — a fact that is user-stated, app-detectable with existing data, and the **only axis that cleanly partitions Layer 1** (verified: no interaction edge and no program spans two service areas; the one universal AODA rule that references every area's transit program classifies as province-wide → core).
   Everything else — age, diagnosis, income, life-stage — is **not filtered**. The model keeps reasoning over the complete eligibility-gate set and the complete join graph, exactly as today. This answers the owner's (correct) skepticism about deterministic per-query filtering: we don't bet recall on extracting a situation; we shard on geography only, where recall loss is structurally impossible.

2. **Sequencing: Sonnet-5 swap first, then sharding.** Rationale in §7 — the short version: the swap is small and de-risked, it makes every subsequent sharding validation run cheaper (intro pricing through 8/31), and it means one golden re-baseline instead of two. An honest recalibration is included: at sticker pricing the swap's *warm serving* saving is only ~8% (tokenizer inflation cancels most of the price gap) — the swap is justified by dev-loop cost, output price, and latency, not headline serving cost. **Sharding is the durable cost lever.**

---

## 2. The cost model (measured, priced)

Basis: sections measured from the live `alpha_context_compact.txt` (929,981 chars ≈ 232K tokens, chars/4, consistent with the ~232K Opus measurement). Sonnet-5 tokenizer ≈ 1.54× (357K measured during the eval). Prices per MTok: Opus 4.8 $5 in / $25 out; Sonnet 5 sticker $3/$15 (intro $2/$10 through **2026-08-31**). Cache: read 0.1×, write 1.25× (5-min TTL). Cost is ~96% input.

### 2.1 What the 232K prefix is made of

| Section | ~tokens | Core or slice? |
|---|---:|---|
| System prompt + decline templates + schema overview | 30.7K | Core (behavior) |
| Programs — federal/provincial (70 rows) | 46.2K | Core |
| Programs — local (81 rows, 6 areas) | 42.5K | **Slice** (~5–8K/area) |
| Requirements + evidence types | 23.0K | Core (shared vocabulary) |
| Joins (served subset) — fed/prov | 14.6K | Core |
| Joins — local programs | 5.0K | **Slice** (~0.8K/area) |
| Interactions — fed/prov + universal rules | 23.8K | Core |
| Interactions — single-area local | 6.1K | **Slice** (~1K/area) |
| Fund spend catalog + diagnoses | 12.2K | Core (provincial funds) |
| Geography crosswalk | 5.0K | **Slice** (~0.8K/area) |
| Local resources — 3 provincial orgs | 1.8K | Core |
| Local resources — 87 local rows | 21.0K | **Slice** (~3.5K/area) |
| Coverage index (new, derived) | ~1K | Core |

**Core ≈ 153K. Slice ≈ 10–15K (avg ~13K). Per-area served prefix ≈ 165K** (0.71× today's 232K).

### 2.2 Per-turn input cost (warm cache)

| Scenario | Prefix (Opus tok) | Opus 4.8 | Sonnet 5 sticker |
|---|---|---|---|
| **(F) Null — today, 6 areas** | 232K | $0.116 | $0.107 |
| **Sharded — today** | ~165K | $0.083 | $0.076 |
| **(F) Null — all-Ontario (~47 service areas)** | ~765K (153K + 47×13K) | $0.38 | **impossible** — ~1.18M Sonnet tokens exceeds the 1M window |
| **Sharded — all-Ontario** | ~165K **(flat)** | $0.083 | $0.076 |
| (A/B) Per-query retrieval — today | ~140K cached + ~20K uncached tail | **$0.17** | — |
| (D) Agentic tool retrieval — today | 2 model passes + tail | ~$0.19 + doubled latency | — |

Cold writes: full prefix today 232K × 1.25 × $5 = **$1.45**; sharded core $0.96 (one shared entry, warms from *all* traffic) + slice $0.08. Mid-conversation slice attach: ~13K write ≈ **$0.08** plus re-reading a small early history — trivial.

### 2.3 The three load-bearing facts

1. **Naïve per-query retrieval costs MORE than doing nothing.** A per-query-varying prefix breaks the 0.1× cache read; a ~20K uncached tail alone ($0.10) exceeds the entire warm full-context read ($0.116 → $0.17 combined). This kills fine-grained retrieval (deterministic *or* vector) at current scale on cost before recall risk is even considered. (Memory: `retrieval-cache-interaction` — confirmed with real numbers.)
2. **The null option dies on growth, not on today's bill.** At beta volume, absolute spend is small and cold-write-dominated either way. The structural problems are (a) the prefix grows ~13K/area onboarded — all-Ontario ≈ 765K Opus / ~1.18M Sonnet tokens, which **exceeds Sonnet's context window outright** and puts warm cost at $0.38+/turn; (b) every onboarded area re-prices every user's every turn. Sharding makes serving cost **flat in coverage** — onboarding Ottawa costs Ottawa users a slice, and costs Hamilton users nothing.
3. **Sonnet's serving-cost win is smaller than the golden-run ratio suggested.** Warm input at sticker: 357K × $0.30/M = $0.107 vs Opus $0.116 → **0.92×**. The 1.54× tokenizer inflation cancels most of the 0.6× price ratio. The measured ~0.5× golden-run ratio came from intro pricing + output-heavy run shape. Swap benefits that survive: output at 0.4×/token, cheaper golden/dev runs (~0.75× at sticker, ~0.5× at intro), latency, and quality-per-dollar. This recalibration feeds the sequencing call (§7) — it does **not** overturn it.

---

## 3. Alternatives evaluated (A–F)

| Option | Verdict | Why |
|---|---|---|
| **(A) Deterministic per-query structured filter + join traversal** | ❌ as primary | Cache math kills it (§2.3.1): the per-query tail bills at ~1× and beats nothing at current scale. Recall depends on reliably extracting the situation (its own failure mode + possibly its own LLM call). Brittle to schema drift. Its *sound instinct* — exploit the structured data, traverse explicit edges — survives in the sharding design, applied at the one grain (geography) where it's lossless and cache-aligned. |
| **(B) Vector/semantic RAG** | ❌ | Fails the acceptance bar by design: the CCC case ("surface a program the user did not mention, that is explicitly *not* a dependency") is precisely what query-similarity misses. Plus the same cache-break economics as (A), plus new infra (embedding store, refresh pipeline) that must track quarterly Layer-1 freshness. Nothing here needs fuzzy matching over 151 well-schematized rows. |
| **(C) Hybrid A+B** | ❌ | Inherits both cost structures to fix a residual we don't have — "fuzzy" queries (slang program names, misspellings) are handled fine by the model reading the full core. |
| **(D) LLM-driven / agentic retrieval** | ❌ now; the designated *next* shape | The model tool-calling for rows keeps the core cached (tool results land after the prefix) but adds a second model pass per turn (~2× core read ≈ $0.19 + doubled latency) and makes recall probabilistic — the proactivity burden moves to "did the model request the CCC row from a menu," which is a regression from having it in context. Revisit trigger: when the *core itself* outgrows comfort (~300K) — i.e., when fed/prov depth, not geography, becomes the growth axis — an index+fetch loop over program detail is the natural refinement, validated by the same golden-diff harness. |
| **(E) Compression / tiering** | ◐ absorbed | Sharding *is* coarse tiering: full rows in-area, one-liner coverage index out-of-area. Further prose compression (~10-20% conceivable) is a diminishing-returns pass; the truncation-tails issue was already fixed the other direction (served-context-truncation) and won't be re-squeezed. Not a standalone lever. |
| **(F) Null** | ❌ as endstate; it's the baseline | Correct that caching already delivers ~90% and that retrieval had to beat it on the margin — per-query retrieval doesn't; sharding does (0.71× today, ~0.22× at all-Ontario, and it's the only option that keeps Sonnet feasible at full coverage). |

---

## 4. The design

### 4.1 Artifacts and assembly

`build_alpha_context.py` gains a sharded mode emitting, from the same CSVs and renderer:

- `alpha_context_core.txt` — behavior (system prompt, decline templates, schema overview reworked to describe the core+slice structure), fed/prov programs, requirements, evidence, fed/prov joins, fed/prov + universal interactions, fund-spend catalog, diagnoses, provincial resources, and the **coverage index** (derived from `geography_crosswalk`: every covered area with its municipalities + one line on what the local tier covers — so the model can answer "do you cover Ottawa?" and knows local data exists for other areas without carrying it).
- `alpha_context_slice_<area>.txt` — one per service area: local programs, local resources, that area's crosswalk rows (incl. former-municipality aliases), local joins and single-area interactions, and the area's routing prose (the two-tier split narrative currently embedded in the schema summary moves here, per-area).
- `alpha_context_compact.txt` stays, as the reference baseline and the golden full-context arm.

**Classification rules (mechanical, enforced by `validate_data.py`):** a program is slice-bound iff `jurisdiction=local_on`; its area = the service area (CMSM) of its `serves_municipalities` — **Barrie/Orillia group into the County of Simcoe slice** (separated cities; the County is their service manager, matching how the data already routes them). An interaction is slice-bound iff every local program it references is in one area; local refs in >1 area ⇒ universal rule ⇒ core (today: exactly 1 row, the AODA support-person rule). A local resource is slice-bound unless `jurisdiction=provincial_on`. Joins follow their program. The validator fails the build on any row it can't classify — this is the schema-drift guard that alternative (A) lacked.

### 4.2 The seam

`assembleSystemPrompt()` in `web/lib/context.ts` becomes `assembleSystemPrompt(area: string | null)` returning an ordered block list the chat route maps to cache-controlled system blocks:

```
[ {core,  cache_control: ephemeral}          // breakpoint 1 — shared by ALL users
, {slice, cache_control: ephemeral} if area  // breakpoint 2 — shared per area
]
```

Callers otherwise unchanged. Conversation history follows the prefix as today. (2 of the 4 permitted breakpoints used; history breakpoints unaffected.)

### 4.3 Locale routing (how `area` is chosen)

Deterministic, zero-LLM, zero-infra: a matcher over **both user and assistant turns** against names already in `geography_crosswalk` — municipality names, `former_municipalities` aliases, and area names ("Peel", "York Region", "County of Simcoe"). Attach on **unambiguous match only**; ambiguous bare tokens (e.g. "York" = Region of York *and* a former Toronto municipality) never auto-attach — the model already clarifies and *bridges* the locale in its reply ("Mississauga — part of the Region of Peel"), and that bridging sentence is itself an unambiguous match the detector picks up on the next turn. Once attached, the slice is sticky for the conversation; a genuine locale switch (rare — "actually we're moving to Halton") re-runs the same logic and swaps the slice (§2.2: ~$0.08).

Degradation is graceful and matches existing behavior: **no locale ⇒ core-only prefix** — every federal/provincial answer is complete (that's where all the flagship multi-hop lives), and local questions get the existing out-of-coverage handling (name the resource *type* + the provincial front door), upgraded automatically the moment locale lands. The live prompt already asks locale early (question-design), so core-only is a brief state in practice.

### 4.4 Why proactive multi-hop recall is guaranteed, not hoped for

- Every federal/provincial program, every reasoning table, and every fed/prov interaction is **always in context** — CCC-as-DTC-independent (#3), the age-18 density (#7), the DTC cascade, credential multi-hops: all core, untouched by sharding.
- Local proactivity (ODSP auto-qualifies Fare Assist; ATS gates Taxi Scrip) lives entirely inside one slice + core, and the slice ships **whole** — every local program for the user's area, not a query-matched subset.
- Verified against the data (2026-08-07): **zero** cross-area interaction edges (the 1 multi-area row is a universal rule → core), **zero** multi-area local programs. There is no fact a correctly-sliced context omits that any query from that user could need. Recall loss is a *classification bug* class (a row mis-filed core vs slice), not a *retrieval miss* class — which is why the validator enforces classification and the golden diff (§5) checks the end-to-end result.

---

## 5. The recall guard (ship gate)

Sharding changes served bytes ⇒ **golden-gated** (store-only-vs-served rule), with a two-arm diff:

1. **Arm A:** full compact context (today's baseline). **Arm B:** core + the scenario's correct slice (each golden scenario already fixes a family locale). **Same model, same scenarios, same assertions.** Diff machine pass/fail *and* the surfaced-program sets per scenario; proactivity canaries #3/#7/#28 are the sentinels. Ship bar: **zero content regressions Arm B vs Arm A** — same standard as every golden gate.
2. **New scenarios** for the seam itself: (i) locale unknown → asks + fed/prov answer complete on core-only; (ii) locale stated turn 2 → slice attaches mid-conversation, local answer correct; (iii) uncovered area (Ottawa) → honest coverage answer from the index + provincial handoff; (iv) former-municipality alias (Bramalea, Stayner); (v) ambiguous "York" → clarifies, no wrong-slice attach.
3. Harness: `run_golden_tests.py --context-mode=full|sharded` selecting the assembly path; the sharded mode replicates the production matcher to pick the slice. Cost note for the build session: a two-arm full run ≈ 2× a golden run (~$12 on Sonnet at sticker, less at intro; ~$24 on Opus) — affected-subset first, full two-arm as the final gate, per the gated-run rule.

---

## 6. Build & maintenance scope

**Build (~2 focused sessions after the swap):**
1. *Renderer + validation* — sharded emit, coverage index, classification rules in `validate_data.py`, artifacts-in-sync extended to core+slices, slice-size report. Store-only until wired (compact byte-identical ⇒ no gate).
2. *Seam + gate* — `assembleSystemPrompt(area)`, locale matcher, chat-route cache blocks, harness `--context-mode`, new scenarios, two-arm diff, ship. (Stop points: the paid diff run; the production push.)

**Maintenance:** onboarding runbook unchanged — a new area lands as CSV rows and a slice file falls out of the renderer; core untouched ⇒ no re-pricing of existing users' cache. `check_coverage_sync.py` now checks the coverage index (derived, so drift-proof by construction). The classification validator is the only new standing rule. `web/lib/context.ts`'s stale pointer to `retrieval_design.md` gets updated to this file during the build.

---

## 7. Sequencing: **Sonnet swap first, then sharding**

1. **The swap is small and de-risked; sharding is the bigger build.** The eval already cleared capability (0 reasoning regressions; canaries pass); what remains is a Sonnet-targeted answer-design pass (conciseness, inline links, income phrasing, tic scan) + one re-baseline. One session.
2. **Run-count arithmetic favors swap-first.** Swap-first: one Sonnet re-baseline, then the two-arm sharding diff entirely on Sonnet. Retrieval-first: Opus-priced two-arm diffs during sharding development, *then* the swap's re-baseline anyway — strictly more paid runs at higher prices. Intro pricing (through 8/31) discounts exactly the runs the next two sessions will do.
3. **Attribution is safe in either order** — the standing rule (the sharding diff holds the model constant, canaries as sentinels) fully neutralizes the confound. Not a differentiator, so it can't outweigh 1–2.
4. **The "hold max capability while debugging retrieval" argument is weaker than it looks.** The grounding rule means neither model's parametric knowledge rescues a recall miss — capability was never the retrieval safety net; the diff harness is. And Sonnet passed the bar on the identical full context, so it is a *proven* constant to hold.
5. **Honest framing for the owner:** at sticker pricing the swap trims warm serving input ~8% (§2.3.3) — its real value is cheaper iteration, cheaper output, and latency. The cost-to-serve headline belongs to sharding: **0.71× today, ~0.22× at all-Ontario vs a null that Sonnet literally cannot serve** (context ceiling). If the answer-design pass drags, cap it and move on — sharding must not queue behind style-tuning.

**Plan of record:** (1) Sonnet answer-design pass + golden re-baseline + production swap (stop points: paid run, push). (2) Sharding build sessions 1–2 (§6). (3) Then the deferred instrumentation track (anon-ID + cost telemetry) measures the results in production.

---

## 8. Explicitly not doing, and what would reopen it

| Not doing | Reopen when |
|---|---|
| Per-query retrieval (deterministic or vector) | Slice sizes outgrow ~50K/area, or per-query context assembly stops being cache-shareable for another reason |
| Agentic index+fetch retrieval (D) | The **core** outgrows ~300K (fed/prov depth growth, not geography) — then the same golden-diff harness validates it |
| Embedding infra | A real fuzzy-matching failure mode shows up in usage logs that the in-context model doesn't already absorb |
| Prose compression pass (E) | Cheap add-on to any future renderer session; never a blocker |

---

## 9. Layer 2 compatibility (stress-tested 2026-08-07)

Question examined: does the earned-profile future (accounts; "7yo autistic son" stored structurally and always in context) change this decision? **No — it slots in as the third tier of the same cascade, and it strengthens the design. But it imposes one invariant and three amendments.**

**The invariant (write it on the wall): the profile lives *after* the shared prefix, never inside it.** The architecture is a cascade of decreasing sharing — core (everyone) → slice (per area) → **profile (per user, ~0.5–2K distilled facts)** → conversation. Breakpoint matching is hierarchical, so a per-user block after the slice leaves the shared core/slice cache entries intact (optionally give the profile its own breakpoint — a per-user entry for turns 2+; we'd use 3 of 4). The failure mode is anyone interpolating a profile fact into the system prompt or slice: one per-user byte ahead of the breakpoints ⇒ per-user 165K cache entries ⇒ the exact economics that killed per-query retrieval. This is an architectural rule from now, not a Layer-2-era decision.

**Layer 2 strengthens sharding:** locale becomes a stored profile fact. The string matcher (§4.3) — the most heuristic part of this design — demotes to a first-session/anonymous fallback; slice selection for returning users is a profile read, deterministic and sticky.

**The tempting wrong turn, pre-rejected:** a structured profile makes per-user context filtering (option A reborn: "send only programs relevant to this family") look viable, since the situation-extraction problem is gone. Still wrong, twice over: (1) the caseworker value prop is surfacing what the family *didn't* ask (age-18 ahead of that 7-year-old, the unopened RDSP, the unmentioned CCC) — filtering to predicted relevance is the recall trap in its purest form; the model must see every gate and edge and reason over the profile against all of it; (2) a per-user-filtered prefix means per-user cache entries, and sporadic users pay cold-write prices (~$0.50+/session on an 80K prefix) vs the shared warm read ($0.083/turn). Sharing beats personalizing the prefix as long as the shared thing fits in context — which the sharded core+slice always does.

**Amendments adopted into the build spec:**
1. **Slice-set, not single slice.** Multi-area families are real (care receiver and caregiver in different areas; separated parents; "would we get more in Halton?"). Seam becomes `assembleSystemPrompt(areas: string[])`, slices concatenated in canonical order (~13K each, cacheable). Build it this way from day one.
2. **Tool-schema stability.** Profile writes will be tool calls; tools render *before* system in the cache order, so tool-set changes invalidate every cache entry org-wide. One-time re-price at Layer 2 launch is fine; design the tool schema stable-first, like the prefix.
3. **Model constraint noted for the swap:** Sonnet 5 does not support mid-conversation `system`-role messages (Opus 4.8 does). Profile injection = prefix block or user-turn content, never a mid-stream system message. The cascade already complies; future "push a profile update into a live conversation" features must too.
4. **Profile scope discipline:** the profile is distilled structured facts (~1K). Uploaded documents (the PDF form-help wedge) are conversation-tail content, never merged into the standing profile block — otherwise the per-user tail stops being negligible.

**Unchanged:** nothing in Layer 2 breaks sharding; the revisit trigger remains core growth past ~300K (§8), and the profile cascade carries over unchanged to the agentic-retrieval refinement if that day comes.

---

## 10. Shipped — what was measured (2026-08-11)

Live on askantonio.ca. Everything below is **measured**, in real tokens off the wire or out of Neon, not
derived from the chars/4 estimates in §2.

### 10.1 The cascade, from the production Neon rows

| turn | `areas` | `cache_read` | `cache_write` | reading |
|---|---|---:|---:|---|
| #0 | core-only | 0 | 235,650 | cold — wrote the shared core |
| #1 | peel | 235,650 | 13,431 | locale landed; core read, **only the slice written** |
| #2 | peel | 249,081 | 0 | warm; both entries read (`235,650 + 13,431` exactly) |

Turn 0 was the deliberately awkward case Session 1 never tested: a **cold prefix under a long four-part
question**. It completed and wrote its row — the absence of a row is the signature of a turn killed by the
60s ceiling. **Coldness was read from turn 0's own row (`cw>0, cr=0`), never from deploy freshness**: cache
entries key on prefix bytes + model + API key and are shared across deployments (measured 2026-08-10: a
preview deploy warmed the entry production read 14 minutes later).

### 10.2 Sizes and cost, in real tokens

Full prefix **358,101**; core **235,650** (65.8%); slices **13,431 peel · 15,968 halton · 23,948 toronto ·
24,879 simcoe · 28,036 hamilton** (york not exercised). Warm per-area prefix **249K–264K = 0.70–0.74×** the
old 358K — the §2.1 ratio holds; the absolute numbers there do not. A core rewrite is now ~$0.59 cold
(235,650 × 1.25 × $2/M) against ~$0.90 for the old full prefix.

**Latency, and what it is not.** Two-arm golden: sharded median 14.8s, p90 18.3s, max 22.4s; full 14.3 /
20.7 / 26.3. No call near the 60s ceiling in either arm. This is TOTAL GENERATION on non-streaming calls —
it answers "does this breach the ceiling", **not** "what does a user feel". Sharding is justified on cost,
generation headroom and cold-write amortization. Never sell or evaluate it on TTFT.

### 10.3 Recall and proactivity: measured, no longer assumed

Every scenario whose slice was attached passes its local must-includes in the sharded arm. §4.4 argued
proactivity was safe by construction; the canary hand-read converts that to measured — #3 gained 2 program
mentions with the CCC-as-DTC-independent beat and the RDSP two-income-tests catch both intact, #7 flat, #28
gained 3.

### 10.4 The finding that outlived the gate: the suite's variance floor

The raw two-arm diff showed 7 machine regressions and 29 scenarios dropping a program mention. Re-sampling
**Arm A against itself**, same context, four days apart, over the 8 scenarios all runs covered:

    A(banked) vs A(today)    12 mentions lost, 18 gained, 6/8 scenarios dropped something
    A(banked) vs B(sharded)  11 mentions lost, 16 gained, 5/8 scenarios dropped something

**A churns more against itself than against B.** The A re-sample also "regressed" 3 of those 8 scenarios — a
higher rate than B managed across all 49. Any mention-drop threshold strict enough to catch a real loss also
fails a run against its own re-run, so the mention diff is a diagnostic to read, never a gate.
`diff_golden_arms.py` now takes `--resample` / `--b-resample` and reports which regressions survive
attribution. Detail in memory `golden-suite-variance-floor` — this governs how EVERY future gate is read,
not just this one.

**One residual is real:** test 29's tactful income ask fails in the sharded arm 3 of 5 samples and in the
full arm 0 of 5 ("Tell me your family income…" vs "If you can tell me roughly your household income…"). One
beat, one scenario, no identified mechanism — the behaviour blocks are byte-identical in core and compact and
the scenario runs core-only in both arms. Shipped with it logged to F8; see the roadmap.

### 10.5 Does the golden gate narrow for a slice-only change? **No — and the premise was wrong**

Session 3A was waiting on this. The hoped-for answer was "onboarding a new area no longer touches core, so
existing users' cached prefix and answers are untouched, so an onboarding's gate shrinks to that area's
scenarios." **Checked against the built artifact, and it does not hold.** Four enumerations that an
onboarding changes all render into CORE, and none into any slice:

  - `alpha_context_core.txt:98` — the §Scope program counts;
  - `:100` — the "six onboarded local areas" list in the behaviour block;
  - `:1077` — the `geography_crosswalk (34 rows — …)` municipality list;
  - `:1151-1156` — the COVERAGE INDEX itself, one line per area with its municipal counts.

So onboarding Ottawa rewrites the shared core, invalidates every user's cached prefix (one ~$0.59 cold
rewrite, down from ~$0.90), and changes served bytes for every family in every area. It stays golden-gated.

What sharding *did* change is narrower and still worth having: an onboarding can no longer alter another
area's **local** data — `check_shard_reconstruction.py` proves the slices are disjoint and that every row sits
where its own fields put it. So the residual risk to an existing area is confined to those four enumerations,
which is a real argument for gating an onboarding on a **representative subset plus the new area's scenarios**
rather than the full suite. That is a judgement about risk, not a structural guarantee, and it should be
recorded as a judgement.

### 10.6 But a REFRESH does narrow, structurally — measured on the build, not argued

Onboarding is not the only Layer-1 workflow, and the other one gets a genuinely different answer. Two
experiments against the real build (edit, `regenerate_artifacts.sh`, diff, revert):

| change | core | slices | gate consequence |
|---|---|---|---|
| **field edit** on an existing local row (bump `last_verified_date` on `prog_hsr_fare_assist`) | **byte-identical** | `slice_hamilton.txt` only | slice-only. Every other area's users keep their cached prefix and cannot see a changed byte. |
| **add/remove** a local row (one Hamilton program) | changes, in exactly **2 lines** | `slice_hamilton.txt` | core rewrite for everyone |

The two core lines a row add touches are `programs (151 rows)` in the schema summary and
`- Hamilton (single-tier): 17 municipal programs…` in the COVERAGE INDEX — both derived counts.

**So the rule is row-count, not workflow.** A `layer1-refresh` pass that only re-verifies and corrects FIELDS
on existing local rows changes one slice and nothing else: its gate can narrow to that area's scenarios on a
structural guarantee, not a judgement call. The moment it adds or retires a row — or touches a fed/prov row,
which is core by definition — it is back to a core rewrite and a full gate. That distinction is worth putting
in the refresh skill, because "re-verify Hamilton" and "re-verify Hamilton and drop the two dead programs" now
have genuinely different costs.

If the *onboarding* gate is ever to narrow structurally too, the move is to get those derived counts out of
the shared block — the area list itself cannot leave, because the model needs the COVERAGE INDEX in core to
answer "do you cover Ottawa?" at all, but the per-area counts inside it are decoration and could go.

### 10.7 The Ontario-expansion architecture change (session E0, 2026-08-11) — shipped as two arms

§10.5 ended by naming the one move that would narrow the onboarding gate: "get those derived counts out of the
shared block." §10.6 established the rule is row-count, not workflow. E0 shipped both that move and the change
that turned out to matter more — and the second one was not on §10's radar at all, because at 6 areas it costs
almost nothing and at 47 it reopens the architecture.

**Arm A — a cross-area local resource duplicates into slices instead of promoting to core.**
The old `classify_resource` promoted a `local_on` resource spanning >1 covered area into core, documented as
"recall-safe: everyone sees them". At 6 areas that was 10 rows. Ontario's regional infrastructure — 9 DSO
regions, 14 Ontario Health atHome branches, 21 CTCs, ~9 Passport agencies, ~72 legal clinics — spans several
service areas *by construction*, so at 47 areas the rule migrates the province's entire regional tier into the
block every user reads: projected **278K–334K** against the ~300K trigger in §8. The fix renders such a row
into **each** area's slice. Core then does not grow with geography at all; only fed/prov depth grows it, which
is what the 300K trigger was written for. Full reasoning: `notes/spec_ontario_expansion_prereqs.md` §3.

Duplication never increases what one user reads — it strictly reduces it. Before, a Toronto family carried
every region's DSO office, CTC and home-care branch; now they carry only the ones serving Toronto.

**Arm B — the three derived-count sites left core.** The schema summary's `programs (N rows)`-style counts (for
the four tables a local change can move), the COVERAGE INDEX's per-area `17 municipal programs, 24 local
organizations` tail, and the hand-written Scope totals in `alpha_system_prompt.md`. The **area list stays** —
see §10.5's constraint, unchanged: a family with no slice can only learn we cover Ottawa from core.

**Measured sizes** (exact `count_tokens`, which reproduces the §10.1 Neon cache-write rows to within ~5 tokens
— `scripts/measure_context_tokens.py`):

| artifact | before | after Arm A | after Arm B | Δ total |
|---|---:|---:|---:|---:|
| **core** | 235,652 | 231,050 | **230,908** | **−4,744** |
| slice hamilton | 28,041 | 29,193 | 29,193 | +1,152 |
| slice toronto | 23,953 | 24,349 | 24,349 | +396 |
| slice peel | 13,436 | 14,864 | 14,864 | +1,428 |
| slice halton | 15,973 | 18,553 | 18,553 | +2,580 |
| slice york | 20,987 | 23,066 | 23,066 | +2,079 |
| slice simcoe | 24,884 | 26,567 | 26,567 | +1,683 |
| compact (unserved) | 358,103 | 358,103 | 358,066 | −37 |

Warm per-area prefix **245,772–260,101**, against 249K–264K before: coverage-flat and slightly cheaper. Core
sits at **77% of the 300K trigger**; the deepest slice (hamilton) at **58% of 50K**. 10 resources duplicate,
20 renderings.

**Size warns became absolute.** `SIZE_WARN_CORE_PCT` / `SIZE_WARN_SLICE_PCT` were shares of the compact
artifact, and they measure *sharding effectiveness*, which adding areas pushes DOWN by enlarging the
denominator. At 47 areas compact ≈ 1.18M tokens, so the 8% slice warn sits near 94K — a slice could pass its
50K trigger and never warn. They are now real-token budgets: **core warn 280K / fail 300K, slice warn 45K /
fail 50K**, printed every validator run.

**The gate consequence, measured the §10.6 way** (edit, regenerate, `git diff`, revert):

| change | core | slices | gate |
|---|---|---|---|
| add a local **program** to a covered area (Hamilton) | **byte-identical** | that slice only | **narrow** — that area's scenarios |
| add a local **resource** to a covered area (Toronto) | **byte-identical** | that slice only | **narrow** |
| onboard a **new area** (a new crosswalk row) | changes, in **3** lines | new slice | **full** — unchanged, and unfixable |

So §10.5's question finally has a yes and a no: a **row add/remove in an already-covered area** narrows
structurally; **onboarding** does not, and cannot while the area list has to answer "do you cover Ottawa?".
The three core lines an onboarding still moves are the local-tier header list, the `geography_crosswalk (…)`
municipality enumeration, and that area's COVERAGE INDEX line.

**The delicate part, and what guards it now.** `check_shard_reconstruction.py` had to start accepting a row in
several artifacts — the exact loosening that could quietly become "at least one destination, close enough".
It got stricter instead: the expected destination set is derived **twice**, independently — once from
classification (the manifest) and once re-derived from each rendered block's own fields — and the artifacts
must match both, exactly. Dropped, mis-filed, over-duplicated and under-duplicated each fail it.
`scripts/test_shard_reconstruction_negatives.py` corrupts the live build six ways on every
`regenerate_artifacts.sh` and fails if any slips through. Under-duplication is the mode the change *created*:
a body present in only some of the areas it serves is indistinguishable from a correct single-area row unless
the manifest is consulted.

---

## 11. Session R1 (2026-08-20) — per-query retrieval measured again, and NOT built

**Status: no retrieval was built this session, by owner decision taken on the measurement below.**
The R1 block existed because the owner decided on 2026-08-20 that recall-first retrieval would ship
before W1, forced by a ~193-item tier-2 shelf that the slice budget had made unshippable. R1 measured
the shape of that build before starting it, brought the numbers back, and the answer changed.

The full brief is `notes/r1_retrieval_decision_brief.md`. This section is the part that belongs with
the architecture record: **what per-query retrieval is actually worth on this system, in real tokens,
at the sizes we serve today.** §2's numbers were chars/4 and Opus-priced; these are neither.

### 11.1 The only mass that can move is DEPTH, and depth is a third of a slice

Any retrieval that survives [[proactivity-is-the-product]] has to keep the whole INDEX in context —
the model cannot surface the unasked thing it cannot see, and "the unasked thing" is the product.
So the deferrable mass is operational depth, not row identity. Measured with `count_tokens` against
the live build: an index-only rendering of each slice (identity, plain-language summary, who it
serves, every eligibility gate, the value band, the front door) against the full rendering —

| area | full slice | index-only | ratio |
|---|---:|---:|---:|
| hamilton | 65,840 | 44,257 | 0.67 |
| toronto | 49,441 | 32,536 | 0.66 |
| peel | 67,306 | 39,565 | 0.59 |
| halton | 52,311 | 35,136 | 0.67 |
| york | 55,396 | 36,468 | 0.66 |
| simcoe | 65,290 | 41,558 | 0.64 |

**33–41% of a slice; 11–17% of the served prefix.** The same question asked of the 236,038-token core
gives one genuinely deferrable block — requirements (73) + evidence_types (77) + joins (314) =
**59,014 tokens, 25% of core** — because "what documents does this need" is needed once a programme is
in play, not in order to notice it. Interactions (37,932) are NOT deferrable: that table is the
multi-hop surface proactivity runs on. Best honest case for index-in-context + fetch-depth:
**303K → ~220K, a 27% reduction.**

### 11.2 And it costs more, not less — §2.3.1 re-measured four months later

Sonnet-5, intro pricing ($2/M in, cache read $0.20/M, cache write $2.50/M):

| | prefix | warm turn |
|---|---:|---:|
| today, deepest area (peel) | 303,344 | **$0.061** |
| index+fetch design | ~220,000 **+ a second model pass** | **$0.088** |
| the whole tier-2 shelf shipped raw (worst case, simcoe) | ~353,000 | **$0.071** |

**The second pass re-reads the cached prefix, and that read is larger than everything the split
removed.** This is [[retrieval-cache-interaction]] landing exactly as it did on 2026-08-07: the win
only exists for a *small variable tail on a large stable core*, and here the tail is not small and
the core does not shrink. Alternative (D) in §3 was rejected on a $0.19 second pass at Opus prices;
at Sonnet prices the second pass is $0.044 and the conclusion is unchanged, because what killed it
was never the absolute number — it was that the saving and the cost are the same order.

### 11.3 What was binding was a constant we chose, and the gate tests it directly

The tier-2 shelf existed because of the 80K slice / 350K prefix budgets. Those were set in W0 on
2026-08-17 as a declared REASONED raise from 45K/50K, on the first measurement of one completed area,
and the raise recorded its own caveat: *what it protects is whether the model can still USE a slice
that size, and only a gate answers that.* No gate ever had.

Meanwhile the golden suite's **full-context arm is 576,019 real tokens** and is designated
ground-truth recall — a context **63% larger** than the worst prefix the entire shelf could produce,
carrying five *other* areas' local rows as distractors on top. The experiment that settles whether
those constants protect anything is an experiment R1 had to run anyway.

**So R1 raised the budgets as its declared change (slice 90K/120K, prefix 360K/400K), shipped the
shelf, and put all three questions on one gate**: control (today, 303K) · treatment (shelf, ~354K) ·
full (everything, ~640K on the batch's own data). The reasoning is written into
`scripts/validate_data.py` at `SIZE_FAIL_SLICE_TOKENS`, including what makes it come back down.

### 11.4 The trigger for retrieval, restated honestly

§8 says per-query retrieval reopens when "slice sizes outgrow ~50K/area". That threshold is now
retired — it was crossed by every completed area and the crossing turned out to be about depth
modelling, not about anything the model could not handle. **§8's OTHER trigger is the real one and it
is unchanged: when the CORE outgrows ~300K, from federal/provincial depth rather than geography.**
Core is at 236,038 and grows only with fed/prov depth. When that day comes, §11.1 says where the
build should aim: the requirements/evidence/joins layer, 59,014 tokens and 25% of core, is the one
block that is genuinely index-and-fetch shaped.

Two lossless byte levers were measured along the way and are worth having whenever someone touches
the renderer, neither of them retrieval:
- **URL de-duplication: 49% of program URL bytes are repeats** (322 of 337 rows repeat a URL across
  `overview` / `eligibility` / `apply` / `contact`). Collapsing repeats is information-preserving and
  worth ~2–3K per slice. It was deliberately kept OUT of R1's treatment arm — it is a *renderer*
  change, and bundling it with a 193-row data batch would make any regression unattributable.
- **Municipality sub-sharding** is structurally lossless for two-tier areas (Halton 33 of 47 programs
  are municipality-specific, Simcoe 18 of 34, Peel 25 of 62) — but **zero for Hamilton and Toronto**,
  which are single-tier, and Hamilton is the worst slice. It cannot be the general answer.

### 11.5 ⚠ THE FULL-CONTEXT GOLDEN ARM HAS A SHELF LIFE, AND R1's GATE IS ITS LAST RUN

The gate protocol treats the full-context arm (`--context-mode full`, the compact artifact) as
ground-truth recall. **That arm stops being runnable during W1.** Projected from today's measured
per-row cost:

| state | compact artifact | vs Sonnet's 1M window |
|---|---:|---:|
| today | 577,407 | 58% |
| + R1's ~193 tier-2 rows | ~722,000 | **72%** |
| + W1's five areas at ~90 rows each | **~1,060,000** | **106% — does not fit** |

This is §2.2's null-option row arriving early and by a different route than expected: it was
projected for *all-Ontario at 47 areas*, and the scope cut to 12 was supposed to have retired it.
What brings it forward is **depth**, not coverage — a completed area is ~3× an incomplete one, and
every area is now being completed.

**Three consequences, all of them for the gate protocol rather than for serving:**

1. **R1's gate is the last opportunity to measure sharded-vs-full at full corpus size.** Its result
   is therefore not just a pass/fail on one batch; it is the standing evidence that the sharded
   serving path preserves recall, and every later gate inherits it transitively. Run it, bank the
   arms, and write the conclusion down as evidence rather than as a gate outcome.
2. **W1's gate cannot have a full arm and must not be planned with one.** Its control is
   `--context-mode wave` with the areas under test, which E0b built for exactly this and which is
   already the W1 block's instruction. Nothing to change there — but nobody should reach for a full
   arm at W1 and discover the ceiling by paying for it.
3. **Note what this does NOT threaten.** Serving is unaffected: a family reads core + their own
   slice (~354K after R1), and sharding made that flat in coverage, which is the whole reason it
   exists. Only the *unserved* reference artifact outgrows the window. If a full-corpus ground truth
   is ever needed again, it has to be assembled per-scenario (core + only that scenario's areas),
   which is a different instrument and a weaker claim — it can no longer show that a slice's absence
   costs nothing, because the other slices are not there to be absent.
