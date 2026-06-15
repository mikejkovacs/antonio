# Research — ODSP gift / voluntary-payment exemption (and the asset side)

**Date:** 2026-06-15 · **Trigger:** the Pooran Law / CLTO estate deck flagged a $10k gift exemption +
segregated-fund exemption we couldn't find in Layer 1; also serves the **benefit-loss-anxiety** beta
theme (Sally & Mike W., Christine A., Leah B. — *"what can I accept without losing ODSP?"*).
**Source of truth used:** ODSP Income Support **Policy Directive 5.8 — Gifts and Voluntary Payments**
(ontario.ca), not the deck.

---

## The rule (authoritative, Directive 5.8)

**Capped exemption — the headline number:**
- **Gifts or voluntary payments for *any* purpose are exempt up to $10,000 in any 12-month period, *per
  member of the benefit unit*.**
- This $10,000 is the **maximum total from all sources** — gifts aggregate toward it. *Trust income
  counts toward the same $10k.* (Example from the directive: $10k from a trust + $10k from family →
  only $10k is exempt.)
- It **cannot be used to reduce earned income** of the recipient or a benefit-unit member.

**Unlimited exemptions (NO dollar cap) — the crucial nuance:**
- **Disability-related items & services** — assistive devices, health items, support services,
  accessibility home renovations, disability-related education/training — exempt with **no limit**.
- **Contributions to an RDSP or RESP** — exempt.
- **Toward a principal residence, an exempt vehicle, or first + last month's rent** to secure housing —
  fully exempt (with a 6–12 month asset exemption to complete the purchase).

**Why the nuance matters:** the scary headline ("only $10k/yr") is *bidirectional* — for
**disability-related** spending, an **RDSP**, or a **Henson Trust** (already modelled), there is
effectively **no cap**. So the honest answer to "can my parents give me money?" is: *yes — up to $10k/yr
for anything, and with no limit if it's directed to disability needs, an RDSP, or a properly-structured
trust.* That's exactly the reassurance the benefit-loss-anxiety families need.

## Is it in Layer 1? — No (confirmed gap)

Grep of `program_interactions.csv` finds the **$40k asset limit + exempt categories**, the **earnings
exemption ($1,000/mo then 75%)**, **RDSP exempt**, and **Henson Trust exempt** — but **no interaction
for the $10k gift/voluntary-payment income exemption** or its unlimited carve-outs. Real gap.

## Secondary item — segregated funds ≤ $100k (asset side, lighter)

The deck also cited a **segregated-fund ≤ $100,000** ODSP **asset** exemption. Our
`int_odsp_asset_limit_exempt_categories` lists RDSP / residence / vehicle / tools / prepaid funeral
≤$15k / Henson / "certain other trusts" but **not** segregated funds. This is a narrower, less-common
vehicle (an insurance investment with a named beneficiary). **Recommend a quick confirm against the
ODSP *assets* directive (4.x) before adding** — lower priority than the gift exemption. *(Not fully
researched here; flagged.)*

---

## Proposed Layer 1 addition (for owner go-ahead — NOT yet applied)

Add **one new `program_interactions` row** (and a possible second), since this is an
eligibility/treatment rule on ODSP, not a new program:

**Interaction A — the $10k gift/voluntary-payment income exemption**
- `interaction_id`: `int_odsp_gift_voluntary_payment_exemption`
- `name`: ODSP $10,000 gift / voluntary-payment income exemption
- `programs_involved`: ODSP (+ cross-ref Henson Trust, RDSP)
- `kind`: income-treatment / eligibility rule
- `trigger`: recipient receives a gift or voluntary payment
- `consequence`: exempt up to **$10,000 per benefit-unit member per 12 months** (aggregated across all
  sources incl. trust income; cannot reduce earned income). **Unlimited** if for disability-related
  items/services, RDSP/RESP contributions, or principal-residence / exempt-vehicle / first+last rent.
- `source_url`: the Directive 5.8 URL · `last_verified_date`: 2026-06-15 · `confidence`: high
- `notes`: directly answers the "can I accept money/an inheritance without losing ODSP?" question; the
  unlimited carve-outs are the reassurance; trust income shares the same $10k cap (ties to
  `int_henson_trust_exempt_from_odsp_assets`).

*(Optionally split the "unlimited carve-outs" into a second interaction if cleaner; one row with a
clear consequence is probably enough.)*

**Schema fit:** matches existing `program_interactions.csv` columns exactly — no schema change needed.
**Effort:** ~1 row, low. **Verification cadence:** ODSP directive review (per the freshness commitment).

**Recommendation:** proven correct and relevant; **worth adding.**
**✅ APPLIED 2026-06-15** (owner go-ahead): added `int_odsp_gift_voluntary_payment_exemption` and
`int_odsp_cash_value_assets_100k_exemption` (segregated-fund $100k combined cap — verified vs Directive
4.8) to `program_interactions.csv`; context artifacts + views regenerated and synced.

## Sources
- ODSP Income Support Policy Directive **5.8 — Gifts and Voluntary Payments**:
  https://www.ontario.ca/document/ontario-disability-support-program-policy-directives-income-support/58-gifts-and-voluntary
- ODSP eligibility overview:
  https://www.ontario.ca/page/ontario-disability-support-program-eligibility-income-support
