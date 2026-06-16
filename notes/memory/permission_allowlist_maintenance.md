---
name: permission-allowlist-maintenance
description: "Proactively keep the .claude/settings.json allowlist populated with GENERIC patterns for safe recurring operations as we build — never leave it to accrete hyper-specific one-offs, and never wildcard arbitrary-exec/mutation."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 8bfd7afa-0f8b-4dc0-b656-a0c5a1f4dbe0
---

The owner wants the permission allowlist **actively maintained with broad/generic patterns** as we build — NOT left to accrete hyper-specific one-off entries. (Diagnosed 2026-06-16: their `.claude/settings.local.json` had ~250 entries yet still prompted constantly, because each was an exact command string / exact `WebFetch(domain:X)` that never recurred verbatim. WebFetch/WebSearch were ~250 calls each — the dominant prompt source — fixed with a single blanket `WebFetch` rule.)

**Working rule going forward (agent does this proactively):**
- When a SAFE, recurring operation shows up (a research category, a new read-only MCP tool, a repeatable non-exec command), add a **generic** pattern to the committed project file `.claude/settings.json` under `permissions.allow` — e.g. `WebFetch` (blanket), `WebSearch`, `mcp__Claude_in_Chrome__read_page`, or a scoped prefix `Bash(vercel ls *)`. Prefer the narrowest pattern that still covers the variation, but DO generalize — don't add the exact one-off string.
- **Safety boundary (non-negotiable):** NEVER add a wildcard that grants arbitrary code execution — `Bash(python3 *)`, `Bash(bash *)`, `Bash(sh *)`, `npm run *`/`make *`, `mcp__*javascript*`, `mcp__*__computer`, etc. — or broad mutation (`git push *` is the owner's call, not mine to auto-add). Those stay gated. For an exec/mutation-heavy scoped chunk, the answer is a **per-session permission mode** (Accept Edits / Bypass), not a permanent wildcard.
- File split: `.claude/settings.json` = committed, durable across clones — where the generic patterns I add live. `.claude/settings.local.json` = gitignored, where the owner's "Always Allow" clicks land (hyper-specific). The `fewer-permission-prompts` skill can re-scan transcripts periodically to propose more broad patterns.

**Why:** fewer interruptions during scoped work. The owner grants broadly and wants the friction gone, but holding the no-arbitrary-exec-wildcard line is the agent's responsibility. Pairs with [[commit-by-default-on-meaningful-work]] and the per-session bypass-mode discussion (the owner uses the native Mac app, not the terminal CLI).
