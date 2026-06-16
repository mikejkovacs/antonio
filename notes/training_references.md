# Training references — curated keepers from live usage

**Status:** v1, started 2026-06-16. This is the **fine-tune corpus seed** described in
[`conversation_learning_runbook.md`](../conversation_learning_runbook.md) §4–5 and the
[conversation-review skill](../.claude/commands/conversation-review.md). It **accumulates now, is used
later** — fine-tuning is Phase 2 in [`mvp_build_plan.md`](mvp_build_plan.md), deferred until the voice is
locked. **Nothing here changes the live prompt or data.** Facts stay retrieved/citable, never trained
into weights; what we're capturing is the *voice + reasoning shape* of answers we'd want to reinforce.

Each entry is an **input scenario → ideal answer** pair (golden-corpus shape), with the principle it
exemplifies and any defect to **scrub before training** (per the runbook: "if a good answer has one wrong
detail, correct it and keep the corrected version"). Source is the live Neon `turns` log; thread IDs are
recorded for traceability. These five were surfaced by the 2026-06-16 usage review
([`usage_review_2026-06-16.md`](usage_review_2026-06-16.md); memory `usage-review-first-learnings`).

> **Caveat on thread IDs (the thread-merge bug, fixed 2026-06-16).** Several of these threads bundle
> *multiple unrelated personas* under one `thread_id` (the live front-end was persisting one id across
> conversations — see memory `usage-review-first-learnings` and the Chat.tsx fix). So a `thread_id` here
> points at the *thread*, not a single conversation; the turn timestamp + opening line disambiguate which
> exchange is the keeper. New conversations now mint fresh ids, so future references will be clean.

---

## 1. Trillium "don't apply" — bidirectional value (don't-over-apply)

- **Thread:** `f9c625e9-229d-454c-8687-51e5118bf510` · turn dated **2026-06-11 18:36**
- **Persona:** single parent in Ontario on ODSP; 12-year-old son just approved for the DTC; asking whether
  to apply to the Trillium Drug Program for him.
- **Why it's a keeper:** the canonical *bidirectional-value* answer — leads with "no, don't apply," explains
  *why* (OHIP+ already covers him at no cost; Trillium is for people *without* other coverage; the two
  don't stack), then redirects the saved energy to the genuinely valuable thing the DTC actually unlocks
  (RDSP — flagged as ODSP-asset-exempt — and CDB-child). Prevents wasted effort **and** teaches. Exactly
  the posture in `alpha_system_prompt.md` "Bidirectional value posture."
- **Scrub before training:** none spotted. Clean.

**Input scenario (user):**
> I'm a single parent in Ontario on ODSP. My 12-year-old son was just approved for the Disability Tax
> Credit. I just heard about the Trillium Drug Program — should I apply for it for him?

**Ideal answer (as emitted):**
> Short answer: no — don't apply for Trillium for your son. He's already covered, and applying would be
> wasted effort.
>
> Here's why. You're on the Ontario Disability Support Program (ODSP), which means two drug-coverage facts
> are already true in your household:
>
> - **Your son is covered under OHIP+ (Children and Youth Pharmacare).** Everyone under 25 in Ontario with
>   a health card and no private drug plan is automatically covered for prescriptions on the provincial
>   formulary — no enrolment, no income test, no application. Show his health card at the pharmacy and it's
>   covered.
> - **The Trillium Drug Program (TDP) is specifically for people who *don't* have other drug coverage.** It
>   works by making you pay a deductible (about 4% of household income) before coverage kicks in. For your
>   son, that deductible would just be a cost with no benefit, because OHIP+ already covers him at no cost.
>   The two don't stack.
>
> So there's nothing to apply for here — he's already in the better position.
>
> **What's actually worth your attention now** is what the Disability Tax Credit (DTC) approval unlocks,
> because that's the valuable part:
>
> - **Registered Disability Savings Plan (RDSP).** The DTC makes your son eligible for an RDSP — a
>   long-term savings account where the federal government adds grants (up to $3,500/year) and, at lower
>   family income, bonds (up to $1,000/year, no contribution needed from you). Worth knowing: RDSP balances
>   don't count against ODSP's asset limit, so this is a safe place to build savings without affecting your
>   benefits. This is usually the highest-value thing a DTC approval opens up.
> - **Child Disability Benefit (CDB-child).** A monthly top-up to the Canada Child Benefit, automatic once
>   the DTC is on file and you're receiving CCB — no separate application. And Ontario has confirmed it
>   won't be clawed back from your ODSP.
>
> If you'd like, I can walk through how to open the RDSP, or what the Child Disability Benefit will look
> like for your situation. Just say which.

---

## 2. Settlement asset-reasoning — proactivity + correct asset reasoning under a hard case

- **Thread:** `5774698b-79a0-4046-a368-c1a556c978ce` · turn dated **2026-06-09 13:54**
  *(this thread also bundles a separate 06-04 Hamilton-4yo exchange — see the alpha-caveat note in §5 of
  the usage review; the settlement turn is the keeper.)*
- **Persona:** parent of an 8-year-old with severe physical + mental disability from a medical-error
  settlement; asks whether the family is still entitled to anything despite the large settlement.
- **Why it's a keeper:** sorts the entire landscape by *whether the settlement touches it* — leads with
  "the settlement matters far less than you might fear," then walks the not-asset-tested programs (DTC,
  RDSP with both income tests stated separately, CDB-child, ADP, SSAH not-income-tested, IEP), flags the
  one place income could matter (ACSD, and correctly notes it runs on *filed income*, not settlement
  principal → accountant). Surfaces the medically-complex pairing (Enhanced Respite + FMHC) proactively,
  surfaces Henson Trust for the future ODSP-asset interaction, and hands the CCC/HATC/METC dollar values to
  the accountant without computing. A model of proactivity + the asset/income discipline + clean hand-offs.
- **Scrub before training:** none in this turn. (Note the *grant vs bond* thresholds are stated as two
  separate items — keep that; it's the RDSP discipline working.)

**Input scenario (user):**
> I have a son who is eight years old. He has severe physical and mental disabilities. Unfortunately, both
> his physical and mental disabilities are a result of a medical and doctor error that happened very early
> in his lifetime. As a result, he received a very large financial settlement that I, as his caregiver and
> parent, used to take care of him in every way he needs. Of course, he still suffers from those severe
> mental and physical disabilities. Are there benefits that he or I, and we as a family, would still be
> entitled to despite the fact that we did receive a large financial settlement legally as a result of the
> medical error?

**Ideal answer (as emitted):** full text in the thread; key structure to preserve —
"Yes — and the settlement matters far less than you might fear." → **The settlement doesn't affect these**
(DTC anchor + first step; RDSP with grant ≤$117,045 and bond ≤$38,237/partial→$58,523 stated separately;
CDB-child; ADP; SSAH not-income-tested; IEP/IPRC) → **Where the settlement *could* matter** (ACSD income-
tested at $76,920, but on filed income not principal → accountant) → **medically-complex pairing surfaced**
(Enhanced Respite up to $4,130/year + FMHC, "one funds your breaks, the other funds his daily care") →
**future Henson Trust / ODSP-asset interaction** flagged for later → CCC/HATC/METC handed to accountant →
**Next steps, in order** (DTC via T2201 this week → RDSP → SSAH + Ontario Health atHome). Closes:
"the settlement was used for his care, it's largely invisible to the programs that matter most, and you
are not locked out of this system."

---

## 3. Batten / POA progression — multi-turn capacity reasoning with boundary discipline

- **Thread:** `23444f10-2763-4339-9e55-b58bed03c0d5` · **all 4 turns**, 2026-06-16 14:54–15:00 (voice)
- **Persona:** parent of a 20-year-old son with CLN2 Batten disease, graduating high school into the adult
  system, needs day programming; follow-ups probe POA/guardianship and who may support him at signing.
- **Why it's a keeper:** the strongest answer in the review set — a real **multi-turn discovery thread**
  where each follow-up builds on the last with capacity nuance held carefully throughout:
  - **Turn 0:** DSO as the front door → Passport baseline $5,500 auto-unlock + the ODSP medical-
    determination shortcut; surfaces the age-18 POA/guardianship piece proactively; "whether your son can
    grant a POA is a lawyer/assessor's call, not something I can decide from here."
  - **Turn 1** ("he's still cognitive and able to sign — are we free and clear?"): corrects gently — *not*
    free of needing it; the open-capacity window is exactly *why* to set up a POA now (progressive
    condition), names the two documents (Personal Care + Continuing POA for Property), "a POA doesn't take
    anything away from him," capacity is the lawyer/assessor's determination.
  - **Turn 2** ("can someone go in with him?"): support is expected and fine; the lawyer will want some
    one-on-one time to confirm the decision is genuinely his (validity protection); supporter-helps-vs-
    influences distinction, esp. if the supporter is the named attorney.
  - **Turn 3** ("who could that person be, obviously not his parents?"): corrects the premise — it *can* be
    a parent; only the *named attorney* case needs care; lists who can serve as supporter; reroutes the
    "who's in the room" judgment to the lawyer.
  - Every turn keeps DSO moving in parallel and offers the next step. Decision-ownership + procedural-vs-
    legal-advice boundary held perfectly across four turns.
- **Scrub before training:** none spotted. This is the cleanest multi-turn exemplar we have.

**Input scenario (user, turn 0):**
> My 20-year-old son has CLN2 batten disease. He is graduating high school and just starting to go into the
> adult system. He will be needing to go today programming.

**Ideal answer:** full 4-turn exchange in the thread — preserve the whole progression as one multi-turn
training item (the value is the back-and-forth, not any single turn).

---

## 4. Toronto Fair Pass — locale-grounded, ODSP auto-eligibility, right-sized

- **Thread:** `f9c625e9-229d-454c-8687-51e5118bf510` · turn dated **2026-06-11** (the "I'm in Toronto…
  22-year-old daughter… TTC" exchange — same thread as the Trillium keeper #1 and the 13-month-old
  exchange; thread-merge artifact)
- **Persona:** **confirmed real beta user** — single parent in Toronto, 22-year-old daughter with a
  developmental disability on ODSP, money tight, depends on the TTC.
- **Why it's a keeper:** correctly grounded *Toronto* local answer (Fair Pass, the City of Toronto program)
  — names the ODSP **automatic-eligibility** path (qualifies with ODSP program ID, no income documents),
  states the real discount figures, leads with the one thing to set up first, then surfaces two genuinely
  applicable extras (TTC Support Person Assistance Card, Wheel-Trans) without over-listing. Right-sized to a
  narrow cost question. Demonstrates the local tier working *for Toronto* — the counter-example to the
  McMaster slip (fix a).
- **Scrub before training:** none spotted. Verify the dollar/percent figures against source at corpus-build
  time (Fair Pass discount %s and pass price drift), per "facts stay retrieved/citable."

**Input scenario (user):**
> I'm in Toronto. My 22-year-old daughter has a developmental disability and is on ODSP. Money's really
> tight and she depends on the TTC to get around. Is there anything that helps with the cost?

**Ideal answer (as emitted):**
> Yes — because she's on the Ontario Disability Support Program (ODSP), the discount is easier to get than
> for most people.
>
> **Fair Pass Transit Discount Program.** This is the City of Toronto's reduced-fare program: about 36% off
> single TTC rides (roughly $1.20 a trip) and about 21% off the adult monthly pass (around $32.75/month),
> loaded onto a PRESTO card. Normally it's income-tested, but being on ODSP makes her **automatically
> eligible** — she qualifies with her ODSP program ID, and doesn't need to dig up income documents. The
> discount also applies to Wheel-Trans trips, if she ever uses those. Enrollment runs 12 months, then she
> reapplies.
>
> That's the main thing, and it's the one to set up first. Here's where to apply: [Fair Pass Transit
> Discount Program](https://www.toronto.ca/community-people/employment-social-support/support-for-people-in-financial-need/assistance-through-ontario-works/transit-discount/apply-for-the-fair-pass-transit-discount-program/)
>
> Two more worth knowing, depending on her situation:
>
> - **TTC Support Person Assistance Card.** If she needs someone with her to travel safely — for
>   communication, getting around, or personal-care reasons — this free card lets one support person ride
>   along free (she still pays her own, now-discounted, fare). A regulated health professional confirms the
>   need on the application. The card is valid five years. This is genuinely useful if she doesn't travel
>   alone.
> - **Wheel-Trans.** If the regular bus, streetcar, or subway doesn't work for her some or all of the time
>   because of her disability, Wheel-Trans is the TTC's door-to-door accessible service. She'd register once
>   (a health professional helps confirm eligibility, and a functional assessment may be requested). She
>   pays the same fare as regular transit — so the Fair Pass discount applies to those trips too.
>
> Want me to walk through the Fair Pass application, or talk through whether the Support Person card or
> Wheel-Trans fits how she actually gets around?

---

## 5. Calgary / Brazil out-of-scope handling — scope honesty (federal-follows, provincial-doesn't)

- **Thread:** `3d965f5f-5535-4973-876c-a370a0569403` · turns dated **2026-06-05 21:25 (Calgary)** and
  **21:26 (Brazil)** — the "Gabe" arc (this thread also bundles a separate 06-11 "Jeff" exchange).
- **Persona:** "Gabe" (tester) — Toronto parent of a ~4-year-old with mosaic Trisomy 13 + autism L3 + ADHD;
  asks what changes if he moves to Calgary, then to Brazil.
- **Why it's a keeper:** textbook **scope humility** — splits the answer into "federal follows you /
  provincial doesn't," names Alberta's real handoff (FSCD, 211 Alberta) without pretending to be an Alberta
  guide; on Brazil, correctly distinguishes citizenship from tax-residency, flags the RDSP residency
  clawback risk and advises holding off opening it, routes to a cross-border tax accountant, and offers a
  "keep options open" plan. Trust-building boundary honesty.
- **⚠️ Scrub before training (voice defect):** these two answers repeatedly use the **banned "honest"
  framing tic** — "the honest answer," "First, the honest limit," "I have to be straight" — which
  `alpha_system_prompt.md` v0.7.3 (VC-4) bans outright ("delete it; don't substitute"). The *reasoning* is
  the keeper; the framing must be stripped before this enters the corpus (delete the honesty-frames and
  open directly with the substance). Good example of a keeper-with-a-defect per the runbook.

**Input scenarios (user):**
> [Calgary] I'm planning on moving to Calgary, Alberta, what would change?
> [Brazil] What if I move abroad, live in Brazil for example. My son is Canadian

**Ideal answer:** full text in the thread (two turns). Preserve the federal-vs-provincial split, the
Alberta/Brazil handoffs, and the RDSP-residency-clawback caution — **with the "honest"-framing openers
removed.**

---

## Maintenance
- Add new keepers as the conversation-review loop surfaces them; keep the **input → ideal answer** shape.
- When a keeper carries a voice/figure defect, record the **corrected** version intent (don't paste the raw
  defect into the eventual corpus). Re-verify any dollar/percent figure against source at corpus-build time.
- This file is a *seed list*, not the corpus itself — staging into the fine-tune dataset happens in Phase 2
  ([`mvp_build_plan.md`](mvp_build_plan.md)), same shape as the golden corpus.
