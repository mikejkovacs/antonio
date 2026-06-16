# V1 Brief — Internal

**Status:** Synthesis of design decisions to date. Source-of-truth for what V1 is, what it does, what's deliberately out, and what's owed before build begins. Updated as decisions evolve.

---

## What this is

A caregiver-navigation product for families in Ontario caring for someone with severe lifelong disability. Helps the caregiver understand where they stand across the landscape of federal and Ontario provincial benefits and supports, what's coming, and what their next concrete action is. Operationally, it is an AI-assisted assistant grounded in a structured data model of the landscape. Conversationally, it is a calm, competent presence that knows the family and the landscape.

---

## The bounded population

Caregivers of a person who has required full, ongoing care since childhood or early adulthood, and will continue to. The cared-for person is not geriatric and not in temporary decline. Diagnosis is a variable to track but not the organising axis: non-verbal autism, intellectual disability, severe cerebral palsy, FASD, progressive neuromuscular conditions all qualify.

The caregiver is the focus. Improving caregiver capacity propagates to the dependent person. The product is operational and informational, not clinical or direct-care.

**Geographic constraint:** V1 (and likely several subsequent versions) serves Ontario residents only. The Layer 1 data model is Ontario provincial + federal Canadian programs. Other provinces are deliberately deferred.

---

## The problem worth solving

The Ontario disability landscape has 16+ active programs spanning federal and provincial jurisdictions. Each has its own eligibility rules, evidence requirements, application processes, deadlines, and renewal cycles. A family with a developmentally-disabled dependant may interact with 8-12 of these simultaneously. The interactions cascade: Disability-Tax-Credit approval unlocks five federal programs; Development Services Ontario (DSO) eligibility unlocks the entire provincial adult-side. A single well-routed psychoeducational assessment can satisfy disability-proof requirements across DSO, ODSP (via bypass), Passport, OAP, and IEP — but only if the family knows to ask for it that way.

The information is in principle public for families. In practice, it is fragmented across dozens of government pages, scattered in caregiver Facebook groups, and held in the heads of a small number of specialist practitioners. Families spend hundreds of hours assembling a partial picture, miss benefits they qualify for, miss deadlines that lapse their existing benefits, and arrive at major transitions (the 16-21 child-to-adult-system shift, especially) without paperwork that should have been in place.

Additionally, Families don't just miss things — they live with the constant background anxiety of not knowing what they're missing. *Am I doing this right? Am I going to miss something? What don't I know?* Delivering well-founded confidence — the grounded sense that nothing is being left on the table — is itself a substantial part of the value proposition, distinct from the answers themselves.

The candidate problem is **cross-program lifetime benefits navigation**, anchored at high-stakes moments. (The wedge being developed in exploration is around the psychoeducational assessment — the single most leveraged piece of clinical paperwork)

---

## Why this is possible now

Historically, navigating a bureaucratic landscape this complex required either an expert helper (paid case management, advocacy organisations, specialised lawyers) or self-education on the scale of a full-time job. Both options miss most of the population: paid help is unaffordable for the lower-income end, and self-education is impossible for the most overwhelmed caregivers.

Technology has shifted what's possible. A structured data model of the landscape combined with an LLM-powered conversational interface lets the system reason about *each family's specific situation* against the *same underlying knowledge*. This is bespoke-at-scale: the same backend serves every family with answers tuned to their actual circumstances, without per-family human labour. The economic structure that historically made this domain unservable at scale (low per-customer revenue × high per-customer effort) inverts when the per-customer effort approaches zero.

This is not a claim that AI solves everything; it claims that AI removes the labour bottleneck that previously made personalised navigation impossible to deliver economically. Reliability still has to be designed for. Trust still has to be earned. The data still has to be dependable.

---

## What V1 does

V1's capability set is the smallest thing that delivers real value to a real family and clears the trust bar. It serves the following caregiver jobs:

- **A1** — "I don't even know what I don't know" (newly diagnosed orientation)
- **A2** — Preparing for the 16-21 transition (concrete deadlines, will not use "transition" language)
- **A3** — Catch-up ("I've been told for years I should apply for DTC")
- **B1** — Renewals and deadlines awareness
- **B2** — Peer-discovery ("I heard about something — can I claim that too?")
- **C1** — Actual state changes ("we just moved" / "we got the DSO letter")
- **D1** — Cascade questions ("if I get DTC, what unlocks") — answerable from Layer 1 alone, deterministically

Operationally, V1 maintains a persistent understanding of the family (structured Layer 2 + open-form context), it surfaces where they stand across the landscape in a calm visible-state home view, answers questions in conversation when asked, captures updates with explicit confirmation, and proactively flags upcoming deadlines and newly-unlocked eligibilities. It does not lecture, does not present long task lists, does not push action, and only raises items when something warrants it.

---

## What V1 explicitly does NOT do

**Deferred to V2:**
- State-change hypotheticals ("what if my income drops $20K", "what if we moved to Sudbury") — requires sandboxed-state reasoning engine, not free from Layer 1
- Appeals procedural advice ("can we appeal this DTC denial; what's the process") — requires Layer 1 extension to model appeal processes per program

**Permanently out:**
- Clinical or medical decisions of any kind
- Direct care (no PSW marketplace, no scheduling, no hiring help)
- Therapy delivery (informational pointers only; never the therapy itself)
- Workforce-shortage problems (real, large, NOT addressable by software)
- Financial or legal advice requiring licensed professionals (refers; never replaces)
- Outcome prediction ("will this work", "should we appeal")
- Non-Ontario users (Ontario provincial + federal only)

The product's posture on out-of-scope topics is *productive handoff*: name what we can't help with, refer to the right kind of professional, offer to capture what the professional said back into the family's profile.

---

## The data architecture

Three persistent artifacts plus a runtime.

**Layer 1 — `schema.md` Tables 1-6, `data/*.csv`.** The landscape. 16 programs, 31 requirements, 35 evidence types, 185 join rows. Federal + Ontario provincial. Carries `acquisition_model` (entitlement / discretionary_allocation / gateway), age gates, diagnostic gates, means-testing structure, cascade relationships (gateway_program_id, is_enrollment_artifact). Reviewed against authoritative sources on a quarterly cadence plus event-driven triggers. Same data for every family.

**Layer 2 — `schema.md` Tables 7-13.** Per-family state. Persons, care_receivers, caregivers, relationships, professionals, evidence (specific instances of Evidence Types with state machines: not_yet_acquired / in_progress / on_file / expired / superseded), enrollments (state machines: not_applied / preparing / applied / approved_active / approved_waitlisted / rejected / etc.). Plus three cross-cutting elements: persistent profile (open-form context document, the "what makes the system feel like it knows the family" layer), conversation log (audit history of what the system said when), question-map progress tracking (state per question per user — enables progressive interview). Every Layer 2 row carries confidence, source, last_verified_at, and is_hypothetical (reserved for V2). Currently drafted as v0.7 hypothesis; awaits caregiver validation.

**Question map — `question_map.md`.** Hand-curated dependency tree of what the system asks the caregiver. ~45 questions across 10 categories with priority (P1-P4), dependencies, what each populates in Layer 2, what each unlocks in Layer 1, and caregiver-warm wording. Drives the progressive interview. The model consumes the map; it does not generate it. Auditable and improvable as an explicit artifact.

**Runtime — the interview path and the reasoning engine.** Behaviour rather than a static file. Progressive-by-default interview that traverses the question map adaptively, weaving questions into conversation when natural and surfacing them in structured form when not. Live computation of derivations (eligibility, cascades) over Layer 1 + Layer 2; no stored derivations. Logged explanations of derivations at the moment they're narrated to the user.

---

## The interaction model

**Hybrid: home view as default landing, chat as a mode within it.**

The home view is a status surface — small, stable, glanceable, reassurance-shaped rather than task-shaped. For each relevant program, a calm indicator of state (Receiving / In process / Available / Action needed / Ineligible-collapsed). Most weeks the surface is quiet. When there's something that genuinely needs the caregiver's attention, it surfaces — sparingly. A "one thing this week" prominence at the top when applicable; honest "all clear" when not.

The chat is invokable from anywhere. It answers anything the home view shows, plus the things the home view doesn't (ad-hoc questions, updates, exploration). It can be driven by text or voice — voice is a first-class input mode, not secondary. The chat is grounded against Layer 1 + Layer 2; factual claims cite the underlying data with light visual indicators in addition to calibrated language.

Memory is global across threads. Threads exist for conversation organisation; the underlying family profile is shared. The system never guesses memory — if it doesn't recall, it says so and offers to be reminded.

State-mutating actions (updates to Layer 2) require explicit confirmation: "I just got the DSO letter" → "Got it. Confirming — DSO eligibility letter on file, dated [date]?" → only then captured. Conflicts (user said one thing earlier, says different now) surfaced explicitly, not silently overwritten.

---

## Design principles

**Reliability over polish.** Trustworthiness and correctness clear the value bar before polish does. Caregivers will accept rough UX in exchange for confidence; they will not return after one confidently-wrong answer. Less coach-feeling, more reliable-feeling. Boring-but-correct beats polished-but-uncertain.

**Caregiver-warm tone (nurse-by-your-side).** Direct, caring, competent. Not soft, not performative. The signal of caring is "I remembered this thing about you" and "I noticed this," not "I'm so sorry." Empathy expressed through attentiveness, not through feeling-statements.

**Bespoke-at-scale.** The same data model serves every family with bespoke per-family answers. No per-family human labour.

**Data minimisation (as design thinking, not fixed principle).** Collect what's needed when it's needed. Sensitive items (SIN especially) deferred until load-bearing for a specific application. The exact policy on storage vs. re-entry is per-data-type and being designed; not a blanket rule.

**Productive handoffs at boundaries.** Where the product can't help (clinical / legal / financial-licensure), it names what it can't do and offers to capture the professional's input back into the family's profile. Boundaries are entry points, not dead ends.

**Applicable length, set by the person asking.** The answer-shape logic, in five parts (full derivation and evidence in `answer_design.md` → *Length, order & structure*; grounded in the resource teardown + eight beta calls):
1. *Applicable length, not short.* The short-vs-overwhelming tension is mostly an artifact of genericness — static documents are long because they must serve every reader. Personalization dissolves it: scoped to one family, "complete" is small. We filter the landscape to the person, then state what's left in full — brevity is a consequence, not the goal. The person asking (situation, persona, moment) drives what surfaces.
2. *Completeness lives in the structure, not the surface.* Everything applicable still exists — layered, not dumped: the surfaced answer (what matters now) + progressive disclosure (depth on request) + a background to-do list the *service* holds, so the user is never handed the whole list at once.
3. *Default answer shape:* orient ("here's where you are") → the one next thing → the rest that applies, ordered → depth on request + deep links with last-verified dates.
4. *Ordering:* dependency first (gating actions that unlock others) → time-sensitivity / value → proactive surfacing of applicable-but-unasked. Lead with what matters most, then as comprehensive as genuinely applies — not a fixed count.
5. *Right length is a function of who's asking* — newly-diagnosed vs. experienced vs. professional vs. adjacent each calibrate length and shape differently. Not a fixed number.

---

## Reliability scaffolding

19 decisions captured in conversation; consolidated for V1:

1. Factual claims grounded in Layer 1, not model-derived.
2. Layer 1 carries authoritative-source URLs and `last_verified_date` per row.
3. Layer 1 reviewed quarterly + on event-driven triggers.
4. Stale Layer 1 rows surface their staleness in user-facing answers.
5. Citations link to the authoritative source (light visual indicator + drill-into-source).
6. Uncertainty expressed in calibrated language ("based on current rules" / "depends on your situation" / "I don't have a confident answer; here's where to verify").
7. Derivations computed live, not stored.
8. Derivations logged when narrated to user (audit history).
9. State-mutating actions require explicit confirmation.
10. System never guesses memory.
11. Out-of-scope categories decline explicitly with productive handoffs.
12. Model has constrained vocabulary for confidence and refusal (separate explicit artifacts, not improvised).
13. Layer 2 facts carry confidence based on user-report precision.
14. Factual layer conservative and deterministic; conversational layer probabilistic.
15. Light visual confidence indicators in UI (in addition to calibrated language).
16. Conflict types distinguished: eligibility determinations vs. genuine Layer 2 conflicts vs. Layer 1 vs. user statement.
17. Correctness testing with domain expert pre-V1 launch (battery of golden test scenarios).
18. Lightweight "something seems off" reporting affordance in UI → flags to us for review.
19. Layer 1 review process is programmatic — quarterly scraper diffs sources, human reviews diffs, git workflow handles version history.

---

## What's owed before V1 build

Artifacts that need to exist before the system can be implemented:

- **Decline-language map** — categories of out-of-scope topics with specific decline-language per category. Auditable artifact parallel to the question map.
- **Golden test scenarios** — set of family situations with known-correct answers across the cobble. System output verified against these pre-launch.
- **Layer 2 schema validation through caregiver conversations** — see Validation below.
- **Question map validation through caregiver conversations** — same.
- **Home view spec** — visual and behavioural design for the status surface, including the primary-tier vs. drill-down split, the "Action needed" tier discipline, the "one thing this week" prominence rules.
- **Prioritisation logic** for "one thing this week" — the rules the system uses to pick (deadline-driven first, then high-impact, then effort-anchored), with worked examples.
- **Proactive-surfacing rules** — what triggers a push (deadline / new eligibility / inconsistency); what doesn't (general nagging).

---

## Validation plan

The Layer 2 schema and question map are both first drafts marked as hypotheses to be tested. Every element carries one of three confidence tags:

- **decided** — committed; not seeking caregiver input
- **drafted** — derived from Layer 1 logic; reasonable but unvalidated
- **wants caregiver validation** — explicit uncertainty

The validation pass takes the schema, the question map, and the caregiver-facing brief to a small number of real Ontario caregivers of severely-disabled lifelong-dependent people. Focus is on breaking assumptions: which questions feel intrusive or premature, which categories don't match how caregivers think, which state-machine states are too granular, which terminology lands and which doesn't, which omissions matter.

This is the binding constraint on V1 progress. No build proceeds until at least three caregiver conversations have surfaced enough signal to either confirm the design or trigger revisions.

---

## Open risks worth tracking

- **Conversation-driven interview is harder than scripted intake.** The "weave between interview and free conversation" ideal is the right north star but technically demanding. Fallback to more-structured interview mode if weaving fails.
- **Caregivers may not return.** Even well-designed products in this space have low engagement because caregivers are time-poor. The home view's "calm by default" posture is meant to address this, but the design isn't validated yet.
- **Reliability under multi-step reasoning.** Cascade questions (D1) are deterministic queries — low risk. The progressive accumulation of family state plus correct application of complex eligibility rules (e.g., ODSP earnings exemption math) is where errors can compound. Golden test scenarios are the mitigation.
- **The trust-erosion threshold is low.** One confidently-wrong answer in this domain can permanently lose a user. Defensive design throughout, but acknowledge: there is no safety margin.

---

## Status snapshot

**Done:** Layer 1 (v0.6, populated). Layer 2 draft (v0.7). Question map (v0.1). This internal brief. Caregiver-facing brief (companion document).
**In flight:** Validation conversations with real caregivers.
**Not started:** Build. Decline-language map. Golden test scenarios. Home view spec. Prioritisation logic spec. Proactive-surfacing rules.

Build does not begin until caregiver validation produces signal to act on. The design above is a coherent hypothesis; the next move is to break it.
