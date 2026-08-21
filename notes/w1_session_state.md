# W1 — session state (resume anchor)

**Purpose: a stopped session resumes from THIS FILE plus `data/`, not from anyone's context.**
W0's finding 3 in miniature — work product left in a stopped session's context is gone, and
the Toronto retro nearly did the same work twice off a stale "what is left" line. So this file
is updated as things land, and **anything it claims is checked against `data/` before being
acted on.**

Last updated: 2026-08-21.

---

## Where the wave is

| step | state |
|---|---|
| **Step 0 — cross-surface check** | ✅ DONE + committed (`8199bb6`). Four joins in `validate_data.py`, `service_system_role` column, 6 negative probes in `regenerate_artifacts.sh`. Store-only (core + all slices byte-identical). |
| **Local prep** | ✅ DONE. `ssm_city` area shape + `AREA_NAME_ALIASES` (`c57ecc1`) · Ajax short-name exemption + step-0 findings (`2fa1a1c`) · paired-probe harness guard (`0e15398`) · finder/critic/axis briefs (`43fdad1` and before). |
| **South Simcoe home-care gap** | ✅ FIXED (`268670f`) — the one real defect step 0 surfaced. |
| **Phase A — geography** | ✅ RESEARCHED, all five areas, committed under `notes/w1_pool/<area>/00_phase_a.md`. ⏳ **NOT YET WRITTEN TO `data/geography_crosswalk.csv`.** |
| **Phase B — finders** | ⏳ Ottawa in flight (01 municipal · 02 211index · 04 provlocal · 05 news · 06 snowball, all Sonnet-5). NOT started: Ottawa 03/07/08–10; all of Durham, Waterloo, London, Niagara. |
| **Phase B2 — critics** | ⏳ not started (brief written) |
| **Phases C–H, grid, scenarios, gate, ship** | ⏳ not started |

## The gate is a STOP POINT and has not been requested

No paid run has been launched. **W1's gate cannot have a full arm** — compact measured at
**737,120 tokens** today and lands near 1.06M after five areas, past Sonnet's window. The
control is `--context-mode wave` with `--wave-areas` re-derived at run time.

## Facts a resuming session must not re-derive

1. **The ODSP-ES core encoding is DONE** (`1498e4e`, live in core twice). The W1 block calls it
   deferred; the block is stale.
2. **The manifest lists ONE area-name alias for W1** — `Middlesex` → london. Not "several".
3. **Exact token counts** (not the validator's high-erring estimate), after the south Simcoe fix:
   core 236,197 · simcoe **118,436** · hamilton 113,668 · york 97,047 · peel **86,063**
   (below the 90K warn — that amber is an estimator artifact) · halton 52,923 · toronto 50,926.
   Deepest prefix simcoe 354,633. **Simcoe's 1,564 tokens of real headroom is the wave's
   binding budget constraint**, and Durham shares `loc_dso_central_east` with it.
4. **The home-care router needs a full six-character postal code**, is **suffix-sensitive**, and
   **its table has errors** (two Brock towns misrouted; triangulate, do not accept).
5. **The `"Niagara"` placeholder token** in `NON_MUNICIPALITY_CATCHMENT_TOKENS` must become the
   twelve real municipality names when Niagara flips `covered`. X3 will fire until it does.
6. **`loc_cwsds_passport` already exists and its catchment omits Waterloo** — an EDIT, not a new
   row. Same shape likely elsewhere: check the CATCHMENT of a carried body, not just that we
   carry it.

## Time-critical, and it expires inside this wave

⚠ **Niagara's Voyago specialized-transit contract expires 2026-08-31 — ten days from now**, with
no extension notice found (Niagara Phase A). Every Niagara specialized-transit row must be
written so it **reads true in both windows** (v1.13 tense rule: "runs until 31 August 2026",
never "ended on 31 August 2026"), and the gate's hand read must include it.

## Open verification threads, carried not forgotten

- **Newbury's home-care region** (london): the router says Erie St. Clair for N0L 1Z0 — the only
  N0L code that does — while South West's own forms treat "London Middlesex" as one sub-area.
  Contradictory evidence, honestly flagged. One phone call closes it; the Phase A file names it.
- **Waterloo's rural home-care codes**: Linwood (N0B 2A0) and New Dundee (N0B 2E0) return South
  West while their neighbours stay Waterloo Wellington. True boundary or postal-centroid
  artifact — unresolved.
- **Ottawa's French-service legal shape**: the City owes French by its own by-law, provincial
  offices by statute. Do not conflate them downstream.
- **`05_news` (ottawa) stopped with two sub-agents still running.** Its files are on disk and
  partial. Re-check the disk and resume it rather than believing a "nothing returned" report —
  delegated work outlives the agent waiting for it.

## Method findings accumulate in ONE place

`notes/w1_runbook_items.md` — 17 items so far, landing as a single runbook version bump at
close-out. Do not make in-flight runbook edits.
