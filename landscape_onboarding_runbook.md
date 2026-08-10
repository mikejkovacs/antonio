# Landscape Onboarding Runbook

**Version:** 1.2 (2026-06-03 — added the disability-relevance scope rule after the Toronto pass)
**Purpose:** The repeatable, jurisdiction-neutral method for bringing a new slice of the benefits landscape to full depth — so adding a municipality (and later a province, or running a refresh) is *execution against a checklist*, not re-derivation. This document is the gate for M2 (populate Toronto / Peel / Halton).

**Changelog**
- **v1.4 (2026-06-26)** — added the **County of Simcoe worked example** (§6) after onboarding Simcoe as the
  6th area (the **first two-tier COUNTY**, and the largest: 16 lower-tier municipalities). Three reusable
  lessons: (1) **a shared DSO region can still split the Passport agency by sub-area** — Simcoe is DSO Central
  East (operated by YSSN, shared with York) yet its Passport agency is **Catulpa**, not YSSN; verify the Passport
  agency per sub-area even when the DSO region is reused (so DSO/CTC reuse ≠ Passport reuse). (2) **the home-care
  boundary can split a county** — 13 Simcoe municipalities are Ontario Health atHome North Simcoe Muskoka but the
  3 southernmost (Bradford West Gwillimbury, New Tecumseth, Adjala-Tosorontio) are *Central*; when the OH atHome
  postal-code lookup is blocked, resolve the split from a **home-care provider's service-area record** (SE Health's
  "Simcoe County except …" enumeration nailed it). (3) **parallel research agents scale the per-municipality sweep**
  — a regional-programs + provider-landscape + two geography agents (north/south) fan-out kept a 16-municipality
  build thorough without 16 serial passes. Also: townofbwg.com 404s robot fetches (mid-migration), empowersimcoe.ca
  403s WebFetch — recorded for the refresh path.
- **v1.3 (2026-06-15)** — added the **York worked example** (§6) after onboarding York as the 5th area
  (the most-regional two-tier region). Two reusable lessons captured there: (1) a region can pull
  *recreation* up to the regional tier too (York PLAY), not just transit — verify the rec tier, not
  only the transit tier; (2) a local program can **invert** a known interaction — York's TAP fare
  subsidy *excludes* OW/ODSP transit recipients where Peel/Halton *auto-qualify* them; with no
  mutual-exclusion interaction `kind`, carry such facts in compact-surviving program text (honesty
  over coverage). Also: yssn.ca / vaughan.ca / ctnsy.ca WAF-block robots — recorded for the refresh path.
- **v1.2 (2026-06-03)** — added principle **§2.12 (disability-relevance scope — not a poverty directory)** and a disability-relevance scope gate as the first step of Phase C, after the Toronto pass trimmed three generic low-income emergency funds (Rent Bank, Energy Fund, Hardship Fund) that had no disability hook. (memory `disability-relevance-inclusion-rule`.)
- **v1.1 (2026-06-03)** — validation-by-use revision after onboarding **Peel** (the first
  two-tier region). Changes, all from lessons that slowed or could have misled the Peel run:
  (1) Phase A now specifies **two-tier modeling** — one crosswalk row *per lower-tier
  municipality*, not one per region; (2) the region/city service split is a **default, not a
  law** — verify which body delivers each service (Peel pulls specialized transit + the fare
  subsidy *up* to the region); (3) service geographies can **subdivide between lower-tier
  cities** of the same region (Peel's home-care boundary splits Mississauga from
  Brampton/Caledon); (4) new **alias-resolution convention** (§2.10) — aliases live in the
  crosswalk only; (5) new principle (§2.11) — **regional bodies span multiple units; reuse,
  don't re-author** (DSO/CTC/Passport agency); (6) Phase B gains an up-front **access-method
  probe** + the href-extraction technique; (7) Appendix A gains a **compact-survival** caveat
  — behavioral requirements must reach the runtime context, not live only in `notes`; (8) §6
  template gains a two-tier per-city block, and **Peel is added as a second worked example**.
- **v0.1 (2026-06-02)** — first draft (Hamilton worked example; single-tier).

**How to read this document.** It is deliberately split so it survives change:
- **§2–§5 are the invariant method** — the steps, principles, and Definition of Done. They are written in *logical* terms (entities, records, joins) and name no file. They do not change run-to-run.
- **§6 is the per-jurisdiction parameter block** — the *only* thing that changes when you onboard a new area. Fill one out per jurisdiction; Hamilton is the worked example.
- **Appendix A is the storage binding** — the *only* place that names the current storage (the 8 CSVs in `data/`). It maps each logical operation in §4 to today's mechanism. **If storage migrates (CSV → DB), you rewrite Appendix A and nothing else.**

> Design constraints this structure enforces (do not collapse them): (1) invariant method is separated from per-jurisdiction parameters; (2) storage mechanics are quarantined to Appendix A. See memory `landscape-onboarding-runbook-plan`.

---

## 1. When to use this runbook

Three triggers. **This version fully specifies the first; the other two are stubs to be filled when first exercised** (decision 2026-06-02).

| Trigger | Status in v0.1 | What changes |
|---|---|---|
| **New local area** (a municipality/region added to the `local` tier) | **Fully specified** (§2–§6) | A new geography entry + that area's local programs and providers. The federal/provincial tiers are untouched. |
| **New province** | **Stub** (§7) | The whole provincial tier changes, plus the federal tier's province-specific interactions. Larger; not yet exercised. |
| **Refresh** (periodic re-verification of existing records) | **Stub** (§8) | No new entities; re-verify existing ones against source and update `last_verified_date`. Tied to the freshness commitment. |

The new-local-area path is the one M2 needs, and it is the one we have actually executed (Hamilton). The other two paths inherit §2 (principles), §5 (Definition of Done), and Appendix A unchanged; only their *step sequence* differs, and that is what the stubs will capture.

---

## 2. Principles (invariants that govern every run)

These hold regardless of jurisdiction or trigger.

1. **Reliability over polish.** Ship a *smaller, trustworthy* set rather than comprehensive-but-flaky. A family that clicks a citation and lands on a dead page loses trust the whole tier depends on. (memory `reliability-over-polish`.)
2. **Model to full depth — to the extent it exists in reality.** Every included entity gets full relational depth (requirements, evidence, dependency joins, interactions, verified URLs) *as far as that depth is real*. Thin-where-genuinely-thin is fine; skipped-for-expedience is not. (memory `model-programs-full-depth`.)
3. **Single source of truth.** The logical entities have exactly one authored home (see Appendix A). Rendered/derived artifacts are compiled from it, never hand-edited in parallel. (memory `feedback-clean-eval-loop`.)
4. **Order: research → strategy → sign-off → populate.** Do not author records before the owner has signed off on the strategy for that area. Once signed off, execution is the goal — proceed in the same pass.
5. **Honesty over coverage in classification.** Don't fake program-shaped fields for non-programs (or vice versa). Each entity type stays in its own home. (the program-vs-provider test, §4 Phase C.)
6. **Same model both sides.** Any validation run uses the project default model, used identically for internal grading and external demo, so feedback isn't confounded. Current default: **`claude-sonnet-5`, thinking OFF, max_tokens 16000** (memory `model-and-runtime-config` — the canonical record; live 2026-08-10, superseding `claude-opus-4-8`). Always set `thinking` explicitly: omitting it means OFF on Opus 4.8 but ADAPTIVE on Sonnet 5.
7. **Ontario vocabulary discipline.** Say "landscape," not "cobble." Resolve a user's self-described place to its service region transparently (a user in Mississauga is told "Peel region, which Mississauga is part of"), never silently.
8. **Verify in-browser where the source blocks robots.** Several authoritative sources (canada.ca, hamilton.ca) block `curl`/WebFetch (403/WAF) or render via JS. Use the Chrome MCP for those, read-only. (memory `chrome-mcp-for-canada-ca`, `chrome-mcp-usage-patterns`.)
9. **Population bounds are fixed.** Care Receiver lives in Ontario, age ≤ 65, severe lifelong developmental disability. An entity that doesn't serve this population doesn't ship. (memory `v1-population-bounds`, `v1-ontario-only-scope`.)
10. **Alias resolution lives in the crosswalk, not in program rows.** Former-municipality / neighbourhood aliases are recorded **once**, in the crosswalk row's `former_municipalities`. A program's locale filter (`serves_municipalities`) carries only the **canonical municipality name(s)**. Resolution is **alias → city → region**: recognise the alias via the crosswalk, then match the canonical city against `serves_municipalities`. Do **not** stuff aliases into every program row — it doesn't scale past a single-city area and blurs which municipality owns a program. (Confirmed against Hamilton, which already follows this; formalised after Peel, where 3 cities made the anti-pattern obvious.)
11. **Regional bodies span multiple local units — reuse, don't re-author.** A single DSO region, Children's Treatment Centre, or Passport agency often serves several of our local units (e.g. DSO Central West, ErinoakKids, and the CWSDS Passport agency all serve **both Peel and Halton**). When the next unit in the same region is onboarded, **extend the existing row's `serves_municipalities`** rather than creating a duplicate provider. Flag such spanning rows in their `notes` at authoring time so the reuse is obvious to the next run.
12. **Disability-relevance scope — not a poverty directory.** Only include a program/provider that is **disability-specific or clearly disability-relevant** to a person with a severe lifelong developmental disability or their caregiver. *Income-based ≠ out of scope* — a program with no disability gate stays if it has a real disability hook (transit for a non-driver, the affordability lever for adapted recreation, accessible-unit housing, supported independent living, OW/ODSP-gating, or a documented high-need area like DD dental access). But a **generic low-income program with no disability hook does not ship as a row** (e.g. a rent bank/hardship fund any low-income renter uses that excludes ODSP). If it matters only for *routing* the household correctly, keep that as **interaction knowledge**, not a program row. (memory `disability-relevance-inclusion-rule`; added after the Toronto pass trimmed three generic emergency funds.)

---

## 3. Roles & tools

- **Researcher (read-only sweeps):** gathers and verifies entities against source. Tools: Chrome MCP for WAF/JS-gated sites; direct fetch where allowed; government directories / federation member lists for corroboration.
- **Author (populates records):** writes the logical records per §4 once the strategy is signed off. Only the author touches the source-of-truth store (Appendix A).
- **Owner (sign-off + gated validation):** approves the per-area strategy before population, and is the *only* trigger for a full validation run (§4 Phase G).

---

## 4. The invariant method — new local area

Phases run in order. Each phase states its **goal**, **steps**, and **exit condition**. Steps name logical operations (e.g. "add a geography entry"); the storage binding for each logical operation is in Appendix A.

### Phase A — Geography resolution (do this first; nothing else is trustworthy without it)
**Goal:** resolve the municipality to the non-coincident service regions that actually deliver to it, plus the names families use for it.
**Steps:**
1. Identify the area's **service-delivery structure** — single-tier vs. two-tier, and which body delivers which class of service. (For Ontario: CMSM/DSSAB delivers Ontario Works + child care + social housing; in two-tier regions social services sit at the *region* while transit/recreation sit at the *lower-tier city*. memory `cmsm-city-program-split`.)
   - **⚠ The region/city split is a DEFAULT, not a law — verify per service.** Some regions pull services that "should" be at the city *up* to the region. **Peel** delivers *specialized transit (TransHelp) and the income-based fare subsidy (Affordable Transit) at the REGION*, leaving only conventional fixed-route transit + recreation at the lower-tier city. Check, per region, which body actually delivers transit, the fare subsidy, and recreation before you assume.
2. Identify the **overlapping service regions** the municipality belongs to (developmental-services office, home-care region, children's-treatment catchment, school boards, etc.). These are *not* derivable from the municipality name — look each up.
   - **⚠ A service geography can SUBDIVIDE between the lower-tier cities of one region.** Don't assume all of a two-tier region shares every overlapping boundary. In **Peel**, home care splits: Mississauga → Ontario Health atHome *Mississauga Halton*, while Brampton + Caledon → *Central West*. Capture the home-care (and any other split) region **per lower-tier city**, not once for the region.
3. Capture **former-municipality / neighbourhood aliases** (names families still use — e.g. "Ancaster" → Hamilton; "Streetsville"/"Port Credit" → Mississauga; "Bolton" → Caledon). In a two-tier region, aliases resolve to the **lower-tier city**, which then resolves to the region (principle §2.10).
4. Create the geography entry/entries:
   - **Single-tier area → ONE crosswalk row** (Hamilton).
   - **Two-tier region → ONE crosswalk row PER LOWER-TIER MUNICIPALITY** (Peel = 3 rows: Mississauga, Brampton, Caledon). Each row shares the region-level fields (`upper_tier`/`cmsm` = the region; DSO, CTC, school boards) but carries that city's own `former_municipalities`, its conventional-transit/recreation reality, and any **per-city** subdivided geography (e.g. `oh_athome_region`). Put the **human-readable bridge** ("the Region of Peel, which Mississauga is part of") in each row — and note that compact rendering drops crosswalk `notes`, so the bridge must ALSO be ensured in the runtime schema summary (Appendix A, compact-survival caveat).
**Exit:** a geography entry exists for the area (one row single-tier; one per lower-tier city two-tier) that lets a downstream answer say "your developmental-services office is X" and "the Region of Peel, which Mississauga is part of" instead of guessing, and resolves an alias/lower-tier place name to the right area.

### Phase B — Entity discovery (two sweeps, not one)
**Goal:** a category-comprehensive candidate list of the area's local content.
**Steps:**
0. **Probe each authoritative domain's access method FIRST, and record it in the §6 parameter block.** Before deep verification, spend one probe per domain to learn how to read it — this saves a dozen wasted round-trips later. Observed methods (Hamilton + Peel):
   - **Chrome MCP** (`navigate` + `get_page_text` + `javascript_tool`) — needed for sites that WAF-block robots (hamilton.ca) and works for peelregion.ca. **Caveat:** some sites (peelregion.ca) hold a long-poll connection so `find` / `read_page` never reach `document_idle` (45s timeout) — use `get_page_text` + `javascript_tool` instead, not `find`/`read_page`.
   - **WebFetch** — works for many org/city sites (mississauga.ca, brampton.ca, and the Peel DD-provider/legal-clinic sites). Note: the Chrome MCP allowlist **blocks** mississauga.ca / brampton.ca ("Navigation to this domain is not allowed"), but WebFetch serves them — the opposite of hamilton.ca. There is no universal rule; probe.
   - **Extract child URLs, don't guess them.** Deep pages rarely follow the obvious pattern (Peel's TransHelp apply page is `/services/transhelp-eligibility`, not `/transhelp/apply` — the guess 404'd). Pull real hrefs from the hub page via `javascript_tool` (map links to `URL.pathname` to dodge the privacy guard that blocks query-string output), then verify each.
1. **Reuse province-wide entities as-is.** Province-wide organizations (e.g. ARCH, Autism Ontario, Community Living Ontario) are authored **once** at the provincial tier with no locale filter and apply everywhere — do **not** re-enter them per area. **Also reuse same-region bodies** already authored for an adjacent unit (principle §2.11): a DSO region / CTC / Passport agency that spans this area and a previously-onboarded one gets its `serves_municipalities` extended, not a duplicate row.
   - **Passport-agency coverage is partial by design — author the new region's agency when onboarding it.** We currently carry **4 of the ~9 provincial Passport agencies**, which fully cover our 5 local regions (Passport Hamilton-Niagara → Hamilton; **CWSDS Central West → both Peel and Halton**; Family Service Toronto → Toronto; YSSN → York). A new local area in a *different* DSO/Passport region has **no** Passport agency modelled yet — add it as part of that area's Phase B (the program rows `prog_passport_*` already exist; you're adding the local `program_administrator` `local_resources` row + phone, FK'd via `administers_programs`). Without it, the alpha can only fall back to "find your DSO."
2. **First sweep — framed search:** the obvious disability / recreation / transit pages of the municipal site + the relevant regional bodies.
3. **Second (confirmatory) sweep — the full A–Z / services index**, *not* just disability-framed pages. The Hamilton pilot found nearly as many genuine programs on the second sweep as the first — the misses hid in property-tax, social-services, and housing silos a disability search skips. **Budget this sweep every time; one pass is not complete.**
4. Record candidates with their source URL and a provisional kind (Phase C).
**Exit:** a candidate list that has survived a *second* index-wide sweep, not just the first framed pass.

### Phase C — Classification & quality gate
**Goal:** every candidate is correctly typed and clears the trust bar before any depth work.
**Steps:**
1. **Classify each candidate into one of three kinds:**
   - **Kind 1 — genuine local *program*:** a rule-based benefit with eligibility + value, created/funded/rule-set end-to-end by the municipality. Becomes a **program record** scoped to this locale.
   - **Kind 2 — provincial program administered locally:** a provincial framework the municipality runs as Service Manager (child-care subsidy, social housing, OW/ODSP discretionary benefits). **Never fork a per-municipality program record.** The program stays a single provincial-tier record; the *local delivery fact* (who administers it here, local waitlist, where to apply) attaches as a **provider record** that points at the provincial program.
   - **Kind 3 — pure *provider*:** an organization that *delivers* services (the "who," not the "what"). Becomes a **provider record**.
   - **Borderline test:** *"where do I apply for a benefit/entitlement?"* → program (Kind 1/2). *"who delivers the service near me?"* → provider (Kind 3). Admission/eligibility criteria do **not** classify — providers routinely have admission rules; that's a property, not the discriminator.
2. **Apply the disability-relevance scope gate (do this first, before the quality bar).** Is the candidate disability-specific or clearly disability-relevant (principle §2.12)? A generic low-income program with no disability hook does not ship as a row — if it only matters for routing, capture it as interaction knowledge. This gate is about *relevance*; the six-test bar below is about *trustworthiness* — both must pass.
3. **Apply the six-test quality bar** (all six; see §5 Definition of Done). Anything that can't clear it ships at `low` confidence — which means **it does not ship**.
4. **Grade confidence** (`high` / `medium` / `low`) per §5.
**Exit:** every surviving candidate has a kind, a confidence grade ≥ `medium`, and a verified live org-owned URL.

### Phase D — Depth modeling (the relational layer — to the extent real)
**Goal:** each surviving Kind-1 program carries the same relational depth as the federal/provincial tiers, *where that depth genuinely exists*.
**Steps:**
1. For each program with a real dependency, model the dependency with the pattern that fits:
   - **Hard "must-have-first" gate:** record an upstream-gateway link on the program **and** an enrollment-artifact evidence type that the upstream produces (the downstream consumes that artifact). (e.g. provincial accessible-parking permit → municipal reserved-parking; ATS/DARTS registration → Taxi Scrip.)
   - **Soft auto-eligibility / bypass:** record a **program-interaction** of the bypass kind that consumes an upstream enrollment artifact (e.g. ODSP/OW status bypasses a municipal income test).
   - **Evidence reuse:** record a **program-interaction** of the reuse kind where one artifact satisfies a requirement across multiple programs (e.g. the ODSP/CPP-D disability-award letter satisfies the municipal disability-status test everywhere).
2. **Author the requirement / evidence-type / join records** for each program: reuse existing requirements and evidence types wherever possible; mint new ones only when genuinely new. Add one **program↔requirement↔evidence join** per acceptable (program, requirement, evidence-type) combination.
3. **Scoped upstream backfill only.** If a local program depends on a federal/provincial target that isn't modeled yet, backfill that target **only as far as the local program references it** — not a full upstream sweep.
4. **Leave genuinely thin programs structureless.** Depth matches reality; a program whose only real dependency is a single gate gets a single join, not invented scaffolding.
**Exit:** every Kind-1 program is modeled to the depth that exists; thin-where-real is explicit, not accidental.

### Phase E — Bind records to storage
**Goal:** the logical records from A–D are written to the source-of-truth store.
**Steps:** write each logical record (geography entry, program record, provider record, requirement, evidence type, join, interaction) to its home per **Appendix A**. Honor the storage conventions (stable IDs, pipe-separated multi-values, `null` for unknown, `confidence` + `last_verified_date` on every row).
**Exit:** all records persisted to the single source of truth; no parallel hand-edited copy created.

### Phase F — Rebuild rendered artifacts
**Goal:** the assembled context the model reads reflects the new records.
**Steps:** regenerate the rendered context(s) from the source of truth (the renderer is the only thing that reads the store and writes context). Confirm the new area's slice appears and token budgets are within range.
**Exit:** rendered artifacts rebuilt and the new locale's content is present in them.

### Phase G — Validation
**Goal:** confirm the new data flows through and is grounded, and the uncovered-locale negative path still holds.
**Steps:**
1. **Inline spot-checks (allowed without gate):** lightweight manual checks of the new records — IDs resolve, URLs are live, a hand-traced dependency reads correctly, a representative answer would be grounded. Do these freely during/after population.
2. **Full validation run (GATED — requires owner go-ahead):** the golden-test suite plus, for a new area: the area's representative scenarios **+** at least one dependency/order-of-operations scenario (a cascade or a bypass) **+** one *uncovered-locale* scenario confirming the grounding rule's negative path (model names the *type* + provincial handoff and admits it lacks specifics). **Do not launch this run without explicit owner approval.**
3. **Expected validation warning — `amount_url` missing (NOT an error):** `build_views.py` flags programs with a blank `amount_url`. This is **expected and acceptable** for local/provincial programs that have **no standalone amount page** — where the amount is discretionary / city-set (e.g. Snow Clearing Subsidy), formula-set (COHB), stated on the overview page itself (Fair Pass), or there is no subsidy at all (Wheel-Trans). For these, the amount lives in `typical_annual_value_notes`. **Do not fake-populate `amount_url`** with a placeholder or a duplicate of the overview URL. On the refresh path (§8), re-check whether a dedicated amount page has since been published and add it **only if a real one exists**. (Confirmed 2026-06-15 across all 36 such rows — every one has an `overview_url`, and 35/36 describe the amount in `value_notes`.)
**Exit:** spot-checks pass; full run deferred until the owner authorizes it.

### Phase H — Register freshness
**Goal:** the new records enter the re-verification cadence.
**Steps:** record each new entity under the freshness commitment (quarterly + event-triggered review against source). Note any source-access caveats (WAF/JS pages that need in-browser re-verification) for the refresh path. (memory `layer-one-freshness-commitment`; §8 refresh stub.)
**Exit:** every new record has a `last_verified_date` and is enrolled in the cadence.

---

## 5. Definition of Done

An area is "done" when **every shipped entity** clears the bars below. These are the acceptance criteria the phases above build toward.

### The six-test quality bar (applies to Kind-1 programs, Kind-2 local attachments, and Kind-3 providers)
1. **Real, independently verifiable entity** — appears in **≥2 independent authoritative places, at least one governmental/registry/federation** (org-owned domain *plus* one of: CRA charity/Business Number; Ontario Business Registry entry; or a government/Crown-agency/recognized-federation listing). Federation membership is the cheapest strong signal.
2. **Live, org-owned URLs — every typed URL, parent *and* child, verified independently.** HTTP 200, content matches, verified at population. The typed-URL columns are a parent/child system: `overview_url` is the *parent* landing page; `eligibility_url` / `apply_url` / `amount_url` / `contact_url` point at *specific child pages* (the actual form PDF, the eligibility sub-page). **Verify each child page on its own — a live parent does not imply a live child.** Child/deep pages are the ones that move, 404, and WAF-block (Hamilton: deep `hamilton.ca` paths returned WAF 403/404 to robots though live in-browser); they are the highest-value and the most fragile, so they get the most scrutiny. The stored citation is **always** the org's own page (a 211-type directory can corroborate existence but is never the stored URL).
3. **Documented catchment / service boundary** — we can state which municipalities/regions it serves, from the org's page or a government directory. Undocumented → `low` → held back.
4. **In-population service match** — its own service description shows it serves the bounded population (developmental disability, Ontario, in-scope ages).
5. **Verifiable contact** — a real phone or address ("who do I call"), consistent across sources. *(This is the long pole — national/regional orgs often publish only a head-office number; an entity with a local presence but no verifiable local contact stays `medium`.)*
6. **Evidence of current operation** — current-year content / active programs / live phone (no defunct agencies).

### Confidence grading (every row carries `confidence` + `last_verified_date`)
- **`high`** — own official site verified live **+** government/registry/federation corroboration **+** documented catchment.
- **`medium`** — own site verified live **+** catchment stated, but weaker corroboration (e.g. only a 211 record; no gov/registry/federation listing).
- **`low`** — any required item inferred or undocumented → **does not ship.**

### Depth checklist (per Kind-1 program)
- [ ] Program record complete (plain-language summary, acquisition model, diagnostic gate, value, lifecycle, locale filter set).
- [ ] **Every typed URL verified live — parent (`overview_url`) *and* each child page (`eligibility_url` / `apply_url` / `amount_url` / `contact_url`) checked independently.** Child pages point at the specific form/sub-page, move most often, and WAF-block; a live parent does not certify a live child.
- [ ] Real dependencies modeled with the fitting pattern (hard gate / soft bypass / evidence reuse) — or explicitly none.
- [ ] Requirements + evidence types authored (reuse first, mint only when new).
- [ ] One join per acceptable (program, requirement, evidence-type) combination.
- [ ] Any upstream target backfilled *only* as far as referenced.
- [ ] Thin-where-real is deliberate and noted, not an omission.

### Area-level done
- [ ] Geography entry exists (regions + aliases + delivery-structure note).
- [ ] Province-wide entities reused, not duplicated.
- [ ] Second (index-wide) discovery sweep completed.
- [ ] Rendered artifacts rebuilt; locale slice present; token budget in range.
- [ ] Inline spot-checks pass.
- [ ] All new rows enrolled in the freshness cadence.

---

## 6. Per-jurisdiction parameter block

**This is the only section that changes per area.** Copy the template, fill it, and run §4 against it. Hamilton is filled in as the worked example.

### Template
```
Area name:
Trigger: new local area
Service-delivery structure: (single-tier / two-tier; which body delivers OW+childcare+housing;
  which delivers transit + the fare subsidy + recreation — VERIFY per service, the split is a
  default not a law)
Overlapping service regions: (developmental-services office; home-care region; children's-
  treatment catchment; school boards)
Two-tier per-city block (omit if single-tier): one line per lower-tier municipality —
  <city>: aliases=…; conventional transit=…; recreation program=…; home-care region=… (if it
  subdivides); anything else that differs from its siblings
Former-municipality / neighbourhood aliases:
Authoritative source(s) + ACCESS METHOD per domain (Chrome MCP / WebFetch / which works; note
  long-poll or allowlist quirks — probe up front, Phase B step 0):
Province-wide + same-region bodies to reuse (do not re-author; extend serves_municipalities):
Known WAF/JS / allowlist access caveats:
Strategy sign-off: (owner, date)
```

### Worked example — Hamilton (pilot, complete 2026-06-02)
```
Area name: Hamilton
Trigger: new local area
Service-delivery structure: single-tier city — City of Hamilton is the CMSM and delivers
  OW + child care + social housing AND transit (HSR) + recreation, all at one level.
Overlapping service regions: DSOHNR (developmental services); Ontario Health atHome HNHB
  (home care); RJCHC catchment (children's treatment); four school boards (HWDSB, HWCDSB, + French).
Former-municipality aliases: Dundas, Ancaster, Stoney Creek, Flamborough, Glanbrook.
Authoritative municipal source(s): hamilton.ca — ACCESS VIA CHROME MCP (WAF blocks curl/WebFetch).
Province-wide entities to reuse: ARCH, Autism Ontario, Community Living Ontario (authored once,
  provincial tier, no locale filter).
Known WAF/JS access caveats: hamilton.ca deep paths return WAF 403/404 to curl/WebFetch though
  live in-browser; verify all URLs in Chrome MCP.
Strategy sign-off: owner, 2026-06-02.
```

> Hamilton outcome (for calibration of what "done" looks like): 14 Kind-1 municipal programs, 1 geography entry, ~30 provider records, full relational depth modeled across the deep programs (hard gates, bypasses, evidence reuse), all URLs verified in-browser. The binding constraint was *data labor* (per-entity contact verification, six-test #5), not modeling capability — the schema expressed everything local depth needed with no extensions. See `notes/local_data_pilot_findings.md` for the full pilot record.

### Worked example — Peel (first two-tier region, complete 2026-06-03)
```
Area name: Peel Region (lower-tier: Mississauga, Brampton, Caledon)
Trigger: new local area
Service-delivery structure: TWO-TIER. Region of Peel (CMSM) delivers OW + child care +
  social housing/RGI — PLUS (the wrinkle) region-wide TransHelp (specialized transit) and the
  Affordable Transit Program (income fare discount). Lower-tier cities deliver ONLY
  conventional transit + recreation.
Overlapping service regions: DSO Central West (DSOCWR, shared); CTC ErinoakKids (shared);
  school boards Peel DSB + Dufferin-Peel CDSB + CS Viamonde + CSC MonAvenir (shared).
Two-tier per-city block:
  Mississauga: aliases=Port Credit|Streetsville|Malton|…; transit=MiWay; rec=ActiveAssist;
    home-care=Ontario Health atHome Mississauga Halton.
  Brampton: aliases=Bramalea|Snelgrove|…; transit=Brampton Transit; rec=ActiveAssist;
    home-care=Central West.
  Caledon: aliases=Bolton|Caledon East|…; transit=Caledon transit/GO On-Demand;
    rec=via partner orgs (no formal city program); home-care=Central West.
Access method per domain: peelregion.ca → Chrome MCP (get_page_text + javascript_tool; NOT
  find/read_page — long-poll). mississauga.ca / brampton.ca → WebFetch (Chrome MCP allowlist
  blocks them). DD-provider + legal-clinic sites → WebFetch.
Same-region bodies to reuse for Halton: DSOCWR, ErinoakKids, CWSDS (Passport) all also serve
  Halton — extend serves_municipalities, do not re-author.
Strategy sign-off: owner, 2026-06-03.
```
> Peel outcome: 3 crosswalk rows, 5 Kind-1 programs (3 regional + 2 city), 10 provider/
> administrator records, 1 bypass interaction, 12 joins — **zero new requirements/evidence
> types minted** (Hamilton's set covered Peel). Compact context ~107K → ~118.5K tokens. Same
> binding constraint as Hamilton: contact verification, not modeling. Full record:
> `notes/peel_onboarding_research.md`.

### Worked example — York (5th area, the MOST-regional two-tier region, complete 2026-06-15)
```
Area name: Regional Municipality of York (9 lower-tier: Vaughan, Markham, Richmond Hill,
  Newmarket, Aurora, King, East Gwillimbury, Georgina, Whitchurch-Stouffville)
Trigger: new local area
Service-delivery structure: TWO-TIER, and the MOST-regional one seen so far. York Region
  (Community and Health Services = CMSM) delivers OW + child care + social housing/RGI — PLUS
  conventional transit (YRT), specialized transit (Mobility On-Request, formerly "Mobility
  Plus"), the income fare subsidy (TAP), AND a region-wide recreation/camp subsidy (PLAY).
  Lower-tier municipalities add ONLY optional recreation fee-assistance programs on top (and
  4 of 9 — Markham, East Gwillimbury, Georgina, Whitchurch-Stouffville — have none, routing to
  PLAY). So nearly everything is regional; contrast Peel (rec at city) and Halton (specialized
  transit at city).
Overlapping service regions: DSO Central East (DSO CER, operated by YSSN — NOT the Central West
  set, so NO reuse from Peel/Halton); Passport via YSSN (York sub-area only); CTC = Children's
  Treatment Network of Simcoe York (CTNSY, host agency YSSN); OH atHome Central; school boards
  York Region DSB + York Catholic DSB + CS Viamonde + CSC MonAvenir.
Two-tier per-city block: all 9 share YRT conventional transit + Mobility On-Request + TAP +
  PLAY (regional). Municipal rec: Vaughan=RecAssist; Richmond Hill=Fee Assistance Program (LICO,
  NO OW/ODSP auto-qualify); Newmarket=CARE; Aurora=F.A.I.R. Access (waitlists when full);
  King=CAP; Markham/East Gwillimbury/Georgina/Whitchurch-Stouffville=none (route to PLAY).
Access method per domain: york.ca / yrt.ca → WebFetch (live). Municipal rec sites → WebFetch,
  EXCEPT vaughan.ca (Cloudflare 403s robots — confirmed live via index, re-verify in-browser).
  yssn.ca → 403s WebFetch (WAF) — use Chrome MCP / in-browser for DSO/Passport/Crisis re-verify.
  ctnsy.ca pages also 403 some robot fetches.
Same-region bodies to reuse: NONE from Peel/Halton (different DSO region). Kerry's Place (HQ
  Aurora) extended from Toronto to York. Partners for Planning added at the PROVINCIAL tier
  (province-wide, no locale filter). PAL (Parent Advocacy Link) NOT shipped — informal FB group,
  fails the six-test bar (peer-support routing knowledge only).
Strategy sign-off: owner (York beta users Leah B. + Sophie P.), 2026-06-15.
```
> York outcome: 9 crosswalk rows, 9 Kind-1 programs (4 regional + 5 city), 10 provider records
> (+ Partners for Planning at the provincial tier; Kerry's Place extended), 3 interactions
> (1 PLAY OW/ODSP/ACSD bypass + 2 re_verification_triggers: YRT fare increase 2026-07-01, TAP
> sunset 2026-12-31), 20 joins — **zero new requirements/evidence types minted** (Hamilton's set
> covered York, as with Peel). Compact context ~155K tokens. New wrinkle vs Peel/Halton: TAP's
> income fare subsidy EXCLUDES anyone already getting OW/ODSP transit support (the OPPOSITE of
> the Peel/Halton OW/ODSP→fare-subsidy bypass) — no clean interaction `kind` for a mutual
> exclusion, so it's carried in compact-surviving program text, not an interaction row (honesty
> over coverage). Same binding constraint: contact verification, not modeling.

### Worked example — County of Simcoe (6th area, the FIRST two-tier COUNTY + the largest, complete 2026-06-26)
```
Area name: County of Simcoe (16 lower-tier: Wasaga Beach, Collingwood, Clearview, Midland,
  Penetanguishene, Tiny, Tay, Springwater, Bradford West Gwillimbury, New Tecumseth, Innisfil,
  Essa, Adjala-Tosorontio, Oro-Medonte, Ramara, Severn). Separated single-tier cities Barrie +
  Orillia are NOT county members but the County delivers their social services.
Trigger: new local area (beta contact Andrew R., Wasaga Beach)
Service-delivery structure: TWO-TIER COUNTY. County of Simcoe (Service System Manager) delivers
  OW + child care + social housing/RGI + Ontario Renovates + discretionary health benefits PLUS
  the region-wide Simcoe County LINX conventional transit AND LINX PLUS+ specialized transit —
  all at the COUNTY (upper) tier. Lower-tier municipalities add only some local conventional
  transit (Wasaga Beach Transit, Colltrans, Mid-Pen, BWG Transit, Innisfil's Uber-model) and
  recreation fee-assistance (only Collingwood, Tiny, Innisfil, Oro-Medonte have a real means-
  tested one; most route to Jumpstart). Sub-county specialized transit: South Georgian Bay
  TransitPLUS (Wasaga Beach+Collingwood+Clearview, Landmark Bus Lines) + New Tecumseth's own
  Community Transportation Program; Community Reach runs Midland/Penetanguishene accessible transit.
Overlapping service regions: DSO Central East Region (operated by YSSN — SHARED with York, reuse
  loc_dso_central_east); Passport via CATULPA Community Support Services (Simcoe agency — NOT the
  York YSSN agency, NEW row); CTC = Children's Treatment Network of Simcoe York (CTNSY — SHARED
  with York, reuse) + RVH Children's Development Services as the Simcoe lead site; OH atHome SPLIT
  (North Simcoe Muskoka for 13; Central for Bradford WG + New Tecumseth + Adjala-Tosorontio);
  school boards Simcoe County DSB + Simcoe Muskoka Catholic DSB + CS Viamonde + CSC MonAvenir.
Access method per domain: simcoe.ca WebFetch-OK (PDFs parse-locally; Ontario Renovates URLs are
  year-stamped + en-dash). townofbwg.com 404s robots (mid-migration → in-browser re-verify).
  empowersimcoe.ca 403s WebFetch (registry-corroborated). OH atHome postal lookup blocked →
  resolve the home-care split from a home-care provider's service-area record (SE Health NSM).
Same-region bodies to reuse: DSO Central East (loc_dso_central_east), CTNSY (loc_ctn_simcoe_york),
  YSAN (loc_ysan) — extend serves_municipalities, do NOT re-author. Catulpa is NEW (Simcoe Passport).
Strategy sign-off: owner, 2026-06-26 (scope = whole county).
```
> Simcoe outcome: 16 crosswalk rows, 10 Kind-1 programs (4 county-tier + 2 sub-county specialized transit +
> 4 municipal rec), 12 new provider rows (+3 extended: DSO CER, CTNSY, YSAN), 1 bypass interaction, 27 joins —
> **zero new requirements/evidence types minted** (Hamilton's set still covers everything, as with Peel/York).
> Compact context ~225K tokens (chars/4). New wrinkles vs prior units: (1) Passport agency differs WITHIN a
> reused DSO region (Catulpa vs YSSN); (2) the home-care boundary splits the county (3 south munis = Central).
> Full record: `notes/simcoe_onboarding_research.md`. Same binding constraint: contact verification, not modeling.

### Next areas (M2 — parameter blocks to be filled at sign-off)
- **Toronto** — single-tier; city delivers everything (former municipalities North York / Scarborough / Etobicoke are aliases). **ONE crosswalk row.**
- **Peel** — ✅ DONE 2026-06-03 (two-tier; worked example above).
- **Halton** — ✅ DONE 2026-06-11 (two-tier; specialized transit stays at the city — the Peel inverse).
- **York** — ✅ DONE 2026-06-15 (two-tier; worked example above; the most-regional region — transit *and* rec regional).
- **County of Simcoe** — ✅ DONE 2026-06-26 (first two-tier COUNTY + largest, 16 munis; worked example above; Passport-agency-differs-within-shared-DSO-region; home-care split).
(Structure verified 2026-06-02; memory `mvp-local-launch-set`, `cmsm-city-program-split`.)

---

## 7. New-province path — STUB

*Not yet exercised; fill when first onboarding a second province.* Inherits §2 (principles), §5 (Definition of Done), and Appendix A unchanged. Expected differences from the local path:
- The **entire provincial tier** is new (not a locale slice), and the **federal tier's province-specific interactions** must be re-examined.
- Phase A becomes "provincial program inventory + provincial gateway mapping" rather than a single geography entry.
- The local path then runs *per municipality* within the new province, reusing §4 as-is.
- Population bounds and scope memories may need revisiting (current scope is Ontario-only).

## 8. Refresh path — STUB

*Tied to the freshness commitment (quarterly + event-triggered).* Inherits §2 and §5. Expected shape:
- No new entities; iterate existing records due for review (oldest `last_verified_date` first, plus any hit by an event trigger — a budget change, a program rename, a dead URL report).
- Re-verify each against source; update `last_verified_date`; downgrade confidence or flag if the source no longer corroborates.
- Likely **does not** audit everything every quarter — the scoped/locale-filtered structure means refresh can be scoped to the slice in question. Define the prioritization rule here when first run.
- Honor the WAF/JS access caveats recorded in each area's parameter block.
- **Re-check `amount_url` gaps:** for any program with a blank `amount_url` (expected — see the Phase G note), confirm on each refresh whether a dedicated amount page has since been published, and populate **only if a real one exists** (never fake-populate). The same logic applies to other intentionally-blank typed URLs.
- **Pick up the modelled event-triggers:** rows of `kind = re_verification_trigger` in `program_interactions.csv` carry known scheduled changes (e.g. `int_odsp_july_2026_rate_increase` — the ODSP +1.9% on 2026-07-01). The refresh path should action these on/after their trigger date.
- **Phase-2 action-source fields are in scope (added 2026-06-19/22).** The refresh sweep covers the new `programs` columns — `action_url`, `appeal_window`, `retroactive_window`, `alt_action_urls`, `funding_period_rules` — and the `fund_spend_catalog` table, alongside the long-standing fields. They ride each program row's `last_verified_date` (the catalog rows carry their own). **Action-source URLs rot faster than explainer pages** (year-stamped form PDFs like Toronto property-tax / Milton transit; CDN-hosted PDFs; Salesforce/JS portals), so prioritise re-checking `action_url`/`alt_action_urls` resolve. Honor the fetchability flags recorded in `notes/phase2_action_url_verification.md` (Chrome-needed for AccessOAP + the Peel Salesforce portal; `curl`+`pypdf` for the Passport/FMHC guideline PDFs — NOT Chrome-MCP, which is canada.ca-only at the tool level). The two Passport program rows are at `last_verified_date 2026-05-27` (core facts) with Phase-2 fields added later — both due for a full-row re-verify on the next pass.
- **Time-relative `funding_period_rules` need date-aware review:** the Passport claim-deadline rule embeds dated transitions (the Apr-1-2026 cutover; the Mar-31-2027 transition deadline). Re-verify the rule against `passportfunding.ca/filing-claims` and refresh the worded examples so they don't go stale.

> **Build-out is a roadmap item (under [[future-roadmap-doc]] F3).** Intent: the *same* `landscape_onboarding_runbook.md` covers **both** onboarding a *new* part of the landscape (§4) **and** refreshing an *existing* part — or the whole landscape (this §8). Build the prioritization rule, the per-field cadence, and the event-trigger sweep here when F3 is picked up.

---

## Appendix A — Storage binding (the quarantined section)

**This is the only place that names the current storage.** Everything above refers to *logical operations*; this table maps each to today's mechanism. **Source of truth = 8 CSV tables in `data/`. The renderer `build_alpha_context.py` reads them and writes the assembled context; it is the only reader, never a second source.** If storage migrates to a database, rewrite this appendix only.

| Logical operation (from §4) | Current home | Key fields |
|---|---|---|
| Add a **geography entry** (Phase A) | `data/geography_crosswalk.csv` | municipality, overlapping region set, former-municipality aliases, delivery-structure note |
| Add a **Kind-1 program record** (Phase C/E) | `data/programs.csv` (`jurisdiction = local_on`) | `program_id` (prefix `prog_`), `serves_municipalities` = locale key, typed URLs, `acquisition_model`, `is_gateway`, `gateway_program_id`, `confidence`, `last_verified_date` |
| Attach a **Kind-2 local delivery fact** (Phase C/E) | `data/local_resources.csv` (the provincial program row is **not** forked) | provider row with `administers_programs` FK → the provincial `program_id` |
| Add a **Kind-3 provider record** (Phase C/E) | `data/local_resources.csv` | `loc_`-prefixed row; type ∈ service_provider / intake_routing / advocacy_legal / community_hub / program_administrator; `jurisdiction` = `local_on` (or `provincial_on` for province-wide orgs) |
| Add a **requirement** (Phase D) | `data/requirements.csv` | `requirement_id` (prefix `req_`), category, role, reusability flags |
| Add an **evidence type** (Phase D) | `data/evidence_types.csv` | `evidence_type_id` (prefix `et_`); for enrollment artifacts: `is_enrollment_artifact = true` + `produced_by_enrollment_in_program_id` |
| Add a **program↔requirement↔evidence join** (Phase D) | `data/program_requirement_evidence.csv` | (`program_id`, `requirement_id`, `evidence_type_id`) + `is_mandatory`, `is_primary`, recency/age/diagnosis conditions |
| Record a **hard "must-have-first" gate** (Phase D) | `programs.csv` `gateway_program_id` **+** an enrollment-artifact row in `evidence_types.csv` | the gate link + the artifact the downstream consumes |
| Record a **soft bypass / evidence-reuse** interaction (Phase D) | `data/program_interactions.csv` | `interaction_id` (prefix `int_`), `kind` ∈ bypass / evidence_reuse / cascade / …, `programs_involved`, `source_url` |
| Diagnosis vocabulary bridge (if a new name surfaces) | `data/diagnoses.csv` | `dx_`-prefixed; `maps_to_categories` |
| **Rebuild rendered context** (Phase F) | run `scripts/build_alpha_context.py --mode=compact > alpha_context_compact.txt` (and `--mode=full > alpha_context_full.txt`) | regenerates the rendered artifacts from the CSVs (output is **stdout** — must be redirected to the file; compact filters joins to mandatory+primary). **Then sync the web deploy copy:** `node web/scripts/sync-prompt.mjs` copies the root artifact into `web/prompt/` (the only file Vercel ships). This sync is now also wired into `web` `npm run build` so a deploy self-heals, but run it locally + commit `web/prompt/` so the tracked copy never drifts from root. Forgetting it ships **stale Layer 1 data** to users. |
| **Validation run** (Phase G, gated) | `scripts/run_golden_tests.py` (defaults: `claude-sonnet-5`, `--thinking disabled`, `--max-tokens 16000`) | golden suite; only with owner go-ahead. Full 44 ≈ **$4.76** |

**Storage conventions (current store):** stable lowercase snake_case IDs (never reused/changed); pipe `|` for multi-value fields (commas live in notes); blank = `null` (not `"unknown"`); booleans `true`/`false`; `confidence` + `last_verified_date` on every authored row. Match each file's existing **line-ending convention** when appending (today the LF files are `diagnoses.csv`, `geography_crosswalk.csv`, `local_resources.csv`, and `means_test_rules.csv`; the other six — `programs`, `program_interactions`, `program_requirement_evidence`, `requirements`, `evidence_types`, `fund_spend_catalog` — are CRLF. **Detect per file, never assume** — a wrong guess appends a mixed-ending line that validates fine but corrupts the diff; a robust guard `rstrip`s trailing terminators and re-adds the *detected* one. Corrected 2026-08-06 after the note's old "only geography_crosswalk is LF" claim caused a slip on `local_resources`). For batch appends, a guarded one-off script (csv module + per-file line-ending detection + an abort-if-already-present check) writes cleanly and is safe to re-run; delete it after — the CSVs are the source of truth, not the script. (Full schema: `schema.md`.)

> **⚠ Compact-survival caveat (Phase F gotcha).** The runtime reads the **compact** context, which **drops some fields** — notably `geography_crosswalk` **`notes`** and program/resource `notes`, and it filters joins to mandatory+primary (see `build_alpha_context.py` `COMPACT_FIELDS`). So **any behavioral requirement must reach the compact context, not live only in a `notes` field.** Concretely: the two-tier user-facing **bridge** ("the Region of Peel, which Mississauga is part of") can't rely on crosswalk `notes` alone — it must be derivable from compact-surfaced fields (`municipality` + `municipality_type` + `upper_tier`/`cmsm`) **and** stated as an instruction in the renderer's schema summary (`schema_compact_summary` in `build_alpha_context.py`). Editing that schema summary is a **renderer** change, not a voice change — `alpha_system_prompt.md` (v0.7 voice) stays untouched. After any Phase E write, **rebuild compact and grep it** to confirm the new slice — and any behavior that depends on it — actually appears.

---

## Related
- `notes/local_data_pilot_findings.md` — the Hamilton pilot this runbook generalizes (raw lessons, re-verify list).
- `notes/local_data_schema_decision.md` — the three-kinds model + six-test bar, with rationale.
- `schema.md` — the full Layer 1 / Layer 2 table definitions (storage detail).
- `notes/mvp_build_plan.md` — where this runbook sits in the MVP milestone chain (it gates M2).
- Memories: `model-programs-full-depth`, `reliability-over-polish`, `feedback-clean-eval-loop`, `cmsm-city-program-split`, `mvp-local-launch-set`, `layer-one-freshness-commitment`, `v1-population-bounds`, `v1-ontario-only-scope`, `landscape-not-cobble`, `chrome-mcp-for-canada-ca`, `model-and-runtime-config`.
