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
