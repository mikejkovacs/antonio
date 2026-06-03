# Session Handoff — MVP build (golden validation → simple chat UI)

**Written:** 2026-06-03, at the close of the M2 (local-tier onboarding) session.
**Purpose:** Paste the block under "PICKUP PROMPT" verbatim to start the next session. The
section above it is closeout context for the human.

---

## Session closeout — where we are (accurate as of 2026-06-03)

**Layer 1 is populated across all three tiers + the full MVP local set.**
- **Federal + provincial (Ontario):** ~40 programs, apply province-wide (done in earlier sessions).
- **Local tier — 4 service-delivery units, all onboarded:** Hamilton (pilot) + **Peel + Toronto +
  Halton** (this session, M2). Now: **9 crosswalk rows, ~33 local programs, ~35 local providers.**
- **Compact runtime context ≈ 138K tokens** (full ≈ 190K) — comfortably under the ~300K
  all-in-context ceiling, so no retrieval is required yet.

**Commits this session (on `main`):** `a4b001e` Peel (+ committed the previously-uncommitted
Hamilton foundation + runbook), `94f1021` Toronto, `08957ed` Toronto trim + disability-relevance
rule, `a723f53` Halton. Working tree clean except two stray logs left untracked
(`baseline_run.log`, `build_stderr.log`).

**The onboarding runbook proved itself by use → now at v1.2** (`landscape_onboarding_runbook.md`):
two-tier modeling, *split-is-a-default-not-a-law*, per-city geography subdivision, alias-resolution
(§2.10), reuse-regional-bodies (§2.11), access-method probe, compact-survival caveat, and
disability-relevance scope (§2.12). It's a proven, repeatable artifact for the remaining Ontario
areas (~43 Service System Managers left for literal full coverage; ~10 big ones ≈ most of the
population — but **expanding coverage is explicitly a LATER thing, not the next session**).

**Two standing rules adopted this session (memory + applied):**
- **Commit by default** on each completed meaningful chunk, without being asked (still pause before pushing).
- **Disability-relevance inclusion:** only ship programs/providers that are disability-specific or
  clearly disability-relevant; income-based is fine if there's a real disability hook; generic
  poverty programs don't ship as rows (kept as routing-interaction knowledge if useful).

**Voice:** `alpha_system_prompt.md` is **v0.7, settled — do NOT tune it.** Log any issue as a strike
in `notes/voice_calibration_log.md` (three-strikes rule). It was untouched all session.

**The MVP architecture (the through-line):** *split data from behavior.* Behavior/voice → eventually
fine-tuned weights (LATER, only once voice stops moving). Facts (all of Layer 1) → retrieval, kept
fresh + citable, never baked into weights. Stable prompt spine → cached once live. For the MVP we
are still **all-in-context** (it fits); retrieval is built when we scale local areas. Full detail:
`notes/mvp_build_plan.md`.

**Still-open Phase-0 exit item:** *affective tone validated by a real caregiver* — the human
gut-check. Not blocking the build, but it's the one unchecked box before leaning hard into Phase 1.

---

## PICKUP PROMPT — paste this to start the next session

I'm continuing "Antonio" — a caregiver-navigation product for Ontario families caring for someone
with a severe lifelong developmental disability (Ontario-only; Care Receiver age ≤ 65). Project root:
`/Users/michaelkovacs/Library/Mobile Documents/com~apple~CloudDocs/Projects/Antonio`

### Bootstrap context first (read in this order)
- `memory/MEMORY.md` (index), then the memories it links — especially `mvp-definition`,
  `mvp-local-launch-set` (M2 COMPLETE), `landscape-onboarding-runbook-plan` (v1.2),
  `opus-48-default-model`, `caregiver-warm-nurse-tone`, `reliability-over-polish`,
  `commit-by-default-on-meaningful-work`, `disability-relevance-inclusion-rule`,
  `feedback-clean-eval-loop`, `prompt-iteration-ceiling`, `layer-one-freshness-commitment`.
  (Memory dir: `…/.claude/projects/-Users-…-Antonio/memory/`)
- `notes/mvp_build_plan.md` — the split-data-from-behavior architecture + the path to MVP (THE
  guiding doc for this session).
- `session_handoff_mvp_build.md` — the closeout above this prompt.
- `alpha_system_prompt.md` (v0.7 voice — settled, do not tune), `scripts/build_alpha_context.py`
  (the context renderer + compact schema summary), `scripts/run_golden_tests.py` (golden harness;
  `MODEL` = `claude-opus-4-8`), `retrieval_design.md` (the in-context→retrieval transition).
- Per-area records: `notes/{peel,toronto,halton}_onboarding_research.md`,
  `notes/local_data_pilot_findings.md` (Hamilton) — incl. carry-forward re-verify lists.

### Where we are
Layer 1 done across federal + provincial + local (Hamilton + Peel + Toronto + Halton). Compact
context ≈ 138K tokens, all-in-context. Voice v0.7 settled. Model `claude-opus-4-8` both internally
(golden tests) and externally (demos).

### The mission for this session (in order)
1. **Golden-test validation on the expanded Layer 1 (do this FIRST; it is the Phase-0 exit gate).**
   The voice didn't change but the DATA did (context grew ~107K→~138K + new two-tier/routing
   reasoning), so this is a regression + new-capability check. Don't just re-run the existing 17:
   **author new scenarios** for Peel/Toronto/Halton + the Toronto **OW/ODSP emergency-help routing
   split** + a **two-tier bridge** ("the Region of Peel, which Mississauga is part of") + an
   **uncovered-locale negative test** (a non-covered Ontario city → the model must name the resource
   *type* + the provincial handoff and admit it lacks local specifics, never fabricate). Run via
   `scripts/run_golden_tests.py` and grade by hand against named failure modes. **This run is the
   owner's call to trigger — confirm before launching it.**
2. **Phase 1 — build the simple chat UI / live service shell.** A thin surface that takes a user
   turn, assembles the context (system prompt + compact Layer 1), calls `opus-4-8`, and returns the
   answer. All-in-context is fine to start. Design it so retrieval and prompt-caching can slot in
   later (per `mvp_build_plan.md` Phase 1) without a rewrite, and log every turn as input→output so
   it becomes voice training data.

(Retrieval over Layer 1 and prompt-caching are Phase-1 follow-ons, only strictly needed as local
areas scale past ~4 toward the ~300K ceiling. Expanding to more Ontario municipalities is a LATER
effort — NOT this session.)

### Hard constraints (carry over)
- **Do not tune the v0.7 voice.** Log issues in `notes/voice_calibration_log.md` (three-strikes).
- **Model `claude-opus-4-8`** (set in `scripts/run_golden_tests.py`); same model both sides.
- **The CSVs in `data/` are the single source of truth;** `build_alpha_context.py` is the only
  renderer. Match each file's line endings (crosswalk = LF, the rest = CRLF). Rebuild + grep the
  compact context after any Layer 1 change.
- **Commit by default** on each completed meaningful chunk (commit to `main` per repo pattern);
  pause before pushing or other outward/irreversible actions.
- **Disability-relevance rule** governs any new Layer 1 entries; **Ontario-only;** say "landscape,"
  not "cobble"; municipal/gov sites — probe access method (WebFetch works for most; some need the
  Chrome MCP; canada.ca needs Chrome MCP).
- **Golden / full validation runs are gated on the owner's explicit go-ahead.**

### Open item to surface to the owner
The Phase-0 exit criterion includes *real-caregiver affective-tone validation* — still unchecked.
Flag whether to line that up alongside the build.
</content>
