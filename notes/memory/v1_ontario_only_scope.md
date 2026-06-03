---
name: v1-ontario-only-scope
description: V1 and likely several subsequent versions only serve Ontario residents. Other provinces are deliberately out of scope until later.
metadata: 
  node_type: memory
  type: project
  originSessionId: 3db95e33-0a77-43ad-a562-667d7f619a6c
---

**The constraint.** V1 only serves Ontario residents. Likely several subsequent versions too. Other-province families are *not* the target user, even though they would benefit from the federal-only portion of the cobble (DTC, RDSP, CDB, CDB-child, CWB-disability, CDCP).

**Why this is deliberate.** Two reasons:
1. **Prove out one province first.** The provincial cobble is the half of the model where real depth lives. Ontario alone is 16 programs already modelled. Adding BC/Alberta/Quebec/Atlantic each adds 8-15 more programs each, with their own administering bodies, gates, and quirks. Doing one province well before expanding is the disciplined sequence.
2. **Ontario is the largest population.** ~40% of Canadians. Validating on the largest province first maximises the population that V1 reach can touch.

**How to apply.** When suggesting product directions, scope, wedges, or capabilities:
- Don't propose features whose primary value is to non-Ontario users.
- Don't suggest expanding the cobble to other provinces as a near-term move.
- If a non-Ontario user appears in any scenario, treat them as out of scope rather than a parallel use case.
- When discussing population sizing, recruitment, or market scope, anchor on Ontario residents.

**When this might change.** After V1 and subsequent versions have proven the model in Ontario, horizontal expansion to other provinces becomes a real conversation. But that's V4-ish territory, not near-term.

Related: see the README for the bounded population definition; this memory tightens the geography constraint specifically.
