# W0 Part 2 — the Toronto retro sweep's raw pool (committed, not summarised)

**Committed because runbook v1.12 makes it a Definition-of-Done item**, and that item exists
because E0d published "102 adjudicated-shippable finds", committed its scorecard, and did not
commit its 247 candidates. W0 Part 1 could itemise ~65 of them and reported the rest lost; they
survived only because an uncleaned machine still had that session's scratchpad.
**A measurement you cannot re-derive is a number, not evidence.**

This directory is the sweep's complete work product, verbatim, before curation. 1.1 MB.

## What ran

Seven finder agents on the six E0d-measured modalities plus a gap-filler, each with sub-agents
(declared, one level deep), then a **Fable adversarial critic** over all of it.

| file | modality | measured precision that justified running it |
|---|---|---|
| `01_municipal*` | municipal sites | 100% (18/18) — never thinned |
| `02_211index*` | 211 / community index | 65%, the biggest single contributor |
| `03_cmsm*` | the CMSM / social-services administration layer | 54% |
| `04_provlocal*` | provincial programme → local delivery agent | 52% |
| `05_news*` | local news + council/staff reports | 50% |
| `06_snowball*` | agency snowball | 32% precision, highest volume |
| `07_gapfill*` | — | not a modality: the named list of work the others left unswept when they hit the search ceiling |
| `08_critic.md` | adversarial critic (Fable) | the convergence test |
| `00_*` | the briefs, the inventory at sweep time, the orchestrator's own verified corrections, and the City's own 41-programme enumeration read in a browser |

Funding aggregators were deliberately NOT swept (measured 4 shippable of 33; the province-wide
funder register is already built).

## How to read it

- The `*_hunt.md` files are the hunt records — **every query and URL including the empty ones**.
  They are what makes an absence in this sweep different from a silence.
- The candidates are inside the main files, structured per the shared brief. **The consolidated
  register was NOT produced**: the assembling agent was interrupted twice and then the session hit
  its monthly spend limit. That is a gap, and it is recorded rather than hidden — the pool is here
  in full, so the register is re-derivable, which is the whole point of committing it.
- Nothing here has been curated for scope. Read `08_critic.md` first: it corrects several finder
  claims, including two that reverse a finder's own correction.

## The critic's verdict

**Converged on breadth: 0 evidence-complete new shippable rows, against a ≤2 threshold.** What the
sweep still needed was the correction pass — one finder correction was itself wrong, one warning
was inverted, and two evidentiary claims needed re-labelling before any row could be written.

**One structural criticism in `08_critic.md` §3.1 is itself stale**: it says finder 07 "delivered a
4-line stub with zero candidates". 07 was still writing when the critic read it and its final file
is 30 KB, including the recovered DSO Toronto Region agency list. The rest of §3 stands.
