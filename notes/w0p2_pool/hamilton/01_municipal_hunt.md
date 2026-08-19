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
