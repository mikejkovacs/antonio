# Usage review — logged conversations through 2026-06-16

**Status:** product + cost review, written 2026-06-16. Source: Neon `turns` log via the
`conversation-review` skill (`npm run convos:list/show`). Window requested: Jun 9–16; the logged
threads bundle some earlier turns (Jun 4–5), so this covers **Jun 4–16**. Part 1 (product) is complete;
Part 2 (cost) awaits the owner's per-day dashboard figures. Connects to [`answer_design.md`](answer_design.md),
[`positioning.md`](positioning.md), [`user_feedback/_themes.md`](user_feedback/_themes.md),
[`cost_of_delivery.md`](cost_of_delivery.md).

## The headline caveat: most of this is insider testing, not organic users
5 threads, ~11 distinct exchanges, ~14 turns. The threads are **not clean per-user sessions** — they
bundle unrelated personas (one "thread" holds a 13-month-old, a 7yo, a 22yo, and a 12yo). Several
exchanges are clearly **owner/insider self-tests**, not unsolicited caregivers:
- The **7yo "what does DTC unlock" + $85k** exchange is golden **Test 3** almost verbatim.
- The **"Gabe" session** (Trisomy-13-mosaic + autism L3 + ADHD, Toronto) probes **province-move → abroad-move** edge cases — that's Gabe B. (your tester, now in Brazil) stress-testing scope, not a natural caregiver question.
- The 13-month-old / 22yo-TTC / 12yo-Trillium read like golden-style scenario probes.

So: **genuine external beta usage is thin-to-indistinguishable in the logs.** Whether that's because the
URL follow-ups haven't converted yet, or real users used it without distinctive markers, the honest read
is *we don't yet have much organic caregiver traffic to learn from.* That's the #1 thing to fix on the
usage side (and it directly shapes the cost picture — see Part 2).

The flip side: the **answers are consistently strong.** If these are mostly us testing, the product is
passing its own bar well.

## Catalogue (Jun 4–16)
| Date | 🎙 | Persona / topic | Locale | Likely | Quick read (D/A/T) |
|---|---|---|---|---|---|
| 06-04 | 🎙 | Hamilton 4yo severe nonverbal autism — full landscape | Hamilton ✓ | test | D✓ A✓ T✓ |
| 06-04 | | follow-up: "what is T2201, give me a numbered list" | — | test | A✓ (clean steps) |
| 06-05 | | Gabe — T13-mosaic+autism L3+ADHD; →Calgary →Brazil →back | Toronto ✓ | **Gabe test** | T✓✓ (scope handling) |
| 06-09 | | 8yo severe phys+mental, **medical-error settlement** — still entitled? | unstated | test? | D✓✓ A✓ T✓✓ |
| 06-10 | 🎙 | couple, **13-month-old**, rare genetic — whole landscape | unstated | test | D✓ A✓ T✓ |
| 06-11 | | 7yo autism, OAP-reg, $85k — "what does DTC unlock" (≈golden T3) | unstated | **owner test** | D✓ A✓ T✓ |
| 06-11 | | Toronto 22yo DD on ODSP — TTC cost help | Toronto ✓ | test | D✓ A✓ T✓ |
| 06-11 | | single parent ODSP, 12yo DTC-approved — Trillium? | unstated | test | D✓✓ A✓ T✓✓ |
| 06-11 | | "Jeff" 3yo autistic + trisomy 21 | unstated | test? | D✓ A✓ T✓ |
| 06-12 | 🎙 | Hamilton 4yo nonverbal autism + phys, **no formal dx yet** | Hamilton ✓ | test? | D✓ A✓ T✓ |
| 06-16 | 🎙 | **20yo Batten**, graduating → day programs → **POA** (4 turns) | unstated | real? (Leah/Neil?) | D✓ A✓✓ T✓✓ |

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

## Part 2 — Cost (awaiting dashboard figures)
**Structural read before the numbers:** the dashboard daily total mixes four streams, and only the first
scales with real users:
1. **User-serving turns** — what we want. Light here (~14 turns, much of it self-test; ~$1/answer per [[golden-run-cost-forecasting]]).
2. **Cache warmer** — on since Jun 11, ~$0.11/ping 24/7 ≈ a few $/day floor regardless of users.
3. **Golden-test / eval runs** — a full suite is ~$28–30 in a single day.
4. **Owner/Gabe dev testing** — most of the traffic above.

**Hypothesis to confirm against the dashboard:** the **$15 / $10 days are golden-run or heavy-test
days**, not user days; the **$2–$4 days are warmer-only (≈no users)**. If so, true per-user serving cost
is small and the lever as we scale is operational discipline (warmer on/off, keep big golden runs
deliberate), not per-answer cost. **→ Owner: paste the per-day Anthropic dashboard $ for Jun 9–16 and
I'll reconcile each day into these four buckets.**
