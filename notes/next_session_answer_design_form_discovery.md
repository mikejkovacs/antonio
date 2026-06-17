# Answer design — FORM + ELICITATION/DISCOVERY (seed; expand into a full kickoff later)

*Status: SHORT seed, not the full prompt. The chunk **after** the fixes+thread-grouping session
([`next_session_fixes_and_thread_grouping.md`](next_session_fixes_and_thread_grouping.md)). Owner will
return to turn this into a detailed kickoff. Context: [[usage-review-first-learnings]],
[[answer-design-thread]], [`notes/answer_design.md`](answer_design.md).*

## Refinements after the 2026-06-17 session (fold into the kickoff)
*That session shipped the fixes + thread-grouping this seed was waiting on, plus more. The core approach
below is unchanged and correct; these adjust for what's now done + one scoping clarification.*

- **Sequencing met — this is now the IMMEDIATE next session.** The fixes+thread-grouping session is done
  (prompt **v0.7.4** + the thread-grouping fix, pushed). Thread-grouping is live (one-conversation-one-thread),
  so the multi-turn-analysis dependency below is **satisfied**.
- **§A FORM builds on v0.7.4 — don't redo length.** The length/progressive-disclosure piece is **DONE**:
  v0.7.4 added a landscape progressive-disclosure nudge (orient → one next thing → scannable rest → offer to
  expand) **with a correctness-floor carve-out** (RDSP grant/bond thresholds stay inline), on top of v0.7.1's
  lead-with-one-action + "surface the two gating facts early." FORM productionization **extends from there**
  (tables, URL strategy, jargon glosses, monthly dollars, tone) rather than re-treading length.
- **New asset — `training_references.md` (5 curated keepers, created this session).** Use as "what good looks
  like." The **Batten/POA 4-turn thread is a real example of multi-turn discovery done well** (DSO front door →
  capacity question → support-person → who) — **seed a §B3 multi-turn golden scenario directly from it.** The
  settlement + Calgary/Brazil keepers are FORM exemplars. *(Caveat: the Calgary/Brazil one carries the banned
  "honest" framing tic — scrub if reused.)*
- **Keep Layer-1 PROACTIVITY in scope — don't let it fall into the deferred bucket.** The frame defers
  CONTENT-SELECTION to Layer 2, but that is only the *personalized / persistent* "what to surface" (knowing the
  family across sessions). **In-session proactivity — surfacing applicable-but-unasked by reasoning from THIS
  conversation's situation (the canonical F7 CCC case, `answer_design.md`) — is pure Layer-1 answer behavior and
  is in scope NOW.** Frame ELICITATION/DISCOVERY as two-sided: *pull* (ask the right question; when to stop) AND
  *push* (proactively surface what they didn't know to ask). Only the persistent, profile-driven version waits
  for Layer 2.
- **Multi-turn harness (§B3): now tracked in F14 V2 (added to `roadmap.md` this session).** Also: golden
  scenarios currently live in TWO places (inline in `run_golden_tests.py` + prose in `golden_test_scenarios.md`);
  this session added Test 32 to both, and a batch of multi-turn scenarios will worsen that dup — resolve the
  single-source-of-truth (an existing F14 V2 item) as part of the multi-turn build. Harness is now at **31
  scenarios + calibrated assertions + a universal alpha-caveat guard**.
- **Minor:** the deferred VC-4 **"honest"-framing tic** (left for a voice pass) folds naturally into §A's
  voice/tone work.

## The frame (decided 2026-06-16)
Answer design has **three categories**; build the two Layer-1-only ones now, defer the third:
- **FORM** — voice, tables, URLs, length/progressive-disclosure, tone. *(Layer-1-only — now.)*
- **ELICITATION / DISCOVERY** — what to ask, when, how tactfully, and when to STOP. *(Layer-1-only — now.)*
- **CONTENT-SELECTION** — personalized "what to surface." *(Layer-2-gated — later.)*

Why now (counterintuitive but key): **because there's no persistence, in-session elicitation must be
excellent now** — every session is a cold start, so clumsy questioning is paid every time. Layer 2 later
just *saves* the map; the *skill* of asking is pure Layer-1 reasoning over the gates against what's known.

## What we need to do

### A. Answer FORM
- Productionize answer shape per `answer_design.md` "Length, order & structure" + the format-patterns
  catalogue (orient → one next thing → ordered rest; table when comparable; deep links; jargon glosses;
  worked examples; monthly dollars). Continuation of the F7 batch (overlaps the length fix already in the
  prior session). Routes through the golden harness (gated).

### B. ELICITATION / DISCOVERY
1. **Audit `question_map.md` against current Layer 1.** It's the existing "map of understanding" (~45
   questions, priorities, dependencies, what each unlocks in Layer 1) — drafted for the Layer 2 interview,
   but its core is Layer-1 elicitation logic. Layer 1 has changed since (new programs: March Break, BSWD,
   York Housing Stability; prior York/Halton/Peel/Toronto onboarding). Review: do the questions still map
   to current gates? Are there gates in new programs no question covers? Add/adjust questions.
2. **Define the elicitation logic** — which question to ask, in what order, **when to ask vs just answer,
   and when to STOP.** Deliverable = *decisive minimal questioning* (restraint), NOT an interrogation bot.
   Over-asking is the symmetric failure to over-dumping.
3. **Build multi-turn golden scenarios** — the one real dependency. Discovery is inherently multi-turn;
   the current harness is single-turn. Need scenarios that test "given partial info → asks the right next
   question; stops once it can answer." This pulls a slice of the **F14 harness V2** forward. (Eval
   dependency only — NOT an accounts/Layer-2 dependency.)
4. **Then build/tune** the elicitation behavior through that harness (gated, owner-approved Opus runs).

## Dependencies / sequencing
- **After** the fixes + thread-grouping session. Thread-grouping (clean one-conversation-one-thread) also
  helps multi-turn discovery analysis.
- Question-map audit **before** tuning elicitation; multi-turn eval **before** rigorous tuning.
- No accounts / Layer 2 / RAG dependency (RAG is a cost/scale lever and could *hurt* answer-design breadth
  — keep it out).

## Naming
`answer_design.md` calls this "discovery / question / progress / understanding-the-user design — name
TBD." Crystallize when picked up; lean **"discovery."**
