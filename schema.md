# Caregiver Exploration — Data Schema (Layer One)

**Version:** 0.6 (adds `acquisition_model` column to Programs)
**Scope:** Federal Canadian + Ontario provincial programs relevant to a person in Ontario with a developmental disability and their caregivers. A person in Ontario cares about both layers; "Ontario only" means Ontario provincial *plus* federal, since federal applies wherever the person lives.
**Purpose:** Describe the programs and what each requires, in a Layer-one neutral way — true for any applicant, not specific to any family. Designed so Layer two (per-family projection) can be added later without restructuring.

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

Four source tables and the schema for each:

1. **`programs`** — one row per program
2. **`requirements`** — one row per distinct piece of information or action a program needs
3. **`evidence_types`** — one row per kind of artifact that can satisfy Requirements
4. **`program_requirement_evidence`** — the three-way join: per (program, requirement, evidence_type), captures whether the requirement is mandatory for the program, whether this evidence type is the primary path for that program-requirement, per-program recency rules, and conditional application

Plus two derived views:

5. **`program_requirements_matrix`** — Programs × Requirements (overlap heatmap)
6. **`requirement_evidence_matrix`** — Requirements × Evidence Types (artifact reuse heatmap)

Both derived views regenerate from the source tables.

---

## Conventions

- IDs are stable lowercase snake_case strings prefixed by entity type (e.g. `prog_dtc`, `req_sin_care_receiver`). Stable means: once assigned, never changed.
- Dates are ISO 8601 (`YYYY-MM-DD`). Where a date is approximate, use `YYYY-MM` or `YYYY`.
- Empty/unknown values are `null` (left blank in CSV), not the string `"unknown"` or `""`.
- Boolean fields use `true` / `false`.
- Free-text notes go in their dedicated `notes` columns, never in structured columns.
- Multi-value fields use a `|` (pipe) separator (e.g. `child|adult|both`), never commas, because commas live inside notes.
- A `confidence` column on populated rows uses: `high` (directly sourced from official documentation), `medium` (inferred from practitioner guides or news), `low` (inferred from general pattern, needs validation).

---

## Table 1 — `programs`

One row per program. Captures what the program is, who runs it, when it's active in a person's life, and what gateway it depends on.

| Column | Type | Required | Description |
|---|---|---|---|
| `program_id` | string | yes | Stable ID, prefix `prog_` (e.g. `prog_dtc`, `prog_passport`) |
| `name` | string | yes | Full program name |
| `short_name` | string | no | Common abbreviation (e.g. `DTC`, `ODSP`) |
| `jurisdiction` | enum | yes | `federal` / `provincial_on` (Ontario-specific in v1; province field allows extension) |
| `administering_body` | string | yes | Department or agency (e.g. `MCCSS`, `CRA`, `ESDC`, `Ministry of Education`) |
| `program_type` | enum | yes | `income_support` / `reimbursement_funding` / `tax_credit` / `savings_vehicle` / `service_eligibility_gateway` / `direct_service` / `education` |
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
| `official_url` | string | no | Canonical government URL for the program |
| `confidence` | enum | yes | `high` / `medium` / `low` |
| `notes` | string | no | Free text |

### Notes on key columns

**`acquisition_model`** captures the family-facing distinction between *what you get* and *what you may get*. `entitlement` programs deliver the benefit once eligibility is confirmed (DTC, ODSP, RDSP grants, CDB, CDB-child, CDCP, Passport baseline, IEP services, ACSD where qualifying triggers a rate). `discretionary_allocation` programs put qualifying applicants into a queue or pool where receipt depends on available funding, MCCSS prioritisation, or per-application assessment of need (Passport full, SSAH, OAP focused funding where applicable). `gateway` describes programs whose only "benefit" is conferring eligibility status that unlocks other programs (DSO). The distinction matters because a family deserves to know in advance whether their effort produces a near-certain outcome or a contingent one. It is *not* a substitute for `is_means_tested` or `gateway_program_id` — those answer different questions.

**`gateway_program_id`** is the link that creates the dependency cascade. Most federal programs point at `prog_dtc`; most provincial adult-side programs point at `prog_dso`. Child-side programs and the gateways themselves have `null` here. This is *not* a generic foreign key — it specifically captures "what must this person already be enrolled in for this program to be reachable."

**`age_min` and `age_max`** apply to the *Care Receiver's* age, not the Caregiver's. Whether the Caregiver's age matters is captured in the requirements themselves.

**`means_tested_on`** is a Layer-one neutral property — it doesn't say what the threshold is, only whose income is checked. The specific threshold lives in a Requirement (e.g. `req_acsd_family_income_below_threshold`) rather than as a Program attribute, because thresholds change.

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

## Table 5 (derived) — `program_requirements_matrix`

Not a source — regenerated from Programs, Requirements, and `program_requirement_evidence` whenever they change. Useful for human reading.

A wide-format table where rows are Requirements (one per `requirement_id`), columns are Programs (one per `program_id`), and cells contain one of:

- empty: this program does not reference this requirement
- `M`: mandatory
- `M*`: mandatory but conditional (see notes; some `applies_when_*` field is set)
- `O`: optional

Plus a final column `program_count` showing how many programs reference each requirement. Sorting descending on this column surfaces the highest-overlap requirements at the top — which is the same as the highest-leverage targets for the bespoke-at-scale product.

---

## Table 6 (derived) — `requirement_evidence_matrix`

Not a source — regenerated from Requirements, Evidence Types, and `program_requirement_evidence`. Useful for seeing artifact reuse opportunities.

A wide-format table where rows are Evidence Types (one per `evidence_type_id`), columns are Requirements (one per `requirement_id`), and cells contain one of:

- empty: this Evidence Type does not satisfy this Requirement
- `P`: primary — typical/expected satisfying artifact
- `A`: alternate — accepted but not the default path

Plus a final column `requirement_count` showing how many Requirements this Evidence Type can satisfy. The Evidence Types with the highest counts are the most leveraged artifacts to produce well — one well-written piece of paper satisfying ten things across the cobble.

---

## What's deferred (Layer two)

The following entities are explicitly *not* in this Layer-one schema. They'll be added when a real family is being modelled:

- **`persons`** — actual identities with names, SINs, addresses, etc.
- **`care_receivers`** — a Person playing the Care Receiver role, with attached diagnosis, functional profile, and history
- **`caregivers`** — a Person playing the Caregiver role
- **`relationships`** — links between Persons with roles and effective dates
- **`professionals`** — specific practitioners (Dr. Mehta, etc.) with contact info, credentials, and history of producing Evidence
- **`evidence`** — specific artifacts (this family's actual T2201 PDF, dated, expiring) — each Evidence is an *instance of* an Evidence Type defined in Layer one
- **`enrollments`** — the state of a Care Receiver's relationship with each Program (applied, approved, allocation, expiry, renewal)

When Layer two is built, the five Layer-one tables don't change. The new tables reference them.

---

## Naming and population conventions for the upcoming desk-research pass

- Requirements should be named at the most reusable level possible. "SIN" not "SIN for the DTC application form." If two programs need the same SIN but one wants it on a different form, that's the `form_or_artifact` column's job, not a separate Requirement.
- **Collapse to one Requirement when one artifact could plausibly satisfy multiple programs.** The whole point of the data model is to let the same Evidence satisfy multiple Requirements where possible. A single well-written doctor's letter that could in principle satisfy ODSP, SSAH, and ACSD is ONE Requirement, not three — even if each program wants the letter addressed differently. Format/addressing differences are captured in `program_requirements.notes`, not as separate Requirements. Only split into multiple Requirements when programs need *structurally different* artifacts (different forms, different content, different signing professional types) that no single document could plausibly satisfy.
- The practical test during population: "could a sophisticated family lawyer or paid advocate produce ONE document that satisfies this need across all the programs that reference it?" If yes, one Requirement. If no, multiple.
- If unsure whether two things are one Requirement or two, default to one. Splitting later is easy; merging later requires updating every reference.
- Confidence defaults to `medium` for desk-research populated rows unless directly sourced from an official program page, in which case `high`. Anything labelled `low` means I'm inferring from pattern and the row should be reviewed.
- Notes are encouraged for anything that doesn't fit structured columns. Especially: edge cases, gotchas, things that look simple but aren't (the "treatment is working" trap on T2201 Part B is exactly this kind of note).

---

## Status after v0.6

Schema is four source tables, two derived views. Evidence Types is first-class. Reuse principle is structural. The three-way join (`program_requirement_evidence`) replaces what were two separate joins, because per-program acceptance of evidence types is a real-world fact that needed structural support. The `category` enum includes `professional_certification`. The `programs` table now carries `acquisition_model`, distinguishing entitlement programs from discretionary-allocation programs from gateways — a family-facing distinction surfaced before the full population pass so it stays structural rather than note-buried.

DTC sample is populated, backfilled to `entitlement` under the new column, and validates. Proceeding to the full Layer-one population pass across the remaining ~13 programs, starting with the provincial adult-side cluster (DSO, Passport baseline, Passport full, ODSP).
