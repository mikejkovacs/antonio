---
name: beta-calls-first-learnings
description: "Beta calls (M6) have started. Capture process lives at notes/user_feedback/ (per-call docs + _themes.md rollup). First two calls' dominant signal + the geographic-structure audit they triggered."
metadata: 
  node_type: memory
  type: project
  originSessionId: 2486f328-9bbf-4965-83c3-e9191ea5710f
---

The M6 beta calls are underway (owner runs them; phone-first per `notes/beta_call_guide.md`).

**Capture process (set up 2026-06-10):** `notes/user_feedback/` — **one markdown per call**
(`YYYY-MM-DD_persona_FirstL.md`, anonymized to first name + last initial, committed to the private
repo) PLUS **`_themes.md`**, a *separate consolidation layer* updated with every new call (running
D/A/T tally, repeating patterns, reusable quotes, follow-ups, product/data issues). Call docs = raw
truth; themes doc = where calls add up to "is the hypothesis holding." Template at
`notes/user_feedback/_TEMPLATE.md`; process in that folder's `README.md`. URL-test Neon queries get
appended to a call doc later (decoupled — lag between call and test is fine; match by timestamp via
`/conversation-review`).

**Touchpoints so far (8):** Chris C. (professional, 26-yr Brantford care worker, 6/10), Lynn A.
(adjacent + former de-facto DTC navigator, 6/10), Mike A. (adjacent — wheelchair cost-of-not-knowing +
benefit-consultant disintermediation, 6/10), Gabe B. (caregiver — pre-build discovery 6/1 + **first
PRODUCT TEST** 6/11, tech PM), Sophie P. (professional, York Region school board 18 yrs, 6/12), Sally &
Mike W. (caregivers, daughter 36 DD+T1D, 6/12), Christine A. (caregiver, son 6 autism, 6/15), Leah B.
(caregiver, son 20 Batten disease — referred by Sophie, 6/15). **= 2 professionals, 2 adjacent, 4
caregiver-households.** Reception warm across all; no skepticism yet.

**Dominant cross-call pattern (3/3 — incl. a caregiver voice): "awareness precedes navigation."**
People don't know what they're entitled to, don't come in asking about benefits, often don't know
they exist — surfaced inconsistently by whichever professional (worker / pharmacist / doctor /
disease-org) they happen to meet. The gap starts *higher up the funnel* than navigation. Strong early
validation of the positioning lead. Other surfaced insights parked in `_themes.md`: monthly-vs-annual
dollar framing, the 16–18 transition being more seamless than our research assumed, SIS/"ADDS" 0–4
assessment → allocation, 65+ age-out loss, disease-specific orgs as a discovery channel, benefit-form
confusion, percentage-fee benefit consultants (disintermediation angle).

**Gabe B. product test (first hands-on):** validated the answer experience — not overwhelming, warm,
good direction, actionable quick-win, and the **discovery muscle visibly worked** (asked for age on
partial info). Surfaced concrete answer-design gaps that became the [[answer-design-thread]]'s first
tuning cycle (see below).

**Strong recurring themes (multi-family) + new ones (mid-June):** **"lucky/grateful/blessed"** (4+
families — don't pity-frame); the **deficit "worst day" negative spiral** (3 families — Christine A.,
Sally & Mike W., Leah B. — folded into positioning §3/§9 + answer-design as the free-form-drafting
relief); **caregivers improvise a "one big document" source of truth** (Layer 2 validation — Christine
A., Leah B.); **benefit-loss / ODSP-cliff anxiety** (Sally & Mike W.). New capability asks: **generate
a handoff brief for a new government care worker** (they change/move; family is the only constant —
Leah B., = JTBD E2, in answer-design + positioning §9) and **draft the free-form deficit answers**
(Christine A.). New problem area: the **legal-capacity gap at adulthood** (guardianship ~$10k vs
POA-needs-capacity → no good option — Leah B.; validates the Pooran/CLTO estate-deck assessment).
Families want **self-serve, not gated webinars** (Leah B.).

**Cross-call realization (first handful, 2026-06-12) — problem validated; pivot to solution-design.**
The problem is clearly real and self-evident: people grasp/explain it instantly (scattered benefits,
don't-know-what-you-qualify-for, miss things, keep up with no defined way). **High conviction the
problem exists**; open refinement = is it *not-knowing-it-exists* vs *applying-once-known*. Implication:
tilt remaining beta discovery toward **what help / the solution looks like** (answer design + persistent
proactive help), not just re-confirming the pain. Product framing + the help-maturity ladder now in
`notes/positioning.md` §9 (the "care-worker who never sleeps" model; see [[positioning-doc]]).

**One queued downstream thread (ready next-session prompt):**
1. **Answer-design tuning — the 3 narrow items** (from Gabe's product test): surface evidence/document
   requirements · tactful income question · wait-time clarity. Build the F14 eval harness → baseline →
   cheap iteration → gated Opus validation. Prompt: `notes/next_session_answer_design_tuning.md`. See
   [[answer-design-thread]], [[golden-run-cost-forecasting]] (cost strategy), roadmap F7 + F14.

**DONE (not queued):** the **Layer 1 geographic-structure audit** (triggered by Lynn A.) was run to
conclusion 2026-06-11 — multi-axis model **affirmed**, data sound as-is, R1–R5 wording/structure
updates implemented (commit `5996ae8`), R6 deferred. See [[region-structure-audit]] +
`notes/region_structure_audit.md`. Its old prompt `notes/next_session_layer1_region_audit.md` is
**obsolete** (kept for history, banner-marked DONE).

Relates to [[cmsm-city-program-split]], [[landscape-onboarding-runbook-plan]], [[mvp-validation-criteria]], [[region-structure-audit]].
