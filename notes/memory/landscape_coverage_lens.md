---
name: landscape-coverage-lens
description: "How we describe what Antonio covers: a single benefit-structure axis (guaranteed entitlement -> allocated -> waitlisted), grounded in the data's acquisition_model field. The taxonomy is a LENS, not a filter — we keep and reason over ALL Layer 1 data."
metadata: 
  node_type: memory
  type: project
  originSessionId: 2486f328-9bbf-4965-83c3-e9191ea5710f
---

Resolved 2026-06-10 while building the B1 landscape framing artifact (`notes/landscape_framing.md`). This is the canonical way to describe **what Antonio covers**.

**The axis = one question: "once you qualify, do you actually get it?"** It maps directly onto the `acquisition_model` column in `data/programs.csv`:
- **Guaranteed entitlement** — meet the rules, you get it (ODSP, DTC, OHIP+). ~63 rows (`entitlement`).
- **Allocated** — you qualify but the budget is capped; assessed, given an amount if there's room, often less than asked (SSAH, full Passport).
- **Waitlisted** — you qualify and you're in line, but not enough spots; wait, sometimes years (Residential, OAP-Core). Allocated+waitlist ≈ the 15 `discretionary_allocation` rows; DSO is the one `gateway`.
- Passport is split into two rows (baseline=entitlement vs full=discretionary) — the modeler was already drawing this line.

**Why this axis and not "cash/benefit vs paid-service/program":** an overlay showed the cash-vs-service cut would wrongly exclude **43 core programs** (OHIP+, ADP, accessible parking, specialized transit, rec fee waivers) — it splits obviously-core things apart. The entitlement axis is also where Antonio's promise ("know exactly what you're entitled to") is *literally true*: knowing ≈ getting it. So: **focus to start = the entitlement end** (problem there is simply that families never hear about these); allocated/waitlist covered too, with the honest note that qualifying is only the first step there.

**THE LOAD-BEARING PRINCIPLE: the taxonomy is a LENS for humans to think clearly, NOT a filter or exclusion mechanism.** We keep ALL Layer 1 data and have Antonio reason over everything — including the "connective tissue" that is neither payment nor service: legal tools (Henson Trust, POA/guardianship), plans/processes (IEP/IPRC), and gateways (DSO). These are critical and must be reasoned over in a real answer. The real world is messier than any map; that's fine.

**Secondary lens (named, never a dividing line): "what kind of help is it?"** — a payment/credit/right vs a service at no cost (Wheel-Trans, ADP device, OHIP+ dental). Cuts across all three structures (e.g. ODSP is a payment, OHIP+ a service, both guaranteed entitlements).

**Legal / connective-tissue layer expanded (2026-06-15, from the Pooran/CLTO estate-deck assessment):** added **QDT**, **LBT**, and **Inheritance Trust** as `legal_mechanism` rows (each with "see a lawyer/tax advisor" framing; QDT is tax-only, not ODSP protection) joining Henson Trust + SDA(POA/Guardianship). Also added ODSP exemption interactions: the **$10k gift/voluntary-payment** income exemption (Directive 5.8; unlimited for disability needs/RDSP/housing), the **$100k combined cash-value/segregated-fund** asset exemption (Directive 4.8), and a `re_verification_trigger` for the **ODSP July 1 2026 +1.9%**. These serve the benefit-loss-anxiety beta theme + estate/continuity needs. Research: `notes/research/odsp_gift_exemption.md`, `notes/research/trust_vehicles.md`.

Relates to [[v1-population-bounds]], [[disability-relevance-inclusion-rule]], [[positioning-doc]], [[benefit-gap-individual-framing]]. The forward path (Layer 1 -> Layer 2) is in `notes/landscape_framing.md` "Where this is going" + [[antonio-wedge-and-longterm-roadmap]].
