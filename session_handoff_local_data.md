# Session Handoff Prompt — Local Data Layer

**Purpose:** Paste this verbatim as the opening message to start a fresh Claude session focused on adding local-tier data to Layer 1 (Hamilton as the pilot city).

**Sequence:** Run AFTER the voice-tuning session (see `session_handoff_voice_tuning.md`). Voice tuning needs to lock first so any new `plain_language_summary` fields written here match the tuned voice.

---

I'm continuing work on "Antonio" — a caregiver-navigation product for families
in Ontario caring for someone with severe lifelong disability. The project
lives at:

/Users/michaelkovacs/Library/Mobile Documents/com~apple~CloudDocs/Projects/Antonio

## Model

Use `claude-sonnet-4-6` for any alpha runtime testing in this session.
This is the project's default model and is already set in
`scripts/run_golden_tests.py` (MODEL constant on line 59). If the
exact alias fails on the API call, swap for the dated version
available in your Anthropic console (e.g.,
`claude-sonnet-4-6-20251015`). Pricing is the same as 4.5.

## Where we left off

Layer 1 currently has three jurisdictional layers represented:
- **Federal** (18 programs: DTC, RDSP, CDB, CDB-child, CDCP, CCC,
  METC, HATC, CPP-D, CWB-disability, DSD, EI FCB child/adult, CSG
  disability/services, GST SMV rebate)
- **Provincial — Ontario** (20 programs: DSO, Passport baseline/full,
  ODSP, ODB, ADP, Henson Trust, Residential Supports, APSW, SSAH,
  ACSD, OAP Foundational/Core, Enhanced Respite, IEP, Trillium Drug,
  OHIP+, Healthy Smiles, FMHC, HVMP, SDA legal, ODSP Employment)

What's MISSING from Layer 1: **local / municipal-level resources.**
Cities, regions, and service-coordination agencies in Ontario operate
distinct local programs, providers, and routing structures. The alpha
currently has no anchored data for any of this, which has produced
two specific problems in testing:

1. The model surfaces local information from training data (e.g.,
   "Community Living Hamilton at 905-523-0079") without anchoring —
   we can't verify it's current or accurate.
2. The model can't intelligently route a caregiver to the right local
   intake office, provider, or service coordinator for their city.

This session's job is to add a **local Layer 1 data tier**, starting
with the City of Hamilton as the pilot.

The previous session (voice tuning) finished a calibration pass against
`claude-sonnet-4-6` — the prompt is now at v0.5 (or higher). Read it
before adding new program rows so any new plain_language_summary
fields you write match the tuned voice.

## The bounded population reminder

Per project memory (v1_population_bounds.md), Antonio serves:
- Care Receivers living in Ontario
- Aged 65 or under
- Severe lifelong disability

The local-data tier needs to be additive to the existing federal and
Ontario provincial tiers, not a replacement.

## Key existing files to read

- `schema.md` — the current Layer 1 schema. Understand the programs,
  requirements, evidence_types, joins, and program_interactions tables
  before extending.
- `data/programs.csv` — 38 program rows with the 5 typed URLs
  (overview, amount, eligibility, apply, contact) and full structural
  fields.
- `data/program_interactions.csv` — 52 multi-program rules.
- `notes/layer_one_findings.md` — the freshness commitment + the URL
  audit ritual. Local data MUST follow the same discipline.
- `alpha_system_prompt.md` — for context on how the data will be used
  at runtime + the tuned voice for any new plain_language_summary
  fields you write.
- `notes/voice_tuning_findings.md` (from prior session) — what voice
  patterns were locked in during the voice tuning session.

## Memory references

In /Users/michaelkovacs/.claude/projects/-Users-michaelkovacs-Library-Mobile-Documents-com-apple-CloudDocs-Projects-Antonio/memory/:
- v1_ontario_only_scope.md
- v1_population_bounds.md
- chrome_mcp_for_canada_ca.md (URL verification approach)
- layer_one_freshness_commitment.md
- landscape_not_cobble.md (vocabulary preference)
- caregiver_warm_nurse_tone.md (so any new plain_language_summary
  fields you write match the tone)

## Hamilton as the pilot

Hamilton was chosen because:
- It's a major Ontario population center with established disability
  services infrastructure
- It has a Community Living agency (Community Living Hamilton)
- The DSO function is administered through a regional agency for
  Hamilton-Niagara
- A real beta-user scenario surfaced a Hamilton family in our testing

## What you'll need to design

The local-data extension probably needs the following decisions:

### 1. Schema extension

How should local data fit into the existing schema? Options:
- **New `jurisdiction` enum value:** `local_hamilton` (alongside
  `federal` and `provincial_on`). Programs.csv extends with local rows.
  Simplest; consistent with current pattern.
- **New `region` column on programs:** captures the municipality or
  region for local-tier programs.
- **Separate `local_resources.csv` table:** for local providers /
  intake offices / agencies that aren't programs themselves but are
  routing destinations.
- **Hybrid:** local programs go in programs.csv with `jurisdiction=
  local_hamilton`; local providers/agencies go in a new
  `local_providers.csv` table.

Honest read: **probably the hybrid.** Programs are distinct from
providers. A Hamilton-specific PROGRAM (if one exists) goes in
programs.csv. A Hamilton-specific PROVIDER (e.g., Community Living
Hamilton, which administers DSO intake locally) goes in a new
providers table.

### 2. What Hamilton-specific entities to capture

Examples to investigate (NOT exhaustive):
- **Community Living Hamilton** — DSO local agency for Hamilton-Niagara
- **Hamilton-Wentworth Catholic & Public school boards** — IEP/IPRC
  process administrators locally
- **Hamilton Family Health Team** — primary care entry points
- **Hamilton Public Library** — sometimes provides assistive tech
- **Hamilton ARC** — local advocacy / drop-in
- **Centre for Family Studies / Hamilton-Niagara DSO Office**
- **Local Passport agencies** — who actually administers Passport
  funding in Hamilton
- **Local respite providers** that families typically use

These need to be researched against current authoritative sources.

### 3. URL discipline (same rules as v0.11)

All URLs in the local tier must be authoritative — either:
- Government domains (ontario.ca, canada.ca, hamilton.ca,
  hamilton-wentworth-dsb.ca etc.)
- Crown agency domains (ontariohealthathome.ca)
- Government-designated administrator domains (e.g.,
  marchofdimes.ca for HVMP, communitylivinghamilton.com if it
  formally administers DSO intake)
- NOT third-party explainers, news, or aggregator sites

Every URL must be verified live before committing (Chrome MCP for
canada.ca, WebFetch for everything else).

### 4. Freshness ritual extension

The current quarterly + event-triggered freshness ritual covers all
38 federal + Ontario provincial programs. Local data adds more URLs
and more program rows; the ritual needs to extend cleanly. Document
how.

### 5. Data quality realism

Local data is messier than federal/provincial:
- Smaller organizations have less stable websites
- Phone numbers change more often
- Service boundaries (which postal codes a given Community Living
  serves) may not be cleanly documented

Decide what quality bar local data must clear before being added to
Layer 1. Setting that bar matters: too low and we ship bad info; too
high and we never have local data at all.

## Process for the session

1. Read schema.md, programs.csv structure, and the layer_one_findings.md
   freshness discipline.
2. Read the v0.5+ alpha_system_prompt.md and notes/voice_tuning_findings.md
   so any new plain_language_summary fields match the tuned voice.
3. Decide on the schema extension approach (recommend writing this
   decision down in notes/local_data_schema_decision.md).
4. Research Hamilton-specific resources via WebSearch + WebFetch + Chrome MCP.
   For each:
   - Identify the authoritative URL
   - Verify it loads
   - Note the program or service it represents
   - Decide whether it's a program (programs.csv) or a provider
     (new providers table)
5. Populate the new data per the schema decision. Commit per logical
   cluster (e.g., "Hamilton DSO + Passport infrastructure," "Hamilton
   school board IEP routing," etc.).
6. Update schema.md to reflect the new local tier.
7. Update the alpha system prompt to acknowledge local data is now
   available (so the model surfaces it ONLY when grounded in Layer 1).
8. Re-run a focused subset of golden tests (especially Test 7 which
   has Hamilton-specific family context) against `claude-sonnet-4-6`
   to confirm the model uses local data correctly without
   re-hallucinating beyond it.

## Hard constraints

- Model is `claude-sonnet-4-6` for any runtime testing.
- Don't expand to other cities yet (Toronto, Ottawa, etc.) — Hamilton
  is the pilot. Other cities come after the pattern is proven.
- Don't touch the alpha voice work — that's settled by the prior
  session. If you find voice issues, note them but don't tune.
- All new URLs verified live before commit.
- All factual claims anchored to verifiable sources.
- The freshness ritual extends to cover the new local data.

## What "done" looks like

- Local data tier added to Layer 1 schema (extension documented in
  schema.md)
- Hamilton pilot data populated (probably 5-15 local programs/providers)
- All URLs verified live
- Updated alpha system prompt acknowledges local-tier data
- A focused re-run of relevant tests (especially Test 7) shows the
  model correctly references local data
- A `notes/local_data_pilot_findings.md` documenting:
  - What was added
  - Decisions made
  - Open questions
  - What the next city expansion should follow

Start by reading schema.md and programs.csv to understand the current
structure, then propose your schema-extension approach before making
changes.
