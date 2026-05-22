# Caregiver Exploration — Context for Claude Code

This document is the synthesis of an extended exploratory conversation. It exists so a fresh Claude instance (working in Claude Code) can pick up the work where the previous chat left off, without re-litigating decisions that have already been made.

Read this before doing anything else. If you find yourself making an assumption that contradicts this document, stop and check with the user.

---

## What this exploration is

The user is investigating whether there's a real, technology-shaped, neglected problem worth building for, in the domain of caregivers of severely disabled dependents in Ontario, Canada. The exploration is in the *understanding the problem* phase, not the *building a product* phase. The deliverable being produced is a structured map of the problem space and a Layer-one data model of the Ontario disability benefits cobble. The eventual product, if there is one, is a long way off.

**The three premises being tested:**

1. People who require lifelong care exist as a sizeable population.
2. They (and their caregivers) face real problems.
3. Technology does not route to them by default — but this splits two ways: *neglected because unprofitable / small market* is an opportunity; *neglected because the problem isn't technology-shaped* is correctly skipped. Both forces operate at once on different problems.

**The exploration is being conducted for-profit, but explicitly not under venture-scale assumptions.** A hundred customers paying sustainable prices for something genuinely helpful is a success, not a consolation. Unit economics matter; growth pressure doesn't. This frees the exploration to consider populations that venture-funded products skip.

---

## The kill checkpoints

These were committed in advance so the exploration stays honest when invested. If any fails, the project ends or radically redefines.

**CP1** — After public-account immersion: is the dominant burden information-shaped, AND can each family's instance be specified (manually is fine)? **Status: provisional pass.** A large share of the burden is information-shaped and caregivers describe it themselves. Manual specification looks feasible. Pending real-world immersion.

**CP2** — After direct caregiver immersion: does a specific recurring tech-shaped problem appear UNPROMPTED across many unrelated caregivers? **Status: not yet tested.** No direct caregiver contact has happened. This is the binding constraint on further progress.

**CP3** — Before building: is there a payer whose incentives genuinely align, AND are the right people available to build it? **Status: not yet tested.**

---

## The bounded population

Caregivers of someone who has required full, ongoing care since childhood or early adulthood and will continue to. The cared-for person is *not* geriatric, not in temporary decline — this is lifelong dependency. Diagnosis is a variable to track but not the organizing axis (severe non-verbal autism, severe cerebral palsy, profound intellectual disability, progressive neuromuscular conditions all qualify; their daily realities differ).

The caregiver is the linchpin. Improving caregiver capacity propagates to the dependent person. The product (if there is one) is operational/informational, not clinical or direct-care.

---

## The candidate problem (current best guess)

**Cross-program lifetime benefits navigation for Ontario families of dependents with developmental disabilities, anchored at the 16-22 transition.**

That's a specific, falsifiable claim. It survived multiple rounds of sharpening. Specifically:

- A real, recurring, tech-shaped problem
- The dominant felt burden is broader (workforce shortage, emotional load, physical labor) — those are NOT what this product addresses
- The information/coordination wedge is real and at population scale
- The strongest single sub-problem within it is **DTC application and the cascade it unlocks** (~25% of likely-eligible Canadians never apply; 75% leak in uptake; ~96% approval rate once well-completed)
- The 16-22 transition is the acquisition window — high stakes, predictable timing, families actively receptive
- The 21-cliff is the retention test — different problem shape, same family

**Product positioning, committed:** "Win within the system, don't change the system." The product helps families produce well-completed paperwork in each system's required language. It does NOT fight policy, build advocacy, or replace systemic supply. It aligns with the CRA, the federally-funded navigation orgs, and existing specialist firms — they are potential partners more than competitors.

**What's explicitly out of scope:**
- Clinical decisions or medical advice
- Direct care (no PSW marketplace, no scheduling)
- The workforce shortage (real, large, NOT addressable by software — Problem 11 on the legacy problem map)
- Pure emotional support / mental health
- Legal/financial advice that requires licensed professionals (the product refers; doesn't replace)

---

## Key external facts

These came up in research and constrain how the problem is understood. Don't waste cycles re-discovering them.

**Population scale.** FINDS 2023 (n=3,113, US data): 54% of family caregivers report very high or extreme stress (up from 48% in 2017). 41% have left employment entirely (up from 32%). 50% under financial strain. 70% endorsed "system navigation assistance" as helpful — unprompted, the strongest direct-evidence support for the candidate problem.

**Ontario waitlist scale.** 50,000+ Ontarians waiting for full Passport allocation. The wait is the steady state, not a transient delay.

**The two-gateway structure.** DTC (federal) and DSO (provincial adult-side) are independent — they don't depend on each other. A family with one has not "done the disability paperwork"; they've done half of it. The federal cobble (DTC unlocks RDSP, CDB, CDB-child, Workers Benefit, Dental Care) runs the full lifespan. The provincial adult-side (DSO unlocks Passport, ODSP, residential supports, specialised clinical) starts at 18. Provincial child-side (SSAH, ACSD, OAP, Enhanced Respite) has no gateway — each filed independently — and ends at 18.

**The DTC reality.** Form famously hard because it's a legal document disguised as a medical form, filled by physicians not trained in CRA's specific functional language. Key magic phrases: "markedly restricted" (3× longer than typical), "all or substantially all of the time" (90%+), 12+ month duration, "even with treatment/devices." Doctors writing "treatment is working" causes denials. Doctor charges $50-$300 to fill the form (uninsured paperwork). ~96.6% approval on completed applications; the failure is uptake (only 25% of eligible apply).

**The DTC fee regulation.** Federal $100 fee cap on paid DTC promoters was promulgated November 2021 but immediately suspended by BC Supreme Court injunction in *True North v. Canada*. Cap is currently NOT in force. Full trial scheduled July 2026. Pricing models for a new entrant are not currently constrained by regulation, but regulatory uncertainty is real. Public-perception framing of contingency fees as "predatory" is a permanent backdrop.

**The CDB launch.** Canada Disability Benefit launched July 2025. Up to $200/month / $2,400/year. Requires DTC approval. Whether Ontario claws back against ODSP is a live question worth verifying when relevant.

**The 21-cliff entitlement shift.** "Once an individual turns 21, it is no longer a system of entitlement." At 18, the adult system exists and grants what people qualify for. At 21, school ends and the family enters a non-entitlement world where day-program seats are scarce, not guaranteed. This is a *scarcity* problem, not a *complexity* problem — different in kind from the 18-cliff.

**Existing competitors and adjacent players.** Plan Institute (BC, federally-funded RDSP helpline). Special Needs Financial (Ontario, founder Geoffrey Zaldin, lived experience, small specialist firm — strongest competitor as a precedent model). Hudson Wealth (Ontario). Disability Credit Canada (Ontario, paid DTC promoter, ~115,000 clients claimed). True North (BC, paid DTC promoter, plaintiff in the cap-injunction case). Loom (Ontario, direct-hire support worker marketplace — adjacent, not competitor). 26 federally-funded navigation orgs (ESDC SDPP-D) — none specifically target Ontario developmental-disability family caregivers cross-program.

**Population sampling bias to remember.** FINDS sample: 86% female, 82% White, 64% household income >$60K, two-thirds college-educated. Even the strongest dataset over-represents articulate, resourced caregivers. The most overwhelmed caregivers are systematically absent from every public source we've used.

---

## The data model

A Layer-one data model has been designed and partially populated. See `schema.md` for the canonical schema (currently v0.4).

**Layer one** (what's being built now) = the universal landscape. Programs, Requirements, Evidence Types, and their joins. True for any applicant; not specific to any family. Reusable infrastructure.

**Layer two** (deferred) = per-family projection. Real Persons (Care Receivers, Caregivers), real Evidence, real Enrollments. Adds entities that reference Layer one but doesn't restructure it.

**The schema has four source tables and two derived views:**

1. `programs` — federal Canadian + Ontario provincial programs relevant to the bounded population
2. `requirements` — abstract needs each program asks for
3. `evidence_types` — kinds of artifacts that can satisfy requirements
4. `program_requirement_evidence` — the three-way join (program × requirement × evidence_type) with conditional application, per-program recency overrides, and mandatoriness

Derived: `program_requirements_matrix.csv` (overlap heatmap) and `requirement_evidence_matrix.csv` (artifact reuse heatmap).

**The DTC has been populated as a sample** — 1 program, 11 requirements, 7 evidence types, 15 join rows. Validation passes. The remaining programs from the lifespan chart need populating: DSO, Passport (baseline and full), ODSP (adult), SSAH, ACSD, OAP, Enhanced Respite, RDSP, CDB (adult), CDB-child, Workers Benefit disability supplement, Canadian Dental Care priority, school IEP / education system. Roughly 13 programs to add.

**The data structure decisions worth knowing:**

- Requirements are collapsed to the most reusable level. If one well-written artifact could satisfy multiple programs, that's one Requirement, not many.
- Evidence Types is first-class precisely because the same artifact can satisfy multiple requirements across multiple programs — that's the bespoke-at-scale value, made structural.
- The three-way join (not two separate two-way joins) is the right shape because different programs accept different evidence types for the same requirement.
- Cost lives on Evidence Types (not Requirements), because cost is a property of the artifact.
- Recency lives on Evidence Types (default) with per-program override on the join.
- A `category` field on both Requirements and Evidence Types lets them match by category as a sanity check.

---

## How the work is expressed (current state)

Right now: CSV files in a repo, a Python validation/matrix script, a markdown schema doc. The user views CSVs in a spreadsheet. Claude in Claude Code can run scripts to query.

This is sufficient for Layer one population. It is not sufficient for Layer two (per-family views). When Layer two starts, a simple local UI (likely Streamlit) will be added so the user can see one family's situation as a coherent view rather than running queries.

Long-term destination: a chat-based UI with an LLM on top, eventually a real web app with a real database. **Do not optimise for that endpoint while doing Layer one work.** Build correct data first. UI follows when the data exists.

---

## How to engage with this exploration

The previous chat established a particular working style. Carry these forward:

**Push back on assumptions, especially the user's.** Don't agree to keep the relationship comfortable. The user explicitly wants challenge.

**Name kill conditions before sinking effort.** When considering whether to do X, name what would make X not worth doing, in advance.

**Distinguish desk-research confidence from real-world validation.** Public-source data is reconstructive. Real caregivers and practitioners have not been consulted. Every claim has a confidence level (`high` / `medium` / `low`) and should be treated accordingly.

**Treat the artifact as a hypothesis to be broken, not a conclusion to be defended.** When new data comes in that contradicts existing rows, revise them.

**Avoid the "honest" tic and similar verbal padding.** Be direct without performing directness.

**Don't over-format.** The user prefers prose to bullet salads. Use structure when content is genuinely structured; otherwise write in paragraphs.

---

## Open issues and limiting factors

**The binding constraint on further progress is real-caregiver access.** Everything in this document is reconstructed from public sources. The user has no direct route to real Ontario caregivers yet. This isn't fatal — the data model is buildable from public sources — but it caps what the exploration can know until access exists.

**The xlsx artifact (`reference/caregiver_problem_map.xlsx`) is historical context, not the live source of truth.** It captures the exploration's reasoning across many turns. Read it for understanding, don't edit it for updates. New findings update the README and CSVs.

**A grouping entity below Requirements and above Evidence Types was considered and rejected as over-engineering.** The case for it (giving "things that prove legal authority" a name) is real but the substantive functionality is already there via the join and the `category` field. If during full population the OR-of-substitutes pattern appears in more than ~5 places, OR if AND-of-OR satisfaction logic appears anywhere, revisit. Until then, don't add the entity.

**The product positioning is committed but the eventual home for the data is not.** Notion, Airtable, hosted database, custom — all deferred. CSVs + a repo are sufficient until Layer two starts.

---

## Where the exploration left off

Schema v0.4 is committed. The DTC sample data is populated and validates cleanly. The next concrete task is **full Layer-one population** — adding the remaining ~13 programs to the data model, with their requirements, evidence types, and joins.

After full population, the meaningful overlap data should be visible in the matrices — requirements referenced by many programs, evidence types satisfying many requirements. That's the data we built the model to surface. It's the test of the bespoke-at-scale thesis at population level.
