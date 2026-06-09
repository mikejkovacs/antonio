# Antonio — Cost of Delivery (per-turn economics)

**Date:** 2026-06-09
**Status:** Reference for beta planning. Numbers verified against Anthropic's current prompt-cache pricing (via the `claude-api` reference) and the live Neon `turns` log.

---

## TL;DR

- **Model:** Opus 4.8 — **$5 / $25** per 1M input / output tokens.
- **System prefix** (all of Layer 1 + the v0.7 voice) ≈ **212K tokens**, byte-identical for every user and every thread.
- We cache that prefix with a **1-hour TTL**, **shared across all users**.
- **Cold turn (writes the cache): ~$2.15. Warm turn (reads it): ~$0.14.**
- The cache **refreshes on every use**, so steady traffic keeps it warm — you pay the ~$2.12 write **once**, not on a schedule. It only re-writes after a gap >1 hour with zero traffic.
- **More usage → cheaper per question**, because traffic keeps the cache warm and cost shifts to cheap reads.

---

## Pricing mechanics

Anthropic cache multipliers, applied to the base **input** rate ($5/M for Opus 4.8):

| Token type | Multiplier | Effective rate | Our ~212K prefix |
|---|---|---|---|
| **Cache write** (1-hour TTL) | 2× input | $10/M | **~$2.12** |
| **Cache read** (hit) | 0.1× input | $0.50/M | **~$0.11** |
| Uncached input (no caching at all) | 1× | $5/M | ~$1.06 |
| Output (~1.5K tokens/answer) | — | $25/M | ~$0.04 |

The 1-hour TTL is the deliberate choice (vs the 5-minute default): it doubles the *write* price but keeps the prefix warm long enough that intermittent testers hit reads, not cold writes. For our "few people, scattered questions, come back within the hour" pattern that is a large net win.

---

## Per-turn cost

| Turn type | What happens | Cost |
|---|---|---|
| **Cold** (cache absent/expired) | Writes the 212K prefix + generates | **~$2.15** |
| **Warm** (cache present) | Reads the 212K prefix + generates | **~$0.14** |

Follow-up turns within a thread also append the growing conversation tail to the cache — a few extra cents at most; negligible vs the 212K prefix.

**Shared prefix:** the 212K block is the system prompt, identical for everyone. So if 10 people use the tool within the hour, only the *first* to hit a cold cache pays the write (~$2.15) — the other 9 (including brand-new visitors on fresh threads) just read it (~$0.14 each). This is the core of the shareability economics.

---

## "Does the prefix reload every hour?" — the write ceiling

No — not on a schedule. **Every read refreshes the 1-hour timer**, so as long as someone asks a question within any rolling 60-minute window, the cache stays warm continuously and you pay the write *once*. (Verified in Neon: a turn **58 minutes** after the prior one was still a warm read, `cache_write=0`.)

A re-write happens only when the cache has gone fully cold (>1 hour idle). Because one write keeps the next hour warm, **the hard ceiling on writes is ~24/day** — and that ceiling is only reached in the *pathological sparse* pattern: exactly one isolated question per hour, each >1h apart. That's just 24 questions/day, each expensive (~$2.15) precisely because none share the cache.

Under real usage the opposite holds: traffic keeps the cache warm, you pay only a handful of cold writes per day, and cost is dominated by cheap reads.

---

## Realistic daily volume

| Daily volume | Writes | Reads + output | Total/day | Per question |
|---|---|---|---|---|
| 24 q, sparse (worst case) | ~$52 | ~$3 | **~$55** | ~$2.15 |
| 100 q, warm | ~$6 | ~$14 | **~$20** | ~$0.20 |
| 500 q, warm | ~$10 | ~$70 | **~$80** | ~$0.16 |

Takeaway: at beta scale the bill is small and dominated by question volume × ~$0.15. The ~$52/day write ceiling is a *low-traffic* artifact you'd never approach once volume keeps the cache warm.

---

## Scaling lever (deferred)

At high question volume the dominant cost is the ~$0.11 read of the 212K prefix on *every* turn. The lever to cut that is **scoped assembly** — injecting only the slice of Layer 1 a given question touches (e.g. ~30K instead of 212K), dropping the per-question read from ~$0.11 to ~$0.02. The seam already exists at `web/lib/context.ts` `assembleSystemPrompt()`. **Not worth building until we're serving thousands of questions/day**; the 1h cache handles beta scale.

---

## Keeping the cache warm (optional, during beta)

Because reads refresh the TTL, a tiny scheduled "keep-alive" ping can hold the cache warm through working hours so testers never hit a cold (slow + ~$2.15) first response. Proper mechanism is a `max_tokens: 0` prefill (writes/refreshes the cache, **zero output tokens billed**), ~$0.11 per warm ping, ~**$3.80/day** to cover 8am–10pm.

Worth it mostly for the **snappy first response** (beta-trust) and, when testers are scattered, for avoiding cold writes (pays for itself above ~2 cold starts/day). See **`notes/cache_warmer_spec.md`** for the requirements (owner wants explicit on/off control + scheduling — it must NOT run unconditionally).

---

## Correction to earlier notes

Earlier memory/notes quoted **"~$1.37 cold"** — that was measured at the **5-minute** TTL (1.25× write). After the deliberate bump to the **1-hour** TTL (2× write), a cold turn is **~$2.15**. The cached **~$0.13** figure is unchanged (the 0.1× read multiplier didn't change). This doc supersedes the cold-turn number; the `golden-run-cost-forecasting` memory's golden-run figures (no caching, ~$5/M effective) are unrelated and still stand.
