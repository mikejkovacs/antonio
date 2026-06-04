# Phase 1a — Environment & Process Setup Runbook

**Purpose:** Move the project out of iCloud, preserve the Claude memory, put it on a private
GitHub repo, and provision Neon + Vercel — so we can safely build the hosted chat shell (Phase 1b).

**Read this first — how to use it:**
- It is **non-destructive**. We **copy** the project to a new location and verify everything works
  **before** the iCloud original is touched. The original is your rollback until the final step.
- Every step has an exact command (or exact UI action), what it does, and **✅ Verify** = the exact
  result to expect.
- **⛔ CHECKPOINT** = stop and confirm with me before continuing.
- Tags (who runs each step):
  - **[Claude]** = I run it for you via the Bash tool.
  - **[Claude · needs your GO]** = I run it, but only after you explicitly say go (it's outward or
    irreversible — creating/pushing the repo, renaming the iCloud original).
  - **[You]** = only you can do it (a web browser, an interactive login, or opening a new Claude Code
    session). I'll tell you exactly what to do and wait.
- Fixed paths used throughout (copy exactly, including quotes around the iCloud path because it has
  spaces):
  - OLD repo: `/Users/michaelkovacs/Library/Mobile Documents/com~apple~CloudDocs/Projects/Antonio`
  - NEW repo: `/Users/michaelkovacs/Developer/Antonio`
  - OLD memory: `/Users/michaelkovacs/.claude/projects/-Users-michaelkovacs-Library-Mobile-Documents-com-apple-CloudDocs-Projects-Antonio`
  - NEW memory: `/Users/michaelkovacs/.claude/projects/-Users-michaelkovacs-Developer-Antonio`

---

## Pre-flight — record the baseline (read-only, changes nothing) [Claude]

Run these against the OLD repo and save the output. We compare against the copy in Part 1.

```bash
cd "/Users/michaelkovacs/Library/Mobile Documents/com~apple~CloudDocs/Projects/Antonio"
git rev-parse HEAD                 # current commit
git status --porcelain             # working-tree state
git ls-files | wc -l               # count of tracked files
git fsck --full                    # repo integrity
ls -la .env                        # confirm the secret file exists locally
```

**✅ Verify / record:**
- `git rev-parse HEAD` → note the commit hash (e.g. `0d7c7d4…`).
- `git status --porcelain` → note any uncommitted/untracked files (expect: maybe a couple of stray
  `.log` files; the important untracked file is `.env`).
- `git ls-files | wc -l` → note the number (call it **N**).
- `git fsck --full` → no `error`/`fatal` lines.
- `.env` exists.

⛔ **CHECKPOINT 0** — confirm the recorded baseline with me before we copy anything.

---

## Part 0 — Clean the working tree before copying

The Pre-flight found uncommitted memory-mirror changes (this session's memory updates, synced into
`notes/memory/` by the Stop hook) and two disposable stray logs. We commit the memory so the move
copies a clean, current state (and GitHub later carries it), and drop the logs.

### 0.1 Remove the two stray logs [Claude]
```bash
rm -f baseline_run.log build_stderr.log
```

### 0.2 Commit the synced memory mirror [Claude]
```bash
git add notes/memory && git commit -m "Sync project memory mirror before environment move"
```
**✅ Verify:** `git status --porcelain` prints **nothing** (clean tree).

⛔ **CHECKPOINT 0.5** — confirm the tree is clean before we copy.

---

## Part 1 — Copy the repo out of iCloud (non-destructive)

### 1.1 Create the destination parent folder [Claude]
```bash
mkdir -p /Users/michaelkovacs/Developer
```
**✅ Verify:** `ls -ld /Users/michaelkovacs/Developer` shows the folder exists.

### 1.2 Confirm the destination does NOT already exist [Claude]
```bash
ls -ld /Users/michaelkovacs/Developer/Antonio 2>/dev/null && echo "EXISTS — STOP" || echo "clear to copy"
```
**✅ Verify:** prints `clear to copy`. (If it prints `EXISTS — STOP`, stop and tell me.)

### 1.3 Copy the whole project [Claude]
```bash
cp -R "/Users/michaelkovacs/Library/Mobile Documents/com~apple~CloudDocs/Projects/Antonio" "/Users/michaelkovacs/Developer/Antonio"
```
This copies everything — tracked files, the full `.git` history, and untracked files including `.env`.
(There is no `node_modules` yet, so the copy is small and fast.)

### 1.4 Verify the copy is complete and intact [Claude]
```bash
cd /Users/michaelkovacs/Developer/Antonio
git rev-parse HEAD                 # must equal the Pre-flight hash
git status --porcelain             # must match the Pre-flight state (no NEW modifications)
git ls-files | wc -l               # must equal N
git fsck --full                    # no errors
ls -la .env                        # .env came across
```
**✅ Verify:** commit hash matches, tracked count = **N**, `git fsck` clean, `.env` present, and
`git status` shows **no unexpected "modified" files** (if files show as modified, the copy picked up
iCloud-offloaded stubs — stop and tell me; we re-copy after force-downloading).

⛔ **CHECKPOINT 1** — confirm the copy matches the baseline before we proceed. The iCloud original is
still untouched.

---

## Part 2 — Migrate the Claude project memory

Why: the memory folder is named after the project's absolute path. New path → new folder name → the
old memory won't be found unless we copy it across. We **copy** (old memory stays as backup).
Note: if anything new gets written to project memory during this execution (from this current
old-path session), I'll re-run the 2.3 copy just before Step 2.5 so the latest state carries over.

### 2.1 Confirm the OLD memory exists and list it [Claude]
```bash
ls -la "/Users/michaelkovacs/.claude/projects/-Users-michaelkovacs-Library-Mobile-Documents-com-apple-CloudDocs-Projects-Antonio/memory"
```
**✅ Verify:** you see `MEMORY.md` plus the linked `*.md` notes and the `industry_notes/` folder.

### 2.2 Create the NEW memory project folder [Claude]
```bash
mkdir -p "/Users/michaelkovacs/.claude/projects/-Users-michaelkovacs-Developer-Antonio"
```
Note: `-Users-michaelkovacs-Developer-Antonio` is the **predicted** folder name for the new path.
Step 2.5 verifies it empirically; if Claude Code uses a different name we adjust there.

### 2.3 Copy the entire project memory across [Claude]
```bash
cp -R "/Users/michaelkovacs/.claude/projects/-Users-michaelkovacs-Library-Mobile-Documents-com-apple-CloudDocs-Projects-Antonio/." "/Users/michaelkovacs/.claude/projects/-Users-michaelkovacs-Developer-Antonio/"
```
This brings `memory/` (the durable knowledge) and the session transcripts for full continuity.

### 2.4 Verify the copy [Claude]
```bash
diff -rq "/Users/michaelkovacs/.claude/projects/-Users-michaelkovacs-Library-Mobile-Documents-com-apple-CloudDocs-Projects-Antonio/memory" "/Users/michaelkovacs/.claude/projects/-Users-michaelkovacs-Developer-Antonio/memory" && echo "MEMORY IDENTICAL"
```
**✅ Verify:** prints `MEMORY IDENTICAL` (no differing files).

### 2.5 Repoint the memory-sync Stop hook in the MOVED repo [Claude]
The hook in `~/Developer/Antonio/.claude/settings.local.json` still has the OLD paths. Update the
`Stop` hook command's two paths so it syncs the new canonical memory into the new repo's mirror:
- source: `…/projects/-Users-michaelkovacs-Library-Mobile-Documents-com-apple-CloudDocs-Projects-Antonio/memory/` → `…/projects/-Users-michaelkovacs-Developer-Antonio/memory/`
- dest: `$HOME/Library/Mobile Documents/com~apple~CloudDocs/Projects/Antonio/notes/memory/` → `$HOME/Developer/Antonio/notes/memory/`

**✅ Verify:** `grep -n "Developer-Antonio" "/Users/michaelkovacs/Developer/Antonio/.claude/settings.local.json"` shows the new source hash and new dest path; no remaining `CloudDocs-Projects-Antonio` in the hook command.

### 2.6 Empirical confirmation that Claude Code reads it [You]
Open a **new** Claude Code session with `/Users/michaelkovacs/Developer/Antonio` as the working
directory. Ask it: *"What's in your project memory? List the MEMORY.md index."*
**✅ Verify:** it lists the same memory index you have now.
- If yes → memory migration confirmed.
- If it shows **empty** memory → Claude Code used a different folder name. Run
  `ls -dt /Users/michaelkovacs/.claude/projects/*Antonio* | head` to find the folder it just created,
  tell me the name, and I'll copy the memory into that exact folder instead.

⛔ **CHECKPOINT 2** — confirm memory loads from the new location before continuing.

---

## Part 3 — Private GitHub repo

All steps run from the NEW repo: `cd /Users/michaelkovacs/Developer/Antonio`

### 3.0 Install + authenticate the GitHub CLI — ONE-TIME (gh is not currently installed)
- **[Claude]** Install it (Homebrew is present): `brew install gh`
- **[You]** Authenticate (interactive, ~30s): `gh auth login` → choose **GitHub.com** → **HTTPS** →
  authenticate in the browser **as the `mikejkovacs` account** → then run `gh auth setup-git` so git
  pushes use this auth too.
**✅ Verify:** step 3.1 below shows you logged in as `mikejkovacs` with `repo` scope.

### 3.1 Confirm GitHub CLI is authenticated as the right account [Claude]
```bash
gh auth status
```
**✅ Verify:** shows "Logged in to github.com account **<your-username>**". If not, run `gh auth login`
first (Browser/you).

### 3.2 HARD GATE — confirm the API key was never committed to history [Claude]
```bash
git log --all --full-history --oneline -- .env
```
**✅ Verify:** **empty output.** (Empty = `.env` is not in any commit, safe to push.)
- ⛔ If this prints **any commit**, STOP. The key is in history and we must scrub it before any push.
  Do not proceed.

### 3.3 Add Node/Next/Vercel ignores to `.gitignore` [Claude]
Append these lines to `.gitignore` (so future app files never get committed), then commit:
```
# Node / Next.js / Vercel
node_modules/
.next/
.vercel/
.env*.local
*.tsbuildinfo
```
```bash
git add .gitignore && git commit -m "Add Node/Next/Vercel ignores ahead of the web app"
```
**✅ Verify:** `git status` clean.

### 3.4 Remove the stale origin (points at the iCloud path from the copy) [Claude]
```bash
git remote -v                      # likely shows origin -> the OLD iCloud path
git remote remove origin 2>/dev/null; echo done
```
**✅ Verify:** `git remote -v` now prints nothing.

### 3.5 Create the PRIVATE repo and push [Claude · needs your GO]
```bash
gh repo create antonio --private --source=. --remote=origin --push
```
(Repo name `antonio` — tell me if you want a different name.) This creates a **private** GitHub repo,
sets it as `origin`, and pushes `main`.
**✅ Verify:**
```bash
git remote -v                      # origin -> github.com/<you>/antonio
gh repo view --json visibility -q .visibility   # prints: private
```

### 3.6 Confirm the secret did NOT go up [Claude]
```bash
gh api repos/<your-username>/antonio/contents/.env >/dev/null 2>&1 && echo "LEAK — .env is on GitHub" || echo "OK — .env not on GitHub"
```
**✅ Verify:** prints `OK — .env not on GitHub`.

⛔ **CHECKPOINT 3** — confirm the repo is private, pushed, and `.env`-free.

---

## Part 4 — Neon (Postgres for turn-logging)

### 4.1 Create the database [You]
At neon.tech (sign in / sign up): **New Project** → name it `antonio` → region **US East** (data
residency outside Canada already accepted) → create.
**✅ Verify:** the project dashboard loads.

### 4.2 Copy the connection string [You]
From the project's **Connection Details**, copy the **pooled** connection string (looks like
`postgresql://…-pooler.…neon.tech/…?sslmode=require`).
**✅ Verify:** you have the string saved somewhere secure (we'll place it in `web/.env.local` and
Vercel env in Phase 1b — **not** in the repo).

⛔ **CHECKPOINT 4** — confirm the Neon project exists and you have the pooled string.

---

## Part 5 — Vercel (account ready; project import waits for the app)

### 5.1 Confirm Vercel account + CLI [You]
```bash
npm i -g vercel    # if not already installed
vercel login       # follow the browser prompt
vercel whoami      # prints your Vercel username
```
**✅ Verify:** `vercel whoami` prints your username.

### 5.2 NOTE — do NOT import the project yet
The Vercel project import requires the `/web` app to exist, and it needs the **Root Directory** set to
`web` plus the env vars below. That happens as the **first step of Phase 1b**. Env vars we'll add then:
`ANTHROPIC_API_KEY`, `GROQ_API_KEY`, `APP_PASSPHRASE`, `DATABASE_URL` (the Neon pooled string).

⛔ **CHECKPOINT 5** — confirm Vercel account + CLI are ready. **Phase 1a is complete here.**

---

## Part 6 — Retire the iCloud copy (gated, reversible) — do only after Parts 1–3 are confirmed

### 6.1 Rename the iCloud original so it can't be edited by accident [Claude · needs your GO]
```bash
mv "/Users/michaelkovacs/Library/Mobile Documents/com~apple~CloudDocs/Projects/Antonio" "/Users/michaelkovacs/Library/Mobile Documents/com~apple~CloudDocs/Projects/Antonio_ARCHIVED_DO_NOT_USE"
```
**✅ Verify:** the only working copy you open from now on is `/Users/michaelkovacs/Developer/Antonio`.
The archived folder is your safety net; we do **not** delete it yet.

### 6.2 Work exclusively from the new location
All future Claude Code sessions and all dev work: `/Users/michaelkovacs/Developer/Antonio`.

### 6.3 Delete the archive — later, only when you're confident [You]
After a few days of working from the new location with everything on GitHub, delete the
`Antonio_ARCHIVED_DO_NOT_USE` folder to stop iCloud syncing it.

⛔ **CHECKPOINT 6** — confirm before renaming the iCloud original.

---

## Appendix A — Secrets inventory (never committed)
| Secret | Where it lives | Set in Phase |
|---|---|---|
| `ANTHROPIC_API_KEY` | `web/.env.local` (local) + Vercel env (prod) | 1b |
| `GROQ_API_KEY` | `web/.env.local` + Vercel env | 1b |
| `APP_PASSPHRASE` | `web/.env.local` + Vercel env | 1b |
| `DATABASE_URL` (Neon pooled) | `web/.env.local` + Vercel env | 1b |

The existing root `.env` (Anthropic key for the Python golden-test runner) stays as-is; it is
gitignored and used only by `scripts/`.

## Appendix B — Rollback
- Until **Part 6**, the iCloud original is untouched — if anything goes wrong, keep using it and delete
  `/Users/michaelkovacs/Developer/Antonio`.
- After Part 6.1, the original is renamed (recoverable). Only Part 6.3 is irreversible.
- The OLD memory folder is never modified by this runbook; it remains a backup of project memory.
