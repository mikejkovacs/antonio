# V1 Population Bounds

**Type:** project

V1 serves a deliberately bounded population. Two explicit constraints:

1. **Care Receiver lives in Ontario.** All provincial programs in Layer 1 are Ontario-specific. Federal programs apply nationally but in V1 we only handle Ontario residents.
2. **Care Receiver age ≤ 65.** The 65+ terrain introduces OAS / GIS / CPP retirement transitions that interact with the disability cobble in different ways. V1 defers this terrain to a later version. Disabled persons of course live well beyond 65; this is a V1 scoping choice, not a statement about the population's reality.

Both constraints are reflected in:
- `eligible_diagnosis_categories` and `age_min`/`age_max` on programs.csv where applicable
- The decline-language map (out-of-province queries decline gracefully)
- The freshness ritual scope (we don't track non-Ontario provincial programs)

When V1.x or V2 extends scope to 65+ or other provinces, both constraints should be revisited program-by-program.
