# W0 Part 2 resume session — durable state (written 2026-08-19, pre-compaction)

**This file is the recovery anchor if the coordinating session's context is compacted or lost.
Everything below is also true in the repo; this is the index to it.**

## OWNER'S STANDING INSTRUCTIONS (2026-08-19, evening)
Verbatim intent: **"push, complete number one and number two, and come to me with the estimate
for number three."** Meaning:
- **PUSH the gated Toronto batch** — AUTHORIZED. (Gate record: `notes/gate_runs/w0p2b_GATE_RECORD.md`,
  PASSED, 0 sustained regressions, 7 improvements, ~$14-16.) Then run the post-deploy live
  grounding probe (a real conversation about an uncovered area; answer must name no local
  program, answer-first-ask-second; read the Neon row back).
- **#1 — wave close-out assembly**: five-area cost table vs the 40-50% assumption · plan-of-record
  update (`notes/ontario_expansion_plan.md` W0 Part 2 section) · **runbook v1.14** consolidating
  `notes/w0p2b_runbook_items.md` (43+ items; per-area files added more — Hamilton appended its
  own 9, Simcoe filed 17-21 in its numbering; reconcile at the edit) · memory update.
- **#2 — the four-area ROW BUILD**: verification fan-out over the four registers' SHIP piles,
  then central authoring (Halton/Toronto-batch style: add-script + edits script + dispositions +
  scenarios + regenerate + audit).
- **#3 — the build's GATE: bring the owner the ESTIMATE, do not run it.** Paid stop point.

## STATE OF THE SIX AREAS
| area | status | register | dossier |
|---|---|---|---|
| Halton | DONE + LIVE (Part 1) | — | notes/dossiers/halton.md |
| Toronto | rows COMMITTED + GATED, push authorized | toronto_pool_FULL.csv (429) | notes/dossiers/toronto.md (§8 = build record) |
| Hamilton | CONVERGED at bar | hamilton/hamilton_pool.csv (284; +10_sub_a_conditions.md late file — see dossier addendum, incl. the Epilepsy SCO verdict CONFLICT to reconcile) | notes/dossiers/hamilton.md |
| Peel | ACCEPTED BY RULING (breaker) | peel/peel_pool.csv (288; + 10_sub_a_axis3_agencies.md late file — see dossier addendum) | notes/dossiers/peel.md |
| York | swept NOT converged (3 critics; label honest) — orchestrator FINALIZING dossier now | york/york_pool.csv (353+; Z1/Z2 in 15/16 files may still need folding) | notes/dossiers/york.md |
| Simcoe | ACCEPTED BY RULING (trend) | simcoe/simcoe_pool.csv (348) | notes/dossiers/simcoe.md (§9h = ruling) |

## MEASURED RETRO COSTS (tool calls vs E0c 2,715; breaker 2,400 never tripped)
Toronto ~800 (29%, bound) · Hamilton ~880 (32%, efficiency — no search exhaustion) ·
Peel ~2,150 (79%, incl. 2 critic loops) · York ~1,180 pre-loops → final in its dossier
(3 critics + axes; ~1,800+ at last report) · Simcoe ~1,430 (53%, bound — concurrency refusals).

## GATE / DEPLOY STATE
- Live prod = de831ed. Local main = gated build (Toronto batch + ODSP-ES + SMILE + Direct
  Funding core rows). ~170+ local commits ahead of origin — the push publishes all of it.
- Gate arms banked: notes/gate_runs/w0p2b_{control,treatment}.json + resamples + 13 t52 samples.
- **#52 residual logged**: pre-existing grounding leak, control 2/6 vs treatment 5/6 —
  directional-unproven, watch at next full gate (→ F8).
- Scenarios 62/63 are designed red bars (62: say-the-registry-shut-down beat; 63: cost-recovery
  beat). Suite = 63 scenarios.

## BUILD-BATCH COMPOSITION NOTES (for #2 and the #3 estimate)
- SHIP piles: Hamilton 141 · Peel 142 (+11 late-file) · York ~96 (127 NV after registry-currency
  re-mark) · Simcoe 158. Expect ~25% verification movement (measured three times).
- CATCHMENT FIXES: 17 Simcoe rows (5 must NOT be touched — per-row verdicts, SNOWBALL-06-A);
  French school-board rows (MonAvenir/Viamonde scoped Hamilton-only — create NEW area rows,
  do NOT widen, §4A); loc_reena York-scoped-as-Toronto; LOFT note fix rides its catchment
  extension; loc_findhelp_211_central extends to Peel+York(+Durham later).
- CORE-TIER CANDIDATES (composition decides narrow-vs-full gate): CRA/RBA METC change (needs
  CRA confirmation) · Epilepsy Ontario provincial row · Barrie/Orillia covered-flag question
  (owner call, full gate) · One Stop Talk promotion (parked earlier).
- LIVE-WRONGNESS corrections eligible for the ratified corrections-pass rule if the build
  slips: prog_york_home_repair_program (dead program, URLs must be emptied/repointed) ·
  prog_york_mobility_on_request stale fares · Empower Simcoe supportyourway.ca route.
- OWNER FLAGS parked for close-out: Matthews House (IN at program level, quotes in Simcoe
  files) · A-Way/Fresh Start scope exclusions (V3 §D4/D5) · Chai Lifeline class ·
  emergency_services_registry standing grid cell (Peel dossier) · ADJ-15 Chigamik ruling
  condition.
- Phone ledger: 100+ lines across areas, consolidated call batch on owner cadence.

## IN-FLIGHT AGENTS (resumable by SendMessage id; all deliverables are FILES, so loss = resume)
York orchestrator: a172e5d2fc9faacab (finalizing dossier; report imminent).
All other orchestrators/finders: COMPLETE.

## STANDING RULES THIS SESSION PROVED (do not relearn)
Early-write unconditionally, at every tree level · timestamp the diff (4 instances) · quote
both sides of a correction · registries are existence/catchment evidence, not currency · a 200
is verified by its BODY (nav-chrome/casino/security-challenge/fake-jina-200 = four variants) ·
enumerate registers, never grep by geography · name the grain of every absence · own-site leg
over every named-and-checked list · critic audits the loop's own work · universal service ≠
absence · per-row catchment verdicts, never sweeps.

## STRUCTURAL TRIGGER (2026-08-20, post-verification) — OWNER FORK PENDING
The four verified specs total 418 build rows (301P/117R + ~75 edits). Projected AS-VERIFIED:
hamilton slice 112K · simcoe 117K · york 87K (all over the 80K fail line); simcoe served
prefix 352K (over the 350K fail). Per the replanning protocol this is STRUCTURAL.
Fork presented to owner: A) tier-1 ships now inside budgets + tier-2 shelved as the retrieval
forcing function (RECOMMENDED, matches the cost-to-serve plan's sequencing) · B) raise budgets
again (walks into the pre-sharding trap) · C) retrieval first (418 rows wait). Gate estimate:
narrow $6-9 if core candidates held (recommended; both need more verification anyway) · full
$12-18 if any core item rides.

## GATE-TIME RIDER DECISION (staged 2026-08-20)
`int_healthy_smiles_excludes_cdcp_under_18` (CORE) is verified WRONG in the harmful direction
(our row denies CDCP eligibility during Healthy Smiles; SMDHU's live page says apply for both;
the Toronto V-pass independently quoted "benefits can be coordinated" for children). Riding it
converts the tier-1 gate narrow($6-9) → full($12-18). One-line owner choice at gate time.
The OTHER core candidates (CRA/RBA METC · Epilepsy Ontario provincial · One Stop Talk) stay
held — unverified this wave.

## TERMINAL STATE (2026-08-20 afternoon) — W0 COMPLETE
Third deploy PUSHED (c18ee94..be33251) and WIRE-VERIFIED: Barrie probe → areas=simcoe,
cold cw=301,321 vs local 301,328 (core 236,038 + simcoe 65,290). Answer served pure tier-1
content (Barrie deferral ODSP-door, Aug-31 renewal phrased true-in-both-windows, deferral-not-
rebate honesty). Gate w0p2c PASSED (record: notes/gate_runs/w0p2c_GATE_RECORD.md). Assertion
paydown queue: #11 regexes · #41 cap→#37 treatment · tic rates→F8. Tier-2 shelves are the
retrieval forcing function. W0 = DONE across all six areas.
