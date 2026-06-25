# NEXT SESSION — Antonio visual rebrand (DESIGN-ONLY pass)

**Mission:** Implement the full visual rebrand from the Claude Design handoff ("Ontario Caregiver
Benefits Chat" / "Antonio Redesign v2"). This is a **design-only** pass: restyle appearance to match the
spec at high fidelity. **Change NO behavior, logic, state, data flow, API calls, or event handling.** Wire
every restyled element to the **existing** handlers/state — do not reimplement them. If a styling change
seems to require touching logic, STOP and flag it.

All decisions below were locked with the owner on 2026-06-25. Don't re-litigate them — execute.

---

## STEP 0 — Load the design handoff (re-unzip; the prior /tmp copy is gone)

```
unzip -o "$HOME/Downloads/Ontario Caregiver Benefits Chat.zip" -d /tmp/ontario-design
```
Then:
- **READ `/tmp/ontario-design/design_handoff_antonio_redesign/README.md` — THIS IS THE SPEC.** It is
  self-sufficient and high-fidelity: every color (hex), size (px), font, weight, line-height, radius,
  shadow, and spacing value is written out. **Match them precisely.**
- **View** `assets/antonio-logo-terracotta.png` (the terracotta hand-cradling-arm logo).
- The `.dc.html` is a *reference render* — open/read it only for visual nuance; **do NOT copy its markup**
  (it uses a custom runtime). Port the *values*, not the HTML.

## STEP 1 — Load app context
Read: `notes/memory/MEMORY.md`, the `[[design-rebrand-handoff]]` and `[[f18-jtbd-affordances]]` memory
entries. Then the code you'll restyle: `web/app/layout.tsx`, `web/app/globals.css`,
`web/components/Chat.tsx`, `web/components/EmailModal.tsx`, `web/lib/pdf.ts`,
`web/app/api/email/route.ts`. Stack: Next 16 + React 19 + Tailwind v4 (CSS-variable tokens in
`globals.css`), centered column.

---

## THE NON-NEGOTIABLE RULE: appearance only, behavior untouched

These behaviors **already work and MUST keep working exactly as today** — restyle their *look*, never
change *when/how they fire*:
1. **Mic** — voice start/stop + transcribing; keep behavior, restyle (hover/icon color → terracotta).
2. **Send** — enabled/disabled logic stays (disabled when input empty); restyle to terracotta pill,
   darker terracotta `#a1583d` on hover.
3. **New conversation** — behavior stays; restyle to the new pill; hover → terracotta.
4. **Textarea auto-grow** — keep the existing multi-line growth; only restyle the container.
5. **Thinking / transcribing / recording** state indicators — keep firing; restyle to new palette.
6. **Centered→docked input transition on first send** — KEEP (it already exists; renderComposer()).
7. **Copy / PDF / Email action row** + the PDF generation + the email send — behavior 100% untouched.

Owner emphasized these explicitly. The redesign legitimately **recolors** them (that's appearance, allowed)
— it does **not** change their behavior.

---

## LOCKED DECISIONS (owner-confirmed 2026-06-25)

1. **Full rebrand** — palette, typography, identity, landing structure, and all restyled components.
   Apply the whole thing.
2. **Behavior intact, appearance restyled** — confirmed. Hover *colors* change; hover *behavior* stays.
3. **STICKY HEADER = deliberate OVERRIDE of the handoff.** The README says the header is non-sticky;
   we are intentionally overriding that. Make the **slim header (logo + "Antonio" + New conversation,
   ~60px)** **sticky on the ACTIVE CHAT view only.** Solid bg `#f3efe6`, bottom border `#e7e0d1`. The
   **landing keeps its centered identity block (NO top bar).** This is the ONE behavior change we make on
   purpose — everything else is pure restyle. (Rationale: the old tall header is gone — subheading +
   paragraph move into the landing body — so a 60px sticky bar is tenable, including on mobile, and keeps
   "New conversation" always reachable.)
4. **Copy/PDF/Email action row** — NOT in the design (it postdates the mock). **KEEP it, restyle to the
   terracotta look**, appearance only.
5. **Rebrand the adjacent surfaces too:** PDF branding → terracotta (`web/lib/pdf.ts`); email cover-note
   accent link → terracotta (`web/app/api/email/route.ts`); **email modal** (`EmailModal.tsx`) → restyle
   to the new palette/fonts. Behavior untouched on all.
6. **Fonts + logo + mobile:** add Newsreader (headings/wordmark) + Hanken Grotesk (body/UI) via
   `next/font/google` in `layout.tsx`; add the logo PNG to `web/public/`; handle mobile responsively
   within the spec's intent (README gives desktop values — adapt column/tiles/header for narrow and
   verify at 375px).

---

## WHAT TO BUILD (defer exact values to the README; this is the map)

- **Tokens (`globals.css`):** rewrite the CSS variables to the new palette. Mapping (confirm against
  README): `--bg #faf8f4→#f3efe6` · `--surface #ffffff→#fffdf8` · `--fg #1f2733→#2b2820` ·
  `--muted #5d6675→#76705f` · `--accent #2f5d62→#b56548` (darker/hover `#a1583d`) · `--border
  #e7e1d8→#e7e0d1`. Plus specific colors the README lists (body `#3a352c`, faint `#98917f`, placeholder
  `#a9a294`, user-bubble `#ece4d6`, table-header `#efe8da`/`#807058`, new-conv border `#e0d8c7`, tile-hover
  border `#cf9d83`). Keep the existing CSS-variable architecture so it stays themeable.
- **Fonts (`layout.tsx`):** Newsreader + Hanken Grotesk via `next/font/google`; replace the system sans.
- **Logo:** copy `antonio-logo-terracotta.png` into `web/public/`; use in landing identity, chat header,
  assistant avatar.
- **Landing (empty state) restructure** — centered, max-width ~620px, in order: identity (logo +
  "Antonio" wordmark) · subheading **"Disability Benefits for Ontario Families"** · hero **"Let's Find
  Every Benefit Your Family Qualifies For"** · supporting paragraph · input · **"Or start with a common
  question"** label · 8 starter tiles (2-col). This REPLACES the current "Antonio" + single subheading
  (the recent `Find every benefit…` subheading is superseded — it becomes the hero, reworded as above).
- **Active chat** — slim sticky header (see decision 3) · user bubbles · assistant rows with avatar ·
  answer rendering: terracotta `›` bullet markers + styled program tables (apply to the EXISTING
  ReactMarkdown/prose output, not hardcoded) · docked input.
- **Components** — input field, mic, send, new-conversation: restyle per README.
- **Action row** (Copy/PDF/Email): restyle to terracotta (keep the gap-5 spacing + labels).
- **Email modal** + **email cover-note accent** + **PDF colors**: terracotta.

**Tile copy (already live + matches the design — verify, don't change):**
1. We just received a diagnosis. Where do we start?
2. I heard about a benefit. Can we get that too?
3. What should I ask my doctor about the Disability Tax Credit?
4. What can we do safely without affecting ODSP payments?
5. Can you check we're not missing any benefits?
6. My child is turning 18. What should we plan for?
7. Can you help me draft answers for a form about my child?
8. I'm managing Passport funding. What items qualify?

---

## TEST PLAN (verify in preview — exactly this)

Local env: `web/.env.local` has a real `DATABASE_URL` + `RESEND_API_KEY`, but **placeholder
ANTHROPIC/GROQ keys** → the model 401s locally. **Stub `/api/chat`** in `preview_eval` (as prior sessions
did) to drive conversations. Passphrase: `smoke-test-pass`. (Note: Next dev Fast Refresh resets React state
on edits — re-drive the conversation when that happens.)

1. **Landing (empty), desktop 1440 + mobile 375:** identity block, subheading, hero, paragraph, input,
   "Or start with a common question" label, 8 tiles (2-col desktop / 1-col mobile), terracotta palette,
   Newsreader + Hanken loaded. Screenshot both.
2. **Active chat:** send a stubbed message → **slim sticky header appears and STAYS on scroll**; user
   bubble + assistant row + avatar; bullets (terracotta `›`) + table styled; docked input. Screenshot
   desktop + mobile.
3. **Behavior preserved (must all still work):** tile click sends; mic hover + state; send
   enabled/disabled + hover; new-conversation hover; textarea auto-grow; thinking/transcribing/recording
   indicators; centered→docked transition on first send.
4. **Action row:** Copy/PDF/Email restyled + still functional (copy works; PDF downloads; email modal
   opens).
5. **Email modal:** restyled; real send still works — test vs Resend `delivered@resend.dev`
   (returns `{sent:1}`).
6. **PDF:** generate, render the pages (pymupdf is available: `python3 -c "import fitz"`), confirm
   terracotta branding renders.

## DEFINITION OF DONE

- Landing + active chat match the README at **high fidelity** (colors, type, spacing, radii, shadows).
- Slim **sticky** header on active chat; landing keeps the centered identity block.
- **Every** behavior in the "non-negotiable" list verified working **unchanged**.
- Action row, email modal, email cover-note, and PDF all rebranded to terracotta.
- Fonts (Newsreader + Hanken) + logo asset added.
- `npx tsc --noEmit` clean **and** `npm run build` clean.
- Verified in preview at desktop **and** mobile, with screenshots as proof.
- Committed in meaningful chunks. **Pause before pushing — owner approves each push.**

## GUARDRAILS
- Pure appearance change → **NOT golden-gated** (no served-prompt/Layer-1 edit). No paid golden run.
- Commit by default on meaningful chunks; pause before push; stage only what you touch; revert any
  `web/next-env.d.ts` drift before committing.
- Memory work from the main checkout; `git add notes/memory/` in the same commit.
- The design files are reference only — **do not commit** `/tmp/ontario-design` or the zip into the repo
  (only the logo PNG goes into `web/public/`).
