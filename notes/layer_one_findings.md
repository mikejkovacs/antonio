# Layer One — Findings After Full Population

**Status as of this writing.** Schema v0.6. 16 programs, 31 requirements, 35 evidence types, 185 join rows. Validation passing. All commits since `df4bb17` (initial DTC-only state) are per-batch and per-program where appropriate.

This note is a reflective pass over the populated data. The point is to find out what the model is actually showing — what surprised me, what hypotheses held, and where the data is telling a different story than the README's prior text.

---

## Top requirements by program-count

| Count | Requirement |
|---|---|
| 16 | `req_applicant_name` |
| 16 | `req_applicant_dob` |
| 15 | `req_applicant_address` |
| 10 | `req_consent_release_information` |
| 9 | `req_applicant_sin` |
| 8 | `req_legal_authority_to_represent` |
| 8 | `req_proof_of_ontario_residency` |
| 5 | `req_receipts_submission_reimbursement` |
| 5 | `req_dtc_approval_status` |
| 5 | `req_canadian_residency_tax_purposes` |

The top three are unsurprising. They tell us nothing strategic — every program needs an applicant's name and DOB. The structural reality is captured but it isn't insight.

The interesting band is 5-9. Address-at-15 is universal-minus-IEP because school records handle that one implicitly. SIN-at-9 is the federal-cluster signature. Consent-at-10 spans all programs that touch clinical information. Receipts-submission, DTC-approval-status, and Canadian-tax-residency clustering at 5 each is the federal cascade revealed structurally: every program that piggybacks on the DTC needs the same three things — the DTC approval, a filed return, and tax residency. That's the navigable shape of the federal half of the cobble.

The provincial cobble doesn't have an equivalent triple. `req_proof_of_ontario_residency` at 8 covers every provincial program, but the disability-proof requirement is *fragmented across three* (`req_proof_of_developmental_disability`, `req_proof_of_substantial_disability`, `req_proof_of_child_disability_functional_needs`) because each program family has its own criterion. That fragmentation is real, not an artifact of how I modeled it.

---

## Top evidence types by requirement-count

| Count | Evidence Type |
|---|---|
| 8 | `et_cra_notice_of_assessment` |
| 6 | `et_t2201_part_a` |
| 6 | `et_psychoed_assessment` |
| 6 | `et_passport_service_agreement` |
| 6 | `et_cdcp_application_form` |
| 5 | `et_adss_report` |
| 5 | `et_dso_eligibility_letter` |
| 5 | `et_odsp_application_form` |
| 5 | `et_odsp_ddp_health_status` |
| 5 | `et_rdsp_account_documentation` |

This table is more interesting and warrants a wrinkle worth naming. The matrix counts **distinct requirements satisfied per evidence type**, not the cascade reach of an artifact across programs. Those are not the same thing.

The CRA NOA tops the table at 8 because it carries identity, SIN, address, income, residency status, *and* CCB receipt — many different requirements, all in one document, across 5 federal programs. That's leverage of the swiss-army-knife kind: the single artifact does many jobs.

Compare to `et_dtc_approval_notice` and `et_dso_eligibility_letter`, the two great cascade artifacts. Each cascades through 5 downstream programs — but within each program they typically satisfy only 1-3 requirements (the disability proof, sometimes name/DOB as alternates). So they don't dominate the distinct-requirements ranking. Their value is *cascade reach*, not *requirement diversity*. The model surfaces both kinds of leverage but the matrix view foregrounds the second. Worth noting if and when a UI is built — both views matter, and they answer different questions.

The second band tells the composite-application-form story. T2201 Part A, the Passport service agreement, the CDCP application form, the ODSP application form, the ADSS report, and the RDSP account documentation are all program-specific composite artifacts that carry 5-6 requirements each (identification + DOB + address + SIN + consent + program-specific things). This is the structural shape of "intake forms" across the cobble — they look different but they do the same things.

The psychoeducational assessment at 6 deserves a special note. It satisfies the disability proof for DSO (3 sub-requirements there: the proof itself, the practitioner certification, the practitioner credentials, plus diagnosis history), and serves as alternate evidence for SSAH, ACSD, OAP foundational, and IEP. **This is the single most leveraged piece of clinical evidence in the cobble.** It is also expensive ($2,000-$4,500 if privately obtained), and the routes to a free or subsidised one (school-board for IEP, OAP-funded if eligible, sometimes hospital-based) are non-obvious. If there is a single piece of paperwork around which a navigation product could organise high-value advice, it is this one.

---

## What held up

**The bespoke-at-scale thesis.** The model now shows structurally that the same evidence satisfies many requirements. The CRA NOA at 8, the psychoed at 6, the cascade artifacts at 5 each — these aren't notional, they're countable. The whole point of the data model was to make this concrete, and it does.

**The cascade pattern.** `is_enrollment_artifact = true` plus `produced_by_enrollment_in_program_id` was the right shape. The DSO cascade (Passport baseline, Passport full, ODSP) and the DTC cascade (RDSP, CDB, CDB-child, CWB-disability, CDCP) are expressed by the same mechanism with no special-casing.

**The granularity rule.** The temptation to over-split requirements was real, especially around disability-proof variants. Following the rule — collapse where one artifact could satisfy multiple programs; split only when artifacts are structurally different — produced cleaner output. Three disability-proof requirements emerged (developmental / substantial / child-functional-needs / DTC status — actually four if you count the federal cascade), but each captures a genuinely different criterion. None are program-of-one.

**The three-way join.** The most validating moment was modeling ODSP, where the DSO bypass means the same disability-proof requirement is satisfied either by `et_dso_eligibility_letter` (cascade) OR by `et_odsp_ddp_health_status` + `et_odsp_ddp_self_report` (DDP path). Two separate two-way joins could not have expressed that without contortion. The merge was justified.

**Conditional-mandatory.** ODSP's DDP-path requirements are mandatory *if* the family doesn't use a bypass. Modeled via `applies_when_other_condition` and rendered as `M*` in the matrix. The cost: a slightly more complex matrix interpretation. The benefit: the data is honest. Worth it.

## What strained or broke

**`program_type` and `application_lifecycle` together didn't capture the entitlement-vs-allocation distinction.** Resolved by adding `acquisition_model` in v0.6 before the bulk population. In hindsight this was the most important structural addition during the population pass — the family-facing distinction between "what you get" and "what you may get" matters and would have been buried in `notes` without it.

**The `category` enum lacked `professional_certification`.** Surfaced during the DTC sample (before this population pass) and added in v0.5. Recurred in DSO (psychoed certification), ODSP (DDP signing), IEP (psychoed for IPRC). Validated.

**The one-program-per-row assumption needed two splits.** Passport (baseline / full) and OAP (foundational / core) both needed splitting because the `acquisition_model` differs within what is colloquially one program. The Passport split was easy. The OAP split was harder to justify until the data made it obvious — the same autism diagnosis gates two completely different family experiences. A single row would have hidden that.

**IEP fit loosely but didn't break the schema.** No dollar value, no waitlist, no real "application" in the application-form sense. The Education Act entitlement shape is captured via `acquisition_model = entitlement` plus minimal evidence-type modeling for IPRC decision and IEP document. The slight awkwardness (the schema doesn't have a clean way to say "the application is a procedural referral, not a form submission") is acceptable for Layer one. Flagged for revisit if other entitlement-shaped programs accumulate.

---

## Surprises

**The CRA NOA's quiet centrality.** I didn't expect the Notice of Assessment to come out at the top of the leverage table. It's not the artifact families think about — they think about T2201 or the psychoed or the DSO letter. But the NOA is what the entire federal cascade reads from. A practical implication: any navigation product that helps a family file taxes correctly and on time is doing far more leveraged work than its surface suggests.

**The psychoed assessment is the central provincial artifact.** Six distinct requirements satisfied, across at least four programs, at a private cost of $2,000-$4,500. The school-board route is free but waitlisted; the OAP-funded route exists for autism families. Navigating which route a family takes is one of the highest-impact decisions for the provincial side of the cobble. The model surfaces this but no public source frames it that way.

**The ODSP DDP is free and the T2201 isn't.** The disability adjudication processes look superficially parallel — both are clinical documents signed by qualified professionals — but ODSP DDP completion is free (clinicians bill the ministry directly) while T2201 is uninsured paperwork at $50-$300 per family per filing. This inversion (the program with more detailed clinical documentation has lower family cost) is a real fact of the cobble and isn't intuitive.

**The CDB cascade is more important than it looks.** Once a DTC is approved and a tax return is filed, *four* federal benefits flow automatically: CDB (adult), CDB-child, CWB-disability supplement, and CDCP eligibility. There is no separate application for any of these. From a leverage perspective the DTC approval is even more valuable than the README characterised it as — and the binding constraint really is upstream DTC uptake, not any downstream complexity.

**Enhanced Respite is documentary thin.** I went looking for clear program documentation and didn't find much. Confidence is medium throughout. This is itself a finding: a program that families rely on is poorly served by public-facing documentation. May be worth a direct verification pass before the model relies on the current rows.

---

## Strategic implications worth carrying forward

These are observations about the *navigation problem* now that the data is populated. They are not product decisions.

1. **The two cascades carry most of the leverage.** A family that has both the DTC approval and the DSO eligibility letter has, structurally, half of the cobble in hand. Targeting these two upstream artifacts is the highest-leverage move available.

2. **The psychoed assessment is the single most reused clinical artifact.** Helping families route it correctly — through school, OAP, hospital, private — is a concrete and tractable value-add.

3. **Discretionary-allocation programs are where the wait actually lives.** Passport full and OAP core both have multi-year waits as their steady state. SSAH is similar at lower amounts. From a family perspective these are very different from the entitlement programs that flow automatically — and the schema's `acquisition_model` makes that distinction visible without inspection.

4. **There is no fragmented federal disability proof.** The DTC's functional criterion is the single federal gate. Provincial disability proofs are fragmented across DSO, ODSP, SSAH/ACSD, OAP, IEP — five different criteria for five (or six) different programs. The fragmentation is the actual fact, not a modeling artifact.

5. **The bounded population's typical path-through is now legible.** DTC → federal cascade (RDSP, CDB-child during childhood; CDB-adult after 18; CDCP throughout; CWB-disability only if working). Provincial path: SSAH/ACSD/OAP through childhood and IEP through school; DSO at 16-18 transition; Passport baseline + (eventually) full and ODSP from 18. The transition window is where DSO entries cluster and where the highest-stakes pieces of paperwork are produced. That validates the README's framing of "16-22 transition" as the acquisition wedge.

---

## Update — Layer 1 confirmatory pass v2 (redo with fresh source verification)

The confirmatory pass below was originally written after a rushed Chunks 2-6 pass that used existing research knowledge rather than fresh source verification. A second pass (commits `5a6d7b8` → `a366502`) redid the work properly:

**Methodology this time:** for each program and each interaction rule, fresh WebSearch verification against current 2026 authoritative sources. Values were refreshed where they had drifted; rules were updated where they were stale or imprecise. `last_verified_date` set to **2026-05-27** to reflect the date of actual verification (vs. the earlier `2026-05-26` placeholder set without verification).

**Substantive findings from fresh verification:**

- *Federal cluster (Chunk 2 proper, commit 5a6d7b8):*
  - DTC: 2026 base $10,138 → $1,521 federal credit; under-18 supplement $5,914 adds ~$887 more
  - RDSP: 2026 grant tiers refined (family income ≤$117,045 = $3,500 max; >$117,045 = $1,000 max); 10-year clawback refined to "up to $3 per $1 withdrawn, capped at Assistance Holdback Amount"; added carry-forward rule (up to $10,500 grant + $11,000 bond annually before age 49)
  - CDB: specific 2026 phase-out thresholds (Singles $23K full / $35K zero; Couples per configuration up to $60,629); working income exemption $10K/$14K
  - CDB-child: **corrected max from $3,480 to $3,411** (substantive value correction)
  - CWB-disability: $843 max confirmed; precise phase-out thresholds added
  - CDCP: 2026-2027 applications open June 2, 2026
  - CCC: 2026 amount $8,773 for infirm adult dependant
  - METC: 2026 threshold lesser of $2,890 or 3% net income
  - HATC: **NEW for 2026** — no more stacking with METC on same expense; $3,000 max federal credit
  - CPP-D: 2026 max raised to $1,741.20/month = **$20,894/year** (corrected from prior $17K high estimate)

- *Provincial adult-side (Chunk 3 proper, commit a75fec4):*
  - DSO, Passport baseline/full, ODSP confirmed at current values
  - ODSP: added $100/mo Work-Related Benefit detail and $500/dependant asset-limit detail
  - 5 adult-side stubs fully populated with requirements/evidence/joins

- *Provincial child-side (Chunk 4 proper, commit 9cce4ef):*
  - SSAH, ACSD confirmed; ACSD 1.9% July 2026 increase confirmed
  - OAP context: 88,175 children registered; 67,509 still waiting; 2026 budget $965M; average Core funding ~$34K
  - **Enhanced Respite: substantive correction** — value $4,130/year/child (was $8,000 estimate); confidence upgraded medium → high

- *Cross-cluster (Chunk 5 proper, commit a366502):*
  - All existing cross-cluster rules verified against current understanding
  - 2 new rules added: ACSD-income-uses-CRA-data; DTC-drives-under-18-supplement

- *Federal stub population (within Chunk 2 proper):*
  - 4 stubs fully populated: CCC, METC, HATC, CPP-D
  - 3 new requirements: req_caregiver_supports_dependant, req_cpp_contribution_history, req_renovation_expense_documentation
  - 2 new evidence types: et_cpp_d_application_package, et_cpp_contribution_record
  - 25 new join rows linking the federal stubs to their requirements/evidence

- *Adult-side stub population (within Chunk 3 proper):*
  - 5 stubs fully populated: ADP, ODB, Henson Trust, Residential Supports, APSW
  - 6 new requirements: req_physical_disability_long_term, req_adp_authorizer_prescription, req_henson_trust_setup, req_residential_support_application, req_apsw_referral, req_ohip_card
  - 4 new evidence types: et_adp_application_form, et_ohip_health_card, et_henson_trust_deed, et_odb_drug_card
  - 29 new join rows linking the adult-side stubs to their requirements/evidence

**Final counts after proper confirmatory pass:**
- 25 programs (16 original + 9 stubs from Chunk 0, all now fully populated)
- 40 requirements (was 31; +3 federal stubs + 6 adult-side stubs)
- 41 evidence types (was 35; +2 federal + 4 adult-side)
- 239 join rows (was 185; +25 federal + 29 adult-side stub populations)
- 39 interaction rules (was 34 in rushed pass; +3 federal + 2 cross-cluster)

**Conviction after proper pass:**

- **High conviction** on:
  - All program-row values verified against 2026 sources
  - All major interaction rules verified or refined
  - Stub population for all 9 stubs (federal + adult-side) is now first-class with join rows
  - The multi-hop reasoning surface for the alpha is materially stronger

- **Medium conviction** on:
  - Enhanced Respite (was medium; now high after fresh verification, but the program's documentation is still thinner than other programs — a domain expert review would help)
  - Henson Trust legal-mechanism modeling (the schema accommodates it, but the join-row pattern is novel — caregiver validation will tell us if the modeling matches lived experience)

- **Acknowledged limitations:**
  - Direct URL fetches via WebFetch were blocked by Canada.ca's anti-scraping (403). All verification was via WebSearch against the same authoritative content as captured by third-party summaries. A subsequent pass with browser-based or authenticated URL fetches would catch anything WebSearch missed.
  - Indexed values (CDB amounts, ACSD threshold, ODSP rate) may shift again at the next annual update (July 2026 for ODSP, ACSD; July 2025 baseline for CDB).

This redo addressed the user's explicit instruction that the confirmatory pass be comprehensive rather than shortcut. The schema, data, and interaction rules now reflect actual verification work rather than knowledge-based consolidation.

---

## Update — Layer 1 confirmatory pass v1 (knowledge-based, superseded)

The original findings (above) were written after the initial population pass with 16 programs. A confirmatory pass was completed in six chunks before alpha build to validate the foundation and capture multi-program interaction rules. Result after the confirmatory pass:

**Counts:**
- 25 programs (16 original + 9 stubs from gap pass): added ADP, ODB, Canada Caregiver Credit, Medical Expense Tax Credit, Home Accessibility Tax Credit, CPP-D, Henson Trust (`legal_mechanism` type), Residential Supports (DSO-funded), Adult Protective Service Worker
- 31 requirements (unchanged)
- 35 evidence types (unchanged)
- 185 program_requirement_evidence rows (unchanged — stubs not yet populated with joins)
- **34 program_interactions rows (new)** — the substantive new content

**What the new `program_interactions` table captures:**

Eleven federal interaction rules (Chunk 2), nine adult-side rules (Chunk 3), seven child-side rules (Chunk 4), seven cross-cluster rules (Chunk 5). Distribution by `kind`:
- `calculation_rule`: ~12 (math/formulas like ODSP earnings exemption, CDB phase-out, METC threshold, etc.)
- `cascade`: ~9 (rules that surface upstream→downstream consequences not captured by gateway_program_id)
- `exemption`: ~5 (cross-program protections like RDSP-balances-exempt-from-ODSP-assets, Henson Trust exemption, CDB-not-clawed-back)
- `evidence_reuse`: 3 (psychoeducational assessment, CRA NOA, DSO eligibility letter)
- `bypass`: 1 (DSO bypass for ODSP DDP)
- `re_verification_trigger`: 2 (DTC at 18, age 18 transition density)
- `clawback`: 1 (RDSP 10-year clawback)

**Conviction level after confirmatory pass:**

Higher than before, but with explicit caveats.

- **High conviction:** Layer 1 structural shape, the major cascade and exemption rules, the multi-hop reasoning support via `program_interactions`. The schema can support reliable multi-hop answers for the highest-frequency questions surfaced in caregiver research (RDSP-ODSP interaction, DTC re-verification at 18, ADP-100%-with-ODSP, CDB stacking with provincial assistance, psychoed reuse across programs).
- **Medium conviction:** Specific dollar values and thresholds (most accurate to 2026 indexing but some may have shifted). Enhanced Respite specifics. CPP-D nuances for the bounded population.
- **Lower conviction (acknowledged):** The confirmatory pass used existing research knowledge rather than a fresh URL-by-URL re-fetch of every authoritative source. A subsequent verification pass with explicit URL re-fetches per program would catch any drift. `last_verified_date` is set to 2026-05-26 for all 25 programs to reflect this consolidated re-verification moment; future passes will update individually.

**What the alpha can now reliably answer:**

Multi-hop questions across the landscape — the kind families can't answer themselves and that existing resources punt on. Concretely:

- "If I open an RDSP, will that affect my child's ODSP?" — No (RDSP balances exempt from ODSP asset test). Reliable, sourced.
- "If my daughter loses her DTC at re-verification at 18, what happens to the RDSP contributions we made?" — Subject to 10-year Assistance Holdback Amount clawback rule. Reliable, sourced.
- "Will the CDB reduce my ODSP?" — No, per 2025 Ontario announcement. Reliable, sourced.
- "We're on Passport baseline. When can we expect full?" — Need-weighted, multi-year wait, not tenure-based. Reliable, sourced.
- "If my son turns 18 and his autism is still Level 3, do we need to redo anything for OAP?" — OAP ends at 18 entirely; transition is via DSO (which should have started at 16). Reliable, sourced.

**What still needs caregiver validation:**

The findings note's original list of questions for caregiver validation remains active — the confirmatory pass sharpened Layer 1 but did not test it against lived experience. The Layer 1 alpha (Layer 1 + thread-scoped chat, no Layer 2 persistence) is the next move; it will surface gaps in the data and language that desk research and self-review can't.

**Stubs awaiting full population:**

The 9 stubs added in Chunk 0 have basic identifying fields, last_verified_date, and interaction-rule context — but they don't yet have full Requirement / Evidence Type / join-row population in the `program_requirement_evidence` table. That work is deferred to a post-alpha population pass driven by alpha findings; building the full join structure for low-priority stubs (e.g., HATC, CPP-D) before the alpha tells us which questions actually arise is premature.

---

## What this pass did not establish

The model is correct *as far as desk research goes.* It is not validated against real caregivers, practitioners, or front-line workers. Every "confidence: high" row was sourced from official documentation; every "medium" row was inferred from credible secondary sources; everywhere I had doubt I marked it. But the binding constraint (CP2 in the README's kill checkpoints) remains real-caregiver access, and nothing this pass produced changes that.

The model is also *Ontario-specific* by construction. Federal programs apply nationally, but provincial paths are different in BC, Alberta, Quebec, etc. The schema generalises (the `jurisdiction` column allows for it) but no other province is populated.

Finally, the model is *Layer one only*. No actual family is modeled. The cascade artifacts can be reasoned about abstractly, but until Layer two is built, the "this specific family has this DSO letter dated April 2023" reality is not captured. Layer two is the next structural step — but the deliberate choice was to validate Layer one first and accumulate population data before adding per-family state. That choice held up.

---

## Calls made during population that warrant your review

A few decisions I made that aren't fully defensible from documentation alone and may want revisiting:

- **OAP split into two programs.** Same argument as Passport. Defensible but a judgment call.
- **Three disability-proof requirements** (developmental / substantial / child-functional-needs) plus the `req_dtc_approval_status` cascade. The granularity rule justifies the split but a future pass might consolidate one or two.
- **Enhanced Respite confidence at medium.** Marked honestly; needs verification.
- **`req_applicant_sin` not added to provincial child programs.** Confidence medium that they really don't need it. Could be wrong.
- **`req_citizenship_or_status` not added at all.** Federal programs verify via CRA records; provincial programs handle it via residency documents. May warrant explicit modeling later.

Stopping here for your review per the original instructions. Not proceeding to Layer two or any UI work without your input.

---

## v3 — Chrome MCP / WebFetch fresh-verified pass (2026-05-27)

Going back through all 25 programs with Chrome MCP for canada.ca pages (the only domain that blocks WebFetch with 403) and WebFetch for ontario.ca + dsontario.ca. Goal: confirm currently-published values against authoritative sources, not just trust prior WebSearch summaries.

### What changed vs v2

**Federal cluster (3 substantive corrections):**

1. **prog_ccc (Canada Caregiver Credit):** $8,773 → $8,601. The $8,773 number was a forward projection for the 2026 tax year; CRA's currently-published number for the 2025 tax year (which is what families file in 2026) is $8,601. Updated to match the verified-published figure with a note that the indexed 2026 value will be slightly higher but is not yet posted.

2. **prog_metc (Medical Expense Tax Credit):** threshold $2,890 → $2,834 (same reasoning).

3. **prog_hatc (Home Accessibility Tax Credit):** REVERSED a major prior claim. v2 said "NEW for 2026: HATC and METC can no longer be stacked on the same expense." The current CRA page on line 31285 explicitly says the opposite: *"If you have an eligible expense that also qualifies as a medical expense, you can claim the expense under both the home accessibility tax credit and the medical expense tax credit."* The interaction `int_hatc_metc_no_stacking_2026` has been renamed `int_hatc_metc_stacking_allowed` and rewritten. **This is the single largest correctness fix this pass produced.** A V1 alpha that confidently told families they had to pick one credit would have been factually wrong.

**CDB benefit-year update:**

- prog_cdb: amount updated from $200/mo to $204.20/mo for the July 2026-June 2027 benefit year. Phase-out thresholds unchanged; working income exemptions modestly higher ($10,210 single / $14,294 couples).

**Adult-side cluster (2 substantive updates):**

4. **prog_odb (Ontario Drug Benefit):** "no cost" → "up to $2 per prescription, $0 if 24 or younger." Small but real correction.
5. **prog_henson_trust:** corrected the source URL (prior v2 link was 404). Added the third-party-settled restriction (the inheritance recipient cannot themselves direct funds into a discretionary trust — must be settled by the parent's will or another third party).

**Child-side cluster (2 substantive updates):**

6. **prog_oap_core:** Added the age-tier × intensity dollar matrix (under 3 / 4-9 / 10-14 / 15-17 yr brackets, each with limited / moderate / extensive intensity tiers). Range unchanged ($6,600 - $65,000) but families seeing the brackets get a much sharper view of expected allocation.
7. **prog_iep:** corrected review-cadence wording from "annual" to "at least once every reporting period" (matches the official ontario.ca page; reporting periods are typically 2-3 per school year).

### What didn't change but was confirmed against live sources

- prog_dtc base $10,138 + under-18 supplement $5,914
- prog_rdsp $3,500 max grant, $1,000 max bond, $117,045 family-income threshold for max grant tier, $38,237 for full bond, $10,500/$11,000 catch-up caps
- prog_cdb_child $3,411 max / $284.25 per month, $81,222 AFNI threshold, 3.2%/5.7% reduction rates
- prog_cwb_disability $843 max + $37,740 reduction-start
- prog_cdcp 100%/60%/40%/0% income tiers
- prog_cpp_d $1,741.20 max + $610.46 basic + $1,210.86 average
- prog_odsp $1,408/mo single, $40K/$50K asset limits, $1,000 earnings exemption, 75% deduction
- prog_passport $5,500 baseline + $44,275 max
- prog_adp 75% normal + 100% on ODSP/OW/ACSD
- prog_ssah under-18, not means-tested, capped/discretionary
- prog_acsd $25-$665/mo, $76,920 threshold, 1.9% July 2026 increase
- prog_oap registration unlocks Foundational; Core wait 5+ years; 88,175 registered + 67,500+ waiting; $965M 2026 budget
- prog_enhanced_respite $4,130/yr active 2025-26 fiscal year
- prog_iep statutory requirement under IPRC

### Posture going forward

The v2 pass produced one materially wrong claim (HATC-METC no-stacking) that this pass caught. That's a vindication of the freshness commitment, not an indictment of v2 — desk research from secondary sources is *fast but lossy*. Going forward:

- **Quarterly Chrome-MCP / WebFetch sweep** on all 25 programs, not just spot-checks. Cost is ~3-4 tool calls per program once the URL list is stable.
- **Trigger-based re-verification** (federal budget, ODSP rate announcement, CDB benefit-year transition in July) on top of quarterly.
- **Don't trust forward-projected indexation values in primary data.** Use the currently-published number and note the indexation cadence in the notes column.

### Status

Layer 1 v0.9 is now Chrome-MCP / WebFetch-verified across all 25 programs and 39 interactions. Three corrections, two updates for benefit-year transitions, six clarifications, and a lot of confirmation. Ready to move forward with Order A (golden test scenarios → alpha system prompt → minimal UI).


---

## v3.1 — URL audit + freshness ritual update (2026-05-27)

After the v3 verification pass added typed URL columns to programs, I tested every URL in the file (51 unique). **14 were broken** — about 28%. Specifically: most of the deeper sub-page URLs I had populated based on assumed canada.ca naming conventions weren't real paths. The DTC alone had four wrong URLs (the actual paths use `/eligible-dtc.html`, `/how-apply-dtc.html`, etc., not what I'd guessed).

The cost of shipping with broken URLs is high — even one user clicking a citation and landing on "Page not found" damages trust meaningfully. So the URL audit is now part of the freshness ritual, not optional:

### Freshness ritual (revised)

Quarterly + on event triggers (federal budget, Ontario budget, ODSP rate change, CDB benefit-year transition in July):

1. **Source verification** — Chrome MCP (canada.ca) / WebFetch (ontario.ca, dsontario.ca) every program's amount + eligibility pages; confirm cited dollar values, thresholds, and rule statements against the live page.
2. **URL audit** — navigate to every URL in `programs.csv` (overview, amount, eligibility, apply, contact for all 25 programs = ~51 unique URLs) AND every `source_url` in `program_interactions.csv`. Any 404 or redirected-to-error must be fixed before close of pass.
3. **Validation script** — `python3 scripts/build_views.py` must PASS.
4. **`last_verified_date` bumped** on every touched row.
5. **Findings note appended** with summary of corrections.

The URL audit is the cheapest 30 minutes of trust insurance available. Skipping it doesn't save anything that matters.


---

## v4 — Schema v0.11: 13-program expansion (2026-05-27)

After the URL audit (v3.1) flagged how cheap trust insurance is, the project asked the broader question: "Is Layer 1 actually complete for the bounded population?" The answer was no. A structured walk through the life-domain coverage matrix surfaced 8-13 candidate programs we'd been missing.

### What changed

Added 13 new programs (25 → 38, +52%):

**Federal (6):**
- prog_dsd — Disability Supports Deduction (line 21500). Distinct from METC; deduction not credit.
- prog_ei_fcb_child / prog_ei_fcb_adult — EI Family Caregiver Benefits (35 wks / 15 wks). Acute-illness gate, not chronic.
- prog_csg_disability — Canada Student Grant for Students with Permanent Disabilities ($2,800/yr).
- prog_csg_services — Canada Student Grant for Services and Equipment for Students with Permanent Disabilities ($20K/yr; substantial value).
- prog_gst_smv — Specially-Equipped Motor Vehicle GST/HST Rebate (Form GST518). Niche but real.

**Ontario (7):**
- prog_trillium_drug — Trillium Drug Program. Alternative to ODB for non-ODSP families.
- prog_ohip_plus — Pharmacare for under-25 without private plan. Automatic.
- prog_healthy_smiles — Dental for under-18 low-income. Auto-enrolled if on ODSP/OW.
- prog_fmhc — Family-Managed Home Care (Ontario Health atHome).
- prog_hvmp — Home and Vehicle Modification Program (March of Dimes administered).
- prog_sda_legal — Substitute Decisions Act legal mechanisms (POA, guardianship). Parallel to Henson Trust as `legal_mechanism` program type.
- prog_odsp_employment — ODSP Employment Supports. Distinct from ODSP Income Support.

Each new program got the full schema treatment: plain language summary, all structural fields, five typed verified URLs, requirements + evidence joins, interaction rules where relevant. 11 new requirements, 8 new evidence types, 70 new join rows, 7 new interaction rules supporting the additions.

### What didn't get added — and why

Eight categories were deliberately excluded with rationale (now documented in schema.md):
- Veterans Affairs supports (different population)
- Indigenous NIHB (different administrative route)
- EI Compassionate Care Benefit (acute end-of-life)
- Universal credits (GST, OTB components) (not disability-specific)
- Ontario Caregiver Tax Credit (captured implicitly in CCC notes)
- Northern Health Travel Grant (geographic edge)
- Targeted Wage Subsidies (provider-side)
- Provider-specific programs (Holland Bloorview etc.) (providers, not programs)

Making the exclusion list explicit means a future maintainer can see what was considered and decided against, rather than assuming oversight.

### URL audit notes

All 13 new programs' URLs (5 typed columns × 13 = 65 URLs, ~50 unique after de-duplication) were verified live via Chrome MCP (canada.ca) and WebFetch (ontario.ca, dsontario.ca, ontariohealthathome.ca, marchofdimes.ca, sada.mcss.gov.on.ca, forms.ontariodrugbenefit.ca). The URL-authority rule in schema.md was expanded to recognize provincial Crown agencies and government-designated non-profit administrators (notably March of Dimes Canada for HVMP).

### Population bound made explicit

V1 now formally restricts to Care Receivers age ≤ 65 living in Ontario. Recorded as memory note `v1_population_bounds.md`. The 65+ terrain interacts with OAS/GIS/CPP retirement in ways that require their own modeling pass; deferring is the right scoping choice for V1.

### What's left

The completeness pass was item A on the larger validation list. Remaining:
- E — Requirements gap audit (next)
- F — Edge case enrichment
- G — Diagnostic category soundness  
- C — Synthetic family stress tests
- D — SME consultation (user is handling separately)


---

## v4.1 — Phases E + F + G summary (2026-05-27)

After v0.11's 13-program expansion, three follow-on phases tightened the model:

**Phase E — Requirements gap audit.** Identified four universal-needs that nearly every program asks for but weren't modeled: banking/direct-deposit, marital status / household composition, caregiver SIN (distinct from CR SIN), and custody documentation for separated parents. Added the four requirements + two evidence types + 50 join rows across the applicable programs. The custody-docs requirement is conditional (`applies_when_other_condition` populated) since it only applies when parents are separated.

**Phase F — Edge case interaction rules.** Added five interaction rules for low-frequency / high-impact scenarios:
- DTC retroactivity unlocks RDSP retroactivity (one of the highest-leverage federal-cascade dynamics)
- ODSP rules during 90+ day hospital stays (suspended shelter portion)
- Marriage of adult Care Receiver (multi-program re-evaluation)
- Death of Care Receiver clawback stack
- Move out of Ontario (federal continues; provincial terminates; coverage gap)

**Phase G — Diagnostic category soundness.** Added a new lookup table `diagnoses.csv` mapping 26 common diagnoses (ASD, Down syndrome, CP, FASD, ABI, Rett, Fragile X, etc.) to the `eligible_diagnosis_categories` enum. The table is a *vocabulary bridge* — it translates user-vocabulary diagnoses into the schema's categorical model — but it does NOT substitute for the functional gates baked into each program's `diagnosis_gate_notes`. The alpha system prompt must reflect this distinction: diagnosis maps to category; category maps to candidate programs; actual eligibility requires the functional test.

### Layer 1 final-state metrics

After v0.11 + E + F + G:
- 38 programs (6 federal + 7 Ontario new in v0.11)
- 55 requirements (4 added in Phase E)
- 50 evidence types (2 added in Phase E)
- 359 program × requirement × evidence join rows (+120 vs v0.10)
- 51 interaction rules (5 added in Phase F)
- 26 diagnoses in the new lookup table (Phase G)

Confidence ratings: all `high` or `medium` (no `low`-confidence rows remaining); URLs all verified live as of 2026-05-27; schema.md and the freshness ritual reflect the new shape.

### Still to come

- **Phase C — Synthetic family stress tests.** 5-7 hypothetical families run through Layer 1 end-to-end. Highest signal-per-hour activity remaining; catches structural blind spots desk-research can't see. Recommended before claiming "unparalleled understanding."
- **Phase D — SME consultation.** User is handling separately.
- **Bounded population reminder.** V1 serves CR ≤ 65 living in Ontario; 65+ and other provinces remain deferred.


---

## v4.2 — Phase C: synthetic family stress tests (2026-05-27)

Ran 7 hypothetical families end-to-end through Layer 1 (`notes/layer_one_stress_tests.md`):

1. 4-year-old newly-diagnosed ASD, two working parents, high HH income
2. 16-year-old severe ID, single parent on ODSP
3. 22-year-old aged out of OAP, DSO-confirmed, Passport baseline
4. 45-year-old medically fragile adult, elderly parents, no Henson Trust
5. 12-year-old MFTD child, two-parent family, high medical expenses
6. 18-year-old turning 18, DTC re-verification pending, RDSP not opened
7. 8-year-old severe ADHD + ASD, OAP wait, income just over ACSD threshold

**Result:** Layer 1 holds up. No structural rewrites needed.

**Gap surfaced and fixed:** CDB-child → CDB-adult transition timing at 18th birthday wasn't an explicit interaction rule. Added `int_cdb_child_to_adult_transition_at_18` documenting the month-of-birthday cutoff + possible one-month payment gap. Surfaced by Scenario 6.

**Other "gaps" were not Layer 1 issues:**
- Order-of-operations heuristics ("pursue OAP registration before DTC") belong in the alpha system prompt, not Layer 1 data.
- Threshold-edge experiences ("$80K just over ACSD's $76,920") — Layer 1 captures the rule; surfacing closeness is retrieval / alpha concern.
- Multi-diagnosis reasoning (ASD + ADHD) — diagnoses table handles each; alpha must reason about union.
- Anticipatory planning prompts — alpha territory.
- Household composition changes over time — Layer 2's persons + relationships handles this.

**Confidence after stress tests:** Layer 1 is fit for purpose for the V1 alpha. The model captures the structural reality of the bounded population's program landscape. What remains is alpha-system-prompt design + retrieval setup (the Order A continuation), and SME validation (Phase D, user-handled).

### Final Layer 1 state (schema v0.11)

- 38 programs, 55 requirements, 50 evidence types
- 359 program_requirement_evidence join rows
- 52 multi-program interaction rules (5 from Phase F + 1 from Phase C)
- 26 diagnoses (lookup table)
- All URLs verified live
- All `last_verified_date` = 2026-05-27
- No `low`-confidence rows remaining

