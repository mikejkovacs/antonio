# W1 authoring brief — verified pool rows into `data/`

You are AUTHORING. The research and the verification are done; your job is to turn verified pool
rows into Layer 1 rows a family is actually served.

## ⚠ Write to YOUR OWN staging files, never to `data/`

```
notes/w1_pool/authoring/<area>_<batch>_programs.csv
notes/w1_pool/authoring/<area>_<batch>_local_resources.csv
```

Ten of you are running. `data/*.csv` is merged mechanically afterwards, with validation. An agent
writing directly into `data/` would race every other agent and corrupt the wave. This is not a
style preference — this wave has already lost work to two agents sharing a scratchpad.

## Your input

`notes/w1_pool/<area>/<area>_pool_v2.csv`, the rows named in your task. Each carries:

- the evidence fields a finder gathered — `catchment`, `disability_hook`, `ages`, `cost`,
  `route`, `urls`, `contact`, `currency_evidence`
- **`verdict`** — SHIP · SHIP-WITH-CORRECTION · SHIP-THIN · EDIT
- **`what_moved`** — ⚠ **THE LOAD-BEARING FIELD.** What the verifier found that the finder had
  wrong or missing. 88.9% of verified rows carry one. **Author the CORRECTED fact, not the
  finder's original.** If `what_moved` and the evidence fields disagree, `what_moved` wins — it
  is the later, first-party reading.
- `verify_notes` — catchment per municipality, dated facts, phone-ledger items
- `provenance` — `file :: heading`. **Open the finder file when a row looks thin**; this pool has
  been through twelve ingest defects and some rows are thin because the pipeline was lossy.

## Which table

**`programs.csv`** — a benefit, subsidy, fund, credit, discount or entitlement a family APPLIES
FOR or RECEIVES. **`local_resources.csv`** — a BODY: an agency, office, clinic, intake door.
A row describing "what you get" is a program; "who you call" is a resource. Where a body runs one
named programme, author both and link them via `administers_programs`.

`resource_type` ∈ {intake_routing, program_administrator, service_provider, community_hub,
advocacy_legal}. `geography_type` ∈ {municipal, region, custom, cmsm, dso_region,
oh_athome_region, ctc_catchment, school_board, province}.

## Ids

`prog_<area>_<slug>` and `loc_<slug>`, lowercase, underscores, no area prefix on `loc_` unless it
disambiguates. Check the id does not already exist.

## Rules that bite

1. **`serves_municipalities` is pipe-separated and must use the crosswalk's exact spellings.**
   `data/geography_crosswalk.csv` is the authority; a misspelt name silently narrows a catchment
   and the commit hook rejects it.
2. **Catchment is per-ARM, not per-organisation** — measured four times inside single bodies in
   London. If `verify_notes` says the residence takes the county and the home-visiting arm does
   not, author what the ROW describes.
3. **`low` confidence does not ship.** A `SHIP-THIN` row does — thin-where-real is the locked
   decision — with its gap named in `notes`.
4. **Do not author a duplicate.** `grep -i '<name>' data/local_resources.csv data/programs.csv`
   first. A regional body may already be carried under another area and need its
   `serves_municipalities` EXTENDED instead. Duplicate authoring is a measured ~18% defect.
5. **`EDIT` verdicts are not new rows.** They fold into a carried row. Put them in a separate
   `<area>_<batch>_EDITS.md` naming the target id and the change; do not author a row.
6. **Dated facts get phrasing that survives their date.** "Applications open each spring" not
   "applications are open". A deadline that has passed is a defect this wave measured twice.
7. **Never assert a home-care region for Wellesley, Wilmot (Waterloo) or the London/Erie St.
   Clair split** — the boundary runs inside a postal FSA. Author the ROUTE.

## Quality bar

`plain_language_summary` is what a caregiver reads. Write it as the nurse-by-your-side would
speak: direct, warm, competent. Lead with what they get and what to do. No invented jargon, no
performative empathy, no hedging that adds nothing.

Every URL must be one the verifier actually loaded. Every phone number must be one the verifier
confirmed, and where two sources disagreed the row carries the one `what_moved` settles on.

## Report

Rows authored per table, EDITs deferred, ids used, any row you could not author and why.
