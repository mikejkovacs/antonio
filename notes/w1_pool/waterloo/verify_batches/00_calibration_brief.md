# W1 verification — WATERLOO CALIBRATION RUN

Read `notes/w1_pool/00_verifier_brief.md` in full first. Everything in it binds. This file says
only what is different, and why this particular run matters more than its own output.

## What this run is for

Waterloo is the **smallest W1 area (198 rows)** and it is being verified first **to measure what
verification actually costs and actually changes**, so the other four areas can be scoped from
measured numbers instead of a guess.

The load-bearing claim being tested is this one, from the verifier brief:

> a corroboration pass took **17 single-witness SHIP proposals and returned 17
> corroborated-WITH-CORRECTION and ZERO clean**… W0's measured "32–64% of a curated SHIP pile
> moves" reads as *rejection*; that pass says the movement is mostly **COMPLETION**.

**That rests on ONE 17-row sample.** It is the single assumption that determines what the
remaining ~1,200 rows cost to verify. Your batch is part of measuring it properly.

So: **your verdict counts are data, and an accurate count matters more than a flattering one.**
Do not round toward SHIP to look efficient, and do not round toward SHIP-WITH-CORRECTION because
the brief told you to expect it. If a row is right as written, say **SHIP** and say so plainly —
a clean row is a real result here, not a failure to look hard enough.

## Before you verify a single Waterloo row

Read **`notes/w1_structural_addenda.md` § WATERLOO**. The short version, because it will decide
several of your verdicts:

**Home care is not determinable from the municipality.** The province's own postal router puts
Linwood (Wellesley), New Dundee (Wilmot) and N3A 4G4 (Wilmot) in **South West**, while New
Hamburg **N3A 1G1** and everything else is **Waterloo Wellington** — the boundary cuts *inside a
postal FSA*. So **no row may assert a home-care region for Wellesley or Wilmot at any grain**,
and the right answer for those two is the **route** (send the family to the postal router with
their own postal code), not a region name. `data/geography_crosswalk.csv` already encodes this;
0 of 198 pool rows do.

Three more Waterloo facts already measured, so you do not re-spend on them:
- **Address does not imply catchment.** Community Support Connections' office is in Breslau
  (Woolwich), a township it does **not** serve. W069, W112 and W126 are flagged as carrying an
  office address where a catchment belongs.
- **A CDN 403s several Ontario nonprofits with a byte-identical ~15,482-byte body**, hitting
  stigmatised- and minority-serving bodies hardest (`vswr.ca`, `ofifc.org`, `epilepsysco.org`;
  Cloudflare on `wrfn.info`). **A browser clears it.** An absence resting on one of those fetches
  is not an absence.
- **Epilepsy SCO states that calls and emails about intake "will NOT be responded to."** Any
  phone number we carry for it is the wrong route for every service a family wants.

## What the register's fields are — they are NOT evidence

The pool was built mechanically. `confidence` is **the finder's self-report** normalised to the
enum: `high` means a finder wrote "high". It is not corroboration and **must not shorten your six
tests**. Where the finder qualified it, the qualification is preserved in `rationale` as
`[finder's confidence note: …]` — read it, because "high on existence, medium on operational
detail" is two verdicts wearing one word.

`provenance` is `source file :: heading`. **If a row looks thin, open the finder file before you
reject it** — the original block routinely says more than the row does. This pool has been
through twelve ingest defects; some rows are thin because the pipeline was lossy, not because
the finder was.

## Your batch

Named in your task prompt: `notes/w1_pool/waterloo/verify_batches/batch_<N>.csv`. **Verify every
row in it.** Do not skip rows for being obvious — an obvious row that turns out to be wrong is
exactly the measurement this run exists to take.

## Output

Write verdicts to `notes/w1_pool/waterloo/verify_batches/batch_<N>_verdicts.md`, one block per
row, in the format the verifier brief specifies. **Write as you go** — this wave has lost work to
usage limits and to four transient 529s.

## Report these numbers in your final message — they are the point of the run

1. **Counts by verdict**: SHIP · SHIP-WITH-CORRECTION · SHIP-THIN · EDIT · REJECT · ABSENCE · PHONE
2. **The percentage of your batch that MOVED**, split into **CORRECTION vs REJECTION** — these
   are different findings and only the split is actionable
3. **Your tool-call count and roughly how long it took**, so cost per row can be computed
4. How many rows' claimed corroboration turned out to be **one backend published twice**
5. The three most consequential changes you made
6. Anything you could not settle
7. The mandatory line: whether you ran out of WebSearch
