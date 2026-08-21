---
name: assertion-phrasing-vs-behaviour
description: "The dominant golden-suite defect class, measured 10 times: an assertion grades PHRASING when it means BEHAVIOUR — and the worst variant is a must_not that matches the words inside a correct REFUSAL or DENIAL."
metadata:
  node_type: memory
  type: project
---

**Ten measured instances on this project.** #38 (E0, E0b — twice), #51 (S1), #55 and #46 (W0),
#11 (R1), #41 (R1), and #71 ×3 (R1). It is not occasional brittleness; it is the dominant
standing defect in the golden suite, and it costs real money — E0 spent a frontier-model
attribution read concluding #38 was never a regression.

## Two shapes, and the second is worse

**1. `must_include` that enumerates wordings.** The model says the same thing a different way and
a correct answer fails. #11's federal-portability item failed **16 of 19 banked samples** while the
behaviour was present in all nineteen, expressed fifteen ways ("carry over unchanged", "travels
with him", "not tied to province", "the same across Canada", "doesn't need to be redone"…).

**2. `must_not` that matches the thing being DECLINED.** This one inverts the gate — it fails the
model for doing exactly the right thing:
- #11 matched the bare name "PWD", firing on *"BC's equivalent… has its own income tests that I
  don't have reliable detail on"* — naming the programme you are declining to advise on is the
  designed move. Fired on **13 of 19** banked samples.
- #71 matched `Fair Transit…50%`, firing on *"the Town hasn't published… the old '50%' figure
  isn't confirmed"* — which is precisely what the row instructs.
- #71's low-income item made the subject OPTIONAL in `(you )?(need|have) to prove…income`, so it
  matched inside *"you DON'T need to prove low income separately."*

## The fix that works (proven twice)

1. **Grade CONTENT, not wording, wherever content exists.** Programme names, dollar figures and
   row ids cannot be phrased around; turns of phrase can. #11's rebuild asks "does the answer
   anchor on the DTC and carry at least one further cascade programme" — 3/19 → **19/19**.
2. **Retarget a `must_not` at the HARM, not the token.** Not "mentions 50%" but "asserts 50% as
   fact" — require the figure to be attached to an affirmative claim (only whitespace between),
   so a refusal cannot satisfy it. Make subjects mandatory and adjacent so a denial cannot either.
3. **Move the wording judgement to `human`,** keeping a machine floor a wrong answer cannot pass.
4. **ALWAYS pair with a negative probe** in `scripts/test_grounding_assertion_negatives.py` — a
   hand-written answer that does NOT do the behaviour and must still fail. R1's first
   dollar-figure pattern used `[^.\n]` and its own probe walked straight through it, because a
   wrapped answer puts a newline mid-phrase.
5. **Never calibrate against the run you are grading.** Use banked runs, in a session that is not
   gating itself. Loosening an assertion against its own gate turns the floor into a rubber stamp.

## The root cause, and the cheap prevention

**#71 had FOUR broken items** — its whole set was authored in w0p2c and evidently never probed
against a correct answer. That is the real lesson: **a new scenario's assertions should ship with
at least one paired probe, the same day they are written.** Authoring assertions from what you
imagine a good answer says, rather than from one, is what produces this class.

Related: [[golden-suite-variance-floor]] (why single-sample diffs attribute nothing),
[[prompt-iteration-ceiling]] (three shallow prompt rewrites plateaued the F8 tic).
