# W1 verification — the four remaining areas

Read `notes/w1_pool/00_verifier_brief.md` in full first; everything in it binds. Then read
`notes/w1_structural_addenda.md` § YOUR AREA — those rules will decide several of your verdicts.
This file says only what is different about this wave.

## Your batch is a SUBSET, and that is deliberate

Every W1 area holds more evidenced candidates than its slice can serve. The budget is **120,000
real tokens ≈ 157 rows per area**, and each area's eligible pool is 212–322 rows. So each area
was subset-selected **spine-first**: corrections, amendments, interactions and verified absences
are in unconditionally; the cut fell on leaf providers, ranked by confidence and by how much
evidence the row already carried.

**Your batch is what will actually ship.** Nothing here is padding, and a row you reject is not
replaced from the deferred pile without a decision — so an inaccurate REJECT costs a family a
service, and an inaccurate SHIP costs them a wrong instruction.

## What Waterloo measured, so you know what to expect and what NOT to assume

Waterloo was verified first as a calibration: **193 rows, 97% moved — 85.5% completion, 10.9%
rejection, 2.6% clean.** Completion beat rejection **7.9 : 1**, and **zero rows in any batch were
refuted as non-existent.**

**Do not let that become a self-fulfilling number.** It is what five verifiers found, not a quota.
If a row is right as written, say **SHIP** — five were. The counts are data and an accurate count
matters more than a flattering one.

What "completion" meant in practice, all real: a benefit whose own page says *"the application
process is by invitation only"*, carried as though you could apply · a tax deferral whose trigger
**has not fired since 2016** and which becomes a debt payable the moment you stop receiving ODSP ·
**two ODSP offices in a region where the register had one** · dental accessible **"once per
lifetime"** · a bursary needing a year's membership and 10 volunteer hours · a support group
*"cancelled until further notice"* against an index record refreshed October 2025.

## The register's fields are not evidence

`confidence` is the FINDER'S SELF-REPORT normalised to an enum. `high` means a finder wrote
"high". It does not shorten your six tests. Where they qualified it, the qualification is in
`rationale` as `[finder's confidence note: …]` — read it.

`provenance` is `file :: heading`. **If a row looks thin, open the finder file before rejecting.**
This pool has been through twelve ingest defects; some rows are thin because the pipeline was
lossy, not because the finder was. Waterloo's batch 3 measured **a third of all movement** as
exactly this, and fixed it by opening the finder file rather than re-verifying.

## Method, measured — use it, it is cheaper and better

- **Fetch in bulk, then grep locally.** The cheapest batch hit **1.3 tool calls per row** by
  fetching all its typed URLs in one pass instead of one at a time.
- **A body is not a status, in both directions.** Measured: a 61,772-byte 404, a 72,035-byte 404,
  a 2-byte 200, and a for-sale parking page at 200.
- **Some live agencies serve no TLS at all.** An `https://`-only check records them as dead.
  Others fail only on the apex (use `www`), or have moved domain entirely.
- **The branded 15,482-byte 403 yields to a complete browser header set** over plain curl — no
  browser needed. **Cloudflare yields to neither.**
- **Corroboration is by BACKEND, not hostname.** Record-id shape is the cheap test: healthline
  5–6 digits, 211 exactly 8. EN/FR skins of one record are one witness.
- **Do NOT use 211 for discovery** (owner decision). It may corroborate a find made another way.

## ⚠ Use a PRIVATE scratch directory — sixteen of you are running at once

Write any scratch file (URL lists, fetched bodies, extracted PDFs) to a subdirectory named for
your own batch, not to a shared path. A verifier in this wave had its URL list overwritten by
another batch's mid-run and had to redo the sweep.

Your verdict file is per-batch and safe. It is the scratch that collides.

The same applies to browser tabs: this wave has twice had one agent navigate a tab another was
using. If you need a browser, open your own tab and close it when you are done.

## Output

`notes/w1_pool/<area>/verify_batches/batch_<N>_verdicts.md`, one block per row, in the verifier
brief's format — `### <cand_id> <Name>` then `- **VERDICT:**`, `- **Six tests:**`,
`- **What moved:**`, `- **Catchment, per municipality:**`, `- **Dated facts:**`.

**`What moved` is the load-bearing field.** Write the substance there even when it is long; the
merge tool reads indented sub-bullets. **WRITE AS YOU GO** — this wave has lost work to usage
limits and to transient 529s.

Final message: counts by verdict · % moved split into CORRECTION vs REJECTION · your tool-call
count and rough elapsed time · how many rows' corroboration collapsed to one backend · your three
most consequential changes · what you could not settle · and whether you ran out of WebSearch.
