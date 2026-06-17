---
name: memory-store-single-source
description: "Project memory is a SINGLE physical store: the harness memory path is a symlink to the repo's notes/memory/. No rsync mirror hook. Edit memory and commit it in the same turn — no sync to wait on."
metadata: 
  node_type: memory
  type: reference
  originSessionId: 7af409fa-c4a3-4d7a-a811-b0b94158b2c6
---

**Memory is one physical store, version-controlled in the repo.** Set up 2026-06-17 to end a dual-copy
sync conflict.

- The harness memory path — `~/.claude/projects/-Users-michaelkovacs-Developer-Antonio/memory/` — is a
  **symlink** to the repo dir **`notes/memory/`** (`~/Developer/Antonio/notes/memory`). So when the
  memory instructions say "write to `~/.claude/.../memory/`," those writes land directly in the
  git-tracked repo dir. One physical copy; git tracks the real files natively.
- **There is no longer an rsync mirror hook.** Previously a `Stop` hook ran
  `rsync -a --delete <harness-store>/ → notes/memory/` at each turn's end, so the two copies only
  reconciled at turn boundaries — and a same-turn *edit memory → `git add notes/memory/` → commit* would
  capture stale content (the prior turn's snapshot), causing apparent "reverts." That hook was removed
  from `.claude/settings.local.json` (which is gitignored / machine-local).

**What this means in practice:** edit a memory file and `git add notes/memory/ … && commit` **in the same
turn** — no sync to wait for, no race. If you ever see `notes/memory/` files churn unexpectedly, first
check the symlink is intact (`ls -ld` the harness path should show `-> …/notes/memory`); a backup of the
pre-switch store is at `/tmp/antonio_memory_backup`. Don't re-add an rsync mirror hook — that's the thing
that caused the conflict. Related: [[commit-by-default-on-meaningful-work]], [[data-integrity-guard]].
