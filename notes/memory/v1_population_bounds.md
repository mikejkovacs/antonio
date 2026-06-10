# V1 Population Bounds

**Type:** project

V1 serves a deliberately bounded population. Three explicit constraints:

1. **Care Receiver lives in Ontario.** All provincial programs in Layer 1 are Ontario-specific. Federal programs apply nationally but in V1 we only handle Ontario residents.
2. **Care Receiver age ≤ 65.** The 65+ terrain introduces OAS / GIS / CPP retirement transitions that interact with the disability cobble in different ways. V1 defers this terrain to a later version. Disabled persons of course live well beyond 65; this is a V1 scoping choice, not a statement about the population's reality.

3. **Condition scope = permanent PHYSICAL *or* DEVELOPMENTAL disability — both primary, independent qualifying conditions** (refined + reaffirmed with owner 2026-06-10). A person qualifies via EITHER:
   - a permanent **physical** disability (mobility, sensory/vision/hearing, neuromuscular — e.g. cerebral palsy, spinal-cord injury, MS, deafblindness), OR
   - a **developmental** disability (significant intellectual + adaptive limitations, onset before adulthood — autism with support needs, intellectual disability, Down syndrome, FASD; Ontario's DSO / SIPDDA category).
   The Layer 1 data bears this out — ADP, ODSP, accessible parking, specialized transit, ACSD serve physical-only cases directly (e.g. the CP/wheelchair scenarios), not merely as DD co-occurrences. (NOTE: this **supersedes** the earlier framing that treated severe lifelong DD as the *sole* core with physical/sensory as mere "facets" — both are now primary target populations.)

   **Mental health:** STANDALONE / primary mental illness (a psychiatric condition as the only or main need, with no qualifying physical/developmental disability) is **OUT of scope** today (agreed 2026-06-03; reaffirmed 2026-06-10) — a different population and service system, a **deliberate future-expansion candidate**, not an accidental gap. BUT mental-health needs that **co-occur with a qualifying disability (dual diagnosis)** are **IN** — we account for them as part of that person's picture; you can't serve a DD/physical-disability person well while ignoring co-occurring anxiety/depression, and programs span both.

   **TERMINOLOGY — use precisely (decided 2026-06-10):** never use the term **"mental disability"** — it's ambiguous (people use it for *both* developmental disability AND mental illness). Say **"developmental disability"** for the in-scope cognitive-developmental category, and **"mental health" / "mental illness"** for the out-of-scope psychiatric category. This precision matters because professionals will probe exactly this boundary.

   (Interpretation mechanism unchanged: the diagnosis name → category bridge in `diagnoses.csv` routes *which programs to consider*; the per-program `diagnosis_gate_notes` functional gate + a clarifying question determine *whether the person qualifies* — category alone never determines eligibility. Layer 1 is a program/eligibility KB, not a clinical ontology.)

Both constraints are reflected in:
- `eligible_diagnosis_categories` and `age_min`/`age_max` on programs.csv where applicable
- The decline-language map (out-of-province queries decline gracefully)
- The freshness ritual scope (we don't track non-Ontario provincial programs)

When V1.x or V2 extends scope to 65+ or other provinces, both constraints should be revisited program-by-program.
