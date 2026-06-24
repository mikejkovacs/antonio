---
name: f18-jtbd-affordances
description: "F18 first user-facing product surface — empty-state starter tiles + live state indicators SHIPPED (iteration 1); share/export affordances (copy/PDF/email) designed for iteration 2. Tiles need NO prompt change."
metadata:
  node_type: memory
  type: project
---

The roadmap **F18** (first JTBD-mapped UI surface beyond the chat box). Lives in the Next.js `/web` app
([[mvp-phase1-build-stack]]). Started 2026-06-24.

## Iteration 1 — SHIPPED + preview-verified (commit `5597e2f`, NOT pushed)
All in `web/components/Chat.tsx`. **Pure UI through the existing `/api/chat` path — no served-prompt or
Layer 1 change → not golden-gated** ([[store-only-vs-served-gate]]). The tiles ship product-authored opener
messages, but they're ordinary user turns over the unchanged context.
- **Empty-state starter tiles** — 4 first-person, caregiver-warm, deliberately *thin* openers mapped to
  top-tier jobs (A1/B2/B4/A2). Tap → sends as the first message → tiles vanish once a conversation starts.
  The four titles: "We just got a diagnosis — where do I start?" · "I heard about a benefit — can we get it
  too?" · "Can you check we're not missing anything?" · "My child is turning 18 — what should we plan for?"
  Meets "awareness precedes navigation" + the forwardable-link/shareability driver.
- **State indicators** (were missing/static; owner flagged as critical): recording = red pulsing dot +
  "Recording… tap the mic to stop" + pulsing red stop button; transcribing = pulsing "Transcribing" +
  bouncing dots; thinking = pulsing "Thinking" + bouncing dots while the model generates.
- **Per-answer Copy button** with "Copied" feedback.
- Verified desktop + mobile (tiles stack to 1 col) by stubbing network/mic locally — **the dev
  `.env.local` has a smoke-test `ANTHROPIC_API_KEY` that 401s, so no live Opus round-trip runs locally.**

## KEY FINDING — tiles need NO model/prefix change
The live prompt (v0.9.1) **"Discovery — ask, answer, or surface"** section
(`web/prompt/alpha_context_compact.txt` ~line 465) already makes a thin opener trigger warm, *minimal*
clarifying questions (ask-vs-answer rule + highest-unlock-first + the Uncertain-bucket "invite the gating
fact, don't name the speculative program" + the caseworker floor-then-invite shape). This is exactly why
the tiles are phrased as thin openers — they ride behavior that already exists and is golden-tested
(`min_questions`/`must_not_reask`). Caveat: the logged **C2 brevity wobble** (`answer_design.md`) means
broad-thin queries *sometimes* survey instead of floor-then-invite — tiles exercise that path heavily, so
they're a useful forcing function for the F7 tuning. Empirical confirmation = a ~$1 affected-subset run
(verification spend, NOT a gated change). See [[answer-design-thread]].

## Iteration 2 — share/export affordances (DESIGNED, not built; owner-confirmed specifics 2026-06-24)
Placement: under each answer / thread-level (NO left rail — fights mobile; the app is centered single-column,
voice-first). **The PDF is the artifact; everything else just delivers it. One PDF generator feeds both
Download and Email** (client builds the PDF, Download saves locally, Email POSTs the same bytes to the send
route).
1. **Copy to clipboard** — doable now (already shipped as text "Copy"; just swap to a clipboard icon).
2. **Download conversation as PDF** — no backend. **Scope = WHOLE THREAD** (single thread-level export, not
   per-answer — owner decided). Cleanest v1: `html2canvas` the rendered answer DOM → `jsPDF` (matches
   on-screen formatting; tradeoff = rasterized, text not selectable; selectable text = react-pdf, more work).
3. **Email a copy** — needs infra. **Resend only, free tier, $0 — NO Google Workspace for now** (owner
   confirmed; Workspace ~$30/mo is only needed for a *reply inbox*, not for sending). Send from e.g.
   `noreply@askantonio.ca` via DNS verification (owner adds the TXT records, code wired by us). New
   `/api/email` route holds the key. UI: inline form, one email field + a **"+"** to add recipients
   (both-parents / doctor case). **The email sends the branded whole-thread PDF as an ATTACHMENT + a short
   cover-note body — NOT a raw-text dump of the answer.**
- **Branding requirement:** "Made with help from Ask Antonio · askantonio.ca" footer on the PDF (it's the
  inherently-shareable artifact) and in the email body. (Confirm exact brand string/domain spelling with
  owner — recorded as "Ask Antonio" / askantonio.ca.)
- Build order: Copy-icon now → whole-thread PDF → email (own infra task). Open before building 2/3: PDF lib
  choice (rasterized vs selectable); owner adds DNS records.

No memory×worktree risk: memory work done from the main checkout ([[multi-session-worktree-workflow]]).
Related: [[future-roadmap-doc]] (F18/F15/F19), [[jobs-to-be-done]] via `notes/jobs_to_be_done.md`,
[[shareability-as-design-driver]], [[reliability-over-polish]], [[caregiver-warm-nurse-tone]].
