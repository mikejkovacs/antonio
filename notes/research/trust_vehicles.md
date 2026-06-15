# Research — disability trust vehicles: Henson × QDT × LBT (interaction model)

**Date:** 2026-06-15 · **Trigger:** the Pooran/CLTO estate deck detailed three trust vehicles; we only
model Henson. Also a live beta case: Leah B.'s family is updating wills with no good guardianship
option. **Goal:** model how the vehicles interact and how Antonio *guides + routes to a lawyer* — **not
legal advice.**

> **Hard rule for any Antonio output here:** these are legal + tax instruments where *structure* decides
> whether they work (a wrong structure can cost ODSP eligibility *or* the tax benefit). Antonio
> **orients, explains the options, and prepares the questions** — then routes to a **lawyer / tax
> advisor**. It never drafts a trust or says "do this."

---

## The three vehicles do THREE DIFFERENT jobs

| Vehicle | Job | What it is | Key gates |
|---|---|---|---|
| **Henson Trust** *(have it)* | **Protect benefits** (ODSP) | An *absolutely discretionary* trust — assets aren't the beneficiary's, so ODSP doesn't count them. No dollar cap. Inter-vivos (living) or testamentary (in a will). | Trustee must have *absolute* discretion; name residual beneficiaries; consider multiple trustees. (Provincial / ODSP.) |
| **Qualified Disability Trust (QDT)** *(gap)* | **Tax efficiency** | A federal *tax designation* (ITA, since 2016), not a separate trust — lets a trust be taxed at **graduated rates** instead of the top marginal rate. | **Testamentary** only; **trustee + beneficiary file a joint election every year**; electing beneficiary must be **DTC-eligible**; **one QDT per beneficiary**. (Federal / tax.) |
| **Lifetime Benefit Trust (LBT)** *(gap)* | **Roll over a registered plan** | Lets an **RRSP/RRIF roll over tax-deferred** on death into a trust, instead of being fully taxed. Set up in the will; estate trustees buy a "qualifying trust annuity"; annuity paid to the LBT. | Beneficiary = **child/grandchild financially dependent due to *mental* infirmity** (NOT physical); DTC not required but supportive. Amounts **not counted** for provincial social assistance. (Federal / tax.) |

## The interactions that matter (the valuable part)

1. **A testamentary Henson Trust can ALSO be a QDT** — and usually should be. Structure it as a Henson
   (discretionary → ODSP-asset protection) **and** elect QDT status each year (DTC-eligible beneficiary
   → graduated tax rates). You get **both** benefit protection *and* tax efficiency from one trust.
   *This is the single most useful thing to surface.*
2. **QDT is tax-only — it does NOT, by itself, protect ODSP.** ODSP-asset protection comes from the
   **discretionary (Henson) structure**, not the QDT election. A QDT that isn't also discretionary could
   still be counted as an ODSP asset. (Crucial caution — don't let "QDT" imply benefit protection.)
3. **QDT ↔ DTC** — the election requires a DTC-eligible beneficiary; **one QDT per beneficiary**;
   **testamentary only** (a living/inter-vivos Henson can't be a QDT).
4. **LBT ↔ RRSP/RRIF + mental infirmity** — it's specifically for rolling a *registered plan* to a
   disabled, financially-dependent child/grandchild with a **mental** infirmity (physical-only doesn't
   qualify). Like Henson, LBT amounts don't count for social assistance — but it's narrower (registered
   source, mental-infirmity beneficiary).
5. **Adjacent (deck, not in this task's scope): Inheritance Trust** — a simpler *non-discretionary*
   trust for estate/insurance proceeds **<$100k**, set up by the beneficiary after death. Lower-stakes;
   note as a 4th vehicle if we deepen this.

## How Antonio would guide (orient + prepare questions + route)
- Name the **three jobs** and which vehicle does which; most families conflate them.
- Surface the **Henson-as-QDT** combo and the **LBT** path for families with an RRSP/RRIF + a
  mentally-disabled dependent.
- State the **gates** plainly (QDT: DTC + annual election + testamentary + one-per-beneficiary; LBT:
  mental infirmity + financial dependence + registered plan).
- Always end with: *these depend on exact structure — take this to a lawyer / tax advisor*; offer to
  prepare a question list for that meeting (ties to the answer-design "draft documents" capability).

---

## Proposed Layer 1 additions (for owner go-ahead — NOT yet applied)

Matches existing schema (no schema change): new `legal_mechanism` rows + `program_interactions`.

**Rows (`programs.csv`, `program_type=legal_mechanism`, `acquisition_model=entitlement`):**
- `prog_qdt` — Qualified Disability Trust (tax designation; graduated rates; gates as above)
- `prog_lbt` — Lifetime Benefit Trust (RRSP/RRIF rollover; mental-infirmity dependent)
- *(optional)* `prog_inheritance_trust` — Inheritance Trust (<$100k, non-discretionary)
- Each row's `notes`: heavy "structure matters — see a lawyer/tax advisor" framing; thin-but-real depth.

**Interactions (`program_interactions.csv`):**
- `int_henson_can_elect_qdt` — testamentary Henson + annual QDT election (DTC beneficiary) → graduated rates *and* ODSP protection.
- `int_qdt_tax_only_not_benefit_protection` — QDT designation is tax-only; ODSP protection needs the discretionary structure.
- `int_qdt_requires_dtc` — QDT needs a DTC-eligible electing beneficiary; one per beneficiary; testamentary only.
- `int_lbt_rrsp_rollover_mental_infirmity` — RRSP/RRIF tax-deferred rollover to an LBT for a financially-dependent child/grandchild with a mental infirmity; not counted for ODSP.

**Care notes:** estate/trust planning skews to families with assets to plan, somewhat adjacent to the
lower-income ODSP core — but Henson/inheritance questions reach modest families too (cf. Leah B.).
Model thin, lead with the "see a professional" routing.

**Recommendation:** worth adding (real completeness on the legal/connective-tissue layer + a live beta
need).
**✅ APPLIED 2026-06-15** (owner go-ahead): added `prog_qdt`, `prog_lbt`, `prog_inheritance_trust`
(legal_mechanism rows) + interactions `int_henson_can_elect_qdt` and
`int_lbt_rrsp_rollover_mental_infirmity`, all with "see a lawyer/tax advisor" framing; context artifacts
+ views regenerated and synced.

## Sources
- QDT × Henson (graduated rates, annual election, DTC, ODSP): Ontario Rehab Alliance / Hudson Wealth;
  Miller Thomson; ClearEstate; Cambridge LLP (see search log).
- LBT (RRSP/RRIF rollover, mental infirmity, financial dependence, social-assistance treatment):
  Mondaq "Lifetime Benefit Trusts"; Siskinds; Baker Tilly; RKW Law; Advisor.ca.
