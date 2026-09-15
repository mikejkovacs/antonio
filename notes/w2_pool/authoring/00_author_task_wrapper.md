Read these files IN FULL, in this order, before anything else:
  /Users/michaelkovacs/Developer/Antonio/notes/w1_pool/authoring/00_authoring_brief.md        — the authoring brief (staging files, which table, ids, the seven rules, the quality bar)
  /Users/michaelkovacs/Developer/Antonio/notes/w2_pool/authoring/00_w2_authoring_addendum.md — the served shape (caps; notes is never served; the role enum), the area's rules, ids, output. Where it disagrees with the brief, it wins.
  /Users/michaelkovacs/Developer/Antonio/notes/w2_structural_addenda.md                    — the twelve structural rules for this area
  /Users/michaelkovacs/Developer/Antonio/notes/w2_pool/authoring/windsor_batch<N>_INPUT.csv  — your rows (register fields + verdict · what_moved · verify_notes)
  /Users/michaelkovacs/Developer/Antonio/notes/w2_pool/windsor/verify_batches/batch_<N>_verdicts.md — the verifier's full write-up per row: catchment per municipality, both-sides quotes, the served-summary sentence. This is your primary source; what_moved is its digest.
  The headers of /Users/michaelkovacs/Developer/Antonio/data/programs.csv and data/local_resources.csv, and three existing Windsor-shaped rows for style: `grep -m3 "prog_london_\|loc_middlesex" data/programs.csv data/local_resources.csv`.

Repo: /Users/michaelkovacs/Developer/Antonio. MODEL: claude-opus-5, named. No sub-agents.

Author every SHIP / SHIP-WITH-CORRECTION / SHIP-THIN row in your batch into
  notes/w2_pool/authoring/windsor_batch<N>_programs.csv
  notes/w2_pool/authoring/windsor_batch<N>_local_resources.csv
and every EDIT into notes/w2_pool/authoring/windsor_batch<N>_EDITS.md (target id, the change, the source). Write EARLY, re-save after every few rows, never touch data/, never commit. The tone is the nurse-by-your-side (memory: caregiver-warm): direct, warm, competent; lead with what they get and what to do; no invented jargon, no performative empathy, no hedging that adds nothing; plain words. A `plain_language_summary` opens with the wrong-door refutation where there is one. Every `serves_municipalities` token is one of the nine exact spellings; every URL is one the verifier loaded; every phone is the one the verdict settled on (read the tel: note). `confidence` is the verifier's. `last_verified_date` = 2026-09-14.

Before reporting: (1) check every id in your files is absent from data/ (`grep -c "^<id>," data/programs.csv data/local_resources.csv` → 0) and unique within your file; (2) check every serves_municipalities token against the nine; (3) check no summary exceeds its cap; (4) count rows per table. Your final message is data for the orchestrator: rows authored per table, EDITs written (target ids), ids used, any row you could not author and why, and the three rows whose served summary carries a wrong-door refutation.
