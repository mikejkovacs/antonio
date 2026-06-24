---
name: multi-session-worktree-workflow
description: "Running multiple concurrent Claude Code sessions on this repo (same machine): the Mac app auto-creates a git worktree per session. Use .worktreeinclude for .env. OPEN: the memory-store × worktree interaction is unverified — investigate before relying on worktrees, since every session writes memory."
metadata:
  node_type: reference
  type: reference
---

**Use case (owner, 2026-06-24):** multiple concurrent Claude Code sessions on the same machine, same repo. No
collaborators, no multiple machines. Owner manages sessions via the **native Mac desktop app**, not the CLI.

**Key finding — the Mac app already does worktree isolation automatically.** Per the current docs
(code.claude.com/docs/en/desktop.md + /worktrees.md): **every new session on a git repo gets its own git worktree
by default** ("changes in one session don't affect other sessions until you commit"). No "open in worktree" button;
it's just how `+ New session` (⌘N) works, and there's no per-project toggle to disable it. So the collision worry
is handled out of the box.
- **Where:** `<project-root>/.claude/worktrees/<session-name>/`, on an auto-generated branch. Configurable in
  **Settings → Claude Code**: worktree *location* + a branch *prefix*. (Exact branch name isn't user-pickable from
  the UI — use the CLI `claude --worktree <name>` if exact control is needed.)
- **Cleanup:** prompts keep-or-remove on exit (or hover session → archive icon). Does NOT auto-merge — you decide.
- **Add `.claude/worktrees/` to `.gitignore`** (the app doesn't enforce it).

**The `.env` gotcha + its fix.** A fresh worktree is a clean checkout, so gitignored files (`.env` with
`ANTHROPIC_API_KEY`, `web/.env.local`) are NOT copied → a golden run from a worktree session would fail to find the
key. Fix: a **`.worktreeinclude`** file in the repo root (gitignore-style syntax) lists files to copy into each new
worktree. Add:
```
.env
web/.env.local
```

**⚠️ OPEN QUESTION — the memory store × worktree interaction (PARKED, investigate before adopting broadly).** This
repo's project memory is anchored to ONE physical path via a symlink (the harness `~/.claude/.../memory/` →
the main checkout's `notes/memory/`; see [[memory-store-single-source]]). How that resolves when a session runs
from a *worktree* path (different absolute path, possibly keyed to its own memory dir) is **unverified** — it could
(a) keep writing to the main store via the symlink while the worktree's own `notes/memory/` stays stale, or (b)
give the worktree session a *separate* memory dir. Either is a desync risk, and it matters because **essentially
every session writes memory** (it's not niche) — so a broken interaction would undercut the whole worktree benefit.
**Until verified:** do memory-affecting work (and commits touching `notes/memory/`) from the **main session**.
**To investigate:** check whether the harness keys the memory dir to the worktree's absolute path vs. resolves
through the symlink, and what `git add notes/memory/` actually stages from inside a worktree. Resolve this before
making worktree-per-session the standing workflow.

**General concurrency rule (applies even with worktrees):** don't have two sessions **regenerate artifacts or
launch a golden run** simultaneously — those write the same committed outputs (`alpha_context_*.txt`,
`golden_test_results.json`) and you'd get conflicting versions to merge. Worktrees isolate *files*, not the *intent*
to overwrite the same logical outputs.
