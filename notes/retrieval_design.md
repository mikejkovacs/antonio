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
