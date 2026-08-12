# Evidence dossier — template

**One per area, per wave.** Copy to `notes/dossiers/<area-slug>.md` and fill as you go, not at the
end. Committed with the wave. The dossier is what makes "comprehensive" a claim with receipts rather
than an assertion — and it is the input E2 builds the refresh capacity model from, so the timings
and the fetchability notes are not busywork.

---

# ‹Area short name› — evidence dossier

**Wave:** W‹n› · **Slug:** `‹slug›` · **SSM:** ‹official name› (‹CMSM|DSSAB›) ·
**Population:** ‹2021› · **Onboarded:** ‹date› · **Researcher:** ‹session/agent›

## 1. Geography resolved (Phase A)

| Municipality | Type | Upper tier / SSM | Separated-city flag | Former names carried |
|---|---|---|---|---|
| | | | | |

- **Area-name aliases carried:** ‹the geographic-area names from the manifest, e.g. "Middlesex"›
- **Matcher rebuild — exclusion-list diff:** ‹tokens newly ambiguous, each dispositioned per the
  collision policy in `notes/ontario_expansion_plan.md`; "none" is a valid answer and should say so›
- **Non-coincident geographies:** DSO region ‹› · Ontario Health atHome branch ‹› · CTC ‹› ·
  Passport agency ‹› · school boards ‹›

## 2. Sources swept (the modality register)

One row per source actually opened. **Fetchability is a permanent asset** — E2's refresh method is
seeded from these columns, so record how you got in, not just that you did.

| # | Source | Modality | URL | Fetchability | Read on | Candidates surfaced |
|---|---|---|---|---|---|---|
| 1 | ‹SSM programme pages› | CMSM/DSSAB site | | WebFetch / curl+PDF / **Chrome MCP (robot-blocked)** | | |
| 2 | 211 Ontario | community index | | | | |
| 3 | ‹funding aggregator› | charity/aggregator | | | | |
| 4 | ‹CTC / hospital family-resource guide› | provider guide | | | | |
| 5 | ‹community legal clinic› | advocacy | | | | |
| 6 | ‹each lower-tier municipal site› | municipal | | | | |
| 7 | ‹whatever E0c's calibration weighted up› | | | | | |

## 3. Convergence — the dry-pass record

The stopping rule is **two consecutive passes that surface zero new candidates**, per modality.
Record the curve; a flat line from pass 1 means the sweep was too narrow, not that the area is empty.

| Pass | Modality | New candidates | Cumulative | Notes |
|---|---|---:|---:|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | 0 | | first dry pass |
| 4 | | 0 | | **second dry pass — converged** |

**Converged on:** ‹date› after ‹n› passes.

## 4. Candidates dispositioned

Every candidate that was ever surfaced, including the rejected ones. A rejection with a reason is
what stops the next wave re-litigating it.

| Candidate | Source(s) | Disposition | Reason |
|---|---|---|---|
| | | shipped / rejected-not-disability-relevant / rejected-low-confidence / rejected-duplicate / deferred-phone | |

**Six-test results for every SHIPPED row** (independently verifiable entity · every typed URL live,
parent AND child · documented catchment · in-population service match · verifiable contact ·
evidence of current operation):

| Row | Entity | URLs live | Catchment | Population match | Contact | Operating | Confidence |
|---|---|---|---|---|---|---|---|
| | | | | | | | high/medium |

## 5. Depth (Phase D)

Per shipped Kind-1 programme: fund mechanics · payee rules · deadlines · appeals — or an **explicit
thin-flag with the reason**. Never silently shallow.

| Programme | Mechanics | Payee rules | Deadlines | Appeals | Thin-flagged because |
|---|---|---|---|---|---|
| | | | | | |

## 6. The coverage grid

Attach the audit output. **Every cell a row or a verified absence with a source and a date** —
`notes/coverage_grid_template.md`.

```
python3 scripts/audit_coverage_symmetry.py --areas ‹slug› --strict
```

Result: ‹clean / n flags, each resolved below›

## 7. Adversarial critic report

Fresh agent, frontier model, different search angles, **scored solely on holes found**. An empty
report after a genuine hunt is evidence; a lazy one is not — which is why the critic documents where
it hunted.

- **Where the critic hunted:** ‹sources, angles, queries›
- **Holes found:** ‹n›

| Finding | Disposition | Reason |
|---|---|---|
| | shipped / rejected / deferred-phone | |

## 8. Phone ledger references

Rows shipped thin because a fact is published nowhere. Each one is a line in
`notes/phone_ledger.md`.

| Row | Missing fact | Ledger line |
|---|---|---|

## 9. Interactions modelled

Local gateway / auto-qualify / reuse edges (the ODSP-auto-qualifies-transit class). Any **cross-area**
candidate goes through the allowlist decision consciously — record the reasoning either way.

| Interaction | Type | Cross-area? | Allowlist decision |
|---|---|---|---|

## 10. Golden scenarios and fixtures added

- Scenarios (**≥2**, `area` slug set, at least one local must-include): ‹ids›
- Locale fixtures added to `scripts/locale_fixtures.json`: ‹tokens›

## 11. Timings — the input to E2's capacity model

| Activity | Hours | Rows | Notes |
|---|---:|---:|---|
| Geography (Phase A) | | | |
| Finder passes to convergence | | | |
| Verification to the six-test bar | | | |
| Depth modelling | | | |
| Critic + disposition | | | |
| **Total** | | | |

- Rows/hour verified, by class: programmes ‹› · resources ‹› · crosswalk ‹›
- Share of sources needing in-browser verification: ‹%›
- Share of rows with a phone-only tail: ‹%›

## 12. Sizes after this area

Core ‹tokens› (budget: warn 280K / fail 300K) · this slice ‹tokens› (warn 45K / fail 50K) ·
deepest slice overall ‹slug, tokens›. From `scripts/measure_context_tokens.py`.
