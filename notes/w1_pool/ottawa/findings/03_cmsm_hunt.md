# Ottawa — Modality 03_cmsm — hunt record

Status: IN PROGRESS.

Lead: Sonnet 5 (claude-sonnet-5). Working directly (no sub-agents yet / declared below when
spawned).

## Grep-first check against existing data (done before any web research)

- `grep -i ottawa data/programs.csv` — no Ottawa-area program rows exist yet (confirms clean
  onboarding, nothing to de-dupe against for Ottawa itself).
- `grep -i ottawa data/local_resources.csv` — hits are ALL incidental (street addresses like
  "34 Ottawa St N" in Hamilton, "Ottawa Street Apartments" as an Indwell building name, "Karis"
  East district covering "Ottawa & Kingston", RMHC Canada note that it also runs an Ottawa
  House, SCI Ontario region list including Ottawa) — none is an Ottawa-area row.
- Classes checked for existing provincial rows to build on: `prog_ssah` (Special Services at
  Home — province-wide, not residential care), Hamilton's `prog_hamilton_rcf_subsidy`
  (Residential Care Facilities Subsidy, formerly Domiciliary Hostels — the analogue class to
  hunt for in Ottawa), Halton's `prog_halton_lifa` (Low-Income Financial Assistance —
  discretionary health benefit analogue), Toronto's Housing Stabilization Fund / discretionary
  benefits, Toronto COHB row (`prog_toronto_cohb` — COHB is administered PER-CMSM, so Ottawa
  needs its own row, not a share of Toronto's), Simcoe crosswalk row (names "Special Needs
  Resourcing" and "Ontario Renovates" as County-delivered classes — same classes to hunt in
  Ottawa). `et_special_supports_application` / `et_msn_application_form` show Hamilton's naming
  ("Special Supports Program" for discretionary, MSN = Mandatory Special Necessities form
  ON00646E) — Ottawa's own naming needs to be found, not assumed to match Hamilton's.

## Sources run — log below, filled in as research proceeds
