# Bucket B — new-session kickoff prompt

Paste the block below into a fresh session to pick up Bucket B (landscape map → beta-user questions). Scope was resolved with the owner 2026-06-10 (see `v1-population-bounds`), so it's baked in — no re-litigating needed.

---

```
Continuing Antonio (caregiver-navigation MVP; Ontario, Care Receiver ≤65). Project lives at ~/Developer/Antonio (monorepo: Python data tooling at root, Next.js app in /web). The product is built and LIVE at https://askantonio.ca — this session delivers Bucket B (strategy/beta): B1 a landscape framing artifact, then B2 beta-user question sets. We'll ideate/back-and-forth on both before finalizing.

READ FIRST, for full context:
- memory/MEMORY.md (the index), then especially these memory docs:
  • For state: mvp-phase1-build-stack (master state doc), mvp-definition (milestone chain + status).
  • For B1 (landscape map): v1-population-bounds (SCOPE — read closely), v1-ontario-only-scope, landscape-not-cobble, disability-relevance-inclusion-rule, benefit-gap-individual-framing, people-problem-outcome-framing, antonio-wedge-and-longterm-roadmap, positioning-doc.
  • For B2 (beta questions): mvp-validation-criteria (Discovery/Activation/Trust), mvp-definition (access/capture + personas), shareability-as-design-driver, the industry note lifeplan-hq-empowering-ability (persona insights), caregiver-warm-nurse-tone, reliability-over-polish.
- In the repo: notes/mvp_build_plan.md → the "Bucket B" section (task list); notes/positioning.md; conversation_learning_runbook.md + the /conversation-review skill (capture); notes/cost_of_delivery.md (context only).

WHERE THINGS STAND (Bucket A complete in the prior session):
- Live at https://askantonio.ca (custom Vercel domain + SSL; passphrase-gated, shareable, voice input, markdown, 1h-cached opus-4-8). vercel.app URL still works; www→apex 308 redirect set.
- A1 voice dictation FIXED (Safari mp4 → direct Groq REST). A2 cost: 1h cache verified engaging (~$2.15 cold / ~$0.14 warm; see notes/cost_of_delivery.md) — no scoped assembly needed. A4: golden Test 27 (65+ age-out decline) added (suite now 27; not run — gated on owner).
- Cache warmer BUILT + LIVE: /api/warm (token-gated max_tokens:0 keep-alive), Neon flag, `npm run warmer:status/on/off`, cron-job.org pinging every 30min. Default OFF (turn on before a testing window).
- Layer 1 = 79 programs / 69 local_resources across Hamilton/Peel/Toronto/Halton.

POPULATION SCOPE (resolved 2026-06-10 — use as-is for B1):
- Ontario, Care Receiver age ≤65.
- Qualifying condition = a permanent PHYSICAL disability OR a DEVELOPMENTAL disability — BOTH are primary, independent qualifying conditions.
  • Physical = mobility / sensory / neuromuscular (cerebral palsy, spinal-cord injury, vision/hearing loss, etc.).
  • Developmental = significant intellectual + adaptive limitations, onset before adulthood (autism, intellectual disability, Down syndrome, FASD; Ontario's DSO/SIPDDA category).
- Mental health: STANDALONE / primary mental illness is OUT (a different population + service system; a deliberate future-expansion candidate). Mental-health needs that CO-OCCUR with a qualifying physical/developmental disability (dual diagnosis) are IN — accounted for as part of that person's picture.
- TERMINOLOGY: never use "mental disability" (ambiguous). Say "developmental disability" (in) vs "mental health / mental illness" (out). Professionals will probe this boundary.

DELIVER BUCKET B, in this order:

B1 · Landscape framing artifact (do FIRST). A simple, shareable explainer of how we think about Ontario's disability-benefits landscape — the answer when a professional (the owner will talk to several) or anyone asks "who do you focus on, what do you cover, what do you exclude." Not a curt "X or Y," but "here's how we think about it." Doubles as scope-confirmation and the explainer handed to beta users (esp. professionals). Two axes:
  (a) POPULATION — as resolved above (≤65, Ontario, physical OR developmental; mental health standalone-out / co-occurring-in).
  (b) BENEFITS vs PROGRAMS (the harder, central part) — formalize what's been discussed: we focus on benefits that are ENTITLEMENTS (in scope) as opposed to PROGRAMS / paid supports (out of scope today; we DO want to catalogue those programs in a future version — note that as the forward path, not now).
  Keep it basic: a short narrative (1–2 paragraphs) + a small/simple visual. Expect ideation with the owner.

B2 · Beta-user question sets (do SECOND; B1 informs it). Phone-first conversations, with askantonio.ca as the follow-up URL. Three personas, questions tailored to each:
  1. Industry professionals (people who work in the field helping families).
  2. Friends/family adjacent to a caregiving family (e.g., a close friend of someone with a disability; a grandparent whose grandchild is disabled).
  3. Caregivers directly.
  Map each persona's questions to the validation signals — Discovery / Activation / Trust (see mvp-validation-criteria). Capture via Neon + /conversation-review. Expect ideation with the owner.

STANDING RULES / GOTCHAS (carry these):
- Do NOT tune the v0.7 voice (the prompt in alpha_system_prompt.md). These deliverables are docs/content, not app or prompt code.
- Caregiver-warm tone (direct + caring + competent) for anything user/professional-facing. Reliability-over-polish.
- Commit meaningful chunks by default (to main per repo pattern; pause before pushing if it'd trigger a pointless redeploy, or push when asked).
- Memory: edit canonical files under ~/.claude/projects/-Users-michaelkovacs-Developer-Antonio/memory/; the Stop hook mirrors to notes/memory/ — commit the mirror.
- Ontario-only, Care Receiver ≤65. Plain words ("landscape," not "cobble").

START by reading the memory + the Bucket B section of notes/mvp_build_plan.md, confirm the B1→B2 plan with the owner, then begin B1.
```
