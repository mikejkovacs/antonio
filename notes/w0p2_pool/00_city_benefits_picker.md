# The City's OWN benefit enumeration — read in a browser 2026-08-18 (orchestrator's serialized pass)

Source: `toronto.ca/community-people/employment-social-support/financial-social-support-for-me/programs-benefits/`
(Human Services Integration benefits picker; listings render client-side, so this is invisible to a
fetch-only agent — finder 01 flagged it as the highest-value NEEDS BROWSER item and it was.)

**41 programs enumerated by the City itself.** This is the closest thing to an authoritative
cross-check of our Toronto row set that exists.

## ⚠ THE FINDING THAT MATTERS MOST: the City's own disability filter under-reports its own
## disability benefits — 6 of 41.

Ticking **"People with a Disability"** returns exactly six: Medical Supplies & Devices Coverage ·
Medication Coverage · ODSP · OW Guide Dog Benefit · OW Health-Related Supports and Services from
Other Sources · OW Medical Items, Devices & Supplies Coverage.

It EXCLUDES, among others: **Fair Pass** (which has an explicit ODSP stream), the **Hardship Fund**
(medically-related items for people not on OW/ODSP), **Special Diet Allowance** (additional food
cost for specific medical conditions), **Medical Transportation**, **Property Tax/Water relief**
(which has a disability eligibility route), and the **Welcome Policy**.

Two consequences, and the second is the important one:
1. **Never use a municipality's own disability tag as the scope filter.** It is a curation, and a
   thin one. Our disability-relevance rule has to be applied to the eligibility prose, exactly as
   the runbook already says for program TITLES — this is the same trap one layer up.
2. It is direct evidence for the thing this product exists to do. A caregiver using the City's own
   tool, correctly, is shown 6 of the ~15 City benefits that actually apply to them.

## The 41, with our coverage marked

HAVE (7): Fair Pass · Hardship Fund · OW Housing Stabilization Fund · OW Medical Items Devices &
Supplies (our `prog_toronto_tess_medical_items`) · Property Tax, Water & Solid Waste Relief ·
Rent-Geared-to-Income (our Access to Housing row) · Toronto Rent Bank · Welcome Policy.

CANDIDATES with a disability hook, none of which we carry:
- **OW Guide Dog Benefit** — guide dogs and service animals. City-tagged Disability.
- **OW Special Diet Allowance** — additional food cost for specific medical conditions.
- **OW Medical Transportation Benefit** — transport to medical appointments.
- **Dental and Dentures Coverage for Adults** (and the OW-specific variant) — emergency dental
  and dentures. NB distinct from `prog_toronto_public_health_dental`, which is the TPH clinic row.
- **Eyeglasses Coverage** (and the OW variant) — eyeglasses and eye exams.
- **Medication Coverage** (and the OW variant).
- **OW Health-Related Supports and Services from Other Sources** — ambulance fees, children's
  dental, eye exams, physiotherapy. City-tagged as disability-relevant.
- **OW Extended Health Benefit** — health coverage when leaving OW (the working-transition trap).
- **Funeral and Burial Coverage** — Halton ships the equivalent (`prog_halton_funeral_burial`), so
  this is a symmetry gap.
- **Temporary Care Assistance** — costs while caring for someone else's child (kinship care).

OUT (no disability hook): Child Care Fee Subsidy · Emergency Assistance · Emergency Energy Fund ·
Homeless Help · OW Assistance · OW Advanced Age (65+) · OW Child Care Start-Up · OW Energy and
Water Conservation · OW Home Safety Costs · OW LEAP · OW Newborn Child Allowance · OW OEEAAB ·
OW Pregnancy/Breast-feeding · OW Transportation Benefit · OW Transition Child Benefit ·
Rent Reduction · Subsidized Housing & Housing Benefits.
CLOSED: Air Conditioner Assistance ("Applications … are closed" — and seniors/pregnant/infants only).

## Operational facts worth carrying
**Human Services Integration** is the single front door for all of the above:
**416-338-8888**, Mon–Fri 08:30–16:30. In-person is limited and rotates by day and site:
Tuesdays 09:00–16:00 Scarborough Civic Centre, 150 Borough Drive, M1P 4N7 ·
Wednesdays 09:00–16:00 Regent Park Community Centre, 402 Shuter Street, M5A 1X6 ·
Thursdays 09:00–16:00 Keele Community Hub, 1652 Keele St, M6M 3W3.

## For the verifier
The picker gives names and categories, not eligibility. Each candidate above still needs its own
source for the eligibility prose, the amount and the route — the City's OW benefit pages, which
finder 03 (CMSM) is sweeping. Do not ship any of these off the picker alone.
