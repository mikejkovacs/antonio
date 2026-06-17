# Question priority ranking — derived from the Layer 1 join graph

**Status:** v1, 2026-06-17. The **B0 deliverable** of the answer-design FORM+Discovery work
([`next_session_answer_design_form_discovery.md`](next_session_answer_design_form_discovery.md)). Ranks the
*elicitable facts* (the things we could ask a caregiver) by **how much downstream reasoning each unlocks in the
Layer 1 landscape** — so question priority is *derived from the dependency structure*, not hand-guessed. Consumed
by **B1** (check the `question_map.md` P1/P2/P3 against this), **B2** (question-priority order + the income
decision), and the elicitation logic generally.

**This is a committed artifact, not a throwaway**, because the ranking encodes *weighting judgment* (how much to
boost a cascade head; "gates *whether*" vs. "gates *how much*"), and because it should be re-derived when Layer 1
changes. First pass is hand-built from the data below; if the derivation is later scripted from the CSVs it
graduates to a generated artifact.

## Method

For each elicitable fact, score by **(a) gate-count** — how many of the 94 programs' *eligibility or amount* it
affects — and **(b) a cascade/bypass boost** — a fact that gates a `cascade`/`bypass` **source** is worth more
than its direct count, because unlocking it opens a chain. Derived from:
- `programs.csv` (94) — `jurisdiction`, `age_min/max`, `is_means_tested` + `means_tested_on`,
  `eligible_diagnosis_categories`, `gateway_program_id`/`is_gateway`.
- `program_interactions.csv` (74) — `cascade` ×18, `bypass` ×9 give the chain structure.

**The landscape (94 programs):** 49 local_on · 27 provincial_on · 18 federal. 79 age-gated · 48 means-tested ·
15 narrowed by a *specific* diagnosis (79 accept "any" disability).

## The ranking

| Tier | Elicitable fact | Programs it gates | Cascade/bypass role | Why this rank |
|---|---|---|---|---|
| **0 · pre-gate** | **Province = Ontario** | **76** (all 49 local + 27 provincial) | hard pre-gate | V1 is Ontario-only; non-Ontario = out of scope. Establish first; usually implicit/cheap. |
| **0 · pre-gate** | **Municipality** (which of the onboarded units) | **49** (all local) | hard pre-gate | Local programs serve only their own residents. Cheap, often volunteered with the question. |
| **1** | **Age / DOB** | **79** age-gated | heads the **age-18 transition** cascade (SDA legal mechanisms, OAP ends, CDB-child→CDB-adult) | The single most powerful demographic gate; also triggers a cascade at 18. |
| **1** | **Disability + its *documentation*** | **94** require a disability; **only 15** narrow by *specific* category | — | Nuance: 79 programs accept "any" disability, so the high-value fact is **"is there a disability and is it documented?"** (→ the assessment-requirement proactivity case), *not* "which category." Specific category (DD 11 · ID 8 · physical 7 · autism 3 · MH 2 · sensory 1) only matters for ~15. |
| **1** | **DTC status** (have it / applied / no) | 6 direct downstream + multi-hop | **cascade head** — federal: RDSP, CDB, CDB-child, CWB-disability, HATC, QDT/Henson | Direct gate-count understates it; it heads the whole federal cascade. "Do you have the DTC?" is P1 *because the graph says so*. |
| **1** | **DSO status** | Passport baseline (auto) | **cascade head** (Passport) **+ bypass head** (ODSP DDP) | Both unlocks Passport and bypasses the ODSP medical determination. |
| **1** | **ODSP / OW status** | **~11 local programs auto-qualify** + ODB auto-enroll | **biggest bypass head** | ODSP/OW status auto-qualifies Toronto Fair Pass, Peel Transit, Halton SPLIT, York PLAY, HSR Fare Assist, Hamilton Special Supports, Oakville Rec, Burlington/Milton/Halton-Hills rec, Welcome Policy. **Also short-circuits the income question** for those 11 (see interactions). |
| **2 · conditional** | **Income** (household / family range) | **48** means-tested (35 local · 7 federal · 6 provincial) | mixed: gate + amount | Real **eligibility gate** for ACSD ($76,920), CDCP (<$90k), Trillium, Healthy Smiles, + ~35 local; **amount input** for CDB/CDB-child/CWB/RDSP-bond/ODSP. High-value → **ask-early but tactful** — *with* the sequencing caveat below. |
| **2** | **Tax return filed** | prerequisite for the **entire federal cascade** | enables cascade | CDB, CDB-child, CWB, CDCP, RDSP-calc all run off filed returns. Pairs with DTC. |
| **3 · secondary** | Living arrangement · school status (age 4–21) · legal authority (age 18+) · specific diagnosis detail · specific evidence-on-hand · assets (ODSP path only) | narrower / conditional | — | Relevant in specific branches; not first-pass gating facts. |

## Income — decision resolved (owner decision #1)

**Income earns ask-early / P1-tactful status** — it is a *real eligibility gate* (not merely amount-sizing) for a
large set: ACSD, CDCP, Trillium, Healthy Smiles, and ~35 local programs. The plan's worry that it might be "mostly
sizing" is **not** what the data shows.

**But the sequencing caveat is load-bearing: ask ODSP/OW status *before* income.** If the family is on ODSP/OW,
income is **bypassed** for the 11 local programs that auto-qualify off ODSP/OW — so for those, the income question
is moot and asking it is needless friction. So: *establish ODSP/OW status first; ask income (gently, Q9.1 range
framing) only where it still gates something — i.e. the federal/provincial means-tested set + local programs for
non-ODSP/OW families.*

## Key sequencing interactions (for B2's elicitation order)

1. **ODSP/OW status → before income.** Bypasses income for 11 local programs (above).
2. **DTC + tax-filed travel together.** DTC heads the federal cascade; the cascade only *flows* if returns are
   filed. When DTC is in play, surface tax-filing in the same breath.
3. **Age 18 is a cascade trigger, not just a gate.** Crossing 18 changes legal authority (SDA mechanisms / POA),
   ends OAP, flips CDB-child→CDB-adult. For care receivers near 18, age unlocks a *transition* conversation, not
   just eligibility math (cf. the Batten/POA keeper).
4. **"Documented disability" > "diagnosis category."** Since 79/94 accept "any" disability, the gating elicitation
   is usually *is there a disability and is it documented* (and which evidence), not *which category* — only ~15
   programs need the specific category. This is why the assessment/documentation proactivity case is high-leverage.

## What this hands B1

B1 checks `question_map.md`'s hand-assigned P1/P2/P3 against this derived ranking. Spot expectations:
- The map's P1 set (name, DOB, primary diagnosis, caregiver name, relationship, province) — **DOB, province
  confirmed P1; "primary diagnosis" should be reframed toward "disability + documentation"** per the any=79 finding.
- The map already puts **DTC (Q7.1) and DSO (Q7.2) at P1** — *confirmed* by the cascade/bypass analysis. Good.
- **ODSP/OW status deserves explicit P1 elevation as a bypass head** — the map has ODSP at Q7.5/P2; the bypass
  analysis argues it's higher-value than P2 for *local* program reasoning. Flag in B1.
- **Income (Q9.1) is P2 in the map → B0 supports P1-tactful**, with the ODSP/OW-first sequencing caveat.

## Caveats

- **Confidence:** gate-counts are mechanical from `programs.csv`; the *tiering* applies judgment (cascade/bypass
  weighting). Re-derive when Layer 1 changes (new tiers/programs shift counts).
- **Gate vs. amount** isn't a single Layer 1 field — income's gate-vs-amount split was read from program semantics
  (`means_tested_on` + acquisition model + known thresholds), not a column. If we later add a `means_test_role`
  field, this resolves mechanically.
- Counts reflect the live 5-tier / 94-program landscape as of 2026-06-17.
