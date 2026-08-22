# W1 critic round — five areas, one unanimous verdict

Five adversarial critics (Fable), one per area, run against a pool frozen at content hash
`ec08e011cc86`. **All five verified the freeze at start and end; the pool did not move under any
of them.**

## The unanimous finding

> **The register is not a faithful record of the sweep, and verification must not be planned
> from it.**

Five independent agents, different areas, no shared context, same conclusion. Each also said, in
its own words, that its find-count should not be read as convergence *because* of this — the ≤2
bar measures the landscape, and the binding failure was in the loop.

| area | shippable finds | evidenced candidates the critic found missing from the pool | duplicate pairs |
|---|---:|---|---:|
| ottawa | 2 by root cause (4–5 at row grain) | 2 whole files invisible, incl. an 88 KB corroboration pass carrying 17/17 SHIP corrections | — |
| durham | 1 | ~20 named blocks | 13 |
| waterloo | 0 | 4 files at 96–100% loss | ≥9 |
| london | 14 (4 net-new + 10 recovered from dropped work) | a 131 KB narrative file → 0 rows | 9 |
| niagara | 2 new + 2 completions | ~25 named blocks | ≥7 |

## Two more ingest shapes, found by critics after eight were already fixed

**9. Markdown tables.** Recorded separately in `w1_finding_table_leads.md`. The SEAC-roster case
is the proof: Waterloo's roster names five organisations and four were absent, including the
**Waterloo Regional Down Syndrome Society** — precisely the class the axis checklist warns about.

**10. Label vocabulary — and this was the largest.** Field labels were matched by exact string
against a map of **21**. The corpus uses **5,483 distinct labels**, and **7,612 of 20,459 label
instances (37%) matched nothing.** Finders qualify their labels exactly as the brief encourages:
`catchment, in the source's own words` · `disability hook — eligibility, verbatim` ·
`which municipalities`. Each is a required field spelt like a person. Blocks that carried no
*recognised* required field were never candidates at all — which is why Hotel Dieu Shaver,
Pathstone Walk-In, Fedcap, SmartStart Hub, Niagara Gatekeepers, Work Link and BICR are absent.
Now matched by concept, not by string.

**Also fixed:** the containment dedup's 4-character token floor, which reduced
"Autism Dog Services (ADS)" to `[autism, services]` and let "Autism Spectrum Disorder (ASD)
Registry" mask it, and reduced "CLL Fee For Service" to `[service]` so **"Ontario Renovates"**
masked it. Floor is now 3 — acronyms are often the entire distinguishing content of a name.

## Where that leaves the registers

**1,443 rows** (ottawa 508 · durham 295 · waterloo 198 · london 207 · niagara 235), extraction
idempotent, ten defects frozen under probes. Plus **377 leads** in `<area>_table_leads.csv` —
table rows and narrative blocks that name a body but carry no six-test evidence. Leads are
deliberately NOT in the register.

## ⚠ What is NOT fixed, and it is the thing that matters

The critics found blocks missing that these fixes do not recover. Ottawa's two invisible files
are the sharpest case: `_subagent_p13a_corroborate.md` is 88 KB of **corroboration with
corrections** — 17 SHIP proposals returned 17 corroborated-WITH-CORRECTION and zero clean — and
those corrections are the load-bearing content, not the row names. So SHIP rows currently ship
uncorrected, including **O172, where the CHEO Access Team IS Ottawa's SmartStart Hub** and
`smartstart` appears in 0 of 508 rows.

**A correction is not a candidate.** Every ingest fix so far has been about surfacing *new
bodies*; the corroboration passes produce *edits to existing rows*, and the pipeline has no
shape for those at all. That is the eleventh defect and it is unaddressed.

## The structural findings, which are the real yield

- **london** — the City/Middlesex split is the **norm, not the edge case**: 56% of
  catchment-stated rows are not area-uniform, and for **all four split social services** (OW,
  child-care subsidy, discretionary benefits, housing) the pool carries only ONE side of a
  two-body answer. Catchment is per-ARM, measured four times inside single organisations.
  The Newbury→Erie St. Clair home-care split appears **nowhere** in the pool.
- **waterloo** — the atHome split is real and clean at **no administrative grain**: measured on
  the province's own postal router, the boundary cuts *inside the N3A FSA*, so no row may assert
  a per-township region. The crosswalk flags are correct; **0 of 198 rows reflect the split.**
- **niagara** — shares **five** systems with Hamilton, not three (DSO, Passport, home care,
  **ACSD**, **Employment Ontario**); the last two exist only in dropped blocks, so any
  Niagara-local door authored for them would be wrong.
- **durham** — 21% of rows claim region-wide catchment with zero northern-township evidence, and
  north-west Durham runs on **York-region** health infrastructure, so a Lakeridge-scoped sweep is
  structurally thin for Uxbridge.
- **ottawa** — FLSA designation must be a **per-row field**, not a six-row set; the completeness
  enumeration has now failed twice, in both directions.

## Axis coverage

**Zero-coverage axes: NONE, in all five areas.** All 18 standing axes have an assigned sweep
everywhere. But two critics independently found the checklist **has lost two axes its own
preamble claims** — York's *attendant services* and *camps-geography*. Camps-geography had no
deliberate sweep in any area and immediately yielded Easter Seals **Camp Woodeden** at London's
edge. Three new axes are exported: **abuse prevention**, the **agency training/workshop layer**,
**interprovincial (Gatineau) funding portability**, and a **fiscal-intermediary** axis.
