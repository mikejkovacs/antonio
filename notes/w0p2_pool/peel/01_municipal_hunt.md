# FINDER 01 — MUNICIPAL (Peel) — HUNT RECORD
Status: IN PROGRESS (written early per v1.13). Started 2026-08-19.

## BROWSER-NEEDED
(to be filled)

## Method so far
- robots.txt + sitemap enumeration for all three cities (NOT keyword search) — see below.
- mississauga.ca is WordPress with **per-subsite sitemaps**. `https://www.mississauga.ca/sitemap.xml` returns ONLY the corporate tree (743 pages, prefixes: services-and-programs 568, council 87, our-organization 26, events-and-attractions 21, projects-and-strategies 13, news 6, misc). **Recreation, MiWay and Library are SEPARATE WordPress subsites with their own sitemaps** and are invisible from the root sitemap — this is a silent-recall trap:
  - https://www.mississauga.ca/miway-transit/wp-sitemap.xml — 200
  - https://www.mississauga.ca/recreation-and-sports/wp-sitemap.xml — 200 (note `/recreation/` 301s here)
  - https://www.mississauga.ca/library/wp-sitemap.xml — 200
  - Combined subsite page count: 156.
- brampton.ca robots.txt = SharePoint (`/_layouts/`, `/_api/`), no sitemap declared.
- caledon.ca robots.txt = eSolutions/Vision CMS (`/en/inc/`), no sitemap declared.
