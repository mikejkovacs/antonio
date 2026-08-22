# The ninth way finder work goes invisible: markdown TABLES

Found by the Waterloo and Durham adversarial critics, 2026-08-21. Both reported, independently,
that the register still is not a faithful record of the sweep after the eight ingest defects were
fixed. They were right, and this is the mechanism.

## What was missed

`w1_extract_pool_candidates.py` reads `### Name` blocks with `- **Field:**` lines. **Finders also
write findings as markdown tables**, and a table of bodies is invisible to it.

`scripts/w1_extract_table_leads.py` now harvests them into a per-area
`<area>_table_leads.csv` — **not into the register**, deliberately (see below).

| area | table leads not in the register |
|---|---:|
| durham | 47 |
| london | 73 |
| niagara | 34 |
| waterloo | 43 |
| ottawa | 1 |

## The case that proves it matters: SEAC rosters

The standing axis checklist says of SEAC rosters:

> Every school board's Special Education Advisory Committee publishes its MEMBER ASSOCIATIONS —
> a curated list of the area's real disability organisations that no directory reproduces. E0c
> found a Down syndrome association this way that the community index said did not exist.

It happened again, and again the roster did not reach the pool. Waterloo's SEAC file names five
organisations; **four are absent from the 193-row register**:

- **Waterloo Regional Down Syndrome Society**
- Centre for ADHD Awareness
- International Dyslexia Association Ontario
- Autism Ontario

The finder did the work the checklist asked for. The board published the roster. The finder wrote
it down. It was written as a table, and the pipeline could not see a table. **London's SEAC file
contributes 17 leads on the same pattern.**

## Why these go to a LEADS file and NOT the register

A table row carries a name and a column or two. It does not carry the six-test evidence a
candidate row asserts. Promoting table rows to `VERIFY-FIRST` candidates would inflate the pool
with entries that *look* like findings and are not — which is the opposite failure to the one
being fixed, and harder to detect. The register stays a record of evidenced blocks; this makes
everything else **visible**, which was the actual complaint.

## The leads are NOISY and that is stated, not hidden

The extractor keeps a row if it looks like a body — a proper-noun name, or a detail column
carrying a URL, phone or postal code. That still admits service-type labels ("Group Home",
"Assertive Community Treatment Team"), office locations ("London – South (main)") and category
headings. **Roughly half of each file is not an organisation.**

Two rounds of tightening were spent on this and a third was not, deliberately: the filter's job
is to make the SEAC-roster class visible, and it does. Sharpening it further trades a real risk
of dropping another Down Syndrome Society against the cost of a triager skipping an obvious
non-entity in a file that says on its face it is unfiltered.

## The rule

**Every distinct SHAPE a finder can write a finding in is an ingest surface, and each one is
invisible until something reads it.** Nine have now been found in this wave: heading depth,
label prefixes, register-id prefixes, a meta-word filter, a gap row read as presence, a
flattened haystack, rarity-weighted matching, prose-only mentions, and now tables. The brief
fixes ONE shape and finders reasonably use others.

Two defences, both now in place: the finder brief requires running the ingest tool against your
own output before reporting, and the extractor reports any file holding candidate-shaped blocks
that has never contributed a row. **Neither would have caught tables** — the first because a
finder who writes only tables sees zero output and may read that as "nothing new", the second
because it counts blocks, not tables. The critics caught it. That is what the critics are for.
