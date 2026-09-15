# Modality 06 — agency snowball — hunt record (lead)

Model: claude-sonnet-5 (lead, this file). Sub-agents (declared, both `claude-sonnet-5`, ONE level
deep, neither spawned children):
- `06_snowball_sub_seac` — asked: enumerate the four school boards' SEAC member-association
  lists, United Way Windsor-Essex funded agencies, Windsor-Essex Community Foundation
  disability-relevant funds, parasportontario.ca Windsor-Essex clubs; two snowball levels.
  Findings at `06_snowball_sub_seac.md` / `_hunt.md`.
- `06_snowball_sub_healthline` — asked: enumerate eriestclairhealthline.ca's "People with
  Disabilities" taxonomy node-by-node (split `rptRegionalServices`/`rptOtherServices`), the
  Windsor-Essex OHT ~40-partner list (snowball into each partner's own programme list), and
  Autism Services of Windsor-Essex / Autism Ontario Windsor-Essex. Findings at
  `06_snowball_sub_healthline.md` / `_hunt.md`. Reported back: 12 candidates (5 high, 6 medium, 1
  medium-high), 8 leads, ~50 tool calls (~22 WebFetch, ~14 WebSearch, ~10 batched
  Bash/curl covering ~70 HTTP fetches), **ran out of search** (hit the shared 200-call
  WebSearch ceiling for the agent-tree mid-pass — several leads named but not chased as a direct
  result). Verified absence: the healthline's own "People with Disabilities" taxonomy node
  (id=10014) returns EMPTY across all three region variants and no-region, cross-validated
  against a working positive control (the Seniors taxonomy node, which returns real content) —
  this is a platform/taxonomy-population gap specific to that node, not a real absence of local
  services; alphaListing.aspx (all 26 letters) recovered the real content instead, as the brief's
  own "taxonomy NULL needs the sister index checked" rule anticipates. One client-side block
  resolved: `familyrespite.org` 403'd on plain curl, LOADED-OK via WebFetch (browser-equivalent
  client) — confirms the brief's "a block is a property of the client" rule directly.

## My own work (lead)

### Seeds worked directly
1. **JMCC's own resources sitemap and Community Recreation and Leisure Guide** (PDF,
   `jmccentre.ca/wp-content/uploads/2026/08/Community-Recreation-Windsor-Essex-County-updated-August-2026.pdf`,
   14 pages, extracted with `pypdf`) — the single richest seed this pass: ~9 category sections
   (Municipalities, Community Organizations, Autism Programs, Youth Centres, Equine Therapy,
   Dance Studios, Sports and Recreation ×2, Summer/Day Camps ×3, Respite Services for
   Children/Youth and for Adults, Funding Resources), ~55 named organisations/programs. Every
   URL in the PDF was extracted programmatically (`grep`/regex over the extracted text) rather
   than re-typed by hand.
2. **Autism Services Inc.'s `/community/` page** (`autismservicesinc.com/community/`) — the
   second-richest seed: a hand-maintained, dated ("Updated: November 2024") community-resources
   index with ~9 subsections (Autism Screening and Diagnosis, Community Agencies, Early
   Intervention and CTCs, Private ABA Services, Respite Services ×2, Parent and Sibling Support
   Groups, Funding and Personal Support, Life/Community/Adult Services, Recreational Programs) —
   ~45 named organisations, several overlapping the JMCC guide (cross-validation) and several
   genuinely new (FSWE's APSW/Trusteeship programs, Regional Support Associates, Southern
   Network of Specialized Care via RSA, St. Clair College CICE, Windsor-Essex Brokerage).
3. **Community Living Essex County's own site** — its `/services/` nav gave a full first-party
   programme list (10 named service lines); its `/resources/links/` page (dated
   `2026-08-06`) gave a third independent snowball layer (Inclusion Canada, Karis Disability
   Services, several sister Community Living branches in Chatham-Kent/Wallaceburg, CMHA
   Windsor-Essex, Down Syndrome Association of Ontario [provincial, not local], Epilepsy
   Ontario [provincial], Windsor Essex Children's Aid Society [no disability hook, skipped]);
   its `/partners/` nav named four partner orgs (Ensemble, New Day – Leaders of Today, Essex
   County Heroes Athletic Club, APEX – Adapted Physical Exercise Research Group) — the last
   three could not be content-verified this pass (JS-rendered partner pages, see below).
4. Direct verification fetches (own-site, independent of the two seed pages above) for: Family
   Services Windsor-Essex (APSW + Voluntary Trusteeship), Community Living Windsor, Windsor
   Essex Family Network, Windsor-Essex Down Syndrome Association, Brain Injury Association of
   Windsor Essex County, Autism Ontario West Region, Italian-Canadian HandiCapable Association,
   WETRA, Speqtra, Family Respite Services, Windsor Essex Brokerage for Personal Supports,
   Ensemble, Summit Centre, Therapeutic Learning Centre, Talk 2 Me/Connections Early Years,
   Sparks Paediatric, VBS Virtual Behaviour Services, Essential Autism Services, Behaviour
   Essentials, Back to Life Rehabilitation, Regional Support Associates (+ its `/contact-2`
   page), Amherstburg Miracle League, Riverside Miracle League Baseball, Special Olympics
   LaSalle-Windsor, Rose City Riot, Riverside Minor Hockey (Special Rangers Program article),
   All Level CrossFit, Tecumseh United FC (+ sitemap), Sarah Parks Horsemanship, Refuel Respite,
   Leslie's Support Solutions, Lola's Round Table, Freedom Respite, New Beginnings Windsor,
   Sonder Therapy, TVCC (+ `/contact-us`), `transitionplanningwindsoressex.ca` and its mirror
   `planyourtransition.com`.

### Client rotation, as the addendum requires
- Every fetch used `curl -sL --compressed` first (browser-equivalent `Accept-Encoding` handled
  automatically by `--compressed`, never set by hand, per the addendum's explicit warning).
- `freedomrespite.com` failed outright on `https://` (TLS handshake failure) — rotated to
  `http://` per the addendum's "a host with no working TLS is alive on http" rule; the `http://`
  fetch succeeded (200) but returned an ISP/hosting error page ("Error. Page cannot be displayed.
  Please contact your service provider"), confirming the site itself is dead, not merely
  TLS-broken.
- `refuelrespite.com` returned a 114-byte 200 that was a pure JS redirect
  (`window.location.href="/lander"`) — followed it manually to `/lander`, which resolved to a
  GoDaddy/Wix-style parking-lander bundle (`window._trfd.push({ap:"parking"})`) — confirmed dead
  domain, not a block.
- `lakeshoreautismservices.com` (bare and `www.`) both resolved to a Wix
  `ConnectYourDomain`/`404` error page — DNS points at Wix, no site connected. Not chased further
  with Wayback (self-imposed cap, see truncations below).

### Verified absences (with grain and method)
- **Refuel Respite** (`refuelrespite.com`) — named in JMCC's own Aug-2026 rec guide under
  "Respite Services for Adults." As of 2026-09-14 the domain is a parking-lander page. Method:
  `curl -L`, followed the page's own JS redirect target, confirmed the parking-page JS signature.
  Grain: this domain only; org may still operate under a different domain/phone/Facebook, not
  checked.
- **Freedom Respite Program** (`freedomrespite.com`) — same guide, same section. `https://` TLS
  failure both on plain curl and with a browser UA header; `http://` answers with an ISP error
  page. Verified dead as of 2026-09-14, same grain caveat as above.
- **Lakeshore Autism Services** (`lakeshoreautismservices.com`) — cited on Autism Services Inc.'s
  own community page as serving "Chatham-Kent to Windsor-Essex." Both bare and `www.` domains
  are unconnected Wix parking pages as of 2026-09-14. **Self-imposed cap: did not run a Wayback
  CDX check for a live successor domain** — flagging as a truncation, not a settled "the
  organisation itself no longer exists."
- **APEX / Essex County Heroes Athletic Club / New Day – Leaders of Today** — not an absence of
  the organisations (all three are named live on Community Living Essex County's own nav, dated
  2026), but their own partner-page CONTENT is not recoverable via `curl` — the description text
  is client-side rendered. Method: `curl -sL --compressed`, confirmed 200 + full page byte count
  (261–268 KB) but no body text past the repeated nav/analytics boilerplate on any of the three.
  **Rotation not completed to a real browser this pass** — self-imposed time cap, named as a
  truncation, not a verified absence of content.
- **Sarah Parks Horsemanship** — appears on the JMCC guide's "Equine Therapy" list alongside
  WETRA and Speqtra, but its own site (`sarahparkshorsemanship.com`, 200, 33 KB, full body read)
  contains no "therap-" or "disab-" text anywhere — reads as an ordinary horsemanship-lesson
  business. Not a domain-dead absence; a **scope absence** — the JMCC guide appears to have
  over-included it (or it dropped its therapeutic-riding framing since the guide's last update).
- **Tecumseh United FC's "All Abilities Soccer League"** — the club's own site is live and
  current (`dateModified: 2025-08-27`) with a 19-URL sitemap, but NONE of the 19 URLs mention
  "abilities," "special," or "inclusive." Grain: the sitemap only (a full site search was not
  run — the club's search box, if any, was not probed). Not a settled absence; contact route in
  the JMCC guide is a personal email + Instagram handle, suggesting the program may be
  seasonal/social-media-only rather than a permanent page on the main site.

### Truncations / self-imposed caps (per the addendum, item 9)
- Did not individually re-fetch every child URL in Community Living Windsor's or Community
  Living Essex County's own service-line navs (10 pages each) — the parent nav was treated as
  sufficient to enumerate the programme LIST (per the addendum's rule), but per-programme
  eligibility/fee detail on each child page was not independently pulled this pass.
- Did not chase a browser fetch for the three CL Essex partner pages (APEX, Essex County Heroes
  Athletic Club, New Day) whose content is JS-rendered — named as leads instead.
- Did not independently verify contact details for: Windsor-Essex Down Syndrome Association,
  Brain Injury Association of Windsor Essex County, Rose City Riot, Lola's Round Table (contact
  fields marked "not captured" in the candidate blocks above) — existence/currency were
  prioritized over contact detail given the volume of this modality.
- Did not run a browser fetch for TVCC's service-area/contact page (Drupal, JS-rendered,
  `curl` returned no "Windsor"/"Essex" text) — logged as a LEAD/possible correction, not a firm
  one.
- Did not pursue `windsoressex.cmha.ca` myself (the sub-agent cluster independently found and
  fully verified this body with a strong Dual Diagnosis Program hook — see
  `06_snowball_sub_healthline.md`), so I downgraded my own partial CMHA finding to a LEAD in my
  file to avoid asserting a thin version of what the sub-agent already verified properly.
- Did NOT enumerate 211ontario.ca or any 211-family host at any point (compliance with the
  standing ban) — one 211ontario.ca URL appeared INSIDE a quoted JMCC-guide entry (Sandwich Teen
  Action Group's listed URL was a 211ontario.ca service page) and was left uncited/unfetched;
  Sandwich Teen Action Group's own email (sandwichteen@cogeco.net, from the guide) was recorded
  instead, but the org itself was not independently verified as disability-specific and is not
  carried as a candidate here (weak, generic "youth enrichment" framing, no disability hook
  found in the guide's own one-line description) — correctly excluded, not a 211 violation.

### "I ran out of search"
No — I did not exhaust WebSearch this pass; the vast majority of this sweep was direct URL
fetching (curl) against organisations named on the two rich seed pages (JMCC's PDF, ASI's
community page, CL Essex's links/partners pages), which cost zero WebSearch budget. I did not
use WebSearch at all in my own (lead) portion of this work — every organisation was reached via
a direct URL either guessed correctly on the first try (pattern: orgname.ca/.com/.org) or named
explicitly with its URL already in the seed source.

### Tool-call count (approximate)
~90 Bash/curl calls (many multi-URL batches), ~15 Python extraction scripts (pypdf + regex text
extraction), 2 Write/Edit calls for the findings files, 2 Agent spawns. Roughly 2.5 hours
elapsed including the two sub-agents running in the background concurrently with my own work.

## Corrections filed
See "Corrections summary" at the bottom of `06_snowball.md`: `loc_regional_support_associates`
(RSA) — first-party catchment quote vs. our carried `serves_municipalities` field, both
quoted, recommendation `EDIT`; `loc_tvcc` — a possible second instance of the same pattern,
flagged as a LEAD pending a browser re-fetch of TVCC's own JS-rendered contact/service-area page.
