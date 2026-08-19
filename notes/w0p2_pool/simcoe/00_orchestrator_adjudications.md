# Simcoe W0P2 — orchestrator adjudications between finders

Where two finders reached different conclusions about the same thing, or where a finder's
disposition needs re-scoping before a build session can act on it. Each entry names both sources
and settles it, or says explicitly that it is unsettled.

---

## ADJ-01 — `homemaking_support`: finder 02 says FILLED, finder 03 says VERIFIED ABSENCE. **Both are right, and the grid's own tier assumption is what is wrong.**

**Finder 02 (community index)** found **ILS Simcoe County — Homemaking Program** and proposed SHIP,
with a clean disability route quoted from the agency's own eligibility list:
> *"To be eligible for Homemaking Services, you must meet the following requirements: **be an adult
> with a physical disability or 55 years of age or older**; receive services only within their
> personal living space, not live in a Retirement Home or Long Term Care Home; have a safe home
> environment as determined through an in home risk assessment; **live within the Barrie and Area
> region**."*
Cost *"Subsidized rate based on income."* Intake 705-817-8300. Service detail: light housekeeping,
laundry, meal prep, shopping; minimum 1-hour visit, **maximum 4 hours per month**, Mon–Fri 9–5;
personal care NOT included; client provides cleaning supplies. Record last updated **2026-05-12**.

**Finder 03 (CMSM)** proposed ABSENCE, with the method named and it is a good method: the
simcoe.ca WordPress REST API — which indexes full page and post **body** text — returned **zero**
hits for "homemaking" across all 466 pages and 667 posts; and the County's Social & Community
Services division page enumerates its departments exhaustively (*"Social Housing · Children's
Services · Homelessness Services · Ontario Works · Local Immigration Partnership"*) with homemaking
absent.

### The adjudication

**Neither finder is wrong. They answered two different questions, because the coverage grid assumes
an answer that does not hold in this area.** The grid lists `homemaking_support` at tier **`cmsm`**
— an assumption imported from areas where it IS a service-manager function (Toronto delivers
Homemakers and Nurses Services as a City programme, 416-392-8579). **In Simcoe it is not a municipal
function at all.** So:

- **Finder 03's finding stands, re-labelled:** not "Simcoe has no homemaking support" but **"the
  County of Simcoe does not deliver homemaking as a CMSM programme."** That is a true, useful,
  method-backed statement, and finder 03's own rationale already says exactly this. The word
  "absence" is what needs changing, not the finding.
- **Finder 02's finding fills the cell** — the service exists and has a quoted disability gate with
  no age floor on the disability route.
- **⚠ But it does NOT fill it county-wide, and this is the part a build session must not lose.**
  ILS's homemaking programme is scoped to *"the Barrie and Area region"*. For the other 17
  municipalities the honest answer is the provincial route — Ontario Health atHome, North Simcoe
  Muskoka or Central depending on which side of Highway 89 the family lives (see
  `00_corrections.md` ORCHESTRATOR-02 and -05).

**DISPOSITION: the cell is FILLED, with a geographic qualifier.** Ship the ILS row with its Barrie
and Area catchment stated plainly, plus the routing sentence for everyone else. Do **not** ship it
as a county-wide programme, and do **not** record the cell as an absence.

### Why this is worth more than the cell it settles

**A grid cell carries a tier, and the tier is a hypothesis about how the landscape is organised.**
When an area answers a cell at a different tier than the grid expects, the grid is what learns
something. Two consequences worth carrying out of this sweep:

1. **`scripts/audit_coverage_symmetry.py` flags a cell as undispositioned by comparing across areas
   — "filled in 4/6 areas · cmsm".** That comparison is exactly right as a prompt to go look, and
   exactly wrong as a description of what you should find. An area can legitimately answer at
   another tier, or not at all. **The symmetry audit generates questions, never expected answers**,
   and a finder briefed with "this is a cmsm cell" will hunt the CMSM and stop.
2. **This is the same shape as the Toronto lesson one layer up:** never use a municipality's own
   disability tag as a scope filter, because the City's own tool showed a caregiver a third of the
   benefits that applied to them. Here it is our own tag, on our own grid. **The instruction that
   survives both: read the landscape, not the label — including when the label is ours.**

**→ For the runbook, and flagged to the owner rather than acted on:** the grid's `tier` column
should be advisory in the finder brief, not a search instruction, and a cell answered at an
unexpected tier deserves its own recorded disposition rather than being forced into "filled" or
"absent".

---

## ADJ-02 — Barrie Property Tax Deferral: found INDEPENDENTLY by the orchestrator and finder 03

Not a conflict — a **confirmation**, and it is recorded because independent rediscovery is a
confidence signal and dedup is where that signal usually gets destroyed (the Toronto pool kept the
`modality` column for exactly this reason: 36 of its 198 candidates were found by two or more
modalities).

The orchestrator found it in a browser off the barrie.ca sitemap; finder 03 found it while sweeping
the property-tax silo from the CMSM side. **Same quoted eligibility sentence, transcribed
identically by both** — *"available to any property owner aged 65 or older and/or any individual who
is currently receiving benefits under the Ontario Disability Support Program"* — and the same annual
**August 31** deadline.

**Finder 03 adds what the orchestrator did not have: the page's own currency stamp, "Updated:
February 12, 2026."** Merge that into the record; it upgrades the currency evidence from "live
application route" to a dated page.

Same pattern, same page family: finder 03 also surfaced **Barrie Low-Income Household
Water/Wastewater Relief** (40% of the bill to a maximum $60 per billing cycle, annual application,
income-tested with a published table). **NO disability hook** — purely income-tested — so by the
standing rule it is routing knowledge, not a row. Recorded, not shipped.

---

## ADJ-03 — Orillia OWLS: found independently by the orchestrator and finder 03

Both surfaced the Orillia Wheelchair Limousine Service as an uncarried specialized-transit system.
The orchestrator has the full operational read (eligibility, booking line 705-327-0411, hours, the
support-person-free / companion-pays split, the TOK Transit operator) in
`00_orchestrator_browser.md` §5. Finder 03 named it from the CMSM side. **Merge into one record;
the orchestrator's is the fuller one.**

---

## ADJ-04 — the s.319 property-tax by-laws are UNRESOLVED, and both finders said so honestly

The orchestrator (from orillia.ca's tax page) and finder 03 (from simcoe.ca) independently reached
the same place: **Barrie's programme is in hand; the County of Simcoe's and Orillia's are not
found.** Finder 03 logged the reason precisely — Orillia's site search is JS-only, its sitemap is a
partial 183 URLs, and pre-relaunch `.aspx` URLs 404.

**Both correctly refused to call it an absence, and that refusal is the right call.** Municipal Act
s.319 obliges upper-tier and single-tier municipalities to pass a tax-relief by-law for low-income
seniors **and low-income persons with disabilities**. The County is upper-tier; Orillia is
single-tier. The programmes almost certainly exist and are simply not surfaced.

**DISPOSITION: UNRESOLVED, carried forward — not an absence, and not a hedge in a row.** The answer
we give a family in the 16 member municipalities or in Orillia must be *"the County/City runs one,
ask for it"*, never *"there is none"*. → phone ledger. Finder 05 (news/council) now owns the
council-report lane where a tax-policy by-law would surface.

---

## ADJ-05 — the sub-agent concurrency refusal is a MEASUREMENT, not an incident

**Both finder 02 and finder 03 had ALL FOUR of their sub-agent requests refused by a session-wide
concurrency limiter (20 max, shared across every area orchestrator running in parallel).** Neither
declined to delegate; both were blocked, and both said so explicitly, which is what makes this
usable.

**Named as unswept because of it, NOT as empty:**
- `centralhealthline.ca` (live, unswept) — and the county splits into two health regions, so the
  Central-side healthline is a real surface, not a duplicate.
- The South Georgian Bay OHT directory.
- The county A–Z and the Barrie/Orillia municipal sweeps from the index side.
- **The entire council staff-report lane on the CMSM side** — where finder 03 says the OW item-level
  caps, the domiciliary care per diem, the HPP allocation and the SCIF recipient list live. *(Now
  partly covered: finder 05 was launched into the news/council lane afterwards.)*

**Why this belongs in the dossier and not just here.** The runbook records that fan-out was 25% of
the Halton run's cost and that its yield was uneven but real. This sweep is the first to hit a hard
**ceiling** on it. So Simcoe's tool-call count and its convergence curve are both measured **under a
delegation cap the earlier areas did not have**, and a low number here means "bounded", not
"efficient" — the same caveat the Toronto dossier attaches to its ~800, for a different reason.
**Do not compare Simcoe's cost to Halton's 2,715 without this line attached.**
