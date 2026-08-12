# Caregiver Exploration — Data Schema (Layer One and Layer Two)

**Version:** 0.15 (action-source coverage: additive `action_url` + `appeal_window` + `retroactive_window` columns on programs; new `fund_spend_catalog` table — all **store-only**, see below)
**Scope:** Layer One: federal Canadian + Ontario provincial programs relevant to a person in Ontario with a developmental disability and their caregivers. Layer Two: per-family projection of that landscape onto a specific Care Receiver, Caregiver(s), evidence on hand, and enrollment states. A person in Ontario cares about both layers; "Ontario only" means Ontario provincial *plus* federal, since federal applies wherever the person lives.
**Purpose:** Layer One describes the programs and what each requires, neutral to any applicant. Layer Two captures one family's actual state against that landscape — what they have, where they stand, what's coming. Layer Two is drafted as a hypothesis-to-be-broken by caregiver conversations; entries are marked `decided` / `drafted` / `wants caregiver validation` so the validation conversations have a specific agenda.

**Changes since v0.14 (action-source coverage — Phase 2, 2026-06-19 — see `notes/plan_action_source_coverage.md`, `notes/phase2_action_url_audit.md`, `notes/phase2_action_url_verification.md`):**
- Added six **additive, store-only** columns to `programs` (Table 1): **`action_url`** (the most action-proximate government URL — a direct application form, online-apply portal, or registration page — distinct from the explainer `apply_url`; a program may carry the action URL, the explainer, both, or neither — all valid), **`appeal_window`** (deadline + mechanism to challenge a denial), **`retroactive_window`** (how far back a benefit/claim can be backdated), **`alt_action_urls`** (secondary official action channels, e.g. Passport's MyDirectPlan alongside eCLAIM), and **`funding_period_rules`** (fiscal-period/carryover/claim-deadline rules, precise enough to surface a deadline proactively), and **`program_mechanics`** (operational "how the funding works" — Passport's Service Options, PMF role, MAA, advances, pre-approval, repayment). `apply_url` is unchanged. Populated additively, verified to the live gov source: 30 `action_url`, 11 `appeal_window`, 5 `retroactive_window`, plus the Passport claim-platform + funding-period rules.
- Added new **`fund_spend_catalog`** table: structured eligible/excluded/conditional spend categories for the flexible funds (Passport, SSAH, Enhanced Respite, FMHC) — the "I have the money, now what can I spend it on?" job. See the table section below.
- **Store-only (like `means_test_rules`):** none of these flow into the served/compact alpha context — `action_url`/`appeal_window`/`retroactive_window` are excluded by the compact field allow-list in `build_alpha_context.py`, and `fund_spend_catalog` is not assembled into context at all. They appear in the **full** reference context only. The served prompt + `web/prompt` copy stay byte-identical → **no golden gate** in Phase 2. Phase 3 (answer design) wires the action source + windows + spend catalog into the served prompt and adds the framing rules (golden-gated).
- No change to the v0.7 voice prompt.

**Changes since v0.13 (geography-structure audit, 2026-06-11 — see `notes/region_structure_audit.md`):**
- Added `administering_tier` enum (`region` / `city` / `single_tier`) to `programs` (Table 1), populated for all `local_on` rows (empty for federal/provincial). Closes the one structural gap the audit found: the region-vs-city delivery tier for local programs previously lived only in free-text `administering_body`.
- Added the **Geography model** section under the local tier: documents the deliberate multi-axis crosswalk design (vs a single hierarchy), the three-tier binding frame (eligibility / routing / provider / non-binding-planning), the label-collision warning, that the six Ontario Health regions are a planning layer that binds nothing (deliberately NOT an axis), and that `oh_athome_region`'s legacy-LHIN values are the *current* operative 14-branch names (one agency since 2024-06-28, geography intact).
- No new tables; no change to the v0.7 voice prompt. `last_verified_date` bumped on `geography_crosswalk` rows re-verified against source during the audit.

**Changes since v0.8:**
- Added `plain_language_summary` field to `programs` (Table 1). 2-3 sentences per program, in the voice of a knowledgeable caregiver explaining the program to another caregiver. Designed for the alpha to read out almost verbatim when asked "what is this program?" Populated for all 25 programs in this version. Caregiver-warm tone (direct, caring, competent — see `memory/caregiver-warm-nurse-tone.md`). Distinct from `notes` (which is for internal/edge-case context) and from `typical_annual_value_notes` (which is for specific dollar mechanics).

**Changes since v0.7:**
- Added `last_verified_date` field to `programs` (Table 1). Captures the date each program row was last verified against its authoritative source. Operationalises the Layer One freshness commitment (quarterly review + event-driven triggers). Will be populated as part of the cluster verification chunks (Chunks 2–4).
- Added new **Table 5: `program_interactions`** to capture multi-program rules and interactions that don't fit cleanly as gateway relationships or join rows. Examples: the RDSP 10-year clawback rule, RDSP-balances-exempt-from-ODSP-asset-test, CDB-doesn't-claw-back-ODSP, DTC re-verification dynamics at 18, ODSP earnings exemption math. Reliable multi-hop reasoning in V1 depends on having these explicitly captured rather than buried in `notes` columns. Will be populated through the cluster chunks and the cross-cluster chunk.
- The derived views (formerly Tables 5–6) are renumbered to Tables 6–7. Layer Two tables (formerly 7–13) are renumbered to 8–14. Substantive content is unchanged.
- Extended `program_type` enum on Table 1 to include `legal_mechanism` (for Henson Trust and similar Ontario-recognised legal instruments). This landed during Chunk 0 (gap pass) ahead of the v0.8 cut.

**Changes since v0.6:**
- Added Layer Two (Tables 7–13) as a first hypothesis. Entities: persons, care_receivers, caregivers, relationships, professionals, evidence (instances), enrollments. Plus state machines on evidence and enrollments, a persistent profile composition (structured Layer Two + open-form context document), conversation/explanation audit log, and question-map progress tracking. Every Layer Two element carries a confidence tag against caregiver validation; nothing here is committed until tested against lived experience. Layer One is unchanged.

**Changes since v0.5:**
- Added `acquisition_model` enum column to `programs` (Table 1). Distinguishes *entitlement* programs (qualify → receive) from *discretionary_allocation* programs (qualify → enter a queue or pool, may not receive, or may receive less than the maximum) from *gateway* programs (eligibility itself is the benefit because it unlocks downstream programs). This was surfaced before the full population pass began because the question "what will I actually get" vs "what might I get" is one of the most important framings for a family navigating the cobble, and burying it in `notes` would have made the distinction informal and inconsistent. Backfilled `prog_dtc` as `entitlement`. If a program turns out to need a fourth value during population (e.g. a hybrid core/focused funding structure), the enum will be extended at that point.

**Changes since v0.4:**
- Added `professional_certification` to the `category` enum used by both Requirements (Table 2) and Evidence Types (Table 3). Captures requirements/artifacts whose substance is *a qualified professional's attestation* (signature, credentials), distinct from the content being attested (`functional_assessment`, `proof_of_disability`, etc.) and from `produced_by` (which records who *makes* the artifact). The DTC's `req_practitioner_certification`, `req_practitioner_credentials`, and `et_t2201_part_b` already use this value; this change brings the schema doc in line with the populated sample data. Expected to recur across DSO, ODSP, ACSD, OAP, SSAH and any other program with a clinical sign-off gate.

**Changes since v0.3:**
- **Three-way join restructure.** `program_requirements` and `requirement_evidence_types` merge into a single richer table, `program_requirement_evidence`, keyed on (program, requirement, evidence_type). This lets different Programs accept different Evidence Types for the same Requirement, which is the real-world case. Also gives per-program recency rules their natural home.
- Scope clarified: Ontario means Ontario provincial *plus* federal, since federal programs apply in Ontario.

**Changes since v0.2:**
- Evidence Types is first-class (added v0.3)
- Requirements simplified; produced_by/form/recency moved to Evidence Types (added v0.3)
- Added `category` to Evidence Types (added v0.3)

**Changes since v0.1:**
- Diagnosis gating, submission frequency, delegation rules, granularity rule (added v0.2)

---

## What's in this document

Five source tables and the schema for each:

1. **`programs`** — one row per program
2. **`requirements`** — one row per distinct piece of information or action a program needs
3. **`evidence_types`** — one row per kind of artifact that can satisfy Requirements
4. **`program_requirement_evidence`** — the three-way join: per (program, requirement, evidence_type), captures whether the requirement is mandatory for the program, whether this evidence type is the primary path for that program-requirement, per-program recency rules, and conditional application
5. **`program_interactions`** — multi-program rules and interactions that don't fit as gateway relationships or join rows: clawback rules, asset-exemption rules, re-verification dynamics, earnings-exemption math, etc. Captures the rule-level facts that reliable multi-hop reasoning needs to surface explicitly.

Plus two derived views:

6. **`program_requirements_matrix`** — Programs × Requirements (overlap heatmap)
7. **`requirement_evidence_matrix`** — Requirements × Evidence Types (artifact reuse heatmap)

Both derived views regenerate from the source tables.

Then Layer Two — per-family projection — is captured across Tables 8–14 (see *Layer Two* section below).

---

## Conventions

- IDs are stable lowercase snake_case strings prefixed by entity type (e.g. `prog_dtc`, `req_sin_care_receiver`). Stable means: once assigned, never changed.
- Dates are ISO 8601 (`YYYY-MM-DD`). Where a date is approximate, use `YYYY-MM` or `YYYY`.
- Empty/unknown values are `null` (left blank in CSV), not the string `"unknown"` or `""`.
- Boolean fields use `true` / `false`.
- Free-text notes go in their dedicated `notes` columns, never in structured columns.
- Multi-value fields use a `|` (pipe) separator (e.g. `child|adult|both`), never commas, because commas live inside notes.
- A `confidence` column on populated rows uses: `high` (directly sourced from official documentation), `medium` (inferred from practitioner guides or news), `low` (inferred from general pattern, needs validation).
- All URLs stored in Layer 1 are authoritative sources — either a relevant federal, Ontario, or Crown-agency government domain (`canada.ca`, `ontario.ca`, `dsontario.ca`, `ontariohealthathome.ca`, `sada.mcss.gov.on.ca`, `services.gov.on.ca`, `forms.ontariodrugbenefit.ca`), or a non-profit organization formally designated by government to administer a specific program (e.g., `marchofdimes.ca` for HVMP). Third-party explainers, news articles, and aggregator sites are not stored.

---

## Table 1 — `programs`

One row per program. Captures what the program is, who runs it, when it's active in a person's life, and what gateway it depends on.

| Column | Type | Required | Description |
|---|---|---|---|
| `program_id` | string | yes | Stable ID, prefix `prog_` (e.g. `prog_dtc`, `prog_passport`) |
| `name` | string | yes | Full program name |
| `short_name` | string | no | Common abbreviation (e.g. `DTC`, `ODSP`) |
| `plain_language_summary` | string | yes | 2-3 sentences explaining what the program is, in the voice of a knowledgeable caregiver explaining it to another caregiver. Designed for the alpha to read out almost verbatim when asked "what is this program?" Caregiver-warm tone: direct, caring, competent. Not a substitute for the structured fields (eligibility, amount, etc.) — it's the canonical orientation a user gets first. |
| `jurisdiction` | enum | yes | `federal` / `provincial_on` / `local_on` (Ontario-specific in v1; province field allows extension). `local_on` = a genuine municipal/regional program (city creates, funds, and rule-sets it). See the local-tier section below. |
| `serves_municipalities` | string | no | Pipe-separated locale filter key. **Empty** = serves the whole jurisdiction (all `federal` and `provincial_on` rows) and is always loaded. Populated only for `local_on` rows (e.g. `Hamilton`) so the retrieval layer can include just the relevant locale's slice. Resolve municipality → overlapping service regions via `geography_crosswalk`. |
| `administering_tier` | enum | no | `region` / `city` / `single_tier`. **Only meaningful for `local_on` rows** (empty/null for `federal` and `provincial_on`). Captures *which municipal tier delivers the program*, which `serves_municipalities` + `administering_body` could only express in free text. `region` = an upper-tier service manager delivers it region-wide (e.g. Peel TransHelp → all of Peel); `city` = a single lower-tier municipality delivers it (e.g. Mississauga ActiveAssist); `single_tier` = a single-tier municipality (Toronto, Hamilton) that delivers at one level. Lets routing deterministically answer "is this whole-region or this-city-only" — important because two-tier regions *invert* which services sit at which tier (Peel keeps specialized transit regional; Halton keeps it municipal). See the Geography model section below. |
| `administering_body` | string | yes | Department or agency (e.g. `MCCSS`, `CRA`, `ESDC`, `Ministry of Education`, `City of Hamilton`) |
| `program_type` | enum | yes | `income_support` / `reimbursement_funding` / `tax_credit` / `savings_vehicle` / `service_eligibility_gateway` / `direct_service` / `education` / `legal_mechanism` / `discount_access` (`discount_access` for disability discount/access cards like the Access 2 Card; `legal_mechanism` for Ontario-recognised legal instruments like Henson Trust that aren't government programs but interact with the cobble's rules) |
| `acquisition_model` | enum | yes | `entitlement` (eligibility confirmed → benefit follows; "what I get") / `discretionary_allocation` (eligibility confirmed → enter queue or pool, may not receive or may receive less than maximum; "what I may get") / `gateway` (eligibility itself is the benefit because it unlocks downstream programs) |
| `age_min` | integer | no | Youngest age eligible. `null` = no minimum (e.g. `0`) |
| `age_max` | integer | no | Oldest age eligible. `null` = no maximum |
| `gateway_program_id` | string | no | If this program requires eligibility in a *gateway* program (e.g. RDSP requires DTC), the program_id of the gateway. `null` if no upstream gateway. |
| `is_gateway` | boolean | yes | `true` if this program acts as a gateway that unlocks other programs |
| `is_means_tested` | boolean | yes | `true` if eligibility depends on income/assets |
| `means_tested_on` | enum | no | `care_receiver` / `caregiver` / `family` / `null`. Indicates whose income is tested if applicable. |
| `eligible_diagnosis_categories` | string | yes | Pipe-separated list of which diagnostic groups the program accepts: `autism` / `intellectual_disability` / `developmental_disability` / `physical_disability` / `mental_health` / `sensory` / `any`. `any` = no diagnostic gate. This is the program-level diagnostic gate. |
| `diagnosis_gate_notes` | string | no | Free text describing how the diagnostic gate is actually enforced (e.g. "DSO requires cognitive AND adaptive function scores below threshold on accepted instruments") |
| `typical_annual_value_low` | integer | no | Lower bound of typical annual dollar value, CAD. Range, not exact. |
| `typical_annual_value_high` | integer | no | Upper bound of typical annual dollar value, CAD |
| `typical_annual_value_notes` | string | no | E.g. "depends on assessment", "waitlist for full allocation" |
| `application_lifecycle` | enum | yes | `one_time` (apply once, lasts indefinitely) / `periodic` (renews every N years) / `annual` / `ongoing_reimbursement` |
| `renewal_interval_years` | integer | no | If `periodic`, how often. `null` otherwise. |
| `legislation_reference` | string | no | Statute or regulation, e.g. "Income Tax Act s. 118.3" |
| `overview_url` | string | yes | Canonical landing page — what the program is. Default URL surfaced when no specific intent is detected. |
| `amount_url` | string | yes | Page where dollar values / amounts / thresholds live. Surfaced for "how much" queries. May equal `overview_url` when both intents live on the same page. |
| `eligibility_url` | string | yes | Page where eligibility criteria / gates live. Surfaced for "do I qualify" queries. May equal `overview_url`. |
| `apply_url` | string | yes | Page where the application process / forms live. Surfaced for "how do I apply" queries. May equal `overview_url`. |
| `contact_url` | string | yes | Page with phone / email / contact information for the administering body. Surfaced when the user needs to take an action we can't take on their behalf. May equal `overview_url` when contact info is on the landing page. |
| `last_verified_date` | date | no | ISO 8601 — date this row was last verified against the authoritative source. Operationalises the Layer One freshness commitment (quarterly review + event-driven triggers). When stale beyond the threshold, answers grounded in this row should surface the staleness to the user. |
| `confidence` | enum | yes | `high` / `medium` / `low` |
| `notes` | string | no | Free text |
| `action_url` | string | no | **(v0.15, additive, store-only.)** The most **action-proximate** government URL — a direct application form, an online-apply portal, or a registration/application page — as distinct from the explainer `apply_url`. `null` when the `apply_url` is already the action source, or when no distinct action source exists (a tax-return line, automatic enrolment, a legal mechanism, an assessment/phone-intake-routed service, or a fund opened at a financial institution). A program may carry the action URL, the explainer, both, or neither — all valid. Verified to the live gov source; **not surfaced in the served prompt in V1** (Phase 3 wires it in). |
| `appeal_window` | string | no | **(v0.15, additive, store-only.)** The deadline + mechanism to challenge a denial (e.g. "File a Notice of Objection within 90 days of the notice of determination"; "Internal Review within 30 days → Social Benefits Tribunal within 30 days"). `null` where no formal appeal/review is published. Backs the Phase-3 proactive appeal-window surfacing (D7). |
| `retroactive_window` | string | no | **(v0.15, additive, store-only.)** How far back a benefit/claim can be backdated, if at all (e.g. DTC "up to 10 years"). `null` where none is published. Backs the Phase-3 retroactive-window surfacing (D8). |
| `alt_action_urls` | string | no | **(v0.15, additive, store-only.)** Pipe-separated *secondary* official action channels, when a program has more than one (the primary stays in `action_url`). E.g. Passport's claim e-filing platforms: `action_url` carries one, `alt_action_urls` the other(s) — eCLAIM + MyDirectPlan (both ministry-endorsed). Same host discipline as `action_url`. |
| `funding_period_rules` | string | no | **(v0.15, additive, store-only.)** For flexible/reimbursement funds: the fiscal-period, carryover, and claim-deadline rules in a form precise enough to surface (and compute a deadline) proactively. E.g. Passport: fiscal year Apr 1–Mar 31; claim's fiscal year set by date *received*; no carryover; new submission deadline = 12 months after the fiscal year of receipt ends. `null` where not applicable. Backs Phase-3 proactive deadline-surfacing. |
| `program_mechanics` | string | no | **(v0.15, additive, store-only.)** The operational "how the funding actually works" mechanics that aren't eligibility, value, or a single typed URL — e.g. Passport's three Service Options (Self-Administer / Transfer Payment Recipient / Broker), the Person Managing Funds (PMF) role + rules, Modified Accrual Accounting, supporting-document rules, advances for hardship, the pre-approval process, and repayment/misuse. `null` where not applicable. Distinct from `notes` (internal/edge-case) — this is canonical user-facing operating knowledge for Phase-3 surfacing. |

### Notes on key columns

**`acquisition_model`** captures the family-facing distinction between *what you get* and *what you may get*. `entitlement` programs deliver the benefit once eligibility is confirmed (DTC, ODSP, RDSP grants, CDB, CDB-child, CDCP, Passport baseline, IEP services, ACSD where qualifying triggers a rate). `discretionary_allocation` programs put qualifying applicants into a queue or pool where receipt depends on available funding, MCCSS prioritisation, or per-application assessment of need (Passport full, SSAH, OAP focused funding where applicable). `gateway` describes programs whose only "benefit" is conferring eligibility status that unlocks other programs (DSO). The distinction matters because a family deserves to know in advance whether their effort produces a near-certain outcome or a contingent one. It is *not* a substitute for `is_means_tested` or `gateway_program_id` — those answer different questions.

**`gateway_program_id`** is the link that creates the dependency cascade. Most federal programs point at `prog_dtc`; most provincial adult-side programs point at `prog_dso`. Child-side programs and the gateways themselves have `null` here. This is *not* a generic foreign key — it specifically captures "what must this person already be enrolled in for this program to be reachable."

**`age_min` and `age_max`** apply to the *Care Receiver's* age, not the Caregiver's. Whether the Caregiver's age matters is captured in the requirements themselves.

**`means_tested_on`** is a Layer-one neutral property — it doesn't say what the threshold is, only whose income is checked. The specific threshold lives in a Requirement (e.g. `req_acsd_family_income_below_threshold`) rather than as a Program attribute, because thresholds change.

**Typed URLs (`overview_url` / `amount_url` / `eligibility_url` / `apply_url` / `contact_url`)** replace the earlier single `official_url`. Each maps to a user-intent: "tell me about this" → `overview_url`; "how much" → `amount_url`; "do I qualify" → `eligibility_url`; "how do I apply" → `apply_url`; "who do I contact" → `contact_url`. All five are required and always populated explicitly — when the same page serves multiple intents (Henson Trust, IEP, single-page tax-credit pages), the same URL is repeated across columns. No nulls; no implicit "same as overview." Per-rule provenance for multi-program interactions continues to live on `program_interactions.source_url`, which is unchanged.

---

## Table 2 — `requirements`

One row per distinct piece of information or action that any program asks an applicant to provide. The same Requirement can appear in many programs (where overlap shows up). The *artifacts* that satisfy Requirements live in `evidence_types`, not here.

| Column | Type | Required | Description |
|---|---|---|---|
| `requirement_id` | string | yes | Stable ID, prefix `req_` (e.g. `req_sin_care_receiver`, `req_proof_of_disability`) |
| `name` | string | yes | Short human-readable name |
| `description` | string | yes | What this requirement is, in plain language |
| `category` | enum | yes | `identification` / `demographics` / `financial` / `proof_of_disability` / `functional_assessment` / `professional_certification` / `legal_authority` / `application_action` / `consent` / `historical_documentation` |
| `relates_to_role` | enum | yes | `care_receiver` / `caregiver` / `both` / `family_unit` |
| `submission_frequency` | enum | yes | `once` (lifetime, e.g. birth certificate) / `per_application` (fresh each program) / `annual` (yearly renewal) / `on_change` (only when something changes) |
| `delegation_allowed` | enum | yes | Who can satisfy this on the Care Receiver's behalf: `care_receiver_only` (must be the CR themselves) / `caregiver_with_authority` (Caregiver can do it with POA or guardianship) / `either` (no restriction) |
| `reusable_across_programs` | boolean | yes | `true` if a single Evidence artifact satisfying this Requirement can be reused across multiple Programs. `false` if each program needs its own distinct artifact. |
| `is_universal` | boolean | yes | `true` if this Requirement applies to virtually every program in the cobble (e.g. name, SIN). `false` otherwise. Quick filter for high-overlap items. |
| `confidence` | enum | yes | `high` / `medium` / `low` |
| `notes` | string | no | Free text. Use for tricky aspects (e.g. for proof of disability: "ODSP accepts DSO eligibility letter as proof since 2016") |

### Notes on key columns

**Requirements no longer carry `produced_by`, `form_or_artifact`, or `recency_required_months`.** Those are properties of the *artifact* that satisfies the requirement, not the requirement itself. A "proof of disability" Requirement can be satisfied by a doctor's letter OR a DSO eligibility letter OR a psych assessment — different producers, different forms, different recency rules. Those properties live on Evidence Types, with per-program overrides on the three-way join.

**The Requirement / Evidence Type / Evidence distinction.** Three levels:
- **Requirement** = the abstract need (e.g. "proof of disability")
- **Evidence Type** = the kind of artifact that can satisfy it (e.g. "doctor's letter describing functional impact")
- **Evidence** = a specific instance (e.g. "Dr. Mehta's letter dated April 2024") — Layer two only

**`is_universal`** is a hand-flagged shortcut. The real count of how many programs reference a requirement is the row count in `program_requirements` filtered to that `requirement_id`.

---

## Table 3 — `evidence_types`

One row per kind of artifact that can satisfy Requirements. This is the entity that makes "minimize duplication, maximize reuse" structural rather than a series of special-case bridges.

| Column | Type | Required | Description |
|---|---|---|---|
| `evidence_type_id` | string | yes | Stable ID, prefix `et_` (e.g. `et_doctors_letter_functional`, `et_psych_assessment_adaptive`, `et_dso_eligibility_letter`) |
| `name` | string | yes | Short human-readable name |
| `description` | string | yes | What kind of artifact this is, in plain language |
| `category` | enum | yes | Same enum as Requirements: `identification` / `demographics` / `financial` / `proof_of_disability` / `functional_assessment` / `professional_certification` / `legal_authority` / `application_action` / `consent` / `historical_documentation`. Lets you match Requirements to acceptable Evidence Types by category as a sanity check. |
| `form_name` | string | no | Specific form number or name, if standardised (e.g. `T2201 Part B`, `DSO ASR`, `ODSP Disability Determination Package`). `null` for non-form artifacts. |
| `produced_by` | enum | yes | `applicant` / `caregiver` / `medical_doctor` / `nurse_practitioner` / `psychologist` / `psychiatrist` / `occupational_therapist` / `physiotherapist` / `speech_language_pathologist` / `audiologist` / `optometrist` / `social_worker` / `school` / `government_agency` / `financial_institution` / `legal_professional` / `multiple_acceptable` |
| `produced_by_alternates` | string | no | If `multiple_acceptable`, pipe-separated list (e.g. `medical_doctor|nurse_practitioner|psychologist`) |
| `recency_typical_months` | integer | no | Typical maximum age for this Evidence Type to be considered fresh. Requirements can override. `null` = no typical recency expectation (e.g. birth certificate is forever) |
| `is_enrollment_artifact` | boolean | yes | `true` if this Evidence Type is produced *by completing enrollment* in another Program (e.g. DSO eligibility letter, DTC approval notice, ODSP eligibility letter). Lets Layer two cascade enrollments automatically. |
| `produced_by_enrollment_in_program_id` | string | no | If `is_enrollment_artifact = true`, the program_id whose enrollment produces this Evidence Type |
| `family_pays_out_of_pocket` | boolean | yes | `true` if the family typically pays to obtain this artifact |
| `cost_low_cad` | integer | no | Lower bound of typical out-of-pocket cost, CAD. `null` if free. |
| `cost_high_cad` | integer | no | Upper bound. |
| `cost_mechanism` | enum | no | `uninsured_paperwork` (doctor charges to fill the form, not billable to OHIP) / `private_assessment` (psychological assessment outside the public system) / `government_fee` / `legal_services` / `partially_insured` (covered if a billable code applies) / `no_cost`. `null` if `family_pays_out_of_pocket = false`. |
| `cost_notes` | string | no | Free text — "recoverable on tax return", "OHIP covers if billed under code X" |
| `confidence` | enum | yes | `high` / `medium` / `low` |
| `notes` | string | no | Free text — e.g. for T2201 Part B: "the 'treatment is working' trap; doctors often write themselves into denial by noting therapeutic progress" |

### Notes on key columns

**`is_enrollment_artifact` and `produced_by_enrollment_in_program_id` together** handle the cascade case structurally. The DSO eligibility letter is an Evidence Type with `is_enrollment_artifact = true` and `produced_by_enrollment_in_program_id = prog_dso`. The DTC approval notice is similar. This means Layer two can compute: "when this family completes enrollment in Program X, what Evidence Types automatically become available, and what Requirements does that satisfy across all other programs?"

**Cost lives here, not on Requirements**, because the cost is a property of the artifact, not of what it's being used for. A psychological assessment costs $1,500-$3,000 to obtain regardless of whether it's being used to satisfy DSO's needs or ODSP's. Same artifact, same cost, different downstream uses.

**Recency lives here primarily** because freshness windows are a property of the artifact's content (a psych assessment becomes stale as the person changes; a birth certificate never does). Requirements override only when a specific program is stricter than the typical window.

---

## Table 4 — `program_requirement_evidence`

The three-way join. One row per (program, requirement, evidence_type) triple where that program references that requirement AND accepts that evidence type as a way to satisfy it. This is where the most operational facts live.

If Program A references "proof of disability" and accepts a doctor's letter, the DSO eligibility letter, OR a psych assessment as satisfying it, that's *three* rows in this table — one per acceptable evidence type. If Program B references "proof of disability" but accepts only the DSO eligibility letter, that's one row.

| Column | Type | Required | Description |
|---|---|---|---|
| `program_id` | string | yes | FK to `programs.program_id` |
| `requirement_id` | string | yes | FK to `requirements.requirement_id` |
| `evidence_type_id` | string | yes | FK to `evidence_types.evidence_type_id` |
| `is_mandatory` | boolean | yes | `true` if the Requirement is mandatory for this Program. (Consistent across all rows sharing the same program_id+requirement_id — i.e. if a Requirement is mandatory for a Program, every Evidence Type row for that pair has `is_mandatory = true`.) |
| `is_primary` | boolean | yes | `true` if this Evidence Type is the typical/expected path for this specific Program-Requirement. `false` if it's an accepted alternate. |
| `recency_required_months` | integer | no | Per-Program override of the Evidence Type's `recency_typical_months`. `null` means the Evidence Type's typical recency applies (or no recency rule). |
| `applies_when_age_min` | integer | no | If this Requirement-Evidence combination only applies to applicants over a certain age. `null` = no age condition. |
| `applies_when_age_max` | integer | no | Upper age condition. |
| `applies_when_diagnosis_category` | string | no | Pipe-separated list: `autism` / `intellectual_disability` / `physical_disability` / `mental_health` / `sensory` / `any`. `null` or `any` = no diagnostic condition. |
| `applies_when_other_condition` | string | no | Free-text for other conditions. Used sparingly. |
| `where_submitted` | string | no | Physical location within the application (e.g. "T2201 Part A", "ODSP DDP package"). |
| `submission_stage` | enum | no | `initial_application` / `assessment_phase` / `annual_renewal` / `triggered_event`. |
| `confidence` | enum | yes | `high` / `medium` / `low` |
| `notes` | string | no | Free text — e.g. "ODSP accepts DSO eligibility letter as proof since 2016", "T2201 required if claiming under mental functions" |

### Notes on key columns

**Why one merged table instead of two.** Earlier drafts had `program_requirements` (program → requirement) and `requirement_evidence_types` (requirement → evidence type) as separate joins. The problem: Program A might accept three Evidence Types for "proof of disability" while Program B accepts only one. That fact lives in *neither* of the two-way joins — it requires the three-way relationship. Merging them keeps the model honest.

**Implication for population.** A row exists for each acceptable combination. If "proof of disability" is needed by Program A and Program A accepts three Evidence Types for it, that's three rows. If a Requirement is mandatory for a Program but the Program accepts only one Evidence Type, that's one row.

**Querying.** To answer "is Requirement X mandatory for Program Y?" — find any row where `program_id = Y AND requirement_id = X` and check `is_mandatory`. To answer "what Evidence Types does Program Y accept for Requirement X?" — list rows matching that pair. To answer "across all programs, where does Evidence Type Z fan out to?" — filter by `evidence_type_id` and count distinct `(program_id, requirement_id)` pairs.

**Conditional application** lives here for the same reason it lived on the old `program_requirements`. A specific Program might require T2201 Part B mental-functions section only if the Care Receiver has a mental disability — that's an `applies_when_diagnosis_category` condition on that row.

**Recency override.** A psych assessment with adaptive scores has a typical recency window (set on the Evidence Type — say 60 months). A specific Program might be stricter — say DSO accepts only within 36 months. That stricter rule lives in `recency_required_months` on the join row, overriding the Evidence Type's typical window.

---

## Table 5b — `diagnoses` (lookup table; added in v0.11 Phase G)

A reference table mapping common diagnosis names users would say to the schema's `eligible_diagnosis_categories` enum on programs. Not a clinical taxonomy — it's a *vocabulary bridge* so that when a user says "my child has FASD" or "Down syndrome" or "level 3 autism", the alpha can map that to the categories used in program gates.

| Column | Type | Required | Description |
|---|---|---|---|
| `diagnosis_id` | string | yes | Stable ID, prefix `dx_` |
| `common_name` | string | yes | The primary name users will recognize |
| `alternate_names` | string | no | Pipe-separated synonyms / older names / common variants |
| `maps_to_categories` | string | yes | Pipe-separated subset of program-level categories: `autism` / `intellectual_disability` / `developmental_disability` / `physical_disability` / `mental_health` / `sensory`. Multiple categories OK for multi-system conditions. |
| `description` | string | yes | 1-2 sentence plain-language description |
| `typical_severity_range` | enum | no | `mild` / `moderate` / `severe` / `varies` |
| `typical_onset` | string | no | When the condition typically presents — at birth / early childhood / adult onset / any age |
| `notes` | string | no | Free text — which programs typically apply, edge cases, clarifying considerations |

### How this table is used

The `diagnoses` table is a *lookup*, not a gating mechanism. It exists because users will describe their situation in diagnostic terms ("my son has CP, what programs does he qualify for?") and the alpha needs to translate that into the categorical model.

**Critical limitation — this table does not substitute for functional gates.** Every program in Layer 1 has a `diagnosis_gate_notes` field that explains the *actual* eligibility test, which is almost always functional rather than diagnostic. For example: a person with autism *may* qualify for DSO, but only if they also have intellectual + adaptive impairment per SIPDDA criteria. A person with CP may qualify for ADP, but the eligibility test is for the specific equipment category, not the underlying diagnosis.

The alpha must never tell a user "your diagnosis is X, therefore you qualify for Y." The honest answer is always: "Your diagnosis maps to these program categories; here's what each program actually tests for; here's what evidence you'd need to demonstrate qualification."

### Population conventions

The table is intentionally not exhaustive. Coverage targets:
- The 20-30 most common diagnoses in the bounded population (severe lifelong disability in Ontario)
- Conditions whose mapping to schema categories is tricky (FASD straddling developmental + intellectual + behavioural; ABI not meeting DSO's pre-18 onset; severe mental illness as a non-developmental disability category)
- Conditions named differently in lay vs. clinical terminology (Asperger's → ASD; legacy "mental retardation" → ID)

Adding a diagnosis here should be done when caregiver-research surfaces a name not currently covered, or when a real edge case emerges where the existing categorization fails. Not every rare genetic syndrome needs its own row — `any` + `diagnosis_gate_notes` already covers the long tail.

---

## Table 5 — `program_interactions`

Multi-program rules that don't fit cleanly into gateway relationships, evidence reuse, or join rows. One row per distinct rule/interaction. Captures the kinds of facts that reliable multi-hop reasoning needs to surface explicitly: clawbacks, exemptions, calculation rules, bypass routes, re-verification triggers, evidence reuse patterns.

| Column | Type | Required | Description |
|---|---|---|---|
| `interaction_id` | string | yes | Stable ID, prefix `int_` (e.g., `int_rdsp_ten_year_clawback`, `int_rdsp_exempt_from_odsp_assets`) |
| `name` | string | yes | Short human-readable name |
| `description` | string | yes | Plain-language rule statement — what the interaction actually does in concrete terms |
| `programs_involved` | string | yes | Pipe-separated list of `program_id`s the rule touches |
| `kind` | enum | yes | `cascade` / `clawback` / `exemption` / `bypass` / `re_verification_trigger` / `calculation_rule` / `evidence_reuse` / `eligibility_rule` |
| `trigger` | string | no | What event/condition triggers the interaction (e.g., "withdrawal from RDSP within 10 years of grant/bond") |
| `consequence` | string | no | What happens when triggered (e.g., "Assistance Holdback Amount of grants and bonds is clawed back") |
| `applies_when_age_min` | integer | no | If the rule has an age-gated trigger |
| `applies_when_age_max` | integer | no | If the rule has an age-gated trigger |
| `applies_when_other_condition` | string | no | Free-text condition (e.g., "applicant has CPP contribution history") |
| `source_url` | string | no | Authoritative source URL for the rule |
| `last_verified_date` | date | no | ISO 8601 — date this rule was last verified against source. Parallel to the `programs` field. |
| `confidence` | enum | yes | `high` / `medium` / `low` |
| `notes` | string | no | Free text — caveats, edge cases, common misunderstandings |

### Notes on the `kind` enum

- **`cascade`** — A's outcome enables/unlocks something at B. Most cascade relationships are already captured by `gateway_program_id`; use this `kind` for cascades that aren't gateway-shaped (e.g., a state of A creates a *condition* for B without B requiring A).
- **`clawback`** — A's outcome reduces or reverses B's value. RDSP 10-year clawback if grants/bonds were paid and the holder withdraws too early.
- **`exemption`** — A is excluded from B's rule. RDSP balances are exempt from ODSP's $40K asset limit. CDB payments are exempt from ODSP income calculation.
- **`bypass`** — A's status satisfies B's eligibility requirement, replacing what B would otherwise demand. The DSO eligibility letter bypasses ODSP's DDP requirement.
- **`re_verification_trigger`** — An event/age-gate triggers A to require re-confirmation. DTC re-verification at age 18 because adult eligibility criteria differ from child criteria.
- **`calculation_rule`** — Math or formula governing how A affects B's amount. ODSP's earnings-exemption rules ($1,000/month free, then 75% deduction).
- **`evidence_reuse`** — The same artifact satisfies disability-proof requirements in multiple programs. The psychoeducational assessment satisfies DSO, ODSP-via-bypass, Passport (inherits), OAP, IEP.
- **`eligibility_rule`** — A constraint on *who* qualifies or *who* may act/be paid under a program, where the rule isn't a gateway, a calculation of an amount, or an evidence reuse. Use for participant-eligibility constraints that reliable answers must surface — e.g., who can (and cannot) be hired and paid as a Passport support worker ("can I pay my mother/spouse?"). (Added 2026-06-23; distinct from `calculation_rule`, which governs an *amount*.)

### Notes on use

Interaction rules are read alongside the four source tables when the system answers multi-hop questions. They are *not* alternatives to the existing gateway/enrollment relationships in `programs` and `evidence_types`; they capture rules that aren't naturally representable there. When a rule *could* be modeled either as an interaction row or as a structural relationship in the other tables, prefer the structural representation; reserve `program_interactions` for genuinely cross-cutting rules.

---

## Table 5c — `fund_spend_catalog` (added v0.15; additive, store-only)

Structured eligible/excluded/conditional spend categories for the **flexible funds** — the programs that hand a family money to spend (Passport, SSAH, Enhanced Respite, FMHC). Answers the post-allocation **"I have the money, now what can I spend it on?"** job that the explainers leave to prose. One row per (fund, spend category). Verified to the authoritative program page; **store-only** (not assembled into the served prompt — Phase 3 wires it in alongside the eligible-vs-excluded answer pattern, D9/D2).

| Column | Type | Required | Description |
|---|---|---|---|
| `catalog_id` | string | yes | Stable ID, prefix `spend_` (e.g. `spend_ssah_basic_living`) |
| `program_id` | string | yes | FK to `programs.program_id`. Pipe-separated when a category applies to more than one fund row (e.g. `prog_passport_baseline\|prog_passport_full`). |
| `category` | string | yes | Short spend-category name (e.g. "Caregiver respite", "Basic living costs") |
| `eligibility` | enum | yes | `eligible` / `excluded` / `conditional` (conditional = allowed within a cap or only under a stated condition) |
| `description` | string | yes | Plain-language statement of what the category covers / why it's excluded, faithful to the source |
| `source_url` | string | yes | Authoritative gov page the rule was verified against |
| `last_verified_date` | date | no | ISO 8601 |
| `confidence` | enum | yes | `high` / `medium` / `low` |
| `notes` | string | no | Free text — caps, effective dates, known-incomplete flags |

**Coverage note (2026-06-22 — both PDF gaps closed in the second pass):** all 34 rows are now `confidence: high`. The Passport catalog is the **full Appendix B Inadmissible Expenses** list, decoded from the Passport Program Guidelines PDF (2023). The FMHC fact-sheet PDF was decoded and **confirms there is no published "who-cannot-be-paid" list** in the patient materials (genuinely unpublished, not a data gap) — the FMHC rows capture purchase/employ-per-care-plan + the care-plan ceiling. SSAH's eligible/excluded lists are complete (HTML). Enhanced Respite inherits the SSAH categories (its source defers to SSAH); only its $4,130 cap + reimbursement mechanism are fund-specific. *(The PDFs were fetched via `curl` — not domain-blocked — and decoded with `pypdf` + `cryptography`; the Chrome-MCP block on `files.ontario.ca` was never the real blocker.)*

---

## Table 6 (derived) — `program_requirements_matrix`

Not a source — regenerated from Programs, Requirements, and `program_requirement_evidence` whenever they change. Useful for human reading.

A wide-format table where rows are Requirements (one per `requirement_id`), columns are Programs (one per `program_id`), and cells contain one of:

- empty: this program does not reference this requirement
- `M`: mandatory
- `M*`: mandatory but conditional (see notes; some `applies_when_*` field is set)
- `O`: optional

Plus a final column `program_count` showing how many programs reference each requirement. Sorting descending on this column surfaces the highest-overlap requirements at the top — which is the same as the highest-leverage targets for the bespoke-at-scale product.

---

## Table 7 (derived) — `requirement_evidence_matrix`

Not a source — regenerated from Requirements, Evidence Types, and `program_requirement_evidence`. Useful for seeing artifact reuse opportunities.

A wide-format table where rows are Evidence Types (one per `evidence_type_id`), columns are Requirements (one per `requirement_id`), and cells contain one of:

- empty: this Evidence Type does not satisfy this Requirement
- `P`: primary — typical/expected satisfying artifact
- `A`: alternate — accepted but not the default path

Plus a final column `requirement_count` showing how many Requirements this Evidence Type can satisfy. The Evidence Types with the highest counts are the most leveraged artifacts to produce well — one well-written piece of paper satisfying ten things across the cobble.

---

---

# Layer Two — Per-Family Projection

Layer Two captures one specific family's state against the Layer One landscape. Where Layer One says "the DTC requires X, Y, Z," Layer Two says "*this family* has applied for the DTC on date A, holds these specific evidence artifacts B and C, and is in state D."

**Status:** v0.7 first draft. Treat every Layer Two element as a hypothesis to be tested against real caregivers, except where marked **decided**. Confidence tags throughout:
- **decided** — committed based on prior conversation; not seeking caregiver validation on this aspect.
- **drafted** — derived from Layer One logic; reasonable but not validated.
- **wants caregiver validation** — explicit uncertainty; the caregiver conversation should test this.

Layer Two does NOT change Layer One. Layer One tables and rows remain the canonical landscape; Layer Two references them via foreign keys.

---

## Conventions for Layer Two

- IDs use stable prefixes per entity: `per_` for persons, `cr_` for care_receivers, `cg_` for caregivers, `pro_` for professionals, `ev_` for evidence instances, `en_` for enrollments, `rel_` for relationships.
- Every Layer Two row carries `confidence` (`high` / `medium` / `low`) describing how confident the system is in the *family's* report of this fact (e.g. "user said exact date" = high; "user said 'sometime in 2020'" = medium; "user said 'I think we have it'" = low). Separate from Layer One's `confidence` which is about the data quality of the cobble itself.
- Every Layer Two row carries `source` describing how the fact was captured: `user_chat` / `user_voice` / `user_interview` / `user_upload` / `system_inference` / `professional_provided`.
- Every Layer Two row carries `last_verified_at` so the system can re-confirm stale facts on a cadence (parallel to Layer One's freshness commitment).
- Every Layer Two row carries `is_hypothetical` boolean, defaulting to `false`. V1 only writes `false`; V2's state-change reasoning will use `true` for sandboxed scenarios. Reserved upfront so V2 is a small delta rather than a schema migration.
- Dates are ISO 8601. Imprecise dates can use `YYYY-MM` or `YYYY` — the confidence field captures the imprecision.

**[decided]** The hypothetical flag is reserved in V1 but only used by V2. All confidence/source/last_verified/is_hypothetical fields are present from day one.

---

## Table 8 — `persons`

**[drafted]** The base entity. A Person is identified by an ID and can play multiple roles (Care Receiver in one family, Professional in another, Caregiver across multiple families if applicable).

| Column | Type | Required | Description |
|---|---|---|---|
| `person_id` | string | yes | Stable ID, prefix `per_` |
| `legal_name` | string | yes | Full legal name |
| `preferred_name` | string | no | What the person actually goes by, if different |
| `date_of_birth` | date | no | ISO 8601 — required for most cobble reasoning but may be deferred during onboarding |
| `sin` | string | no | Sensitive. **[decided]** Deferred until needed for a specific application; storage policy still being designed (see open question in V1 brief). |
| `contact_email` | string | no | |
| `contact_phone` | string | no | |
| `address_current` | string | no | Mailing address |
| `address_province` | string | no | Two-letter code; used to gate Ontario-only programs |
| `pronouns` | string | no | Optional |
| `created_at` | timestamp | yes | |
| `notes` | string | no | Free text |

**[wants caregiver validation]** Whether caregivers think of Persons as distinct entities or whether everyone in the family blurs together in their mental model. May affect how the UI presents this.

---

## Table 9 — `care_receivers`

**[drafted]** A Person playing the Care Receiver role for one family. One Person can be a Care Receiver in only one family at a time in V1 (multi-family CRs are a V2+ edge case).

| Column | Type | Required | Description |
|---|---|---|---|
| `care_receiver_id` | string | yes | Stable ID, prefix `cr_` |
| `person_id` | string | yes | FK to `persons` |
| `primary_diagnoses` | string | no | Pipe-separated list of diagnostic categories: `autism` / `intellectual_disability` / `cerebral_palsy` / `down_syndrome` / `fasd` / `developmental_disability` / `physical_disability` / `other`. Maps to Layer One's `eligible_diagnosis_categories` for eligibility reasoning. |
| `diagnosis_details` | string | no | Free text — specific diagnoses, severity levels (e.g. autism Level 1/2/3), specifics that don't fit the category list |
| `diagnosis_first_documented_at` | date | no | Approximate; used by DSO criterion (onset before 18) and others |
| `school_status` | enum | no | `not_yet_school_age` / `in_school` / `aged_out` / `home_school` / `not_in_school` |
| `school_board_or_provider` | string | no | If in school |
| `iprc_identified` | boolean | no | Whether IPRC identification has happened |
| `iprc_categories` | string | no | Pipe-separated Ministry of Education exceptionality categories if identified |
| `residential_status` | enum | no | `lives_with_family` / `supported_independent` / `group_home` / `institutional` / `other` |
| `notes` | string | no | Free text |

**[wants caregiver validation]** The `primary_diagnoses` enum — whether this list covers the bounded population, whether the granularity (e.g. autism levels in `diagnosis_details` rather than in the enum) feels right, whether anything's missing.

**[wants caregiver validation]** Whether caregivers can confidently report `diagnosis_first_documented_at` or whether it's typically fuzzy. Affects how the system asks and how strict downstream reasoning can be.

---

## Table 10 — `caregivers`

**[drafted]** A Person playing the Caregiver role for one Care Receiver. Multiple caregivers per care receiver are allowed (primary + secondary).

| Column | Type | Required | Description |
|---|---|---|---|
| `caregiver_id` | string | yes | Stable ID, prefix `cg_` |
| `person_id` | string | yes | FK to `persons` |
| `care_receiver_id` | string | yes | FK to `care_receivers` |
| `is_primary` | boolean | yes | `true` if this is the primary caregiver. Exactly one per care_receiver. |
| `relationship_to_care_receiver` | enum | yes | `parent` / `step_parent` / `spouse_or_partner` / `sibling` / `adult_child` / `grandparent` / `other_relative` / `friend` / `paid_caregiver` |
| `legal_authority_type` | enum | no | `parental_implicit` (for minor CRs) / `poa_personal_care` / `guardianship` / `none` |
| `communication_preferences` | string | no | Free text — e.g. "voice ok during work hours, text preferred otherwise" |
| `notes` | string | no | Free text |

**[wants caregiver validation]** The `relationship_to_care_receiver` enum — coverage and whether the categories match how caregivers describe their roles.

**[decided]** One Person can be a Caregiver in multiple families (e.g. caring for both a child and a sibling). Layer Two captures this through separate `caregivers` rows pointing to the same `person_id`.

---

## Table 11 — `relationships`

**[drafted]** Links between Persons with effective dates. Most relationships are implicit in the caregivers / care_receivers tables; this table is for relationships that don't fit those (e.g. "this person is the back-up caregiver if I'm unavailable" — a relationship that doesn't map cleanly to is_primary). Lightweight in V1.

| Column | Type | Required | Description |
|---|---|---|---|
| `relationship_id` | string | yes | Stable ID, prefix `rel_` |
| `person_id_a` | string | yes | FK |
| `person_id_b` | string | yes | FK |
| `relationship_type` | enum | yes | `parent_of` / `spouse_of` / `sibling_of` / `child_of` / `backup_caregiver_for` / `supports` / `other` |
| `effective_from` | date | no | |
| `effective_to` | date | no | `null` if current |
| `notes` | string | no | Free text |

**[wants caregiver validation]** Whether this table earns its keep in V1 or whether the relationship vocabulary lives entirely on `caregivers`. Possible to defer this table to V2.

---

## Table 12 — `professionals`

**[drafted]** Specific practitioners (Dr. Mehta, psychologist at clinic X, ABA therapist, EA at school) the family interacts with. Linked to evidence they produce.

| Column | Type | Required | Description |
|---|---|---|---|
| `professional_id` | string | yes | Stable ID, prefix `pro_` |
| `person_id` | string | no | FK to `persons` — optional; many professionals don't need full Person records |
| `display_name` | string | yes | E.g. "Dr. Mehta" or "Sarah at OAP coordinator" |
| `specialty` | enum | yes | Same enum as Layer One's `produced_by` |
| `organization` | string | no | Clinic, hospital, agency name |
| `license_number` | string | no | If known |
| `contact_email` | string | no | |
| `contact_phone` | string | no | |
| `notes` | string | no | Free text — e.g. "great with Antonio; long appointment wait times" |

**[wants caregiver validation]** Whether caregivers want the system to track individual professionals at all, or whether this is overhead. The product can deliver value without modeling professionals as first-class.

---

## Table 13 — `evidence` (instances)

**[drafted]** Specific artifacts the family holds — instances of Layer One's Evidence Types. The actual T2201 PDF dated 2024-03-15 signed by Dr. Mehta is one evidence instance of `et_t2201_part_b`.

| Column | Type | Required | Description |
|---|---|---|---|
| `evidence_id` | string | yes | Stable ID, prefix `ev_` |
| `evidence_type_id` | string | yes | FK to Layer One `evidence_types` |
| `care_receiver_id` | string | yes | FK to `care_receivers` — whose evidence is this |
| `produced_by_professional_id` | string | no | FK to `professionals` if applicable |
| `produced_date` | date | no | When the document was created/signed |
| `expires_date` | date | no | If the artifact has a freshness window; null otherwise |
| `state` | enum | yes | See Evidence state machine below |
| `file_location` | string | no | Where the actual document lives — local file path, cloud URL, or a reference like "filed in red folder" if not digital |
| `last_used_at` | date | no | When this evidence was last submitted to satisfy a requirement |
| `confidence` | enum | yes | `high` / `medium` / `low` — how confident the system is in the captured details |
| `source` | enum | yes | How this was captured |
| `last_verified_at` | timestamp | yes | |
| `is_hypothetical` | boolean | yes | Default `false`; V2 use |
| `notes` | string | no | |

**Evidence state machine** (drafted; the named states are hypothetical, want caregiver validation):

- `not_yet_acquired` — the family knows they'll need this but doesn't have it yet
- `in_progress` — being produced (e.g. psychoed appointment is booked; T2201 is at the doctor)
- `on_file` — acquired and held by the family
- `expired` — past its expiry date; still in records but no longer satisfies recency-required requirements
- `superseded` — replaced by a newer version of the same Evidence Type

**[wants caregiver validation]** Whether the state granularity is useful or whether caregivers mostly think in just two states ("we have it" / "we don't"). May simplify to fewer states if validation shows the fine distinctions aren't tracked in caregivers' heads.

**[wants caregiver validation]** Whether `file_location` should accept non-digital references ("red folder," "the filing cabinet") gracefully, since not all caregivers have everything digitised.

---

## Table 14 — `enrollments`

**[drafted]** The state of a Care Receiver's relationship with each Program in Layer One.

| Column | Type | Required | Description |
|---|---|---|---|
| `enrollment_id` | string | yes | Stable ID, prefix `en_` |
| `care_receiver_id` | string | yes | FK |
| `program_id` | string | yes | FK to Layer One `programs` |
| `state` | enum | yes | See Enrollment state machine below |
| `applied_date` | date | no | When the application was submitted |
| `approved_date` | date | no | When approval came through, if applicable |
| `rejected_date` | date | no | If denied |
| `expires_date` | date | no | If the enrollment has a periodic renewal |
| `next_action_due` | date | no | The next thing the caregiver needs to do (renewal, receipts submission, recertification) |
| `current_allocation_amount_cad` | integer | no | Annualised, where applicable (Passport allocation, ODSP monthly × 12, etc.) |
| `confidence` | enum | yes | |
| `source` | enum | yes | |
| `last_verified_at` | timestamp | yes | |
| `is_hypothetical` | boolean | yes | Default `false`; V2 use |
| `notes` | string | no | |

**Enrollment state machine** (drafted; wants caregiver validation):

- `not_applied` — eligible (or potentially eligible) but the family hasn't applied
- `not_eligible` — determined to not qualify
- `preparing` — gathering documents, not yet submitted
- `applied` — submitted, awaiting decision
- `approved_active` — approved and currently receiving / enrolled
- `approved_waitlisted` — approved-in-principle but waiting for allocation (Passport full, OAP Core)
- `rejected` — denied
- `under_appeal` — appeal in progress (V1: state can be set; reasoning support is V2)
- `expired` — was active, no longer is, did not renew
- `closed` — intentionally exited (e.g. moved out of province)

**[wants caregiver validation]** The state set above — whether the granularity matches how caregivers think (especially the `preparing` vs `applied` split, and `approved_active` vs `approved_waitlisted`).

---

## Persistent profile — the open-form context document

**[decided]** Alongside the structured Layer Two tables, each user has an open-form context document — markdown-shaped, freely-edited (with confirmation) by the system over time. This captures everything that doesn't fit a schema:

- Caregiver's communication preferences ("she prefers email; voice ok after 8pm")
- The Care Receiver's quirks, preferences, interests, names of important people in their orbit
- The family's experiences with specific professionals or agencies (good, bad, mixed)
- Things the caregiver has shared in conversation that don't map to a column

This document is globally available across all threads / conversations. It is the "what makes the system feel like it knows the family" layer. The Claude-project analogy from earlier — a project has both structured assets and a freeform context document, and both are always in scope.

**[wants caregiver validation]** What goes in this document and what doesn't. Caregivers will probably surface kinds of information we haven't anticipated.

**[wants caregiver validation]** Whether caregivers want to be able to read/edit this document directly (transparency) or whether the system curates and surfaces it without exposing the raw form.

---

## Conversation log / explanation audit

**[decided]** The system logs:
- Every user-system exchange (chat or voice), including direction, timestamp, content, thread identifier
- Every *derivation* the system narrates to the user ("you qualify for X because you have Y") — captured at the moment of narration, not re-derived later

Purpose: trust-building (the user can see what the system has said), debugging (when the system was wrong, we can trace), and providing the substrate that V2's hypothetical reasoning will eventually learn from.

**[drafted]** Schema for the log table: minimum needed is `(timestamp, user_id, thread_id, direction, content, mode, references_to_entities, derivations_narrated)`. Will be sketched more precisely when V1 build begins.

---

## Question map progress tracking

**[decided]** For each user, the system tracks which questions from the question map (the artifact described in V1 brief, step 2) have been asked, answered, deferred, or declined. State per question:

- `not_yet_asked`
- `asked_pending` — asked, no answer yet
- `answered` — captured response
- `declined` — user opted not to answer
- `deferred` — system or user chose to come back later
- `not_applicable` — dependency-resolved to "doesn't apply" (e.g. asked about adoption arrangements when the CR has no adopted siblings)

This is what enables the progressive interview pattern — the system always knows what it still needs to learn.

**[drafted]** Schema: `(question_id, user_id, state, answer, answered_at, last_asked_at)`. Question map definitions live in the question map artifact, not in Layer Two.

---

## Cross-cutting principles

**[decided]** Memory is global to the user. Threads can be separated for conversation organisation, but the underlying profile (structured Layer Two + open-form context + question map progress) is shared across all threads. The system should not behave as if information from one thread is unknown in another.

**[decided]** Derivations are computed live from Layer One + Layer Two. Stored derivations are not used. The conversation log captures *explanations of derivations* at the moment they're given to the user, separately from the derivations themselves.

**[decided]** Updates to Layer Two from user input require explicit confirmation. "I just got the DSO letter" → "Got it. Confirming — DSO eligibility letter on file, dated [date]?" → only then captured. Conflicts (user says one thing now, said something different earlier) are surfaced explicitly: "you mentioned X earlier; today you mentioned Y; which is current?"

**[decided]** The system never guesses memory. If it doesn't have a fact, it says so and offers to be reminded. No fabricated continuity.

---

## What's deliberately NOT in Layer Two (V1)

- **Hypothetical state sandboxes.** The `is_hypothetical` flag is reserved but unused in V1; state-change hypothetical reasoning is V2.
- **Multi-family per user.** V1 assumes one user account = one primary caregiver = one (or possibly multiple) care receivers in one family unit. Extended-family coordination is V2+.
- **Cross-family analytics.** V1 keeps each family's Layer Two isolated. Population-level insights are not a V1 capability.
- **Automated import from external sources.** No CRA / school board / medical records integrations. User input only (chat / voice / manual upload).

---

---

## Naming and population conventions for the upcoming desk-research pass

- Requirements should be named at the most reusable level possible. "SIN" not "SIN for the DTC application form." If two programs need the same SIN but one wants it on a different form, that's the `form_or_artifact` column's job, not a separate Requirement.
- **Collapse to one Requirement when one artifact could plausibly satisfy multiple programs.** The whole point of the data model is to let the same Evidence satisfy multiple Requirements where possible. A single well-written doctor's letter that could in principle satisfy ODSP, SSAH, and ACSD is ONE Requirement, not three — even if each program wants the letter addressed differently. Format/addressing differences are captured in `program_requirements.notes`, not as separate Requirements. Only split into multiple Requirements when programs need *structurally different* artifacts (different forms, different content, different signing professional types) that no single document could plausibly satisfy.
- The practical test during population: "could a sophisticated family lawyer or paid advocate produce ONE document that satisfies this need across all the programs that reference it?" If yes, one Requirement. If no, multiple.
- If unsure whether two things are one Requirement or two, default to one. Splitting later is easy; merging later requires updating every reference.
- Confidence defaults to `medium` for desk-research populated rows unless directly sourced from an official program page, in which case `high`. Anything labelled `low` means I'm inferring from pattern and the row should be reviewed.
- Notes are encouraged for anything that doesn't fit structured columns. Especially: edge cases, gotchas, things that look simple but aren't (the "treatment is working" trap on T2201 Part B is exactly this kind of note).

---

## Status after v0.13 confirmatory sweep (Hamilton municipal completeness)

**Coverage gap closed.** A directed re-sweep of `hamilton.ca` (Chrome MCP, 2026-06-02) tested the suspicion that 7 municipal programs under-counted Hamilton's actual offering. It did: **+7 genuine Kind-1 municipal programs** were found, verified to the six-test bar, and added. Municipal programs 7 → 14; programs total 47 → 54 (still 40 federal/provincial).

**Change:**
- `programs`: +7 `local_on` Hamilton rows — `prog_hamilton_property_tax_deferral` (low-income seniors/persons-with-disabilities property-tax deferral; ODSP/GIS/CPP-D qualifier makes working-age disabled homeowners eligible), `prog_hamilton_special_supports` (City-funded health equipment/devices/services), `prog_hamilton_snow_clearing_subsidy` (sidewalk snow-clearing subsidy; serves under-65 disabled with proof), `prog_hamilton_access_to_housing` (central RGI/subsidized-housing registry; `service_eligibility_gateway`), `prog_hamilton_taxi_scrip` (subsidized taxi coupons; gated on ATS/DARTS registration — promoted from a notes-only mention to its own row), `prog_hamilton_home_management` (short-term in-home life-skills coaching; capacity-to-perform requirement limits fit for severe DD, kept for milder cases), `prog_hamilton_ontario_renovates_pwd` (forgivable accessibility-reno loan ≤ $25k; provincially funded / Hamilton-administered, borderline Kind 2 modeled as `local_on` for navigation). All `confidence=medium` (new pass; contacts verified, dollar thresholds read from site accordions and flagged for re-verification).
- `program_interactions`: +3 — `int_ats_gates_taxi_scrip` (`cascade`: ATS/DARTS registration gates Taxi Scrip; also set via `gateway_program_id`), `int_odsp_ow_auto_eligible_special_supports` (`bypass`: OW/ODSP waives the LIM test for Special Supports), `int_disability_proof_reuse_snow_clearing` (`evidence_reuse`: ODSP/CPP-D/DTC satisfies the disability test for Snow Clearing; income test still applies). 54 → 57.
- **Verified absent:** no low-income water/sewer-rate subsidy exists in Hamilton (searched; only general billing pages). Out of scope/skipped: Housing Allowances (chronic-homelessness gate), Dental & Denture and COHB (Kind-2 pointers, weak local contact), AODA accessibility info page (Kind 3).
- Depth was modeled only where a real dependency exists (Taxi Scrip gate; the two OW/ODSP reuse rules, mirroring the existing Fare Assist bypass). The remaining new programs are documented but structurally thin — depth matches reality.

**Carry-forward:** the medium-confidence dollar thresholds (property-tax income limits ~$43,704/$44,568; Special Supports and Home Management LIM tables; Ontario Renovates caps ~$300k home / ~$60k income) were visually confirmed on the City site but not copy-paste sourced — re-verify before any are promoted to `high`.

---

## Status after v0.13 depth backfill (7 confirmatory-sweep programs → full relational depth)

**Closes the depth gap the confirmatory sweep opened.** The +7 programs above shipped with program-row eligibility + 3 interactions but **zero** requirement/evidence joins — a half-finished pass by the [[model-programs-full-depth]] working principle (model every included program to full depth *to the extent it exists in reality*). This backfill brings all 7 up to the federal/provincial-grade depth target: requirements, evidence types, requirement→evidence joins, and the parent/child + apply-form URLs. No schema changes — depth expressed entirely through existing relational machinery.

**Change (data only — voice v0.7 untouched):**
- `requirements`: +10 reusable municipal requirements (58 → 68) — `req_proof_of_municipal_residency`, `req_proof_of_home_ownership_occupancy`, `req_proof_of_disability_status_municipal`, `req_municipal_program_application`, `req_proof_of_health_related_need`, `req_citizenship_or_immigration_status`, `req_no_social_housing_arrears`, `req_accessibility_modification_need`, `req_proof_of_ats_registration`, `req_property_value_limit`.
- `evidence_types`: +10 (56 → 66) — `et_property_assessment_notice` (MPAC; dual-use ownership + value), `et_disability_benefit_award_letter` (`multiple_acceptable`: ODSP/CPP-D/GIS), `et_property_tax_deferral_form`, `et_special_supports_application`, `et_snow_clearing_application` (the City's own form is branded "Snow Angels Application"), `et_ath_application_package`, `et_immigration_status_document`, `et_ats_photo_id` (**enrollment artifact** — `is_enrollment_artifact=true`, `produced_by_enrollment_in_program_id=prog_hamilton_ats_darts`; the hard-gate token for Taxi Scrip), `et_home_management_referral`, `et_ontario_renovates_application`.
- `program_requirement_evidence`: +38 join rows (375 → 413), distributed by real depth — Property Tax Deferral 6, Special Supports 6, Snow Clearing 6, Access to Housing 7, Home Management 5, Ontario Renovates 7, **Taxi Scrip 1** (only the hard gate — thin-where-real). Joins surface evidence-reuse: the ODSP/CPP-D disability letter satisfies the municipal disability test across programs; OW/ODSP status bypasses the income test for Special Supports and Snow Clearing (tied to `int_odsp_ow_auto_eligible_special_supports`, `int_disability_proof_reuse_snow_clearing`, `int_ats_gates_taxi_scrip`).
- The third upstream-dependency pattern now appears purely within the municipal tier: **local→local hard gate** via `gateway_program_id` + enrollment artifact (ATS/DARTS registration → `et_ats_photo_id` → Taxi Scrip), alongside the v0.12/v0.13 local→provincial gate and the OW/ODSP bypass.
- **URLs:** captured distinct parent/child + apply-form pages where they exist — all 7 `apply_url`s set to verified application-form PDFs/portals; `prog_hamilton_taxi_scrip` `eligibility_url` → ATS eligibility/registration page; `prog_hamilton_access_to_housing` `eligibility_url` → priority-applications child page. Verified in-browser before commit (Chrome MCP; hamilton.ca WAF-blocks curl/WebFetch).

**Depth matches reality:** Taxi Scrip carries a single join (its gate) by design; the structurally rich programs carry 5–7. Nothing was invented to equalize counts.

---

## Status after v0.13 (local relational depth — Hamilton pilot)

**Local tier reaches federal/provincial-grade relational depth.** v0.12 proved local *content* could be grounded; v0.13 proves local *structure* (dependencies, order-of-operations, requirements, evidence, timing) can be modeled at the same depth as the upstream tiers — the explicit goal of the Hamilton pilot before scaling. No new tables or columns; depth is expressed entirely through the existing relational machinery (`gateway_program_id`, `requirements`, `evidence_types`, `program_requirement_evidence` joins, `program_interactions`).

**v0.13 change:**
- `programs`: +2 backfilled `provincial_on` upstream targets the local tier depends on — `prog_accessible_parking_permit` (the provincial Accessible Parking Permit, `is_gateway=true`, form SR-LV-129, 5-yr renewal, O. Reg. 581/90) and `prog_ow` (Ontario Works, modeled minimally as the status that unlocks downstream local benefits). Programs total 45 → 47 (40 federal/provincial + 7 municipal). Backfill scoped to what the Hamilton pilot actually references.
- `requirements`: +3 — `req_proof_of_provincial_app`, `req_vehicle_registered_to_home_address`, `req_residential_care_need_assessment` (55 → 58).
- `evidence_types`: +6 — `et_provincial_app_application` (SR-LV-129), `et_provincial_app_permit` (enrollment artifact of `prog_accessible_parking_permit`), `et_vehicle_registration`, `et_ats_application_form`, `et_rcf_schedule20_assessment` (Schedule 20), `et_ow_eligibility_letter` (enrollment artifact of `prog_ow`) (50 → 56).
- `program_requirement_evidence`: +16 join rows wiring requirements↔evidence for the *deep* local programs (provincial APP, Hamilton reserved on-street permit, ATS/DARTS, RCF Subsidy, HSR Fare Assist, RAP, OW). The genuinely *thin* programs (Adapted/Inclusive Recreation, Camp Kidaca Support) were left without join rows on purpose — **depth matches reality; structure is not invented where none exists**.
- `gateway_program_id`: set on `prog_hamilton_accessible_parking_permit` → `prog_accessible_parking_permit` (first local→provincial hard gate).
- `program_interactions`: +2 — `int_provincial_app_gates_hamilton_parking` (`cascade`: provincial permit must precede the municipal reserved space) and `int_odsp_ow_auto_eligible_fare_assist` (`bypass`: ODSP/OW status auto-qualifies a household for HSR Fare Assist, waiving the income test). `prog_ow` was also folded into `int_adp_full_coverage_on_odsp_ow_acsd`'s `programs_involved` for consistency (52 → 54 interaction rows).
- The two upstream-dependency patterns established at the federal/provincial level now both appear locally: **hard "must-have-first"** via `gateway_program_id` + an enrollment-artifact evidence type (provincial APP → Hamilton parking), and **softer auto-eligibility** via a `program_interactions` bypass consuming an enrollment artifact (ODSP/OW letter → Fare Assist).

**Pilot conclusion:** local relational depth is achievable with the existing schema, no extensions required. The constraint for scaling is data labor (per-municipality dependency verification), not modeling capability. See `notes/local_data_pilot_findings.md`.

---

## Status after v0.12 (local tier — Hamilton pilot)

**Local tier added.** Third jurisdiction `local_on` introduced alongside `federal` / `provincial_on`, plus two new tables (`local_resources`, `geography_crosswalk`) and one new `programs` column (`serves_municipalities`). Built locale-by-locale; **Hamilton is the pilot**.

**v0.12 change:**
- `programs`: +1 column `serves_municipalities` (empty for all 38 existing federal/provincial rows = always-loaded); +7 `local_on` Hamilton municipal programs (HSR Fare Assist; Accessible Transportation Services/DARTS; Reserved Accessible On-Street Parking Permit; Recreation Assistance Program; Camp Kidaca Support Program; Adapted and Inclusive Recreation Programming; Residential Care Facilities Subsidy). Programs total 38 → 45.
- `local_resources` (new): 30 verified Hamilton + province-wide entities — 4 intake/routing, 1 program administrator, 18 service providers, 3 community hubs, 4 advocacy/legal (27 `local_on` + 3 `provincial_on` province-wide orgs with context).
- `geography_crosswalk` (new): Hamilton row (single-tier; CMSM = City of Hamilton; DSO = Hamilton Niagara Region; OH atHome = HNHB; CTC = Ron Joyce Children's Health Centre; boards = HWDSB|HWCDSB|CS Viamonde|CSC MonAvenir; former municipalities = Dundas|Ancaster|Stoney Creek|Flamborough|Glanbrook).
- Six-test quality bar and three-kinds model promoted from the strategy doc into this schema (above). All local-tier URLs verified live (HTTP 200) on 2026-06-02; WAF-blocked org pages flagged in `notes`.

**Closes voice-calibration issue VC-2** (local-info hallucination): grounded local entities (e.g. Hamilton Community Legal Clinic at `hamiltonjustice.ca` — the correct name, not "Community Legal Clinic of Hamilton") replace fabricated specifics.

## Status after v0.11

**Layer One:** five source tables, two derived views, fully populated and verified against 2026 authoritative sources. 38 programs (25 from earlier versions + 13 added in v0.11), 51 requirements, 48 evidence types, 309 join rows, 46 multi-program interaction rules. `last_verified_date` populated as 2026-05-27 across the full set.

**v0.11 change:** added 13 programs identified in the completeness pass — 6 federal (Disability Supports Deduction; EI Family Caregiver Benefit for Children and for Adults; Canada Student Grants for Students with Permanent Disabilities and for Services and Equipment; Specially-Equipped Motor Vehicle GST/HST Rebate) and 7 Ontario provincial (Trillium Drug Program; OHIP+; Healthy Smiles Ontario; Family-Managed Home Care; Home and Vehicle Modification Program; Substitute Decisions Act Legal Mechanisms; ODSP Employment Supports). Schema also expanded the URL-authority rule to include `ontariohealthathome.ca`, `marchofdimes.ca`, `forms.ontariodrugbenefit.ca`, `sada.mcss.gov.on.ca`, and `services.gov.on.ca` (provincial Crown agencies and government-designated administrators).

V1 population bound made explicit: every program respects `age_max` ≤ 65 to reflect the V1 scoping choice (defer 65+ terrain to a later version).

## Deliberately excluded from Layer 1

These programs and benefit categories were considered during the v0.11 completeness pass and deliberately excluded. Listed here so the exclusion is auditable rather than implicit.

| Excluded | Why |
|---|---|
| Veterans Affairs Canada disability supports | Different population (veterans), administered separately from CRA/ESDC disability stream |
| Indigenous Non-Insured Health Benefits (NIHB) | Different administrative route (FNIHB); intersects with bounded population only when Care Receiver is First Nations or Inuit |
| EI Compassionate Care Benefit (26 weeks, end-of-life) | Acute end-of-life only; outside lifelong-disability bounded population |
| Universal credits (GST/HST credit, Ontario Trillium Benefit components, Climate Action Incentive) | Not disability-specific; captured implicitly via "tax filing as prerequisite" interactions |
| Ontario Caregiver Tax Credit (provincial parallel to federal CCC) | Captured in CCC `notes` field as "provincial parallel credit applies on top"; consistent with how DTC and METC provincial parallels are handled |
| Northern Health Travel Grant | Geographic edge case; applies only to Northern Ontario residents who need to travel for specialist care. Defer to a later version. |
| Targeted Wage Subsidies / Opportunities Fund | Provider-side employment support funding, not direct-to-individual benefit |
| Provider-specific *programs* baked into `programs` | Providers are not programs and do not belong in the `programs` table. **Partially reversed for the local tier (v0.12):** in-scope local providers now live in the separate `local_resources` table — see the local-tier section. Layer 2 will still track a family's *relationship* with specific providers. |
| Ontario Works | Universal social assistance; not disability-specific. Mentioned only as transitional context in some `notes` fields. |

V1.x / V2 may revisit these decisions. Adding a program here is a deliberate scoping choice that should be made explicitly, not by drift.

---

## Local tier (v0.12) — `local_on` programs, `local_resources`, `geography_crosswalk`

The local tier adds municipal/regional knowledge as a third jurisdiction alongside `federal` and `provincial_on`. It is built **locale by locale** (pilot: Hamilton) and partitioned so the retrieval layer loads only the slice a query's locale touches (`serves_municipalities` is the filter key).

### Three kinds of local content

1. **Kind 1 — genuine municipal programs.** The city creates, funds, and rule-sets a benefit (e.g. HSR Fare Assist, the Residential Care Facilities Subsidy). These are **rows in `programs`** with `jurisdiction = local_on` and `serves_municipalities` set.
2. **Kind 2 — provincial programs administered locally.** A provincial program delivered by the municipality as Service Manager. The program stays **one `provincial_on` row — never forked per municipality**; the *local delivery fact* (who administers it here) attaches as a `local_resources` row of `resource_type = program_administrator` whose `administers_programs` points back at the provincial `program_id`.
3. **Kind 3 — providers/routing/advocacy.** Organizations that deliver services, route intake, or advocate. These are **rows in `local_resources`**. This is the deliberate, bounded reversal of the old provider exclusion.

### Program vs. provider test

"Where do I apply for a benefit?" → program (`programs`). "Who delivers the service near me?" → provider (`local_resources`). Eligibility/admission criteria do **not** classify — providers have admission rules too.

### Kind-3 inclusion criteria (all three required)

A provider is admitted to `local_resources` only if it is (a) **inside the disability-service system**, (b) **scarce, specialized, or hard to find** (not a commodity any directory lists), and (c) **clears the quality bar** below. Province-wide non-program orgs (ARCH, Autism Ontario, Community Living Ontario) are included with `jurisdiction = provincial_on`, `geography_type = province`, and explicit "what they do / do NOT do" context in `notes`.

### The six-test quality bar (population gate)

Every program/resource row in the local tier must pass **all six** to ship; any failure → held back. (Promoted here from the strategy doc; applies to `local_on` programs and to `local_resources`.)

1. **Real, independently-verifiable entity** — ≥2 authoritative sources, ≥1 governmental/registry/federation (CRA charity BN, Ontario Business Registry, or government/sector-federation listing).
2. **Live, organization-owned URL** — verified at population (HTTP 200). 211 is **discovery-only and never the stored citation**.
3. **Documented catchment / service area.**
4. **In-population service match** — clearly serves the in-scope population.
5. **Verifiable contact** (phone/address).
6. **Evidence of current operation.**

**Confidence grading:** `high` = own site + governmental/registry/federation corroboration + catchment; `medium` = own site + catchment, weak corroboration; `low` = anything inferred → **does not ship**. Trust-damaging errors (wrong figure, fabricated eligibility) are fixed immediately regardless of grade.

> WAF caveat: some legitimate org sites (e.g. `hwdsb.on.ca` deep paths) block automated checks (curl 404 / WebFetch 403) even though the page is live in a browser. Treat search-index + a current dated document as corroboration, store the org-owned URL, and flag "verify in browser" in `notes`.

### Table — `local_resources`

One row per local provider / routing hub / administrator / advocacy-legal / community hub. Prefix `loc_`.

| Column | Type | Required | Description |
|---|---|---|---|
| `resource_id` | string | yes | Stable ID, prefix `loc_` |
| `name` | string | yes | Full official name (carry name corrections here) |
| `short_name` | string | no | Common name |
| `plain_language_summary` | string | yes | Caregiver-warm 1-3 sentences; for province-wide orgs, state precisely what they do **and do NOT do** |
| `resource_type` | enum | yes | `intake_routing` / `program_administrator` / `service_provider` / `advocacy_legal` / `community_hub` |
| `jurisdiction` | enum | yes | `local_on` or `provincial_on` (province-wide orgs included with context) |
| `geography_type` | enum | yes | `municipal` / `dso_region` / `oh_athome_region` / `school_board` / `ctc_catchment` / `cmsm` / `province` / `custom` |
| `serves_municipalities` | string | no | Pipe-separated locale filter key (empty for `province`) |
| `service_system_region` | string | no | Named region (e.g. `Hamilton Niagara Region`, `HNHB`) |
| `administers_programs` | string | no | Pipe-separated `program_id` FKs (Kind-2 link back to the provincial program) |
| `parent_org` | string | no | Umbrella/affiliation (e.g. `The Salvation Army`, `L'Arche Canada`) |
| `address` | string | no | Street address |
| `phone` | string | no | Phone |
| `overview_url` | string | yes | Org-owned landing page (HTTP 200 at population) |
| `intake_url` | string | no | Intake/referral page |
| `contact_url` | string | no | Contact page |
| `last_verified_date` | date | yes | ISO 8601 |
| `confidence` | enum | yes | `high` / `medium` (`low` does not ship) |
| `notes` | string | no | Six-test grade, name corrections, verification flags |

### Table — `geography_crosswalk`

Resolves a municipality to its **non-coincident** overlapping service regions (a family overlaps ~5 region systems at once), plus former-municipality aliases for amalgamated cities. One row per municipality.

| Column | Type | Required | Description |
|---|---|---|---|
| `municipality` | string | yes | Canonical municipality name (the `serves_municipalities` value) |
| `municipality_type` | enum | yes | `single_tier` / `lower_tier` / `upper_tier` |
| `designation` | enum | yes | MMAH's official designation — `City` / `Town` / `Township` / `Municipality` / `Village`. Consumed by `build_locale_matcher.municipality_forms()`, which builds the ONE qualified form the place actually has ("Town of Milton"). Validated against the MMAH snapshot. **Added 2026-08-12 (E0c):** without it the matcher invented all designations, so a Township of Hamilton in Northumberland generated "City of Hamilton" and would have taken the token from the city that is one. |
| `upper_tier` | string | no | Upper-tier municipality, if any. Descriptive: it is the MUNICIPAL parent, and it is **not** what decides the slice. |
| `service_area` | string | yes | The **Service System Manager's area** — the service-system parent, which decides which slice every row of this municipality's local tier renders into (`shard_classify.service_area_of()`). Same string for every municipality of one area. Validated against the MMAH snapshot. **Added 2026-08-12 (E0c):** it used to be inferred from `municipality_type`/`upper_tier`, which is right for the first six areas and wrong for 193 of Ontario's 444 municipalities (Middlesex is served by the City of London; every northern-DSSAB municipality is single-tier but managed by its district board). Who serves whom is not derivable from municipal tiers. |
| `former_municipalities` | string | no | Pipe-separated pre-amalgamation names to match as aliases (e.g. Hamilton ⊇ Dundas, Ancaster, Stoney Creek, Flamborough, Glanbrook) |
| `cmsm` | string | yes | Consolidated Municipal Service Manager / Service System Manager |
| `dso_region` | string | yes | Developmental Services Ontario region (adult DD access) |
| `oh_athome_region` | string | yes | Ontario Health atHome region (legacy LHIN boundaries) |
| `ctc_name` | string | no | Children's Treatment Centre / CTC-function provider |
| `school_boards` | string | yes | Pipe-separated boards serving the municipality |
| `last_verified_date` | date | yes | ISO 8601 |
| `confidence` | enum | yes | `high` / `medium` / `low` |
| `notes` | string | no | Amalgamation history, non-coincidence caveats, board-specificity flags |

### Geography model — the deliberate multi-axis design (audited 2026-06-11)

A source-grounded audit (`notes/region_structure_audit.md`) confirmed the geography model and made it explicit here. The findings:

**Ontario has ~7 different, non-aligned regionalization schemes** — each tied to a different service system, deliberately non-coincident. A single family overlaps ~5–7 at once. A **single nested hierarchy cannot represent this**; the correct model is a **multi-axis crosswalk** that resolves a location into parallel, overlapping memberships. The crosswalk already does exactly this (`cmsm`, `dso_region`, `oh_athome_region`, `ctc_name`, `school_boards`), and all five reach the runtime via `build_alpha_context.py`. This is the intended design, not an accident — do not collapse it into a hierarchy.

**The three-tier binding frame** — the question that decides whether a geography needs modeling is *"does which unit you live in change the answer?"*:
- **Tier A — eligibility/amount geography** (changes whether you qualify or how much): **effectively none in scope.** Every federal and provincial program sets eligibility and amounts uniformly. (Lone exception: ODSP's Remote Communities Allowance north of the 50th parallel — far outside the V1 footprint, not modeled.)
- **Tier B — application-routing geography** (which office / waitlist / front door): `cmsm` (OW, social housing/RGI, childcare subsidy), `dso_region` (adult-DD intake — DD subset only), `oh_athome_region` (home-care intake). These are routing axes and are correctly columns.
- **Tier C — provider geography** (which local provider/institution, not eligibility): `ctc_name` (Children's Treatment Centre referral; CTCs are providers in `local_resources`), `school_boards` (resolved by *enrolment choice* among four parallel boards, not geographic assignment). **IEP is province-uniform** (O. Reg. 181/98) — the board is the *delivery* institution, not a gate.
- **Tier D — planning geography** (invisible to applicants, binds nothing): the **six Ontario Health regions** (North East, North West, East, Central, Toronto, West). These are a health-system planning/funding/governance layer (province → Ontario Health → 6 regional offices → Ontario Health Teams/providers); they take no individual applications and gate no benefit. **Deliberately NOT a crosswalk axis.** They are a strict rollup *above* the 14 Ontario Health atHome home-care areas.

**Label-collision warning:** the 6 Ontario Health regions, the 14 `oh_athome_region` areas, the 9 `dso_region` regions, and the 5 MCCSS regional offices all spawn similar names ("Central", "East", "Toronto", "Central West", "Hamilton Niagara"…) but are **different partitions of the province**. Never cross-wire them by label.

**`oh_athome_region` is current, not legacy.** The 14 Home and Community Care Support Services consolidated into one Crown agency, **Ontario Health atHome, on 2024-06-28**, but the geography did not collapse: the agency still operates **14 branches on the former-LHIN boundaries**, and a family is routed to one by postal code (one province line, 1-833-515-1234, auto-routes). So the legacy-LHIN values in `oh_athome_region` are the **current operative branch names** — they are the routing key, not 14 separate organizations. Keys exactly two Layer 1 programs (Enhanced Respite — a joint atHome+MCCSS assessment scoped to medically-fragile/technology-dependent children <18 — and Family-Managed Home Care).

**`administering_tier`** (added to `programs`) closes the one real gap the audit found: the region-vs-city delivery tier for `local_on` programs previously lived only in free text. Note a CMSM is not always 1:1 with one upper-tier municipality (e.g. City of London is CMSM for all of Middlesex; Simcoe County is CMSM for itself + Orillia + Barrie) — when expanding, source the `cmsm` value per-municipality from the official list, never infer from the region name.

**Deferred (not modeled):** if a "where exactly do I send the form / who do I call" feature is later built, the **MCCSS 5 regional offices** (SSAH/ACSD routing) and **OAP 9 service areas** (AccessOAP waitlists) could be recorded as program-level routing metadata — *not* eligibility axes. Today these are covered well enough by each program's `contact_url` plus `local_resources` intake points; the only genuinely generic case is the SSAH/ACSD regional office.

## Status after v0.10

**Layer One:** five source tables, two derived views, fully populated and verified against 2026 authoritative sources. 25 programs (each with `plain_language_summary` from v0.9, plus five typed URL columns added in v0.10: `overview_url`, `amount_url`, `eligibility_url`, `apply_url`, `contact_url`), 40 requirements, 41 evidence types, 239 join rows, 39 multi-program interaction rules. `last_verified_date` populated as 2026-05-27 across the Chrome-MCP / WebFetch verification pass.

**v0.10 change:** `programs.official_url` replaced with five typed URL columns mapping to user-intent (overview / amount / eligibility / apply / contact). This supports deep-linking the most relevant source page based on what the user asked, rather than always returning the canonical landing page. All five are required; when one page serves multiple intents, the same URL repeats across columns (no nulls).

## Status after v0.9

**Layer Two:** seven tables (persons, care_receivers, caregivers, relationships, professionals, evidence, enrollments) plus three cross-cutting elements drafted as v0.7 hypothesis. Awaits caregiver validation.

**Alpha-ready surface:** the `plain_language_summary` field gives the alpha a canonical caregiver-warm definition for every program. Combined with cluster-verified data, multi-program interaction rules, and existing structural fields, the alpha can answer "what is X" questions with high-confidence sourced definitions.

**Next steps:** alpha system-prompt + retrieval setup against the populated CSVs; caregiver-validation conversations against the Layer 2 schema and question map.

## Status after v0.8 (superseded by v0.9 above)

**Layer One:** five source tables (programs, requirements, evidence_types, program_requirement_evidence, **program_interactions**), two derived views. 25 programs (16 populated + 9 stubs from the Chunk 0 gap pass), 31 requirements, 35 evidence types, 185 join rows. `program_interactions` table is defined in this version (v0.8) but unpopulated; cluster chunks (Chunks 2–4) will populate it with multi-program rules. `last_verified_date` field is defined on programs but not yet populated.

**Layer Two:** seven tables (persons, care_receivers, caregivers, relationships, professionals, evidence, enrollments) plus three cross-cutting elements (persistent profile open-form context, conversation log, question map progress) drafted as a first hypothesis in v0.7. Every element carries a confidence tag — `decided` / `drafted` / `wants caregiver validation`. The `is_hypothetical` flag is reserved across Evidence and Enrollment rows for V2's state-change reasoning.

**Next steps (Layer One confirmatory pass, Chunks 2–6):** verify each cluster's existing program rows against authoritative sources, refresh values to current figures, populate `last_verified_date`, capture multi-program interaction rules in the new `program_interactions` table, and fully populate the 9 stubs from Chunk 0. Then take Layer Two and the question map to real caregivers for validation.
