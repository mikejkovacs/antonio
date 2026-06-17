# Answer design — FORM + DISCOVERY (kickoff)

*Status: **full kickoff** (expanded from the seed, 2026-06-17). This is the working plan for the answer-design
session that follows the fixes+thread-grouping session
([`next_session_fixes_and_thread_grouping.md`](next_session_fixes_and_thread_grouping.md)). Context:
[[usage-review-first-learnings]], [[answer-design-thread]], the strategy doc
[`notes/answer_design.md`](answer_design.md), the keepers in [`notes/training_references.md`](training_references.md),
and the elicitation source [`question_map.md`](../question_map.md). Roadmap home: **F7** (productionization) +
**F14 V2** (the multi-turn harness this pulls forward).*

---

## TL;DR — what this session does

Two Layer-1-only tracks, built now; a third deferred:

- **A · FORM** — productionize answer *shape* (tables, URL strategy, jargon glosses, monthly dollars, voice/tone).
  Builds on v0.7.4's progressive-disclosure work; **does not re-tread length**.
- **B · DISCOVERY** *(name crystallized — see Naming)* — the *pull/push* muscle: when to **ask** a clarifying
  question, which one, how tactfully, **when to STOP**, and the in-session **proactivity** that surfaces
  applicable-but-unasked benefits. Audit the question map → write the elicitation logic → build multi-turn golden
  scenarios → tune through the harness.
- **C · CONTENT-SELECTION** *(deferred — Layer-2/F6)* — *persistent, profile-driven* "what to surface across
  sessions." Only the cross-session version waits; in-session proactivity is in Track B, now.

Everything that touches the frozen **v0.7.4** prompt routes through the golden harness and is **owner-gated** on
real-model (Opus) runs (~$1/affected scenario; full suite ~$30 reserved for the regression gate).

---

## Naming — decided

Call the second track **Discovery**. (`answer_design.md` left it "discovery / question / progress /
understanding-the-user design — name TBD"; the seed leaned "discovery." Crystallized here.) It has two halves we
keep naming explicitly: **pull** (ask the right question; know when to stop) and **push** (proactively surface what
they didn't know to ask). Both reject "answer only the literal question."

---

## The frame (decided 2026-06-16, unchanged)

Answer design has three categories; build the two Layer-1-only ones now, defer the third:

| Category | Scope | When |
|---|---|---|
| **FORM** — voice, tables, URLs, length/disclosure, tone | Layer-1-only | **now (Track A)** |
| **DISCOVERY** — what to ask, when, how tactfully, when to STOP; + in-session proactivity | Layer-1-only | **now (Track B)** |
| **CONTENT-SELECTION** — *persistent, personalized* "what to surface" | Layer-2-gated | later (F6) |

**Why discovery must be excellent *now*, before persistence:** because there's no Layer 2, **every session is a
cold start** — clumsy questioning (or failing to ask the one gating question) is paid *every* time. Layer 2 later
just *saves* the map; the *skill* of asking is pure Layer-1 reasoning over program gates against what the user has
already said. The same cold-start logic makes in-session proactivity Layer-1 work: inferring applicable-but-unasked
benefits from *this conversation's* situation needs no stored profile.

---

## Where we're starting from (current state — don't redo)

- **Prompt is v0.7.4** (pushed). Already encodes: lead-with-one-action; "surface the two gating facts early";
  a **landscape progressive-disclosure nudge** (orient → one next thing → scannable rest → offer to expand) **with
  a correctness-floor carve-out** (RDSP grant/bond thresholds stay inline). → **FORM extends from here; length is
  DONE.**
- **Thread-grouping is live** (one-conversation-one-thread). → the multi-turn-analysis dependency is **satisfied**;
  future thread references are clean (older ones bundle personas — see the `training_references.md` caveat).
- **Harness:** `scripts/run_golden_tests.py` (runner) + `scripts/grade_golden_tests.py` (deterministic grader,
  `--ids` subset) + `scripts/golden_assertions.py` (must-include / must-not / `max_chars` + universal
  ID-leak/banned-idiom/alpha-caveat guards). **31 scenarios, single-turn.** Scenarios are **duplicated** inline in
  `run_golden_tests.py` and as prose in `golden_test_scenarios.md` — a known F14 V2 debt that the multi-turn batch
  will worsen (see B3).
- **`training_references.md`** — 5 curated keepers = "what good looks like." Map to the two tracks:
  - **FORM exemplars:** Trillium "don't apply" (#1, bidirectional value, clean), Settlement asset-reasoning (#2,
    proactivity + asset/income discipline + hand-offs), Toronto Fair Pass (#4, locale-grounded, right-sized).
  - **DISCOVERY exemplar:** **Batten/POA 4-turn thread (#3)** — the cleanest multi-turn discovery we have →
    **seed the first multi-turn golden scenario directly from it** (B3).
  - **Voice defect to scrub:** Calgary/Brazil (#5) carries the banned **"honest"-framing tic** (VC-4) — folds into
    Track A's voice pass; don't reuse the framing.

---

## Track A — Answer FORM

**Goal:** productionize answer *shape* per `answer_design.md` "Length, order & structure" + the format-patterns
catalogue, as prompt guidance the model applies *situationally* (not a rigid template). Each item below = a
prompt-rule candidate + the golden assertion that proves it + the keeper that exemplifies it.

| # | FORM rule | What good looks like | Golden check |
|---|---|---|---|
| A1 | **Comparison table when ≳3 comparable options** (programs × wait × income threshold × benefit × docs). Renders as markdown. | Gabe B.'s explicit table ask; `answer_design.md` table pattern | new scenario: a compare-several-programs query → assert a markdown table present; **dollars shown monthly** |
| A2 | **Monthly dollars**, not annual, wherever a figure is a person's income/benefit. | Chris C. ("$833/mo not $10k/yr"); keeper #2 states grant/bond as monthly-where-relevant | assert "/mo" framing on benefit figures; must-not bare annualized-only |
| A3 | **Deep link to the real source door**, oriented, last-verified date — don't reproduce the government. | Christine A. clearly-labelled hyperlinked titles; keeper #4 Fair Pass link | assert ≥1 real source URL on actionable items; hand-off, not reproduction |
| A4 | **Inline jargon gloss** for unavoidable terms of art (DSO, trustee, Person Managing Funds). | Asset 4 ODSP handout | spot-check scenarios that surface jargon |
| A5 | **Worked example (monthly numbers)** for a counter-intuitive rule (ODSP earnings deduction, Passport fiscal-year). | Asset 4 "Sarah"; Asset 5 MAA | scenario with a commonly-misunderstood rule |
| A6 | **Form-of-help explicit** — cash-to-buy vs item-provided vs service. | Mike A. confusion; B1 payment-vs-service lens | assert the distinction is named where relevant |
| A7 | **Voice pass** — kill the VC-4 **"honest"-framing tic** ("the honest answer," "I have to be straight") and the banned idioms in [[tone-language-habits]]; caregiver-warm, direct, competent. | keeper #5 defect to scrub | universal banned-idiom guard already in harness; extend list if needed |

**Out of scope for A (already done / deferred):** length & progressive-disclosure (v0.7.4 — done); guided
next-step *tiles* (front-end / F18 — not a prompt change).

**Acceptance:** affected scenarios pass on Opus with **zero regressions** on the existing 31. Iterate cheap on the
affected scenarios only; reserve the full suite for the owner-gated regression gate.

---

## Track B — Discovery (pull + push)

### B1 · Audit `question_map.md` against current Layer 1 *(do first — gates B2/B4)*

The map is **v0.1**, drafted for the **Layer-2 interview**, but its core — *which fact unlocks which program gate*
— **is** Layer-1 elicitation logic. It's ~45 questions across 10 categories, each tagged `priority / depends_on /
populates / unlocks / confidence / wording`. It has drifted since (new programs onboarded; Layer 1 grew to the
5-tier / ~94-program landscape).

**Audit checklist:**
1. **Coverage — new programs since v0.1.** For each gate in **March Break, BSWD, York Housing Stability** (and
   anything added during York/Halton/Peel/Toronto onboarding), is there a question that elicits the gating fact? If
   a gate has no question, **add one**. *(Verify the exact program list against live `data/*.csv` at audit time —
   don't trust this list cold.)*
2. **Correctness — do existing `unlocks` still map to live gates?** Spot-check the P1/P2 questions' `unlocks`
   against current program criteria (e.g. ACSD income threshold, ODSP asset limits, CDB figures) — flag stale
   numbers; the map is prose, the CSVs are truth.
3. **Ask-early set.** Confirm the P1 "ask in the first session" set is right for *Layer-1 cold-start* (not just the
   Layer-2 interview): **age (DOB), primary condition/diagnosis, province (the Ontario gate), and — tactfully —
   income.** Income gates many programs (ACSD, CDB phase-out, CDCP, OAP-funded assessment routing) so it likely
   earns ask-early status, *framed gently* (Q9.1 wording, Gabe B.). Decide whether income moves P2→P1-tactful.
4. **Prune Layer-2-only items from the Layer-1 lens.** Category 10 (open-form personal context), communication
   prefs, "what's hardest" — valuable for Layer 2, but **not** Layer-1 elicitation. Mark which questions are
   *gate-bearing* (drive an answer now) vs *profile-enriching* (wait for F6), so the elicitation logic only reaches
   for the former.

**Deliverable:** an annotated pass over `question_map.md` (or a focused companion note) that yields **the
gate-bearing question set** B2 reasons over — bumped to current Layer 1, with new-program gaps filled.

### B2 · Define the elicitation logic *(the hard part — decisive minimal questioning)*

Deliverable = a spec the prompt can encode: *which* question to ask, *in what order*, **when to ask vs. just
answer, and when to STOP.** The target is a **20-year caseworker's restraint** — ask the *one* question that
changes the answer, then answer — **not** an interrogation bot. **Over-asking is the symmetric failure to
over-dumping.** A first-draft framework to refine in-session:

**The ASK ⇄ ANSWER decision — ask a clarifying question only when *all* hold:**
1. **Materiality** — the missing fact would *materially change* the answer (flips eligibility, the recommended
   first action, or a dollar figure). If the answer is the same either way, **don't ask — answer**.
2. **Not inferable** — it can't be reasonably inferred from what's already said (or from the landscape). Don't ask
   what they've effectively told you.
3. **Not volunteered-elsewhere** — they didn't already give it in another phrasing.
4. **Tactful-able** — it can be asked warmly (income via the gentle Q9.1 framing, not a blunt demand).

If not all hold → **answer now**, and use **push/proactivity** to cover the branch ("if she's under 18, also
…"). Prefer *answer-with-a-conditional* over *ask* when the branch is cheap to state.

**The STOP rule — stop eliciting once you can give a responsible answer to the highest-value applicable action.**
You don't need a complete profile to answer well; you need enough to name the *one next thing* without being wrong.
Concretely: stop when the **gating facts for the top recommendation are known** (e.g. for "what helps with TTC
cost" + "on ODSP" → Fair Pass auto-eligibility is answerable *now*; don't first interrogate age/diagnosis). Keep
the rest as held context, surfaced progressively.

**Question PRIORITY when you do ask** (which one, if several are missing): ask the fact that **gates the most /
highest-value downstream reasoning** first — age and condition usually dominate (they gate the largest program
sets); province is a hard pre-gate (Ontario-only); income is high-value but tactful-second. This mirrors the
question-map P1 logic, re-justified for cold-start answering.

**Push (proactivity) — the symmetric half:** after answering the literal question, surface
**applicable-but-unasked** benefits inferred from the situation — *without* tipping into over-listing the
inapplicable (the precision/proactivity reconciliation in `answer_design.md`). Canonical Layer-1 cases to encode:
- **CCC** — surface the Canada Caregiver Credit even when the literal question (DTC) doesn't "unlock" it, because
  it *applies* to a parent supporting an impaired dependent (golden Test 3; the framing needs the rewrite noted in
  `answer_design.md` open questions).
- **Assessment/documentation requirement** — when a user *names a condition*, proactively note the
  proof/assessment those programs require and ask if it's in hand (`req_autism_diagnosis` →
  `et_autism_diagnosis_letter` mandatory on OAP; 42/79 programs carry a proof requirement). Narrow to encode,
  data fully present — a strong quick-win.

**Output of B2:** the prompt-rule language for ask/answer/stop + the proactivity triggers, ready to wire and gate.

### B3 · Build multi-turn golden scenarios *(the one real dependency)*

Discovery is inherently multi-turn; the harness is single-turn. **Pull a slice of F14 V2 forward.**

- **Harness change:** add **multi-turn scenario support** to `run_golden_tests.py` — a scenario is a *sequence* of
  user turns with per-turn assertions; the runner threads the conversation. (F14 V2 item #6.)
- **Resolve the single-source-of-truth debt as part of this** — scenarios currently live in *two* places (inline
  in `run_golden_tests.py` + prose in `golden_test_scenarios.md`); a batch of multi-turn scenarios worsens the dup.
  Pick one source and generate the other (F14 V2 item #3). Do this *before* authoring the batch.
- **Seed scenario — from the Batten/POA keeper (#3), all 4 turns:** Turn 0 (20-yo, Batten, into adult system,
  needs day programming) → assert DSO-as-front-door + Passport baseline auto-unlock + age-18 POA surfaced
  proactively + "capacity is a lawyer/assessor's call" boundary. Turn 1 ("he can still sign — free and clear?") →
  assert *gentle correction* (open window is *why* to set up POA now) + names the two POA documents + "doesn't take
  anything away from him." Turn 2 ("can someone go in with him?") → support expected/fine + the one-on-one
  validity-protection nuance. Turn 3 ("who — not his parents?") → corrects premise (*can* be a parent; only the
  named-attorney case needs care). **Assert across turns: decision-ownership held, procedural-vs-legal boundary
  held, DSO kept moving, next step offered each turn.**
- **Assertion type needed:** B2's stop/ask behavior needs **structural assertions** beyond substring — e.g. "asks
  exactly one clarifying question here" / "does NOT re-ask a fact already given" / "answers without asking when the
  gating fact is present." This is F14 V2 item #2 (structural/shape assertions) — build the minimum needed.
- **A few more multi-turn scenarios** covering: given partial info → asks the right next question; given complete
  info up front → answers in one shot (the restraint case — *don't* ask); a mid-thread fact that should *change*
  the recommendation.

### B4 · Tune the discovery behavior through the harness

Encode B2's ask/answer/stop + proactivity rules into the prompt; validate on the B3 multi-turn scenarios + the
existing 31; iterate cheap on affected scenarios on Opus; **owner-gated** full run as the regression gate. Zero
regressions on the existing suite is the floor.

---

## Sequencing (within this work)

```
B1 question-map audit ──┐
                        ├──> B2 elicitation logic spec ──> B4 tune (gated)
B3 harness: multi-turn ─┘                                   ▲
   + single-source +                                        │
   structural asserts ────────────────────────────────────┘
A FORM rules ──────────────> (own gated validation; can run in parallel with B)
```

- **B1 before B2** (need the current gate-bearing question set before writing the logic).
- **B3 harness before B4** (can't rigorously tune discovery without multi-turn evals).
- **A is largely independent of B** — can be built/validated in parallel; both gate on Opus runs, so batch the
  prompt edits to avoid repeated cold-cache rewrites ([[warmer-cost-discipline]]).
- **No accounts / Layer 2 / RAG dependency.** RAG is a cost/scale lever and could *hurt* answer-design breadth —
  keep it out of this work.

## Suggested first-session order

1. **B1 audit** (cheap, no model spend) — yields the gate-bearing question set; surfaces new-program gaps.
2. **B3 harness plumbing** (multi-turn support + single-source resolution + the Batten seed scenario) — also no
   answer-model spend, just the runner.
3. **B2 spec + A FORM rules** drafted together (both are prompt-rule authoring; no spend).
4. **One gated Opus pass** validating A + B together on affected + full suite — batched to a single cold-cache hit.

## Open decisions for the owner

1. **Income → ask-early?** Does income move to P1-tactful (asked early, gently) or stay P2 (surfaced only when a
   threshold bites)? Leaning *ask-early-tactful* per Gabe B., but it's a tone call.
2. **Stop-rule aggressiveness.** How eager to answer-without-asking vs. ask-one-first? The framework above leans
   *answer + conditional-branch*; confirm that's the right default (restraint over thoroughness).
3. **Single-source-of-truth format** for scenarios — make `run_golden_tests.py` the source and generate the doc,
   or vice-versa? (Resolve before the multi-turn batch.)
4. **Test 3 (CCC) reframing** — reword the must-have so it rewards *proactive surfacing* of an applicable credit,
   not a false "DTC unlocks CCC" cascade (`answer_design.md` open question).
5. **Scope of the FORM voice pass** — just the "honest"-tic + banned idioms, or a broader tone sweep this round?

---

## Provenance
Expanded from the 2026-06-17 seed. Decided content preserved: the three-category frame (2026-06-16), the
cold-start "why now" argument, the pull/push framing, the no-RAG/no-Layer-2 boundary. New in this kickoff: the
ask/answer/STOP decision framework (B2), the per-rule FORM table with golden checks (A), the B1 audit checklist,
the Batten-seeded multi-turn scenario spec (B3), sequencing, and the owner-decision list.
