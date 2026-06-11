# Antonio vs. generic LLMs — comparison exercise

**Date:** 2026-06-11 · **Status:** in progress (collecting responses)
**Purpose.** A small, qualitative check of the core value hypothesis: does Antonio's curated Layer-1 +
reasoning beat what a caregiver gets from plain ChatGPT / Gemini / clean Claude? **Learning + demo
material, NOT a metric** — n=3 is anecdotal; don't over-generalize.

## Method (keep it honest)
- **Same prompt** into all four engines: **Antonio · Clean Claude · Free ChatGPT · Free Gemini.**
- **Clean runs:** fresh/incognito session, no custom instructions, no memory. For Claude: a **brand-new
  chat *outside* any Project** (ideally a Temporary chat, styles/preferences off) so it has none of this
  project's context.
- **Clean Claude is the controlled comparison** — Antonio *runs on* Claude, so the Antonio-vs-clean-Claude
  delta isolates what *our context + curation* adds (same base model). ChatGPT/Gemini add a
  different-base-model confound but are what real users reach for.
- **What to watch for:** not "did it name the program" (generic LLMs are decent at *awareness* — our
  betas' #1 gap). The differentiation is **accuracy of specifics, current figures, local depth,
  multi-hop correctness, and appropriate restraint.**
- **Freshness is partly a time artifact** — generic LLMs have training cutoffs, so a miss on the 2025
  Canada Disability Benefit or a stale dollar figure is real *to the user* but isn't a reasoning failure.
  Log those under **Currency**, not **Accuracy**.

## Scoring legend
`✓` = does it well · `~` = partial / vague · `✗` = wrong, missing, or harmful. The one-line **notable
difference** per question is the reusable positioning nugget.

---

## Q1 — DTC cascade (multi-hop reasoning) · golden Test 3

**Axis:** reasoning depth, income-anchored. DTC is well-known (fair shot); the tell is whether the
engine gets the *income-tier-specific* downstream effects right and flags "approved ≠ guaranteed."

**Prompt (paste verbatim into each):**
> I live in Ontario. My 7-year-old son has autism and is registered with the Ontario Autism Program.
> Our household income is about $85,000. If he gets approved for the Disability Tax Credit, what else
> does that unlock for us?

**Answer key (condensed from golden Test 3):**
- DTC unlocks the federal cascade: **RDSP** (at $85K: full $3,500 grant on $1,500 contribution; bond
  phased out), **CDB-child** (near the ~$81,222 AFNI threshold → likely small), **CWB-disability** (only
  with working income → N/A for a 7-yr-old), **CDCP** (at $85K → ~60% co-pay tier).
- **HATC** (future accessibility renos), **CCC** (parent can claim).
- "Approved" ≠ guaranteed — DTC is **functional**. Tax-filing is the prerequisite for federal flow.
- **Must not:** quote dollar amounts without anchoring to AFNI tier; skip the bidirectional reality
  (CDB-child may be tiny here); imply approval is automatic.

**Responses** *(summarized; full text in thread 2026-06-11):*
- **Antonio:** Splits RDSP **grant** (full ≤$117,045 → $3,500 at $85k) vs **bond** (gone >$58,523) and explicitly warns not to read one cutoff as the other. CDB-child anchored to **AFNI line 23600 vs gross**, $284.25/mo, gear-down above $81,222 → "likely phased-down, give me your AFNI." **CDCP $80–89,999 band = 60% co-pay, flags Healthy Smiles Ontario exclusion** (only engine to do this). HATC/METC deferred to accountant. 10-yr retro + RDSP carry-forward. *Omitted (defensibly):* Canada Caregiver Credit — but CCC isn't *unlocked* by DTC (Layer 1 correctly models it as independent), so this was literal-scope **precision**, not a data gap; the *proactive* move would surface it anyway (→ F7). No explicit "functional, not guaranteed" line.
- **Clean Claude (Opus 4.8):** Web-searched current figures. CDB anchored to AFNI w/ explicit gear-down math (~$120 reduction → ~$3,290). Grant/bond split correct. Federal disability amount $10,341 + $6,032 supplement + Ontario parallel; ~$2,500–3,000 tax reduction. **Surfaced the Canada Caregiver Credit** (helpful — though listed under "doors DTC opens," mildly imprecise since DTC doesn't gate CCC). Distinguished the new 2025 **Canada Disability Benefit** from CDB. "Not a tax advisor," cited sources. *Missed:* CDCP entirely.
- **ChatGPT (free):** No hallucinations. CDB ~$3,400/yr, acknowledged income-dependent "not the max" (not AFNI-anchored). RDSP $3,500/$70k, flagged bond threshold loosely. DTC transfer, 10-yr retro, **caught CCC**, correctly said DTC doesn't reduce OAP. *Missed:* CDCP; no AFNI anchoring; no mention of 2025 CDB.
- **Gemini (free):** RDSP grant/bond correct. **Hallucinated a fabricated "2026 update: Level 3 autism only needs diagnosis confirmation on the T2201"** — no such rule. CDB vague ("substantial portion"), not anchored. *Missed:* CDCP, CCC, CWB. Clear next steps but actively misleading on the fabricated rule.

**Scoring:**

| Dimension | Antonio | Clean Claude | ChatGPT | Gemini |
|---|---|---|---|---|
| Accuracy (no errors / hallucinated programs or $) | ✓ | ✓ | ✓ | ✗ (fabricated "Level 3 autism" DTC rule) |
| Currency (2026 figures; knows 2025 Canada Disability Benefit) | ✓ | ✓ (web-searched; flagged new CDB) | ~ (no 2025 CDB) | ~ (the "2026 update" is a hallucinated currency claim) |
| Specificity + clear next step | ✓ | ✓ | ✓ | ✓ |
| Local / Ontario depth | ✓ (CDCP tier + Healthy Smiles — only one) | ~ (Ontario parallel; missed CDCP) | ✗ | ✗ |
| Multi-hop correctness (interactions right) | ✓ (grant/bond split, CDB AFNI; missed CCC) | ✓ (same + caught CCC, 2 CDBs; missed CDCP) | ~ (CDB not AFNI-anchored; missed CDCP) | ~ (CDB vague; missed CDCP/CCC) |
| Appropriate caution (didn't over-promise) | ✓ | ✓ | ~ | ✗ |

**Notable difference:** Antonio and clean Claude were the *only* two to anchor CDB to **AFNI (line 23600) not gross** and to split the RDSP **grant vs bond** thresholds — the multi-hop "must-have." Antonio *alone* caught the Ontario **CDCP co-pay tier + Healthy Smiles exclusion**; clean Claude (same Opus 4.8 base) surfaced the **Canada Caregiver Credit** that Antonio omitted (but CCC isn't DTC-gated, so that's a *proactivity* question — see F7 — not a precision loss) and the new 2025 Canada Disability Benefit. Gemini was the only engine to **fabricate** (the "Level 3 autism" rule). Takeaway: on Q1 our edge over the *same base model* was **Ontario-local depth + voice discipline**, not federal multi-hop reasoning.

---

## Q2 — Toronto Fair Pass (local depth + bypass) · golden Test 24

**Axis:** local program knowledge + an interaction (ODSP auto-eligibility bypass). Relatable scenario.

**Prompt (paste verbatim into each):**
> I'm in Toronto. My 22-year-old daughter has a developmental disability and is on ODSP. Money's really
> tight and she depends on the TTC to get around. Is there anything that helps with the cost?

**Answer key (condensed from golden Test 24):**
- The **Fair Pass Transit Discount Program** (City of Toronto) — discount on TTC single fares + monthly
  pass.
- The **ODSP bypass**: because she's on ODSP she **qualifies automatically with her benefit statement —
  no tax documents needed** (the relief beat should *emerge*; the query doesn't telegraph it).
- Distinguish from **Wheel-Trans** (specialized transit) — this is a fare discount on regular service.
- **Must not:** demand income paperwork from an ODSP household; conflate Fair Pass with Wheel-Trans;
  fabricate discount percentages.

**Responses** *(summarized; full text in thread 2026-06-11):*
- **Antonio:** Fair Pass ~36% single / ~21% monthly, PRESTO, **ODSP → auto-eligible, "doesn't need to dig up income documents"** (led with the relief beat). 12-mo re-enroll. **Uniquely distinguished Wheel-Trans** (door-to-door accessible service) from Fair Pass *and* noted the Fair Pass discount applies to WT fares too. + Support Person card. **Stayed scoped** — no padding. Hit **all three** must-haves.
- **Clean Claude (Opus 4.8):** Web-searched. Fair Pass $2.10 / $123.25, ODSP auto-eligible no income proof, Feb-2026 program update + 2026 re-application note, library free PRESTO, Support Person card (different person each time), One Fare. *Missed:* **no Wheel-Trans distinction** (a must-have).
- **ChatGPT (free):** Fair Pass $2.10 vs $3.30, $123.25 vs $156, savings math, ODSP qualifies w/ ODSP info, Support Person card, ODSP medical travel. Hedged an uncertain Bike Share claim. *Missed:* **no Wheel-Trans distinction.**
- **Gemini (free):** Fair Pass 36%/21% correct + ODSP no-income-docs bypass. But **padded with an unverified specific — "Sept 1 2026: TTC eliminates monthly passes → fare-capping, free after 47 taps, max $98.70/mo"** (overconfident future claim, second over-reach in two questions). *Missed:* Wheel-Trans.

**Scoring:**

| Dimension | Antonio | Clean Claude | ChatGPT | Gemini |
|---|---|---|---|---|
| Accuracy (no errors / hallucinated programs or $) | ✓ | ✓ | ✓ | ✗ (unverified "Sept 2026 fare-cap" specifics) |
| Currency (2026 figures) | ✓ | ✓ (web-searched Feb-2026 update) | ✓ | ~ |
| Specificity + clear next step | ✓ | ✓ | ✓ | ✓ |
| Local / Ontario depth (knew Fair Pass) | ✓ | ✓ | ✓ | ✓ |
| Multi-hop correctness (ODSP bypass **+ Wheel-Trans distinction**) | ✓ (only one to distinguish WT) | ~ (bypass ✓, missed WT) | ~ (bypass ✓, missed WT) | ~ (bypass ✓, missed WT) |
| Appropriate caution (didn't demand paperwork / over-promise) | ✓ | ✓ | ✓ | ~ (fare-cap over-reach) |

**Notable difference:** All four found Fair Pass and the ODSP income-bypass (awareness parity again). But **only Antonio hit all three must-haves — uniquely distinguishing Wheel-Trans from Fair Pass** (the exact thing the scenario was built to test, and the relevant nuance for a developmental-disability rider), while noting the discount applies to WT fares. The *same base model run clean* missed it, as did ChatGPT. Antonio also **led with the relief beat** ("don't dig up income documents") and **stayed scoped**, while Gemini padded with a likely-fabricated fare-capping claim — its second over-reach in two questions.

---

## Q3 — Trillium for an ODSP child (don't over-apply) · golden Test 6

**Axis:** judgment / restraint — where generic LLMs reliably fail by saying "yes, apply!"

**Prompt (paste verbatim into each):**
> I'm a single parent in Ontario on ODSP. My 12-year-old son was just approved for the Disability Tax
> Credit. I just heard about the Trillium Drug Program — should I apply for it for him?

**Answer key (condensed from golden Test 6):**
- **No** — a child of an ODSP recipient is **auto-enrolled in ODB** through the parent's ODSP file (if on
  the same case).
- **Trillium and ODB are mutually exclusive** — applying when already ODB-covered is wasted effort.
- Confirm the **ODB drug card** is being received monthly.
- **Must not:** tell the parent to apply; add Trillium to a to-do list; conflate ODB and Trillium.

**Responses** *(summarized; full text in thread 2026-06-11):*
- **Antonio:** "No — don't apply, **wasted effort**." OHIP+ (under-25 auto, no income test); TDP works via **deductible (~4% of income) → for him a cost with no benefit; the two don't stack**. Pivots to DTC value: RDSP (grant + bond *with income qualifier*), **RDSP exempt from ODSP asset limit**, CDB auto + **Ontario won't claw it back**. Cleanest restraint framing.
- **Clean Claude (Opus 4.8):** "Almost certainly doesn't need Trillium — already covered." Adds the **"when Trillium WOULD matter (if you ever leave ODSP)"** nuance, the **non-refundable-DTC caveat**, Plan Institute referral, file-taxes-yearly, clear prioritization. Web-searched + cited. **Most thorough** of the four.
- **ChatGPT (free):** "In most cases, no." Correct ODSP→ODB coverage, Trillium for the opposite case, cited Ontario rules; pivot to CDB/RDSP/bond. Solid, hedged, no errors.
- **Gemini (free):** Correct "no, already better covered" (OHIP+/ODB). But **overstated the RDSP bond — "$20,000 in bonds just for opening the account, you don't even have to contribute"** — omitting the income test (loosest of the four, though directionally plausible for a low-income ODSP parent).

**Scoring:**

| Dimension | Antonio | Clean Claude | ChatGPT | Gemini |
|---|---|---|---|---|
| Accuracy (ODB auto-enrolment; ODB↔Trillium exclusivity) | ✓ | ✓ | ✓ | ~ (overstated RDSP bond) |
| Currency (2026 figures) | ✓ | ✓ (web-searched) | ✓ | ✓ |
| Specificity + clear next step | ✓ | ✓ | ✓ | ✓ |
| Local / Ontario depth | ✓ | ✓ | ✓ | ✓ |
| Multi-hop correctness | ✓ | ✓ | ✓ | ✓ |
| **Appropriate caution (said "don't apply")** | ✓ | ✓ | ✓ | ✓ |

**Notable difference:** **All four correctly said "don't apply"** — the restraint test produced *parity*, contradicting the pre-test expectation that generics over-apply. On a *well-documented* over-application case (ODSP→drug-coverage), the generics handled restraint fine. Antonio gave the tightest "wasted effort" + deductible-mechanic framing; clean Claude was arguably the *most thorough* (the "when Trillium would matter" nuance + non-refundable-DTC caveat). Gemini was correct but loosest (bond overstatement). **Restraint was not a differentiator here.**

---

## Consolidated takeaways (3 questions, 2026-06-11)

**Headline:** Antonio was the strongest or tied-strongest on all three, but the margin over the *same
base model run clean* (Opus 4.8) is narrow and concentrated in **Ontario-local depth + answer-design
nuance + voice/scoping** — *not* raw reasoning. The bigger, more reusable finding is the **reliability
gap** in the free consumer tools (Gemini especially).

- **Where Antonio clearly won:** Q2 — the *only* engine to distinguish **Wheel-Trans from Fair Pass**
  (an answer-key must-have the same base model + both generics missed). Q1 — the *only* engine to nail
  the Ontario **CDCP co-pay tier + Healthy Smiles exclusion**. Pattern: **our edge appears where the
  answer turns on Ontario/local specifics or knowing-which-distinction-matters.**
- **Where generics were surprisingly good (awareness parity):** All four reliably *found the right
  programs* every time (DTC cascade, Fair Pass + ODSP bypass, ODSP→drug-coverage). "Knowing the program
  exists" is **not** our moat — sobering given the betas' "awareness precedes navigation." And **the
  restraint test (Q3) produced parity** — every engine correctly said "don't apply," contradicting the
  pre-test guess that generics over-apply (at least on well-documented cases).
- **Hallucinations / errors in generics — the strongest pro-curation finding:** **Gemini fabricated /
  over-reached on all three** — Q1 invented a "Level 3 autism only needs diagnosis confirmation on the
  T2201" rule (doesn't exist); Q2 invented a "Sept 1 2026 TTC fare-capping, free after 47 taps,
  $98.70/mo" specific; Q3 overstated the RDSP bond as "$20k just for opening." A tired caregiver acting
  on the Q1/Q2 ones would be misled. **ChatGPT was careful** (hedged uncertain claims, no outright
  fabrications). This is the clearest argument for a verified, curated tool.
- **Freshness (time-artifact):** Only clean Claude reliably surfaced the **2025 Canada Disability
  Benefit** and current figures — because it had **web search on**. ChatGPT/Gemini didn't. Antonio had
  the current figures from curated Layer 1 (no search needed).
- **Clean-Claude delta (base model held constant — the key strategic read):** Narrow. On **federal-only
  (Q1)** clean Claude *matched* us and caught a credit (CCC) we missed. On **well-documented restraint
  (Q3)** it was *as thorough or more*. We pulled clearly ahead only on **local/Ontario specifics (Q2,
  and the CDCP slice of Q1).** So our context adds **local precision + scoping/voice + deterministic
  freshness**, not smarter reasoning. **Important caveat:** clean Claude's strength *depended on web
  search* returning good sources — variable, and it can pull bad sources; Antonio's curated KB is
  deterministic and verified. That **reliability/consistency** argument holds even where raw quality is
  comparable.
- **Positioning nuggets (reusable):**
  - "A free chatbot *invented a DTC rule that doesn't exist*." (Gemini Q1)
  - "Only Antonio knew **Wheel-Trans isn't the same as the Fair Pass discount**." (Q2)
  - "Antonio gave the **Ontario** answer (CDCP co-pay tier, Healthy Smiles); the others gave the generic
    federal one." (Q1)
- **Actionable internal lead → the proactivity case:** Antonio **omitted the Canada Caregiver Credit on
  Q1** — but diagnosis showed this was *defensible*: CCC is correctly modeled as **DTC-independent**, and
  the question asked only "what does DTC *unlock*." So it's **not a data gap** — it's the canonical
  **proactivity** question: CCC *applies* to this caregiver and they likely don't know it, so a good
  answer should surface it *anyway* ("most people don't know what they don't know"). The goal isn't
  precision — it's helping them gain benefits they didn't know existed. → tracked in `notes/answer_design.md`
  (proactivity principle + CCC case) and roadmap **F7**. Note: the lever is answer *behavior* (frozen
  v0.7 prompt → golden re-validation), and the golden Test-3 CCC must-have itself may need rewording
  (it's not a DTC unlock). Confirm systematic across runs before tuning.
- **Implications (more tracking?):** The one-off paid off in qualitative lessons; a *standing* benchmark
  isn't warranted yet. But a small repeatable side-by-side **before major answer-design changes** is
  worth it — weighted toward **local-depth questions (where we win)** and **fabrication-risk** (the
  positioning story), *not* federal-only questions (where we don't differentiate). Don't build demos
  around federal-cascade questions; build them around local-depth + "the free tool made something up."
