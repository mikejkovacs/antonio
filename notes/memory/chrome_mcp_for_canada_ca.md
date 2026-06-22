# Chrome MCP for Canada.ca

**Type:** project

Canada.ca anti-scraping blocks WebFetch with 403. Claude in Chrome MCP bypasses this — use `mcp__Claude_in_Chrome__*` tools whenever fetching Canada.ca (or any other site that returns 403 to WebFetch).

## Setup state (as of 2026-05-26)
- Extension installed, signed in, with "On all sites" granted in Chrome (verified via screenshot)
- Browser deviceId from prior session: `220209d4-4d30-4ba7-86a9-5407dbedef34` (may change between sessions — always call `list_connected_browsers` first to refresh)

## Domain block is MCP-TOOL-LEVEL, not the Chrome site-access setting (confirmed 2026-06-19) — IMPORTANT
- The Chrome-MCP automation only permits **`www.canada.ca`**. Everything else returns *"Navigation to this
  domain is not allowed"* — confirmed for `accessoap.ca` (plain `.ca`!), `*.service.canada.ca` (the CDB
  estimator), `*.gc.ca` (catalogue.servicecanada.gc.ca — ISP1151/EMP5608), and `files.ontario.ca` (the
  Passport Guidelines / FMHC PDFs).
- **The owner's "On all sites" Chrome grant does NOT fix this** — verified: after the owner set "On all sites"
  + reconnecting (list_connected_browsers → select_browser), canada.ca worked but accessoap.ca was still
  blocked. The restriction lives in the **MCP server's own domain allowlist**, not the extension's Chrome
  site-access permission. Don't ask the owner to toggle Chrome site-access to fix it — it won't.
- **Workaround (works well):** verify a blocked URL via its **WebFetch-OK gov referrer page** (ontario.ca
  links accessoap.ca verbatim; peelregion.ca links its Salesforce portal; canada.ca/.../amount.html links the
  CDB estimator) and record fetchability = "Chrome-needed/JS-only" for the freshness runbook. To actually
  reach those domains, the MCP server's allowed-domain config would need changing (not a Chrome setting).
- For canada.ca itself, Chrome-MCP works great (multi-step + dropdowns + get_page_text).

## Confirmed working
- Disability Tax Credit page: https://www.canada.ca/en/revenue-agency/services/tax/individuals/segments/tax-credits-deductions-persons-disabilities/disability-tax-credit.html
- Verified $10,138 base + $5,914 under-18 supplement match Layer 1 data exactly
- Phase 2 (2026-06-19): T2201 form page, RDSP topic, GST518, CPP-D after-apply (90-day reconsideration +
  120-day service standard), DTC claiming (retroactive up-to-10-years) all verified live via Chrome-MCP.

## Pattern
For any site that returns 403/blocks WebFetch, fall back to Chrome MCP rather than abandoning verification. This is the bypass for our Layer 1 freshness commitment.
