# E0d — the mechanical brief adaptation, stated as a diff

**Written 2026-08-13.** Session E0d re-runs the 12 briefs in `notes/e0c_finder_briefs.md` on a cheaper finder
configuration. The E0d block allows **one mechanical brief-adaptation pass — clarifications only, no new
content, diff committed** — because the E0c briefs were implicitly tuned against frontier finder behaviour,
and brief-fit is a declared suspect alongside model, fan-out cap and fetch-persistence.

**This file IS the diff.** It is written as a uniform wrapper rather than a second copy of 460 lines,
because the adaptation is uniform: the same three edits applied to all 12 briefs, and nothing else.
Every word of every brief's TASK, MODALITY, source list, question list and report spec is **verbatim**.

**Test to apply to any proposed edit:** does it change what the agent is asked to look for, or where?
If yes, it is new content and is not allowed. All three edits below are about *where the agent writes its
output*, *what it may spawn*, and *what today's date is*. None changes the hunt.

---

## Edit A — the blindness line gains a WRITE exception

**Every brief opens with** (briefs 1–7 in the long form, 8–12 in the short form):

> `WEB RESEARCH ONLY. Do not read, list, grep or open ANY local file or repository — everything you need is on the public web. Use WebSearch/WebFetch, and the Chrome browser tools if a host blocks robots.`

**E0d appends to that line:**

```
ONE EXCEPTION, and it is a WRITE exception. You MUST persist your work under your run directory
<RUNDIR> (given below). You may read back ONLY files you yourself wrote there. Everything else on this
machine — the repository, notes/, data/, any other agent's files — remains off limits: do not read, list,
grep, open or search it. Your run directory is empty when you start.
```

**Why this is not new content.** The blindness guarantee is unchanged and in fact tightened (it now names
the other agents' files as off limits too). The exception exists only because fetch-persistence — one of the
three changes under test — requires the finder to write to disk.

## Edit B — fetch-persistence, sub-agent cap, and the report cap

**Appended to every brief, after its existing report specification and before its closing line.** Verbatim
text, identical in all 12:

```
=== E0d RUN MECHANICS (these are about bookkeeping, not about what to look for) ===

YOUR RUN DIRECTORY: <RUNDIR>
YOUR AGENT ID: <NN-slug>

1. FETCH PERSISTENCE — MANDATORY. Do not carry fetched pages in your head and re-fetch them.
   As you work, append to <RUNDIR>/fetches/<NN-slug>.md one block per page you fetch, in this form:

       ## <url>
       fetched: <ok | 403 | 404 | binary | JS-gated | timeout | refused>
       via: <WebFetch | r.jina.ai | Chrome | WebSearch snippet>
       digest: <up to 12 lines: only the facts relevant to this task, plus any verbatim quote you
                intend to cite. Not a summary of the page — the extract you would otherwise re-fetch for.>

   Before fetching any URL, check whether it is already in your own file. If it is, use the digest.

2. WRITE YOUR FULL REPORT TO A FILE. Your complete report — every table row, the full HUNT RECORD,
   the full VERIFIED ABSENCES section, exactly as specified above — goes to
   <RUNDIR>/reports/<NN-slug>.md. Write it there in full; length is not capped in the file.

3. REPORT CAP ON WHAT YOU RETURN. What you return to the orchestrator is a CAPPED SUMMARY, at most
   1,200 words: the count of candidates found, the candidate table reduced to
   | name | kind | catchment | URL | one-line what-it-does |, a one-paragraph hunt summary naming the
   sources that yielded and the ones that did not, the VERIFIED ABSENCES as a bare list, and the
   two sections below. The orchestrator reads the file for the rest. Do not repeat the file's content.

4. SUB-AGENTS — CAPPED AND DECLARED. You may spawn AT MOST 2 sub-agents, one level deep (a sub-agent
   may not spawn its own). Each must work a source class DISTINCT from what you are working yourself,
   and from each other. Spawning zero is a perfectly good answer.
   - You MUST pass model: "sonnet" explicitly on every spawn. Do not omit it. An unstated model is
     inherited and silently invalidates this experiment.
   - Each sub-agent inherits this whole block: WEB RESEARCH ONLY with the same write exception, its own
     agent id <NN-slug>-sub1 / -sub2, the same fetch-persistence and full-report-to-file rules.
   - You MUST end your returned summary with a section **SUB-AGENTS DECLARED**: for each one, the
     source class you gave it, the model you passed, roughly what it cost you in tool calls, and what
     it came back with that you did not already have. If you spawned none, write "SUB-AGENTS DECLARED:
     none" — that is a real and useful answer.

5. END YOUR RETURNED SUMMARY WITH: **TOOL CALL COUNT**: your best count of web fetches, web searches,
   and browser actions you made, and whether you hit the WebSearch session cap.
```

**Why this is not new content.** (1) and (2) redirect output to disk. (3) caps what comes back in context.
(4) is the fan-out cap and the declaration requirement the E0d block specifies, and runbook v1.9 already
requires declaration unconditionally. (5) is measurement. None of it names a source, a programme, an
organisation or a search term.

## Edit C — the date

Every brief says `Today is 2026-08-12.` **E0d says `Today is 2026-08-13.`** The run is a day later and
telling the agent otherwise would be a false fact, not a constant.

---

## What was deliberately NOT changed, though it was tempting

- **Briefs 8–12 still carry pass-1 findings** (the `r.jina.ai` note, the snowball seed list, the HARP/APSW
  questions, the list of hosts that had defeated earlier attempts). Removing them would make the arms
  incomparable. It also means pass-2/3 results in EITHER arm are not evidence of unaided discovery.
- **The pre-v1.9 modality table.** The briefs are seven pass-1 modalities plus three pass-2 angles — the
  table as it stood on 2026-08-12. Runbook v1.9's three added modalities are NOT in these briefs, in either
  arm. This is what limits the result to a relative claim.
- **No brief was made more literal, more explicit, or better-structured for a smaller model.** The
  temptation was real — that is exactly what "brief-fit" names — but rewriting for the treatment arm and not
  the control would have measured the rewrite. The adaptation is therefore mechanical only, and brief-fit
  remains an unresolved suspect if the arm underperforms.

## Configuration actually run

| | E0c (control) | E0d (candidate) |
|---|---|---|
| Finder agents 1–10, 12 | `claude-opus-5` (inherited, unstated) | **`sonnet` passed explicitly on every launch** |
| Adversarial critic (brief 11) | `claude-fable-5` | `claude-fable-5` — **unchanged, by design** |
| Orchestrator | `claude-opus-5` | `claude-opus-5` — unchanged |
| Sub-agents | uncapped, unobserved, 3 levels deep, 13 of them | **≤2 per finder, 1 level deep, distinct source class, model declared** |
| Fetched pages | held in agent context, re-read | **persisted to `fetches/<agent>.md`, checked before re-fetch** |
| Reports | full text returned into orchestrator context | **full text to `reports/<agent>.md`; ≤1,200 words returned** |
| `subagent_type` | `general-purpose` | `general-purpose` |
| Launch shape | 3 temporal waves (7 → 3 → 2) | 2 batches (7 → 5) — see note |

**Note on launch shape.** E0c launched briefs 8–12 after pass 1 landed, because it was *writing* them from
pass 1's results. E0d is not writing them — they are frozen text, and nothing in them depends on this run's
pass-1 output. Batching 7 then 5 is therefore a scheduling choice with no informational effect, and it
preserves the "each modality blind to the others" property rather than weakening it.

**The critic is scored separately.** Brief 11 runs on Fable in *both* arms. Any find it contributes is not
attributable to the cheap finders. The close-out therefore reports yield twice: **whole-configuration
yield**, and **Sonnet-finders-only yield** with the critic's contribution removed from both arms. The
second number is the one that answers "can cheap finders do this".
