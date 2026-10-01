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

> **⚠ §8 IS NOW FULLY WRITTEN (runbook v1.17, 2026-10-01) — READ IT, don't improvise a pass.** It holds
> the prioritization rule (**§8.1**), per-field cadence (**§8.2**), the event-trigger register
> (**§8.3**), gate consequence (**§8.4**), the capacity model and its labelled extrapolations
> (**§8.5**), what still has to be automated (**§8.6**), the demand review and its thresholds
> (**§8.7**), **the scheduled cycle (§8.8)**, the standing carry-over items (**§8.9**), and one
> conflict left deliberately visible (**§8.10**). Onboarding is finished at 12/12 Ontario areas, so
> this is the path the runbook is now walked for.
>
> **The three things most likely to be got wrong without reading it:**
> 1. **Refresh the CORE before any area.** Measured 2026-10-01: core median `last_verified_date`
>    **2026-06-15**, every slice's median August or September. The core is both the oldest data and
>    the only data every family reads. The instinct to refresh what was just built is backwards.
> 2. **Triggers outrank age** — and a **blank** `last_verified_date` is invisible to an oldest-first
>    sort (15 Ottawa rows ship without one; §8.1 names them).
> 3. **The quarterly commitment is currently met on the overdue tail only** (140 rows, 8%, past 90
>    days). Don't claim or imply full coverage; §8.5 explains why exhaustive agent passes don't scale
>    and what has to be automated first.

## Run it
1. **Scope the pass** — pick the slice (a program, a category, a locale, or "due for review"). The locale-filtered
   structure means refresh can be scoped, not all-at-once. **Say which KIND of pass it is** (§8.1):
   field-level freshness · a single-row deep re-verification (escalate to `layer1-program-deepdive`) ·
   or a row add/retirement pass. They cost differently and gate differently; never bundle them silently.
2. **Prioritise per §8.1 — core first, then slices oldest-first**, **plus** anything hit by a trigger —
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
- **Never repoint a URL on an automated failure alone** ([[url-freshness-bot-block-false-negatives]]) — the
  2026-07 sweep measured **11 genuine breaks in 399 URLs (2.8%)** with most raw failures being bot-block
  false negatives. Triage hard-broken vs suspicious by host (§8.2) and confirm a suspicious one in real
  Chrome first.
- **Check legal currency, not just link currency** ([[legal-currency-vs-link-currency]]) — a live
  first-party page can sit on a repealed Act, and that is worse than a dead link because a dead link
  announces itself.
- **Each cycle, run the demand review** — `cd web && npm run gaps:areas` — and record the numbers against
  §8.7's thresholds. It is free, and it is the only evidence base for re-admitting a pruned place name or
  proposing an uncovered area.
