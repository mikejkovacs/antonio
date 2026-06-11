# What makes a good answer — answer design

**Status:** living strategy doc, started 2026-06-11. The problem Antonio solves is validated and
instantly legible (first 3–4 beta calls). The open question now is **answer quality** — what a
*good* answer actually looks like for someone caring for a person with a disability. This doc is where
we accumulate evidence (beta calls + golden tests + use) into an answer spec. It informs future prompt
tuning and the golden rubric — it is **not** a change to the frozen v0.7 prompt today.

---

## The core tension

A good answer lives between two failure modes:
- **Too long → overwhelming.** A wall of programs/text buries a tired caregiver — the opposite of help.
- **Too short → not valuable.** A one-liner that doesn't actually move them forward.

The target is the *right amount, in the right shape, with the right hand-offs* — calibrated to who's
asking and what they can do next.

## The dimensions we're deciding *(open questions to resolve with evidence)*

1. **Length** — how much is too much; how little is too little.
2. **Level of detail** — how deep on each program before it's noise.
3. **Links** — where to hand the user a link to do it themselves (we can't do everything for them) vs.
   reproduce the steps in-line.
4. **Shape per moment** — when is the best answer:
   - a short **narrative** explanation,
   - a simple **set of instructions**,
   - a **checkable task list** they can tick off,
   - or just **the one next thing** to do?
5. **Confidence / sourcing** — how to show citations + last-verified dates so it's trustworthy without
   becoming cluttered ([[reliability-over-polish]]).

## Per-persona lens *(early hypothesis — confirm via calls)*

- **Caregiver** — likely wants **the one next thing** and a checkable step, not a survey of everything.
  Protect against overwhelm.
- **Adjacent** — answers need to be **forwardable**: short enough that the caregiver they send it to
  actually reads it.
- **Professional** — likely wants **source links + a checklist a family can follow**, and detail that
  earns trust; they'll judge it on usability in their work.

## Working principles *(v0 hypotheses — to refine, not yet decided)*

- **Lead with the one next thing.** Then let detail expand on request (progressive disclosure), rather
  than front-loading everything. *(Gabe B.: what won him was a measured, non-bombarding hand-off.)*
- **Money in monthly terms.** People on tight budgets think "$833/mo," not "$10k/yr." *(Chris C.)*
- **Be explicit about the *form* of help** — payment vs. service, cash-to-buy vs. item-provided — since
  that genuinely confuses people. *(Mike A.; the B1 payment-vs-service lens.)*
- **Hand off, don't impersonate the government.** Link to the real form/source rather than reproduce it;
  Antonio's job is to get them to the right door, well-oriented.
- **Precision over volume.** Don't over-list — surfacing something that doesn't apply erodes trust
  ([[mvp-validation-criteria]]; the don't-over-apply value, validated by Gabe B.).
- **Cite lightly.** Source + last-verified date present but not cluttering ([[reliability-over-polish]]).

## Evidence log *(grows with each call / test)*

- **Gabe B. (caregiver, pre-build):** don't bombard — measured, progressive hand-off; over-applying is
  real pain (precision matters); deep need is *specific-to-them* guidance ("their own book").
- **Chris C. (professional):** people think in **monthly** dollars; reacted well to natural-language
  describe-your-situation over a dropdown form.
- **Mike A. (adjacent):** confusion about the **form** of help (cash vs item) — answers should make it
  explicit.
- **Lynn A. (adjacent):** government forms/sites are painful even for the competent — a good answer
  should reduce that load, not echo it.

## Relationship to the prompt + golden tests

Answer design is *partly already encoded* in `alpha_system_prompt.md` (v0.7) and graded by the golden
tests (voice + correctness). This doc is the **explicit spec** behind that — as it firms up, it
becomes the rubric the golden tests check and the eventual fine-tune targets. **No prompt changes
today** — capture and decide first.

## Open questions
- What's the default answer length/shape, and what makes us deviate from it?
- How do we present a *task list* without it feeling like a burden (the thing caregivers are already
  drowning in)?
- How many programs is "enough" in one answer before we should split or sequence?
- How do links render so they help rather than scatter attention?
