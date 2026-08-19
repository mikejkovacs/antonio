# FINDER 06 — AGENCY SNOWBALL — Hamilton — HUNT RECORD
(written early and re-saved as I go, per brief v1.13)

## Method note
Modality = **agency snowball**: walk carried anchors' partner / member / referral / resource
lists, then repeat ONE LEVEL DEEPER on anything new. Plus the explicitly assigned
**fee-for-service developmental-services agency layer**, which had ZERO coverage across the
five prior finders (verified by grep: `MyCommunityHub` 0 hits, `Autism Ontario` 0 hits,
`Easter Seals` 0 hits, `independent facilitation` 0 hits in `0*.md`).

---

## LEVEL 0 → LEVEL 1: the two school boards' SEAC member rosters
A SEAC roster is literally a legislated list of local disability associations.

### HWCDSB (Catholic board) — SEAC
- `https://www.hwcdsb.ca/our_board/committees_consultation/special_education_advisory_committee`
  **LOADED-OK (200, curl + UA)**. Carries a heading **"2026 SEAC Membership"** and a
  **2026-27 meeting schedule (Sept 10 2026 → June 10 2027)** — dated currency evidence.
- Member associations named: **Autism Ontario** (Adam S.) · **Community Living Hamilton**
  (Sylvia D'Intino) · **Down Syndrome Association of Hamilton** (Veronica Hannon + Monica Fox,
  alternate) · **Easter Seals Ontario** (Agnes Bajgier).
- NEW to the whole sweep: **Autism Ontario (Hamilton chapter)**, **Easter Seals Ontario
  (Hamilton district)**. DSAH was already found by finder 02; CLH is carried.
- ⚠ The old path I tried first, `/programs-services/special-education/seac/`, **404**.

### HWDSB (public board) — SEAC + a SITE-RELAUNCH finding
- `https://www.hwdsb.on.ca/` **200**. Response headers now show `x-drupal-cache` /
  `x-drupal-dynamic-cache` → **HWDSB has migrated off WordPress onto Drupal.**
  **Every `/wp-content/uploads/…` URL is now 404**, including the SEAC agenda PDF and the
  Special Education Plan PDF that Google/Bing still index
  (`.../wp-content/uploads/meetings/SEAC-Agenda-1777383537.pdf` → **404**, body is an HTML
  error page; `.../wp-content/uploads/2024/06/24-25-HWDSB-Spec-Ed-Plan.pdf` → **404**,
  70,942 bytes of HTML, `file` says "HTML document text").
  Per the relaunch rule this is "URL moved", not "document withdrawn".
- **Antonio's carried URL is SAFE**: `data/local_resources.csv` `loc_hwdsb_specialed` stores
  `https://www.hwdsb.on.ca/special-education` — I loaded it: **200 LOADED-OK**. No correction
  needed. (Confirmed the July-2026 repoint noted in that row's notes still holds.)
- Sitemap `https://www.hwdsb.on.ca/sitemap.xml` **LOADED-OK** (Drupal simple_sitemap). Relevant
  live nodes: `/special-education`, `/specialized-programs`, `/mental-health-and-well-being`,
  `/accessibility-1`, `/events/special-education-advisory-committee{,-0,-1}`.
- HWDSB SEAC membership recovered from the indexed (now-404) agenda/minutes via search-result
  snippets only — **treated as LOW confidence and not shipped as a find**; the associations
  it named that are new to the sweep are: **Autism Ontario – Central West Chapter**,
  **FASD Parent & Caregiver Support Group**, **VOICE for Hearing Impaired Children**,
  **Association for Bright Children of Ontario**. Only the ones I could independently verify
  on a live page were written up.

---

## LEVEL 1: the assigned fee-for-service DS axis — MyCommunityHub
**This is the strongest methodological result of my run: a FULL ENUMERATION, not a capped search.**

Route: `https://mycommunityhub.ca/` **LOADED-OK** → its homepage carries a
**collapsed accordion `#accordion-item-view-all-service-providers`** ("View all Service
providers") whose body is in the static HTML — a partial marketing list of 18 agencies with
**no Hamilton agency in it** (closest: Community Living Burlington). That list is NOT the
catalogue, so I went to the app.

App = `https://v2.mycommunityhub.ca/` — an Angular SPA (`main-SH5R2V4F.js`), so fetch-only is
blind. `https://v2.mycommunityhub.ca/assets/config/config.js` **LOADED-OK** and leaks
`window.apiUrl = 'https://api.v2.mycommunityhub.ca/api/'`. Ten guessed endpoint paths all
**404**. **So I drove a browser** (Chrome MCP, tab 1011710381), reloaded with network capture
on, and read the real endpoints off the wire:

| endpoint | status |
|---|---|
| `GET /api/agencies-for-list?pageSize=1000&isLive=true` | 200 |
| `GET /api/locations?PageSize=10000` | 200 |
| `GET /api/programs?…&pageSize=1000&pageNumber=N` | 200 |
| `GET /api/cities`, `/api/counties`, `/api/program-category`, `/api/page-settings` | 200 |

Then curled them directly:

- **Agencies: `totalCount` 38, `pageSize` 1000 → NOT capped, this is the whole roster.**
  Exactly **ONE** agency has `cityName: "Hamilton"` — **Rygiel Supports for Community Living**
  (`agencyId` 46272). No other Hamilton DS agency is on the platform.
- **Programs: `totalCount` 1,135**, pulled in full over 2 pages (1000 + 135).
  **Rygiel has 0 (zero) live programs.** Filtered calls
  `…&agencyIds=46272` and `…&cityIds=99` (Hamilton's cityId) both return `totalCount: 0`.
- The only programs whose location string contains "Hamilton" are **4 Community Living
  Cambridge theatre outings** — and their address resolves to *46 Grand Ave S, **Cambridge***
  (the venue is named "Hamilton Family Theatre" but sits in Cambridge). So **zero** MCH
  programs are actually deliverable in Hamilton.
- Useful by-product: `/api/locations` exposes **two Rygiel-operated Hamilton venues** not in
  Antonio — *Tracie's Place Restaurant & Karaoke*, 592 Upper James St (contact
  `pgray@rygiel.ca`) and *Blossom Club Gym*, 220 Cranbrook Dr.

**VERIFIED ABSENCE (method: full API enumeration + browser network capture, not a keyword
search): MyCommunityHub is not a usable purchasing channel for a Hamilton family today.**
Rygiel is registered on it but lists nothing. Recorded as an ABSENCE + a Rygiel DEPTH item.

---

## LEVEL 1: Passport / Contact Hamilton multisite structure (by-product)
`https://passporthn.ca/` **LOADED-OK**. Its asset paths are
`/app/themes/**contact-hamilton**/…` and `/app/uploads/**sites/3**/…` → **passporthn.ca,
contacthamilton.ca and dsohnr.ca are three brands on ONE WordPress multisite run by Contact
Hamilton.** Footer cross-links `//contacthamilton.ca`, `//dsohnr.ca`, `//passporthn.ca` all
present. Useful for Antonio's routing model; not itself a new row.

---

(hunt record continues below as the run proceeds)
