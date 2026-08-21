# Ottawa — Axis 5: Military-family / MFRC support — hunt record

Read/run 2026-08-21. Sub-agents spawned: **ZERO** (not permitted at my level; none used).

## Setup

1. Read the three required briefing files in full (finder brief, category-axis checklist,
   Ottawa Phase A geography). Phase A confirms Ottawa hosts NDHQ, DSO Eastern Region, and (per
   my own task brief) CFB Uplands/Carling — none of this axis's content was in Phase A itself,
   it is new territory for this sub-agent.
2. `mkdir -p notes/w1_pool/ottawa/findings` and wrote both output files immediately as
   placeholders before any research, per the brief's "write early, re-save as you go" rule.
3. `grep -i` for "military|MFRC|Veterans Affairs|CFB|forces|cafconnection" against
   `data/local_resources.csv` and `data/programs.csv` — **one hit**, `loc_borden_mfrc` (the
   Borden MFRC, a different area's already-carried row; contains the substring "cfmws" in its
   URL). Confirms nothing Ottawa-specific on this axis exists yet.

## Domain discovery

- Tried `cfmws.ca/ottawa` and `cfmws.ca/ottawa/ottawa-family-resource-centre` (guessing the
  Borden URL pattern `cfmws.ca/<base>/<base>-family-resource-centre`) — **both 404.** Ottawa
  does not follow the base-name URL pattern other CFMWS regions use.
- Pulled `cfmws.ca/sitemap.xml` (200, 147,840 bytes) and grepped for `ottawa|national-capital|
  uplands|carling` — found the section is namespaced `national-capital-region`, not `ottawa`.
  This one grep resolved the naming problem in a single call and avoided burning WebSearch on
  it.
- Also tried `cfmws.ca/mfrc` directly (guessing a directory-listing page) — **404.**
- Extracted every `cfmws.ca/national-capital-region/*` URL matching `family|mfrc|special-need|
  resource-centre|resource-center|about` from the sitemap — this produced the full working URL
  list used for the rest of the pass (military-family-services, support-to-families-with-
  special-needs, family-navigation, sensory-lending-library, veteran-family-program(-in-ncr),
  care-for-the-caregiver, transition-support, complex-needs, connect-with-mfs-ncr, etc).

## The JS-shell trap (measured directly)

Every `cfmws.ca` URL returns **HTTP 200 to a plain `curl --compressed`**, but the body is a
Kentico-driven SPA shell containing only site-wide navigation — no page-specific content. I
confirmed this by dumping full nav from three different URLs (`complex-needs`,
`sensory-lending-library`, `transition-support`) and finding the extracted text **identical
across all three for the first ~750 lines**, then nothing page-specific in the tail either — a
real instance of the brief's "proxy 200 carrying only navigation chrome" trap, on a domain the
brief did not specifically call out. **Fix: `https://r.jina.ai/https://<url>` on every
`cfmws.ca` URL** — this rendered full page-specific body text every time (confirmed 200 from
r.jina.ai on every attempt against this domain in this pass). All quoted content in the findings
file came from the r.jina.ai render, never the raw curl.

## Pages loaded via r.jina.ai (all 200, all cfmws.ca unless noted)

- `national-capital-region/military-family-services` (parent MFS-NCR)
- `national-capital-region/military-family-services/family-navigation`
- `national-capital-region/military-family-services/family-navigation/sensory-lending-library`
- `national-capital-region/military-family-services/complex-needs` — **confirmed to render the
  identical body as `family-navigation`** (a redirect/alias, not distinct content — noted in
  findings so a later agent doesn't double-count it as a second page)
- `national-capital-region/military-family-services/connect-with-mfs-ncr` — address, phone,
  staff directory, crisis-contact table (this is where the Uplands Military Community Centre
  address, 330 Croil Pvt, came from)
- `national-capital-region/military-family-services/transition-support` (Veteran Family
  Program in NCR)
- `support-services/families/children-youth/families-with-special-needs` (national page, not
  NCR-specific — used to find the Support Our Troops disability-reimbursement link and to
  confirm the national FIL is the only "Family Information Line" that exists)
- `support-services/education/education-supports/national-child-and-youth-disability-
  reimbursement-program` — full dollar figures ($2,500/yr split $1,500/$1,000) quoted in
  findings; confirmed national, not Ottawa-specific, so **not** written up as a candidate
- `support-services/families/children-youth/guide-to-working-with-military-connected-children-
  and-youth` — checked for continuity-across-postings content; **found none**
- `https://www.veterans.gc.ca/en/contact-us` — VAC's own live office directory; source of the
  VAC Ottawa Area Office, CAF Transition Centre - Ottawa, and BPA Ottawa entries
- `https://www.veterans.gc.ca/eng/about-us/organization/bureau-pensions-advocates` — BPA mandate
  page, full eligibility/no-application-form prose quoted in findings

## Blocked / failed / empty, and how handled

| URL | what happened | resolution |
|---|---|---|
| `cfmws.ca/ottawa` | 404 | Ottawa doesn't use the base-name URL pattern; found via sitemap instead |
| `cfmws.ca/ottawa/ottawa-family-resource-centre` | 404 | same |
| `cfmws.ca/mfrc` | 404 | no directory-listing page at this path |
| `www.veterans.gc.ca/eng/contact/offices` | **real 404** — VAC's own "Page Not Found" template, confirmed via r.jina.ai too (title "Page Not Found \| Veterans Affairs Canada") | wrong guessed path; the live path is `/en/contact-us`, found via WebSearch |
| `https://www.librarycat.org/lib/MFS-NCR` | 403 to plain curl; **429 "Too Many Requests" / CAPTCHA Challenge** to r.jina.ai (title returned before the block: "MFS NCR library/bibliothèque \| TinyCat") | Recorded as JS-only/blocked in findings — existence and naming confirmed via the title string alone; contents not verified |
| `support-services/families/children-youth/guide-to-working-with-military-connected-children-and-youth` via r.jina.ai second attempt (checking for a distinct URL variant) | one variant returned "# Page Not Available" | the correctly-cased URL (matching the sitemap exactly) loaded fine; noted as a near-miss, not a dead program |

No host required a WAF workaround beyond r.jina.ai; no PDF extraction was needed on this axis;
no Wayback CDX lookups were needed (nothing looked dissolved).

## WebSearch calls (2 total — well under budget)

1. `Veterans Affairs Canada district office Ottawa Ontario location address` — resolved the VAC
   Ottawa office address/phone after the guessed direct URL 404'd. Corroborated immediately
   against VAC's own `contact-us` page and the Champlain Healthline directory record.
2. `military family posting waitlist reset disability services DSO Passport Ontario continuity
   CFMWS` — returned nothing on-point (DSO Passport program and CFMWS are both indexed
   separately, no page connecting the two). Used to support the bounded absence note on the
   continuity problem, not a full verified-absence sweep.
3. `"Canadian Forces Base Ottawa" OR "CFB Uplands" OR "Connaught Range" Carling Ottawa Department
   of National Defence sites` — background/naming check only, to correct "CFB Ottawa" to the
   current administrative name (Canadian Forces Support Unit (Ottawa), Carling Campus + Uplands
   Site). Not itself a program-finding search.

**I did NOT run out of search.** 3 of ~200 WebSearch calls used on this axis. Direct URL
probing off the sitemap and r.jina.ai carried nearly all of the work, matching the brief's
guidance to lead with direct probing.

## Verified-absence disposition

**No full verified absence was written on this axis** — every sub-question either resolved to a
real candidate (MFRC-equivalent, VAC local office, BPA) or to a bounded, explicitly-flagged
partial check (the FIL-is-national finding, the continuity-problem gap — both documented in the
findings file's "checked and not elevated" / "continuity problem" sections with grain and
method stated, but neither meets the brief's full bar of an enumerated provider-set own-site
sweep, and I say so explicitly rather than dressing either up as a clean absence).

## Tool-call count and duration

Approximate: **~45 tool calls** — 1 mkdir, 2 initial placeholder Write calls, ~2 grep/Bash
checks against the repo CSVs, ~20 curl calls (sitemap fetch, URL-pattern guesses, plain-curl
status checks across ~12 final URLs), ~15 r.jina.ai fetches via curl, 3 WebSearch calls, several
Python one-liners to strip HTML/extract text, 2 final Write calls for the findings/hunt files.
Ran for roughly one working session, no long waits, no background/async calls used.

## Note on shared /tmp

Per the brief's "namespace every helper file per agent" rule: I initially wrote scratch HTML/
text dumps to bare `/tmp/*.html` and `/tmp/jina_*.txt` before noticing (via `wc -l`/`ls`-style
output) that **other filenames already existed in `/tmp` from a concurrent sibling agent's run**
(files like `jina_epilepsy_*.txt`, `jina_rosss.txt`, `jina_ldaottawa.txt` — clearly another
axis's finder working in the same session). I did not read or rely on any of those files, and my
own filenames (content-hashed from the source URL) did not collide with theirs, but this is
flagged as a near-miss: **should have used the session scratchpad path
(`/private/tmp/claude-501/.../scratchpad`) from the start**, not bare `/tmp`. No data was
corrupted or misattributed as a result, but a later run reading this hunt file should not assume
`/tmp` is a safe read surface for anything not written by itself.
