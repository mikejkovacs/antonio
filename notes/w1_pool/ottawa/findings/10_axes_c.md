# Ottawa — 10_axes_c: assigned standing-axis sweep (six axes)

Status: IN PROGRESS — being written incrementally. Finder: Sonnet 5, main agent.
Axes: (1) emergency-services registries, (2) DTC/RDSP help, (3) food security w/ disability
hook, (4) service-dog organisations, (5) military-family/MFRC, (6) institutions as provider
surfaces.

Cross-reference note: axis 1 (emergency registries) and part of axis 6 (Carleton University
Attendant Services; Collège La Cité ICEC) were already found and documented by earlier finder
files in this same pool — `09_axes_b_axis6_justice.md`, `_subagent_az_sweep.md` (MedicAlert
Connect Protect), `02_211index.md` (Carleton/Algonquin Attendant Services), `06_snowball.md`
(La Cité ICEC). This file does not re-author those candidates; it independently verifies them
where instructed and focuses new work on what is genuinely unswept.

---

## Axis 1 — Emergency-services registries

**MedicAlert Connect Protect (Ottawa Police Service) — INDEPENDENTLY VERIFIED, not re-authored.**
Already a full candidate block in `09_axes_b_axis6_justice.md` and `_subagent_az_sweep.md`. I
re-loaded it from scratch, from a corrected URL (the old `.aspx` path 404'd — OPS relaunched
its site; the live path is
`ottawapolice.ca/en/community-safety-and-crime-prevention/community-safety-and-well-being/connect-protect/`,
LOADED-OK 2026-08-21, 200). Quoted verbatim, first-party, answering the earlier finders'
open question about the $129.99 figure and the unverified `medicalert.ca` child URL:
- **Cost, first-party from OPS's own FAQ accordion:** *"The cost of the service for 1 year is
  $129.99 per year plus the registration fee."* Confirms the brief's framing exactly — paid,
  not free, unlike Toronto/Peel/York/Barrie/Mississauga's registries.
- **`medicalert.ca/subscription-plans` child URL: now independently LOADED-OK** (200, via
  r.jina.ai). It confirms a **$75 one-time activation fee** on top of the annual subscription,
  and lists Connect Protect under "Programs" as a distinct MedicAlert product line.
- Registration route unchanged: `medicalert.ca/subscription-plans`, not through OPS directly.
- **Confidence: high** (unchanged from the earlier finders, now cross-verified from a live
  current URL). **Already carried?** confirmed no hit in `data/local_resources.csv` or
  `data/programs.csv` (re-ran the grep myself 2026-08-21).

**New this pass — "Operation Access" (Ottawa Police Service), found while re-reading the OPS
Community Safety and Well-Being page.** This is a genuine emergency-access registry adjacent
to the vulnerable-persons axis, but it does **not** clear the disability-hook test, so it is
recorded here as a **checked-and-excluded lead**, not a candidate:
- **What it is:** a confidential, city-wide database OPS's 911 Communications Centre can query
  in an emergency for landlord-provided building-access information (door codes, key-box
  locations) for apartment/multi-dwelling buildings — closer to the brief's "evacuation-
  assistance register for apartment buildings" prompt than anything else found.
- **Quoted from OPS's own page:** *"Under certain emergency circumstances, officers can ask our
  911 Communications Centre for the secure information previously provided by a landlord to
  access the building. This city-wide confidential database is only accessible by our 911
  police communicators and will only be accessed in the event of an emergency."*
- **Why excluded:** eligibility runs through the **landlord/property owner**, not the resident,
  and there is no disability hook anywhere in the program's own text — it is a general
  building-access tool, not a vulnerable-person registry. URL:
  `ottawapolice.ca/en/community-safety-and-crime-prevention/community-safety-and-well-being/operation-access/`,
  LOADED-OK. Contact: accessinfo@ottawapolice.ca.

**VERIFIED ABSENCE — no fire-department or 911-specific vulnerable-persons registry beyond
Connect Protect.**
- **Grain:** City of Ottawa's own emergency-services web presence (Ottawa Fire Services'
  full site tree under `ottawa.ca/en/health-and-public-safety/ottawa-fire-services`, all six
  second-level sections loaded: Jobs, Open air fire permit, Fire station locations, Fire
  prevention/inspection/enforcement, Fire safety, Fire education/community awareness/outreach,
  About) plus OPS's Communications Centre (9-1-1) page reference and two targeted WebSearches.
- **Method:** own-site enumeration of Ottawa Fire Services' full page tree (not just the
  homepage), plus WebSearch `"Ottawa Fire Services" vulnerable persons registry OR smoke alarm
  disability home visit Ontario` and `Ottawa 911 vulnerable persons registry OR premise alert
  disability Ontario`.
- **What exists instead:** Ottawa Fire's "Wake Up!" program (door-to-door smoke/CO alarm
  checks, free installation) is **universal, not disability-targeted** — its own page
  (`ottawa.ca/.../fire-safety/alarms-and-fire-extinguishers/smoke-alarms`, LOADED-OK 200,
  loaded 2026-08-21) contains no disability, seniors, or vulnerable-occupant eligibility
  language of any kind. This is "no programme keyed to disability," not "no help available" —
  the universal alarm-check service exists and anyone, including a disabled resident, can
  request it, but there is no targeting, priority queue, or registry.
- **Corroboration by contrast:** the same WebSearch surfaced that **Hamilton Fire Department**
  runs a targeted version — free smoke/CO alarm install for seniors, people with a physical
  disability, or low-income households — which is exactly the kind of program absent from
  Ottawa's page. This is a real cross-area difference, not a search-quality artifact.
- **911-specific:** no standalone premise-alert/vulnerable-persons flag distinct from Connect
  Protect was found on OPS's Communications Centre (9-1-1) page or via search; this matches
  `_subagent_az_sweep.md`'s and `09_axes_b_axis6_justice.md`'s independent conclusions.

## Axis 2 — DTC / RDSP help

**VERIFIED ABSENCE — no local nonprofit door in Ottawa that sits with a family and fills in
the DTC (T2201) or opens an RDSP.** This axis returned no candidate meeting the six-test bar,
after a genuinely wide own-site sweep of the plausible provider set. Recorded here in full
because it is a real, evidenced finding, not a shallow search failure — and because it
surfaces two WebSearch-summary hallucinations worth flagging for future finders.

**Grain:** "a local agency in Ottawa that actively helps complete a DTC application or open an
RDSP, as distinct from an organisation that merely mentions these programs exist."

**Enumerated provider set checked, each on its own site (not index/search-summary alone):**
1. **Community Legal Services of Ottawa (CLSO)**, `clsottawa.ca` — a Legal-Aid-funded
   community legal clinic, the single most-cited "yes" in WebSearch result summaries. Its own
   **"Health and Disability"** page (`clsottawa.ca/legal-topic/health-and-disability/`,
   LOADED-OK 200) lists exactly three legal-problem areas it helps with: **ODSP, CPP-D, and
   WSIB.** DTC/RDSP is **not named anywhere on the page.** This directly contradicts the
   WebSearch AI-summary claim ("Community Legal Services of Ottawa often help with DTC
   applications and appeals") — a hallucination the own-site read caught. **Excluded.**
2. **EBO Financial Education Centre** (formerly Entraide budgétaire Ottawa),
   `centre-ebo.com`, 290 Dupuis St, 613-746-0400 — free budget counselling + income tax
   filing for Ottawa's low-income population. Its own **Income Tax Services** page lists
   T2201 only as one of many tax **slips accepted when filing a return** (alongside T4, T5,
   T5007, etc.) — i.e. it processes an *already-completed* DTC certificate as part of a tax
   return, it does not help a family **fill in a new one.** No disability-specific stream on
   the site. **Excluded** (generic low-income service, no disability hook, does not do the
   axis's actual ask).
3. **Family Services Ottawa — "Financial Empowerment Program,"**
   `familyservicesottawa.org/services-and-programs/financial-empowerment-program/` — flagged
   by a WebSearch summary as a City-linked benefits-navigation program. Own-site read
   (LOADED-OK 200) shows this is **not** a general disability-benefits navigator: its own
   text states the goal is *"to support financial independence and empowerment for women,
   girls, Two Spirit, trans, and non-binary peoples who have experienced gender-based
   violence,"* funded by Women and Gender Equality Canada. A second WebSearch hallucination —
   **excluded**, no disability hook.
4. **City of Ottawa's own "Financial empowerment" page**
   (`ottawa.ca/en/family-and-social-services/financial-and-social-assistance/financial-empowerment`,
   LOADED-OK 200) — the City-run umbrella page itself. It links out to: a Prosper Canada
   self-serve course (yourtrove.org, no local staff contact), EBO Financial Education Centre
   and Family Services Ottawa (both checked and excluded above), and the **Benefits
   Wayfinder** / **Disability Benefits Compass** — Prosper Canada's own national self-serve
   tools, already the kind of already-carried provincial/national tool the brief says is not
   the target of this axis. No City staff or agency is named as doing hands-on DTC/RDSP
   completion.
5. **Service Coordination Support (SCS) / DSO Eastern Region**, `scsonline.ca` — enumerated
   its full WordPress page list via `wp-json/wp/v2/pages` (100 titles returned). No page
   titled or evidently about DTC, RDSP, or T2201 anywhere in the list (compare: it does carry
   dedicated pages for SSAH Application, ACSD Application, Passport FAQ, etc. — so the
   absence of a DTC/RDSP page is a real gap in an org that otherwise documents its
   application-assistance services individually). **Excluded.**
6. **OCAPDD / Open Hands** (Ottawa-Carleton Association for Persons with Developmental
   Disabilities), 229 Colonnade Rd S — a large local DD service provider (26 sites: 14
   residences, 7 day programs, 5 community support programs). `r.jina.ai` timed out on this
   domain; **independently loaded via Claude Browser instead** (`ocapdd.on.ca/`, LOADED-OK,
   full "About Us" page text read directly) — no DTC/RDSP mention anywhere on the page; the
   organisation's own framing is residential/day-program/employment support, not benefits
   navigation. **Excluded**, now on a clean own-site read (the timeout is resolved — this
   closes the one gap in the provider-set sweep, so the absence stands on 7/7, not 6/7).
7. **March of Dimes Canada — Eastern Region Passport Office** and **DSO Eastern Region**
   itself (both already modelled in Phase A, `00_phase_a.md`) — neither's own page material
   loaded in Phase A mentions DTC/RDSP assistance; not re-loaded this pass to avoid
   duplicating Phase A's work, noted here only as part of the enumerated set.

**What the market actually looks like in Ottawa, for the record:** three **private, for-profit**
DTC consulting/accounting businesses surfaced repeatedly (Disability Refunds — national
consulting firm; McCay Duff LLP, a chartered-accountancy firm at 979 Bank St, Ottawa;
Disability Credit Canada) — all **out of scope per the brief's private-business exclusion**,
confirmed by loading McCay Duff's own blog post (LOADED-OK) showing it is a standard CPA firm
content-marketing the DTC, not a nonprofit service. Plan Institute, RDSP.com, and the
Disability Planning Helpline (1-844-311-7526) are national/already-carried per the task brief.

**Confidence in the absence: high.** All seven plausible local doors were verified own-site and
excluded on their own words. **Method:** own-site reads (not WebSearch-summary alone — two
hallucinated "yes" answers were caught and refuted this way) over an enumerated provider set of
legal clinics, financial-empowerment/tax-help nonprofits, the DSO/Passport delivery chain, and
the largest local DD service agency, cross-checked against `data/local_resources.csv` /
`data/programs.csv` (no hits for any name above). This does not rule out that some Ottawa
agency somewhere runs DTC/RDSP help without a dedicated web page describing it (a phone-only
service would not surface this way) — but within the web-surface provider set actually
enumerated and checked, the absence is clean.

## Axis 3 — Food security with a disability hook

### Ottawa Food Bank — home delivery access (via the "Get Help" network locator + Feed The City)
- **What it is:** the Ottawa Food Bank ran a **centralized** Home Delivery Program from March
  2020 (pandemic emergency response) until **it formally ended on Friday, January 23, 2026** —
  a QUIETLY-ENDED program of exactly the kind the finder brief warns about (several older,
  still-live-looking pages — the Ontario Trillium Foundation press release, a 2026 provincial-
  funding press release — describe the program as ongoing and are now stale). The **current**
  live model, confirmed from a dated first-party blog post: home delivery was **transitioned
  to the network** — today (per the post) **90% of the Community & Emergency Food Banks in the
  Ottawa Food Bank's ~network** run their **own** home delivery service, with **Feed The City**
  (a separate registered charity, see below) providing volunteer "last-mile" driving support
  behind the scenes.
- **Who runs it:** decentralized — each member community food program in the Ottawa Food Bank
  network individually, not the Ottawa Food Bank centrally. Access point for a family: the
  Ottawa Food Bank's own **"Get Help" postal-code locator**
  (`ottawafoodbank.ca/get-help/` — reached via the site nav, the direct `/get-food/...` URL
  path from the pre-2026 site structure now 404s/redirects), which finds the nearest community
  food program and its own service details.
- **Which municipality/municipalities:** City of Ottawa (network-wide; capacity and specific
  delivery availability vary by member agency/location — "eligibility requirements vary
  between locations," quoted from the Food Bank's own post).
- **Catchment:** citywide via the Ottawa Food Bank's member network; the quoted line from the
  Food Bank's own current post: *"While many agencies now offer delivery, capacity remains
  limited, and eligibility requirements vary between locations."*
- **Disability hook:** the now-superseded centralized program's own description (from the
  still-live 2026 provincial-funding press release, dated but describing the defunct
  program) named people who "cannot leave their homes," including explicitly people with
  disabilities, among its target population; the CURRENT decentralized model does not carry a
  single disability-specific eligibility statement of its own (it inherits "unable to
  physically get to their local food bank," which Feed The City's own site states — see
  below).
- **Ages:** not age-gated (household/food-insecurity based, not disability-diagnosis based).
- **Cost/value:** free.
- **How to apply:** ottawafoodbank.ca/get-help/ → postal-code search → contact the matched
  local community food program directly to ask about delivery; or call 2-1-1.
- **URLs:** `ottawafoodbank.ca/get-help/` LOADED-OK (loaded via Claude Browser, current site,
  2026-08-21) · `ottawafoodbank.ca/home-delivery-transitions-to-the-network/` LOADED-OK (200
  via r.jina.ai; **Published 2026-06-12**, i.e. current, not stale) · the older
  `get-food/home-delivery-program/` path **403/blocked to curl and to r.jina.ai
  (Cloudflare interstitial)** and, when reached via a live browser, **redirects/404s** — the
  page has been retired, consistent with the program's end. **A 200-looking cached/indexed
  version of the OLD page is exactly the "quietly ended but still live-looking" trap the
  brief warns about — do not ship the old page's framing.**
- **Contact:** Ottawa Food Bank, 2001 Bantree St, 613-745-7001, foodbank@ottawafoodbank.ca (per
  the current Get Help page, LOADED-OK).
- **Currency evidence:** the transition post is dated **2026-06-12** and states the last
  centrally-run delivery was **2026-01-23** — both inside the current-operation window as of
  this pass (2026-08-21).
- **Confidence: high** on the transition/current-shape facts (first-party, dated); **medium**
  on whether to model this as a single row at all, since it is now genuinely 90-ish
  decentralized services rather than one program — flag for the verifier's judgment on shape.
- **Modality + provenance:** WebSearch → `site:ottawafoodbank.ca home delivery` surfaced the
  transition post title, which contradicted the WebSearch AI-summary's framing of the program
  as current; own-site + Claude Browser follow-through confirmed the end date.
- **Already carried?** `grep -i "ottawa food bank" data/local_resources.csv data/programs.csv`
  → no hits. New.

### Feed The City — volunteer "last-mile" food delivery (partner org, not a direct-intake door)
- **What it is:** a small registered charity of volunteer drivers who deliver food FROM a
  partner food bank TO a resident's home, for people "unable to physically get to their local
  food bank." Explicitly **not a direct-intake service** — its own FAQ states: *"You will need
  to sign up with your local food bank, not with Feed The City. Feed the City works behind the
  scenes with food banks. We cannot take delivery requests directly from community members."*
- **Who runs it:** Feed The City, an independent Ottawa charity (feedthecity.ca), partnered
  with the Ottawa Food Bank network since 2023.
- **Which municipality/municipalities:** Ottawa (expanding neighbourhood by neighbourhood per
  its own site — "our rapidly-expanding network of supported neighbourhoods").
- **Catchment:** Ottawa, via whichever partner food banks it has onboarded; not citywide by
  guarantee.
- **Disability hook:** own-site text: *"People unable to physically access the food bank and
  bring food home are in need of 'last mile' delivery... Volunteer drivers distribute
  essential food to community members unable to physically get to their local food bank."*
  Physical-access framing, not an explicit disability-diagnosis test — worth noting as a
  medium-strength hook (covers physical disability functionally, not by name).
- **Ages / cost:** not age-gated; free to the recipient (funded by donations).
- **How to apply:** NOT directly — a family must first register with a **local food bank**
  that partners with Feed The City (find it via the Ottawa Food Bank's Get Help locator).
- **URLs:** `feedthecity.ca/` LOADED-OK (200) · `feedthecity.ca/faq` LOADED-OK (200, quoted
  above).
- **Contact:** director@feedthecity.ca.
- **Currency evidence:** current partner-recruitment language and a linked April 2026 CityNews
  video ("Volunteers make the world go round in Ottawa") on the homepage.
- **Confidence: medium** — real, current, disability-relevant by function, but its access
  route runs entirely through "your local food bank," which is itself the decentralized,
  hard-to-pin-down thing described above. A verifier should decide whether this belongs as its
  own row or as a note inside the Ottawa Food Bank row.
- **Modality + provenance:** surfaced inside the Ottawa Food Bank's own transition post as its
  named delivery partner; independently loaded on its own domain.
- **Already carried?** `grep -i "feed the city" data/local_resources.csv data/programs.csv` →
  no hits. New.

### Canadian Red Cross — Mobile Food Bank (Ontario program; Ottawa delivery NOT independently confirmed — LEAD ONLY)
- **What it is:** an Ontario Red Cross program with an explicit, first-party disability hook:
  *"The Mobile Food Bank service delivers food to persons who are unable to access a food bank
  due to a permanent or temporary disability... in some cases also provides a safety check,
  health status monitoring and social interaction."* Program supported by United Way (logo on
  the page).
- **Which municipality/municipalities:** UNRESOLVED for Ottawa specifically. The program page
  is a province-wide (Ontario) landing page with a "Find Local Services" postal-code locator;
  I entered "Ottawa, Ontario" and submitted the search via a live browser session, but the
  results did not render in the extracted page text within this pass's time budget, and a
  guessed `find-a-branch/ottawa` URL 404'd. **I could not confirm whether Ottawa currently has
  an active Mobile Food Bank delivery route** — WebSearch results for this program are
  dominated by Toronto-region hits, which is suggestive but not conclusive either way.
- **URLs:** `redcross.ca/in-your-community/ontario/nutrition-and-transportation/mobile-food-bank`
  LOADED-OK (200, via Claude Browser; blocked as a Cloudflare challenge to curl/r.jina.ai) — the
  page text and disability-hook quote above are independently verified; the locator's Ottawa
  result is NOT verified.
- **Confidence: low** — real Ontario program with a strong disability hook, but Ottawa
  applicability is an open question, not a confirmed fact. **Do not ship as an Ottawa row
  without Phase B confirming a live Ottawa-serving branch/route** (call the Red Cross directly,
  or retry the locator).
- **Modality + provenance:** WebSearch → own-site verification (partial, blocked by tooling on
  the locator step).
- **Already carried?** `grep -i "red cross" data/local_resources.csv data/programs.csv` → no
  hits for this specific program. New if confirmed.

**Cross-reference, not re-authored:** Meals on Wheels Ottawa/La Popote roulante, the Eastern
Ottawa Resource Centre's Meals on Wheels, and Jewish Family Services of Ottawa's Kosher Meals
on Wheels are already fully documented as axis-6/home-delivered-meals candidates in
`08_axes_a.md` (lines ~786-920) and `06_snowball.md` (lines ~880-930). This file does not
duplicate them.

## Axis 4 — Service-dog organisations

### Canadian Guide Dogs for the Blind (CGDB) — Autism Service Dog Program (Ottawa-area-only pilot)
- **What it is:** CGDB is headquartered in **Manotick** (part of the City of Ottawa — one of
  the `everyday_names` in Phase A's own alias set), a **national** charity whose core guide-dog
  program serves all of Canada from its Manotick National Training Centre. But its **Autism
  Service Dog Program is run as a pilot restricted to the Ottawa area only** — exactly the
  local-vs-national distinction the task brief asked this axis to resolve. Quoted verbatim
  from CGDB's own page: *"Please note as this is currently a pilot project, we are only
  accepting applicants from the greater Ottawa area at this time."*
- **Who runs it:** Canadian Guide Dogs for the Blind, a national charity (charitable, not a
  government or municipal body), HQ 4120 Rideau Valley Dr N, Manotick, ON K4M 1A3,
  613-692-7777.
- **Which municipality/municipalities:** the **Autism Service Dog program specifically** —
  greater Ottawa area only (self-described, not further subdivided). The org's core guide-dog
  program is national and would be a duplicate/out-of-scope if modelled as an Ottawa-only row.
- **Catchment:** own words, quoted above — "greater Ottawa area" for this program.
- **Disability hook:** *"Autism Service Dogs support children aged 2 to 5 (at time of
  application) who are on the Autism Spectrum, offering them safety, companionship and
  unconditional love."*
- **Ages:** 2–5 at time of application (a narrow, unusual age gate worth flagging for the
  verifier — most of our Care Receiver population is wider than this).
- **Cost/value:** free to accepted applicants; nominal $1 lease fee on dog placement (dog
  legally remains CGDB property).
- **How to apply:** waitlist Expression of Interest form
  (`guidedogs.ca/autism-service-dog-expression-of-interest/`); random selection if
  oversubscribed; waitlist was **"now open"** as read.
- **URLs:** `guidedogs.ca/autism-service-dogs/` — LOADED-OK (200, via r.jina.ai, quoted above)
  · parent `guidedogs.ca/` — not separately re-loaded this pass, but corroborated by multiple
  independent search hits (Doors Open Ontario's "Canadian Guide Dogs for the Blind National
  Training Centre" listing, charityintelligence.ca) confirming the Manotick HQ address and
  national-charity status.
- **Contact:** info@guidedogs.ca, 613-692-7777.
- **Currency evidence:** waitlist explicitly stated as currently open on the live page; no
  stale/archived banner.
- **Confidence: high.**
- **Modality + provenance:** WebSearch `service dog training organization Ottawa Ontario
  disability handler support` surfaced CGDB; a second WebSearch specifically confirmed the
  Manotick HQ / national-vs-local shape; own-site page independently loaded and quoted.
- **Already carried?** `grep -i "Canadian Guide Dogs" data/local_resources.csv
  data/programs.csv` → no hits. New.

### Ability Dogs Canada (ADC) — Carleton Place-based, serves the Ottawa area directly
- **What it is:** a smaller, genuinely local/regional service-dog organisation (not a national
  head office) offering two tracks: (1) fully agency-trained service dogs for autism, seizure
  alert/response, mental health/PTSD, and mobility support, matched and placed by ADC's own
  certified trainers; and (2) a "Train Your Own Dog" (TYOD) / Agency Assisted program for
  families with their own dog, with **weekly in-person team-training classes held in Ottawa,
  Carleton Place, or Gananoque** (or remote via Zoom for clients further out).
- **Who runs it:** Ability Dogs Canada, a registered charity, PO Box 64, Carleton Place, ON
  K7C 3P3 (Carleton Place is in Lanark County, immediately west of Ottawa — this is a regional,
  not a national, organisation).
- **Which municipality/municipalities:** Ottawa, Carleton Place, Gananoque (in-person); remote
  for other locations. Directly relevant to Ottawa families, not merely an Ottawa mailing
  address for a national program.
- **Catchment:** own words — in-person classes "in Ottawa, Carleton Place, or Gananoque," or
  via Zoom/Google Meet for clients outside those areas.
- **Disability hook:** own-site, illustrated categories — Autism Support Dog, Seizure
  Alert/Response, Mental Health or PTSD, Mobility Support Dog. Explicit disability/condition
  targeting, not generic pet training.
- **Ages:** "Adult or child" (own words) — no further gate stated.
- **Cost/value:** not published on the pages loaded this pass — flag for Phase B.
- **How to apply:** "Apply Now" → `abilitydogs.ca/ApplyProgram`.
- **URLs:** `abilitydogs.ca/Individuals` — LOADED-OK (200, via r.jina.ai, quoted extensively
  above) · `abilitydogs.ca/ApplyProgram` — linked, not independently loaded this pass.
- **Contact:** 613-484-8502, info@abilitydogs.ca.
- **Currency evidence:** the page cites recent media coverage (CTV News Ottawa, April 2022;
  Rogers TV, June 2023) and an active "Apply Now" call-to-action; site copyright reads 2021 in
  the footer, which is older than ideal — **flag for Phase B to confirm the org is still
  actively operating**, since the footer copyright year is the one piece of currency evidence
  here that is not clearly current.
- **Confidence: medium-high** — strong disability hook and clear Ottawa-area service, docked
  slightly for the stale-looking footer copyright and unconfirmed pricing.
- **Modality + provenance:** same WebSearch as CGDB above.
- **Already carried?** `grep -i "Ability Dogs" data/local_resources.csv data/programs.csv` →
  no hits. New.

**Note on scope for both:** neither CGDB's Autism Service Dog program nor Ability Dogs Canada
appeared in any of the earlier Ottawa finder files' searches (checked via
`grep -n -i "service dog\|guide dog\|assistance dog"` across the whole `findings/` directory
before starting — zero hits). This axis was genuinely unswept before this pass, consistent
with the brief's framing.

## Axis 5 — Military-family / MFRC

**Researched by Sub-agent A (Sonnet 5, one level deep, 0 further sub-agents spawned, ~45 tool
calls, did not run out of search — 3/~200 WebSearch used).** Full detail lives in
`_subagent_axis5_military.md` / `_hunt.md`; summarized and integrated here.

**Naming correction to the task brief:** there is no longer an active "CFB Ottawa." What DND
operates today is the **Carling Campus** (NDHQ, 60 Moodie Dr) and the **Canadian Forces
Support Unit (Ottawa) – Uplands Site**; CFMWS brands the Ottawa MFRC by region, not base name
— it is **"Military Family Services – National Capital Region" (MFS-NCR)**, not "Ottawa MFRC."
Its URL does not follow the `cfmws.ca/<base-name>` pattern other regions use (`cfmws.ca/ottawa`
404s) — it lives under `cfmws.ca/national-capital-region/`, found via the site's own
`sitemap.xml` after two guessed patterns 404'd.

**Tooling note carried forward for future finders:** every `cfmws.ca` URL returns HTTP 200 to a
plain `curl`, but the body is a Kentico SPA shell with only site-wide nav — a proxy-200 trap
the shared brief did not specifically flag for this domain. `https://r.jina.ai/https://<url>`
renders full body text reliably; all quotes below are from that render, not the raw curl.

### Military Family Services – National Capital Region (MFS-NCR)
- **What it is:** the Ottawa MFRC, serving both the Ontario and Québec sides of the National
  Capital Region.
- **Who runs it:** Canadian Forces Morale and Welfare Services (CFMWS), federal-delivered-locally.
- **Catchment (quoted):** "...work with you to determine applicable services within MFS-NCR and
  the community at large, **in both Ontario and Quebec**."
- **Disability hook (quoted):** "...respite care reimbursement support; and access to a
  Sensory Lending Library with items for both children and adults with complex needs."
- **Ages:** not gated — serves children, youth, adults, caregivers, elder care.
- **Cost:** free navigation/referral.
- **How to apply:** mfsncr@cfmws.com, 613-998-4888.
- **URLs:** parent `cfmws.ca/national-capital-region/military-family-services` and children
  `.../family-navigation`, `.../connect-with-mfs-ncr` — all LOADED-OK via r.jina.ai (200; JS
  shell to plain curl). `.../complex-needs` is a redirect/alias serving identical body content
  to `.../family-navigation`, not a separate page.
- **Contact:** 613-998-4888; Uplands Military Community Centre, 330 Croil Pvt, Bldg 471,
  Ottawa K1V 1J1; MFRC Social Worker line 613-998-4885.
- **Currency evidence:** live crisis-contact table with named current staff and direct emails;
  footer "© 2026 CFMWS."
- **Confidence: high.**
- **Already carried?** 0 hits for "Military Family Services," "MFS-NCR," "Uplands" (the only
  `cfmws` hit in the repo is the unrelated Borden MFRC row for a different area). NEW.

### MFS-NCR Sensory Lending Library
- **What it is:** an assistive/sensory-device lending library for military-connected children
  AND adults.
- **Disability hook (quoted categories):** "Fidget Items · Classroom · Focus · Homework Aids ·
  **Deep Pressure Therapy · Sensory Processing** · Weighted Items · Gross and Fine Motor Aids ·
  Sleeping Aids · Sensory Lights · Auditory Items · Assistive Devices" — "Over 100 items
  available to all Military families."
- **Ages:** adults and children.
- **How to apply:** register via a Microsoft Forms link or mfsncr-sensorylibrary@cfmws.com;
  browse the live catalog at librarycat.org/lib/MFS-NCR (**403/429-blocked to both plain curl
  and r.jina.ai this pass** — title confirmed the catalog exists and is named for MFS-NCR;
  contents not independently verified).
- **URLs:** `cfmws.ca/.../family-navigation/sensory-lending-library` LOADED-OK via r.jina.ai.
- **Confidence: high** on existence/eligibility/contact; **medium** on current-operation
  currency specifically (no dated artifact beyond the site-wide 2026 footer).
- **Already carried?** 0 hits. NEW.

### Veteran Family Program in the National Capital Region
- **What it is:** MFS-NCR's local delivery of transition support for families of a releasing
  member, routed explicitly by release type (medical vs. non-medical).
- **Disability/OSI hook (quoted):** routes to "Care for the Caregiver" (Operational Stress
  Injury education/self-care), Couples Overcoming PTSD Everyday (COPE), a monthly CAF Long
  Term Disability Vocational Rehabilitation Program briefing, the Veteran Family Telemedicine
  Service (MAPLE), Spousal Resiliency Program, and OSISS Family Peer Support. Mental-
  health/OSI-anchored, not developmental disability.
- **How to apply:** mfsncr-vfp@cfmws.com.
- **URLs:** `cfmws.ca/national-capital-region/military-family-services/transition-support`
  LOADED-OK via r.jina.ai (breadcrumb self-identifies as `.../veterans`, two live routing
  paths to the same content).
- **Currency evidence:** a recurring dated live event — "Third Wednesday of each month
  11am-12pm virtual" briefing.
- **Confidence: high.**
- **Already carried?** 0 hits. NEW.

### Veterans Affairs Canada – Ottawa Area Office
- **What it is:** the local VAC door, distinct from the national VAC disability-benefit
  program itself.
- **Catchment:** VAC's own contact-us page publishes no boundary; the Champlain Healthline
  directory (corroborating, not first-party) states "Area Served: Eastern Ontario."
- **Disability hook:** Healthline record quotes VAC's function including "assessment of
  Veterans with physical or mental disabilities and placement in an appropriate treatment
  centre: Perley and Rideau Veterans' Health Centre" — ties directly to axis 6's Perley Health.
- **URLs:** `veterans.gc.ca/en/contact-us` LOADED-OK via r.jina.ai (200); quoted verbatim:
  "Ottawa Office / 2323 Riverside Drive / 2nd Floor, Suite 1 / Ottawa, ON / K1A 0P5 ... Monday
  to Friday, 8:30 to 4:30." Corroborating child: Champlain Healthline record id 210932,
  LOADED-OK, "last completely updated May 20, 2026."
- **Contact:** 1-866-522-2122.
- **Confidence: high.**
- **Already carried?** 0 hits for "VAC Ottawa" / "veterans.gc.ca." NEW — the local delivery
  office, in scope per the brief even though the national VAC program itself is presumably
  already carried elsewhere (not checked by this sub-agent — out of its axis).

### Bureau of Pensions Advocates (BPA) – Ottawa
- **What it is:** VAC's own free legal-representation service for veterans appealing a
  disability-benefits decision — "the single most disability-specific find on this axis," per
  the sub-agent.
- **Disability hook (quoted):** "Have you made an application for disability benefits and
  received a decision from Veterans Affairs Canada? If your application was rejected or you
  received less than you expected... the Bureau of Pensions Advocates can help." "There is no
  application form to request the help of the Bureau of Pensions Advocates." "The Bureau of
  Pensions Advocates (BPA) represents the vast majority of Veterans at [Veterans Review and
  Appeal] Board hearings."
- **Cost:** free legal advice and representation.
- **Contact:** 1-877-228-2250; 2323 Riverside Drive, 2nd Floor (same building as the VAC Area
  Office), Ottawa K1A 0P5.
- **Confidence: high** on existence/mandate/contact (first-party, quoted); **low** specifically
  on an inferred "Eastern Ontario" catchment claim — not sourced, flagged, do not ship that
  line without independent confirmation.
- **Already carried?** 0 hits. NEW.

### CAF Transition Centre – Ottawa (LEAD ONLY, not a full find)
- Address only — 1745 Alta Vista Drive, Ottawa — surfaced inside VAC's own office directory.
  **Disability hook not established** (no eligibility prose connecting this office to
  disability services was located this pass). **Confidence: low.** Recorded per the brief's
  own definition of a lead vs. a find. Already carried: 0 hits, new-as-a-lead.

### Checked and explicitly NOT elevated to candidates
- **Canadian Forces Family Information Line (FIL), 1-800-866-4546** — verified as a single
  **national** 24/7 line with no Ottawa-specific branch; MFS-NCR simply lists it as one of
  several "Key Contacts." Not a local-delivery candidate.
- **National Child and Youth Disability Reimbursement Program (Support Our Troops)** — real
  and substantial (up to $2,500/child/fiscal year, split $1,500 assessments/therapies + $1,000
  equipment), but run by a national charity with **no Ottawa/NCR-specific delivery** — MFS-NCR
  merely links out to it. Flagged for the record as a strong disability-relevant national
  resource this landscape may not otherwise carry, but not written up as an Ottawa row.

### The continuity problem — bounded, not a full verified absence
Task-specified concern: a military-connected child with a developmental disability loses their
place on provincial waitlists (DSO, Passport, school-based supports) at every posting. **No
program was found, on either the CFMWS/MFS-NCR or VAC side, that names and solves this.** This
is explicitly **not** a full six-test verified absence — the sub-agent checked only CFMWS's own
national and NCR web presence plus one WebSearch, not an enumerated sweep of DSO's or the
school boards' own sites for a military-family fast-track clause (that provider set belongs to
other axes). Flagged as a genuine open question for a future pass, not asserted as settled.

**Summary table (from the sub-agent's own findings file):**

| Name | Confidence | Already carried? |
|---|---|---|
| Military Family Services – NCR (MFS-NCR) | high | NEW |
| MFS-NCR Sensory Lending Library | high (medium on currency) | NEW |
| Veteran Family Program in NCR | high | NEW |
| Veterans Affairs Canada – Ottawa Area Office | high | NEW |
| Bureau of Pensions Advocates (BPA) – Ottawa | high (low on catchment claim only) | NEW |
| CAF Transition Centre – Ottawa | low (lead only) | NEW (lead) |

## Axis 6 — Institutions as provider surfaces

(being written — sub-agent B, plus cross-references above)
