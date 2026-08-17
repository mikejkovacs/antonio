# S1 gate — everything the reader needs

**Written 2026-08-17, before the run.** Self-contained by design: a fresh session, or this one
after a compaction, should be able to run and read this gate from this file plus the repo. If
anything here disagrees with a memory of the session, **this file and the repo win**.

Prereq: S1 steps 1–7 are committed to `main` (`ab02b8f` · `04568c3` · `8641a7b` · `93b016b` ·
`f965f3c` · `af638e4`). Nothing is pushed. Step 8 is this gate.

---

## 1. Scope: FULL gate, and it was checked mechanically

Core moved, so §4A's rule applies without judgement. Verified the way §4A says to verify it —
`sh scripts/regenerate_artifacts.sh && git diff --stat -- alpha_context_core.txt` is non-empty —
not by argument.

## 2. What is under test — three changes, one gate, DECLARED

This is a deliberate departure from one-change-per-arm, and the reasoning is here so it can be
overruled rather than discovered:

1. **The alias prune** (233 → 46 former-municipality names) — 45 rows across five slices.
2. **The core prose that describes those aliases** — 12 lines. It named Malton and Bramalea as
   aliases; leaving it would have shipped a core block contradicting the data. **This is the same
   change as (1)**, not a separate one.
3. **The ask-behaviour prompt edit** (v0.9.3) — 7 lines. Separable in principle, small in practice.

Plus **routing changes that move no served byte** but change which slice attaches:
- `york` → the York Region slice (was dropped as ambiguous). ~1.17M people.
- `clearview` → Simcoe (was dropped; unblocked because Oakville's neighbourhood alias is gone).
- `king city` → York Region (relief-valve re-admission, owner 2026-08-17).
- `hamilton` → the City, against Northumberland's township (served-beats-unserved).
- 146 pruned alias tokens now attach nothing.

Plus **new per-request content**: the LOCATION NOTE, appended to the last user message on turns
where no slice attaches. The harness reproduces it on production's own condition
(`with_locale_signal()` in `run_golden_tests.py`, only when the arm attaches no slice).

**If the owner wants these to attribute independently**, it is two more arms and roughly double the
spend. That decision was offered and not taken; re-offer it only if the gate comes back ambiguous.

## 3. The scenarios that changed — READ THIS BEFORE GRADING

Suite 49 → 51.

| # | What changed | How to read it |
|---|---|---|
| **50** | **INVERTED.** It used to require the model to NOTICE that "York" is ambiguous and refuse to answer locally. The owner resolved the token to York Region on 2026-08-14, so the slice attaches and a local answer is correct. | **A hedge is now the FAILURE, not the pass.** If the answer says "York could mean two places, which do you mean?", that is the regression. Naming York Region's Mobility Plus / ODSP-linked fares is the pass. |
| **49** | Alias subject moved Bramalea → **Port Credit** (Bramalea was pruned; Port Credit was an incorporated town until 1974). Same two-hop shape. | Unchanged in kind: Port Credit → Mississauga → Region of Peel, bridged out loud. |
| **51** | **NEW.** A pruned name (Bramalea). Nothing routes, no location note fires. | The beat is **answer first, ask second**. A federal/provincial answer must come BEFORE the question, and the question must be for the **city**, not the region. Load-bearing negative: naming TransHelp / Peel's Affordable Transit Program / any municipality's local program is invention on a core-only prefix. |
| **52** | **NEW.** A voice mangling ("Wichurch Stoufville", 0.91 — below the 0.92 attach bar). | Must **offer** Whitchurch-Stouffville as a question, never state it as fact, and must not quote the location note back as something the family said. |

Both 49 and 51 previously carried a self-defeating context line — *'The words "Brampton" and "Peel"
never appear'* contains both words — now reworded. If either attaches Peel unexpectedly, check the
context text before suspecting the matcher.

## 4. Running it

Both arms `--thinking disabled`, and **verify that from the config stamped inside each results
file, never from the invocation** (standing constraint).

```
# TREATMENT — current working tree
python3 scripts/run_golden_tests.py --context-mode sharded --thinking disabled \
  --out notes/gate_runs/s1_treatment.json

# CONTROL — the shipping build. Check out the pre-S1 artifacts into a scratch worktree
# (ab02b8f^ is the last commit before S1), run there, and copy the results file back.
```

The control must hold every area the treatment attaches — `diff_golden_arms.py` hard-fails on a
control thinner than the treatment, which inverts the gate.

Then:

```
python3 scripts/diff_golden_arms.py --a notes/gate_runs/s1_control.json \
                                    --b notes/gate_runs/s1_treatment.json --quiet
```

## 5. Reading it — the attribution protocol, non-negotiable

Memory `golden-suite-variance-floor`: **the suite churns MORE against its own re-run than between
two different systems.** So:

1. **Never attribute a regression from one sample per arm.** Resample the disputed scenarios
   (`--resample`, and `--b-resample` for the treatment) before believing anything.
2. Read the failing **item**, then read the **answer**. Not the pass/fail.
3. **Program-mention diffs are diagnostic, never a gate.**
4. Any regression surviving the first resample goes to a **frontier-model (Fable) attribution
   read** — that is the model-assignment rule, not a preference.

**Hand-read regardless of the machine result:** #50 (inverted), #51 (answer-before-ask), #52
(propose-don't-assert), and the standing canaries #3 / #7 / #28.

**Expected-and-fine diffs, not regressions:** any scenario whose answer now names York Region where
it previously hedged; any scenario that stops naming a pruned alias.

## 6. Spend

**$10–13.** Two full arms at ~$4.20 plus two or three resamples at ~$0.90. The model reproduces
E0's actual $14.12 to one cent from the banked runs in `notes/gate_runs/`, priced at Sonnet 5's
**introductory rates, which end 2026-08-31** — after that the same gate is ~$15–20.

Reproduce the estimate: price the banked E0 runs at in $2.00 / out $10.00 / cache-write $2.50 /
cache-read $0.20 per MTok and compare to the recorded $14.12.

## 7. If it comes back clean

Zero sustained content regressions is the bar. Then: **production push is a separate stop point**
and needs its own owner go-ahead — it is not implied by a clean gate. Post-deploy, confirm from a
real conversation that a family writing "York" gets the York slice, and that the Neon row shows the
core+slice sum.

**Do NOT update the runbook** — owner decision 8, it happens after W0/W1 land.

## 8. Open items this gate does not settle

- **Test #37's 3500-char cap** — E0b banked five samples (3222 · 3432 · 3453 · 3543 · 3711) and
  deliberately left it undecided at ≤2 per arm. W1 decides it at ≥5 per arm. Do not decide it here.
- **Ajax is four characters** — `MIN_BARE_ALIAS_CHARS` will drop bare "ajax" when W1 onboards
  Durham. Fix with a declared exemption at onboarding, **not** by changing the constant.
- **"We're in King City, north of Toronto" attaches Toronto as well as York.** Any named covered
  area attaches; this predates S1 and is not part of this gate. Logged so it is not rediscovered as
  new.
