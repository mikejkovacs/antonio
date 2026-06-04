# V1 Population Bounds

**Type:** project

V1 serves a deliberately bounded population. Two explicit constraints:

1. **Care Receiver lives in Ontario.** All provincial programs in Layer 1 are Ontario-specific. Federal programs apply nationally but in V1 we only handle Ontario residents.
2. **Care Receiver age ≤ 65.** The 65+ terrain introduces OAS / GIS / CPP retirement transitions that interact with the disability cobble in different ways. V1 defers this terrain to a later version. Disabled persons of course live well beyond 65; this is a V1 scoping choice, not a statement about the population's reality.

3. **Condition scope = severe lifelong *developmental* disability (+ what co-occurs with it).** The core target is severe lifelong DD (autism with support needs, intellectual disability, etc.). The `physical_disability` / `sensory` / `mental_health` categories exist in the model mainly because (a) programs serve multiple categories and (b) those conditions *co-occur* with DD — they are facets of the DD population, not separate target populations. **Mental health is in scope as DUAL DIAGNOSIS (co-occurring with DD); STANDALONE mental illness (primary condition, no DD) is OUT of scope today** (agreed 2026-06-03) — a different population and service system. It is a **deliberate future-expansion candidate**, not an accidental gap. (Interpretation mechanism: the diagnosis name → category bridge in `diagnoses.csv` routes *which programs to consider*; the per-program `diagnosis_gate_notes` functional gate + a clarifying question determine *whether the person qualifies* — category alone never determines eligibility. Layer 1 is a program/eligibility KB, not a clinical ontology.)

Both constraints are reflected in:
- `eligible_diagnosis_categories` and `age_min`/`age_max` on programs.csv where applicable
- The decline-language map (out-of-province queries decline gracefully)
- The freshness ritual scope (we don't track non-Ontario provincial programs)

When V1.x or V2 extends scope to 65+ or other provinces, both constraints should be revisited program-by-program.
