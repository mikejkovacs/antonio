---
name: golden-run-cost-forecasting
description: Real token/cost numbers for a full golden run on opus-4-8 — and the chars/4 undercount trap to avoid when forecasting.
metadata: 
  node_type: memory
  type: reference
  originSessionId: 34f161e1-edd6-4ad4-9983-0f774caedb38
---

Measured on the v0.2 full 26-test golden run (`claude-opus-4-8`, no caching), 2026-06-03.

**The chars/4 trap (most important):** `scripts/run_golden_tests.py` and the handoff docs estimate context size as `len(chars)//4`. That **undercounts real tokens by ~54%.** Compact context that `chars/4` calls "~138K" is **~212K real tokens** (confirmed via the API `count_tokens` endpoint — which is free; use it for any real estimate). Structured/CSV-ish data tokenizes denser than prose. **Scale any chars/4-based forecast ×1.54.**

**Per-call input ≈ 212.3K tokens** (flat across tests — the system prompt dwarfs the user turn).

**Full 26-test run actuals:** 5,521,870 input / 25,797 output tokens.
- **CONFIRMED COST = $28.25** (owner, from the Claude dashboard, 2026-06-03). Ground-truth, not an estimate.
- Working back from $28.25: **effective opus-4-8 rate ≈ $5/M input, $25/M output** — which exactly matches the "~1.67× Sonnet" basis in [[opus-48-default-model]]. So that recorded multiplier is **confirmed accurate**, and the Opus-list scenario ($15/$75 → ~$85) was the wrong basis. Pre-run estimate at the 1.67× basis (~$28.3) was essentially perfect.
- **Per-question serving cost ≈ $1.09** ($28.25 / 26) — over $1/question, and climbs for longer responses. The owner's flag: this is **NOT cheap to serve at scale** — caching + retrieval are the levers that have to bring it down before serving real users at volume.

**Forecasting rules of thumb:**
- Cost ≈ (# tests) × (~212K input) × (input price). Output is **~96% < input**, i.e. rounding error at this prompt size.
- **No prompt caching yet** — every call re-pays full input. Phase-1 prompt-caching is the big lever: cache-read ≈ 0.1× input price → ~90% cut on repeated calls. This run is the "before caching" baseline.
- **Headroom to the ~300K all-in-context ceiling is ~88K, not ~162K** (because real context is 212K, not 138K). Tighter than the docs assume — pulls the retrieval-needed line closer as local areas scale past the 4-area MVP set.

Pre-run estimate vs actual: input was dead-on (~5.52M est vs 5,521,870); output over-estimated (~41K est vs 25,797 — opus-4-8 answers were more economical, ~990 tok avg incl. landscape tests).

**Caching lever — CONFIRMED LIVE (2026-06-04, Phase-1b production):** two real turns on https://antonio-three.vercel.app. Turn 1 (cold): 212,379 input, `cache_write=212,279`, `cache_read=0` → ~$1.37. Turn 2 (within 5 min): 214,158 input, `cache_read=212,279`, `cache_write=1,838` → ~$0.13. So the predicted ~90% cut on a cache hit is real with actual token counts. Caveat: 5-min ephemeral TTL → sparse caregiver traffic pays the ~$1.37 cold write often; **retrieval (shrinking the prefix) is the lever for the COLD cost**, caching only helps the warm follow-ups. Seam is in `web/lib/context.ts`.

Related: [[opus-48-default-model]], [[mvp-build-plan]] (Phase-1 caching/retrieval), [[mvp-phase1-build-stack]] (live deploy), [[layer-one-freshness-commitment]].
