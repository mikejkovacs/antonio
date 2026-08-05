# Layer 1 Census — charity / non-cash / companion-access category (targeted sweep)

**Status:** 2026-08-05. A *targeted* `layer1-census` sweep triggered by the Access 2 Card add — the discovery
that we systematically under-cover **charity-run, non-cash, recreation / quality-of-life / companion-access,
disability-specific programs that don't appear on government benefit maps.** This sweep works down that one
category; it is **not** the full multi-category conviction census. Output is a **gap list for review** — nothing
added (new program rows are golden-gated → each in-scope candidate goes through `layer1-program-deepdive` in an
owner-approved batch).

Sources triangulated: our own `programs.csv` inventory; web enumeration + spot-verification against org sites
and independent aggregator maps (childrensupportsolutions.com "sources of funding", mobilitybasics.ca/onfund
"Ontario Medical Equipment Funding Sources", HSR/Hamilton, Easter Seals Ontario, CELA, ontarioparks.ca,
ontario.ca fishing).

---

## What we already cover well (so the gap is narrow)

At the **municipal** level coverage is strong: recreation fee-assistance across every onboarded area, specialized
transit everywhere, and **two transit support-person cards (TTC, YRT)**. Access 2 now covers the national
attraction-companion card. So the gap is **not** municipal recreation — it's two narrower bands plus a thin
quality-of-life tail.

## The gap list (confirmed candidates, prioritized)

### Band B — companion / support-person schemes we cover unevenly *(highest priority: direct parallels to rows we already carry, in areas we already cover)*
| Candidate | Why it's a gap | Scope | Confidence |
|---|---|---|---|
| **HSR Support Person ID card (Hamilton)** | We carry the TTC + YRT support-person cards but **not HSR's — in an onboarded area.** Confirmed: support person rides free. | IN | verified |
| **MiWay / Halton (Burlington·Oakville·Milton) / Simcoe transit support-person designations** | Most Ontario transit gives a support person free travel; we have it for 2 of ~6 covered systems. Likely a systematic set of small gaps. | IN (verify each) | high (pattern), unverified per-system |
| **Ontario Parks disability day-use discount** | Confirmed: day-use fee discount for residents with a CNIB card or Accessible Parking Permit. Provincial recreation access; **reuses the APP we already model** (multi-hop). | IN | verified |

### Band A — provincial/national disability-charity funding *(highest *value*: real dollars, unlike Access 2)*
| Candidate | What it funds | Scope | Confidence |
|---|---|---|---|
| **Easter Seals Ontario — Equipment Funding** | Up to **$3,000/child/yr** for assistive devices / therapeutic equipment; kids/youth with physical disabilities. We only reference the Easter Seals *Incontinence* grant. | IN | verified |
| **President's Choice Children's Charity** | Mobility equipment, accessibility mods, therapy; diagnosed physical/developmental disability, ≤18, household income ≤ $70k. | IN | verified |
| **Jennifer Ashleigh Children's Charity** | Uncovered costs for seriously ill / permanently disabled kids ≤21, Ontario residents. | IN | verified |
| **Variety Ontario (Variety – The Children's Charity)** | Equipment grants + accessible recreation for disabled kids. | IN (verify) | med |
| **Sunshine Foundation of Canada** | "Dream" fulfilment / experiences for kids with disabilities. | IN (verify; quality-of-life) | med |
| *(aggregator tail)* | childrensupportsolutions + mobilitybasics/onfund enumerate ~a dozen more disease-specific + regional charities — mine systematically in a fuller pass. | mixed | — |

### Band C — non-cash quality-of-life services & exemptions *(lower value, cheap to add; some reuse credentials we model)*
| Candidate | What it is | Scope | Confidence |
|---|---|---|---|
| **CELA / CNIB accessible library** | Free accessible reading (audio/braille/e-text) for anyone in Canada with a learning/visual/physical disability, via Ontario public libraries; funded by Ontario. | IN | verified |
| **Ontario fishing-licence disability exemption** | Fish without a licence/Outdoors Card if you carry a CNIB card or Accessible Parking Permit (AODA). **Reuses the APP** (multi-hop). | IN (modest) | verified |
| **Special Olympics Ontario** | Sport/recreation for people with an intellectual disability. | IN (verify) | med |
| **NNELS** | National Network for Equitable Library Service — accessible reading (adjacent to CELA). | maybe (dedupe vs CELA) | med |

**Out / routing-knowledge only:** venue-specific accessibility pages (Niagara Parks, etc.) → routing, not rows.

---

## The lesson (why this category was missed) + the fuller fix

Confirmed the blind spot from the Access 2 write-up: our census triangulated against **government** program maps;
this category is **charity-run and non-cash**, so it appeared on none of them. Two structural fixes:
1. **Add the right independent maps to the census sources** — the family-facing *funding aggregators*
   (childrensupportsolutions, mobilitybasics/onfund, disease-org resource lists) that DO enumerate this category.
2. **A recurring multi-hop worth encoding:** the **Accessible Parking Permit** and the **CNIB card** are
   *credentials* that unlock several of these (Ontario Parks discount, fishing exemption, library, Access 2's CNIB
   substitution). We already model the APP — surfacing "what your APP/CNIB card also gets you" is a proactivity win.

## Recommended deep-dive order (each gated)
1. **HSR + the other covered-area transit support-person cards** (Band B) — smallest, most obviously-owed, in areas we cover.
2. **Easter Seals Ontario Equipment Funding + President's Choice + Jennifer Ashleigh** (Band A) — highest real dollar value.
3. **Ontario Parks discount + fishing exemption + CELA library** (Bands B/C) — cheap, credential-reuse, quality-of-life.
4. Verify + triage the aggregator tail (Variety, Sunshine, Special Olympics, disease-org charities) in a fuller pass.
