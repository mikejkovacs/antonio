# ⚠ W1 — the renderer cuts every London local row mid-sentence. A budget decision.

**Found 2026-09-14, during gate A's read.** Scenario 72 failed in BOTH arms because the
correction it tests ("the Accessible Priority List is a taxi-plate queue") lived only in the
row's store-only `notes`. Fixing that led to a scan of the same class, and the scan found
something larger than the class.

## The finding

`build_alpha_context.COMPACT_TRUNCATE_LOCAL` cuts `local_resources.plain_language_summary` at
**400 characters** in the served slice. It was set when local rows were one-sentence provider
blurbs. W1's authors wrote local summaries at full depth — 800–1,000 characters, routes and
caveats included — because that is what the brief asked for. Measured against the merged data:

| area | local rows | over 400 | chars cut | ≈ real tokens |
|---|---:|---:|---:|---:|
| london | 75 | **75 (100%)** | 40,027 | **16,678** |
| ottawa | 64 | 63 (98%) | 22,339 | 9,308 |
| waterloo | 69 | 68 (99%) | 21,150 | 8,812 |
| durham | 76 | 64 (84%) | 8,425 | 3,510 |
| niagara | 70 | 23 (33%) | 7,022 | 2,926 |
| york (W0) | 39 | 28 (72%) | 4,242 | 1,768 |

**293 W1 local rows are cut; 292 of them end mid-sentence.** West Lincoln's Care For A Ride
ends *"a working-age person with a disab […]"* — inside the wheelchair caveat. The cut is
silent: nothing validates, nothing warns, and the slice-size projector
(`w1_staged_slice_size.py`) treated the cap as the correct rendering and measured THROUGH it —
an instrument calibrated for size and blind to content, [[ingest-shape-blindness]] again.

## Why it is a decision and not a fix

Lifting the cap puts the dropped tokens back into the slices, and London does not fit:

| local cap | london | niagara | waterloo | durham | ottawa | worst prefix |
|---|---:|---:|---:|---:|---:|---:|
| 400 (today) | 136,157 | 141,147 | 123,612 | 120,648 | 73,296 | 381,702 |
| 800 | 147,249 | 143,714 | 131,711 | 124,145 | 81,575 | 387,804 |
| none | **152,835** | 144,073 | 132,424 | 124,158 | 82,604 | **393,390** |

London at 152.8K is past the 145K slice line raised this morning; the served prefix at 393.4K
stays under the 400K line with **6.6K of headroom**, which then becomes the binding number.
Every W0 area's slice changes too (york, toronto, hamilton, peel, simcoe, halton all have rows
over 400), so lifting the cap is a full re-gate: ~$40 at measured rates.

## Options

**A. Lift the local cap (set it to 1,200 as a guard, which cuts nothing today), raise the slice
line to 155K, re-gate both gates.** Ships every verified sentence. Cost ~$40 and a day; London
is then 6.6K under the prefix line and cannot take another depth pass without either the trim
proposal or retrieval. **Recommended** — cutting 100% of an area's local rows mid-sentence is
[[model-programs-full-depth]] violated silently, and the authors' depth was verified work.

**B. Keep the cap, cut at a sentence boundary instead of a character.** No budget change, no
re-gate of the covered areas (the W1 slices change slightly). Nothing ends mid-sentence, but
the same ~41K tokens of verified caveats and routes are still dropped, now tidily.

**C. Keep the cap and restructure 293 summaries so the first 400 characters carry the essentials.**
Honest in shape, but it is 293 hand edits of verified text and the authors would be writing to
a render rule rather than to the family.

Whichever is chosen, the authoring brief for W2 must state the served shape: which fields are
served, which are truncated, and at what length — a correction that only exists in `notes`
does not exist.

## DECIDED 2026-09-14 (owner): option A, without a re-gate

Caps lifted above every live maximum (local summary 1,600; diagnosis_gate_notes 1,600;
typical_annual_value_notes 1,200) — nothing is cut today and the caps remain as guards. Slice
line raised to 155K. Measured after regeneration: london 154,447 · niagara 144,742 · waterloo
134,397 · durham 127,579 · ottawa 83,793; core 242,247 (it carried eight cut rows too); **london's
served prefix 396,694, 3.3K under the 400K line** — tighter than the 6.6K projected above.

**The shipped bytes are NOT the gated bytes.** The gate (commit 045a637) ran on the truncated
rendering; this change alters every slice and the core. The owner chose to bundle the
validation into the next golden run rather than spend ~$50 on a second gate the same day. What
that leaves ungraded is narrow and characterisable: the same rows, same fields, same facts,
with sentences restored to their full length — no row added, moved or removed
(`check_shard_reconstruction.py` green). The risk is the model reading more and surfacing less;
the 834K control in gate A missing the guide-dog canary is the reason it is a risk and not a
nit. **The next golden run must be read with that in mind: it is the gate for this change.**
