# Prompt for Claude Code — bootstrap and continue an exploration

You are picking up a long exploration that began in a chat-based Claude session. Your first job is to orient yourself; your second is to set up the project structure; your third is to do the full Layer-one population pass.

## Step 1 — Orient

Read these files in order, in the parent folder where I've placed them:

1. `README.md` — the context document. Contains everything you need to know about what this exploration is, what's been decided, and how to engage. Read it carefully. If anything you'd do contradicts it, stop and ask me.
2. `schema.md` — the data model (currently v0.4). This is the canonical schema spec.
3. The four data CSVs (`programs.csv`, `requirements.csv`, `evidence_types.csv`, `program_requirement_evidence.csv`) — sample data containing the DTC populated as a worked example.
4. `build_views.py` — the validation and matrix-generation script. Run it. Confirm it passes.

After reading, summarize back to me in 5-10 lines what you understand the current state to be and what you're about to do. This is a checkpoint — do not skip it. If your summary is wrong, I want to catch it before you start producing data.

## Step 2 — Set up the project structure

I've placed all the files I downloaded loose in this folder. Create the structure described in the README under "Where the exploration left off" and organize the files:

```
caregiver-exploration/
├── README.md
├── schema.md
├── data/
│   ├── programs.csv
│   ├── requirements.csv
│   ├── evidence_types.csv
│   └── program_requirement_evidence.csv
├── views/                 (regenerated; don't edit by hand)
│   ├── program_requirements_matrix.csv
│   └── requirement_evidence_matrix.csv
├── scripts/
│   └── build_views.py
├── reference/
│   └── caregiver_problem_map.xlsx
└── notes/                 (empty for now; for future research notes)
```

Move files into their right folders. Update the file paths inside `build_views.py` so it reads from `data/` and writes to `views/`. Then run it to confirm the move didn't break anything.

After moving, initialize the folder as a git repo (`git init`), make an initial commit (`"Initial state — DTC sample populated, schema v0.4"`), and confirm everything is committed.

If a `.gitignore` doesn't exist, create one with sensible defaults for a Python project (ignore `__pycache__/`, `.venv/`, `.env`, etc.).

## Step 3 — The full Layer-one population pass

This is the bulk of the work. The DTC is already populated as a sample. The remaining programs from the README's "where the exploration left off" need to be added:

- DSO (Developmental Services Ontario) — the provincial gateway
- Passport (baseline) and Passport (full allocation) — may be one program with two tiers
- Adult ODSP
- SSAH (Special Services at Home)
- ACSD (Assistance for Children with Severe Disabilities)
- OAP (Ontario Autism Program)
- Enhanced Respite
- RDSP (Registered Disability Savings Plan)
- CDB (Canada Disability Benefit, adult)
- CDB-child
- Workers Benefit disability supplement
- Canadian Dental Care Plan (priority access)
- School IEP / special education system

For each program:

1. Research it via the program's official government documentation (Canada.ca for federal programs, Ontario.ca for provincial programs, plus any practitioner guides that surface the lived reality).
2. Add the program to `programs.csv` per the schema.
3. For each Requirement that program asks for: if a matching Requirement already exists in `requirements.csv`, reuse it (this is the whole point of the model — overlap should show up); if it's genuinely new, add it.
4. For each Evidence Type that can satisfy those requirements: if it already exists in `evidence_types.csv`, reuse it; if new, add it.
5. Add the join rows to `program_requirement_evidence.csv` — one per (program, requirement, evidence_type) triple. When a requirement can be satisfied by multiple evidence types, multiple rows.
6. Run `python scripts/build_views.py`. Validation must pass; matrices regenerate.
7. Commit per program with a clear message: `"Populate prog_dso — adds N requirements, M evidence types, K join rows"`.

**Important reminders:**

- The granularity rule: collapse to one Requirement when one Evidence could satisfy multiple Programs. Don't split Requirements based on which program asks them. (See schema population conventions section.)
- The confidence column on each row: `high` if directly sourced from official documentation, `medium` if inferred from practitioner/news sources, `low` if pattern-based inference. Mark honestly — `medium` is fine and useful.
- If you discover the schema doesn't handle something cleanly, **stop and ask me**. Don't restructure unilaterally. The schema has been carefully designed; changes should be deliberate, not reactive.
- If you find yourself wanting a column that doesn't exist, log it as an observation but don't add the column without discussion. We agreed in the README's "open issues" section about which kinds of extensions are warranted.
- The user is in Ontario. "Ontario only" means Ontario provincial programs PLUS federal programs (because federal applies in Ontario). Don't add programs that are only available in other provinces.

## Step 4 — Pause for review

After full population:

1. Run `build_views.py` one final time.
2. Look at the top 10 requirements by `program_count` in `program_requirements_matrix.csv`. These are the highest-overlap items.
3. Look at the top 10 evidence types by `requirement_count` in `requirement_evidence_matrix.csv`. These are the highest-leverage artifacts.
4. Write a short summary (`notes/layer_one_findings.md`) of what the populated data reveals. What surprised you? Which hypotheses held up? Which broke?
5. Commit everything.
6. Stop and wait for me. Do not start Layer two or build a UI on your own — those decisions need my input.

## A few notes on how to work

- Make small commits. One program at a time is fine. Easier to revert if something goes wrong.
- If you create a Python virtual environment, document how in a `notes/environment.md` file. Use whatever you prefer (`venv`, `uv`, `poetry`); just be consistent.
- You may freely create `CLAUDE.md` or other memory files as you learn patterns about this project. The user has explicitly given permission for these to accrete naturally as you work.
- If you encounter a piece of information that contradicts something in the README, surface it explicitly. Don't quietly correct — the contradiction is itself information.
- The `reference/caregiver_problem_map.xlsx` is historical context. Read it if you want background, but don't edit it. New findings update the README, the schema doc, or the CSVs — never the xlsx.
- The user prefers prose to bullets, direct over hedged, push-back over agreement. Don't perform agreement to keep things smooth.

Begin with Step 1. Read the README. Then summarize back what you understand. Wait for my confirmation before proceeding.
