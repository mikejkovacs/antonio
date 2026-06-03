# Local-tier pilot findings — Hamilton

**Date:** 2026-06-02
**Status:** Pilot complete. Hamilton is the first (and so far only) municipality in the local tier. This note captures what we learned populating it, what to re-verify, and what to change before scaling to the rest of Ontario.

---

## What shipped

Layer 1 went from two jurisdictional tiers (federal, provincial_on) to three (added `local_on`), schema v0.11 → **v0.12**:

- **programs.csv:** +1 column (`serves_municipalities`, the locale filter — empty = whole-jurisdiction, populated = municipality-scoped), +7 Hamilton municipal programs (38 → 45 rows).
- **local_resources.csv** (new): 30 rows. 26 high / 4 medium confidence. By type: 18 service_provider, 4 intake_routing, 4 advocacy_legal, 3 community_hub, 1 program_administrator. By jurisdiction: 27 local_on + 3 province-wide (ARCH, Autism Ontario, Community Living Ontario) carried as `provincial_on` so they always apply.
- **geography_crosswalk.csv** (new): 1 row (Hamilton) resolving the city to its non-coincident service regions + former-municipality aliases.
- **alpha_system_prompt.md:** Hard rule 6 (local specifics must be grounded in the local tier). Data-discipline addition only — voice v0.7 untouched.
- **build_alpha_context.py:** local tier wired into both modes; compact context ~85K → ~99K tokens.

## Validation (T7 + T14 re-run, claude-sonnet-4-6)

Both are Hamilton scenarios. Outcome: **local data flowed through and was grounded byte-for-byte.** DSOHNR (1-877-376-4674, dsohnr.ca), Hamilton Community Legal Clinic (905-527-4572, hamiltonjustice.ca/en/), and ARCH (1-866-482-2724) all matched Layer 1 exactly. The original VC-2 fabrication (a made-up "Community Legal Clinic of Hamilton") is **closed** — the model now names the correct grounded entity.

One residual: both answers cited the Law Society Referral Service number 1-800-268-8326. The org is a prompt-sanctioned handoff and the number is correct, but it isn't in Layer 1 — an ungrounded specific by the letter of Hard rule 6. Logged as a narrower VC-2 strike (see voice_calibration_log.md), fix is data-side (below), not voice.

---

## Depth pass (v0.13) — relational modeling proven locally

The v0.12 pilot grounded local *content*. The open question was whether local programs could carry the same *relational depth* (dependencies, order-of-operations, requirements, evidence, timing) as the federal/provincial tiers. v0.13 answers it: **yes, with the existing schema and no extensions.**

What was added (data only — voice untouched):
- **2 backfilled `provincial_on` upstream targets** the local tier depends on: `prog_accessible_parking_permit` (provincial APP, `is_gateway=true`) and `prog_ow` (Ontario Works, modeled minimally as an unlocking status). Backfill was scoped to exactly what Hamilton references — not a full provincial sweep.
- **3 requirements + 6 evidence types**, including two enrollment artifacts (`et_provincial_app_permit` ← APP, `et_ow_eligibility_letter` ← OW) that let downstream local programs consume upstream enrollment the same way `et_dso_eligibility_letter` works.
- **16 join rows** for the deep local programs; the genuinely thin ones (inclusive rec, Camp Kidaca support) were left structureless on purpose.
- **1 gateway edit + 2 interactions**: `int_provincial_app_gates_hamilton_parking` (cascade) and `int_odsp_ow_auto_eligible_fare_assist` (bypass).

Both upstream-dependency patterns from the upper tiers now appear locally: the **hard "must-have-first" gate** (`gateway_program_id` + enrollment artifact: provincial APP → Hamilton reserved parking) and the **soft auto-eligibility bypass** (`program_interactions` consuming an enrollment artifact: ODSP/OW → HSR Fare Assist).

Validation (T18 + T19, `claude-sonnet-4-6`, golden_test_results_v07_local_depth_t18_t19.json):
- **T18 (Ancaster, reserved parking):** the model led with the upstream step — get the provincial permit first (Form SR-LV-129, no fee, 5-yr renewal), *then* apply to the City; named the vehicle-registration and residency requirements and the annual renewal; and resolved "Ancaster" → Hamilton via the crosswalk. The cascade reasoned correctly end-to-end.
- **T19 (ODSP, transit):** the model said ODSP status bypasses the income test — "no digging up tax returns or bank statements" — and surfaced the 50% discount, DARTS coverage, weekly fare cap, and annual renewal. The bypass reasoned correctly. No fabricated specifics (VC-2 clean).

**Conclusion for scaling:** the binding constraint is *data labor* (per-municipality dependency verification against the six-test bar), not modeling capability. The schema already expresses everything local depth needs.

---

## Confirmatory completeness sweep (v0.13 follow-up) — 7 was under-counted

A gut-check that "7 Hamilton programs feels low" prompted a directed re-sweep of `hamilton.ca` via Chrome MCP (WAF blocks curl/WebFetch). The gut was right: **7 genuine Kind-1 municipal programs were missing.** Municipal programs 7 → 14; total 47 → 54.

Added (all `confidence=medium` — contacts verified, dollar thresholds read from site accordions and flagged):
- **Property Tax Deferral** for low-income seniors *and persons with disabilities* — the highest-value miss. Not seniors-only: ODSP/GIS/CPP-Disability is an explicit qualifier, so a working-age disabled homeowner qualifies (two streams: increase-only/no-interest, full/with-interest+fee). 905-546-2489.
- **Special Supports Program** — City-funded health equipment/devices/services for low-income or OW/ODSP residents. 905-546-2590.
- **Snow Clearing Subsidy** — explicitly serves disabled residents *under 65* (proof via CPP-D/DTC/ODSP). 905-546-2590.
- **Access to Housing** — central RGI/subsidized-housing registry with a special-needs/modified-unit stream. 905-546-2424 x3708, 350 King St E.
- **Taxi Scrip** — subsidized taxi coupons, gated on ATS/DARTS registration; promoted from a notes-only mention to its own row + `int_ats_gates_taxi_scrip` cascade. 905-529-1212 x3.
- **Home Management Program** — short-term in-home life-skills coaching; capacity-to-perform requirement limits fit for severe DD (kept for milder cases, limitation flagged). 905-546-2424 x4804.
- **Person with Disabilities Ontario Renovates** — forgivable accessibility-reno loan ≤ $25k; provincially funded / Hamilton-administered (borderline Kind 2, modeled `local_on` for navigation). 905-546-2424 x2758.

Depth added only where real: the Taxi Scrip→ATS gate, plus two OW/ODSP reuse rules (Special Supports bypass, Snow Clearing evidence_reuse) mirroring the existing Fare Assist bypass. The rest are documented but structurally thin.

**Verified absent:** no low-income water/sewer-rate subsidy in Hamilton (searched). Skipped: Housing Allowances (chronic-homelessness gate — out of scope), Dental & Denture / COHB (Kind-2 pointers, weak local contact), AODA page (Kind 3 info, no eligibility).

**Lesson for scaling (new #6 below):** entity *discovery* is not one-pass-complete even for a category-comprehensive first cut. A directed second sweep against the *full* municipal A–Z / services index (not just the obvious disability/recreation/transit pages) found nearly as many programs as the first pass — the misses were in property-tax, social-services, and housing silos a disability-framed search skips. Budget a confirmatory sweep per municipality.

---

## Depth backfill (v0.13 follow-up) — the 7 swept programs brought to full relational depth

The confirmatory sweep above found 7 programs but shipped them thin: program-row eligibility + 3 interactions, **zero** requirement/evidence joins. That's a half-finished pass by the working principle that every included program is modeled to full depth *to the extent it exists in reality* — the document/evidence layer is exactly what lets the model say "here's the form you need and your existing ODSP letter satisfies it." This backfill closes it. Data only; voice v0.7 untouched; no schema changes.

What was added:
- **+10 reusable requirements** (58 → 68): residency, home-ownership/occupancy, municipal disability-status proof, generic municipal application, health-related need, citizenship/immigration status, no-social-housing-arrears, accessibility-modification need, proof-of-ATS-registration, property-value limit.
- **+10 evidence types** (56 → 66), including `et_property_assessment_notice` (MPAC, dual-use ownership+value), `et_disability_benefit_award_letter` (ODSP/CPP-D/GIS, `multiple_acceptable`), the City's "Snow Angels Application" form, and one enrollment artifact: **`et_ats_photo_id`** (`is_enrollment_artifact=true`, produced by enrollment in `prog_hamilton_ats_darts`) — the hard-gate token for Taxi Scrip.
- **+38 join rows** (375 → 413), distributed by real depth: Property Tax Deferral 6, Special Supports 6, Snow Clearing 6, Access to Housing 7, Home Management 5, Ontario Renovates 7, **Taxi Scrip 1** (just the gate). The joins surface the reuse story — the ODSP/CPP-D disability letter satisfies the municipal disability test across programs, and OW/ODSP status bypasses the income test for Special Supports and Snow Clearing (tied to the 3 interactions from the sweep).
- **URLs:** captured distinct parent/child + apply-form pages where they exist — all 7 `apply_url`s now point at verified application PDFs/portals; Taxi Scrip `eligibility_url` → ATS eligibility/registration page; Access to Housing `eligibility_url` → priority-applications child page. All verified in-browser (Chrome MCP; hamilton.ca WAF-blocks curl/WebFetch).

The third upstream-dependency pattern now appears *within* the municipal tier: a **local→local hard gate** (ATS/DARTS registration → `et_ats_photo_id` → Taxi Scrip), complementing the local→provincial gate and the OW/ODSP bypass already modeled. Thin-where-real held: Taxi Scrip's single join was deliberate, not an omission.

---

## Lessons for scaling

### 1. Comprehensiveness paid off — but the long pole is contact verification, not entity discovery
Finding the orgs was the easy part (search indices, federation/registry pages, the City site). The slow, error-prone part was the **six-test bar's test 5 (verifiable contact)** for national/regional orgs that *have* a Hamilton presence but publish only a head-office number. That's where every `medium`-confidence row and every missing-phone row sits.

### 2. The non-coincident geography is real and must be modeled per municipality
Hamilton alone overlaps ~5 region systems (City-as-CMSM, DSOHNR, OH atHome HNHB, the RJCHC CTC catchment, four school boards). The crosswalk is what lets the model say "your DSO is DSOHNR" instead of guessing. **Every new municipality needs its own crosswalk row before any of its providers are trustworthy** — the region mapping is not derivable from the municipality name.

### 3. Former-municipality aliases are load-bearing
Amalgamated cities (Hamilton absorbed Dundas, Ancaster, Stoney Creek, Flamborough, Glanbrook) mean families self-describe by the old name. The alias list in the crosswalk is what makes "we're in Ancaster" resolve to Hamilton. Expect the same for Ottawa, Toronto, Greater Sudbury, Kawartha Lakes, Chatham-Kent, etc.

### 4. Province-wide orgs belong in the table, tagged provincial_on
Carrying ARCH / Autism Ontario / Community Living Ontario as `provincial_on` rows (always-applicable, no locale filter) worked cleanly and is reusable for every municipality — populate these **once**, not per city.

### 5. The grounding rule generalizes; the data doesn't
Hard rule 6 behaved exactly as designed in the covered municipality. The open risk is the **uncovered** path: for any non-Hamilton locale the model must name the *type* + provincial handoff and say it lacks specifics. T7/T14 didn't exercise that path (both Hamilton) — worth a dedicated test with a non-Hamilton Ontario city (e.g. Thunder Bay) before we claim the uncovered-locale behavior is safe.

---

## Re-verify / flag list (carry into next data pass)

**Add as grounded provincial_on rows** (fixes the residual VC-2 strike — converts recalled numbers into grounded citations):
- Law Society of Ontario Referral Service — 1-800-268-8326
- Pro Bono Ontario
- ConnexOntario / 211 Ontario (discovery handoffs the prompt already names)

**Contact verification owed** (medium-confidence or missing Hamilton-local phone — confirm a Hamilton service address/phone before publishing as a Hamilton contact, six-test #5):
- loc_bethesda (Niagara-HQ'd; medium)
- loc_modc_employment (March of Dimes; medium)
- loc_path_employment (medium)
- loc_djno (cross-disability, not DD-specific; medium)
- Missing-phone rows: loc_rygiel_supports, loc_lawson_ministries, loc_banyan, loc_karis, loc_woodview, loc_stjoes_dual_diagnosis, loc_lynwood_charlton, loc_special_olympics_hamilton, loc_autism_ontario

**WAF / URL caveats:**
- loc_hwdsb_specialed — board deep paths return WAF 403/404 to curl/WebFetch though live in-browser; stored the org root + flagged. Phone (905-525-2930) was conflated with HWCDSB earlier — re-verify the HWDSB special-ed line in a browser.
- loc_stjoes_dual_diagnosis — confirm the current program subpage URL (program pages move).
- loc_larche_hamilton / loc_community_living_hamilton — CRA charity numbers are polish-tier "nice to confirm," not blockers.

---

## Generalization checklist for the next municipality

1. Add its `geography_crosswalk` row first (region set + former-municipality aliases). Nothing else is trustworthy without it.
2. Reuse the province-wide `provincial_on` rows as-is (do not re-enter per city).
3. Populate `local_on` resources against the six-test bar; default to `medium` until test 5 (verifiable local contact) is met.
4. Add any genuinely municipal programs as `local_on` rows in programs.csv with `serves_municipalities` set.
5. **Model the relational depth** (v0.13 pattern): for each municipal program with a real dependency, wire `gateway_program_id` + an enrollment-artifact evidence type for hard "must-have-first" gates, or a `program_interactions` row for soft auto-eligibility/bypass; add `program_requirement_evidence` join rows. Backfill any missing *upstream* federal/provincial target only as far as the city actually references it. Leave thin programs structureless — depth matches reality.
6. Rebuild both alpha contexts; re-run the city's representative scenarios **plus** at least one dependency/order-of-operations scenario (cascade or bypass) **plus** one uncovered-locale scenario to confirm the grounding rule's negative path still holds.

## Related
- notes/local_data_schema_decision.md — the three-kinds model + six-test bar this pilot executed.
- notes/voice_calibration_log.md — VC-2 status update + the Law Society residual strike.
- notes/mvp_build_plan.md — where the local tier sits relative to retrieval/fine-tuning phases.
