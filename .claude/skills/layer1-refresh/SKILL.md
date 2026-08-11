---
name: layer1-refresh
description: >-
  Re-verify EXISTING Layer 1 data against its live authoritative sources, on cadence or on an event trigger —
  the freshness pass (no new entities). USE THIS SKILL whenever the task is keeping current data accurate:
  "re-verify Layer 1", "freshness pass", "the ODSP rates change in July — update them", "check our URLs still
  resolve", "a program was renamed", "quarterly review", "are our dollar figures still right". It re-checks
  oldest-first plus anything hit by a known trigger, updates last_verified_date, and flags/downgrades anything
  the source no longer corroborates. (For NEW programs use layer1-census → layer1-program-deepdive; for a new
  area use layer1-onboard-area; the orchestrator layer1-review routes between them.)
---

# Layer 1 — Refresh (freshness pass)

Keep what we already carry true. No new entities — re-verify existing rows against the live source and update
`last_verified_date`. This is a **thin entry point over `landscape_onboarding_runbook.md` §8** (the refresh
path) and the freshness commitment ([[layer-one-freshness-commitment]]); follow those, don't duplicate them.

## Run it
1. **Scope the pass** — pick the slice (a program, a category, a locale, or "due for review"). The locale-filtered
   structure means refresh can be scoped, not all-at-once.
2. **Prioritise:** oldest `last_verified_date` first, **plus** anything hit by a trigger —
   - `program_interactions` rows of `kind = re_verification_trigger` (e.g. `int_odsp_july_2026_rate_increase`,
     the ODSP +1.9% on 2026-07-01) — action on/after their date;
   - event triggers: provincial budget, benefit-year rollover, a program rename/URL death, an agency
     amalgamation, a beta-user report of a stale fact.
3. **Re-verify each against source** (verify-to-source, never recall). Honour the **fetchability notes** recorded
   per source so you re-pull the right way: WebFetch (ontario.ca/municipal) · Chrome-MCP (canada.ca, AccessOAP,
   Salesforce portals) · `curl`+`pypdf`/Read-tool (guideline/form PDFs). **Action-source URLs rot fastest** —
   year-stamped form PDFs, CDN media links, JS/Salesforce portals — re-check `action_url`/`alt_action_urls`
   resolve. See `notes/phase2_action_url_verification.md` for the recorded re-pull methods.
4. **Update or flag:** bump `last_verified_date`; if the source no longer corroborates, fix it (gate-aware,
   below), downgrade `confidence`, or flag it. **Re-check intentionally-blank typed URLs / `funding_period_rules`
   with dated transitions** (e.g. the Passport claim-deadline cutover) and refresh worded examples so they don't
   go stale.
5. **For a deeper re-verification of a single program** (not just field-level freshness), escalate to
   `layer1-program-deepdive` — re-run the full rubric against the current source.

## Discipline & gate-awareness
- **Regenerate-as-final-step** + validate ([[data-integrity-guard]]).
- Correcting a **store-only** field (e.g. `funding_period_rules`, `fund_spend_catalog`) is gate-free. Correcting
  a **served** field (`typical_annual_value*`, `apply_url`, a served row, an interaction) is **golden-gated** —
  fix it in an owner-approved batch ([[store-only-vs-served-gate]]).
- **Scope the gate with `landscape_onboarding_runbook.md` §4A — the rule lives there and only there.** It
  matters most on this path, because a refresh is the one workflow whose gate **narrows structurally**: a pass
  that only corrects **fields on existing local rows** leaves the core byte-identical and touches one slice, so
  it gates on that area's scenarios alone. Retiring or adding a row, touching any fed/prov row, or changing
  `serves_municipalities`/`jurisdiction` (which **moves** the row between artifacts) is a core rewrite and a
  full gate. Scope "re-verify X" and "re-verify X and drop the dead rows" as separate jobs — they cost
  differently now.
- **Confirm by construction, not intent** — after regenerating:
  `git diff --stat -- alpha_context_core.txt web/prompt/alpha_context_core.txt` (byte-identical core = the
  narrow gate applies). The served bytes are the **core + slices**; the compact artifact is no longer served.
- Read any gate result per [[golden-suite-variance-floor]] — re-sample before attributing a regression.
