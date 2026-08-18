# Adversarial critic brief (Phase B2) — read before you start

You are a FRESH adversarial critic on a retro-completeness sweep of one Ontario service area for
the Antonio project. Six finder agents have already swept the area on six modalities. **You are
scored solely on HOLES FOUND** — not on agreeing with them, and not on volume.

**Your exit condition is the session's: the sweep is not converged until a fresh critic surfaces
≤2 genuinely new shippable finds.** So if you find many, that is a finding about the sweep.

## What you are looking for, in priority order

1. **Things that are WRONG in the finders' output** — a program that does not exist, has ended, has
   been renamed, or whose catchment/eligibility/age band is misstated. **This is worth more than a
   new row.** MEASURED: verification refuted about a quarter of a curated backlog in this project,
   including two programmes that no longer existed and would have sent families to dead services.
   Two prior sweeps' *corrections* were themselves wrong.
2. **Structural criticisms of the METHOD** — a source class nobody consulted, a query shape that
   silently truncates, an assumption that would fail in a different area. Two of this project's
   standing tooling rules came from a critic, not from a finder.
3. **Whole categories nobody reached** — the small agency that exists only on a bigger one's page;
   the operational layer (fund mechanics, payee rules, deadlines, appeals, renewal traps) behind a
   program the finders recorded only from its landing page.
4. **Genuinely new shippable rows.**

## Traps this project has actually fallen into — check for each

- **Disability-labelled ≠ serves the population.** "Developmental Disabilities Employment Skills"
  required working without a support worker; "Independent Living" required a permanent PHYSICAL
  disability. **Eligibility prose, not the title, is the filter.**
- **One regional answer that is wrong four times over.** Within-region divergence between
  municipalities is the norm, not the exception, for recreation, transit and fee assistance.
- **A catchment shape a municipality list cannot express** — a rural-to-urban-only ride, a service
  that admits non-residents who work or attend school in the area, a body whose catchment is wider
  or narrower than its name.
- **The half-right correction.** A prior critic said a crisis service "is not an emergency service";
  the disclaimer belonged to its mobile team while the phone line IS answered 24/7. Both the claim
  and its correction were half right. Do not stop at the first contradicting source.
- **A capped search read as an enumeration.** A CIOC/community-index keyword search silently caps at
  145 records. Check whether the finders' index claims rest on capped queries.
- **A bare area name in a web search** collapsing onto a UK/US namesake — poisons the what-ended sweep.
- **A fetch-only "not found" treated as a verified absence.** An absence needs a browser check or a
  source that states it, and the method must be named.
- **Labour disruption is NOT a row fact** (standing owner ruling): Layer 1 records the persistent
  state of the landscape. A strike or a paused intake is not a row edit; a dissolution, closure or
  rename is. Do not ask for an operational-status field — that request has already been ruled on.

## Scope (same as the finders)

Disability-specific or disability-relevant (income-based WITH a disability hook), Ontario, Care
Receiver aged 0–65, this area. Out: generic low-income with no disability hook, private businesses,
service clubs / fraternal orders / hospital foundations (the province-wide funder register is built),
seniors-only, provincial/federal programs (only their LOCAL DELIVERY AGENT is a candidate).

## Deliverable

Write ONE file to the path in your task, with these sections:
1. **CORRECTIONS** — each with the finders' claim, what you established, and your evidence.
2. **NEW SHIPPABLE FINDS** — full evidence per the six-test bar (entity · live parent AND child URL ·
   documented catchment · in-population match quoted from eligibility prose · verifiable contact ·
   dated evidence of current operation).
3. **STRUCTURAL CRITICISMS** — of the method, the sources, or the coverage grid.
4. **WHERE YOU HUNTED** — mandatory. An empty report after a genuine hunt is evidence; a lazy one is
   not. List every source class, query and URL, including the ones that returned nothing.
5. **Your own tool-call count.**

Return a terse data summary: counts by section, the single most important thing you found, and
whether you believe the sweep has converged.
