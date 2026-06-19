# Kickoff prompt — Phase 2: Layer 1 audit + action-source propagation

*Paste this into a **fresh** session to start Phase 2. Governed by the master plan
[`plan_action_source_coverage.md`](plan_action_source_coverage.md) — read that first (esp. the Phase 2
section + the ratified decisions + the baton-pass protocol); this prompt is the actionable brief. Phase 1
findings are in [`planning_network_teardown.md`](planning_network_teardown.md) — its **§B lead-list** is your
starting fuel.*

---

You are running **Phase 2** of the action-source plan for **Antonio** (helps Ontario caregivers of people
with disabilities ≤65 discover + claim federal/provincial/local benefits). Ground yourself first in:
[`plan_action_source_coverage.md`](plan_action_source_coverage.md), the Phase 1 teardown
[`planning_network_teardown.md`](planning_network_teardown.md), `notes/local_data_schema_decision.md`,
`schema.md`, `notes/answer_design.md` (the AD v1.1 URL/action-surfacing items), and the memories
[[data-integrity-guard]], [[model-programs-full-depth]], [[layer-one-freshness-commitment]],
[[gated-opus-run-approval]], [[chrome-mcp-for-canada-ca]] / [[chrome-mcp-usage-patterns]],
[[disability-relevance-inclusion-rule]], [[prompt-coverage-sync]].

## What this is

The data half of the action-source gap. **Today Antonio mostly carries explainer pages, not action
sources.** Audited: across all 95 programs, `apply_url` reaches a direct form/portal in only ~26 cases
(7 direct forms + 19 portals; ≈73% point to info/overview pages), and the 7 true forms are almost all
Hamilton municipal PDFs. We can't *surface* the action source (Phase 3) until we *carry* it. This phase
adds it — **additively, verified to the live gov source, store-only (no served-prompt change → no golden
gate).**

## Ratified decisions carried in (do not relitigate)

- **Action source = a NEW additive column** (`action_url` / `form_url`). `apply_url` **stays**. A program may
  have the action URL, the explainer, both, or neither — all valid. (The "both" case is an *answer-design*
  need handled in Phase 3, not here.)
- **Store-only in Phase 2.** Populate the column but do **NOT** wire it into `build_alpha_context.py` /
  the served prompt — so no served-prompt change, no golden run (exactly like `means_test_rules.csv` today).
  Phase 3 wires it in + adds framing rules → the one golden gate happens there.
- **Additive, never destructive. Verify-to-source before encoding.** Planning Network gave *leads*, not facts.

## Milestones

- **M2.1 — Audit table.** Enumerate all 95 programs × the typed URL columns (`overview_url`, `amount_url`,
  `eligibility_url`, `apply_url`, `contact_url`); classify what each `apply_url` points to (explainer vs
  action) + note `last_verified_date`. Commit the audit table to notes.
- **M2.2 — Schema decision (GATE).** Decide the action-source representation (new `action_url`/`form_url`
  column vs. disciplined `apply_url` repointing — the plan ratified a **new additive column**). Document in
  `notes/local_data_schema_decision.md`; register the column in `scripts/validate_data.py` (type/enum/FK as
  needed). **Confirm with the owner before populating.**
- **M2.3 — Research + verify each URL to the live gov source.** Start from the Phase 1 lead-list (§B1 below),
  then fill the rest. Capture `last_verified_date` for each. **Tool-path matters — pick deliberately
  (learned this session):**
  - **WebFetch first** for `ontario.ca`, municipal, and most non-`canada.ca` sources (works; e.g. Ontario
    Health atHome + municipal housing fetched fine).
  - **Chrome MCP for ALL `canada.ca` / `*.gc.ca` (they 403 WebFetch)** per [[chrome-mcp-for-canada-ca]] — this
    is **not** a rare fallback: a large share of the federal action-URL leads (T2201, CDB apply + estimator,
    CPP-D, the CRA/ESDC RDSP pages) are canada.ca, so **plan for Chrome MCP up front.**
  - **Chrome MCP does interactive multi-step flows, now proven** (the DTC processing-time spike: select two
    dropdowns → click → read result). Use it for any source behind dropdowns/JS, not just plain pages. The
    DTC recipe + the wait-time tool-path map are in [`external_wait_time_sources.md`](external_wait_time_sources.md)
    and the D10 section below — reuse them, don't re-derive.
  - **⚠ Owner-assisted bootstrap + fan-out caveat.** Chrome MCP needs the owner's live browser
    (`list_connected_browsers` → `select_browser` → `tabs_context_mcp`) — so it can't run headless and **a
    sub-agent fan-out cannot share one browser session.** Therefore: **fan out the WebFetch-able verification**
    (ontario.ca / municipal — per-jurisdiction or per-cluster sub-agents), but run the **canada.ca / interactive
    verification in the MAIN session** against a single owner-bootstrapped browser, batched per program. Plan
    the session so the Chrome block is one focused owner-in-the-loop stretch, not scattered.
  - Agents/the session must **report fetchability per source** (WebFetch-OK · Chrome-needed · interactive) so
    the freshness runbook (§8 Refresh; F3) records the right re-pull method for each URL.
- **M2.4 — Populate additively + validate.** Add the action URL where it exists; run `validate_data.py`.
- **M2.5 — Regenerate as the FINAL step.** Run `scripts/regenerate_artifacts.sh` ([[data-integrity-guard]]);
  **confirm store-only** (the new column must NOT flow into `alpha_context` / the served prompt → the served
  prompt + web/prompt copy stay byte-identical → no golden gate). Commit.

## Phase 1 lead-list — your starting fuel (CANDIDATES, verify each)

★ = action source we currently lack (highest priority). Legacy hosts flagged — re-verify OUR own URLs there too.

- `prog_dtc` ★ → **T2201 form** `canada.ca/en/revenue-agency/services/forms-publications/forms/t2201.html`
  (ACTION); + CRA "how to apply" `…/disability-tax-credit/how-apply-dtc.html` (hosts the digital application).
- `prog_cdb` ★ → apply portal `canada.ca/en/services/benefits/disability/canada-disability-benefit/apply.html`
  (ACTION); + official estimator `estimateurpcph-cdbestimator.service.canada.ca/en`.
- `prog_rdsp` ★ → **HUNT**: the ESDC "RDSP Issuers" form + the canonical CRA RDSP page (Planning Network
  linked neither). Non-gov calcs noted (`rdsp.com/calculator`, `calc.reeganfinancial.com`) — leads only.
- `prog_odsp` ★ → office locator `officelocator.mcss.gov.on.ca` (**legacy** — find current ontario.ca) **and**
  the ODSP apply-online flow (not linked anywhere on the site — hunt the ontario.ca path).
- `prog_ssah` ★ → **Form 006-1915E** at `forms.ssb.gov.on.ca` (confirm exact URL); + ontario.ca regional-
  offices page for submission routing.
- `prog_dso` ★ → `dsontario.ca/find-your-dso` (ACTION, provincial-agency host — verify); + ontario.ca DSO
  landing.
- `prog_passport_baseline` / `prog_passport_full` → `passportfunding.ca/learn-about-eclaim`; Passport One
  (Family Service Toronto); `mcss.gov.on.ca` agency finder (legacy/MCCSS rename).
- Cross-program supports: Service Canada office locator `offices.service.canada.ca/en/Search`; CRA
  processing-times checker.

**New leads from the D26 Compass teardown (appeal/secondary action forms):** RDSP **Bond application
EMP5608** (`catalogue.servicecanada.gc.ca/content/EForms/en/Detail.html?Form=EMP5608`); ODSP **Internal
Review form** `forms.mgcs.gov.on.ca/en/dataset/006-2878`; Social Benefits Tribunal `tribunalsontario.ca/sbt/`;
SST `sst-tss.gc.ca`. (Note: even the Compass surfaces **no** T2201 / ODSP online-apply / CDB portal — the
primary action source is an edge to win, not copy.) Also **validate our Layer 1 RDSP dependency graph**
against the Compass's 12-step sequence (resident → SIN → DTC-approved → tax-filed → institution → holder →
open → other-benefits → invest → will).

*Full table + the legacy-host list: [`planning_network_teardown.md`](planning_network_teardown.md) §B1 + §A3.1.*

## Coverage-gap work folded in (owner-confirmed 2026-06-18)

Program coverage is otherwise **complete** vs Planning Network (the Disability Benefits Compass confirms all
5 core income benefits present; `local_resources.csv` already models OH atHome, treatment centres, Passport
agencies, etc.). Two confirmed additions to consider in Phase 2 (apply [[disability-relevance-inclusion-rule]]
+ [[model-programs-full-depth]]; verify to source first):

1. **Independent Facilitation** — not currently modeled. Disability-specific service, Passport-fundable up to
   ~$2,500. **Owner: source deliberately via OIFN (`oifn.ca`).** Decide **program-row vs routing knowledge**.
2. **Free-help navigator orgs serving Ontario** — candidate `local_resources` for the "free human help to
   apply" job: **Plan Institute** (`planinstitute.ca`), **Inclusion Canada** (`inclusioncanada.ca`),
   **benefitspathway.ca** (Mood Disorders Society), **Prosper Canada**. **Verify Ontario catchment first.**

*Out of scope:* the broad Professional Services Directory stays OUT (routing knowledge only; M1.5 resolved).

## Additional data decisions folded in (Planning Network register, owner-ruled 2026-06-18)

*From [`planning_network_decisions.md`](planning_network_decisions.md) → Resolutions, bucket **P2**. These are
data-prep; their answer-behavior/surfacing counterparts are Phase 3. Verify-to-source, additive, store-only.*

- **(D2) Eligible/excluded spend catalog for flexible funds** — model where Passport / SSAH / Enhanced
  Respite / FMHC dollars **can and cannot** be spent (the "I have the money, now what?" job). Today: broad
  prose for Passport, **empty for SSAH**, no structured catalog. Owner ruled **structured**. Decide the
  representation at the **schema gate (M2.2)** and size it — could be a new table or structured fields; if
  large, it may split into its own data follow-on rather than block the action-URL work.
- **(D10) Processing/wait-time research pass — top 5–10 programs.** CRA *does* publish targeted processing
  times (not an API, but a monthly-updated page): at
  `https://www.canada.ca/en/revenue-agency/corporate/contact-information/check-cra-processing-times.html`
  → select **Benefits → T2201 (DTC) → Show Targeted Processing Time** → e.g. *"8 weeks; last updated
  June 12 2026; updated monthly."* **The CRA/DTC URL is ONE example — find the equivalent source per program**
  for the top 5–10. Capture the figure **+ the published "last updated" + cadence**. Structural waitlist
  signal already lives in `acquisition_model`; **never fabricate a duration** where none is published (flag
  honestly). Sharper regional waits later = roadmap **F5**.
  - **✅ Runbook recipe CONFIRMED (DTC Chrome-MCP spike, 2026-06-18).** The CRA page is **WebFetch-403-blocked**
    (per [[chrome-mcp-for-canada-ca]]) **AND interactive**, but the **Chrome-MCP interactive path works
    end-to-end.** Captured live: *Form T2201 → "up to **8 weeks**"; "Last updated on: 2026-06-12 | Updated
    monthly."* **Recipe:** (1) `list_connected_browsers` → `select_browser` → `tabs_context_mcp{createIfEmpty}`
    (owner-assisted bootstrap); (2) `navigate` to the URL; (3) `form_input` dropdown-1 = **`+ Benefits and
    credits application and correspondence`** *(category option values carry a literal `+` prefix — match
    exactly)*; (4) a second "Select an option" dropdown appears → `form_input` = **`Form T2201, Disability
    Tax Credit Certificate`** *(some categories also reveal a "Date submitted" field; T2201 doesn't)*; (5)
    click **"Show targeted processing time"** — there are ~87 hidden duplicate buttons, so click the **visible**
    one by screenshot coordinate, not by ref; (6) `get_page_text` → read the Result value + "Last updated on:
    DATE | Updated monthly." Fold this into the Layer-1 freshness runbook (runbook §8 Refresh; roadmap F3).
  - **⚠ Per-program scope reality (from the spike):** under "Benefits and credits" the only items are CCB
    application, CCB correspondence, and **T2201 DTC** — so this CRA tool covers **DTC but not** CDB-adult /
    RDSP / provincial programs. Each of the top 5–10 needs its **own** source hunt (other CRA categories for
    RDSP/pension plans; **ontario.ca** for provincial); expect several to have **no** published processing
    time (flag honestly, don't fabricate).
  - **External-source scout DONE (F5 slice, 2026-06-18) — use it.** See
    [`external_wait_time_sources.md`](external_wait_time_sources.md). Beyond CRA/DTC, the reliable signals are:
    **Ontario Health atHome** regional home-care waitlists (quarterly, all regions, WebFetch-OK), **ESDC CPP-D**
    service standard + actuals (120-day target + % met; Chrome-MCP like DTC), **municipal RGI housing** reports
    (wait-years, per service manager). Caseload **proxies** (FAO/data.ontario.ca for ODSP/OW; FAO/AG snapshots
    for DS/Passport/OAP) are province-wide + dated. The live developmental-services/OAP waitlists are
    **privacy-sealed** and ADP has **no** source. → Apply the **three-tier wait-time model** in that doc:
    (a) published number, (b) caveated dated proxy, (c) structural-only via `acquisition_model` — never fabricate.
- **(D12) Value-Preview range-data readiness.** Confirm `typical_annual_value_low/high` (+ notes) are
  populated per program so Phase 3 can quote **grounded ranges** and **narrow the band** as user facts are
  learned (precise personalized $ stays deferred to the F19 estimator; banned-arithmetic discipline holds).
- **(D-data-6) Appeal / retroactive windows.** Audit + fill, per program, the **appeal/objection window**
  (e.g. DTC 90-day notice of objection) and the **retroactive / carry-forward window** (DTC up-to-10-yrs,
  RDSP carry-forward, ACSD, etc.). Backs the Phase 3 proactive-surfacing rules (D7/D8).
- **(D-data-7) Determination-Package coverage spot-check.** Confirm the gating medical artifact is modeled for
  each program that needs one (ODSP Disability Determination Package is present; spot-check the rest). Backs D15.

## Also re-verify while in the data (cheap freshness wins)

- **LHIN → Ontario Health atHome** naming is current in our rows (Planning Network still lists "LHIN" live).
- Any of OUR URLs on legacy hosts (`children.gov.on.ca`, `mcss.gov.on.ca`, `health.gov.on.ca`,
  `officelocator.mcss.gov.on.ca`) — likely redirected.

## Definition of done

`action_url`/`form_url` column populated + validated + in-sync + committed; audit table + coverage notes
committed; **store-only confirmed** (no served-prompt change, no golden run triggered); plan Status tracker
updated; and **write `notes/next_session_phase3_ad_surfacing.md`** — the Phase 3 kickoff — noting which
programs got action URLs and the action-vs-explainer framing cases (the "both" rows). Then tell the owner
Phase 2 is closed and how to start Phase 3.

**Phase 3 must also fold in the answer-design decisions** from the Planning Network register
([`planning_network_decisions.md`](planning_network_decisions.md) → bucket **P3**): D3 (triage to free help),
D4 (the education-not-gating *guardrail* — answer explicit asks regardless of applicability; relevance/timing
framing only), D5 (Impact-on-Other-Benefits module), D6 (effects-not-diagnosis), D7/D8 (surface appeal +
retroactive windows), D9 (eligible-vs-excluded), D10 (wait/processing-time surfacing), D11 (plain-language
glosses), D12 (Value-Preview ranges — merges into AD v1.1), D13 (challenges-you-may-hit), D15 (ODSP
Determination Package), D17 (what-you-do/what-they-do), D18+D20 (cite gov source, light inline linked source,
**no** last-verified date in-answer), D24 (ask-age discovery rule) — all guided by D28 (par is the floor; win
by reasoning more accurately over the data). Each lands as a prompt rule + golden scenario; these touch the
served prompt → **golden-gated** (owner-approved run + spend estimate). Pull the exact specs from the register.

## Check-ins (gates — do not blow through)

- **(GATE) Schema decision** (M2.2) — confirm the column design with the owner before populating.
- **(GATE) Push** of the data — owner approval per the session's push posture.
- **(COORDINATION) Chrome-MCP verification block needs the owner's browser available** (canada.ca/`.gc.ca` +
  any interactive source — see M2.3). It can't run headless and can't be fanned out across sub-agents, so plan
  it as one owner-in-the-loop stretch; flag the owner before starting it.
- If anything would make the new column flow into the served prompt, **STOP** — that converts this into a
  golden-gated change ([[gated-opus-run-approval]]); the ratified plan keeps Phase 2 store-only.
