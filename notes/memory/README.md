# Memory mirror — GENERATED, DO NOT EDIT HERE

This folder is a **read-only, one-way mirror** of Claude Code's persistent memory store:

    ~/.claude/projects/-Users-michaelkovacs-...-Antonio/memory/

**The hidden store is the single source of truth.** This copy exists only so the
memory is visible in the repo / CloudDocs and versioned in git.

- ✅ Read it, diff it, review it in commits.
- ❌ Do **not** edit files here — your changes will be **overwritten** on the next sync
  and lost. Ask Claude to update memory (it writes to the hidden store), and the change
  shows up here automatically.

## How the sync works
A local-only `Stop` hook in `.claude/settings.local.json` (gitignored, machine-specific)
runs `rsync -a --delete` from the hidden store into this folder every time Claude finishes
a turn. It is one-directional (hidden → repo). `README.md` is excluded from `--delete`,
so this file is preserved.

If the mirror ever looks stale, it just means the hook hasn't fired; the hidden store is
always authoritative and no data is lost.
