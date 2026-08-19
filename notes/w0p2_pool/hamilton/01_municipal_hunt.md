# Hamilton W0P2 — FINDER 01 MUNICIPAL — HUNT RECORD
Status: IN PROGRESS (written early per brief; re-saved as work proceeds)

## KEY TOOLING RESULT (report to orchestrator immediately)
**hamilton.ca's WAF is USER-AGENT based, not JS/behaviour based.** A plain
`curl -A "<Chrome UA>" -L https://www.hamilton.ca/<path>` returns HTTP 200 with full
server-rendered Drupal 10 HTML. All content is in the HTML — no JS hydration needed
for body copy or accordions (Drupal renders accordion bodies into the DOM).
=> The "needs browser" list for this modality is much SHORTER than expected.
Confirmed: `https://www.hamilton.ca/sitemap.xml` → 200, Drupal 10 / Pantheon / Cloudflare.

## SITEMAP ENUMERATION (the URL space, not guesses)
- sitemap index: 3 child sitemaps (`?page=1..3`)
- **5,024 total URLs**
- Top-level split: city-council 3680 · home-neighbourhood 377 · people-programs 345 ·
  build-invest-grow 298 · things-do 224 · environmental-assessments 47 · alert 17
- Citizen-facing second level (the sweep surface):
  people-programs/public-health 147 · getting-around 82 · home-property 63 ·
  parks-green-space 60 · festivals-events 58 · recreation 46 · emergency-services 44 ·
  housing-shelter 41 · environmental-stewardship 36 · cityhousing-hamilton 34 · hsr 33 ·
  animals-pets 33 · garbage-recycling 29 · inclusion-diversity-equity-accessibility 26 ·
  water-wastewater-stormwater 26 · property-taxes 20 · financial-stability-supports 14 ·
  new-hamilton 13 · community-funding-grant-programs 13 · early-years-child-care 12 ·
  long-term-care 4 · adults-55-services 3 · youth-services 1

## COMPLETION NOTE (post-hoc, written by a separate agent)
Finder 01 was cut off before writing its structured extract. `01_municipal_extract.md` was
written **post-hoc, from files already on disk, by a different agent** — no web access, no new
research, no candidate added that was not already in a source file.

Files read in full for the extract:
- `notes/w0p2_pool/hamilton/01_municipal.md` (finder 01's 14 candidate blocks)
- `notes/w0p2_pool/hamilton/01_municipal_hunt.md` (this file)
- `notes/w0p2_pool/hamilton/00_browser_orchestrator.md` (§A, §B1–§B42, §C — the orchestrator's own
  browser pass over 34 hamilton.ca pages, carried into the extract as a municipal-modality source)
- `notes/w0p2_pool/hamilton/00_corrections.md` (C1–C12 + the flagged tail)
- `notes/w0p2_pool/00_inventory_hamilton.md` (the sole basis for every `ALREADY_CARRIED` judgement)
Shape copied from `notes/w0p2_pool/01_municipal_extract.md` (Toronto) and
`notes/w0p2_pool/hamilton/03_cmsm_extract.md` (this area's sibling).

Result: **65 records** — 4 SHIP · 20 DEPTH · 29 NEEDS-VERIFICATION · 7 OUT-OF-SCOPE · 4 ABSENCE ·
1 PHONE. 28 records carry `NO-ELIGIBILITY-PROSE`. 9 records merge finder 01 and the browser pass
(independent rediscovery). All twelve corrections C1–C12 are represented, several split across more
than one record. No cross-family dedup attempted.

**Tool-call count for the post-hoc extract agent: 18.**
