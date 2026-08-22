# Coverage gap: the RGI additional-bedroom entitlement is in ZERO of 508 programs

Found 2026-08-21 while checking the coverage grid for a missing 29th cell.

## The gap

`grep` across `data/programs.csv` for an additional/medical bedroom in rent-geared-to-income
housing returns **0 of 508 programs**, across **all six covered areas**. Nothing in Layer 1
tells a family this exists.

## What it is, with current authority

**Housing Services Act, 2011 s. 43** and **O. Reg. 367/11 s. 42** require every service manager
to establish local occupancy standards, and require those standards to permit a **larger unit
where reasonably necessary because of a disability or medical condition** of a household member.

Kingston's directive H-16-03 (cited here as a worked example of a *current* one, and quoting its
own words) allows an additional bedroom where a member "has a disability or medical condition
that makes it reasonably necessary to have a larger unit", where the condition is "permanent or
is expected to continue for an indefinite period of time". Medical equipment such as a scooter
can qualify on storage grounds; exercise equipment explicitly does not. Evidence is a
"Verification of Disability or Medical Condition form … completed by a qualified Health Care
Professional", and there is residual discretion for circumstances the list does not name.

## Why this is worth a row and a grid cell rather than a footnote

**The entitlement is REQUEST-ONLY.** The household must ask; nothing grants it automatically. An
extra bedroom is worth a large amount of money and, for a family storing a wheelchair or hosting
an overnight attendant, it is the difference between a workable home and an impossible one — and
it is invisible unless someone tells you to ask. That is the definitional case for this product:
**surfacing the unasked**, not answering what was asked.

And it **varies by service manager**, because the HSA makes the standard local. So it is a grid
cell — a question whose answer differs per area — not a single province-wide sentence.

## ⚠ A currency trap I walked into, recorded because it is the recurring one

My first "first-party confirmation" was `london.ca`'s *Guide to Rent-Geared-to-Income
Assistance*, still hosted on the City of London's site. It is a **Ministry of Municipal Affairs &
Housing guide built on the Social Housing Reform Act, 2000 and O. Reg. 298/01** — 421 citations
to a **repealed** regulation, and it dates to ~2007. It reads exactly like current policy and its
prescriptive list of qualifying grounds (separate bedrooms for spouses, equipment storage, a
non-household attendant) is **no longer the provincial rule**: the HSA replaced that list with a
duty on each service manager to set its own standard, with a grandfathering clause for
households already granted a bedroom under the old law.

**A document being first-party, detailed, and hosted by the right municipality says nothing about
whether it is in force.** Check the ACT it is built on before quoting it. This is the same class
as the public-accounts overclaim (method item 63) — a strong instrument for what *was* true.

## What still has to be done

- **Per service manager, first-party**: the local occupancy standard for each of the 11 areas
  (6 covered + 5 W1). Kingston is not one of them and is cited only for the framework. **Do not
  generalise Kingston's rules to anywhere.** The variation is the whole point of the cell.
- **Decide the shape**: a `programs` row per service manager, or one core row for the statutory
  duty plus per-area rows for local rules. The statutory duty is province-wide → core; the
  qualifying grounds and evidence form are local → slices.
- **Scope check**: this touches the six ALREADY-COVERED areas, so it is wider than W1. It is
  recorded here rather than actioned, and it is the owner's call whether it rides this wave's
  gate or gets its own.

## The second cell candidate, from the same check

The grid has **no child-care fee subsidy cell at all**, though `prog_child_care_fee_subsidy` is
carried and York additionally carries an exceptional-circumstances route
(`prog_york_child_care_fee_subsidy`). Fee subsidy is a CMSM-delivered, high-dollar program whose
access route for a **disabled parent** (as distinct from a disabled child) varies locally. That
is a second candidate cell, on the same reasoning.
