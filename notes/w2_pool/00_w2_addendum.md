# W2 — Windsor: the addendum every W2 agent reads AFTER the W1 brief it is given

W2 reuses the W1 briefs verbatim (`notes/w1_pool/00_finder_brief.md`, `00_phase_a_brief.md`,
`00_critic_brief.md`, `00_verifier_brief.md`, `00_category_axes.md`, `00_pool_schema.md`). This
file is what changed between W1 and W2 — runbook **v1.15** (`landscape_onboarding_runbook.md`,
changelog (a)–(t)) — and the area facts. **Read it after the brief, and where they disagree this
file wins.** Paths: replace `notes/w1_pool/<area>` with `notes/w2_pool/windsor`.

## The area

**City of Windsor** service area (slug `windsor`) — the province's Service System Manager for
**nine** municipalities: **Windsor** (single-tier city, the SSM), **Pelee** (single-tier
township, an island — the separated-city class), and the seven lower-tier municipalities of
the **County of Essex**: Amherstburg, Essex, Kingsville, LaSalle, Lakeshore, Leamington,
Tecumseh. Population 422,860. **Area-name alias to carry: "Essex"** — an Amherstburg or
Leamington family writes "Essex", never "Windsor".

**This is London/Middlesex again** (runbook v1.15 Phase A): the City holds the DESIGNATION; find
out who runs the Ontario Works COUNTER for the seven county municipalities and Pelee, per
service. The tier split runs both ways — check who delivers transit, specialized transit, the
fare subsidy, recreation fee assistance, property-tax relief and snow, per municipality.

**First Nations (runbook v1.15 Phase A step 4; validate_data.SPINE_EXEMPTIONS):** **Caldwell
First Nation** (reserve established 2020 at Leamington) is INSIDE this area. **Bkejwanong /
Walpole Island First Nation** is beside it (Lambton/Chatham-Kent side). Establish first-party
whether either administers its own Ontario Works and runs its own services. If Caldwell does,
it joins the spine ONLY through a declared exemption with a verified office — never because
its name appears in a provider's catchment. Report what you found either way.

**Border:** Windsor–Detroit is an international border, not a provincial one. The
interprovincial-portability axis is NOT APPLICABLE here; note it as such with the reason.

## What changed since the W1 brief (runbook v1.15) — apply literally

1. **A block is a property of the CLIENT, not the host.** Rotation before ANY host is recorded
   blocked or ANY absence written: plain `curl` → full browser headers → `curl --http1.1` →
   `r.jina.ai` → a real browser. Record which client worked. Retry only after the client is
   varied. **Never set `Accept-Encoding` by hand** — an explicit `br` gets a zero-byte 200 from
   live hosts; re-fetch any zero-byte 200 before writing anything. Several charities return
   EMPTY bodies over HTTP/2 and yield only on HTTP/1.1. A host with NO working TLS is alive on
   http (any https-upgrading tool records it dead).
2. **Follow redirects and verify by the content you came for.** A sitemap that lists `http://`
   URLs hands you 162-byte 301s; a nav-only partial render clears a byte floor AND a
   block-string check (55% client failure rate on one municipal CMS). A fetch is verified when
   it contains eligibility prose you can quote — never by size, never by the absence of a block
   marker. A parked domain serves a clean 200: **reach org domains from a third-party link or
   the parent, never from a guessed name.**
3. **Text extraction reads HTML COMMENTS; a browser DOM cannot.** Three stale "closed" banners in
   W1 were commented-out dead code. Confirm any closure/suspension banner RENDERS before
   reporting it. And read the `tel:` href as well as the printed number — they differed on one
   page.
4. **The by-law, the council policy and the APPLICATION FORM are a required leg** for every
   fee-assistance, subsidy, deferral or housing programme. The form narrowed "disability" to
   physical and exempted the RDSP from an asset ceiling on no web page; a by-law admitted a
   pending ODSP application and called the balance due if rejected. "Accepted as proof of
   income" is NOT "qualifies on receipt" — establish which and quote the clause. Third-party
   administration of Passport/SSAH money carries a FEE published nowhere the family looks.
5. **Council business: enumerate, never search.** eSCRIBE (`pub-<name>.escribemeetings.com`,
   `GetSearchData.asmx` + `PastMeetings`): download packages and grep locally; its GET search
   returns a convincing `iTotalRecords:0`. Municipal JS-only searches usually sit on a REST
   endpoint (`/svc/`, `/api/`, `ajax-*.php`, `admin-ajax.php`). On WordPress, **`wp/v2/types`
   before `wp/v2/pages`**. A Drupal sitemap omits the document layer: HEAD-scan
   `/media/<N>/download` AND `/sites/default/files/`. Identify the CMS, then choose the
   technique (Umbraco ships accordions in raw HTML; GovStack/eSolutions hides them).
6. **An absence carries the grain it was established at.** A municipal "no" is not an area
   "no"; an organisation's own "no" is not a place's "no" (a programme can run at a host its
   operator does not list — sweep the HOSTS too); and **a municipal-grain cell for a service
   with no municipal grain manufactures a false absence** (residential DD placement is
   county-grain and vacancy-matched). In a municipality under ~30,000, search for the HELP, not
   a programme name — a camp brochure, a fees by-law schedule, a sentence on a registration page.
7. **"We carry this body" is not "we carry what it does."** When a candidate is an organisation,
   enumerate its PROGRAMME LIST. When a body has several sites, the service list is PER SITE. A
   two-region NAME is a claim about the organisation, not any stream it runs. Check a carried
   body's CATCHMENT, not only its existence (`grep` `data/` AND `notes/w2_pool/windsor/*pool*`).
8. **A well-formed empty answer is the hardest absence to doubt.** Run two unrelated queries and
   diff the bodies; re-fetch a page you already read before recording any absence late in a run;
   verify by finding something you KNOW is there before believing you found nothing — including
   from your own tooling (`LC_ALL=C` on bounded-repetition greps over fetched HTML).
9. **Any self-imposed cap is a truncation and goes in the hunt record** beside "I ran out of
   search" — visits, pages, time, concurrency.
10. **Run the extractor against your own output before you report:**
    `python3 scripts/w1_extract_pool_candidates.py --area windsor --pool-dir notes/w2_pool --dry-run`
    (check its `--help`; if the flags differ, say so). It is the only check that closes the gap
    between "I wrote it down" and "the system can see it" — W1 lost ~204 KB of finished work to
    headings the ingest could not read. Write candidates at `### <Name>` headings with the
    fixed field labels from the brief; no label prefixes, no ids in headings.
11. **Registers the wave believed did not exist:** `dsontario.ca/funded-services` (MCCSS-funded
    agencies BY COUNTY — read the Windsor–Essex block), the Public Accounts "Detailed Schedule of
    Payments" on data.ontario.ca (recipient + dollars; existence at a past date, NEVER
    currency), the ADP vendor CSVs. The healthline here is **`erieStClairhealthline.ca`**
    (verify the host; enumerate its REGION parameter first; split listing pages on
    `rptRegionalServices` vs `rptOtherServices`; `alphaListing.aspx` is uncapped). Check for an
    **Ontario Health Team directory** (Windsor-Essex OHT). `parasportontario.ca` for adapted
    sport. National charities' local chapters enumerated ALPHABETICALLY. The PSAP's
    text-with-9-1-1 status is its own axis — a national rollout page is not evidence about a
    local PSAP. The upper-tier County as a DIRECT clinical provider (Sun Parlor Home, EMS).
12. **Verification is editing.** Verifiers: your load-bearing output is *what moved*, with
    `SHIP-WITH-CORRECTION` the expected verdict. Read eligibility for EXCLUSIONS ("cannot"), the
    `tel:` href, the version segment of any legal URL (strip `/vNN` and re-read; a live
    first-party guide can sit on a repealed Act).
13. **Authoring to the served shape** (runbook Phase D2): `notes` is NEVER served. A wrong-door
    refutation goes in `plain_language_summary`, FIRST. Program prose fields are capped at
    1,600 / 1,200 / 1,000 / 4,000 chars (`diagnosis_gate_notes` / `typical_annual_value_notes` /
    `funding_period_rules` / `program_mechanics`); local `plain_language_summary` at 1,600 —
    write under them. `service_system_role` is an enum ({cmsm, ctc_name, dso_region,
    oh_athome_region}), ONE body per system, never a description. Federal/provincial rows are
    NOT this batch's to author — flag them. Every row's serves_municipalities uses the nine
    exact spine names (and a First Nation's exact spine name if one is admitted).
14. **Multi-agent hygiene:** your scratch directory is
    `/private/tmp/claude-501/-Users-michaelkovacs-Developer-Antonio/d1561fb5-769a-42df-af39-e6cc319f4b70/scratchpad/w2_<modality>/`
    — create it, use nothing else. Create your own browser tab and always pass its `tabId`.
    Commit NAMED FILES only, never a directory, never `-A`; verify content after committing
    (`git show HEAD:<path>`). A hostname in your brief is a hypothesis: probe it and report.
    At most 2 sub-agents, one level deep, model named, declared.

## Category axes — W1 added these; sweep them too

Beyond `notes/w1_pool/00_category_axes.md`: **PSAP accessible-communication status** (text-911;
DRPS's own release contradicted the national page) · **the upper-tier municipality as a direct
clinical provider** · **national charities' local chapters, enumerated alphabetically** ·
**Indigenous-specific services** now includes the First Nations check above as a spine question,
not only a service question.
