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
6. **When to ask vs. answer (discovery).** When is the situation clear enough to answer directly, and
   when should the model ask a clarifying question first? The hardest judgment, and a discipline of its
   own — see *Discovery design* below.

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
- **Precision over volume — but precision means *applicability*, not *literal scope*.** Don't
  over-list things that **don't apply** — false positives erode trust ([[mvp-validation-criteria]]; the
  don't-over-apply value, validated by Gabe B.). This is **not** a reason to stay inside the literal
  question — see proactivity below. The line is *does it apply to this person*, not *did they ask*.
- **Proactivity over literal scope — help them learn what they don't know they don't know.** The goal
  is **not** to answer only what was asked; it is to help the caregiver gain *understanding* and capture
  *every benefit valuable to them, including ones they didn't know existed*. **Most people don't know
  what they don't know** — so inferring, from the situation behind the question, what *else* is relevant
  matters more than we first assumed. The model should reason from the user's circumstances (not just
  the literal question type) to surface **applicable-but-unasked** benefits, and to teach — the win is
  often the thing they learn they were entitled to, not the thing they asked about. **Reconciles with
  precision above:** *precision* = never surface the inapplicable; *proactivity* = always surface the
  applicable-but-unrequested. The hard part Answer Design must solve is doing the second without tipping
  into the first.
- **Discovery design — answer with a question when the situation is underdetermined.** *(Owner-stated
  2026-06-11. Working label: discovery / question / progress / understanding-the-user design — name TBD.)*
  A skilled caseworker doesn't take a situation and hand back one answer; it's a **back-and-forth** —
  clarifying, prodding, raising things the person didn't know to consider. Antonio needs the same muscle:
  knowing **when to ask vs. when to answer.** This is the hard part — a 20-year caseworker knows when a
  situation clearly means "do X" and when it needs more questions before any answer is responsible; that
  *judgment* is exactly what we have to build (it isn't an easy mental model). **Pairs with proactivity:**
  discovery *pulls* (ask to learn what's relevant), proactivity *pushes* (surface what they didn't know)
  — both reject "answer only the literal question." It gets far more powerful in **Layer 2** (persistent
  profile + the existing question-map artifact, `question_map.md` / schema "question map progress"; roadmap
  **F6**), but we can start building the muscle in **Layer 1**: ask the *one* clarifying question that
  would change the answer, instead of answering a question we don't yet understand. (Also: this is the
  axis the single-turn LLM comparison couldn't test — discovery is inherently multi-turn.)
- **Cite lightly.** Source + last-verified date present but not cluttering ([[reliability-over-polish]]).

## Evidence log *(grows with each call / test)*

- **Gabe B. (caregiver, pre-build):** don't bombard — measured, progressive hand-off; over-applying is
  real pain (precision matters); deep need is *specific-to-them* guidance ("their own book").
- **Gabe B. (caregiver, FIRST PRODUCT TEST, 2026-06-11 — caregiver *and* tech PM):** the first
  real hands-on test. **Validated:** not overwhelming, warm/considerate tone, good level of direction,
  actionable "most valuable quick-win thing to do now," and — notably — the **discovery muscle worked**:
  given partial info ("trisomy 13 + autism") it *asked for age* before answering (one shot when he gave
  everything upfront). **Gaps (all answer-behavior):** (1) **missed the assessment/documentation
  requirement** — said "my son is autistic," it never asked if he has the diagnosis/psychoed assessment
  these programs mandate *(see the second canonical proactivity case below)*; (2) **income** should be a
  tactful early question, not surfaced only as a mid-answer threshold; (3) **wait times** must be
  unmistakably clear to set expectations; (4) wants **non-text formats** (a table: programs × wait ×
  income threshold × benefits × docs). Tension: (1)–(3) push *longer*, against his own "not overwhelming"
  (and his "too verbose sometimes / I like things short and to the point" — a stated personal proclivity)
  → resolve via progressive disclosure / table, not more text. Full notes:
  `notes/user_feedback/2026-06-01_caregiver_GabeB.md`.
- **The assessment-requirement case (2026-06-11, Gabe product test) — 2nd canonical proactivity case:**
  user states a condition ("my son is autistic"); the answer should proactively note the
  **documentation/assessment** those programs require and ask if it's in hand. **Confirmed a behavior
  gap, not data:** `req_autism_diagnosis` → `et_autism_diagnosis_letter` is `mandatory, primary` on
  OAP-Core & OAP-Foundational (+ `et_psychoed_assessment`); 42/79 programs carry a proof/assessment
  requirement. **Cleaner than the CCC case** — purely behavior, data fully present, and *narrow to
  encode* (when a condition is named, surface the evidence requirement + ask), so a strong quick-win
  tuning candidate (golden scenario first).
- **Chris C. (professional):** people think in **monthly** dollars; reacted well to natural-language
  describe-your-situation over a dropdown form.
- **Mike A. (adjacent):** confusion about the **form** of help (cash vs item) — answers should make it
  explicit.
- **Lynn A. (adjacent):** government forms/sites are painful even for the competent — a good answer
  should reduce that load, not echo it.
- **Sophie P. (professional, York Region school board, 18 yrs) — the task-list-overwhelm failure mode,
  witnessed:** well-meaning school staff hand a stressed parent the full to-do list and *"you can see
  them glaze over."* The single strongest case yet for **don't dump the list — lead with the one next
  thing, progressive disclosure.** Directly informs the "task list without feeling like a burden" open
  question below and the don't-bombard principle. *(2026-06-12 call;
  `notes/user_feedback/2026-06-12_professional_SophieP.md`.)*
- **Christine A. (caregiver, son 6, autism) — 2026-06-15:** pushed **proactivity** hard (surface what
  changes on a move / age transition — she'd learned things *reactively* and too late), reinforcing the
  proactivity principle. Wants a **fill-once living source of truth** (Layer 2). Two answer-design asks:
  (1) **draft the free-form answers** ("tell me where your child struggles") *for* the parent, knowing
  the child — with **tone chosen to avoid the deficit negative-spiral** (a real emotional harm; see
  positioning §9); (2) **clear, clickable next steps** (hyperlinked titles where she knows exactly why
  she's clicking). *(`notes/user_feedback/2026-06-15_caregiver_ChristineA.md`.)*
- **Leah B. (caregiver, son 20, Batten disease) — 2026-06-15:** a concrete **document-generation** ask
  — *generate a handoff / onboarding brief for a new government care worker* (those workers change and
  move; the family is the only constant) = JTBD E2, on the help-maturity ladder. Reinforces **free-form
  generation** (extends Christine's) and **proactivity** (she may *underuse* a benefit — "March of
  Dimes" / HVMP — for lack of clarity; the system should surface it). A 3rd voice on the deficit
  "worst day" tone problem. *(`notes/user_feedback/2026-06-15_caregiver_LeahB.md`.)*
- **LLM comparison — the CCC case (2026-06-11, golden Test 3):** asked *"what does DTC unlock?"*,
  Antonio correctly **excluded** the Canada Caregiver Credit — CCC is modeled as DTC-*independent*
  (`int_ccc_eligibility_independent_of_dtc`), so the omission was *literally precise*. But CCC genuinely
  **applies** to this caregiver (a parent supporting an impaired dependent) and they likely don't know
  it exists — so under **proactivity it should have been surfaced** ("you can also claim this, regardless
  of DTC"). The generic LLMs *did* surface it (helpful) but implied DTC gated it (mild imprecision).
  **Lesson: literal-scope precision cost the user an applicable, valuable, likely-unknown benefit — the
  exact failure proactivity must fix.** This is the canonical case to resolve in F7. *(Not a data bug —
  CCC + the independence rule are both in Layer 1; the lever is answer behavior, which touches the
  frozen v0.7 prompt → needs golden re-validation. Confirm it's systematic across runs before tuning.)*
- **Gemini guided-tiles affordance (2026-06-11, from the LLM comparison):** on one answer Gemini gave a
  **shorter, truncated reply and then offered two clickable next-step tiles** — roughly "Where would you
  like to go from here?" with tile A ("Understand the Disability Tax Credit") and tile B (another topic).
  A concrete **UI affordance for discovery + progressive disclosure** — guided next-steps instead of a
  wall of text, and a lightweight way to *ask* the user where to go without a full clarifying question.
  Worth considering for Answer Design (and it doubles as the "lead with the one next thing, expand on
  request" principle made tangible). *(Not now — logged; it's also a front-end question.)*

## Relationship to the prompt + golden tests

Answer design is *partly already encoded* in `alpha_system_prompt.md` (v0.7) and graded by the golden
tests (voice + correctness). This doc is the **explicit spec** behind that — as it firms up, it
becomes the rubric the golden tests check and the eventual fine-tune targets. **No prompt changes
today** — capture and decide first.

## Open questions
- **Proactivity mechanism:** how does the model *infer* applicable-but-unasked benefits from a user's
  situation — reasoning from circumstances rather than staying in the literal question's lane — *without*
  tipping into over-listing the inapplicable? The CCC case is the test. (Candidate levers: prompt
  guidance to reason "what else does this person's situation make them eligible for?"; using
  `program_interactions` notes flagged "important to surface"; a golden-rubric criterion that rewards
  surfacing applicable-but-unrequested benefits.)
- Does the golden **Test 3 must-have** for CCC need rewording — it currently lists CCC under a "what
  does DTC unlock" question, but CCC isn't unlocked by DTC; the *real* intent is "surface this applicable
  caregiver credit proactively." Fix the framing so the test rewards proactivity, not a false cascade.
- **Discovery: when to ask vs. answer?** What signals in a query mean "ask a clarifying question first"
  vs. "answer directly"? How do we build the caseworker's when-to-probe judgment — and what's the *one*
  question most worth asking in a given situation — without turning every answer into an interrogation?
- **Discovery affordance:** should answers offer guided next-step options (e.g. tappable tiles, à la the
  Gemini example) as a lightweight way to ask "where to from here?" and drive progressive disclosure?
  *(Later — front-end question.)*
- **Core upfront questions — which, and how tactfully?** Income gates many programs, so it likely
  belongs alongside age/condition as an early question — but framed gently: *"Often these benefits
  relate to your income — do you know your approximate income from last year's tax return?"*, never a
  blunt "what's your income?" *(Gabe B.)* Which other facts earn "ask-early" status?
- **Surfacing evidence/documentation requirements.** When a user names a condition, should the answer
  proactively flag the proof/assessment the relevant programs require (and ask if they have it)? The
  data supports it (42/79 programs); the open part is doing it *briefly* without overwhelming. *(Gabe B.;
  2nd canonical proactivity case.)*
- **Wait-time expectation-setting.** How prominent should waits be, and how do we phrase the qualitative
  ones we have ("5+ years") vs. honestly flag where we have no number? *(Gabe B.)* Sharper, regional
  expectations may come later from external caseload data (ODSP / social-assistance by CMSM/DSSAB) —
  roadmap **F5**, not now.
- **Non-text formats (tables).** A long text block overwhelms some people even when well-written; a
  table (programs × wait × income threshold × benefits × docs) may convey more, faster. The app renders
  markdown, so tables are feasible via the answer itself — when should an answer go tabular vs. prose?
  *(Gabe B.; sibling of the Gemini guided-tiles affordance.)*
- What's the default answer length/shape, and what makes us deviate from it?
- How do we present a *task list* without it feeling like a burden (the thing caregivers are already
  drowning in)?
- How many programs is "enough" in one answer before we should split or sequence?
- How do links render so they help rather than scatter attention? *(Christine A. valued clearly-labelled
  hyperlinked titles — she knew exactly why she was clicking.)*
- **Free-form generation + its tone.** Should Antonio *draft* the open-ended narrative answers forms
  demand ("describe how your child struggles"), given it knows the family? If so, the **tone is
  load-bearing**: deficit-accurate enough for funding, without forcing the parent to dwell in the
  negative spiral (Christine A.). The drafting itself sits on the help-maturity ladder (populate forms);
  the *tone judgment* is squarely answer-design. The same capability extends to **handoff / onboarding
  documents** generated from the family profile (e.g. briefing a new government care worker — Leah B.).
