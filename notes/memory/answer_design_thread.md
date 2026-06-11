---
name: answer-design-thread
description: "New strategic thread (2026-06-11): 'what makes a good answer' for our users. Problem is validated by early betas; answer QUALITY is now the open frontier. Living doc at notes/answer_design.md."
metadata: 
  node_type: memory
  type: project
  originSessionId: 2486f328-9bbf-4965-83c3-e9191ea5710f
---

After the first 3–4 beta calls, the **problem** is clearly validated and instantly legible — so the
sharpening focus shifts to **answer quality**: what a *good* Antonio answer looks like for someone
caring for a person with a disability.

**Living strategy doc: `notes/answer_design.md`.** Tracks the core tension (too long = overwhelming
vs too short = not valuable) and the dimensions to decide: length, level of detail, where to place
links (we can't do it all for them), and when an answer should be a narrative vs. a set of
instructions vs. a checkable task list vs. just *the one next thing*. Carries per-persona hypotheses
(caregiver = one-next-thing + checkable step; adjacent = forwardable/short; professional = source
links + checklist), v0 working principles, and an evidence log fed by calls + golden tests.

**Capture also flows through the beta calls:** `notes/beta_call_guide.md` now has an "On what makes a
good answer" `[Answer design]` question cluster in all three persona sheets (best asked while looking
at a real answer).

**PROACTIVITY PRINCIPLE (owner-stated 2026-06-11, core to Answer Design):** the goal is **not** to
answer only what was asked, and **not** precision for its own sake — it is to help the caregiver **gain
understanding and capture every benefit valuable to them, including ones they didn't know existed.**
Most people **don't know what they don't know**, so proactivity matters *more* than initially assumed.
Answer Design must get the model to **infer from the situation behind the question what else is
relevant** (not stay in the literal question's lane), and to *teach*. **Reconciles with the existing
"precision over volume / don't-over-apply" principle:** the dividing line is **applicability to this
person, not whether they asked** — *precision* = never surface the inapplicable; *proactivity* = always
surface the applicable-but-unrequested. The hard problem F7 must solve is doing the second without the first.

**Canonical case = CCC (from the 2026-06-11 LLM comparison, golden Test 3):** asked "what does DTC
unlock?", Antonio correctly *excluded* the Canada Caregiver Credit (CCC is modeled DTC-*independent*) —
literally precise, but CCC *applies* to the caregiver and they likely don't know it, so proactivity says
surface it anyway. **Not a data bug** (CCC + the independence rule are in Layer 1); the lever is answer
*behavior* (frozen v0.7 prompt → golden re-validation), and the golden Test-3 CCC must-have may itself
need rewording (it's not a DTC unlock). Confirm systematic across runs before tuning. Full writeup:
`notes/answer_design.md` (proactivity principle + CCC case) + `notes/llm_comparison.md`. Roadmap = F7.

**DISCOVERY / QUESTION DESIGN (owner-stated 2026-06-11, sibling of proactivity):** a good answer is
often **not one answer** — like a skilled caseworker, Antonio should ask, clarify, prod, and raise
things the user didn't know to consider. The hard muscle = knowing **when to ask a clarifying question
vs. when to just answer** (a 20-yr caseworker knows when a situation clearly means "do X" and when it
needs more questions). **Pairs with proactivity:** discovery *pulls* (ask), proactivity *pushes*
(surface unasked). Far more powerful in **Layer 2** (persistent profile + `question_map.md`; F6) but
start the muscle in **Layer 1**: ask the *one* question that would change the answer. This is also the
axis the single-turn LLM comparison couldn't test (discovery is inherently multi-turn). Affordance idea
logged: Gemini's shorter-answer-then-two-clickable-next-step-tiles ("where to from here?") — a UI lever
for guided progressive disclosure. Name TBD (discovery / question / progress / understanding design).
Full writeup in `notes/answer_design.md`.

**Important:** this informs **future** prompt tuning + the golden rubric — it is NOT a change to the
frozen v0.7 prompt now. Capture and decide first. Relates to [[reliability-over-polish]],
[[mvp-validation-criteria]] (Trust/precision), [[caregiver-warm-nurse-tone]], [[beta-calls-first-learnings]],
[[future-roadmap-doc]] (F7).
