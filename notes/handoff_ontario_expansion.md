# Handoff — Ontario-wide Layer 1 expansion: what's shipped, what must change, what the plan must deliver

**Written 2026-08-11. Self-contained briefing for a planning model with no prior context.**
**Task for the recipient:** produce an execution plan whose end state is (1) the architecture change below
shipped, (2) **all 47 Ontario service-system areas in Layer 1**, and (3) **a defined refresh method** — defined
and documented, not executed.

---

## 0. What this system is, in one paragraph

Antonio is a benefits-navigation product for family caregivers of people with disabilities in Ontario. **Layer
1** is a hand-curated structured dataset of the disability benefits landscape — programs, eligibility
requirements, evidence types, the joins between them, cross-program interaction rules, local service providers,
and a geography crosswalk. It is authored as CSVs in `data/`, rendered by `scripts/build_alpha_context.py` into
the text context an LLM reads, and served by a Next.js app. **The renderer is the only reader of the store;
rendered artifacts are never hand-edited.** Answer quality is validated by a **golden test suite** of scenarios
with human-written must-include / must-not assertions.

**Model config (canonical):** `claude-sonnet-5`, thinking **OFF** (set explicitly — omitting it means ADAPTIVE
on Sonnet 5), `max_tokens` 16000. Identical in production and in the test harness — a non-negotiable
"clean eval" rule so results are never confounded.

---

## 1. What is shipped and live

### 1.1 Locale-sharded context (live 2026-08-11)

The served prompt is no longer one monolithic block. It is:

- **core** — behaviour/system prompt, decline templates, schema overview, **every federal and provincial-Ontario
  program**, all reasoning tables (requirements, evidence types, joins, interactions), and a derived
  **COVERAGE INDEX** listing which local areas have data. **Byte-identical for every user.**
- **one slice per service area** — that area's municipal programs, local organizations, geography rows,
  single-area interaction rules.

`web/lib/context.ts` assembles `core + slice(s)`. Two prompt-cache breakpoints (core, and the last block). A
harness mirror `scripts/locale_match.py` is held in lockstep by `scripts/check_locale_parity.py`, which
compiles the **real** runtime matcher and fails rather than skips.

**Which slices attach — read this carefully; it is more subtle than "a deterministic matcher".** The matching
function (`web/lib/locale.ts`) is deterministic: a word-boundary match, longest-token-first, against a table
generated from `geography_crosswalk`. No model call, no embedding, no stored state. **But the system is not
matcher-only, by design:**

1. **The matcher reads BOTH user and assistant turns, and the model's own sentence is the designed resolution
   path for ambiguity.** Ambiguous bare tokens never auto-attach (`york` = the Region *and* a former Toronto
   municipality; also `sheridan`, `clearview`). Instead the prompt has the model clarify and **bridge** the
   locale — *"Mississauga — part of the Region of Peel"* — and **that bridging sentence is itself an
   unambiguous match the matcher picks up on the next turn.** So the hard cases resolve through
   LLM-generated text: the function is deterministic, but its input is a conversation the model co-authors.
2. **Assistant turns count LESS — an asymmetric rule.** An assistant turn contributes **only when it names
   exactly ONE area**. Core carries the COVERAGE INDEX listing every covered area, so an answer to "which
   areas do you cover?" enumerates all of them and a clarifying question names two; counting those equally
   would attach every slice on the model's own boilerplate. A bridge names one and counts; an enumeration
   contributes nothing. **User turns carry no such cap** — a family naming two areas means it.
3. **Stateless, monotone, and a SET not a single area.** Recomputed from the whole conversation each request,
   never stored; the attached set only grows, so the slice is sticky without anything remembering it — a
   *caching* decision (a set that could shrink would swap the cached prefix mid-conversation and pay a fresh
   write for nothing). Multi-area families are real and supported.
4. **No match ⇒ core-only, which is a designed state, not a failure.** Every federal/provincial answer is
   complete from core alone, and the prompt asks for locale early, so core-only is brief in practice.
5. **It is explicitly not the permanent mechanism.** At Layer 2, locale becomes a stored profile fact and the
   matcher demotes to a first-session/anonymous fallback. The design names it the most heuristic part of the
   system.
6. **The gate deliberately does not bet on it.** Golden scenarios carry an `area` field: most **pin** the
   correct slice, and only the seam scenarios use `"auto"` to exercise the real matcher — the gate measures
   whether a correctly-sliced context answers well, separately from whether the matcher chose right.

**Planning consequence:** the open decision on locale collisions (risk #2) is a dial on exactly this — whether
an ambiguous token keeps being dropped silently, or starts routing through the model-in-the-loop path that
already exists (have it **ask**). Do not plan as though slice selection were purely mechanical.

**Measured in production (Neon turn logs record `cache_read_tokens` / `cache_write_tokens` / `areas` per turn):**

| turn | areas | cache_read | cache_write |
|---|---|---:|---:|
| #0 | core-only | 0 | 235,650 |
| #1 | peel | 235,650 | 13,431 |
| #2 | peel | 249,081 | 0 |

Turn #2's read is exactly #0 + #1 — the cascade proven from real rows, not inferred. **Read coldness from the
row itself (`cw>0, cr=0`), never from deploy freshness**: cache entries key on prefix bytes + model + API key
and are shared across deployments.

**Sizes (real tokens):** full prefix 358,101 · **core 235,650 (65.8%)** · slices **13,431 peel · 15,968 halton
· ~21,125 york · 23,948 toronto · 24,879 simcoe · 28,036 hamilton**. Warm per-area prefix **249K–264K =
0.70–0.74×** the old monolith. Core cold rewrite ≈ **$0.59**.

**Gate result:** recall clean (every attached-slice scenario passed its local must-includes); proactivity
measured intact. One residual shipped and logged: golden #29's tactful income ask degrades sharded (3/5 fail
vs 0/5 full), no mechanism identified.

### 1.2 The finding that governs every future gate

Re-sampling the control arm **against itself** (same context, same model, four days apart) produced **more
churn than the comparison between two different systems**: 12 mentions lost / 18 gained / 6-of-8 scenarios
dropping something, versus 11 / 16 / 5-of-8 for control-vs-treatment. **A raw two-arm diff showed 7 regressions;
after attribution, exactly one was real.**

**Consequences the plan MUST respect:**
1. **Never attribute a regression from one sample per arm.** Re-run disputed scenarios in the control arm
   (`scripts/diff_golden_arms.py --resample`, `--b-resample`).
2. **Read the failing item, then read the answer** — most "failures" were narrow regexes missing a word form
   the answer plainly used.
3. **Program-mention diffs are a diagnostic, never a gate.**

### 1.3 Data as of today

**151 programs** (27 federal · 43 provincial-Ontario · **81 local**) · 73 requirements · 77 evidence types ·
624 joins · 101 interaction rules · **96 local resources** (87 local · 9 province-wide) · 26 diagnoses ·
**34 geography crosswalk rows** · 13 means-test rules · 82 fund-spend-catalog rows.

**6 service areas onboarded:** Hamilton, Toronto, Peel, Halton, York, County of Simcoe.

### 1.4 Guardrails already in place (pre-commit hook + CI)

- `scripts/validate_data.py` — structural + referential integrity, **plus shard-classification totality**:
  every row must resolve to exactly one destination (core or one area) or **the commit is blocked**.
- `scripts/shard_classify.py` — **the authoritative classification rules** (in its docstring). Two
  hand-maintained maps: `SEPARATED_CITY_SERVICE_AREA` (Barrie/Orillia → Simcoe) and
  `UNIVERSAL_INTERACTION_ALLOWLIST` (cross-area interaction rules that are genuinely province-wide).
- `scripts/check_shard_reconstruction.py` — proves core + slices reconstruct the full artifact exactly (zero
  rows lost, invented or duplicated) **and** that each row sits where its own fields put it.
- `scripts/check_coverage_sync.py` — fails the build if hand-written coverage prose drifts from `data/`.
- `scripts/check_locale_parity.py` — both matcher implementations over `scripts/locale_fixtures.json`.
- `scripts/regenerate_artifacts.sh` — **the single command** that rebuilds every generated artifact and runs
  the three guards. CI fails on any untracked generated file.

### 1.5 Process documentation (updated 2026-08-11, this session)

- **`landscape_onboarding_runbook.md` v1.5** — the invariant onboarding method, Phases A–H, plus **§4A**, which
  holds the **gate-scope rule** (below). Sharding hazards are folded into the phases that trip them.
- **Four Claude skills** (`layer1-onboard-area`, `layer1-refresh`, `layer1-census`, `layer1-program-deepdive`)
  — thin entry points pointing at the runbook, each carrying a one-line pointer to §4A.
- **`notes/spec_ontario_expansion_prereqs.md`** — the full feasibility analysis this handoff summarises.

### 1.6 The gate-scope rule (runbook §4A) — how much testing a change needs

Decided by **row count and jurisdiction, not by workflow name**:

| Change | Effect on core | Gate |
|---|---|---|
| **Field edit** on an existing local row | core **byte-identical** | narrows **structurally** to that area's scenarios |
| **Add/remove a local row** | 2 derived count lines + hand-written prose | core rewrite → **full gate** |
| **Any federal/provincial change** | core by definition | **full gate** |
| **Reclassifying edit** (`serves_municipalities`/`jurisdiction`) | row **moves** between artifacts | **full gate** |

**Verify mechanically, not by argument:** regenerate, then
`git diff --stat -- alpha_context_core.txt web/prompt/alpha_context_core.txt`. Byte-identical = narrow gate.

**Onboarding a new area is the second row** — it rewrites core and does **not** narrow. Slices are provably
disjoint, so an onboarding cannot alter another area's local data; that supports gating on a representative
subset as a **judgement about risk, never a structural guarantee**.

**Paid golden runs require explicit owner approval.** Full suite ≈ **$4.76 per arm**.

---

## 2. The target, and the change that must happen first

### 2.1 Target

**Every resident of Ontario.** Federal + provincial-Ontario programs apply to everyone and correctly stay in
core. Local content is sliced per service area. **Ontario has 47 service-system areas** — 37 CMSMs + 10 DSSABs
(audited in `notes/region_structure_audit.md` §6, sourced from the MCCSS list). **We have 6.**

**Multi-province is a future plan and is explicitly OUT OF SCOPE. Do not design for it.**

### 2.2 The blocking problem

`shard_classify.classify_resource()` currently **promotes a local resource serving more than one *covered*
service area into core** — read by every user. Written when 6 areas were covered and ~10 rows spanned them.
**It inverts at scale**, because every Ontario regional system is far coarser than the 47-area partition:

| Region system | Units | Areas each spans |
|---|---:|---:|
| DSO regions (adult developmental-services front door) | 9 | ~5.2 |
| Ontario Health atHome branches (home care) | 14 | ~3.4 |
| Children's Treatment Centres | 21 | ~2.2 |
| Passport agencies | ~9 | ~5.2 |

**~53 infrastructure rows are multi-area by construction**, before regional legal clinics (~72 in Ontario) and
regional service providers. At 47 areas, essentially the province's entire regional infrastructure migrates
into the block everyone reads.

**Projected core: 278K–334K tokens against a ~300K design trigger** past which the architecture reopens to
agentic index+fetch retrieval — the option sharding was chosen over.

### 2.3 The fix

**Render a cross-area resource into EACH covered area's slice (duplicated) instead of promoting it to core.**

| | core | + slice | **read per turn** |
|---|---:|---:|---:|
| Current rule at 47 areas | 306K | 16K | **322K** |
| **Duplicate into slices** | **241K** | 20K | **260K** |

**Counter-intuitive but verified: duplication makes each user's prefix ~61K tokens SMALLER (19% less,
~$0.064 → ~$0.052/turn).** The duplication lives in stored artifacts, which nobody reads in full. A user reads
`core + their own slice`. Today a Toronto family carries every region's DSO office, treatment centre and
home-care branch; under the fix they carry only the ones serving Toronto. **Duplication never increases what a
single user reads — it strictly reduces it.** Latency follows the prefix, so it improves too.

**Core then stops growing with geography entirely** (~241K flat; only federal/provincial depth moves it — which
is what the design intended). Deepest slice 28.0K → 31.8K against a ~50K/area trigger.

**What it touches:**
1. `shard_classify.classify_resource()` — return a **set** of destinations; rewrite the module docstring rule.
2. `build_alpha_context.py` — slice assembly emits a resource into each of its areas.
3. **`check_shard_reconstruction.py` — the delicate part.** It currently proves zero rows lost, invented **or
   duplicated**. Deliberate duplication must become *expected and declared* **without weakening the "no row
   silently lost or misfiled" guarantee**, which is the entire recall argument for sharding.
4. `validate_data.py` — cross-area report becomes "N resources duplicated across M slices"; totality check
   becomes "every row reaches **at least one** destination".
5. **R3, same change:** `SIZE_WARN_CORE_PCT` / `SIZE_WARN_SLICE_PCT` are **ratios** of the whole corpus and go
   blind at scale (at 47 areas the 8% slice warn ≈ 94K tokens, so a slice could breach its 50K trigger
   silently). **Convert both to absolute token budgets (~300K core, ~50K slice).**

**This is a served-bytes change → full golden gate, its own clean arm, owner-approved.**

---

## 3. Risks, ranked by probability × impact after known fixes

| # | Risk | Assessment |
|---|---|---|
| **1** | **Data labour** | **Certain; sets the schedule.** 41 more areas of six-test verification. Research parallelizes well (see §4). The under-planned part is what *outlasts* the sprint: a permanent **~8× freshness obligation**. |
| **2** | **Locale-name collisions** | **Unmeasured at 47 areas and fails SILENTLY.** Ambiguous tokens are dropped **symmetrically** — both areas lose the name (today: `york`, `sheridan`, `clearview`). A family's own town name stops reaching their slice and nothing errors. Ontario has 444 municipalities with many repeated names. **Measure before deciding.** |
| **3** | **Cross-area flood (§2.2)** | Near-certain, reopens the architecture, **but the fix is specified**. Residual = **execution** of the reconstruction-check rework. |
| **4** | **Golden control arm outgrows the model window** | **Conditional, and fixable.** See §5. |
| **5** | **Size warnings go blind** | Certain if unfixed, and it **hides #3 and #6**. Fix is two constants — fold into the §2.3 change. |
| **6** | **A slice outgrows its ~50K budget** | Only if an area is modelled deeper than Hamilton (28.0K today). Detectable per area, in advance. |
| **7** | **Federal/provincial depth growth** | Slow, visible, orthogonal to the sprint — but shares the same core headroom. |

**Worry about the human constraint (#1), the unmeasured silent failure (#2), and executing #3's delicate check
correctly. The alarming token numbers all have answers.**

---

## 4. What parallelizes, and what does not

**Fan-out is proven in this repo** — the Simcoe onboarding ran a regional-programs agent, a provider-landscape
agent and two geography agents and covered 16 municipalities without 16 serial passes. Discovery, the
index-wide second sweep, URL harvesting and first-pass classification all parallelize well. **Assume the
research half compresses.**

**Four things do not, and they set the real schedule:**

1. **The gate loop is serial and human** — owner approval, a paid run, and an attribution read per wave.
2. **An irreducible phone-call tail** — the quality bar requires *verifiable contact*, and some facts are
   published nowhere (open items already include "verify by phone").
3. **Robot-blocked sources** — hamilton.ca, yssn.ca, vaughan.ca, ctnsy.ca, empowersimcoe.ca, townofbwg.com all
   block automated fetches; those need in-browser verification.
4. **Scrutiny does not scale with output.** The six-test quality bar exists *because* rows were previously
   modelled from landing pages. Fan-out multiplies candidates faster than verification. The failure mode is not
   slowness — it is **silent quality drift** across ~682 organizations that each need two independent sources
   and independently-checked child URLs. **Design each wave with adversarial verification, not just more
   finders.**

---

## 5. The gate at sprint scale

**Batching arithmetic:**

| Areas per wave | Waves | Gate spend (~$10/wave) | Owner approvals |
|---:|---:|---:|---:|
| 1 | 41 | ~$410 | 41 |
| **5** | **9** | **~$90** | **9** |
| **7** | **6** | **~$60** | **6** |

**5–7 per wave is the recommendation** — ~85% less serial human loop while keeping a wave small enough that a
regression is still attributable. Beyond ~7, too many candidate causes, and the variance floor already makes
attribution the hard part. Waves also batch cold core rewrites into one deploy each.

**The control-arm problem, and its fix.** The golden suite's control arm is currently the *entire* corpus. At
47 areas that may exceed the model's 1M window — **but it is conditional, because we onboarded the biggest
areas first** and the remaining 41 include 10 northern DSSABs and many small counties. Our 6 average 21,231
tokens/slice; if the remaining 41 average 50/60/70% of that, total corpus is 803K/890K/977K and the arm
survives; at 80%+ it dies.

**Batching does NOT solve this** — 41 areas produce the same corpus however they are gated. **The fix:
redefine the control arm as `core + the areas under test in this wave`.** Full-vs-sharded proves a sliced
context answers as well as one holding everything the *scenarios* touch; the other 40 areas were never needed.
It stays runnable forever and is arguably a better control. The strong all-areas claim was already proven once,
at 6 areas.

---

## 6. What the plan must deliver

### Phase 0 — the architecture change (blocking)
Ship §2.3 (cross-area duplication + absolute size budgets). Full golden gate, own clean arm, owner-approved.
Update runbook §4A, `shard_classify.py`'s docstring, and the affected memories.

### Phase 0b — decisions to settle before the first wave
- **Locale-collision policy (risk #2):** build the matcher over a projected full-Ontario crosswalk, **count the
  collisions**, then decide whether "drop on ambiguity" holds or an ambiguous token should **ask** ("Clearview
  — the township in Simcoe County, or the Oakville neighbourhood?"). The asymmetry that justifies dropping
  still holds (a miss is harmless, a false attach is not) — but a question beats a miss and costs one turn.
  **Note this is a dial, not a rewrite:** §1.1 point 1 means the model-in-the-loop path already exists and
  already resolves ambiguity via its own bridging sentence. "Ask which one" makes that path explicit for
  collisions rather than leaving the token silently dropped.
- **Wave size and control-arm definition (§5).**
- **Optional, not blocking — "counts out of core":** three derived row counts in core (the schema-summary
  `programs (N rows)`, the COVERAGE INDEX per-area counts, and three hand-written Scope phrases) are what make
  a *row add to an already-covered area* rewrite core. Removing all three makes that class slice-only. **Cost
  is identical before or after the sprint**; the only "before" argument is validation quality (attributing a
  subtle vagueness change is easier against 6 areas than 47). ~$10–12, own clean arm. **The area list itself
  cannot leave core** — the model needs it to answer "do you cover Ottawa?".

### Phase 1 — the sprint
41 areas in waves of 5–7, each wave running `landscape_onboarding_runbook.md` §4 (Phases A–H) per area, with
§4A governing gate scope. **Re-measure core size and the deepest slice every wave** against the absolute
budgets. Each new area contributes its golden scenarios (with an `area` slug) and its locale fixtures.

### Phase 2 — the refresh method, DEFINED (not executed)
`landscape_onboarding_runbook.md` **§8 is currently a STUB.** The deliverable is to fill it so that keeping 47
areas current is a described, repeatable operation. It must specify at minimum:
- **the prioritization rule** (oldest `last_verified_date` first, plus event triggers — the data already
  carries `kind = re_verification_trigger` rows with dated changes);
- **per-field cadence** — action-source URLs rot fastest (year-stamped PDFs, JS/Salesforce portals); explainer
  pages rot slowest;
- **the fetchability register** — which sources need in-browser verification vs WebFetch vs curl+PDF;
- **the gate consequence per refresh type**, using §4A: field-level corrections narrow structurally to one
  area; retiring or adding a row does not;
- **a capacity model for 47 areas** — what quarterly re-verification actually costs in effort, and what has to
  be automated for it to be sustainable. **This is the piece most likely to be under-planned, and stale data is
  precisely what destroys the trust the local tier exists to earn.**

---

## 7. Constraints the plan must not violate

1. **Paid golden runs need explicit owner approval**, with a spend estimate. Never launch one unprompted.
2. **One change per gate arm.** Bundling two changes makes a result unattributable.
3. **Never attribute a regression from one sample per arm** (§1.2).
4. **The renderer is the only reader of the store.** No hand-edited rendered artifacts, no parallel copies.
5. **Run `scripts/regenerate_artifacts.sh` as the final step** after any data edit, and commit every generated
   artifact — including a new area's slice file, at both the repo root and `web/prompt/`.
6. **The six-test quality bar is not negotiable**: independently verifiable entity · every typed URL verified
   live, parent *and* child · documented catchment · in-population service match · verifiable contact ·
   evidence of current operation. Anything that can't clear it ships at `low` confidence, **which means it does
   not ship**.
7. **Disability-relevance scope** — only disability-specific or clearly disability-relevant programs ship as
   rows. A generic low-income program with no disability hook is routing knowledge, not a row.
8. **Multi-province is out of scope.**

---

## 8. Where everything lives

| | |
|---|---|
| Feasibility analysis (fuller than this) | `notes/spec_ontario_expansion_prereqs.md` |
| The onboarding method + gate-scope rule | `landscape_onboarding_runbook.md` (§4A, §4 Phases A–H, §8 stub) |
| Authoritative shard-classification rules | `scripts/shard_classify.py` (docstring) |
| Sharding design + measurements | `notes/retrieval_design.md` (§8 revisit triggers, §10 shipped record) |
| Ontario region-system audit (the 47) | `notes/region_structure_audit.md` §6 |
| Roadmap + parking lot | `notes/roadmap.md` |
| Skills | `.claude/skills/layer1-*/SKILL.md` |
