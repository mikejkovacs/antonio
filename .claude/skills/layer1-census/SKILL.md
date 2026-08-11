---
name: layer1-census
description: >-
  Assess whether this project's Layer 1 is missing WHOLE PROGRAMS (breadth/coverage), as opposed to the depth
  of a program we already carry. USE THIS SKILL whenever the question is about completeness of the program SET:
  "are we missing any benefits/programs", "do we have everything for kids / for the 18 transition / for
  housing", "what's not in Layer 1 yet", "audit our coverage", "is our landscape complete", or before claiming
  the landscape is comprehensive. It builds/refreshes a coverage grid and triangulates against independent
  authoritative program maps to surface gaps. (For the depth of ONE known program use layer1-program-deepdive;
  for a new geography use layer1-onboard-area; the orchestrator layer1-review routes between them.)
---

# Layer 1 — Landscape Census (breadth)

The per-program deep-dive can't catch a program we never knew existed. This skill is the **breadth guarantee**:
it turns "are we missing programs?" from an unknown-unknown into a worked-down list. The mechanism is a
**coverage grid + multi-source triangulation + a breadth-critic** — no single source is complete, so we diff
several independent authoritative maps against our set and investigate every discrepancy.

This is one of the two exit criteria for **"world's-best Layer 1" conviction** before Layer 2 (the other is the
deep-dive run clean over the Tier 1–2 programs). See [[layer1-comprehensiveness-model]].

## The method

### 1. Build / refresh the coverage grid
A grid that makes empty cells visible. Axes:
- **Category:** income support · tax credit/deduction · drug · dental · vision · medical equipment & devices ·
  respite · housing/RGI · transit · recreation · education/school · employment · legal-financial (trusts/POA) ·
  developmental-services gateway · home & vehicle modification · home care.
- **Jurisdiction:** federal · provincial (Ontario) · each onboarded local region. *(All three tiers are in
  scope — a person in Ontario needs federal + provincial + local; "provincial" denotes where they live, not a
  scope limit. A complete landscape covers all three. The grid generalizes to other provinces by adding rows —
  roadmap F11.)*
- **Life-stage:** child (<18) · the 16–18 transition · adult (18–64). *(65+ is out of V1 scope — [[v1-population-bounds]].)*
Place every program we carry in its cell(s). **Empty cells are candidate gaps** — a category×jurisdiction×stage
combination an expert would expect to be served but we don't cover.

### 2. Multi-source triangulation
Enumerate the program set from several **independent** authoritative maps and **diff each against ours**. Anything
a source lists that we don't carry → investigate (verify it's real, disability-relevant per
[[disability-relevance-inclusion-rule]], and in scope per [[v1-ontario-only-scope]] / [[v1-population-bounds]]):
- **Federal:** the canada.ca **Benefits Finder** + the disability-benefits pages (Chrome-MCP — canada.ca 403s WebFetch).
- **Ontario:** ontario.ca benefit/SAID pages, MCCSS program lists, AccessOAP.
- **Independent maps:** the **Disability Benefits Compass** (Prosper Canada), **Planning Network**, **211 Ontario**
  taxonomy — already-mined teardowns live in `notes/` (planning_network_teardown.md, the Compass teardown).
- **Our own users:** beta-conversation logs (`notes/usage_review_*`) — real programs users name that we lack.
Honour the **inclusion rule**: only disability-specific or clearly disability-relevant programs ship; generic
low-income programs with no disability hook stay as routing knowledge, not rows.

### 3. Breadth-critic pass
*"You are the most experienced Ontario disability caseworker. For each empty/thin grid cell — what program or
support would you expect to exist here that this dataset doesn't carry? What would a family in this
category/stage ask for that we couldn't answer?"* Each answer → a candidate to verify. Loop until it stops
finding new candidates for ~2 rounds.

### 4. Triage the gap list
For each confirmed-missing program: decide **in vs. out** (disability-relevance + scope), and if in, hand it to
**layer1-program-deepdive** to model to full depth. Record out-of-scope decisions with the reason so we don't
re-litigate them.

## Output
1. **The coverage grid** (committed to `notes/` — the maintained census artifact).
2. **Gap list** — confirmed-missing programs, each tagged in-scope (→ deep-dive) or out (with reason).
3. **Source-diff notes** — what each independent map carried that we didn't, and the disposition.

## Gate-awareness
Adding a new **program row** changes the served prompt → **golden-gated** ([[store-only-vs-served-gate]],
[[gated-opus-run-approval]]). Building the grid + gap list itself is just analysis (no gate). Scope the gate
with **`landscape_onboarding_runbook.md` §4A — the rule lives there and only there**; for a census it always
lands on the full-gate side, since census additions are either fed/prov rows (core by definition) or local row
**adds** (core rewrite).

**So BATCH them.** Every prefix-changing deploy invalidates the shared prefix cache for **everyone** and costs
a ~$0.59 cold core rewrite (one rewrite — the cache entry is shared across users, not per user), on top of the
gate run itself, and forces a hand-edit of the coverage prose or the build fails. Ship a census wave as **one
gate and one deploy**, not a program at a time — this compounds [[warmer-cost-discipline]]. The census
*produces the list*; the deep-dive models each program; they land together.
