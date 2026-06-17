# Question-map audit — against current Layer 1 + the B0 ranking

**Status:** v1, 2026-06-17. The **B1 deliverable** of the answer-design FORM+Discovery work
([`next_session_answer_design_form_discovery.md`](next_session_answer_design_form_discovery.md)). Audits
[`question_map.md`](../question_map.md) (v0.1, ~45 questions, drafted for the Layer-2 interview) against (a) the
live 94-program landscape and (b) the join-derived priority in
[`question_priority_ranking.md`](question_priority_ranking.md). A **companion note**, not an edit to the map —
the map stays as the original hypothesis; this records what the audit found and yields the **gate-bearing question
set** B2 reasons over.

**Method:** cross the map's questions against (1) every program's gates in `programs.csv`, (2) the cascade/bypass
heads in `program_interactions.csv`, (3) B0's tiering. Looking for: gates with no question (gaps), questions whose
`unlocks`/priority drifted, and questions that are Layer-2 profile-enrichment rather than Layer-1 gating.

---

## 1. Confirmed — the map's spine holds

- **DOB (Q1.2) and Province (Q6.1) at P1** — confirmed (B0 tiers them pre-gate / P1; 79 age-gated, 76
  Ontario-gated).
- **DTC (Q7.1) and DSO (Q7.2) at P1** — *confirmed by the cascade/bypass analysis*, not just convention. DTC heads
  the federal cascade; DSO heads Passport + the ODSP-DDP bypass. Their P1 placement is graph-justified.
- **Psychoed assessment (Q8.1) at P1** — confirmed; it's the most-reused evidence and the documentation behind the
  "disability + documentation" gate (below).
- The map's **decline/defer handling** and **data-minimization** (SIN/citizenship asked only when a specific
  application needs them) remain right; no change.

## 2. Gaps — gates with no question (ADD)

**G1 · Post-secondary enrollment — NEW gate, not covered.** The map's school category (Q4.1–4.3) is K-12 only
(IPRC/IEP). Three programs gate on **post-secondary enrollment**: **BSWD** (Bursary for Students with Disabilities,
17–65), **CSG-disability**, **CSG-services** (Canada Student Grants, 17–65). → **Add a question:** *"Is the care
receiver in or starting college/university?"* — gate-bearing for the post-sec disability funding cluster.

**G2 · Housing need / seeking subsidized housing — under-covered gate.** Q1.4 (living arrangement) captures
residence *type*, not housing *need*. **~24 means-tested local programs not bypassed by ODSP/OW** are dominated by
a **housing cluster** — RGI/rent subsidies, access-to-housing, housing stabilization (Hamilton RAP / Access to
Housing, Peel Housing Subsidy, Toronto Access to Housing / Housing Stabilization Fund / COHB, Halton HATCH, York
TAP / Housing Subsidy, **York Housing Stability** [new since v0.1]) plus property-tax-relief and rec-fee programs.
→ **Add a question:** *"Are you looking for help with housing — rent subsidy, a geared-to-income unit, or staying
housed?"* — one question gates the whole local housing cluster.

**G3 · Caregiver EI / work-hours (narrow) — not covered.** **EI Family Caregiver Benefit** (child/adult) gates on
the *caregiver's* 600+ insurable EI hours. Map Q9.5 is the *care receiver's* income, not the caregiver's EI
eligibility. → **Low priority** (narrow applicability); add only as a deferred/when-relevant question, not P1.

## 3. Adjustments — questions whose emphasis or priority drifted (REVISE)

**A1 · Reframe the diagnosis question (Q2.1) toward "disability + documentation," not "category."** B0's finding:
**79/94 programs accept "any" disability; only 15 narrow by a specific category** (DD 11 · ID 8 · physical 7 ·
autism 3 · MH 2 · sensory 1). So the high-value gate is usually *is there a disability and is it documented* (which
evidence is in hand), **not** *which diagnostic category*. Keep the category list (it matters for those 15 — autism
→ OAP/March Break, ID/DD → DSO/residential, physical → ADP/FMHC/GST), but **lead with documentation**. This also
makes the assessment-requirement proactivity case (Gabe) fall out naturally.

**A2 · Elevate ODSP/OW status to P1 as a *bypass head* (Q7.5 is P2; OW absent).** B0 shows ODSP/OW status is the
**biggest bypass head** — ~11 local programs auto-qualify off it (Toronto Fair Pass, Peel Transit, Halton SPLIT,
York PLAY, HSR Fare Assist, Hamilton Special Supports, Oakville/Burlington/Milton/Halton-Hills rec, Welcome Policy)
+ ODB auto-enroll. The map only asks ODSP (Q7.5/P2) and **never asks OW**. → **Add OW to the question and elevate
the pair to P1 for local-program reasoning.**

**A3 · Income (Q9.1) → P1-tactful, with ODSP/OW-first sequencing.** B0 resolves owner-decision #1: income is a
*real eligibility gate* (ACSD $76,920, CDCP <$90k, Trillium, Healthy Smiles, ~35 local) — not merely sizing — so it
earns ask-early status, *gently* (the existing Q9.1 range framing is right). **Critical sequencing: ask ODSP/OW
status before income** — ODSP/OW *bypasses* income for 11 local programs, so for those the income question is
needless friction. Encode the order in B2.

## 4. Prune — Layer-2 profile-enrichment, not Layer-1 gating (DON'T reach for in elicitation)

Mark these **profile-enriching** (wait for F6 / Layer 2), so the in-session elicitation logic only reaches for
*gate-bearing* facts:
- **All of Category 10** (Q10.1–10.6: what they enjoy, people in their orbit, trusted professionals, what's
  hardest, how they want help, anything else) — relationship/continuity, gates nothing now.
- **Q5.5 communication preferences**, **Q1.3 pronouns**, **Q6.2 length in Ontario**, **Q2.4 who diagnosed** —
  enrich the profile, don't gate a program in-session.

*(They're not deleted — they're correctly Layer-2. The point is the cold-start elicitor shouldn't spend a turn on
them.)*

---

## The gate-bearing question set (output for B2)

Ordered by B0 tier. This is the set the elicitation logic reasons over:

| Tier | Fact (question) | Map ref | Status |
|---|---|---|---|
| **0** | Province = Ontario | Q6.1 | confirmed |
| **0** | Municipality | *(implicit)* | confirm it's elicited (gates 49 local) |
| **1** | Age / DOB | Q1.2 | confirmed |
| **1** | Disability + documentation (evidence in hand) | Q2.1 + Q8.1 | **revise A1** — lead with documentation |
| **1** | DTC status | Q7.1 | confirmed |
| **1** | DSO status | Q7.2 | confirmed |
| **1** | **ODSP / OW status** | Q7.5 | **revise A2** — add OW, elevate to P1 |
| **2** | **Income** (range, tactful) | Q9.1 | **revise A3** — P1-tactful, after ODSP/OW |
| **2** | Tax return filed | Q9.2 | confirmed (federal-cascade prerequisite) |
| **2** | **Post-secondary enrollment** | — | **add G1** |
| **2** | **Housing need** | — | **add G2** |
| **3** | School status (K-12, age 4–21) | Q4.1–4.3 | confirmed (conditional on age) |
| **3** | Legal authority / age-18 transition | Q5.4 | confirmed (conditional on age≥16) |
| **3** | Specific diagnosis detail | Q2.2 | conditional (the 15 category-narrowed programs) |
| **3** | Specific evidence on hand | Q8.2–8.7 | conditional |
| **3** | Assets (ODSP path) | Q9.6 | conditional |
| **defer** | Caregiver EI / work hours | — | G3, narrow |

**Net for the map:** spine confirmed; **2 real adds** (post-secondary G1, housing G2), **3 revisions** (diagnosis
emphasis A1, ODSP/OW elevation A2, income priority+sequencing A3), **1 narrow deferred add** (G3), and a clear
**gate-bearing vs profile-enriching** split. New-since-v0.1 programs (March Break, BSWD, York Housing Stability)
checked: March Break's gates (autism + age) already covered; BSWD needs G1; York Housing Stability needs G2.
