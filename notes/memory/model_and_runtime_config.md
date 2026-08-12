---
name: model-and-runtime-config
description: "CANONICAL runtime config: claude-sonnet-5, thinking OFF (native, @ai-sdk/anthropic 3.0.107), max_tokens 16000 — same on both sides (production + golden harness). One shared provider module at web/lib/anthropic.ts. Includes the two thinking traps and the wire-assertion that now catches them."
metadata: 
  node_type: memory
  type: project
  originSessionId: 4509bfe2-44ca-457e-93e2-7f1aba39d120
  modified: 2026-08-10T22:16:18.711Z
---

**The single source of truth for what model serves users and how. Check here before assuming.**
Supersedes the former `opus-48-default-model` memory (Opus 4.8 was the default 2026-06-02 → 2026-08-10).

## The config — identical on both sides ([[feedback-clean-eval-loop]])

| Setting | Value | Set in |
|---|---|---|
| Model | `claude-sonnet-5` | **`web/lib/anthropic.ts`** (both web routes), `scripts/run_golden_tests.py` |
| Thinking | **disabled** (explicit, native) | same two places |
| Max output tokens | 16000 | same two places |

There is **no env-var model override** anywhere. Since 2026-08-10 the web side has **one** provider module — `web/lib/anthropic.ts` — that `/api/chat` and `/api/warm` both import; they used to declare the model id separately. The Python golden harness is the only other place a model is chosen. The Groq STT path (`whisper-large-v3`) is separate and unaffected.

## Context assembly is SHARDED since 2026-08-11 ([[retrieval-sharding-decision]])

The system prompt is no longer one block. `assembleSystemPrompt(areas)` in `web/lib/context.ts` returns an ordered list — the shared **core** (`prompt/alpha_context_core.txt`, 235,650 real tokens) then each attached area slice (13K–28K) in `shard_classify.area_slugs()` order — with `PREFIX_CACHE_CONTROL` on the **core block and on the last block**, 2 of the 4 permitted breakpoints. Which slices attach comes from `web/lib/locale.ts`, recomputed from the whole conversation every request and never stored. `/api/chat`, `/api/warm` (core-only) and `scripts/run_golden_tests.py --context-mode=sharded` all assemble through the same path, and the harness mirrors the matcher via `scripts/locale_match.py` with `check_locale_parity.py` as the drift guard.

**Two things this changes for anyone reading usage numbers.** (1) A warm turn now reads **249K–264K**, not 358K — a row still showing `cache_read ≈ 358,101` is pre-sharding. (2) `cache_write` on a warm turn is no longer an alarm: writing ~13–28K while reading ~235,650 is the *correct* signature of a locale landing mid-conversation. `npm run verify:turns` labels these; the `areas` column on `turns` says which slices rode along. Order is load-bearing — the same area set must always produce byte-identical prefix bytes or the cache entries fragment silently, changing no answer.

**Ordering caution for the warmer:** `/api/warm` warms the core only, deliberately. If it is ever taught to warm slices it must go through `assembleSystemPrompt()`, or it writes an entry real turns never read.

## ⚠️ The thinking-default trap — the expensive lesson

**Omitting the `thinking` parameter does NOT mean the same thing across model generations.** It runs
thinking **OFF** on `claude-opus-4-8` but **ADAPTIVE** on `claude-sonnet-5`. Neither the harness nor the
chat route passed it, so the swap silently turned thinking on — and *every* Opus-vs-Sonnet comparison
made before 2026-08-10 was thinking-off vs thinking-on. Exactly the confound [[feedback-clean-eval-loop]]
exists to prevent, and it survived two full golden runs unnoticed.

Symptom to recognise: ~70% of output tokens unaccounted for by visible text (≈1,940 private reasoning
tokens/answer) while visible answer length barely moved. It was never "Sonnet is wordier."

**⚠️ SECOND TRAP, worse than the first (2026-08-10): setting it explicitly in the AI SDK was a NO-OP.**
`providerOptions.anthropic.thinking` was **silently dropped** by `@ai-sdk/anthropic` **≤ 3.0.91** when the
value was `{type:"disabled"}` — the provider only forwarded `thinking` when it was *enabled* (legacy
budget_tokens-era behaviour). The request then went out with no `thinking` field, which on sonnet-5 means
ADAPTIVE. So the "explicit" config shipped thinking-ON to production and truncated real caregiver answers
at the 60s ceiling. The stopgap was a `createAnthropic({ fetch })` wrapper writing the field onto the wire.
**The lesson: verify config at the WIRE, not in the source.** Reading the code proved nothing both times.

**RESOLVED 2026-08-10 (`b175442`).** Upstream fixed it in **3.0.93** (`sendThinking = isThinking || type
=== "disabled"`); we run **3.0.107** and set `thinking` natively through `providerOptions`. The wire hack
is retired. **The planned v4 major was NOT done and is not scheduled** — v4 declares
`specificationVersion: "v4"` on `@ai-sdk/provider` 4.x, which `ai` v6 cannot consume, so it would force
`ai` 6→7 *and* `@ai-sdk/groq` 3→4 (the STT path). It buys nothing here: the thinking fix and the
multi-block system / per-block `cache_control` code are **byte-identical** in 3.0.107 and 4.0.36.
Pinned: `@ai-sdk/anthropic ^3.0.107`, `ai ^6.0.196`, `@ai-sdk/groq ^3.0.39`.

**Method for the next AI-SDK upgrade — two checks, both cheap, both done before installing anything:**
1. **The `@ai-sdk/*` packages version in lockstep generations with `ai`.** Provider v3 ↔ `ai` v6, provider
   v4 ↔ `ai` v7 (`specificationVersion` in the provider dist is the tell). `npm view @ai-sdk/<pkg>
   dist-tags` names the compatible line directly — `ai-v6: 3.0.107`, `ai-v5: 2.0.94`. Take a provider major
   and you take the whole generation, every `@ai-sdk/*` package included.
2. **Check whether the fix you want already exists in your current major line before accepting a major.**
   `npm pack <pkg>@<version>` + grep the dist is enough; it is how the 3.0.93 backport was found and how
   the "v4 is needed for multi-block caching" premise was disproved. A planned major that buys nothing is
   worth ten minutes of source-diffing to avoid.

**Probe design, learned the hard way here:** a verification script that exits 0 on timeout is
indistinguishable from success in a completion notification, and it *was* misread as success once. Exit
non-zero on timeout, compare full-precision timestamps (a truncated-millisecond boundary made a row
compare as "newer than itself" twice), and calibrate a probe against a known-good record before trusting
it. Verification tooling gets the same observe-don't-assume treatment as the code under test.

**The sharp edge that remains:** 3.0.93 was *inside* the existing `^3.0.81` range. From the day it
published, any clean `npm install` would have changed serving behaviour with no code change and no review
— the lockfile was the only thing pinning the bug. **Provider-version drift is a silent config change on
this project.** What now catches it: `assertWireInvariants` in `web/lib/anthropic.ts`, the observe-only
descendant of the hack. It parses every outgoing body and checks model / `thinking` / `cache_control`,
logging `[WIRE]` verbosely off-production and `console.error` on violation anywhere. It never throws — a
serving turn must not die because an assertion tripped. Second, independent signal: `npm run verify:turns`
reads the usage ratio back out of Neon.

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
enough, and usage is unpredictable enough that pre-warming can't be targeted well. Note that while it was
off it was also *wrong*: `/api/warm` passed `thinking` through `providerOptions` on the old SDK, so warm
calls ran ADAPTIVE — and may have been refreshing a different cache entry than real turns read. Both
routes now share `web/lib/anthropic.ts`, so they are identical by construction. **If the warmer is ever
switched back on, verify the entry it writes is the one chat reads before trusting it.**

## Wire-verified 2026-08-10 (`b175442`) — how, not just that

Three local runs captured the outgoing body at the fetch boundary: 3.0.81+hack, 3.0.107+hack, 3.0.107 with
the hack removed. **Identical across all three** — `model=claude-sonnet-5 max_tokens=16000
thinking={"type":"disabled"} system_blocks=1 cache_control=[{"type":"ephemeral","ttl":"1h"}]
system_chars=932014` — with `thinking` merely moving from our hand to the provider's. The middle run is
what isolates the bump from the hack's removal.

Live behaviour came from a Vercel **preview** deploy (real env, production untouched), two turns one thread:
`#0 in=358121 cr=0 cw=358101 out=1056 3020ch ratio=1.40` · `#1 in=359189 cr=358101 cw=0 out=950 2734ch
ratio=1.39`. Turn 2's `cache_read` equals turn 1's `cache_write` exactly → the upgraded provider produces
the **same cache key**, so no deploy-time cache rewrite. `cw=358101` also matches the pre-upgrade row byte
for byte.

**Two local-environment facts worth knowing before the next session:** `web/.env.local` has
`ANTHROPIC_API_KEY=placeholder` (DATABASE_URL, APP_PASSPHRASE, WARM_TOKEN are real), so no local turn can
reach the API — but the wire observer runs *before* the fetch, so request-body verification still works at
$0 with the call 401ing after. And Vercel **preview** URLs sit behind Vercel SSO: curl gets a 401
`"Protected deployment"`, so drive them from a real browser.

## Pricing

Sonnet 5 **$2/$10 — PERMANENT** (Anthropic announcement 2026-08-12: the introductory rate is now the
standard rate; the $3/$15 step-up previously set for 2026-09-01 no longer applies). Opus 4.8 was $5/$25.
Per-turn served cost: warm **$0.083**, cold **$0.91** (Opus: $0.205 / $2.24) — the ~0.40× advantage over
Opus is now permanent, and **every dollar figure measured during the swap/sharding arcs stays valid as-is**
(they were all captured at $2/$10). Retire any planning caveat of the form "×1.5 after 8/31" / "settles
~0.75×". `scripts/run_golden_tests.py` holds a per-model `PRICING` table; it previously hardcoded Opus
rates and overstated every Sonnet run ~2×.

## Historical comparability

Runs before 2026-08-10 are valid records of what happened *then* — **do not rewrite them**. They are not
directly comparable: pre-swap runs are Opus, and the two Sonnet runs of 2026-08-07/08-10 differ from each
other by the thinking flip. Only the 2026-08-10 thinking-off run is the standing baseline
(`golden_test_results.json`).

Related: [[feedback-clean-eval-loop]], [[sonnet5-solo-golden-eval]], [[cost-to-serve-efficiency-plan]],
[[golden-run-cost-forecasting]], [[retrieval-sharding-decision]], [[proactivity-is-the-product]].
