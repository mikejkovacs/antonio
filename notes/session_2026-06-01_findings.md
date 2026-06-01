# Session Findings — 2026-06-01

**Scope:** Long session covering Layer 1 expansion (schema v0.11), Phases E/F/G/C, golden test build-out, alpha system prompt iteration v0.1 → v0.4, Sonnet 4.6 switch, and prep for two follow-on sessions (voice tuning + local data layer).

## What was built

### Layer 1 expansion (schema v0.11)
- Schema v0.11: 38 programs (added 13), 26 diagnoses (new table), 52 interaction rules, 55 requirements, 50 evidence types, 359 join rows
- New programs added (federal): DSD, EI FCB child/adult, CSG disability/services, GST SMV rebate
- New programs added (Ontario): Trillium Drug, OHIP+, Healthy Smiles, FMHC, HVMP, SDA legal, ODSP Employment
- Phase E: 4 universal-requirements gap audit (banking, marital status, caregiver SIN, custody docs) + 50 join rows
- Phase F: 5 edge-case interaction rules (DTC retroactivity, hospital long-stay, marriage of adult CR, death clawback stack, move-out-of-Ontario)
- Phase G: diagnoses.csv lookup table with 26 common diagnoses + clarifying schema doc on its limits
- Phase C: 7 synthetic family stress tests run against Layer 1; one small interaction rule added (CDB-child → CDB-adult timing)

### Alpha system + test infrastructure
- `decline_language_map.md` v0.1 — six caregiver-warm decline templates
- `golden_test_scenarios.md` — 17 tests with must-have / must-not / why-hard structure
- `alpha_system_prompt.md` iterated v0.1 → v0.4 (4 prompt versions)
- `retrieval_design.md` — in-context inclusion of full Layer 1 (~80K tokens compact)
- `scripts/build_alpha_context.py` — assembles compact + full context blocks
- `scripts/run_golden_tests.py` — automated 17-test runner against Anthropic API
- Four full 17-test runs executed (v0.1, v0.2, v0.3, v0.4 against Sonnet 4.5)

### Major decisions captured
- Bounded population: Ontario residents, age ≤ 65 (see v1_population_bounds.md memory)
- URL strategy: 5 typed URLs per program (overview, amount, eligibility, apply, contact); inline markdown citation; max 2 per response (see retrieval_design.md and v0.4 prompt)
- Comprehensiveness calibrated by query type (decline: 200-400 words; landscape: 1500-3500 words)
- Model: Sonnet 4.6 as default (see sonnet_46_default_model.md memory)
- Voice tuning ceiling: prompt-only iteration hits diminishing returns; structural moves needed (see prompt_iteration_ceiling.md memory)

## Beta-user validation event

A real caregiver was given an out-of-system response (Test 16: rare genetic disorder, 13-month-old, "what's the landscape" query) plus surgical edits applied for known errors. Their feedback: "very helpful." Specifically:
- They came IN to the conversation unsure what to do (which is why they engaged)
- After receiving the response, they came OUT clearer on where to start

This is the first concrete external validation that the Layer 1 + alpha approach lands for a real user. The response that worked was ~3,700 tokens, comprehensive, with a clear lead first-action — validating both the comprehensive landscape response pattern AND the "lead with first concrete action" structural rule.

## Persistent issues NOT yet solved (carry into voice-tuning session)

These survived v0.4 prompt iteration despite explicit prompt language:
1. Acronym discipline leaky on most-common programs (DTC, ODSP, DSO, CDB, CRA, CCB)
2. Capacity-question-first structural pattern not adopted
3. Local-provider hallucination (model invents phone numbers / org names not in Layer 1)
4. Specific-dollar arithmetic still being computed (with better hedging but still computed)

The voice-tuning session is positioned to address these structurally rather than with more prompt rules.

## What's queued next

Two follow-on sessions, scheduled in order:

1. **Voice tuning** (run first) — see `session_handoff_voice_tuning.md`. Try few-shot examples + style-guide prose. Calibrate against Sonnet 4.6 baseline.

2. **Local data layer** (run second) — see `session_handoff_local_data.md`. Add Hamilton-pilot local resources to Layer 1 to solve the local-hallucination problem at the data layer (not just prompt-suppression). New `plain_language_summary` fields written here should match the voice tuned in the prior session.

The ordering matters: voice first so any new local data is written in the locked voice, then local data so the model has anchored references instead of hallucinating.

## What's deliberately deferred

- Layer 2 (per-family state) — drafted as schema v0.7 but not built; awaits caregiver-validation pass
- Other Ontario cities beyond Hamilton — Hamilton is the pilot; expansion comes after the pattern proves
- 65+ population terrain — defers to a later version (OAS/GIS/CPP interactions are different)
- Other provinces — V1 is Ontario-only by design
- Prompt-caching configuration for runtime — V1 alpha cost analysis used uncached pricing; production will need caching configured
- Minimal UI for actually running alpha conversations end-to-end with real users

## Cost summary for this session

- Four 17-test runs: ~$20 total in Anthropic API costs (approximate)
- Substantial Chrome MCP + WebFetch usage for URL verification: $0 (no per-call API cost)
- Total session API spend: small relative to value produced
