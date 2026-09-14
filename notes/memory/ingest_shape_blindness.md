---
name: ingest-shape-blindness
description: "Twelve measured ways an ingest step silently discarded finished finder work. Every one was a PROXY standing in for the real question. ~204 KB lost across three areas before anyone noticed."
metadata:
  type: feedback
---

**W1, 2026-08-2x. An extractor turning finder markdown into register rows lost work twelve
distinct ways** — heading depth, label prefixes (`⭐ CANDIDATE — X` became the name `"CANDIDATE"`),
register-id prefixes, a meta-word filter, a "gap" row read as proof of presence, a flattened
haystack, rarity-weighted matching, a 4-character token floor, prose-only mentions, markdown
tables, corrections having no shape at all, and **field values being multi-line**.

**Why:** *every one was a convenient assumption about HOW finders write, standing in for the real
question.* Depth is not what makes a block a candidate — its FIELDS are. A length floor is not
what makes a word identifying — acronyms often are the whole name. "A field value is one line" is
not true of anything a brief asks for reasoning about.

**Measured cost:** ~204 KB across three areas invisible on heading depth alone; one 46 KB file
covering five axes contributed **zero** rows; rows the parser built were **34–57% empty** on their
headline evidence fields against 3–7% for hand-consolidated rows.

**Two defences, and neither is optional:**
1. **The writer checks that the reader can see them.** The finder brief now requires running the
   ingest tool against your own output before reporting. One finder did this unprompted and caught
   three defects in its own headings; two others discovered afterwards their work had been invisible.
2. **The tool reports its own silence** — any file holding candidate-shaped blocks that has never
   contributed a row.

**Neither defence found tables or the label vocabulary.** Adversarial critics did. **A register is
not a faithful record of a sweep until something proves it is**, and convergence read off an
unfaithful register is a false convergence — see [[convergence-is-counting]] if that gets written.

**The generalisation worth carrying:** an instrument must be calibrated in BOTH directions before
its output is trusted. Take names `grep`-confirmed ABSENT and names `grep`-confirmed PRESENT and
require the tool to get both right. The first version of this extractor reported 177 missing
candidates and the first six spot-checked were all already carried.

**Thirteenth way (2026-09-14):** the renderer's truncation cap. `COMPACT_TRUNCATE_LOCAL` cut
293 W1 local summaries at 400 chars, 292 mid-sentence, ~41K verified tokens — and the slice-size
projector, built to measure "through the renderer's own rules", measured through the cut and
called the areas fitting. Size and loss are one measurement. Method item 139.
