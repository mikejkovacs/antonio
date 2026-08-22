# Layer 1 defect: the Guide Dog Benefit is provincial and we carry it as municipal

Found by Niagara's pass-2 finder, verified first-party 2026-08-21. **This is wrong for all six
covered areas today**, not a W1 gap.

## What we carry

| row | jurisdiction | tier | serves |
|---|---|---|---|
| `prog_toronto_guide_dog_benefit` — "Guide Dog Benefit (Toronto Ontario Works)" | `local_on` | city | Toronto |
| `prog_york_ow_unpublished_mandatory_benefits` — "…benefits York does not publish — guide dog, medical transportation…" | `local_on` | region | York's 9 municipalities |

**Nothing for ODSP at all**, and nothing for Hamilton, Peel, Halton, Toronto-beyond-that-row or
Simcoe. A family on ODSP with a certified guide dog — the single most likely person to hold one —
gets nothing from Layer 1 anywhere in the province.

## What is actually true, quoted from the province's own directives

**Ontario Works** — *Policy directive 7.7, Other Benefits*, citing **section 59 of Regulation
134/98**, listed as **MANDATORY**:

> "Each member of the benefit unit who, due to a disability, has a specially trained dog
> certified for use as a guide, hearing or service dog by an accredited training facility is
> eligible for an amount of $84 per month to assist with the costs for the routine care of the
> dog."

**ODSP** — *Policy directive 9.9, Guide Dog Benefit*, legislative authority **section 44(1)5 of
the ODSP Regulation** (O. Reg. 222/98), **$84 per month**, payable to:

> "Each member of the benefit unit who has a specially trained dog certified for use as a guide,
> hearing or service dog"

with "verification of certification from an accredited training facility" required — a certificate
from a designated facility, or a registration card from Ontario's Ministry of the Attorney General.

## Why the current model is wrong, precisely

The entitlement is **set in provincial regulation and is mandatory**; only the *delivery* is
local (CMSM, DSSAB, or First Nation OW Administrator). Modelling it as a `local_on` row makes
three things false at once:

1. **It is invisible outside two areas.** Ten of the twelve municipalities the project will serve
   after W1 have no row for a benefit their residents are legally entitled to.
2. **It reads as a municipal discretionary program** — the class where "your city might offer
   this" is the right frame. Here the right frame is "**you are entitled to this; your local
   office administers it**", which is a completely different thing to tell a caregiver.
3. **It misses the per-member rule.** Both directives say *each member of the benefit unit*, so a
   household with two certified dogs is entitled to two payments. A municipal row phrased around
   "the recipient" loses that.

It is also a strong candidate for the proactivity case: it is a fixed, knowable, mandatory
entitlement that a family will not think to ask about, and York's own row records that the region
**does not publish it**.

## The fix (prepared, not yet applied)

- **Author two `provincial_on` rows in core**: the OW guide dog benefit (O. Reg. 134/98 s.59) and
  the ODSP guide dog benefit (O. Reg. 222/98 s.44(1)5). $84/month each, per member of the benefit
  unit, mandatory, verification-of-certification gated.
- **Re-scope the two existing rows.** They should not restate the entitlement. Toronto's and
  York's genuine local content is the *delivery* fact — how you actually claim it there, and in
  York's case that the region does not publish it, which is a real and useful local finding.
- **Check the same class.** York's row bundles "guide dog, medical transportation…" — the other
  mandatory OW benefits in directive 7.7 deserve the same audit. If one province-wide mandatory
  benefit was modelled municipally, the others in the same list probably were too.

**Gate:** new core rows are a served change → **full gate**. Batch into the wave's single deploy.

**Sequencing:** deliberately NOT applied while the five area critics are running — they `grep`
`data/` to check what the repo already carries, and changing it under them would make their
findings unreproducible.

---

## The wider audit — and a correction to my own first pass

The obvious follow-up: if ONE province-wide mandatory benefit was modelled municipally, were its
siblings? Ontario Works directive 7.1 lists **fourteen mandatory benefits**. Audited against
`data/programs.csv`:

| mandatory OW benefit | prov | local | fed | verdict |
|---|---:|---:|---:|---|
| prescription drug coverage | 3 | 2 | 0 | OK |
| dental (children / First Nations) | 3 | 20 | 3 | OK |
| diabetic / surgical supplies / dressings | 1 | 2 | 0 | OK |
| medical transportation ≥ $15 | 1 | 7 | 0 | OK |
| ADP consumer contribution | 5 | 14 | 0 | OK |
| mobility device batteries / repairs | 1 | 7 | 0 | OK |
| routine eye exam (20–64) | 1 | 3 | 0 | OK |
| vision care (dependent children) | 0 | 7 | 0 | ⚠ local only — **lead** |
| extended health benefits | 0 | 4 | 0 | ⚠ local only — **lead** |
| **Guide Dog Benefit** | **0** | **3** | **0** | ⚠ **confirmed defect** |
| Transition Child Benefit | 0 | 0 | 0 | ⚠ no row — **lead** |

### ⚠ My first run of this audit said ELEVEN of fourteen were wrong. It was wrong.

The first pass matched benefit names against each row's `name` and `description` and reported
that diabetic supplies, medical transportation, mobility-device repairs and routine eye exams had
**no row at all**. They do. All four are carried by **`prog_mandatory_special_necessities`** — a
correctly-modelled `provincial_on` row whose summary reads:

> "…covers four kinds of ongoing medical costs: travel to recurring treatment (when it reaches
> $15+ a month), diabetic supplies, surgical and dressing supplies, and incontinence supplies.
> Because it's mandatory, the office must pay it once an approved health professional confirms
> the need."

**The audit was searching for the province's NAMES for things, and Layer 1 files them under the
PROGRAM that delivers them.** That is not a modelling error — it is arguably better modelling,
because Mandatory Special Necessities is what a caseworker and a form actually call it. But it
means any name-based coverage audit of this data will systematically under-report, and will do so
most for exactly the benefits that are bundled — the ones a family is least likely to know about.

**Rule that follows: a coverage audit keyed on an external source's vocabulary measures the
vocabulary gap, not the coverage gap.** Check what the delivering program covers before calling
anything missing. Had this gone out as measured, it would have sent a wave chasing seven
non-existent holes.

### What survives verification

**One confirmed defect** — the Guide Dog Benefit, verified against both directives above, with
nothing for ODSP anywhere.

**Three leads, not findings.** Vision care and extended health benefits may legitimately be local
(adult vision care *is* discretionary and local; "extended health on leaving OW" has real
municipal delivery variation). The Transition Child Benefit genuinely has no row and is income
support rather than a disability benefit — an in-scope question, not an obvious defect. **None of
the three should be acted on without the same both-directives check the guide dog benefit got.**
