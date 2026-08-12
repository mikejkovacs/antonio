---
name: store-only-vs-served-gate
description: Which Layer 1 changes are store-only (no golden gate) vs served (golden-gated), and — since sharding — how BIG the gate is, by row count and jurisdiction.
metadata: 
  node_type: memory
  type: project
  originSessionId: 1c1a510c-9622-46e2-9ddc-c863c5ba4003
---

## ⚠ Post-sharding (2026-08-11): the served artifacts changed, and gate SIZE is now a separate question

**What is served is no longer `alpha_context_compact.txt`.** Since the seam shipped, the runtime serves
`alpha_context_core.txt` **+ the area slices** (`alpha_context_slice_<slug>.txt`, `web/prompt/` copies). The
compact artifact is still generated and committed, but only as the golden suite's full-context arm and the base
of `check_shard_reconstruction.py`. So the store-only verification below is now:
`git diff --stat -- alpha_context_core.txt 'alpha_context_slice_*.txt' web/prompt/`.

**And the served/store-only split no longer answers the whole question.** A served change is golden-gated —
that part is unchanged — but HOW BIG the gate is depends on **row count and jurisdiction, not workflow**
(measured 2026-08-11, `notes/retrieval_design.md` §10.5–§10.6):

- **Field edit on an existing LOCAL row** (URL, prose, `last_verified_date`) → core stays **byte-identical**,
  one slice changes → gate narrows **structurally** to that area's scenarios. A guarantee.
- **Add/remove a LOCAL row in an ALREADY-COVERED area** → core stays **byte-identical**, one slice changes →
  gate narrows **structurally** to that area's scenarios, exactly like a field edit. **Changed 2026-08-11
  (session E0, MEASURED both ways):** it used to be a full gate, because core carried three classes of derived
  count — `programs (N rows)`-style schema counts, the COVERAGE INDEX's per-area `17 municipal programs, 24
  local organizations` tail, and the hand-written Scope totals. One added local row therefore rewrote the block
  every family in the province reads. All three count sites were removed; a dummy Hamilton program and a dummy
  Toronto resource each left `alpha_context_core.txt` byte-identical. `check_coverage_sync.py` is now
  **inverted** — it FAILS if a derived count reappears in the served prose, because a silently re-widened gate
  is the kind of thing nobody notices until a wave costs a full suite over one row.
- **Onboard a NEW area** → core changes in **three** lines (the local-tier header list, the
  `geography_crosswalk (…)` municipality enumeration, that area's COVERAGE INDEX line) → **full gate, and this
  one cannot be fixed.** The area LIST has to stay in core: a family in Ottawa gets no slice, so that
  enumeration is the only thing that can answer "do you cover Ottawa?". A representative subset + the new
  area's scenarios is a defensible **judgement about risk**, never a structural guarantee, because slices are
  provably disjoint.
- **Any FEDERAL/PROVINCIAL row, any change** → core by definition → **full gate**. Sharding changed nothing here.
- **A reclassifying edit** (`serves_municipalities` / `jurisdiction`) → the row **MOVES** between artifacts →
  served change in two places → **full gate**. A "routine refresh" touching these two fields is not routine.
  Since E0 a `serves_municipalities` edit on a local RESOURCE can also change how many slices it lands in — a
  cross-area body now duplicates into every area it serves instead of being promoted to core.

**Check it in seconds, don't argue it:** regenerate, then `git diff --stat -- alpha_context_core.txt` —
byte-identical core = the narrow gate applies.

**The rule is written out once, in `landscape_onboarding_runbook.md` §4A** (the four Layer-1 skills point at
it; `scripts/shard_classify.py`'s docstring is the authoritative source for *which artifact a row renders
into*). See [[retrieval-sharding-decision]]; read every gate result per [[golden-suite-variance-floor]].

---

What flows into the **served** alpha prompt (so a change is **golden-gated**, [[gated-opus-run-approval]]) vs
what is **store-only** (validated + committed but invisible to the model in V1 → no golden gate), as wired in
`scripts/build_alpha_context.py` + `scripts/regenerate_artifacts.sh`:

- **Served (compact mode → `alpha_context_compact.txt` + `web/prompt/` copy):** `programs` fields **only those
  in the `COMPACT_FIELDS["programs"]` allow-list**, plus `requirements`, `evidence_types`, the joins,
  `program_interactions`, `diagnoses`, `geography_crosswalk`, and **`local_resources`**. Changing ANY of these
  changes the served prompt → **golden-gated**.
- **Store-only:** (a) a NEW `programs` column **not added to `COMPACT_FIELDS`** (e.g. `action_url`,
  `appeal_window`, `retroactive_window` from Phase 2) — excluded from compact, appears in the non-served
  `alpha_context_full.txt` only; (b) a CSV **not assembled into context at all** (`means_test_rules`,
  `fund_spend_catalog`). Both are byte-identical-served → **no golden gate**.

**The trap (hit 2026-06-19, Phase 2):** `local_resources` IS served. Adding rows to it (the IF + navigator
orgs — OIFN, Plan Institute, Pathway to Benefits) changed the served compact prompt (~48 lines) and broke
"store-only", even though the action_url column itself stayed clean. They were pulled back out and deferred to
the golden-gated Phase 3. **Rule of thumb:** adding a Layer 1 **column** can be store-only; adding **rows** to
an already-served table (programs, local_resources, interactions, geography) is NOT — it's golden-gated.

**Verify store-only by construction, not by intent:** after regenerate, diff the served artifacts — since
sharding that means `git diff --quiet -- alpha_context_core.txt 'alpha_context_slice_*.txt' web/prompt/`
(the original form named the compact artifact + a `web/prompt/` copy that no longer exists) — green = truly
store-only.

**Refinement (2026-06-26) — the gate tracks the served OUTPUT, not the source, and not every served-diff needs a
run.** A golden run validates the model's *behavior*, and the model only sees the rendered
`alpha_context_compact.txt`. So: (1) a **pure refactor** that changes source code but renders **byte-identical**
output (`git diff` empty on the compact) is gate-free — there's no behavioral change to test (the MEDIUM
area-injection aimed for this). (2) A served diff that is **non-empty but purely cosmetic** — naming
consistency, whitespace/reflow, reordering, a redundant completeness bump that adds no information the model
didn't already have — is **owner-can-call-it gate-free** (the line-13 / runtime-header / MEDIUM class; owner bar
2026-06-26: "small enough"). (3) A served diff that changes **behavior-relevant content** (a program fact, a
rule, a voice instruction, the operative prompt body — e.g. the SMALL changelog-strip removed ~9.3K served
chars) **needs the golden gate**. The discriminator is "does the model's *knowledge or instructions* change,"
not "did any byte change." See [[data-integrity-guard]], [[prompt-coverage-sync]], [[golden-run-cost-forecasting]],
[[gated-opus-run-approval]].
