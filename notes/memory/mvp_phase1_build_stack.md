---
name: mvp-phase1-build-stack
description: "Settled stack + dev-process decisions for the Phase-1 chat shell (the hosted, voice-input, shareable MVP). Decided 2026-06-03/04 before any hosted code was written."
metadata: 
  node_type: memory
  type: project
  originSessionId: 34f161e1-edd6-4ad4-9983-0f774caedb38
---

The Phase-1 surface is a thin **hosted, passphrase-gated, shareable** chat shell with **voice-to-text input** (see [[shareability-as-design-driver]], [[voice-input-mvp-priority]]). All-in-context to start; retrieval + caching are the scaling path ([[mvp-build-plan]]). These decisions were each confirmed with the owner.

## Stack
- **Monorepo.** Python data tooling stays at repo root; the Next.js app lives in a `/web` subfolder (Vercel "root directory" = `web`). One repo, one history.
- **Host: Vercel**, deploying *from* GitHub. Hobby (free) tier allows 60s function duration (300s with Fluid Compute) — covers our worst-case ~39s opus-4-8 latency; stream the reply anyway for UX.
- **Model call: Anthropic `claude-opus-4-8`** via the Vercel AI SDK, with **`cache_control` on the ~212K system prefix** (caching decided IN — see [[golden-run-cost-forecasting]]; cold ~$1.33/turn, cached ~$0.11/turn, shared prefix across all users).
- **STT: Groq Whisper (whisper-large-v3)** via the same AI SDK (`experimental_transcribe`). Chosen over OpenAI because the owner uses no OpenAI today and Groq has a free tier (2,000 req/day) at comparable quality (it's the same Whisper model). One new vendor; Anthropic CANNOT do audio, so an STT vendor is unavoidable.
- **DB / logging: Neon** (serverless Postgres) — owner has used it; native Vercel integration; free tier. Capture every turn (timestamp, session token, user text, assistant text, tokens, prompt version) for training/improvement.
- **No Stripe / payments** in the alpha.
- **Gating:** single shared passphrase (env var). Per-user tokens were considered (would capture forwarding attribution) but owner chose single-shared for simplicity.

## STT behavior (important)
Faithful transcription only — **no cleanup/restructuring/filler-removal.** The rambly, emotional, unstructured spoken version IS the signal (the whole reason voice is prioritized); opus-4-8 handles it well. Flow: speak → faithful transcript drops into the text box → user can eyeball/edit → send as-is. A "tidy-up" LLM pass was explicitly rejected (it would strip the emotional detail voice exists to capture).

## Dev process
- **Private GitHub repo = source of truth** (the Layer 1 data + voice prompt are the IP → private, non-negotiable). Currently the repo is git-local only, no remote.
- **Vercel auto-deploys:** push to `main` → production; branch/PR → preview URL.
- **Branch + preview + fast-merge** flow (solo dev): work on a branch, eyeball the Vercel preview, merge fast — no required reviewers, no heavy CI. Don't commit app code straight to main once main = the live site.
- **Secrets never in the repo:** `.env.local` (gitignored) for local dev; Vercel env vars for prod (`ANTHROPIC_API_KEY`, `GROQ_API_KEY`, passphrase, Neon URL). Current repo is clean — `.env` is gitignored + untracked (verify history is clean before first push).

## Environment move (gated on owner's go; NOT done yet)
The project lives in iCloud Drive (`~/Library/Mobile Documents/com~apple~CloudDocs/…`). **Must move out before running a Node dev process** — iCloud syncing `node_modules` / `.git` / `.next` causes churn, file eviction, and git corruption. Target: a non-synced dev folder (e.g. `~/Developer/Antonio`). GitHub becomes the backup, so iCloud is no longer needed for safety.
- **Consequence to handle:** the auto-memory dir is path-keyed at `~/.claude/projects/-Users-…-CloudDocs-Projects-Antonio/memory/`. Moving the repo changes the path-hash → memory would be orphaned. **Must migrate the memory dir** to the new path's hash location (verify the exact folder name empirically at execution). The repo's own in-repo `.claude/` moves with the repo.
- Owner wants **explicit step-by-step instructions and confirmation at most steps** for the move.

## Architecture invariant (preserved)
`build_alpha_context.py` (Python) stays the single source of truth + renderer → `alpha_context_compact.txt` + `alpha_system_prompt.md`. The `/web` app **consumes a committed copy** of those rendered artifacts as the system prompt; no data logic moves into the app.

## Scope discipline
"One page, one model call, log, deploy." IN: single chat screen (thread + text box + send + mic), one cached opus call/turn, Neon logging, deployed passphrase-gated URL. OUT until a caregiver actually uses it: accounts/login, saved-history sidebar, settings/admin/analytics pages, retrieval, fine-tuning. ([[reliability-over-polish]])

## Environment setup — DONE (2026-06-04, Phase 1a per `notes/phase1_setup_runbook.md`)
The migration is complete and verified:
- **Project now lives at `/Users/michaelkovacs/Developer/Antonio`** (moved OUT of iCloud). The old iCloud copy is being archived as `…/Projects/Antonio_ARCHIVED_DO_NOT_USE` (Part 6) — do NOT use it; delete it later once confident.
- **Canonical memory migrated** to `~/.claude/projects/-Users-michaelkovacs-Developer-Antonio/memory/` (verified: a new-location session loads the full index). The memory-sync **Stop hook** in `.claude/settings.local.json` was repointed to the new source-hash + new dest (`$HOME/Developer/Antonio/notes/memory/`).
- **Private GitHub repo: `github.com/mikejkovacs/antonio`** (origin, `main` pushed, `.env` confirmed NOT on GitHub). `gh` CLI installed + authed as `mikejkovacs`; git credential helper wired to gh.
- **Neon** project `antonio` created (US-East, to match Vercel's `iad1`); pooled connection string saved by owner in their password manager — NOT yet placed anywhere.
- **Vercel** CLI installed + logged in as `mikejkovacs-4102`, team `mikejkovacs-gmailcoms-projects`. (Vercel Claude-Code plugin install failed — harmless, not needed; the CLI covers everything.) Project import deferred to 1b.
- `.gitignore` now includes Node/Next/Vercel entries (`node_modules/`, `.next/`, `.vercel/`, `.env*.local`, `*.tsbuildinfo`).

## Status / next — START PHASE 1b (the build)
Environment is ready; no hosted code written yet. Next: scaffold the Next.js app in `/web`, then build **Layer A** (the service core: cached opus-4-8 `/chat` + thread history + Neon turn-logging) → `/transcribe` (Groq Whisper) → minimal caregiver-warm UI (text + mic) + passphrase gate → import to Vercel (Root Directory = `web`) + set env vars (`ANTHROPIC_API_KEY`, `GROQ_API_KEY`, `APP_PASSPHRASE`, `DATABASE_URL`=Neon pooled) → deploy. Owner + agent pair on the Vercel import/secrets step.
