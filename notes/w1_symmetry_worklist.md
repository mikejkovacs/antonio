# W1 symmetry worklist — every (area × service system) cell

Generated 2026-08-21 by joining `geography_crosswalk` against the `service_system_role`-tagged
rows in `local_resources`. Re-derive with the X3 output of `python3 scripts/validate_data.py`.

**21 cells. Every one is currently `— NONE —`:** no role-tagged body serves any municipality in
the five W1 areas, for any of the four service systems. That is expected — the areas carry
geography and no local tier yet — but it is the work that has to land before any of them ships,
because these four questions ("who runs Ontario Works / developmental services / home care /
children's treatment here") are the ones a family asks first.

## Cells that EXTEND an existing body (cheaper, and the runbook's stated preference)

| area | system | crosswalk value | existing body |
|---|---|---|---|
| durham | dso_region | Central East Region (DSO CER, operated by YSSN) | `loc_dso_central_east` |
| waterloo | dso_region | Central West Region (DSOCWR) | `loc_dsocwr` |
| niagara | dso_region | Hamilton Niagara Region (DSOHNR) | `loc_dsohnr` |
| niagara | oh_athome_region | Hamilton Niagara Haldimand Brant (HNHB) | `loc_oh_athome_hnhb` |

These four are unusually well-signposted — three of the bodies carry the region in their own
name. **That is a reason to check them, not a reason to skip checking.** Runbook v1.14: catchment
fixes are per-row verdicts, never a sweep, because a fix can over-claim exactly as the original
under-claimed. Each needs first-party evidence that the body's catchment includes the specific
municipalities, not an inference from its title.

## Cells that need a NEW body row

| area | system | crosswalk value |
|---|---|---|
| ottawa | cmsm · dso_region · oh_athome_region · ctc_name | City of Ottawa · Eastern Region (DSOER) · Champlain · CHEO |
| durham | cmsm · oh_athome_region · ctc_name | Region of Durham · Central East · Grandview Kids |
| waterloo | cmsm · ctc_name | Region of Waterloo · KidsAbility |
| london | cmsm · dso_region · oh_athome_region · ctc_name | City of London · South West (DSO SWR, operated by CSCN) · South West · TVCC |
| niagara | cmsm · ctc_name | Niagara Region · Niagara Children's Centre |

## ⚠ Two areas do NOT have a uniform home-care region

This is a structural finding, not a data-entry gap, and it will produce a wrong answer if it is
flattened:

- **london** — `South West` **and** `Erie St. Clair`
- **waterloo** — `Waterloo Wellington` **and** `South West`

An area whose OH atHome region is not uniform cannot be served by one body row with the area's
whole municipality list. Precedent: Simcoe's NSM/Central split, and the W1 fix that extended
`loc_oh_athome_york` into three South Simcoe municipalities on postal-router evidence — where
the boundary was measured **not clean** (Rosemont → Central West, Lisle → NSM). Expect the same
here and resolve it per municipality, from the OH atHome postal router, not from a map.

## Also queued

- **Hamilton has no `cmsm` body row** (method item 122) — the only asymmetry in a *covered*
  area. Not a service failure; a genuine gap in the "point at a body" answer.

## Gate consequence

Every item here is a served change — new `local_resources` rows, or `serves_municipalities`
edits, which are reclassifying. **Full gate.** Batch them into the wave's single deploy rather
than paying per fix.
