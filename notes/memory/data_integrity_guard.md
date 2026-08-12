---
name: data-integrity-guard
description: "Layer 1 data is protected by an enforced guard — validate_data.py (pre-commit hook + CI) + an artifacts-in-sync CI check. Run scripts/regenerate_artifacts.sh as the FINAL step before commit, after editing ANY source the generator reads — data/*.csv OR the embedded alpha_system_prompt.md / decline_language_map.md / schema.md."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 8bfd7afa-0f8b-4dc0-b656-a0c5a1f4dbe0
---

As of 2026-06-16 the Layer 1 data work is protected by an enforced integrity guard (owner asked to make this a permanent part of the working process):

- **`scripts/validate_data.py`** — structural + referential integrity over `data/*.csv`: ragged-row / column-count (the unquoted-comma class of bug that silently *shifts* columns while keeping the right count), unique PKs, foreign keys, `is_mandatory` consistency, and the well-defined enum columns. Exits non-zero on failure. Pure stdlib.
- **Geography authority check (added 2026-08-12, E0b)** — every `geography_crosswalk` municipality must be
  **in** the committed MMAH snapshot (`scripts/fixtures/projected_ontario_crosswalk.csv`, all 444), **spelled**
  as the province spells it (the locale matcher builds its tokens from that exact string, so a variant silently
  costs the town its own name), and **classified into the area the province says serves it**. This exists
  because onboarding reads two disagreeing sources: MCCSS is authoritative for who-serves-whom but its own
  municipality lists are stale in 13 of the 47 entries (Haileybury, Michipicoten, Toronto's pre-1998 boroughs)
  plus typos — and a copied-from-MCCSS name fails silently, since the row validates and the slice renders while
  a family writing their real town name never reaches their local tier. Refresh the snapshot only for a real
  restructuring: `python3 scripts/build_projected_ontario_names.py --refresh`.
- **`.githooks/pre-commit`** runs the validator on every commit (local fast block). Enable once per clone: `git config core.hooksPath .githooks` (documented in `.githooks/README.md`). NOTE: the hook only checks *structure* — it does NOT regenerate or check artifact freshness.
- **CI `.github/workflows/validate-data.yml`** ("Data integrity", 2 jobs, every push/PR): `validate` (re-runs the validator — backstop for `--no-verify` / an un-installed hook) + `artifacts-in-sync` (runs the regenerate script, then fails via `git diff --exit-code` if the committed generated copies drifted from source).
- **`scripts/regenerate_artifacts.sh`** — the single command to rebuild every generated artifact: `views/*.csv`, `alpha_context_compact.txt` **and its `web/prompt/` copy** (the file the live app actually reads — easy to forget), and `alpha_context_full.txt`. Build scripts are deterministic (no timestamps/random), so no false drift. **The alpha-context build EMBEDS three source files besides the CSVs** — `alpha_system_prompt.md`, `decline_language_map.md`, and `schema.md` (`build_alpha_context.py` `read_file(...)`). So editing any of *those* drifts the artifacts exactly like a CSV edit does, even though they're not `data/*.csv`.

**The working-process rule (codified 2026-06-18, owner-directed):** `scripts/regenerate_artifacts.sh` must be the **FINAL step before commit, run after ALL edits are done** — not just after a CSV edit. Any edit to a source the generator reads (`data/*.csv` **or** the embedded `alpha_system_prompt.md` / `decline_language_map.md` / `schema.md`) means you regenerate *last* and commit the result. **Detection is fully automatic + enforced** — you never have to remember to *check* (CI goes red if structure breaks OR artifacts go stale); only the *regeneration* is the manual step. Owner explicitly decided NOT to auto-regenerate inside the hook (keeps commits non-mutating); the CI failure is the enforcement instead.

**The failure mode that codified this (2026-06-18):** regenerated *before* a later edit to `alpha_system_prompt.md` (a program-count bump 94→95) and never re-ran it, so the committed artifacts kept the stale prose and the `artifacts-in-sync` CI check failed. The fix was a one-line regenerate-and-commit. Lesson: the trap is regenerating mid-stream and then editing again — **regenerate is a *closing* step, sequenced after the last source edit of the change.**

**Why:** a stale `web/prompt/alpha_context_compact.txt` would make the live product answer from old data while looking updated — the exact silent failure this prevents. The validator already earned its keep on the first run: it caught **6 pre-existing born-corrupted rows** (unquoted-comma column shifts that passed every naive check and the old "validation passing" claim) — prog_ssah/acsd/oap_core/oap_foundational + req_legal_authority_to_represent/req_practitioner_credentials, all fixed.

**How to apply:** `data/*.csv` is the source of truth; never hand-edit the generated files; run the validator + regenerate as part of any data change. Pairs with [[feedback-clean-eval-loop]] (generated artifacts OK, hand-maintained duplicates not), [[model-programs-full-depth]], [[layer-one-freshness-commitment]] (that one is *content* freshness — distinct from this *structural* guard), and [[commit-by-default-on-meaningful-work]].
