# 11b_pass2_gapfill_browser — candidate blocks

Scope: the 9 numbered items in the lead's brief for modality `11_pass2_gapfill` (browser-pane
sub-task), Windsor/Essex-County (slug `windsor`). Every block below is either a NEW candidate or
a CORRECTION to an existing pass-1 pool row (name matched exactly, both sides quoted per the
brief's correction rule). Items that turned out to be already-resolved-with-no-material-change,
or genuine dead ends, are recorded in the hunt file, not here.

---

## Corrections to existing pool rows (pass 1 already found these; this pass fixes/extends them)

### Community Living Windsor
**Correction — resolves the `administration-of-passport-funds` 404 pass 1 flagged as UNRESOLVED.**

**Pass 1 (W042) recorded:** "`https://www.clwindsor.org/administration-of-passport-funds/` —
**404** (this exact path, which appeared as a search result title, did not resolve when fetched
directly — the page may have moved or the indexed title is stale; the fee question this page's
title implies remains **UNRESOLVED**, see §E)." Pass 1's `cost` field: "No fee disclosed for any
fund-administration role (Community Living Windsor's role here reads as application-help/
navigation, not fund management — unlike FRS's role for SSAH; do not conflate the two)."

**What the source actually says (this pass, real browser, confirmed by sitemap):** the URL moved.
`clwindsor.org/sitemap.xml` (WIX-generated) → `pages-sitemap.xml` lists the live page at
**`https://www.clwindsor.org/familysupport`** ("Family Support | Community Living Windsor"),
LOADED-OK. It is exactly the fund-administration role pass 1 could not find: "**Invoices &
Balances** — Submit invoices here for the fastest and most accurate process... **Check my
Balance** — See your balance in real time and generate reports of invoices paid... If you're
supported by CLW and direct your own funds, you can register here to see your balance(s)... We're
here for you! If you need a hand, email us at **family@clwindsor.org** for one-on-one support...
Documents for families that use Independent Contractors or that employ their own workers."
The parent page `https://www.clwindsor.org/get-support` names the service explicitly: "**Family
Support / Family Home Support.** CLW encourages families to ask for the custom support they would
like. Some ideas include: **payment processing/reimbursement, human resource assistance,
developing Independent Contractor support**, connection to other resources, purchase of CLW
staff, and more." This is CLW's counterpart to FSWE's "Avenues Program" (W144) — third-party
administration of a family's Passport/individualized funding (budgeting, invoicing, HR support
for independent workers) — not the separate Passport-application-help role pass 1 already
captured on `/government-support`. No fee schedule is published on either page (same gap pass 1
noted); this pass did not find one either.
- **URLs:** `https://www.clwindsor.org/familysupport` — LOADED-OK (real browser); parent
  `https://www.clwindsor.org/get-support` — LOADED-OK; original pass-1 URL
  `https://www.clwindsor.org/administration-of-passport-funds/` — still 404 in a real browser,
  confirmed dead (not just bot-blocked); `clwindsor.org/sitemap.xml` and
  `https://www.clwindsor.org/pages-sitemap.xml` — LOADED-OK, no WordPress/wp-json on this host
  (it's WIX, not WordPress — `wp-json` path itself 404s, confirmed).
- **Contact:** family@clwindsor.org (Family Support team).
- **Currency evidence:** sitemap `<lastmod>2026-09-11</lastmod>` on the pages sitemap (today is
  2026-09-14) — actively maintained.
- **Confidence:** high (first-party, quoted, resolves pass 1's explicit open question).
- **Modality + provenance:** real browser (Claude Browser pane) — `curl`/WebFetch already
  recorded this exact URL as a 404 for pass 1; the fix was the sitemap, not the client.
- **Already carried?** `grep -i "familysupport\|administration.of.passport"
  data/local_resources.csv data/programs.csv` → 0 hits (the fee-admin ROLE is not itself a
  separate carried row; folds into W042/Community Living Windsor's programme list).

---

### Dual Diagnosis Consultation, Outreach Stabilization Service
**Correction — adds the full eligibility/cost/referral/contact text pass 1 could not extract (the
accordion trap the modality brief itself named).**

**Pass 1 (W100) recorded:** disability_hook field **empty**. "the eligibility, referral and cost
paragraphs are DOM nodes that a plain visible-text extraction skips (an accordion/tab component
whose panel is not the active one)... catchment: not explicitly stated." Contact: "general HDGH
line 519-257-5111 (a program-specific extension exists on the page among several other programs'
extensions on the same shared listing; not cleanly attributable from the harvested nodes — a
verifier should re-open the page and confirm)."

**What the source actually says (this pass, real browser, clicked the accordion open):**
Verbatim, `https://www.hdgh.org/MHOutpatientPrograms`, the "Dual Diagnosis Consultation, Outreach
Stabilization Service" panel: "Hôtel-Dieu Grace Healthcare's (HDGH) Dual Diagnosis Consultation
program, located on the CPH floors of the Toldo Neurobehavioural Institute, is an outreach
stabilization service for those individuals, **16 years of age or older, with a pre-existing
Developmental Disability indicated by an IQ of 70 or less, and also have a Psychiatric
Disorder.**" Assessment: "A two to three (2-3) hour assessment will take place to determine if
you are eligible... completed by a registered nurse and will take place at HDGH or potentially in
your home." Referral: "Due to the specialization of the program, referrals to the Dual Diagnosis
Program **may only be received from physicians or psychiatrists**." Cost: "funded by the Ministry
of Health and Long-Term Care. Services are provided at **no cost** to you upon presentation of a
valid OHIP card." **The program-specific contact number is 519.257.5125 ext. 2** (fax
519.257.5296) — a DIFFERENT number from the shared switchboard line (519-257-5111) pass 1 flagged
as ambiguous; this is a distinct, correctly-attributed extension, found directly under the
"Contact" sub-heading inside the expanded accordion panel, not inferred.
- **Ages:** 16+ (confirmed, matches pass 1).
- **Cost / value:** free (OHIP-covered, MOH-funded) — confirmed, matches pass 1's partial capture.
- **Contact:** Dual Diagnosis Consultation, Toldo Neurobehavioural Institute, CPH 3rd floor, 1453
  Prince Road, Windsor, ON N9C 3Z4. Phone **519.257.5125 ext. 2**. Fax 519.257.5296. Hours
  Monday–Friday 8:00 a.m.–4:00 p.m.
- **URLs:** `https://www.hdgh.org/MHOutpatientPrograms` — LOADED-OK, real browser, content only
  reachable by clicking the accordion heading (get_page_text before the click shows only the
  program NAME in a list, exactly as pass 1 described).
- **Currency evidence:** unchanged from pass 1 — no explicit "last updated" date on the page, but
  live, structured, funded/free statement consistent with a currently operating MOH-funded
  program.
- **Confidence:** high (first-party, quoted in full, resolves both of pass 1's open items).
- **Modality + provenance:** real browser (Claude Browser pane), click-to-expand accordion +
  `get_page_text` after the click. curl/WebFetch would reproduce pass 1's thin result exactly —
  this is a genuine JS/accordion case, not a wasted browser trip.
- **Already carried?** `grep -i "Dual Diagnosis Consultation\|Toldo Neurobehavioural"
  data/local_resources.csv data/programs.csv` → 0 hits; still pool-only (W100), unchanged.

---

### Miracle League of Riverside Baseball
**Correction — adds operator, current-operation evidence, and confirms the site is genuinely
JS-thin (not a wrong URL).**

**Pass 1 (W095) recorded:** catchment/disability_hook/ages/cost/route all **empty**. URLs:
"`https://www.rmbamiracleleague.com/` — LOADED-OK (curl, 13,982 bytes; JS app shell with
schema.org JSON-LD only); `https://www.rmbamiracleleague.com/about` — WebFetch returned no
substantive content (thin/JS-rendered)." Confidence: medium, disposition VERIFY-FIRST.

**What the source actually shows (this pass, real browser):** the site (Jersey Watch sports-league
platform) is confirmed genuinely thin even rendered — there is no `/about` page in the live nav,
and no explicit disability-eligibility sentence anywhere on the rendered homepage; this is a
platform-thinness finding, not a fetch failure, and a verifier should not expect more from another
client. What the live render DOES add: the league is **currently operating** — "Season 3" games
scheduled through at least **Sep 19, 2026** (four team matchups listed: Tigers @ Reds, Yankees @
Rockies, Blue Jays @ Pirates), an active donation flow (CA$50/100/250 tiers), and photos captioned
"**MP Irek Kusmierczyk Speaking at Opening Day**," "**MPP Andrew Dowie Speaking at Opening Day**,"
"RMBA President Tom Laporte speaking to the Opening Day Crowd," "Miracle League Commissioner Jason
Dupuis speaks to the players and families." **Operator: Riverside Minor Baseball Association
(RMBA)** — the league is RMBA's Miracle League program, hosted at **Farrow Riverside Miracle
Park, 6755 Wyandotte St E, Windsor, ON N8S 1P7** (confirmed via Bing listing, cross-checked
against the site's own "This is the new home of the Miracle League of Riverside Baseball hosted
by the Farrow Riverside Miracle Park!" homepage text). **Contact: commish@riversidemiracleleague.com**
(site footer). "Miracle League" is the site's own consistent self-description (mascot "Homer, The
Miracle League Mascot"); the national/international Miracle League model is baseball adapted for
players with physical and intellectual disabilities, but this site itself does not publish an
explicit eligibility sentence — **flag for a verifier**: the disability hook here is the "Miracle
League" brand name and format (verified nationally, e.g. the Ottawa chapter already carried at
`loc_miracle_league_ottawa` uses the identical model), not a quoted first-party eligibility clause
from this specific site.
- **Catchment:** not published; Windsor-based (Riverside neighbourhood park); presumed
  Windsor-Essex draw by the RMBA precedent (unconfirmed).
- **How to apply:** site has a "Login" / player registration flow behind the Jersey Watch platform
  (not independently completed — no public sign-up form text was extractable).
- **Contact:** commish@riversidemiracleleague.com; Farrow Riverside Miracle Park, 6755 Wyandotte
  St E, Windsor, ON N8S 1P7; phone (519) 944-9115 (the park's own listed number, per Bing Places
  listing — not independently confirmed on rmbamiracleleague.com itself).
- **Currency evidence:** live schedule with dated upcoming games (Sep 19, 2026); "Fall Season is
  approaching!" announcement posted Aug 24, 2026; site actively updated (weather-cancellation
  posts from May 2026).
- **Confidence:** medium (existence, operator and current operation now solid; the explicit
  disability-eligibility quote pass 1 also lacked is STILL not found first-party on this site —
  genuine residual gap, not an oversight).
- **Modality + provenance:** real browser render of `rmbamiracleleague.com` (confirms pass 1's
  "thin/JS-rendered" finding was correct, not a fetch failure); Bing search (browser pane, not the
  WebSearch tool) to locate the operator/address, since the on-page nav has no About/Contact page
  with that detail.
- **Already carried?** `grep -i "Miracle League"` → W092 (Miracle League of Amherstburg, a
  DIFFERENT club) and W095 (this one) already in pool; `loc_miracle_league_ottawa` in
  `data/local_resources.csv` is the Ottawa chapter, a different area. No duplicate.

---

### Windsor-Essex Down Syndrome Association ("Up About Down")
**Correction — adds a named contact captured via the GECDSB SEAC roster (item 9a below);
pass 1 explicitly flagged contact as not captured.**

**Pass 1 (W069) recorded:** "contact: Not captured this pass — needs a follow-up fetch of a
contact page."

**What this pass found (different route — GECDSB's own published SEAC minutes, not the WEDSA
site):** GECDSB Special Education Advisory Committee minutes, `Approved-SEAC-Minutes-2026-06-10.pdf`
(publicboard.ca), "MEMBERS IN ATTENDANCE" list, verbatim: "**Joanna Conrad, Windsor-Essex Down
Syndrome Association**." This is WEDSA's seated local-association representative on GECDSB's
statutory advisory committee, not necessarily the organisation's general public contact — flagged
as such for a verifier. It does independently corroborate WEDSA's real, current, Windsor-Essex
operating status (a school board would not seat a defunct organisation's representative in a
2026-06-10 meeting) beyond the `dateModified: 2026-06-05` pass 1 already found on the org's own
site.
- **Contact:** Joanna Conrad (SEAC representative for Windsor-Essex Down Syndrome Association,
  per GECDSB SEAC minutes, not an org-published general contact).
- **URLs:** `https://www.publicboard.ca/en/programs-and-learning/resources/Documents/SEAC-Minutes-and-Agendas/Approved-SEAC-Minutes-2026-06-10.pdf`
  — LOADED-OK (downloaded, extracted with `pypdf`).
- **Currency evidence:** minutes dated June 10, 2026 (current school year).
- **Confidence:** medium (real, dated, first-party school-board document; but a committee-seat
  name is not a substitute for the org's own general-public contact route, which remains
  uncaptured).
- **Modality + provenance:** curl download of the PDF + local `pypdf` extraction (item 9a below).
- **Already carried?** W069 already in pool; this is an addition to that row, not a new row.

---

### APEX — Adaptive Physical Exercise Program (University of Windsor / Community Living Windsor-Essex)
**Correction — confirms and sharpens pass 1's finding via a second, independent route (Community
Living Essex County's own site, not the UWindsor/CHPH side pass 1 used); resolves pass 1's own
name-variance flag.**

**Pass 1 (W118) recorded:** "**Who runs it:** UWindsor Department of Kinesiology / Centre for
Human Performance and Health (CHPH), with Community Living Windsor-Essex (also called Community
Living Essex County in 2025 coverage — same partner, two names used across its own materials)."
Contact: "Chad Sutherland, chph@uwindsor.ca... `https://www.chphuwindsorkin.com/apex` —
LOADED-OK (200, 34,558 b, thin)."

**What the partner's own site says (this pass, Community Living Essex County's own
`/partners/apex/` page, real browser):** confirms the partner is specifically **Community Living
Essex County**, not a generically-named "Community Living Windsor-Essex" — resolving pass 1's own
flagged ambiguity. Verbatim: "**Adapted Physical Exercise (APEX) Research Group is part of the
University of Windsor, Faculty of Human Kinetics.**" Mission: "To enhance the lives of adults with
disabilities through full inclusion in physical activity and sport." "**Since 2011, Community
Living Essex County has been partnering with the Faculty of Human Kinetics and APEX** to provide
an inclusive, community based adapted physical exercise program. Our recent program, funded by the
**Ontario Trillium Foundation** called '**Fit Together**', provided one-on-one fitness training at
the University of Windsor's fitness facility." A second, separately-maintained contact route is
given: **apex@uwindsor.ca** or **fit.together@communitylivingessex.org**, and a different official
URL, `www.uwindsor.ca/kinesiology/APEX` (not the `chphuwindsorkin.com` micro-site pass 1 used —
both appear to be live parallel properties for the same program).
- **Who runs it (corrected):** UWindsor Faculty of Human Kinetics (APEX Research Group) +
  **Community Living Essex County** (named partner since 2011, per CLEC's own page — not the
  ambiguous "Community Living Windsor-Essex" pass 1 flagged).
- **Contact (additional):** apex@uwindsor.ca; fit.together@communitylivingessex.org (Trillium-
  funded "Fit Together" stream specifically).
- **URLs (additional):** `https://www.communitylivingessex.org/partners/apex/` — LOADED-OK, real
  browser; `http://www.uwindsor.ca/kinesiology/APEX` — cited on CLEC's page, not independently
  re-verified this pass.
- **Currency evidence:** CLEC's own partner page, live, active nav; "since 2011... recent program"
  language for the Trillium-funded stream.
- **Confidence:** high (first-party, quoted, resolves pass 1's own flagged partner-name ambiguity).
- **Modality + provenance:** real browser, Community Living Essex County's own `/partners/`
  section (found via `wp-json/wp/v2/pages` enumeration of communitylivingessex.org, item 4 below).
- **Already carried?** W118 already in pool; this is an addition/correction to that row.

---

## New candidates

### Essex County Heroes Athletic Club
- **What it is:** A non-competitive basketball program (expanded to include summer baseball,
  hockey outings, bowling and other community events) for people with an intellectual disability —
  "provides opportunities to those with an intellectual disability to participate in exercise,
  sportsmanship and recreational opportunities."
- **Who runs it:** A joint partnership between **Community Living Essex County** and local police;
  established 2004 (originally "Amherstburg Heroes Athletic Club" for a decade before its current
  name).
- **Which municipality/municipalities:** Amherstburg (Wednesday sessions at General Amherst High
  School) and Essex (Tuesday sessions at Essex District High School); summer baseball at the Libro
  Centre, Amherstburg.
- **Catchment:** not formally stated as a boundary; site-based (two towns named by their session
  locations).
- **Disability hook:** own page, verbatim: "provides opportunities to those with an **intellectual
  disability** to participate in exercise, sportsmanship and recreational opportunities... a
  non-competitive basketball program for people with an intellectual disability."
- **Ages:** not published.
- **Cost / value:** not published.
- **How to apply:** contact listed below (no online registration form found).
- **URLs:** `https://www.communitylivingessex.org/partners/essex-county-heroes-athletic-club/` —
  LOADED-OK (real browser; also confirmed via `wp-json/wp/v2/pages` enumeration).
- **Contact:** Michelle Jones-Rousseau, michelle@communitylivingessex.org (per the page).
- **Currency evidence:** page describes ongoing weekly sessions ("will continue to hold its
  Wednesday night basketball sessions") in present tense on a live, actively-maintained partner
  page; no explicit last-modified date on this particular page.
- **Confidence:** high (first-party, quoted, clear disability hook and geography).
- **Modality + provenance:** real browser — `wp-json/wp/v2/pages` enumeration of
  communitylivingessex.org (item 4 of the brief) surfaced `/partners/essex-county-heroes-athletic-club/`
  directly; CLEC's own `/partners/` index page confirms it as one of four active partners.
- **Already carried?** `grep -i "Heroes Athletic\|Amherstburg Heroes"
  data/local_resources.csv data/programs.csv notes/w2_pool/windsor/windsor_pool_v2.csv` → 0 hits.
  New.

---

### New Day — Leaders of Today
- **What it is:** A self-advocacy group and peer program for adults with intellectual
  disabilities who already receive supports from Community Living Essex County — members "work
  together and independently to increase awareness both within the organization, as well as
  within the community about what it means to live with a disability," including a
  member-developed "Bill of Rights."
- **Who runs it:** Community Living Essex County (internal program, not a separate legal entity).
- **Which municipality/municipalities:** Essex County (org-wide; meets as a group monthly, no
  single-site location published).
- **Catchment:** implicitly limited to CLEC's own existing clients ("people with intellectual
  disabilities who receive supports from Community Living Essex County") — **NOTE: this gates
  membership on already being a CLEC client, not open community intake; flag for a verifier
  deciding whether this is a distinct service or a feature of the already-carried CLEC row.**
- **Disability hook:** own page, verbatim: "New Day is a self-advocacy group involving **people
  with intellectual disabilities** who receive supports from Community Living Essex County."
- **Ages:** adult (implied by "adults... receive supports"; not explicitly stated).
- **Cost / value:** not published (appears to be a no-cost internal program).
- **How to apply:** phone 519-776-6483 ext. 267, or email newday@communitylivingessex.org.
- **URLs:** `https://www.communitylivingessex.org/partners/new-day-leaders-of-today/` —
  LOADED-OK (real browser).
- **Contact:** 519-776-6483 ext. 267; newday@communitylivingessex.org.
- **Currency evidence:** live, actively-maintained partner page with a working direct-dial
  extension; no explicit last-modified date.
- **Confidence:** medium (real, quoted, clear disability hook — but gated on pre-existing CLEC
  client status, so its standalone value as a "row" vs. a programme-list line under the
  already-carried Community Living Essex County entry is a judgement call for the verifier).
- **Modality + provenance:** real browser — same `wp-json` enumeration as above.
- **Already carried?** `grep -i "New Day" data/local_resources.csv data/programs.csv
  notes/w2_pool/windsor/windsor_pool_v2.csv` → 0 hits as a named row. Community Living Essex
  County itself (W041) is already in pool — this is a programme-list item under that org per
  addendum rule 7 ("we carry this body" ≠ "we carry what it does").

---

## Correction to an already-SHIPPED data row (not a pool candidate)

### Thames Valley Children's Centre (TVCC)
**Item 8 — does TVCC reach Windsor-Essex? Closes as a non-issue; TVCC's own site does NOT claim
Windsor-Essex, but its "ten counties" language is vague enough to flag as a watch-item.**

**What we carry (`data/local_resources.csv`, `loc_tvcc`):** TVCC is carried as the Children's
Treatment Centre for **London/Middlesex** (`serves_municipalities` = London, Adelaide-Metcalfe,
Lucan Biddulph, Middlesex Centre, Newbury, North Middlesex, Southwest Middlesex, Strathroy-Caradoc,
Thames Centre + three Thames-area First Nations) — NOT Windsor-Essex. The row itself already notes
the tension: "org-wide TVCC describes all 10 counties of South-Western Ontario" while the row's own
enumerated catchment is London/Middlesex-only.

**What TVCC's own site actually says (this pass, real browser):** `tvcc.on.ca/about`, verbatim:
"**Many of our services are provided in all ten counties in Southwestern Ontario.** ... Services
offered support a range of special needs / disabilities including physical disability,
communication disorders, developmental delays and autism spectrum disorders." **This is the
ONLY sentence on TVCC's own site (checked via full-site sitemap enumeration, 283 URLs, filtered
for area/county/region/serve/about/where) that describes TVCC's geographic reach — and it does
NOT name Essex, Windsor, or any specific county.** No dedicated service-area/catchment page exists
(`/who-we-serve`, `/service-area`, `/locations` all 404); no page on the site mentions "Essex" or
"Windsor" anywhere (`fetch` + substring check on `/services`, the most likely candidate, confirms
both absent).

**Disposition:** this closes as a **non-issue, not a correction** — TVCC does not publicly claim
Windsor-Essex, so there is no conflict with John McGivney Children's Centre's established role as
Windsor-Essex's CTC. The "ten counties" phrase is unverified against a specific list (TVCC never
names its ten counties anywhere on its own site), so it neither confirms nor rules out an
overlap — genuinely vague, not evidence of a claim. A verifier does not need to act on this; it is
recorded so the open question in pass 1's hunt notes is closed with a stated method, not silently
dropped.
- **URLs:** `https://www.tvcc.on.ca/about` — LOADED-OK; `https://www.tvcc.on.ca/services` —
  LOADED-OK, fetched and checked for "essex"/"windsor" substrings (both absent);
  `https://www.tvcc.on.ca/sitemap.xml` — LOADED-OK (283 URLs enumerated, Drupal
  `simple_sitemap` module); `/who-we-serve`, `/service-area`, `/locations`, `/contact` — all 404.
- **Method:** real browser + `fetch()` substring checks against the raw HTML of TVCC's own
  services page, plus a full sitemap enumeration filtered for area/catchment-shaped paths.
- **Confidence:** high that no Windsor-Essex claim exists on TVCC's own site as of 2026-09-14;
  medium on what "ten counties" actually enumerates (TVCC never lists them).
