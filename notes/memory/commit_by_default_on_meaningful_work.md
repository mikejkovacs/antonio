---
name: commit-by-default-on-meaningful-work
description: "Standing operating principle — proactively commit each completed meaningful chunk of work by default, without waiting to be asked."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 0eb5c8f7-3545-4831-a7ac-395ec7fe5051
---

**Commit by default whenever a meaningful chunk of work is complete — do not wait to be asked.** This is a constant operating principle for this project (set 2026-06-03), overriding the global "commit only when the user asks" default.

**Why:** The user does not want to request a commit every time. Meaningful work should be persisted as a matter of course. Prompted by discovering that the entire Hamilton local tier + the onboarding runbook had gone several sessions uncommitted (untracked files), which is exactly the kind of lost-work risk this prevents.

**How to apply:**
- After finishing a coherent unit of work — an area onboarded, a runbook/doc revision, a milestone, a self-contained fix — commit it with a clear message, on your own initiative.
- Exercise judgment on "meaningful": a completed feature/area/fix/doc, not every tool call and not a half-finished or broken state. Don't commit secrets, stray logs/build artifacts, or work that doesn't pass its own checks.
- Commit to **main** by default — every prior commit in this repo is on main; honor that pattern unless told otherwise.
- This covers committing only. Still pause for the user before **pushing** or any other outward-facing / irreversible action.
- Relates to [[landscape-onboarding-runbook-plan]] / [[mvp-local-launch-set]] (the onboarding work where this came up).
</content>
