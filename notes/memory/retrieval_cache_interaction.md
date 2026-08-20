---
name: retrieval-cache-interaction
description: Retrieval interacts with prompt caching — a per-query-varying prefix breaks the 0.1x cache-read and can cost MORE than cached full-context. RE-MEASURED 2026-08-20 at Sonnet prices and today's sizes: still true, and it is why R1 did not build retrieval.
metadata: 
  node_type: memory
  type: project
  originSessionId: 0b8bf379-6bfc-41fc-a031-61411b1b0cab
  modified: 2026-08-07T14:41:41.102Z
---

**Retrieval must be designed around prompt caching — this is the non-obvious cost tension, not a footnote.** Today the served prefix (~232K tokens; ~357K under Sonnet's tokenizer) is byte-identical every call, so we pay the **0.1× cache-read** rate on the whole thing. Any per-query retrieval that varies the prefix **breaks that cache** and bills the varying tokens at ~1× (1.25× on write).

Rough check: cached full context ≈ `0.1 × 232K ≈ 23K` effective billable tokens/query; a naïve 30K per-query *uncached* retrieval ≈ `30K` billable — i.e. **naïve retrieval can cost MORE than cached full-context.** The win only exists if the architecture keeps a large **stable, cacheable core** and varies only a **small retrieved tail**, OR if quality/latency reasons justify sacrificing the cache. Any retrieval design must model this explicitly with real token/price numbers before claiming a cost win.

Corollary: this is a strong reason not to assume retrieval is obviously worth it (the null option — caching already delivers ~90% off input — is a real baseline to beat), and a strong reason the owner is right that the retrieval *approach* is genuinely open, not settled on "deterministic." Feeds [[cost-to-serve-efficiency-plan]]; RESOLVED 2026-08-07 by [[retrieval-sharding-decision]] (locale-sharded core+slice; per-query retrieval confirmed cost-negative at current scale; canonical `notes/retrieval_design.md`).

**Sequencing rule (model swap vs retrieval):** the levers are orthogonal (model vs context-assembly); the only real hazard is *attribution*. Neutralize it with one rule — **the recall golden-diff (full-context vs retrieval-context) must hold the model constant**, proactivity scenarios as the canary. Given that, either order is methodologically clean; holding max capability (Opus) fixed while the novel retrieval layer is unproven keeps its debugging uncontaminated. Also: the [[disability-relevance-inclusion-rule]]/grounding rule means we can't rely on either model's parametric knowledge to rescue a retrieval miss — so Opus being "more capable" is not a safety net for recall gaps.

**EXECUTION SCHEDULED 2026-08-20: SESSION R1** (block in `notes/ontario_expansion_plan.md`) builds retrieval against exactly this constraint — stable cached core + variable tail AFTER the breakpoints, approach still open, decided against the measured numbers. This memory is named binding in that block.

## RE-MEASURED 2026-08-20 (session R1) — the same conclusion, now with today's numbers

The 2026-08-07 estimate above was chars/4 and Opus-priced. R1 redid it with `count_tokens` against
the live build and Sonnet-5 intro pricing ($2/M in, cache read $0.20/M), for the best design that
survives [[proactivity-is-the-product]] — index-in-context, fetch depth on demand:

| | prefix | warm turn |
|---|---:|---:|
| today, deepest area | 303,344 | **$0.061** |
| index+fetch | ~220,000 **+ a second model pass** | **$0.088** |

**The mechanism is worth remembering precisely, because it is not "the tail is expensive".** It is
that the second pass RE-READS THE CACHED PREFIX, and that read ($0.044) is larger than everything the
index/depth split removed ($0.017). Cheaper tokens did not change it: at Opus prices the same design
was rejected on a $0.19 second pass, and what killed it was never the absolute number — it was that
the saving and the cost are the same order of magnitude.

**And the deferrable mass is smaller than anyone assumed**: an index-only slice is 0.59–0.67× the full
one, because the index has to stay whole or the model cannot notice the unasked thing. 27% of the
served prefix is the whole prize.

Full record: `notes/retrieval_design.md` §11 and `notes/r1_retrieval_decision_brief.md`.
