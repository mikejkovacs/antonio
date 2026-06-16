---
name: data-integrity-guard
description: "Layer 1 data is protected by an enforced guard — validate_data.py (pre-commit hook + CI) + an artifacts-in-sync CI check. After ANY data/*.csv edit, run scripts/regenerate_artifacts.sh."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 8bfd7afa-0f8b-4dc0-b656-a0c5a1f4dbe0
---

As of 2026-06-16 the Layer 1 data work is protected by an enforced integrity guard (owner asked to make this a permanent part of the working process):

- **`scripts/validate_data.py`** — structural + referential integrity over `data/*.csv`: ragged-row / column-count (the unquoted-comma class of bug that silently *shifts* columns while keeping the right count), unique PKs, foreign keys, `is_mandatory` consistency, and the well-defined enum columns. Exits non-zero on failure. Pure stdlib.
- **`.githooks/pre-commit`** runs the validator on every commit (local fast block). Enable once per clone: `git config core.hooksPath .githooks` (documented in `.githooks/README.md`). NOTE: the hook only checks *structure* — it does NOT regenerate or check artifact freshness.
- **CI `.github/workflows/validate-data.yml`** ("Data integrity", 2 jobs, every push/PR): `validate` (re-runs the validator — backstop for `--no-verify` / an un-installed hook) + `artifacts-in-sync` (runs the regenerate script, then fails via `git diff --exit-code` if the committed generated copies drifted from source).
- **`scripts/regenerate_artifacts.sh`** — the single command to rebuild every generated artifact from `data/*.csv`: `views/*.csv`, `alpha_context_compact.txt` **and its `web/prompt/` copy** (the file the live app actually reads — easy to forget), and `alpha_context_full.txt`. Build scripts are deterministic (no timestamps/random), so no false drift.

**The working-process rule:** after ANY `data/*.csv` edit, run `scripts/regenerate_artifacts.sh` and commit the regenerated artifacts. **Detection is fully automatic + enforced** — you never have to remember to *check* (CI goes red if structure breaks OR artifacts go stale); only the *regeneration* is a manual step. Owner explicitly decided NOT to auto-regenerate inside the hook (keeps commits non-mutating); the CI failure is the enforcement instead. In practice the agent runs the regenerate as part of any data edit.

**Why:** a stale `web/prompt/alpha_context_compact.txt` would make the live product answer from old data while looking updated — the exact silent failure this prevents. The validator already earned its keep on the first run: it caught **6 pre-existing born-corrupted rows** (unquoted-comma column shifts that passed every naive check and the old "validation passing" claim) — prog_ssah/acsd/oap_core/oap_foundational + req_legal_authority_to_represent/req_practitioner_credentials, all fixed.

**How to apply:** `data/*.csv` is the source of truth; never hand-edit the generated files; run the validator + regenerate as part of any data change. Pairs with [[feedback-clean-eval-loop]] (generated artifacts OK, hand-maintained duplicates not), [[model-programs-full-depth]], [[layer-one-freshness-commitment]] (that one is *content* freshness — distinct from this *structural* guard), and [[commit-by-default-on-meaningful-work]].
