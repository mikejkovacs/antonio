# Local Tier — Cataloging Strategy & Schema Decision

**Date:** 2026-06-02
**Status:** PROPOSAL — awaiting product-owner sign-off before any data is populated.
**Scope target:** Layer 1 v0.11 → adds a third jurisdictional tier (**local**) to the existing federal + provincial_on tiers. Ontario-only, unchanged population bounds (Care Receiver in Ontario, age ≤ 65, severe lifelong disability).

This doc is the Phase-2 gate. It captures the landscape research, then makes six explicit recommendations the build phase depends on. Nothing is populated until these are agreed.

---

## 1. What the landscape research established

### 1a. Ontario's local geography is a stack of *non-coincident* boundaries

This is the single most important finding and it drives every schema decision below. A family does **not** live in one "local jurisdiction." They sit simultaneously inside several overlapping service geographies whose boundaries do **not** line up:

| Geography | Count in Ontario | Hamilton's instance | Boundary behaviour |
|---|---|---|---|
| Municipalities | **444** (30 upper-tier + 414 local: 241 lower-tier + 173 single-tier) | City of Hamilton (single-tier) | base unit |
| Service System Managers (deliver OW, child care, social housing) | **47** (37 CMSMs + 10 northern DSSABs) | City of Hamilton (its own CMSM) | 444 municipalities collapse to 47 |
| **DSO** regions (adult developmental-services front door) | **9** | DSO Hamilton-Niagara (DSOHNR) | groups of counties; cuts across municipal + CMSM lines |
| **Ontario Health atHome** regions (home care) | **14** (still the old LHIN boundaries) | Hamilton Niagara Haldimand Brant (HNHB) | cuts across everything else |
| School boards (run IPRC / special ed) | **72** (31 Eng public, 29 Eng Catholic, 4 Fr public, 8 Fr Catholic) | HWDSB, HWCDSB, Viamonde, MonAvenir | every family has access to up to 4; French boards span huge areas |
| Children's Treatment Centres (kids' rehab: OT/PT/SLP, dev peds) | **~20** (OACRS / Empowered Kids Ontario) | Ron Joyce Children's Health Centre (HHS) | regional catchments; some multi-region |

**Implication:** you cannot tag a local row with a single "region" and call it done. A Hamilton family overlaps ~5 different region systems. The data model must let a resource declare *which* geography its boundary follows, and the runtime must resolve a user's municipality into the *set* of overlapping regions before it can pick the right rows.

### 1b. Local entities are mostly *providers* and *routing*, not *programs*

The federal/provincial tiers are program-shaped: a benefit, an eligibility gate, a dollar value, an acquisition model. Local content is different in kind:

- **Programs** (rare locally): a municipal benefit with its own eligibility — e.g. City of Hamilton **Special Supports Program** (health-related equipment funding). These *do* fit the existing `programs` schema.
- **Providers** (the bulk): agencies that *deliver* services — Community Living Hamilton, Hamilton & District Extend-A-Family, Lynwood Charlton Centre. They have no "dollar value" or "acquisition model"; forcing them into `programs.csv` would distort it.
- **Routing / intake destinations**: where you go to be assessed or to access a provincial program locally — DSOHNR (the local front door for the province-wide DSO gateway), Contact Hamilton (children's coordinated access), the local **Passport agency** (passporthn.ca) that administers the province-wide Passport *program*.
- **Advocacy / legal & community hubs**: Hamilton Community Legal Clinic, ARCH (province-wide), Autism Ontario chapters.

A clean recurring pattern: **a province-wide program is administered locally by a named agency.** Passport (already `prog_passport`) is administered in Hamilton by Contact Hamilton/passporthn.ca. DSO (already `prog_dso`) has a local front door at DSOHNR. The local tier's job is largely to attach the *real local administering body + intake point* to programs we already model — exactly the missing piece that lets the alpha say "to apply, contact X at this verified number" instead of inventing one.

### 1c. Data-quality reality

- Provincial bodies and the larger agencies (Community Living, DSO, 211, Special Olympics) have **stable** sites. The hyperlocal entities the physician values most — small respite operators, single-municipality rec programs, small CL affiliates — frequently have **thin, stale, or no** standalone websites; many exist only as a **211 Ontario** record.
- **Only the DSO/Passport layer has cleanly documented catchments** (9 fixed regions). Below that, "which postal codes does this respite provider serve" is rarely stated machine-readably. The most valuable hyperlocal entities have the weakest boundary metadata. This is the central modeling risk and it sets the quality bar (§5).
- **211 Ontario** (60,000+ records, postal-code searchable, open data) is the best *discovery* source but mixes all human services and lacks our program/provider/routing typing. Useful for finding candidates; not a substitute for verifying each one against its own authoritative page.

### 1d. The Hamilton hub finding (de-risks the pilot)

**Contact Hamilton** physically hosts the DSO Hamilton-Niagara office, administers Passport for the region (passporthn.ca), AND is the children's coordinated-access intake — three of our hardest categories converge at one verifiable address. This makes Hamilton an unusually clean first locale. (It also directly grounds the two VC-2 hallucinations: the real **Community Living Hamilton** [communitylivinghamilton.com] and the real **Hamilton Community Legal Clinic** [hamiltonjustice.ca] — *not* "Community Legal Clinic of Hamilton".)

---

## 2. Recommendation 1 — Schema across the three tiers

**Recommendation: extend, don't overload. Keep `programs.csv` for programs at all three tiers; add ONE new resource table for providers/routing/hubs; add ONE small crosswalk lookup for geography resolution.**

Concretely, three changes:

**(a) `programs.csv`** — extend the `jurisdiction` enum to add `local_on`, and add one nullable column `serves_municipalities` (pipe-separated municipality names; `null` = applies everywhere in the in-scope landscape, which is how all existing 38 rows stay valid with zero edits). Genuine *local programs* (e.g. Hamilton Special Supports) live here and reuse the full existing program machinery (acquisition_model, eligibility, typed URLs, etc.). This is a small, backward-compatible delta.

**(b) NEW table `local_resources.csv`** — for the providers / routing / intake / advocacy / hubs that are *not* programs. Proposed columns:

| Column | Notes |
|---|---|
| `resource_id` | prefix `loc_` |
| `name`, `short_name` | |
| `plain_language_summary` | caregiver-warm (v0.7 voice); **only** written for verified entries |
| `resource_type` | enum: `intake_routing` / `program_administrator` / `service_provider` / `advocacy_legal` / `community_hub` |
| `jurisdiction` | `local_on` (could later be `provincial_on` for province-wide non-program orgs like ARCH) |
| `geography_type` | which boundary this resource follows: `municipal` / `dso_region` / `oh_athome_region` / `school_board` / `ctc_catchment` / `cmsm` / `province` / `custom` |
| `serves_municipalities` | pipe-separated municipalities served (the operative filter key) |
| `service_system_region` | the named region when `geography_type` is a service geography (e.g. "Hamilton-Niagara"); `null` for purely municipal |
| `administers_programs` | pipe-separated `program_id`s this body locally administers / is the intake for (FK to `programs`) — this is the program↔provider link |
| `parent_org` | federation parent if any (e.g. "Community Living Ontario"); `null` otherwise |
| `address`, `phone` | the concrete "who do I call" the alpha currently lacks |
| `overview_url`, `intake_url`, `contact_url` | verified live; fewer typed URLs than programs because local sites are flatter |
| `last_verified_date`, `confidence`, `notes` | parallel to `programs` |

**(c) NEW lookup `geography_crosswalk.csv`** — resolves a municipality into its overlapping service regions, so retrieval can go from "user in Hamilton" → the set of regions whose resources apply. One row per municipality; **only launched locales are populated** (pilot = one row, Hamilton). Columns: `municipality`, `municipality_type`, `upper_tier`, `cmsm`, `dso_region`, `oh_athome_region`, `ctc_name`, `school_boards` (pipe-separated), `notes`.

**Why not just add columns to `programs.csv` and be done?** Because ~80% of local content has no program semantics. A provider has no acquisition_model, no dollar value, no gateway. Overloading would either litter `programs.csv` with nulls or, worse, tempt us to fake program-shaped fields for non-programs — the kind of dishonesty the schema has so far avoided. The new table keeps each entity type honest, mirroring the existing principle that requirements, evidence, and interactions each got their own table rather than being crammed into `programs`.

**Why a separate crosswalk rather than per-row region tags?** Because the geographies don't nest (§1a). The crosswalk is the *only* place the overlap is reconciled; every other table just references region names. It also generalizes cleanly: expanding to a new city is "add one crosswalk row + that city's resources," not a schema change.

---

## 3. Recommendation 2 — Program vs provider vs routing model

- **Program** → `programs.csv` (federal, provincial_on, or local_on). The benefit itself.
- **Provider / routing / hub / advocacy** → `local_resources.csv`. The agency.
- **The link** → `local_resources.administers_programs` (FK to `programs.program_id`). This is how the alpha answers "how do I actually access Passport *here*": it reads `prog_passport` for what the program is, then finds the `local_resource` whose `administers_programs` contains `prog_passport` and whose `serves_municipalities` contains the user's city → returns Contact Hamilton / passporthn.ca with a verified phone number.
- **`program_interactions.csv` is untouched.** Local resources don't introduce new clawback/exemption math; they introduce *access paths*. The `administers_programs` FK carries that, not a new interaction kind.

This preserves the existing program model intact while adding the "who delivers it near me" layer that the federal/provincial tiers never needed (those are centrally administered).

---

## 4. Recommendation 3 — Locale dimension + retrieval filtering

**The operative filter key is `serves_municipalities`.** Retrieval flow:

1. User states (or profile holds) their municipality, e.g. "Hamilton."
2. Runtime looks up the `geography_crosswalk` row for Hamilton → `{cmsm: Hamilton, dso_region: Hamilton-Niagara, oh_athome_region: HNHB, ctc: Ron Joyce, school_boards: [HWDSB, HWCDSB, Viamonde, MonAvenir]}`.
3. Select `local_resources` where `serves_municipalities` contains "Hamilton" **OR** `service_system_region` ∈ the resolved region set. Select `programs` where `jurisdiction != local_on` **OR** (`local_on` AND `serves_municipalities` contains "Hamilton").
4. Load only that slice + the always-in-context reasoning data (interactions, diagnoses, schema, decline templates) into the model.

**Why this dovetails with the existing plan:**
- `retrieval_design.md` already names this exact transition as the point where the all-in-context V1 design breaks (>300K tokens once many municipalities exist) and prescribes "retrieve heavy data; always-include light reasoning data." Local resources are the heavy, locale-partitioned data; the crosswalk is the index that does the partitioning. We are filling in the mechanism that doc anticipated.
- `mvp_build_plan.md` Phase 1 already lists "retrieve only the slice the query touches" and treats facts as retrieved/citable, never baked. The locale filter is precisely that slice for the local tier.

**For the pilot specifically (still all-in-context):** with only Hamilton populated, everything still fits in one window, so no retrieval infrastructure is required yet. But we author the data *as if* filtered — every local row carries `serves_municipalities` / `service_system_region` from day one — so the day we add city #2, turning on the locale filter is a runtime change, not a data migration. This is the same "reserve the field now, use it later" discipline already used for Layer 2's `is_hypothetical`.

---

## 5. Recommendation 4 — Quality bar for local entries

### Decided: the three kinds of local content, and what each requires

Landscape research (§1b, plus the Toronto/Peel/Hamilton program scan) showed local content sorts into three kinds that stretch the existing model by very different amounts. **Decision (2026-06-02): all three are in scope for the local tier.**

- **Kind 1 — genuine local *programs*.** A rule-based benefit with eligibility + value, created/funded/rule-set end-to-end by a municipality (Hamilton Special Supports, HSR Fare Assist, Recreation Assistance, Seniors Tax Rebate; Toronto Fair Pass, Welcome Policy, Hardship Fund). **Fits `programs.csv` as-is** (`jurisdiction = local_on` + `serves_municipalities`). **No reversal of any prior exclusion** — this is what the programs table is for.
- **Kind 2 — provincial programs administered locally.** Provincial frameworks the municipality runs as Service Manager with local waitlists/discretion (child-care subsidy, social housing, OW/ODSP discretionary benefits). **The program stays a single provincial-tier row — never forked per municipality.** The *local delivery fact* (who administers it here, local waitlist, where to apply) attaches via `local_resources.administers_programs`, not a new program row.
- **Kind 3 — pure *providers*.** Organizations that *deliver* services (Community Living Hamilton, Extend-A-Family respite, Lynwood Charlton, Ron Joyce CTC). The "who," not the "what." **This is the one deliberate reversal** of the old `schema.md` exclusion ("Providers, not programs. Layer 2 will track relationships with specific providers per family"). The reversal is intentional and bounded: Layer 1 holds a *curated, locale-filtered, neutral* set of providers ("what exists here"); Layer 2 still holds the *per-family relationship* ("the Smith family's coordinator, and how it went"). Promoting providers is necessary because the physician's value thesis is that the community-rooted providers are the disproportionately high-value, hard-to-find layer — excluding them would ship the easy half and skip the half that matters most.

**Program vs. provider test (for borderline cases):** *"where do I apply for a benefit/entitlement?"* → program (kind 1/2). *"who delivers the service near me?"* → provider (kind 3). Eligibility/admission criteria do **not** classify — providers routinely have admission rules ("we serve people with developmental disabilities 0–18"); that's a *property* we may record, not what makes something a provider.

### Inclusion criteria for kind-3 providers (all three required)

A provider is promoted into Layer 1 only if it is:

1. **Inside the disability-service system** — non-profit / government-designated / funded / federation-member, serving the bounded population (not a generic commercial business).
2. **Scarce, specialized, and hard to find** — the navigation value. A family can't easily route to it alone. (A coffee shop fails here even though it's a "who that delivers"; a respite agency passes.)
3. **Clears the quality bar** (below).

### The quality bar — six checkable tests (apply to kinds 1, 2-local-attachment, and 3)

Every item is a yes/no verifiable at population time. **All required to ship; any failure → held back** (trustworthy-but-small):

1. **Real, independently verifiable entity.** The strictest test, and the structural fix for VC-2. The org must appear in **≥2 independent authoritative places, at least one governmental/registry/federation** — concretely, an org-owned domain *plus* at least one of: a **CRA charity registration / Business Number**; an **Ontario Business Registry** entry; or a listing on a **government / Crown-agency / recognized-federation page** (MCCSS, DSO, Ontario Health atHome, Community Living Ontario, OACRS/Empowered Kids Ontario, Family Service Ontario). Federation membership is the cheapest strong signal (a Community Living Ontario member listing *is* third-party vetting). "Community Living Hamilton" passes (own domain + CL Ontario member + charity); a fabricated "Community Legal Clinic of Hamilton" fails on all counts.
2. **Live, org-owned URL** — HTTP 200, content matches the org, verified at population (no 404 / redirect-to-error / parked page). The stored citation is **always** the org's own page. **211 Ontario corroborates existence (and can count toward test 1) but is never the stored URL** — consistent with the v3.1 URL audit (28% of guessed URLs were broken).
3. **Documented catchment / service boundary** — we can state which municipalities or which named service region it serves, sourced from the org's page or a government directory. Undocumented → `confidence: low` → held back.
4. **In-population service match** — its own service description shows it serves the bounded population (developmental disability, Ontario, in-scope ages). Keeps out adjacent-but-irrelevant orgs.
5. **Verifiable contact** — a real phone or address (the actual deliverable: "who do I call"), consistent across sources.
6. **Evidence of current operation** — current-year content / active programs / live phone. Stops us surfacing a defunct agency.

### Confidence grading

- **`high`** — own official site verified live **+** government/registry/federation corroboration **+** documented catchment.
- **`medium`** — own site verified live **+** catchment stated, but corroboration is weaker (e.g. only a 211 record backs it; no gov/registry/federation listing).
- **`low`** — any required item inferred or undocumented → **does not ship in the pilot.**

`confidence` + `last_verified_date` populated on every row, same semantics as `programs`.

Net effect: the pilot ships a *smaller, trustworthy* set rather than comprehensive-but-flaky. This matches the "reliability over polish" memory and the freshness commitment — the local tier's whole value thesis collapses if a family clicks a citation and lands on a dead page. **This bar + inclusion criteria will be promoted into `schema.md` (next to the freshness ritual) when the table lands in Phase 3.**

---

## 6. Recommendation 5 — Freshness ritual extension

Auditing hundreds of unstable local URLs quarterly is unmanageable, so the ritual extends **by locale partition, not by exhaustive sweep**:

- **Per-launched-locale ownership.** We only maintain the locales we've actually shipped. Pilot = Hamilton only. The quarterly + event-triggered sweep (already defined in `layer_one_findings.md` v3.1) is scoped to *launched* locales' `local_resources` + the `serves_municipalities`-relevant program rows.
- **Same triggers** (provincial budget, ODSP rate, benefit-year transitions) plus a local-specific one: **agency restructuring / amalgamation** (common in this sector — note LHIN→HCCSS→Ontario Health atHome).
- **Tiered cadence within a locale:** stable anchors (DSO office, Community Living, CTC, school boards, legal clinic) on the normal quarterly cadence; the volatile hyperlocal tail (small respite/rec providers) gets a lighter "verify URL resolves" check and is the first to drop to `low`/be removed when it rots. The locale-filter structure is what makes this bounded: an unmaintained locale can be flagged stale without affecting any other locale's answers.

---

## 7. Recommendation 6 — Pilot selection + generalization

**Recommended pilot: Hamilton.** Rationale:

- **Already in the test surface** — T7 and T14 carry Hamilton context, so the focused golden re-run has real signal.
- **Directly closes VC-2** — the two logged hallucinations (Community Living Hamilton, "Community Legal Clinic of Hamilton") are both Hamilton entities now verified to real orgs + URLs.
- **The Contact Hamilton hub** collapses three of the hardest categories (DSO intake, Passport admin, children's coordinated access) into one verifiable node — a clean first build.
- **It exercises the hard case, so the pattern generalizes.** As a single-tier city that is its own CMSM, sitting inside a multi-county DSO region (Hamilton-Niagara), a multi-county atHome region (HNHB), with 4 school boards and a regional CTC, Hamilton instantiates *every* geography-overlap problem the model must handle. A pilot that only worked for a tidy nested county would teach us nothing about the 9-DSO-region / 14-atHome / 72-board reality.

**What city #2 inherits:** the `local_resources` + `geography_crosswalk` schema unchanged; the `resource_type` and `geography_type` enums; the quality bar and per-locale freshness cadence; and the "find the local administering body for each province-wide program" checklist. Expansion becomes: add one crosswalk row, populate that locale's resources against the bar, verify URLs, done — no schema work. The pilot's deliverable is as much the *repeatable method* as the Hamilton rows.

---

## 8. What populating Hamilton will concretely add (preview, pending sign-off)

A rough shape so the scope of Phase 3 is visible before approval — **not** populated yet:

- **1** `geography_crosswalk` row (Hamilton).
- **~0–1** new `programs` rows (`local_on`): City of Hamilton Special Supports Program, if it clears the program-vs-resource test.
- **~10–14** `local_resources` rows, e.g.: DSOHNR (intake_routing, administers `prog_dso`), Contact Hamilton (intake_routing, children's), Passport HN / passporthn.ca (program_administrator, administers `prog_passport`/`prog_ssah`), Community Living Hamilton (service_provider), Ron Joyce Children's Health Centre (service_provider), HWDSB + HWCDSB (+ Viamonde, MonAvenir) (service_provider, administers `prog_iep`), Hamilton Community Legal Clinic (advocacy_legal), ARCH (advocacy_legal, province-wide), Hamilton & District Extend-A-Family (service_provider, respite/rec), Lynwood Charlton Centre (service_provider, child/youth MH).
- **Schema doc** (`schema.md`) updated with the new table, crosswalk, and `jurisdiction`/`serves_municipalities` changes.
- **Alpha prompt** updated: surface local resources **only** when grounded in a Layer 1 row for the user's locale; never invent a specific phone/address/org not present in Layer 1 (the structural close on VC-2). When no local row exists for a locale, name the *type* of resource + the province-wide handoff (DSO, ARCH, Law Society Referral), never a fabricated specific.
- **Focused golden re-run** T7 / T14 on `claude-sonnet-4-6`; **findings note** `notes/local_data_pilot_findings.md`.

---

## 9. Decision log (product-owner sign-off, 2026-06-02)

**Decided:**
- ✅ **Quality bar = trustworthy-but-small.** Hold back `low`-confidence / undocumented-catchment rows from the pilot.
- ✅ **211 Ontario is discovery-only** — corroborates existence, never the stored citation.
- ✅ **Pilot = Hamilton.**
- ✅ **All three kinds of local content are in scope** (kind 1 local programs, kind 2 provincial-administered-locally, kind 3 pure providers). Kind 3 is a deliberate, bounded reversal of the old "providers belong in Layer 2" exclusion (see §5).
- ✅ **Build `geography_crosswalk.csv` now** (one Hamilton row) rather than deferring to city #2.
- ✅ **Store former-municipality aliases** so a user saying "Dundas" matches Hamilton. *(Superseded in implementation, 2026-06-02→03: aliases live in the **crosswalk** `former_municipalities` column, NOT in each program's `serves_municipalities`. Resolution is alias → city → region; program rows carry only the canonical city. This scales to multi-city two-tier regions like Peel. Formalised as runbook §2.10.)*
- ✅ **Six-test measurable quality bar + kind-3 inclusion criteria** agreed (§5), to be promoted into `schema.md` in Phase 3.

**Still open / awaiting final go:**
1. **Three-table shape** (extend `programs` + new `local_resources` + new `geography_crosswalk`) — discussed; recommendation stands. Confirm to lock.
2. **Province-wide non-program orgs** (ARCH, Autism Ontario): recommendation is `local_resources` with `geography_type = province` (they're providers/advocacy, not programs). Confirm.

On final go I'll proceed to Phase 3 in this session: populate against the bar, verify every URL live (Chrome MCP for canada.ca, WebFetch elsewhere), update `schema.md` and the alpha prompt, re-run T7/T14, and write the findings note.

---

## 10. Action-source schema decisions — Phase 2 / M2.2 (owner-ratified 2026-06-19)

Gate for the action-source coverage plan ([`plan_action_source_coverage.md`](plan_action_source_coverage.md)).
Owner confirmed before any population. **All additions are additive + store-only** (none flow into the
served prompt in V1 — exactly like `means_test_rules`).

**(a) Action source = new `action_url` column on `programs`** (NOT a repoint of `apply_url`). Nullable. The
most action-proximate gov URL (direct form / online-apply portal / registration page), distinct from the
explainer `apply_url`. A program may have the action URL, the explainer, both, or neither — all valid. The
"both" rows are an answer-design need for Phase 3 (which to surface + how to frame the pair).
- *Store-only mechanics (owner choice "allow in full-mode"):* excluded from the served/**compact** context by
  the `COMPACT_FIELDS["programs"]` allow-list in `build_alpha_context.py` (no code change needed) → served
  prompt + `web/prompt` copy stay **byte-identical** → **no golden gate**. It DOES appear in the non-served
  **full** reference context (`alpha_context_full.txt`), which changes additively and is committed.
- *Validation:* `validate_data.py` hard-fails a non-`https` `action_url` and **warns** (doesn't fail) on an
  unrecognized host, so a legitimate new agency domain flags for review rather than breaking the build.

**(b) Two more additive store-only columns on `programs`** (D-data-6, back Phase-3 D7/D8):
`appeal_window` (deadline + mechanism to challenge a denial) and `retroactive_window` (how far back a
benefit/claim can be backdated). Both nullable text; null = none published (honest, never fabricated). Same
store-only treatment as `action_url`.

**(c) D2 eligible/excluded spend catalog = new `fund_spend_catalog` table** (owner ruled "structured"). One
row per (flexible fund, spend category): `catalog_id` (PK, `spend_`), `program_id` (FK, pipe-OK),
`category`, `eligibility` enum (`eligible`/`excluded`/`conditional`), `description`, `source_url`,
`last_verified_date`, `confidence`, `notes`. **Not assembled into any context** (not even full) → fully
store-only like `means_test_rules`. Sized small enough (22 rows) to land in Phase 2 without splitting out.

**(d) D-data-1 Independent Facilitation = routing knowledge, NOT a program row.** Modeled as an `intake_routing`
`local_resources` row pointing to OIFN's facilitator directory (IF is a Passport-fundable *use*, delivered by
member facilitators — not a province-wide program with its own eligibility/value). **NB:** `local_resources`
IS served → adding these rows is golden-gated, so the IF + navigator rows were deferred out of the store-only
Phase 2 commit (see the verification log's gate finding + the Phase 3 prompt).
