# Windsor — modality 15_pass3_records — hunt record

Model: claude-sonnet-5 throughout (lead). Two sub-agents spawned, **both claude-sonnet-5,
explicitly named on the spawn**, one level deep, neither permitted to spawn further. Required
reading done first, in full: the wrapper
(`/private/tmp/.../scratchpad/w2_finder_common.txt`), `notes/w2_pool/00_pass2_brief.md` (its
common rules bind pass 3 per this task's own instruction), the 192-row register
`windsor_pool_v2.csv` (parsed with Python csv for targeted lookups — W160/W184, W098/W125, W019,
W021, W009, W036 — rather than read linearly given its size), the "STAYS OPEN" sections of
`findings/11_pass2_gapfill.md` / `_hunt.md` (grepped for "STAYS OPEN", both hits read in full
context), and the "Hosts blocked" / tooling-limit sections of `findings/12_pass2_angles_hunt.md`
(all four "Hosts blocked:" lines located and the surrounding by-law/Laserfiche/OPP sections read
in full).

**⛔ No WebSearch used anywhere in this session (lead or either sub-agent)** — the pass-2 brief's
exhaustion finding binds pass 3 per this task's explicit instruction; no call was attempted.

## My own direct work (lead)

1. **Register lookups** (W160, W184, W098, W125, W019, W021, W009, W036) via Python `csv.DictReader`
   — used to confirm what's already carried before treating anything as new, and to locate the
   reconciliation note pass 2 had already left on W184 pointing at W160.
2. **`grep -i` sweeps of `data/local_resources.csv` and `data/programs.csv`** for MHCSEA/Ten
   Friends/consumer-survivor, CNIB, CS Viamonde CCÉD/CCÉS, CSC Providence, snow angels, and
   Community Support Centre of Essex — all zero-hit or irrelevant-hit (confirmed genuinely new
   or already-register-only, never confused with a `data/` row).
3. **Item 9 (W160/W184 reconciliation)** — no new tool calls needed; both existing write-ups were
   read in full from the register CSV and merged into one candidate block per pass 2's own
   cross-modality note left on W184. See findings file.
4. **Item 8 (four thinnest municipalities), direct sitemap + page sweep, no WebSearch:**
   - **Pelee** (`pelee.org`): `page-sitemap.xml` fetched (curl, 200, 53,843 b, 102 URLs
     extracted with a Python regex against the CDATA-wrapped `<loc>` tags — a first attempt with
     a plain `<loc>...</loc>` regex returned zero matches because the real tags are
     `<loc><![CDATA[...]]></loc>`, caught and fixed). Note: `pelee.org/community/` (the URL Phase
     A/earlier passes might have guessed) 301-redirects to a JPEG image
     (`wp-content/uploads/2015/06/Community.jpg`) — a dead/repurposed slug, not a content page;
     the live page is `/community-2/`. Fetched `/community-2/`, `/community-2/accessibility/`,
     `/community-2/emergency-services/`, `/community-2/community-pride/`,
     `/community-2/community-improvement-plan/` (all curl, 200). The Emergency Services page
     names Footcare/Meals on Wheels/Mental Health Support/Mental Health Workshops at the Pelee
     Island Medical Clinic (Erie Shores Healthcare) as a one-line "Additional Services" list —
     written up as a new low-confidence candidate (the page gives no further detail; recorded at
     that grain deliberately, not inflated). The Accessibility page is pure ODA/AODA boilerplate,
     not a programme — not written up. **Verified absence: no library page or reference anywhere
     in Pelee's 102-URL page sitemap** — the Township appears to have no dedicated library branch
     (not independently cross-checked against Essex County Library's own branch list this
     session — flagged as a limitation, not a certainty).
   - **Lakeshore** (`lakeshore.ca`): `sitemap.xml` fetched (curl, 200, 163,085 b — a flat,
     non-indexed sitemap unlike Pelee's, all `<loc>` in plain, not CDATA-wrapped, tags),
     keyword-grepped for library/fire/recreation/inclusion/access/senior/vulnerable terms.
     Fetched `explore-and-play/activity-guide/accessible-recreation/` (curl, 200, 103,122 b) —
     confirmed this is already register row **W019** (Inclusive/Integrated Recreation Services,
     Windsor-Essex CAS + Family Respite Services support persons at Atlas Tube Recreation
     Centre), byte count and content verbatim-consistent with the existing row — no new
     write-up, corroboration only. Also fetched `explore-and-play/libraries/` and
     `living-here/fire-department/smoke-alarms/` (both curl, 200) — both nav-boilerplate only,
     no disability-specific content found (smoke-alarm page is generic install/test/replace
     guidance, no free-install-for-seniors-or-disabled program stated) — a verified absence at
     the grain of these two specific pages, not the whole site.
   - **Amherstburg** (`amherstburg.ca`): `sitemap.xml` fetched (curl, 200, 111,055 b),
     keyword-grepped, filtered out `/news/` posts for the recreation/library/inclusion path list.
     Fetched `recreation-and-culture/recreation-and-activities/day-camps/`,
     `recreation-and-culture/library/`, `recreation-and-culture/senior-active-living-centre/`
     (all curl, 200). Day-camps page's inclusion language ("we cannot provide one-on-one care...
     We do allow for the use of Family Respite and/or a social worker when attending camp...
     contact the Recreation Supervisor to discuss prior to the first day") confirmed already
     register row **W021** — no new write-up, corroboration only. Library page: nav-only, no
     content match. Senior Active Living Centre page: found generic accessible-fitness class
     descriptions (chair yoga, mobility/balance programming for seniors) — general seniors'
     recreation framing, not a disability-specific hook distinct from ordinary senior
     programming; judged not to clear the six-test bar and not written up, consistent with the
     project's disability-relevance inclusion rule (income-based/generic-senior ≠ disability
     row).
   - **Tecumseh** (`tecumseh.ca`): `sitemap.xml` fetched (curl, 200, 109,578 b), keyword-grepped.
     Found and fetched
     `live-work-and-explore/roads-traffic-and-sidewalks/snow-removal/snow-angels-program-update/`
     (curl, 200, 106,893 b) — **new finding**: Tecumseh's own Snow Angels volunteer
     snow-removal program (explicit disability hook: "eligible seniors and persons with physical
     disabilities") is **transitioning to Community Support Centre of Essex County (CSC)** for
     coordination — CSC is an already-known org (register rows W098, W125) but this specific
     service line was not previously captured on either row. Written up as a correction/amendment
     candidate. Also fetched
     `parks-recreation-and-events/recreation-and-leisure-programs/day-camps/` and
     `.../financial-help/` (both curl, 200) — both nav-boilerplate/P2P-only, no further
     disability-specific content beyond what's already carried — verified absence at the grain
     of these two pages.
5. **Item 7 (RSH per-diem)** — confirmed already fully closed in pass 2
   (`11_pass2_gapfill.md`, "AMENDMENT to W036") by re-reading that section; no new tool calls,
   cited rather than re-done per the instruction not to duplicate settled work.

## Sub-agents

Two sub-agents spawned, both claude-sonnet-5, one level deep:

- **sub_bylaws** — County of Essex by-laws 04-2004/2021-05 (Laserfiche folder-browse or coe-pub
  eSCRIBE council-agenda route), Tecumseh's/Amherstburg's s.319 record (Browser-driven site
  search / find-a-by-law tool), and the five OPP-policed municipalities' vulnerable-persons
  registries + the Town of Essex's 2024 vulnerable-persons-registry story via Wayback CDX. Own
  scratch: `.../scratchpad/w2_15_pass3_records/sub_bylaws/`.
- **sub_rosters** — Handi-Transit's LaSalle eligibility contradiction (Windsor council agendas
  2022-01→2025-02, LaSalle's own site/by-laws), CS Viamonde's CCÉD roster and CSC Providence's
  CCÉS roster (prior-year documents, document-library URL patterns, Wayback), and CNIB Windsor's
  suite/phone via cnib.ca's own locations page (Children First and Windsor After Stroke already
  resolved in pass 2 — sub-agent instructed not to redo, only cite). Own scratch:
  `.../scratchpad/w2_15_pass3_records/sub_rosters/`.

Both declared claude-sonnet-5 explicitly on the spawn prompt; both produced their own
`*_findings.md` and `*_hunt.md` in their scratch directories. **[Status: COMPLETE. Both read back
in full by the lead as first verifier; merged into `15_pass3_records.md` above, cross-checked
against the register (W008, W011, W054, W113 all confirmed to exist before writing "correction,"
not "new") and against `data/local_resources.csv`/`data/programs.csv`.]**

### sub_bylaws (claude-sonnet-5) — declared method and totals

Tasks: County of Essex by-laws 04-2004/2021-05 (Laserfiche folder-listing JSON API, reached after
the portal's keyword search hung a third independent time — see below); Tecumseh's and
Amherstburg's s.319 record (Tecumseh's own separate Laserfiche instance, full 2,732-by-law
register enumeration; Amherstburg's "Find a By-law" tool + SharePoint archive); OPP-policed
municipalities' vulnerable-persons registries (OPP Essex County detachment page + its 2026-2029
Action Plan PDF, all five towns' sitemaps); the Town of Essex's 2024 registry story (Wayback CDX,
four query strategies). **Genuine tooling finding, confirmed three independent times across two
different Laserfiche instances (County + Tecumseh) with different search terms each time: the
public Laserfiche portal's own keyword/General Search hangs on an infinite "Loading data..."
spinner** — not host-specific, a systemic behaviour of this search widget. Worked around by
reading the app's own `GetFolderListing2` JSON API directly (same-origin `fetch()` from within
the live authenticated Browser-pane session — reading the same data the on-screen grid reads, not
a bypass), confirmed via `javascript_tool` inspection of the real XHR payload shape rather than
guessing. Wayback CDX intermittently 503'd on first attempt (retried successfully within 1-2
tries every time, none silently swallowed) and has **zero crawl coverage of essex.ca's current
post-migration `/media-manager/` URL structure in any year queried** — a hard tooling ceiling
behind the one non-finding (the 2024 registry story). Tool-call count: ~90 total (~15 Bash/curl,
~10 Python CDX/pypdf invocations, ~45 Browser-pane calls, 1 ToolSearch). **WebSearch calls: 0.**

### sub_rosters (claude-sonnet-5) — declared method and totals

Tasks: Handi-Transit/LaSalle contradiction (Windsor council agendas/minutes extended back to
2022-01, 141 additional PDFs pypdf-extracted; LaSalle's own site, by-laws page, Transit Master
Plan); CS Viamonde's and CSC Providence's CCÉS rosters (each board's own annual special-education
plan PDF, 104 and 130 pages respectively, downloaded and extracted in full); CNIB Windsor's
contact detail (Wayback CDX on `cnib.ca/en/contact/windsor`, three independent snapshots
2019–2023, cross-checked against CNIB's own live site search). Named tooling limitations: 
LaSalle's site-search widget accepts typed input but never submits via Return or its button
(worked around via sitemap enumeration + direct URL guessing); LaSalle confirmed not on eSCRIBE
(`escribe_search.py lasalle` errors immediately — no such host; its real platform,
`events.lasalle.ca/council`, was located but not swept this pass — a named gap, not a false
absence); Viamonde's own meeting-calendar widget still renders as pure nav chrome with no data
(worked around via the board's own PDF instead, arguably a better source); a background
bash-download loop silently failed for ~9 minutes due to a shell fd-redirection quirk (diagnosed
via `lsof`, not guessed; rewritten as a plain Python script). Tool-call count: ~55 Bash, ~14
Browser-pane calls, 3 Read, 2 Write. **WebSearch calls: 0.**

## Tool-call count (lead, own direct work + merge, excluding sub-agents)

Approximately 40 Bash/curl + Python-parsing calls, plus the merge/verification pass against the
register and `data/` files documented above. **WebSearch calls: 0.**
