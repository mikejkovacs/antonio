# W2 — Windsor: session state (the resume anchor)

**Started 2026-09-14** immediately after W1's close-out. Job: onboard the City of Windsor service
area (9 municipalities, 422,860 people) end-to-end to the six-test bar, gate, ship — the last of
the 12 areas, taking coverage to 76.1% of Ontario. Method: `landscape_onboarding_runbook.md`
**v1.15**; briefs: `notes/w1_pool/00_*.md` + `notes/w2_pool/00_w2_addendum.md` (the addendum wins).

## Owner decisions carried in (2026-09-14)

1. **The W1 leftovers ship UNGATED and W2's gate covers them** — Hamilton's CMSM body, the City
   of London OW body, the Nations' TVCC/CSCN catchment verdicts (deploy `80850d2`) — on top of
   the ungated cap lift (`1c79140`). **W2's gate B (six covered areas + W1's five) is the gate
   for all of it; read it as one.**
2. **No retro pass.** The manifest's "W2 — retro area: Hamilton" line predates W0, which retro'd
   all six covered areas (Hamilton converged, 2026-08-20). The SESSION W2 block carries no retro
   step. Hamilton's one W0 leftover (its CMSM body) shipped 2026-09-14 in `80850d2`.
3. Stop points: the paid gate (with a spend estimate), the production push, a judgment fork.

## Phase status

| phase | state |
|---|---|
| A — geography (incl. Caldwell / Walpole Island First Nations check) | ✅ DONE — committed `012627e` (Phase A) + `af4d93a` (spine rows, prompt prose, fixtures). NOT the London shape: the City runs the counter for all nine. Erie St. Clair uniform. Caldwell FN does not administer OW → no exemption. Exclusion diff: riverside/roseland/mount carmel dropped symmetrically; puce risky-bare. |
| B — finder passes (01 municipal · 03 cmsm · 04 provlocal · 05 news · 06 snowball · 07 browser · 08/09/10 axes; NO 211) | ⏳ ALL NINE LAUNCHED in parallel 2026-09-14 evening, **Sonnet-5 finders** (the W2 block's rule: Ottawa, the E0d second sample, cleared on Sonnet — 508 candidates, 176 verified at 99% moved), Opus orchestrator, sub-agents ≤2 one level deep. Common wrapper: scratchpad `w2_finder_common.txt` (copy at `notes/w2_pool/00_finder_task_wrapper.md`). Axes split: a = Indigenous · francophone · registries+PSAP · volunteer transport · SEAC · institutions · fiscal intermediaries; b = condition assocs · national chapters alphabetical · adapted sport · service dogs · MFRC · meals · food · camps by geography · attendant services; c = sexuality · abuse prevention · justice · hospice <65 · DTC/RDSP · fee-for-service · EarlyON streams · training layer · interprovincial (N/A). |
| B pass 2 (gapfill · angles · index-snowball) | ✅ DONE (+44). Pass 3 (thin axes · records) ✅ DONE (+36 blocks; by organisation +4). Curve by ORGANISATION 148 → 44 → 4 — converged on bodies, still yielding depth. Originally: three agents launched, SEARCH-FREE — the 200-call WebSearch ceiling is SESSION-WIDE (all nine pass-1 finders shared it and it was gone in 15 min); brief `notes/w2_pool/00_pass2_brief.md`. Pass 1: 145 candidates in the register (`windsor_pool_v2.csv`, committed). |
| register freeze → Fable critic (≤2 shippable finds) | ✅ Critic verdict: ≤2 MET on organisation count (ACS, SECC — a frame no finder ran, then closed: exactly four county community-support agencies). Six structural criticisms → `notes/w2_structural_addenda.md`. Loop audit: corrections never landed in the register (extractor suppressed 'CORRECTION to Wnnn' as duplicates) → `w2_attach_amendments.py` (177 blocks → 72 rows, per-batch appendices); ingest bugs 13/14 fixed with fixtures; 15 duplicate pairs and 8 non-candidate rows re-dispositioned; register 231 (3 added). Proposed new axis (non-official-language communities) → `17_axis_language` running. |
| C — verification (spine-first subset; SHIP-WITH-CORRECTION) | ✅ 202 rows, 72% moved, 15.1:1, 0 refuted (six batches). Originally: FIVE BATCHES LAUNCHED (197 rows, all eligible rows fit the budget — no deferral), Sonnet-5, each with its amendments appendix; wrapper `notes/w2_pool/00_verify_task_wrapper.md`. |
| C2 — grid | ✅ 30/30 (RGI bedroom authored from CHR-WEC's guidelines; homemaking a verified municipal absence). |
| D/D2 — authoring; merge | ✅ merged `79f5193`: 170 rows served; 34 held out of population (owner 2026-09-15); 23 carried rows edited. Windsor 153,750 / prefix 394,599. |
| scenarios + fixtures | ✅ 83–86 with probes; 10 fixtures. |
| symmetry · regenerate · measure | ✅ no Windsor X2/X3; artifacts regenerated; calibration written. Prefix headroom 5.4K. |
| GATE — ⏳ RUNNING 2026-09-15 (owner go-ahead; est. $41–58). Script/log: scratchpad `run_gates_w2.sh` → `gates_w2.log`; arm files `golden_w2_{A,B1,B2}_{control,treatment}.json` in the repo root. **Gate A DONE: ship bar met, 4/4 served, canary 86 raised the registry first.** B1 control done; B1 treatment → B2 control → B2 treatment pending. On resume: `diff_golden_arms.py --a golden_w2_B1_control.json --b golden_w2_B1_treatment.json`, then B2; re-sample disputed scenarios in both arms (`--resample`/`--b-resample`); read the item then the answer; canaries 3/7/28 and 73/86 by hand. THREE gates at measured sizes: A = windsor (core + slice); B1 = the six W0 areas (control 733,602, 73%); B2 = the five W1 areas (control 846,721, 85%). All eleven covered in one control = 1,339,835, past the window. B2 is also the gate for the ungated cap lift and the W1 close-out rows. | — |
| SHIP (stop point) → wire check → close-out → E2 go-ahead written into the plan | — |

## Things this wave must not lose
- The extractor runs with `--pool-dir notes/w2_pool`; every finder runs it on its own output.
- London's prefix headroom is 17.5K real; Windsor is the same shape at nine municipalities —
  project in ROWS through the renderer before authoring, and report headroom, not slice size.
- Gate B's control at eleven covered areas will NOT fit 1M — derive the split at measured sizes.
