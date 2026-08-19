axis 3 agency side: IN PROGRESS — enumeration done for CLM/Mary Centre/CWSDS; grep pending

## HUNT RECORD (running)
- DOMAIN CORRECTION: `communitylivingmississauga.ca` is NXDOMAIN. Community Living Mississauga's live domain is **`www.clmiss.ca`** (`communitylivingmississauga.com` 301s to it). Loaded OK 200.
- `bramptoncaledoncl.ca` is behind Cloudflare bot-verification: 403 to curl on /, /sitemap*.xml, /wp-json/*; r.jina.ai also returns "Performing security verification". => BROWSER-NEEDED.
- Sitemaps: marycentre.com (AIOSEO index, 25 pages), kerrysplace.org (Yoast index, 114 pages + 98 products + 66 resources). cwsds.ca has NO sitemap (404) — enumerated via wp-json instead (17 pages).
- WP REST enumeration succeeded: www.clmiss.ca = 59 pages; marycentre.com = 36 pages; cwsds.ca = 17 pages.
