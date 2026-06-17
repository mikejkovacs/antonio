# Usage review — logged conversations through 2026-06-16

**Status:** product + cost review, written 2026-06-16. Source: Neon `turns` log via the
`conversation-review` skill (`npm run convos:list/show`). Window requested: Jun 9–16; the logged
threads bundle some earlier turns (Jun 4–5), so this covers **Jun 4–16**. Part 1 (product) is complete;
Part 2 (cost) awaits the owner's per-day dashboard figures. Connects to [`answer_design.md`](answer_design.md),
[`positioning.md`](positioning.md), [`user_feedback/_themes.md`](user_feedback/_themes.md),
[`cost_of_delivery.md`](cost_of_delivery.md).

## Resolution (2026-06-17) — all three fixes + the P0 shipped
The follow-up work from this review is **done and pushed to `main`**:
- **The 3 answer fixes → prompt v0.7.4** (the next F7 batch), all diagnosed as *prompt, not data*:
  (a) **Toronto→McMaster** was a *stale-prompt* bug, not a Toronto data gap — the Scope/Rule-6 prose still
  said "Hamilton is the only municipality covered / 54 programs" while the app serves 5 local tiers / 94
  programs, so the model distrusted the (good) Toronto data and borrowed Hamilton's McMaster. Fixed via a
  coverage refresh + a never-name-an-out-of-locale-provider rule. (b) **Length** → a progressive-disclosure
  nudge (with a correctness-floor carve-out so the RDSP grant/bond thresholds stay inline). (c) **Alpha
  caveat** → *removed* the emitting instruction + added a universal golden guard (owner: it must never
  appear). Full 31-scenario Opus gate: **25 PASS / 6 FAIL, zero regressions** — v0.7.4 *fixed* the caveat on
  Tests 14/18 and the McMaster slip (new Test 32 PASS); the 6 failures are pre-existing residuals
  (honest-tic 10/23, DSO-timing-figure 2/25) + calibration/variance (11, 29). Evidence:
  `golden_test_results_v074_full31_2026-06-17.json`.
- **P0 thread-grouping** → confirmed a *real live front-end bug* (localStorage persisted one `thread_id`
  across all conversations — the Gabe+Jeff merge), fixed: one conversation = one thread (mint-per-load +
  a "New conversation" action). Forward-looking; old merged threads stay as historical data.
- **5 training keepers** curated into [`training_references.md`](training_references.md).
- **Harness calibration → DONE 2026-06-17** (free, re-grade only, no API): broadened over-literal regexes that
  were failing *correct* answers — Tests **2, 11, 25, 29 now PASS** (DSO-timing nudge phrasings; federal-follows
  phrasings; income "why" + a narrowed blunt-demand guard; London search-term vs. fabricated-contact). Full suite
  now **29/31**. The **only** remaining fails are the intermittent VC-4 **"honest"-framing tic** (Tests 10, 23) —
  deliberately **deferred** as a voice-tuning item (three-strikes governed; the *rule* already exists, it's a
  model-adherence residual, not a missing rule).

## The headline: real organic usage IS here — but the data can't tell us which is which
5 threads, ~11 distinct exchanges, ~14 turns (Jun 4–16). **Owner ground-truth attribution (2026-06-16)
confirms ≥3 genuine beta users** alongside the internal tests — so this is *not* mostly self-testing, as
a first content-only pass guessed. The important meta-finding is that **the logs can't distinguish real
users from internal tests at all**, and the heuristic guesses were wrong (the Toronto-22yo-TTC exchange
*looked* like a golden-style probe; it's a real single parent).

**Why attribution isn't programmatic:** the `turns` table logs `thread_id, turn_index, user/assistant
text, model, prompt_version, token counts, stt_used` — and **nothing identifying** (no IP, user-agent,
geo, per-user ID, or referrer), because the app uses a **single shared passphrase** (no accounts). Worse,
**threads bundle unrelated personas** (the "Gabe" thread also holds "Jeff"), so even thread-grouping ≠
one user. Only the owner's memory disambiguates — which doesn't scale.

**→ Instrument it (cheap, do it at low volume):** add a **per-tester URL tag** — send the follow-up link
as `?ref=<name>`, capture it at session start, log it as a `ref` column on the turn (owner self-tests use
`?ref=internal` / `?test=1`). Then every session attributes exactly. (Heavier alt: log Vercel's IP/geo
headers and mark your own — fuzzier with shared IPs/VPNs.) Logged as a Layer-1.5 gap below.

The flip side, regardless of who: the **answers are consistently strong** — the product is passing its
own bar across both the real users and the tests.

## Catalogue (Jun 4–16)
*Attribution column: ✅ owner-confirmed ground truth (2026-06-16); ❓ = unknown (not programmatically
determinable — see headline).*

| Date | 🎙 | Persona / topic | Locale | Attribution | Quick read (D/A/T) |
|---|---|---|---|---|---|
| 06-04 | 🎙 | Hamilton 4yo severe nonverbal autism — full landscape | Hamilton ✓ | test ❓ | D✓ A✓ T✓ |
| 06-04 | | follow-up: "what is T2201, give me a numbered list" | — | test ❓ | A✓ (clean steps) |
| 06-05 | | Gabe — T13-mosaic+autism L3+ADHD; →Calgary →Brazil →back | Toronto ✓ | **Gabe (tester)** ✅ | T✓✓ (scope handling) |
| 06-09 | | 8yo severe phys+mental, **medical-error settlement** — still entitled? | unstated | unknown ❓ | D✓✓ A✓ T✓✓ |
| 06-10 | 🎙 | couple, **13-month-old**, rare genetic — whole landscape | unstated | **test** ✅ (owner; modeled on a real beta user) | D✓ A✓ T✓ |
| 06-11 | | 7yo autism, OAP-reg, $85k — "what does DTC unlock" (≈golden T3) | unstated | owner test ❓ | D✓ A✓ T✓ |
| 06-11 | | Toronto 22yo DD on ODSP — TTC cost help | Toronto ✓ | **REAL USER** ✅ (single parent on ODSP) | D✓ A✓ T✓ |
| 06-11 | | single parent ODSP, 12yo DTC-approved — Trillium? | unstated | unknown ❓ | D✓✓ A✓ T✓✓ |
| 06-11 | | "Jeff" 3yo autistic + trisomy 21 | unstated | **REAL USER** ✅ | D✓ A✓ T✓ |
| 06-12 | 🎙 | Hamilton 4yo nonverbal autism + phys, **no formal dx yet** | Hamilton ✓ | **test** ✅ | D✓ A✓ T✓ |
| 06-16 | 🎙 | **20yo Batten**, graduating → day programs → **POA** (4 turns) | unstated | **REAL USER** ✅ (Leah / Neil) | D✓ A✓✓ T✓✓ |

**Confirmed real beta users (≥3):** the Toronto 22yo-TTC parent, "Jeff", and Leah (Batten). Their
sessions are indistinguishable from tests in the data — only owner memory tagged them. The Batten thread
(Leah) is also the strongest answer in the set (the multi-turn POA progression).

Voice (🎙) used on ~5 — validates the voice-input MVP bet. No uncovered-locale failures: when locale
matters the model **asks for the municipality** rather than guessing.

## Answer-quality grading (vs `answer_design.md`)
The answers land the design principles with real consistency — these are mostly **training keepers**:

- **Orient → one next thing → the rest, ordered.** Nearly every answer opens with a grounding line
  ("What you're carrying is…") then a bolded **"this week: …"** single action (register OAP / ask the
  paediatrician for T2201 / first call DSO), then the landscape. Exactly the shape we specified.
- **Dependency order is the spine.** DTC→(RDSP, CDB-child, CDCP, METC); DSO→(Passport baseline $5,500, ODSP medical bypass); OAP register-by-date locks queue position. The highest-value reasoning, surfaced every time.
- **Proactivity (applicable-but-unasked).** Surfaces RDSP, retroactive-DTC carry-forward, POA-before-capacity-closes, Henson Trust for the settlement family, CCC. The CCC gap from the golden Test-3 case did **not** recur here — it surfaced CCC in the settlement answer.
- **Bidirectional value / don't-over-apply.** The **Trillium answer** ("no — don't apply; he's already covered by OHIP+; here's the valuable thing instead") is a model example: prevents wasted effort *and* redirects to RDSP. Keeper.
- **Boundary discipline / productive handoffs.** POA-capacity ("the lawyer's/assessor's call, not mine"), Calgary ("I can't be your Alberta guide → FSCD/211 Alberta"), Brazil ("cross-border tax accountant; RDSP residency clawback risk — hold off on opening it"). Genuinely good, trust-building scope honesty.
- **Precision with real numbers, no fabrications spotted.** RDSP grant ($117,045/$3,500) vs bond ($38,237/$58,523) split (explicitly flagged as two tests "people mix up"), CDB $284.25, ACSD $665/$76,920, Passport $5,500/$44,275, OAP $6,600–$65,000, CDCP income bands. The local-grounding work is paying off — no invented specifics.
- **Tone:** caregiver-warm, direct, non-performative — on target.

### Small fixes (the "bad → diagnostic" pile)
- **Toronto ≠ McMaster routing slip.** In Gabe's Toronto session the model twice reached for "McMaster's equivalent" (McMaster is Hamilton); for Toronto the autism/dev front doors are Surrey Place / Holland Bloorview. It half-caught itself ("McMaster's equivalent — actually, your local delivery is…Surrey Place / Geneva Centre"), but the disfluent self-correction shouldn't happen. → **prompt/data: tighten Toronto autism-diagnostic routing; don't name McMaster outside Hamilton.**
- **Length.** The 13-month-old and settlement answers are very long (multi-section). They *do* lead with one action, but the tail is heavy for a first voice turn from an overwhelmed parent. → progressive-disclosure / "expand on request" tuning candidate (the [`answer_design.md`](answer_design.md) length logic).
- **Alpha-caveat inconsistency.** The 06-04 Hamilton answer ends with "I'm an alpha… verify any specific figure"; the 06-12 Hamilton answer (same persona) does not. Likely a prompt-version difference across the window — confirm which behavior is current and make it consistent.

## JTBD / learnings
- **Dominant shape = newly-diagnosed orientation** ("early, what do I qualify for, where do I start") — 13mo, 3yo, 4yo×2. Matches "awareness precedes navigation" and JTBD A1. The DTC+OAP anchor pattern answers it well.
- **Multi-turn discovery works** (Batten POA thread: 4 follow-ups handled in context, each building on the last, with capacity nuance held carefully). Evidence the conversational muscle is real, not just single-shot.
- **Edge-case robustness is a trust asset** — province move, abroad, settlement, POA capacity all handled with correct scope humility. Worth protecting in any future tuning.
- **Voice is the primary input** here — keep investing.

## Training keepers vs prompt/data fixes
- **Keepers (reinforce — voice + correctness):** Trillium "don't apply"; the settlement asset-reasoning answer; the Batten POA progression; the Toronto Fair Pass answer; the Calgary/Brazil out-of-scope handling.
- **Fixes (correct now in prompt/data):** Toronto→McMaster routing slip (data/prompt); length tail on the longest answers (answer-design tuning, gated behind the F14 harness); alpha-caveat consistency.

## Follow-ups — logging gaps (re-prioritized 2026-06-16; NOT building now)
Owner re-prioritized after this review. Order matters:

- **P0 — Thread grouping ✅ FIXED 2026-06-17** (commit `7f66c3e`): confirmed a real live front-end bug
  (localStorage persisted one `thread_id` across conversations); now mints a fresh id per conversation
  (per-load + "New conversation" action). Forward-looking only — old merged threads remain historical.
- **P0 (original note) — Thread grouping is a NECESSITY (correctness bug, not analytics).** Today single `thread_id`s
  bundle multiple unrelated personas (the "Gabe" thread also held "Jeff"), so we can't reliably tell
  where one conversation ends and another begins. *Everything* downstream depends on this — per-conversation
  review, attribution, and the Layer 2 persistent profile all assume **one conversation = one thread**.
  Fix: confirm/repair that a new conversation starts a fresh `thread_id`. Do this **first**.
- **P1 — Attribution (who), method UNDECIDED.** Important but secondary to P0, and **deliberately not
  decided yet**. Two candidate mechanisms:
  - **`?ref=<name>` URL tag** — lightweight, no accounts. *Weakness the owner flagged:* it identifies the
    *link clicked*, not the *person* — can't tell a genuine user from the owner clicking, a return visit,
    or a forward ("we don't know when it's a user clicking").
  - **Account creation** — gives real per-user identity, distinguishes return visits, and **seeds Layer 2**
    (the persistent family profile needs identity anyway). Costs signup friction — in tension with the
    [[shareability-as-design-driver]] frictionless-forwardable-link goal. If accounts are near-term on the
    roadmap, they may make `?ref=` a throwaway.
  - **Decision is open** — tie it to the Layer 2 / accounts timing rather than building `?ref=` reflexively.

## Part 2 — Cost (from the Anthropic usage CSV, by token type)

The hypothesis is **confirmed, and stronger than expected.** Per-day, with the giveaway being **`output$`**
(≈$0 for the cache warmer, so it's the truest "we generated a real answer" signal):

| Date | Total | cache_read | cwrite_1h | no_cache | **output** | What it was |
|---|---|---|---|---|---|---|
| 06-09 | $4.42 | 0.11 | 4.26 | 0.00 | 0.05 | cold writes (settlement convo); warmer not on yet |
| 06-10 | $2.19 | 0.00 | 2.14 | 0.00 | 0.05 | one cold write (13mo voice convo) |
| 06-11 | $6.53 | 2.15 | 4.28 | 0.00 | 0.10 | **warmer turned ON 14:47** + the 6-11 test convos |
| 06-12 | **$15.25** | 5.26 | 0.00 | **9.71** | 0.28 | **golden / heavy-test run** (the big no_cache) |
| 06-13 | $7.25 | 5.07 | 2.18 | 0.00 | **0.00** | **pure warmer — zero real usage** |
| 06-14 | $5.23 | 5.23 | 0.00 | 0.00 | **0.00** | **pure warmer — zero real usage** |
| 06-15 | $9.53 | 4.91 | 4.62 | 0.00 | **0.00** | **pure warmer + cache churn — zero usage** |
| 06-16 | $9.48 | 4.55 | 4.82 | 0.01 | 0.08 | warmer + cache churn (deploys) + the Batten convo |
| **Window** | **$59.88** | 27.28 | 22.30 | 9.72 | **0.56** | — |

**The findings:**
1. **Real user-serving cost is pennies.** Total `output` across Jun 9–16 = **$0.56**. The busiest real-user day (06-16, Batten) generated **$0.08** of output. We are not paying meaningfully to serve users.
2. **The cache warmer is the dominant cost — and largely runs for nobody.** ~83% of the window ($49.60 of $59.88) is cache read+write. **06-13/14/15 had `output = $0.00`** — literally zero answers generated — yet cost **$7.25 / $5.23 / $9.53**. That's **~$22 over three days to keep the cache warm with no one using the product.**
3. **The expensive days aren't users.** The **$15 day (06-12) is a golden/heavy-test run** ($9.71 no_cache); the ~$9–10 days (15/16) are warmer + **cache churn from our own dev** (every data edit → regenerate → deploy changes the 212K prefix and forces a ~$2.12 cold rewrite). **06-03 = $28.25 = the confirmed full golden run** ([[golden-run-cost-forecasting]]).
4. **The pinger runs every ~30 min, not ~50.** A no-user day's cache_read ÷ $0.11/ping = ~46–48 pings/day ≈ every 30–31 min. (So the external cron is set tighter than the spec's "~50 min" target — worth loosening toward ~50 min to cut ~⅓ of the warm-read cost for free, still safely under the 60-min TTL.)

**Is this smart? Not at current volume — the warmer is net-negative.** It costs **~$5–9/day on** to avoid
cold writes that, at ~1–2 real sessions/day, would total only **~$2–4/day** anyway. The warmer's value
(snappy first response; absorbing scattered cold writes) only pays off at **higher concurrency** — many
users per hour. At beta trickle it's mostly overhead.

**Recommendations (cost lever = operational discipline, not per-answer cost):**
- **Treat the warmer as a beta-window tool, not always-on.** Turn it **on** when you push the URL after calls and expect a cluster of testers; **off** otherwise (the spec's default-off was right — it just got left on since 06-11). This alone removes the largest line item.
- **Loosen the cron-job.org interval toward ~50 min** (from ~30) — still under the 60-min TTL, ~⅓ less warm-read cost.
- **Batch dev/deploys** — each prompt/data change that redeploys invalidates the 212K cache and forces a ~$2.12 rewrite; the 06-15/16 churn is partly our own session work.
- **Golden runs are fine but visible** — a full suite is a ~$28 day; keep iterating on `--ids` subsets (already the practice) and reserve full runs for regression gates.
- **As real volume grows, revisit:** the warmer flips to *worth it* once enough concurrent users would otherwise each trigger cold writes. Watch `output$` as the real-usage signal — when it climbs from pennies toward dollars/day, the warmer's math improves.
