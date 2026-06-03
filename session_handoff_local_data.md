> **⚠ SUPERSEDED 2026-06-03 — historical.** This handoff drove the original Hamilton local-data
> pilot, which is complete; the local tier has since been extended to Peel, Toronto, and Halton
> (M2 done). For the next session use **`session_handoff_mvp_build.md`**. Kept for history.

# Session Handoff Prompt — Local Data Layer (research + strategy first)

**Purpose:** Paste the block below verbatim as the opening message to start a fresh Claude session focused on extending Layer 1 to a **local / municipal** tier.

**Important framing:** The goal of this session **is to populate local pilot data** — but it gets there in order: deep research first, then a written strategy reviewed with the product owner, *then* execution. The earlier draft jumped straight to "add Hamilton" without the landscape/strategy work; this version front-loads that, but execution is still the destination, not a later session.

**Sequence:** Run AFTER the voice-tuning work, which is now **settled** (alpha prompt is at v0.7, locked 2026-06-02). Voice no longer needs to lock first — it already has.

---

I'm continuing work on "Antonio" — a caregiver-navigation product for families in Ontario caring for someone with severe lifelong disability. The project lives at:

`/Users/michaelkovacs/Library/Mobile Documents/com~apple~CloudDocs/Projects/Antonio`

## The mission for this session

We want to extend Layer 1 — our structured knowledge base — beyond its current two jurisdictional tiers (**federal** and **provincial / Ontario**) to add a **local tier**: city / town / regional / municipal-level programs and resources. **The goal of this session is to populate a pilot municipality's local data into Layer 1.**

But get there in the right order. Don't open a text editor and start adding rows on instinct. The path is: **(1) research the local landscape deeply, (2) write a cataloging strategy and propose it to me, (3) once I sign off, populate the pilot data.** The strategy step is a real checkpoint — pause and get my agreement before building — but it's a gate within this session, not a reason to defer execution. The strategy decides whether local fits our existing data model/schema as-is or needs a deliberate update so it works cleanly across federal, provincial, *and* local; once that's settled, build it.

## Why we're adding local (the value thesis — read this; it shapes priorities)

I was talking with a physician this past weekend. Her strong instinct was that **there are a lot of local programs that genuinely help families** — and that the hyperlocal ones are often *more* accessible to a family and carry a real community aspect (a place, people, a drop-in, a coordinator who knows them). The catch: local resources are **disparate and fragmented**, which makes them hard for any one family to find and navigate. That fragmentation is exactly why a navigator — a product, a machine — that takes the cataloging and routing burden on can be **disproportionately high value** here, possibly more so than for the federal/provincial layers that are comparatively centralized and well-documented.

So the goal isn't "list every municipal program." It's to figure out how to capture the local layer in a way that's *navigable* — surfacing the accessible, community-rooted, hard-to-find-on-your-own resources to the right family in the right place.

## Why this is genuinely hard (and why we research before we build)

Federal + Ontario was tractable because it's **one** federal program set and **one** provincial program set. Local breaks that cleanly:

- **Cardinality explodes.** Ontario has on the order of *hundreds* of municipalities (single-tier, lower-tier, and upper-tier/regional governments), plus service-system geographies that don't map 1:1 to city boundaries (DSO regions, school boards, Ontario Health atHome areas, Children's Treatment Centre catchments, etc.). **Part of the research is to establish the actual structure and count** — don't assume; find out how Ontario's municipal/service geography is actually organized.
- **The data is messier.** Smaller organizations have less stable websites, phone numbers churn, and service boundaries (which postal codes a given agency serves) are often poorly documented.
- **It collides with our context-window strategy.** Right now all of Layer 1 fits in a single model context (~88K tokens; see `retrieval_design.md`, which explicitly relies on in-context inclusion for V1). A local tier across many municipalities **cannot** all sit in context at once. This means the local-data strategy is *coupled* to the retrieval plan in `notes/mvp_build_plan.md`: the data model has to support **filtering to the user's locale** so we only ever load the relevant municipality's slice, not all of them. Treat "how does this scale through retrieval" as a first-class design constraint, not an afterthought.

## Where the project is right now (current, accurate state)

- **Alpha system prompt: `alpha_system_prompt.md` is at v0.7, settled as the alpha-stable baseline (2026-06-02).** A full 17/17 golden run on `claude-sonnet-4-6` confirmed it. Read it before writing any new `plain_language_summary` fields so they match the tuned voice. **Voice is settled — do not tune it this session.** If you notice a voice issue, log it as a strike in `notes/voice_calibration_log.md` (we use a three-strikes rule: don't patch the prompt until an issue recurs 3×). Don't open the voice work back up.
- **Layer 1 today:** 38 programs in `data/programs.csv` (18 federal + 20 Ontario provincial) and 52 multi-program rules in `data/program_interactions.csv`. The `jurisdiction` column currently takes two values: `federal` and `provincial_on`. There is **no** `region`/municipality column yet.
- **A known problem this tier should fix.** In golden testing the model fabricates local specifics when there's nothing in Layer 1 to anchor to — e.g., a specific BC phone number, and "Community Living Hamilton" / "Community Legal Clinic of Hamilton" with confident detail. This is logged as **VC-2** in `notes/voice_calibration_log.md`. A grounded local tier is part of how we kill that failure mode: give the model real local data to cite, and forbid invented specifics everywhere else.
- **The architecture context (read this):** `notes/mvp_build_plan.md` lays out the path to MVP. The load-bearing decision: **split data from behavior** — behavior/voice eventually goes into fine-tuned weights; *facts* (all of Layer 1, very much including local data) stay in **retrieval**, kept fresh and citable, never baked into weights. Local data is the clearest case for this: it's large, fragmented, and changes often. Your strategy should be consistent with that direction.

## What the strategy you produce must resolve

1. **Schema across three tiers.** Does local fit the existing schema as-is (e.g., new `jurisdiction` enum values + a new `region`/municipality column), or does the model need a deliberate update to serve federal/provincial/local cleanly? Make a recommendation with reasoning.
2. **Program vs. provider vs. routing destination.** Federal/provincial rows are mostly *programs*. Local is heavier on *providers* and *intake/routing destinations* (the agency that administers DSO intake locally, the school board that runs IPRC, the local respite provider). Decide whether these belong in `programs.csv`, a new providers/resources table, or a hybrid — and how they relate to the existing program rows and `program_interactions`.
3. **The locale dimension + retrieval filtering.** How does a row declare which municipality/region it serves, and how does the runtime select only the relevant locale's data so we never load all municipalities into context? This must dovetail with `retrieval_design.md` and `notes/mvp_build_plan.md`.
4. **Quality bar for local data.** Local data is messier than federal/provincial. Define the bar a local entry must clear before entering Layer 1 (authoritative URL, verifiable administering body, known service boundary, etc.). Too low and we ship bad info; too high and we never ship local at all. We already have `confidence` and `last_verified_date` fields — decide how they apply here.
5. **Freshness ritual extension.** The quarterly + event-triggered freshness commitment currently covers 38 programs (see `notes/layer_one_findings.md` and the `layer_one_freshness_commitment` memory). Local adds many more, less-stable URLs. Document how the ritual extends without becoming unmanageable — likely the answer involves the locale-filtered/retrieval structure, not auditing everything every quarter.
6. **Pilot selection + generalization.** Recommend one pilot municipality to prove the pattern (Hamilton is a strong candidate — it already appears in our test scenarios T7 and T14, and has established disability-services infrastructure). But choose it deliberately so the pattern *generalizes* to Ontario's municipal structure, and state what the next-city expansion would inherit from the pilot.

## Hard constraints

- Model for any runtime testing: `claude-opus-4-8` (project default, used the same model both internally and externally; set in `scripts/run_golden_tests.py`, `MODEL` constant on line 59). If the alias fails on an API call, use the dated version from the Anthropic console. Pricing: $5/$25 per M tok (standard) — see [[opus-48-default-model]]. Supersedes the prior Sonnet 4.6 default.
- **Still Ontario-only.** Local means Ontario municipalities/regions — this deepens within Ontario, it does not expand outside it (see memory `v1_ontario_only_scope`). Population bounds unchanged: Care Receiver lives in Ontario, age ≤ 65, severe lifelong disability (`v1_population_bounds`).
- **Do not touch the v0.7 voice work.** Settled. Log issues; don't tune.
- **Order matters: research → strategy → sign-off → populate.** Don't start changing the schema or adding rows before I've signed off on the strategy. Once I have, execution is the goal — proceed in the same session.
- Vocabulary: say "landscape," not "cobble" (memory `landscape_not_cobble`).
- When you do eventually verify URLs (later session): canada.ca is blocked for WebFetch (403) — use the Chrome MCP (`mcp__Claude_in_Chrome__*`); everything else can use WebFetch. See memory `chrome_mcp_for_canada_ca` and `chrome_mcp_usage_patterns`.

## Files to read first (in this order)

1. `schema.md` — the current Layer 1 schema (programs, requirements, evidence_types, joins, program_interactions). Understand it before proposing any extension.
2. `data/programs.csv` — the 38 program rows and their fields (note the `jurisdiction` column and the 5 typed URL columns: overview/amount/eligibility/apply/contact).
3. `retrieval_design.md` — **critical.** It states the V1 in-context assumption that local data will break; your strategy has to address the transition.
4. `notes/mvp_build_plan.md` — the split-data-from-behavior architecture; where retrieval fits.
5. `notes/layer_one_findings.md` — the freshness/URL-audit discipline local must inherit.
6. `alpha_system_prompt.md` (v0.7) + `notes/voice_tuning_findings.md` + `notes/voice_calibration_log.md` — the settled voice and the known-issues log (including VC-2, the local-hallucination mode this tier helps fix).

## Memory references

In `/Users/michaelkovacs/.claude/projects/-Users-michaelkovacs-Library-Mobile-Documents-com-apple-CloudDocs-Projects-Antonio/memory/`:
- `v1_ontario_only_scope.md`, `v1_population_bounds.md` — scope bounds.
- `layer_one_freshness_commitment.md` — the freshness cadence local must inherit.
- `prompt_iteration_ceiling.md` — includes the v0.7-settled note + the three-strikes voice-calibration mechanism.
- `caregiver_warm_nurse_tone.md`, `reliability_over_polish.md` — tone for any new `plain_language_summary` fields.
- `landscape_not_cobble.md` — vocabulary.
- `chrome_mcp_for_canada_ca.md`, `chrome_mcp_usage_patterns.md` — URL verification approach for the build phase.
- `v1_alpha_approach.md`, `opus_48_default_model.md` — alpha-first build philosophy + default model (Opus 4.8, same model both sides).

## Process for this session

**Phase 1 — Research the landscape (the bulk of this session).**
- Establish how Ontario's local/municipal and disability-service geography is actually structured (municipal tiers, regions, DSO regions, school boards, Ontario Health atHome areas, Children's Treatment Centres, Community Living agencies, etc.) and the rough cardinality.
- Characterize *what kinds* of local entities exist (local programs vs. providers vs. intake/routing destinations vs. advocacy/community hubs) and which are highest-value per the physician's thesis (accessible, community-rooted, hard to find alone).
- Surface the data-quality realities (website stability, boundary documentation) that the quality bar must account for.

**Phase 2 — Write the strategy and get sign-off (the gate).**
- Write `notes/local_data_schema_decision.md` (or similarly named) capturing: the schema recommendation across all three tiers; the program/provider/routing model; the locale dimension + retrieval-filtering approach (tied to `retrieval_design.md` and `mvp_build_plan.md`); the quality bar; the freshness-ritual extension; and the recommended pilot municipality with its generalization rationale.
- Present the strategy to me and **wait for my sign-off.** This is the one hard checkpoint. Once I agree, move straight into Phase 3 in the same session.

**Phase 3 — Populate the pilot (the session's goal).**
- Populate the pilot municipality's data per the approved strategy, verifying every URL live before commit, committing per logical cluster.
- Update `schema.md` for the new tier; update the alpha prompt so it surfaces local data *only* when grounded in Layer 1 (and never re-hallucinates beyond it — closing VC-2).
- Re-run a focused golden subset (especially T7 / T14, which carry Hamilton context) on `claude-sonnet-4-6`.
- Write `notes/local_data_pilot_findings.md`: what was added, decisions made, open questions, what the next city inherits.

## What "done" looks like for THIS session

**Pilot municipality local data populated into Layer 1** — preceded by the landscape research and an approved strategy doc. Concretely: an approved `notes/local_data_schema_decision.md`, the pilot's local rows/table populated with every URL verified live, `schema.md` updated for the new tier, the alpha prompt updated to surface local data only when grounded, a focused golden re-run (T7 / T14) passing, and `notes/local_data_pilot_findings.md` written. The only thing that should defer execution to a later session is if the research reveals the strategy genuinely needs more deliberation than one session allows — in which case, stop at the approved strategy and flag that.

Start by reading `schema.md`, `data/programs.csv`, `retrieval_design.md`, and `notes/mvp_build_plan.md` — then begin Phase 1 landscape research. Propose your strategy and get sign-off before populating data.
