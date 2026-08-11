# Layer 1 Program Coverage Rubric (the JTBD grid)

The standard for "this program is comprehensively modelled." A program is **done** only when every dimension
below is either **filled from the authoritative source** or **explicitly and honestly marked N/A** (with the
reason). The rubric exists because we kept *finding holes* — modelling from landing pages, missing the
operational layer, with no fixed grid to check against. The grid turns "did we think of everything?" into "did
we fill every cell?"

**Scope — what "the Ontario landscape" means (from the resident's perspective).** A person "in Ontario" relies
on **all three jurisdictional tiers**, so every tier is in scope for a complete program: **federal** (as it
applies in Ontario — DTC, CDB, RDSP, CPP-D, etc.), **provincial** (`provincial_on` — ODSP, Passport, …), and
**local** (`local_on` — the resident's municipality/region). "Provincial" is just how we denote *where the
person lives* (Ontario); it does **not** narrow the program set to provincial programs. A program is modelled
in whichever tier it belongs to, and a complete landscape covers all three. *(Today the parameters — sources,
program set, geographies — are Ontario-specific; the rubric's method is province-agnostic and generalizes to
other provinces by swapping those parameters — roadmap F11.)*

**The 12 dimensions work in concert — equal bar, no trade-offs.** Every dimension must clear the **same**
standard (filled-from-source or honest N/A). A program is only "done" when *all* 12 pass; a gap in any one is a
break in the whole (a perfect eligibility model with an unmodelled "how the money works" still fails a real
caregiver). Where dimensions are flagged ⚠ below, that means "we have *historically skipped* this — apply
extra **vigilance** so it doesn't get skipped again," **not** "this matters more than the others" and never
"so the others can be lighter." Vigilance, not priority.

**Two hard disciplines that make the rubric work:**
1. **Anchor to the source DOCUMENT, not the landing page.** The ontario.ca / canada.ca *landing page* is the
   explainer; the real mechanics live in the **program guidelines / policy directives / the form itself**
   (e.g. the 30-page Passport Guidelines PDF carried the Service Options, PMF rules, payee exclusions,
   carryover, MAA — none of which were on the landing page). Pull and read the governing document end to end.
2. **Verify every cell to that live source. Never fill from training-data recall.** A confident-but-unsourced
   cell is the failure mode we are specifically killing ([[reliability-over-polish]]). `N/A`/"not published" is
   a valid, honest answer — fabrication is not.

PDFs are reachable: `curl` is not domain-blocked (Chrome-MCP is canada.ca-only at the tool level), and
`pypdf` + `cryptography` decode even AES-encrypted gov PDFs. See [[chrome-mcp-for-canada-ca]].

---

## The 12 dimensions

For each: the caregiver's real question · what to capture · where it lives in Layer 1 · the miss-check (what we
have historically under-modelled — look here hardest).

| # | Dimension | Caregiver question | Capture | Lives in (schema) | Miss-check |
|---|---|---|---|---|---|
| 1 | **What it is** | "What is this?" | 2-3 sentence plain-language summary (caregiver-warm) | `programs.plain_language_summary` | Usually fine. |
| 2 | **Eligibility** | "Do we qualify?" | gate (diagnosis/functional), age min/max, gateway program, means-test + whose income | `eligible_diagnosis_categories`, `diagnosis_gate_notes`, `age_min/max`, `gateway_program_id`, `is_means_tested`, `means_tested_on`, `requirements` | Functional gate vs diagnosis (don't imply diagnosis = eligible). |
| 3 | **Value** | "What / how much do we get?" | range low/high, entitlement vs allocated vs waitlisted, notes | `typical_annual_value_low/high`, `acquisition_model`, `typical_annual_value_notes` | The entitlement-vs-contingent distinction; banned $-arithmetic discipline. |
| 4 | **Where & how to apply** | "Where do I actually go?" | explainer page + the **action source** (form/portal/registration) + secondary channels + **who administers it locally** | `apply_url`, `action_url`, `alt_action_urls`, `local_resources.administers_programs` | The *action* source (not just the explainer); alt channels (eCLAIM **and** MyDirectPlan); the local administering agency. |
| 5 | **What you need** | "What do I need to apply?" | requirements → evidence; the gating medical artifact (e.g. ODSP DDP) | `requirements`, `evidence_types`, `program_requirement_evidence` | The gating medical package; reusable evidence (psychoed) across programs. |
| 6 | **How the money/benefit actually works** ⚠ | "Now that I'm in, how does it run?" | fund-management/service options, the funds-manager role, payment mechanics, fiscal-period + carryover + claim deadline | `funding_period_rules`, `program_mechanics` | **THE most-missed dimension.** Service Options, PMF/SDM roles, MAA, deadlines, advances, pre-approval, repayment. Always sitting in the guidelines, never on the landing page. |
| 7 | **What it covers** | "What can I spend it on / not?" | eligible / excluded / conditional spend categories (for flexible funds) | `fund_spend_catalog` | The *full* excluded list (often PDF-only); the "people assume it covers therapy — it doesn't" traps. |
| 8 | **Timing** | "How long? Can I appeal? Can I back-claim?" | processing/wait time (published only), appeal/objection window + route, retroactive/carry-forward window | `appeal_window`, `retroactive_window`, `acquisition_model` (structural wait); wait figures → `external_wait_time_sources.md` | Appeal windows + routes; retroactive/back-claim windows (a big unclaimed-money motivator); never fabricate a duration. |
| 9 | **Who can be paid / who can act** ⚠ | "Can I pay my mom/spouse? Who manages it?" | payee eligibility (who can/can't be a paid worker), funds-manager / SDM eligibility | `program_interactions` (rule rows) + `program_mechanics` | **Second most-missed.** The exact can't-be-paid list (spouse/parents/primary-caregiver/funds-manager/under-18/already-gov-funded). High-frequency real question. |
| 10 | **Interactions** | "Will this hurt my other benefits? What if my situation changes?" | clawbacks, exemptions, gateways, age-18 transitions, move/derail effects | `program_interactions` | "Impact on other benefits" (the clawback fear); circumstance-change effects (e.g. respite removed on move to supportive living). |
| 11 | **Common snags / challenges** | "What trips people up?" | the candid heads-up: fees, waits, frequent denial reasons, disqualifiers | `notes` now; Phase-3 answer-design field | Surface the snag BEFORE the user invests effort (not after denial). Often answer-design, but flag data needs. |
| 12 | **Freshness** | (internal) | last-verified date, source, fetchability (WebFetch-OK / Chrome-needed / curl-PDF) | `last_verified_date`, `confidence`, + verification log | Year-stamped form URLs + JS/Salesforce portals rot fast; record the re-pull method. |

⚠ = the two dimensions we have *historically skipped* — flagged for extra **vigilance** so they get the same
complete treatment as every other dimension, **not** because they outrank the others (see "in concert" above).

---

## Gate-awareness when proposing changes (tag every finding)

Layer 1 changes split into two kinds — tag each so the owner can batch them correctly ([[store-only-vs-served-gate]]):
- **Store-only (no golden gate):** a NEW `programs` column not in `COMPACT_FIELDS`, or a CSV not assembled into
  context (`fund_spend_catalog`, `means_test_rules`). Fill freely.
- **Served (golden-gated):** new ROWS in an already-served table — `programs`, `program_interactions`,
  `requirements`, `evidence_types`, `program_requirement_evidence`, `local_resources`, `geography_crosswalk` —
  or edits to a served field (e.g. `typical_annual_value_notes`). These need an owner-approved golden run, or
  they batch into the answer-design (Phase 3) gate.

Verify by construction after `scripts/regenerate_artifacts.sh` — the **served** bytes are the sharded core +
slices (the compact artifact is no longer served, only the golden suite's full-context arm):
`git diff --stat -- alpha_context_core.txt 'alpha_context_slice_*.txt' web/prompt/`.

**How big a gate a served change needs** is decided by row count and jurisdiction, not by workflow — the rule
lives in `landscape_onboarding_runbook.md` **§4A**. For this rubric: fed/prov = core = full gate, always;
field-level edits to an existing local program touch one slice only.
