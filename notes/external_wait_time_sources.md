# External wait-time data sources — F5 scouting

**Status:** scouting pass, 2026-06-18. Roadmap **F5** (external data-source discovery), run to answer "beyond
CRA/DTC, what published sources let us *reliably* understand wait times?" before Phase 2. Companion to the
action-source plan ([`plan_action_source_coverage.md`](plan_action_source_coverage.md)); informs the D10
wait-time work ([`planning_network_decisions.md`](planning_network_decisions.md)). **Leads to verify, not
facts** — verification status noted: **[FETCHED]** = confirmed by direct fetch; **[SNIPPET]** = search-snippet
only, URL is a lead to confirm.

## The headline pattern

The *richest* data (developmental-services / Passport / OAP registries, regional social-assistance caseload)
is **collected but sealed for privacy** (MCCSS Digital & Data Directive) and surfaces publicly only through
**oversight bodies (FAO, Auditor General) as periodic snapshots**. The genuinely **live + regional +
fetchable** sources are only three: **Ontario Health atHome (home care)**, **municipal RGI housing reports**,
and the federal **CPP-D** service standard. Those three are where automation pays off; everything else is best
modeled as **caveated, dated estimates with a freshness flag**.

## Tier 1 — live, fetchable, worth automating (ranked)

1. **Ontario Health atHome — home-care waitlists.** *(best signal-to-effort)* Per-region pages publish (a)
   **% receiving care within 5 days** (nursing, complex PSW) and (b) **raw waitlist counts by service type**
   (nursing/OT/PT/PSW/SW/SLP/nutrition); HQO adds **median days to first home visit**. **All 14 atHome regions
   broken out** (covers our markets), **quarterly** ("as of Mar 31 2026"), **[FETCHED]** HTML tables.
   Pattern: `ontariohealthathome.ca/region/{region}/{prefix}-waitlists/`; HQO
   `indicatorlibrary.hqontario.ca/Indicator/Detailed/wait-time-home-care-services/EN`. → maps to home care
   (Ontario Health atHome; `prog_fmhc`-adjacent).
2. **ESDC / Service Canada — CPP-Disability.** *(cleanest single signal)* Explicit **service standard
   (decision ≤120 days, 80% target; terminal 5 business days; grave 30 days)** **plus published actuals**
   (**[SNIPPET]** 63.2% met 120-day YTD 2025-26, up from 49.3%; reconsiderations 42.7%) with an honest backlog
   admission. National-only (fine — one federal queue). **canada.ca 403s WebFetch → fetch via Chrome MCP**
   (same path as the DTC spike). `…/ei/ei-list/service-standard.html`; CPP-D `…/cpp-disability-benefit/
   after-apply.html`; Departmental Results Report 2024-25. → `prog_cpp_d`.
3. **Municipal / service-manager RGI housing reports.** *(regionally native, uneven)* The only place real
   **wait-years** appear. **[FETCHED — Toronto]** quarterly active-waitlist counts + household-type/senior
   breakdowns (but **not** wait-years); **[SNIPPET — Peel]** 35,937 households (2024, +11% YoY), **12–20 yr**
   waits; older ONPHA: Peel 8.39 / York 7.57 / Toronto 6.67 yrs. **Per service manager — natively matches our
   markets** (Toronto/Peel/Halton/York/Hamilton each publish their own), so onboard one at a time alongside
   the local-area runbook. Disability slice = the **special-priority / modified-unit** wait (check each
   manager breaks it out). → the local `*_housing*` programs.

## Tier 2 — authoritative snapshots / proxies (cite, don't automate)

- **FAO (Financial Accountability Office).** **[FETCHED]** MCCSS spending reviews carry province-wide **ODSP/OW
  caseload** + projections (ODSP ~372,681 avg monthly 2024-25 → ~402,639 by 2027-28); **[SNIPPET]** the 2020
  Autism Services report carries **OAP waitlist history** (1,600 in 2011-12 → 24,900 in 2018-19). The
  authoritative published home for the **ODSP/OW caseload proxy** (no ODSP processing time is published
  anywhere) and OAP history. Province-wide; annual-ish (autism report aging). `fao-on.org`.
- **Auditor General of Ontario.** **[SNIPPET]** Developmental-services VFM audit (2020): agency-service
  waitlist ~19k (2015/16) → ~34.2k (2019/20), +80%; Passport full-allocation waitlist +105%/5yr; 50,000+
  waiting. **Best published source for DS/Passport waitlist magnitude** (the raw MCCSS data is sealed) — but a
  2020 snapshot, good for "how bad is the wait" narrative, not current numbers. (PDF corrupts via WebFetch →
  use the HTML chapter or parse the PDF locally.) `auditor.on.ca`.
- **data.ontario.ca — Social Assistance Caseloads.** **[FETCHED]** Monthly ODSP/OW/ACSD **caseload** CSV,
  province-wide, automatable. The **CMSM/DSSAB-level** (regional) version — what we'd actually want — is
  **"under review" and withheld**. A demand-pressure proxy, not an application wait.

## Honest gaps (no usable external wait-time source)

- **ODSP / Ontario Works application processing time** — none published; lean on the FAO/data.ontario.ca
  **caseload trend** as an indirect proxy, **labelled as such, never as a wait time**.
- **Developmental Services / Passport / DSO + OAP live waitlist** — the live registries (DSCIS, OACIS) are
  **sealed**; only FAO/AG **2020 snapshots** exist. Current advocacy figures (End the Wait Ontario, ~88k) are
  **non-gov, unverified** — a lead to a primary cite, not Layer 1 truth. Anything surfaced must be dated +
  caveated.
- **Regional ODSP/OW caseload** — the per-market dataset is withheld; only province-wide is public.
- **Assistive Devices Program (ADP)** — no authoritative external processing time; vendor blogs cite ~4–8 wks
  (folklore-grade). Usable only as a soft, explicitly-non-authoritative "typically several weeks."

## Implication for D10 (wait-time surfacing — Phase 2 data, Phase 3 answer)

A **three-tier** model, never fabricate:
- **(a) Published number** where it exists — DTC (CRA, 8 wks, Chrome-MCP), CPP-D (120-day standard + actual %),
  home care (regional %/count), RGI housing (wait-years where published).
- **(b) Caveated dated estimate / proxy** — ODSP/OW (caseload trend), DS/Passport/OAP (FAO/AG snapshots).
- **(c) Structural-only** — where nothing is published, fall back to `acquisition_model` ("waitlisted; expect
  a long wait") and **flag the absence honestly**.

The three Tier-1 sources are the F5 automation candidates; Tier 2 are periodic manual cites; the gaps are
honest "no current public number." Pairs with the freshness runbook (runbook §8 Refresh; F3) and F5.
