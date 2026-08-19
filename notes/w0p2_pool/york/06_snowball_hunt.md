# York W0P2 — modality 06 AGENCY SNOWBALL — HUNT RECORD

Finder 06. 2026-08-19. Written early per brief v1.13 and re-saved four times during the run.

**Every web search carried the literal token "Ontario"** (York collides with York, England; York
University; and the former City of York in Toronto — the last of which I actually tripped over,
see BLOCK-4 / correction C6).

---

## Files read off disk before starting (de-duplication)
- `notes/w0p2_pool/00_finder_brief.md` (v1.13)
- `notes/w0p2_pool/00_inventory_york.md`
- `notes/w0p2_pool/york/00_orchestrator_browser.md` — **B1–B9 read in full.** I did not redo B9
  (Georgina Island / Biindigen / community paramedicine), did not chase the refuted New Leaf
  francophone lead (B6), did not re-derive the O. Reg. 272/25 Markham designation (B7), and did not
  re-derive Respite Now (B2).
- `notes/w0p2_pool/york/02_211index.md` + `02_211index_sub_feeforservice.md` — finder 02's DS-agency
  candidates 1–17 and its "not yet individually verified" list. **I re-reported none of them.**
  02 had already enumerated the OAP provider list (1,026 clinician listings / 728 orgs / 48 with a
  York address) and MyCommunityHub, so I took axis (d) somewhere else: the **agency-side
  fee-for-service statement** (Reena, New Leaf) rather than another provider enumeration.
- `notes/w0p2_pool/york/04_provlocal.md` (headings) + `04_sub_a_earlyintervention.md` (Blocks 1–8,
  absences A1–A5, handoff leads). I extended rather than repeated: 04 owns the lead-agency
  designations, I took the **agency side** — Kinark, York Hills, Mackenzie Health CBHS, and the
  francophone EarlyON operator 04 had misnamed.
- `notes/w0p2_pool/01_municipal_extract.md` (first 80 lines) — for the extract file's shape.
- `notes/phone_ledger.md` — for its append format.

## ⚠ SUB-AGENTS: NONE — BOTH SPAWNS REFUSED
I attempted **two** sub-agents (model `opus`, one level deep) in a single parallel call:
- **Sub-agent A — Indigenous axis (a):** OFIFC friendship-centre check, the Indigenous Child and
  Family Well-Being Agency serving York, IPHCC/AHAC York catchment, Jordan's Principle / NIHB reach.
- **Sub-agent B — fee-for-service axis (d):** DSO CER agency list, New Leaf's Fee For Service terms,
  Passport-purchasable supports, and a named-agency check list (Reena, Vita, Christian Horizons,
  Bethesda, Corbrook, Job Skills, ABLE Network, Boomerang Health, Schwartz Reisman/Friendship Circle).

**Both returned `Concurrent subagent limit reached. You can run 20 subagents at once. Do not
retry.`** — the sweep-wide 20-agent cap was saturated by the parallel finders. Per the tool's own
instruction I did not retry. **I then did both axes myself**, at finder depth rather than sub-agent
depth. What that cost is stated honestly under "Where each axis landed" below.

---

## Sources, queries and fetches — everything, including the empties

### WebSearch — 14 calls, every one carrying "Ontario"
| # | Query | Result |
|---|---|---|
| 1 | "Addiction Services Central Ontario" York Region Ontario official website | ⭐ resolved the domain (`helpwithaddictions.ca`), address, catchment |
| 2 | French Language Health Planning Entity York Region Ontario entité… | thin on York; **but surfaced a real structural fact** — a French Language Health Planning **Centre** opened 2025-09-01 and the six Entités are being folded into it |
| 3 | "Centre Franco-Ontarien" OR "francophone" EarlyON child family centre York Region Ontario français | ⭐ surfaced "On y va" and the Markham/Vaughan French programming |
| 4 | Southlake Regional Health Centre York Region Ontario community resources family support directory disability | ⭐ surfaced the old `southlakeregional.org` resource page (which then proved unreachable) |
| 5 | "On y va" EarlyON Markham Kleinburg York Region Ontario francophone organisme responsable | ⭐ named **Centre francophone du Grand Toronto** as operator + `centreONYva@centrefranco.org` |
| 6 | Indigenous friendship centre York Region Ontario OFIFC member Newmarket Vaughan Markham | **empty for York** — no centre found; fed absence AB1 |
| 7 | Indigenous child and family well-being agency serving York Region Ontario designated CYFSA | ⭐ surfaced **ANCFSAO's agency list** and DBCFS |
| 8 | Native Child and Family Services of Toronto service area York Region Ontario catchment "York" locations | ⚠ **the namesake trap fired** — returned two "York, ON" addresses that are in the former City of York, Toronto (correction C6) |
| 9 | Mackenzie Health "Centre for Behaviour Health Sciences" York Region Ontario developmental disability referral | ⭐ recovered the correct URL after my guessed slug 404'd, plus the eligibility prose |
| 10 | Developmental Services Ontario Central East Region York Region Ontario office address agencies list dsontario | resolved `dsontario.ca/agencies/dso-central-east` |
| 11 | Indigenous health access centre OR "Aboriginal Health Access Centre" serving York Region Ontario Georgina Newmarket Vaughan | **empty for York** — ⭐ but surfaced the healthline taxonomy node that became the METHOD for AB1/AB2 |
| 12 | Friendship Centre nearest York Region Ontario Barrie Native Friendship Centre catchment Georgina Newmarket Indigenous services | ⭐ surfaced **BANAC** ("Simcoe, York and Muskoka") |
| 13 | services en français York Region Ontario organisme francophone Markham Vaughan communauté francophone association | ⭐⭐ surfaced **AFRY** — the single most productive search of the run for axis (b) |
| 14 | "On y va" Markham centre AFRY francophone famille Ontario York besoins particuliers | ⭐ dated the AFRY→CFGT handover (opened 2020-01-31, AFRY's last day 2020-12-18) |
| 15 | Ontario designated agencies French Language Services Act list "O. Reg. 398/93" York Region agency designated | **failed to answer** — pointed at CanLII/e-Laws, both of which then blocked me |
| 16 | Reena Vaughan Ontario Passport funding fee for service "developmental disabilities" eligibility DSO apply | ⭐ surfaced the **Family Handbook PDF** that carried the fee-for-service and Passport-spend prose |

*(16 searches. I did NOT exhaust the WebSearch budget — see the explicit statement at the end.)*

### Fetches — every URL with load status

**Streamlined Access partner agencies (the orchestrator's three named leads)**
| URL | Status |
|---|---|
| https://cmha-yr.on.ca/ | LOADED-OK |
| https://cmha-yr.on.ca/get-support/adult/ | LOADED-OK |
| https://cmha-yr.on.ca/get-support/families-and-caregivers/ | LOADED-OK |
| https://www.krasmancentre.com/ | **409 CONFLICT** |
| https://r.jina.ai/https://www.krasmancentre.com/ | LOADED-OK (409 cleared) |
| https://r.jina.ai/https://krasmancentre.com/about-us/ | LOADED-OK |
| https://r.jina.ai/https://krasmancentre.com/contact/ | LOADED-OK |
| https://r.jina.ai/https://www.krasmancentre.com/sitemap.xml | **422** — no sitemap; enumerated the site link-graph off the rendered home page instead |
| https://helpwithaddictions.ca/ | LOADED-OK |
| https://helpwithaddictions.ca/about-us/about-asco/ | LOADED-OK |
| https://helpwithaddictions.ca/i-need-help-with/get-help/community-support-directory/ | LOADED-OK ⭐ produced Up Hub |
| https://www.centralhealthline.ca/displayservice.aspx?id=144928 | LOADED-OK (ASCO, record updated 2026-07-10) |

**Hospital anchors**
| URL | Status |
|---|---|
| https://www.mackenziehealth.ca/en/services/centre-for-behaviour-health-sciences.aspx | **404 — my guessed slug; the `/en/…aspx` pattern is wrong for this site** |
| https://www.mackenziehealth.ca/programs-services/mental-health/centre-for-behaviour-health-sciences | LOADED-OK |
| http://www.southlakeregional.org/Default.aspx?cid=1901&lang=1 | **"Socket is closed"** |
| https://www.southlakeregional.org/Default.aspx?cid=1901&lang=1 | **"Socket is closed"** (second attempt, https) |
| `curl -A <browser UA>` same URL | **curl (35) Recv failure: Connection reset by peer** |
| https://r.jina.ai/https://www.southlakeregional.org/Default.aspx?cid=1901&lang=1 | **422** |
| https://southlake.ca/ | LOADED-OK ("© 2026 Southlake Health") |
| https://southlake.ca/programs-and-services/ | **404 — guessed slug** |
| https://southlake.ca/patient-care-program/mental-health/ | LOADED-OK ⭐ |

**Children/youth agencies**
| URL | Status |
|---|---|
| https://360kids.ca/ | LOADED-OK |
| https://www.kinark.on.ca/ | LOADED-OK (names **no** catchment) |
| https://www.kinark.on.ca/autism/ | LOADED-OK (**names York Region**) |
| https://www.yorkhills.ca/ | LOADED-OK (footer © 2022) |
| https://www.yorkhills.ca/services/intake/ | LOADED-OK |

**Indigenous axis (a)**
| URL | Status |
|---|---|
| https://ancfsao.ca/home/find-an-indigenous-child-and-family-well-being-agency/ | **403** |
| https://r.jina.ai/https://ancfsao.ca/home/… | LOADED-OK — 13 agencies, **no catchments published** |
| https://nativechild.org/child-welfare/ | LOADED-OK — names no York catchment |
| https://www.binnoojiiyag.ca/ | LOADED-OK |
| https://www.binnoojiiyag.ca/member-first-nations-communities/ | **404 — my guessed slug** |
| https://www.binnoojiiyag.ca/about/communities/ | LOADED-OK ⭐ (the real path) |
| https://www.binnoojiiyag.ca/service/coordinated-service-planning-urgent-response/ | LOADED-OK but **thin — NO-ELIGIBILITY-PROSE** |
| https://www.centraleasthealthline.ca/displayservice.aspx?id=173521 | LOADED-OK ⭐⭐ **the record that put York in DBCFS's catchment**; updated 2026-04-20 |
| https://canadianhumantraffickinghotline.ca/account/…-sutton-location/ | LOADED-OK ⭐ (independent corroboration + the Sutton West address) |
| https://iphcc.ca/indigenous-primary-health-care-organizations/ | **404 — guessed slug** |
| https://ofifc.org/friendship-centres/ | LOADED-OK — names no centre, publishes only a map |
| https://ofifc.org/friendship-centre/barrie-native-friendship-centre/ | LOADED-OK |
| https://211north.ca/record/71089801/ | LOADED-OK (BANAC; last verified 2025-09-08) |
| https://banac.on.ca/ | LOADED-OK |
| https://mamaway.ca/ | LOADED-OK — **"residents of North Simcoe and Muskoka"**, no York |
| https://www.centralhealthline.ca/listServices.aspx?id=10071&region=YorkRegion | LOADED-OK |
| https://www.centralhealthline.ca/listServicesDetailed.aspx?id=10071&region=YorkRegion | LOADED-OK ⭐⭐ **the enumeration behind AB1 and AB2** |

**Francophone axis (b)**
| URL | Status |
|---|---|
| https://www.york.ca/support/childrens-services/earlyon-child-and-family-centres | LOADED-OK ⭐ |
| https://centrefranco.org/en/ | **fetched, but the extractor TRUNCATED the page and returned nothing usable** |
| https://www.centrefranco.org/services | LOADED-OK — ⚠ names **no** York location |
| https://centresonyva.com/ | **403** |
| https://r.jina.ai/https://centresonyva.com/ | LOADED-OK ⭐ (403 cleared) |
| https://afry.ca/ | LOADED-OK |
| https://afry.ca/sante-mentale/ | **429 Too Many Requests** on first attempt → **LOADED-OK on retry** ⭐ |
| https://afry.ca/annuaire/ | **404** (the directory slug from a search snippet is wrong) |
| https://afry.ca/sitemap.xml | **429, Retry-After 3600 — not retried** |
| https://www.ontario.ca/laws/regulation/930398 | **JS SHELL — see BLOCK-1** |
| https://www.canlii.org/en/on/laws/regu/rro-1990-reg-398/latest/… | **403** |
| https://r.jina.ai/https://www.canlii.org/en/on/laws/regu/o-reg-398-93/latest/… | **CAPTCHA notice** |

**Fee-for-service axis (d)**
| URL | Status |
|---|---|
| https://newleaf.ca/sitemap.xml | LOADED-OK (sitemap index) |
| https://newleaf.ca/wp-sitemap-posts-page-1.xml | LOADED-OK ⭐ **all 14 site pages; no fee-for-service page exists** |
| https://newleaf.ca/about/ | LOADED-OK ⭐ ("Under Construction" fee-for-service text) |
| https://www.dsontario.ca/regions/central-east-region | **404 — guessed slug** |
| https://www.dsontario.ca/agencies/dso-central-east | LOADED-OK ("Revised May 28, 2025") — **publishes NO agency list**, only the geography and the Aurora office |
| https://www.reena.org/ | LOADED-OK |
| https://www.reena.org/programs-housing/community-participation-programs/ | LOADED-OK |
| https://www.reena.org/programs-housing/support-services/ | LOADED-OK |
| https://r.jina.ai/https://reena.org/wp-content/uploads/2023/10/Family-Handbook_Accessible.pdf | LOADED-OK ⭐⭐ **PDF returned as text — the fee-for-service and Passport-spend prose** |

**Registry / archive work (Bash + curl)**
| Command | Result |
|---|---|
| `curl 'https://web.archive.org/cdx/search/cdx?url=uphub.ca&matchType=domain&output=json&limit=40&collapse=urlkey'` | ⭐⭐ **named the owner from asset paths** (`yssn-logo.jpg`, `otf-logo.jpg`) |
| `curl … &filter=mimetype:text/html&limit=-15` | ⭐ **dated the death** — content to 2021-10-27, form 2022-01-19, cPanel-only by 2022-08-04; and yielded the **Youthdale Aurora** and **YorkWorks** slugs |
| `dig +short uphub.ca A` / `dig +short www.uphub.ca A` | **no A record for either** |
| `curl https://uphub.ca/` / `http://www.uphub.ca/en/index.aspx` | **curl (6) Could not resolve host** ×2 |
| `curl -A <browser UA> https://www.ontario.ca/laws/regulation/930398` + local tag-strip in python3 | **HTTP 200, 54,247 bytes → 1,681 characters of text; ZERO hits for York/Markham/Vaughan/Richmond Hill/Newmarket/Aurora/Georgina/Schedule** |

---

## URLs that blocked me, and how I got round them (or didn't)

| Block | Workaround | Outcome |
|---|---|---|
| `krasmancentre.com` **409** | `r.jina.ai` | ✅ cleared — full site read |
| `ancfsao.ca` **403** | `r.jina.ai` | ✅ cleared |
| `centresonyva.com` **403** | `r.jina.ai` | ✅ cleared |
| `reena.org` PDF | `r.jina.ai` (PDF→text) | ✅ cleared — the run's best single artefact |
| `afry.ca` **429** | waited one batch and retried | ✅ cleared on the page that mattered; sitemap still 429 (Retry-After 3600) |
| `canlii.org` **403** | `r.jina.ai` | ❌ **CAPTCHA — WAF refuses robots.** Brief's warning held exactly |
| `ontario.ca/laws/regulation/930398` | curl + local tag-strip | ❌ **JS app; the Schedule is not in the HTML at all** → browser lane |
| `southlakeregional.org` | https, curl+UA, `r.jina.ai` | ❌ **all three failed** (socket closed ×2 / connection reset / 422). Recorded as **URL MOVED** per the relaunch rule, NOT as "program ended" |
| `centrefranco.org/en/` | — | ❌ extractor truncation; worked round it via `centrefranco.org/services` |
| `uphub.ca` **NXDOMAIN** | **Wayback CDX** (the brief's registry rule) | ✅ the registry answered three questions a domain probe could not |

**Guessed slugs that 404'd (5):** `mackenziehealth.ca/en/services/…aspx` · `southlake.ca/programs-and-services/` ·
`binnoojiiyag.ca/member-first-nations-communities/` · `iphcc.ca/indigenous-primary-health-care-organizations/` ·
`dsontario.ca/regions/central-east-region` · plus `afry.ca/annuaire/` (from a search snippet). **In four of
the six cases the correct path was recovered** — from a search, from the site's own nav, or from a sitemap.

---

## Verified absences — with the METHOD named for each
See `06_snowball_extract.md` records 18–21 for the full form. In short:
- **AB1 — no Indigenous Friendship Centre in or serving York.** METHOD: the regional healthline's
  own York taxonomy node for "Health Centres and Programs for Indigenous Peoples", read in full
  (1 service in York, 14 outside serving York, no friendship centre) + OFIFC's own member surface +
  the nearest centre's own purpose statement naming only Barrie. Three sources.
- **AB2 — no AHAC / IPHCC member with a York catchment.** METHOD: same healthline node + Mamaway
  Wiidokdaadwin's own verbatim catchment ("residents of North Simcoe and Muskoka", York absent).
- **AB3 — no adapted/specialized EarlyON stream in FRENCH.** METHOD: the province-wide ON y va
  portal + York Region's own EarlyON page + CFGT's own services index. Three sources, none names one.
  Independently corroborates and extends finder 04's absence A5.
- **AB4 — ASCO's Community Support Directory names no Indigenous-specific and no francophone-specific
  service.** METHOD: read in full; all nine entries generic.

**NOT an absence — explicitly:** O. Reg. 398/93's York entries. **BLOCKED, and I make no claim.**

---

## Where each assigned axis landed

**(a) Indigenous beyond Georgina Island — LANDED, one strong find + two clean absences.**
The find is **DBCFS** — a designated Indigenous Child and Family Well-Being Agency with **an office
in Sutton West, inside York Region**, York in its published catchment, free service, no referral
required, and **Jordan's Principle** plus **Coordinated Service Planning/Urgent Response** among its
named services. That is the off-reserve half of the axis that §B9 could not reach. The friendship
centre and AHAC questions both resolve to **verified absences** by the same method (the regional
healthline's York taxonomy node). ⚠ **What I did not do**, and a sub-agent would have: read DBCFS's
Jordan's Principle page and its local-offices page in full, and check Jordan's Principle's Ontario
Region service-coordination reach into York independently of DBCFS.

**(b) Francophone — LANDED except for one named instrument.**
AFRY (the York francophone association, with a free French-language mental-health service and a
Richmond Hill address) and the **CFGT / "On y va"** picture are both settled, including the dated
AFRY→CFGT handover and the correction to finder 04's operator name. The asymmetry the orchestrator
predicted is real and sharper than expected: **Markham is the only designated area, but the French
EarlyON footprint is Markham AND Vaughan, and nothing in the other seven municipalities.**
❌ **O. Reg. 398/93's York entries are unresolved and BLOCKED** — e-Laws is JS-only and CanLII WAFs
robots. This needs the browser lane.

**(c) EarlyON specialized developmental streams, agency side — LANDED as a correction + an absence.**
The agency side of the specialized streams is R.I.S.E./ISS delivered **in-house by York Region**
(finder 04's Block 8a — not mine to redo). What I added: the **francophone provision** (CFGT, two
sites, correcting 04's "Centre Franco-Ontarien"), and **AB3**, which extends 04's absence A5 into
French from three independent sources.

**(d) Fee-for-service DS agencies — LANDED with the first quotable agency-side statement.**
Finder 02 had already enumerated the provider *lists* (OAP, MyCommunityHub); what was missing was an
agency actually saying it sells services. **Reena does, verbatim** — *"our range of fee-for-service
day programs, including the Pathways and Channels programs"* — and its Family Handbook additionally
publishes a **Passport CAN/CANNOT spend list**, which is the "what can I buy with this money"
answer we cannot currently give. **New Leaf's terms are settled as NOT-PUBLISHED** by a complete
sitemap enumeration (not a fetch-only miss), closing the orchestrator's named open piece. ⚠ **The
DSO CER agency list does not exist as a published artefact** — `dsontario.ca/agencies/dso-central-east`
(Revised 2025-05-28) publishes only the geography and the Aurora office. ⚠ **What I did not do**,
and a sub-agent would have: the named-agency check list (Vita, Christian Horizons, Bethesda,
Corbrook, ABLE Network, Boomerang Health, Friendship Circle) is **untouched**.

---

## Scope calls made and recorded rather than silently dropped
- **360°Kids** (LOADED-OK, © 2026, 80F Centurian Dr Suite 200 Markham L3R 8C1, info@360kids.ca,
  charity 89703 6620 RR0001): a youth-homelessness charity. Its home page **names no disability,
  developmental disability or special-needs eligibility** anywhere. Per the disability-relevance
  inclusion rule this is **generic → routing knowledge, not a row.** Recorded so the next sweep does
  not re-walk it. (Its Family & Natural Supports, Counselling and Addictions Recovery streams could
  carry a hook — not established, not claimed.)
- **BANAC** — a member-only planning table ("Membership limited to Aboriginal organizations"), not a
  family-facing service. OUT-OF-SCOPE as a row, kept as context.
- **AFRY's mental-health service** — free, York-wide, but general mental wellness with **no
  disability wording**. Called honestly as routing knowledge, not a benefit row.
- **NCFST** — in-catchment-from-outside only; **no York Region site** (see C6).

## Method notes worth keeping
1. **The registry rule paid for itself twice.** `uphub.ca` NXDOMAIN → Wayback CDX **named the owner
   from an image path** and dated the death. DBCFS's own site publishes **no catchment at all**; the
   York catchment came from a **healthline record**. In both cases another domain probe would have
   returned nothing.
2. **An agency's own site is often the WORST source for its catchment.** Kinark's home page names no
   catchment (York appears only on `/autism/`); CFGT's services page never names York; York Hills
   names none anywhere; DBCFS names none. **Four of the run's ten organisations.** Drive the
   registry for catchment, the agency site for services.
3. **A PDF handbook beat every HTML page.** Reena's Family Handbook, pulled through `r.jina.ai`,
   carried the fee-for-service statement, the Passport spend rule and the DSO routing — none of
   which appears on any HTML page on the site.
4. **A funded agency's referral directory is a first-class snowball surface** — ASCO's produced the
   dead-navigator find — **and its staleness is itself evidence** about the agency.

---

## Tool-call count and duration
**≈78 tool calls** (16 WebSearch · ~48 WebFetch including proxy retries and the six 404'd guesses ·
4 Bash (curl/dig/CDX/PDF-strip) · 6 file writes/appends · 4 pre-flight disk reads).
Ran ≈40 minutes of wall-clock in one session, writing output four times.

**WebSearch budget: I did NOT run out.** 16 of a shared ~200-call agent-tree ceiling. The sweep was
limited by *my own* verification depth on the two axes the refused sub-agents were meant to carry,
not by search budget — and this run therefore has **no sub-agent fan-out at all**, which is the
single biggest difference between it and the Toronto 06 run.
