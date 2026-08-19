# Method findings from the W0 Part 2 RESUME sessions — for the NEXT versioned runbook edit
(One edit at close-out, same discipline as notes/w0p2_runbook_items.md → v1.13.)

1. **A jina/proxy 200 with navigation-only content is a BLOCKED fetch, not a thin page** (measured,
   vaughan.ca: r.jina.ai returned 200 with chrome only; a real browser got 40,858 chars from the
   same URL). An agent trusting the proxy body would have written a false "page is empty".
2. **Collapsed accordions are absent from innerText / get_page_text but present in textContent**
   (measured, vaughan.ca RecAssist eligibility). Read textContent; do not click-to-expand blindly —
   a click-everything script navigated the tab away.
3. **Community-index caps are per-instance and sometimes absent entirely** (measured, Peel:
   peel.cioc.ca returns full unpaginated result sets, no cap — 2,884 records in one response;
   211central.ca caps at 500; Halton CIOC at 145). Confirms and extends v1.13 item 1.
4. **The specialist directory is not a superset of the general one** (measured, Peel: snipeel's
   Deaf & Hard of Hearing node omits Canadian Hearing Services Mississauga, which the general
   index carries). Sweep BOTH; never treat the disability-branded view as complete.
5. **When a domain probe fails, the next step is a REGISTRY, not another domain probe** (measured,
   Toronto V2: five "dead org" calls refuted via Wayback CDX, CRA/CanadaHelps, healthline records;
   the one true death was registry-dated). And a bare 200 is not a page — mukibaum.com serves
   200 with a zero-byte body; respiteservices.com serves its closure notice with 200 + 40KB.
6. **Area-by-area onboarding creates catchment errors on rows we already carry** (measured: Karis
   scoped Hamilton-only while serving 11 in-scope areas; Bob Rumball scoped Milton while the main
   campus is North York — ~18% of one provider sample). Onboarding needs an explicit step: "do we
   already carry this body under another area?" — check data/ BEFORE authoring.
7. **eScribe agendas embed DocumentId next to data-original-title for every attachment** (measured,
   Peel: regex across fetched agendas yields a title↔DocumentId index — 9,182 rows — turning
   staff-report targeting into lookup). Also: some eScribe instances carry no StartDate field; the
   date lives inside MeetingLinks[i].MeetingName.
8. **Recreation-desk programmes never reach council agendas** (measured, Peel: ActiveAssist,
   support person, adapted, MagnusCards = 0 hits across 344 documents). Sweep registration
   systems and municipal sites for that family; agendas only see what needs money or a by-law.
9. **/tmp is shared between sibling agents and can silently contaminate findings** (measured,
   Hamilton: a failed curl left a sibling's stale file in place and the extractor printed a 211
   record as if it were the requested page). Finders use the session scratchpad, never bare /tmp.
10. **WordPress REST APIs beat site search and cost no WebSearch budget** (measured: insauga.com
    /wp-json/wp/v2/posts?search= returns full results where the ?s= page lazy-loads ~3; OIFN's
    facilitator register enumerated completely via wpbdp_listing).
11. **The United Way class of correction: an org that "dissolved" may have MERGED with a live
    successor** (measured: UWHH → United Way Golden Horseshoe, same office/CEO, local page still
    live). Before recording a dissolution, look for the successor; the operative fact for rows is
    which name is referrable TODAY.
12. **r.jina.ai can now return a Cloudflare challenge ITSELF** (measured, Hamilton gap-fill) — a
    jina 403/challenge says nothing about the target site. Treat jina as one more probe, never
    as the arbiter; the browser remains the absence-grade check.
13. **SPA content can be recovered by URL-decoding component props locally** (measured: RHYC's
    fee schedule extracted from encoded props without a browser). Try prop-decoding before
    declaring a page JS-only.
14. **A local paper's own search box may be network-wide, not local** (measured: thespec.com
    search is Torstar-wide — 'DARTS' returns an NFL quarterback). A null there means nothing;
    crawl the section path instead.
12. **A WAF that 403s the shell is beaten by the site's own `wp-json` called SAME-ORIGIN from inside a
    browser** (measured, Simcoe: empowersimcoe.ca returns 403 to curl on `/`, `www.` and `/wp-json/`
    alike — 5.4 KB WAF page each time — while `await fetch('/wp-json/wp/v2/pages?search=…')` run in
    the page returns the complete page index, full page bodies AND `modified` dates). The filter is
    on client fingerprint, not on path. **Try in this order: curl `wp-json` → browser same-origin
    `wp-json` → browser DOM `textContent`.** Corollary from the same host: guessed paths fail where
    the API gives real ones (`/services/family-relief/` 404s; the page is
    `/family-services/family-relief-funding-2/`). Extends items 1 and 10.
13. **`curl --compressed` is mandatory on some municipal/CMSM hosts** (measured, Simcoe: simcoe.ca
    returns raw gzip without it, and the binary reads exactly like a blocked fetch — it cost a finder
    the Ontario Renovates page until fixed). Add it to the default probe.
14. **A site's A–Z index is NOT a subset of its sitemap** (measured, Simcoe: simcoe.ca's A–Z linked a
    page absent from `page-sitemap.xml` entirely). Sweep both; the sitemap is not an enumeration of
    the site any more than a capped search is an enumeration of an index. Related, same run: Orillia's
    `sitemap.xml` returns 200/43 KB but only **183 URLs** — a navigation index, not a site map — while
    Barrie's Drupal `sitemap.xml` returns a genuine **2,457**. Probe the size before trusting it.
15. **A coverage-grid cell carries a TIER, and the tier is a hypothesis, not an answer** (measured,
    Simcoe `homemaking_support`: the grid lists it at tier `cmsm` because Toronto delivers it as a City
    programme; the County of Simcoe does not deliver it at all, and the real provider is a community
    agency scoped to one municipality). Two finders reached opposite dispositions and BOTH were right.
    **The symmetry audit generates questions, never expected answers** — brief the tier as advisory, and
    give a cell answered at an unexpected tier its own disposition rather than forcing it to
    "filled" or "absent".
16. **Sub-agent spawning can be refused by a session-wide concurrency limiter shared across parallel
    orchestrators** (measured, Simcoe: 4 of 4 sub-agent requests refused across two finders; the finders
    correctly reported the refusal and named what went unswept). **"Unswept because I could not spawn"
    is a different fact from "swept and empty"** and the critic cannot tell them apart unless the hunt
    record says so — so make the refusal a mandatory hunt-record line. Consequence for the cost model:
    an area swept under a delegation cap has a BOUNDED tool-call count, not an efficient one, and must
    not be compared to E0c's 2,715 without that caveat attached.
15. **Ontario publishes ADP VENDOR registries as open data** (data.ontario.ca CKAN, 13 CSVs by
    device class, ~4,900 rows, refreshed 2026-03). The Toronto sweep's "the ministry publishes
    no list" is true of AUTHORIZERS and false of VENDORS — extract any area's vendor layer by
    the City column in minutes. Standing source for every area's 04 modality (and for E2
    refresh: the registry carries the refresh date).
16. **Healthline hosts: `northsimcoemuskokahealthline.ca` is dead; the live host is
    `nsmhealthline.ca`** — and plain curl succeeds on healthline hosts where WebFetch gets
    ECONNREFUSED. Repoint any stored NSM healthline URLs at refresh.
17. **The disability door may exist ONLY in the funder's registry record, never on the operator's
    own site** (measured, York: the funder's record for CHATS Meals on Wheels reads "and adults
    with disabilities"; chats.on.ca never mentions disability anywhere). Sweeping operator sites
    alone structurally misses this class — read the funder-side record for every home/community
    support operator.
18. **MyCommunityHub's REST API: the endpoint caps at 500 and silently ignores skip/offset/cursor
    — only `pageNumber` paginates** (measured, York: 42 agencies, all 1,132 programmes enumerated,
    with published support-ratio pricing). Standing source for the fee-for-service axis in every
    area.
19. **When a register lists ENTITIES and you need COVERAGE, a place-name grep cannot answer the
    coverage question** (measured, York: O. Reg. 398/93 place-name scan found no York agency;
    the critic's full 216-item enumeration found THREE designated agencies delivering into York,
    one with no scoping clause at all). Enumerate the register; never grep it for the area name.
20. **Compressed memory notes invert cleanly when retrieved without their geography** (measured,
    York: a finder asserted "York's Passport agency is Catulpa, not YSSN" — the true fact about
    SIMCOE, misapplied to York, contradicting the carried row). A cross-area fact recalled from
    memory must be re-scoped against the crosswalk before it is used as a check.
21. **A universal service is not an absence** (measured, York: two finders recorded Vaughan as
    having no windrow assistance; Vaughan clears EVERY residential windrow free within ~4 hours —
    "no program keyed to disability" and "no help available" are different findings, and the
    second is what the family needs).
