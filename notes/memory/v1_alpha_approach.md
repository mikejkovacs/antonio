---
name: v1-alpha-approach
description: V1 is being built in an alpha-first sequence — Layer 1 + thread-scoped chat with no persistent memory. Validates Layer 1 + tone + reliability before committing to Layer 2 design. Several key implications for future suggestions.
metadata: 
  node_type: memory
  type: project
  originSessionId: 3db95e33-0a77-43ad-a562-667d7f619a6c
---

The V1 build follows an **alpha-first sequencing**: Layer 1 grounded chat interface with thread-scoped context (no persistent Layer 2 memory between sessions) ships first. The full V1 (with Layer 2, home view, persistent profile, etc.) comes after the alpha validates the Layer 1 foundation in production.

**Why this sequencing.** The alpha tests the most load-bearing assumption — that Layer 1 is correct and complete enough to answer real caregiver questions — before committing to building Layer 2 on top of it. If Layer 1 has gaps, the alpha surfaces them from real caregiver questions before any persistence work is built that would inherit the gaps.

**Key capability implications for the alpha:**

1. **All family context in the alpha is by definition thread-scoped and effectively hypothetical** (no persistent state). This means the alpha can handle "what if my son turns 18" / "what if I open RDSP" / "what if my income drops" questions naturally, because there's no V2 hypothetical-sandbox engine needed — there's nothing persistent to sandbox against. The user provides current frame and hypothetical frame both as thread context; the system reasons over Layer 1 with both. This expands alpha capability meaningfully beyond what I initially scoped.

2. **B1 (renewals/deadlines) splits into two sub-capabilities.** Generic/conditional answers about deadlines work in the alpha ("DTC requires re-verification every 5 years"; "your son is 16; SSAH ends at 18"). Proactive notifications about this family's specific upcoming deadlines do not — those require Layer 2.

3. **Proactive in-thread surfacing is essentially free in the alpha.** When the system answers a question, it should also proactively surface adjacent useful information ("DTC also unlocks RDSP, CDB, CDB-child, CWB-disability supplement, CDCP"). This is a prompt instruction, not an architectural pattern. Should be a baseline behaviour.

4. **Multi-hop reasoning is must-have, not refuse-on.** The trickiest multi-hop questions (RDSP-ODSP interaction; DTC re-verification at 18 affecting RDSP/CDB; ODSP earnings exemption math) are exactly what caregivers can't answer themselves — refusing them defeats the value proposition. Layer 1 must encode rules at sufficient granularity to support multi-hop reasoning. The `program_interactions` table (added in v0.8) is the structural container for this.

**The value proposition is bidirectional.** Validated by real caregiver signal (the Gabe call + Reddit research): families don't just *miss* benefits they qualify for — they also *over-apply* and waste money on programs they don't qualify for or don't need yet. The product helps with both directions: claim what's theirs, AND don't chase the wrong things. Future framing of value should capture both.

**Layer 1 quality is paramount.** Because the alpha is Layer-1-only, the user explicitly chose to invest extra in Layer 1 quality (gap pass + confirmatory pass + interaction rules at completeness) before alpha launch. The thinking: pay the cost once in Layer 1; future Layer 2 build is cheaper because Layer 1 is rock-solid. This sequencing decision should be respected — don't suggest jumping to Layer 2 work before Layer 1 is verified.

**Caregiver validation conversations remain the binding constraint (CP2)** even in the alpha-first approach. The Layer 2 schema draft and question map both exist as hypotheses awaiting caregiver input. Alpha launch + Layer 2 design refinement can run in parallel — the alpha gives real-user signal on Layer 1 quality while caregiver conversations validate Layer 2 design.

**How to apply.** When suggesting product directions or build sequencing:
- Don't propose features that require Layer 2 persistence as part of the alpha
- Don't suggest deferring multi-hop reasoning support — it's required
- Respect the bidirectional value framing (claim + don't-over-apply)
- Treat Layer 1 quality investment as the right move for the current phase
- When suggesting capabilities, distinguish thread-scoped (alpha-ready) from persistent (V1-full)
