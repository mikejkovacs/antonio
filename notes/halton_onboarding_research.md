# Halton Region — onboarding record (M2 final area)

**Date:** 2026-06-03
**Status:** ✅ POPULATED 2026-06-03 (signed off; Phases A–H complete). Discovery via a 3-agent
fan-out (regional / per-city transit+rec / DD providers) with the disability-relevance rule
applied from the start. Two-tier region; reuses the Central West bodies from Peel per §2.11.

## What shipped
- **geography_crosswalk: +4 rows** (Oakville, Burlington, Milton, Halton Hills) — each
  lower-tier → Region of Halton; home care = Mississauga Halton for all four (no per-city split,
  unlike Peel/Toronto); DSO = Central West; CTC = ErinoakKids; boards = Halton DSB / Halton
  Catholic DSB / CS Viamonde / CSC MonAvenir.
- **programs: +10** → 79 total.
  - Regional (2): **SPLIT** transit-fare subsidy (high; OW/ODSP bypass), **HATCH** RGI housing
    (high; accessible-unit stream).
  - Per-city specialized transit (4): Oakville care-A-van (FREE since May 2025), Burlington
    Specialized Transit, Milton access+, Halton Hills ActiVan — all disability/functional gate.
  - Per-city recreation fee assistance (4): Oakville Recreation Connection ($400), Burlington
    (% discount), Milton ($300), Halton Hills (50% off) — all medium.
- **local_resources: +5 new** (CL Burlington, CL Oakville, CL North Halton, Halton Community
  Legal Services, Region of Halton Social & Community Services) + **3 reuse rows extended**
  (DSOCWR, ErinoakKids, CWSDS — serves_municipalities extended to the Halton towns per §2.11,
  NOT re-authored).
- **program_interactions: +2** — SPLIT OW/ODSP bypass; the Halton recreation-referral OW/ODSP
  bypass feeding the 4 municipal rec programs (a regional referral mechanism, not a standalone
  program — modeled as an interaction).
- **program_requirement_evidence: +19 joins** — all reuse existing requirements/evidence (0 minted).
- **build_alpha_context.py**: counts + Halton added to covered areas + a note that the
  region/city split is NOT uniform (Peel pulls transit up; Halton leaves it at the city).
  Contexts rebuilt: compact ~138K, full ~190K tokens. Voice untouched.

## The Halton wrinkle (vs Peel) — confirms the runbook "split is a default, not a law"
In **Peel**, specialized transit + the fare subsidy are REGIONAL. In **Halton**, specialized
transit stays at the **lower-tier city** (4 separate services), and only the **SPLIT** fare
subsidy + the recreation-referral bypass are regional. Same two-tier structure, opposite split.

## Corrections the fan-out caught
- **SPLIT is NOT seniors-only** — low-income students/adults/seniors + explicit OW/ODSP category;
  working-age people with disabilities qualify. (The seniors-only worry was unfounded.)
- **"Recreation Referral funding" is a regional referral mechanism, not a standalone program** —
  modeled as int_halton_odsp_ow_rec_referral against the 4 municipal rec programs.
- **Oakville/Burlington/Milton share ONE specialized-transit application** (run by Oakville
  Transit); Halton Hills ActiVan is separate (age-OR-disability gate).
- **Reena and "ARC Industries" do not serve Halton** — excluded. **Kerry's Place** serves Halton
  via its Central Region but has no Halton office — not added (Autism Ontario provincial covers).
- Burlington transit lives on **burlington.ca**, not burlingtontransit.ca (which 302s to a broken path).

## Carry-forward re-verify list (Phase H)
- **Milton access+ and ActiVan base fares** — not published on their pages; confirm by phone/fares sub-page.
- **CL Burlington postal code** — site shows L7M 1A1 vs 1A3; re-confirm.
- **LICO/income thresholds** on the 4 rec programs + SPLIT value-by-municipality — re-verify annually
  (Milton moved to 100% low-income transit subsidy in 2025).
- **oakcl.org/contact and kerrysplace.org return 403 to bots** (live for humans; addresses verified
  via the Halton 211 registry) — use Chrome MCP if a live re-check is needed.

## Access method (probe result)
WebFetch worked for halton.ca + all four municipal sites (oakville.ca/oakvilletransit.ca,
burlington.ca, milton.ca, haltonhills.ca) and the provider sites — no Chrome MCP needed. Guessed
transit URLs 404'd; canonical paths came from search then verified 200.
</content>
