# Session Handoff Prompt — Voice Tuning

**Purpose:** Paste this verbatim as the opening message to start a fresh Claude session focused on alpha-voice tuning.

**Sequence:** Run THIS session first. Then run the local-data session (see `session_handoff_local_data.md`).

---

I'm continuing work on "Antonio" — a caregiver-navigation product for families
in Ontario caring for someone with severe lifelong disability. The project
lives at:

/Users/michaelkovacs/Library/Mobile Documents/com~apple~CloudDocs/Projects/Antonio

## Model

Use `claude-sonnet-4-6` for all alpha runtime testing in this session.
This is the project's default model and is already set in
`scripts/run_golden_tests.py` (MODEL constant on line 59). If the
exact alias fails on the API call, swap for the dated version
available in your Anthropic console (e.g.,
`claude-sonnet-4-6-20251015`). Pricing is the same as 4.5.

Note: The v0.1–v0.4 prompt iterations were tested against Sonnet 4.5.
Switching to 4.6 means a fresh baseline — 4.6 has better adherence to
structured prompts and may resolve some persistent v0.4 failure modes
without further prompt changes. Treat the first re-run in this session
as the 4.6 baseline; calibrate further work against that, not against
v0.4-on-4.5 results.

## Where we left off

Layer 1 is at schema v0.11 — 38 programs, 26 diagnoses, 52 multi-program
interaction rules, 55 requirements, 50 evidence types, 359 join rows. All
URLs verified live as of 2026-05-27.

The alpha system prompt is at v0.4. We ran 17 golden tests against
Claude Sonnet 4.5 four times (v0.1 → v0.4) and reached a clear ceiling
on prompt-only voice tuning. Shallow rules (banned phrases) landed
cleanly; deeper structural and discipline changes (full acronym
discipline, capacity-question-first pattern, arithmetic suppression)
did not stick despite explicit prompt language and worked examples.

The previous Claude session concluded that prompt-only iteration is
hitting diminishing returns and recommended two structural moves we
haven't tried:

**Move 1 — Few-shot examples in the system prompt.** Embed 2-3 complete
example responses in the target voice, so the model pattern-matches
on style rather than trying to follow enumerated rules. Models follow
prose examples more reliably than rules-lists.

**Move 2 — Style-guide prose, not a rules list.** Replace the current
~1200-token "Voice calibration" section (16 enumerated principles +
ban lists) with ~700 words of prose describing what the voice sounds
like, with rich examples woven in.

## This session's job

Tune the alpha voice using one or both of the structural moves above.
The current voice has identifiable failure modes (acronym slippage,
fear-inducing temporal framing, business metaphors, paternalistic
income language) that prompt rules have only partially fixed.

## Frameworks to draw from

These are bodies of practice from adjacent industries that have solved
related communication problems. Don't blindly copy them, but lean on
their structures and phrase libraries where they fit.

1. **Vital Talk** (anthonyback.com) — Anthony Back's work on how
   clinicians deliver hard news in palliative care. Has specific phrase
   libraries for "this is a difficult moment" without being saccharine.
2. **NURSE statements** — Name, Understand, Respect, Support, Explore.
   A framework for empathic responses without overdoing them. Useful
   for the moment-by-moment micro-decisions in a caregiver conversation.
3. **The Conversation Project** (theconversationproject.org) — helps
   families have difficult planning conversations. Their style guide
   is calibrated to avoid both bureaucratic and overly-emotional language.
4. **Atul Gawande's "Being Mortal"** — modeled the right voice for
   "competent professional acknowledging hard things." Worth reading
   chapter 6 specifically.
5. **Ask-Tell-Ask framework** — ask what the person knows, tell them
   what they need to know, ask what they understood. Maps well to
   our context.
6. **SPIKES protocol** (Setting, Perception, Invitation, Knowledge,
   Empathy, Strategy) — for delivering difficult information.
7. **Mental health chatbots** (Woebot, Wysa) — published research on
   tone calibration in adjacent territory.
8. **Disability community-specific resources:**
   - **Plan Institute** (plan.ca) — federally-funded; their published
     materials are an excellent voice match for what we're trying to do
   - **ARCH Disability Law Centre** publications — careful balance of
     legal accuracy and accessibility

## Key files to read before starting

- `alpha_system_prompt.md` — current v0.4 prompt. The "Voice calibration"
  section is the candidate for replacement/refactor.
- `golden_test_scenarios.md` — 17 tests with must-have / must-not lists.
- `golden_test_results.json` — most recent (v0.4 against Sonnet 4.5)
  full responses for all 17 tests. The verbatim responses for Tests
  3, 7, 13, 16 are the highest-signal for voice issues.
- `notes/layer_one_findings.md` — landscape context.
- `decline_language_map.md` — the six decline-language templates;
  voice in these is already well-calibrated and is a reference for the
  target tone.

## Memory references (these matter for voice)

In /Users/michaelkovacs/.claude/projects/-Users-michaelkovacs-Library-Mobile-Documents-com-apple-CloudDocs-Projects-Antonio/memory/:
- caregiver_warm_nurse_tone.md — the foundational tone direction
- reliability_over_polish.md — design less coach-feeling, more
  reliable-feeling
- people_problem_outcome_framing.md — structural framing pattern
- v1_population_bounds.md — Ontario + age ≤ 65 scope
- prompt_iteration_ceiling.md — context for why this session exists

## Specific known failure modes the new approach must address

From the v0.4 test results (against Sonnet 4.5), these patterns
persisted despite explicit prompt rules. Worth re-checking on 4.6
first before assuming all of them are still problems:

1. **Acronym slippage on most-common programs** (DTC, ODSP, DSO, CDB,
   CRA) — these weren't being spelled out at first use even though
   v0.4 has an explicit pre-send checklist.
2. **Capacity-question-first structural pattern didn't land** in Test 7
   (age-18 transition) despite a worked-example in v0.4 prompt.
3. **Local provider hallucination** — model surfacing specific phone
   numbers and organization names not in Layer 1. (The local data
   layer session that follows this one will address this at the root,
   but voice work should still discourage unanchored references.)
4. **Specific-dollar-arithmetic** despite worked-example guidance —
   the model wants to give caregivers a number when they ask "how much."
5. **Fear-inducing temporal framing** — "clock ticking" got banned and
   eliminated in v0.4, but the underlying drive to manufacture urgency
   may surface in other words.

## Suggested approach for this session

1. Read the v0.4 prompt + recent test responses (especially Test 7
   verbatim) to internalize the current state.
2. Run all 17 tests against `claude-sonnet-4-6` with the current v0.4
   prompt as the new baseline. Compare to v0.4-on-4.5 results to see
   what 4.6 already solves and what still needs work.
3. Decide between Move 1 (few-shot) and Move 2 (style-guide prose) — or
   both. Honest read: probably both.
4. If Move 1: pick 2-3 scenarios for embedded examples. Candidates:
   - The surgically-edited rare-genetic-disorder landscape response
     (a real caregiver found it very helpful — this is in the
     conversation history; may need to be reconstructed from the
     v0.2-era response in golden_test_results.json archives, or
     from the prior session transcript).
   - A short focused response (perhaps Test 4 ACSD threshold or
     Test 6 Trillium decline) for tight-and-precise voice.
   - A moderate-depth multi-hop response.
5. If Move 2: draft the prose Voice section, then run the 17 tests
   against the v0.5 prompt. Compare.
6. Iterate based on what lands. Don't over-iterate — set a clear
   stopping criterion (e.g., "15/17 tests pass with acronym discipline
   clean across the board").

## What NOT to do

- Don't expand Layer 1 in this session (that's the other session's job).
- Don't change schema, CSVs, or any data files. Voice work only.

## The output of this session should be

- An updated `alpha_system_prompt.md` (v0.5 or higher)
- 17-test re-run results against `claude-sonnet-4-6` showing
  measurable improvement on the persistent failure modes
- A brief writeup in `notes/voice_tuning_findings.md` documenting
  what worked, what didn't, and which framework / approach the v0.5
  voice draws from

## Hard constraints

- Model is `claude-sonnet-4-6` for all runtime testing.
- Tone is caregiver-warm (the knowledgeable nurse). Not coach. Not
  customer-service. Not clinical-detached. Not legal-disclaimer.
- All factual claims must remain anchored to Layer 1 data.
- The Ontario + age ≤ 65 scope still applies.
- Decline-language-map templates still govern out-of-scope handling.

Start by reading alpha_system_prompt.md, then dig into golden_test_results.json
for Tests 3, 7, 13, 16 verbatim to internalize the current voice. Then propose
your approach before making changes.
