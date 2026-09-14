# W2 — Windsor: session state (the resume anchor)

**Started 2026-09-14** immediately after W1's close-out. Job: onboard the City of Windsor service
area (9 municipalities, 422,860 people) end-to-end to the six-test bar, gate, ship — the last of
the 12 areas, taking coverage to 76.1% of Ontario. Method: `landscape_onboarding_runbook.md`
**v1.15**; briefs: `notes/w1_pool/00_*.md` + `notes/w2_pool/00_w2_addendum.md` (the addendum wins).

## Owner decisions carried in (2026-09-14)

1. **The W1 leftovers ship UNGATED and W2's gate covers them** — Hamilton's CMSM body, the City
   of London OW body, the Nations' TVCC/CSCN catchment verdicts (deploy `80850d2`) — on top of
   the ungated cap lift (`1c79140`). **W2's gate B (six covered areas + W1's five) is the gate
   for all of it; read it as one.**
2. **No retro pass.** The manifest's "W2 — retro area: Hamilton" line predates W0, which retro'd
   all six covered areas (Hamilton converged, 2026-08-20). The SESSION W2 block carries no retro
   step. Hamilton's one W0 leftover (its CMSM body) shipped 2026-09-14 in `80850d2`.
3. Stop points: the paid gate (with a spend estimate), the production push, a judgment fork.

## Phase status

| phase | state |
|---|---|
| A — geography (incl. Caldwell / Walpole Island First Nations check) | ⏳ agent running |
| B — finder passes (01 municipal · 03 cmsm · 04 provlocal · 05 news · 06 snowball · 07 browser · 08/09/10 axes; NO 211) | queued behind A |
| B pass 2 (gapfill · angles · index-snowball) | — |
| register freeze → Fable critic (≤2 shippable finds) | — |
| C — verification (spine-first subset; SHIP-WITH-CORRECTION) | — |
| C2 — grid (30 cells via `w1_grid_worklist.py --pool-dir notes/w2_pool`) | — |
| D/D2 — authoring to the served shape; merge | — |
| scenarios (≥2, paired probes) + locale fixtures | — |
| symmetry audit · regenerate · measure (prefix headroom) | — |
| GATE (stop point) — expect a split: A = windsor alone; B = the ten covered areas — check that B's control fits the window at measured sizes | — |
| SHIP (stop point) → wire check → close-out → E2 go-ahead written into the plan | — |

## Things this wave must not lose
- The extractor runs with `--pool-dir notes/w2_pool`; every finder runs it on its own output.
- London's prefix headroom is 17.5K real; Windsor is the same shape at nine municipalities —
  project in ROWS through the renderer before authoring, and report headroom, not slice size.
- Gate B's control at eleven covered areas will NOT fit 1M — derive the split at measured sizes.
