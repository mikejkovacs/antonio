---
name: golden-run-cost-forecasting
description: Real token/cost numbers for a full golden run on opus-4-8 — and the chars/4 undercount trap to avoid when forecasting.
metadata: 
  node_type: memory
  type: reference
  originSessionId: 34f161e1-edd6-4ad4-9983-0f774caedb38
  modified: 2026-08-10T22:16:04.587Z
---

Measured on the v0.2 full 26-test golden run (`claude-opus-4-8`, no caching), 2026-06-03.

**The chars/4 trap (most important):** `scripts/run_golden_tests.py` and the handoff docs estimate context size as `len(chars)//4`. That **undercounts real tokens by ~54%.** Compact context that `chars/4` calls "~138K" is **~212K real tokens** (confirmed via the API `count_tokens` endpoint — which is free; use it for any real estimate). Structured/CSV-ish data tokenizes denser than prose. **Scale any chars/4-based forecast ×1.54.**

**Per-call input ≈ 212.3K tokens** (flat across tests — the system prompt dwarfs the user turn).

**Full 26-test run actuals:** 5,521,870 input / 25,797 output tokens.
- **CONFIRMED COST = $28.25** (owner, from the Claude dashboard, 2026-06-03). Ground-truth, not an estimate.
- Working back from $28.25: **effective opus-4-8 rate ≈ $5/M input, $25/M output** — which exactly matches the "~1.67× Sonnet" basis in [[model-and-runtime-config]]. So that recorded multiplier is **confirmed accurate**, and the Opus-list scenario ($15/$75 → ~$85) was the wrong basis. Pre-run estimate at the 1.67× basis (~$28.3) was essentially perfect.
- **Per-question serving cost ≈ $1.09** ($28.25 / 26) — over $1/question, and climbs for longer responses. The owner's flag: this is **NOT cheap to serve at scale** — caching + retrieval are the levers that have to bring it down before serving real users at volume.

**Forecasting rules of thumb:**
- Cost ≈ (# tests) × (~212K input) × (input price). Output is **~96% < input**, i.e. rounding error at this prompt size.
- **No prompt caching yet** — every call re-pays full input. Phase-1 prompt-caching is the big lever: cache-read ≈ 0.1× input price → ~90% cut on repeated calls. This run is the "before caching" baseline.
- **Headroom to the ~300K all-in-context ceiling is ~88K, not ~162K** (because real context is 212K, not 138K). Tighter than the docs assume — pulls the retrieval-needed line closer as local areas scale past the 4-area MVP set.

Pre-run estimate vs actual: input was dead-on (~5.52M est vs 5,521,870); output over-estimated (~41K est vs 25,797 — opus-4-8 answers were more economical, ~990 tok avg incl. landscape tests).

**Caching lever — CONFIRMED LIVE (2026-06-04, Phase-1b production):** two real turns on https://antonio-three.vercel.app. Turn 1 (cold): 212,379 input, `cache_write=212,279`, `cache_read=0` → ~$1.37. Turn 2 (within 5 min): 214,158 input, `cache_read=212,279`, `cache_write=1,838` → ~$0.13. So the predicted ~90% cut on a cache hit is real with actual token counts. Caveat: 5-min ephemeral TTL → sparse caregiver traffic pays the ~$1.37 cold write often; **retrieval (shrinking the prefix) is the lever for the COLD cost**, caching only helps the warm follow-ups. Seam is in `web/lib/context.ts`.

**ITERATION-vs-VALIDATION cost strategy (settled 2026-06-11) — how to tune without paying ~$30/idea:**
The ~$30 figure is the **full-suite *validation*** cost, NOT the per-iteration cost. Separate the two:
- **Iteration** ("did my tweak do the thing?") → run **only the affected scenario(s) on the REAL model (Opus) with the FULL context** — ~$1/scenario cold (~$3 for a 3-scenario check), confound-free. This is the fast loop. Run a *subset*, not all 27.
- **Validation** ("did I break anything anywhere?") → the **full suite (~$30)**, an **occasional gate** before locking a batch / unfreezing, **always owner-gated**. ~2 Opus runs bracket a change (baseline + post-tweak).
- **Caching does NOT help a tuning run by default** — changing the prompt makes the edited portion onward a **cold prefix** (cache needs a byte-identical prefix). Conditional lever: order the prompt so the large stable Layer 1 block sits **behind a `cache_control` breakpoint** and the tunable instructions sit **after** it → edits keep the expensive block warm, only the small tail reprocesses. Deliberate architecture, not default; verify prompt ordering before relying on it. (Within one *unchanged*-prompt run, scenarios share the prefix — but that's not the tuning case.)
- **Confounded shortcuts to AVOID for real tuning** (owner-flagged, correctly): a **cheaper dev model** = a different *capability* → optimizes for the wrong target + violates the same-model clean-eval principle ([[feedback-clean-eval-loop]]); **trimmed context** removes the breadth that **proactivity/discovery** behaviors depend on → sabotages the exact thing being tested. At most coarse "did it move at all" smoke checks, eyes open.
- **Structural fix = F1 / retrieval** — shrinking the ~212K prefix (~7×) lowers *every* call's cost permanently; the durable answer to iteration cost. Captured in roadmap **F14** (eval harness) + **F1**.

**UPDATE 2026-06-17 — suite is now 31 scenarios; a monthly API spend cap got hit mid-run (and was lifted).**
The golden suite grew to 31 (added Test 32, Toronto autism routing). Validating v0.7.4 cost ~$11 in affected-
scenario iteration (subset 10 + recheck 1) + the full run. **A hard monthly API spend cap (set in the Anthropic
console) tripped partway through the full run** — error 400 "You have reached your specified API usage limits,
regain access 2026-07-01," which fails *fast* (no tokens billed for the blocked calls) and is **account-wide**:
it blocks the live web app too (same `ANTHROPIC_API_KEY` account), not just the golden runner. The owner lifted
the cap and the run completed. **Lessons:** (1) a full 31-scenario run is ~$28–30 and can tip a tight monthly
cap — check headroom before kicking one off; (2) the cap is a single point of failure for the live alpha — if it
trips, users get errors until reset/raise; (3) `run_golden_tests.py --out <file>` lets a partial/blocked run be
merged with a follow-up `--ids` run rather than re-paying for the whole suite.

**UPDATE 2026-06-18 — the golden RUNNER now CACHES; real per-run cost dropped ~4×.** `run_golden_tests.py` now
wraps the ~245K prefix in `cache_control` (the `cached_system` helper) on every call. Within a single run all
calls share the *identical* prefix, so the first call writes the cache and the rest read at ~0.1× — and it logs
cache hit-rate + a cost estimate. **Measured (full 34-scenario suite, 2026-06-17): $7.11 (v0.8.0) / $7.05 (v0.8.1),
~97% cache hit; a 12-scenario / 16-call subset = $3.81, ~94% hit.** So the old "full suite ≈ $28–30" is now **≈ $7**,
and per-question serving dropped from ~$1.09 to **~$0.20**. **Reconciles with the line-34 caveat:** caching helps
*within* a run (shared unchanged prefix); it still does NOT help *across* prompt-edit iterations — each prompt change
cold-rewrites the prefix on that run's first call (~$1.5 write), then warms again. Net: iterate-then-validate still
pays one cold write per prompt change, but every run is ~4× cheaper. (Context also grew 212K → ~245K real tokens as
Layer 1 + the prompt expanded — so re-measure per-call size with `count_tokens`, don't assume 212K.) The hard
monthly cap (above) is now far less likely to trip on a full run.

**CONFIRMED 2026-06-23 (Phase-3 data gate, the caching lever realized):** full **34-scenario** run = **$6.29**,
**100% cache hit** on a **~280K-token prefix** (727K-char compact). Staged low-cost approach total **~$10.69**
(6-test smoke subset $2.61 → full $6.29 → 1 cold retry $1.79). Key learning: **warm caching is the ~90% lever and
it works** — running the subset then the full back-to-back kept the prefix in-cache (the full run paid 0 cache
writes). The retry was cold ($1.79 = full cache write on a single test) only because the 5-min TTL lapsed. So the
real-world full-run cost is **~$6–9 warm vs ~$45 cold** — exactly the "don't run into a cold cache" rule. Prefix
is now ~280K real tokens (the count keeps growing with Layer 1; re-measure, don't assume).

**NEW 2026-08-10 — the prefix cache entry is shared across DEPLOYMENTS, not scoped to one.** A Vercel
**preview** deploy wrote the prefix (`cw=358101`); 14 minutes later the first turn on a freshly-promoted
**production** deploy read it (`cr=358101`, `cw=0`). Different deployments, same cache entry — the key is
the prefix bytes + model + API key, and nothing about the deployment. Two consequences:
- **A deploy costs no cold prefill as long as the prefix is unchanged** — confirms the [[store-only-vs-served-gate]] rule from the cost side, now measured across a real promote.
- **A preview deploy can warm the entry production will read.** If you ever want a push window to start warm without the warmer, exercising the preview first does it. Conversely, verification turns on a preview are NOT free of production's cache state — they warm or cold-write the same entry, so a "$0.91 cold" estimate for a preview check may come back $0.08 warm (it did).

Related: [[model-and-runtime-config]], [[mvp-build-plan]] (Phase-1 caching/retrieval), [[mvp-phase1-build-stack]] (live deploy), [[layer-one-freshness-commitment]], [[feedback-clean-eval-loop]], [[future-roadmap-doc]] (F14/F1), [[warmer-cost-discipline]], [[store-only-vs-served-gate]].
