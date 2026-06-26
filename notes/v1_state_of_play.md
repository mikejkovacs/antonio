# Antonio V1 — state of play (current-state synthesis)

**Status:** written 2026-06-25, as the front half of the V1 "where are we → go-to-market" review
(directive: `next_session_v1_gtm_review.md`). This is the *where we are* read; the forward plan lives in
[`gtm_v1.md`](gtm_v1.md). Grounded in: the roadmap, positioning, answer-design + themes docs, and a
**fresh pull of the Neon logs (Jun 16–25)** via the `conversation-review` skill — the
[`usage_review_2026-06-16.md`](usage_review_2026-06-16.md) snapshot was ~9 days stale.

---

## TL;DR

- **The product works.** Across ~12 conversations read in depth from the fresh window, answer quality is
  consistently excellent — no fabrications, the AD v1.1 / v0.9.1 behaviors are live and firing, tiles work,
  multi-turn discovery works. Layer 1 + the answer design is **demonstrably good enough to learn from in
  the wild.** The bottleneck is no longer "is the answer good" — it's **distribution and measurement.**
- **Volume jumped** ~5 logged threads (prior window) → **35 sessions in Jun 16–25.** Two shapes: a wave of
  **F18 starter-tile clicks** (Jun 24–25, verbatim tile text — likely owner QA) and a real spine of
  **organic free-text users** (specific towns, typos, messy detail).
- **Three things the fresh logs show that the stale snapshot didn't:** (1) **new caregiver relationships**
  — uncle, grandparent, sibling, and the **disabled person themselves** (not just parent-of-child);
  (2) **uncovered-locale demand is a live, recurring pattern** (Mount Forest/Wellington, Wasaga Beach/Simcoe)
  — F4 geographic expansion has real pull; (3) **F18 tiles shipped and the v0.9.1 + AD v1.1 work is
  validated in production**, not just in golden tests.
- **The one thing still broken: we cannot tell who is using it.** Single shared passphrase, nothing
  identifying logged. The attribution gap (F2) is now *more* acute because volume is up — most of the
  GTM learning agenda runs straight into it.

---

## 1. What V1 actually is right now

A shareable hosted link (no install, no account, single passphrase). A caregiver — or a disabled person,
or an adjacent — describes their situation in text or **voice**, and Antonio reasons over the federal +
Ontario-provincial disability landscape (Layer 1: **127 programs**, full federal/provincial + 5 local areas
— Hamilton, Toronto, Peel, Halton, York) and tells them what they may qualify for and what to do next.
Live prompt is **v0.9.1 = AD v1.1** (confirmed deployed by behavior in the logs, below). Plus the first
**F18 product surface**: empty-state starter tiles + per-answer Copy + recording/thinking indicators.

No Layer 2 (no persistent family profile). No retrieval (whole ~205K Layer 1 prefix sent each turn, 1h
cached). That's all fine for V1 — the point of V1 is to **learn before building Layer 2.**

---

## 2. What works (evidence-tied)

**The "awareness → orientation" moment lands — repeatedly.** The dominant live query is still
newly-diagnosed orientation, and the answer shape (orient → one next thing → the rest, ordered →
proactive surfacing) does exactly what the betas said was missing. Concrete:

- **Proactive surfacing of applicable-but-unasked benefits** fires every time: CCC surfaced as "this one
  is for *you*" in all three Jun-22 organic threads; RDSP/CDB cascade off DTC; the school IPRC/IEP path
  surfaced unprompted for the ADHD child.
- **Don't-over-apply (bidirectional value) is real and visible.** The $150k ADHD family was told plainly
  which programs phase out at their income ("I'm flagging these so you don't spend energy on applications
  that won't pay out"). The 54yo-brother answer flagged the RDSP age-49 window had closed. This is the
  trust-by-precision the positioning promises, happening live.
- **The AD v1.1 Value Preview works in the wild.** The Wasaga Beach thread (income $40k) produced the
  bucketed table (Money / Savings / Tax credits / Services) with the explicit *"the reason I'm not giving
  you one grand total is that these are different kinds of help… adding them together would overpromise."*
  Exactly as specced — motivate + inoculate against "magic button."
- **v0.9.1 opening-register fix is live.** Tiles open with situation-and-pivot ("With a new diagnosis,
  there's a whole system ahead of you — let's get you oriented"), never the banned emotional mirror.
- **Reliability under pressure.** Asked for a form it doesn't have ("get me the link to form ISP-3041"),
  it **refused to fabricate a link**, pointed to the Service Canada forms search, and offered the related
  ISP numbers it does know. No invented specifics anywhere in the read set.
- **Tiles need no prompt change — confirmed.** Thin-opener tiles ("Can you check we're not missing any
  benefits?", "I heard about a benefit — can we get it too?") produce the right shape: acknowledge → ask
  the 2–3 gating facts (who/age/where/diagnosis/income) → give the universal floor (DTC + CCC) → invite.
  The F18 bet held.
- **Multi-turn discovery → progressive personalization works.** Wasaga Beach (thin → +location/DTC/age →
  +income) and the 5-turn ADHD voice thread (DTC denial → review/objection routes → CCC vs METC →
  which-parent-claims) each sharpened correctly turn over turn, with appropriate "that's your accountant's
  / lawyer's call" humility.
- **Voice is still primary** on the longest, highest-stakes threads. Keep investing.

**Strongest single answer in the window:** the Toronto 48yo divorce/RDSP thread — a *disabled person*
working their own crisis (retainer due, facing a 3:1 RDSP holdback). Antonio corrected the holdback math,
surfaced interim-disbursements + litigation-loan as better-fit than a bank loan, and on "look harder at the
data" produced a genuinely deeper scan (inheritance trust, ODSP-as-single-filer, Housing Stabilization
Fund-on-ODSP). Expert-caseworker depth on a hard edge case. → training keeper.

---

## 3. What's missing / weak (each tied to evidence + a roadmap item)

- **We can't see who's using it (the binding constraint).** Single passphrase; logs carry no identifying
  field, and the fresh wave of verbatim tile-clicks is indistinguishable from owner QA. Every GTM learning
  question below collides with this. → **F2 / F9** (attribution); the lightweight `?ref=` tag is the
  cheap partial lever, accounts are the durable one.
- **Uncovered-locale demand is real and recurring.** Mount Forest (Wellington) and Wasaga Beach (Simcoe)
  both showed up as genuine organic users outside the 5 covered areas. Handled gracefully (name the DSO
  region + 211 + SmartStart, don't fabricate local specifics) — but it's a *capped* answer for those
  families. → **F4** geographic expansion has demonstrated pull, not just hypothesized pull.
- **The user base is wider than the positioning.** Live users include **uncle, grandparent, sibling, and
  the disabled adult themselves** — and care receivers who are *adults* (20, 22, 36, 48, 54). Positioning
  speaks almost entirely to "a parent of a child." The product *handles* the wider set well; the messaging
  hasn't caught up. (Themes doc already flagged caregivers-of-adults as underrepresented — the logs confirm
  it's now showing up.) → positioning / GTM segmentation.
- **Length tail persists on the richest answers.** The deepest answers (divorce thread, full-landscape
  replies) are long. They lead with the one next thing and the progressive-disclosure discriminator is
  live, but a tired first-time voice user still meets a wall on the deepest ones. Known tension; → **F7**
  (answer-design) + the honest-tic is a separate **F8** voice residual (~12%, the only open golden item).
- **No closed learning loop yet.** We read logs manually, by owner memory, after the fact. There's no
  cadence, no funnel, no signal that tells us "a real new caregiver found this, used it, came back, or
  forwarded it." That's the GTM job, not a product gap — but it's the gap that matters most for V1.

---

## 4. Who is actually showing up (vs who we thought)

Reconciled against the Discovery / Activation / Trust frame ([[mvp-validation-criteria]]):

| Dimension | What the fresh logs show |
|---|---|
| **Who** | Wider than "parent of a young child." Parents *plus* grandparent / uncle / sibling / **self-advocate (disabled person)**; care receivers span child → adult (6, 7, 13 → 20, 22, 36, 48, 54). |
| **Where** | Inside *and* outside coverage. Covered: Mississauga (Peel), Toronto. Uncovered + organic: Wellington, Simcoe. |
| **Shape** | Newly-diagnosed orientation still dominant; but also denial-recovery (DTC denied), crisis (divorce/cashflow), operational (administering Passport), and pure lookup ("what is ACSD?", "can u help with the DTC?"). |
| **Discovery** | ✓ Strong — applicable-but-unknown benefits surfaced in nearly every thread, no false positives spotted. |
| **Activation** | **Can't measure without identity.** We see a good next step *offered* every time; we cannot see if anyone acted or returned. |
| **Trust** | ✓ Strong in-thread (grounded, cites, declines gracefully, no fabrication). Whether it converts to real-world action is the unmeasured half. |

**The reconciliation:** Discovery and Trust are validated *in the answer*. **Activation is the open
question, and it's open precisely because we have no identity/return signal.** That points the entire V1
learning agenda at the measurement gap, not the answer-quality gap.

---

## 5. Read-through to the GTM + learning plan

The synthesis sets up three things the forward plan ([`gtm_v1.md`](gtm_v1.md)) has to answer:

1. **The answer is ready; distribution and measurement are the work.** Don't keep polishing Layer 1 to chase
   conviction — put it in front of real caregivers and instrument the loop.
2. **Measurement-without-accounts is the hard constraint.** What can Neon logs + share signals tell us, what
   can't they, and what is the minimal instrumentation (the `?ref=` tag is the lead candidate) that unlocks
   the most learning for the least build — as a *proposal*, since accounts/attribution is deferred F2.
3. **The audience is broader than the current positioning.** The GTM has to choose a specific first wedge
   audience deliberately (and decide how much to widen the message toward adult care receivers and
   self-advocates) rather than inherit the parent-of-child default.

---

## Appendix — fresh-log catalogue (Jun 16–25, read set)

*Attribution remains non-programmatic (single passphrase). "Likely real" = organic phrasing/typos/specific
town; "likely QA" = verbatim tile text, clustered, single-turn. Both indistinguishable in the data.*

| Date | 🎙 | Persona / topic | Locale | Likely | D/A/T read |
|---|---|---|---|---|---|
| 06-17 | 🎙 | ADHD son 7, $150k, DTC denied → CCC/METC (5 turns) | Mississauga/Port Credit ✓ | real | D✓ A✓ T✓✓ keeper |
| 06-18 | 🎙 | **Disabled self**, 48, divorce, RDSP holdback/litigation loan (3 turns) | Toronto ✓ | real | D✓✓ A✓ T✓✓ keeper |
| 06-22 | | 13yo nephew, cerebral palsy | Mount Forest / Wellington ✗ | real | D✓ A✓ T✓ |
| 06-22 | | **Sibling**, 54yo brother, "mentally disabled", community+financial | Mississauga ✓ | real | D✓ A✓ T✓ keeper |
| 06-22 | | **Grandparent**, 6yo grandson autism, sports+grants | Mississauga ✓ | real | D✓ A✓ T✓ keeper |
| 06-23 | | "can u help with the DTC?>" (short lookup) | — | real | D✓ A✓ T✓ |
| 06-23 | | Daughter 22, DTC retroactive for under-18 years | — | real | D✓ A✓ T✓✓ keeper |
| 06-23 | | "get me the link to form ISP-3041" (form it lacks) | — | real | T✓✓ (no fabrication) keeper |
| 06-24 | | "draft answers for a form" TILE (F15 guide-only) | — | QA | A✓ (held boundary) |
| 06-25 | | "missing any benefits?" → Wasaga Beach, 6yo autism, DTC, $40k (3 turns) | Wasaga Beach / Simcoe ✗ | real-ish | D✓ A✓ T✓ keeper (Value Preview) |
| 06-24/25 | | Starter-tile wave: diagnosis / turning-18 / heard-a-benefit / ODSP-safe / ACSD / ODSP-explain | — | QA | shape ✓ (tiles validated) |

**Keepers → [`training_references.md`](training_references.md):** the divorce/RDSP-holdback thread; the
ADHD DTC-denial → CCC-vs-METC progression; the daughter-22 retroactive-DTC explainer; the ISP-3041
no-fabrication decline; the Wasaga Beach Value-Preview turn; the sibling-54yo RDSP-age-window reasoning.
**No prompt/data fix surfaced in this window** — the only standing item is the F8 honest-tic voice residual
(already logged, golden-tracked). Notably cleaner than the Jun-16 window (which surfaced the Toronto→McMaster
slip + length + caveat issues, all since fixed).
</content>
</invoke>
