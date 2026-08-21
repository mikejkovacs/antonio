# W1 pass 2 — the targeted pass (2026-08-21)

Read `00_finder_brief.md` first; everything in it still binds. This file says only what is
DIFFERENT about pass 2.

## Why you are running

Your area ran **one** finder pass. Its axis coverage was measured two ways and the two disagree
in a way that tells you exactly where to dig:

- **every axis was MENTIONED** in your area's finder files — pass 1 was genuinely broad;
- **several axes produced ZERO OR ONE candidate row.**

An axis that was discussed and yielded nothing is the interesting case. It is one of exactly two
things, and **your job is to determine which, with evidence**:

1. a **verified absence** — the thing genuinely does not exist in this area; or
2. a **blind spot** — pass 1 searched for it the way an index describes it, not the way it
   exists, and walked past it.

W0 measured that this distinction is where sweeps fail: Toronto passed its critic bar with four
axes no finder had ever swept. Do not resolve a thin axis by asserting the first option.

## Your targets

Named in your task prompt. Work them in order. **Do not re-run breadth** — pass 1 did that and
its 107–173 candidates are already on the shelf. You are drilling, not sweeping.

## The absence rule — this is the whole pass

**A fetch-only "not found" is NOT a verified absence.** (Runbook v1.9, measured.) Before you may
write "no such service in this area", you must have run the **own-site read of the obvious
provider set** — the actual organisations that would run this thing if anyone did, read on their
own websites, not searched for in an index. For the stigmatised classes — sexuality, abuse
prevention, justice involvement — that leg is **required**, because the indexes were measured to
structurally under-recall them (eleven live programmes in one area appeared in none of four
indexes).

A verified absence is a real, valuable finding. Write it as one, with the provider set you read
and the URLs you read them at. An unverified absence is worse than nothing, because it closes
a question that is still open.

## Do NOT use 211 for discovery

Owner decision. It may corroborate something you already found by another route; it may not be
the route that found it.

## Output format — non-negotiable, because it is parsed

`scripts/w1_extract_pool_candidates.py` reads your file into the register. It matches
`### <Name>` block headings and `- **Field:** value` lines. If you deviate, **your findings
become invisible** — which is not hypothetical: an append that dropped 42 of 55 blocks is the
reason this pass exists at all.

```
### <Organisation or program name> — <short why-it-matters, after an em-dash>
- **What it is:** …
- **Who runs it:** …
- **Which municipality:** …
- **Catchment:** …
- **Disability hook:** … (quote the source's own words)
- **Ages:** …
- **Cost:** …
- **How to apply:** …
- **URLs:** …
- **Contact:** …
- **Currency evidence:** … (what tells you this is live TODAY — a dated page, a staffed phone)
- **Confidence:** high | medium-high | medium | medium-low | low
- **Modality + provenance:** how you found it
- **Already carried?** … (you MUST grep data/local_resources.csv and data/programs.csv first)
```

Put the organisation's name FIRST in the heading and the explanation after an em-dash. The
parser cuts at the em-dash; a heading that leads with commentary loses the name.

`low` confidence **does not ship** — but still write the block. A logged low-confidence lead is
worth more than a silent omission.

## Write as you go — this is a hard requirement

Append each block to your output file **the moment you have it**. Do not hold findings in
context and write at the end. Sessions in this wave have been killed by usage limits and by
four separate transient 529s; ~380 KB of work survived only because of this rule, and one
consolidation that held its results in context lost 42 of 55.
