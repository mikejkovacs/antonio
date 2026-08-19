# York — FINDER 03 (CMSM / regional social services) — HUNT RECORD
Started 2026-08-19. Status: IN PROGRESS (file written early per brief v1.13 §"Write your output files EARLY").

## Access method probe (done FIRST, per task)
- `curl -sSL https://www.york.ca/` → **200**. york.ca does NOT block plain curl. No Cloudflare challenge.
- `curl https://www.york.ca/sitemap.xml` → **200**, a Drupal `simple_sitemap` INDEX with 2 children
  (`?page=1`, `?page=2`), lastmod 2026-08-19T10:00:11-04:00.
- Both children downloaded → **3,292 unique URLs**. This is a FULL site enumeration and is
  strictly stronger than the A–Z page; the A–Z page (`/a-z-services`) was checked separately.
- **Method of record for this finder: sitemap enumeration + curl/WebFetch on individual pages.**
  r.jina.ai was NOT needed for york.ca.
