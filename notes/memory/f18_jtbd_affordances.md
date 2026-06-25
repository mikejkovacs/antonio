---
name: f18-jtbd-affordances
description: "F18 first user-facing product surface — empty-state starter tiles + live state indicators SHIPPED (iteration 1); share/export affordances (copy/PDF/email) designed for iteration 2. Tiles need NO prompt change."
metadata:
  node_type: memory
  type: project
---

The roadmap **F18** (first JTBD-mapped UI surface beyond the chat box). Lives in the Next.js `/web` app
([[mvp-phase1-build-stack]]). Started 2026-06-24.

## Iteration 1 — SHIPPED + LIVE (pushed to `origin/main` 2026-06-24, Vercel auto-deploy)
Final pushed range `3e8aa06..fcf2393` (8 commits): tiles + state indicators + copy icon + centered/docked
layout + the copy/order/spacing/subheader tweaks. All UI-only (no prompt/prefix change → no cache rewrite).
All in `web/components/Chat.tsx`. **Pure UI through the existing `/api/chat` path — no served-prompt or
Layer 1 change → not golden-gated** ([[store-only-vs-served-gate]]). The tiles ship product-authored opener
messages, but they're ordinary user turns over the unchanged context.
- **Empty-state starter tiles** — first-person, caregiver-warm, deliberately *thin* openers (no em dashes —
  owner: caregivers aren't used to them; use periods/commas). Tap → sends as the first message → tiles
  vanish once a conversation starts. Meets "awareness precedes navigation" + the forwardable-link driver.
  **Final 8 (owner-curated 2026-06-24; may trim later):** A1 "We just got a diagnosis. Where do we start?" ·
  B2 "I heard about a benefit. Can we get that too?" · B4 "Can you check we're not missing any benefits?" ·
  A2 "My child is turning 18. What should we plan for?" · B3+N1 "I have a doctor's appointment about the
  Disability Tax Credit. What should I ask?" · D2/N3 "What can we do safely without affecting ODSP
  payments?" · N1 "Help me with answers for a form about my child." (guide-only, NO upload/fill promise —
  F15 "guide" rung; upload+fill is the deferred form-help build) · B6 "I'm managing Passport funding. What
  does and doesn't qualify?" (answerable from Layer 1's 82-row spend catalog). All 8 work today off
  conversation context, no prompt change, not golden-gated. Layout: `grid-cols-1` (mobile stack) →
  `sm:grid-cols-2` → `lg:grid-cols-4` (2 rows of 4 on laptop); tuned compact (text-sm/leading-snug/gap-2.5/
  rounded-xl) within the max-w-3xl chat column — known-tight, owner OK to start. Open lever if too crammed:
  widen the tile band beyond 768px on large screens.
- **State indicators** (were missing/static; owner flagged as critical): recording = red pulsing dot +
  "Recording… tap the mic to stop" + pulsing red stop button; transcribing = pulsing "Transcribing" +
  bouncing dots; thinking = pulsing "Thinking" + bouncing dots while the model generates.
- **Per-answer Copy button** — clipboard icon → checkmark + "Copied" on tap (success cue works on touch;
  title/aria give a desktop hover tooltip). Copies that one answer only.
- **Empty-vs-active composer placement** (standard LLM-chat pattern): empty state centers the composer
  (intro line above it, 8 tiles below) vertically; on first send it **docks to the bottom** for the rest of
  the thread; New conversation returns to centered. Composer extracted to a `renderComposer()` helper
  rendered in either spot. Clean *switch* (not an animated glide — glide is a deliberate separate later
  experiment, drop-if-it-doesn't-work). Centering uses the `m-auto` flex pattern (centers when it fits,
  scrolls from top when it overflows, e.g. 8 tiles on mobile). Header ("Antonio" + subheader + divider +
  New-conversation button) stays anchored at top; the "Start by telling me…" intro moved out of the header
  into the centered group.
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

## Iteration 2 — share/export affordances
**Copy-icon: LIVE.** **PDF download: BUILT + LIVE 2026-06-25 (commit `1ce1192`, pushed).**

**Email: BUILT + LIVE 2026-06-25 (commit `3887047`, pushed).** `web/app/api/email/route.ts` (Resend) +
`web/components/EmailModal.tsx`; `email_shares` table created in Neon (shared prod DB); `RESEND_API_KEY` in
Vercel + local; domain `askantonio.ca` verified; sends from `noreply@askantonio.ca`. **pdfmake 0.3 gotcha
hit + fixed:** `getBase64()` returns a Promise now (0.2's callback form hung) — `pdf.ts` shared `buildPdf()`
feeds both download + base64-for-email. Verified vs Resend `delivered@resend.dev` sink (owner/shared notes,
validation, dedup, attachment, aggregate row), modal e2e reached "Sent", `next build` clean. Spec as
locked: Envelope icon + "Email" label in the action row
under the **latest answer only** (whole-thread, like PDF). Opens a **modal** ("Email this conversation").
Fields: **"Your email"** (the owner) + **"Share with someone else (optional)"** + **"+ Add another"** (cap 5).
Validation: ≥1 valid email; Send disabled until valid; "Sending…"; success **"Sent ✓"** auto-close ~1.5s;
error inline, keep addresses. Sends the **same branded whole-thread PDF as attachment** from
**`noreply@askantonio.ca`** (Resend). **Conditional cover notes:** the "Your email" recipient gets *"Your
conversation with Antonio / Here's your recent conversation… askantonio.ca"* (NO "pick up where you left off"
— threads aren't stored); "Share with someone else" recipients get *"A conversation with Antonio was shared
with you / Someone shared their recent conversation… askantonio.ca"* (honest subject + one explainer line +
single soft CTA = not spammy). **Aggregate logging in Neon: `{thread_id, recipient_count, timestamp}`, NO
addresses** (may persist later) — a shareability signal ([[shareability-as-design-driver]]). **DNS lives in
VERCEL** (askantonio.ca nameservers = vercel-dns.com; GoDaddy is registrar only); Resend domain = root
`askantonio.ca`. **Build gated on:** owner creates Resend API key + verifies the domain + sets
`RESEND_API_KEY` in Vercel env + `web/.env.local`. Then build `/api/email` + the modal, test a real send.

PDF implementation: `web/lib/pdf.ts` dynamic-imports **pdfmake 0.3 + marked +
html-to-pdfmake** (kept out of main bundle); text-based/selectable; answer markdown (headings/bold/italic/
lists/links/tables) → real PDF text; corner branding "Antonio" (TL+BL) / "askantonio.ca" (TR+BR) every page;
filename `Antonio-conversation-YYYY-MM-DD.pdf` (en-CA date, client-side). pdfmake 0.3 vfs gotcha: use
`pdfMake.addVirtualFileSystem(vfs)` (vfs_fonts default-exports the vfs object). Button = download icon +
"PDF" label, shown only under the **latest** answer (whole-thread action; exports all turns); per-answer Copy
unchanged. `next build` compiles clean (the real pdfmake/vfs prod-bundle risk — passed). Verified: rendered a
valid 2-page Letter PDF in preview. **Owner-confirmed specifics (2026-06-24):**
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
