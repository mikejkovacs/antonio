---
name: landscape-onboarding-runbook-plan
description: "`landscape_onboarding_runbook.md` = the repeatable method, and **as of v1.17 (2026-10-01, session E2) BOTH halves are written: §4 adds a new area, §8 keeps 1,695 rows true.** §8 had been a shape-only stub since v1.0. Its load-bearing findings: **refresh the CORE before any area** (core median last_verified_date 2026-06-15 vs every slice's Aug/Sep — the oldest data is also the only data every family reads; the instinct to refresh what you just built is backwards) · **exhaustive quarterly agent passes over 1,695 rows do NOT scale** (~420/quarter at ~7,600 tokens each), so split the commitment into a cheap automated check that says WHERE to look plus targeted passes · **triggers outrank age** · a **blank last_verified_date is invisible to an oldest-first sort** (15 Ottawa rows). Cycle 1 is scheduled in §8.8; demand-review thresholds are fixed in §8.7. **v1.16 (W2) is the arc's terminal ONBOARDING version** — 12 items incl. the session-wide search ceiling (contested, see §8.10), aim the critic at the LOOP, and onboarding an area invalidates every probe that used it as uncovered. v1.15 = W1's 139 items; §4A holds the gate-scope rule."
metadata: 
  node_type: memory
  type: project
  originSessionId: d967130a-3f98-4133-b714-01603322c637
---

## ✅ v1.17 (2026-10-01, session E2) — §8 filled; the method is now complete on both paths

The runbook's purpose was always both halves. §8 (refresh) had been a stub deferred to roadmap F3;
E2 filled it from measured history. **Onboarding is finished at 12/12 Ontario areas, so §8 is the
path the runbook is now walked for.**

1. **Prioritization: the CORE first, before any area — and it is not the intuitive answer.** The
   core's 176 dated rows have a median `last_verified_date` of **2026-06-15** and an oldest cohort of
   34 rows tied at **127 days**; every slice's median is August or September. Staleness cost is
   **age × exposure** and the core maximises both.
2. **The capacity model says the quarterly commitment cannot be met exhaustively by hand** — ~420
   rows a quarter forever. **Split it**: a cheap automated universal check (bot-block-aware URL
   liveness over 2,283 URLs, PDF year-stamp drift, a rate-field date watch) that says *where* to
   look, plus agent re-verification aimed only there. Until that exists, §8.5 says plainly that the
   commitment is met on the overdue tail only (140 rows, 8%).
3. **Triggers outrank age**, and §8.3 is the register: 8 modelled `re_verification_trigger` rows (two
   falling due next — York's TAP sunset **2026-12-31**, the March Break window in **early December**),
   the calendar the data does not model (July indexation, budget days, council fee cycles via
   eSCRIBE), and reported reality — **one credible user report outranks a quarter of age.**
4. **Cadence from measured rot**: the 2026-07 sweep found **11 genuine breaks in 399 URLs (2.8%)**
   with most raw failures being bot-block false negatives. `action_url` rots fastest; parent landing
   pages die in bulk site migrations, so sweep the host not the row. **Link currency and legal
   currency are independent axes** — a live page on a repealed Act is worse than a dead link.
5. **Demand review wired with thresholds fixed in advance** (§8.7): propose an uncovered area at 5
   threads in a quarter; re-admit a pruned place name at 3. First reading, 153 turns: **wellington 2,
   kingston 1, no dropped names** — demand and population order agree.
6. **§8.10 leaves one conflict VISIBLE rather than resolved** — W0 measured the WebSearch ceiling as
   per-agent-tree, W2 as session-wide; the conservative rule is adopted and v1.16's claim amended.

---

## ✅ v1.16 (2026-10-01) — W2, and the arc's terminal onboarding version

Windsor/Essex/Pelee shipped; 12 of 12 areas live. Full record with every measurement:
`notes/w2_runbook_items.md` (12 items); dossier `notes/dossiers/windsor.md`.

**The three that would each cost a future wave a day:**
1. **The WebSearch 200-call ceiling is SESSION-WIDE across every subagent.** Nine parallel finders
   shared it and exhausted it in ~15 minutes. Passes 2 and 3, the Fable critic and all six verifier
   batches then ran **search-free and the wave still converged** (organisations 148 → 44 → 4).
   Budget search like the concurrency cap: **search to FIND an index, then enumerate it with fetch,
   sitemap and snowball.**
2. **Aim a critic at the LOOP as well as the rows.** W2's critic met the ≤2 bar on organisation count,
   then found that 177 `CORRECTION to Wnnn` blocks across 72 rows had been suppressed by the extractor
   as duplicates — **every verifier had been reading pre-correction text.** Fourteenth instance of
   `ingest-shape-blindness`. The brief now carries an explicit pipeline audit: count blocks in, count
   blocks out, state the numbers.
3. **Onboarding an area invalidates every probe that used it as uncovered.** Scenario 23 still read
   "London … (not a covered local area)" three weeks after London shipped — passing both gate arms
   while testing nothing. Phase F/G now greps scenarios, assertions AND `locale_fixtures.json` for the
   new area and every municipality in it. **A stale negative probe is worse than a missing one: it
   reports green.**

Also folded in: the **wire check is a content check** (diff the live answer's figures and names against
the rows it used — it caught a transposed form name the token assertion could not see) · the
**regenerate script must cover every generated file including docs** (a CI freshness check and its
regeneration step are one change) · the **gate's arm count is DERIVED** (eleven areas needed three) ·
**seven assertions fired on correct answers in one gate**, the 11th phrasing-vs-behaviour instance, two
new shapes — a `must_not` matching the answer's own refusal, and a lookahead that excluded the right
sentence · the **population-scope check belongs in verification**, per row · a **multi-value crosswalk
field needs a served reading rule**, not just the values · agent hygiene (a shell loop outlived its
agent by 12 hours) · and the honest gap: **W1 wrote no dossiers**, so the dossier is now a DoD line the
close-out fails without.

---

## Runbook **v1.9** (2026-08-12, session E0c) — the method is now MEASURED

E0c deleted Halton from a history-less copy of the repo and re-ran §4 against it blind.
**Row recovery 25/25 = 100%; coverage grid 28/28 dispositioned.** That number is the sprint's quality
constant and it lives in the runbook header. Geography spine partly assisted by the validator's MMAH check —
declared, not buried.

**The sweep did NOT converge**, which mattered more. Three passes, none dry; the critic then found 20 holes,
7 new. Pass 2's angles reached categories pass 1 structurally could not. Four changes follow:
1. **Three modalities added to Phase B** — **agency snowball** (organisations list each other; the small ones
   exist only on a bigger one's resource page — highest measured yield), **provincial programme → local
   delivery agent** (an entire layer seven modalities missed), **local news + council/staff reports** (the
   only modality that sees *change*, and the one that settled whether a programme with a dead public page
   was still running).
2. **The stopping rule now requires two dry passes across the FULL modality table** — not two dry passes of
   whichever angles you started with.
3. **A fetch-only "not found" is NOT a verified absence.** Measured: a competent agent wrote that a town had
   no recreation subsidy while the programme sat in a collapsed JavaScript accordion. An absence must survive
   a browser check and the disposition names the method.
4. **Phase B step 0 gains a fetchability toolkit** — `r.jina.ai` (**the inner scheme must stay `https`**),
   CIOC search-parameter recovery via `/pages/search-widgets` asked for character-for-character, and the
   WebSearch 200-call cap that bound six of thirteen agents.
Also: the critic is now asked for **structural** criticisms, not only rows — in E0c those were worth more.
Full record `notes/dossiers/halton.md`; see [[layer1-comprehensiveness-model]].

## Runbook **v1.7** (2026-08-12, session E0b) — §4 is now the method the 41-area sprint runs

Aimed at one failure: at wave scale, "we looked and found nothing" and "we didn't look" produce the identical
output. (1) **Phase B has a STOPPING RULE, not a count** — per-modality finder passes, each blind to the
others, until **two consecutive passes surface zero new candidates**, convergence curve recorded; a flat curve
from pass 1 is a finding about the sweep, not about the area. (2) **Phase B2 — the adversarial critic** is its
own phase: a FRESH agent on the frontier model, scored solely on holes found, which **must document where it
hunted** (an empty report after a genuine hunt is evidence; a lazy one is not). (3) **Phase C2 — the coverage
grid**: 28 cells derived from the six built areas (`scripts/fixtures/coverage_grid.json`), every cell a row or
a **verified absence with a source and a date**, enforced by `scripts/audit_coverage_symmetry.py --strict`.
(4) **Phase G's control arm is `--context-mode wave`** — core + the areas under test. Every area also ships an
**evidence dossier** (`notes/evidence_dossier_template.md`); its timings are what E2's refresh capacity model
is built from.

## ✅ DEBT PAID — runbook **v1.5** (Session 3A, 2026-08-11). The map matches the terrain again.

The sharding debt flagged below is closed. What landed:

- **New `landscape_onboarding_runbook.md` §4A** — the **gate-scope rule**, written **once**, everywhere else
  points at it: gate size is decided by **row count + jurisdiction, not workflow**. Field edit on a local row
  narrows *structurally*; a local row add (**including an onboarding**), any fed/prov change, or a reclassifying
  edit is a core rewrite + full gate. Plus the seconds-long core-diff check that settles it, the
  [[golden-suite-variance-floor]] attribution protocol for reading any gate, and the note that the COVERAGE
  INDEX is derived.
- **The commit-blocking hazards folded into their phases** — `municipality_type`/`upper_tier` + the
  hand-maintained separated-city map (A) · one service area per local program, with the real error text (C) ·
  cross-area interactions + both allowlists (D) · regenerate via `regenerate_artifacts.sh` and `git add` the new
  slice at both paths (F) · golden `area` field + locale fixtures (G).
- **The one genuinely new hazard**, found while writing: **a new area can silently break an existing area's
  locale routing.** Colliding tokens are dropped *symmetrically*, so both areas lose the name (`york`,
  `sheridan`, `clearview` today). Phase A scans for it; Phase F requires reading the **exclusion-list diff**.
- **Skills** (`layer1-onboard-area` / `-refresh` / `-census` / `-program-deepdive` + the deep-dive rubric) carry
  one-line pointers to §4A, the attribution protocol, and a corrected store-only check — the old one named
  `web/prompt/alpha_context_compact.txt`, which regenerate now deletes. Census gained the **batching** rule
  (one gate, one prefix-changing deploy — compounds [[warmer-cost-discipline]]).
- **Decision logged, not made:** removing the per-area counts from the COVERAGE INDEX would make local row adds
  slice-only — a structural narrowing of every future gate, at the price of its own one-time gate. On
  `notes/roadmap.md` parking lot.

Authoritative classification rules stay in the **`scripts/shard_classify.py` docstring** — the runbook points,
never restates. Memory [[store-only-vs-served-gate]] now carries the row-count rule too.

---

**(Historical) ⚠ OPEN DEBT (2026-08-10) — resolved above.** The runbook predated SHARDING and had to be updated before the next onboarding or region refresh. The sharded renderer landed store-only ([[retrieval-sharding-decision]]) and its classification rules are enforced by the pre-commit hook + CI *now*, so following §4 as written could produce rows REJECTED at commit time with a message the runbook never mentioned. Four hard items (separated cities are a hand-maintained map in `shard_classify.SEPARATED_CITY_SERVICE_AREA`; one service area per `local_on` row; cross-area interactions need allowlisting; a new area emits a new slice file that must be committed) + four advisory (compact-survival caveat now partly derived; multi-area resources render into core; the province stub needs the area model generalised; a refresh that changes `serves_municipalities`/`jurisdiction` MOVES a row between artifacts). Scheduled as **SESSION 3A** in `notes/next_session_swap_then_sharding.md`, deliberately after Session 3 so the gate-scope question was answered by measurement — **and the hoped-for answer was wrong**: onboarding still rewrites core, so its gate did *not* narrow; the refresh path's did.

**STATUS: M1 + M2 COMPLETE (2026-06-03).** Runbook iterated by validation-by-use to **v1.2**: Peel onboarded → folded lessons into v1.1 (two-tier modeling, split-is-a-default, per-city geography subdivision, alias-resolution §2.10, reuse-regional-bodies §2.11, access-method probe, compact-survival caveat) → Toronto + Halton onboarded → v1.2 added the disability-relevance scope rule (§2.12) after trimming three generic Toronto funds. All four MVP local units now live (Hamilton + Peel + Toronto + Halton). See [[mvp-local-launch-set]] (M2 COMPLETE) and [[disability-relevance-inclusion-rule]]. The runbook is now a proven, repeatable artifact for the remaining ~43 Ontario Service System Managers (10 big ones ≈ most of the population). Original M1 record below.

**(M1 record) M1 v1 COMPLETE (signed off 2026-06-02)** — `landscape_onboarding_runbook.md` at project root. The owner reviewed it and called it good. Decisions taken at draft time: new-local-area path written **in full**; new-province + refresh paths left as **stubs** (§7/§8); lives at **project root** (not notes/); validation step allows **inline spot-checks** but keeps **full golden-test runs gated** on owner go-ahead. Structure: §2 principles, §3 roles/tools, §4 invariant method (Phases A–H), §5 Definition of Done (six-test bar + depth checklist), §6 per-jurisdiction parameter block (Hamilton worked example), Appendix A storage binding (the only file-naming / storage-coupled section).

**Validation-by-use plan (owner's chosen approach):** treat v1 as a hypothesis. **Onboard PEEL first using the runbook**, then **review how the runbook performed as a guiding document** and fold improvements into a v1.1, **then onboard Toronto + Halton** with the improved version. All three (Peel + Toronto + Halton) to be onboarded in a **dedicated new session** (handoff prompt written 2026-06-02). This is M2.

The user wanted a runbook / operating document that makes explicit every step, what to look for, and the required checks to bring an existing or new part of the landscape (another local area, another province, or a refresh pass) to our desired depth *to the extent it exists in reality* ([[model-programs-full-depth]]). Motivation: each landscape pass so far (federal, provincial ON, Hamilton local) took several iterative discovery/verify/retry passes; he wants the method captured once so it isn't reconstructed from memory each time.

**Why:** repeatability — avoid re-deriving the method (six-test bar, three-kinds model, discovery→depth→verify sequencing, depth patterns, integrity discipline) on every new jurisdiction. Most raw material already exists but is scattered across notes/local_data_pilot_findings.md (has a "Generalization checklist for the next municipality"), notes/local_data_schema_decision.md, schema.md status sections, and memory. Work is consolidation, not invention.

**How to apply — two affirmed design constraints when we DO draft it:**
1. **Separate invariant method from per-jurisdiction parameters.** The portable core (six-test bar, three-kinds, depth patterns, "model to depth to the extent it exists", URL/integrity discipline) is the body; Ontario/Hamilton-specific bits (URL-authority allowlist, which sites WAF-block, the specific region systems a crosswalk resolves) go in an isolated per-jurisdiction "profile" section/template. Otherwise the doc reads universal but quietly bakes in Ontario assumptions.
2. **Quarantine storage mechanics into one isolated section.** The method is storage-agnostic; only a thin layer is CSV-coupled (authoring mechanics like CRLF/csv-module/round-trip, integrity *enforcement* via grep-script vs DB constraints, and "rebuild context" = run build script vs ingest/index). When we migrate CSV→DB (a format migration, not a model migration — schema.md's logical model is the durable contract), only that one section + the validation tail change. Goal: never redo the 80% that is hard-won domain judgment.

Open question for draft time: one document, or portable runbook + short per-jurisdiction profile template. Refresh mode (re-verifying an existing area on cadence) ties into the deferred per-field update-cadence/runbook item already in notes/mvp_build_plan.md Phase 3 and [[layer-one-freshness-commitment]].

## v1.15 (2026-09-14) — W1 close-out

139 items from `notes/w1_runbook_items.md` consolidated into one changelog entry (a)–(t) plus inline
`(v1.15)` edits in §2 (principles 13–14), §4A (budgets 120K/155K and 360K/400K; the split-by-area gate
rule), Phase A (designation ≠ counter; regions not derivable; the postal router; aliases vs the spine; First
Nations), Phase B (211 replaced by healthline family / three provincial registers / eSCRIBE / by-law-and-form
leg / OHT directories; the absence bar's grain rule; fifteen-plus blocked-200 variants; client rotation;
HTML comments; `tel:`; legal version segment; corroboration by backend; convergence as a counting claim),
Phase C (row-level rules; verification as editing; exclusions), C2 (30 cells; grain before cell), **new
Phase D2 — authoring to the served shape**, F (budgets, headroom), G (W1's gate read; paired probes;
canaries; ungated changes declared), and thirteen Definition-of-Done lines.
