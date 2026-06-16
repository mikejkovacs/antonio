#!/bin/sh
# Regenerate every committed generated artifact from the data/*.csv source of truth.
# Run this after ANY data edit — the CI "artifacts-in-sync" check fails if these drift
# from what's committed (see .github/workflows/validate-data.yml).
#
#   Generated artifacts:
#     views/program_requirements_matrix.csv   (build_views.py)
#     views/requirement_evidence_matrix.csv   (build_views.py)
#     alpha_context_compact.txt               (build_alpha_context.py --mode=compact)
#     web/prompt/alpha_context_compact.txt     (copy of the above — what the web app consumes)
#     alpha_context_full.txt                  (build_alpha_context.py --mode=full)
set -e
cd "$(dirname "$0")/.."

python3 scripts/build_views.py >/dev/null
python3 scripts/build_alpha_context.py --mode=compact > alpha_context_compact.txt
cp alpha_context_compact.txt web/prompt/alpha_context_compact.txt
python3 scripts/build_alpha_context.py --mode=full > alpha_context_full.txt

echo "Regenerated: views/*.csv, alpha_context_compact.txt, web/prompt/alpha_context_compact.txt, alpha_context_full.txt"
