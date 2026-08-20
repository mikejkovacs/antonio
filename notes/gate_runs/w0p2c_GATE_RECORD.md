# W0 Part 2 THIRD deploy — tier-1 four-area build + CDCP core fix — FULL GATE (2026-08-20)

**Arms:** control = shipping build (c18ee94) · treatment = tier-1 build (178 rows + 7 interactions
+ ~79 edits across hamilton/peel/york/simcoe + the Healthy Smiles×CDCP core correction f137cd7).
Both `--context-mode sharded --thinking disabled` (stamped in the results files); suite = 70
scenarios (64-71 new, two per area); 70/70 responses, 0 errors, both arms.

**VERDICT: PASS — zero sustained regressions attributable to the batch; 5 improvements.**

- Raw 9 → 5 dissolve on the treatment's own re-run (#1, 27, 28, 46, 52 — incl. both known
  flake classes going quiet, supporting the variance reading of yesterday's #52 rate note).
- 4 survivors, all adjudicated at 3-4 samples/arm + hand read:
  · **#11** — the assertion under-matched ("travels with HIM" vs `travels with you`; "same
    across CANADA" vs `same across the country`); the behaviour is fully present and quoted in
    the record. **Fifth measured phrasing-vs-behaviour instance → logged for paydown away from
    a gate (the #38 precedent). Not a regression.**
  · **#15, #48** — the F8 performative-honest tic; fires in the CONTROL samples too (1/3 on
    #48); no prompt text changed in this batch; stochastic residual, rates logged.
  · **#41** — the 3200-char progressive-disclosure cap; fires in the control too (1/3); the
    #37 family (length variance, slightly fatter answers with richer slices). Candidate for
    the #37 treatment (human review + runaway guard) at paydown.
- **Hand read (v1.14 tense rule): CLEAN** — #24 phrases the Fair Pass retirement true in both
  windows; no scenario surfaced a dated fact wrongly.
- The CDCP core fix is served; no assertion depended on the old exclusion claim (grepped).

**Spend: ≈$15.1** ($6.87 treatment + $5.91 control + ~$0.9 nine-id resample + ~$1.4 sixteen
single-scenario attribution samples) — above the $12-14 point estimate, inside the $12-18
historical full-gate band; the delta is attribution sampling, i.e. the gate working.

**Assertion paydown queue (away from any gate):** #11's federal-portability regexes (add
him/her/them pronouns + "across Canada"), #41's cap → the #37 treatment, and the tic-class
rate log to F8.
