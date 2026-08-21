# Ottawa candidate register v2 — summary

**Written 2026-08-21. The convergence curve is first because its absence is what hid the defect
three times.** Three consecutive attempts to rebuild this register reported success and left the
file unchanged at 409 rows with no summary. Nobody could see that, because the arithmetic that
would have shown it was the artifact nobody wrote.

## 1. Convergence curve

| stage | rows | delta | what it swept |
|---|---:|---:|---|
| pass 1 consolidation (`ottawa_pool.csv`) | 396 | — | the six E0d modalities + the axis sub-agents (files `01`–`10`, `_subagent_axis*`) |
| v2 rebuild, agent-appended | 409 | +13 | passes 2–3, **claimed complete** |
| v2 rebuild, mechanically completed | **451** | **+42** | the same passes 2–3, parsed rather than summarised |
| prose-only residual (not in the register) | — | +67 leads | names bolded in finder prose that never got a block |

**The rebuild was 13 of 55 = 24% complete when it reported done.** Every one of the 42 recovered
rows comes from a pass-2 or pass-3 file; **not one comes from pass 1**. That is a real and
reassuring result about the other half of the pipeline: the 396-row pass-1 consolidation captured
its passes completely. The failure was isolated to the append.

## 2. ⚠ OTTAWA HAS NOT CONVERGED — the two-dry-pass gate is not met

The finder brief ships an area only after **two consecutive dry passes**. Pass 3 was recorded as
dry. It was not:

| pass | new candidates recovered | of which `high` |
|---|---:|---:|
| pass 2 | 32 | — |
| **pass 3** | **10** | **4** |

Pass 3's ten include the Tenant Support Registry, OCHAP, HAE Canada, and two hospital-based
programs. **Ottawa needs at least one more finder pass**, and the pass that follows it must be
dry before this area goes to verification. Recording pass 3 as dry was an artifact of the same
missing arithmetic — the pass wrote its blocks, the append dropped them, and "no new rows in the
register" was read as "no new findings".

## 3. What the extractor is, and what it is not

`scripts/w1_extract_pool_candidates.py` parses `### <Name>` blocks and maps the finder brief's
fixed `- **Field:**` labels onto the 17 register columns. It is parsing, not judgement:

- every row carries `provenance` = `source file :: heading`, so any row can be read back to
  the sentence that produced it;
- every row is `VERIFY-FIRST`. **Nothing is dispositioned by machine.** These 42 rows have not
  been verified, deduplicated by judgement, or scope-ruled — they are visible, which is the
  entire claim being made for them;
- `confidence` was normalised to the enum; where the finder qualified it in prose, that prose is
  preserved in `rationale` rather than discarded. One row is `low` and **does not ship**;
- one block (`O423`) turned out to amend `O060` rather than add anything, and is retagged
  `kind=amendment` / `AMEND-O060` so it is folded in, not shipped as a row.

**It cannot see a candidate that never got a heading.** 67 such names sit in
`ottawa_prose_only_leads.csv` with their surrounding context — `Patro d'Ottawa`, `RISE Ottawa`,
`Carefor Health & Community Services`, `Sexual Assault Support Centre of Ottawa` among them.
`Shared Care` is the worked example: it appears in **7 finder files and 0 headings**, which is
why the earlier grep spot-check found it missing and the extractor still does not surface it.
That list is a lead pile, not a finding pile.

## 4. The extractor was wrong three times before it was right

Recorded because each failure is a matcher-design trap that will recur, and because the first
version's output was *confidently* wrong in the direction that looks like diligence:

1. **Normalising away the identifying words.** Stripping `program`/`services`/`centre`/
   `association` before comparing removed exactly what makes a name a name. Output: 177
   "missing" candidates; the first six spot-checked were all already in the register.
2. **Keeping the whole heading as the name.** Finder headings are `Name — a sentence about why
   it matters`. The tail fed generic words into the matcher, where they match anything.
3. **Comparing against the register as one flat blob.** Across 409 rows almost any two ordinary
   words co-occur somewhere. AccessMHA was suppressed on `regional` + `coordinated` + `access`
   scattered across three unrelated rows.
4. **Treating a rare token as decisive.** `registry` is rare in the register — because it belongs
   to the *Social Housing* Registry. Rarity says a word is unusual; it never says this thing is
   present.

Final rule: match **per row**, and require the heading's **lead token** — the organisation's own
name — to be in that row. Measured both directions against `grep` on the real register:
**5/5 confirmed misses surfaced, 0/5 confirmed-present rows re-reported.** Frozen as a self-test
that runs on every invocation, and the self-test is itself proven to bite (re-introducing the
blob matcher fails it).

## 5. Where this leaves Ottawa

- [x] register mechanically complete against every headed block in all passes — 451 rows
- [x] pass-1 consolidation verified complete (0 misses)
- [ ] **one more finder pass, then a dry pass** — pass 3 was not dry
- [ ] the 67 prose-only leads triaged into blocks or dismissed with a reason
- [ ] freeze
- [ ] adversarial Fable critic (≤2 shippable finds + category-axis enumeration)
- [ ] verification to the six-test bar

**The critic does not run until the register has converged.** Running it against a pool with a
known-live pass would measure the critic against a moving target and bank a false convergence —
which is the failure this whole summary exists to have caught.
