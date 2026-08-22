# Waterloo Region — PASS 2 thin axes — HUNT RECORD

STATUS: IN PROGRESS (2026-08-21). Model: claude-opus-5. Sub-agents: none.
Re-saved as findings land.

## Method note before anything else
211 was NOT used for discovery (owner decision, 2026-08-21). Where a pass-1 file recorded a
211/healthline record on one of my axes I treated it strictly as a POINTER and re-confirmed
first-party on the organisation's own site before writing a block. Recall loss is stated per
axis below rather than absorbed.

## ⭐ FIRST FINDING OF THE PASS — a parser defect, not a coverage gap
`09_axes_gapclose_subA.md` (home-delivered meals) and `09_axes_gapclose_subB.md` (food security)
are BOTH written with `## ` headings, several with a numeric prefix
(`## ⭐⭐ 1. Community Support Connections — Meals on Wheels`).
`scripts/w1_extract_pool_candidates.py` line ~`re.split(r'^#{3,4}\s+', text, flags=re.M)` matches
`###` and `####` only. **Neither file contributes a single row.** Verified:
`grep -c '^### ' 09_axes_gapclose_subA.md` → 0, `09_axes_gapclose_subB.md` → 0, and neither
"Community Support Connections" nor "Food Bank of Waterloo Region" appears in
`waterloo_pool_v2.csv` (135 rows, enumerated).
⚑ Two of my nine "thin" axes were therefore BLIND SPOTS OF THE REGISTER, not of the sweep.
That distinction is the point of pass 2 and it should be checked in every other W1 area before
anyone reads a zero as an absence.

