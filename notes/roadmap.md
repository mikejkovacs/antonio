# Antonio — future roadmap (post-MVP milestones)

**Purpose.** A single working list of post-MVP milestones in *rough* priority order. Each item is a
**starting point, not a spec** — enough to know roughly what it is, the user/business value, and what
would trigger picking it up. The actual **"when" and the detailed requirements get defined per-item
when we choose to pull it forward.** The ordering is a **hypothesis**, not a commitment — expect to
re-sequence as betas and usage teach us what matters.

**This is the single source of truth for post-MVP work.** Everything forward-looking has been
consolidated here as F-items. The two related docs play *different* roles, not overlapping ones:
- [`mvp_build_plan.md`](mvp_build_plan.md) is now **MVP-scoped + architecture rationale** — what remains
  to MVP (the full golden run + the betas) and the "split data from behaviour" thesis that is the *why*
  behind F1/F3/F8. Its old Phase 1–3 forward items migrated here (see its "Deferred / post-MVP" map).
- The long-term *idea bank* (wedge→platform directions, memory `antonio-wedge-and-longterm-roadmap`) is
  the further-horizon F10–F12 source.

This doc adds new items as they surface; when in doubt about "what's next after MVP," this is the doc.

**Where we are (anchor, 2026-06-11).** MVP is built and live: chat surface deployed (shareable,
markdown, 1h-cached), voice input working, Layer 1 covers 4 local units (Hamilton + Toronto + Peel +
Halton) on top of full federal + Ontario-provincial, geography model audited and affirmed. Betas are
in motion. The product runs on **full-in-context Layer 1** (no retrieval yet) and a **single shared
passphrase** (no per-user accounts yet). Those two facts shape the near-horizon items below.

---

## At a glance

*Near-horizon (scale & persistence enablers):*
- **F1** — Retrieval / RAG over Layer 1 (stop sending the whole prefix; scale + cost headroom)
- **F2** — User auth & account management (per-user accounts; replaces the single shared passphrase)
- **F3** — Freshness pipeline + per-field update-cadence runbook
- **F20** — **Layer 1 Comprehensiveness Toolkit + conviction sweep** *(active — runs as Phase 2.5, before answer-design Phase 3; see [`plan_action_source_coverage.md`](plan_action_source_coverage.md))*. Four skills (A Census/breadth · B Area-onboarding · C Program-deep-dive via a JTBD rubric · D Refresh) + an orchestrator skill, in a dedicated skills folder, with a memory ([[layer1-comprehensiveness-model]]) describing how they compose. Then a tiered sweep over Layer 1 to reach **"world's-best Layer 1" conviction** — the explicit bar before Layer 2 (F6). Fixes the "we keep finding holes" failure mode (narrow framing / landing-page modeling / no rubric / no completeness-critic).
- **F4** — Geographic expansion (onboard the remaining ~43 Ontario service managers)
- **F18** — JTBD-mapped UI affordances (one-click product entry points for high-value jobs — e.g. caseworker brief, form-help) *— the first user-facing surface investment*
- **F19** — Deterministic benefits-estimator service (compute per-program eligibility + amount in code; the LLM *narrates* the result — moves benefit summing out of the LLM) *— the safe path to precise value totals; follows answer-design v1.1*

*Mid-horizon (depth, quality & inputs):*
- **F5** — External public data-source discovery (survey programmatic sources, align to value, prioritize)
- **F6** — Layer 2 activation (per-family projection: persons / evidence / enrollments)
- **F7** — Answer-design productionization (incl. the proactivity + discovery principles; CCC case)
- **F8** — Voice-lock / fine-tuning (move stable voice into weights)
- **F9** — Shareability, per-user attribution & rate-limiting
- **F14** — Eval harness upgrade (low-cost, regular evals; enabler for F7's focused tuning cycle)

*Longer-horizon (idea bank — not commitments):*
- **F10** — V2 hypothetical reasoning engine ("what-if" state-change sandbox)
- **F11** — Population / scope expansion (65+, standalone mental health, other provinces)
- **F12** — Wedge → platform (village / beyond-benefits / professional-facing)
- **F13** — Monetization (Stripe / plan management)
- **F15** — Help-maturity ladder (surface → **read-and-draft an uploaded form** (scoped, added 2026-06-25) → pull → populate/complete forms → doctor-completion guide; the "do-it-for-you" trajectory)
- **F16** — *(policy/advocacy idea, very speculative — not a product feature)* lobby to legalize 50/50 draws for families on ODSP
- **F17** — Model & serving architecture arc → dedicated vertical small language model (vSLM) end-state *(ties together F1 + F8; see the arc below)*

*Parking lot (smaller deferred items):* R6 office-routing metadata · drug-formulary/device-list integration · beta-surfaced threads (SIS/ADDS, 16–18 transition, monthly-vs-annual framing)  *(zero-cost mock evals → promoted to F14)* · **capacity/legal-mechanism Layer 1 enrichment** *(deferred from AD v1.1 review 2026-06-23, item 2.9 half 2 — `prog_sda_legal` is thin on the Health Care Consent Act substitute-decision-maker hierarchy, the status of supported decision-making in Ontario, microboards, and the instrument×domain matrix; enrich via a `layer1-program-deepdive` so the capacity 3×3 grid + HCCA hierarchy can be surfaced **grounded**. Verification-gated; `beta_resource_research.md` §6)* · **"common challenges" knowledge field** *(deferred from AD v1.1 review 2026-06-23, item 2.10 B — a curated field for the experiential gotchas NOT derivable from structured data ("assessors often push back on X," "applications get returned for Y"); the situation-grounded challenges already ship via the wait-time / evidence-requirement / threshold-edge rules)*

---

## Model & serving architecture — the staged arc *(recorded 2026-06-17)*

How Layer 1 reaches the model and how we serve it, as **one deliberate, user-validation-gated progression** —
each step pulled forward only when usage/cost justifies it, never ahead of validation (the scrappy, lowest-cost,
startup-friendly path). Most of this already exists as separate F-items; this records the **coherent arc** and the
eventual **end-state**. The end-state is a **hypothesis, not a commitment** — a dedicated vSLM may or may not be
the ultimate right answer.

1. **Phase 1 — Prompt context *(where we are)*.** All of Layer 1 in a cached system-prefix (~212K tokens, 1h
   cache). Cheapest and scrappiest; validates value with zero backend. *Exit when the knowledge base outgrows one
   prefix, or per-turn cost climbs with traffic.*
2. **Phase 2 — Retrieval / RAG (= F1).** Send only the slice a query touches instead of the whole prefix.
   Hidden benefit = the **data trap**: log input → fetched context → final answer; that curated log *is* the
   fine-tune dataset. *(Scrappy: use a simple embedding API + lightweight vector store; don't optimize chunking
   early.)*
3. **Phase 3 — Fine-tune a frontier model (= F8).** Train on the Phase-2 logs + the graded golden corpus /
   [`training_references.md`](training_references.md) to move stable **voice + reasoning** into weights and drop
   the long repetitive prompt. Still hosted by the API provider (no infra to run).
4. **Phase 4 — Dedicated vertical small language model (vSLM) (= F17, the new end-state).** A small open-weights
   model (≈3–8B, e.g. Llama 3.2 / Gemma 2) **LoRA**-fine-tuned on accumulated *real* user data, self-hosted on a
   cheap GPU → near-zero marginal cost (flat server fee regardless of volume) + an IP / defensibility moat. The
   vertical: a model dedicated to helping people with intellectual and physical disabilities and their caregivers.

**Guardrails (traps to avoid):** (a) in the RAG phase use existing embedding APIs — don't build your own pipeline
until people are sticking around; (b) don't over-rely on **synthetic data** — real user data (typos, slang, messy
real workflows) is the asset, so don't jump to Phase 4 on fake conversations; (c) **keep RAG alive even at Phase
4** — fine-tuning teaches *behavior/voice* but is bad at memorizing *changing facts* (dollar figures, program
rules), so retrieval stays the path for the live landscape data. *(c) already matches our standing principle:*
**facts stay retrieved/citable, never trained into weights** (memory `feedback-clean-eval-loop`, the
conversation-review runbook). See F1 / F8 / F17 rows for the per-phase detail.

---

## Near-horizon — scale & persistence enablers

These unblock growth and are the most likely "next real builds."

| ID | Milestone | What it is | User / business value | Rough trigger / dependency | Already captured |
|----|-----------|-----------|----------------------|---------------------------|------------------|
| **AD v1.1** | **Answer Design v1.1 — the logged items (SHORT-TERM)** | Execute the items logged in `answer_design.md` → AD v1.1: the **Value Preview**; the cascade-vs-*independent*-credit surfacing (DTC cascade vs CCC); the **D4 capacity decision-aid**; and the **URL/action-surfacing batch** (revisit the one-link-per-response budget · stop deferring *actionable* links into "go deeper" · **surface the action source** · reason/frame action-vs-explainer URL). This is the **answer-design (product) half** of the action-source work — **Phase 3** of `plan_action_source_coverage.md`. | Answer quality + getting users to where they *act*, faster — the product half of the navigation promise. | **Short-term (owner-flagged 2026-06-18).** Depends on Layer 1 carrying the action URL (the plan's Phase 2). Touches the served prompt → owner-gated golden re-validation. Distinct from **F7** (general answer-design productionization) — this is the specific, already-logged v1.1 cycle to be done in its own session. | `answer_design.md` (AD v1.1 list); `notes/plan_action_source_coverage.md`; memory `answer-design-thread` |
| **F1** | **Retrieval / scoped assembly / RAG over Layer 1** | Replace "send the whole ~212K prefix every turn" with retrieving only the slice a query touches. The `assembleSystemPrompt()` seam in `web/lib/context.ts` is already the drop-in point. **Bundle a data-side figure-unit pass here (potential, not firm — flagged 2026-06-17 from the answer-design A2 decision):** store each dollar figure in the unit the family *experiences* it in (monthly-paid benefits as monthly, annual allocations/thresholds as annual) so the model **quotes rather than computes** — removing the residual on-the-fly ÷12/×12 the prompt currently sanctions. A retrieval-time data shaping task, not a prompt rule. | Cost + scale headroom as Layer 1 grows past what fits comfortably in one prefix; faster, cheaper turns; *and* eliminates on-the-fly deterministic arithmetic (facts stay retrieved, never computed). | When Layer 1 outgrows the in-context budget, or per-turn cost forces it (A2 showed 1h cache covers repeat-play today, so not urgent). | `mvp_build_plan.md` Phase 1 (retrieval) + Phase 3 (RAG); `retrieval_design.md`; figure-unit note from `notes/answer_design_b2_a_proposal.md` A2 |
| **F2** | **User auth & account management** | Per-user identity + accounts, replacing the single shared passphrase (`web/lib/auth.ts` today). Sessions, attribution, the account layer and everything around it. **Attribution note (2026-06-16 usage review):** accounts are the *durable* fix for real-vs-test / per-user attribution (and seed Layer 2). A lightweight **`?ref=<name>` URL tag** could pull *some* attribution forward without accounts **if we deem it worthwhile** — but it identifies the *link clicked*, not the *person* (can't tell a genuine user from the owner clicking / a return visit / a forward), and adds nothing toward Layer 2. Decide the method when this is pulled forward; not building either today. | Per-family persistence, personalization, real per-user attribution in logs, foundation for Layer 2. | Precondition for F4 (Layer 2 persistence) and for per-user beta attribution. The usage review confirmed attribution is currently impossible (single passphrase, nothing identifying logged). | `mvp_phase1_build_stack` (single passphrase, no Stripe); deferred line in `mvp_build_plan.md`; `notes/usage_review_2026-06-16.md` |
| **F3** | **Freshness pipeline + per-field cadence runbook** | Operationalize the quarterly + event-trigger freshness commitment: when a figure changes at source it changes in the store, and every answer reflects it — with source URL + last-verified date carried to the answer. **Includes building out the `§8 Refresh path` (and `§7 new-province`) in `landscape_onboarding_runbook.md`** so the *same* runbook covers **both** onboarding a new part of the landscape **and** refreshing an existing part — or the whole landscape. The refresh path defines the prioritization rule, the per-field cadence, the `amount_url`-gap re-check, and the `re_verification_trigger` sweep (e.g. the ODSP +1.9% on 2026-07-01). | Trust/reliability at scale — the core promise. Avoids stale answers as coverage grows. | As Layer 1 grows / before any broad public launch. | `mvp_build_plan.md` Phase 3; `landscape_onboarding_runbook.md` §8; memory `layer-one-freshness-commitment` |
| **F4** | **Geographic expansion (more Ontario service managers)** | Onboard the remaining ~43 CMSM/DSSAB using the proven runbook (10 big ones ≈ most of the population). | Coverage / addressable population within Ontario. | Validated beta demand; runbook ready (it is). Benefits from F1 (scale) + the caseload-by-region data in F5 (sequencing). | `landscape_onboarding_runbook.md`; memory `mvp-local-launch-set`, `landscape-onboarding-runbook-plan` |
| **F18** | **JTBD-mapped UI affordances (one-click jobs)** | Surface *some* high-value [jobs-to-be-done](jobs_to_be_done.md) as direct UI entry points (a menu / set of actions — exact shape TBD: left-hand menu vs. tiles/buttons) instead of relying on the user to type the right question. Two worked examples: **(1) "Summary for a new caseworker"** — one click → generate a role-calibrated brief of the family + their situation (JTBD **E2**/**E1**, the Leah B. handoff ask). **(2) "Help me understand this form"** — upload a PDF → explain what it's asking and what to do, and where we can't fill it directly, lay it out line-by-line so they can copy-paste (JTBD **N1** + the **F15** help-maturity ladder). Map a chosen subset of jobs, not all. | The **first real user-facing / product-surface investment** — all work so far has been Layer 1 + backend + hiding complexity. Turns latent capability into legible, low-effort jobs and meets users who need help *navigating* and won't always know what to type. | **Near-term** (users need navigation help now). UI shape decided when pulled forward; a v1 can run off conversation context, richer briefs deepen with Layer 2 (**F6**). Pairs with **F7** (the guided next-step tiles affordance) and **F15** (form-help / document-generation rungs). **(3) Value / progress bar** *(added 2026-06-18; downstream of answer-design v1.1's Value Preview)* — a visual of the three value buckets (income / tax credits / services) with rough amounts, where the family is across them, and the next step/task. The visual culmination of the Value Preview + the "service holds the to-do list" principle (`answer_design.md` Principle 2). **Carry these criticisms front-of-mind when built (they're why it waits):** a bar **implies a hard denominator** we don't have — the total is a conditional *range*, not a target, and a visual reads as more authoritative than hedged prose (amplifies the over-promise risk); **"waiting" must render as a *complete* state, not failure** — OAP Core sits waitlisted 5+ yrs through no fault of the family, so a bar parked at 60% for years would feel like being stuck, not "you did everything right." **Dependencies:** answer-design v1.1 (the bucketed value preview) **+** Layer 2 / accounts (**F6**/**F2**, to track per-family progress) **+** ideally F19 (precise amounts). | The **first real user-facing / product-surface investment** — all work so far has been Layer 1 + backend + hiding complexity. Turns latent capability into legible, low-effort jobs and meets users who need help *navigating* and won't always know what to type. | **Near-term** (users need navigation help now). UI shape decided when pulled forward; a v1 can run off conversation context, richer briefs deepen with Layer 2 (**F6**). Pairs with **F7** (the guided next-step tiles affordance) and **F15** (form-help / document-generation rungs). | **this roadmap item** (2026-06-17); `notes/jobs_to_be_done.md`; memory `answer-design-thread` (free-form generation + handoff docs), [[future-roadmap-doc]] |
| **F19** | **Deterministic benefits-estimator service** | A service that takes structured family inputs (income, age, diagnosis, enrollments) and **computes per-program eligibility + benefit amount in code, deterministically** — then the LLM **narrates** the computed result (it never sums benefits itself). The architecturally-correct way to get *precise* value totals safely: same principle as the banned-arithmetic rule — computation stays deterministic, the model narrates. Encodes each program's eligibility + benefit formula (incl. the income-phased / means-tested / waitlisted conditionality), so the **Value Preview** (answer-design v1.1) can graduate from safe *ranges* to *precise* per-bucket totals. The "do-it-for-you" end of the help-maturity ladder (**F15**) for the *value* question. | Unlocks accurate, personalized "here's what you may get" totals without the over-promise risk of an LLM aggregating conditional figures — the motivational core of the product, done safely. | **After answer-design v1.1** (which ships the range version first). A meaningful build (per-program formula encoding); sequence/scope movable. Benefits from F1 (retrieval brings clean per-program ranges + conditionality tags into reach) and F6 (per-family inputs). | ideated 2026-06-17/18 in `answer_design.md` (AD v1.1 Value Preview → "the correctness constraint"); memory [[future-roadmap-doc]] |

---

## Mid-horizon — depth, quality & inputs

| ID | Milestone | What it is | User / business value | Rough trigger / dependency | Already captured |
|----|-----------|-----------|----------------------|---------------------------|------------------|
| **F5** | **External public data-source discovery** | A bounded research pass: survey publicly available *programmatic* data sources (Ontario Open Data / CKAN, StatCan, drug-formulary / device lists, geographic-boundary feeds, provider/charity registries, caseload & outcome stats), align each to a concrete Layer-1 job + user value, and prioritize. **Outcome may legitimately be "do none of it" or "do some of it."** Deliverable = a scored landscape note (per source: what job it serves / authoritative-and-citable? / update cadence / integration cost), not a build. | Identifies where a feed could *ground answers* (mainly drug/device coverage), *resolve geography* (postal-code→region), or *steer strategy* (caseload-by-region for F4 sequencing). Prevents both blind spots and premature integration. | Worth doing **before the next expansion wave** (F4) since geography/provider/caseload sources feed it. Cheap (~half-day scan). | **This roadmap item** (discussed 2026-06-11). Context: today **all** Layer 1 is hand-curated from human-readable gov pages — no programmatic sources surveyed yet. Six rough categories already mapped; core *rules* have essentially no API (validates hand-curation). **First slice done 2026-06-18 — a wait-time-source scout ([`external_wait_time_sources.md`](external_wait_time_sources.md)): 3 live+fetchable winners (Ontario Health atHome home-care waitlists, ESDC CPP-D service standard, municipal RGI housing reports), Tier-2 snapshots (FAO/AG/data.ontario.ca caseloads), and honest gaps (ODSP/DS/Passport/OAP live waitlists are privacy-sealed; ADP has none).** |
| **F6** | **Layer 2 activation (per-family projection)** | Build the per-family state model (persons / care_receivers / caregivers / evidence / enrollments) — the schema is drafted but unvalidated. Makes the product "know the family." | Continuity, personalization, the move from generic landscape to *this family's* picture — the wedge toward a continuity product. | Depends on **F2** (accounts). Needs caregiver validation of the drafted schema first. | `schema.md` Layer Two (Tables 8–14, drafted); memory `v1-alpha-approach` |
| **F7** | **Answer-design productionization** | Tune answer shape — length, detail, link density, narrative vs task-list vs one-next-thing — driven by beta findings. **Proactivity principle:** surface applicable-but-unknown benefits and *teach* (reason from the user's situation, not the literal question) — canonical cases: the **CCC "miss"** and the **assessment/document-requirement miss** (Gabe product test — confirmed *pure behavior*, data present). **Discovery principle:** know when to *ask* a clarifying question vs. answer (matures with Layer 2 / **F6**). **Pulled forward now: a focused first cycle of 3 narrow items** — surface evidence requirements · tactful income question · wait-time clarity — distinct from the general proactivity/discovery long game, and the first use of the **F14** eval harness. | Answer quality / usefulness; the new frontier now the problem is validated. Proactivity may matter *more* than literal precision. | Ongoing beta input; touches the frozen v0.7 prompt → golden re-validation; the 3 narrow items pair with **F14**. | memory `answer-design-thread`; `notes/answer_design.md` (proactivity + discovery + CCC + Gabe assessment case); `notes/user_feedback/2026-06-01_caregiver_GabeB.md` |
| **F8** | **Voice-lock / fine-tuning** | Move stable voice behavior into weights once it stops changing; dataset = the graded golden corpus we're already building. **Known prose-resistant voice targets to ENFORCE in the fine-tune (prompt only partially lands them — [[prompt-iteration-ceiling]]):** (1) the **"honest"/"straight" framing tic** (plateaued ~15-17% despite the v0.8.1 pre-send scan; incl. the mid-generation self-correction leak — see `voice_calibration_log.md` VC-4); (2) the **opening register** (issue A, v0.9.1) — acknowledge the *situation* and pivot to help in one sentence ("With [situation], this can be a lot to navigate — let's help"), NEVER an emotional-mirror opener ("you're holding a lot," "I can only imagine"). v0.9.1 adds the prose rule + a third pre-send scan + a universal golden guard for it now; F8 must make it reliable in weights. The golden scenarios + the universal guards ARE the fine-tune eval/spec for both. | Cost + consistency of the voiced behavior. | Only once voice is stable across several iterations (Phase 0 exit held). | `mvp_build_plan.md` Phase 2; `voice_calibration_log.md` |
| **F9** | **Shareability, per-user attribution & rate-limiting** | Forwardable-link affordance hardening, per-user attribution, and basic abuse/rate protection. | Capture Discovery/Trust signals (a caregiver forwarding the link is itself a signal); protect the service. | Post-beta, as real traffic grows. | memory `shareability-as-design-driver`; deferred line in `mvp_build_plan.md` |
| **F14** | **Eval harness upgrade (low-cost, regular evals)** | Make evals cheap + repeatable so they run routinely as test cases grow. ✅ **V1 SHIPPED 2026-06-12 (commit ff0e307):** `scripts/grade_golden_tests.py` (deterministic grader → PASS/FAIL/HUMAN-ONLY/NOT-RUN, `--ids` subset) + `scripts/golden_assertions.py` (must-include / must-not / `max_chars` per scenario + universal ID-leak/banned-idiom guards); 30 scenarios; validated **free** at 26/26 on the historical run. **Deferred to harness V2 (fast-follow, rough priority):** (1) **LLM-judge** for nuanced tone / "is this genuinely good" — calibrate against existing hand-grades (~a day); the same *correctness-floor* calibration discipline applies. **Scope clarified 2026-06-18 (do later, not now — owner):** the principle is **right tool per target** — keep regex/substring for *lexically-bounded* checks (a program name, a dollar figure, the markdown-table separator) and use the LLM-judge for *semantic* checks where the target is a *meaning* phrased a thousand ways. Concrete driver: the **Test 33 multi-turn correction beats** ("it can be a parent", "set up the POA now while he can") are chronically phrasing-variable — broadened 2–3× and still missed on the v0.8.1 run; they're the canonical case for the judge, not more regex-broadening. The judge sends only the answer + rubric (not the 245K context) → ~pennies/check. (2) ✅ **SHIPPED 2026-06-17 (B3):** **Structural/shape assertions** beyond substring/regex/length — heuristic `max_questions`/`min_questions`/`must_not_reask` for discovery shape (verified bidirectionally on mock data). *(The "one clear first action / doesn't open with N+ steps" check for backlog Test 31 can build on the same `structural` hook.)* (3) ✅ **SHIPPED 2026-06-17 (B3):** **Single source of truth for scenarios** — scenarios extracted to `scripts/golden_scenarios.py` (runner imports it); `golden_test_scenarios.md` now GENERATED by `scripts/gen_scenarios_doc.py` (`--check` wired into CI `golden-doc-in-sync`). (4) **Run-to-run regression diff** + token/cost surfaced in the grader report. (5) **Recalibrate the `max_chars` guesses** against the baseline's real answer lengths once it's run. (6) ✅ **SHIPPED 2026-06-17 (B3):** **Multi-turn scenario support** — runner threads the conversation; grader grades per-turn (scenario passes only if every turn passes). Seeded Test 33 (Batten/POA 4-turn, from `training_references.md` #3) + Test 34 (restraint/STOP-rule). **Cost strategy:** iterate on the *affected scenarios only* on the **real model** (~$1 each) — confound-free; reserve the full ~$30 suite for the owner-gated **regression gate**. *Cheap-model / trimmed-context dropped as confounded* (different capability optimizes for the wrong target; trimming sabotages the breadth proactivity needs). Conditional caching lever: order the prompt so the stable Layer 1 bulk sits behind a `cache_control` breakpoint and edits land in the tail. | Removes the ~$28/run + hand-grading bottleneck so tuning becomes routine; pays off across all of F7 and future tuning. | Build sequence: **harness first** (+ encode the 27 as assertions + author the 3 new scenarios) → Opus baseline → cheap iteration on affected scenarios → Opus validation. Full Opus runs always owner-gated. | promoted from parking-lot "zero-cost mock evals"; `scripts/run_golden_tests.py`; cost strategy in memory `golden-run-cost-forecasting` |

---

## Longer-horizon — directional (idea bank, **not commitments**)

These are explicitly later-stage; listed so they're not lost. Near-term scope stays governed by the V1
bounds.

| ID | Milestone | What it is | Note |
|----|-----------|-----------|------|
| **F10** | **V2 hypothetical reasoning engine** | "What-if" state-change sandbox (the `is_hypothetical` flag is already reserved in the schema). | Planning/scenario value; a deliberate V2 delta, not a migration. |
| **F11** | **Population / scope expansion** | 65+ (OAS/GIS/CPP retirement interactions); standalone mental-health population; other provinces. | Each is a deliberate, bounded future expansion — revisit program-by-program. memories `v1-population-bounds`, `v1-ontario-only-scope`. |
| **F12** | **Wedge → platform directions** | Multi-user "village" (granular access roles), beyond-benefits continuity / life-plan workflow, professional-facing shareable profile. | The strategic thesis: benefits is the *first wedge*, not the product. memory `antonio-wedge-and-longterm-roadmap`; `industry_notes/lifeplan_hq_empowering_ability`. |
| **F13** | **Monetization** | Stripe / payment + plan management. | Explicitly out of MVP; revisit when value is proven. |
| **F15** | **Help-maturity ladder (toward "do-it-for-you")** | The progression of how much the product *does for* the user: **surface** info (today) → **pull** the forms → **populate** the forms (user just reviews) → **populate/complete the form for them** (fill the actual document) → **guide a doctor** to complete what only they can (e.g. the assessment). "Tells you what exists" → "does the work, you review." **Scoped form-help rung (added 2026-06-25, owner) — sits between *surface* and *populate*:** **ingest an uploaded form → send it to the model → the model reads it → return the required answers back in text** for the family to copy into the form themselves (READ + DRAFT, *not* pre-fill). Materially smaller than the full *complete-the-form-for-them* rung above. Build needs: **PDF-upload UI (attach "+"/drag-drop) + a `/api/chat` change to forward the file + a multimodal "text + document" message** — our model (Claude) **reads PDFs natively**, so no separate OCR/text-extractor. This is the *upload* version of the F18 form tile ("Can you help me draft answers for a form about my child?"), whose **guide-only version already ships** (caregiver describes/pastes the form's questions in text → Antonio coaches the answers). Distinct from the F18 PDF *export* we shipped 2026-06-25 (that **writes** a PDF outbound; this **reads** one inbound — opposite direction, no reuse). Cost/size/privacy: a multi-page form adds real per-request tokens (not cacheable) + a size cap + sensitive "about my child" content to handle deliberately. | Deepens value from *informing* to *executing* — the path to **maximizing benefit utilization**. Rides on Layer 2 (F6) + answer design (F7). Framing: `notes/positioning.md` §9; memory [[positioning-doc]], [[antonio-wedge-and-longterm-roadmap]]. |
| **F16** | **Legalize 50/50 draws for ODSP families** *(policy/advocacy — NOT a product feature; very speculative, parked)* | Families self-fund big costs (e.g. a $29k van conversion that programs covered only ~$7–8k of). Their best fundraising method — a 50/50 draw — is **illegal in Ontario for individuals**, so they do it under wraps and can't scale it. The idea: advocate/lobby to make 50/50 draws legal for families on ODSP. | Would unlock families' most effective self-funding tool for the gap public programs leave. Wholly outside the product; logged only so it isn't lost. Source: Leah B. call (`notes/user_feedback/2026-06-15_caregiver_LeahB.md`). |
| **F17** | **Dedicated vertical small language model (vSLM)** *(the Phase-4 end-state of the staged architecture arc above)* | A small open-weights model (≈3–8B, e.g. Llama 3.2 / Gemma 2) LoRA-fine-tuned on accumulated real user data and self-hosted on a cheap GPU — a model dedicated to people with intellectual + physical disabilities and their caregivers. The end of the arc: Phase 1 prompt-context (now) → F1 RAG → F8 fine-tune → **F17 vSLM**. | Near-zero marginal cost (flat server fee regardless of volume) + speed + an IP / defensibility moat. **Hypothesis, not a commitment** — may not be the ultimate right answer; recorded so the option isn't lost. | Only once there's high volume + a large real-data corpus (F2 accounts → F1/RAG data trap → enough graded examples) and API bills are the dominant cost. Keep RAG alive alongside it (facts stay retrieved, never trained in). See the "staged arc" section above. |

---

## Parking lot — specific deferred items (smaller; fold into the milestone above when picked up)

- **R6 office-routing metadata** — encode the MCCSS 5 regional offices (SSAH/ACSD) + OAP 9 service
  areas as program routing metadata so "where *exactly* do I send the form?" is pinpoint, not generic.
  Today covered by `contact_url` + `local_resources`; only SSAH/ACSD is generic. (→ likely folds into
  F5/F4.) Source: `notes/region_structure_audit.md`.
- **Served-context truncation review (`COMPACT_TRUNCATE`)** — *(surfaced 2026-06-24, Sally W. Passport
  email.)* The compact/served context truncates four prose fields per row (`program_mechanics` 650,
  `funding_period_rules` 500, `diagnosis_gate_notes` 400, `typical_annual_value_notes` 350). Caps set
  before the operational layer got rich → on our deepest-modelled programs the tails fall off the served
  prompt: e.g. Passport `program_mechanics` is 3,263 chars, so SUPPORTING DOCUMENTS (receipts), ADVANCES
  (hardship advance), pre-approval, MAA are **modelled in the store but truncated out of what the model
  sees** (only the must-serve bits survive — payee exclusions / respite removal — *because* they were
  given dedicated `program_interactions` rows). **Fix:** raise/remove the caps (un-truncating all four
  across all 127 programs ≈ **+15K chars / ~+3.7K tokens** on a ~207K prefix — under 2%) + add a
  truncation-visibility check so silent drops become a visible flag. **It's a served change → golden-gated.**
  A near-term stopgap that **F1 (RAG) makes obsolete** — retrieval sends full rows, so caps disappear as a
  concept. Source: `notes/user_feedback/2026-06-24_caregiver_SallyW_passport.md`; memory
  [[served-context-truncation]].
- **Drug formulary / device-list integration** — the one external-data category that could touch
  *answer-grounding* (ODB formulary, ADP device categories). (→ a candidate inside F5.)
- **Zero-cost mock evals** — **promoted to F14** (eval harness upgrade — low-cost, regular evals).
- **Beta-surfaced future threads** (logged in `notes/user_feedback/_themes.md`): SIS / "ADDS"
  assessment-acronym handling; the 16–18 transition being more seamless than expected; monthly-vs-annual
  dollar framing.

---

## How to use this doc

- It's a **living list** — add items as they surface; promote parking-lot items into milestones when
  they earn it; re-order freely as betas teach us.
- When pulling an item forward, that's when you write its real scope: the "when," the acceptance
  criteria, and the requirements. This doc just keeps the *map* so nothing is lost and the rough
  sequence is visible.

## Related
- [`mvp_build_plan.md`](mvp_build_plan.md) — the MVP plan (Phases 0–3 + remaining buckets); some of F1/F3/F8 originate there.
- [`region_structure_audit.md`](region_structure_audit.md) — source of R6 + the external-data context behind F5.
- Memories: `antonio-wedge-and-longterm-roadmap`, `mvp-definition`, `v1-alpha-approach`, `v1-population-bounds`, `v1-ontario-only-scope`, `layer-one-freshness-commitment`, `shareability-as-design-driver`, `answer-design-thread`, `landscape-onboarding-runbook-plan`.
