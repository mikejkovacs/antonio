# Plan — Action-source coverage: Planning Network teardown → Layer 1 audit → AD v1.1 surfacing

**Status:** proposed plan v0, 2026-06-18 — **pending owner ratification.** Captures the structured approach
for closing the "get the user to the action source" gap, across both halves (Layer 1 data + the product's
answer behavior). Grounds the future sessions this work needs. Adjust in place as the owner ratifies.

## Why (the trigger)

Antonio's job is to help people *understand* — and once they understand, get them to where they *act*,
faster. Today we mostly link **explainer** pages, not the **action source**. Concretely: for the DTC we
carry the *how-to-apply* article, not the **T2201 form** itself
(`https://www.canada.ca/en/revenue-agency/services/forms-publications/forms/t2201.html`). Audited across all
95 programs, `apply_url` reaches a direct form/portal in only **~26 cases (7 direct forms + 19 portals);
≈73% (~69) point to info/overview pages** — and the 7 true forms are almost all Hamilton municipal PDFs.
So it's **half a data gap, half a surfacing gap**, and the data half is a **hard dependency** of the
surfacing half.

## The problem in one line

> We can't surface the action source until we *carry* the action source. **Fix the data half first
> (Layer 1), then the product half (answer design).**

## How this runs across sessions (the baton-pass protocol)

This doc is the **stable spine** — it persists across sessions and is the single source of truth for status
+ protocol. Work runs as a chain of single-phase sessions:

1. **Start** a session by pasting that phase's **kickoff prompt** (a `notes/next_session_phaseN_*.md` file),
   which points back at this doc.
2. **Execute** the phase's **milestones** until the **Definition of Done (DoD)** is met.
3. **Check in** with the owner at the phase's named **gates** (schema decisions, any paid golden run, any
   push/deploy) — never blow through those.
4. **Close the session:** when DoD is met, (a) update the **Status tracker** below, and (b) **write the next
   phase's kickoff prompt** — informed by what was actually learned (we can't pre-write it; Phase 1's
   findings shape Phase 2's prompt, etc.) — saved as `notes/next_session_phase{N+1}_*.md`.
5. **Hand off:** tell the owner "Phase N closed; start Phase N+1 in a fresh session with `[prompt path]`."

Only **Phase 1's kickoff prompt exists now** (`notes/next_session_phase1_planning_network.md`). Phases 2 and
3 prompts are written at the *end* of Phases 1 and 2.

## Status tracker

| Phase | Session | State | Kickoff prompt | Next-prompt to write on close |
|---|---|---|---|---|
| 0 — groundwork | (this session) | ✅ done | — | — |
| 1 — Planning Network teardown | done 2026-06-18 | ✅ done | `notes/next_session_phase1_planning_network.md` | ✅ Phase 2 prompt written |
| 2 — Layer 1 audit + action URLs | done 2026-06-22 | ✅ **COMPLETE + pushed** (store-only; incl. Passport deep-dive; IF/navigator rows + 2 Passport interaction rows + carryover correction deferred to P3 gate) | `notes/next_session_phase2_layer1_audit.md` | ✅ Phase 3 prompt written |
| **2.5 — Layer 1 Comprehensiveness: toolkit + conviction sweep + implementation** | in progress | 🔄 **2.5a toolkit ✅**; **2.5b CENSUS ✅ COMPLETE 2026-06-22**; **deep-dive tier underway** — DONE: SSAH, ODSP (prior), **DTC + CDB + RDSP** (2026-06-22 federal Chrome-MCP block; all 3 STRONG; store-only mechanics applied + committed `e6321a8`; served findings + 5 census-found federal rows queued in `phase2.5_validation_findings.md`; artifact `notes/phase2.5_federal_deepdive.md`). **REMAINING Tier-1:** DSO, Passport, ACSD, OAP, ADP (provincial, WebFetch) + provincial census-found (SDA + early-childhood cluster); then **Tier 2** (FMHC, Enhanced Respite, Trillium…) | `notes/next_session_phase2.5b_conviction_sweep.md` | Phase 3 prompt UPDATE on close |
| 3 — AD v1.1 surfacing | pending | ⏸ **ON TEMPORARY HOLD** (resume after 2.5) — prompt written but **must be reviewed/updated** for new context before resuming | `notes/next_session_phase3_ad_surfacing.md` | — (chain ends) |

**Why Phase 2.5 was inserted (owner, 2026-06-22).** Phase 2's action-source pass — then a beta user's Passport
materials — surfaced that we *keep finding holes* when we touch Layer 1: missing **depth** within a program
(Passport's service options / PMF / payee rules / carryover) and the risk of missing **whole programs**
(breadth). Root cause: narrow framing, modeling from landing pages not source documents, no coverage rubric,
no completeness-critic. Fix = build a reusable **toolkit** before going further, then run it over Layer 1 to
reach **"world's-best Layer 1" conviction** (the explicit bar before Layer 2 is ever considered). Phase 3
(answer design) is the natural pause point — it's golden-gated and benefits from a fully-comprehensive Layer 1
underneath it.

**Phase 2.5 shape (the four-level model → four skills + an orchestrator, in a dedicated skills folder):**
- **Skill A — Landscape Census (breadth):** "are we missing programs?" — coverage grid (category × jurisdiction
  × life-stage) + multi-source triangulation (federal Benefits Finder, Ontario benefit pages, Disability
  Benefits Compass, Planning Network, 211, MCCSS/AccessOAP lists, beta users) + a breadth-critic.
- **Skill B — Area Onboarding:** add a new geography (wraps the existing `landscape_onboarding_runbook.md` §4).
- **Skill C — Program Deep-Dive:** model/review ONE program to caseworker depth — the shared **rubric** (the
  ~12-dimension JTBD grid) + source-document anchoring + verify-to-source + the expert-caseworker
  completeness-critic + loop-until-dry. (The Passport deep-dive is the proof-of-method to validate against.)
- **Skill D — Refresh:** periodic re-verify on cadence (wraps the runbook §8 freshness path).
- **Orchestrator skill — "Layer 1 Review":** the meta-description of how A/B/C/D compose; invokable in part or
  in full (e.g. census→deep-dive = the conviction sweep). Plus a memory ([[layer1-comprehensiveness-model]])
  holding the model so it's always in context.
- **Conviction sweep (2.5b):** run **A first** (confirm the set), then **C tiered** (Tier 1 core → Tier 2
  rich-mechanics → Tier 3 simple). **Gate-awareness:** store-only field additions need no gate, but the sweep's
  **served** additions (new program rows, new requirements/evidence/interactions/local_resources rows) are
  golden-gated → owner-approved run, or they batch into Phase 3's gate.
- **Exit criteria for "Layer 1 conviction":** census complete + deep-dive clean over Tier 1–2.
- **2.5b is sweep + IMPLEMENTATION, not just discovery (owner, 2026-06-22).** The point of the sweep is to
  *propagate what we learn back into Layer 1 as structured data*, not just to find gaps. Implementation splits
  by the gate: **store-only findings are WRITTEN into Layer 1 during the sweep** (gate-free); **served findings
  are fully specified into the queue** (exact table/column/values) and **WRITTEN + validated + shipped at the
  single Phase 3 golden gate** (a served write can't be regenerated-and-deployed without the golden run). So
  the comprehensive Layer 1 is store-only-implemented in 2.5b and served-implemented at Phase 3. *(Mechanic TBD
  at sweep start: hold served findings as the exact-content queue, or stage them on a branch as real-but-unmerged
  data — either way they go live only at the Phase 3 gate.)*
- **Locked sequencing & gate-batching (owner, 2026-06-22):** the order is **2.5b conviction sweep → update
  the Phase 3 prompt → single Phase 3 golden gate.** During the sweep, **store-only findings are applied
  gate-free as we go**; **all served/golden-gated findings are QUEUED and bulked into the one Phase 3 golden
  run** (Phase 3 changes the served prompt anyway, and the answer-design rules should be validated against the
  *final, comprehensive* Layer 1). Mitigate big-batch regression risk with affected-subset-first, full suite as
  the final gate ([[gated-opus-run-approval]]). The **SSAH fabricated `$1,000–$7,000` value** is a served fix →
  **bulked into Phase 3** (owner: small known beta set, no need to hot-fix it sooner). Validation findings so
  far are queued in [`phase2.5_validation_findings.md`](phase2.5_validation_findings.md); the sweep appends to it.
- **Toolkit built (2.5a) ✅ 2026-06-22** — five flat skills under `.claude/skills/layer1-*` + the shared rubric;
  `layer1-program-deepdive` validated on SSAH + ODSP (PASS). Remaining in 2.5: owner review of the skills →
  run the sweep (2.5b).

**Planning Network decision register feeds this chain.** Phase 1 produced
[`planning_network_decisions.md`](planning_network_decisions.md) — 29 owner-ruled decisions. The
**data/Layer-1** ones (D2, D10, D12, D-data-1…7) are folded into **Phase 2**; the **answer-design** ones
(D3–D24, per bucket P3) are folded into **Phase 3** (Phase 3 = answer design, as the owner framed it). Future
/ roadmap items (D1, D19, D23/F19, D25, D27, D29), a positioning pass (D19/D21/D22), and an early standalone
(D26 — hands-on Compass teardown) sit outside this chain. See the register's *Resolutions & sequencing*.

## Milestones, Definition of Done & check-ins (per phase)

**Phase 1 — Planning Network teardown.**
- *Milestones:* (M1.1) enumerate the federal + provincial resource libraries + Professional Services
  Directory + Benefits Wayfinder; (M1.2) read each resource page, follow internal + external links, capture
  the gov **action URLs** they point to; (M1.3) **lessons** 4-lens teardown (answer-design / positioning /
  UI / JTBD + Benefits Wayfinder competitive study); (M1.4) **lead-list** (candidate action URLs per program
  · coverage gaps · provider-directory leads); (M1.5) resolve the directory in/out decision (#5 above).
- *DoD:* lessons + lead-list committed; this tracker updated; **Phase 2 kickoff prompt written** (folding in
  the lead-list + scope refinements).
- *Check-in:* confirm the coverage-gap list + directory in/out with the owner before they harden into P2 scope.

**Phase 2 — Layer 1 audit + action-URL propagation (new session).**
- *Milestones:* (M2.1) audit table — all 95 programs × URL columns, explainer-vs-action, last_verified;
  (M2.2) **schema decision** — add the `action_url`/`form_url` column, document in
  `local_data_schema_decision.md`, register in `validate_data.py`; (M2.3) research + **verify each URL to the
  live gov source** (Phase-1 leads + WebFetch / Chrome MCP for 403s); (M2.4) populate additively + validate;
  (M2.5) **regenerate as the FINAL step**, confirm **store-only** (not wired into the served prompt → no
  golden gate), commit.
- *DoD:* column populated/validated/in-sync/committed; audit table + coverage notes committed; tracker
  updated; **Phase 3 kickoff prompt written** (which programs got action URLs; the action-vs-explainer
  framing cases).
- *Check-ins:* (gate) **schema decision** (M2.2); (gate) **push** of the data.

**Phase 3 — AD v1.1 surfacing (new session, owner-controlled).**
- *Milestones:* (M3.1) confirm AD v1.1 items logged + on short-term roadmap; (M3.2) wire `action_url` into
  the served context (`build_alpha_context.py`) + add the answer-design rules (surface action source ·
  action-vs-explainer framing · one-link budget · don't-defer-action); (M3.3) **regenerate (final step)** →
  served prompt changes; (M3.4) **golden validation** — owner-gated, affected-subset first, spend estimate
  up front; (M3.5) if clean, push/deploy.
- *DoD:* changes wired + golden-validated + pushed; chain complete.
- *Check-ins:* (gate) **golden-run approval + spend estimate**; (gate) **push/deploy approval**.

## Phase 0 — already done (this session)

- ✅ **CDB confirmed in Layer 1 and current.** `prog_cdb` (up to **$204.20/mo · $2,450/yr** for the 2026-27
  benefit year; 2025-26 first year was $200/mo · $2,400/yr; started July 2025; **DTC-gated**; ages 18-64;
  verified 2026-05-27) + `prog_cdb_child`. No action needed.
- ✅ **AD v1.1 surfacing items logged** (in [`answer_design.md`](answer_design.md) → AD v1.1): (1) revisit the
  one-link-per-response budget; (2) stop deferring *actionable* links/steps into "want me to go deeper?";
  (3) surface the action source, not just the explainer — with the Layer 1 data dependency noted.
- ✅ **Planning Network navigability confirmed** (static HTML; crawlable via WebFetch, Chrome MCP fallback).

## Phase 1 — Planning Network (Partners for Planning) teardown  *(research; do before Phase 2)*

**What it is.** `planningnetwork.ca` — a non-government association with the most robust, well-structured
static library for *understanding → applying → steps → providers* across federal + provincial disability
benefits, plus a **Benefits Wayfinder** tool (an earlier version of what we're building) and a
**Professional Services Directory**.

**Why before the Layer 1 audit:** it's a curated map that directly accelerates Phase 2 — its resource pages
link to the real government action pages and lay out the steps. Mining it first yields a **lead-list** that
makes the Layer 1 audit more complete and faster. *Do not fully decouple* — Phase 1 feeds Phase 2 — but it
also has **standalone value** beyond URLs, so run it as its own phase.

**Method.** Crawl the resource library (federal + provincial sections), the Professional Services Directory,
and the Benefits Wayfinder; open each `/resources/<slug>` page; follow internal + **external** links (capture
the gov action URLs they point to). WebFetch for the static pages (confirmed working); Chrome MCP fallback if
any page is JS-heavy; sub-agent fan-out over resource pages if volume warrants (as in the Safe & Secure
teardown).

**Two outputs:**
1. **Lessons** (4-lens teardown, like [`resource_teardown_leah.md`](resource_teardown_leah.md) /
   [`beta_resource_research.md`](beta_resource_research.md)): how they structure understand→apply→steps→
   providers; what's borrow-worthy for **answer design** + **positioning** + **UI**; the **Benefits
   Wayfinder** studied as a precursor/competitor; JTBD signal. → feeds the research/answer-design/positioning
   docs.
2. **Lead-list** (structured, feeds Phase 2): candidate **action/form URLs** per program (to verify);
   **coverage gaps** (programs / providers / resources we may be missing); **provider directory** leads for
   `local_resources`.

**Hard caveat (same as the books):** Planning Network is **valued but NOT a source of truth** — it can be
stale, and it's a non-gov association. Mine it for **leads + lessons**; **verify every URL and fact against
the live government source before encoding** ([[layer-one-freshness-commitment]]). Their links become
*candidates*, not imports.

## Phase 2 — Layer 1 audit + action-source propagation  *(NEW dedicated session — the big one)*

The owner's approach, ratified and sharpened. **Additive only — we never remove what we have.**

1. **Audit what we have.** Enumerate all 95 programs (federal + provincial + the 5 local regions: Hamilton,
   Toronto, Peel, Halton, York) × the typed URL columns (overview/eligibility/amount/apply/contact);
   classify what each points to (explainer vs action) + note `last_verified_date`.
2. **Understand it / intent.** Confirm the typed-URL intent model and decide the **action-source
   representation**: a new typed column (e.g. `form_url` / `action_url`) vs. disciplined repointing of
   `apply_url`. Record as a schema decision ([`local_data_schema_decision.md`](local_data_schema_decision.md)).
3. **Research pass (all of Layer 1).** For each program, find the most **action-proximate** URL (the actual
   form / application / portal), using the Phase 1 lead-list + **direct verification against the live gov
   source** (WebFetch; Chrome MCP for Canada.ca 403s per [[chrome-mcp-for-canada-ca]]). Large — plan a
   sub-agent fan-out (per-jurisdiction or per-cluster) + a verification pass.
4. **Propagate.** ADD the action URL where it exists (additive). Verify each to source.
5. **Data-integrity discipline (mandatory).** Add the new column to `validate_data.py`; run validation;
   **run `scripts/regenerate_artifacts.sh` as the FINAL step** ([[data-integrity-guard]]). **Golden-gate
   decision:** if the new column feeds the served prompt (i.e. `build_alpha_context.py` surfaces it →
   served-prompt change), an owner-gated golden run is required before push/deploy
   ([[gated-opus-run-approval]]); if it's additive-only (not surfaced yet, like `means_test_rules.csv`), no
   golden run is triggered.

**Why a new session:** large scope (95 programs × verification × 5 local regions), needs clean context +
memory grounding + a fan-out harness. Grounded in: this doc, [[data-integrity-guard]],
[[model-programs-full-depth]], [[layer-one-freshness-commitment]], [[landscape-onboarding-runbook-plan]],
and the Phase 1 lead-list.

## Phase 3 — AD v1.1 answer-design surfacing  *(product half; AFTER Phase 2 data exists)*

Wire the three logged AD v1.1 items into the prompt + golden-validate: always keep the lead/one-next-thing
**action link** inline; don't defer the action into "go deeper"; **surface the action source**. Depends on
Phase 2 (the data must carry the action URL first). Golden-gated (touches the served prompt).

## Sequencing & dependencies

```
Phase 0 (done) ─┐
                ├─► Phase 1 (Planning Network teardown) ──► Phase 2 (Layer 1 audit + action URLs, NEW session)
                │        └─ lessons → answer-design/positioning      └─► Phase 3 (AD v1.1 surfacing, product)
Facebook research = separate parked stream (independent of this chain)
```

- **Phase 1 before Phase 2** (it feeds the lead-list). Not fully decoupled, but a distinct phase.
- **Phase 2 before Phase 3** (data before surfacing — the owner's explicit ordering).
- Phase 1 can be its own focused session **or** the opening step of the Phase 2 session; Phase 2 should be a
  **dedicated new session** regardless.

## Guardrails (apply throughout)

- **Additive, never destructive** — we only add the action source; existing URLs stay.
- **Verify-to-source before encoding** — Planning Network (and any non-gov source) gives leads, not facts.
- **Data-integrity discipline** — validate + regenerate-as-final-step; golden-gate only if the served prompt
  changes; owner approval + spend estimate for any paid run.
- **Not a source of truth** — same framing as the books: lessons + leads, not imports.

## Ratified decisions (2026-06-18)

1. **Three separate, sequential sessions** — Phase 1, Phase 2, Phase 3 each run as their own session
   (Phase 2 alone is too large to combine with Phase 1; Phase 3 is owner-controlled). They are chained by
   the baton-pass protocol below.
2. **Action source = a new additive column** (`action_url`/`form_url`). `apply_url` stays. A program may have
   the action URL, the explainer, **both**, or neither — all valid. The "*both*" case creates an
   answer-design need (reason which to surface + how to frame the pair) → logged as an AD v1.1 item.
3. **Store-only in Phase 2; surface in Phase 3.** Phase 2 populates the column but does **not** wire it into
   the served prompt (so no served-prompt change, no golden gate — like `means_test_rules.csv` today).
   Phase 3 (the answer-design session) wires it in *and* adds the framing rules → one golden gate there.
4. **Phase 3 is deferred but committed:** not done in this chunk. Its precondition is satisfied — all AD v1.1
   items are **logged** in `answer_design.md`, and **AD v1.1 is on the short-term roadmap** (`roadmap.md`,
   near-horizon). The actual prompt work happens later in its own owner-controlled session.
5. **Still open — resolve *during* Phase 1:** is Planning Network's Professional Services Directory in scope
   for `local_resources`, or out (non-gov referral list)? Apply [[disability-relevance-inclusion-rule]].

---

## Local-tier conviction pass — scope note (2026-06-22)

**Q: does the local tier (the 5 onboarded regions) need the same conviction-style deep-dive sweep we ran over
federal + provincial Tier 1–2?** Short answer: **yes, but a differently-weighted, lighter pass — and it is NOT
a prerequisite for the "Layer 1 conviction → Layer 2" exit bar** (that bar is Tier 1–2, now met).

Why local is a different shape:
1. **Federal + provincial are shared across all 5 regions** — one DSO/ADP/Trillium. The Tier 1–2 deep-dive just
   completed covers every region's big-dollar entitlements at once. The local residual is ~49 rows of municipal
   transit / recreation fee-assistance / RGI housing / municipal dental / property-tax relief.
2. **Local programs are thinner on the operational #6/#9 layer** — a rec subsidy is "apply, fee waived"; there is
   rarely a 30-page guidelines PDF with payee-exclusion / fund-mechanics rules to mine. The deep-dive's core
   value (the operational layer) has less to find locally.
3. **Local depth was front-loaded at onboarding.** `layer1-onboard-area` applies the program rubric to each new
   local program at onboard time — unlike federal/provincial, which predated the toolkit and needed a
   retroactive deep-dive sweep. Marginal value of re-deep-diving the 49 local rows is low.

So the local conviction pass re-weights the 4 skills:
- **`layer1-census` per region (PRIMARY)** — the real local risk is **breadth**: is a region missing a whole
  local program a caseworker there would expect (e.g. a benefit Toronto has that Peel's row set lacks)?
  Triangulate each region against its own municipal service directory / 211 / accessibility pages.
- **`layer1-refresh` (PRIMARY)** — local data **rots fastest** (annual municipal budgets move rates; URLs/names
  change; fee-assistance income cutoffs update). This is where the [[layer-one-freshness-commitment]] quarterly
  cadence earns its keep.
- **`layer1-program-deepdive` (SELECTIVE)** — reserve for the **few** local programs with genuine operational
  depth (a region's special-needs housing allocation, a complex rec-funding scheme, a municipal benefit with
  real eligibility/payee rules). Do **not** run a full 12-dimension deep-dive on all ~49 rows.
- Watch the **cross-tier interaction surface** that only appears locally (e.g. ADP-100%-on-ODSP routing to a
  local vendor; a rec subsidy that auto-qualifies on ODSP) — many are already modeled as interactions/
  local_resources; spot-check.

**Recommended sequencing:** after the Phase-3 row-build, run a proportionate local pass = (a) per-region census
triangulation, (b) a freshness sweep on local rates/URLs, (c) targeted deep-dives on the handful of rich-mechanics
local programs. This is the local analogue of "world's-best Layer 1" without burning a full deep-dive on every
municipal fee-waiver.
