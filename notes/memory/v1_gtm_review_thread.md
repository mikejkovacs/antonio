---
name: v1-gtm-review-thread
description: "V1 'where are we → go-to-market' synthesis. FIRST PASS DONE 2026-06-25: state-of-play + GTM/learning plan drafted from fresh logs. Product validated in the wild; bottleneck = distribution + measurement (attribution wall). Owner: widen audience to all family caregivers, ship ?ref= tag."
metadata:
  node_type: memory
  type: project
---

A **V1 go-to-market review** — strategy/synthesis, not build. Set up 2026-06-25 after the visual rebrand
([[design-rebrand-handoff]]); **first pass completed 2026-06-25.** Directive runbook:
`notes/next_session_v1_gtm_review.md`.

**Premise (owner's words):** V1 = the live **Layer 1** tool. No accounts/auth/persistent profile yet — fine
for V1. V1's job is to **get real caregivers using it and LEARN from usage before building Layer 2.**

## What the first pass found (fresh Neon logs Jun 16–25, via `conversation-review`)
- **The product works** — ~12 conversations read in depth: answer quality consistently excellent, **zero
  fabrications**, AD v1.1 + v0.9.1 behaviors confirmed **live in production** (Value Preview buckets, "5+yr"
  wait anchor, situation-and-pivot opening, action-source links, proactive CCC, don't-over-apply phase-outs).
  **The bottleneck moved from answer-quality to distribution + measurement.**
- **Volume jumped** ~5 threads → **35 sessions.** Two shapes: F18 starter-tile clicks (Jun 24–25, likely owner
  QA — tiles validated, need no prompt change) + a real spine of organic free-text users.
- **User base is WIDER than the positioning:** uncle, grandparent, sibling, and **the disabled person
  themselves** (self-advocate — the Toronto 48yo divorce/RDSP thread, strongest answer in the set); care
  receivers aged 6 → 54. We write to "parent of a child"; the product quietly serves a broader set well.
- **Uncovered-locale demand is real & recurring** (Mount Forest/Wellington, Wasaga Beach/Simcoe) — handled
  gracefully (DSO region + 211 + SmartStart, no fabrication) but capped → **F4 has demonstrated pull.**
- **The wall: we can't tell who's using it.** Single passphrase, nothing identifying logged; the tile-click
  wave is indistinguishable from owner QA. **Every GTM learning question collides with this** ([[usage-review-first-learnings]]).
- **Reconciled vs D/A/T ([[mvp-validation-criteria]]):** Discovery + Trust validated *in the answer*;
  **Activation (act/return) is unmeasurable without identity** — that's the finding, and it points the V1
  learning agenda at the measurement gap, not the answer-quality gap.

## Owner decisions locked (2026-06-25)
1. **Audience = widen to all family caregivers** (not just parent-of-child) — relationship + adult care
   receivers + self-advocates; still Ontario-only + ≤65 ([[v1-ontario-only-scope]], [[v1-population-bounds]]).
2. **Ship the `?ref=` channel tag** — per-channel/per-tester URL tag → `ref` column; tag self-tests
   `internal` (subtracts QA — the single biggest learning-per-build lever). App-only, **not golden-gated**.
   Honest limit: identifies the link clicked, not the person; per-person identity/returns stay F2/accounts.
3. **Deliverables = two new docs** (not extending positioning): `notes/v1_state_of_play.md` (current-state)
   + `notes/gtm_v1.md` (GTM + learning agenda + the loop). Both DRAFTED; GTM is a propose→react→iterate draft.

## Open / next (for owner reaction + the next pass)
- **The V1→Layer-2 gate:** decide whether proven **Activation** requires the F2 accounts step, or whether
  `?ref=` + proxies (multi-turn depth, offer-uptake, share events) are enough. Don't build `?ref=` AND
  accounts reflexively — tie it to this.
- **Message work deferred to next pass** (gtm_v1.md §2/§6): hero-line choice + a widened-"who" line so a
  sibling/self-advocate knows it's for them; channel sequencing (which warm forwarder first).
- **Cheap next actions proposed:** action the warm forwarder queue in `_themes.md` "Open follow-ups" with
  tagged links; confirm F18 share/copy events reach Neon; make `conversation-review` **weekly** during push
  windows; keep the warmer OFF between windows ([[warmer-cost-discipline]]).
</content>
