# 08_axes SUB-AGENT C — hunt record (Waterloo Region)

Model: **claude-opus-5**, named explicitly by my parent. Date 2026-08-21.
**Sub-agents spawned: NONE** — forbidden by my brief, and none were spawned.
Scratch namespace: every helper file `waterloo_subC_*` (plus per-target artefacts) in the session
scratchpad. **No bare `/tmp` name was used.**
Axes: 7 SEAC · 8 volunteer transport · 10 hospice-palliative <65 · 16 service dogs · 18 institutions
· 2 francophone.

## ⛔ THE 211 RECALL-LOSS STATEMENT (mandatory)

**I enumerated no 211 host.** Not `211ontario.ca`, `211central.ca`, `211centralsouth.ca`,
`cneo-nceo.ca`, eMentalHealth or eSantéMentale, and I did not look for an unprotected endpoint
behind their gates. **What that cost me, concretely, on my six axes:**

- **The loss is discovery BY NEED, and my axes are unusually exposed to it.** The measured figure is
  that **37% of disability-hooked records in one area and 76% in another carried no disability
  keyword in name, classification or tag** — the hook lived only in the eligibility field. **Three of
  my six axes are made of exactly that kind of body:** a volunteer-driver programme, a hospice, and a
  college certificate are none of them named or classified as disability services.
- **I saw this fire live and it is the strongest evidence I can give for the size of the loss.**
  Community Support Connections' own transportation page carries **no disability keyword at all** —
  its eligibility prose reads *"People who have limited options for transportation to local or out of
  town medical appointments."* The disability hook (*"adults 18 years and over with disabilities"*)
  exists **only in the index record**, which the pool already had. **Had that record not already been
  in the pool from an earlier pass, I would have had no first-party route to establish that this
  volunteer-driver programme is disability-hooked at all.** The replacement instruments do not
  recover this: `wwhealthline` classifies CSC under transportation and support services, not under
  disability.
- **What I used instead, and how far it got me:** the **healthline family** — `wwhealthline.ca`
  driven by TAXONOMY (`listCategories.aspx?id=…` → `listServices.aspx?id=…` → `displayService.aspx?id=…`),
  which is uncapped, free, and gave me the entire hospice-palliative provider set including the
  **Lisaard & Innisfree** find and its true domain. Plus **e-Laws** (two regulations + the repealed
  statutory Schedule) for the francophone axis, **`wp-json`** for five WordPress sites, **XML
  sitemaps** for two large ones, and the **own-site leg** everywhere.
- **Where the absence is therefore WEAKER than it would have been:** my francophone finding is a
  *designation* absence (legal grain, airtight) but **NOT** a claim that no francophone
  disability-adjacent programme exists in the region — an index sweep by need is precisely what would
  have tested that, and I could not run it. Same for the **CCFC (Cambridge)** lead and for any
  **ACFO** presence. **Both are recorded as open, not as absences.**

## 🔎 "I ran out of search" (mandatory line)

**No. I ran ZERO WebSearch calls.** I did not exhaust the shared ~200-call agent-tree ceiling and I
did not consume any of my parent's or my sibling's budget. **Every finding in
`08_axes_subC.md` was reached by direct URL probing, XML sitemaps, `wp-json` REST, the healthline
taxonomy, e-Laws, the Wayback CDX/replay API, and `r.jina.ai`.** My sweep is therefore **not
truncated by search budget** — where it is incomplete (named below) it is incomplete by *time*, and
each gap names the exact next instrument. Budgeted allowance was ~40 WebSearch; **used 0; ~40
returned unspent to the tree.**

## Tool-call count and run length

**≈78 tool calls** (roughly: 12 repo `grep`/read, ~52 network fetches across ~64 distinct URLs, ~8
extraction/parse steps, 6 file writes). **Zero WebSearch. Zero sub-agents. Zero browser (MCP) calls.**
Ran roughly 55 minutes wall-clock. Output files were written as **skeletons before any research**
and re-saved five times.

## Sources and queries run, INCLUDING the empty ones

### Repo / de-dup legs (no network)
- `grep -i '<name>' data/local_resources.csv data/programs.csv` for **46 distinct names** across all
  six axes, plus `grep -ril '<name>' notes/w1_pool/waterloo/findings/` for each. Full SEAC result
  table is in `08_axes_subC.md` §AXIS 7.
- `grep -rn '^###' notes/w1_pool/waterloo/findings/` to establish what siblings had already headed —
  this is what told me SEAC was already complete elsewhere, that Conestoga/UW/Laurier had **no `###`
  heading anywhere**, and that KidsAbility had **eleven**.
- Read in full: `00_finder_brief.md`, `00_category_axes.md`, `08_axes.md`, `07_browser.md`;
  headers of `08_axes_subA.md` / `08_axes_subB.md`; the SEAC rosters in `06_snowball_subB_seac.md`;
  the CSC / NSD / WCHC index blocks in `02_211index.md`; the hospice block in `06_snowball.md`.

### Hospice / palliative (axis 10)
| target | result |
|---|---|
| `hospicewaterloo.ca/wp-json/wp/v2/pages?per_page=100` | 200 — **70 pages**, slug + `modified`. The instrument that surfaced the four peer-support children. |
| `/day-away/` | **302 → `/day-away-program/`** (record the `-program` slug) |
| `/day-away-program/` | 200, 51,076 b — two cities + the respite framing + the `Nov 8, 2022 | Blog` byline |
| `/peer-support-groups/` | 200, 299,274 b — Healing Little Hearts, Living with Loss, Death by Substance, Grieving the Death of a Child |
| `/healing-little-hearts/` (guessed top-level) | **200-class with a ZERO-BYTE body.** Real URL `/peer-support-groups/healing-little-hearts/`, taken from `wp-json` `link`. |
| `wwhealthline.ca/index.aspx?region=KitchenerWaterlooWellesleyWilmotWoolwich` | 200 — topic ids for **Palliative and End-of-Life Care (10020)**, **People with Disabilities (10014)**, **Respite Care (402553)** |
| `listCategories.aspx?id=10020` | 200 — **15 sub-nodes** enumerated |
| `listServices.aspx?id=11236 / 10168 / 10166 / 10167 / 10252` (region=WaterlooWellington) | 200 each — the residences / inpatient / in-home / consultation / wish-granting provider sets |
| `displayService.aspx?id=218650` | 200, 62,368 b — **Lisaard & Innisfree**, and its `Website:` field gave the true domain |
| `displayService.aspx?id=209418` | 200, 62,018 b — WW Hospice Palliative Care Consultation Services |
| `displayService.aspx?id=209246 / 185429` | 200 but my extractor's anchor missed the body; **not read** — left as registry-only leads |
| `lisaardhospice.com` · `lisaardhouse.com` · `lisaardinnisfree.com` · `innisfreehouse.com` | **`000` ×4 — four failed domain guesses.** Recorded because `06_snowball_hunt.md` had abandoned this org on exactly one such failure. |
| `lisaardandinnisfree.com` (from the healthline record, i.e. a third party) | **200, 18,968 b** ✅ |
| `lisaardandinnisfree.com/faq/` | **ZERO-BYTE body** |
| `lisaardandinnisfree.com/faqs-2/` | 200, 120,488 b — catchment, referral route, cost, transit, rooms |

### Volunteer transport (axis 8)
| target | result |
|---|---|
| `https://cscmow.org/` · `https://www.cscmow.ca/` | **`000` ×2 — the domain in the index record and in the org's own footer email is DEAD over TLS** |
| `http://www.cscmow.org/` | **302 → `https://communitysupportconnections.org/` (200, 34,462 b)** |
| `communitysupportconnections.org/wp-json/wp/v2/pages?per_page=100` | 200 — **57 pages** with `modified` dates; this is what surfaced `/fees/` |
| `/transportation/` · `/fees/` · `/caregiver-support/` | 200 (234,847 / 181,790 / 233,343 b) — the three-municipality catchment, the Waterloo hand-off, the 7-level income fee model, the free caregiver programme, the "we do not provide respite" exclusion |
| ⚠ `/fees/` transport fare table | **did not render in text extraction** — only the independent-contractor rates came through. Flagged; needs a browser. |
| `waterloohomesupport.ca` · `waterloohomesupport.com` | **`000` ×2** — because it is a **City of Waterloo municipal programme**, not an independent charity (`01_municipal_sub_kw.md` §520 already carries it) |
| `cancer.ca/en/support-and-services/support-services/transportation-ontario/` and `/how-we-can-help/transportation-and-lodging` (both guessed) | **404 ×2, each with an 80,644-byte body** |
| `cancer.ca/sitemap.xml` | 200, **2,117,547 b** — gave the real path |
| `cancer.ca/en/living-with-cancer/how-we-can-help` + `/transportation` | 200 (151,682 / 159,126 b) — Ontario block read verbatim; the wheelchair exclusion and the healthcare-team referral gate |

### Service dogs (axis 16)
| target | result |
|---|---|
| `nsd.on.ca` | 200, 21,632 b (note: `www.` 301s to apex) |
| `nsd.on.ca/wp-json/wp/v2/pages?per_page=100` | 200 — **44 pages** + `modified` |
| `/programs/autism/` · `/programs/skilled-companions/` · `/programs/canine-assisted-intervention/` · `/contact/` | 200 ×4 — the eligibility, the $50k/$30k valuations, the $250/$50 fees, the 2-hour catchment, the Kitchener Dog Education Centre, **and the "application process is currently closed"** |
| `autismdogservices.ca` + `/services/` | 200 ×2 — the catchment naming Kitchener-Waterloo and Cambridge, the six requirement blocks, the $75/$3,500 fees, **and "NOT ACCEPTING NEW APPLICANTS"** |
| `https://www.dogguides.com/` | **200 with 41,650 bytes whose body is a Cloudflare block page** ("You are unable to access wpenginepowered.com", Ray ID a2ed1237a867a392) |
| `r.jina.ai/https://www.dogguides.com/programs/` | **404** — but returned the real nav; the correct path is `/get-a-dog-guide/`. **Catchment never established — UNSETTLED, not an absence.** |
| `https://www.k9countryinn.com/` | **`000`.** No registry leg run → **no absence recorded.** |

### Francophone (axis 2)
| target | result |
|---|---|
| `ontario.ca/laws/regulation/900398` (my first guess at the FLSA agencies reg) | 200 — **and the body is "R.R.O. 1990, Reg. 398 BURLEY TOBACCO – MARKETING".** A perfectly well-formed regulation that is the wrong one. The correct citation is **O. Reg. 398/93 = `/930398`**. |
| `r.jina.ai/…/930398` | 200, **64,914 b** — 340 numbered entries / 303 distinct bodies, enumerated |
| `r.jina.ai/…/940407` (O. Reg. 407/94 Designation of Additional Areas) | 200 — Brampton, Kingston, London, Markham, Sarnia, Peel, York. **No Waterloo.** |
| `r.jina.ai/…/r21793` (O. Reg. 793/21) | 200 — same title, no Waterloo |
| `r.jina.ai/…/statute/90f32` (the Act) | 200, 35,154 b — **and it revealed that the SCHEDULE was REPEALED effective 2026-01-01** (2021 c.40 Sched.13 s.16), i.e. the designated-areas list is no longer in the live statute |
| `r.jina.ai/https://web.archive.org/…` | **811-byte junk** — jina does not proxy Wayback |
| `https://web.archive.org/web/…id_/…` | **`curl: (7) Failed to connect … port 443`** |
| `http://web.archive.org/web/20220201074039id_/…` (plain http) | **200, 82,581 b ✅** — the full repealed Schedule, all 24 rows, read and enumerated. ⚑ **Wayback replay worked over http where https was refused, in the same session where the CDX API over http had worked.** |
| `entitesante2.ca` | 200, 13,621 b — **Entité 2 = Waterloo, Wellington, Hamilton, Niagara, Haldimand, Brant** (the south-western entity), **and the CPSSF abolition notice of 1 Sept 2025** |
| `/les-services/` · `/ressources-en-sante/` (guessed) | **404 ×2**; real path `/services/sources-en-sante/` from the page's own hrefs |
| `/services/sources-en-sante/` | 200, 40,473 b — ***"La grande Région de Waterloo ne figure pas sur la liste"***, AFKW + CCFC named |
| `/carte-regionale/` | 200, 32,374 b — **no in-area content extracted** (empty for my purpose) |
| `https://www.cpssf.ca/` | **`000`** — the successor body's site not reachable from this host |
| `https://www.afkw.org/` | **200 with a TWO-BYTE BODY** |
| `https://afkw.ca/` | 200, 23,033 b ✅ · `/services-en-francais` 200, 82,376 b — the 8-school francophone roster |
| `https://www.ccfcambridge.ca/` (guessed) | **`000`** — open lead, no absence claimed |
| `https://reseaufemmes.ca/` | **`000`** · `carrefourfemmes.on.ca` **200, 16,349 b** (catchment not read — open) |
| `lignesanteww.ca` + `/about.aspx` | 200 (11,962 / 27,288 b) — the French index, and its own statement that it is **the same 3,000-record database in French**, not a French-service list |
| `lignesanteww.ca/frenchlanguagenotice.aspx` (guessed) | **184-byte "Object moved"** — real path `about.aspx` |
| `csviamonde.ca` · `cscmonavenir.ca` | 200 / 200 (17,933 / 22,274 b) — liveness re-confirmed. **`viamonde.ca` was never loaded; the parked-domain trap was avoided by construction.** |

### Institutions (axis 18)
| target | result |
|---|---|
| `conestogac.on.ca/fulltime/community-integration-through-cooperative-education` (guessed, no hyphen) | **404 carrying 72,035 bytes** |
| `conestogac.on.ca/sitemap.xml` | 200, **1,944,237 b** — gave the real `co-operative` slug plus the `?id=26778` children and the accessibility-awards page |
| `…/description?id=26778` · `…/admissions?id=26778` | 200 (122,904 / 97,115 b) — the programme, the exclusions, the full 2026-27 fee table |
| `…/student-financial-services/awards/accessibility-registered-students` | **ZERO-BYTE body** — named, high-value, **not read** |
| `conestogac.on.ca/accessibility-services` | **302 → `studentsuccess.conestogac.on.ca/accessible-learning`** (200, 13,708 b) — a different subdomain |
| `grhosp.on.ca` (both schemes) | **`000` ×2 — DEAD** |
| `www.smgh.ca` | **302 → `wrhn.ca`** |
| `www.wrhn.ca` (plain curl) | **200, 32,796 b whose body is a Cloudflare block** ("unable to access wpewaf.com") |
| `r.jina.ai/https://www.wrhn.ca/` | 200, 21,673 b — WRHN confirmed, 11 languages, security-incident notice, Published Time 2025-07-02 |
| `r.jina.ai/…/healthcare-services` | 200, 19,260 b — **only 11 service children**; the rest is a JS accordion |
| `r.jina.ai/…/wp-json/wp/v2/pages?per_page=100` | 200, 8,363 b — **does not contain the service children** |
| `r.jina.ai/…/wp-sitemap.xml` → `/page-sitemap.xml` | 200 — **only ~70 URLs**, service children absent. Named next instrument: **`/resources-sitemap.xml`, `lastmod` 2026-08-21T18:00** |
| `www.cmh.org` | 200, 365,720 b — **verified BY ITS BODY** as Cambridge Memorial Hospital, separate from WRHN |
| `uwaterloo.ca/accessability-services/` | 200, 14,495 b — **not read** |
| `wlu.ca/services/accessible-learning/index.html` | **404 via a `/404/404.html` handler** — relaunch artefact; **UNSWEPT** |
| SEAC association domains: `ofcp.ca` · `opvic.ca` · `voicefordeafkids.com` · `caddac.ca` · `idaontario.com` | 200 ×5 (52,150 / 15,900 / 11,143 / 43,231 / 27,449 b) — liveness only |
| `viewsontario.ca` (guessed) | **`000`** — failed guess, **not** an absence |

## Verified absences asserted (grain · method · source)

1. **Waterloo Region is not an FLSA-designated area.**
   *Grain:* Ontario statutory designation for French-language services.
   *Method:* full enumeration of the Act's repealed **SCHEDULE** (24 rows, via Wayback http replay of
   `ontario.ca/laws/statute/90f32`), plus **O. Reg. 407/94** and **O. Reg. 793/21** ("Designation of
   Additional Areas") in full, plus a 340-entry enumeration of **O. Reg. 398/93** (Designation of
   Public Service Agencies) — **enumerated, not place-name-grepped**, per the brief.
   *Corroboration:* first-party, from the region's own French-language health planning entity —
   *"La grande Région de Waterloo ne figure pas sur la liste."*
   *Distinguished:* **"no designated agency" ≠ "no French-language help."** AFKW (KW), the CCFC lead
   (Cambridge), eight French-medium schools with addresses, and `lignesanteww.ca` all exist and are
   recorded as the routing answer.
2. **North Dumfries HAS volunteer medical transport, and the City of Waterloo does NOT have it from
   this provider — the pool's open contradiction is resolved.** *Grain:* the per-service catchment of
   the region's urban volunteer-driver provider. *Method:* first-party service page over the
   enumerated provider set (Community Care Concepts — already closed by `07_browser.md`; Community
   Support Connections; City of Waterloo Home Support; Canadian Cancer Society). *Source:* CSC's own
   `/transportation/` page, quoted in full in the findings file.
3. **CSC Caregiver Support is not respite.** *Grain:* one named programme's own FAQ.
   *Source, quoted:* *"Unfortunately, we do not provide respite services for Caregivers."*
   Recorded because the programme's name would otherwise be filed under respite.
4. **`lignesanteww.ca` is not a French-language-service list.** *Grain:* the index's own scope
   statement. *Method:* read its `about.aspx`. *Source:* *"Plus de 3000 services y sont énumérés"* —
   the same database as `wwhealthline.ca`, in French.

## Things I explicitly did NOT settle, and did NOT convert into absences
- **Lions Foundation of Canada Dog Guides** — catchment unknown (Cloudflare-200 + a 404 on the
  guessed path). Next: `r.jina.ai/https://www.dogguides.com/get-a-dog-guide/`.
- **K-9 Country Inn Working Service Dogs** — domain `000`; **no registry leg run.**
- **Centre communautaire francophone de Cambridge (CCFC)** — guessed domain `000`.
- **ACFO / Carrefour communautaire francophone in the region** — not swept.
- **Carrefour des Femmes du Sud-Ouest / Réseau-femmes du Sud-Ouest** — FLSA-designated with no
  scoping clause; Waterloo catchment untested.
- **WRHN's outpatient / ABI / rehab / mental-health day-programme layer** — accordion not enumerated.
- **Cambridge Memorial Hospital's programme list** — not enumerated.
- **University of Waterloo** (AccessAbility, Centre for Bioengineering, the autism research/clinic
  layer) and **Wilfrid Laurier University** — **entirely unswept.** Laurier is the only in-area
  institution with **zero** mentions across `data/` and every pool file.
- **Conestoga's accessibility-registered-students awards page** — zero-byte body, unread.
- **Kitchener Downtown CHC** — not swept.
- **"Wellesley Hospice / Woolwich CHC"** — I added one more negative at a new grain (absent from
  three `wwhealthline` palliative nodes at the WaterlooWellington grain) but **did not phone**, so it
  stays open, consistent with `06_snowball.md` and `07_browser_sub_registry.md`.
- **Wish-granting programmes** (Make-A-Wish SW Ontario, Shine Foundation, Starlight, Guelph Wish
  Fund) — surfaced from the palliative taxonomy, **none own-sited**, handed on as leads.

## Method notes worth exporting to the runbook
1. **A failed domain GUESS is not an absence — and the pool has already lost one org to this.**
   `06_snowball_hunt.md` abandoned Lisaard on a single `000`; four more of my own guesses also
   failed; the true domain came off a **third-party record's `Website:` field**. Rule: after a
   failed guess, go to a REGISTRY, never to another guess.
2. **`cscmow.org` and `communitycareconcepts.ca` are BOTH false-dead to an https-only tool.** Two of
   the region's three volunteer-transport providers. An https-only prober records the volunteer-
   transport layer of Waterloo Region as roughly one-third of what it is.
3. **New variants of the "a 200 is verified by its body" trap, all measured today:** a **2-byte body**
   (`afkw.org`), a **zero-byte body on a live site's real-looking slug** (`/healing-little-hearts/`,
   `/faq/`, Conestoga's awards page), a **404 carrying 72 KB** and another carrying **80 KB**, a
   **Cloudflare block served as a 41 KB 200** (`dogguides.com`) and again as a **32 KB 200**
   (`wrhn.ca`), a **184-byte "Object moved"**, and — the one I liked most — **a fully valid Ontario
   regulation that was simply the wrong regulation** (`/900398` = burley tobacco marketing, where
   the FLSA agencies register is `/930398`). **A well-formed body is not the right body.**
4. **Wayback replay over `http://` succeeded where `https://` refused the connection**, in the same
   session. Worth trying before concluding the archive is unreachable.
5. **The healthline two-alphabetical-run boundary fired exactly as documented** and would have put
   an Oakville hospice inside Waterloo Region if read as one list.
6. **`wp-json/wp/v2/pages?per_page=100&_fields=slug,link,modified` was the single highest-yield
   instrument of this sweep** — it found Healing Little Hearts, CSC's `/fees/` page, NSD's programme
   pages and their `modified` dates, all at zero search cost. But note the WRHN counter-example:
   **`wp-json/pages` does NOT return custom post types**, so on a hospital site it silently omits the
   service layer. Check the CPT sitemaps before believing a `wp-json` enumeration is complete.
