# Antonio V1 — go-to-market + learning plan (first draft)

**Status:** first-draft, 2026-06-25. The forward half of the V1 "where are we → go-to-market" review; the
current-state read is [`v1_state_of_play.md`](v1_state_of_play.md). Messaging/voice lives in
[`positioning.md`](positioning.md) — this doc is *audience + channels + the loop + the learning agenda*,
and links back rather than restating voice. **This is a propose→react→iterate draft, not a committed plan.**

**The premise (from the state-of-play):** V1's answer quality is validated in the wild. V1's job is to
**get real caregivers using it and LEARN before building Layer 2** — and the binding constraint is that we
**can't currently see who's using it or whether they came back.** So GTM and the learning agenda are the
same project: put it in front of the right people *through tagged channels* so usage becomes legible.

**Owner decisions locked (2026-06-25):** (1) audience = **widen to all family caregivers**; (2) ship the
**`?ref=` channel tag**; (3) this doc = `gtm_v1.md`.

---

## 1. Who — the first audience

**The wedge: family caregivers across the whole Ontario disability landscape — not just parents of young
children.** The fresh logs forced this: real users already include grandparents, siblings, aunts/uncles,
and **disabled people navigating their own situation**, with care receivers aged 6 → 54. The product serves
them well today; the GTM should claim them deliberately instead of inheriting the parent-of-child default.

**One audience, three entry moments** (the message flexes by moment — see §2):
- **Newly-diagnosed / orientation** — *still the dominant live shape.* "We just got a diagnosis, where do
  we start." Highest-volume front door; guard hardest against overwhelm.
- **Years-in, something-specific** — a denial, a transition (turning 18), a crisis (the divorce thread), or
  administering an active allocation (Passport). These want the edge case, not the landscape.
- **The self-advocate** — the disabled adult themselves, not a third party. Distinct voice need (you're not
  "caring for someone," you're living it). Newly visible; worth not erasing in the copy.

**Deliberately still in scope (don't drop in the widening):** Ontario only, care receiver ≤ 65
([[v1-ontario-only-scope]], [[v1-population-bounds]]). "Widen" = relationship + age-of-care-receiver +
self-advocacy, **not** geography or the 65+ retirement-interaction population.

**Who we are NOT targeting first (but who matter as channel — §3):** professionals and adjacents. They're
not the user; they're the *multiplier* who forwards the link. Keep them in the channel plan, out of the
audience definition.

---

## 2. Message — extend, don't restart

Anchored by positioning's spine: **speak to one person** ([[positioning-doc]]), caregiver-warm
([[caregiver-warm-nurse-tone]]), plain words ([[landscape-not-cobble]], [[tone-language-habits]]). The
widening adds **one job**: the message must let a grandparent, a sibling, a self-advocate, and a parent
each feel it's speaking to *them* — without diluting into "for everyone" (which reads as for no one).

**How to widen without diluting:** keep the voice singular-second-person, but **lead with the situation,
not the relationship.** "Caring for someone with a disability in Ontario — or living with one yourself" 
covers the set in one breath without listing roles. The product already does this in-answer (it asks
"is this for you, or someone you're caring for?" and adapts); the *front door* copy should match.

**The proven hook still holds** (positioning §8) — the $40–50K/yr gap, 1-in-8-claim, $30K+ left behind —
but state it at individual scale and as "as much as," never a guarantee ([[benefit-gap-individual-framing]]).
**Open question for the next pass:** does the hero line stay the dollar-gap, or does the *relief* framing
(stop holding it in your head) lead for the widened, often-exhausted audience? Candidates live in
positioning §8; pick and test.

**One new messaging asset the logs argue for:** a short line that names the broadened "who" explicitly —
because a sibling or a self-advocate currently has to *guess* the tool is for them. Draft in the next pass.

---

## 3. Channels — how this audience finds a forwardable link

V1 is a hosted link, no install ([[shareability-as-design-driver]]). The channel job is to get that link
into the hands of family caregivers — and the logs say the highest-yield path is **the people who already
touch many caregivers.**

**Lead with multipliers (warm, already in motion):**
- **The beta forwarders** — there's a live queue of people who said they'd forward (Chris C.'s colleagues,
  Lynn A.'s two named contacts, Mike A.'s sister, Sophie P.'s contacts; Leah B.'s "game changer / this
  would help the community"). *This is the cheapest, warmest channel and it's sitting un-actioned in
  [`user_feedback/_themes.md`](user_feedback/_themes.md) "Open follow-ups."* Send each a `?ref=`-tagged link
  (§4) — every forward becomes measurable.
- **Peer networks** — "other mothers and families," Facebook groups (named repeatedly as the real
  info channel). A forwardable link is built for exactly this. Self-serve, no webinar gate (Leah's "yet
  another webinar" complaint = our wedge).
- **Disease-specific orgs + professionals** — Muscular Dystrophy Canada-style orgs that already tell people
  to apply for DTC; school staff; the gov-funded free navigators. They forward to the caregiver; Antonio is
  the triage layer that routes (positioning §12 D22).

**Direct, smaller for now:** organic search / a simple shareable landing exist, but distribution at V1 is
**relationship-led and trickle**, by design — we want *learnable* volume, not a launch spike (cost note
below). Broad public launch waits on F3 freshness + F2 accounts.

**Cost discipline:** the cache warmer is net-negative at this volume — keep it **OFF**, flip `warmer:on`
only for a planned push window after sending links, `warmer:off` after ([[warmer-cost-discipline]]). Batch
prefix-changing deploys.

---

## 4. The learning agenda — what to learn, how to measure it without accounts

The whole point of V1. Framed as the three signals ([[mvp-validation-criteria]]), each as an explicit
question + what we **can** vs **can't** see today + the minimal unlock.

### What we can see today (Neon `turns`)
Per turn: `thread_id, turn_index, user/assistant text, model, prompt_version, token counts, stt_used`. So
we **can** read: query shapes, topics, locales mentioned, voice usage, multi-turn depth, answers (manual
quality review via `conversation-review`), sessions/day, turns/thread.

### What we can't see today
**Who** (identity), **return visits**, **whether they acted**, **whether they forwarded**, **real-vs-QA**.
This is the wall. The tile-click wave (Jun 24–25) being indistinguishable from owner QA is the proof.

### The unlock we're shipping: the `?ref=` tag
A per-channel/per-tester tag on the shared URL (`?ref=leahB`, `?ref=fbgroup-autism`, `?ref=internal`),
captured at session start, logged as a `ref` column on the turn. **App-only change, not golden-gated**
(touches the front end + the log write, not the served prompt or Layer 1 — confirm by construction). It buys:
- **Subtract owner QA** — tag self-tests `?ref=internal`. *This alone* makes every other number trustworthy,
  given today's QA-vs-real ambiguity.
- **Channel attribution** — which forward / which network / which org actually drives sessions. Turns §3
  from guesswork into measured.
- **Honest limit (owner-flagged):** it identifies the *link clicked*, not the *person* — can't separate a
  genuine new user from a return visit or the forwarder themselves clicking. Per-person identity + return
  visits stay an **F2/accounts** job. `?ref=` is the 80/20, not the whole thing.

**Second cheap unlock to confirm + log: share events.** F18 iteration 2 ships email-share + per-answer
Copy. **If a share/copy event is logged, forwarding becomes a direct Discovery+Trust signal** (a caregiver
forwarding *is* the signal we want — [[shareability-as-design-driver]]). Action: verify whether these
events hit Neon today; if not, logging them is the second-smallest high-value instrumentation after `?ref=`.

### The three questions

| Signal | The question | Measure without accounts |
|---|---|---|
| **Discovery** | Do real caregivers *find* it, and does it surface applicable-but-unknown benefits? | `?ref=`-attributed organic (non-`internal`) sessions over time; diversity of personas/locales in logs; manual false-positive check (surfacing something that *doesn't* apply = failure). |
| **Activation** | Do they actually *use* it — engage in depth, come back, act? | **Weakest-measured — the honest gap.** Proxies only without identity: multi-turn depth, uptake of the "want me to walk through X?" offer, voice usage, share/copy events. True return-visits need F2. **Name this as the thing V1 can least prove.** |
| **Trust** | Do they *believe* and act on it? | Forwards/shares (the strongest no-account proxy); qualitative endorsements (Leah's "game changer"); manual review for fabrication/over-promise; graceful-decline behavior. |

**The candid read:** V1 can prove **Discovery** and **Trust** reasonably well with `?ref=` + share logging +
manual review. It **cannot** prove **Activation** (return + real-world action) without identity — and that
is itself a finding: *if the Layer-2 decision hinges on proven Activation, the measurement gap, not the
product, is what gates it.* Decide whether `?ref=` + proxies are enough to commit to Layer 2, or whether a
minimal accounts step (F2) is the actual prerequisite. (Don't build `?ref=` *and* accounts reflexively —
tie the choice to this.)

---

## 5. The loop — cadence + success/kill signals

**The loop:** put it in front of caregivers (tagged) → capture usage (Neon + `?ref=` + share events) →
review on a cadence (`conversation-review`) → fix Layer 1 / answers where the logs expose a gap → repeat.

**Cadence:** a standing **weekly `conversation-review`** pass (it was ad-hoc and stale-by-9-days this time;
make it weekly while in the active push window). Each pass: catalogue → score D/A/T → split keepers vs
prompt/data fixes → log. Push links in deliberate **windows** (warmer on/off around them).

**Success signals (we're learning, keep going / move toward Layer 2):**
- Organic (`?ref` ≠ internal) sessions climbing week over week, across diverse personas/locales.
- Forwards/shares happening unprompted (a `?ref=` chain, or logged share events).
- Multi-turn depth + offer-uptake holding (the Activation proxy).
- The **Layer-2 pull surfacing organically** — users reaching for "fill once, know my family, tell me what
  changed" (Christine A. / Leah B. already voiced it). When real users *ask for* persistence, that's the
  green light to build it.

**Kill / pivot signals (something's wrong — stop and diagnose):**
- Volume is all `?ref=internal` — i.e. nobody but us. Distribution, not product, is failing → fix channels.
- Sessions are one-and-done with no depth, no forwards → Activation is genuinely absent (not just
  unmeasured) → the answer isn't creating enough pull; revisit answer-design/F7 before Layer 2.
- Manual review starts surfacing fabrications / over-promise / false positives → trust regression → freeze
  and fix (this window was clean; protect it).
- Repeated uncovered-locale drop-off (Wellington/Simcoe pattern) at volume → pull F4 forward.

**The V1 → Layer 2 gate (the decision V1 exists to inform):** start Layer 2 when *(a)* sustained organic
tagged volume across the widened audience, *(b)* Trust proven (forwards + clean review), and *(c)* the
Layer-2 pull is voiced by real users — **and** we've consciously decided whether proven Activation requires
the F2 accounts step first (per §4). Until then, keep the loop turning and keep Layer 1 trustworthy.

---

## 6. Concrete next actions (proposed, for owner sign-off)

1. **Action the warm forwarder queue** — send the `?ref=`-tagged link to the named contacts already waiting
   in [`user_feedback/_themes.md`](user_feedback/_themes.md) "Open follow-ups." (No build needed beyond the tag.)
2. **Ship `?ref=`** — app-only, tag self-tests `internal`. Confirm not golden-gated by construction.
3. **Confirm share-event logging** — check if F18 share/copy events reach Neon; log them if not.
4. **Make `conversation-review` weekly** during the push window; keep the warmer off between windows.
5. **Next planning pass:** the message work (§2) — hero-line choice + the widened-"who" line — and the
   channel sequencing (which forwarder first). Deliberately deferred here to avoid over-building.

---

## Related
- [`v1_state_of_play.md`](v1_state_of_play.md) — the current-state read this plan rests on.
- [`positioning.md`](positioning.md) — voice/messaging source (this doc defers all voice to it).
- [`roadmap.md`](roadmap.md) — F2 (accounts), F4 (geo), F7 (answer-design), F9 (shareability/attribution).
- Memory: [[mvp-validation-criteria]], [[shareability-as-design-driver]], [[usage-review-first-learnings]],
  [[antonio-wedge-and-longterm-roadmap]], [[warmer-cost-discipline]].
</content>
