# The coverage grid — every cell dispositioned, or it isn't done

**Built 2026-08-12 (E0b), derived from the six areas already onboarded.** The machine-readable
grid is `scripts/fixtures/coverage_grid.json`; the decisions live in
`notes/coverage_grid_dispositions.csv`; the audit is `scripts/audit_coverage_symmetry.py`.

## Why this exists

"We looked and found nothing" and "we didn't look" produce the same output — an empty cell — and the
sprint has 41 areas in which to confuse them. The grid makes the difference recordable:

> **Every cell is either a ROW, or a VERIFIED ABSENCE with a source and a date.**
> *"No municipal recreation subsidy in Wellesley; the Township routes residents to Jumpstart —
> township recreation page, read 2026-09-02."*

A blank cell is not a finding. It is unfinished work.

## The 28 cells

Read them out of `scripts/fixtures/coverage_grid.json` — that file is the source, so it cannot drift
from what the audit enforces. They group as:

| Group | Cells |
|---|---|
| Income & discretionary assistance | discretionary health benefits · housing-stability fund · property-tax relief · COHB local admin · residential care subsidy |
| Housing | RGI housing registry · home-accessibility repair grant · snow/yard assistance |
| Transit | specialized transit · support-person card · low-income fare discount |
| Recreation | recreation fee subsidy · adapted/inclusive programming · camp subsidy |
| Health & personal support | public-health dental · homemaking |
| Access & mobility | municipal accessible parking |
| Intake & routing bodies | DSO office · Passport agency · CTC · Ontario Health atHome branch · SmartStart/child access · 211 · the CMSM's own social-services office |
| Advocacy & legal | community legal clinic |
| Providers | developmental-services agency · respite provider · family hub |

**`expected_tier` is the thing that catches two-tier areas.** A cell marked `municipal` needs a
disposition **per lower-tier municipality**, not one for the region — the Halton and York records are
the proof: recreation fee assistance is a *different programme in every town*, and Peel and Halton
invert which services sit regional vs municipal (`notes/region_structure_audit.md` §6). A single
"Halton has recreation fee assistance" would have hidden three of the four towns.

## How to disposition

Append to `notes/coverage_grid_dispositions.csv`:

```csv
area,cell,disposition,source,date,note
waterloo,snow_or_yard_assistance,verified-absence,https://www.waterloo.ca/en/living/snow-removal.aspx,2026-09-02,City runs a volunteer-matching list only; no subsidy. Confirmed by phone 2026-09-02.
london,camp_subsidy,not-applicable,,2026-09-02,Camp subsidy is delivered through the recreation fee subsidy row; not a separate programme.
```

- **`row`** — a row exists but the detector's keywords don't see it. Still needs a source; it is a
  human override of a mechanical check, and unsourced overrides are how a grid becomes decoration.
- **`verified-absence`** — you looked, at a named source, on a named date, and it is not there. The
  note should say *where the need routes instead* when you know: that is an answer the model can give.
- **`not-applicable`** — the cell cannot exist in this area's structure (a single-tier area has no
  per-municipality tier). Explain why.

## The audit

```bash
python3 scripts/audit_coverage_symmetry.py --areas london,ottawa
python3 scripts/audit_coverage_symmetry.py --strict      # a wave close-out gate
```

It flags any cell filled in **k or more** covered areas (default: a majority, minimum 3) that a given
area has neither filled nor dispositioned. It never writes and it never decides. `--strict` exits 1
so a wave cannot close with an open flag.

**Run it against the six built areas today and it flags 11 cells** — Toronto and Halton have no
home-accessibility repair grant, York no discretionary health benefits and no public-health dental,
Simcoe no housing-stability fund, no property-tax relief and no low-income transit fare, Peel no
support-person transit card, Hamilton no 211 body, Halton and Simcoe no adapted recreation. Those are
not bugs in the tool; they are **the retro passes' seed work list**, and each one is a row or a
verified absence we have never written down.

## What the grid is not

It is not a completeness proof. It is derived from six areas, so it encodes what *those six* taught
us; a wave that finds a real cell the grid lacks should **add the cell to
`scripts/fixtures/coverage_grid.json` and disposition it across the incumbents**, which is the audit
working as intended rather than a nuisance. It is also not a quality bar: a cell can be filled by a
badly-modelled row. The six-test bar and the deep-dive rubric are what judge a row; the grid only
judges whether anybody looked.
