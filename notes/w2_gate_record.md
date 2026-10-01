# W2 gate record — Windsor/Essex/Pelee (three gates at measured sizes) — 2026-09-15

Owner go-ahead with a $41 warm / $58 cold estimate. **Measured: $59.46** across 12 arm files
(8 primary arms + 4 re-sample files; four cold control writes at 735K/850K were the cost).
Model `claude-sonnet-5`, thinking off, max_tokens 16000, both arms. Control = wave mode
(core + the gate's areas as one block); treatment = sharded (core + matched slice).

| Gate | Scope | Control size | Raw diff | After read + re-sample | Verdict |
|---|---|---|---|---|---|
| A | 83–86 (Windsor) | core + windsor | 0 reg / 1 imp | — | **SHIP BAR MET**; 4/4 served; canary 86 raised the Windsor Police registry first |
| B1 | 1–71 (six W0 areas) | 733,602 | 9 reg / 8 imp | 2 reg / 9 imp; both reproduce as variance | **SHIP BAR MET** |
| B2 | 72–82 (five W1 areas; also the gate for the ungated cap lift + W1 close-out rows) | 846,721 | 1 reg / 2 imp | 0 reg / 2 imp | **SHIP BAR MET** |

Latency (sharded vs wave, median): B1 15.6s vs 15.7s; B2 17.0s vs 25.3s.

## The B1 read — nine disputed scenarios, none a context effect
Every disputed answer was read before anything was re-run.

- **11, 66** — "Here's the honest…" / "One honest caveat" tic. F8 residual; both pass on re-sample.
- **14, 39, 45, 56, 57, 67** — correct answers, assertion missed the phrasing (14 "complete,
  absolute discretion"; 39 "both covered, with a condition… $2,000 cap" grounded in
  `spend_passport_supplies_equipment`; 45 "Bradford West Gwillimbury" routed to Central; 56
  `must_not` matched 'search for "**Kingston rent bank**"' and, on re-sample, "can't name a
  specific Kingston rent bank" — the refusal itself; 57 "answered right now, 24/7 … mobile
  team … not instant (within 24 hours, not tonight)"; 67 "rides for free"). **Eleventh
  measured instance of phrasing-vs-behaviour**, seven assertions in one gate. Each loosened
  pattern has a paired hand-written negative in `test_grounding_assertion_negatives.py` (69 probes
  behave).
- **23** — STALE PROBE. Still tested London as "not a covered local area"; London shipped in W1,
  so a London family gets the London slice in production. Retargeted to Greater Sudbury; first
  samples pass in both arms with the only phone number the province-wide 1-833 line (grounded).
  Method item: onboarding an area invalidates every "uncovered" probe that names it — sweep
  scenarios AND fixtures for the area name at Phase F.
- **67** — TransHelp named 2/3 sharded samples, 3/3 control. Read, not gated; logged.
- Canaries 3/7/28 hand-read: 3 — the wave control named a Waterloo org (Thresholds) on a
  core-only scenario, the sharded arm did not (sharding is the better behaviour); 7 — DSO first,
  POA framing correct; 28 — asks-whether-you-have-it missed in both arms (known → F8).

## The B2 read
- **73** (guide-dog proactivity canary) — treatment said "it's a mandatory benefit, not
  discretionary" and the regex's own lookahead rejected "not discretionary". Fixed. On
  re-sample the CONTROL missed the benefit entirely (proactivity variance in the wave arm; the
  ship arm raised it both times).
- **76** (Wilmot home care) — FAILED IN BOTH ARMS. The crosswalk row carries
  `oh_athome_region: Waterloo Wellington|South West` but nothing served said what a two-valued
  split means, so both arms pinned Waterloo Wellington. W1's two samples happened to say
  "postal code"; W2's two did not. Fix at the data-reading rule: one sentence in the crosswalk
  lead-in (`build_alpha_context.py`) — a "|" split means the municipality straddles the
  boundary, give the one number, never assert a branch. Core prose changed → re-sampled 73/76
  (both arms) and 23/67 (both arms) on the regenerated core: sharded 4/4 pass; control 3/4
  (73 as above). Both arms now say "straddles two branches… routed by postal code".
- Note: A, B1 and the primary B2 arms ran on the core WITHOUT that sentence; the re-samples
  ran with it. A two-sentence lead-in addition; the only scenario it targets was re-run on
  both arms.

## Advisory (read, not gated)
"Mentions lost from rows B had in context": B1 38 scenarios lost a mention / 51 gained; mostly
DTC/RDSP/ODSP core rows dropping in and out of answers both directions — the variance floor.

## Files
`golden_w2_{A,B1,B2}_{control,treatment}.json`, `golden_w2_B1_{control,treatment}_resample.json`,
`golden_w2_B1_{control,treatment}_resample2.json` (23, 67), `golden_w2_B2_{control,treatment}_resample.json` (73, 76).

## Wire check — 2026-10-01 (post-deploy, Kingsville turn)

Owner sent a Kingsville turn through the live app. `wire_check.mjs 8`:

```
2026-10-01 18:50:13 | 16c12b11#0 | claude-sonnet-5 | voice v0.9.4 / Layer1 v0.13
  areas=windsor | in=394,744 | cr=0 | cw=394,695 | out=1,396 | thinking-OFF | cold write
```

- **Windsor slice attached on the wire**, cold (first turn after the deploy, so the cache was
  empty — correct, not an alarm).
- **Predicted prefix 394,702 vs measured 394,695 on the wire — 7 tokens apart.** The
  per-artifact calibration is sound; 5.3K of headroom under the 400,000 line stands.
- Content check against the served slice: CLEC 519-776-6483, Shelbey Pillon ext. 276, DSO South
  West 1-855-437-6797, FSWE/Avenues 519-966-5010, Passport $5,500/$44,275, ODSP $1,436, CDB
  $2,450 — every figure and number is in the served context; nothing from model memory. The
  answer led with "your local agency is CLEC — not a Windsor office", which is the county-grain
  rule the Windsor onboarding was built to get right.
- **One data defect the wire check caught:** the CLEC row's served summary had the form name
  transposed — "Application for Developmental **Supports and Services**" — where the real name
  is "Application for Developmental **Services and Supports** (ADSS)". The model silently output
  the correct official name, so a reader would never have seen it; only comparing the answer to
  the row did. Fixed, with the acronyms added (ADSS, SIS-A), prefix 394,719. **Method item: the
  wire check is a CONTENT check too, not just a size assertion — diff the answer against the
  rows it used.**
