# Waterloo — 06_snowball HUNT RECORD

STATUS: IN PROGRESS (2026-08-21). Model: **Opus**.

## Recall-loss statement (mandatory, per brief)
The 211 family is no longer a discovery instrument. In this modality that matters less than in
02_211index — the snowball's whole premise is that agencies name each other on first-party
pages — but it removes the cross-check I would otherwise have used to test whether an agency
NAMED on a partner list is still operating and what its eligibility prose says. Absences below
are correspondingly weaker and say so individually.

## Register leg — `dsontario.ca/funded-services` (the brief's assignment #1)
`https://www.dsontario.ca/funded-services` — **LOADED-OK**, HTTP 200, 73,072 bytes (curl --compressed).
Not JS-gated; the whole per-county agency list is in the served HTML. Enumerated, not grepped.

**DSO Central West Region → "Waterloo Region:" — the full published list, verbatim, 11 entries:**
Aldaview Services · Bob Rumball Canadian Centre of Excellence for the Deaf · Central West
Specialized Developmental Services · Community Living Cambridge · Sunbeam Developmental Resource
Centre · Extend-A-Family · Elmira District Community Living · Karis Disability Services ·
K-W Habilitation Services · Parents for Community Living · Sunbeam Community and Developmental
Services.

Ten of the eleven are already in this pool. **The one the pool does not have is Bob Rumball** —
written up in `06_snowball.md`.

⭐ **THE REGISTER'S MOST USEFUL OUTPUT IS AN ABSENCE, and it protects a carried row from a wrong
"fix".** The same page lists **Kerry's Place Autism Services** under Peel, Halton, Wellington AND
Dufferin — every other county in DSO Central West — and **NOT under Waterloo Region.** Our
`loc_kerrys_place` omits Waterloo. A later agent seeing "Kerry's Place is Ontario-wide" will be
tempted to add Waterloo to it. The province's own funded-agency register says the omission is
CORRECT for MCCSS-funded adult developmental services in this county. Grain: MCCSS-funded adult
developmental services, by county, as DSO publishes them. Method: full enumeration of the page's
eleven regional blocks, not a place-name grep.

Same shape, weaker: there is **no "Community Living Kitchener-Waterloo"** on the list — Community
Living Cambridge is the only Community Living body named for this county. K-W Habilitation and
Extend-A-Family occupy that role here. Do not author a Community Living KW row.

## ⚠ SECOND PARKED-DOMAIN TRAP IN THIS AREA — `wcsonline.ca` is NOT Woolwich Community Services
Phase A recorded the `viamonde.ca` parked-domain trap. Here is a second, different variant.
`https://woolwichcommunityservices.ca/` and `https://communitycareconcepts.ca/` both fail to
connect. Guessing forward, `https://www.wcsonline.ca/` returns **HTTP 200, 16,969 bytes** — and the
body is a **French-language Acomba e-commerce catalogue** ("Magasiner", "Mon panier",
"ProductInfo.aspx?pc=82-00-04", footer `acomba-ecommerce.com`). Nothing to do with the agency.
A status-only check, or an initials-based guess, records this as the agency's site.
**The real domain is `woolwichcommunityservices.org`** — recovered not by guessing but by reading
the `href` out of `https://www.woolwich.ca/explore-play/recreation-programs/assistance-programs/`
(LOADED-OK, 93,546 bytes), which links `https://www.woolwichcommunityservices.org/`.

## ⚠ Community Care Concepts is HTTP-ONLY and its site is a decade stale
- `https://www.communitycareconcepts.ca/` → **curl exit 35 (TLS)**, and `r.jina.ai` returns a 422
  with `net::ERR_CONNECTION_RESET`. `http://www.communitycareconcepts.ca/` → **200**. The host
  serves no working TLS at all. Any tool that upgrades to https records this agency as dead.
- The site is a hand-rolled 2010-era page: the jobs link is literally `Job092010.html` and the
  banner reads "celebrate 30 years of serving the community". First-party contact IS current-looking
  and matches the task brief: **929 Arthur St. S., Elmira, ON N3B 2Z2 · 519-664-1900 · fax
  519-664-1944 · toll-free 1-855-664-1900 · info@communitycareconcepts.ca** (`contact.htm`, 200).
- It **does** carry per-service pages, contradicting `01_municipal_hunt.md` open question 2 ("its
  site has literally no per-service pages — the nav items carry no hrefs"). They are in a JS
  drop-down (`mm_menu.js`) whose `<li><a href='…'>` targets are in the served HTML at the bottom of
  `services.htm`: `assistTransport.htm`, `congregate.htm`, `homemaking.htm`, `friendlyvisit.htm`,
  `maintenance.htm`, `mow.htm`, `seniorday.htm`, `volunteer.htm`, `homeatlast.htm` — **all nine
  200.** Both sides quoted; see `06_snowball.md` for the service prose this yielded.

## The snowball itself — which page named which body
The modality's premise held. Every candidate in `06_snowball.md` was reached by walking from a body
already known in this area to one that is not. The chains, in full:

1. `woolwich.ca/explore-play/recreation-programs/assistance-programs/` (LOADED-OK, 93,546 b) →
   `href` for **woolwichcommunityservices.ORG** (the guessed `.ca` and the initials-guess `wcsonline.ca`
   are both wrong — see the trap above) →
2. WCS `/partner-programs-1` (200, 203,443 b) → House of Friendship Family Outreach (in pool),
   Reception House (in pool), **Strong Start**, **The Literacy Group**, TOPS, **Waterloo Region
   Community Legal Services holding a clinic AT WCS** (WRCLS in pool; the Elmira outreach location
   is the township-arm detail `02_211index.md` §G2 was chasing).
3. WCS `/children-and-youth-resources` (200, 203,246 b) → **Woolwich Counselling Centre**, Wilmot
   Youth Centre, WCHC Youth Centre Wellesley, Langs Children & Youth, **Children and Youth Planning
   Table**, Family & Children's Services, Healthy Smiles, EarlyON.
4. WCS `/mental-health-addictions-counselling` (200, 202,788 b) → `here247.ca` → **CMHA Waterloo
   Wellington**; and → **Interfaith Counselling Centre**; and → Porchlight, Langs, Connex, 988.
5. WCS `/adults-seniors-and-families` (200, 206,621 b) → **Woolwich Wellesley Hospice** via a CHPCA
   directory link → **Woolwich Community Health Centre**; and → **Wilmot Family Resource Centre**
   (which redirects to `wilmotwellesleyrc.ca`); and → Community Care Concepts.
6. `cmhaww.ca/services/adults/` → **Stonehenge Therapeutic Community**, Thresholds, **Dunara Homes**.
7. `wchc.on.ca/about/service-delivery-partnerships/` (200, 12,323 b) → Waterloo Region Public Health,
   **Langs funding the Community Diabetes Program**, PHAC, **Waterloo Regional Health Network**, and
   four private tenants at St. Jacobs.
8. `wrfn.info/Resources.htm` (browser) → **KidsAbility's resource page** → the **KidsAbility Resource
   Centre** and the **Carol Shantz Bursary**, neither of which the pool had.
9. `wrfn.info/Community-Links.htm` (browser) → **Autism in High School**, Connectability, Parenting
   Now, Vulnerable Persons Registry (last already in pool).
10. `dsontario.ca/funded-services` → **Bob Rumball** (and the protective Kerry's Place absence).

## Every source and query I ran, including the empty ones

**Registers**
- `https://www.dsontario.ca/funded-services` — 200, 73,072 b. Full per-county agency list served in
  HTML; no JS gate. Waterloo Region block = 11 agencies, enumerated above.
- `public-accounts-detailed-schedule-of-payments` — **delegated to sub-agent A**, which pulled it via
  CKAN and reported it worked; see `06_snowball_subA_funders_hunt.md`. I did not duplicate it.

**Agency own-sites — LOADED-OK**
- `communitycareconcepts.ca` (HTTP only): index, services, contact, location, and all nine service
  detail pages — assistTransport, congregate, homemaking, friendlyvisit, maintenance, mow, seniorday,
  volunteer, homeatlast. All 200.
- `woolwichcommunityservices.org`: `/`, `/partner-programs-1`, `/how-we-help`, `/the-hub`,
  `/children-and-youth-resources`, `/mental-health-addictions-counselling`,
  `/adults-seniors-and-families`, `/sitemap.xml` (a Wix sitemapindex → three child sitemaps, oldest
  `lastmod` 2018-07-16). All 200.
- `cmhaww.ca`: `/wp-json/wp/v2/pages` p1 (100 records) and p2 (55) = **155 pages enumerated at zero
  search cost**; `/services/`, `/contactus/locations/`, `/services/adults/`,
  `/services/self-help-peer-support/`, `/services/children-youth-families/`,
  `/services/children-youth-families/family-support-options/`,
  `/services/children-youth-families/skic/`,
  `/services/children-youth-families/care-and-treatment-education-programs/`,
  `/programs/supportive-housing/`. All 200.
- `bobrumball.org`: `/wp-json/wp/v2/pages` (97 records), `/adult-developmental-services/`,
  `/adult-developmental-services/community-participation-supports/`, `/contact-us/`. All 200.
- `hospicewaterloo.ca`: `/wp-json/wp/v2/pages` (70 records), `/client-services/`, `/faqs/`,
  `/contact/`, `/peer-support-groups/healing-little-hearts/`. All 200.
- `wchc.on.ca`: `/sitemap_index.xml`, `/page-sitemap.xml` (58 URLs with lastmods),
  `/about/service-delivery-partnerships/`, `/community-programs/gesundheit-fur-kinder-gfk/`,
  `/community-programs/system-navigation/`. All 200.
- `woolwichcounselling.org`: `/sitemap_index.xml`, `/page-sitemap.xml` (38 URLs with lastmods),
  `/autism-services/`, `/adhd-services/`, `/fees/`, `/music-therapy/`, `/contact-us/`. All 200.
- `kidsability.ca`: `/sitemap_index.xml` (a flat urlset, not an index — 15,848 b), `/resource-centre/`,
  `/get-involved-give/carol-shantz-bursary-award/`,
  `/resources/bursary-scholarship-opportunities-for-youth-with-disabilities/`. All 200.
- `interfaithcounselling.ca`: `/`, `/services-7`, `/about-1`. All 200.
- `wilmotwellesleyrc.ca`: `/wp-json/wp/v2/pages` (30 records). 200.
- `stonehengetc.com`: `/`. 200 — Guelph, ruled out.
- `chpca.ca/listing/wellesley-hospice-woolwich-community-health-centre/`. 200.
- `bridgestobelonging.ca`, `communitysupportconnections.org` — both 200 and downloaded, both already
  in the pool with per-service detail; **not re-swept**, to avoid duplicating `02_211index`.

**Empty / negative / blocked — recorded because a truncated sweep must be distinguishable**
| probe | result | what I did |
|---|---|---|
| `https://www.wrfn.info/` (curl) | **403**, 5,255 b | bot-verification service |
| `https://r.jina.ai/https://www.wrfn.info/` | 200 whose BODY is *"Performing security verification… Warning: Target URL returned error 403"* | **the measured interstitial-200 trap, live.** Went to the browser. |
| the WRFN housing PDF via `r.jina.ai` | 200, 349 b, CAPTCHA warning body | browser fetch worked (200, application/pdf, 229,903 b) but I could not extract — see LEADS |
| `https://woolwichcommunityservices.ca/` | curl 000 | wrong TLD; `.org` is right |
| `https://www.wcsonline.ca/` | **200, 16,969 b — a FRENCH E-COMMERCE CATALOGUE** | second parked/wrong-domain trap in this area; discarded |
| `https://communitycareconcepts.ca/` and `https://www.communitycareconcepts.ca/` | **curl exit 35 (TLS)**; `r.jina.ai` 422 `ERR_CONNECTION_RESET` | `http://` works — host serves no TLS |
| `https://www.communitycareconcepts.com/` | 000 | not the domain |
| `https://woolwichcommunityservices.ca` DNS | **no A record** | — |
| `https://www.wcsonline.ca/sitemap.xml` | 404 | irrelevant once the domain was discarded |
| `https://www.wcsonline.ca/wp-json/wp/v2/pages` | 404, 15,265 b | not WordPress; not the agency |
| `https://wchc.on.ca/wp-json/wp/v2/pages` | **401** | REST route authenticated; used the Yoast sitemap instead |
| `https://www.interfaithcounselling.ca/wp-json/...` | 404 | Wix, not WordPress |
| `https://wilmotfamilyresourcecentre.wordpress.com/programs-services/` and `/programs-services/rory-project-2/` | **404 both** | the live org is at `wilmotwellesleyrc.ca` |
| `https://wilmotfamilyresourcecentre.wordpress.com/wp-json/...` | 404 | wordpress.com, REST namespaced differently |
| `https://www.kidsability.ca/parent-caregiver-resources/` | **404**, 299,290 b (a full styled 404 page) | guessed from WRFN prose; real path `/resource-centre/` |
| `https://www.kidsability.ca/apply-for-a-bursary/` | **404**, 299,284 b | real path `/get-involved-give/carol-shantz-bursary-award/` |
| `https://cmhaww.ca/services/adults/supportive-housing/` and `/supportive-housing-2/` | **404 both** | real path is `/programs/supportive-housing/`, recovered from the `href` on `/services/adults/` |
| `https://www.bobrumball.org/wp-json/wp/v2/search?search=Waterloo` | **`[]`** | a real, informative empty — see the EDIT |
| `https://dunara.ca/`, `https://www.dunarahomes.ca/` | **000 both** | unsettled; a registry is the next step, not another domain probe |
| `https://www.lisaardhospice.ca/` | 000 | guessed name, abandoned |
| Wayback CDX `wrfn.info*` filtered on `housing` | 20 HTML hits, **no PDF** | the housing list is not archived |
| Wayback CDX `wrfn.info/userContent/*` | a very large document layer (hundreds of PDFs 2018–2025) | noted as an unworked seam, not swept |

## Verified absences — grain, method, source
1. **Kerry's Place Autism Services is not a Waterloo Region MCCSS-funded developmental-services
   agency.** GRAIN: the province's per-county funded-agency list. METHOD: full enumeration of all
   eleven regional blocks on `dsontario.ca/funded-services` (not a place-name grep — the brief's rule).
   SOURCE: that page, which names Kerry's Place under Peel, Halton, Wellington and Dufferin and omits
   it under Waterloo. **This absence protects a carried row rather than adding one.**
2. **There is no "Community Living Kitchener-Waterloo" on the province's Waterloo list.** Same grain,
   method and source. Community Living Cambridge is the only Community Living body named for this
   county; K-W Habilitation and Extend-A-Family occupy the role. Do not author a CLKW row.
3. **CMHA Waterloo Wellington's children-and-youth stream does not serve Waterloo Region.** GRAIN: the
   agency's own per-stream service pages. METHOD: first-party read of every child-stream page, quoting
   the eligibility sentence in each — `/services/children-youth-families/` (*"Our services are
   provided in Guelph and Wellington County"*), `/family-support-options/` (SSAH/MFTD, *"living in
   Wellington County"*), `/skic/` (*"Your child lives in the Guelph-Wellington region"*),
   `/care-and-treatment-education-programs/` (Upper Grand DSB / Wellington Catholic DSB only).
   SOURCE: `cmhaww.ca`. **This is a first-party absence, the strongest kind.**
4. **Woolwich Counselling Centre runs no autism service.** GRAIN: the agency's own service pages.
   METHOD: full 38-page sitemap enumeration plus a body read of the page that bears the name. SOURCE:
   `woolwichcounselling.org/autism-services/`, whose body is *"Information on our Autism Services
   coming soon!"* and nothing else, `lastmod` 2024-09-20.

**NOT asserted as absences, and why:**
- **Wellesley Hospice.** WCHC's own site, sitemap and partner page do not mention it; the CHPCA
  directory does. That is a currency question a registry cannot settle and I did not phone. Logged
  as UNSETTLED, leaning stale.
- **A Waterloo presence for Bob Rumball.** The agency's own site is silent and the province's register
  says yes. Silence on a site is not an absence. Logged as an EDIT CANDIDATE needing a call.

## ⚠ Recall loss — stated, not absorbed (mandatory)
The 211 family is out as a discovery instrument. In this modality the direct cost is lower than in
`02_211index` — the snowball's premise is that agencies name each other on first-party pages, and
that worked: ten of the fifteen chains above ran entirely on own-site links. **The cost lands on
verification, not discovery.** What the index gave was per-record ELIGIBILITY prose, measured at 37%
and 76% of records carrying a disability hook that appears nowhere in the name or classification.
Three consequences here, concretely:
- **Interfaith Counselling Centre** is downgraded to a LEAD *specifically because* I could not read a
  disability eligibility field for it. Under the old instrument that field is exactly where its hook
  would have been, if it has one.
- **The Literacy Group** is downgraded for the identical reason.
- The absences above are all first-party or register-based, so they are unaffected — but any FUTURE
  absence of the form "no body in this area does X" is now weaker in this area than it would have
  been, and should say so.

## Sub-agents — 2, one level deep, model named explicitly on both spawns
Both were told they may not spawn sub-agents, given the full six-test bar, the tooling traps
(including the `viamonde.ca` parked-domain trap measured in this very area), a WebSearch cap of 25
each with the shared-ceiling rule stated, a namespaced scratch directory, the six carried rows that
omit Waterloo, and an explicit list of ~35 bodies already in the pool so they would report only
what is new. Both were told to write their files EARLY and re-save, and were NOT told to hold
findings for their final message.

### Sub-agent A — **model: Opus** (named explicitly on the spawn) — the FUNDER leg
- **Asked for:** `public-accounts-detailed-schedule-of-payments` via CKAN, Ontario Trillium
  Foundation grantees, United Way Waterloo Region Communities, KW Community Foundation, Cambridge &
  North Dumfries Community Foundation, Region of Waterloo community-grant recipients — then one level
  deeper into each named organisation.
- **Returned:** 7 candidate blocks (5 high, 2 medium), 2 deepening blocks, a 13-item LEADS shelf.
  Best three by its own account: **Starling Community Services (formerly Lutherwood)** — the
  designated child-and-youth-mental-health **Lead Agency** for Waterloo Region and its **Front Door**
  (519-749-2932, birth to 18th birthday, free, self-referral), `lutherwood.ca` 301ing to
  `starlingcs.ca`, $9.28M MOH in FY24-25; **Hidden Acres Mennonite Camp — LINC**, a year-round adult
  disability day programme at $110/day sited in Perth East with a New Hamburg address, carrying a
  hard published exclusion (*"generally independent in the washroom and not have any aggressive
  behaviors"*); and **Here 24/7**, whose child equivalent **Here4Kids is Guelph-Wellington only**.
  It also reported a structural correction: **KWCF and Cambridge & North Dumfries Community
  Foundation have MERGED into Waterloo Region Community Foundation** — `kwcf.ca` 301s to `wrcf.ca`,
  `cndcf.ca` is dead — so items 4 and 5 of its brief were one list, not three, and its dated
  58-organisation July 2026 grant list is currency evidence for 13 bodies already in the pool.
  Two domain corrections: `biaww.org` not `.com`; `thresholdssupports.ca` not `thresholdshomes.ca`.
  **No edits to carried rows** — every verified body was absent from `data/`, not mis-scoped.
- **Its tool calls:** ~50. **WebSearch: 2 of its 25 cap. It did not run out of search.**
- **Files on disk (checked, not taken on trust):** `06_snowball_subA_funders.md` (45,053 b) and
  `06_snowball_subA_funders_hunt.md` (15,735 b).

### Sub-agent B — **model: Opus** (named explicitly on the spawn) — the SCHOOL-BOARD / SEAC leg
- **Asked for:** the SEAC member-ASSOCIATION rosters of WRDSB, WCDSB, Conseil scolaire Viamonde and
  Csc MonAvenir, plus SEAC minutes, special-education plans, parent guides, transition guides and
  Care-and-Treatment / Section 23 partner rosters — then one level deeper into each named
  organisation. Warned about the `wrdsb.ca` 403, the `viamonde.ca` parked domain and the
  `cscmonavenir.ca/nos-ecoles/` false-200.
- **Returned:** 6 high, 2 medium, 4 edits, 4 verified absences, 8 leads. Best three by its own
  account: the **WRDSB ECPP roster (Special Education Plan 2025-2026, Appendix 9-D)** naming eight
  care-and-treatment providers, **all eight scoring 0 hits in `data/`**; the **Waterloo Wellington
  Down Syndrome Society Passport Funding Preparation Bursary**, which pays for the psychological
  assessment needed to qualify for Passport at 18 (teen must be 16 or 17, one year's membership,
  10 volunteer hours, Nov 1 deadline), surfaced from a SEAC minute and then verified first-party;
  and the **Counselling Collaborative of Waterloo Region**, one intake line (519-884-0000) to six
  agencies, with an autism stream whose published payment options include **Ontario Autism Program
  core funding**. Edits: `loc_epilepsy_sco` (its own catchment page names Kitchener-Waterloo and
  Cambridge; our `serves_municipalities` says only Hamilton — plus the unrecorded K-W line
  519-745-2112) and `loc_autism_ontario` (Kitchener is **Central West**; and our carried warning that
  the `/chapters/` scheme is retired is **inverted for this region**). It also found that both boards
  publish **"Carizon"**, whose domain has no DNS record at all, the live successor being **Camino
  Wellbeing + Mental Health** — and a defect on WRDSB's own page linking **CMHA Waterloo Wellington
  to the John Howard Society's URL**.
- **Stated as unfinished rather than as an absence:** Viamonde's member-association roster (TYPO3, no
  roster on the éducation spécialisée page), and `pcmh.ca` timing out twice — recorded as a block.
- **Its tool calls:** ~44. **WebSearch: 4 of its 25 cap. It did not run out of search.**
- **Files on disk (checked):** `06_snowball_subB_seac.md` (59,072 b) and
  `06_snowball_subB_seac_hunt.md` (18,256 b).

## Sibling de-confliction I performed, so the orchestrator does not merge duplicates
- **CMHA Waterloo Wellington** is written up by BOTH sub-agent A and me, and the two are
  complementary, not duplicate. **Sub-agent A** holds FACTT, Mental Health & Justice, the
  adult-abuse reporting route, and the supportive-housing exclusion — including that FACTT's
  catchment sentence **omits all four townships**. **I** hold the branch itself (offices, contact,
  charitable number, adult peer-support catchment) and, separately, the **children/SSAH/SKIC/
  Care-and-Treatment exclusion**, which sub-agent A did not cover. Merge into ONE agency row with
  per-stream catchments; the streams genuinely disagree with each other.
- **Here 24/7** — sub-agent A's block. I reached it as a link only and wrote nothing.
- **Camino Wellbeing + Mental Health** — found independently by BOTH sub-agents (A via the FASD
  clinic, B via the Carizon succession). One body, two routes; the succession fact is B's.
- **Community Care Concepts, Bridges to Belonging, Community Support Connections, WRCLS, House of
  Friendship, Reception House, Langs, Porchlight, Vulnerable Persons Registry, WRFN (the org)** —
  all already in the pool. I recorded only what is genuinely additive (own-site currency, the
  HTTP-only finding, the WCS clinic location) and did not re-author them.

## Tool calls, runtime, search
- **Mine: approximately 68 tool calls** — ~40 `curl`/probe batches (about 75 distinct URLs), ~10
  local extraction scripts, 8 browser calls against `wrfn.info`, 6 repo `grep`/dedupe passes, and
  the file writes. Roughly 55 minutes wall-clock, overlapping the two sub-agents.
- **WebSearch: I used ZERO.** Everything came from direct URL probing, `wp-json` enumeration, Yoast
  and Wix sitemaps, Wayback CDX, `href` harvesting off already-loaded pages, and the browser.
  Sub-agent A used 2, sub-agent B used 4. **Tree total: 6 of the ~200 ceiling.**
- **"I ran out of search": NO.** Neither I nor either sub-agent came close. **What limited this sweep
  was context and time, not search budget** — specifically, the WRFN housing PDF (see LEADS) and the
  Wayback `wrfn.info/userContent/*` document layer were both left unworked for that reason, and both
  are named so the next pass can pick them up rather than rediscover them.
