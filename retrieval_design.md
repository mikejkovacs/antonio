# Retrieval Design — V1 Alpha

**Version:** 0.1
**Schema target:** Layer 1 v0.11
**Status:** Design + reference implementation. The alpha can run against this as-is for early caregiver testing.

---

## Design choice for V1: in-context inclusion

Layer 1 is small enough to fit entirely in a single LLM context window today. Specifically:

- 38 programs (~30K tokens with all fields including notes)
- 55 requirements (~10K tokens)
- 50 evidence types (~12K tokens)
- 359 join rows (~15K tokens)
- 52 interaction rules (~20K tokens)
- 26 diagnoses (~5K tokens)
- Schema doc + decline templates + question map (~20K tokens)

Total: ~112K tokens. Well within current frontier-model context limits (200K-1M).

**The V1 design is: load the entire Layer 1 + system prompt + recent conversation into context every turn.** No vector embedding, no chunked retrieval, no RAG plumbing. The model has the whole picture and reasons across it directly.

Trade-offs:
- ✅ **No retrieval error.** The model can always see everything; nothing is hidden behind a faulty embedding match.
- ✅ **Multi-hop reasoning works natively.** Tracing cascades like DTC → RDSP → CDB → CDCP doesn't require pre-fetching the right rows.
- ✅ **Simple to operate.** One context block. Easy to validate against the golden test scenarios.
- ⚠️ **Higher per-turn cost.** ~112K input tokens per turn. At today's prices (~$3/M input), each user message costs ~$0.34 to process. Manageable for alpha; not manageable for production at scale.
- ⚠️ **Scales only to alpha.** Once Layer 1 expands beyond ~300K tokens (e.g., adding other provinces, more programs, much richer interactions), this design fails and we need real retrieval.

For V1 alpha, the trade is right. We can iterate the model's behavior without fighting retrieval infrastructure.

---

## What the alpha context block looks like

Each turn assembles (in this order):

1. **System prompt** — the contents of `alpha_system_prompt.md` (~3K tokens).
2. **Decline language templates** — `decline_language_map.md` (~5K tokens).
3. **Schema overview** — first ~600 lines of `schema.md` covering Layer 1 tables (~15K tokens). Layer 2 sections omitted.
4. **Programs (CSV-rendered or YAML-like)** — `data/programs.csv` formatted for readability (~30K tokens).
5. **Requirements** — `data/requirements.csv` (~10K tokens).
6. **Evidence types** — `data/evidence_types.csv` (~12K tokens).
7. **Program × Requirement × Evidence joins** — `data/program_requirement_evidence.csv` (~15K tokens).
8. **Interactions** — `data/program_interactions.csv` (~20K tokens).
9. **Diagnoses lookup** — `data/diagnoses.csv` (~5K tokens).
10. **Conversation so far** — turns from the current session.
11. **User's current message.**

The build script in `scripts/build_alpha_context.py` assembles items 1-9 into a single text block that gets prepended to the conversation. Items 10-11 are conversation state managed by the chat runtime.

---

## What's NOT in context

- Layer 2 schema (persons / care_receivers / caregivers / etc.) — not used in V1 alpha (no persistent user state)
- Brief documents (`notes/v1_brief_*`, `notes/jobs_to_be_done.md`) — internal design notes, not runtime data
- The verification scripts, migration scripts, build_views.py — operational, not runtime
- The findings note + stress test doc — historical context, not runtime
- This retrieval doc itself — design doc, not runtime

If users ask about scope, decline language, or what the alpha can/can't do, those answers come from the system prompt (item 1). If users ask substantive program questions, the Layer 1 data (items 4-9) answers them.

---

## Update cadence

The context block is rebuilt **whenever Layer 1 changes**. Specifically:
- After each quarterly freshness pass
- After any policy change that triggers an interim update (Ontario budget; federal benefit-year transition; ODSP rate change)
- After any URL audit (whether anything changed or not — to recompute `last_verified_date`)

For the alpha session itself, the context is static across the conversation — same data block for all turns.

---

## Honest limits of this approach

1. **No personalization across sessions.** Each session starts fresh. The alpha doesn't remember "the Smith family" from yesterday. This is a deliberate V1 alpha-scope choice (Layer 2 is needed for persistence).

2. **Token cost.** As noted, ~$0.34/turn. For 100 alpha users having 10 turns each per week, that's ~$3,400/month. Manageable. Not OK for production.

3. **Verbose responses risk.** With everything in context, the model might pull too much detail into a single answer. The system prompt's "Render in caregiver-warm language; don't quote large chunks" guidance counters this; needs golden-test validation.

4. **No structured tool calls in V1.** Some answers would benefit from explicit lookups (e.g., "find all programs where age_min ≤ 12 ≤ age_max"). For V1 we rely on the model to do this reasoning correctly given the data in context. V1.x may introduce explicit query tools.

---

## V1.x → V2 migration path (when this design breaks)

When Layer 1 expands beyond ~300K tokens (other provinces, much richer evidence catalog, Layer 2 family state):

1. **Embed each program's full row + plain language summary** as a vector; alpha embeds the user query and retrieves top-K programs.
2. **Always include the interactions + diagnoses + decline templates** in context (these are small, ~30K tokens, and the multi-hop reasoning needs them globally).
3. **Always include the schema overview** so the model knows the data shape.
4. **Retrieve requirements / evidence types** by joining against the retrieved program set.

This hybrid (retrieve heavy data; always-include light reasoning data) is the natural next step.

---

## Reference build script

See `scripts/build_alpha_context.py` for the implementation that assembles the in-context Layer 1 block.

```bash
python3 scripts/build_alpha_context.py > /tmp/alpha_context.txt
wc -c /tmp/alpha_context.txt
```

The script produces a single text artifact ready to prepend to any alpha conversation. Update + re-run whenever Layer 1 changes.
