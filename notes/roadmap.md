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
- **F4** — Geographic expansion (onboard the remaining ~43 Ontario service managers)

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
- **F15** — Help-maturity ladder (surface → pull → populate forms → doctor-completion guide; the "do-it-for-you" trajectory)
- **F16** — *(policy/advocacy idea, very speculative — not a product feature)* lobby to legalize 50/50 draws for families on ODSP

*Parking lot (smaller deferred items):* R6 office-routing metadata · drug-formulary/device-list integration · beta-surfaced threads (SIS/ADDS, 16–18 transition, monthly-vs-annual framing)  *(zero-cost mock evals → promoted to F14)*

---

## Near-horizon — scale & persistence enablers

These unblock growth and are the most likely "next real builds."

| ID | Milestone | What it is | User / business value | Rough trigger / dependency | Already captured |
|----|-----------|-----------|----------------------|---------------------------|------------------|
| **F1** | **Retrieval / scoped assembly / RAG over Layer 1** | Replace "send the whole ~212K prefix every turn" with retrieving only the slice a query touches. The `assembleSystemPrompt()` seam in `web/lib/context.ts` is already the drop-in point. | Cost + scale headroom as Layer 1 grows past what fits comfortably in one prefix; faster, cheaper turns. | When Layer 1 outgrows the in-context budget, or per-turn cost forces it (A2 showed 1h cache covers repeat-play today, so not urgent). | `mvp_build_plan.md` Phase 1 (retrieval) + Phase 3 (RAG); `retrieval_design.md` |
| **F2** | **User auth & account management** | Per-user identity + accounts, replacing the single shared passphrase (`web/lib/auth.ts` today). Sessions, attribution, the account layer and everything around it. **Attribution note (2026-06-16 usage review):** accounts are the *durable* fix for real-vs-test / per-user attribution (and seed Layer 2). A lightweight **`?ref=<name>` URL tag** could pull *some* attribution forward without accounts **if we deem it worthwhile** — but it identifies the *link clicked*, not the *person* (can't tell a genuine user from the owner clicking / a return visit / a forward), and adds nothing toward Layer 2. Decide the method when this is pulled forward; not building either today. | Per-family persistence, personalization, real per-user attribution in logs, foundation for Layer 2. | Precondition for F4 (Layer 2 persistence) and for per-user beta attribution. The usage review confirmed attribution is currently impossible (single passphrase, nothing identifying logged). | `mvp_phase1_build_stack` (single passphrase, no Stripe); deferred line in `mvp_build_plan.md`; `notes/usage_review_2026-06-16.md` |
| **F3** | **Freshness pipeline + per-field cadence runbook** | Operationalize the quarterly + event-trigger freshness commitment: when a figure changes at source it changes in the store, and every answer reflects it — with source URL + last-verified date carried to the answer. **Includes building out the `§8 Refresh path` (and `§7 new-province`) in `landscape_onboarding_runbook.md`** so the *same* runbook covers **both** onboarding a new part of the landscape **and** refreshing an existing part — or the whole landscape. The refresh path defines the prioritization rule, the per-field cadence, the `amount_url`-gap re-check, and the `re_verification_trigger` sweep (e.g. the ODSP +1.9% on 2026-07-01). | Trust/reliability at scale — the core promise. Avoids stale answers as coverage grows. | As Layer 1 grows / before any broad public launch. | `mvp_build_plan.md` Phase 3; `landscape_onboarding_runbook.md` §8; memory `layer-one-freshness-commitment` |
| **F4** | **Geographic expansion (more Ontario service managers)** | Onboard the remaining ~43 CMSM/DSSAB using the proven runbook (10 big ones ≈ most of the population). | Coverage / addressable population within Ontario. | Validated beta demand; runbook ready (it is). Benefits from F1 (scale) + the caseload-by-region data in F5 (sequencing). | `landscape_onboarding_runbook.md`; memory `mvp-local-launch-set`, `landscape-onboarding-runbook-plan` |

---

## Mid-horizon — depth, quality & inputs

| ID | Milestone | What it is | User / business value | Rough trigger / dependency | Already captured |
|----|-----------|-----------|----------------------|---------------------------|------------------|
| **F5** | **External public data-source discovery** | A bounded research pass: survey publicly available *programmatic* data sources (Ontario Open Data / CKAN, StatCan, drug-formulary / device lists, geographic-boundary feeds, provider/charity registries, caseload & outcome stats), align each to a concrete Layer-1 job + user value, and prioritize. **Outcome may legitimately be "do none of it" or "do some of it."** Deliverable = a scored landscape note (per source: what job it serves / authoritative-and-citable? / update cadence / integration cost), not a build. | Identifies where a feed could *ground answers* (mainly drug/device coverage), *resolve geography* (postal-code→region), or *steer strategy* (caseload-by-region for F4 sequencing). Prevents both blind spots and premature integration. | Worth doing **before the next expansion wave** (F4) since geography/provider/caseload sources feed it. Cheap (~half-day scan). | **This roadmap item** (discussed 2026-06-11). Context: today **all** Layer 1 is hand-curated from human-readable gov pages — no programmatic sources surveyed yet. Six rough categories already mapped; core *rules* have essentially no API (validates hand-curation). |
| **F6** | **Layer 2 activation (per-family projection)** | Build the per-family state model (persons / care_receivers / caregivers / evidence / enrollments) — the schema is drafted but unvalidated. Makes the product "know the family." | Continuity, personalization, the move from generic landscape to *this family's* picture — the wedge toward a continuity product. | Depends on **F2** (accounts). Needs caregiver validation of the drafted schema first. | `schema.md` Layer Two (Tables 8–14, drafted); memory `v1-alpha-approach` |
| **F7** | **Answer-design productionization** | Tune answer shape — length, detail, link density, narrative vs task-list vs one-next-thing — driven by beta findings. **Proactivity principle:** surface applicable-but-unknown benefits and *teach* (reason from the user's situation, not the literal question) — canonical cases: the **CCC "miss"** and the **assessment/document-requirement miss** (Gabe product test — confirmed *pure behavior*, data present). **Discovery principle:** know when to *ask* a clarifying question vs. answer (matures with Layer 2 / **F6**). **Pulled forward now: a focused first cycle of 3 narrow items** — surface evidence requirements · tactful income question · wait-time clarity — distinct from the general proactivity/discovery long game, and the first use of the **F14** eval harness. | Answer quality / usefulness; the new frontier now the problem is validated. Proactivity may matter *more* than literal precision. | Ongoing beta input; touches the frozen v0.7 prompt → golden re-validation; the 3 narrow items pair with **F14**. | memory `answer-design-thread`; `notes/answer_design.md` (proactivity + discovery + CCC + Gabe assessment case); `notes/user_feedback/2026-06-01_caregiver_GabeB.md` |
| **F8** | **Voice-lock / fine-tuning** | Move stable voice behavior into weights once it stops changing; dataset = the graded golden corpus we're already building. | Cost + consistency of the voiced behavior. | Only once voice is stable across several iterations (Phase 0 exit held). | `mvp_build_plan.md` Phase 2 |
| **F9** | **Shareability, per-user attribution & rate-limiting** | Forwardable-link affordance hardening, per-user attribution, and basic abuse/rate protection. | Capture Discovery/Trust signals (a caregiver forwarding the link is itself a signal); protect the service. | Post-beta, as real traffic grows. | memory `shareability-as-design-driver`; deferred line in `mvp_build_plan.md` |
| **F14** | **Eval harness upgrade (low-cost, regular evals)** | Make evals cheap + repeatable so they run routinely as test cases grow. ✅ **V1 SHIPPED 2026-06-12 (commit ff0e307):** `scripts/grade_golden_tests.py` (deterministic grader → PASS/FAIL/HUMAN-ONLY/NOT-RUN, `--ids` subset) + `scripts/golden_assertions.py` (must-include / must-not / `max_chars` per scenario + universal ID-leak/banned-idiom guards); 30 scenarios; validated **free** at 26/26 on the historical run. **Deferred to harness V2 (fast-follow, rough priority):** (1) **LLM-judge** for nuanced tone / "is this genuinely good" — calibrate against existing hand-grades (~a day); the same *correctness-floor* calibration discipline applies. (2) **Structural/shape assertions** beyond substring/regex/length — e.g. "one clear first action before any list" + "doesn't open with N+ enumerated steps" (needed for backlog **Test 31**, task-list overwhelm). (3) **Single source of truth for scenarios** — prompts currently live both inline in `run_golden_tests.py` and as prose in `golden_test_scenarios.md` (hand-maintained dup; violates the clean-eval single-source principle). (4) **Run-to-run regression diff** + token/cost surfaced in the grader report. (5) **Recalibrate the `max_chars` guesses** against the baseline's real answer lengths once it's run. **Cost strategy:** iterate on the *affected scenarios only* on the **real model** (~$1 each) — confound-free; reserve the full ~$30 suite for the owner-gated **regression gate**. *Cheap-model / trimmed-context dropped as confounded* (different capability optimizes for the wrong target; trimming sabotages the breadth proactivity needs). Conditional caching lever: order the prompt so the stable Layer 1 bulk sits behind a `cache_control` breakpoint and edits land in the tail. | Removes the ~$28/run + hand-grading bottleneck so tuning becomes routine; pays off across all of F7 and future tuning. | Build sequence: **harness first** (+ encode the 27 as assertions + author the 3 new scenarios) → Opus baseline → cheap iteration on affected scenarios → Opus validation. Full Opus runs always owner-gated. | promoted from parking-lot "zero-cost mock evals"; `scripts/run_golden_tests.py`; cost strategy in memory `golden-run-cost-forecasting` |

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
| **F15** | **Help-maturity ladder (toward "do-it-for-you")** | The progression of how much the product *does for* the user: **surface** info (today) → **pull** the forms → **populate** the forms (user just reviews) → **guide a doctor** to complete what only they can (e.g. the assessment). "Tells you what exists" → "does the work, you review." | Deepens value from *informing* to *executing* — the path to **maximizing benefit utilization**. Rides on Layer 2 (F6) + answer design (F7). Framing: `notes/positioning.md` §9; memory [[positioning-doc]], [[antonio-wedge-and-longterm-roadmap]]. |
| **F16** | **Legalize 50/50 draws for ODSP families** *(policy/advocacy — NOT a product feature; very speculative, parked)* | Families self-fund big costs (e.g. a $29k van conversion that programs covered only ~$7–8k of). Their best fundraising method — a 50/50 draw — is **illegal in Ontario for individuals**, so they do it under wraps and can't scale it. The idea: advocate/lobby to make 50/50 draws legal for families on ODSP. | Would unlock families' most effective self-funding tool for the gap public programs leave. Wholly outside the product; logged only so it isn't lost. Source: Leah B. call (`notes/user_feedback/2026-06-15_caregiver_LeahB.md`). |

---

## Parking lot — specific deferred items (smaller; fold into the milestone above when picked up)

- **R6 office-routing metadata** — encode the MCCSS 5 regional offices (SSAH/ACSD) + OAP 9 service
  areas as program routing metadata so "where *exactly* do I send the form?" is pinpoint, not generic.
  Today covered by `contact_url` + `local_resources`; only SSAH/ACSD is generic. (→ likely folds into
  F5/F4.) Source: `notes/region_structure_audit.md`.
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
