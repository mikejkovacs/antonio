# Niagara — modality 04_provlocal — HUNT RECORD

**STATUS: COMPLETE.** Agent model: **Opus**. Started 2026-08-21.

## ⚠ SUB-AGENTS: ATTEMPTED AND BLOCKED — declared
I attempted to spawn **2 sub-agents, both on Opus, model named explicitly on the spawn**, in a
single parallel call:
- **Sub-agent A (Opus)** — ADP (data.ontario.ca CKAN vendor registries + Niagara authorizers by
  device class), ODSP Niagara offices, Employment Ontario SSM + disability-stream providers.
- **Sub-agent B (Opus)** — MCCSS transfer-payment agency enumeration (register-enumeration, not
  place-name grep), Community Networks of Specialized Care + adult dual-diagnosis pathway, and
  the post-`respiteservices.com` respite route.

**BOTH CALLS FAILED with the same harness error**, verbatim:
> "Concurrent subagent limit reached. You can run 20 subagents at once. Do not retry."

The W1 sweep already had 20 agents in flight. The tool instructed "Do not retry", so I did not.
**I therefore ran the ENTIRE modality single-handed on Opus.** Nothing was delegated, so there is
no delegated work sitting on disk to re-check. Both briefs are preserved in this session's
transcript if the orchestrator wants to re-run either arm when the tree drains.

## Method summary
Modality `04_provlocal` = provincial/federal programme -> its LOCAL DELIVERY AGENT in Niagara.
Ran on **Opus**, single-handed (sub-agents blocked, see above). ~85 tool calls, roughly 2.5 hours
of wall clock. **6 WebSearch calls.** Everything else was direct URL probing, CKAN/WordPress-REST
API enumeration, sitemap enumeration, an undocumented ASP endpoint, and local PDF extraction.

## ⚠ I did NOT run out of search
**6 of the ~200 per-agent-tree WebSearch budget used**, all with "Ontario" appended:
1. `ODSP office St. Catharines Niagara Ontario Disability Support Program local office address`
   → led to the MCSS **Office Locator**, which became the register I enumerated.
2. `Niagara community legal clinic ODSP appeals Ontario legal aid clinic St. Catharines Welland`
   → the clinic and its `.com` domain (the `.ca` does not resolve).
3. `Employment Ontario Service System Manager Niagara catchment Employment Services Transformation
   announcement Ontario` → pointed at EOPG, where I then found the two dated ADM memos directly.
4. `Community Network of Specialized Care Central West region Niagara Hamilton dual diagnosis
   Ontario host agency` → led to community-networks.ca; the answer turned out to be the **Southern**
   network, not Central West — **the search's premise was wrong and the first-party page corrected
   it.** A good illustration of why the register is read, not the search result.
5. `Fedcap Ontario Service System Manager Hamilton-Niagara employment services provider network...`
6. `"Community Living Fort Erie" Ontario address phone developmental services` and
   `"Niagara Support Services" Ontario developmental disabilities address phone St. Catharines`
   (2 calls) — the first resolved, **the second returned no matching organisation at all**, which is
   why Niagara Support Services is recorded as UNRESOLVED rather than found or refuted.

## Registers ENUMERATED (never grepped for the area name)
1. **Ontario ADP vendor open data (data.ontario.ca CKAN).** `package_search?q=assistive+devices`
   (200, `success:true`, count 12) → `package_show` × 9 → **all 13 English CSVs downloaded**
   (8 KB–382 KB) → **4,908 rows filtered locally in python** by a municipality-alias map plus a
   postal-FSA cross-check. Also ran `package_search?q=vendors&rows=60` (34 results) to confirm no
   14th device-class file exists. Every package carries `current_as_of: 2026-03-25`.
   - The alias map (mapping back to municipality): Fort Erie ← Crystal Beach/Ridgeway/Stevensville/
     Bridgeburg/Douglastown/Black Creek/Snyder · Lincoln ← Beamsville/Vineland/Vineland Station/
     Jordan/Jordan Station/Campden/Prudhommes/Tintern/Rockway · West Lincoln ← Smithville/
     Wellandport/St. Ann's/Caistorville/Abingdon/Silverdale/Attercliffe/Caistor Centre/Bismark/
     Canborough/Grassie · Pelham ← Fonthill/Fenwick/Ridgeville/North Pelham/Effingham · NOTL ←
     Virgil/St. Davids/Queenston · Port Colborne ← Humberstone/Sherkston · Niagara Falls ← Chippawa/
     Stamford/Drummondville · Thorold ← Thorold South/Port Robinson/Allanburg/Beaverdams ·
     Wainfleet ← Winger/Long Beach · Welland ← Dain City/Cooks Mills · St. Catharines ← Merritton/
     Port Dalhousie/Power Glen.
   - **⚠ MEASURED: a City-column filter ALONE gets it wrong in BOTH directions.** My first pass used
     a Niagara-FSA whitelist that omitted **L0R** and wrongly reported **Lincoln and West Lincoln as
     ZERO**; they actually have 4 and 1 (Beamsville and Smithville sit in L0R, which straddles
     Niagara/Hamilton/Haldimand). Reading the disagreements between the two filters — rather than
     trusting either — is what produced the correct table AND the two registry data defects
     (`Special Needs Computer Solutions Inc.` City=St Catharines/PC=L7R7L9 Burlington;
     `Breathing Solutions` City=Oshawa/PC=L2J2K1 Niagara Falls). **Propagate this to other areas.**
2. **MCCSS Ontario Works / ODSP Office Locator** — `http://www.officelocator.mcss.gov.on.ca/`.
   ⚠ **HTTP only; `https://` returns `000`.** The HTML is an **empty JS shell** — zero `<form>`,
   `<select>`, `<option>` or `<input>` elements survive a scrape, so a fetch-only read looks like no
   data at all. Reading the inline script gave the endpoint:
   **`connector.aspx?lang=en_CA&q=<postal FSA or city>`** (needs a Referer header to be safe).
   **Queried for 19 FSAs covering all twelve municipalities.** The source also names an
   `App_Data/data/Offices.xml`; I probed 5 plausible paths, **all real 404s (1,245-byte bodies)**,
   and the source's own comment says *"Currently the status is showing as 403 - Forbidden"* — so
   the XML is not reachable and `connector.aspx` is the only way in. **Reusable in every other W1 area.**
3. **respiteservices.com host-agency list** — the live `/index.html` (200, © 2025) publishes the
   **complete 16-community host list**, read in full. **Niagara is not on it.** (§8.)
4. **Community Networks of Specialized Care `/network-regions/`** — all 7 network regions read, not
   searched; Niagara sits in **South Region**, accountability agency **Bethesda Services**.
5. **Provincial TTY vendor file** — all 33 rows read to establish the region-wide absence and the
   nearest alternative.
6. **WordPress REST page indexes**, enumerated in full (and free of WebSearch budget), each giving
   `modified` dates for currency at zero extra cost:
   `dsohnr.ca` (15 pages) · `passporthn.ca` (16) · `cschn.ca` (26+) · `community-networks.ca` ·
   `niagaracommunitylegalclinic.com` (19) · `eopg.labour.gov.on.ca` (via `?s=` HTML, see below).
7. **Sitemaps enumerated in full:** `niagarachildrenscentre.com` (**108 English URLs** — this is
   where `/SSAH`, `/infant-child-development`, `/smartstarthub`, `/coordinated-service-planning`,
   `/infant-hearing-program`, `/school-based-rehabilitation-services` and `/preschool-resource` all
   came from; none is reachable from the front page's top nav) · `contactniagara.org` (22) ·
   `bethesdaservices.com` · `hoteldieushaver.org`.

## Blocked / failed, and what I did about it
| URL | result | what I did |
|---|---|---|
| `https://www.officelocator.mcss.gov.on.ca/` | `000` (no TLS) | dropped to **http://** — works |
| `officelocator…/offices.xml` + 4 other paths | true 404, 1,245 B | read the JS for `connector.aspx` instead |
| `feats.app.grants.gov.on.ca` | `000` | **UNRESOLVED** — EO provider list not enumerated |
| `eoss.tcu.gov.on.ca/EOSSPortal/en/index.htm` | `000` | ditto |
| `ontario.ca/page/find-employment-ontario-service-provider` | **true 404 with a 27,519-byte body** | recognised as ontario.ca's 404 page by its size + body, not by status |
| `ontario.ca/locations/socialservices` | **404 with a 27,505-byte body** | same; the register is the MCSS locator, not ontario.ca |
| `eopg.labour.gov.on.ca/wp-json/wp/v2/posts` | **not JSON** (WAF/HTML) | used `?s=<query>` HTML search + href scrape → found both ADM memo PDFs |
| `niagaracommunitylegalclinic.**ca**` | `000` | the clinic is on **.com**; `niagaralegal.ca` **301s to a private law firm** (`hooshmand.legal`) |
| `clstcatharines.ca/index.php` (linked by Contact Niagara) | **real 404** | bare host `clstcatharines.ca` is 200 — stale link on a live page |
| `cl-grimsbylincoln.ca` | **301 → `inclusionwestniagara.ca`** | followed it: a live © 2026 successor with a 2026-2030 strategic plan. **Not a dissolution.** |
| `niagarasupportservices.ca/.com`, `nsscares.ca`, `ntec.on.ca`, `niagaratrainingandemployment.com` | all `000` | **recorded UNRESOLVED, not defunct** — registry step (CRA / 211 / Wayback CDX) not done |
| `clwp.ca` | homepage href showed `?password-protected=login` | the bare host is 200 and readable; **not a dead agency** |
| `niagara.211centralsouth.ca/results.asp?STerms=…` | **404** | ⚠ **platform identification: this 211 instance is NOT classic CIOC** — no `results.asp`; records live at `/detail/<id>/`. **I did not establish its search endpoint or its result cap, and I did not use it as a source.** A capped search is not an enumeration, so I left it alone rather than half-use it. **Named as an untouched leg.** |

Big-PDF handling: both MLTSD ADM memos and the 51-page DSOHNR Niagara housing guide were
`curl`-ed to disk and extracted with **`pypdf`** locally (1.5 MB / 51 pages for the housing guide).
No `r.jina.ai` was needed anywhere in this pass.

## Verified absences — grain, method, source
1. **No ADP vendor of any device class in WAINFLEET.** Grain: the province's complete ADP vendor
   register, all 13 device classes, `current_as_of` 2026-03-25. Method: full 4,908-row enumeration
   with an alias map + FSA cross-check. **HIGH.**
2. **No teletypewriter (TTY) vendor anywhere in Niagara.** Grain: the provincial
   `telecommunication_device` register (33 rows, the whole province). Method: all 33 rows read.
   Nearest: Canadian Hearing Services Hamilton, 905-522-0755. **HIGH.**
3. **No ODSP office anywhere in Niagara except St. Catharines.** Grain: MCCSS's own office locator.
   Method: 19-FSA enumeration covering all twelve municipalities. **HIGH.**
4. **Niagara was never a `respiteservices.com` host community.** Grain: the registry's own complete
   host list, © 2025, as published on the shutdown page. Method: full 16-item enumeration. **HIGH.**
   ⚠ Note the weaker sibling claim I am NOT making: "Niagara has no shared respite registry at all"
   is **MEDIUM** — I found no equivalent, but I did not sweep for a second one.
5. **Passport HN has no Niagara-side office.** Grain: `passporthn.ca`'s complete WordPress page
   index (16 pages) plus its published address. **"Administered centrally from Hamilton" is the
   answer, and it is recorded as an answer.** **HIGH.**
6. **Niagara Children's Centre has exactly one site.** Grain: its own 108-URL sitemap plus the
   Location block on every programme page. Method: sitemap enumeration + per-page read. **HIGH.**
Not asserted as absences: an EO provider list for Niagara; overnight respite beds; who covers
Niagara Falls/Thorold/NOTL for Community Living. **Unknown, not absent.**

## Corrections raised, both sides quoted
- **Phase A on 905-688-1890** ("the School Authority's own line, distinct from reception") vs five
  live NCC pages giving it with clinical/SSAH extensions. → it is the Centre's **second main line**.
- **Phase A / niagararegion.ca on the Fort Erie OW phone (905-354-3561)** vs the province's locator
  (**905-641-9230**). → two first-party sources disagree; **publish both or phone.** Not resolved.
- **`loc_cschn_hamilton`'s note** ("we will not publish a Welland number as the Hamilton contact")
  vs Contact Niagara naming 905-734-1141 x2222 as **Niagara's** French CYMH route. → the parked
  fact is exactly what this area needs.
- **`loc_bethesda`** ("serves the Hamilton area from a Niagara base", no address, medium
  confidence) vs Bethesda's © 2026 contact page giving **two Thorold addresses and a phone**, plus a
  Vineland treatment site. → for Niagara it is a primary local provider.
- **`loc_oh_athome_hnhb`'s note** ("never repeat the legacy name") vs **NCC's live page** still
  telling parents to contact "Home and Community Care Support Services". → a defect in a
  third party's live page, not in ours.

## What I could not settle
1. The **Employment Ontario provider list for Niagara** with a disability stream — the ministry's
   FEATS locator was unreachable from this host. The SSM (Fedcap) is settled; the doors are not.
2. **Niagara Support Services** and **Niagara Training & Employment Agency** — named by Contact
   Niagara, no live domain, no search match. Next step is a registry, not another domain probe.
3. **Who is the Community Living agency for Niagara Falls, Thorold and Niagara-on-the-Lake.**
4. **The CSP split** between Contact Niagara ("CSP System Lead") and Niagara Children's Centre.
5. **ADP authorizer designation vs ADP vendor registration** per device class — Hotel Dieu Shaver's
   AAC clinic is explicitly an "expanded level clinic"; no equivalent statement was found for
   seating/mobility, and no public Niagara authorizer roster exists that I could find.
6. **Out-of-home / overnight respite beds** in Niagara.
7. Whether SSAH **agency administration** by NCC is genuinely restricted to existing Centre clients
   (*"families of Centre clients"*) or is open to any Niagara family.
8. Who administered **ICDP in Niagara before 2025-04-01**.
9. **`niagara.211centralsouth.ca`** — platform not identified, cap not established, not used.

## Trap-5 catalogue — nothing new, one confirmation
No new false-200 variant surfaced in my pass. I did re-confirm the brief's **chrome-only 200**
class in a fresh shape: `ontario.ca` serves **true 404s with ~27.5 KB bodies**, and the MCCSS
Office Locator serves a **real 200 whose HTML contains no form controls at all** — the opposite
failure, where the status and the body are both fine but the *content* only exists behind an AJAX
call. **Add to the catalogue: "a 200 whose useful content is not in the HTML." The fix is to read
the page's own JavaScript for the endpoint, which took one extra call and unlocked a provincial
register.**

## Tool calls
~**85** (curl probes, python filtering, CKAN + WordPress REST enumeration, `connector.aspx`
queries × 19, `pypdf` extraction, file writes, 1 ToolSearch, **6 WebSearch**).
**Sub-agents spawned: 0 — 2 attempted on Opus, both refused by the harness concurrency limit
(see top of this file).**
