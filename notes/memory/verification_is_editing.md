---
name: verification-is-editing
description: "MEASURED over 895 rows: verification MOVES 98.5% of a curated pile — 88.9% completion, 5.4% rejection, 1.5% clean, and ZERO rows refuted as non-existent. Costs 7,629 agent tokens/row."
metadata:
  type: project
---

**W1, 2026-08-28. Sixteen verifiers, five areas, 895 rows.**

| | |
|---|---:|
| moved | **98.5%** |
| — completion (the row survives, changed) | **88.9%** |
| — rejection (does not ship as proposed) | **5.4%** |
| clean as written | **1.5%** |
| completion : rejection | **16.6 : 1** |

**Across every batch in every area, NOT ONE row was refuted as non-existent.** What finders get
wrong is *completeness*, never *existence*. That is the clearest available statement of what the
sweep pipeline is good at and what it is not — and it is why verification must be scoped as
EDITING, not as triage.

**This settles the earlier reading of W0's "32–64% of a curated SHIP pile moves".** That number
is real but it is *completion*, not rejection. A pass scoped to sort ship-from-reject will mark
almost everything "confirmed" and lose every correction. **The `what moved` line is the
load-bearing field on a verdict, not the verdict itself.**

**Cost: 7,629 agent tokens per verified row**, measured over 154 rows. The cheapest batch hit 1.3
tool calls/row by bulk-fetching every typed URL in one pass and grepping locally — worth making
standard.

**Two planning consequences.** Verification does not merely filter a pile, it *thins* it in a way
a ship-rate model cannot see: ABSENCE, EDIT, REJECT and PHONE verdicts do not ship as rows, and a
third of Ottawa's subset resolved to something other than a new row. And **spine-first subsetting
before verifying pays twice** — it fits the budget *and* stops the wave paying six-test rates to
discover a row was never a candidate (un-subset Waterloo ran 7.9:1; the four subset areas ran
17–42:1, same landscape, different denominator).

What the corrections actually were: two rows would have told a Deaf person to text 9-1-1; one
would have sent a wheelchair user to a service that refuses them; one would have enrolled a
disabled family member in a taxi-plate licensing queue; an archived row would have sent
developmentally disabled adults to a successor that publishes it cannot accommodate them.

Related: [[expansion-research-cost]], [[golden-run-cost-forecasting]], [[ingest-shape-blindness]].
