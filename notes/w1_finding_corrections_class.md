# The eleventh defect: a CORRECTION is not a candidate, and nothing was reading them

Found by the Ottawa adversarial critic, fixed 2026-08-22.

## The defect

Ten ingest fixes had all been about surfacing new **bodies**. The corroboration passes do not
produce bodies — they produce **edits**: a second witness, a fee the first source omitted, a dead
domain, a wrong phone extension. Those blocks carry no `catchment` / `urls` / `contact`, so they
failed the candidate gate and were never ingested by anything.

`notes/w1_pool/ottawa/findings/_subagent_p13a_corroborate.md` is **88 KB in which 17 SHIP
proposals returned 17 CORROBORATED-WITH-CORRECTION and zero clean.** None of it reached the pool.

**This is worse than a missing row.** A missing body is absent and can be found later; a missed
correction means a row **ships wrong**. The worked example: **O172 asserts the CHEO Access Team
without recording that it IS Ottawa's SmartStart Hub** — the page's own H1 reads *"Access Team —
delivering SmartStart Hub services"*, and `smartstart` appears in **0 of 508 register rows**. A
family told to look for a SmartStart Hub would be told Ottawa has none.

## The fix

`scripts/w1_extract_corrections.py` writes `<area>_corrections.csv`. A correction is identified
by its heading naming a register id (`### O075 — Name`), which is how the corroboration brief
asks for them. **Corrections never get a `cand_id`** — they are edits, and verification consumes
them beside the register.

**39 corrections for Ottawa, 18 carrying an explicit change.** The other four areas have none:
they never ran a corroboration pass, which is itself a finding about wave coverage rather than
about those areas.

The tool also reports **orphan corrections** — a correction naming a row id that is not in the
register, meaning the target was itself dropped and the correction has nothing to attach to.

## The defect underneath the defect: multi-line field values

Writing the corrections tool exposed a twelfth, and it was quietly gutting everything.

The brief asks finders for reasoning, so they write `- **What it adds or changes:**` and then a
numbered list on the lines **below**. Both parsers read only the label's own line. The first run
of the corrections tool therefore returned 17 corrections with a verdict and an **empty change
field** — the single most important column, blank, on every row.

The same defect was in the main extractor, and it is measurable:

| area | catchment empty | hook empty | after the fix |
|---|---:|---:|---|
| ottawa (hand-consolidated, not parsed) | 3% | 4% | unchanged — the control |
| durham | 52% | 48% | **28% / 15%** |
| waterloo | 38% | 41% | **27% / 25%** |
| london | 34% | 51% | **26% / 30%** |
| niagara | 49% | 57% | **37% / 32%** |

Ottawa's hand-built rows are the control: **3–7% empty**. Everything the parser touched was
34–57% empty, and the critics reported exactly this as *"53% of the pool unusable on the area's
headline field"*. The rows existed; the evidence inside them had been thrown away.

**697 fields back-filled** by `--refresh`, which never overwrites a non-empty value — a later
pass or a human may have corrected it, and a re-parse must not silently undo that.

## The rule

**Every fix so far has been the same mistake at a different scale: a proxy standing in for the
real question.** Heading depth, a label prefix, a length floor, exact-string label matching, and
now "a field value is one line" — each was a convenient assumption about *how* finders write, and
each silently discarded work when they wrote differently.

The general defence is the one the finder brief now carries: **run the ingest tool against your
own output before reporting.** No amount of guessing at finder style substitutes for the writer
checking that the reader can see them.
