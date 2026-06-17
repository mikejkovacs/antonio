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

### A1 · Comparison table when the answer is **grid-shaped** — **NEW**
*Slots into:* `## Comprehensiveness — calibrate to query type`, as a new subsection after the depth table.
*Tested by:* a new single-turn scenario (compare-several-programs) — to author in B3's next pass.
*Refined 2026-06-17 (owner):* the trigger is **grid-shaped-ness, not an option count** — two options across
four or five decision dimensions (e.g. school-board vs. private psychoed assessment by cost × wait × who-can-use-it
× quality) is as table-worthy as five options across two. The model reasons the decision-relevant columns in the
moment; the rule must also tell it to handle **ragged data** honestly (Layer 1 coverage isn't uniform —
wait-times especially are often qualitative or absent).

> **### Use a table when the answer is a grid**
> When the answer compares **multiple things across multiple shared attributes** — so that prose would force the
> reader to hold a matrix in their head — render a markdown table, not paragraphs (the chat renders it). This is
> about *shape*, not a count: five programs by wait × income gate × benefit, or just two options across cost ×
> wait × who-qualifies × what-you-get, both earn a table. Pick the columns the **decision actually turns on** —
> not every field you hold; extra columns make a table its own wall. If a cell is unknown for one option, write
> "not specified" — never invent a value to complete the grid (the anchoring discipline holds inside tables too).
> Prose is still right for a single item, or when the things aren't genuinely comparable on shared axes.

### A2 · State each figure in the unit the family **experiences** it in — **EXTENDS** the unit-presentation rule
*Slots into:* the "Deterministic conversions and sums — the carve-out" paragraph (already allows ×12/÷12).
*Tested by:* a presentation check on the table scenario; human-review on benefit-amount answers.
*Reframed 2026-06-17 (owner):* the earlier draft said "lead monthly," which is wrong the way "always metric" is
wrong — people use the unit they actually reference (someone says "I'm 6'2", not 187 cm; "I make ~$85K", not a
monthly figure). The right rule is **match the unit to how the benefit is delivered/experienced**, which gives
three buckets, not one:
- **Recurring monthly payments** (ODSP, Canada Disability Benefit, CDB-child — actual monthly cheques) → **monthly**.
- **Annual allocations / grants** (Passport $5,500/yr, Enhanced Respite $4,130/yr, RDSP grant) → **annual** —
  monthly would *mislead* (it's a yearly pot you draw down, not a monthly stream).
- **Income thresholds** → **annual** (nobody knows their monthly income number; they know "~$85K/year").

*Math safety:* this largely sidesteps arithmetic — monthly-paid benefits are mostly **already stored monthly** in
Layer 1 (quote, don't compute), and annual things stay annual. The rare conversion needed is a ÷12/×12 on a
**fixed** statutory figure, which the existing carve-out already sanctions; converting a *phased/estimated*
amount (a post-phase-out benefit) to monthly stays **banned**. The robust long-term fix (store every figure in its
experienced unit so the model never computes) is logged as a future data-side item under roadmap **F1** (retrieval).

> **Add to the carve-out paragraph:** State every dollar figure in the unit the family actually experiences it in.
> A benefit paid as a **monthly** cheque (ODSP, the Canada Disability Benefit) leads with the monthly amount; an
> **annual** allocation or grant (Passport, Enhanced Respite, the RDSP grant) stays annual — don't divide a yearly
> pot into a monthly figure it isn't paid as. **Income thresholds stay annual** — that's the number a family
> knows. Where a conversion genuinely helps, let the second unit ride alongside ("$284/month (≈$3,411/year)") —
> but only for fixed figures (the ÷12/×12 carve-out); never convert a phased or estimated amount.

### A3 · Deep link to the real door — **COVERED** (no change)
The `## URL citation strategy` section already does this — *when to link vs not* is specified ("When to skip the
URL": link when there's an **actionable next step toward a specific door** — apply / how-much / who-to-call; skip
on a **decline**, a **context-only mention**, or when the user **just wanted a name**; default one inline link,
two when genuinely two programs). *No new rule.* **Last-verified date on links — conscious skip (owner-confirmed
2026-06-17):** the data carries `last_verified_date` and we know it internally; we don't surface it to users now
and won't until the refresh cadence lets us serve dated freshness confidently ([[layer-one-freshness-commitment]]).
**Future item (logged, not now):** an end-of-answer "everything in one place" link **recap** — *only* for long
landscape answers, for re-findability. The current rule's "never a source list at the end" stays right for
short/medium answers (a link wall scatters attention; Christine A. valued knowing *why* she clicks each inline
link). No user has asked; revisit if a long-landscape re-findability need surfaces.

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
> don't need a complete profile, just the facts that gate the top recommendation. Then choose how to deliver it by
> how sure you are *of this particular situation* — there is no default move; reason it from what's in front of you:
> - **Confident it genuinely applies → state it and move.** Give the action and the next step.
> - **Likely, but one fact would confirm → answer *with* a confirming question** — deliver the value and gather the
>   fact in one breath: "From what you've told me, it looks like she'd qualify for the DTC — to be sure, roughly
>   what was last year's income, and does she have a formal diagnosis on file?"
> - **Can't responsibly say without it → ask that one thing first**, then answer.
>
> **When you're not sure which, lean toward asking or confirming, not toward a bare answer.** A fast answer that
> turns out wrong is the quickest way to erode trust — telling a family they qualify when they don't is worse than
> taking one more beat to confirm. So reserve "state it and move" for genuine confidence; the higher the effort or
> stakes of acting on it, the more a confirming question earns its place. (A question also compounds: once the
> persistent profile exists, a fact asked once is kept, so the cost of asking amortizes over every future answer.)
> (Worked example: a family on ODSP asking about transit cost in Toronto — you already have everything you need,
> so answer Fair Pass and its auto-eligibility; don't first ask their age or diagnosis.)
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

### Calibration decisions — RESOLVED 2026-06-17 (owner)
1. **Figure units (A2)** → **match the unit the family experiences it in**, not a blanket "monthly": monthly-paid
   benefits → monthly; annual allocations/grants → annual; income thresholds → annual. (Reframed above.)
2. **Last-verified dates on links (A3)** → **skip for now** (revisit with the freshness cadence).
3. **Discovery section placement** → **its own top-level `##` section** (it's a general skill now, not a
   comprehensiveness sub-point).
4. **Stop-rule** → **no default move; reason the band from the situation.** When unsure, lean toward
   asking/confirming over a bare answer (a fast wrong answer erodes trust; a question compounds once persistence
   exists). (Revised above — the earlier "answer+confirm as the common case" framing is dropped per the
   bespoke-at-scale principle.)
5. **Regression risk to watch on the gated run** (still open — a *watch* item, not a decision) — the income-early
   rule already exists (v0.7.1); generalizing it could over-trigger income/ODSP questions on *definition* or
   *decline* queries. The full run should confirm Tests 1, 8, 9, 11, 23, 27 don't sprout needless questions.

### Sequence to wiring (after owner review of this language)
Edit `alpha_system_prompt.md` → `build_alpha_context.py --mode=compact` (the runner reads the compact context, not
the prompt) → iterate Tests 28/29/33/34 + the new table scenario on Opus (affected-only, ~$1 each) → **owner-gated
full 33-scenario run** as the regression gate. All Opus runs owner-approved.
