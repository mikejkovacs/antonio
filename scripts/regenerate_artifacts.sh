#!/bin/sh
# Regenerate every committed generated artifact from the data/*.csv source of truth.
# Run this after ANY data edit — the CI "artifacts-in-sync" check fails if these drift
# from what's committed (see .github/workflows/validate-data.yml).
#
#   Generated artifacts:
#     views/program_requirements_matrix.csv   (build_views.py)
#     views/requirement_evidence_matrix.csv   (build_views.py)
#     alpha_context_compact.txt               (build_alpha_context.py --mode=compact)
#     alpha_context_full.txt                  (build_alpha_context.py --mode=full)
#     alpha_context_core.txt                  (build_alpha_context.py --mode=core)
#     alpha_context_slice_<area>.txt          (build_alpha_context.py --mode=slices)
#     web/prompt/ copies of the core + slices  (what the sharded seam serves)
#     web/prompt/locale_matcher.json          (build_locale_matcher.py — which slice to attach)
#     web/prompt/prompt_version.txt           (the live prompt version, for the Neon turn log)
#
# alpha_context_compact.txt stays generated and committed at the ROOT — it is the golden
# suite's full-context arm and the base of check_shard_reconstruction.py — but it is no
# longer copied into web/, because nothing there reads it since the seam landed.
set -e
cd "$(dirname "$0")/.."

python3 scripts/build_views.py >/dev/null
python3 scripts/build_alpha_context.py --mode=compact > alpha_context_compact.txt
python3 scripts/build_alpha_context.py --mode=full > alpha_context_full.txt

# Sharded artifacts: the shared core + one slice per service area (retrieval_design.md §4.1).
# THESE ARE THE SERVED BYTES since the seam landed — any change here is golden-gated
# (memory: store-only-vs-served-gate).
python3 scripts/build_alpha_context.py --mode=core > alpha_context_core.txt
python3 scripts/build_alpha_context.py --mode=slices --outdir .
rm -f web/prompt/alpha_context_compact.txt
node web/scripts/sync-prompt.mjs

# The locale matcher table: which written forms of a place name attach which slice. Derived
# from geography_crosswalk through shard_classify — the SAME module that decides where a row
# renders — so the matcher and the classifier cannot disagree about what "Bramalea" means.
python3 scripts/build_locale_matcher.py

# Recall-by-construction proof: core + slices reconstruct the compact artifact exactly — zero
# rows lost or invented, every row in the area its own fields put it in, and duplication
# (a regional body rendering into each area it serves) EXACTLY as shard_classify declares it.
python3 scripts/check_shard_reconstruction.py

# …and the proof that the proof still bites. The duplication change (2026-08-11) made the
# reconstruction check accept a row in several artifacts, which is the loosening that could
# quietly become "at least one destination, close enough". This corrupts the live build six
# ways — dropped, mis-filed, over-duplicated (two kinds), under-duplicated, promoted-to-core —
# and fails if any of them slips through. ~0.6s; it runs every time for a reason.
python3 scripts/test_shard_reconstruction_negatives.py

# The same argument, one layer up: the grounding ASSERTIONS have to keep biting too. W0
# widened one of scenario 51's checks and replaced another, and added four grounding
# canaries (53-56). Widening is how a failure gets laundered into a pass, so every widened
# or new check is probed against a hand-written answer that does not do the behaviour and
# must still fail — plus the pre-v0.9.4 banked answer that named TransHelp, which is the
# load-bearing real negative. Also proves each canary is SATISFIABLE by a correct answer.
python3 scripts/test_grounding_assertion_negatives.py

# golden_test_scenarios.md is GENERATED from golden_scenarios.py, and CI (golden-doc-in-sync)
# fails on drift. It was NOT in this script until 2026-10-01, so editing a scenario — W2's
# London→Sudbury retarget — shipped a red build even though every data check here passed.
# The final-step script has to cover every generated artifact, or it isn't the final step.
python3 scripts/gen_scenarios_doc.py >/dev/null

# And one layer sideways: the CROSS-SURFACE joins (W1 step 0). R1's Burlington/HNHB defect
# lived because two structured surfaces inside one system disagreed and nothing joined them.
# The join now runs in validate_data.py, so these probes prove it BITES rather than merely
# passing on clean data: the live defect reconstructed, its mirror authored from the resource
# side, a misspelt catchment name, two grid dispositions that claim rows nothing shipped, and
# a role tag outside the enum — plus a satisfiability check that today's data still passes.
python3 scripts/test_cross_surface_negatives.py

# Prompt-version sidecar for the turn log. The version changelog lives ABOVE the
# served sentinel in alpha_system_prompt.md, so it is deliberately not in the
# artifact the model sees — which meant web/lib/context.ts had nothing real to
# parse and was silently stamping every Neon row with the DECLINE MAP's
# "Version: 0.1 (first draft)". This writes the true live version beside the
# artifact instead. It is a sidecar, never part of the served prompt: changing
# it costs no golden run (memory: store-only-vs-served-gate).
python3 - <<'PY' > web/prompt/prompt_version.txt
import re, pathlib
text = pathlib.Path("alpha_system_prompt.md").read_text(encoding="utf-8")
m = re.search(r"^\*\*Version:\*\*\s*([0-9][0-9.]*)", text, re.M)
if not m:
    raise SystemExit("no **Version:** line found in alpha_system_prompt.md")
print(m.group(1), end="")
PY

# Coverage-prose sync guard: abort (set -e) if the hand-written area lists / Scope counts in
# alpha_system_prompt.md + the build_alpha_context.py schema summary drifted from data/.
# (memory: prompt-coverage-sync — the silent partial-update miss that shipped York one unit behind.)
python3 scripts/check_coverage_sync.py

# The locale matcher exists twice — web/lib/locale.ts serves, scripts/locale_match.py picks
# the slice for the golden gate's sharded arm. Both are run over the same fixtures here so a
# divergence surfaces at build time rather than as a clean-looking gate on a system nobody
# ships. Needs web/node_modules; it fails rather than skipping if that is missing.
python3 scripts/check_locale_parity.py

echo "Regenerated: views/*.csv, alpha_context_{compact,full,core}.txt, alpha_context_slice_*.txt, golden_test_scenarios.md, web/prompt/ (core + slices + locale_matcher.json + prompt_version.txt)"
