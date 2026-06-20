# Chrome MCP for Canada.ca

**Type:** project

Canada.ca anti-scraping blocks WebFetch with 403. Claude in Chrome MCP bypasses this — use `mcp__Claude_in_Chrome__*` tools whenever fetching Canada.ca (or any other site that returns 403 to WebFetch).

## Setup state (as of 2026-05-26)
- Extension installed, signed in, with "On all sites" granted in Chrome (verified via screenshot)
- Browser deviceId from prior session: `220209d4-4d30-4ba7-86a9-5407dbedef34` (may change between sessions — always call `list_connected_browsers` first to refresh)

## Grant-scope caveat (observed 2026-06-19) — IMPORTANT
- This session the grant behaved as **canada.ca-only**, NOT "On all sites": `www.canada.ca` navigated fine,
  but `*.gc.ca` (catalogue.servicecanada.gc.ca — ISP1151/EMP5608 forms), `service.canada.ca` subdomains
  (the CDB estimator), and `accessoap.ca` all returned "Navigation to this domain is not allowed".
- Implication: **plan Chrome verification around canada.ca**; for `.gc.ca` / agency / municipal JS-portals,
  either (a) ask the owner to re-grant "On all sites" before the block, or (b) verify the URL via its
  WebFetch-OK **gov referrer page** (e.g. ontario.ca links accessoap.ca verbatim; peelregion.ca links the
  Salesforce portal) and record fetchability = "Chrome-needed/JS-only" for the freshness runbook.

## Confirmed working
- Disability Tax Credit page: https://www.canada.ca/en/revenue-agency/services/tax/individuals/segments/tax-credits-deductions-persons-disabilities/disability-tax-credit.html
- Verified $10,138 base + $5,914 under-18 supplement match Layer 1 data exactly
- Phase 2 (2026-06-19): T2201 form page, RDSP topic, GST518, CPP-D after-apply (90-day reconsideration +
  120-day service standard), DTC claiming (retroactive up-to-10-years) all verified live via Chrome-MCP.

## Pattern
For any site that returns 403/blocks WebFetch, fall back to Chrome MCP rather than abandoning verification. This is the bypass for our Layer 1 freshness commitment.
