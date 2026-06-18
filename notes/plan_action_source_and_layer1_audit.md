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

## Open decisions for owner ratification

1. **Phase 1 scoping:** its own session, or the front of the Phase 2 session? (Recommend: its own focused
   session — it's a meaty teardown + crawl with standalone lessons.)
2. **Action-source representation:** new `form_url`/`action_url` column vs. repoint `apply_url`? (Recommend:
   a new typed column — additive, preserves the explainer link, cleanest for the surfacing logic.)
3. **Surfacing now vs later:** do we wire the new column into the served prompt in Phase 2 (→ golden-gated),
   or keep it additive-only until Phase 3? (Recommend: additive-only in Phase 2; surface in Phase 3 with the
   answer-design changes, one golden gate.)
4. **Provider directory:** is Planning Network's Professional Services Directory in scope for `local_resources`
   enrichment, or out (it's a non-gov referral list)? (Apply [[disability-relevance-inclusion-rule]].)
