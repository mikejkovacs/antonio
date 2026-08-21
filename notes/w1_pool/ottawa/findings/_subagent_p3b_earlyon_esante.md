# P3b — GAP A: EarlyON (City of Ottawa first-party list) · GAP B: eSanteMentale.ca / eMentalHealth.ca

Agent: **Opus (claude-opus-5)**, sub-agent of `14_pass3_named_gaps`. Date: **2026-08-21**.
Hunt record: `_subagent_p3b_earlyon_esante_hunt.md` (same directory).
Sub-agents spawned: **NONE** (forbidden by my task).

---

## HEADLINE — read this before the blocks

**GAP A is ENUMERATED and it produced almost no disability-hooked candidates. That is the finding,
not a failure of the sweep, and I am not going to pad it.** The City of Ottawa's own EarlyON page
is an **operator list with no programme detail whatsoever** — no addresses, no site names, no
streams, no eligibility prose. It cannot yield a special-needs candidate because it contains no
programme text to carry one.

What the gap produced instead is **infrastructure**: the City delegates site-level EarlyON data to
the Province, and following that delegation lands on a **first-party, un-gated, dated, machine-
readable provincial feature service carrying all 95 Ottawa EarlyON sites** with operator, address,
postcode, phone, extension, per-day hours, and Francophone/Indigenous flags — **whose
`lastEditDate` is today, 2026-08-21 18:43 UTC.** That supersedes the uOttawa ArcGIS layer this
sweep has been relying on, and it settles the "every EarlyON site list in play is stale" problem
that motivated my task.

**GAP B is CLOSED — terminally, and by the publisher's own instruction.** `robots.txt` on all four
hostnames carries a literal `User-agent: ClaudeBot` / `Disallow: /`. Combined with the CAPTCHA
already measured, that is the publisher declining twice, in two mechanisms. I honoured it and
stopped. **UNSWEPT, not empty.**

---

## GAP A — the City of Ottawa's EarlyON list

### A.1 Enumerated? YES. Which client? A real browser (Chrome MCP).
`ottawa.ca/en/family-and-social-services/childrens-services/earlyon/find-earlyon-centre`
— **LOADED-OK** via `mcp__claude-in-chrome__get_page_text`, full article recovered first try.

⚠ **The URL in my task was wrong** and a future agent will 404 on it. Task said
`/children-and-families/earlyon-child-and-family-centres/find-earlyon-centre`; the live path is
**`/childrens-services/earlyon/find-earlyon-centre`**. See hunt record §A.1.

⚠ **`search.ottawa.ca/svc/v1/Search` — the zero-WebSearch REST route in my playbook — was
returning HTTP 503 all through this run** (three distinct queries). Not a block; the service
itself was down. Re-test it another day rather than striking it from the playbook.

### A.2 What the page contains — and the three things it does NOT
**Contains:** 20 operator names, grouped under 7 City "service areas" (Central · Central east ·
Central south · Central west · East · South · West). Each name links to that operator's own
EarlyON page. Plus a sibling page listing **5 Indigenous-led operators**. Total **25 operators**.

**Does NOT contain:** (1) any site name, address, phone or hours — *"Use this map to find an
EarlyON Centre near you"* is the entire site-level content; (2) any programme, stream or
eligibility prose, so no disability hook is discoverable here even in principle; (3) **any date** —
no `Last updated`, no `<time>` element, no date meta tag. **Given the May 2026 Expression of
Interest, an undated operator list is a live hazard: nothing on the page tells a reader whether it
predates or postdates the re-let.**

**The 20 (mainstream/francophone):** Centretown CHC · Les Services à l'enfance Grandir ensemble ·
Mothercraft Ottawa · Ottawa-Carleton DSB · Somerset West CHC · Global Child Care Services ·
Ottawa Catholic SB · Parent Resource Centre · Centre des services communautaires Vanier ·
Services à l'enfance et à la famille La Coccinelle · Andrew Fleck Children's Services ·
South East Ottawa CHC · Carlington CHC · Centrepointe Childcare Services ·
Nepean Rideau Osgoode CRC · Pinecrest-Queensway CHC · Orléans-Cumberland CRC ·
City View Centre for Child and Family Services · Rural Family Connections · Western Ottawa CRC.

**The 5 (Indigenous-led, sibling page, LOADED-OK):** Inuuqatigiit Centre for Inuit Children, Youth
and Families · **Makonsag Aboriginal Head Start** · Odawa Native Friendship Centre ·
Tungasuvvingat Inuit · Wabano Early Years Drop In.

### A.3 ⭐ THE FIND — the Province's official EarlyON feature service (un-gated, dated TODAY)
The City's map link does **not** go to the City and does **not** go to the uOttawa ArcGIS layer.
It goes to `ontario.ca/page/find-earlyon-child-and-family-centre` (**LOADED-OK**, and that page
**does** date itself: *"Updated: March 05, 2026 · Published: January 11, 2018"*). Its map is an
iframe → `ontario.ca/libraries/arcgis-map/static/arcGIS-map-en.html` → web map id
`3e458f44ead34c23abd8a62915d9690b` → resolved through the ArcGIS sharing REST API to:

```
https://services8.arcgis.com/xAjAvcVLYynnNcQ7/arcgis/rest/services/
        EDU_EarlyON_child_and_family_centres_PROD_EN_ViewLayer/FeatureServer/0
```

- **Owner: `andrew.wang4_TBS`** — Government of Ontario **Treasury Board Secretariat**. First-party.
- **`lastEditDate` = 1787337806501 = 2026-08-21 18:43 UTC — TODAY.** It **postdates the May 2026
  EOI**, unlike every other list in play (the City's page is undated; the ontario.ca HTML page says
  March 2026; the uOttawa layer is undated).
- **95 Ottawa sites** (`Locality = 'City Of Ottawa'`), **25 real operators** — this independently
  corroborates the 25 I derived from the City's two pages, from a completely separate source.
- Fields per site: `CentreName, LegalName, StreetAddress, PostalCode, Telephone, TelephoneExt,
  URL, Latitude, Longitude, Francophone, Indigenous`, plus **13 day-slots of opening hours**.
- Plain `curl`, no auth, no WAF, no WebSearch budget. `maxRecordCount` 1000; 95 < 1000 so the pull
  is complete, and `exceededTransferLimit` was null — **this is a true enumeration, not a capped
  search.**

**Recommendation to the parent: this service, not the uOttawa layer, is the Ottawa EarlyON
site-level source of record**, and it is cheap enough to re-pull on every freshness pass.

### A.4 NEW / CHANGED vs the 104-feature uOttawa ArcGIS set
Matched address-token-wise (leading numbers ∩ + street-name words ∩; the ArcGIS `Address` field
carries a `" Ottawa, ON"` suffix that defeats naive normalisation — see hunt record).

- **One NEW OPERATOR: `Makonsag` (297 Olmstead St, K1L 7J9, 613-724-5844).** Present on the City's
  Indigenous page and in the live provincial layer; **absent from the ArcGIS layer entirely.**
  That is the whole of the 24 → 25 operator delta. **No operator was dropped** — every one of the
  ArcGIS 24 is still contracted, so **the two closures were SITE-level, not operator-level.**
- **22 ArcGIS sites have no live provincial match.** 13 of these are the layer's own
  `Status = "Old Location"` rows — which confirms that field's meaning and confirms the layer is a
  *relocation-tracking planning artefact*, not a directory. The other **9 were `No Change` /
  `New Location`, i.e. the layer believed them open, and they are gone**: SEOCHC 15 Pinson Private ·
  **OCSB 675 Gardenvale Rd · OCSB 1620 Heatherington Dr · OCSB 1366 Coldrey Ave · OCSB 750
  Charlemagne Blvd · OCSB 8100 Jeanne D'Arc Blvd N** · OCDSB 1801 Featherston Dr · WOCRC 300
  Eagleson Rd · Tungasuvvingat Inuit 297 Savard Ave.
- **17 live provincial sites are absent from ArcGIS** — incl. Makonsag 297 Olmstead · WOCRC 400
  Earl Grey Dr & 5670 Carp Rd · Wabano **299 Montreal Rd** · TI **282 Dupuis St** · La Coccinelle
  614 Eastvale & 1450 Duford · OCSB 1620 Blohm Dr & 635 Laverendrye Dr · OCDSB 4180 Kelly Farm Dr ·
  SEOCHC 3225 Uplands Dr · Carlington **102-1465 Caldwell Ave** (moved from 1520 Caldwell).
- ⚠ **Honest caveat on my own method:** the match is by ADDRESS, not by operator. One consequence
  is visible — ArcGIS lists *Somerset West CHC* at 250 Cambridge St N as `Old Location` while the
  live layer has *OCDSB* at 250 Cambridge St N. The **address survived; the operator changed.**
  So "22 gone" counts addresses, and a handful are operator handovers rather than closures.

### A.5 Which two centres closed? **NOT SETTLED.** Leading hypothesis, named honestly.
I could not settle this, and I am not going to assert it. The City's page has no sites, so it
cannot answer the question, and the provincial layer records current state without a change log.

**Leading hypothesis (medium confidence, offered as a lead, not a finding):** **OCSB 8100 Jeanne
D'Arc Blvd North and OCSB 750 Charlemagne Blvd.** Both are Orléans addresses; both are carried as
`No Change` (i.e. believed open) in the ArcGIS snapshot and are **absent from today's provincial
layer**; and Orléans is precisely the catchment of **Orléans-Cumberland CRC**, the operator whose
own site states it received *interim funding* after *"the closure of two local EarlyON Child and
Family Centres"* and was then selected through the *"Expression of Interest process in May 2026"*.
OCSB drops from 6 ArcGIS sites to 3 live ones, the largest single-operator contraction in the set.
**To settle it:** the City's EOI record, or a call to Children's Services **613-580-2424 ext.
24100** / `ChildrensServices@ottawa.ca` (from the EarlyON *Contact us* page, LOADED-OK).

---

## NEW CANDIDATES

**Count: ZERO new disability-hooked programme candidates.** Stated plainly rather than padded.
Everything disability-hooked I encountered was already carried or already in the register:
Makonsag's special-needs inclusion is **O261**; CISS/Andrew Fleck is **O046**; the CHEO-embedded
EarlyON playgroups are **O283** + the CSC Vanier instance from pass 2; First Words is **O139**.

What I return instead is **four first-party data defects** and one **register upgrade**, below.

### DEFECT 1 — Ontario's official EarlyON map publishes a DEAD URL for Inuuqatigiit
- **Both sides quoted, per the correction rule.**
  **Source's claim** (provincial feature service, `LegalName = "Innuqatigiit Centre for Inuit
  Children Youth and Families"`, 352 Crete Place): `URL = https://inuuqatigiit.ca/ilagiinut-kativvik/`
  **Measured:** `HTTP 404` (confirmed twice, browser UA, following redirects).
  **The live page is `https://inuuqatigiit.ca/ilagiinut-kativvik-earlyon-program`** — LOADED-OK,
  recovered by Wix page-map extraction (`pageUriSEO`, 65 entries); the host is **Wix, not
  WordPress**, so `wp-json` and `wp-sitemap.xml` both 404 and are the wrong tool here.
- **Why it matters:** a caregiver clicking Inuuqatigiit on the Province's official EarlyON finder
  lands on a 404. Also note the Province misspells the operator as *"Innuqatigiit"* (double-n).
- **Confidence:** high — both sides measured directly, today.

### DEFECT 2 — the City publishes an Outlook `safelinks` wrapper as a public link
Ottawa Catholic School Board's entry on `find-earlyon-centre` links to
`can01.safelinks.protection.outlook.com/?…` — an email-security-rewritten URL pasted onto a public
City page instead of the real destination. Low user impact (it usually redirects) but it is a
first-party content defect and it will rot. Confidence: high, read from the DOM.

### DEFECT 3 — the City's EarlyON operator list is UNDATED
Covered in §A.2. Material specifically because the May 2026 EOI makes staleness consequential.

### DEFECT 4 — the City's own "Support your child's development" page omits the City's own
### disability routes
Full article read (LOADED-OK). It links to exactly six generic destinations: Parenting in Ottawa ·
Ottawa Child and Youth Initiative "Growing Up Great" · ontario.ca Early child development ·
Ottawa Public Health mental health · CMHO · Province of Ontario child/youth mental health.
**It does not mention or link Children's Inclusion Support Services (the City's OWN special-needs
resourcing programme, register O046), First Words (O139), or any developmental-screening route.**
For a page whose stated job is *"support the healthy development of children so they can…
participate fully"*, that is a routing gap on the City's own surface, and it is exactly the kind
of thing the answer layer can beat. Confidence: high.

### REGISTER UPGRADE — O205 / Orléans-Cumberland CRC
Pass 2 recorded the closure + EOI statement but left **O205 as a LEAD**. My run adds independent
corroboration that CRCOC is a **currently contracted City EarlyON operator**: it appears on the
City's own `find-earlyon-centre` page (East service area) **and** in today's provincial layer with
two live sites — **240 Centrum Boulevard** and **1115 Dunning Street**, both 613-830-4357-era
CRCOC addresses. Recommend O205 → SHIP-eligible on operator status.

### Adjacent, checked and NEGATIVE (recorded so a later pass does not re-sweep)
- **Makonsag "Nitawigin EarlyON"** (`makonsag.ca/programs/nitawigin-earlyon/`, LOADED-OK): the
  only near-hook is *"developmentally approrpriate and engaging opportunities for play"* [sic] —
  generic, **not** a special-needs stream. Makonsag's actual disability hook lives in its Head
  Start stream, already captured as **O261**.
- **Inuuqatigiit Ilagiinut Kativvik EarlyON** (LOADED-OK): no special-needs stream. Nearest is
  *"Individual supports e.g. medical appointments, hospital visits"* + an *"Outreach and Referrals
  Coordinator: Mulin Xie, 613-744-3133 ext 259"* — accompaniment, not a disability programme.
  Its `/early-years-program-statement` and `/inunnguiniq-child-dev-t-pamphlets` pages: **0 hits**.
- **Wabano Kids** (`wabano.com/…/wabanokids/`, LOADED-OK): **0 disability-keyword hits.**
- **Two NEW Indigenous EarlyON SITES** worth knowing even though neither is a candidate:
  Tungasuvvingat Inuit **282 Dupuis Street** and Wabano **299 Montreal Road**, both absent from
  the ArcGIS layer, both live in today's provincial data.

---

## VERIFIED ABSENCES (grain · method · date)

1. **No disability-hooked programme content exists anywhere on the City of Ottawa's EarlyON
   surface.** GRAIN: all five pages of `ottawa.ca/…/childrens-services/earlyon/` —
   `earlyon-child-and-family-centres`, `find-earlyon-centre`,
   `indigenous-led-earlyon-child-and-family-programs`, `support-your-childs-development`,
   `contact-us`. METHOD: **real browser** (Chrome MCP `get_page_text`), full article text of each
   read, not keyword-probed; link targets additionally enumerated from the DOM. DATE: 2026-08-21.
   **This is an absence of programme detail, not evidence that no stream exists** — the City simply
   does not describe programmes at this level. The streams are real and live on operator sites
   (O283, CSC Vanier, SEOCHC), which is where pass 2 correctly found them.

2. **The Province's EarlyON dataset carries NO programme detail for any of the 95 Ottawa sites, so
   it cannot be used to find or to rule out a disability stream.** GRAIN: the `Description` field
   across all 95 Ottawa records. METHOD: full enumeration, then a **deliberate sanity-check against
   the brief's "well-formed empty answer" warning** — the disability-keyword scan returned **0 of
   95**, which looked like a clean absence, so I checked the field's entropy: **only 2 distinct
   Description values across 95 records**, 83 of them the literal boilerplate *"Please consult our
   website for EarlyON program information."* **The zero is an artefact of a boilerplate field, and
   reporting it as "no Ottawa EarlyON site offers special-needs programming" would have been a
   manufactured absence.** Recorded as the trap it is. DATE: 2026-08-21.

3. **`ottawa.ca` hides no `?page=NNNNNNN` widget behind the EarlyON list.** GRAIN: the
   `find-earlyon-centre` page. METHOD: DOM inspection — the list is a flat static article, 45
   anchors, no AJAX endpoint, no pagination parameter, no filtered widget. DATE: 2026-08-21.

4. **`ementalhealth.ca` / `esantementale.ca` advertise no crawler-facing sitemap.** GRAIN:
   `robots.txt` on all four hostnames. METHOD: direct fetch, `grep -ic sitemap` → **0**.
   DATE: 2026-08-21.

---

## GAP B — VERDICT: **GENUINELY CLOSED TO US.** Not reachable. I stopped.

**Two independent publisher instructions, in agreement. I honoured both and did not probe further.**

**(1) `robots.txt` names our crawler class and disallows the whole site.** Fetched from
`esantementale.ca`, `www.esantementale.ca`, `ementalhealth.ca`, `www.ementalhealth.ca` —
**byte-identical on all four (3,408 b)**:

```
User-agent: ClaudeBot
Disallow: /
```

alongside `Content-Signal: search=yes,ai-train=no,use=reference` on the general group, and the same
`Disallow: /` for GPTBot, CCBot, Google-Extended, Amazonbot, Applebot-Extended, Bytespider,
meta-externalagent and CloudflareBrowserRenderingCrawler.

**(2) The CAPTCHA**, already measured before my run: `curl` redirected to `index.php?m=captcha`;
a browser shows *"Due to increased bot activity, please complete the simple captcha below to
proceed."* **I did not solve it, click through it, use a solver, or hunt for a token. I never
pointed a browser at the site at all.**

**The nuance, stated because it cuts against my own conclusion:** *below* the Cloudflare-managed
block, the site's own hand-maintained group reads `User-agent: * / Disallow: /*/` followed by a
long allow-list of region paths — and **`/Ontario/` and `/Ottawa-Carleton/` are both explicitly
`Allow`ed**. The publisher's *general* rules would permit exactly the paths this sweep wants.
**They do not apply to us:** under robots.txt precedence the most specific matching user-agent
group wins, and `ClaudeBot` is more specific than `*`. Those paths are open to Googlebot and to a
human in a browser — not to this agent.

**What I deliberately did NOT do, as a decision rather than an omission:** I did not probe
`sitemap.xml`, `wp-json`/REST/OAI, an export/CSV/PDF, or **Wayback captures of the pre-CAPTCHA
site**. My task lists those as the legitimate-access checks, but **`Disallow: /` resolved ahead of
them**, and running them anyway would be looking for a way around an instruction I had just read.
Replaying archived copies would take precisely the content the publisher is now withholding.

**Terminal answer: needs a human, or an explicit human-in-the-loop decision.** The remaining
legitimate routes are off-crawler — CHEO could be asked directly for an export or data-sharing
arrangement (they run the directory), or a person may read the site in a browser as a member of the
public. Neither is mine to do. **Recorded as UNSWEPT, NOT EMPTY. I did not grind.**

**Preserved for whoever picks this up:** the respite/child-care taxonomy node
*"Garde répit et services de garde d'enfants"*, **heading ID = 81** — the exact entry point, so it
need not be rediscovered.
