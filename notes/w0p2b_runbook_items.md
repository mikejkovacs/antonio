# Method findings from the W0 Part 2 RESUME sessions — for the NEXT versioned runbook edit
(One edit at close-out, same discipline as notes/w0p2_runbook_items.md → v1.13.)

> **Numbering here is PER-APPEND, not global** — area orchestrators appended their findings with their
> own numbering, so several numbers appear twice (12, 13, 14, 15, 16, 17–23) meaning different items.
> Numbers are NOT reassigned: citations exist against them. **The canonical consolidation is the
> runbook v1.14 changelog entry** (`landscape_onboarding_runbook.md`), which disambiguates the
> duplicates by tagging the second occurrence "-region". Cite items from this file by number **plus a
> quoted phrase**, never by number alone.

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

--- from the HAMILTON area close-out (2026-08-19) ---

22. **⚠ A CORRECTION MAY NOT BE FILED AGAINST A CARRIED ROW WITHOUT QUOTING THAT ROW'S CURRENT
    VALUE.** (Measured, Hamilton: `data/programs.csv` was on disk the whole sweep; the orchestrator
    characterised rows from the area inventory's one-line summaries instead. The Fable critic diffed
    all 15 recorded corrections against the data and **refuted 6** — the Toronto base rate,
    reproduced inside a file that opens by quoting the Toronto rule.) The corrections template
    already requires quoting the SOURCE; it must equally require quoting US. **A correction is a
    claim about a difference, and a difference cannot be evidenced from one side.**
    The failure is not symmetric: Hamilton's C6 said our dental row was "single-clinic" and
    incomplete, when the row says three clinics and the City's live page lists two — **the correction
    pointed the opposite way to the truth**, and a builder acting on it would have left a family
    routed to a clinic that is not there.
23. **Probe a normal User-Agent before assigning a browser.** (Measured, Hamilton: the area was
    scoped as "hamilton.ca WAF-blocks fetch-only agents, browser-assigned modality". It blocks on
    **User-Agent**, not JS — `curl -A "<desktop Chrome UA>"` returns 200 with full Drupal 10 HTML
    *including accordion bodies*. Two finders established it independently within the hour; the
    orchestrator had already spent ~50 tool calls in a browser for content a header would serve.)
    Extends the standing "a 403 on a gov host is bot-blocking, not death" rule by one cheap step.
24. **Before establishing a community index's search cap, check whether it publishes OPEN DATA.**
    (Measured, Hamilton: the whole `community_info_211` question was answered by downloading the HPL
    Red Book's ArcGIS FeatureServer — 5,508 raw rows → 1,564 records, paged at `maxRecordCount` 2000,
    nothing truncated — so the brief's "establish ITS cap empirically" step correctly has **no
    answer** here.) A full export beats the best taxonomy dump and is the only provably complete
    route. Corollary, same run: **an export can be a SUBSET of the live index** (HPL's own 2018
    announcement says "more than 4,000 records"; Rygiel Supports is in the live index and absent from
    the export), so an absence measured only against an export is **not** a verified absence.
25. **Disability-keyword enumeration truncates at the SERVICE-LINE level, not just the agency level.**
    (Measured, Hamilton, found by the critic: the 211/Red Book work enumerated the right agencies but
    only their *disability-titled* service lines. Both Meals on Wheels programmes it found sit at
    agencies already in the pool, under titles with no disability keyword, with the hook down in the
    eligibility prose — "older adults **and people with disabilities**".) **For every multi-service
    agency already in the pool, walk that agency's FULL service list once.** Closely related to item
    17 (the funder-side record) and it will recur in every remaining area.
26. **Cross-check a source against ITSELF before shipping any figure.** (Measured, Hamilton: two live
    hamilton.ca pages publish **different current LIM tables** — Special Supports $31,317 vs Fare
    Assist $30,255 for a one-person household, both readable the same day; and two finders read the
    same Fare Assist page and recorded different application routes.) The method treats each page
    read as independently authoritative. **A cheap final pass — collate every figure appearing twice
    in the pool and diff it — catches both shapes.** Ship instruction that follows: store each
    programme's table against its own page and date; never "synchronise" one municipal LIM.
27. **A municipality's own accessibility index may be EMPTY, and that is a finding, not a failed
    search.** (Measured, Hamilton: runbook v1.13 says find the City's accessibility index first,
    because Toronto's is its most productive page. Hamilton's — read in a browser — is corporate AODA
    compliance only: a Multi-Year Accessibility Plan, policies, a feedback form, Barrier-Free
    Guidelines. **Not one service or benefit on it.**) So the v1.13 step returns a real but empty
    answer here, and the consequence is a cross-jurisdiction asymmetry worth encoding: **"check your
    city's accessibility page" is good advice in Toronto and useless in Hamilton**, where the
    programmes sit in the financial-supports, housing, transit, recreation and public-health silos.
28. **Freeze the pool before invoking the critic.** (Measured, Hamilton: the critique ran while the
    gap-filler was still working its punch-list and still producing new in-scope agencies. The critic
    said so itself.) **The ≤2-new-finds test is only meaningful against a frozen pool** — otherwise a
    converged verdict and a still-yielding sweep are indistinguishable.
29. **Same-origin `fetch()` from one already-loaded page pulls MANY pages per tool call, with
    accordion content included.** (Measured, Hamilton: once any hamilton.ca page was open,
    `await fetch('/other/path', {credentials:'same-origin'})` + `DOMParser` retrieved 4 pages per
    `javascript_tool` call at 200, including collapsed panels. The Special Supports page is 2,199
    chars of `innerText` and 32,246 of `innerHTML` — the difference is the entire benefit menu.)
    Complements item 12 (same-origin `wp-json`): the pattern generalises beyond WordPress.
30. **Cost note for the model: Hamilton's ~29% of the E0c baseline is an EFFICIENCY, not a bound.**
    Toronto also measured ~29%, but partly because four finders hit the WebSearch ceiling and named
    work they never reached. **In Hamilton not one agent in the tree ran out of search** — the
    gap-filler spent 5 WebSearch calls on a 13-item punch-list — because the work went through open
    data, sitemaps, JSON APIs and same-origin fetch instead. This is the first clean efficiency
    measurement in the wave, and it should be compared against item 16's caveat (an area swept under
    a delegation cap has a bounded count, not an efficient one).
31. **A carried agency's own LIVE page can be the stale source** (measured twice, same day:
    Surrey Place's relaunched site and Empower Simcoe's Family Relief page both route families
    to respiteservices.com, dead since 2025-04-01). URL-rot checking misses this class entirely —
    the page loads fine; it's the ROUTE on the page that is dead. Both instances were caught only
    because a verifier FOLLOWED the link instead of confirming the page loaded. → F3/freshness:
    the check for a routing page is "does its destination still exist", not "does it 200".
32. **Catchment fixes are per-row verdicts, never a sweep** (measured, Simcoe: 17 of ~22 rows
    omit the separated cities and need edits, but FIVE are genuinely sub-county and a blanket
    "add Barrie/Orillia" pass would corrupt them — including two specialized-transit rows where
    the wrong catchment books a family a ride that won't come). The Karis lesson runs in both
    directions: a catchment written from the onboarding area's perspective can under-claim OR
    the fix can over-claim.
33. **A provider registry is not currency evidence** (measured, York: a SHIP candidate's
    strongest currency evidence was ~95 registry-listed clinicians — 30 of them at a site
    closed five months earlier; the discontinued services were still listed). Third-party
    registries (provider lists, healthline, 211) update on the REGISTRY's schedule, not the
    provider's — they outlive closures by months and read freshest exactly when most wrong.
    Grade them STRONG for existence and catchment, WEAK for currency; currency needs a
    first-party dated artifact.
34. **The off-host absence protocol is necessary but NOT SUFFICIENT for a stigmatised service
    class** (measured, Peel: eleven live sexuality/relationships/abuse-prevention programmes,
    NONE appearing in any of the four indexes the sweep used — a fully-executed 15-vocabulary ×
    3-index absence check would have returned a confident verified absence and been WRONG).
    For stigmatised classes (sexuality, abuse, justice involvement), an agency-site read of the
    obvious provider set is a required leg before any absence ships.
35. **A sweep that PULLS enumerations must CONSUME them** (measured, Peel, three repeats of one
    shape: Kerry's Place has 46 Peel-tagged programmes; the register held 3 until the second
    critic loop). When a source hands you a complete list, the register must account for every
    item — held, dispositioned, or explicitly deferred — or the enumeration was decoration.
36. **Every bounded absence needs an own-site leg over its named-and-checked list** (measured,
    Peel, four providers: Kerry's Place 46-vs-3, PBS 5-vs-3, Food Banks Mississauga — whose
    own site refuted an absence that had named and "checked" it — and Special Olympics; each
    gap found by the first agent to open the provider's own surface). Index records are not a
    substitute for provider sites, just as listings are not a substitute for records. Peel's
    epitaph line: every absence asserted in the area was eventually refuted — five times.
37. **Register cand_ids must be FROZEN before anything cites them** (measured, Peel: positional
    ids re-pointed 274→288 mid-critique, so every by-id citation in critic 1's report dangles).
    Assign ids append-only; a re-sort or insertion renumbers history. Cite by name until frozen.
38. **A keyword-driven index sweep is structurally blind to ~a third of relevant records —
    MEASURED at 37%** (Hamilton Red Book, complete enumeration: 153 of 1,563 records carry a
    disability hook in their eligibility prose; 56 of those 153 have NO disability keyword in
    name, AIRS classification, or target-population tag). This is the quantified form of the
    read-eligibility-never-labels rule: the eligibility field must be read on every record in
    a full enumeration, not reached via disability-term search.
39. **A finder must never brief its sub-agents against the early-write rule** (measured,
    Hamilton: a sub-agent was told "do not write repo files, return findings in your final
    message"; both its hand-off SendMessage calls then failed because the parent had completed,
    and only the coordinator's overriding early-write instruction saved 24 verdicts). The
    early-write rule is UNCONDITIONAL and propagates to every level of the tree; a parent's
    output-hygiene preference never overrides it.
40. **Taxonomy-driven sweeps inherit the index's TAGGING quality — measured failing at region
    scale** (York: 211central's TAX1216 disability-transportation node returns ZERO York records
    while centralhealthline returns six, and 211central HOLDS two of them, untagged; same defect
    on TAX1221/adapted-sport). Taxonomy-first (v1.13 item 2) still stands against keyword-OR
    under-recall — but a taxonomy NULL needs the sister index's same node checked before it
    supports any absence. One index is not the network.
41. **centralhealthline listing pages render TWO alphabetical runs under one heading — the
    restart IS the region boundary** (measured, York: reading them as one list turns 6 in-York
    records into 27). Watch for the A-Z restart on every healthline-family listing page.
42. **Timestamp the diff — any "X is not on disk" claim older than the last commit is
    unverified** (measured THREE times in one day, three different agents, one shape: an
    orchestrator read data/ ten minutes before the fix landed; critic #1 read a register that
    was mid-fold; critic #2 verified a file's absence eight minutes before its commit). In a
    repo several areas write concurrently, every negative disk claim carries a read-time, and
    `git log --oneline -- <path>` is the one-line guard. Annotate a stale claim where it
    stands; never quietly correct it — the next reader must see the pattern. AMENDED same day, fourth instance: the York orchestrator — author of the area's own 'diff before you apply' rule — filed a headline defect claim against loc_cilt without reading the row (which carried the exact gate the claim said was missing). Its own post-mortem is the operative sentence: the rule is hardest to remember to follow WHEN THE FINDING FEELS IMPORTANT — which is exactly when it does the most damage. A defect claim about a shipped row is the sweep's highest-leverage output and therefore gets the cheapest check FIRST, not last.
43. **Report NO-ELIGIBILITY-PROSE by KIND and DISPOSITION, never as one number** (measured,
    Simcoe: 14 flagged SHIP records decomposed to 5 corrections inheriting the carried row's
    prose + 3 routing bodies where catchment is the right test + 2 income-only rows that ship
    BECAUSE they have no disability gate + 2 genuine verification threads + absences, which
    have no prose by definition). The aggregate number is alarming and wrong; the decomposed
    one is the actionable queue.
17. **A page can be READ by the sweep and still lose a row on it — extraction misses are a distinct
    failure class from search misses** (measured, Simcoe: finder 01 loaded the Wasaga Beach transit
    page to resolve a companion-fare conflict, and the "Visually Impaired (CNIB Card) FREE" line on
    the same fare table went uncaptured; "visually impaired" appears exactly ONCE across a 308-record
    register, though three of the area's eight transit systems publish the exemption). **A hunt record
    proving a URL was loaded is not evidence its contents were harvested.** Cheap mitigation: when a
    page is opened for one purpose, extract the whole eligibility-bearing table, not the target line.
18. **In a county with no big-city information infrastructure, third-party CURATED indexes lag reality
    by 2–5 years IN BOTH DIRECTIONS** (measured, Simcoe): epilepsyontario.org still lists a dead
    "Simcoe County" agency; Autism Ontario's own Next Steps guides still route families to the
    LHIN (dissolved 2021+) and to respiteservices.com (dead 2025-04-01) — while the same layer
    **under-lists live bodies** (a CIOC record withdrawal is not a death; one agency's restricted
    record sits behind a live site). **Neither direction of a curated index is currency evidence.**
    It resurrects dead bodies and hides live ones, and a freshness pass that trusts it will re-create
    what a sweep correctly buried.
19. **Name the GRAIN of every absence before writing it** (measured twice in one area, Simcoe). Two
    true enumerations were attached to false conclusions: three complete transit fare tables settled
    `low_income_transit_fare` "for the service area" when the area runs **eight** systems and the
    eighth has an income-tested fare; and `nsmhealthline.ca` enumerations settled "Simcoe County"
    absences when three municipalities sit in the **Central** health region and appear only on
    `centralhealthline.ca`. **In any area with an internal boundary — two-tier, separated cities, a
    split health region — an absence is valid only at the grain its source actually covers.** State
    the grain in the disposition, not just the method.
20. **`r.jina.ai` can return a FAKE 200 carrying a Cloudflare interstitial** (measured, Simcoe:
    `midlandlibrary.com` 403s curl AND returns a plausible-looking 200 through jina that is actually
    the challenge page; the real content came only from a **same-origin `wp-json` fetch inside a real
    browser** — and it turned out to be the richest library page in the area). **This extends item 1
    in the worse direction:** item 1's failure looked like a thin page, this one looks like a
    *successful read*. **Treat a jina 200 as unverified until its body contains content you can
    quote.** Two further shapes from the same sweep: a JS-only Iguana ILS whose pages are reachable
    only via GUID query strings pulled from the live DOM (`bradford.library.on.ca`), and a
    **`wp-json` 200 returning raw Divi shortcodes** — a successful API read carrying no prose
    (`ntpl.ca`).
21. **An accessibility-page-only sweep scores real services as empty** (measured, Simcoe libraries:
    Clearview publishes **no accessibility page at all** and keeps its entire disability offer on a
    collections page; Innisfil's bookable **Sensory Room is not linked from its accessibility page**).
    Both were found only by **enumerating the site's full page index**. Runbook v1.13 makes the
    accessibility index the *first* municipal step; this is the third measurement that it must never
    be the *last* — after Toronto (AODA index richest), Simcoe municipal (AODA page is a compliance
    artefact, programmes live in the recreation tree) and now Simcoe libraries.
22. **INSTITUTIONS ARE PROVIDER SURFACES, NOT JUST DIRECTORY ENTRIES** (measured, Simcoe: three of the
    final five finds came from this class). A **military base**, a **school board**, a **college** and a
    home-grown local **charity** each *run services* for our population, and none appears in a community
    index as a service provider: SCDSB was swept only for SEAC *governance* and turned out to run free
    ASD after-school programming with a SIBSHOPs sibling stream; Georgian College was held only as an
    employment-delivery site and a transit pass while running the CICE post-secondary pathway; CFB
    Borden's MFRC was named inside two pooled records that never followed it. **Sweep the area's
    institutions as PROVIDERS, explicitly, alongside the directories.** Two axes exported from this:
    **service-dog organisations** and **military-family/MFRC services** (Trenton, Petawawa, Kingston,
    Meaford are in or near W1/W2 areas; a posted family's provincial waitlist positions do not travel).
23. **A RATIFIED CONDITION NEEDS AN OWNER OR IT IS NOT A CONDITION** (measured, Simcoe: ADJ-15 shipped a
    record on the explicit condition that a regulation paragraph be quoted in it, and the paste never
    happened — the verbatim text sat two files away for a whole loop while the register said
    "unresolved" by the ruling's own terms). Same loop, same class: an adjudication closed a hospice
    axis its own cited evidence left open (a PHONE item absorbed into a "4 OUT" tally), a merge
    directive shipped with two ids transposed, and three finder-dispositioned routing notes were
    silently promoted to SHIP when their extract was folded in. **At the third loop the error rate moved
    from the landscape to the artefacts.** Practical rule: **every adjudication that imposes a condition
    names the file and field the condition lands in, and the next loop's first act is to verify it
    landed** — the critic caught all four of these, but only because it was told to audit the loop's own
    work rather than only the world.
44. **Gate-arm artifact swaps and concurrent agent commits do not mix** (measured: control-arm
    artifacts swapped into the tree for attribution sampling were swept into an unrelated
    agent's `git add -A` commit, so the deploy push published OLD artifact bytes over new data —
    caught by the artifacts-in-sync CI, zero prod harm because old bytes = what was already
    live). Two rules: agents commit NAMED PATHS, never `-A`, in a shared tree; and the
    coordinator treats a swapped tree as a critical section — no agent commit window may open
    between swap and restore, and the restore is verified with `git diff HEAD` before moving on.
45. **Enumerated evidence survives; the number summarising it drifts** (measured, Peel build
    verification: four count errors found in one pass — a late file's record count, a bed
    arithmetic, a regrade headline whose BASE was halved while its rate was right, and the
    verifier's own verdict table). Never carry a count forward from a summary; recount from
    the enumeration at the point of use. (Same family as item 43's by-kind decomposition.)
46. **The 20-concurrent-subagent ceiling is WAVE-WIDE, so a verifier's sub-agent budget is not
    reservable** (measured, Hamilton batch D: both permitted spawns rejected instantly at
    saturation; the verifier did all 42 items itself). Schedule fan-out stages so briefs treat
    sub-agents as opportunistic, never load-bearing — the finder-08 pattern (execute the scope
    yourself and say so) is the standard response.
47. **The directory layer itself rots into squats that 200** (measured, Hamilton:
    informationhamilton.ca AND incommunities.ca — the claimed operator of 211 Central South —
    both re-registered as casino-affiliate pages returning healthy 200s). Never cite a
    directory domain without a body check, and strip operator attributions that rest only on
    squatted or fake-200 sources.
48. **A copyright-year footer is not a currency signal in either direction** (measured twice in
    one batch: ESCO © 2022 with wp-json modified 2026-06-01; CHHA © 2021 with home modified
    2026-08-13). wp-json publish/modify timestamps are the cheap first-party dated artifact on
    any WordPress site — check them before ruling currency or placing a PHONE call.
