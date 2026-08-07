---
name: retrieval-sharding-decision
description: "Retrieval DECIDED (2026-08-07) — locale-sharded core+slice context, not per-query retrieval; Sonnet swap sequenced FIRST. Canonical notes/retrieval_design.md."
metadata: 
  node_type: memory
  type: project
  originSessionId: 0b8bf379-6bfc-41fc-a031-61411b1b0cab
  modified: 2026-08-07T14:41:39.977Z
---

**Retrieval design decided 2026-08-07 (design-only session; canonical doc = `notes/retrieval_design.md`).** Shape = **locale-sharded context**: a stable cached **core** (~153K tok: behavior + ALL fed/prov programs + all reasoning tables + a derived coverage index) + a per-service-area **slice** (~10–15K: local programs/resources/joins/single-area interactions/crosswalk rows), two cache breakpoints, slice chosen by a deterministic zero-LLM locale matcher over user+assistant turns against crosswalk names/aliases (unambiguous-only; bare "York" never auto-attaches; core-only until locale known). Barrie/Orillia group into the Simcoe slice (service-area grouping, not municipal tier).

**Why:** (1) per-query retrieval (deterministic OR vector) costs MORE than cached full context at current scale — a ~20K uncached tail ($0.10) beats the whole warm 232K read ($0.116); confirmed [[retrieval-cache-interaction]] with real numbers. (2) The null option dies on growth: all-Ontario full context ≈ 765K Opus / ~1.18M Sonnet tokens — **over Sonnet's 1M window**; sharding is flat (~165K) in coverage. (3) Recall loss is structurally impossible: verified zero cross-area interaction edges (the 1 multi-area AODA row = universal rule → core) and zero multi-area local programs; age/dx/income are NOT filtered — the model keeps the full gate set. Ship gate = two-arm golden diff (full vs core+slice, model constant, canaries #3/#7/#28) + new locale-seam scenarios; classification enforced in validate_data.

**Sequencing: Sonnet swap FIRST, then sharding** — swap is small/de-risked, makes the sharding diff runs cheaper (intro pricing to 8/31), one re-baseline instead of two. **Corrected economics:** at sticker, Sonnet warm serving input ≈ 0.92× Opus (1.54× tokenizer cancels the 0.6× price) — the swap's value is dev-loop cost + output price + latency, NOT headline serving cost; don't oversell it, and don't let sharding queue behind style-tuning. Feeds [[cost-to-serve-efficiency-plan]], [[sonnet5-solo-golden-eval]], [[store-only-vs-served-gate]].

**Layer 2 stress-test (same day): decision HOLDS and strengthens** — profile = third cascade tier AFTER the shared prefix (core → slice → profile → history; invariant: never a per-user byte ahead of the shared breakpoints). Locale becomes a stored profile fact (matcher demotes to anonymous fallback). Per-user context filtering stays rejected (recall trap + per-user cold-write economics). Amendments: seam takes a slice SET (multi-area families); stable-first tool schema at L2 launch (tools render before system → org-wide cache invalidation); Sonnet 5 has no mid-conversation system role (profile injection = prefix block / user turn); profile stays distilled ~1K (uploaded docs are conversation tail). See notes/retrieval_design.md §9.

**Execution handoff written:** `notes/next_session_swap_then_sharding.md` — 3 paste-able session kickoffs (1: Sonnet swap [style pass + re-baseline ~$6 + prod push] → 2: sharded renderer, store-only → 3: seam + matcher + two-arm gate ~$12-15 + ship). Opus-class model sufficient; escalate only on a genuine design fork at a gate.
