# TVCC Strathroy site — what actually runs at 114 Albert St

Sub-agent: browser sub, W1 London/Middlesex sweep. Started 2026-08-21. **LIVE FILE — re-saved as work proceeds.**

Target: Thames Valley Children's Centre (TVCC) Strathroy site, 114 Albert St, Strathroy ON, 519-245-0999.

---

## (a) DEFINITIVE ANSWER — status

**Site exists and is current.** TVCC's own `/maps-and-directions` page (LOADED-OK, 200, body read in-browser 2026-08-21) lists, verbatim:

> `Strathroy` `114 Albert St.` `Strathroy ON N7G 1V5` `Phone: 519.245.0999`

That confirms address + postal code + phone as the parent supplied them, from the operator's own current site.

**Address history (dated, from Wayback):** TVCC ran a Strathroy office that was displaced in Feb 2024. Wayback snapshot `20240329144834` of `https://www.tvcc.on.ca/news/temporary-strathroy-office` (LOADED-OK via Wayback; the live URL now returns **403 "You are not authorized to access this page."** — an intentional Drupal unpublish, not a bot block) reads verbatim:

> "The TVCC Strathroy office will be moving to 51 Front Street East temporarily. This space is located in the Middlesex London Health Unit (MLHU) office in The Sydenham Shops. We will move on February 26 until a longer-term solution is found."
>
> "TVCC has been a part of the Strathroy community since 2005 and we value the community partners and relationships that we have established. As we search for a permanent home, our foremost commitment is to minimize any disruptions to both TVCC clients and staff."
>
> "If you are a TVCC client in Strathroy and you have any questions, please contact your therapist/clinician."

Reading: 114 Albert St is the **post-2024 permanent home** (the temporary MLHU/Sydenham Shops space at 51 Front St E was the interim). A `strathroy.JPG` asset dated `2024-05` exists on the site (`/sites/default/files/2024-05/strathroy.JPG`, Wayback-captured 2025-08-04) — consistent with a May-2024 announcement of the new location. **Confidence: high on 114 Albert being current; medium on the Feb-2024→May-2024 sequence.**

### Service list at 114 Albert St

_(filled in below as evidence lands — see hunt record for method)_

| Service | Evidence | Confidence |
|---|---|---|
| tykeTALK (Preschool Speech & Language) | confirmed by parent via Wayback | — |

---

## (b) NEW candidate entities

_(pending)_

---

## (c) HUNT RECORD

### Tooling / structure findings
- **tvcc.on.ca is Drupal**, not WordPress. No `/wp-json`. `/sitemap.xml` (Simple XML Sitemap module) **LOADED-OK, 200**, paginated via `?page=N`.
- **`tyketalk.com` is not a separate site.** `curl -L https://www.tyketalk.com/` → **302/redirect to `https://www.tvcc.on.ca/tyketalk`** (200). So tykeTALK has no independent location list of its own; anything about its Strathroy presence lives on tvcc.on.ca or in Wayback.
- `/tyketalk` (LOADED-OK 200) body carries **no** location list — only milestones content and phone `519.663.0273 • 1.877.818.TALK`.
- `/contact-us` (LOADED-OK 200) names only Head Office (779 Base Line Road East, London N6C 5Y6, 519.685.8700 / 1.866.590.8822) and links out to "TVCC Locations, Maps and phone numbers" → `/maps-and-directions`.
- **403-with-a-body is a real Drupal access-denied**, not a WAF: the body renders the literal string "You are not authorized to access this page." Affected: `/news/temporary-strathroy-office`, `/resource/abs-locations`.

### Verified absences (GRAIN + METHOD)
- **GRAIN: URL slug. METHOD: full sitemap enumeration.** Pulled every `<loc>` from `/sitemap.xml` pages 1..N (1,632 entries incl. `/fr/` duplicates). **Zero URLs contain "strathroy".** TVCC publishes **no per-location page** for Strathroy. The only slug matches for location-ish terms were `/self-screening-health-questions-visiting-tvcc-locations-...`.

### URLs probed
| URL | Result |
|---|---|
| `https://tvcc.on.ca/` | LOADED-OK 200 |
| `/sitemap.xml` (+`?page=2..N`) | LOADED-OK 200, 1,632 locs |
| `/maps-and-directions` | **LOADED-OK 200 — the Strathroy address/phone source** |
| `/contact-us` | LOADED-OK 200 |
| `/tyketalk` | LOADED-OK 200 |
| `/news/temporary-strathroy-office` | **403 Drupal access-denied** (recovered from Wayback) |
| `/resource/abs-locations` | **403 Drupal access-denied** |
| `/locations`, `/our-locations` | 404 |
| `https://www.tyketalk.com/` | 200 after redirect → `tvcc.on.ca/tyketalk` |
| `https://www.tyketalk.com/sitemap.xml` | 404 (redirected to `tvcc.on.ca/tyketalk/sitemap.xml`) |
| Wayback CDX `tvcc.on.ca*` filter `.*strathroy.*` | 2 rows (news page + strathroy.JPG) |
| Wayback CDX `tvcc.on.ca*` filter map/location/office | ~60 rows; surfaced `/maps-and-directions`, `/resource/abs-locations` |

### Blocked
- Live `/news/temporary-strathroy-office` and `/resource/abs-locations`: **Drupal 403** (content unpublished / role-gated). Recovered the first from Wayback; the second is still outstanding.

Search budget: no WebSearch spent yet.
