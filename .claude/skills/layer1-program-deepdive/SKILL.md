---
name: layer1-program-deepdive
description: >-
  Comprehensively model or review ONE Ontario disability program (federal, provincial, or local) in this
  project's Layer 1 data, to expert-caseworker depth — using the shared JTBD coverage rubric + source-document
  anchoring + a completeness critic. USE THIS SKILL whenever the work touches the depth or completeness of a
  single program's Layer 1 data: e.g. "model ADP properly", "review our ODSP rows", "are we missing anything on
  Passport", "deep-dive SSAH", "is our DTC data complete", "flesh out the OAP program", or before claiming any
  program is comprehensively modelled. It exists to stop the recurring failure of modelling from landing pages
  and missing the operational layer (fund mechanics, payee rules, deadlines, appeals, who-can-be-paid). Don't
  hand-roll a single-program review — run this. (For "are we missing whole programs?" use layer1-census instead;
  for a new geography use layer1-onboard-area; for routine re-verification use layer1-refresh.)
---

# Layer 1 — Program Deep-Dive

Model or review one program until a real Ontario caseworker would find nothing missing. The method is
**source → grid → diff → critic → loop**, and the whole point is *mechanism over vigilance*: we kept finding
holes because we modelled from landing pages with no fixed checklist. This skill removes that failure mode.

The companion **[references/program-rubric.md](references/program-rubric.md)** is the spine — the 12-dimension
JTBD grid every program must satisfy. Read it first; this skill is the procedure that fills it.

## When to use vs. not
- **Use** for the depth/quality of *one named program* (add, review, audit, "are we complete on X").
- **Don't use** for breadth ("are we missing programs?" → `layer1-census`), a new region (`layer1-onboard-area`),
  or scheduled re-verification (`layer1-refresh`). The orchestrator `layer1-review` routes between them.

## The method

### 1. Scope + find the authoritative SOURCE document(s)
Identify the program and pull its **governing document**, not the landing page — the landing page is the
explainer; the mechanics live in the **guidelines / policy directives / the application form itself**. List
every authoritative source you'll verify against (e.g. the program guidelines PDF, the policy directive, the
central-forms-repo form, the designated administrator's page).
- `ontario.ca` / municipal / agency → **WebFetch**. For programs governed by **policy directives** (ODSP, OW,
  DSO), the directives ARE the governing document (far richer than the landing page) — **navigate from the
  directives index page; do NOT guess directive URL slugs** (they 404; the real ones are short-numbered, e.g.
  `/12-disability`, `/132-appeals`).
- `canada.ca` → **Chrome-MCP** (403s WebFetch; canada.ca-only at the tool level — see [[chrome-mcp-for-canada-ca]]).
- **PDFs** (guidelines/fact-sheets/forms) → **`curl` to download** (not domain-blocked) then `pypdf`
  (+`cryptography` for AES) to extract text — how the Passport Appendix B + FMHC fact sheet were captured.
  **Fallback if Bash/`curl` is unavailable (e.g. a sub-agent without Bash):** use the **Read tool on the PDF**
  (it decodes natively). Note WebFetch *downloads* a PDF to disk but its summariser can't read it — then
  Read the saved path. Either route works; the rule is *read the actual PDF text*, never summarise from memory.

### 2. Read the source end to end
For long PDFs, extract the full text and read all of it — page by page. The misses are almost always in the
sections nobody reads (appendices, "how it works", definitions). Don't skim.

### 3. Fill the rubric grid, cell by cell, each verified to source
Walk all 12 dimensions in `references/program-rubric.md`. For each cell: capture the fact **from the live source**
and note where it lives in our schema. Mark a cell **N/A / "not published"** honestly when the source doesn't
state it — that is a real answer, not a gap to paper over. Spend disproportionate effort on the two
historically-missed dimensions: **#6 how-the-money-works** and **#9 who-can-be-paid**.

### 4. Diff against what we already carry
Pull our current rows for this program across **every** table (programs, requirements, evidence, joins,
interactions, local_resources, fund_spend_catalog, means_test_rules). Compare to the filled grid and produce
three lists: **confirmed** (we have it, still correct), **missing** (grid has it, we don't), **wrong/stale**
(we have it, source disagrees).

### 5. Completeness-critic pass (the caseworker lens)
Now switch hats. *"You are the most experienced developmental-services caseworker in Ontario. Looking ONLY at
what our data would let the model say about this program — what would a real family still not know? What's the
question that would embarrass us? What does an applicant get wrong or get surprised by?"* Turn each answer into
a concrete gap and loop back to the source (step 1–3) to resolve it. This is where the expert framing earns its
keep — as a critic that generates the gap list, paired with source-verification so it can't fabricate.

### 6. Loop until dry
Re-run the critic until it surfaces nothing new for ~2 consecutive rounds. The tail (the 11th, 12th gap) is
usually the highest-value, least-obvious fact.

### 7. Classify each finding + propose changes (gate-aware)
Tag every finding **store-only** or **served (golden-gated)** per the rubric's gate section. Then:
- **Apply store-only changes** (new non-`COMPACT_FIELDS` columns; `fund_spend_catalog` rows): edit the CSV,
  run `scripts/validate_data.py`, run `scripts/regenerate_artifacts.sh` as the FINAL step, and confirm
  store-only by construction — the served bytes are now the **core + slices**, so diff those:
  `git diff --stat -- alpha_context_core.txt 'alpha_context_slice_*.txt' web/prompt/` ([[data-integrity-guard]]).
- **Do NOT apply served changes** (new program/interaction/requirement/evidence/local_resource rows, or edits
  to served fields) without owner approval — queue them with exact content for the next golden-gated batch
  ([[gated-opus-run-approval]], [[store-only-vs-served-gate]]).
- **Scope the gate with `landscape_onboarding_runbook.md` §4A — the rule lives there and only there.** It
  splits this skill's work in two: a depth pass on a **federal or provincial** program is a **core** change and
  a **full gate**, always; a depth pass that only edits **fields on an existing local** program touches one
  slice and gates on that area's scenarios alone. Adding rows, or changing `serves_municipalities`/
  `jurisdiction`, is a full gate either way. Read any gate result per [[golden-suite-variance-floor]].
- Record verified sources + fetchability in the verification log so `layer1-refresh` knows the re-pull method.

## Output: the review artifact
Produce a short, scannable report:
1. **Sources read** (with fetchability tags).
2. **Filled rubric grid** — all 12 dimensions, each: value (or N/A + reason) + verified-to-source.
3. **Diff** — confirmed / missing / wrong-stale.
4. **Changes** — store-only (applied, with the byte-identical confirmation) vs served (queued, exact content).
5. **Residual N/As** — the honest "genuinely not published" list, so we don't re-chase it.

## Worked example (the gold standard)
The hand-done **Passport deep-dive** is what every Tier-1 program should look like — see
`notes/phase2_action_url_verification.md` ("Passport deep-dive" + the page-by-page review) and the resulting
`program_mechanics` / `funding_period_rules` / `fund_spend_catalog` data. If this skill's output isn't at that
depth, it isn't done.

## Discipline reminders
- Verify-to-source; never recall. `N/A` beats a confident guess.
- Source document, not landing page.
- Regenerate-as-final-step; confirm byte-identical for store-only.
- Tag the gate on every finding; don't trip a golden run unasked.
