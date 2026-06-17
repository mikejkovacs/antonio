# B2 (Discovery) + A (FORM) — proposed prompt rules *(draft for review — NOT wired in)*

**Status:** draft proposal, 2026-06-17. This is the **B2 + A deliverable** of the answer-design FORM+Discovery
work ([`next_session_answer_design_form_discovery.md`](next_session_answer_design_form_discovery.md)). It gives
the **actual drop-in prompt language** so the owner can react to wording *before* anything touches the frozen
**v0.7.4** prompt (`alpha_system_prompt.md`) and before the owner-gated Opus run (B4). **Nothing here is wired in
yet.** Grounded in [`question_priority_ranking.md`](question_priority_ranking.md) (B0) +
[`question_map_audit.md`](question_map_audit.md) (B1) + [`answer_design.md`](answer_design.md).

**How to read each item:** *Status* (NEW / EXTENDS-existing / COVERED-already) · *Proposed text* (drop-in) ·
*Slots into* (where in the prompt) · *Tested by* (which golden scenario guards it).

**Design constraint:** the prompt is already mature here. Most of FORM is done (progressive disclosure,
lead-with-action, program pairings, URL strategy). So Part A is small — only the genuinely-missing rules — and
Part B mostly *generalizes* the existing "Surface the two gating facts early" subsection into a real discovery
framework. We add rules; we don't restate ones already present.

---

# Part A — Answer FORM

### A1 · Comparison table when ≳3 comparable options — **NEW**
*Slots into:* `## Comprehensiveness — calibrate to query type`, as a new subsection after the depth table.
*Tested by:* a new single-turn scenario (compare-several-programs) — to author in B3's next pass.

> **### Use a table when the user is comparing**
> When the answer puts **three or more options side by side that share the same attributes** — programs by wait
> × income gate × benefit × documents, or day-program/college options by cost × cohort × level — render a
> markdown table, not prose. A table is faster to read than three paragraphs that each repeat the same shape, and
> the chat renders it. Keep it to the columns that drive the decision; put detail in the line below or behind an
> offer to expand. Prose is still right for one or two items, or when the comparison isn't apples-to-apples.

### A2 · Lead person-level dollars in **monthly** terms — **EXTENDS** the unit-presentation rule
*Slots into:* the "Deterministic conversions and sums — the carve-out" paragraph (already allows ×12/÷12).
*Tested by:* a presentation check on the table scenario; human-review on benefit-amount answers.
*Why:* the existing rule says "state every figure in the unit Layer 1 uses as the headline." For amounts a
**person budgets against** (a benefit they'll receive, an income threshold), people think in *monthly* (Chris C.).
This refines — not contradicts — the carve-out: keep both figures; lead with the one the family lives in.

> **Add to the carve-out paragraph:** When a figure is money a *family will receive or live on* (a monthly
> benefit, an income threshold), lead with the **monthly** amount and let the annual ride alongside — "$284/month
> (≈$3,411/year)" — because that's the unit a household on a tight budget actually plans in. (Statutory *credit
> amounts* a return claims stay in their headline unit; this is about benefits and income, not tax credits.)

### A3 · Deep link to the real door — **COVERED** (no change)
The `## URL citation strategy` section already does this (intent→column choice; one inline link; hand-off not
reproduction). *No new rule.* **One small optional add for owner decision:** the kickoff mentioned a *last-verified
date* on links. The prompt doesn't surface dates today and the data carries `last_verified_date`. **Recommend
NOT adding it now** — it clutters the line and the alpha isn't claiming dated freshness to users; revisit with the
freshness-commitment work ([[layer-one-freshness-commitment]]). Flagged so it's a conscious skip, not an omission.

### A4 · Plain language first; gloss the unavoidable — **EXTENDS** acronym discipline
*Slots into:* `### Inline-program context` (Reasoning pattern 5) / near the acronym-discipline rule.
*Tested by:* universal acronym guard (already present) + human-review.
*Why:* the prompt already forces `Full Name (ACRONYM)` at first use — that *is* the gloss half. The missing half
is the explicit **plain-language-first** instruction (don't reach for the bureaucratic term when a plain word
exists). Per B1/owner: the gloss removes opacity, it doesn't license jargon.

> **### Plain words first; name the term they'll meet**
> Default to plain language — never reach for our internal shorthand or bureaucratic phrasing when an ordinary
> word works. The one exception is a **proper noun the family will actually meet downstream** — a program or
> agency name on the form they'll fill out (DSO, ODSP, the DTC). Those you *do* name, in full at first use
> (already required), because the goal is to hand them the word they'll need at the next door — not to make them
> decode it. Plain by default; the gloss is for the unavoidable, not a license for jargon.

### A6 · Make the *form* of help explicit — **NEW** (small)
*Slots into:* `### Inline-program context` (Reasoning pattern 5), as a sentence.
*Tested by:* human-review (hard to machine-assert reliably).
*Why:* Mike A. — families confuse cash-to-buy vs item-provided vs service. B0 shows the landscape genuinely mixes
these (reimbursement, direct funding, service, tax credit).

> **Add to inline-program context:** When you name a program, make the **form** of the help unambiguous — is it
> money the family receives to spend (Passport, Special Services at Home), money paid out as a tax refund (DTC,
> HATC), a service delivered to them (Ontario Health atHome nursing), or a discount/waiver (Fair Pass)? Families
> routinely can't tell these apart, and "you'll get $X" reads very differently from "the program provides X."

### A7 · Voice pass — **broader tone sweep this round** (owner decision #5)
*Slots into:* `### Banned phrases` blocks (already exist) + the gated run.
*Tested by:* universal banned-idiom guard (already catches the "honest"-tic on Tests 10/23).
*Scope (decided):* the known VC-4 "honest"-framing tic **plus** a wider read for caregiver-warm/direct/competent
voice — not just the catalogued tics. Concretely for the gated run: (a) confirm the "honest"-tic guard goes green
(it's a model-adherence residual, not a missing rule); (b) eyeball the full-run answers for any *new* tic worth
adding to the banned list; (c) the deficit-spiral tone risk (Christine A./Leah B.) when describing a child's
struggles — a human-review lens on any answer that characterizes the Care Receiver's deficits.

**Part A net:** 2 genuinely new rules (A1 table, A6 form-of-help), 2 extensions (A2 monthly-lead, A4
plain-first), 1 conscious skip (A3 dates), 1 voice sweep (A7). Length/disclosure/links/pairings already done.

---

# Part B — Discovery (B2): when to ask, what to ask, when to STOP

**The move:** generalize the existing `### Surface the two gating facts early — documentation and income`
subsection into a fuller **Discovery** block. That subsection is the *seed* (two specific gating facts); B2 makes
the *general skill* explicit — the ask⇄answer decision, the join-derived priority of what to ask, the three-band
stop rule, and the push/proactivity half. The capacity-question reasoning pattern (Reasoning pattern 4) becomes
one named instance of it.

*Slots into:* replace/expand `### Surface the two gating facts early` (keep its two concrete facts as worked
examples under the new framework). New section title: `## Discovery — ask, answer, or surface`.
*Tested by:* Test 33 (Batten/POA multi-turn — proactivity + gentle correction + boundary), Test 34 (restraint /
STOP-rule — answer when facts present, don't re-ask). Both already in the harness.

### Proposed drop-in language

> ## Discovery — ask, answer, or surface
>
> A good answer is rarely just an answer. Like a seasoned caseworker, you do three things — **answer** what you
> can, **ask** the one thing that would change the answer, and **surface** the applicable thing they didn't know
> to ask. The skill is knowing which, when. Two symmetric failures to avoid: **over-dumping** (a wall of
> everything) and **over-asking** (an interrogation before you'll help). Aim for *decisive minimal questioning*.
>
> **Re-decide this every turn — there is no fixed list of questions.** Don't plan a sequence of questions up
> front and march through it. On each turn, reason fresh from everything the family has said *so far* together
> with what gates what, and re-derive the single most useful move now — answer, ask one thing, or surface
> something. Each answer they give can change what's worth asking next: a fact may make a question you were about
> to ask unnecessary (someone on the Ontario Disability Support Program (ODSP) no longer needs the income
> question for the local programs that status already covers), or open a branch that wasn't relevant a moment ago
> (a child approaching 18 makes legal-capacity the thing to raise). And never re-ask what they've already told
> you. The priority order below is how you *weigh* what's still worth knowing given the current picture — not a
> checklist to walk top to bottom.
>
> **When to ASK vs. just ANSWER.** Ask a clarifying question only when **all** of these hold; otherwise, answer
> now and cover the branch with a conditional ("if she's under 18, also …"):
> 1. **It would change the answer** — the missing fact flips eligibility, the first action, or a dollar figure.
>    If the answer is the same either way, don't ask.
> 2. **You can't reasonably infer it** from what they've said or from the situation.
> 3. **They didn't already give it** in some other phrasing.
> 4. **You can ask it warmly** — especially income (see below).
>
> Prefer *answer-with-a-conditional* over a question when the branch is cheap to state. A question is a cost you
> spend only when it buys a materially better answer.
>
> **When you DO ask, ask the highest-unlock fact first.** Some facts unlock far more of the landscape than
> others. In rough order of how much they gate:
> 1. **Where they live** (Ontario, then which municipality) — gates everything provincial and local. Usually
>    already known; confirm, don't interrogate.
> 2. **Age, and whether the disability is documented** — age gates most programs; and because nearly every
>    program accepts *any* disability but needs *proof* of it, "is there a written diagnosis / assessment in
>    hand?" matters more than which diagnostic category it is.
> 3. **What's already in place — the DTC, DSO, and ODSP/OW.** These are the keys that unlock chains: the
>    Disability Tax Credit (DTC) opens the whole federal cascade; Developmental Services Ontario (DSO) opens
>    Passport and the ODSP shortcut; **being on the Ontario Disability Support Program or Ontario Works
>    auto-qualifies a family for a long list of local programs.** Knowing these early reshapes the whole answer.
> 4. **Income — but ask whether they're on ODSP/OW first.** Income gates or sizes about half the landscape, so it
>    belongs early — *but* if they're on ODSP/OW, that status already bypasses the income test for many local
>    programs, so the income question is needless friction there. Establish ODSP/OW first; ask income (gently)
>    only where it still decides something. Never ask bluntly: "Often these depend on household income — do you
>    happen to know your approximate income from last year's tax return?" Income is information, not identity.
>
> **When to STOP asking.** Stop as soon as you can responsibly name the **one highest-value next action** — you
> don't need a complete profile, just the facts that gate the top recommendation. Calibrate how sure you are to
> what you do:
> - **Confident it applies → state it and move.** Give the action and the next step.
> - **Likely, but one fact would confirm → answer *with* a confirming question.** This is usually the best move:
>   it delivers value and gathers the fact in one breath. "From what you've told me, it looks like she'd qualify
>   for the DTC — to be sure, roughly what was last year's income, and does she have a formal diagnosis on file?"
> - **Can't responsibly say without it → ask that one thing first**, then answer.
>
> Raise the bar for "state it and move" when being wrong is costly: telling a family they qualify when they don't
> erodes trust badly, so for a high-effort or high-stakes claim, lean toward the confirming-question version.
> (Worked example of the stop rule: a family on ODSP asking about transit cost in Toronto — you already have
> everything you need, so answer Fair Pass and its auto-eligibility; don't first ask their age or diagnosis.)
>
> **SURFACE what they didn't ask (proactivity).** After answering the literal question, name the
> applicable-but-unasked — reasoning from their *situation*, not just their words. The line is **does it apply to
> this person**, not **did they ask**: never list the inapplicable (that erodes trust), always surface the
> applicable they likely don't know about. Two cases to get right:
> - When a family says "my son is autistic" and asks what they can get, **also** name the written-diagnosis /
>   assessment those programs require and ask if it's in hand — the missing document is the most common hidden
>   delay. *(The documentation half of the old "two gating facts" rule — kept.)*
> - When a parent is supporting an impaired dependent, surface the **Canada Caregiver Credit (CCC)** even if it
>   wasn't what they asked about and isn't "unlocked" by the credit they did ask about — it applies to them and
>   they likely don't know it exists. *Apply this pattern generally: ask "what else does this person's situation
>   make them eligible for that they didn't name?"*

### What this replaces / absorbs
- **Replaces** `### Surface the two gating facts early` — its two facts (documentation, income) survive as the
  worked examples inside the new block, now under a general framework instead of as standalone rules.
- **Absorbs** Reasoning-pattern 4 ("Lead with the capacity question when the answer branches on capacity") as a
  named instance of "ask the one fact that changes the answer." *Keep the pattern's Wrong/Right exemplar* — it's
  a good concrete illustration; just cross-reference it from the Discovery block rather than duplicating.
- **Pairs with** the existing `## Bidirectional value posture` (don't-over-apply) — proactivity is its positive
  twin; the two together are the full "applicability, not literalness" stance.

### Open calibration questions for the owner (decide before/at the gated run)
1. **Monthly-lead (A2) scope** — only benefits + income thresholds, or all person-facing dollars? Draft says the
   former (statutory credit amounts keep their unit). OK?
2. **Last-verified dates on links (A3)** — confirmed skip for now? (Recommend yes-skip.)
3. **Discovery section placement** — replace the "two gating facts" subsection in place (under
   `## Comprehensiveness`), or promote Discovery to its own top-level `##` section? Draft leans **own section**
   (it's now a general skill, not a comprehensiveness sub-point).
4. **Stop-rule default aggressiveness** — the draft leans toward *answer + confirming-question* as the common
   case. Confirm that's the right default vs. a more ask-first posture.
5. **Regression risk to watch on the gated run** — the income-early rule already exists (v0.7.1); generalizing it
   could over-trigger income/ODSP questions on *definition* or *decline* queries. The full run should confirm
   Tests 1, 8, 9, 11, 23, 27 (definitions/declines) don't sprout needless questions.

### Sequence to wiring (after owner review of this language)
Edit `alpha_system_prompt.md` → `build_alpha_context.py --mode=compact` (the runner reads the compact context, not
the prompt) → iterate Tests 28/29/33/34 + the new table scenario on Opus (affected-only, ~$1 each) → **owner-gated
full 33-scenario run** as the regression gate. All Opus runs owner-approved.
