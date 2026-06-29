# Plan — Coverage-prose hardening (kill the served-context drift class)

**Created:** 2026-06-26 (after the County of Simcoe onboarding surfaced the York omission + 7 other
hand-written area/count spots). **Owner-requested.** Memory: [[prompt-coverage-sync]].

> **✅ STATUS 2026-06-26 — TINY + SMALL + MEDIUM all SHIPPED to main.** TINY = data-derived runtime header
> (3e408ff). SMALL = changelog stripped from served via sentinel + `read_served_prompt()` (957b409;
> golden-gated 32/44, zero content regressions, $13.05). MEDIUM = renderer enumerations computed from
> `_area_groups` (153c130; cosmetic delta → owner-approved gate-free). Only the FUTURE item (inject the
> `## Scope` counts/area list) remains deferred.

## The problem in one line
Facts that already live in `data/` (the onboarded **area list** and the program/interaction/resource
**counts**) are *also* hand-typed into prose in ~8 places across `alpha_system_prompt.md` and the
`build_alpha_context.py` schema summary. Every onboarding must update all of them; a miss is **silent** and
ships a self-contradicting prefix that degrades answers (the v0.7.4 "Hamilton-only" drift; the York omission
in the renderer's "Covered local areas" line; line 13's "Schema target" missed during the Simcoe sync; the
runtime-header line — all real).

## The principle (the ladder, best → worst)
1. **Inject from data** (computed at render time) → *cannot* drift. Best. (Counts already do this via
   `_row_count`; the runtime header now does via `_local_area_list`.)
2. **Guard the hand-written spot** (`check_coverage_sync.py`) → drift becomes a hard CI failure, not a silent
   ship. Backstop for genuinely-authored prose.
3. **Manual vigilance** → what burned us twice. Eliminate.

Goal: move every *data-derived* prose fact from rung 3 → rung 1, leaving the guard (rung 2) as a thin backstop
for the genuinely-authored prose (voice, the two-tier reasoning paragraphs) that can't be computed.

## Current state (what's already done, 2026-06-26)
- ✅ `scripts/check_coverage_sync.py` — guards 6 hand-written enumeration blocks + the live Scope counts;
  wired into `regenerate_artifacts.sh` (final step) + CI (`validate` job).
- ✅ Counts are data-injected in the schema summary (`_row_count`, since 2026-06-23).
- ✅ Runtime header (full+compact) data-injected via `_local_area_list()` (the "tiny fix", commit `3e408ff`).
- ✅ Line 13 `Schema target` + all 6 guarded blocks now list 6 areas.

## Remaining hand-written served surface (what this plan removes)
| # | Location | Fact | Rung today | Target |
|---|---|---|---|---|
| A | `alpha_system_prompt.md` lines 1–16 (Version changelog + Coverage-sync note + Schema-target) | stale counts ("127 programs / 82 local resources"), the literal "Hamilton is the only municipality covered" | **served, rung 3** | **strip from served** (SMALL) |
| B | `build_alpha_context.py` schema summary: `LOCAL TIER (...)` header, the `geography_crosswalk (...)` municipality list, the `Covered local areas:` line | the area list + per-region municipality breakdown | rung 2 (guarded) | **inject from data → rung 1** (MEDIUM) |
| C | `alpha_system_prompt.md` `## Scope`: the count sentence + the "onboarded local areas" list | counts + area list | rung 2 (guarded) | (FUTURE) inject; needs the renderer to template a static file |

---

## SMALL — strip the Version changelog from the served context
**Why:** the renderer embeds the WHOLE `alpha_system_prompt.md`, so the human-only Version changelog (lines
1–16) is served — carrying old counts and the "Hamilton is the only municipality covered" sentence into the
prefix, contradicting the correct live `## Scope`. Git already stores version history; the model doesn't need it.

**Design (sentinel slice):**
- Insert an explicit sentinel line in `alpha_system_prompt.md` immediately before `## Identity` (line 18), e.g.
  `<!-- SERVED-PROMPT-START -->`.
- Add `read_served_prompt()` in `build_alpha_context.py`: read the file; if the sentinel is present, return
  everything from the sentinel onward (drop the meta header); if absent, return the whole file **and `log`/warn**
  (safe fallback — never silently strip operative content).
- Replace the two `read_file(ROOT / "alpha_system_prompt.md")` calls (in `build_full`, `build_compact`) with
  `read_served_prompt()`.
- The meta block (title, Version changelog, Coverage-sync note, Schema-target, Status) stays in the file for
  humans — it just stops being embedded.

**Guard interaction:** after the strip, line 13 `**Schema target:**` is no longer served → **remove it from
`AREA_BLOCKS`** in `check_coverage_sync.py` (it doesn't need maintaining). The `## Scope` count + area checks
stay (still served, still below the sentinel).

**Exact targets:** `alpha_system_prompt.md` (add sentinel @ ~line 17); `scripts/build_alpha_context.py`
(`read_served_prompt()` + 2 call sites @ ~423, ~492); `scripts/check_coverage_sync.py` (drop the Schema-target
block).

**Gate:** SERVED change (removes ~16 lines from the prefix). The *operative* body is byte-identical, so expect
zero behavior change — but it IS a prefix change, so **1 owner-approved golden run** (affected-subset → full).
Sanity grep before the run: `## Scope` + the role line + the Rule-6 grounding text still present in compact;
the stale "127 programs" / "Hamilton is the only municipality covered" strings **absent** from compact.

**Effort:** ~30–45 min code + 1 golden run. **Risk:** low (sentinel fallback + grep + golden run cover it).
**Acceptance:** compact no longer contains the changelog; `## Scope` intact; guard green; golden run shows no
content regression (honest-tic/floor noise excepted, as always).

---

## MEDIUM — inject the renderer's area enumerations from data
**Why:** the schema-summary prose hand-types the area names in 3 spots (the `LOCAL TIER (...)` header, the
`geography_crosswalk (...)` municipality list, the `Covered local areas:` line). This is exactly where the York
omission lived. Compute them instead → they can't drift, and the guard's renderer-side blocks become redundant.

**Design (extend the existing helpers):**
- `_local_area_list()` already exists → use it for the `LOCAL TIER (...)` header and the `Covered local areas:`
  line (short tokens: "Hamilton, Toronto, Peel, Halton, York, Simcoe").
- Add `_local_area_breakdown()`: group `geography_crosswalk` by `upper_tier` (single-tier = its own group),
  rendering "Hamilton; Toronto; the Region of Peel (Mississauga, Brampton, Caledon); the Region of Halton (…);
  the Regional Municipality of York (…); the County of Simcoe (Wasaga Beach, …)" — for the geography_crosswalk
  description block. Preserve the *current rendered wording* as closely as possible so the served output is
  unchanged (or trivially so).
- `.format()`/f-string these into `schema_compact_summary()` (and the full-mode equivalent) where the literals
  are today.

**Consolidation:** `check_coverage_sync.py` currently has its own `_area_token`. Point it at the renderer's
`_local_area_list()` (single source of area-derivation) — import it, or move the helper to a tiny shared util
(`scripts/_layer1_common.py`). Then **drop the 3 renderer-side blocks from `AREA_BLOCKS`** (now computed,
can't drift); the guard keeps only the `alpha_system_prompt.md` blocks + counts.

**Exact targets:** `scripts/build_alpha_context.py` (`_local_area_breakdown()` + 3 enumeration sites in
`schema_compact_summary` / schema_full); `scripts/check_coverage_sync.py` (import shared helper, trim blocks).

**Gate:** AIM FOR OUTPUT-PRESERVING — if the computed text renders byte-identical to today's hand-typed text,
the served prefix is unchanged → **no golden run needed** (verify via `git diff` on the compact showing only
source changed, output identical). If the breakdown wording shifts at all, treat as a served change → 1 golden
run. The two-tier *reasoning* paragraphs are genuinely authored and are **left alone** (the guard never checked
them for completeness — they're contrastive, not enumerations).

**Effort:** ~1–2 hrs code (the breakdown helper + output-preserving formatting is the fiddly part) + maybe 1
golden run. **Risk:** medium — get the breakdown formatting to match so the model sees no change.
**Acceptance:** the 3 renderer enumerations are computed; `git diff` on `alpha_context_compact.txt` is empty
(or trivial + golden-clean); guard simplified; onboarding a new region updates ONLY the CSV for these spots.

---

## FUTURE (noted, not scheduled) — inject the `## Scope` counts/area list too
`alpha_system_prompt.md` is read verbatim, so its `## Scope` counts can't be templated in place. Two paths:
(i) move the count/area sentence into the renderer's templated schema summary, leaving the static file
count-free; or (ii) add `{{PLACEHOLDER}}` tokens the renderer fills. Path (i) is cleaner. After this, the guard's
count-check is also redundant and the hand-written served surface for *data facts* is ~zero. Defer until the
SMALL+MEDIUM land and prove the pattern.

---

## Execution plan (sequenced, gate-batched)
1. **SMALL** (changelog strip) — implement + sanity-grep, then **batch its golden run with the next gated change**
   (don't spend a run on it alone). Owner-approved.
2. **MEDIUM** (inject renderer enumerations) — implement output-preserving; if `git diff` on the compact is
   empty, **ships gate-free**; else fold into the same batched golden run as SMALL.
3. **Consolidate** the area-derivation helper (one source) + trim `AREA_BLOCKS` to only the still-hand-written
   spots. Update [[prompt-coverage-sync]] memory: surface reduced to ~rung-1, guard is now a thin backstop.
4. **FUTURE** — revisit the `## Scope` injection once 1–2 are proven.

**Batching note:** SMALL is the only piece needing a dedicated-ish golden run; MEDIUM aims to be output-preserving
(gate-free). So the whole hardening can land on **one** owner-approved golden run if MEDIUM's output drifts, or
**zero extra runs** if MEDIUM stays byte-identical and SMALL rides the next unrelated gated change. Keep the
cache **warmer OFF** unless a push window is open ([[warmer-cost-discipline]]).
</content>
