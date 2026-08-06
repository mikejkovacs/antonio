# Antonio — The Outcome Map (the decision spine)

**Status:** working strategy doc, 2026-08-05 (refreshed 2026-08-06). The consolidated re-sort of the roadmap, the
jobs-to-be-done, and the architecture around **what a family achieves**, not what we build. This is the
"why" layer that governs everything below it. Supersedes the exploratory visual sketch; incorporates the
debate that settled the foundations, the burden principle, and the earned-not-asked profile.

Related: [`roadmap.md`](roadmap.md) (the F-items, which now hang off outcomes/foundations here),
[`jobs_to_be_done.md`](jobs_to_be_done.md) (the JTBD detail), [`answer_design.md`](answer_design.md).

---

## How the pieces relate

Not a rigid top-to-bottom stack — three parts that play different roles:

```
GUIDING IDEA  —  remove the burden from the family
                 (a lens over everything below, not a step in a sequence)

── THE WORK WE ACTIVELY TRIAGE & PRIORITIZE (each layer built on the one beneath it) ──
   OUTCOMES                what a family achieves    (Know → Get → Keep → Protect → Secure)
     built on  JOBS TO BE DONE            the situations that make them want it
       built on  CAPABILITIES / FEATURES        what we build
         built on  USER STORIES                       the granular pieces we ship

── ALWAYS-ON FOUNDATIONS  (the floor under every outcome — separate, ongoing, funded on their own) ──
   Trust  ·  Persistence  ·  Legibility  ·  Efficiency
```

So: the **guiding idea** is the *lens*; the **outcome axis** (Outcomes → JTBD → Capabilities → User stories)
is the nested chain we *constantly triage and prioritize*; and the **foundations** run *alongside* it — always
being worked on, funded on their own, never confused with an outcome.

---

## 0. The guiding idea

**Remove the burden from the family. An outcome only counts when they reach it at a cost they can bear.**

Our edge over a human navigator is memory and tireless clerical work; every thing the *system* carries is a
thing an exhausted caregiver doesn't have to. So the product's core move is to **spend machine effort to buy
down human effort** — the two ledgers are opposite (our cost to serve vs. their cost to achieve), and we
willingly spend the first to lower the second. "…with the least effort" is not a nicety; it is the acceptance
test stamped on every outcome. (This is where the old "Relief" idea lives now — a standard on all outcomes,
not a lane of its own.)

---

## 1. The four foundations (the floor)

Conditions every outcome silently depends on. Two kinds: **per-answer quality** (Trust, Persistence) and
**system viability** (Legibility, Efficiency).

| Foundation | What it guarantees | If it fails | Mechanisms (roadmap) |
|---|---|---|---|
| **Trust** | Every figure is current + correct | The answer quietly fails the family; a pro catches it first | Freshness pipeline **F3**; COLA auto-index **F22**; RDSP path **F23**; the freshness cadence |
| **Persistence** | The system remembers, so the family doesn't re-tell us | Every outcome collapses to a one-shot; nothing accumulates | Family profile / Layer 2 **F6**; identity **F2** |
| **Legibility** | We can see whether outcomes actually happen | We build blind; can't tell a real user from our own QA | `?ref=` + share/copy logging (now); accounts **F2**; attribution **F9** |
| **Efficiency** | We can afford to serve it at scale | The outcome is delivered but the business can't sustain it | Retrieval/RAG **F1**; model routing → fine-tune **F8** → vSLM **F17** |

Notes: **Persistence** is the substrate for the *personalized / continuous / low-effort* grade of nearly
every outcome (a degraded one-shot still runs without it — which is why the product works today).
**Efficiency** is deliberately deferred debt: expensive-but-correct is the right proof-of-concept posture;
we cash the savings only once behavior is stable and eval-covered (Legibility is its precondition).

---

## 2. The outcomes (the arc)

Five outcomes, roughly in the order a family hits them — also roughly our build order. Each is stated in the
family's own voice.

### 1 · KNOW — *"I know the complete, personalized picture of what applies to us — and what doesn't."*
**Status: Live for the one-shot; needs Persistence to remember us.** *(Two tiers: Know-in-a-session works
today; Know-that-remembers is the honest gap — and it's the real dividing line of the whole map: "works once"
vs "works because it remembers you.")*
- **JTBD:** A1 (don't know what I don't know) · B2 (heard about something — can I claim it) · B4 (take stock — am I missing anything) · A3-discovery (catch-up on what I never applied for).
- **Capabilities / features:** Layer 1 (151 programs); proactive answer design (AD v1.1); multi-turn discovery / smart elicitation; the bidirectional "don't-over-apply" flag; Value Preview (ranges). *Coming:* broaden discovery to the full gate-set (AD v1.2); precise value via the estimator (**F19**).
- **Sample user story:** *"As a newly-diagnosed parent, I can describe our situation in plain language or voice and get the few things that apply to us first, not a wall of programs."*

### 2 · GET — *"I successfully applied for a benefit — and it triggered the cascade."*  ← **V1 hero / frontier**
**Status: Frontier — the next thing to prove.** The one that crosses from *informing* to *helping them act*.
- **JTBD:** A3 (catch-up / actually apply) · D1 (if X approved, what cascades) · D3 (denied — appeal?).
- **Capabilities / features:** the action / form-help layer (**F18** surface + **F15** rungs); the "walk me through applying" template (documents to gather + how long + per-field help); upload-a-form → read → draft answers (no-storage first, to clear the PII wall); appeal help; **N1** — draft the deficit free-form answers in the right tone (relocated here); action-source URLs.
- **Sample user story:** *"As a caregiver, I can upload a benefit form and get the answers drafted for me to paste in, without decoding it alone."*

### 3 · KEEP — *"I claimed everything my allocation covers, on time — and the admin didn't eat me."*
**Status: Advise now; build to complete.** The only genuinely recurring/daily outcome.
- **JTBD:** B6 (manage an active funding allocation) · B1 (renewals / actions due).
- **Capabilities / features:** *today* — advise on eligible/excluded spend, receipt rules, cashflow fixes (advance/TPR). *To complete* — a receipt ledger (capture → categorize → running total vs budget) + deadline nudges. **Needs Persistence (F6) + Identity (F2).**
- **Sample user story:** *"As a Passport admin, receipts I forward get categorized against my budget with a running total, and I get a nudge before a deadline lapses."*

### 4 · PROTECT — *"I made the decision — or handled the change — without losing what we depend on."*
**Status: Partial.** Cascade reasoning exists; noticing change *over time* needs Persistence.
- **JTBD:** D2 (strategic-decision impact) · N3 (reassure me I won't jeopardize benefits — the ODSP cliff) · C1 (something changed — what changes) · C2 (moving / switching — what comes with us).
- **Capabilities / features:** cross-program cascade reasoning (have it); "what's safe to do" reassurance answers; proactive change-detection (needs the persistent profile to fire on a life event).
- **Sample user story:** *"As an ODSP recipient, I can check whether accepting an inheritance jeopardizes my benefits before I do anything."*

### 5 · SECURE — *"There's a plan, a record, and a decision-structure so care continues without me."*
**Status: Not started.** The continuity wedge; waits on the profile beneath it.
- **JTBD:** E1 (contingency if something happens to me) · E2 (get a new helper / caseworker up to speed) · N2 (one living record) · D4 (who can make decisions for my adult — capacity) · B5 (review the plan on a cadence).
- **Capabilities / features:** Layer 2 family record (**F6**); handoff / document generation (the caseworker brief); the capacity decision-aid (D4, partly data-gated); the living record that updates on change (N2).
- **Sample user story:** *"As a primary caregiver, I can generate a handoff brief for a new caseworker straight from what the system already knows about us."*

**Cross-cutting JTBD (don't force into one outcome):** **A2** (the 16–21 transition) is a *life-stage* that
sequences Know → Get → Protect at once; **B3** (prep for a meeting) rides Keep/Protect; **N5** (set realistic
wait/timeline expectations) is an answer-quality property across Know and Get.

---

## 3. The full descent, one worked example (Get)

So the "all the way down" is legible on a single thread:

- **Principle:** remove the burden — they shouldn't have to decode a 12-page form alone.
- **Foundation it leans on:** Trust (the guidance must be right) + Legibility (we need to *see* whether the application actually got made).
- **Outcome:** GET — *"I successfully applied and it triggered the cascade."*
- **JTBD inside it:** A3 — *"I've been told for years to apply for the DTC and never have."*
- **Capability:** the form-help layer (read a form → draft the answers) + the walk-me-through template.
- **Feature:** PDF/photo upload on the chat composer + a "help me apply for X" entry.
- **User story:** *"As a caregiver, I can attach the DTC form and get plain-language, per-field answers drafted for me to paste in."*

---

## 4. How this governs decisions

- **Features are means, not ends.** Every roadmap item must name **the outcome it advances** (and how much it
  moves the *probability* or lowers the *user-cost* of that outcome) — or it must be a **foundation**. If it's
  neither, it's suspect. This makes "I need to deliver auth" illegal as a standalone reason: auth is justified
  only by the outcomes (Keep/Protect/Secure) and the Legibility it unlocks.
- **RAG is pulled, never pushed.** F1 serves no outcome directly — it's an Efficiency mechanism, built only
  when a committed outcome is throttled by cost/context, not because it's interesting.
- **The sequencing question flips** from *"what capability is next?"* to *"which outcome do we make
  achievable next, and what's the thinnest end-to-end path to it?"*
- **An outcome is only 'done' at bearable user-cost.** "Get" isn't done when they *can* apply; it's done when
  they can apply without us offloading the hard part onto them.

---

## 5. Where we are + the near-term sequence

**Status now:** KNOW live (one-shot tier) · everything to its right is Frontier-or-later. The whole product
today essentially lives in one outcome — we've largely finished *telling people what exists* and barely
started *helping them get it*.

**The settled near-term stack rank:**
1. **Trust** — close the freshness gaps. *(Done + golden-validated 2026-08-06: ODSP/RDSP + ACSD/board-and-lodging COLA live, 0 content regressions; plus the charity/companion census batch — 14 programs + 2 providers — shipped live. F22 part 2 = the recurring COLA mechanism, still roadmapped.)*
2. **Legibility v1 + simple Identity** — `?ref=` + share/copy logging now; lightweight sign-in soon (earlier than first planned — it's cheap and doubles as measurement + the anchor the profile attaches to).
3. **Get** — the form-help wedge, in-session, **emitting** the key events ("uploaded a DTC form → applying for DTC") from day one.
4. **Thin profile** — start persisting the events Get already produces (a program-status ledger: what's in flight / applied / approved). The Layer 2 seed, **earned as a byproduct of their activity, not asked via a form.**
5. **Keep / Protect** light up as the profile deepens; the full Layer 2 schema review happens here.

**Two design rules carried forward:** the profile is **earned, not asked** (never re-impose the "give me all
your details" burden); and the profile's "what to keep" map is also a **"what to refuse to keep"** map (store
the low-toxicity facts that do the burden-removal work; don't hold SIN-class data — read-and-draft forms
without persisting them).

**Next, deferred (a dedicated pass, not yet done):** enumerate the full roadmap (the F-items) and the existing
jobs-to-be-done into an explicit **priority order** under this map — so triage runs off one ranked list rather
than scattered judgment. Owner-flagged 2026-08-06.
