# Session 3 — locale-sharded context: SHIPPED. Summary for planning 3A and beyond

**Date:** 2026-08-11 · **Status:** live in production on askantonio.ca · **Gate spend:** $9.86
**Canonical detail:** `notes/retrieval_design.md` §10 · **Memory:** `retrieval-sharding-decision`,
`golden-suite-variance-floor`, `model-and-runtime-config`, `prompt-coverage-sync`

This is written for a planning pass on Session 3A. 3A was originally scoped as "teach the onboarding
runbook about sharding." The sharding change is broader than the runbook, so §4–§6 below set out
everything downstream that now behaves differently, and §7 lists what 3A should actually decide.

---

## 1. What shipped

The served system prompt is no longer one block. It is a **cascade of decreasing sharing**:

```
[ core                       cache breakpoint 1 — byte-identical for EVERY user ]
[ slice(s), canonical order                                                      ]
[ ...last slice              cache breakpoint 2 — shared by everyone in that area ]
[ conversation history                                                            ]
```

- **Seam:** `assembleSystemPrompt(areas: string[])` in `web/lib/context.ts`. Empty list → core only.
  Slices concatenate in `shard_classify.area_slugs()` order — order is load-bearing, because two
  conversations resolving to the same area set must produce byte-identical prefixes or the cache
  entries fragment silently while changing no answer.
- **Locale routing:** `web/lib/locale.ts`, matching a token table generated at build time by
  `scripts/build_locale_matcher.py` **from `geography_crosswalk` via `shard_classify`** — the same
  module that decides where a row *renders*, so the matcher and the classifier cannot disagree about
  what "Bramalea" means. Zero LLM calls, zero stored state: the area set is recomputed from the full
  conversation every request, and is monotone, so the slice is sticky without anything remembering it.
- **Harness:** `run_golden_tests.py --context-mode=full|sharded`, an explicit `area` per scenario
  (`"auto"` runs the production matcher), `--observe-wire` to check request shape at $0, and
  `scripts/diff_golden_arms.py` for the two-arm diff.
- **Observability:** `turns.areas` column records which slices rode along; `npm run verify:turns`
  reads the cache signature back out of Neon.

## 2. Measured numbers (real tokens off the wire — NOT chars/4)

| | tokens | share |
|---|---:|---:|
| full prefix (pre-sharding) | 358,101 | 1.00× |
| **core** | **235,650** | 0.658 |
| slice — peel | 13,431 | |
| slice — halton | 15,968 | |
| slice — toronto | 23,948 | |
| slice — simcoe | 24,879 | |
| slice — hamilton | 28,036 | |
| **warm per-area prefix** | **249K–264K** | **0.70–0.74×** |

Cold core write ≈ **$0.59** (was ≈$0.90 for the full prefix). Latency, total generation on
non-streaming calls: sharded 14.8s median / 18.3 p90 / 22.4 max vs full 14.3 / 20.7 / 26.3 — nothing
near the 60s route ceiling in either arm. **This is not TTFT and must never be quoted as TTFT**; a cold
358K prefill delivered its first token in <10s in production. Sharding is justified on cost,
generation headroom, and cold-write amortization.

**The production cascade, from the Neon rows** (this is the proof; source code cannot substitute):

```
#0  areas=core-only  cr=0        cw=235650   COLD — wrote the shared core
#1  areas=peel       cr=235650   cw=13431    locale landed; core read, ONLY the slice written
#2  areas=peel       cr=249081   cw=0        warm — 235,650 + 13,431 exactly
```

Turn 0 was the deliberately awkward case Session 1 never tested — cold prefix under a long four-part
question. It completed and wrote its row (an absent row is the signature of a turn killed by the 60s
ceiling). **Coldness is read from the row itself (`cw>0, cr=0`), never from deploy freshness** — cache
entries key on prefix bytes + model + API key and are shared across deployments.

## 3. Gate result

- **Recall: clean.** Every scenario whose slice was attached passes its local must-includes.
- **Proactivity: measured, no longer assumed.** §4.4 argued it was safe by construction; the canary
  hand-read confirms — #3 gained 2 program mentions with the CCC-as-DTC-independent beat and the RDSP
  two-income-tests catch both intact, #7 flat, #28 gained 3.
- **One real residual**, logged to F8: golden #29's tactful income ask fails sharded 3/5 samples and
  full-context 0/5 ("Tell me your family income…" vs "If you can tell me roughly your household
  income…"). No mechanism identified — behaviour blocks are byte-identical in core and compact, and the
  scenario runs core-only in *both* arms.

## 4. ⚠️ The finding that governs every future gate

`golden-suite-variance-floor`. Arm A re-sampled **against itself**, same context, four days apart, over
the 8 scenarios all runs covered:

```
A(banked) vs A(today)     12 mentions lost, 18 gained, 6/8 scenarios dropped something
A(banked) vs B(sharded)   11 mentions lost, 16 gained, 5/8 scenarios dropped something
```

**A churns more against itself than against the system under test.** The A re-sample also "regressed"
3 of those 8 scenarios — a higher rate than the sharded arm managed across all 49. The raw diff showed
7 regressions and 29 scenarios dropping a mention; after attribution, exactly **one** was real.

Consequences, now wired in:
1. Never attribute a regression from one sample per arm. `diff_golden_arms.py --resample` (control
   re-run) and `--b-resample` (treatment re-run) report what survives.
2. Read the failing **item**, not the pass/fail — that is what separated one finding from six artifacts.
3. Then read the **answer**, not the item. Most survivors were the pattern missing a word form the
   answer plainly used.
4. Program-mention diffs are a diagnostic, never a gate.

This applies to any future eval work — retrieval changes, prompt passes, model swaps.

## 5. What now behaves differently when ONBOARDING a new area

This is the part 3A was scoped for, and it is bigger than a runbook edit.

**5.1 The cost model inverted — this is the headline for planning.** Before, every onboarded area added
13–28K tokens to *every turn for every user, forever*. Now a new area adds a slice that only that area's
families ever read. **Serving cost is flat in coverage.** The old blocker on all-Ontario (~1.18M Sonnet
tokens, over the context window outright) is gone. Onboarding is now cheap to *serve*; it is still not
free to *ship* (see 5.2).

**5.2 An onboarding still rewrites the shared core, so it stays golden-gated.** Four enumerations render
into core and none into any slice: `alpha_context_core.txt:98` (§Scope counts), `:100` (the "six
onboarded local areas" list), `:1077` (the `geography_crosswalk (34 rows — …)` municipality list), and
`:1151-1156` (the COVERAGE INDEX, one line per area with its municipal counts). So onboarding invalidates
every user's cached prefix (one ~$0.59 cold core write) and changes served bytes for every family.
*Sharding narrowed the risk, not the gate.* The risk narrowing is real though — slices are provably
disjoint (`check_shard_reconstruction.py`), so an onboarding cannot alter another area's local data,
which supports gating on a **representative subset + the new area's scenarios**. Record that as a
judgement about risk, not a guarantee.

**5.3 Classification is now load-bearing and will block the build.** `scripts/shard_classify.py` decides
where every new row renders, and `validate_data.py` fails on anything it cannot classify:
- a local program whose `serves_municipalities` resolves to zero or >1 covered service area → failure;
- an interaction referencing local programs in **more than one** area must be added to
  `UNIVERSAL_INTERACTION_ALLOWLIST` — this is the cross-area-edge guard, and it is deliberate friction;
- `INTERACTION_CORE_OVERRIDES` for a rule that is province-wide in substance but mechanically looks
  single-area (1 today: `int_go_support_person_via_credential`);
- a local resource whose catchment spans >1 covered area renders into **core** (10 today) — recall-safe,
  but it grows the shared block, so it is a decision to make consciously rather than a default;
- a new area with **separated cities** needs a `SEPARATED_CITY_SERVICE_AREA` entry (Barrie/Orillia →
  Simcoe today). Any new county onboarding should check for this.

**5.4 A new area can silently BREAK an existing area's locale routing.** This is new and non-obvious.
Municipality and former-municipality names enter the matcher automatically — but **any token that
resolves to more than one area is dropped as ambiguous**, and that drop is symmetric. If a newly
onboarded area contains a municipality or neighbourhood name that an *existing* area already uses, both
areas lose that token. Today: `york` (York Region vs Toronto's former City of York), `sheridan`
(Mississauga vs Oakville), `clearview` (Simcoe township vs an Oakville neighbourhood). Also excluded:
43 risky bare forms (common words, personal names, better-known places elsewhere) — bare form only, so
"King City" and "Clearview Township" still route. `build_locale_matcher.py` **prints both exclusion
lists on every run**; onboarding must read them, and the runbook should say so.

**5.5 New golden scenarios must carry an `area` field.** A slug pins the slice deterministically (the
default — the gate wants the *correct* slice, not a test of the matcher); `None` = core only; `"auto"`
runs the production matcher. New locale fixtures should also go in `scripts/locale_fixtures.json`, which
`check_locale_parity.py` runs against **both** matcher implementations.

**5.6 Mechanics.** `sh scripts/regenerate_artifacts.sh` emits the new slice, syncs `web/prompt/`, builds
`locale_matcher.json`, and runs both `check_shard_reconstruction.py` and `check_locale_parity.py`. CI has
an untracked-artifact check so a new slice cannot be missing from the deploy while everything else stays
green. CI now installs web deps and compiles the real runtime matcher.

## 6. What now behaves differently when REFRESHING existing data — and here the gate DOES narrow

Measured on the build (edit → regenerate → diff → revert), not argued:

| change | core | slices | gate |
|---|---|---|---|
| **field edit** on an existing local row (`last_verified_date`, a URL, prose) | **byte-identical** | that area's slice only | **narrows structurally** to that area's scenarios |
| **add/remove** a local row | changes, in exactly 2 derived lines | that area's slice | core rewrite for everyone → full gate |
| any fed/prov row | changes (core by definition) | — | full gate |

**The rule is row-count, not workflow.** "Re-verify Hamilton" and "re-verify Hamilton and retire two dead
programs" now have genuinely different costs and different gates. The two core lines a row add touches are
`programs (N rows)` and that area's COVERAGE INDEX count — both derived. This belongs in the
`layer1-refresh` skill, not only in the onboarding runbook.

## 7. Suggested scope for 3A (docs-only, no paid runs)

1. **`landscape_onboarding_runbook.md`** — clears the OPEN DEBT flagged in memory
   `landscape-onboarding-runbook-plan`. Fold in §5.2–§5.6.
2. **`layer1-refresh` skill** — the §6 row-count rule. This is the biggest *new* affordance sharding
   bought and it is currently written nowhere the skill will see.
3. **`layer1-onboard-area` skill** — the classification failure modes (§5.3) and the matcher-collision
   review step (§5.4), which is a genuinely new onboarding task with no home yet.
4. **`layer1-census` skill** — adding programs to an *existing* area is a row add → core rewrite → full
   gate. Batch census additions rather than shipping them one at a time (compounds with the existing
   `warmer-cost-discipline` rule about batching prefix-changing deploys).
5. **Gate-scope policy** — write down the representative-subset judgement for onboarding (§5.2) and the
   structural narrowing for field-only refreshes (§6), so the next gate decision is not re-litigated.
6. **Attribution protocol** (§4) — any skill that runs or reads a golden gate should point at
   `golden-suite-variance-floor` and the `--resample` flags. This is the one item that is *not*
   sharding-specific and matters most broadly.
7. **Open question worth a decision, not just documentation:** should the per-area counts come out of
   the COVERAGE INDEX? They are the only reason a row add rewrites core. The area *list* cannot leave
   (the model needs it to answer "do you cover Ottawa?"), but "17 municipal programs, 24 local
   organizations" is decoration. Removing it would make row adds slice-only too — a structural
   narrowing of the census/onboarding gate. It is a served-bytes change, so it needs its own gate once.

## 8. Standing constraints inherited by any future context work

- **The cascade invariant:** sharing decreases outward — core (everyone) → slice (per area) → profile
  (per user, Layer 2) → conversation. **Per-user data goes AFTER the shared blocks, never inside them.**
  One per-user byte ahead of a breakpoint turns a shared cache entry into a per-user one and reinstates
  the economics that killed per-query retrieval.
- **Revisit triggers:** per-query retrieval reopens if a slice outgrows ~50K tokens (largest is 28,036)
  or per-query assembly stops being cache-shareable. Agentic index+fetch reopens when **core** outgrows
  ~300K (235,650 today) — i.e. when fed/prov depth, not geography, becomes the growth axis.
- **Layer 2:** the seam already takes a slice *set*. Tool schemas must be stable-first (tools render
  before system; a tool-set change invalidates every entry org-wide). Sonnet 5 has no mid-conversation
  `system` role. The profile stays ~1K distilled facts; uploaded documents are conversation-tail content.
- **`/api/warm` warms core only**, deliberately. If it is ever taught to warm slices it must go through
  `assembleSystemPrompt()` or it writes an entry real turns never read.
- **Reading Neon usage after sharding:** a warm turn reads 249K–264K, not 358K (a row showing ~358,101 is
  pre-sharding), and a `cache_write` on a warm turn is now *correct* — it is the signature of a locale
  landing mid-conversation, not an alarm.
