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

## Status / next — PHASE 1b LIVE + VERIFIED IN PRODUCTION (2026-06-04)
The shell is **deployed and working end-to-end.** Live URL: **https://antonio-three.vercel.app** (Vercel project `antonio` under team `mikejkovacs-gmailcoms-projects`, Root Directory=`web`, GitHub-connected → push to `main` = prod, branch = preview). The 4 env vars (`ANTHROPIC_API_KEY`, `GROQ_API_KEY`, `APP_PASSPHRASE`, `DATABASE_URL`) are set in Vercel by the owner; the Neon `turns` table was created via the Neon SQL editor. Scaffold pushed to GitHub (commit `6767a48`).

**Live smoke test passed (2 turns, owner):** passphrase gate ✅, streaming opus reply ✅, **voice input ✅** (turn 0 `stt_used=t` — owner spoke it, Groq transcribed), **Neon logging ✅** (both rows, all token fields), **prompt caching ✅** (turn 0 wrote 212,279 to cache; turn 1 read 212,279 back → ~$1.37 cold vs ~$0.13 cached, the ~90% lever confirmed live), thread history/multi-hop ✅ (T2201 follow-up tracked DTC raised in turn 0), and **no Vercel SSO wall** — anonymous visitors hit our `/login` directly, so the forwardable-link goal ([[shareability-as-design-driver]]) is intact. Known: cache is 5-min ephemeral TTL → sparse traffic pays cold often; retrieval (seam already in `lib/context.ts`) is the lever to shrink the cold prefix later.

**Readability iteration shipped (2026-06-04, commit `c029700`, merged to main + live):** first real branch→preview→merge cycle. Changes (all presentation, voice/prompt/data untouched): render assistant replies as Markdown (`react-markdown` + `remark-gfm` + Tailwind `@tailwindcss/typography`; was showing raw `**`/`-`/`[ ]`); answers now full-width prose, container `max-w-3xl`; auto-grow composer (≤6 lines then scrolls); flat SVG mic + stop icons; header copy reworked ("Helping you find and claim the support your family is entitled to in Ontario." + a distinct muted intro line), title `text-xl`, removed empty-state line, soft `border-b` divider under header. Owner reviewed on the preview URL (one paid turn — Markdown + width confirmed, voice landed) and approved. **Verified the no-call UI bits at $0 via the Claude Preview MCP** (local `npm run dev` driven by `.claude/launch.json`, log in with the placeholder `.env.local` passphrase, screenshot) — this is the cheap UI-iteration loop; the only thing still needing a paid turn is judging the model's actual output (mock-mode would close that gap, discussed, deferred).

**Deploy ops — git auto-deploy is the process, unchanged:** push to `main` → prod, push a branch → preview. This WORKS reliably (it fired for both the scaffold and the readability merge). One false alarm this session: after the merge push I saw "no brand-new deploy in the last 2 min" and wrongly assumed auto-deploy failed — actually the owner had stepped away ~48 min and the auto-deploy had already built fine during that gap (the `qil6wyrgp` prod build = the merge). My manual `vercel deploy --prod` was therefore REDUNDANT, not a needed fix. No project settings were changed. The repo is now `vercel link`ed (local `.vercel/`, gitignored) purely as an optional manual fallback (`vercel --prod` from repo root) — it does not alter the git flow. Lesson: don't mistake a quiet 2-minute window for an auto-deploy failure; give it time / account for inter-turn gaps before intervening.

**Cost + transcript tooling shipped (2026-06-04, commit `c88c993`, live):** (1) `/api/chat` cache TTL bumped 5m→**1h** (`cacheControl.ttl='1h'`, GA, no beta header) — the shared 212K prefix stays warm an hour, so intermittent testers hit cache (~$0.13) not cold (~$1.37); the dominant lever for sparse feedback traffic (1h TTL ≈ ~80% bill cut for "few people, handful of Qs, come back after 5 min" — beats scoped assembly for that pattern, and is one line/zero-risk). (2) `web/scripts/conversations.mjs` + `convos:list/show/export` npm scripts to pull logged conversations from Neon. (3) `conversation_learning_runbook.md` (repo ROOT, alongside the landscape runbook — NOT in notes/, it's a defined process) — the Pull→Catalogue→Score→Sort working process. NB "conversations" here = the logged Q&A history pulled back OUT of Neon for review/learning (NOT audio transcription — that naming confused the owner). Claude can run the pull/catalogue/export end-to-end on command IF the real Neon `DATABASE_URL` is in `web/.env.local` (placeholder now). Good answers → training refs (Phase 2, deferred); bad answers → diagnostic to fix the prompt/Layer-1-data (the cached prefix source) now or the tuned model later.

**Milestone-A correction (verified this session):** the full 26-test golden suite ALREADY ran on opus-4-8 (2026-06-03, 26/26, 0 fabrications) and covers decline paths, non-Ontario, uncovered-locale (London T23) vs covered mirror (T26), all 4 units, multi-hop. So validation is ~90% done; only genuine gaps = truly unscripted live input (real testers provide this) + an explicit 65+/age-out decline scenario. "Vitest" clarified = just a JS test-runner (not the eval content); golden tests already cover the qualitative checks; deterministic guardrails over captured transcripts are an optional $0 regression net, not a decision.

**Decisions this session:** recording disclosure + shared-link disclaimer DROPPED (owner: we store text not audio, "recorded" is inaccurate/intimidating; no forwarded-link mode yet). Mock-mode + scoped assembly + share affordance + rate-limiting all DEFERRED (not now). Owner will send the live link to a few **non-caregiver** feedback-givers (UX/feel) — the 1h TTL is what makes that affordable. Milestone C (real-caregiver demos) is being handled by the owner on a SEPARATE thread — excluded from our planning here.

Branch-flow applies (main = live site): branch → preview → fast-merge; don't commit app code straight to main. Repo is `vercel link`ed (`.vercel/` gitignored) for the optional `vercel --prod` manual fallback.

---
### (superseded) PHASE 1b IN PROGRESS — code written, building, gate-tested
The `/web` app is scaffolded and Layer A is built (commit `6767a48`, local only — NOT pushed). Stack as installed: **Next.js 16** (Turbopack), React 19, AI SDK **v6** (`ai@6`, `@ai-sdk/anthropic@3`, `@ai-sdk/groq@3`), `@neondatabase/serverless@1`, Tailwind v4 — all newer than the Jan-2026 cutoff, so APIs were verified against installed type defs, not memory. Two v6/Next16 gotchas hit + fixed: `transcribe` is exported as `experimental_transcribe`; the `middleware` file convention is renamed to **`proxy.ts`** (export a `proxy` function).

Built + verified:
- **Layer A** — `web/app/api/chat/route.ts`: cached `claude-opus-4-8` via `streamText`, the ~212K Layer-1 prefix passed as a `system` `SystemModelMessage` with `providerOptions.anthropic.cacheControl={type:'ephemeral'}`; streamed via `toTextStreamResponse()`; `onFinish` → `logTurn` (input/output/`cachedInputTokens`/`cacheCreationInputTokens`). Node runtime, `maxDuration=60`.
- **Retrieval seam** — `web/lib/context.ts` `assembleSystemPrompt()` returns the full artifact today; retrieval slots in behind this one function with no caller change. `getPromptVersion()` parses voice+Layer1 version from the artifact header (no drift).
- **Neon logging** — `web/lib/db.ts` `turns` table; writes wrapped so a DB failure never breaks the reply. `web/scripts/db-init.mjs` (run `npm run db-init`, loads `.env.local` via `--env-file`).
- **/transcribe** — Groq `whisper-large-v3`, faithful (no cleanup/prompt).
- **UI + gate** — `web/components/Chat.tsx` (thread + textarea + mic via MediaRecorder→/transcribe), `web/app/login`, `web/proxy.ts` passphrase gate (sha256 httpOnly cookie, Web Crypto so it runs in Node+Edge). `next build` green; auth gate + routing smoke-tested with curl (307→/login, 401s, cookie set, authed 200) — **no paid model calls made yet.**
- **Prompt artifact** — `web/prompt/alpha_context_compact.txt` is a committed copy synced from the repo-root canonical via `npm run sync-prompt` (generated, never hand-edited). `next.config.ts` has `outputFileTracingIncludes` so it ships in the `/api/chat` lambda on Vercel.

**Next (gated on owner):** (1) local LIVE smoke test of /chat + /transcribe — needs real `ANTHROPIC_API_KEY` + Neon pooled `DATABASE_URL` + `GROQ_API_KEY` in `web/.env.local` (placeholder `.env.local` currently in place, gitignored); this fires the first paid opus call (~$1.33 cold / verify `cachedInputTokens` on turn 2). (2) Vercel import (Root Directory=`web`) + the four env vars + deploy — **pair with owner.** Owner is creating the Groq key (console.groq.com → API Keys). Hold off pushing to GitHub until owner says go.
