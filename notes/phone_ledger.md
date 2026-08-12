# Phone ledger — facts that are published nowhere

**Six-test #5 is *verifiable contact*, and some facts simply are not on the web.** The locked
decision (owner, 2026-08-11) is **thin-where-real**: a row whose operational tail can only be
confirmed by phone ships thin, with the gap tracked here, rather than being held back or guessed at.
`low` confidence still does not ship — a thin row is one whose *known* facts are verified, not one
whose facts are uncertain.

Calls go out in **consolidated batches on the owner's cadence**, not one at a time. Agents cannot
make them; that is the point of the ledger.

## How to use it

- **Adding a line** (any wave, any session): one line per missing fact, not per row. Give the exact
  question to ask — the person making the call should not have to reconstruct why.
- **`status`:** `open` → `queued` (in the next batch) → `answered` (with the date) → `closed`
  (the row was updated and regenerated) or `unreachable` (record how many attempts, and what the row
  says instead).
- **Closing a line:** update the row in `data/`, bump its `last_verified_date`, run
  `sh scripts/regenerate_artifacts.sh`, then mark the line closed **with the commit**. An answered
  fact that never reached the data is worse than an open line, because the ledger now lies.
- A field-level correction to an already-covered area is **slice-only** post-E0 — narrow gate
  (`landscape_onboarding_runbook.md` §4A). Batch the closures, then gate once.

## Open

| Area | Row | Missing fact | Question to ask | Number | Added | Status |
|---|---|---|---|---|---|---|
| halton | prog_burlington_specialized_transit | support-person card issuance: who signs off, what proof | "Does the Handi-Van support-person card need a physician signature, and is there a form?" | *to fill* | 2026-08-12 | open |
| halton | prog_milton_access_plus | same, for Milton access+ | as above | *to fill* | 2026-08-12 | open |

*(The two Halton lines are carried forward from the roadmap's standing "Burlington/Milton
support-person cards — verify by phone" item, which is the ledger's founding entry. Every wave
appends its own.)*

## Closed

| Area | Row | Missing fact | Answer | Answered | Commit |
|---|---|---|---|---|---|
