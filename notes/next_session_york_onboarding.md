# Next session — onboard York Region (5th local area) into Layer 1

*Copy this **entire document** and paste it as your first message in a fresh session — that's the whole
prompt, nothing else needed. The new session auto-loads memory on top of these instructions.*

---

## Goal
Add **York Region** as the **5th local-tier area** in Layer 1, to the **same depth as Hamilton/Peel**,
using the existing onboarding runbook. The current four are **Hamilton · Peel · Toronto · Halton**;
York makes five.

**Why now:** we have **beta users in York** — **Leah B.** (son Neil, Batten disease; got a York Region
*service navigator* + Ontario Health atHome PSWs/Special Services; uses the *PAL — Parent Advocacy Link*
group) and **Sophie P.** (York Region school board; flagged the *Children's Treatment Network* and
*Partners for Planning*). Onboarding York lets those users get real local answers.

## Read first (load the method + context)
- **`landscape_onboarding_runbook.md`** — THE method. Follow **§4 (Phases A–H)**, **§6 parameter block**
  (use the **Peel/Halton worked examples** as the two-tier template), **§5 Definition of Done**, and
  **Appendix A** (storage binding + the build/sync/validate pipeline + storage conventions). Note the
  **Phase G "expected `amount_url` warning" note** (added 2026-06-15) and the **compact-survival caveat**.
- **Memory** (auto-loads): especially [[mvp-local-launch-set]] (the York block + two-tier labor shape +
  the MyCommunityHub provider cross-reference method), [[cmsm-city-program-split]], [[region-structure-audit]]
  (multi-axis crosswalk + `administering_tier`), [[landscape-onboarding-runbook-plan]],
  [[model-programs-full-depth]], [[disability-relevance-inclusion-rule]], [[v1-population-bounds]],
  [[layer-one-freshness-commitment]], [[chrome-mcp-for-canada-ca]] (Canada.ca needs the Chrome MCP).
- The Leah B. + Sophie P. call notes in `notes/user_feedback/` (real York providers/resources to confirm).

## What's specific about York (a head start — but VERIFY everything against source)
- **York is two-tier** (Regional Municipality of York = upper-tier CMSM/DSSAB) with **9 lower-tier
  municipalities**: Vaughan, Markham, Richmond Hill, Newmarket, Aurora, King, East Gwillimbury,
  Georgina, Whitchurch-Stouffville. So it follows the **Peel/Halton two-tier method**, not Toronto's
  single-tier sweep.
- **Specialized transit is REGIONAL in York** — **York Region Transit (YRT)** runs conventional transit
  and **Mobility Plus** (accessible/specialized door-to-door). This is the **Peel pattern** (TransHelp
  regional), *opposite* Halton (where specialized transit sits at the city). Confirm whether the fare
  subsidy / recreation-fee assistance is regional or municipal (York's exact split needs discovery).
- **Regional bodies are DIFFERENT from the Central-West set** — ErinoakKids / DSOCWR serve Peel+Halton,
  **NOT York**, so there's **little reuse**: York needs fresh regional-body discovery. Resolve York's
  **DSO region office** (DSO has 9 regions — York is likely **Central East**; verify) and capture
  **Children's Treatment Network (CTN — York/Simcoe)** which Sophie named.
- **Geography (Phase A first):** add York's municipalities to `geography_crosswalk.csv` with their
  overlapping region memberships (CMSM = Regional Municipality of York; Ontario Health region — likely
  **Central**; DSO region; etc.), former-municipality aliases, and the **two-tier bridge** ("the Region
  of York, which Markham is part of"). Per the region-structure audit, the crosswalk resolves each
  municipality into the non-coincident region systems.

## The pipeline (Appendix A — don't skip; this is how it reaches the live app)
1. Author rows in the `data/` CSVs (programs / local_resources / geography_crosswalk / interactions /
   requirements / evidence / joins). **Match each file's line-ending convention** (the data CSVs are
   **CRLF**; geography_crosswalk is LF — detect per file). Use a **guarded one-off append script**
   (csv module + abort-if-already-present), then **delete it** — CSVs are the source of truth.
2. **`python3 scripts/build_views.py`** — validates referential integrity. *The "missing `amount_url`"
   warnings are EXPECTED for programs with no standalone amount page — do NOT fake-populate (see the
   Phase G note).* Fix any **new** referential errors that mention York rows.
3. **Rebuild + sync the runtime context:** `python3 scripts/build_alpha_context.py --mode=full >
   alpha_context_full.txt` and `--mode=compact > alpha_context_compact.txt`, then **`node
   web/scripts/sync-prompt.mjs`** (copies the root compact into `web/prompt/` — the only file Vercel
   ships). **Grep the compact** to confirm the York slice + any behavior that depends on it actually
   appears. Commit all regenerated artifacts.
4. **Validation run = GATED.** The golden-suite run needs **explicit owner go-ahead** — do not launch it.
   Inline spot-checks are fine.

## Definition of done
- York onboarded to **Hamilton/Peel depth** (the six-test quality bar; depth checklist per Kind-1
  program; every row carries `confidence` + `last_verified_date`).
- Crosswalk carries the **two-tier user-facing bridge** (never answer a Markham user with a bare "York").
- Artifacts rebuilt + web copy synced + committed; clean `build_views` (no new errors).
- **Update [[mvp-local-launch-set]]** to record York DONE (local footprint = 5 units).
- Consider a quick **MyCommunityHub** provider cross-reference for York (per the launch-set memory).
- Commit meaningful chunks; **push when done**; pause before the gated golden run.

## Standing rules
Ontario-only, care receiver ≤65 ([[v1-population-bounds]]); disability-relevance inclusion rule (no
generic low-income rows without a disability hook); caregiver-warm tone + the [[tone-language-habits]]
do-not-use list for any copy; commit-by-default. Do not touch the v0.7 voice prompt.
