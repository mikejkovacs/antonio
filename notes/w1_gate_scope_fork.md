# ⚠ W1 — THE GATE CANNOT BE ONE RUN. A scope decision, with the arithmetic.

**Measured 2026-08-21, before any paid run.** This is a judgment fork and it changes the shape
of the gate, so it goes to the owner rather than being decided quietly.

## What the plan anticipated, and what it missed

The W1 block says: *"YOUR GATE CANNOT HAVE A FULL ARM"* — the compact artifact is 737,120
tokens today and lands near 1.06M after five areas, past Sonnet's window. Correct, and the
control is `--context-mode wave` instead.

**What was not anticipated: in wave mode the CONTROL IS ARITHMETICALLY THE SAME OBJECT once the
suite attaches every covered area.** A wave control serves core plus every area it must hold as
one undivided block, and `diff_golden_arms.py` **hard-fails** if the control did not hold every
area the treatment attached.

Derived mechanically (`scripts/w1_derive_wave_areas.py`, no API calls), the standing 70-scenario
suite attaches **six covered areas**: toronto (8 scenarios) · hamilton (9) · halton (5) ·
simcoe (5) · peel (3) · york (2). So a whole-suite control must hold **all eleven areas**.

| scope | control-arm size | |
|---|---:|---|
| **one gate, whole suite — control forced to all 11** | **1,065,260** | **past the 1,000,000 window** |
| split gate **A** — 5 new + hamilton + simcoe | **778,301** | 78% of window |
| split gate **B** — toronto + halton + peel + york | **523,156** | 52% of window |

Exact counts for the covered six (`measure_context_tokens.py`, today). The five new areas are
**PROJECTED at 310,000** from the one completed area ever measured — Halton went 25 rows /
19,127 tokens to 83 rows / 54,216. **That projection is the load-bearing assumption here and it
will be re-measured before the gate runs.** If the five come in fatter (Niagara has twelve
municipalities), gate A tightens.

## Why every covered area's slice changes, so none can simply be dropped

It is not only the core rewrite. **W1 edits rows that render into covered slices:**
- `loc_dsohnr`, `loc_passport_hn`, `loc_oh_athome_hnhb` carry the placeholder token `"Niagara"`
  and must become the twelve real names → **hamilton's slice changes**.
- `loc_oh_athome_york` already gained south Simcoe → **simcoe and york changed**.
- `loc_dso_central_east` must extend to Durham → **simcoe and york change again**.
- `loc_karis` spans **six** covered areas; extending it to Ottawa rewrites its
  `serves_municipalities` field **in all six slices**.
- `loc_cwsds_passport` and `loc_employnext` both omit Waterloo and must be extended → **halton,
  peel** and others.

So "gate only the new areas" is not available. Every covered area has changed bytes.

## The options

**A. Two gates, split by area, full suite coverage.** Every scenario runs in exactly one gate;
each control sits comfortably inside the window. Cost: two control+treatment pairs instead of
one — but each arm is smaller than the impossible single arm, and cost is ~96% input, so the
combined input (2.60M) is only ~22% above the single monster arm (2.13M) that cannot run.
**Nothing is dropped and nothing is asserted without evidence.**

**B. One gate on a declared subset, dropping some covered areas' scenarios.** §4A explicitly
licenses this — *"a representative subset plus the new area's scenarios is defensible as a
JUDGEMENT about risk, never a structural guarantee… get owner sign-off on the scope you pick."*
Cheaper by roughly a third. The residual risk is characterizable rather than unknown:
`check_shard_reconstruction.py` proves an onboarding cannot move another area's rows, so what
goes ungraded is whether a few catchment-field bytes plus the core rewrite degrade an untested
area's answers.

**C. Reduce what changes** — author new area-specific rows instead of extending shared bodies.
**Rejected, and it should stay rejected**: it violates the reuse principle, duplicates providers,
and produces worse data to make a gate cheaper. Recorded so nobody proposes it later as a saving.

## Recommendation: **A, two gates.**

The thing being bought is the ability to say the wave shipped with zero sustained regressions
**measured**, not asserted — which is the claim the whole arc rests on. Option B buys about a
third of a gate's cost and pays for it by making that claim partly an argument. And this is the
last wave that can be gated at all in the current shape: the compact arm is already gone, and
after W2 the same arithmetic tightens again.

**Estimate: ~$20–30 total** for the two gates against the plan's ~$10–15 for one, with a fix
re-gate an expected outcome rather than an overrun (every discovery-bearing gate so far has
found something). Exact numbers come with the go-ahead request once the slices are built and
re-measured.

## What this changes for W2 and E2, either way

The wave-mode control has a ceiling, and W2's Windsor pushes the corpus higher again. **E2's
capacity model needs this**: the gate's scope is now bounded by arithmetic, not by judgement,
and the next architecture question is not "is core too big" but "can any single arm hold enough
of the corpus to be a control at all."
