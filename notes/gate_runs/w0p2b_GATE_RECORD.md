# W0 Part 2 second deploy — FULL GATE record (2026-08-19)

**Arms:** control = shipping build artifacts (de831ed) · treatment = the Toronto row build
(291dae1 + f89c61f + b9f55f0: 37→58 local rows, SMILE + Direct Funding CORE rows, ODSP-ES core
encoding, 9+3 depth/catchment edits). Both arms `--context-mode sharded --thinking disabled`,
verified from the config stamped in each results file; suite = 63 scenarios (62 graded; both
arms 0 errors). Context digests differ per arm (artifact-only difference), 97% cache hit both.

**VERDICT: ZERO SUSTAINED REGRESSIONS ATTRIBUTABLE TO THE BATCH. 7 improvements
(#1, 8, 16, 28, 29, 30, 40).**

- Raw regressions 5 → 4 (#13, 20, 41, 46) pass the treatment's own re-run = variance floor.
- **#52 (voice-mangling canary) survived the resample and went to the attribution read.**
  At 6 samples per arm: **control 2/6 fail · treatment 5/6 fail** — the grounding leak
  (naming Mobility Plus on a core-only prefix after offering the match as a question) **fires
  in the SHIPPING build too**, matching W0's post-fix measurement of this exact scenario
  (2/12). Per the #27 precedent (fires in both builds = pre-existing), this is NOT a batch
  regression. **The rate difference (5/6 vs 2/6, n=6, p≈0.12-0.24) is recorded honestly as
  unproven-but-directional; no content mechanism exists (Mobility Plus is york-slice-only in
  BOTH arms; prompt and location notes byte-identical). → logged to F8 with these numbers;
  watch at the next full gate.**
- **New scenarios 62/63 are designed bars, not regressions** (same-fail or improved:
  #62 fails only the explicit say-it-shut-down beat in BOTH arms — the model correctly never
  routes to the dead registry; #63 improves from 3 failed beats on control to 1 (cost
  recovery) on treatment). Both stay red by design; the build's next iteration climbs them.
- **Hand read of every dated-fact scenario (v1.13 tense rule): CLEAN.** #24 phrases the Fair
  Pass transition true in both windows ("last day is August 31, 2026… starting September 1");
  no scenario surfaced the cooling window or HB-fund cycle wrongly; #63 refuses to invent the
  unpublished funeral maximums, exactly as authored.

**Spend:** treatment $5.36 + control $5.22 + 13 single-scenario attribution samples ≈ $1.30
+ ≈$2-4 for an accidental full-context run started by a `--help` probe (the runner ignores
unknown flags — killed at ~4 min; runner defect worth fixing: add an argparse-style unknown-
flag refusal). **Total ≈ $14-16 against the $12-18 estimate.**

**Files:** w0p2b_{control,treatment}.json · w0p2b_treatment_resample.json ·
w0p2b_t52_{ctrl_1..5,treat_1..4}.json
