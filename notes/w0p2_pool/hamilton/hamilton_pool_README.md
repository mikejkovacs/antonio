# hamilton_pool.csv — companion note

**284 candidates, `H001`–`H284`.** Header byte-identical to
`../toronto_pool_PARTIAL.csv`. Unlike Toronto's register this one is **complete** — every modality,
the gap-filler, the adversarial critic and the critic-mandated axis sweep are folded in.

| proposed disposition | n |
|---|---:|
| SHIP | 141 |
| NEEDS-VERIFICATION | 53 |
| DEPTH | 49 |
| OUT-OF-SCOPE | 25 |
| ABSENCE | 13 |
| PHONE | 3 |

- **Found independently by 2+ modalities: 98 of 284 (34%)** — against
  Toronto's 36 of 198 (18%). The `modality` column keeps **every** finder that surfaced a candidate,
  because independent rediscovery is a confidence signal and dedup is where it usually gets destroyed.
- **Flagged `NO-ELIGIBILITY-PROSE`: 66 of 284 (23%)** — against Toronto's
  508 of 731 (70%). That flag is the verification queue: a record without quoted eligibility prose is a
  lead, not a row. This project's most-repeated trap is a programme whose *title* implies our population
  while its *eligibility* excludes it.

## Modality tokens
- `02_211index` — 76
- `01_municipal` — 69
- `00_browser` — 64
- `04_provlocal` — 39
- `03_cmsm` — 35
- `10_axes` — 30
- `05_news` — 27
- `08_gapfill` — 25
- `06_snowball` — 25
- `00_corrections` — 24
- `09_critic` — 16
- `00_orch` — 15
- `00_211cell` — 9
- `00_thespec` — 1

`00_browser` = the orchestrator's browser pass · `00_orch` = its six-test verifications ·
`00_corrections` = the corrections file · `00_211cell` = the community_info_211 disposition ·
`00_thespec` = the Hamilton Spectator pass · `09_critic` = the Fable adversarial critic ·
`10_axes` = the critic-mandated zero-coverage axis sweep.

## ⚠ Read before acting on any `kind: correction` row
**Six of the fifteen recorded corrections were REFUTED by the critic against the carried rows in
`data/programs.csv`** — C1, C2, C3, C4, C6, C8. Those rows carry a `⚠ REFUTED-BY-ROW` prefix in the
`confidence` column, and the critic's own verdicts are separate rows. **C6 pointed the opposite way to
the truth**: it called our dental row "single-clinic" and incomplete when the row says three clinics
and the City lists two — the edit is to *remove* a site. See `00_corrections.md` (header block) and
`09_critic.md` §1.

Two corrections are **unsettled in both directions** and must not ship either way: the City publishes
two different live LIM tables, and our property-tax row carries a $200 fee the browser pass never saw.

## Sources folded in
All six modality extracts · `08_gapfill*` · `09_critic.md` · `10_axes_extract.md` ·
`00_corrections.md` · `00_orchestrator_verifications.md` · `00_browser_orchestrator.md` ·
`00_community_info_211_cell.md` · `00_thespec_orchestrator.md`.

Records 25 and 27 of `10_axes_extract.md` are aggregate blocks rather than single records; they were
split out by hand into five rows (two SHIP programmes, three OUT-OF-SCOPE dispositions) so that
nothing was silently dropped.
