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

## Track A — Answer FORM — 📝 DRAFTED 2026-06-17 → [`answer_design_b2_a_proposal.md`](answer_design_b2_a_proposal.md) (Part A; awaiting owner review before wiring)

**Goal:** productionize answer *shape* per `answer_design.md` "Length, order & structure" + the format-patterns
catalogue, as prompt guidance the model applies *situationally* (not a rigid template). Each item below = a
prompt-rule candidate + the golden assertion that proves it + the keeper that exemplifies it.

| # | FORM rule | What good looks like | Golden check |
|---|---|---|---|
| A1 | **Comparison table when ≳3 comparable options** (programs × wait × income threshold × benefit × docs). Renders as markdown. | Gabe B.'s explicit table ask; `answer_design.md` table pattern | new scenario: a compare-several-programs query → assert a markdown table present; **dollars shown monthly** |
| A2 | **Monthly dollars**, not annual, wherever a figure is a person's income/benefit. | Chris C. ("$833/mo not $10k/yr"); keeper #2 states grant/bond as monthly-where-relevant | assert "/mo" framing on benefit figures; must-not bare annualized-only |
| A3 | **Deep link to the real source door**, oriented, last-verified date — don't reproduce the government. | Christine A. clearly-labelled hyperlinked titles; keeper #4 Fair Pass link | assert ≥1 real source URL on actionable items; hand-off, not reproduction |
| A4 | **Plain language first; gloss the unavoidable.** Default to plain words — *don't* surface our shorthand or bureaucratic phrasing. The exception is **proper nouns the caregiver will physically meet downstream** (program/agency names on the actual forms — DSO, ODSP, DTC): name them **in full once, then short-form** — "Developmental Services Ontario (DSO)" → "DSO" — so the term stops being opaque and they can recognize it at the next door. The gloss *removes* jargon, it doesn't add it. | Asset 4 ODSP handout; [[tone-language-habits]] plain-over-insider | assert avoidable jargon absent; unavoidable program names introduced in full on first use |
| A5 | **Worked example (monthly numbers)** for a counter-intuitive rule (ODSP earnings deduction, Passport fiscal-year). | Asset 4 "Sarah"; Asset 5 MAA | scenario with a commonly-misunderstood rule |
| A6 | **Form-of-help explicit** — cash-to-buy vs item-provided vs service. | Mike A. confusion; B1 payment-vs-service lens | assert the distinction is named where relevant |
| A7 | **Voice pass — broader tone sweep this round** (decided 2026-06-17). Kill the VC-4 **"honest"-framing tic** ("the honest answer," "I have to be straight") and the banned idioms in [[tone-language-habits]], *and* do a wider pass for caregiver-warm / direct / competent voice (not just the known tics). | keeper #5 defect to scrub; [[caregiver-warm-nurse-tone]] | universal banned-idiom guard already in harness; extend list; consider an LLM-judge tone criterion (F14 V2 #1) |

**Out of scope for A (already done / deferred):** length & progressive-disclosure (v0.7.4 — done); guided
next-step *tiles* (front-end / F18 — not a prompt change).

**Acceptance:** affected scenarios pass on Opus with **zero regressions** on the existing 31. Iterate cheap on the
affected scenarios only; reserve the full suite for the owner-gated regression gate.

---

## Track B — Discovery (pull + push)

**Architecture note (decided 2026-06-17 — read before B2).** Discovery is **NOT a deterministic
scenario→required-facts router we execute.** That's infeasible (open natural-language input can't be enumerated)
and undesirable (the situational judgment — *is this the right question, now?* — is exactly what the LLM is for).
B2's deliverable is **principles + heuristics + worked examples written into the prompt**, which the model reasons
over and still exercises judgment against. What makes this more than "write good prose": the **Layer 1 join graph
is the deterministic substrate** — *which fact gates which program* is data, not a vibe (74 `program_interactions`
+ 498 `program_requirement_evidence` joins, already in context). So the real shape is **deterministic data +
probabilistic reasoning over it.** Honest scope: we deliver *verifiably better* elicitation (pinned by the B3
multi-turn evals), not *provably correct* elicitation.

### B0 · Derive question priority from the join graph *(do first — feeds B1 + B2 + the income decision)* — ✅ DONE 2026-06-17 → [`question_priority_ranking.md`](question_priority_ranking.md)

Question priority should be **derived from the dependency structure, not hand-guessed.** Do a pass over the joins:
- **`program_interactions` (74):** `calculation_rule` ×22, `cascade` ×18, `exemption` ×10, `bypass` ×9,
  `re_verification_trigger` ×7, `evidence_reuse` ×6, `clawback` ×2.
- **`program_requirement_evidence` (498)** + **`requirements` (68, incl. 7 `financial`).**

**The ranking logic falls out of the graph:** a fact that gates a **`cascade` source** or a **`bypass`** ranks
highest, because answering it unlocks the most downstream — DTC heads an 18-deep cascade (RDSP/CDB/CDCP…), so "do
you have the DTC?" is P1 *because the graph says so*, not because we tagged it. DSO + its ODSP `bypass` is the same
shape. **Deliverable (committed — decided 2026-06-17): `notes/question_priority_ranking.md`** — a table of
elicitable facts (province, age, condition, DTC status, DSO status, income, …) each scored by **(a)** how many
programs' eligibility/amount it affects and **(b)** a boost for gating a `cascade`/`bypass` *source* (DTC's direct
gate-count understates it — it heads an 18-deep cascade). The judgment lives in the weighting (how much to boost a
cascade head; "gates *whether*" vs. "gates *how much*"), which is exactly why it's committed rather than left
implicit. First pass is a hand-built markdown table; if the derivation is later scripted from the CSVs it graduates
to a generated artifact. B1 checks the hand-drawn `question_map` P1/P2/P3 against this ranking; B2 uses it as the
question-priority order; it resolves the income decision (below).

**Income, specifically:** the graph shows income plays **two roles** — an **eligibility gate** (means-tested: ACSD
$76,920, CDCP $90k → tier-1, decides *whether*) and an **amount-sizing input** (`calculation_rule`: CDB phase-out,
ODSP → lower-priority, decides *how much*). So "is income ask-early?" = *how many high-value programs does it gate
(not merely size)?* — a countable output of this pass, not a standalone guess.

### B1 · Audit `question_map.md` against current Layer 1 *(after B0 — gates B2/B4)* — ✅ DONE 2026-06-17 → [`question_map_audit.md`](question_map_audit.md)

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
3. **Ask-early set — check against B0's derived ranking.** The candidate P1 cold-start set is **age (DOB), primary
   condition/diagnosis, province (the Ontario gate), and — tactfully — income.** Don't re-guess this: confirm it
   against the B0 gated-program-count ranking. Income's placement is **resolved by B0** (eligibility-gate role →
   ask-early; amount-sizing role → defer); if it earns ask-early, it's *framed gently* (Q9.1 wording, Gabe B.).
4. **Prune Layer-2-only items from the Layer-1 lens.** Category 10 (open-form personal context), communication
   prefs, "what's hardest" — valuable for Layer 2, but **not** Layer-1 elicitation. Mark which questions are
   *gate-bearing* (drive an answer now) vs *profile-enriching* (wait for F6), so the elicitation logic only reaches
   for the former.

**Deliverable:** an annotated pass over `question_map.md` (or a focused companion note) that yields **the
gate-bearing question set** B2 reasons over — bumped to current Layer 1, with new-program gaps filled.

### B2 · Define the elicitation logic *(the hard part — decisive minimal questioning)* — 📝 DRAFTED 2026-06-17 → [`answer_design_b2_a_proposal.md`](answer_design_b2_a_proposal.md) (Part B; drop-in prompt language, awaiting owner review before wiring)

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

**The STOP rule — three conviction bands + a stakes overlay (decided 2026-06-17).** Stop eliciting once you can
give a responsible answer to the highest-value applicable action; you don't need a complete profile, just enough
to name the *one next thing* without being wrong. *Caveat: LLMs don't emit calibrated probabilities — the
percentages below are **band labels**, not thresholds the model self-measures.*

| Conviction | Behavior | Shape |
|---|---|---|
| **High** (~confident it applies) | **Answer and stop.** | State it + the next step. |
| **Medium** (likely; one fact would confirm) | **Answer *with* a confirming question** — the highest-value band: it delivers value *and* elicits in one move (collapses push+pull). | *"From what you've told me, it looks like you'd qualify for the DTC. To be sure — roughly what was your income last year, and does your son have a formal diagnosis?"* |
| **Low** (can't responsibly say without X) | **Ask before answering** — the one gating fact, then answer. | One question, not an interrogation. |

**Stakes overlay:** conviction sets the band; *how bad it is to be wrong* raises the bar. Telling someone they
qualify when they don't is the validated trust-killer (the over-apply failure, Gabe B.), so a high-effort or
trust-sensitive claim should demand higher conviction before "answer and stop" (push it high→medium). A cheap,
reversible suggestion can stop at lower conviction. The concrete stop test stays: **the gating facts for the top
recommendation are known** (e.g. "what helps with TTC cost" + "on ODSP" → Fair Pass auto-eligibility answerable
*now*; don't first interrogate age/diagnosis). Everything else is held context, surfaced progressively.

**Question PRIORITY when you do ask** (which one, if several are missing): use **B0's join-derived ranking** —
the fact that gates the most / highest-value downstream (cascade/bypass sources rank highest). Age and condition
usually dominate (largest gated sets); province is a hard pre-gate (Ontario-only); income's rank is whatever B0
finds. Derived from the graph, not the hand-drawn question-map priorities.

**Push (proactivity) — the symmetric half:** after answering the literal question, surface
**applicable-but-unasked** benefits inferred from the situation — *without* tipping into over-listing the
inapplicable (the precision/proactivity reconciliation in `answer_design.md`). Canonical Layer-1 cases to encode:
- **CCC** — surface the Canada Caregiver Credit even when the literal question (DTC) doesn't "unlock" it, because
  it *applies* to a parent supporting an impaired dependent. **Decided 2026-06-17: test this proactive-credit
  framing, and reframe golden Test 3** so the must-have rewards *proactively surfacing an applicable credit*, not a
  false "DTC unlocks CCC" cascade (`answer_design.md` open question).
- **Assessment/documentation requirement** — when a user *names a condition*, proactively note the
  proof/assessment those programs require and ask if it's in hand (`req_autism_diagnosis` →
  `et_autism_diagnosis_letter` mandatory on OAP; 42/79 programs carry a proof requirement). Narrow to encode,
  data fully present — a strong quick-win.

**Output of B2:** the prompt-rule language for ask/answer/stop + the proactivity triggers, ready to wire and gate.

### B3 · Build multi-turn golden scenarios *(the one real dependency)* — ✅ DONE 2026-06-17 (plumbing; no model spend)

*Shipped: single-source `scripts/golden_scenarios.py` (runner imports it; `golden_test_scenarios.md` now
generated by `gen_scenarios_doc.py`, `--check` wired into CI); multi-turn threading in the runner + per-turn
grading in the grader; heuristic structural assertions (`max_questions`/`min_questions`/`must_not_reask`); Test 33
(Batten/POA 4-turn, seeded from `training_references.md` #3) + Test 34 (restraint/STOP-rule, 2-turn). Verified
bidirectionally on mock data; existing 1–32 grades unaffected. Remaining for B4: run on Opus (owner-gated) — these
two were authored before a known-good run, so expect calibration. The §B3 list below is the as-built spec.*

Discovery is inherently multi-turn; the harness is single-turn. **Pull a slice of F14 V2 forward.**

- **Harness change:** add **multi-turn scenario support** to `run_golden_tests.py` — a scenario is a *sequence* of
  user turns with per-turn assertions; the runner threads the conversation. (F14 V2 item #6.)
- **Resolve the single-source-of-truth debt as part of this (decided 2026-06-17 — do the upgrade this pass).**
  Scenarios currently live in *two* places (inline in `run_golden_tests.py` + prose in `golden_test_scenarios.md`);
  a batch of multi-turn scenarios worsens the dup. **Resolution: extract scenarios to a structured data object**
  (a dict/list in one module, or a JSON/YAML file). **The data object is the single source:** `run_golden_tests.py`
  *imports* it and `golden_test_scenarios.md` is *generated* from it — neither artifact is authored by hand, and the
  editorial "why this is hard" lives as a field on each scenario, not as test logic. Do this *before* authoring the
  multi-turn batch.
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
B0 join-graph priority ──> B1 question-map audit ──┐
                                                   ├──> B2 elicitation logic spec ──> B4 tune (gated)
B3 harness: multi-turn ────────────────────────────┘                                   ▲
   + single-source(data obj) +                                                          │
   structural asserts ─────────────────────────────────────────────────────────────────┘
A FORM rules ──────────────> (own gated validation; can run in parallel with B)
```

- **B0 before B1/B2** (priority is *derived* from the join graph; B1 checks the hand-drawn priorities against it,
  B2 uses it for question-priority, and it resolves the income decision).
- **B1 before B2** (need the current gate-bearing question set before writing the logic).
- **B3 harness before B4** (can't rigorously tune discovery without multi-turn evals).
- **A is largely independent of B** — can be built/validated in parallel; both gate on Opus runs, so batch the
  prompt edits to avoid repeated cold-cache rewrites ([[warmer-cost-discipline]]).
- **No accounts / Layer 2 / RAG dependency.** RAG is a cost/scale lever and could *hurt* answer-design breadth —
  keep it out of this work.

## Suggested first-session order

1. **B0 join-graph pass** (cheap, no model spend) — derive the fact-priority ranking + resolve income's placement.
2. **B1 audit** against B0's ranking — yields the gate-bearing question set; surfaces new-program gaps.
3. **B3 harness plumbing** (multi-turn support + single-source data-object extraction + the Batten seed scenario) —
   also no answer-model spend, just the runner.
4. **B2 spec + A FORM rules** drafted together (both are prompt-rule authoring; no spend).
5. **One gated Opus pass** validating A + B together on affected + full suite — batched to a single cold-cache hit.

## Decisions — resolved 2026-06-17 (owner)

1. **Income ask-early → resolved by B0, not a standalone call.** Income's placement is derived from the join graph:
   eligibility-gate role (ACSD/CDCP) → ask-early; amount-sizing role (CDB/ODSP `calculation_rule`) → defer. B0
   counts which dominates.
2. **Stop-rule → three conviction bands + a stakes overlay** (see B2 table): high → answer-and-stop; medium →
   answer-with-confirming-question (the high-value band); low → ask-first. Conviction sets the band; *cost of being
   wrong* raises the bar. Percentages are band labels, not model-measured thresholds.
3. **Single source of truth → extract scenarios to a structured data object** as the single source: the runner
   imports it and the doc is generated from it (neither artifact authored by hand). Do this upgrade *this pass*,
   before the multi-turn batch.
4. **Test 3 (CCC) → yes, test the proactive-credit framing** and reword the must-have to reward proactive surfacing,
   not a false DTC→CCC cascade.
5. **FORM voice pass → broader tone sweep this round**, on top of the "honest"-tic + banned-idiom scrub (A7).

## Deferred-with-a-recommendation (no owner decision needed now)
- **Structural-assertion vocabulary** for "asked exactly one question" / "didn't re-ask a given fact" /
  "answered without asking" — a build-time detail, not a strategic call. Build only the minimum the B3 scenarios
  need. The one latent fork (flag when hit, don't decide now): each structural check is either a **cheap
  deterministic heuristic** (count question marks, scan for a re-requested token) or an **LLM-judge** call (robust,
  but costs money; ties to F14 V2 #1). *Recommendation: start with heuristics, escalate to a judge only where a
  heuristic proves unreliable.*

---

## Provenance
Expanded from the 2026-06-17 seed. Decided content preserved: the three-category frame (2026-06-16), the
cold-start "why now" argument, the pull/push framing, the no-RAG/no-Layer-2 boundary. New in this kickoff: the
ask/answer/STOP decision framework (B2), the per-rule FORM table with golden checks (A), the B1 audit checklist,
the Batten-seeded multi-turn scenario spec (B3), sequencing, and the owner-decision list.
