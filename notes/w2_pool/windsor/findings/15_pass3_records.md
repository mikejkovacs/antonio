# Windsor — modality 15_pass3_records

Pass 3, lead: claude-sonnet-5. Two sub-agents spawned, one level deep, both claude-sonnet-5,
named and declared (see the hunt record for their full method and files). ⛔ No WebSearch used
anywhere by the lead or either sub-agent — the session-wide budget is exhausted; every fact below
comes from direct fetch, sitemap enumeration, PDF extraction, eSCRIBE hidden-POST search, Wayback
CDX, or the Browser pane.

This file is being written EARLY and re-saved as sub-agent work lands. Candidates below are drawn
from my own direct work (item 8's municipal sweep, item 9's cross-modality reconciliation) plus
the two sub-agents' merged findings (items 1-6, folded in after my own first-verifier read of
their raw output).

---

## Item 9 — W160 / W184 reconciliation (MHCSEA / Ten Friends Diner)

### Mental Health Consumer Survivor Employment Association of Essex County (Ten Friends Diner)

Two existing register rows are the SAME real-world organisation, found independently by two
different modalities, and should merge to one on ingest:

- **W160** (`12_pass2_angles`, angle 4 — Ontario Public Accounts transfer-payment data): found as
  a named MOH "Community Mental Health" transfer-payment recipient, funded **$179,300 in both
  2023-24 and 2024-25 (unchanged)**. That agent also checked PeerWorks (formerly OPDI)'s current
  member-list page in full and found **zero "Windsor"/"Essex" matches** — a real, stated
  discrepancy: MHCSEA is a currently-funded MOH recipient but does not appear in the province's
  main peer-support network directory as of 2026-09-14. No URL or contact was found from this
  route alone.
- **W184** (`13_pass2_index_snowball`, healthline alphaListing letter M, id 40863): found the
  operating name and full contact detail. **What it is:** a supported-employment/peer-support
  social enterprise — a functioning diner (open to the public) that creates employment and
  training opportunities for people living with mental illness who are "consumer survivors" of
  mental health services, with client-driven peer-to-peer support for coping with triggers/
  stress. **Who runs it:** Mental Health Consumer Survivor Employment Association of Essex County
  (MHCSEA), operating as **Ten Friends Diner** — Executive Director Carolyn Burton. **Which
  municipality:** Windsor (Walkerville). **Catchment:** "Windsor and Essex County" (healthline
  Area Served field). **Disability hook:** explicit and diagnosis-gated — "Eligibility / Target
  Population: People aged 16 to 55 years old with a verifiable mental illness \* applicants must
  be stabilized on their medication." **Ages:** 16–55 for the employment/training programme.
  **Cost:** none. **How to apply:** call; assessment done by the applicant's own psychiatrist;
  waiting period generally 1–2 weeks to start in-service training. **URLs:**
  `https://eriestclairhealthline.ca/displayService.aspx?id=40863` (rich eligibility detail);
  `https://tenfriendsdiner.ca/` — LOADED-OK (200) but reads as a generic, thinly developed
  restaurant-template WordPress site (no independent programmatic detail beyond a phone/email
  matching the healthline record — confirms the domain and organisation exist, adds nothing
  further). **Contact:** 519-254-3000; tenfriendsdiner@hotmail.com; c/o Carolyn Burton, 1412
  Wyandotte St E, Windsor, ON N9A 3K9. Hours Sun, Tue–Sat 9am–2pm, closed Mondays. **Currency
  evidence:** healthline record "last completely updated on October 24, 2025."

**Reconciled read:** one organisation, two evidence trails that corroborate rather than
contradict each other — the funding record proves current MOH operation at a stable dollar
figure across two budget years; the healthline record supplies the operating name, eligibility,
hours and contact the funding record lacked. The PeerWorks-directory absence is real and should
be carried as a caveat, not resolved away — it may simply mean MHCSEA never joined that
particular voluntary network, which is not evidence against the organisation's own operation
(MOH funding continuity is the stronger signal). **Confidence:** medium-high (funding-verified
existence + a directly-read first-party eligibility record; the org's own web presence is thin
and was not independently corroborated beyond confirming the phone/email match).
**Already carried?** `grep -i "consumer survivor\|ten friends\|mhcsea" data/local_resources.csv
data/programs.csv` → no hits. New (merge W160+W184 to one row at ingest).
**Modality + provenance:** 15_pass3_records, reconciling `12_pass2_angles.md` (W160) and
`13_pass2_index_snowball.md` (W184) per the cross-modality note already left on W184 at
pass-2 time.

---

## Item 8 — the four thinnest municipalities (Pelee, Lakeshore, Amherstburg, Tecumseh), one more pass each

Swept each site's community/recreation/library/fire-department/senior pages directly (sitemap.xml
enumeration + keyword-targeted fetches, no WebSearch) looking for the HELP a family gets stated as
a sentence rather than a standalone programme.

**Lakeshore and Amherstburg: both already fully carried, confirmed, no new material.**
Lakeshore's `explore-and-play/activity-guide/accessible-recreation/` page (Inclusive/Integrated
Services — Windsor-Essex Children's Aid Society and Family Respite Services Windsor-Essex provide
day-camp support persons at the Atlas Tube Recreation Centre) is already register row **W019**,
verbatim-consistent with what I independently re-fetched. Amherstburg's Day Camp page's inclusion
language ("we cannot provide one-on-one care... We do allow for the use of Family Respite and/or a
social worker when attending camp... contact the Recreation Supervisor to discuss prior to the
first day") is already register row **W021**, same content. Neither needed a new write-up; this
pass's independent re-fetch is a corroboration, not a finding.

### Pelee Island Medical Clinic — additional services (footcare, Meals on Wheels, mental health)

- **What it is:** the Township of Pelee's own Emergency Services page names four "Additional
  Services" at the Pelee Island Medical Clinic beyond primary care, stated as a single sentence
  with no further detail: **"Footcare, Meals on Wheels, Mental Health Support, Mental Health
  Workshops. Call the Clinic for further details."**
- **Who runs it:** Pelee Island Clinic, operated by Erie Shores Healthcare (the same body that
  runs the clinic itself), located at 1047 West Shore Road, behind the Municipal Building.
- **Which municipality:** Township of Pelee (island-only; population ~235 year-round).
- **Catchment:** Pelee Island residents and visitors — no residency gate stated.
- **Disability hook:** indirect — Meals on Wheels and Mental Health Support/Workshops are
  disability/aging-adjacent, but the page gives no eligibility criteria, cost, or programme
  structure beyond naming them. This is a genuine "sentence, not a programme" case: a family
  should be told these services exist and to call, not given a fuller description that doesn't
  exist on the page.
- **Ages:** not stated.
- **Cost / value:** not stated.
- **How to apply:** call the Clinic, 519-724-2160.
- **URLs:** `https://www.pelee.org/community-2/emergency-services/` — LOADED-OK (plain curl,
  200, 74,281 b).
- **Contact:** 519-724-2160 (Clinic); Telehealth Ontario 1-866-797-0000 for non-emergency advice
  (the page's own referral for after-hours).
- **Currency evidence:** live, in-nav page, no date stamp; fetched 2026-09-14.
- **Confidence:** low — the page states only that these four services exist and gives no other
  detail; this is intentionally recorded at the grain the source supports rather than inflated.
- **Already carried?** `grep -i "pelee island clinic\|erie shores healthcare" data/*.csv
  notes/w2_pool/windsor/windsor_pool_v2.csv` → no hits. New.
- **Modality + provenance:** 15_pass3_records, item 8 (thinnest-municipality sweep, Pelee).

**Pelee — verified absence, library.** Pelee's own page-sitemap.xml (102 URLs, fetched in full)
contains no library page or reference; the Township is served by no dedicated branch (Essex
County Library's nearest branches are mainland) — a verified absence at the grain of the
Township's own site structure, not independently confirmed against Essex County Library's own
branch list this session.

### Tecumseh Snow Angels Program — now under Community Support Centre of Essex County — CORRECTION/amendment to W098 and W125

- **What it is:** a voluntary snow-removal-assistance program, explicitly for "eligible seniors
  and persons with physical disabilities" (verbatim), that the Town of Tecumseh ran directly and
  is **transitioning to the Community Support Centre of Essex County (CSC)** for coordination of
  residents and volunteers. Registration/eligibility/process details are stated as still being
  finalized as of this fetch (2026-09-14); the Town's page tells residents to contact CSC directly
  in the meantime.
- **Who runs it:** Town of Tecumseh (outgoing) → Community Support Centre of Essex County (CSC,
  incoming coordinator) — the same CSC already carried at register rows W098 and W125 for
  CareLink medical transport and Meals on Wheels. **This is a new service line for an
  already-known org, not previously captured on either existing row.**
- **Which municipality:** Tecumseh (the transition announcement is Tecumseh-specific; whether CSC
  will extend snow-removal coordination beyond Tecumseh to its other member municipalities —
  Lakeshore, Essex — was not stated on this page and is not confirmed).
- **Disability hook:** explicit and verbatim — "voluntary snow removal assistance to eligible
  seniors and persons with physical disabilities."
- **Ages:** not age-gated beyond the senior/disability dual criterion; no floor stated for the
  disability stream (same shape as Windsor's own separate Snow Angels program, W009).
- **Cost:** not stated on this page (Windsor's analogous program, W009, is free — likely but not
  confirmed to also be free here).
- **How to apply:** contact Community Support Centre of Essex County directly during the
  transition — phone 519-728-1435, `www.communitysupportcentre.ca`.
- **URLs:**
  `https://www.tecumseh.ca/live-work-and-explore/roads-traffic-and-sidewalks/snow-removal/snow-angels-program-update/`
  — LOADED-OK (plain curl, 200, 106,893 b).
- **Contact:** 519-728-1435 (CSC).
- **Currency evidence:** the page is explicitly framed as an in-progress transition notice, live
  as of 2026-09-14 — treat the "additional information... will be available as details are
  finalized" language as meaning this row needs a freshness re-check sooner than most (a natural
  F3/refresh trigger, not a one-time verify).
- **Confidence:** high on existence and the disability hook (verbatim, first-party, current
  transition notice); low on the eventual registration/eligibility mechanics, which are
  explicitly not yet finalized.
- **Already carried?** `grep -i "snow angel" notes/w2_pool/windsor/windsor_pool_v2.csv` →
  Windsor's own program (W009, Windsor-only) is the only hit; no Tecumseh-specific or CSC-run
  instance is carried anywhere in the 192-row register or in `data/local_resources.csv` /
  `data/programs.csv`. New service line — should land as either an amendment to W098/W125 (CSC's
  existing rows) or a small standalone row cross-referencing them; a verifier should decide which
  given the pool's own conventions for "org already carried, new service line."
- **Modality + provenance:** 15_pass3_records, item 8 (thinnest-municipality sweep, Tecumseh).

**Tecumseh — day-camps and financial-help pages checked, no further disability-specific content
found beyond what P2P (already carried, W001 etc.) already covers** — a verified absence at the
grain of these two pages' own text as fetched 2026-09-14 (no inclusion/support-person language of
the kind Lakeshore's and Amherstburg's pages carry).

---

## Item 7 — RSH per-diem (already closed by pass 2, not re-litigated)

The County of Essex Residential Services Homes per-diem PDF was already opened in full and
written up as an amendment to W036 in pass 2 (`11_pass2_gapfill.md`, "County of Essex Residential
Services Homes Program — AMENDMENT to W036 (per-diem rate)"): rate increase from $60 to $65/day,
funded 50/50 City of Windsor + County of Essex, maintaining a 226-bed capacity. No new work done
here — cited per the pass-3 brief's own item 7, which names this PDF; it was already read to full
depth and the brief's question (rate, who sets it, which homes) is already answered there.

---

## Items 1–2, 4 — County of Essex by-laws 04-2004 / 2021-05, and Tecumseh/Amherstburg s.319 (sub-agent: sub_bylaws, claude-sonnet-5)

Merged from `sub_bylaws_findings.md` after my own first-verifier read against the register and
the primary-source quotes below.

### CORRECTION to W008 — County of Essex Tax Assistance Program

**Existing row:** W008, "County of Essex Tax Assistance Program (property tax relief, seven
lower-tier towns)," sourced (per its own provenance) from the County's 2025 Tax Policy report —
a secondary/derived document.

**What's new:** the sub-agent reached and read the primary legal text of both governing by-laws
in full, via the County's Laserfiche portal (browsed via the portal's own folder-listing JSON API
after its keyword search hung on "Loading data..." a third independent time — see hunt record).

By-law **04-2004**, "A By-law to Allow the Cancellation of Residential Tax Increases for
Low-Income Seniors and Low-Income Persons with Disabilities in the County of Essex" (passed
2004-02-18, repeals 17-2001; formally the "Essex County Tax Assistance Program") confirms W008's
existing facts (ODSP receipt = eligible; GIS + 65 = the senior stream; eligible amount = the
year's tax increase if over $50; application due on or before September 1) and adds new verbatim
detail not previously captured: an ownership test (assessed owner for ≥1 year before application;
for co-owned property other than spouses, **all co-owners must independently qualify**), and the
relief is *cancelled* (not carried as debt) until the property changes hands, the owner/spouse
stops being eligible, or the non-eligible tax portion isn't paid in full by December 31.

**The material correction:** by-law **2021-05** (passed 2021-02-17, "Amended By" cross-referenced
in the portal's own Document Relationships panel) amends 04-2004 by **removing section 3(d)**,
which had required "all tax arrears including penalties and interest to be paid in full prior to
the approval of an application for cancellation." **W008, sourced from the 2025 policy report
rather than the by-laws themselves, does not carry this amendment at all.** Since February 2021,
an applicant who has fallen behind on property tax is *not* disqualified by that alone — the
opposite of what the bare 04-2004 text would suggest to a reader who doesn't also have the 2021
amendment. This is a real, family-facing accuracy gap: falling behind on tax is plausibly
correlated with the low-income population this program targets.

- **URLs (primary source):** 04-2004 —
  `https://portal.laserfiche.ca/Portal/DocView.aspx?id=28607&repo=r-0001d2748399`; 2021-05 —
  `https://portal.laserfiche.ca/Portal/DocView.aspx?id=2568306&repo=r-0001d2748399`.
- **Confidence:** high — primary legal text read in full, cross-referenced two ways (the
  amendment chain read out of both documents' own text, and independently via the portal's
  Document Relationships panel).
- **Recommended register action:** amend W008 to state the arrears-must-be-paid-first condition
  was repealed by By-law 2021-05 (2021-02-17) and no longer applies; add both by-law URLs as
  primary-source citations.
- **Already carried?** Yes — correction to W008, not a new row.
- **Modality + provenance:** 15_pass3_records, sub-agent sub_bylaws (claude-sonnet-5), task 1.

### Tecumseh and Amherstburg s.319/tax-relief record — now closed, no new candidate

**Amherstburg:** the pass-2 eSCRIBE-based verified absence (zero hits for "319"/tax relief in
council business since 2024) stands. This pass additionally opened Amherstburg's "Find a By-law"
tool and confirmed it is scoped to enforcement by-laws only (noise, animal control, parking,
zoning), not a finance/tax register — no tax-relief instrument there. It links to a SharePoint
Records Repository (year-folders 1998–present) that was not exhaustively searched (no in-repo
full-text search found; browsing ~28 folders by hand was out of budget) — a named tooling
limitation, not a new absence claim. Structurally, the County's s.319 by-law binds all seven
lower-tier towns directly per its own text, so no town-level Amherstburg implementing by-law
should be expected to exist.

**Tecumseh — the pass-2 "STAYS OPEN" item is now closed.** Tecumseh runs its own Laserfiche
portal (repo `r-0001ef0ffe6e`, distinct from the County's), whose keyword search hangs the same
way as the County's (a third independent confirmation this is systemic to the Laserfiche
public-portal search widget, not host-specific). Worked around by enumerating **every by-law in
every year-folder of "New Tecumseh," 1999–2026 — 2,732 documents by title** via the portal's own
listing API, filtered for tax/disability/relief/rebate/cancellation/319/low-income keywords:
**zero** matches for a tax-relief/cancellation/assistance program for seniors or persons with
disabilities (the only relevant-adjacent hits are ordinary tax-rate by-laws, disabled-**parking**
permit by-laws — a different subject — and a 2000 Legion tax exemption). This is a full-register
enumeration, materially stronger than a search-tool result, and closes the gap pass 2 left open.

**No new candidate rows from this item** — confirmation/strengthening of an existing,
correctly-scoped negative on two independent legs for Tecumseh (eSCRIBE + full by-law-register
enumeration), one leg plus a checked negative tool for Amherstburg.

---

## Item 3 — OPP-policed municipalities' vulnerable-persons registries + Town of Essex 2024 story (sub-agent: sub_bylaws)

**Verified absence: no distinct vulnerable-persons registry.** The OPP Essex County detachment
(which polices Essex, Kingsville, Leamington, Lakeshore, Tecumseh and Pelee Island) was reached
live via the Browser pane's detachment finder — its own page carries contact info only (phone
519-723-2491, same number already on W015's OPP side). The detachment's own 2026-2029 Action Plan
PDF (22 pages, downloaded and pypdf-extracted in full) names a "Community Well-Being" pillar with
generic "support for vulnerable persons" language but **names no specific registry program at
all** — not even Project Lifesaver (W015, already carried, region-wide via OPP + Windsor Police).
Fresh sitemaps for all five towns were grepped for vulnerable/registry/Alzheimer/autism/wander/
dementia keywords: the only hits are unrelated municipal **conflict-of-interest** registries
(councillor pecuniary-interest disclosure — a different meaning of "registry") and two adjacent
but out-of-scope Tecumseh items (a World Autism Day flag-raising; an Alzheimer Society
"dementia-friendly community" partnership *proposal*, not a resident registry). **Conclusion:**
none of the five towns nor the OPP detachment itself runs a resident-facing vulnerable-persons
registry distinct from Project Lifesaver. No new candidate.

**Town of Essex's 2024 vulnerable-persons-registry story: NOT LOCATED — a non-finding under a
real tooling ceiling, not a confirmed absence.** Wayback CDX queried four ways: (a) all essex.ca
URLs from 2024 filtered by keyword — zero hits among 1,758 rows; (b) the old CMS's full
`/en/news` prefix across 2022–2025 (415 snapshots, 227 distinct article slugs, broad temporal
coverage) — zero keyword hits on any title; (c) the site's current `/media-manager/` URL scheme —
**zero Wayback snapshots exist at all** under that path in any year, meaning Wayback never
crawled the post-migration site structure — a hard tooling ceiling; (d) the OPP detachment page's
own Wayback history — zero snapshots 2023–2025. Recommend the lead/verifier treat this as open
rather than resolved; a future pass with the exact original headline wording (if ever recovered)
or a WebSearch-enabled pass would be the way to close it.

---

## Items 2, 5, 6 — Handi-Transit/LaSalle, CS Viamonde CCÉS, CSC Providence CCÉS, CNIB Windsor (sub-agent: sub_rosters, claude-sonnet-5)

Merged from `sub_rosters_findings.md` after my own first-verifier read against the register.

### CORRECTION to W011 — Handi-Transit / LaSalle eligibility contradiction — still open, evidence now much stronger

The contradiction (healthline: Area Served "LaSalle and Windsor" vs. Eligibility "Residents of
Windsor with physical disability") is **not resolved** — no contract, agreement or
eligibility-policy document naming Handi-Transit's LaSalle status exists anywhere reachable
without a phone call. What's new:

- **Windsor council sweep extended back to January 2022** (141 additional PDFs, ~34 additional
  meetings, City Council only), pypdf-extracted and grepped for Handi-Transit/3737 Walker
  (Handi-Transit's own address)/specialized transit/paratransit/LaSalle+Handi co-occurrence:
  **zero hits.** Combined with pass 2's March 2025–September 2026 sweep, Windsor's own council
  business now shows **zero Handi-Transit contract/eligibility record across January 2022 –
  September 2026 — nearly five years, 201 PDFs, ~66 meetings.** The governing agreement, if ever
  a Council item, most likely predates 2022 or was handled administratively without ever reaching
  Council.
- **New adjacent fact:** LaSalle operates its own branded "LaSalle Transit" fixed-route bus
  service and states on its own site, **"The Town of LaSalle has an agreement in place with
  Transit Windsor for operation of the buses"** — a real, current, named LaSalle–Transit-Windsor
  agreement, but for the **regular fixed-route** service, not Handi-Transit (zero "Handi"
  mentions anywhere on that page). This establishes LaSalle–Windsor transit agreements as a real,
  precedented category, making the healthline's "LaSalle and Windsor" claim more plausible on
  priors — but still unconfirmed for paratransit specifically.
- LaSalle's own by-laws page carries no transit-agreement by-law and no full-text register;
  LaSalle's Transit Master Plan is still in public consultation with no PDF yet; LaSalle is
  confirmed **not** on eSCRIBE (`escribe_search.py lasalle` errors immediately — no such host) —
  its actual council-minutes platform (`events.lasalle.ca/council`) was located but not swept
  this pass, a named gap for a future pass, not a false-absence claim.

**Recommended register action:** leave W011's contradiction flagged as-is; strengthen its
evidence note to cite the ~5-year, 201-PDF, two-pass verified absence and the LaSalle
fixed-route-agreement precedent. **Closing this fully still requires a phone call to
Handi-Transit (519-966-0930) — out of scope for a web-only finder,** as pass 2 already concluded.

### CORRECTION to W113 — CS Viamonde's CCÉS roster (2026-27, current)

Found Viamonde's current-year CCÉS ("Comité consultatif de l'éducation spécialisée" — the board's
own body text uses CCÉS throughout; its meeting-calendar URL slug uses the CCED spelling, same
committee, no separate Windsor-Essex sub-committee) roster in full from the board's own "Plan
annuel de l'éducation spécialisée 2026-2027" PDF (104 pages, downloaded and pypdf-extracted in
full). One committee serves Viamonde's whole province-spanning territory; **its current
community-organization membership is entirely Toronto/Niagara-area** (Autism Ontario–Metro
Toronto Chapter, Centre francophone du Grand Toronto, CAMH, Contact Niagara, Epilepsy
Southwestern Ontario) — **zero Windsor-Essex-based organizations currently hold a seat.** Three
trustees (Benoit Fortin, chair; Éric Lapointe; Kristine Dandavino), staff contact Dounia Bakiri
(Surintendante), 10 meetings/year by videoconference, 4-year membership terms. This is itself a
useful negative for a Windsor-Essex family: Viamonde's own advisory committee currently has no
local voice. **Recommended register action:** amend W113 with this roster and the "no current
Windsor-Essex seat" fact.

### CORRECTION to W113 (and to `11_pass2_gapfill_hunt.md`'s prior conclusion) — CSC Providence's CCÉS roster IS published — refutes the pass-2 "not published anywhere" finding

Pass 2's hunt record stated CSC Providence's CCÉS roster is "genuinely not published anywhere on
the site, confirmed by a full nav check." This pass found it published in full, via **plain
curl, no browser/JS needed**: Conseil scolaire catholique Providence's own "Comités du conseil"
page names the trustee-level CCÉS assignment (Christine Brooks, Pauline Morais), and the board's
own "Plan annuel ÉS" PDF (130 pages, downloaded/extracted in full) gives the complete 2025-26
roster including community/parent members — notably **Faten Khanafer of Children First**
(fkhanafer@children-first.ca), an organization **already carried in this pool as W026/W049** —
plus two Ontario early-intervention/speech-language providers from outside Windsor-Essex
(Pathways Health Centre for Children – Lambton; Thames Valley Children's Centre) and a Chatham-
Kent provider (Children Treatment Center), a FASDWorld parent rep, and the board's own senior
special-education staff, all based at CSC Providence's Windsor headquarters. Nine meetings/year,
2025-26 dates given (Sept 2025 – June 2026), all by videoconference per O. Reg. 464/97 s.8.8.
**Unlike Viamonde's currently Toronto/Niagara-heavy roster, CSC Providence's CCÉS does carry a
genuine Windsor-Essex community-organization voice** (Children First). **Recommended register
action:** correct the pass-2 hunt record's characterization and amend W113 with this fuller,
materially different picture.

### CORRECTION/completion to W054 — CNIB Windsor's suite and phone number

Pass 2 found the address (4900 Wyandotte St E) at two independent live sources (healthline,
Caredove) but neither carried a phone or suite number — a verified absence at two sources. This
pass found both via the **Wayback Machine CDX API** (no WebSearch) at `cnib.ca/en/contact/windsor`
and its region-parameter variants: **Suite 200, (519) 253-1900** — identical across **three
independent snapshots spanning 2019-08-22, 2023-06-05, and 2023-09-30** (i.e., CNIB's own stable,
published contact info for at least four years), independently corroborated by CNIB's own site
search surfacing a 2019 national news post naming "CNIB Windsor Office (4900 Wyandotte St E
#200)." **Currency caveat, stated plainly:** the live page now 404s on all three region variants,
and CNIB's current sitemap carries no `/en/contact/windsor` entry at all (only London, Ottawa,
Sudbury, Barrie remain as Ontario hub contact pages) — this could mean the office closed/moved,
or that CNIB simply restructured its contact-page architecture while the office continues
(healthline and Caredove, both more recently confirmed, still carry the same street address
without a suite number, consistent with continued operation). **Recommended register action:**
carry the suite/phone with an explicit "last confirmed live 2023-09-30, page now removed" flag
rather than as current-as-of-today.

**Not re-investigated, per the brief's own instruction:** Children First's Kingsville office and
the Windsor After Stroke weekday — both already resolved in pass 2 (`11_pass2_gapfill_hunt.md`
item 10); this sub-agent read that resolution and did not redo the work.
