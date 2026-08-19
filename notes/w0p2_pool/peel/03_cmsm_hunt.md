# FINDER 03 — CMSM LAYER (Region of Peel) — HUNT RECORD

STATUS: IN PROGRESS (re-saved as I go)

## BROWSER-NEEDED
(none yet — peelregion.ca WebFetch is working on every page tried so far)

## METHOD THAT WORKED — full sitemap enumeration (not search)
`https://peelregion.ca/sitemap.xml` is a live Drupal `simple_sitemap` INDEX (lastmod 2026-08-19T10:30). Two child pages:
- `sitemap.xml?page=1` (2000 urls) · `sitemap.xml?page=2` (1349 urls)
- **3,349 unique URLs total** — a COMPLETE enumeration of peelregion.ca, no keyword cap involved.
Saved to scratchpad `peel_urls.txt`. This replaced keyword search entirely for the peelregion.ca layer.

Top-level sections by URL count: construction 1041 · waste 520 · press-releases 475 · about 301 ·
business 250 · by-laws 162 · health 139 · services 88 · water 75 · housing-social-support 67 ·
transportation-roads 45 · children-parenting 45 · transhelp 29 · paramedics 28.

NOTE: `www.peelregion.ca` 301-redirects to `http://peelregion.ca` (scheme downgrade). WebFetch will not
follow it automatically — call the no-www host directly.

## VERIFIED ABSENCES (method: complete sitemap enumeration, 3,349 URLs, case-insensitive grep)
These strings return ZERO matching page URLs on peelregion.ca:
- `renovat` → only `/waste/sorter/crc/building-renovation-waste-materials`. **NO "Peel Renovates" page exists.**
- `stability` → 0. **No "Peel Housing Stability" page.**
- `domicil`, `hostel`, `residential-care` → 0 each. No domiciliary hostel / residential care subsidy page.
- `rent-bank` → 0.
- `homemak` → 0.
- `smartstart` → 0. (Peel SmartStart Hub is not on peelregion.ca.)
- `discretionary`, `special-diet`, `guide-dog` → 0 as URL slugs (the ODSP discretionary page is slugged
  `/services/disability-additional-benefits`; the OW menu is not a peelregion.ca page at all — see below).
- `snow` → winter road ops only; **no seniors/disability snow-clearing assistance program at the Region tier.**
CAVEAT per brief: a sitemap absence is a strong signal but pairs with a live-page probe below before
being called a program absence.

## SOURCES LOADED (all LOADED-OK unless noted)
1. `https://peelregion.ca/robots.txt` — LOADED-OK (Drupal; no sitemap disallow)
2. `https://peelregion.ca/sitemap.xml` + `?page=1` + `?page=2` — LOADED-OK, 3349 urls
3. `http://peelregion.ca/services/disability-additional-benefits` — LOADED-OK (ODSP discretionary)
4. `https://peelregion.ca/sites/default/files/2025-10/ODS-Discretionary-Benefit-Request-Form_0.pdf` —
   LOADED-OK, HTTP 200, 466,959 bytes, extracted with pypdf. **Form version stamp `V-10-700 2025/10`.**
5. `http://peelregion.ca/services/ontario-works-or-emergency-assistance` — LOADED-OK
6. `http://peelregion.ca/housing-social-support/financial-social-support/community-support` — LOADED-OK
7. `http://peelregion.ca/services/children-who-need-extra-support-child-care` — LOADED-OK → **PIRS**
8. `http://peelregion.ca/services/respite-care` — LOADED-OK
9. `http://peelregion.ca/services/adult-day-services` — LOADED-OK
10. `http://peelregion.ca/services/bathing-assistance` — LOADED-OK
11. `http://peelregion.ca/housing-social-support/financial-social-support/canada-ontario-housing-benefit` — LOADED-OK
12. `http://peelregion.ca/housing-social-support/housing-subsidy/types-housing-subsidies` — LOADED-OK

## SEARCH BUDGET
WebSearch calls used so far: 0 (sitemap enumeration made keyword search unnecessary for this layer).

## SUB-AGENTS
(declared below when launched)
