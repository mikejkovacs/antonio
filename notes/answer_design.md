# What makes a good answer — answer design

**Status:** living strategy doc, started 2026-06-11. The problem Antonio solves is validated and
instantly legible (first 3–4 beta calls). The open question now is **answer quality** — what a
*good* answer actually looks like for someone caring for a person with a disability. This doc is where
we accumulate evidence (beta calls + golden tests + use) into an answer spec. It informs future prompt
tuning and the golden rubric — it is **not** a change to the frozen v0.7 prompt today.

---

## Version history *(canonical answer-design timeline)*

Answer design is a **versioned discipline** (decided 2026-06-17 — it iterates continuously, so its evolution is
tracked here, not left implicit across notes). This table is the single timeline of *how the design itself
changed*; it cross-links the **executable** (the `alpha_system_prompt.md` version block) and the **behavior lock**
(golden tests), without restating their detail.

**Convention.** **AD vMAJOR.MINOR** — *major* = a new framework or foundational principle; *minor* = a tuning
cycle or rule additions. **Status lifecycle:** `DRAFTED` → `WIRED` (landed in the prompt) → `VALIDATED`
(golden-gated on Opus). Bump the version when the design changes; update Status as it moves through the lifecycle.

| AD ver | Date | What changed (design) | Status | Maps to (prompt / tests) |
|---|---|---|---|---|
| **v1.0** | 2026-06-17 | **FORM + Discovery foundation** — the first formally-versioned spec. Establishes the three-track frame (FORM / Discovery / content-selection-deferred-to-L2); **B0** join-derived question priority (`question_priority_ranking.md`); **B1** question-map audit (`question_map_audit.md`); **B2** elicitation framework — ask / answer / STOP, re-decided every turn, + proactivity (`answer_design_b2_a_proposal.md` Part B); **A** FORM rules — grid-shaped tables, experienced-unit figures, plain-words-first, form-of-help, voice sweep (Part A); and the multi-turn + structural golden harness. | **VALIDATED** (prompt **v0.8.0**, gated full run 2026-06-17: **32/34**) — behaviors confirmed; honest-tic is a separate pre-existing voice residual (below), not in v1.0 scope | prompt: **v0.8.0** · tests: 33, 34, 35 (table) + 28/29; full gate `golden_test_results_v080_full34_2026-06-17.json`. The 2 fails (T10/T30) = the v0.7.3 honest-tic, not a v1.0 regression — see `voice_calibration_log.md` VC-4 (now ~29% prevalence; owner decision pending) |
| **v1.1** *(planned)* | — | **The Value Preview** — LEAD ITEM (owner-decided 2026-06-17/18). A rough, bucketed "what's at stake" summary emitted at the Discovery STOP point. Full spec in the dedicated section below. | **PLANNED** | precise per-bucket totals gated on the deterministic benefits-estimator service (roadmap **F19**); v1.1 ships the safe *range* version |

**Pre-v1 lineage (folded into v1.0, not retroactively renumbered).** The work v1.0 builds on, already recorded
elsewhere: the proactivity + discovery principles (2026-06-11, below); the length/order/structure synthesis
(2026-06-16, below); the first F7 narrow tuning cycle — evidence-requirement / tactful-income / wait-time —
shipped in **prompt v0.7.1** and locked by golden Tests 28–30; and the v0.7.4 usage-review batch (coverage refresh
+ progressive-disclosure nudge + caveat removal). Those live in the *Evidence log* below and the prompt version
block; v1.0 is the point answer design became a tracked, versioned spec in its own right.

---

## AD v1.1 — next iteration (planned): the Value Preview

**Lead item for the next answer-design cycle** (owner-decided 2026-06-17/18, ideated in this thread). Status:
**PLANNED** — captured here so we resume exactly where we left off; not yet specced into golden scenarios or the
prompt.

**What it is.** Once Antonio understands enough — the **Discovery STOP point** (see *Discovery design* below) — it
leads the answer with a rough, **bucketed** picture of the total value the family may be able to access, grounding
them in what's at stake *before* the detailed steps. An evolution of the "orient — here's where you are" opening
line, now *quantified*. (Could be out of the gate when the situation is clear, or after a question or two.)

**The two jobs — they pull opposite ways, design for both:**
1. **Motivate / ground** — show the prize. The benefit-gap thesis made personal (~$30k+/yr left unclaimed;
   [[benefit-gap-individual-framing]]). Likely the single most motivating thing Antonio says — the reason to keep
   engaging.
2. **Set honest expectations about effort** — however good Antonio is, the family still does the applications. The
   preview is where we quietly inoculate against "magic button." Honesty as a feature ([[reliability-over-polish]]).

**Structure — two ORTHOGONAL axes, *composed* (not one axis mapped):**
- **Buckets = form-of-help (A6):** direct income (cash) · tax credits (reduce tax owed) · services & devices
  (provided). Each bucket **sums its same-kind members** (DTC + CCC → the tax-credit bucket) — safe *because*
  same-kind. **No grand total across buckets** (it conflates kinds and maximizes the over-promise surface).
- **Certainty tiers = acquisition-model + means-test** ([[landscape-coverage-lens]]): guaranteed → allocated →
  waitlisted → means-tested. **These do NOT map onto the buckets — they're orthogonal.** A program sits at the
  *intersection*: ODSP = income × guaranteed-but-means-tested; OAP Core = service × waitlisted; DTC = tax-credit ×
  guaranteed-but-value-conditional (non-refundable). The bucket says *what kind* of help; the tier says *how sure /
  how soon*.
- **Per-bucket shape = firm floor + conditional ceiling.** Sum the guaranteed/fixed members into a **firm floor**
  (summing *fixed* statutory amounts is inside the allowed arithmetic carve-out), then name the
  phased/means-tested/waitlisted members as a conditional **"up to" ceiling** — never falsely summed into a precise
  point. **Tier-by-certainty means INCLUDE everything applicable** (don't under-sell by showing only guaranteed)
  **but LABEL each by certainty.**

**The load-bearing correctness constraint.** A value preview sums dollar figures → collides with the
**banned-arithmetic discipline** (no summing phased/estimated/means-tested amounts). So **v1.1 ships the safe
*range* version**: ranges quoted from Layer 1 (`typical_annual_value_low/high`) + conditionals; the LLM never
computes a phased total. **Precise** per-bucket totals are gated on the **deterministic benefits-estimator
service** (roadmap **F19** — moves the summing into code; the LLM narrates). v1.1 = ranges; post-F19 = precise.

**Decisions settled in ideation (2026-06-17/18):** bucketed with intra-bucket sums (not a grand total); tier-by-
certainty (include all, label certainty — don't exclude the uncertain); ranges-quoted-not-computed; trigger = the
**Discovery STOP** point; **v1.1 = one-time preview** (a future version makes it an ongoing/updating tally — the
long-term right answer); caveat wording must dodge the VC-4 "honest"-tic (the [[pre-send-check-over-prose]]
discipline; exact wording TBD).

**Open for the v1.1 build — surface the *certainty*, don't just use it internally (owner-flagged 2026-06-18).**
The certainty tiers (guaranteed / allocated / waitlisted / means-tested) shape the floor/ceiling math *internally*;
the open design question is **whether and how to make that certainty visible to the family per bucket** — a label,
an ordering, "money you can count on" vs. "if you qualify" vs. "once you're off the waitlist" phrasing — so they
understand not just the *amount* but *how sure / how soon* each piece is. **When we tackle the buckets, tackle the
certainty-surfacing alongside** — it's the same decision, not a separate one. (Pairs with the bucket × certainty
orthogonality above; the question is presentation, not data — the data already carries it via `acquisition_model`
+ the means-test flags.)

**Also queued for the next answer-design iteration (2026-06-18, from beta-resource research — see
[`beta_resource_research.md`](beta_resource_research.md)):**

- **Two distinct proactivity moves — keep them separate (don't conflate "cascade" with "surface").** Layer 1
  audit (2026-06-18) confirms the data is correct and complete here, so this is purely answer behavior:
  1. **Surface the *true* DTC cascade.** DTC approval genuinely unlocks **RDSP · CDB · CDB-child ·
     CWB-disability · CDCP · HATC** (modelled via `gateway_program_id` + `int_dtc_unlocks_federal_cascade`).
     When DTC is in play, proactively name what it opens — *"getting the DTC also makes you eligible
     for…"*.
  2. **Surface applicable-but-*independent* credits via proactivity — NOT as a cascade.** The **CCC** is
     correctly modelled as **independent of DTC** (`int_ccc_eligibility_independent_of_dtc`), so it must
     **not** be presented as "unlocked by DTC." The lesson from the canonical CCC case (below) is that CCC
     should be surfaced because **it applies to this caregiver**, reasoning from their situation — *"separately,
     you can also claim the Canada Caregiver Credit, regardless of the DTC."* The earlier shorthand "surface
     the cascade" was imprecise: a true dependency (move 1) and an applicable-but-independent benefit (move
     2) are different surfacing rules, and conflating them re-introduces the exact false-dependency the
     generic LLMs made. *(Resolves the open framing question on Test 3 — reward proactivity, not a false
     cascade.)*
- **Capacity decision as a high-value proactive answer (new JTBD D4).** When the situation implies the
  legal-capacity fork — an adult turning/over 18 who may not be able to grant a POA (the **catch-22**) —
  surface the capacity decision-aid as a first-class answer: the **3×3 instrument×domain grid** (Continuing
  POA for Property / POA for Personal Care / Guardianship × financial / health / personal-care), guardianship
  honestly flagged **"last resort,"** plus the reassuring **Health Care Consent Act substitute-decision-maker
  hierarchy** (next-of-kin can consent to *health* care without a formal appointment). Data backing exists
  in `prog_sda_legal` (POAs + guardianship + capacity-to-grant + costs) — but it is **thin on the HCCA SDM
  hierarchy, supported-decision-making's (non-statutory) status in Ontario, and microboards**; enriching it
  is a verification-gated Layer 1 candidate (logged in `beta_resource_research.md` §6). High emotional
  acuity (Leah B.'s live fork); only surface when applicable.

**Also queued for v1.1 — URL / action-surfacing (2026-06-18, owner-directed).** Triggered by a live finding:
a full landscape answer named "Form T2201 / DTC" but **linked nothing** — and even the link we *would* give
is an explainer, not the form. Three answer-design items + one data dependency:

- **Revisit the "one inline link per response" budget.** The current rule (`alpha_system_prompt.md` → *URL
  citation strategy*: ~1 link/response, 2 max, none-at-end) means broad multi-program answers drop links
  entirely. The most-applicable program (often DTC, the one-next-thing) should keep its link even in a long
  answer. Decide a smarter budget — e.g. *always* link the lead/one-next-thing action, allow more in a
  whole-landscape answer — without becoming a link wall.
- **Revisit progressive disclosure deferring *actionable* detail into "want me to go deeper?".** The
  progressive-disclosure shape pushes mechanics/steps into an offer-to-expand. Right for *explanatory*
  depth — but the **action link + the one next step are not "depth," they're the point.** Don't defer the
  thing the user acts on; keep the action inline even while trimming explanation.
- **Surface the ACTION SOURCE, not just the explainer.** Antonio helps people *understand* — and once they
  do, the job is to get them to where they *act*, faster. Today we link overview/how-to pages; we should
  link the page where the next action happens (the actual form/application/portal), e.g. the **T2201 form
  page itself**, not the "how to apply" article. *Depends on the data item below.*
- **Layer 1 data dependency (audited 2026-06-18) — the action source is mostly NOT in Layer 1.** For DTC we
  carry the *how-to-apply* page, not the T2201 form. Across all 95 programs, `apply_url` points to a direct
  form/portal in only ~26 cases (**7 direct forms/PDFs + 19 apply/portal pages**); **≈73% (~69) point to
  info/overview pages.** The 7 direct forms are almost all **Hamilton municipal PDFs** — the local-tier
  onboarding captured real application forms; federal/provincial rows mostly point to explainers. →
  **Layer 1 follow-up:** add the most action-proximate URL where it exists (likely a typed `form_url` /
  `action_url` column, or disciplined repointing of `apply_url`), starting with high-traffic
  federal/provincial programs (DTC→T2201, etc.); verify each against the live source before encoding
  ([[layer-one-freshness-commitment]]). This is the data half; the three items above are the surfacing half.
- **Reason across action vs. explainer URL, and frame both (2026-06-18, owner-flagged).** Once Layer 1
  carries the action URL additively, a program may have an `action_url` *and* an `apply_url` (form + how-to),
  one, both, or neither. The model must (a) pick which is most useful for the user's intent, and (b) frame
  them together when both exist — e.g. *"here's the form to fill out [action], and the step-by-step
  instructions [explainer]."* This framing logic is the answer-design counterpart to the data column;
  specify it alongside the "surface the action source" item above.

**Also queued for the v1.1 review — the 5 concerns from the Phase-3 data-gate run (2026-06-23).** See the
Evidence-log entry (C1–C4). These are **candidate items for the gated include/exclude review** (next session —
the Phase-3 flow), *not* pre-decided:
- **C1 — wait-time-anchor reliability** (state "5+ years," not "several years"). Overlaps the shipped F7
  wait-time item — the new signal is it's *not firing reliably on the live model*.
- **C2 — brevity / progressive-disclosure reliability** (lead with one next thing under broad queries).
  Overlaps the v0.7.4 progressive-disclosure nudge — again, reliability, not a new rule.
- **C3 — surface held salient figures** (use Layer 1's concrete counts, e.g. OAP registered/waiting). *New.*
- **C4 — landscape-answer completeness/citation** (keep the lead action link; surface the adjacent applicable
  credit; state the retroactivity window). Overlaps the AD-v1.1 URL-budget + D8 retroactive-window items.
The recurring theme (C1/C2/C4 are *existing* rules under-firing) is itself a decision input: some of these may
need more than prompt prose ([[prompt-iteration-ceiling]]) — a sharper rule, a golden assertion, or a
fine-tune target. Decide per-item in the review.

**Downstream (not v1.1):** a **progress-bar UI affordance** (roadmap **F18**) is the eventual visual culmination —
but gated on Layer 2 + accounts and carrying real risks (a bar implies a hard denominator we don't have;
"waiting" must render as a *complete* state, not failure). See the F18 roadmap entry for the full criticism.

---

## AD v1.1 — the gated include/exclude review (DECIDED 2026-06-23)

The Phase-3 gated review (owner walked each candidate; [[phase3-rowbuild-and-gated-answer-design]]). One combined
implementation cycle (owner: do it all in one tier — risk is only attribution, neutralized by **per-rule golden
assertions** + **affected-subset run → full suite as the gate**). Baseline prompt **v0.8.1**; this lands **AD v1.1**.

**SETTLED — INCLUDE:**
- **Group 1 — store-only → served wiring (all of 1.1–1.7):** `action_url` + `alt_action_urls` (1.1); `appeal_window`
  + `retroactive_window` (1.2); `funding_period_rules` + `program_mechanics`, truncated (1.3); `fund_spend_catalog`
  as a new served block — **ALL 82 rows** (1.4, owner-decided 2026-06-23: the full-vs-scoped delta is only ~5K tokens
  on a ~182K-token compact prefix, and scoping would create a new hand-maintained "which funds matter" subset — the
  exact drift surface 1.5 removes. Full depth now; RAG/retrieval handles served-subset selection when the prefix
  genuinely overflows — F1, not hand-curation now); **make `schema_compact_summary()`
  counts data-derived from `len(rows)`** so the served-context counts can't drift again (1.5 — same drift class as
  the stale manifest + [[prompt-coverage-sync]]); navigator `local_resources` rows OIFN + Plan Institute + Pathway
  to Benefits, **OIFN also gets a `local_resources` row** distinct from the IF program row (1.6); the 2 Passport
  `program_interactions` rows + the carryover correction to served `typical_annual_value_notes` (1.7 — `kind`:
  `calculation_rule` for respite-removal; **add a new `eligibility_rule` enum value for the payee-exclusion**
  (owner-decided 2026-06-23 — no existing kind fits "who can be paid"; correctness wins because the cost is one
  `validate_data.py` line + a `schema.md` note. Reusing a kind would make the data misrepresent itself).
- **2.1 DTC true-cascade vs applicable-independent** surfacing (golden assertion on Test 3).
- **2.2 URL/action-source surfacing** — **replace the numeric link cap with a two-criteria rule** (link when
  *important* AND *actionable*; more than one is fine, stop before a wall) **on top of an enforced numerical floor of
  at least one link** (owner-set 2026-06-23 — the lead/one-next-thing action is always linked, protecting the
  downside so a soft criteria rule can't drift to zero). Surface the action source not just the explainer; frame both
  when both exist; hyperlinked title, date internal (D18/D20). Guard **both** failure modes: assert ≥1 link present
  (the floor) AND landscape link count stays in a sane band (≤~5, the ceiling).
- **2.3 C1 wait-time anchor** — sharpen + **golden assertion enforcing the literal anchor** ("5+ years" OAP Core; ban
  "several years"); fold in grounded CRA/DTC ~8-week + CPP-D 120-day figures (`external_wait_time_sources.md`); never
  fabricate where absent (D10).
- **2.4 C3 surface held salient figures** (cite Layer 1 concrete counts that ground the answer; scope to grounding,
  not decoration; assertion on Tests 1/9).
- **2.5 batch** — D5 Impact-on-Other-Benefits · D6 effects-not-diagnosis · D7 appeal-window · D8 retroactive-window ·
  D9 eligible-vs-excluded (from fund_spend_catalog) · D11 plain-language glosses · D15 ODSP Determination Package ·
  D17 what-you-do/what-they-do. **C4** landscape-completeness = the composition of 2.1+2.2+D8 on Test 16 (assertion,
  not a separate rule). All guided by **D28** (par is the floor; win by reasoning more accurately over the data).
- **2.6 D24 ask-age-early + D4 education-not-gating guardrail** — D4 add a golden scenario to confirm it doesn't
  over-deflect (register flags it needs-validation).
- **2.7 Value Preview (lead item)** — ship **only the safe range version** (bucket by form-of-help; sum *only* fixed
  statutory amounts into a firm floor; phased/means-tested/waitlisted as a conditional "up to" ceiling; **no grand
  total**; certainty-labeled; trigger = Discovery STOP). **Golden assertion against any summed phased total.**
  Precise per-bucket totals **deferred to F19** (already captured in the F19 roadmap entry). Highest under-fire risk
  ([[prompt-iteration-ceiling]]); if it doesn't land on prose, → F8, don't block the rest of the cycle.
- **3.1** fix the stale v0.8.1 "verification run pending" header on the version rev. **3.2** scenario-#7 honest-tic
  leak = a watch-item during the voice work (intermittent, non-reproducible), not a blocker.

**SETTLED — INCLUDE (finalized 2026-06-23 after discussion):**
- **2.8 C2 brevity/progressive-disclosure** — sharpen the *discriminator* (broad-but-thin query → lead-with-one-thing
  + offer; deliberate whole-landscape ask → full) **+ the caseworker-floor-then-invite-more lens** (owner 2026-06-23):
  lead with the confident-applicable set we *know* applies ("from what you've told me you qualify for the DTC and the
  CCC at a minimum"), name that as the floor, then invite the one or two specifics that would unlock more ("if you can
  tell me about X or Y, there may be more") — resolves the brevity tension by sequencing certainty, and dovetails with
  the Value Preview's firm-floor/conditional-ceiling frame + the Discovery ask-one-thing rule. Plus a Test-28 detector
  assertion (max_chars + must-include the offer line). Accept it may not fully land → F8 fine-tune candidate; blunt
  `max_chars` can't tell good-long from bad-long — that judgment is the fine-tune target.
- **2.10 D13 challenges (A only)** — **no separate rule**; the situation-grounded version (waitlists, T2201-doctor
  delay, threshold-edge) is already delivered by 2.3 + the evidence-requirement rule + threshold-edge — **fold the
  "what commonly trips families up" framing into those**. The curated **"common challenges" knowledge field** (B —
  experiential gotchas not in structured data) is **deferred to the roadmap parking lot**.

**DEFERRED to the roadmap (data-gated; captured 2026-06-23):**
- **2.9 Capacity decision aid, Half 2** — keep Half 1 (lead-with-the-capacity-question, already grounded in Reasoning
  pattern 4, ships); **defer Half 2** (the 3×3 instrument×domain grid + HCCA substitute-decision-maker hierarchy +
  supported-decision-making + microboards) — `prog_sda_legal` is thin there; surfacing it now = ungrounded legal
  specifics. → roadmap parking lot (capacity/legal-mechanism Layer 1 enrichment via `layer1-program-deepdive`;
  `beta_resource_research.md` §6).
- **2.10 Half B** — the curated "common challenges" field → roadmap parking lot.

**ALL REVIEW ITEMS NOW CLOSED.** Next: implement (M3.2 data wiring + the prompt rules + golden scenarios/assertions),
then the spend estimate → owner-gated golden run (affected-subset → full).

**IMPLEMENTED 2026-06-23 (prompt v0.9.0 = AD v1.1, DRAFTED — pending the owner-gated golden run).** Landed:
- *Data:* 3 navigator `local_resources` rows (OIFN/Plan Institute/Pathway to Benefits, all verified live), 2 Passport
  `program_interactions` rows (new `eligibility_rule` enum added to `validate_data.py` + `schema.md`), the Passport
  carryover correction. Validation passes (95 interactions / 82 local resources / 82 catalog rows).
- *Wiring (`build_alpha_context.py`):* `action_url`/`alt_action_urls`/`appeal_window`/`retroactive_window`/
  `funding_period_rules`/`program_mechanics` into `COMPACT_FIELDS["programs"]` (last two truncated); `fund_spend_catalog`
  as a new served block (all 82 rows); `schema_compact_summary()` counts now data-derived from `len(rows)` (1.5).
  Served compact ~182K→~205K tokens (under the ~280K ceiling).
- *Prompt (`alpha_system_prompt.md` v0.9.0):* the URL/action-source strategy (floor ≥1 + ceiling ~5 + action-vs-explainer
  both-framing); Rules 4–5 (surface held figures C3 + wait-anchor C1); the "Surfacing the operational layer" section
  (D5/D7/D8/D9/D15/D17); the Value Preview section (2.7); the brevity discriminator + caseworker floor-then-invite
  (2.8); the DTC true-cascade-vs-independent fix (2.1); the education-not-gating guardrail (D4); D6 effects-not-diagnosis;
  D11 positive gloss; coverage prose synced (95/82). Stale "verification pending" header fixed (3.1).
- *Golden (`golden_scenarios.py` + `golden_assertions.py`):* 6 new scenarios (36 action-source · 37 Value Preview ·
  38 appeal-window · 39 eligible-vs-excluded · 40 payee-exclusion · 41 brevity) + tightened Test 30 (ban "several
  years," require the 5+/7-yr anchor) and Test 16 (≥1-link floor). Harness parses; 40 scenarios; against the *old*
  results file 16+30 flip RED as intended (old-prompt answers fail the new floor), 9+11 are pre-existing stale-baseline/
  honest-tic residual (untouched).
- **VALIDATED 2026-06-24 — full 40-suite golden run (owner-approved, $9.88, 98% cache, 0 errors).** Result
  **32 PASS / 8 FAIL** (evidence `golden_test_results_v090_full40_2026-06-24.json`). After calibrating over-strict
  new assertions to the verified-good answers (the documented "calibrate to the known-good run" workflow — every
  answer read by hand first), the 8 failures decompose cleanly: **7 = the known honest-tic** (Tests 4/15/25/27/29/30/33,
  ~17%, flat vs v0.8.1's 15% — the F8 voice residual, NOT an AD v1.1 regression; incl. the mid-generation leak variant
  on T29, see `voice_calibration_log.md` VC-4) + **1 genuine AD-content finding** (Test 16: a long landscape answer
  gave RDSP grant/bond *amounts* but dropped the *threshold numbers* — the brevity-vs-RDSP-floor tension; single
  instance, the prompt rule already mandates the thresholds). **All 6 new AD v1.1 scenarios pass; zero content
  regressions.** The new behaviors confirmed working in the actual answers: action-source T2201 linking + both-framing,
  the bucketed Value Preview (ranges, no grand total, no computed phased $), proactive appeal window, eligible-vs-excluded
  spend, the Passport payee rule, the brevity floor-then-invite shape, C1 wait-anchor ("5+ years"), C4 ≥1-link floor,
  DTC cascade-vs-independent, effects-not-diagnosis.
- **Remaining: owner push/deploy decision.** AD v1.1 content is validated; the honest-tic is a separate pre-existing
  voice workstream (→ F8), and the Test-16 RDSP-threshold drop is a single-run brevity-tension watch item.

**v0.9.1 — voice/proactivity tuning (owner-directed 2026-06-24; DRAFTED, pending a golden run).** A small follow-on
cycle on top of validated v0.9.0, doing A + B + D and explicitly NOT C:
- **A — opening register:** recast Voice principle 2 to acknowledge the *situation* and pivot to help in one sentence
  ("With [situation], this can be a lot to navigate — let's help"); banned the emotional-mirror opener ("you're holding
  a lot," "I can only imagine") + added a **third pre-send scan** + a universal golden guard; retuned exemplars
  (removed Exemplar B's "Straight answer:" which taught the banned straight-frame).
- **B — proactivity confidence-gating (three buckets):** Discovery → SURFACE now classifies each adjacent benefit as
  *applicable* (state it) / *inapplicable* (silent, or why-not) / *uncertain* (don't name the speculative program;
  **invite the gating fact with an open, non-leading question**), and applies invite-to-expand even on a narrow query.
  New golden scenario 42 (physical-disability child + DTC, autism withheld → surface CDB, elicit openly, don't name OAP).
- **D — RDSP-floor guardrail:** one line so the Value Preview's ranges + progressive disclosure don't compress away
  the inline correctness floors (RDSP grant/bond thresholds) — fixes the v0.9.0 Test-16 drop.
- **C deliberately untouched** — the honest-tic + the v0.9.1 opening register are now logged as **F8 enforcement
  targets** (roadmap F8 updated); prose lands them only partially ([[prompt-iteration-ceiling]]). The rules + golden
  guards written now ARE the F8 spec/eval.
- Suite now 41 scenarios; served compact carries v0.9.1.
- **VALIDATED 2026-06-24 — full 41-suite run (owner-approved, $10.21, 98% cache, 0 errors).** After calibrating the
  same narrow-regex false-fails (read each answer first), **36 PASS / 5 FAIL — and all 5 fails are the honest-tic**
  (Tests 9/10/23/27/30, ~12%, the F8 residual). **Zero content failures, zero regressions on A/B/D.** Confirmed in the
  actual answers: **A** — no emotional-mirror opener anywhere; the situation-and-pivot shape appears verbatim (Test 28:
  "With a new autism identification and a whole system ahead of you, the landscape can be a lot to navigate — let's get
  you oriented…"). **B** — Test 42 passes (surfaced CDB, elicited the uncertain bucket openly, did not recommend OAP or
  presume autism); Tests 39/40 are model proactivity answers. **D** — Test 16 passes with the RDSP grant/bond thresholds
  back inline. Evidence `golden_test_results_v091_full41_2026-06-24.json`. The honest-tic stays the only open item → F8
  (logged). **Remaining: owner push/deploy decision for v0.9.1.**

**EXCLUDED / not this cycle:** D14 (F-Words framing, skip), D16 (peer vignettes, sourcing risk), D19/D23/D25
(F18/F19/FUT UI), D21/D22 (positioning), and AD-doc capacity grid + common-challenges field (data-gated, above).

### AD v1.2 — candidates queued (2026-06-24, not started)

- **Broaden in-answer discovery to the FULL audit gate-set** — today the Discovery section wires only the *top-tier*
  priority shortlist (province → age+documentation → DTC/DSO/ODSP → income, the P1 of `question_priority_ranking.md`).
  It does **not** reason against the fuller `question_map_audit.md` gate-set (e.g. **G1 post-secondary enrollment**
  for BSWD/CSG; **G2 housing-need** for the ~24 means-tested local housing/rec programs). v1.2 candidate: have the
  model probe these situationally too — buildable now, no accounts needed, testable with golden scenarios. (Distinct
  from the *persistent* map-filling, which is Layer 2 / F6 — see [[question-design-architecture]].)
- **Honest-tic + opening register** remain **F8 enforcement targets**, not prose items — don't re-litigate in prose.

---

## The core tension

A good answer lives between two failure modes:
- **Too long → overwhelming.** A wall of programs/text buries a tired caregiver — the opposite of help.
- **Too short → not valuable.** A one-liner that doesn't actually move them forward.

The target is the *right amount, in the right shape, with the right hand-offs* — calibrated to who's
asking and what they can do next.

## Length, order & structure — the working logic *(synthesis, 2026-06-16)*

*First real attempt to answer the core tension above, by pairing the resource teardown
([`resource_teardown_leah.md`](resource_teardown_leah.md)) with the eight beta notes. Working logic, not
settled — but evidence-led.*

**The tension is mostly an artifact of genericness — dissolve it before trying to balance it.** The
teardown found the static documents are long *because they're generic*: the 30-page Passport guide
collapses to ~4 facts once you know the family; the 37-page York directory collapses to a handful of
nearby, age-appropriate programs. For a document that must serve every reader at once, completeness and
brevity genuinely fight. Antonio isn't that document. When an answer is scoped to one person, *complete*
means "everything that applies to **them**" — which is small. So the short-but-misses-things fear is
mostly a fear of the wrong tool.

- **Principle 1 — applicable length, set by the person asking; filter, don't truncate.** The goal isn't
  *short* — it's *applicable*. Brevity is a side effect of scoping to one person, not the target. **The
  person asking — their situation, persona, and moment — is the driver of what surfaces:** we filter the
  whole landscape to them, then state what's left in full. Short-by-truncation is what drops things (the
  real worry); applicable-length-by-personalization doesn't, because nothing *applicable* is removed.
  *(Gabe B. "their own book"; Christine A. "built for her, not generic"; the teardown's inverse-length
  finding — long only from genericness.)*
- **Principle 2 — completeness lives in the structure, not the surface.** Everything applicable still
  exists; it is layered, not dumped. Three holders: (a) the **surfaced answer** = the few things that
  matter now; (b) **progressive disclosure** = depth on request; (c) a **background to-do list the
  *service* keeps**, so the user is never handed the whole list at once. This is how "short" and "nothing
  slips" coexist — and it's the design choice behind *we hold the list, we don't walk the user down all
  of it* (vs. the paper worksheet, Asset 2, which must hand the parent the whole list because paper can't
  hold it for them). Sophie P.'s "glaze over" is what dumping the list looks like.

**Default answer shape *(working template)*:**
0. **Orient — "here's where you are."** One or two sentences (or a tiny table) placing the person in the
   landscape and naming the focus given their situation — *"Since Neil is 20 with [needs], the pieces
   that matter most for you are X, Y, Z; here's where to start."* Not a flowchart — a grounding line. It
   doubles as a trust signal (we understood you) and a discovery move. *(Asset 1's spine, generalized —
   owner's lesson, 2026-06-16.)*
1. **The one next thing** — the single highest-value action now. *(Gabe B. "most valuable quick win";
   Sophie P. lead-with-one-thing.)*
2. **The rest that applies, ordered** (logic below) — scannable: grouped, or a table when comparable.
3. **Depth on request + deep links** to the real source door, with last-verified dates.

*(Background: the full applicable to-do list, held by the service.)*

**Ordering logic — sequence within the applicable set:**
1. **Dependency first.** Gating actions that unlock others lead — apply to DSO before ODSP/Passport
   because it unlocks both (the teardown's single highest-value reasoning). Out-of-order here costs most.
2. **Then time-sensitivity, then value.** Long waitlists and deadlines next — apply now so the clock
   starts (OAP ~7-yr / DSO waitlists; Gabe B.'s wait-time ask) — then highest-dollar.
3. **Then proactive surfacing** of applicable-but-unasked, framed as "you may also be entitled to…"
   *(the CCC case; Christine A. / Leah B. proactivity).*

**On "ruthless scoping" — it is *not* a rule of three.** The teardown praised the 3-program docx (Asset
6) for *ruthless prioritization*, not for the number three. The rule is: surface what matters **most**
first, then keep going as far as genuinely applies — sometimes that's two items, sometimes eight. Lead
with the most important; be additionally comprehensive after — never padded, never capped at an
arbitrary number.

**The right length is a function of who's asking and where they are — not a fixed number.** Calibration
(extends the per-persona lens below):
- **Newly-diagnosed / overwhelmed** *(Gabe early; Sally & Mike's "denial" moment)*: orientation + the
  one next thing dominate; guard hardest against overwhelm.
- **Experienced / high-needs** *(Leah; Sally & Mike)*: less orientation, more specific cross-program
  reasoning and *what's safe to do* (the ODSP-cliff fear) — they don't need the landscape, they need the
  edge case.
- **Professional** *(Chris C.; Sophie P.)*: more comprehensive, table-shaped, source-linked — they
  absorb detail and judge trust by it.
- **Adjacent** *(Lynn; Mike A.)*: forwardable — short enough that the caregiver they send it to reads it.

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

## Format & structure patterns — shapes worth borrowing *(catalogue, from the teardown + betas)*

*Concrete answer shapes, each with when it earns its place. Sourced from the documents caregivers
actually keep ([`resource_teardown_leah.md`](resource_teardown_leah.md)) and beta asks — examples to
reach for, not a rigid menu. The "Asset N" tags point at that teardown.*

> **More borrow-worthy patterns (2026-06-18, Planning Network teardown — see
> [`planning_network_teardown.md`](planning_network_teardown.md) §A2/§A4):** the **"Impact on Other
> Benefits" module** (proactively answer "will this hurt what I already get?" before asked — the
> bidirectional value prop); the **"effects, not diagnosis"** DTC reframe + proactive **appeal-window**
> mention on a denial; the **eligible-vs-excluded expense contrast** ("will this be reimbursed?"); the
> **honest numbered timeline** with "this takes months" for waitlisted programs (the wait-time-clarity
> item); the **honest disqualifier** ("not now if you're in crisis"); the **"doesn't belong to you yet"**
> clawback gloss; and inline **max-dollar amount + official-link-per-benefit** (borrowed from the Disability
> Benefits Compass competitor). The teardown also specs the **two-tier RDSP calculator + clawback-penalty**
> shape for the F19 estimator.

- **Orientation line / "here's where you are."** 1–2 sentences (or a tiny table) at the top, placing the
  person in the landscape and naming the focus. *When:* most answers; most valuable for the
  newly-diagnosed. *(Asset 1 spine; owner's grounding lesson 2026-06-16.)*
- **Question-as-heading.** Organize a multi-part answer around the person's own questions — *"Where do I
  start?", "How much will I get?", "How do I get paid?"* *When:* the answer spans several sub-questions or
  a process. The single best navigational pattern in the corpus. *(Asset 5, MCCSS Passport guidelines.)*
- **Comparison table.** Side-by-side on decision-relevant axes when the person must **choose or compare**
  — e.g. *programs × wait × income threshold × benefits × documents required*, or college/day-program
  options × cost × cohort × level. *When:* roughly three or more comparable options sharing attributes,
  or any genuine choice; a table digests faster than prose here. Renders as markdown (the app supports
  it). *(Asset 1 college chart + Gabe B.'s explicit table ask; show dollars **monthly**, per Chris C.)*
- **Grouped, checkable list.** Items clustered by life-domain or decision, scannable, with age/timing
  printed on each item. *When:* a transition with several parallel tasks. *Caveat (the real tension):*
  prefer the service hold the full list and surface a manageable slice — don't hand over the whole
  worksheet. *(Asset 2, NB Next Steps.)*
- **Inline jargon gloss / sidebar.** Define a term of art in place — "DSO," "trustee," "Person Managing
  Funds" — without breaking the main line. *When:* any unavoidable jargon. *(Asset 4, ODSP handout.)*
- **Worked example for a counter-intuitive rule.** Show the rule happening with real, **monthly** numbers
  — the ODSP earnings deduction, Passport's fiscal-year accounting. *When:* a rule is commonly
  misunderstood. *(Asset 4 "Sarah" + Asset 5 MAA; monthly framing, Chris C.)*
- **Deep link to the real source door.** Route to the actual application/source page, oriented, with a
  last-verified date — don't reproduce the government. Christine A. valued clearly-labelled hyperlinked
  titles where she knew exactly *why* she was clicking. *When:* every actionable item. *(Asset 3
  checklist; extends "hand off, don't impersonate.")*
- **Non-obvious surfacing.** Proactively raise the high-value thing the person didn't know to ask — the
  DSO→ODSP medical-eligibility shortcut, the segregated-fund / Henson-Trust asset exemptions, the CCC,
  the evidence/assessment requirement behind a named condition. *When:* the situation implies an
  applicable-but-unknown benefit or a costly gotcha. The highest-leverage move in the corpus. *(Asset 4 +
  the CCC and assessment-requirement proactivity cases.)*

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
- **Sally W. (caregiver, daughter 36) — Passport deep-dive email, 2026-06-24:** an expert user's account
  of *administering* an active Passport allocation → four answer-design signals. **(1) Proactively surface
  the cashflow fixes:** her stated worst part for low-income families — *"come up with the money up front"*
  — has two answers already in Layer 1 she didn't name (a **hardship advance** + the **TPR** no-upfront
  service option). Classic proactivity: data has it, the answer should surface it. **(2) Connect problem to
  tool:** she hand-maintains a spreadsheet *and* "looked at **My Direct Plan** but haven't really used it"
  — MDP is built to do exactly that; a good answer links her *problem* to the *tool that solves it*.
  **(3) Correct gently:** she believes Passport eligibility is "based on the DTC" — it flows from the **DSO
  eligibility letter** (functional assessment), not DTC (reliability/Trust). **(4) Operational answers need
  operational detail** — for an *enrolled* family the eligible-vs-excluded categories *and* the receipt
  mechanics (PDF/JPEG, invoice number, no credit-card slips, the deadline) are the answer; this is the
  shape of the proposed **B6** job (completeness lives in the structure). Also seeds the **action layer**
  (auto-categorize receipts → running total = the do-it-for-me form of B6; F15/F18). Full notes:
  `notes/user_feedback/2026-06-24_caregiver_SallyW_passport.md`.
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
- **Resource teardown — the documents Leah actually uses (2026-06-16):** four-lens teardown of eight
  static assets a real caregiver kept for years ([`resource_teardown_leah.md`](resource_teardown_leah.md)).
  Anchors the *Length, order & structure* logic and the *Format & structure patterns* catalogue above.
  Core finding: **enumeration is the solved job; filtering / sequencing / cross-program reasoning /
  freshness / continuity is the unmet one** — usefulness to a tired parent runs *inverse* to length,
  because the long docs are long only from genericness. Cautionary case for freshness: a confident
  explainer on stale numbers (the ODSP handout's $200 earnings exemption, raised to $1,000 in 2023) is
  worse than a vague one.

- **Phase-3 data-gate golden run (2026-06-23) — 5 answer-design concerns, 0 data regressions.** The full
  34-scenario suite, run to validate the Phase-3 row-build (95→127 programs + the deep-dive served edits),
  passed clean *on data*: 29 pass / 1 fail / 5 concern, graded by two LLM-judge passes. The 1 fail (#7) was a
  transient generation artifact ("…and the honest / Let me start again." leaked into the output), confirmed
  non-reproducible on re-run — **not** a data bug. *Lead worth a look in the voice/AD work:* the truncated text
  was about to say "the honest" — so this is plausibly the **v0.8.1 honest-tic pre-send scan firing
  mid-generation** (catching the tic, aborting, restarting), with the abort leaking. Intermittent; ties to
  `voice_calibration_log.md` VC-4 (residual ~15% tic). The 5 **concerns are all answer-design**, and they re-confirm known items
  *against the live model*:
  - **C1 — wait-time clarity not firing (#30).** For OAP Core the model said "typically several years," not the
    held "**5+ years**"; the wait-anchor should be stated specifically and front-and-centre. *Reinforces the F7
    wait-time item — the v0.7.1 rule isn't landing reliably.*
  - **C2 — brevity / progressive-disclosure slipping (#28).** A broad "what's for us?" query produced a full
    program survey instead of lead-with-the-requirement + one-next-action + offer-to-expand.
  - **C3 — held salient figures omitted (#1, #9).** Layer 1 carries concrete numbers (OAP **88,175 registered /
    67,509 waiting**) that ground and credibilize an answer; the model dropped them. *New observation: when a
    salient figure is in Layer 1, prefer to use it.*
  - **C4 — landscape-answer completeness / citation (#16).** A broad answer dropped the inline action link, an
    adjacent applicable credit (METC), and the DTC **10-yr retroactivity** window. *Reinforces the AD-v1.1
    URL-budget + the D8 retroactive-window + adjacent-credit proactivity.*
  Several are "the rule exists but doesn't fire reliably" — the [[prompt-iteration-ceiling]] signal that some
  may need more than a prompt rule. **All 5 feed the V1.1 include/exclude review (next session — see the gated
  flow in `next_session_phase3_ad_surfacing.md`).** Source: `golden_test_results.json` + the two judge passes.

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
- What's the default answer length/shape, and what makes us deviate from it? *(Working answer now in
  *Length, order & structure* above — applicability sets length; persona/moment calibrates it.)*
- How do we present a *task list* without it feeling like a burden (the thing caregivers are already
  drowning in)? *(Working direction: the service holds the full list; the user sees a manageable slice —
  Principle 2. The open part is the **background-list** question below.)*
- **The background to-do list vs. the walked-through list.** If the *service* holds the full applicable
  task list (Principle 2), what does the user see of it, and when — a progress view, a "what's left" on
  request, periodic nudges? The paper worksheet (Asset 2) hands over everything because paper must; our
  advantage is holding it for them — but they still need to *feel* it exists and is covered, or holding
  it reads as hiding it. *(Owner, 2026-06-16; partly a front-end question.)*
- How many programs is "enough" in one answer before we should split or sequence? *(Reframed: not a
  count — surface the most important first, then as many as genuinely apply; see "not a rule of three"
  above.)*
- How do links render so they help rather than scatter attention? *(Christine A. valued clearly-labelled
  hyperlinked titles — she knew exactly why she was clicking.)*
- **Free-form generation + its tone.** Should Antonio *draft* the open-ended narrative answers forms
  demand ("describe how your child struggles"), given it knows the family? If so, the **tone is
  load-bearing**: deficit-accurate enough for funding, without forcing the parent to dwell in the
  negative spiral (Christine A.). The drafting itself sits on the help-maturity ladder (populate forms);
  the *tone judgment* is squarely answer-design. The same capability extends to **handoff / onboarding
  documents** generated from the family profile (e.g. briefing a new government care worker — Leah B.).
