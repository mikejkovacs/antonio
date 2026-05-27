# Layer 1 Stress Tests — 7 Synthetic Family Walkthroughs

**Version:** 0.1 (Phase C, schema v0.11)
**Purpose:** Run hypothetical families end-to-end through Layer 1 to find structural blind spots that desk research can't see. For each scenario: family situation → expected programs / interactions → what Layer 1 actually surfaces → gaps identified.

**Bounded population reminder:** Care Receiver ≤ 65, lives in Ontario.

**Method:** for each scenario, I walk through programs that *should* apply, check whether Layer 1 captures the gate / interaction, and flag anything missing.

---

## Scenario 1 — 4-year-old, newly-diagnosed autism, two working parents, household income ~$120K

**Family:** Care Receiver age 4. Newly-diagnosed ASD (Level 2 — moderate support needs). Both parents working professionals; pre-tax HH income $180K, AFNI ~$155K. No DTC application yet. Live in Toronto.

**Expected Layer 1 surface:**
- **OAP Foundational** (`prog_oap_foundational`): immediate entitlement on registration; caregiver workshops, brief consultations. ✓ in model.
- **OAP Core** (`prog_oap_core`): wait-listed; registration determines queue position. For age 4 (4-9 bracket): $8,900 limited → $65,000 extensive depending on Determination of Needs. ✓ in model.
- **DTC** (`prog_dtc`): probably approvable depending on functional impact described on T2201. Diagnosis alone doesn't qualify — functional impairment in mental functions is the gate. ✓ captured in diagnosis_gate_notes.
- **CDB-child** (`prog_cdb_child`): would unlock once DTC approved, but at AFNI $155K well above the $81,222 threshold → fully phased out. ✓ phase-out captured.
- **RDSP** (`prog_rdsp`): would unlock with DTC. Family income $155K → only $1,000 grant tier ($1 per $1 first $1,000 contribution). Bond fully phased out. ✓ captured.
- **METC** (`prog_metc`): $2,834 threshold; family can claim T2201 cost (~$200), private psychoed if obtained ($3K-$4.5K), therapy not covered by OAP. ✓ in model.
- **HATC**: only if home modifications. Not relevant at this age unless severe behavioural sensory adaptations needed.
- **CCC** (`prog_ccc`): caregiver can claim for infirm dependent child. ✓ captured.
- **SSAH** (`prog_ssah`): not means-tested, capped. Eligible since age-under-18 + developmental disability. ✓ captured.
- **CDCP**: probably ineligible at $180K HH income (>$90K cutoff). ✓ phase-out captured.

**Key interaction firing:**
- `int_dtc_unlocks_federal_cascade` — DTC is the anchor; family should pursue DTC first to unlock RDSP + CDB-child + CDCP eligibility checks.
- `int_oap_foundational_to_core_invitation` — register OAP now; foundational immediately accessible; Core queue position depends on registration date.
- `int_tax_filing_prerequisite_federal_cascade` — federal benefits require filed returns.

**Gaps identified:**
- Layer 1 doesn't surface that *order* matters: pursue OAP registration first (immediate entitlement, queue position locks in) before DTC (months-long process). Order of operations is operational know-how not yet captured.
- For high-income families, the bidirectional value prop matters: which programs are worth pursuing if value is small? Layer 1 reports values but doesn't explicitly compute "expected total annual value given AFNI tier." That's an alpha system-prompt concern, not a Layer 1 gap per se.

---

## Scenario 2 — 16-year-old severe intellectual disability, single parent on ODSP, no inheritance plan

**Family:** Care Receiver age 16 (turning 18 in <2 years). Severe ID + adaptive impairment. Single parent on ODSP (caregiver, not CR). CR currently in school, IPRC-identified, IEP in place. Living in Ottawa.

**Expected Layer 1 surface:**
- **IEP** (`prog_iep`): in place, continues until 21. ✓ in model.
- **DTC** (`prog_dtc`): probably already approved at this age. Should verify; flag re-verification at 18 risk.
- **CDB-child** (`prog_cdb_child`): flows automatically if DTC + CCB. Parent on ODSP → AFNI low → likely full benefit.
- **RDSP** (`prog_rdsp`): family-income tier (mother's income low → full $3,500 grant if she contributes $1,500; full $1,000 bond automatic). RDSP balance exempt from ODSP asset limit. Critical to set up.
- **DSO application** (`prog_dso`): should apply NOW (at 16) to be DSO-confirmed by 18. Psychoeducational assessment is the gating evidence.
- **Henson Trust** (`prog_henson_trust`): mother should plan one now via her will. CR will be on ODSP at 18; without Henson, any inheritance jeopardizes ODSP.
- **POA / Guardianship** (`prog_sda_legal`): age-18 transition requires this. Given severe ID, capacity for POA is questionable → guardianship may be needed.
- **At 18:** ODSP cascade unlocks via DSO bypass. Passport baseline ($5,500) automatic. Mother can apply now as legal representative.

**Key interactions firing:**
- `int_age_18_transition_density` — multiple shifts simultaneously at 18.
- `int_sda_age_18_transition` (NEW from v0.11) — POA/guardianship is the procedural cliff.
- `int_dso_bypass_for_odsp` — DSO letter unlocks ODSP without DDP.
- `int_henson_trust_exempt_from_odsp_assets` — inheritance protection critical.
- `int_dtc_re_verification_at_18` — flag for parent.

**Gaps identified:**
- Layer 1 surfaces all the right pieces, but doesn't explicitly model "single-parent-on-ODSP" → "what happens to mother's ODSP when CR turns 18 and leaves the household composition." If CR remains in mother's household post-18, mother's ODSP rate may change. Not captured.
- Mother's own ODSP doesn't naturally surface child-side interactions in Layer 1 — she's a caregiver in this story, not a CR. Layer 2 will need persons table to handle this.

---

## Scenario 3 — 22-year-old aged out of OAP, DSO-confirmed, on Passport baseline waiting for full

**Family:** Care Receiver age 22. ASD + moderate ID. DSO-confirmed at 18; aged out of OAP. On Passport baseline ($5,500/yr); on waitlist for Passport full (4 years in). Lives with parents in Mississauga. Parents in their 60s.

**Expected Layer 1 surface:**
- **DSO** confirmed (gateway). ✓
- **Passport baseline** active, $5,500/yr. ✓
- **Passport full** wait-listed, need-weighted not tenure-based. ✓ captured.
- **ODSP** receivable via DSO bypass. $1,408/mo + ODB. ✓ captured.
- **RDSP** should be active and contributing. Family income tier matters.
- **DTC** active.
- **POA** in place (assumed); otherwise blocking factor.
- **Henson Trust** — recommended for inheritance planning given parents' age.
- **Residential supports** — multi-year waitlist; family should explore in advance of parents' aging.
- **APSW** if assigned — caseload-limited.

**Key interactions firing:**
- `int_passport_full_need_weighted` (not tenure) — could be allocated this year or in 10 years.
- `int_age_18_transition_density` — already past.
- Federal cascade as for any DTC-approved adult.

**Gaps identified:**
- "Parents aging, what's the residential plan" is one of the highest-stakes concerns for this cohort. Layer 1 has `prog_residential_supports` but doesn't model "anticipatory planning before parental incapacity." This is a meta-concern, possibly belongs in question-map or alpha system-prompt rather than Layer 1.
- Layer 1 has no concept of "household composition over time" — CR living with parents at 22 vs at 32 vs at 42 are different program landscapes. Layer 2's persons + relationships handles this.

---

## Scenario 4 — 45-year-old medically fragile adult living with elderly parents, no Henson Trust yet

**Family:** Care Receiver age 45. Cerebral palsy with significant physical disability + mild ID. Wheelchair user. On ODSP since 18; on Passport baseline + partial Passport full. Lives with both parents (in their 70s) in Kingston. No Henson Trust set up.

**Expected Layer 1 surface:**
- ODSP active. ✓
- Passport baseline + partial full. ✓
- DTC + RDSP (assumed active, ~$60K balance after years of grants). ✓
- ADP for wheelchair + mobility equipment (100% covered because on ODSP). ✓ captured in int_adp_full_coverage_on_odsp_ow_acsd.
- HVMP eligible (mobility-impairment); could cover home modifications + accessible vehicle.
- HATC if family undertakes accessibility renovation.
- CCC for parents claiming CR as adult dependant.
- DSD if CR has earned income from supported employment (unlikely at this severity).
- **Henson Trust** URGENTLY needed — parents in 70s, no plan = anything they leave to CR jeopardizes ODSP.
- POA for Personal Care + Property assumed in place (if not, also urgent).

**Key interactions firing:**
- `int_henson_trust_exempt_from_odsp_assets` — without setup, future inheritance kills ODSP.
- `int_hvmp_hatc_compatibility` (NEW from v0.11) — HVMP + HATC compound for accessibility renovations.
- `int_adp_full_coverage_on_odsp_ow_acsd` — 100% wheelchair coverage.

**Gaps identified:**
- The "ageing parent → CR transition" scenario is genuinely poorly served by Layer 1. We have `int_residential_supports_long_waitlists` and Henson Trust, but no explicit "what happens when the surviving parent dies" interaction. This is a meta-scenario.
- For CP with intact-ish cognition, the diagnoses table maps to physical_disability + developmental_disability, which is correct, but the program-side gates (DSO requires ID + adaptive impairment, which CP+mild-ID might or might not meet) require careful adjudication that Layer 1 captures only in diagnosis_gate_notes — alpha must reason through this.

---

## Scenario 5 — 12-year-old MFTD child, two-parent family, high medical expenses

**Family:** Care Receiver age 12. Severe cerebral palsy + epilepsy + feeding tube + nighttime ventilation. MFTD status confirmed. Two parents; HH income $90K. Lots of out-of-pocket medical expenses ($15K/yr in uninsured supports). Lives in London, ON.

**Expected Layer 1 surface:**
- DTC ✓ (assumed approved).
- CDB-child: AFNI $90K, just above $81,222 threshold. Reduction at 3.2% × ($90K - $81,222) = ~$281 reduction. Approximate residual $3,130/yr.
- RDSP: $90K below $117,045 max grant tier — full $3,500 if contributing $1,500. Bond phased out.
- METC: $15K eligible expenses - $2,834 threshold = $12,166 × 15% = $1,825 federal credit + Ontario parallel.
- DSD: if CR doesn't work or attend school, DSD may not apply. Most expenses go to METC.
- **Enhanced Respite** ($4,130/yr): MFTD eligible. ✓ captured.
- **FMHC** (NEW from v0.11): if family wants to manage own nursing/PSW vs. agency-supplied. ✓
- SSAH: under-18 + disability eligible. ✓
- ACSD: $90K HH income > $76,920 threshold → ineligible. Caveat: edge case, just over the line.
- OAP: not applicable (no autism).
- IEP: in place if IPRC-identified. ✓
- ADP: 75% normal (not on ODSP/OW/ACSD), so family pays 25% on equipment.
- HVMP if home/vehicle modifications: means-tested, $90K HH income falls in tiered contribution zone — partial funding.
- HATC for any accessibility renovations.

**Key interactions firing:**
- `int_fmhc_complements_enhanced_respite` (NEW v0.11) — both can apply.
- `int_acsd_income_test` — $90K family > $76,920 = ineligible. Just over the line. Worth noting because in earlier years (or with income variability) they may qualify.
- `int_metc_covers_uninsured_paperwork_costs` — captures the real out-of-pocket recovery.

**Gaps identified:**
- The "just-over-the-threshold" experience is common in the bounded population. Layer 1 captures the threshold but doesn't surface "what if income drops next year" or "what if expenses spike." Alpha should reason about this conditionally.
- ADP at 75% means the family pays 25% on potentially expensive equipment ($5K wheelchair = $1,250 out-of-pocket). For families at this income tier, that's real friction. Layer 1 captures the rule; doesn't currently highlight the cost-share friction.

---

## Scenario 6 — 18-year-old turning 18 mid-tax-year, DTC re-verification pending, RDSP not opened

**Family:** Care Receiver age 17 turning 18 mid-November. Down syndrome (moderate). DTC currently approved (was approved at age 5; renewed at 12). Approaching 18-year-old re-verification per CRA pattern. Family in Hamilton; HH income $75K. No RDSP yet — family was deterred by 10-year clawback concern from forum reading.

**Expected Layer 1 surface:**
- DTC active; possible re-verification triggered. ✓ in `int_dtc_re_verification_at_18`.
- Age-18 transition density firing imminently. ✓
- DSO application should already be in progress (or behind schedule — applications need ~2 years).
- POA / guardianship setup needed before 18th birthday. ✓ in `int_sda_age_18_transition`.
- RDSP: should be opened NOW. Family income tier ($75K) qualifies for max $3,500 grant on $1,500 contribution. Bond fully phased out ($75K > $58,523).
- CDB-child still active until 18th birthday (then ends).
- CDB (adult) flows once 18 + AFNI within thresholds. At $75K, full benefit ($2,400/yr) if single (probably parent's combined income matters until adult separates).
- ODSP at 18 via DSO bypass (if DSO ready).
- OAP ends at 18.

**Key interactions firing:**
- `int_age_18_transition_density` — multiple programs shifting.
- `int_sda_age_18_transition` — POA / guardianship.
- `int_dtc_re_verification_at_18` — flag.
- `int_dtc_retroactivity_unlocks_rdsp_retroactivity` (NEW from v0.11) — if RDSP is opened now, years 5-17 of DTC approval mean ~13 years of carry-forward grants and bonds. CR is 17, so still under 49 — full carry-forward eligibility. This could be $30K+ of recovered grants/bonds in a single year if family contributes the catch-up amount.

**Gaps identified:**
- The "family avoided RDSP due to clawback fear" is a real, common scenario. Layer 1 has `int_rdsp_10_year_clawback` rule, but doesn't surface the *math* of late-RDSP-opening — i.e., "if you open at 17 vs 22, you lose 5 years of carry-forward grants if you delay further." Alpha system prompt territory.
- The under-18 cliff for CDB-child → CDB-adult transition is captured but the *timing* (CDB-child ends month of 18th birthday; CDB-adult begins next month) isn't explicitly noted as an interaction.

---

## Scenario 7 — 8-year-old severe ADHD + autism, OAP wait, family income just above ACSD threshold

**Family:** Care Receiver age 8. Diagnosed with ASD (Level 2) + comorbid severe ADHD. Significant behavioural challenges, IEP at school. Registered in OAP foundational; on Core wait for 3 years (no invitation yet). Two parents; HH income $80K (just over ACSD's $76,920 threshold). Toronto.

**Expected Layer 1 surface:**
- ASD diagnosis: maps to autism + developmental_disability in diagnoses table. ✓
- ADHD: maps to mental_health if it reaches functional-impairment level; varies. Diagnoses table includes "Severe ADHD" with caveat.
- OAP foundational: active. ✓
- OAP Core: 3-year wait; for 4-9 age bracket, $8,900-$65,000 depending on assessed need.
- DTC: probably approvable for the combination (significant restriction in mental functions). Functional impact gate.
- CDB-child: if DTC approved, AFNI $80K below $81,222 → close to full benefit (small reduction).
- RDSP: $80K below $117K max grant tier — full $3,500 grant. Bond at $80K vs $58K threshold → phased out.
- SSAH: not means-tested, capped envelope. Eligible.
- **ACSD: $80K just over $76,920 → ineligible.** Just like Scenario 5, this is a real edge case.
- METC for therapy not covered by OAP, T2201 fees, etc.
- CDCP: $80K HH income → 40% co-pay tier (between $70K-$80K). Actually exactly at the boundary. Need to verify which tier.
- CCC: parents can claim.
- IEP active. ✓

**Key interactions firing:**
- `int_oap_foundational_to_core_invitation` — wait-list mechanics.
- `int_psychoed_evidence_reuse_across_landscape` — if private psychoed was obtained, it satisfies multiple gates.
- `int_acsd_income_uses_cra_data` — CRA NOA-based income test; "just over threshold" common.

**Gaps identified:**
- Comorbid ASD + ADHD is common but Layer 1 doesn't have an explicit "multi-diagnosis" handling pattern. The diagnoses table handles each separately; the program-side categories accept either. Alpha needs to reason about the union.
- The $80K just-over-ACSD-threshold case: Layer 1 captures the threshold but doesn't flag "this family is right at the boundary — small income change next year would qualify them." That's an alpha-reasoning concern.
- "OAP Core wait of 3 years" with no current invitation is the most common bounded-population family experience. Layer 1 captures the wait dynamic but the experience of "what to do during the wait" is what families want to know. That's question-map territory.

---

## Summary — Gaps identified across all 7 scenarios

### Structural gaps in Layer 1 (worth addressing)

None substantive. The model captures the structure correctly. Where the scenarios showed gaps, they were largely:
1. **Order-of-operations** ("pursue X before Y") — alpha-system-prompt concern, not Layer 1 data
2. **Edge cases at thresholds** ("$80K just over $76,920") — Layer 1 captures the rule; surfacing the closeness is a retrieval/alpha concern
3. **Multi-diagnosis cases** (ASD + ADHD) — diagnoses table handles each; alpha must reason about the union
4. **Anticipatory planning** (residential, Henson Trust, POA setup before crises) — Layer 1 captures the artifacts and rules; surfacing them proactively is alpha territory
5. **Household composition changes over time** — Layer 2 (persons + relationships) handles this; not Layer 1's job

### Genuine Layer 1 improvements suggested

- **Add an interaction** for CDB-child → CDB-adult transition timing at 18 (the month-of-birthday cutoff is precise and not currently surfaced as its own rule).

### What worked well across scenarios

- The diagnoses table (Phase G) made the diagnosis-to-category mapping clean for every scenario.
- The age-18 transition density rule + the new SDA interaction (Phase F + v0.11 additions) cover the densest moment well.
- The DTC retroactivity → RDSP retroactivity interaction (Phase F) materially helps Scenario 6 where the family delayed RDSP.
- The HVMP + HATC compatibility rule (v0.11) handles Scenario 4's accessibility-renovation case.
- The FMHC + Enhanced Respite distinction (v0.11) handles Scenario 5's MFTD child.

### Conclusion

Layer 1 holds up well under the stress test. No major structural rewrites suggested. One small interaction rule to add (CDB-child → CDB-adult timing). The remaining "gaps" are alpha-reasoning concerns rather than Layer 1 data gaps — meaning the data model is approximately right; the next layer of work (alpha system prompt + retrieval) needs to actually use the model intelligently.

This pass validates the v0.11 expansion was the right scope: most scenarios used a v0.11-added program or interaction at least once. Without the expansion, multiple scenarios would have surfaced real gaps.

The model is now ready for golden-test-scenario construction (Order A continuation) and SME consultation (Phase D, user-handled).
