# Antonio — build plan to MVP

**Date:** 2026-06-02
**Status:** Planning doc. Captures the architecture decision from the v0.7 voice-tuning session and lays out a phased path from today's prompt-only alpha to a fine-tuned, retrieval-backed MVP — with **voice as a first-class modality** throughout.

---

## The core idea: split data from behavior

There are three places knowledge can live in an LLM product, plus a fourth axis (how the request is decomposed):

1. **The prompt / context** — what we send on every call. Cheap to change, slow and expensive to send, capped by the context window. Good for *stable behavior* and *small, stable facts*.
2. **The weights** — baked in by fine-tuning. Free at inference (no per-call token cost), but frozen until you retrain, and **not citable or auditable**. Good for *behavior/voice*, terrible for *facts that must stay fresh*.
3. **External retrieval / RAG** — facts fetched per query from a store, injected into context just-in-time. Good for *facts that change* and *large corpora you can't fit in context*.
4. **Pipeline decomposition** — splitting one monster call into stages (draft → voice-edit → correctness check). Orthogonal to the above; trades latency/cost for control.

**The decision rule for Antonio:**
- **Voice + discipline = behavior → eventually weights.** Tone, acronym discipline, the banned-arithmetic reflex, decline structure. This is what we're tuning now in the prompt; it's the natural fine-tuning target once stable.
- **Layer 1 = facts → retrieval, never weights.** Dollar figures, thresholds, waitlists, program rules must stay fresh and **citable to a source** ([[layer_one_freshness_commitment]]). Baking them into weights would make them stale and un-auditable — the opposite of what this product promises. Facts get retrieved and kept fresh, never frozen.
- **Stable core = prompt, cached.** The unchanging spine of the system prompt is a prompt-caching candidate **once we have live, repeated traffic** (see note on caching below).

---

## Note on caching (correcting a session misstatement)

Prompt caching is **not** something we're doing today, and there was nothing to "turn on." We only make **test calls via `scripts/run_golden_tests.py`** — each run re-sends the full ~86K-token context fresh, with no `cache_control` markers and no live service in front of it. Caching (Anthropic's 5-minute TTL on marked prefixes) only pays off when the **same prefix is sent repeatedly by live traffic**. It becomes relevant in Phase 1 (live service), not before.

---

## Where we are (Phase 0 — done / ongoing)

- **Prompt-only alpha.** `alpha_system_prompt.md` at v0.7. Full Layer 1 stuffed into context on every call.
- **Golden test harness.** 17 scenarios, graded by hand against named failure modes. Results files versioned per iteration.
- **Model:** `claude-opus-4-8` ([[model-and-runtime-config]]) — used the same model both internally (golden tests) and externally (concierge demos) to keep the refinement loop free of confounds ([[feedback-clean-eval-loop]]). Supersedes the prior Sonnet 4.6 default; the 4.5→4.6 swap had erased most of the old prompt-iteration ceiling ([[prompt_iteration_ceiling]]), and Opus 4.8 re-baselines from there.
- **What's proven:** shallow/specific rules adhere (banned phrases, banned arithmetic ops). Deep behavioral change is harder; few-shot helps but doesn't fully suppress ingrained habits. Voice is still in flux — which is *why we don't fine-tune yet*.

**Exit criterion for Phase 0:** voice stable across a full 17-test run at v0.7+ (no new regressions; arithmetic clean; affective tone validated by a real caregiver). That stability is the precondition for everything below.

---

## Phase 1 — MVP plumbing (live service, retrieval, caching)

Goal: a real request path, not a test script. Stop stuffing all of Layer 1 into every prompt.

1. **Live service shell.** A thin API/chat surface that takes a user turn, assembles context, calls the model, returns the answer. This is the thing that makes caching and retrieval meaningful.
2. **Retrieval over Layer 1.** Instead of injecting all 38 programs / 26 diagnoses / 52 interaction rules every call, retrieve only the slice the query touches (the program(s), the diagnosis mappings, the interaction rules that fire). Keeps context small, fast, cheap — and lets Layer 1 grow past what fits in a single window. **Facts stay in the store, fetched per query, citable to a source.**
3. **Prompt caching on the stable spine.** Mark the unchanging system-prompt prefix (identity, voice principles, acronym list, discipline rules) with `cache_control`. Now that traffic is repeated and live, the cache actually pays off — big latency/cost win on the parts that don't change between users.
4. **Voice as a first-class modality — design it in now, don't bolt it on.** Treat "does this *sound* like the nurse-by-your-side" as a graded output alongside correctness, not an afterthought. Concretely: keep the golden-test voice rubric running against live-shaped outputs; log every response in a form that can become training data later (input → graded output). Voice is behavior, and behavior is the thing we'll eventually move into weights — so capture it cleanly from day one.

**Why retrieval before fine-tuning:** retrieval solves the *fact-freshness* problem cleanly and is reversible. Fine-tuning solves the *behavior* problem but only after behavior stops moving. Do the reversible, fact-side work first.

---

## Phase 2 — voice-lock (fine-tuning, once voice is stable)

Only when voice has stopped changing (Phase 0 exit criterion held across several iterations) do we move behavior into weights.

1. **Dataset = the graded golden corpus.** Every well-graded golden response (and, by Phase 1, every good live response) is a training example: the input scenario → the ideal voiced, disciplined answer. We are *already building this dataset* every time we grade a run. That's the strategic reason to keep grading rigorously now.
2. **Fine-tune for behavior only — never facts.** The tuned model learns the *voice and discipline* (acknowledge-before-solve, acronym reflex, quote-don't-compute, decline structure). It does **not** learn dollar figures — those keep coming from retrieval, fresh and citable. Behavior → weights; facts → retrieved.
3. **Payoff:** the long discipline sections of the prompt can shrink once the model *is* the discipline. Shorter prompts, lower per-call cost, more consistent voice, less reliance on the model following 16+ enumerated rules every call.

(See the separate session note / answer on *how* fine-tuning works mechanically — you ship a dataset, the provider runs a training job and returns a private tuned variant addressable by ID; you never touch base weights.)

---

## Phase 3 — RAG over local Layer 1 + freshness pipeline

Mature the fact side.

1. **RAG over the local Layer 1 data** as the authoritative fact store — the retrieval from Phase 1, hardened: embedded/indexed Layer 1, retrieved per query, with the **source URL and last-verified date carried through to the answer**.
2. **Freshness pipeline** wired to the quarterly + event-trigger review commitment ([[layer_one_freshness_commitment]]): when a figure changes at source, it changes in the store, and every future answer reflects it — *with no retraining*, because facts were never in the weights. This is the whole payoff of the split-data-from-behavior decision.
3. **Auditability:** because facts are retrieved (not baked), every dollar figure in an answer can be traced to a Layer 1 record and its source. That traceability is the product's trust promise ([[reliability_over_polish]]).
4. **Per-field update cadence + verification runbook (deferred — capture the need now, build later).** Working principle: *every field we maintain is a field we have committed to keeping current.* So each field/column in Layer 1 should carry (or map to) a known refresh cadence — what triggers a re-check, how often, and against which authoritative source. Build an operational **runbook** that turns the quarterly + event-trigger commitment ([[layer_one_freshness_commitment]]) into concrete per-field procedures (e.g. dollar thresholds re-verified each program-year; URLs liveness-checked on a rotation; `last_verified_date` + `confidence` updated on every touch). This is the operational complement to the modeling principle that we populate every depth layer *to the extent it exists*. Not a near-term build — but every field we add now is added on the understanding that it will be on a verification cadence later, so we model deliberately rather than accumulating fields we can't commit to maintaining.

---

## The through-line

- **Behavior → weights** (Phase 2), and only once voice is stable.
- **Facts → retrieval, kept fresh, always citable** (Phases 1 & 3), never frozen into weights.
- **Stable spine → cached prompt** (Phase 1), once live traffic makes caching pay.
- **Voice is a first-class graded modality** from Phase 1 on — captured as training data continuously so the eventual fine-tune is built from our own validated outputs.

Sequencing rationale: do the reversible fact-side plumbing (retrieval, caching) first; lock behavior into weights last, only after it stops moving. We're already generating the fine-tuning dataset every time we grade a golden run — so the disciplined grading we do now is itself MVP investment.

---

## Remaining to MVP — bucketed plan (updated 2026-06-09)

Status vs the original M1–M6 chain (see [[mvp-definition]]): **M1** runbook ✅ · **M2** four local units + provider top-up ✅ · **M3** scoped assembly ⏸ deferred (full in-context fits 4 areas) · **M4** chat surface + voice ✅ deployed (shareable, markdown, 1h-cached) · **M5** validation ~90% (scripted golden 26/26 on opus-4-8; unscripted + 65+ decline open) · **M6** beta sessions in motion (owner-run, separate thread). The product is built and live; remaining work is two buckets, then run the betas.

### Bucket A — Functionality & confirmation (make it work, cheap, verified)
- **A1 · Fix voice dictation** — ✅ **DONE (2026-06-09, commit `8cf3736`, live).** Root cause: AI SDK `experimental_transcribe` re-sniffs format from raw bytes and its `audio/mp4` signature expects `ftyp` at offset 0, but Safari's MediaRecorder mp4 (iOS + desktop) has a 4-byte box-size first → mislabeled `audio/wav` → Groq rejects; Chrome webm matched, so only Safari/mobile broke. Fix: `/api/transcribe` now calls Groq's REST endpoint directly, naming the file from the browser's real MIME type. Verified by deterministic byte proof; owner chose merge-on-diagnosis (positive live call deferred — can't self-serve, see [[mvp-phase1-build-stack]]).
- **A2 · Cost-of-delivery** — ✅ **DONE (verified).** Neon shows a turn taken **58 min** after the prior one got a full 212K cache read (`cw=0`) → **1-hour cache IS engaging**; repeat-play cost solved (~$0.13 vs ~$1.37). **No scoped assembly needed** — the `assembleSystemPrompt()` seam stays the deferred fallback.
- **A3 · Custom domain** — ✅ **DONE (2026-06-09).** **https://askantonio.ca is live** — registered via Vercel ($16.99/yr, Vercel nameservers), apex + www attached to project `antonio`, valid Let's Encrypt cert, serving the app (gate: `/`→307→`/login`). **www→apex 308 redirect set (2026-06-11) — single canonical URL. A3 fully complete, no polish remaining.**
- **A4 · Validation pass** — ✅ **scenario DONE / live behavioral rides with sessions.** Added golden **Test 27** (Care Receiver 65+ age-out decline) to the doc (v0.3, 27 scenarios) + runner (commit `a8ef135`, held from push). Found a real gap (logged, prompt frozen): §6 decline template has no age-out wording. Suite-run gated on owner. Verify-live DATA checks pass (artifact in sync; 4 Toronto providers present; alpha caveat removed; 1h cache). Unscripted-input sanity rides with first live sessions.

### Bucket B — Strategy & beta user
- **B1 · Landscape framing artifact** — ✅ **DONE (2026-06-10).** `notes/landscape_framing.md` (committed `363e6d1`). Resolved the "hard axis": dropped the cash-vs-service split (it would wrongly exclude 43 core programs like OHIP+/ADP/transit) in favour of a **single benefit-structure axis** grounded in the data's `acquisition_model` field — **guaranteed entitlement → allocated → waitlisted** ("once you qualify, do you actually get it?"). Key principle: **taxonomy is a LENS, not a filter — we keep ALL Layer 1 data and reason over everything** (incl. legal tools: Henson Trust, IEP, POA, DSO gateway). Focus *to start* = entitlements (qualifying ≈ getting it; problem is people never hear about them); allocated/waitlist + legal tools covered too and growing. Added a Layer 1→Layer 2 "where this is going" section. Population stated per [[v1-population-bounds]]; doubles as scope-confirmation + the beta-professional explainer.
- **B2 · Beta protocol** — ✅ **DONE (2026-06-10).** `notes/beta_call_guide.md` (committed `18806f1`). Phone-first; one call arc (**warm open → questions BEFORE the reveal → consistent reveal pulled from `positioning.md` → reaction → handoff of live URL + passphrase**). Three persona sheets (**caregiver / adjacent friend-or-grandparent / professional**), before+after questions tagged to **Discovery / Activation / Trust** (signals land differently per persona: caregiver = firsthand; adjacent = the *forward*; professional = accuracy + endorsement). Each before-section has a **benefits-relationship probe** cluster (rely on them? invisible? worth the hassle?). Post-call capture note = D/A/T + 3 failure modes via Neon + `/conversation-review`; **single shared passphrase kept** (per-user attribution deferred).

### Sequencing
**A1 + A2 gate everything** (surface must work + be affordable before betas). **A3** small, do alongside. **B1 → B2** drafted in parallel (B1 feeds B2). **A4** small, rides with the first sessions. Then **run the betas (M6)** — the actual MVP validation, consuming A + B.

### Deferred / post-MVP → now tracked in `notes/roadmap.md`
**`notes/roadmap.md` is the single source of truth for all post-MVP work.** Everything forward-looking
in this doc (the Phase 1–3 plumbing below + the deferred list here) has migrated there as F-items; this
build plan is now **MVP-scoped + architecture rationale** (the "split data from behaviour" thesis and
the Phases narrative remain here as the *why* behind those F-items, referenced from the roadmap). Map:
- Retrieval / RAG / scoped assembly (Phase 1 §2, Phase 3 §1) → **F1**
- Freshness pipeline + per-field update-cadence runbook (Phase 3 §2/§4) → **F3**
- Fine-tuning / voice-lock + training-data capture (Phase 1 §4, Phase 2) → **F8**
- Share affordance + rate-limiting → **F9** · zero-cost mock evals → roadmap parking lot
- *Already done, not future:* live service shell + prompt caching (Phase 1 §1/§3 — live, 1h cache confirmed).

Dropped entirely (not in the roadmap either): recording disclosure + shared-link disclaimer (owner
decision — text not audio; no anonymous-forward mode).

## Related
- [[v1_alpha_approach]] — alpha-first: Layer 1 + thread-scoped chat ships before Layer 2.
- [[prompt_iteration_ceiling]] — what prompt-only can and can't fix; why structural moves matter.
- [[layer_one_freshness_commitment]] — the freshness cadence that argues against baking facts into weights.
- [[caregiver_warm_nurse_tone]] / [[reliability_over_polish]] — the voice and trust targets the fine-tune must preserve.
- [[model-and-runtime-config]] — current base model (Opus 4.8, same model both sides); supersedes the prior Sonnet 4.6 default.
