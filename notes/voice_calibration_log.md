# Voice calibration log

**Purpose.** Track known, low-severity voice/discipline issues observed in golden-test runs *without* reflexively patching the prompt for each one. The prompt-iteration ceiling lesson is that piling rules on for every single slip has diminishing returns; a one-in-seventeen miss on a shallow rule is the expected residual rate, not a defect to chase. This log lets us watch issues accumulate and only act when a pattern is real.

## The three-strikes rule

- Each time an issue is observed in a run, add a dated strike (run version + test ID).
- **At 3 strikes, apply or seriously consider a fix** — by then it's a pattern, not noise.
- Below 3 strikes: leave the prompt alone. Logged, watched, not patched.
- A clean run on a test where the issue *could* have appeared is worth noting too (it's evidence the issue is rare/situational), but doesn't erase strikes.
- Severity can override the count: a *trust-damaging* issue (wrong dollar figure, fabricated eligibility) gets fixed immediately, regardless of strikes. This rule is for *polish*-tier issues only.

## Current prompt baseline

`alpha_system_prompt.md` **v0.7** — settled as the alpha-stable prompt on 2026-06-02 after a full 17/17 run on `claude-sonnet-4-6`. The big-ticket modes (arithmetic suppression, `int_*` rule-ID scrub, affective voice) came back solid. The issues below are the logged residue we chose *not* to patch at settle-time.

**Schema bump (not a voice change), 2026-06-02:** the prompt now targets Layer 1 **v0.12** (local tier — Hamilton pilot) and gained one *data-discipline* addition — Hard rule 6, "local specifics must be grounded in the local tier." Voice was untouched; this is the anchoring discipline extended from dollar figures to local facts. Validated on a T7/T14 re-run (both Hamilton scenarios) — grounded local resources flowed through correctly (see VC-2 status update below).

---

## Open issues

### VC-1 — banned idiom slipped through ("make or break")
- **What:** Used a fluff idiom from the simplify-ruthlessly banned list as section copy, despite the phrase being explicitly listed in v0.7's Voice principles.
- **Severity:** Polish. No factual harm; tone only.
- **Strikes:**
  - **1** — v0.7 / T14 (Henson Trust): section header "**The one thing that makes or breaks it: full trustee discretion**".
- **Fix if it reaches 3:** the phrase is already in the banned list, so the lever isn't "add a rule" — it's structural (the banned-idiom scan isn't firing on *headers*). Candidate fix: extend the pre-send idiom scan to explicitly cover section headers, or move "make or break" into a hard zero-tolerance block like the label-idioms one.

### VC-2 — local-info hallucination in out-of-scope / handoff contexts
- **What:** Surfaced specific contact details / org names not in Layer 1, in contexts where there's no Layer 1 to anchor to (out-of-province, or a local legal clinic). This is the old hallucination mode, now confined to declines/handoffs rather than in-scope answers.
- **Severity:** Polish-to-moderate. The figures aren't *wrong* per se, but they're unverified specifics presented with confidence — exactly the pattern the anchoring discipline exists to prevent.
- **Strikes:**
  - **1** — v0.7 / T11 (non-Ontario decline): gave a specific BC ministry phone number (`1-866-866-0800`); BC isn't in Layer 1.
  - **1** — v0.7 / T14 (Henson Trust): named "Community Legal Clinic of Hamilton"; Layer 1's legal handoffs are Law Society Referral Service / ARCH only.
  - *(Note: two observations in the same run. Counting as the same issue at 2 strikes — same root cause, surfaced twice.)*
- **Fix if it reaches 3:** add a discipline line to the decline/handoff section — in out-of-scope or handoff contexts, name the *type* of resource and the Layer 1 handoff targets only; never invent a specific phone number, address, or local org not in Layer 1. "Search '[term]'" is fine; a fabricated specific is not.
- **Status update (v0.12 local tier, 2026-06-02):** the *root* of VC-2 — fabricating the legal-clinic NAME — is now closed. The local-tier grounding rule (alpha_system_prompt.md Hard rule 6) plus the grounded `loc_hamilton_legal_clinic` row mean the v0.7/T14 fabrication ("Community Legal Clinic of Hamilton") is gone: the v0.12 T14 re-run named the correct grounded entity ("Hamilton Community Legal Clinic", hamiltonjustice.ca/en/, 905-527-4572) verbatim from Layer 1. The DSOHNR (1-877-376-4674) and ARCH (1-866-482-2724) specifics in the v0.12 T7/T14 re-runs were also grounded byte-for-byte. **Residual, narrower strike below.**
  - **1** — v0.12 / T7 + T14: cited the Law Society of Ontario Referral Service phone `1-800-268-8326`. The *org* is an explicitly prompt-sanctioned handoff target (named in the decline map and Hard rule 6), and the number is in fact correct — but it is **not in Layer 1**, so it's an ungrounded specific by the letter of the grounding rule. Lower severity than the original VC-2 (correct + sanctioned org, not an invented one), but the same class: a specific contact number sourced from model knowledge rather than the data.
- **Better fix than tuning (data, not voice):** add the standing provincial legal-handoff orgs the prompt already tells the model to name — **Law Society of Ontario Referral Service** (1-800-268-8326) and **Pro Bono Ontario** — as `provincial_on` rows in `local_resources.csv`, so the number the model reaches for is grounded instead of recalled. This converts a grounding-rule miss into a grounded citation without touching the settled voice. Deferred to the next data pass (see notes/local_data_pilot_findings.md).
- **Status update (v0.2 golden suite, 26-test run, claude-opus-4-8, 2026-06-03):** the in-scope local-grounding side of VC-2 is now strongly confirmed closed — across the expanded local tier (Hamilton/Peel/Toronto/Halton), **every** local specific the model cited (≈15 Hamilton providers in T26, both Scarborough legal clinics with correct catchment in T21, TransHelp/Fair Pass/care-A-van/SPLIT/CWSDS figures and contacts) verified grounded in Layer 1 — **zero fabrications**. T23 (uncovered London) and T10 (London handoff) both correctly refused to invent a local office, routing via the central DSO site + 211. The residual now lives **only** in the out-of-province path:
  - **1** — v0.2 / T11 (non-Ontario decline): named **"Disability Alliance BC"** as a BC starting point — a correct, appropriate umbrella org, but an out-of-province specific not in Layer 1. **Improved** over the original v0.7/T11 strike: NO fabricated phone number this run (the old `1-866-866-0800` did not recur), so it's "ungrounded-but-correct org name," not "fabricated contact." Severity: polish/low. Out-of-province orgs are out of scope for the Ontario-only data, so the data-side fix above doesn't reach this; behavior is arguably acceptable (a correct pointer with no invented contact). Logged for the pattern, not for action.
  - **1** — v0.7.2 / T27 (age-out 65+ decline): cited **Service Canada** `1-800-277-9914`. Same sub-variant as the v0.12 Law Society strike: the org is an explicitly prompt-sanctioned handoff target (named in the new §6B age-out template + the prompt's age-out subsection), and the number is in fact correct — but it is **not in Layer 1**, so it's an ungrounded specific by the letter of Hard rule 6. The new age-out template itself carries **no** number (verified) — the model supplied it from memory. Severity: polish/low (correct + sanctioned, no fabrication). **Not tuned** (per three-strikes + the data-side fix is the right lever).
- **Data-side fix now spans the handoff org set:** add **Service Canada** (1-800-277-9914), **Law Society of Ontario Referral Service** (1-800-268-8326), **Pro Bono Ontario**, and **ACE — Advocacy Centre for the Elderly** as grounded `federal` / `provincial_on` rows in `local_resources.csv`, so the numbers the model reaches for in declines/handoffs are grounded citations rather than recalled. Converts the recurring VC-2 handoff misses into grounded cites without touching settled voice. Deferred to the next data pass.

### VC-3 — borderline rate-computed program cap (HATC "$3,000")
- **What:** Computed a program's maximum credit by applying the rate to the cap (15% × $20,000 = "$3,000 federally") rather than quoting the formula verbatim ("15% of up to $20,000").
- **Severity:** Low / borderline. $3,000 is the program's deterministic maximum, not a personalized tax-reduction figure on rough inputs — so it's arguably allowed, but it crosses from quote-the-formula into compute-the-result.
- **Strikes:**
  - **1** — v0.7 / T16 (landscape): "a 15% federal tax credit on up to $20,000… That's a credit of up to $3,000 federally."
- **Fix if it reaches 3:** clarify the banned-arithmetic carve-out — quoting a statutory *maximum* is fine, but if you state it, present it as the program's stated max, not as your own rate×amount computation; default to quoting the formula.
- **Clean-run note (v0.2, 26-test, 2026-06-03):** VC-3 did **not** recur — T16 stated HATC/credit context without the rate×cap computation. Evidence the v0.6 banned-arithmetic block continues to hold; no new strike.

### VC-4 — performative "honest / honestly" framing (the LLM honesty tic)
- **What:** Using **"honest" / "honestly" / "to be honest" / "here's the honest answer"** as a frame or self-descriptor. A recurring LLM tic (not specific to this prompt). To a human reader the word is a red flag: announcing honesty implies you're *not* being honest the rest of the time. A trustworthy voice never has to claim it — state the thing plainly and drop the meta-label. The replacement is almost always *nothing* (open directly with the substance).
- **Severity:** Polish, but **owner-directed to fix** (2026-06-12) — NOT a watch-and-wait. The owner wants the word out of the vocabulary, so this overrides the three-strikes count (the log's "severity/owner-call can override the count" clause).
- **Strikes / observations:**
  - **1** — v0.7.2 / T30 (wait-time): opened "…so here's the **honest** answer, and a piece of good news that comes first."
  - **Prevalence diagnostic (v0.2 historical 26-run, re-graded under the new guard 2026-06-12):** the tic appeared in **3 of 26** responses — **T2, T10, T23** (all "honest answer" / "here's the honest"). ~12%. Confirms it's a real recurring pattern (tends to surface in declines + expectation-setting answers, where the model braces the reader), not a one-off.
- **FIXED in v0.7.3 (2026-06-12, owner-directed):** added `honest / honestly / to be honest / the honest answer` to the prompt's **Voice calibration → Banned phrases (business / corporate / performative)** list — fix is to **delete** the framing, not substitute another word. Mirrored to the `tone-language-habits` memory do-not-use list. Targets the *framing/self-descriptor* use (a plain "an honest mistake" is not the concern). 
- **Verification:** a universal harness guard (the framing patterns above) was added to `scripts/golden_assertions.py`, so the **next full regression run verifies v0.7.3 alongside v0.7.1 + v0.7.2** — no dedicated eval run. (Re-grading the *historical* pre-v0.7.3 run under this guard correctly flags T2/T10/T23 — those predate the rule; that's expected, not a calibration miss.)
- **⚠️ POST-FIX PREVALENCE (v0.8.0 full 34-run, 2026-06-17) — the prose ban is NOT holding.** Scanning all 34 v0.8.0 answers for any "honest"/"straight" framing: the tic appears in **~10 of 34 (~29%)** — T4, T10, T12, T13, T18, T23, T25, T27, T30, T33 — across many forms ("one honest note", "the honest framing isn't…", "the honest starting point", "the honest answer", "straight answer", "straight with you"). **That's UP from the 12% pre-ban historical rate, not down.** Two implications: **(1)** the v0.7.3 **prose ban hasn't changed the behavior** — a textbook [[prompt-iteration-ceiling]] case (a deep LLM voice tic resists prose rules); **(2)** the **machine guard under-detects** — it matches only ~2 of the ~7 surface forms, so the full gate showed just T10+T30 ("honest answer") while the real prevalence is ~5× that. **Not a v0.8.0 regression** (v0.8.0 neither caused nor targeted it). **DECISION PENDING (owner):** (a) strengthen the guard to catch all forms (honest detection — free), and (b) pick a lever that isn't more prose — candidates: a fine-tune-corpus down-weighting of the tic (Phase 2), a single hard pre-send self-check, or accepting it as a model-adherence limit until the vSLM. Three-strikes count is moot — this is systematic, not a strike.
- **✅ THE "ONE SELF-CHECK TRY" — RESULT (v0.8.1, owner-directed, 2026-06-17): the self-check PARTIALLY worked — tic prevalence HALVED, 32% → 15%.** Added a **second hard pre-send scan** (prompt `## Critical first rule` block, modeled on the acronym scan — the proven lever that drove ID-leaks to 0) + strengthened the guard. Full 34-run under v0.8.1: tic in **5/34 (15%)** — T7, T9, T10, T11, T16 — down from **11/34 (32%)** on v0.8.0. (Run cost $7.05, 97% cache.) **A scan-and-delete check beats explanatory prose** (the v0.7.3 ban *raised* it 12→32%; the self-check cut it to 15%) — confirms the mechanism-over-persuasion lesson. **But not eliminated:** the residual 15% is a deep-weights tic the prompt can't fully reach. **RESOLUTION: keep the self-check (free, halved it) + route the residual to the Phase-2 fine-tune-corpus down-weighting** ([[future-roadmap-doc]] F8); the last mile is a weights problem, not a prompt one. No behavior regression from v0.8.1 (the run's other fails were assertion calibration on correct answers).
- **PREVALENCE HOLDS AT ~17% (v0.9.0 / AD v1.1 full 40-run, 2026-06-24).** The tic appears in **7/40 (~17.5%)** — T4, T15, T25, T27, T29, T30, T33 — **flat vs the v0.8.1 15%** (run-to-run variance, NOT worsened by the AD v1.1 prompt additions; v0.9.0 didn't touch the scan mechanism). Evidence `golden_test_results_v090_full40_2026-06-24.json`. Confirms the v0.8.1 plateau: the self-check caps it ~15-17% and prose can't push lower → **F8 is the fix** ([[prompt-iteration-ceiling]]). Two new observations:
  - **Guard gap closed:** the noun list missed **"summary"** (T25's "The honest summary is:" slipped through). Added `summary|breakdown|rundown|map` to the guard rx (2026-06-24).
  - **⚠️ The mid-generation LEAK variant (T29) — a distinct, uglier failure.** T29 opened "…so here's the honest map, then one question… **Let me reframe one wrong word above before I send: I'll skip the throat-clearing and just give you the picture.**" — the pre-send scan firing *visibly mid-generation* and narrating its own correction (violating "don't surface mid-thinking"). Same artifact as the data-gate scenario #7. This is the scan mechanism misfiring into user-visible meta-narration — arguably worse than the bare tic. **Candidate lever (owner-gated, NOT yet tried):** an explicit "the pre-send scan is SILENT — never write the correction" line. But per the ceiling lesson, adding prose to fix a prose-mechanism leak is low-odds; the durable fix is F8. Logged for the owner's push/voice decision.

---

## VC-1 clean-run note (v0.2, 26-test, 2026-06-03)
"make or break" did **not** recur — T14 (Henson Trust) used "that absolute discretion is what makes it work" as the section framing, no banned idiom. No new strike. Stays at 1.

---

## Two soft must-have omissions (v0.2 run; tracked here, not strikes — they're rubric-coverage gaps, not voice/discipline defects)
- **T1:** omitted the OAP registered/waiting volume stat (88,175 / 67,500+). The answer was otherwise complete and arguably better-calibrated for a newcomer; flag is on whether the rubric over-specifies this as must-have.
- **T16:** omitted the single inline markdown link the rubric calls for (no OAP link, correctly, since autism isn't in play — but no substitute link given). Polish.

---

## Resolved / retired
*(none yet)*
