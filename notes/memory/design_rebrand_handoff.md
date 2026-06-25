---
name: design-rebrand-handoff
description: "Full visual rebrand (Claude Design 'Ontario Caregiver Benefits Chat' → terracotta) is IMPLEMENTED + preview-verified (2026-06-25), committed in 3 chunks on main, awaiting owner push. Design-only: appearance restyled, zero behavior change."
metadata:
  node_type: memory
  type: project
---

A full **visual rebrand** of the Antonio web app was speced + decided with the owner on 2026-06-25, and
**IMPLEMENTED the same day** — a **design-ONLY** pass (appearance restyled to the handoff at high fidelity;
zero behavior/logic/state/data/API/event change; restyled elements wired to the existing handlers).

**STATUS — done, awaiting push.** Committed in 3 chunks on `main` (4f17bde foundation: tokens/fonts/logo ·
65e794a Chat.tsx landing+active · 5be1022 adjacent surfaces). `npx tsc --noEmit` + `npm run build` clean.
Preview-verified desktop 1440 + mobile 375: landing (identity/hero/tiles), active chat (slim sticky header,
user bubbles, logo avatar, terracotta `›` bullets + branded table, docked input). Behaviors confirmed
intact: tile-click sends, New-conversation returns to landing, send enabled/disabled, docked placeholder.
Email send verified end-to-end vs `delivered@resend.dev` ({sent:1}); PDF terracotta branding confirmed by
extracting text colors (`#b56548` answer label, `#98917f` corners, `#2b2820` body) with pymupdf. **Remaining:
owner `git push` approval** (3 commits unpushed). One narrow follow-up if owner wants it: the landing
placeholder "Type, or tap the mic to talk…" clips slightly on the single-line textarea at 375px (cosmetic;
resolves on focus/typing).

**The directive runbook is `notes/next_session_design_rebrand.md`** — read it first; it has the full scope,
locked decisions, file map, test plan, and definition of done. Don't re-decide what's already locked there.

**Source design:** `~/Downloads/Ontario Caregiver Benefits Chat.zip` (persistent). Re-unzip to /tmp and read
its `README.md` — that's the **self-sufficient, high-fidelity spec** (all hex/px/font/radius/shadow values).
Logo: `assets/antonio-logo-terracotta.png`.

**What changes (full rebrand):** palette teal→**terracotta** (`--accent #2f5d62→#b56548`, hover `#a1583d`;
bg `#faf8f4→#f3efe6`; surface `#fffdf8`; fg `#2b2820`; border `#e7e0d1`); typography system-sans→**Newsreader
+ Hanken Grotesk** (next/font); new **logo + wordmark identity**; landing restructure (identity · subheading
"Disability Benefits for Ontario Families" · hero "Let's Find Every Benefit Your Family Qualifies For" ·
paragraph · input · "Or start with a common question" label · 8 tiles); restyle tiles/input/mic/send/
new-conversation/bubbles/avatar/answer-rendering (terracotta `›` bullets + styled tables).

**Owner-locked decisions:** (1) full rebrand; (2) behavior intact / appearance restyled (hover *colors*
change, behavior doesn't); (3) **STICKY HEADER = deliberate override** of the handoff's non-sticky note —
slim header (logo + Antonio + New conversation, ~60px) sticky on **active chat only**, landing keeps the
centered identity block (the one intentional behavior change); (4) **keep** the Copy/PDF/Email action row
(postdates the mock), restyle to terracotta; (5) also rebrand the **PDF** (`web/lib/pdf.ts`), **email
cover-note accent** (`api/email/route.ts`), and **email modal** (`EmailModal.tsx`) to terracotta.

**Tile copy already live + matches the design** — verify, don't change. The recent `Find every benefit…`
subheading is **superseded** (it becomes the hero headline).

**Done bar:** high-fidelity match on landing + active chat; sticky slim header on chat; all listed
behaviors verified unchanged; action row/modal/PDF/email rebranded; tsc + `next build` clean; preview-
verified desktop + mobile with screenshots; commit in chunks, **pause before push** (owner approves each).
Pure appearance → **not golden-gated**. See [[f18-jtbd-affordances]] for the surfaces being restyled.
