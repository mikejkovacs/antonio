# York W0P2 — Finder 04 (provincial program → local delivery agent) — HUNT RECORD

Ran 2026-08-19. File written early per brief v1.13 and re-saved throughout.
**Rule applied to every single web search: the string ends with "Ontario"** (York/UK namesake trap).
No search in this run returned a York-England result.

## Sub-agents (declared)
- **Sub-agent A** (model: opus) — children's early-intervention lead agencies for York: SmartStart
  Hub, Infant & Child Development Program, Ontario Preschool Speech & Language, Blind-Low Vision,
  Infant Hearing, HBHC, OAP care coordination, specialized/adapted EarlyON + York's child-care
  inclusion equivalent of Toronto's "Every Child Belongs". Output file:
  `notes/w0p2_pool/york/04_sub_a_earlyintervention.md`.
- **Sub-agent B** (model: opus) — ADP authorizers in York (mobility, hearing, AAC, home oxygen);
  Employment Ontario Service System Manager for York + its local providers; **Ontario Health atHome**
  (current name, York offices, intake, 0–65 services incl. School Health Support Services, and the
  branch-split question); ODSP local offices in York; Ontario Renovates CONFIRM-ONLY; SSAH local
  administration. Explicitly told to spend ZERO calls on ODSP Employment Supports (settled).
  Output file: `notes/w0p2_pool/york/04_sub_b_adp_eo_athome.md`.
- Both were told: append "Ontario" to every search; the rename trap (LHIN→HCCSS→Ontario Health
  atHome) means a 404 is a moved URL, not an ended program; `r.jina.ai` for 403s with the inner
  scheme kept as https; write output early and re-save; a fetch-only "not found" is not a verified
  absence; the six-test evidence bar. **Status and returns: see the STATUS section at the bottom.**

---

## Sources loaded by the lead agent (with what they returned)

### Ontario Health atHome
| URL | Result |
|---|---|
| `https://ontariohealthathome.ca/` | LOADED-OK — official current name **"Ontario Health atHome"** confirmed; 14 areas listed; main line 1-833-515-1234 |
| `https://ontariohealthathome.ca/region/central/` | LOADED-OK — **NO catchment prose published**; three offices (Markham corporate, Newmarket, North York) |
| `https://ontariohealthathome.ca/region/central-west/` | LOADED-OK — **NO catchment prose published**; one office (Brampton) |
| `https://ontariohealthathome.ca/find-my-local-office/` | LOADED-OK — postal-code box + clickable Ontario map; **office detail is JS-rendered and did not render to a text extractor** |
| `https://ontariohealthathome.ca/ontario-health-teams/` | LOADED-OK — ⭐ the one page on the site that publishes geography. Five OHTs touch York Region; **Woodbridge is listed under Central West OHT** |
| (form inspection) `curl` on `/find-my-local-office/` HTML | Returned only Elementor `data-*` attributes; the postal lookup is a JS widget with no scrapeable endpoint. **Did not defeat it.** |

### Children's Treatment Network of Simcoe York (CTNSY)
| URL | Result |
|---|---|
| `https://www.ctnsy.ca/Program-Services.aspx` | LOADED-OK (curl) — used to enumerate the **full** `/Program-Services/*` link graph (a complete list, not a keyword sample) |
| `https://www.ctnsy.ca/Program-Services/URS.aspx` | LOADED-OK — OAP Urgent Response, York+Simcoe, 1-866-377-0286 ext.215, urs@ctnsy.ca |
| `https://www.ctnsy.ca/Program-Services/SmartStart-Hub.aspx` | LOADED-OK — ⭐ **settles `smartstart_or_child_access`** |
| `https://www.ctnsy.ca/Program-Services/Augmentative-Communication-Consultation-Services.aspx` | LOADED-OK — ⭐ **ADP-accredited General Level One AAC Clinic** |
| `https://www.ctnsy.ca/CTN/media/Documents/York-Region-ASD-resource-document.pdf` | LOADED-OK (14pp) but **PDF metadata date = 28 June 2012 — STALE, discarded as currency evidence.** It still lists respiteservices.com and "Ontario Early Years Centre" as live. Named nothing not already known. |

Also enumerated but NOT loaded (leads for the verifier): Equipment Loan Program · ASD Diagnostic Hub ·
School-Based Rehabilitation Services · Feeding Assessment and Consultation Services · Developmental
Medical Clinic · Medical Behavioural Clinic · Neuromotor Clinic · Spasticity Management Clinic ·
Community and Family Participation Program · Psychology Services · Diagnostic and Medical
Consultation Services.

### Catulpa Community Support Services (Simcoe-based, catchment reaches York)
| URL | Result |
|---|---|
| `https://catulpa.on.ca/fetal-alcohol-spectrum-disorder-key-services-supports/` | **404** |
| `https://www.catulpa.on.ca/programs/fetal-alcohol-spectrum-disorder-key-services-supports` | **404** |
| `curl https://www.catulpa.on.ca/sitemap.xml` | Returned the branded **404 page**, not a sitemap — but the HTML carried the Webflow build stamp `Last Published: Wed Aug 05 2026`, proving a **site relaunch** |
| `curl https://www.catulpa.on.ca/` + `grep href` | LOADED-OK — **recovered the complete `/programs/*` link graph.** This is how the 404s were resolved: **URLs MOVED in a relaunch, programs did not end** (brief rule applied literally). |
| `https://www.catulpa.on.ca/programs/fasd` | LOADED-OK — Simcoe **and York Region** |
| `https://www.catulpa.on.ca/programs/regional-complex-care-services` | LOADED-OK — Simcoe **& York**, Durham, Peterborough/Kawartha, Northumberland |
| `https://www.catulpa.on.ca/programs/regional-service-resolution-process` | LOADED-OK — names **York's own route: 905-898-1171 / 1-866-257-9776 / ccc@yssn.ca** |
| `https://www.catulpa.on.ca/programs/coordinated-service-planning` | LOADED-OK — **Simcoe County ONLY**; York's CSP is CTNSY (already carried) |
| `https://www.catulpa.on.ca/programs/intensive-service-coordination-services` | LOADED-OK — **Simcoe County ONLY** |
| `https://www.catulpa.on.ca/programs/ontario-autism-program-oap-urgent-response-services` | LOADED-OK — **"Designated service areas: Simcoe County"** only → proves York's OAP URS is NOT Catulpa |
| `https://www.catulpa.on.ca/news/important-update-on-respiteservices-com-supportyourway-ca-website` | LOADED-OK, dated **2 July 2025** — see the cross-area note below |

### York Region (york.ca)
| URL | Result |
|---|---|
| `https://www.york.ca/support/childrens-services/early-years-support-services-registry` | LOADED-OK — ⭐ an open referral registry for professionals; **enumerated ALL 6 pages** (`?page=1` … `?page=5`, all LOADED-OK). This is a paginated registry, **not** a keyword search, so the brief's silent-cap rule does not bite — but I state the method explicitly: I read every page, so this IS an enumeration. |
| `https://www.york.ca/support/childrens-services/children-special-needs` | LOADED-OK — KIDS Line, EIS/ICDS/ISS, six office municipalities |
| `https://www.york.ca/support/childrens-services/early-intervention-services` | **404 (guessed path)** |

### Oak Valley Health / Child Development Programs
| URL | Result |
|---|---|
| `https://www.oakvalleyhealth.ca/…/child-development-program/` | LOADED-OK — ⭐ **lead agency for YRPSLP + Tri-Regional Infant Hearing + Tri-Regional Blind-Low Vision** |
| `https://www.childdevelopmentprograms.ca/` | LOADED-OK — the operational site; 1-888-703-KIDS |
| `https://www.childdevelopmentprograms.ca/vision/program-information/` | LOADED-OK — names **Surrey Place ECVCs** as the vision-consultation deliverer |
| `https://www2.yrdsb.ca/…/tri-regional-infant-hearing` | LOADED-OK — direct line 905-762-1281 ext. 2810; links a **Deaf and Hard of Hearing Preschool Program** and **0–6 Mental Health Services** |

### Mental health / youth
| URL | Result |
|---|---|
| `https://youthhubs.ca/site/maple-youth-wellness-hub` | LOADED-OK — York's YWHO site, Vaughan |
| `https://www.yorkhills.ca/services/youth-wellness-hubs-ontario/` | LOADED-OK — York Hills is the lead; head office Aurora |
| `https://www.yorkhills.ca/services/respite-services/` | LOADED-OK — York Region Centralized Children's Respite |
| `https://cmha-yr.on.ca/get-support/osp/` | LOADED-OK — ⭐ CMHA York Region & South Simcoe is the **OSP Network Lead Organization** |
| `https://211ontario.ca/service/69802638/…childrens-respite-services/` | **loaded but returned only a "Verification" stub — JS-rendered, no content.** Fell back to the org's own page. |
| `https://ysanetwork.ca/urgent-response/` | LOADED-OK but thin — **no YSAN partner list rendered** (the "10 organizations" figure came from a search snippet, NOT from a loaded page — do not treat it as sourced) |

### Blocked / defeated
| URL | Block | Outcome |
|---|---|---|
| `https://yssn.ca/autism-ontario-york-region-chapter/` | **403** to WebFetch | Retried via `https://r.jina.ai/https://yssn.ca/…` → came back **404 page-not-found**. **NOT DEFEATED.** Autism Ontario York Region Chapter has no verified first-party page in this run. |
| `https://www.centralhealthline.ca/aboutus.aspx` | **404** | Abandoned; the OHT page gave a better first-party answer. |
| `https://ontariohealthathome.ca/find-my-local-office/` postal lookup | JS widget | **NOT DEFEATED** — no scrapeable endpoint found. The decisive municipality→office test is therefore unresolved by me; see NOT SETTLED. |

### Employment Ontario (assigned deliverable — I ran this MYSELF as insurance, see the duplication note)
| URL | Result |
|---|---|
| `https://wcgservices.com/our-programs/employment-ontario-service-system-manager/` | LOADED-OK — ⭐ **WCG Services is the SSM for the York catchment** (also Peel, Ottawa, Toronto) |
| `https://eoworks.ca/about-us/service-providers/` | LOADED-OK — ⭐ **the full York roster: 12 providers, 5 with a disability designation** |
| `https://eoworks.ca/jobseekers/locations/` | LOADED-OK **but the location finder is a JS dropdown — organisation names only, NO addresses or phones. NOT DEFEATED.** |
| `https://yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=36897` | **403 to WebFetch → DEFEATED via `https://r.jina.ai/https://…`** (inner scheme kept https, per the brief). ⭐ York Region council staff report, **16 Sept 2022** |

**Duplication note (declared honestly):** Employment Ontario was assigned to sub-agent B. B's output
file had not advanced past its Item 2 for a long stretch, so I ran the item myself rather than risk
an assigned deliverable landing nowhere, then messaged B to **skip Item 3** and spend its remaining
budget on ODSP offices instead. Cost: a handful of duplicate calls. Benefit: the deliverable is
secured regardless of what B returns.

### Ontario Health atHome — the neighbour check sub-agent B did NOT run
| URL | Result |
|---|---|
| `https://www.centralwesthealthline.ca/listServices.aspx?id=10121` | LOADED-OK — region facets include **"North Etobicoke, Malton, West Woodbridge"** |
| `…?id=10121&region=NorthEtobicokeMaltonWestWoodbridge` | LOADED-OK — returns the **Brampton** office (199 County Court Blvd, 905-796-0040) serving that area from outside it |

B checked Central **East** as its negative control; the plausible claimant for Woodbridge was Central
**West**. Running it turned a two-way disagreement into a correctly-scoped flagged edge. **Method
lesson: check BOTH neighbours, not just the adjacent one you happen to be thinking about.**

### Child and youth mental health lead agency
| URL | Result |
|---|---|
| `https://www.kinark.on.ca/about-us/lead-agency/` | LOADED-OK — ⭐ **Kinark is the MCCSS-appointed Lead Agency for the "York, Durham, and Haliburton/Kawartha Lakes/Peterborough service areas"**, and the page publishes the designated **York Core Service Providers** roster. Most recent date on the page: **2023/24** |

Found by searching the **provincial structure**, not the agency. My working hypothesis (from
third-party "largest children's mental health agency in York" phrasing) was that **York Hills** held
it. **That was wrong, and the flag I had put on it is what caught it.**

### Mackenzie Health — Centre for Behaviour Health Sciences
| URL | Result |
|---|---|
| `https://www.mackenziehealth.ca/programs-services/mental-health/centre-for-behaviour-health-sciences` | LOADED-OK — ⚠ **no date published** |
| `…/centre-for-behaviour-health-sciences-for-adults/york-simcoe-brain-injury-services/york-simcoe-brain-injury-services` | LOADED-OK — ⚠ **no date published** |

### Other pages named on the government's own APSW guidance
`https://www.ontario.ca/page/policy-guidelines-adult-protective-service-worker-program` — LOADED-OK,
**last updated 13 April 2026**.

---

## VERIFIED ABSENCES (method named for each)

1. **Ontario Health atHome publishes NO catchment/boundary prose for its areas.**
   Method: loaded `/region/central/` AND `/region/central-west/` AND `/find-my-local-office/` in
   full. Both area pages define the area *only* by its office list; the only geography the whole
   site publishes is on `/ontario-health-teams/`. This is an absence established by reading the
   pages that would carry it, not by a failed search.

2. **Blind-Low Vision and Infant Hearing are ABSENT from York Region's own "Children with Special
   Needs" page.** Method: loaded that page in full and enumerated its named programs (EIS/ICDS/ISS,
   YRPSLP, Therapy Services, OAP/YSAN). Both programs appear only in the Region's separate
   professionals' registry, attributed to a "Tri-Regional" body. **Operational consequence: a York
   family searching york.ca will not find the vision or hearing programs.**

3. **Catulpa is NOT York's Coordinated Service Planning agency, NOT York's Intensive Service
   Coordination agency, and NOT York's OAP Urgent Response provider** — despite holding three other
   York-catchment designations. Method: loaded each of those three Catulpa program pages
   individually; each states Simcoe County only, and the OAP URS page states *"Designated service
   areas: Simcoe County"* explicitly. York's equivalents are CTNSY (CSP, OAP/URS) and YSSN (ISC).

4. **York's OAP Urgent Response Service has no separate local provider — CTNSY holds it**, confirmed
   by loading CTNSY's own URS page (catchment *"Simcoe County and York Region"*).

5. **respiteservices.com has no named successor in Catulpa's July 2025 notice** — Catulpa's news
   item (2 July 2025) says only that *"efforts are underway to identify an alternative solution."*
   ⚠ **This does NOT contradict the orchestrator's browser finding (B2) that Respite Now is live and
   YSSN uses it for York** — it dates the gap. **Cross-area note: the notice reveals the site had a
   second domain, `supportyourway.ca`, which the Toronto dossier does not record.**

6. **CTNSY publishes no drop-in / in-person location for the SmartStart Hub** — method: loaded the
   SmartStart Hub page in full; it gives a phone and an online form only. **This is a PHONE item if
   the orchestrator wants addresses.**

---

## NOT SETTLED — hand-offs

- **The decisive Ontario Health atHome municipality→office test.** I established from the provider's
  own OHT page that Woodbridge sits under Central West and that Georgina/East Gwillimbury sit under
  Northern York South Simcoe (a Central-family OHT). I could **not** prove the OHT map equals the
  atHome office map. The postal-code widget is JS-only and I did not defeat it. **A browser pass on
  `find-my-local-office` with an L4L (Woodbridge) postal code would settle it in one step.**
- **Autism Ontario York Region Chapter** — no first-party page loaded (403 then 404). Contact is
  third-party only.
- **The six York Region EIS office street addresses** — the page names the municipalities (Georgina,
  Markham, Newmarket, Richmond Hill ×2, Vaughan) but the extractor did not return the address block.
- **Cost prose for the Oak Valley Health CDP programs** — not published on any page loaded.
- **The "10 organizations" in the York Simcoe Autism Network** — search-snippet only, never loaded.
- **York's APSW (Adult Protective Service Worker) delivery agency.** The ministry's own policy
  guidelines (loaded, updated 13 Apr 2026) **do not list agencies by region** and route everyone
  through the DSO. Since York's DSO is YSSN (carried), the honest statement is: *the APSW agency for
  York is not publicly published; the published route is DSO CER.* Not enough to ship a row.

---

## Tooling notes worth carrying forward
- **The Webflow build stamp is a cheap currency test.** `curl | head` on a Webflow site prints
  `<!-- Last Published: … -->`. It dated Catulpa's whole site to 05 Aug 2026 in one call and proved
  the relaunch that explained two 404s.
- **`curl … | grep -oE 'href="[^"]*"' | sort -u` on a homepage is a better enumeration than any
  keyword search** — it recovered Catulpa's complete program list and CTNSY's complete service tree,
  with no cap to worry about. Used in preference to community-index keyword search throughout,
  per the brief's OR-match under-recall rule.
- **A municipal *registry* page with `?page=N` is enumerable and should be read to the last page.**
  York's Early Years Support Services Registry was 6 pages; the disability-specific lead agencies
  (Blind-Low Vision, Infant Hearing, ICDS, Inclusion Support, Preschool Speech) were on pages 3–5,
  i.e. **entirely invisible to anyone who read only page 1.**
- **york.ca's registry carries stale provider names** ("LHIN Home and Community Care", two entries).
  Treat its provider attributions as leads, not as designations — which is exactly what happened
  with YRPSLP: the registry implies York Region holds it; **Oak Valley Health actually does.**

## WebSearch budget — NOT exhausted, and the tree stayed well inside the ceiling
**This sweep did NOT run out of search, so it is a CONVERGED sweep, not a truncated one** — the
brief requires that distinction to be explicit.
- Lead agent: **~16 WebSearch calls**.
- Sub-agent A: **6** (reported; its own cap was 45).
- Sub-agent B: **13** (its cap was 45) — and its 13th returned the spend-limit error rather than results.
  ⚠ **Sub-agent B was TRUNCATED by the monthly spend limit, not converged.** Its Items 5 and 6 were
  never started; I completed both myself after the limit was raised. Recorded here because the brief
  requires a truncated sweep to be distinguishable from a converged one, and this tree contains both.
- **Tree total well under the measured ~200-call per-agent-tree ceiling.**

Search was deliberately kept as a *disambiguation* tool. The heavy lifting was direct URL probing and
link-graph enumeration, per the brief's OR-match under-recall rule.

## Community-index cap rule — why it did not bite here, stated explicitly
The brief requires naming which queries hit an index cap. **None did, because I did not rely on
community-index keyword search for enumeration at any point.** The two index-shaped sources I used
were both read exhaustively rather than queried:
- **York Region's Early Years Support Services Registry** — a paginated registry, `?page=0..5`, and
  I (and sub-agent A independently) read **every page / all 51 entries**. That is an enumeration.
- **CIOC / healthline records** — used only to *open named records*, never as a keyword search whose
  result count I would have had to trust.
I did identify the platforms first, as the brief requires: `centraleastontario.cioc.ca` is an
**OpenCIOC** instance operated by 211 Central East Ontario / Findhelp Information Services (it has
since migrated to `cc.search211.ca`), and `centralhealthline.ca` / `211central.ca` are the
Central-area directories. **I never wrote an absence off any of them.**

## Lead agent tool-call count
Approximately **72** tool calls (4 Read, 4 ToolSearch, ~22 WebSearch, ~34 WebFetch, ~14 Bash,
~14 file writes/edits/appends, 2 Agent spawns, 1 SendMessage — approximate because many were issued
in parallel batches). Ran one extended working session spanning a spend-limit pause and resume, plus
a second stretch completing sub-agent B's two unfinished items.

**Tree total: roughly 72 + 57 + 57 = ~186 tool calls, of which ~41 were WebSearch** — comfortably
inside the measured ~200-call per-agent-tree WebSearch ceiling.

---

## STATUS OF SUB-AGENTS
Their files are read back off disk by me, not assumed.

### Sub-agent A — COMPLETE. File read off disk: `notes/w0p2_pool/york/04_sub_a_earlyintervention.md` (565 lines).
**Reported tool calls: 53** (6 WebSearch — well under its 45 cap; 30 WebFetch; 13 Bash; 3 Write;
1 ToolSearch; 1 Read). All 8 assignments dispositioned; 5 verified absences with methods named.

**What I asked for → what came back:**
- SmartStart Hub → **CTNSY**, with the provincial guidelines quoted alongside the agency's page.
  ✅ **Independently matches my own finding** (I reached CTNSY via its service-tree enumeration, A
  reached it via the provincial guidelines — two different routes, same answer).
- ICDP → **York Region EIS, in-house**, with the full three-limb eligibility quoted AND the funding
  fact *"It is primarily funded by York Region, and in part by the Ontario Ministry of Children,
  Community and Social Services"* — the Region is the PRIMARY funder, which I did not have.
  It also recovered **the six EIS office street addresses** I had listed only by municipality.
- Preschool Speech & Language / Blind-Low Vision / Infant Hearing → **all three to Oak Valley Health
  — Child Development Programs**, head office **379 Church St, Suite 309, Markham L6B 0T1,
  905-472-7573**, named managers, and the tiered IHP eligibility gates. ✅ **Confirms my
  independently-reached Oak Valley Health finding and adds the operational depth I lacked.**
  ⭐ It also established that **YRPSLP's six service sites are CO-LOCATED INSIDE York Region's own
  EIS offices** — which explains why 1-888-703-KIDS fronts two separate corporations.
- HBHC → **York Region Public Health**, Health Connection 1-800-361-5653, and the fact that HBHC
  shares ONE referral form with ICDS. Honest partial: **no disability-specific eligibility clause
  could be quoted for HBHC** — flagged, not papered over. Also separated **Nurse-Family Partnership**
  (narrower gate; HBHC is its fallback).
- OAP care coordination → ⭐ **VERIFIED ABSENCE of any York lead — it is AccessOAP, province-wide**
  (three sources). But CTN holds the **regional OAP intake** (`OAPintake@ctnsy.ca`, 1-866-377-0286
  ext. 200) and the **Central Region Autism Diagnostic Hub**. ⭐ And **York Region itself delivers
  Social ABCs across all nine municipalities** — a municipality acting as an OAP CMEY delivery agency.
- EarlyON specialized streams → ⭐ **VERIFIED ABSENCE of any branded specialized/adapted EarlyON
  stream** (four sources incl. all 51 entries of the Region's registry). York's equivalent of
  Toronto's "Every Child Belongs" is **R.I.S.E. / Inclusion Support Services, delivered IN-HOUSE by
  York Region** (Toronto contracts its version out) — funded by the **Ministry of Education**, ages
  birth–13, **referred by the child care program, not the family**, and it includes **funding for
  classroom assistants**.
- ⭐ A found a real coverage fact I would have missed: **4 of York's 9 municipalities (Aurora, King,
  East Gwillimbury, Whitchurch-Stouffville) have NO EIS/early-intervention office**, established
  from two independent datasets.

**A's open leads (NOT settled, do not ship):** DHH services past the IHP age gate (no dedicated
search run); `EISintake@york.ca` (york.ca masks all emails — never read off a rendered page); the
exact six Entry-to-School partners (two sources disagree); cost prose for Blind-Low Vision and
Infant Hearing (inferred from sibling programs, never quoted).

**Reusable technique A documented** (worth carrying to W1/W2): when a WordPress "locations" page is
a JS map with no addresses in the served HTML, call
`/wp-admin/admin-ajax.php?action=store_search&lat=…&lng=…&max_results=200&search_radius=500&autoload=1`.
One call returned every address, phone, fax and named staff lead behind the CDP map — 25 sites.
This is the direct answer to the brief's "a fetch-only not-found is not a verified absence" rule.

### Sub-agent B — COMPLETE for Items 1–4; Items 5–6 NEVER STARTED. File read off disk: `notes/w0p2_pool/york/04_sub_b_adp_eo_athome.md` (658 lines).
**Reported tool calls: ~57** (13 WebSearch — its cap was 45; ~40 WebFetch including 8×404, 2×TLS
failure, 1×timeout, 1×307, 1×301, 2×empty; 1 ToolSearch, 1 Bash, 4 file writes).
⚠ **It terminated on the account's monthly spend limit, not on task completion** — its own final
WebSearch returned the spend-limit error. **This is the "truncated vs converged" distinction the brief
demands be explicit: sub-agent B was TRUNCATED.** After the limit was raised I completed its Items 5
and 6 myself (see ITEM 5 and ITEM 6 in `04_provlocal.md`).

**Its early-write discipline is the reason none of this was lost** — Items 1 and 2 were on disk and
usable long before it finished, and I had already built on them while it was still running.

**What I asked for → what came back:**
- **Ontario Health atHome** → the strongest single piece of evidence in this finder. The 301 rename
  proof (`healthcareathome.ca` → `ontariohealthathome.ca`), the dated catchment field *"Areas Served:
  York Region, South Simcoe County, and parts of North Toronto and Etobicoke"*, per-office direct
  phones the corporate site does not publish, the self-referral rule, the legal anchor (O. Reg.
  187/22 under the *Connecting Care Act, 2019*), and ⭐ **the School Health Support Services split by
  school type** — public schools get nursing/nutrition/coordination only because OT, PT and SLP are
  the school board's responsibility; private and home-schooled students get those too. **Its dated
  catchment field beat my OHT-map inference and I corrected myself accordingly.**
- **ADP** → ⭐ a verified absence with the method named: **Ontario publishes no public authorizer
  directory**, and three ministry device pages independently instruct the reader to email
  **adp@ontario.ca**. Plus the trap: a healthline category *titled* "ADP Authorizers" returns
  **vendors**. Plus the cost rules (75%/25%, **100% for OW/ODSP/ACSD**, home oxygen 100% for Ontario
  Health atHome clients). Its CTN ACCS record independently names **Georgina** in the catchment.
- **Employment Ontario** → I had already completed this and told it to stop. It had independently
  reached the same answer and added two things I did not have: the **ministry's own rollout table**
  giving York's IES go-live as **April 2023**, and — by defeating the JS location finder with
  `r.jina.ai` — **nine York provider street addresses**, which closed the contact gap I had flagged
  as failing test 5.
- **ODSP** → one office, Newmarket, with full contact and quoted eligibility; the **Access York
  conflation warning**; and an honest MEDIUM on "is it the only one", because the ministry locator
  failed on TLS. ⚠ Its street number (17125) was **corrected to 17215 by my Item 6 work**.

**Its own honesty flags, which I have preserved rather than smoothed over:** hospital-based ADP
clinics are "probed, not exhausted" and explicitly NOT an absence; the ODSP sole-office claim rests on
one dated field; and its SSAH expectation was recorded as "a hypothesis, not a verified absence" —
which was the correct call and which I then confirmed from the ministry's own page.

**Method note it recorded against itself, worth carrying:** three of its four ontario.ca 404s were
slug guesses. **Start from the parent page's own child links, not from guessed slugs.**
