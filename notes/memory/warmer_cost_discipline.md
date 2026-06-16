---
name: warmer-cost-discipline
description: "Cache warmer is net-negative at current beta volume — run it as a beta-window tool (default OFF, on only for active URL-push/testing windows). cron-job.org pinger now every 50 min. Real user-serving cost is pennies."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 8bfd7afa-0f8b-4dc0-b656-a0c5a1f4dbe0
---

From the Jun 9–16 usage + cost review ([`notes/usage_review_2026-06-16.md`](notes/usage_review_2026-06-16.md), Anthropic usage CSV by token type):

- **Real user-serving cost is pennies.** Total `output$` over the window = **$0.56** (the truest "we generated a real answer" signal — the warmer produces ~$0 output). Busiest real-user day generated $0.08.
- **The cache warmer was ~83% of spend** (~$50 of $60), running 24/7. On three **zero-user days (Jun 13/14/15)** it cost **$7–9.50/day with `output=$0.00`** — warming the cache for nobody.
- **So at current trickle volume the warmer is NET-NEGATIVE:** ~$5–9/day on vs ~$2–4/day of cold writes it would save at ~1–2 sessions/day. The warmer only pays off at **concurrency** (many users/hour).
- The high days weren't users: the **$15 day = a golden/heavy-test run**; the ~$9–10 days = warmer + **cache churn from our own deploys** (every prefix-changing deploy — data edit → regenerate alpha_context → push — invalidates the shared 212K cache and forces a ~$2.12 cold rewrite). **$28 day = the full golden suite** ([[golden-run-cost-forecasting]]).

**Practice the owner adopted (2026-06-16):**
- **Warmer = beta-window tool, default OFF.** Turn it **on** (`npm run warmer:on`) only before a URL-push / active testing window; **off** (`warmer:off`) after. When off, the endpoint no-ops at $0 regardless of pings. (Turned OFF 2026-06-16 19:40.)
- **cron-job.org pinger loosened 30 → 50 min** (custom-interval dropdown, NOT a cron expression — `50 * * * *` would be once-per-hour, right at the 60-min TTL edge → cold writes). ~29 pings/day vs ~48.
- **Batch prefix-changing deploys** to avoid repeated ~$2.12 cold rewrites of the shared cache ([[data-integrity-guard]] regenerate/deploy is the churn source).
- **Re-evaluate when `output$` climbs from pennies toward dollars/day** — at that point real concurrency makes the warmer worth running always-on again.

Mechanics reference: warm read of the ~243K prefix ≈ $0.11; cold 1h-TTL write ≈ $2.12; cache refreshes on every read so steady pinging rides cheap reads. See [`notes/cache_warmer_spec.md`](notes/cache_warmer_spec.md) (V1 = manual on/off; the 08:00–22:00 schedule is deferred phase 2, never built).
