---
name: model-and-runtime-config
description: "CANONICAL runtime config: claude-sonnet-5, thinking OFF, max_tokens 16000 — same on both sides (production + golden harness). Supersedes the Opus 4.8 default. Includes the thinking-default trap that cost two runs to find."
metadata:
  type: project
---

**The single source of truth for what model serves users and how. Check here before assuming.**
Supersedes the former `opus-48-default-model` memory (Opus 4.8 was the default 2026-06-02 → 2026-08-10).

## The config — identical on both sides ([[feedback-clean-eval-loop]])

| Setting | Value | Set in |
|---|---|---|
| Model | `claude-sonnet-5` | `web/app/api/chat/route.ts`, `web/app/api/warm/route.ts`, `scripts/run_golden_tests.py` |
| Thinking | **disabled** (explicit) | same three files |
| Max output tokens | 16000 | chat route + harness |

There is **no env-var model override** anywhere. Those three files are the only places a model is chosen; the Groq STT path (`whisper-large-v3`) is separate and unaffected.

## ⚠️ The thinking-default trap — the expensive lesson

**Omitting the `thinking` parameter does NOT mean the same thing across model generations.** It runs
thinking **OFF** on `claude-opus-4-8` but **ADAPTIVE** on `claude-sonnet-5`. Neither the harness nor the
chat route passed it, so the swap silently turned thinking on — and *every* Opus-vs-Sonnet comparison
made before 2026-08-10 was thinking-off vs thinking-on. Exactly the confound [[feedback-clean-eval-loop]]
exists to prevent, and it survived two full golden runs unnoticed.

Symptom to recognise: ~70% of output tokens unaccounted for by visible text (≈1,940 private reasoning
tokens/answer) while visible answer length barely moved. It was never "Sonnet is wordier."

**⚠️ SECOND TRAP, worse than the first (2026-08-10): setting it explicitly in the AI SDK was a NO-OP.**
`providerOptions.anthropic.thinking` is **silently dropped** by `@ai-sdk/anthropic` v3 when the value is
`{type:"disabled"}` — the provider only forwards `thinking` when it is *enabled* (legacy budget_tokens-era
behaviour). The request then goes out with no `thinking` field, which on sonnet-5 means ADAPTIVE. So the
"explicit" config shipped thinking-ON to production and truncated real caregiver answers at the 60s
ceiling. Verified by intercepting the outgoing request body: v3 sends `thinking: undefined`, v4.0.36 sends
`{"type":"disabled"}`.
**The fix in `web/app/api/chat/route.ts` sets the field on the wire via a `createAnthropic({ fetch })`
wrapper** — independent of provider version. Upgrading to v4 is the proper fix and is a separate, planned
change (major bump touching streaming + caching + providerMetadata).
**The lesson: verify config at the WIRE, not in the source.** Reading the code proved nothing both times.

**Rules from this:** always set `thinking` explicitly, never rely on the default. Any future model swap
re-checks the defaults for *both* models before comparing. The harness now stamps
`model`/`thinking`/`max_tokens` into every result record, so a results file is self-describing and this
cannot recur silently.

## Why this config (validated 2026-08-10, full 44-scenario suite)

|                      | machine | median | max    | >60s | tic   | 0-link | cost   |
|----------------------|---------|--------|--------|------|-------|--------|--------|
| Opus 4.8 (think off) | 32/44   | 19.2s  | 29.1s  | 0    | 7/44  | 9/44   | $11.95 |
| Sonnet 5 (think ON)  | 37/44   | 32.3s  | 105.6s | **5**| 2/44  | 0/44   | $5.62  |
| **Sonnet 5 (off)**   | **38/44**| **14.6s**| **26.3s**| **0**| 2/44 | 1/44 | **$4.76** |

Thinking-off wins on every axis *including against Opus*: best machine floor, ~24% faster at the median,
0.40× cost, and it keeps Sonnet's large honest-tic advantage (2/44 vs 7/44 — it fixes five of Opus's
seven). Zero content regressions. **Proactivity + discovery survive without thinking** — the CCC canary,
the documentation ask, and the three-bucket elicitation all fire (see [[proactivity-is-the-product]]).
The reason they survive: the reasoning is pre-structured in Layer 1, so the model isn't deriving it.

## The 60s cliff (why thinking-high is not an option here)

`web/app/api/chat/route.ts` sets `maxDuration = 60` (Vercel Hobby). Exceeding it kills the function
mid-stream: the caregiver gets a **truncated answer** and `onFinish` never fires, so **no Neon row is
written** — we'd be blind to it in the very logs used to detect it. Adaptive thinking at the default
`effort: high` breached this on 5 of 48 calls. **`effort: low` with thinking on is a genuine untested
middle rung** if a future need for reasoning appears — that option is open; high effort is not.

## Verified live 2026-08-10 (production, not inferred)

Neon row from a real turn after the hotfix:
`claude-sonnet-5 | voice v0.9.2 / Layer1 v0.13 | in=358164 cr=0 cw=358101 out=1485 4435ch`

Confirms all four at once: model swapped, prompt-version stamp fixed, `onFinish` firing again, and
thinking genuinely off (output/visible ratio **1.34** — matches the thinking-off signature; thinking-on
is ≈3.3). **`cr=0, cw=358101` means this was a COLD write** — a full 358K-token cold prefill delivered
its first token in **under 10 seconds**. So cold prefill is NOT the latency bottleneck; the 40–45s blank
screens were entirely thinking.

**Latency framing that matters:** the golden harness is NON-streaming, so its `duration` is *total
generation* (median 14.6s, long answers 20–26s). Production streams, so what a caregiver feels is
time-to-first-token (<10s even cold). Total generation only matters against the 60s `maxDuration`.
Owner's bar: **15–20s acceptable, 20s absolute limit** — measured on TTFT, we're inside it.

**Cache warmer: deliberately OFF** (owner decision 2026-08-10). Cold turns are cheap ($0.91) and fast
enough, and usage is unpredictable enough that pre-warming can't be targeted well.

## Pricing

Sonnet 5 **$2/$10 intro through 2026-08-31**, then **$3/$15**. Opus 4.8 was $5/$25. Per-turn served cost:
warm **$0.083**, cold **$0.91** (Opus: $0.205 / $2.24). After intro pricing the advantage moves from
~0.40× to ~0.60× — still a clear win. `scripts/run_golden_tests.py` holds a per-model `PRICING` table;
it previously hardcoded Opus rates and overstated every Sonnet run ~2×.

## Historical comparability

Runs before 2026-08-10 are valid records of what happened *then* — **do not rewrite them**. They are not
directly comparable: pre-swap runs are Opus, and the two Sonnet runs of 2026-08-07/08-10 differ from each
other by the thinking flip. Only the 2026-08-10 thinking-off run is the standing baseline
(`golden_test_results.json`).

Related: [[feedback-clean-eval-loop]], [[sonnet5-solo-golden-eval]], [[cost-to-serve-efficiency-plan]],
[[golden-run-cost-forecasting]], [[retrieval-sharding-decision]], [[proactivity-is-the-product]].
