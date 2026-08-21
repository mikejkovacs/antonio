# 11_pass2_gapfill — hunt record (sub-agent, Opus)

**STATUS: COMPLETE, 2026-08-21.** Files written early with skeletons and re-saved after every
item, per the brief's unconditional rule.

- **WebSearch used: 2 of my 35 cap.** (Tree budget barely touched.)
- **I did NOT run out of search.** Everything else came from direct URL probing, `wp-json`,
  sitemaps, `r.jina.ai`, the Wayback CDX API and one public Ministry registry.
- **Sub-agents spawned: NONE** (forbidden by my parent).
- **Browser MCP: NOT USED** (parent owns the browser).
- **Approximate tool calls: ~40** (≈33 Bash batches, 2 WebSearch, 1 WebFetch, 1 Read, 1 ToolSearch,
  plus file writes). Roughly 45 minutes.
- **Nothing committed.** Parent commits.

---

## Method note — why the search budget stayed near zero

Every one of the nine items was a "we saw a snippet, load the page" problem, and **eight of nine
were solvable without a search engine.** The pattern that did the work, in order of yield:

1. **`wp-json/wp/v2/pages?per_page=100&_fields=link,title,modified`** — worked first try on
   **five** hosts (eorc-creo.ca, crcoc.ca, jfsottawa.com, afchildrensservices.ca,
   mcbehaviourservices.com, tourette.ca — six, in fact). It gives the complete page tree AND
   `modified` dates, so currency evidence and URL discovery arrive in the same call. It also
   **immediately falsifies guessed URLs**: three of the four pass-1 "404s" on my list were wrong
   guesses at real pages, and the page list showed the true path in one call.
2. **`sitemap_index.xml` → the child sitemap** — the fallback when the CMS is not WordPress.
   Cracked crcoc.ca (~180 URLs) and, through r.jina.ai, glebecentre.ca (Craft CMS).
3. **`https://r.jina.ai/https://…`** — cleared **both** blocks I hit (Cloudflare on
   glebecentre.ca, Incapsula on ottawa.ca). Inner scheme kept `https` throughout, per the brief.
4. **Wayback CDX** — settled two liveness questions that domain probes could not.

**WebSearch earned its two calls only where the answer was not derivable**: an organisation's
domain that is spelled differently from its name, and one attempt to re-source a number.

---

## Per-item log — every source, including the empty ones

### O018 / O300 — EORC
| call | result |
|---|---|
| `eorc-creo.ca/wp-json/wp/v2/pages?per_page=100&_fields=link,title,modified` | **200, 1,038b, 26 pages** — the whole site |
| `eorc-creo.ca/programs/seniors-and-adults-with-physical-disabilities-support-services/` | **200, 22,055b, LOADED-OK** |
| `eorc-creo.ca/portfolio-items/services-for-seniors-adults-with-a-physical-disability/` | **301 → `/programs/`** — the stale half of pass 1's contradiction |
| `eorc-creo.ca/program/meals-on-wheels-program/` | **200, 18,579b, LOADED-OK** |
| `eorc-creo.ca/program/home-help-programs/` | **200, 18,537b, LOADED-OK** |
| `eorc-creo.ca/program/transportation-services/` | **200, 18,664b, LOADED-OK** |
| `eorc-creo.ca/program/adult-day-program/` | 200, 18,498b (fetched, skimmed) |
| `eorc-creo.ca/sitemap_index.xml` | **301** — dead end, not needed (wp-json had already won) |
| `eorc-creo.ca/wp-json/wp/v2/program` | **404** — the CPT is not REST-exposed; the `/program/` URLs came off the parent page's `href`s instead |
| grep for "55" across all six fetched EORC HTML files | **zero hits** — the "Adults 55+" framing is nowhere on the current site |

**Absence asserted:** *the "Adults 55+ and caregivers" framing is not on EORC's current site.*
**Grain:** the eorc-creo.ca domain as of 2026-08-21. **Method:** complete wp-json page
enumeration (26/26) + a literal string grep across every fetched page. **Not a fetch-only
guess.**

### O013 — The Glebe Centre
| call | result |
|---|---|
| `glebecentre.ca/wp-json/wp/v2/pages?…` | **403, 2,983b — Cloudflare "Checking your browser before accessing. Just a moment..."**. Browser UA did NOT help. Site is **Craft CMS**, not WordPress, so wp-json was never going to exist anyway |
| `glebecentre.ca/sitemap_index.xml` | **403**, same interstitial |
| `glebecentre.ca/sitemap.xml` | **403**, same interstitial |
| `r.jina.ai/https://glebecentre.ca/` | **200, 2,488b — real content.** THE CLIENT THAT WORKED |
| `r.jina.ai/https://glebecentre.ca/sitemap.xml` | **200, 1,047b** — a sitemap *index*; the useful child is `sitemaps-2-section-menuPages-2-sitemap.xml` |
| `r.jina.ai/…/sitemaps-2-section-menuPages-2-sitemap.xml` | **200, 8,378b — 30 URLs**, `lastmod` **2026-08-21T13:21:30-04:00 (today)** |
| `r.jina.ai/https://glebecentre.ca/programs/community-support-services/` | **200, 5,100b — THE TARGET PAGE** |
| `r.jina.ai/https://glebecentre.ca/programs/snow-removal-program/` | **200, 1,312b** |
| `r.jina.ai/https://glebecentre.ca/programs/adult-day-programs/` | 200, 3,312b |
| `r.jina.ai/https://glebecentre.ca/community-programs/` | **404** (my guess; confirms the sitemap, not the guess, is the authority) |

**Block characterised per the brief:** the block is a property of the CLIENT — `curl` with a
browser UA fails, `r.jina.ai` succeeds, on the same URL, in the same minute. **Say "curl is
blocked at this host", never "the host is down".**

### O205 — Orléans-Cumberland CRC (OCCRC)
| call | result |
|---|---|
| `crcoc.ca/wp-json/wp/v2/pages?…` | **200, 2,661b** |
| `www.crcoc.ca/sitemap_index.xml` | **200, 362b** |
| `www.crcoc.ca/page-sitemap.xml` | **200, 11,911b — ~180 URLs**, `lastmod` **2026-08-20** |
| `www.crcoc.ca/en/adults/home-support-services/` | **200, 19,900b, LOADED-OK** — the EORC referral |
| `www.crcoc.ca/en/adults/seniors/` | **200, 21,949b, LOADED-OK** — same referral, restated |
| `www.crcoc.ca/en/about-us/our-communities/` | **200, 22,046b, LOADED-OK** — catchment |
| `www.crcoc.ca/en/early-on/autism/` | **200, 20,460b, LOADED-OK** — SFOA lead |

Pass 1 recorded `crcoc.ca/en/` as "JS/WordPress boilerplate, no usable text extracted" and
`/en/programs-services/` as a 404. Both were **path-guessing artefacts**; the real tree is
`/en/adults/<topic>/`, `/en/children-youth/<topic>/`, `/en/early-on/<topic>/`, and the pages are
**server-rendered plain HTML** that a regex extractor reads fine. **No block on this host at all.**

⚠ **O199 kept distinct as instructed:** I did not touch `ofcrc.org` (Overbrook-Forbes, dead/squatted
domain). Different org, different domain, no overlap with `crcoc.ca`.

### O301 — Jewish Family Services of Ottawa
| call | result |
|---|---|
| `www.jfsottawa.com/wp-json/wp/v2/pages?…` | **200, 1,873b — 62 pages** |
| `www.jfsottawa.com/community-support-services-2/` | **200, 35,106b, LOADED-OK** — the CURRENT page (`modified` 2026-07-29), holds KMOW |
| `www.jfsottawa.com/community-support-services/` | **200, 28,142b** — the OLDER page (`modified` 2026-03-12); **grep for "kosher meals on wheels" → NOT FOUND**. Two live 200s, one stale — the `-2` suffix is the tell |

**Not settled, and I am saying so rather than guessing:** whether KMOW is open to a non-senior
adult with a disability. JFS's own page states **no eligibility clause at all** for KMOW while
every sibling programme is seniors-framed. **This is a phone call (Gilda Cohen, 613-608-9891),
not a web fact. I did not phone.** The register's "Seniors and adults with disabilities and
convalescents" is a search-summary that the first-party page neither confirms nor denies.

**Not fetched (named for the parent):** the two KMOW PDFs —
`…/uploads/2026/07/KMOW-MENU-FALL-2026-1.pdf.pdf` and
`…/uploads/2025/10/KMOW-Order-Sheet-Summer-Fall-2025.pdf`. **The order sheet is the likeliest
place an eligibility line or an age question lives**, and it would also restore the prices the
web page withholds. One `r.jina.ai` call each. I ran out of item priority, not budget.
Also unfetched: `…/uploads/2024/02/KMOW.png` (a graphic — the "More program information is
available HERE" target; **an image, so it needs the parent's eyes, not curl**).

### O287 / O288 / O289 — the three ABA clinics
| call | result |
|---|---|
| `www.mcbehavioural.ca` · `mcbehaviouralservices.com` · `www.appliedbehaviourconsulting.ca` · `abaservicesottawa.ca` | **all four: DNS failure, "Could not resolve host"** — my intuitive domain guesses |
| **WebSearch #1** `"MC Behavioural Services" Ottawa Ontario ABA 613-920-1651` | **found the real domain: `mcbehaviourservices.com`** (no "al"). The one genuinely load-bearing search of my run |
| `mcbehaviourservices.com/wp-json/wp/v2/pages?…` | **200, 687b — 23 pages** with `modified` dates |
| `mcbehaviourservices.com/` `/about-us/` `/contact-us/` `/faqs/` `/our-team/` `/respite-services-ottawa/` | **all 200, LOADED-OK**, 186–208KB each |
| `www.appliedbehaviourconsulting.com/` `/autism-services` `/funding` `/faq` `/contact` | **all 200, LOADED-OK** |
| `www.appliedbehaviourconsulting.com/our-team` | **404** — nav item exists, page does not |
| `www.abaservicesottawa.com/` | **200, 18,980b** (redirects to bare `abaservicesottawa.com`) |
| `abaservicesottawa.com/service-locations` · `/contact-us` | **200, LOADED-OK** |
| `abaservicesottawa.com/meet-the-team` · `/services` | ⚠ **404 with a 126,530b / 19,262b BODY** — a Squarespace 404 that renders like a page. **A fifth blocked-200-shaped variant for the brief's list: a big body on a 404 status.** Caught by reading status AND body |
| `www.accessoap.ca/` | 200, 36,872b |
| `www.accessoap.ca/service-provider-list` | **404 → `/page-not-found`** (the task's suggested path does not exist) |
| `www.accessoap.ca/providers/` | **200, 30,638b, LOADED-OK** — and it NAMES the real registry |
| `oapproviderlist.ca/` | **200, 14,978b** |
| `oapproviderlist.ca/search/` | **200, 25,871b — server-rendered, 103 pages of results, `?pg=N`** |
| `oapproviderlist.ca/search/?service_provider=Applied+Behaviour+Consulting` | **200 — Nicole Jacobs / Applied Behaviour Consulting / 38 Auriga Dr Suite 218** |
| `oapproviderlist.ca/search/?service_provider=ABA+Services+Ottawa` | **200 — Anita Stapert, "children aged 2-7"** ← the age correction |
| `oapproviderlist.ca/search/?service_provider=MC+Behavioural+Services` (and `MC+Behavioural`, and `…+Ottawa`) | **200 — NO MC Behavioural record.** Fuzzy matcher returned unrelated Burlington/Hamilton/Oshawa records |
| `oapproviderlist.ca/search/?description=Munazza+Tahir` | **200 — Munazza Tahir, Self Employed, Ottawa, NOT accepting new clients** |
| `oapproviderlist.ca/search/?description=Jeff+Sherman` | **200 — Jeff Sherman, Self Employed, 290 Picton Ave Ottawa** |
| `oapproviderlist.ca/providers/` · `/find-a-provider/` | **404** (guesses; the real path is `/search/`) |
| `oapproviderlist.ca/wp-json/wp/v2/types` | 200 — post types are stock WP + `um_form`; **provider records are NOT a REST-exposed CPT**, so `/search/?…` is the only route |
| grep "OAP" across all three loaded ABA-Services-Ottawa pages | **zero hits** — she makes no OAP claim herself |

**⚠ NOT a verified absence — stated deliberately.** "MC Behavioural Services is not on the OAP
Provider List" is **weak** and I am not asserting it as a finding, for two reasons the sources
themselves give: (a) **the list is voluntary** — AccessOAP says so verbatim, quoted in the
findings file; and (b) **the list indexes people, not organisations**, and MC's two named
supervisors ARE both on it as "Self Employed". The correct statement is the one I wrote:
*two OAP-listed clinical supervisors, listed independently of the clinic.*

**Also unresolved and named:** none of the three clinics publishes a fee. That is a genuine,
uniform gap in the private-ABA market, not a research failure — two of the three say so in terms
("contact us for pricing inquiries").

### O293 / O294 — Tourette
| call | result |
|---|---|
| `https://tsottawa.com/` (curl + browser UA) | **HTTP 502, 0 bytes** |
| `https://tsottawa.com/` (bare curl) | **HTTP 502, 0 bytes** |
| `r.jina.ai/https://tsottawa.com/` | **HTTP 422 — "AssertionFailureError: Unexpected empty file"** |
| → **three clients, same zero-byte failure = a broken ORIGIN, not a client block.** Registry next, per the brief | |
| `web.archive.org/cdx/search/cdx?url=tsottawa.com*&output=json&limit=40&collapse=timestamp:6` | 200 — captures back to **2006-02-02** |
| same, `&from=2021` | 200 — **HTTP 200 captures at 2026-02-12 (8,133b), 2026-04-17 (10,610b), 2026-05-18 (11,267b)** — growing, i.e. actively developed |
| `web.archive.org/web/20260518190000id_/https://tsottawa.com/` | **200, 12,696b — full content read** |
| `https://www.tourette.ca/` | **200, 259,381b** (301s to bare `tourette.ca`) |
| `tourette.ca/wp-json/wp/v2/pages?per_page=100` | **200, 5,172b — ALL 36 pages. No chapters page. No Ottawa page.** |
| `https://www.tourette.ca/chapters/` | **404** |
| `https://tourettecanada.org/` | **DNS failure** (not their domain) |
| `web.archive.org/cdx/…?url=tourette.ca/chapters*` | **200 — `chapters.php` served 200 from 2007 to 2009-03, then 404 from 2011-07 onward.** Dates the chapter model's retirement |
| `tourette.ca/programs-services/support-groups/` | **200, 196,045b, LOADED-OK**, wp-json `modified` **2026-08-13** |

**Verified absence, stated with its grain:** *there is no Tourette Canada Ottawa chapter.*
**Grain:** a chapter of Tourette Canada located in Ottawa. **Method:** the org's own COMPLETE
wp-json page enumeration (36/36), a 404 on `/chapters/`, Wayback CDX dating the disappearance to
2009–2011, and the successor organisation's own "sole local organization" claim. **Source:**
tourette.ca itself, not an index. **Per the brief I looked for the live SUCCESSOR before
recording a dissolution — and found one: Tourette Ottawa Connection (O294).**

**Not settled:** whether `tsottawa.com` returns (502 today, live 2026-05-18) and what TOC's real
phone number is — the published one, **(613) 555-0123**, is a **reserved fictional number**, i.e.
unreplaced template text. Both are named in the findings file as parent checks.
**Not checked:** whether `tourette.ca/camp-stic-together/` (modified 2026-04-23) or
`/fundraise/trek-for-tourette/` (2026-05-06) have an Ottawa location. Flagged.

### O046 — CISS age ceiling
| call | result |
|---|---|
| `afchildrensservices.ca/wp-json/wp/v2/pages?per_page=100` (page 1) | 200 — 100 pages (**capped**) |
| same `&page=2` | 200 — 100 more; **the cap is the `per_page` max, so I paginated rather than treating page 1 as the enumeration** |
| `…/childrens-inclusion-support-services/` | **200, 22,933b, LOADED-OK — no age** |
| **`…/childrens-inclusion-support-services/eligibility-criteria/`** | **200, 19,003b, LOADED-OK — THE eligibility page, and it states NO AGE** |
| `…/childrens-inclusion-support-services/referral-process-and-forms/` | **200, 19,791b, LOADED-OK — no age** |
| `ottawa.ca/…/child-care-service-providers/inclusion-support-children-special-needs` (curl + browser UA) | ⚠ **HTTP 200, 1,053b, body = "Request unsuccessful. Incapsula incident ID: …"** — **a blocked-200. Status said 200; the body said blocked.** Exactly the failure mode the brief names |
| `ottawa.ca/…/special-needs-child-care/inclusion-support-children-special-needs` (curl) | same Incapsula blocked-200 |
| `ottawa.ca/…/special-needs-child-care/about-children-special-needs` (curl) | same Incapsula blocked-200 |
| **WebFetch** on the provider page | **returned a BLANK page** — WebFetch is also blocked at this host. Recorded, not retried |
| `r.jina.ai/https://ottawa.ca/…/special-needs-child-care/inclusion-support-…` | **200, 5,266b — real content. THE CLIENT THAT WORKED. No age.** |
| `r.jina.ai/https://ottawa.ca/…/child-care-service-providers/inclusion-support-…` | **429 first attempt (jina rate-limit — my own fault, I fired two in one batch)**; retried after 8s → **200, 2,630b, real content. No age.** |
| **WebSearch #2** `City of Ottawa "Children's Inclusion Support Services" "0 to 12 years"…` | reproduced the same "**0 to 12 years of age**" summary sentence — **and it is on none of the five pages the search itself returned.** A search summary reproducing itself is not a second source |

**This is a DOWNGRADE, not an absence.** The grain is *the five pages I could load on two
independent domains, including the dedicated eligibility page*. I am not asserting "CISS has no
age limit" — I am asserting **"no age limit is published on any first-party page I could reach,
and the register's '0 to 12' is unquotable."** The published gate is enrolment in licensed child
care plus clinical criteria.

⚠ **JS-only page for the PARENT to load** (per the task's instruction to name these rather than
attempt them): pass 1 recorded the City's **"applying" child page** under
`ottawa.ca/en/family-and-social-services/childrens-services/special-needs-child-care/` as
**JS-only with no text**. I did not attempt it. **If "0 to 12" exists anywhere first-party, that
page and the CCRAW application flow are where I would look next** — plus the Ontario
`ontario.ca/page/child-care-subsidies#section-5` Special Needs Resourcing page, which ottawa.ca
links as the funding authority and which **I did not load**.

---

## Blocked hosts, and the client that got round each

| host | what blocked | what worked |
|---|---|---|
| `glebecentre.ca` | Cloudflare JS interstitial → **403** to `curl --compressed` **even with a browser UA**, on every path incl. `/sitemap.xml` | **`r.jina.ai/https://…`**, every time |
| `ottawa.ca` | **Incapsula blocked-200** (HTTP 200, ~1KB, "Request unsuccessful. Incapsula incident ID") to curl+UA; **WebFetch returned blank** | **`r.jina.ai/https://…`** (mind the 429 if you fire two at once) |
| `tsottawa.com` | **HTTP 502, zero bytes — origin failure, NOT a block**: three different clients, identical result | nothing live; **Wayback `…id_/` snapshot** |
| `oapproviderlist.ca` | Cloudflare email-obfuscation only (emails render as `[email protected]`) | plain curl fine; **emails are the one field the registry will not give you** |

**Hosts with NO block at all** (plain `curl --compressed` + browser UA sufficed): eorc-creo.ca,
crcoc.ca, jfsottawa.com, afchildrensservices.ca, mcbehaviourservices.com,
appliedbehaviourconsulting.com, abaservicesottawa.com, accessoap.ca, tourette.ca, web.archive.org.

---

## Repo checks (all run, all timestamped 2026-08-21, all against BOTH `data/local_resources.csv`
and `data/programs.csv`)

`grep -ic` results: `glebe` **0** · `eastern ottawa resource` **0** · `jewish family` **0** ·
`crcoc` **0** · `orl.ans-cumberland` **0** · `tourette` **0** · `MC Behavioural` **0** ·
`Applied Behaviour Consulting` **0** · `Stapert` **0** · `andrew fleck` **0**.
`inclusion support` hits 4 / 16 — **all pre-existing non-Ottawa rows**, no collision with CISS
(and the register already carries the York "CISS" name-collision warning, which I did not disturb).

**Nothing on my list is already carried. No duplicate risk found.**

---

## Genuinely NEW candidates surfaced while resolving (not on my assignment — handing up)

1. ⭐ **`accesscss.ca` ("Access CSS")** — glebecentre.ca routes referrals for transportation,
   friendly visiting AND adult day programs to this single external "find services" portal, three
   separate times. Looks like a **shared multi-agency central intake for Ottawa Community Support
   Services** — i.e. the routing layer sitting above the nine Snow Go agencies the pool holds
   individually. **NOT loaded. One call. Probably the highest-value single row on this list.**
2. ⭐ **CHEO Access Team**, `cheo.on.ca/en/clinics-services-programs/access-team.aspx` — named on
   ottawa.ca as "**a central point of entry for families**" and "**an Ontario SmartStart Hub**",
   with online **self-referral**. **NOT loaded.**
3. **`oapproviderlist.ca` itself** — a searchable, login-free, Ministry-backed provider registry
   for all three OAP core-clinical disciplines, province-wide, with an "accepting new clients"
   flag. Useful as a **routing row** and as the standing verification tool for every private ABA/
   SLP/OT candidate in this and future areas.
4. **Société franco-ontarienne de l'autisme (SFOA)** — French-language autism support, "**School
   support in Ottawa and in the Prescott-Russell county**", named on OCCRC's own referral page.
   Belongs to the French-catalogue sibling.
5. **Inclusion Pedagogist (IP) Program** and its seven named delivery agencies (La Clémentine,
   Children's Village of Ottawa-Carleton, City municipal centres, Inuuqatigiit, Makonsag
   Aboriginal Head Start, La Coccinelle, YMCA-NCR) — the City's second inclusion partner.
6. **Tourette Ottawa Connection's Camp Maple Leaf sponsorship** — ~$1,200 sends an Ottawa child
   with Tourette's to a specialised camp; $11,703 raised. A named, dollar-denominated charity
   benefit of exactly the kind the census memo says government maps miss.
7. **EORC's "Indian meals" MOW stream** ($10 veg / $12 non-veg, Fridays, described as "newly
   added") — a culturally-specific meal option invisible from any MOW row.
8. **JFS Kol B'Yachad choir** — "participants of **all abilities**", "**subsidies are available**
   to help ensure that cost is not a barrier". An explicit all-abilities + fee-subsidy hook.
9. **JFS transportation** — documented catchment "**Orleans-Barrhaven-Kanata**", medical + non-
   medical (incl. rides *to adult day programs*), from $14, intake required.
10. **CISS Resource Library** — book kits, **disability awareness kits**, toys and equipment,
    explicitly lendable to "child care programs **and parents/guardians**".
11. **CRA now recognises Registered Behaviour Analysts as authorised medical practitioners for
    the medical expense tax credit** (per Applied Behaviour Consulting's funding page, citing the
    CRA's own list). **A Layer 1 fact about the METC, not about one clinic** — needs verifying
    against canada.ca, which per project memory needs the browser.

---

## Contradictions I found and did NOT resolve (each needs an authority, not more fetching)

1. **Snow Go Assist eligibility.** Glebe Centre's page: the subsidy is "for low income
   **seniors**". EORC's page: it "supports approved, low-income **seniors and adults with
   physical disabilities**". Two delivery agencies, one City programme, two different
   eligibilities. **The City's page is the authority. Do not resolve from an agency page.**
2. **CISS diagnosis requirement.** ottawa.ca: "**A child does not require a diagnosis**…".
   Andrew Fleck: eligibility "is dependent upon **verification from objective psychological
   and/or medical findings**". Funder vs operator. A caregiver gets wrong-footed by exactly this.
3. **EORC's Orléans address.** OCCRC says the satellite is at **1515 Tenth Line Road**; EORC's own
   current footer says **2225 Mer-Bleue Rd, Wing G, K4A 5M3**. EORC's is the fresher source.
4. **CISS plan naming.** "Individual Support Plan" and "Program Inclusion Plan" (ottawa.ca) vs
   "Collaborative Inclusion Plan" (Andrew Fleck). Three names, two sites.
5. **MC Behavioural intake.** Munazza Tahir is flagged "**Not accepting new clients**" on the
   Ministry registry while the clinic advertises openly. A real intake risk.

---

## Honest limits

- **I did not phone anyone.** The one item that genuinely needs a phone call (JFS KMOW
  eligibility) is flagged as such rather than guessed.
- **I did not open a browser** (parent owns it). Two artefacts are named for the parent: the
  City's JS-only "applying" page, and the JFS `KMOW.png` graphic.
- **I did not fetch the two JFS KMOW PDFs**, which may carry the eligibility line and the prices.
- **I did not load `accesscss.ca`, the CHEO Access Team page, or canada.ca's METC list** —
  all three are handed up as leads with their URLs, not asserted.
- **The `oapproviderlist.ca` search is fuzzy/OR-matched**, so my "no MC Behavioural record"
  reading rests on the first-result convention, not on an exact-match guarantee. Combined with
  the list being voluntary, **I treated it as non-evidence, per the brief.**
- **I did not enumerate all 103 pages of the OAP Provider List for Ottawa.** An
  `?address=Ottawa,ON&distance=25` sweep would enumerate every OAP-listed behaviour analyst, SLP
  and OT in the area — **a whole modality's worth of candidates, and it costs zero WebSearch.**
  Strongly recommended as a follow-up; out of scope for a gap-fill pass.
