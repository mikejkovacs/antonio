# Ottawa — modality 05_news (council, staff reports, grant-recipient lists, local news)

Status: COMPLETE (first pass). Model: Sonnet 5 (claude-sonnet-5), primary agent. Two
sub-agents used, both Sonnet 5 (claude-sonnet-5), both declared explicitly on spawn, one
level deep, neither permitted to spawn further — see `05_news_hunt.md` for what each was
asked and what came back.
Area: Ottawa (single-tier City, slug `ottawa`). Read starting 2026-08-21.

Candidates below. See `05_news_hunt.md` for the full source log, absences and tool-call
count, including the "Ontario" append-to-every-search discipline (Ottawa, Illinois / Ottawa,
Kansas namesake risk).

---

## SETTLED: the Phase A open question on the OC Transpo Customer Service Centre closure banner

**Phase A flagged as unresolved:** whether the reduced-fares page's banner "For the health
and safety of our customers and staff, Customer Service Centres are closed until further
notice starting April 8" is a live, current restriction or a stale pandemic artefact — a
question that matters because setting a Community Pass / EquiPass / Access Pass discount
normally requires a Customer Service Centre visit or a phone call.

**Answer: it is a STALE PANDEMIC ARTEFACT, and it is not actually rendered on the live page
at all — it is dead markup sitting inside an HTML comment.**

Fetched directly, 2026-08-21, `https://www.octranspo.com/en/fares/reduced-fares/` (curl with
a browser User-Agent, 200, 75,165 bytes). The raw HTML shows:

```html
<!--<div id="covid-19-closure">
<p>For the health and safety of our customers and staff, Customer Service Centres are closed
until further notice starting April 8.</p>
<ul class="bulleted-list">
	<li><a href="https://www.octranspo.com/en/our-services/safe-travels/service-adjustments-covid-19#covidCSC">How to purchase or renew fare products during the closure</a></li>
</ul>
</div>-->
```

The entire block — including the "starting April 8" sentence — is wrapped in an HTML comment
(`<!-- ... -->`). It never renders in a browser. A naive text-extraction tool (a bare curl
piped through a tag-stripper, or a WebFetch that strips tags but not comments) will read this
as visible body copy, which is almost certainly what produced the "live banner" read in Phase
A — a sixth measured variant of the blocked/misleading-200 pattern (the first five are in the
finder brief): **a 200 whose body contains a genuinely dead HTML comment that reads exactly
like live content once tags are stripped naively.**

**Corroboration that Customer Service Centres are in fact operating today:** stripping
comments (not just tags) from the same live fetch, the *rendered* copy on the very same page
tells riders where to set a Youth/Pre-Teen fare discount: "You can set your fare discount at:
**The Rideau OC Transpo Customer Service Centre** / A ServiceOttawa Centre / Participating
Shoppers Drug Mart, Loblaws or Real Canadian Superstores." This is live, uncommented content
naming an operating OC Transpo Customer Service Centre (at Rideau) as a channel — i.e. the
page itself contradicts the commented-out closure banner.

**Wayback CDX confirms this is not a recent fix:** the most recent capture before today
(`web.archive.org/web/20260729034901/https://www.octranspo.com/en/fares/reduced-fares`,
2026-07-29, three weeks before this sweep) shows the identical commented-out block — so the
dead banner has been sitting inert in the source for at least that long, not something OC
Transpo just cleaned up in response to this sweep.

**Practical conclusion for Layer 1:** do not record OC Transpo Customer Service Centres as
closed or as an unavailable channel for setting a Community/EquiPass/Access Pass discount.
The Rideau OC Transpo Customer Service Centre is a live, named, currently-operating channel
per the page's own (uncommented) copy. Phone (per the Community Pass application route
already sourced in Phase A) remains the other channel. This is a correction to a *reading*,
not a correction to any row already carried (Ottawa has no rows yet — this is onboarding).

- **URLs:** `https://www.octranspo.com/en/fares/reduced-fares/` — LOADED-OK (curl + browser
  UA, 200, 75,165 b, fetched live 2026-08-21); Wayback capture
  `https://web.archive.org/web/20260729034901/https://www.octranspo.com/en/fares/reduced-fares`
  — LOADED-OK (200, 87,675 b).
- **Method:** direct curl with a Chrome User-Agent string (bare curl 403s this host per the
  brief's tooling note; a browser UA clears it), Python regex to separately test with-comments
  vs comments-stripped text, and the Wayback CDX API
  (`web.archive.org/cdx/search/cdx?url=octranspo.com/en/fares/reduced-fares&output=json&from=2024&to=2026&filter=statuscode:200&collapse=digest`)
  to date the most recent prior snapshot.
- **Confidence:** high — first-party live fetch, corroborated by an independent Wayback
  snapshot and by the page's own contradictory live copy, not inferred.

---

## Correction-class: a genuine closure (future-dated — reads true in both windows)

### Edgewood Care Centre — CLOSING, not closed
- **What it is:** A licensed Residential Services Home (a "Dom Hostel" facility, see the
  Residential Services Homes finding below) on Stevens Avenue, Overbrook, Ottawa, housing
  "just over 100" adults with physical and mental disabilities. Established 1983.
- **Who runs it:** Precision Health Group (private operator, contracted into the City's
  Residential Services Homes network).
- **Municipality:** Ottawa (Overbrook).
- **⚠ Status, phrased to read true before AND after the date:** **Edgewood Care Centre is
  closing on 30 September 2026 and is not accepting new placements.** As of this sweep
  (2026-08-21) it is still open. Do not write "has closed."
- **Why:** per the operator's own closure notice (quoted in CBC's coverage), "the building is
  old and requires upgrades that under the existing program supports made its continued use
  as a Dom Hostel home impossible... We tried to find a purchaser that would continue to
  operate the facility but could not."
- **URLs:** CBC News, "Ottawa residence for adults with special needs to close in September,"
  published 2026-06-16 — LOADED-OK via r.jina.ai (direct fetch 403'd).
- **Confidence:** high on the closure itself (named operator, named date, direct quote); the
  facility was never carried in Layer 1 (`grep -i "edgewood"` — 0 hits in both CSVs), so there
  is no existing row to correct — this is "do not add it as live," not a correction to a row.
- **Relevance:** directly implicates the City's Residential Services Homes / Domiciliary
  Hostels program below — Edgewood was one of its contracted homes, so this is a genuine
  bed-capacity loss (~100 beds) in that program's network, worth carrying as context if that
  program is modelled.
- **Provenance:** sub-agent B (news sweep), corroborated independently in this pass.
- **Already carried?** `grep -i "edgewood"` — 0 hits, both CSVs. Not carried.

---

## Candidates

### 1. ANCHOR (Alternate Neighbourhood Crisis Response)
- **What it is:** A community-led, non-police crisis-response service for mental-health and
  substance-use (MHSU) crises — dispatches trained crisis workers instead of, or alongside,
  police; provides well-being checks, referrals and connections to other services. Currently
  in a **pilot phase**, launched **August 15, 2024**.
- **Who runs it:** City of Ottawa (Community Safety and Well-Being Plan, Mental Well-Being
  priority) with operational partners Centretown Community Health Centre and Somerset West
  Community Health Centre; funded via the Ministry of the Solicitor General's
  "Ontario-Ottawa Agreement," funded **through March 2027**.
- **Which municipality:** City of Ottawa — but the boundary is a SUB-AREA, not city-wide.
- **Catchment (source's words):** as of this sweep, **Somerset and Kitchissippi wards**
  (a wider framing than the original Centretown-only pilot boundary sub-agent A found in the
  Year One staff report — the boundary itself has a dedicated page,
  `.../anchor's-boundaries`, not independently loaded this pass). ⚠ **Dated fact:** "ANCHOR
  will be expanding east at the end of Q2 2026" — as of 2026-08-21 this expansion is imminent
  but not yet confirmed complete; phrase as "expected to expand east by the end of Q2 2026,"
  never as already expanded.
- **Disability hook:** mental-health and substance-use crisis is an in-scope disability
  category per the brief; the service is explicitly framed around MHSU crisis, not general
  social need.
- **Ages:** **16+** (verbatim, "available to Ottawa residents 16+").
- **Cost / value:** free.
- **How to apply:** not an application-based program — **within the program boundary, call
  2-1-1 instead of 9-1-1** during a crisis. Outside the boundary: 9-8-8 or the Distress
  Centre of Ottawa and Region, 613-238-3311.
- **URLs:** `https://ottawa.ca/en/family-and-social-services/community-safety-and-well-being-cswb-plan/priorities/mental-well-being/alternate-neighbourhood-crisis-response-anchor/what-anchor`
  — LOADED-OK (r.jina.ai, full first-party page read); staff report (Year One Update, Nov 25
  2025 Community Services Committee): `https://pub-ottawa.escribemeetings.com/filestream.ashx?DocumentId=274394`
  — LOADED-OK via proxy per sub-agent A (direct + escribe filestream 403'd for datacentre
  egress).
- **Contact:** 2-1-1 (in-boundary crisis line); 9-8-8 or 613-238-3311 (out-of-boundary).
- **Currency evidence:** launched 2024-08-15; Year One Update presented to Community Services
  Committee 2025-11-25; mid-term evaluation expected Q2–Q3 2026 (in progress as of this
  sweep); expansion east expected end of Q2 2026.
- **Confidence:** HIGH — first-party City page read directly this pass (upgraded from
  sub-agent A's MEDIUM, which lacked a public contact number; the 2-1-1 access mechanism now
  closes that gap), corroborated by CBC News and 211Ontario.
- **Modality + provenance:** found by sub-agent A via the Community Services Committee Nov 25
  2025 agenda (Information Previously Distributed item 8.4); confirmed and deepened directly
  by the primary finder via WebSearch + a direct fetch of the City's own ANCHOR page.
- **Already carried?** `grep -i "anchor"` returns hits in both CSVs but **all are the common
  English word appearing inside unrelated program descriptions** (e.g. "anchor provider" in
  Community Living Hamilton's row) — none is the ANCHOR program. Confirmed independently.
  NOT carried.

### 2. Gloucester Association for Children with Special Needs (GACSN)
- **What it is:** Saturday recreation program (swim, sensory activities, crafts, outings) for
  youth and young adults with special needs, Saturdays during the school year 1–4pm at Bob
  MacQuarrie Recreation Complex, Orleans. 1:3 staff-to-participant ratio. CHEO Healthy Kids
  Award recipient (Help for Special Needs category).
- **Who runs it:** independent registered non-profit.
- **Which municipality:** Ottawa (Orleans).
- **Catchment:** not explicitly bounded in what was found; program is in Orleans but likely
  draws city-wide given it is City-funded recreation.
- **Disability hook:** program name and eligibility are explicitly "for children/youth/young
  adults with special needs"; corroborated on 211Ontario.
- **Ages:** own site (gacsn.org/about) says **15–30**; sources disagree in the margins
  (211Ontario snippets said 9–25 or 13–30 in different places) — use 15–30 as primary, flag
  the mismatch for whoever deep-dives this row.
- **Cost / value:** not established this pass.
- **How to apply:** email info@gacsn.org.
- **URLs:** `https://gacsn.org/` (parent, LOADED-OK via r.jina.ai; direct WebFetch 403'd but a
  plain curl got a real 200/103KB — likely just blocks WebFetch's crawler UA specifically) ·
  `https://gacsn.org/about/` (child, LOADED-OK via proxy) · `https://gacsn.org/contact-us/`
  (child, not yet loaded).
- **Contact:** info@gacsn.org; 27 Rich Little Dr, Ottawa ON K1V 9Y2 (per 211 listing, not
  independently confirmed on gacsn.org itself).
- **Currency evidence:** named 2024 Recreation Renewable Funding recipient, **$13,869**, in
  the City's own "2024 Recreation Funding Summary" tabled at Community Services Committee
  2025-11-25 — confirmed active as recently as the 2024 funding year, reported in a late-2025
  committee document.
- **Confidence:** MEDIUM-HIGH — org independently listed on 211Ontario/CNEO/eMentalHealth.ca
  and is a confirmed current City funding recipient; fee and exact age-band need direct-source
  confirmation.
- **Modality + provenance:** sub-agent A, via the "2024 Recreation Funding Summary" (escribe
  DocumentId=274384) attached to the Nov 25 2025 CSC agenda item 8.1.
- **Already carried?** `grep -i "gacsn\|gloucester association"` — 0 hits, both CSVs. Not
  carried.

### 3. National Capital Able Sail Association (NCASA)
- **What it is:** volunteer-run adaptive/accessible sailing program for people with
  disabilities, in partnership with the Nepean Sailing Club, Ottawa-Gatineau region.
  Demonstration sails, lessons, social events/regattas, and bursaries (George Simpson Legacy
  Fund) for sailors of limited means.
- **Who runs it:** independent non-profit, partnered with Nepean Sailing Club, the Ottawa
  Inclusive & Para Sport Expo, and the National Capital Sports Council for the Disabled.
- **Which municipality:** Ottawa (Nepean, west end); cross-border reach into Gatineau QC
  noted, Ontario-side base is Ottawa.
- **Catchment (source's words):** "affordable sailing opportunities to people who are
  disabled" in "the Ottawa-Gatineau Region."
- **Disability hook:** "dedicated to fostering inclusive and barrier-free sailing experiences
  for individuals with physical disabilities" (own site).
- **Ages:** not established this pass.
- **Cost / value:** not disclosed on the page fetched; bursary/travel subsidy available via
  the George Simpson Legacy Fund.
- **How to apply:** not detailed on the page fetched; directs to Nepean Sailing Club's
  Adaptive Sail Program and a contact form.
- **URLs:** `https://ncasa.ca/` — LOADED-OK; a Programs/Registration subpage not yet loaded.
- **Contact:** 3259 Carling Avenue, Ottawa, ON K2H 1A6; contact form on site.
- **Currency evidence:** named 2024 Recreation Renewable Funding recipient, **$6,512**
  (Sports category), same Nov 25 2025 committee document set as GACSN.
- **Confidence:** MEDIUM-HIGH — corroborated independently on 211Ontario, CNEO, CanadaHelps,
  champlainhealthline.ca and the AbleSailNetwork member list; confirmed current City funding
  recipient. Fee/age/apply details thin.
- **Modality + provenance:** sub-agent A, same funding summary as GACSN.
- **Already carried?** `grep -i "able sail\|ncasa"` on programs.csv found ONE existing row —
  `prog_rhyc_able_sail` (RHYC Able Sail, **Hamilton**, Royal Hamilton Yacht Club) — a
  DIFFERENT organisation in a different city, NOT a duplicate. NCASA/Ottawa is NOT carried.

### 4. Lotus Centre for Special Music Education (Lotus Music)
- **What it is:** adapted/adaptive music education (private/group lessons, after-school
  programs, camps, workshops) for "the special needs community" — "people of all abilities" /
  "diverse learning needs at every age." Registered charity, internationally recognized in
  adapted music education.
- **Who runs it:** independent registered charity; Executive Director Dr. Erin Parkes.
- **Which municipality:** Ottawa (1002 Beaverbrook Rd Suite 13, Kanata).
- **Catchment:** no stated geographic limit found.
- **Disability hook:** explicit — the org's entire mission is adapted music education for
  people with developmental disorders/learning disabilities; the City's own "2024 Cultural
  Funding Summary" separately names "persons with disabilities," "people with visible and
  invisible disabilities," "non-ambulatory persons," and "D/deaf people" among its priority
  equity-seeking groups (general context for the whole Cultural Funding program, not
  Lotus-specific).
- **Ages:** search-summary said "age 2–adult" — NOT independently verified on lotusmusic.ca
  itself in this pass (site copy fetched said "at every age" without a specific number).
- **Cost / value:** not established this pass.
- **How to apply:** site directs to a "Programs" page, not independently loaded.
- **URLs:** `https://lotusmusic.ca/` (parent; the older `lotuscentre.net` domain now
  301-redirects here, both LOADED-OK) · `https://www.institute.lotuscentre.net/` (a separate
  "Institute" subdomain, possibly a practitioner-training arm distinct from direct service —
  not disambiguated, flag for the deep-dive).
- **Contact:** info@lotusmusic.ca, +1 613-801-0031.
- **Currency evidence:** named 2024 Cultural Funding recipient, **$29,000 total** ($14,000
  annual operating + $15,000 capacity building), same Nov 25 2025 committee document set;
  site copyright footer reads "© Lotus Centre 2026" (actively maintained into 2026).
- **Confidence:** MEDIUM — org and funding-recipient status solid; the domain change and the
  separate "Institute" subdomain need disambiguation before modelling as a row (same service?
  training arm? different legal entity?).
- **Modality + provenance:** sub-agent A, "2024 Cultural Funding Summary" (escribe
  DocumentId=274382), same CSC Nov 25 2025 agenda item 8.1.
- **Already carried?** `grep -i "lotus centre\|lotus music\|lotusmusic"` — 0 hits, both CSVs.
  Not carried.

### 5. Ottawa-Carleton Association for Persons with Developmental Disabilities (OCAPDD)
- **What it is:** a major community developmental-services agency, Ottawa's rough equivalent
  of a Community Living chapter — supports "hundreds of persons with developmental
  disabilities in every aspect of life" (per its own OBJ profile).
- **Who runs it:** itself — a registered non-profit.
- **Which municipality:** City of Ottawa and Cornwall, per its own stated purpose: "support
  community integration and personal well-being of adults with developmental disabilities
  within the City of Ottawa and Cornwall."
- **Catchment:** City of Ottawa + Cornwall.
- **Disability hook:** serves "adults with developmental disabilities" — explicit.
- **Ages:** adults (18+ is the standard for agencies of this type; not independently confirmed
  with an eligibility page this pass).
- **Cost / value / how to apply:** not established this pass — likely via DSOER referral (see
  below) as the standard front door.
- **URLs:** `https://www.ocapdd.on.ca/` — search-snippet only, not independently fetched (a
  clean top search result) · `https://obj.ca/ottawa-carleton-association-for-persons-with-developmental-disabilities/`
  — LOADED-OK.
- **Contact:** not captured this pass.
- **Currency evidence:** named as an active coalition member in a CBC article dated
  **2026-03-10** ("Support system for Ontarians with developmental disabilities on 'verge of
  collapse': coalition") — CEO David Ferguson quoted directly, confirming current operation.
  ⚠ **Do NOT let the 2026 OPSEU strike (see Dated events below) downgrade this org's
  confidence** — per the brief's labour-disruption ruling, no City-of-Ottawa-proper OCAPDD
  strike action in 2026 was confirmed (only a stale 2022 CUPE 1521 dispute, unrelated), and
  even if it had been, a strike does not change the org's existence or currency.
- **Confidence:** HIGH that the org exists, is Ottawa-based, disability-specific and currently
  operating; MEDIUM on program-level detail (not fetched this pass).
- **Modality + provenance:** sub-agent B, via the CBC "verge of collapse" article and an OBJ
  site search.
- **Already carried?** `grep -i "OCAPDD\|Ottawa-Carleton Association"` — 0 hits, both CSVs.
  Not carried.

### 6. L'Arche Ottawa
- **What it is:** a supportive community for adults with intellectual disabilities — the
  Ottawa chapter of the international L'Arche federation.
- **Who runs it:** itself, part of the L'Arche federation.
- **Which municipality:** Ottawa.
- **Catchment / disability hook / ages / cost / how to apply:** not independently established
  this pass beyond the federation's standard intellectual-disability model — needs a direct
  fetch of the org's own site before this is row-ready.
- **URLs:** none fetched this pass — no direct L'Arche Ottawa URL captured.
- **Contact:** not captured.
- **Currency evidence:** Board Chair John Rietschlin quoted directly in the same CBC article
  as OCAPDD (2026-03-10): "Imagine trying to live in your own home with the salary that you
  might have earned in 1993 [but] with the expenses of 2025" — confirms the org is currently
  operating and under financial strain as of that date.
- **Confidence:** MEDIUM — identity, city and disability focus solid (a named, quoted board
  chair in a credible outlet), but no program/eligibility/URL/contact independently verified.
- **Modality + provenance:** sub-agent B, CBC "verge of collapse" article.
- **Already carried?** `grep -i "L'Arche Ottawa"` — 0 hits, both CSVs. Not carried. (Other
  Ontario L'Arche chapters not checked — this grep is Ottawa-specific.)

### 7. ABLE2 (formerly Citizen Advocacy Ottawa; absorbed Reach Canada in 2023)
- **What it is:** per its own site, "the only organization in Ottawa that supports people of
  all ages across the disability spectrum and their families to live life as valued members of
  the city." Runs a "Matching Connect Program" (peer/advocate matching) and, since the 2023
  Reach Canada merger, **Reach Legal Services** — up to 3 hours of free legal help via a
  roster of ~224 lawyers/mediators/paralegals for people with disabilities.
- **Who runs it:** itself — Ottawa non-profit.
- **Which municipality:** Ottawa.
- **Catchment:** City of Ottawa (all ages, cross-disability).
- **Disability hook:** explicit — cross-disability, all ages.
- **Ages:** "people of all ages" — spans 0–65+ per own description; confirm any floor/ceiling
  directly before modelling.
- **Cost:** advocacy/legal referral services read as free; not independently confirmed for
  ABLE2 specifically beyond the Reach Canada legacy framing.
- **How to apply:** not established this pass.
- **URLs:** `https://www.able2.org/` (not independently fetched — search-snippet only, but
  well-maintained per multiple dated 2025/2026 indexed news items) ·
  `https://www.able2.org/able2-moves-to-fully-remote-operations/` (search-snippet, dated
  2025-09-01) · `https://obj.ca/reach-canada-recognized-for-42-years-and-joins-able2/` —
  LOADED-OK.
- **Contact:** **1554 Carling Ave., PO Box M015, Ottawa, ON K1Z 7M4** — ABLE2 moved to fully
  remote operations starting **September 1, 2025**; the old 312 Parkdale Avenue address is
  defunct as of that date. ⚠ if any other modality or future source surfaces the old
  Parkdale address (for ABLE2 or its legacy name Citizen Advocacy Ottawa), it is WRONG as of
  2025-09-01 — flag as a correction, not an addition.
- **Currency evidence:** "ABLE2 Moves to Fully Remote Operations" (own site, dated
  2025-09-01); expanded its Matching Connect Program via a **$347,800 OTF grant** from the
  Ontario Government, June 2025; "Voices of ABLE2" podcast launched October 2025; free
  financial-literacy series launched February 2026.
- **Confidence:** HIGH on identity/currency/contact (multiple dated, first-party facts through
  Feb 2026); MEDIUM on full program/eligibility depth (able2.org itself not independently
  fetched this pass).
- **Modality + provenance:** sub-agent B, WebSearch + the OBJ Reach Canada/ABLE2 merger
  article.
- **Already carried?** `grep -i "able2\|able 2"` and `grep -i "reach canada"` — 0 hits, both
  CSVs. Not carried.

### 8. City of Ottawa — Residential Services Homes (Domiciliary Hostels)
**This is the standing coverage-grid gap the coordinator flagged: Hamilton's equivalent
(`prog_hamilton_rcf_subsidy`, "formerly the Domiciliary Hostels program") IS carried; Ottawa's
is not.** Verified directly (not from a search snippet) by the primary finder — two first-party
`ottawa.ca` pages fetched in full via r.jina.ai this pass.

- **What it is:** a municipal per-diem subsidy program that helps low-income adults afford
  room, board and some care in a licensed **Residential Services Home** (the modern name for
  what used to be called a Domiciliary Hostel). Applicants "must be willing to live in a group
  setting while sharing a room with one or more adults."
- **Who runs it:** City of Ottawa (single-tier), Community and Social Services.
- **Which municipality:** Ottawa. The City's own home-list page shows homes organised into
  five zones — Downtown, East, Rural Ottawa (East), South, West, Rural Ottawa (West) — the
  Downtown zone alone names three homes (Cornerstone – women only, Glebeview Residence,
  Watford House – women only).
- **Catchment:** City of Ottawa residency required for admission (see eligibility below).
- **Disability hook — VERBATIM (Admission assessment):** a person must "Be a resident of the
  City of Ottawa," "Be 18 years of age, or older," and "**Be a person living with psychiatric,
  developmental, physical illness and/or disability or frailty**." Also: "voluntarily agree to
  accept placement"; immigration status other than visitor/student/temporary-work/sponsored;
  able to "live in a group setting and display safe, respectful, and non-violent behaviour";
  able to "bathe, dress, take care of one's toileting or qualify for community care services to
  manage these needs independently"; able to "walk and change position or use an assistive
  device to move and change position independently" (⚠ a hard mobility exclusion, same shape
  as the Hamilton row's mobility clause); manage outings/transportation independently (unless
  rural-location services are offered); compliant with medication/treatment or medically
  stable; compliant with any court-ordered plan/community treatment order; manage
  alcohol/substance use responsibly (or be compliant with a prescribed treatment program);
  manage finances independently or consent to Power of Attorney/Public Guardian/Operator
  money-management.
- **Ages:** 18+ (verbatim, "Be 18 years of age, or older").
- **Cost / value — VERBATIM:** "Eligibility for a subsidy" requires "limited financial
  resources" and evidence "they have applied for all available income." **Ontario Works and
  ODSP recipients are deemed financially eligible for the subsidy automatically.** Others
  qualify if assets are under **$40,000** and current net monthly income is under
  **$2,101.07** (subject to change). Couples are treated as separate applicants regardless of
  living situation. Subsidized residents "contribute their monthly income to board and lodging
  costs less **$149** for personal needs" (i.e. a $149/month personal allowance, structurally
  identical to Hamilton's $150/month allowance).
- **How to apply — VERBATIM process:** read the Instruction Guide PDF
  (`app06.ottawa.ca/online_services/forms/residents/social-services/housing/cs-rs892_en.pdf`)
  before applying; complete an admission assessment and a financial assessment; a Residential
  Care Service Worker verifies the information and, if approved, coordinates placement by
  "matching the resident's unique profile to the services/features offered within the
  database of residential services homes." If declined for a subsidy, the applicant is
  contacted with reasons and may appeal.
- **URLs:**
  - `https://ottawa.ca/en/family-and-social-services/financial-and-social-assistance/apply-financial-assistance/residential-services-homes`
    — LOADED-OK (r.jina.ai, full eligibility/cost/process content extracted, 4,220 bytes).
  - `https://ottawa.ca/en/family-and-social-services/housing-and-homelessness/residential-services-homes/residential-services-homes-ottawa-region?page=1000445` (East zone, likely
    Edgewood's zone) — JS-only: the zone-listing accordion did not render via r.jina.ai (only
    nav chrome came through); NOT independently confirmed whether Edgewood is still listed —
    would need a browser render to settle.
  - `https://ottawa.ca/en/family-and-social-services/housing-and-homelessness/residential-services-homes-domiciliary-hostels` — 404 (a guessed URL; the real parent is
    `.../residential-services-homes` without the "-domiciliary-hostels" suffix — corrected via
    the working virtual-tour child page's breadcrumb).
  - `app06.ottawa.ca/online_services/forms/residents/social-services/housing/cs-rs892_en.pdf`
    (Instruction Guide) — linked, not independently fetched this pass.
- **Contact:** not independently captured this pass — the apply page routes through 3-1-1 /
  ServiceOttawa generally, no program-specific direct line found.
- **Currency evidence:** page fetched live 2026-08-21, `Published Time` header on the r.jina
  fetch reads "Fri, 21 Aug 2026" (today); directly and urgently relevant because of the
  Edgewood Care Centre closure above — Edgewood operated as a Dom Hostel home in this exact
  program's network, so a ~100-bed loss is landing in it on 2026-09-30.
- **Confidence:** HIGH on eligibility/cost/process (verbatim from two first-party pages read
  directly, not a search snippet); MEDIUM on the current full home list (only the Downtown
  zone's three names were independently confirmed; four other zones exist but their listings
  didn't render via the proxy).
- **Modality + provenance:** surfaced indirectly by sub-agent B via the Edgewood closure
  story; the full eligibility/cost/process detail in this block was independently fetched and
  verified directly by the primary finder (not carried over from sub-agent B's
  search-snippet-only version).
- **Already carried?** `grep -i "domiciliary hostel"` on programs.csv returns exactly one hit
  — Hamilton's `prog_hamilton_rcf_subsidy`, whose own notes explicitly say "formerly the
  Domiciliary Hostels program," confirming this is a recognised program TYPE already in the
  data model, just not yet instantiated for Ottawa. `grep -i "residential services homes"` —
  0 hits, both CSVs. **Ottawa's instance is NOT carried — this is a genuine, standing coverage
  gap, not a duplicate risk.**

### 9. CHEO Extensive Needs Service (ENS) / Integrated Pathway for Children and Youth with Extensive Needs
- **What it is:** a pilot program (began April 2023) providing a single coordinated point of
  access and a multi-disciplinary team (neurologist, psychiatrist, developmental pediatrician,
  clinical psychologist, behaviour analysts, social worker/youth counsellor) for children and
  youth with co-occurring medical, physical, developmental and/or social-vulnerability
  complexity. Offered at three sites: CHEO (Ottawa), Holland Bloorview (Toronto), McMaster
  Children's Hospital (Hamilton).
- **Who runs it:** CHEO, in partnership with the other two hospitals and provincial funding.
- **Which municipality:** Ottawa (CHEO site); the program is multi-site/provincial in
  structure — say so explicitly per the brief's "bodies serving this area from outside it"
  rule (and the reverse: Ottawa serving other areas too).
- **Catchment:** general framing is "children and youth with complex special needs... in
  Ontario," via the CHEO node for the Ottawa/Eastern catchment.
- **Disability hook:** explicit — "multiple medical, social, physical and neurodevelopmental
  health needs."
- **Ages:** children and youth (upper bound not established this pass).
- **Cost:** not established — hospital-based programs of this kind are typically
  publicly/OHIP-funded, not independently confirmed.
- **How to apply:** not established this pass — "following a comprehensive evaluation of
  needs to assess eligibility."
- **URLs:** `https://www.cheo.on.ca/en/clinics-services-programs/extensive-needs-service.aspx`
  — search-snippet only, not independently fetched this pass ·
  `https://www.cheo.on.ca/en/news/connecting-children-and-youth-with-specialized-care.aspx` —
  search-snippet only.
- **Contact:** not captured this pass.
- **⚠ Related, future-dated fact (do NOT conflate with the program above being open today):**
  the separate **CHEO Integrated Treatment Centre** (already known to this project from Phase
  A as under construction, groundbreaking 2025-04-24) has a NEW dated fact this modality
  surfaced: its final structural beam was raised **2026-03-11**, and it is expected to
  consolidate services currently spread across **eight** separate CHEO locations into one
  200,000-sq-ft building, **expected operational in 2028**. As of today (2026-08-21) CHEO's
  services remain spread across those eight locations — phrase any reference as "CHEO is
  building a new Integrated Treatment Centre, expected to open in 2028, that will bring
  together services currently delivered across eight separate locations," never as already
  consolidated, and never assume the 2028 date held without re-checking closer to the date.
- **Confidence:** MEDIUM — program existence, hook and site clearly established via CHEO's own
  site, Holland Bloorview's own site, and construction-trade press; operational/eligibility/
  application detail not independently fetched this pass.
- **Modality + provenance:** sub-agent B, WebSearch.
- **Already carried?** `grep -i "extensive needs"` — 0 hits, both CSVs. `grep -i "cheo"` on
  programs.csv returns one coincidental substring hit (`prog_enhanced_respite`, not actually
  about CHEO as an org — flagged by sub-agent B as unverified, worth a second look but not
  chased further this pass) and 0 hits on local_resources.csv. **CHEO as an institution, and
  this specific program, are not currently carried for Ottawa.** (Phase A already carries
  CHEO as the `ctc_name` value and covers the Integrated Treatment Centre's construction —
  this candidate is the DISTINCT Extensive Needs Service program plus the incremental
  construction-timeline facts above, not a duplicate of Phase A's CTC material.)

---

## Corroboration only — substantially already documented in Phase A, not new candidates

These two bodies surfaced independently in this modality's news/provincial sweep, but Phase A
(`00_phase_a.md`) already carries them in detail (address, phone, catchment, operator). Listed
here so the verifier does not double-count them as fresh finds — only the INCREMENTAL facts
below are new.

- **Developmental Services Ontario — Eastern Region (DSOER / operated by Service Coordination
  Support, SCS).** Phase A already has the office address (507–1400 boul. St. Laurent, Ottawa,
  K1K 4H4), phone (1-855-376-3737 / 1-855-DSO-ERDS), and catchment. **New from this sweep:**
  the eligibility prose "Applicants must be 18+ years old, live in the Eastern Region, and have
  a developmental disability confirmed by psychological assessment. Individuals can begin the
  process at age 16 to prepare for services at 18," the application route (online referral at
  `scsonline.ca/en/intake/application-dsoer/`, then two 3-hour in-person assessment meetings,
  bring two people who know the applicant well), and waitlist scale context from a dated CBC
  article (2026-03-10): **~52,000 Ontarians on developmental-services waitlists provincially,
  ~5,000 in Eastern Ontario/Ottawa.** `grep -i "developmental services ontario"` confirms rows
  exist for Toronto, Central East, Central West and Hamilton Niagara regions but **no Eastern
  Region / Ottawa row** — so while Phase A documents the body, it is not yet an instantiated
  Layer 1 row either; this modality's contribution is the eligibility/apply detail + currency.
- **March of Dimes Canada — Eastern Region Passport Office.** Phase A already has the full
  address, phones, and the two-hop DSO→MoDC routing model. **New from this sweep:** system-wide
  2026 Ontario Budget context (tabled 2026-03-26) — "an additional $407 million over three
  years" for rising operational costs — applies province-wide, not Ottawa-specifically dated,
  so treat as background, not a local currency fact.

---

## Judgment call flagged for the verifier — likely OUT of scope

- **PPRC (Performance Plus Rehabilitative Care Inc.)** — a bilingual, Canadian-owned
  **private, for-profit** vocational-rehabilitation company (since 1994), offering assessment
  and "adjustment to disability" / vocational rehabilitation for people re-entering the
  workforce, plus fee-based employer-side Disability Awareness training. Explicit disability
  hook ("self-identify as living with a disability or injury"), Ottawa HQ (150 Elgin Street,
  10th Floor, K2P 1L4; 1-800-427-6214 / 613-748-3220). **The brief's OUT-of-scope list
  explicitly excludes "private businesses"** and PPRC is one (not a charity/non-profit, and no
  government contract comparable to Lifemark's Para Transpo assessor role was found tying it
  to a public program). No 2025-2026-dated news hook was found either — it surfaced via a
  general OBJ site search, not a dated news item, which is off-brief for a news modality.
  Recommend EXCLUDING unless the verifier finds a government-funding/contract link this pass
  did not. `grep -i "pprc"` — 0 hits, both CSVs.

---

## Dated events / refresh triggers (NOT corrections — per the labour-disruption ruling)

1. **Ontario-wide OPSEU / community-developmental-services strike (labour disruption — does
   NOT go into rows, does NOT downgrade any org's confidence).** ~4,500 OPSEU-represented
   workers across ~21–27 Ontario community/developmental-services agencies walked out starting
   **2026-05-25**, demanding retroactive Bill 124 pay redress and stable funding; as of
   2026-08-06 (most recent sourced update) it was a "months-long strike" with ~21 agencies
   still on picket lines (two, in Hamilton and Peterborough, had settled by then). **Ottawa
   Valley/Renfrew-Arnprior confirmed** picketing (104.9 Pembroke Today, 2026-05-25) — within
   the DSO Eastern Region catchment but NOT confirmed to be the City of Ottawa itself. No
   2026-dated City-of-Ottawa-proper agency strike was independently confirmed (the only OCAPDD
   strike reference found was a stale, unrelated 2022 CUPE 1521 dispute). **Per the owner
   ruling: this is a dated refresh trigger only.** Whoever models OCAPDD, L'Arche Ottawa, or
   any Ottawa developmental-services agency in the next 6–12 months should re-check whether
   that specific agency was a struck employer, but must NOT treat this sweep's org candidates
   (OCAPDD, L'Arche Ottawa) as lower-confidence or "don't ship" because of it — the agencies
   exist and are current regardless of the labour action.
2. **"System on verge of collapse" — coalition warning, context only, not an event to
   correct.** CBC News, 2026-03-10. Quotes from OCAPDD's CEO and L'Arche Ottawa's Board Chair
   (see candidates #5–6 above) establish that Ottawa-area demand for developmental services
   (gatekept by DSOER) substantially exceeds supply — relevant as a "long waitlist" caveat for
   any Ottawa developmental-services row, not a defect in any specific org's data.
3. **CHEO Integrated Treatment Centre** — see candidate #9's tense-safe phrasing above.
   Expected 2028; not yet open.
4. **ANCHOR expansion east** — expected end of Q2 2026; see candidate #1.
5. **OC Transpo / Para Transpo 2026 operational updates** (refresh-trigger facts on an
   already-known service, not a defect): fare change effective 2026-01-01 (already known via
   Phase A); comprehensive fare-structure review published 2025-11-21; 41 new Para Transpo
   minibuses in service, 10 more on-demand-transit buses targeted for Q4 2026; **new senior
   benefit** — seniors paying per-ride on Para Transpo now receive an automatic credit for 4
   free trips/month via a registered Presto card, refunded as a Presto credit; Para Transpo
   ridership ~878,000 riders Nov 2024–Oct 2025 (+3.6% YoY); OC Transpo Community Pass "no
   longer" requires renewal every two years (an ongoing policy, not a one-time event — Phase A
   already has this). All confirm Phase A's transit material is current; none of it is new
   candidate material.
6. **Snow Go / Snow Go Assist 2025/2026 season** — application deadline was 2025-11-28; as of
   this sweep (2026-08-21) that season's window is closed and the 2026/2027 cycle had not yet
   reopened — this is a normal annual cycle, phrase as such, never as a program end. (Program
   itself already fully documented in Phase A.)
7. **The "My Rec Pass" recreation fee restructuring** and the OC Transpo Customer Service
   Centre banner settlement are covered above/in the hunt file — both currency evidence, not
   candidates.
8. **Federal Canada Disability Benefit payment glitch, August 2025** (Le Droit, 2025-08-22) —
   a federal (not municipal) technical delay to some CDB payments, described as affecting "a
   limited number of payments" and resolved. Minimal Ottawa-municipal relevance; flagged only
   because "Ottawa" in the French-Canadian press headline meant the federal government, not
   City Hall — the opposite-direction version of the Ottawa/Illinois/Kansas namesake trap.
   Ontario confirmed 2025-05-27 it will not claw back the CDB against ODSP (provincial
   context, already broadly known).

---

## Follow-up not completed this pass (honest, not a converged sweep on every thread)

- **Community Funding Framework — Sustainability Fund / Project Funding / Community Safety
  and Well-Being Fund name-and-amount recipient lists.** The $34M/140-org 2024 aggregate
  figure is confirmed (City's own "Community Funding Annual Report 2024"), and the *program
  index* (8 disclosure portfolios: Rural, Recreation, Other, Planning, Environment, Economic
  Development, Culture, Social; the Social portfolio lists 11 named programs including
  Sustainability Community Funding, Project Funding, Community Safety and Well-Being Fund,
  Emergency Funding, Emerging Community Need Funding) was confirmed directly at
  `https://ottawa.ca/en/city-hall/budget-finance-and-corporate-planning/funding/community-and-social-support-funding/100`
  (LOADED-OK via r.jina.ai — program/department/owner table read in full) — but the actual
  **name+amount recipient table** for these streams did not render through either r.jina.ai or
  a direct curl (Incapsula-blocked even with a browser UA on this specific ottawa.ca path;
  likely a JS widget or a linked spreadsheet/PDF not exposed in plain HTML). Also tried Ottawa's
  Open Data / ArcGIS Hub portal (`open.ottawa.ca`) directly and via a guessed dataset slug —
  both returned JS-shell 200s with no extractable content (a trap-5 "proxy 200 carrying only
  chrome" variant). **This is a thin result, not a verified absence** — the disclosure document
  plausibly exists as a separate PDF/spreadsheet per the page's own text ("reported... annually
  by June 30th... on Ottawa.ca pages"); it would need either a browser render (Chrome MCP) or a
  targeted search for the specific year's linked file to close out. Not chased further this
  pass — stopping here per the coordinator's instruction rather than let a partial sweep read
  as converged. The Recreation and Cultural funding streams' 2024 name+amount lists WERE
  obtained in full (see candidates #2–4 above) — only the three larger Social-portfolio streams
  remain open.
