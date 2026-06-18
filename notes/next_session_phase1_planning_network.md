# Kickoff prompt — Phase 1: Planning Network teardown

*Paste this into a fresh session to start Phase 1. It is governed by the master plan
[`plan_action_source_and_layer1_audit.md`](plan_action_source_and_layer1_audit.md) — read that first; this
prompt is the actionable brief for the phase.*

---

You are running **Phase 1** of the action-source plan for **Antonio** (helps Ontario caregivers of people
with disabilities ≤65 discover + claim federal/provincial/local benefits; benefits-navigation wedge → "build
a good life" long game). Read [`plan_action_source_and_layer1_audit.md`](plan_action_source_and_layer1_audit.md)
for the full chain, decisions, and the baton-pass protocol. Ground yourself first in:
`notes/answer_design.md` (esp. the AD v1.1 list), `notes/positioning.md`, `notes/jobs_to_be_done.md`,
`notes/beta_resource_research.md` (the teardown method + lessons-not-facts framing), and the memories
[[disability-relevance-inclusion-rule]], [[layer-one-freshness-commitment]], [[model-programs-full-depth]],
[[chrome-mcp-for-canada-ca]] / [[chrome-mcp-usage-patterns]].

## What this is

**Planning Network / Partners for Planning** (`planningnetwork.ca`) is a non-government association with the
most robust, well-structured static library for *understanding → applying → steps → providers* across
federal + provincial disability benefits — plus a **Benefits Wayfinder** tool (a precursor to what we're
building) and a **Professional Services Directory**. It's confirmed static HTML, so crawlable via WebFetch
(Chrome MCP fallback if any page is JS-heavy). Consider a sub-agent fan-out over resource pages if volume
warrants (as in the Safe & Secure teardown).

**CRITICAL FRAMING:** valued but **NOT a source of truth** — it can be stale, and it's non-gov. Mine it for
**leads + lessons**, never imports. Every URL/fact becomes a *candidate to verify* against the live gov
source in Phase 2 — do not encode anything to Layer 1 in this phase.

## Objective

Crawl the resource library + Professional Services Directory + Benefits Wayfinder; open each
`/resources/<slug>` page; read it; follow its internal **and external** links (capture the external gov
action URLs). Produce two outputs (lessons + a lead-list) that feed the rest of the chain.

## Milestones

- **M1.1** Enumerate the federal + provincial resource sections, the Professional Services Directory, and the
  Benefits Wayfinder. (Start points: `https://www.planningnetwork.ca/#federalsupports`,
  `https://www.planningnetwork.ca/#provincialsupports`; known resource pages incl.
  `/resources/the-canada-disability-benefit`, `/resources/how-to-apply-for-the-disability-tax-credit`,
  `/resources/free-dtc-application-support`, `/resources/what-is-an-rdsp`, `/resources/ssah-introduction`,
  `/resources/henson-trust`, `/resources/safe-and-secure`, `/resources/benefits-wayfinder`,
  `/get-connected/professional-services-directory`. The owner may add more example URLs.)
- **M1.2** For each resource page: read it; follow internal + external links; **capture the external
  government action URLs** they point to (e.g. the T2201 form page), noting which program each maps to.
- **M1.3** **Lessons** — a 4-lens teardown (job / useful+why / missing-stale / voice) plus the six-priority
  read (JTBD · positioning · answer-design · UI · Layer 1 questions · problems), and a focused
  **competitive study of the Benefits Wayfinder** (what it does, where it's strong/weak vs. Antonio). Append
  to `notes/beta_resource_research.md` (or a sibling teardown doc).
- **M1.4** **Lead-list** (structured, feeds Phase 2) — candidate **action/form URLs per program** (to
  verify); **coverage gaps** (programs / providers / resources we may be missing vs. our 95-program Layer 1);
  **provider-directory leads** for `local_resources`.
- **M1.5** Resolve the open decision: is the Professional Services Directory in scope for `local_resources`,
  or out (non-gov referral list)? Apply [[disability-relevance-inclusion-rule]].

## Definition of done

Lessons + lead-list committed (notes-only — verify they're not generator-embedded, so no regenerate);
Status tracker in the plan doc updated; and **write `notes/next_session_phase2_layer1_audit.md`** — the
Phase 2 kickoff prompt — folding in the lead-list (candidate action URLs + coverage gaps) and any scope
refinements, so Phase 2 can run in a fresh session. Then tell the owner Phase 1 is closed and how to start
Phase 2.

## Check-in

Before the lead-list hardens into Phase 2 scope, confirm with the owner: the **coverage-gap list** (what we
may be missing) and the **directory in/out** call. Keep the owner's push/commit posture (notes-only here is
low-risk; commit, and push per the session's pattern).
