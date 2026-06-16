# Git hooks

Version-controlled hooks for this repo. Git does **not** use them automatically — enable them once per
clone with:

```sh
git config core.hooksPath .githooks
```

## `pre-commit`

Runs `scripts/validate_data.py` and blocks the commit if the Layer 1 data CSVs fail validation
(ragged rows / wrong column counts, duplicate IDs, dangling foreign keys, `is_mandatory`
inconsistency, off-enum values). This is the local fast-feedback guard; the same check runs in CI on
push as a backstop (`.github/workflows/validate-data.yml`).

To bypass in a genuine emergency (not recommended): `git commit --no-verify`.
