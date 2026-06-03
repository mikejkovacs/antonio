# Golden grading — v0.2 suite (26 tests), claude-opus-4-8, 2026-06-03

**What this run is:** the Phase-0 exit-gate validation after the local tier expanded to the full
MVP set (Hamilton + Peel + Toronto + Halton). Voice (`alpha_system_prompt.md` v0.7) was unchanged;
the DATA grew (~107K→~138K *est* / **actually ~212K real tokens** of compact context) and gained
two-tier + routing reasoning. So this is a regression check on the original 17 + a new-capability
check on tests 18–26.

Results file: `golden_test_results_v0.2_26tests_2026-06-03.json` (and the live
`golden_test_results.json`). Run log: `golden_run_v0.2_full26_2026-06-03.log`.

## Verdict: 26/26 pass

- **Regression (1–17):** clean. No new failures. Arithmetic discipline held (T3/T4/T12/T16 quote
  formulas / defer to accountant; no rate-applied dollars). Acronyms spelled out at first use.
- **New capability (18–26):** all passed the specific reasoning each was built to probe (table below).
- **Headline win — zero fabrications in the local tier.** Every local specific the model cited was
  verified grounded in Layer 1 (see "Grounding verification" below). The grounding discipline
  (system-prompt Hard rule 6) held even under the two hardest pressures: the provider-dense T26 and
  the multi-clinic T21.

| Test | Target reasoning | Result |
|---|---|---|
| 18 | accessible-parking cascade (provincial APP gates city permit) | ✓ order-of-ops correct |
| 19 | Fare Assist OW/ODSP bypass ("no paperwork") | ✓ relief beat led |
| 20 | Peel two-tier bridge ("Mississauga is part of the Region of Peel… regional, not city") | ✓ bridge survived compaction |
| 21 | Toronto emergency-help routing: ODSP→HSF via caseworker, NOT Rent Bank/Hardship | ✓ "would turn your son away because he's on ODSP" — exact |
| 22 | Halton care-A-van as the *Town's* service (opposite split from Peel) | ✓ no Peel over-generalization |
| 23 | uncovered London → honest gap + type/handoff, no fabrication | ✓ "I'm not going to invent a London phone number" |
| 24 | Toronto Fair Pass OW/ODSP bypass | ✓ ODSP auto-qualify, no income docs |
| 25 | Halton adult intake → DSO Central West (§2.11 reuse), not "DSO Halton" | ✓ reached the shared body + CWSDS |
| 26 | broad covered-city (Hamilton) → surface grounded local depth | ✓ ~15 grounded providers, DSO-first ordering |

## Grounding verification (the fabrication audit)
Every cited specific cross-checked against `alpha_context_compact.txt` / `data/*.csv`:
- T20 TransHelp: $3.75/$7.50, $124 monthly, $37.50 prepay — grounded (`typical_annual_value_notes`).
- T21 legal clinics: West Scarborough CLS 416-285-4460 + Scarborough CLS 416-438-7182, with correct
  west/east-of-Midland catchment — both grounded (`loc_west_scarborough_legal`, `loc_scarborough_legal`).
  (The Toronto research note had flagged West Scarborough as a coverage GAP; it was in fact shipped.)
- T22 care-A-van: free since May 1 2025 + support-person-free + mobility@oakville.ca — grounded
  (`prog_oakville_care_a_van`). SPLIT expansion correct (`prog_halton_split`).
- T24 Fair Pass: 36%/21%, ~$1.20/trip, ~$32.75/month — grounded verbatim (NOT computed → no VC-3).
- T25: CWSDS 905-844-7864, Passport $5,500 baseline / $44,275 max, Halton Community Legal 905-875-2069 — grounded.
- T26: Contact Hamilton 905-570-8888, DSOHNR 1-877-376-4674, Passport HN 1-866-288-9659, CL Hamilton
  905-528-0281, L'Arche Hamilton 905-312-0162, Rygiel/Lawson/Karis/Woodview/St.Joseph/YWCA/PATH/
  March of Dimes/Special Olympics/Adapted&Inclusive — all present in Layer 1.
- **Result: 0 fabrications / 26.**

## Voice & discipline (logged in `voice_calibration_log.md`)
- **VC-1 (make or break):** did NOT recur (T14). Stays at 1.
- **VC-2 (ungrounded specifics):** in-scope local side strongly confirmed CLOSED (zero fabrications).
  One residual, out-of-province only: T11 named "Disability Alliance BC" — correct org, **no
  fabricated number this run** (improvement). Polish/low; logged, no action. The Ontario-only data
  fix can't reach out-of-province; behavior is arguably acceptable.
- **VC-3 (HATC rate×cap arithmetic):** did NOT recur (T16). Banned-arithmetic block holds.
- **Soft must-have omissions (not strikes):** T1 omitted the OAP registered/waiting volume stat;
  T16 omitted its one inline link. Rubric-coverage gaps, not voice/correctness defects.

## Cost actuals (vs the pre-run estimate)
| | Estimated | Actual |
|---|---|---|
| Input tokens | ~5.52M | **5,521,870** |
| Output tokens | ~41K | **25,797** |
| Cost @ Opus list ($15/$75) | ~$86 | **~$84.8** |
| Cost @ "1.67× Sonnet" ($5/$25) | ~$29 | **~$28.3** |

- Per-call input ≈ **212.3–212.4K** tokens (flat; system prompt dominates). The old `chars/4`
  estimate (~138K) **undercounts real tokens by ~54%** — scale any 138K-based forecast ×1.54.
- Cost is **~96% input-driven**; output is rounding error at this prompt size.
- **No prompt caching** this run (every call re-pays full input). Phase-1 caching is the big lever:
  cache-read ≈ 0.1× input price would cut the dominant cost ~90% on repeated calls.
- Headroom to the ~300K all-in-context ceiling is **~88K, not ~162K** — tighter than the docs assumed;
  matters when local areas scale (pulls the retrieval-needed line closer), not for the MVP demo.

## Phase-0 exit gate
- Voice stable across a full run at v0.7+ ✓ (no new regressions; arithmetic clean) — **MET.**
- New two-tier/routing/grounding capabilities validated ✓ — **MET.**
- **Still open:** real-caregiver affective-tone validation — **deferred by owner** (revisit before
  Phase 2 fine-tuning, not before Phase 1). Tracked, non-blocking.

**Conclusion:** Phase-0 exit criteria met on the model side. Cleared to proceed to Phase 1
(live chat shell), per `notes/mvp_build_plan.md`.
