# thespec.com — the named hole in modality 05, closed by the orchestrator

Finder 05 recorded this as **"a known, named hole — not a converged absence"**: the Hamilton
Spectator is the city's paper of record, and both fetch routes plus the WebSearch API are blocked for
it. It asked for a browser sweep. Done here, 2026-08-19, in the in-app browser pane.

**Result: reachable, and the sweep is now converged on this source — but the finding is mostly a
negative one about the source itself.**

---

## 1. Access
`https://www.thespec.com/` loads normally in a real browser. Once one page is open, same-origin
`fetch()` from the page context retrieves search pages and article bodies at **HTTP 200**, including
articles marked "free access". No bot check was encountered and none was bypassed.

## 2. ⚠ The structural finding — thespec.com's search is NETWORK-WIDE, not Hamilton-scoped
`GET /search/?q=<terms>&s=start_time&sd=desc` returns results **from the whole Torstar/Metroland
network plus newswire copy**, not from the Spectator's own Hamilton reporting.

Measured, on eight queries run through the site's own search:
| query | what came back |
|---|---|
| `DARTS` | NFL quarterback Jaxson **Dart**, a Wallabies rugby match, "Fall fairs and festivals" |
| `accessible transit` | Jasper wildfire utility repairs, a Lethbridge dialysis unit, St. Thomas council, an OTCQX listing |
| `autism` | Trump FDA and vaccine stories, a Cambridge University obituary, Aurora road tennis |
| `respite` | Belgian wildfires, Serbian wildfires, an Indiana Fever game, "A vacation in your own backyard" |
| `ODSP` | mostly province-wide benefit-payment-schedule explainers |
| `group home` | a Burlington quarry, a Colombian earthquake, B.C. fire season |
| `disability` | **2** relevant items, both opinion columns |
| `Community Living Hamilton` | Hamilton mayoral-race and urban-boundary stories, no Community Living item |

**So a keyword search of the Hamilton paper of record is a low-precision, high-noise instrument, and
"few results" from it means nothing about Hamilton.** This is the same failure shape the runbook
already names for a bare area-name web search — a thin result reading as "nothing changed" rather than
as a failed search — but arriving through a *site's own search box* rather than through a search
engine. **Worth adding to the tooling rules: a local paper's search may be a chain-wide search. Verify
the scope before reading a null as evidence.** The reliable route is the section path
(`/news/hamilton-region/…`), not the query string.

## 3. The one substantive Hamilton find — and it corroborates finder 05 from the residents' side
**"'I don't want to move': Uncertainty as Hamilton aims to reform group homes for vulnerable
residents"** — `https://www.thespec.com/news/hamilton-region/uncertainty-as-hamilton-aims-to-reform-group-homes/article_67a6c6a4-e744-59f8-8e40-e286e176d9b1.html`
— **LOADED-OK**, published **2026-08-08**, updated **2026-08-09**, marked "free access". Body text
recovered from the article's `<p>` nodes.

This is the Residential Care Facility "modernization" that finder 05 found in staff report HSC25022
and that the orchestrator's browser pass documented from the City's own RCF pages. The article adds
facts none of those sources carry:

**Scale, from the article:** *"roughly 800 beds the city subsidizes in 45 residential care facilities
(RCFs)"*. ⚠ Note this is **45 facilities / ~800 beds** against the **44** the City's own published
directory lists — a small discrepancy worth resolving before either number ships.

**What the model is now, quoted:**
> "For years, the privately run homes have offered lodging and daily-living services, such as meals
> and laundry, for residents of meagre means who have a spectrum of health challenges."
> "In their early days, the local residences, along with others in Ontario, housed patients exiting
> large psychiatric institutions the province closed during a years-long wind-down in favour of
> community-based care."
> "Problems such as subpar property standards, poor meals, conflict among residents in shared rooms,
> inadequate personal needs allowances and low operating funds have been the focus of scrutiny for
> years."
> "This attention has sparked various studies and reviews, including a **coroner's inquest into the
> 2020 overdose death of ousted RCF resident Attila Csanyi, who had schizophrenia**."

**What the reform is, quoted:**
> "The city aims to transition to a **'housing with supports' model** that breaks from a blanket per
> diem arrangement and instead funds homes according to **three 'tiers' of care** with service levels
> that reflect residents' needs."
> "For instance, homes with tenants who have the most complex mental-health and addiction challenges
> are to have higher service levels, while those with residents who can live more independently may
> **go without prepared meals**."
> "The phased reform, which is to start with **'early adopters' in April 2028**, also envisions case
> managers involved with tenants' needs and partnerships with the health sector."
> "It's also meant to align with roughly **$9 million in provincial funding a year** the city uses to
> subsidize RCF beds but is designed for homelessness-prevention initiatives."

**⚠ The number that actually matters to a family, and only this source has it:**
> "Advocates have praised elements of the city's 'modernization' plan, including goals to offer some
> residents pathways to more independence and **increasing their personal needs allowance from $149 a
> month to as much as $581**."

**⚠ And the risk nobody else states:**
> "But with the model expected to operate within the city's existing funding envelope, the plan hinges
> on a **redistribution that sees less going to lower-tier homes and more to ones with higher care
> levels**."
> "If all RCFs switched to the lowest service tier but kept meal services, it would mean **173 fewer
> subsidized spots**, consultant **KPMG** found in a study guiding the city's 'modernization' plan."
> "By another measure, if homes were divided equally across the three tiers, there could be as many as
> **301 fewer residents accommodated**."
> KPMG's forecast is a "pressing concern", says **T.J. Andersson**, a McMaster graduate student
> researching Hamilton's RCF system: *"where are people who lose their subsidy spots going to go?"*
> "Most RCFs, which operate in large, old homes mostly in Hamilton's inner city, aren't equipped for
> individual meal preparation in self-contained apartments."

**A named resident's eligibility route, useful as ground truth:** Renee Morin, 44, ten years at Faith
Hope Manor (178 John Street North — one of the 44 in the City's directory, rated *Not Accessible*),
*"points out fetal alcohol syndrome has made it hard for her to live without support."* FASD in an RCF
is squarely our population, and it confirms the RCF layer is not a seniors layer.

## 4. How to phrase this in a row (the future-effective-date rule)
The reform is approved but starts with early adopters in **April 2028**. Per the standing rule, state
it true in both windows: **the current per-diem model and the $149/month personal needs allowance are
what applies today; a three-tier "housing with supports" model begins phasing in from April 2028, with
the personal needs allowance rising to as much as $581 — and with a credible risk, on the City's own
consultant's numbers, of 173–301 fewer subsidised spots.** Refresh trigger: 2027-10 and 2028-04.

## 5. Labour disruption seen and NOT recorded as a row fact
The `developmental services` query surfaced **"Months-long strike disrupts disability care, pushing
Ontario families to the brink"**. Per the standing owner ruling, a strike is not a row edit and never
hedges a row. Noted here as context only, and deliberately excluded from the candidate set.

## 6. Tool-call cost
6 browser calls (1 navigate, 1 get_page_text, 4 `javascript_tool`, one of which ran 8 searches in a
single call via same-origin `fetch`).
