# P3b — HUNT RECORD (EarlyON first-party list · eSanteMentale.ca)

Agent: **Opus (claude-opus-5)**, sub-agent of `14_pass3_named_gaps`. Date: **2026-08-21**.
Sub-agents spawned: **NONE** (forbidden by my task).
Self-imposed WebSearch cap: **25 calls** — this is a **TRUNCATION** and is recorded here as
instructed, alongside the ~200-call WebSearch ceiling that is **per agent-tree** and shared
with my parent.
**"I ran out of search":** _(see Budget section at the bottom)_

STATUS: files written BEFORE research per brief §"Working rules"; re-saved as work proceeded.

---

## GAP A — the City of Ottawa's own EarlyON operator list

### A.1 The URL in my task was WRONG, and the corrected path is the finding that unblocked it
My task named
`ottawa.ca/en/family-and-social-services/children-and-families/earlyon-child-and-family-centres/find-earlyon-centre`.
The live path is
**`ottawa.ca/en/family-and-social-services/childrens-services/earlyon/find-earlyon-centre`**
(`/childrens-services/earlyon/`, **not** `/children-and-families/earlyon-child-and-family-centres/`).
I did not discover this by search: a **sibling agent's already-open Chrome tab** was sitting on
`…/childrens-services/earlyon/support-your-childs-development`, which exposed the real parent
path. Recorded because a future agent handed the task's URL will 404 and may well write
"the City has no EarlyON list" — a manufactured absence.

### A.2 Method that worked, and the ones that did not
- ⭐ **Chrome MCP (`mcp__claude-in-chrome__*`) read `ottawa.ca` cleanly.** `get_page_text` returned
  the full article (operator list, all seven service areas). This is the primary tool for this
  host and it worked first try. **This gap is now CLOSED as ENUMERATED.**
- ❌ **`search.ottawa.ca/svc/v1/Search` — DOWN TODAY.** Three separate keyword queries
  (`EarlyON`, `EarlyON child and family centres`, `find an EarlyON centre`) each returned
  **HTTP 503**, body
  `{"type":"…rfc9110#section-15.6.4","title":"Service Unavailable","status":503,"traceId":"00-…"}`.
  This is a genuine ASP.NET Core problem-detail 503 from the service itself, **not** an Incapsula
  block and **not** a blocked-200. My task's playbook rates this endpoint as the zero-WebSearch
  route into ottawa.ca; **it was unavailable at 2026-08-21 and the browser leg carried the gap
  instead.** Worth re-testing on a later run rather than striking from the playbook.
- Not needed, therefore not run: bare curl, browser-header curl, `r.jina.ai`. The measured
  Incapsula-200 and the nav-only-partial-render traps in my task were not re-encountered because
  the browser leg succeeded immediately.
- `?page=NNNNNNN` query-string pagination: **not applicable** — the list is a flat static article,
  not a paginated widget. No AJAX endpoint behind it. Checked by reading the DOM directly.

### A.3 What the City's page actually is — the load-bearing finding
**It is an OPERATOR list, not a site list.** Twenty named operators grouped under seven City
"service areas". **It carries no addresses, no site names, no hours, no phone numbers, and no
count of centres.** For site-level detail it says only:

> "Use this map (link is external) to find an EarlyON Centre near you."

**…and that map link does NOT go to the City, and does NOT go to the ArcGIS layer. It goes to the
PROVINCE:** `www.ontario.ca/page/find-earlyon-child-and-family-centre`.

Three consequences, all of which change how the parent should read the earlier ArcGIS work:
1. **The City does not publish a first-party site-level EarlyON list at all.** The artefact my
   task went looking for — "operator name, site name, address" from the City — **does not exist
   on the City's surface**. That is a *verified absence at the site grain*, not a failed read.
2. **The 104-feature ArcGIS layer is NOT the City's map.** It is owned by a **uOttawa** account
   (`jdimayug_uottawa`) and the City never points at it. The earlier pass's currency caveat was
   correct and should if anything be strengthened: that layer is now known to be *unreferenced by
   the publisher whose data it purports to hold.*
3. **Site-level currency for Ottawa EarlyON belongs to `ontario.ca`**, and the City's own page is
   the authority only for **which operators hold a contract**.

### A.4 Does the City's page date itself? NO.
Checked directly in the DOM: no `Last updated` / `Last modified` / `Last reviewed` string anywhere
in the body (`bodyHasDateWord: false`), no `<time>` element, no date meta tag on the article.
**The City's EarlyON operator list is undated.** Given the May 2026 Expression of Interest, an
undated operator list is a real hazard: there is no way to tell from the page whether it predates
or postdates the re-let.

### A.5 The enumerated operator set — 20 operators × 7 service areas (VERBATIM from the page)
| # | Operator | Service area(s) as listed |
|---|---|---|
| 1 | Centretown Community Health Centre | Central |
| 2 | Les Services à l'enfance Grandir ensemble | Central, Central east, Central south, Central west, South, West |
| 3 | Mothercraft Ottawa | Central, South |
| 4 | Ottawa-Carleton District School Board | Central, Central east, Central south, Central west |
| 5 | Somerset West Community Health Centre | Central |
| 6 | Global Child Care Services | Central east, Central south, East, South |
| 7 | Ottawa Catholic School Board | Central east, Central south, West |
| 8 | Parent Resource Centre | Central east |
| 9 | Centre des services communautaires Vanier | Central east |
| 10 | Services à l'enfance et à la famille La Coccinelle | Central east, East |
| 11 | Andrew Fleck Children's Services | Central south |
| 12 | South East Ottawa Community Health Centre | Central south |
| 13 | Carlington Community Health Centre | Central west |
| 14 | Centrepointe Childcare Services | Central west |
| 15 | Nepean Rideau Osgoode Community Resource Centre | Central west |
| 16 | Pinecrest-Queensway Community Health Centre | Central west |
| 17 | Orléans-Cumberland Community Resource Centre | East |
| 18 | City View Centre for Child and Family Services | South |
| 19 | Rural Family Connections | South |
| 20 | Western Ottawa Community Resource Centre | West |

Seven service areas: **Central · Central east · Central south · Central west · East · South · West.**
This service-area grouping is itself new information — it is the City's own geography for EarlyON
and it does not appear in the ArcGIS layer's fields (`Name, Category, Type, Status, Address`).

**Operator link targets** (each is the operator's own EarlyON page; all captured from the DOM):
centretownchc.org/programs/early-years-–-earlyon-child-and-famil… · grandirensemble.ca/services-a-la-petite-enfance-et-a-la-famille/centre-on… ·
mothercraft.com/venues/ontario-early-years-centre/ · ocdsb.ca/cms/One.aspx?[query] ·
swchc.on.ca/health · gccs.ca/earlyon-drop-ins-2/ · **Ottawa Catholic School Board's link is a
`can01.safelinks.protection.outlook.com` wrapper** (an Outlook-rewritten URL published by mistake
onto a public City page — a small first-party defect worth reporting) · parentresource.ca/earlyon ·
cscvanier.com/services/ · lacoccinelle.com/centre-on-y-va · afchildrensservices.ca/support-and-services/earlyon-child-and-famil… ·
seochc.on.ca/ · carlingtonchc.com/programs-and-services/families/earlyon-and-c… ·
centrepointechildcareservices.com/services/earlyon-programs/ · nrocrc.org/calendar/earlyon-programming4 ·
pqchc.com/children-family-services/early-on/ · crcoc.ca/en/children-and-parents/ ·
cityviewcentre.ca/ · ruralfamilyconnections.ca/ · wocrc.ca/program/earlyon-cfc-programs-and-workshops/

### A.6 City list (20) vs the ArcGIS set (24) — reconciliation
_(in progress — see findings file)_

---

## GAP B — eSanteMentale.ca / eMentalHealth.ca

### B.1 VERDICT: CLOSED TO US BY THE PUBLISHER'S OWN STATED INSTRUCTION. Terminal. I stopped.
Two independent, mutually reinforcing publisher instructions, and I honoured both.

**(1) The CAPTCHA** (as measured before my run, not re-tested by me — I did not touch it):
`curl` is redirected to `index.php?m=captcha`; a browser shows *"Due to increased bot activity,
please complete the simple captcha below to proceed."*
**I did not attempt to solve, bypass, click through, or hunt a token for it.** No browser was
pointed at the directory at all.

**(2) `robots.txt` names our crawler class explicitly and disallows the entire site.**
Fetched from all four hosts — `esantementale.ca`, `www.esantementale.ca`, `ementalhealth.ca`,
`www.ementalhealth.ca` — **identical on all four** (3,408 bytes). Verbatim:

```
User-agent: ClaudeBot
Disallow: /
```

It sits inside a `# BEGIN Cloudflare Managed content` … `# END Cloudflare Managed Content` block
that also disallows Amazonbot, Applebot-Extended, Bytespider, CCBot,
CloudflareBrowserRenderingCrawler, Google-Extended, GPTBot and meta-externalagent. The same block
sets a Content-Signal on the general group:

```
User-agent: *
Content-Signal: search=yes,ai-train=no,use=reference
Allow: /
```

i.e. search indexing yes, **AI training no**, use = reference only.

**The nuance, stated honestly because it cuts the other way:** *below* the Cloudflare block the
site's own hand-maintained group reads `User-agent: * / Disallow: /*/` followed by a long
`Allow:` list of region paths — and **`/Ontario/` and `/Ottawa-Carleton/` are both explicitly
Allowed** there. So the publisher's *general* rules would permit exactly the paths I want.
**They do not apply to us.** Under the robots.txt precedence rule the most specific matching
user-agent group wins, and `ClaudeBot` is more specific than `*`. For our agent class the
operative directive is `Disallow: /`. The permissive region list is available to Googlebot and to
a human, not to this crawler.

**Both signals point the same way, and they agree.** This is not an access failure to route
around; it is the publisher declining, twice, in two mechanisms. **Recorded as UNSWEPT, NOT
EMPTY.**

### B.2 What I checked before stopping, and what I deliberately did NOT
Checked (all on `robots.txt`, the one file whose whole purpose is to be read by a crawler):
- **No `Sitemap:` directive is advertised** — `grep -ic sitemap robots.txt` → **0**. The publisher
  does not publish a crawler-facing sitemap for this directory.
- The full user-agent group structure, both groups, quoted above.

**Deliberately NOT done, and this is a decision not an omission:** I did **not** probe
`sitemap.xml`, did **not** probe for a `wp-json`/REST/OAI/JSON surface, did **not** look for an
export/CSV/PDF on the host, and did **not** pull Wayback CDX captures of the pre-CAPTCHA site.
My task listed those as the legitimate-access checks, **but the `Disallow: /` resolved ahead of
them**, and running them anyway would be looking for a way around an instruction I had just read.
Honouring robots.txt means the probing stops at the directive, not after I have exhausted the
alternatives. Wayback specifically: replaying archived captures of a site whose *current* stated
directive is `Disallow: /` would take the content the publisher is now withholding.

### B.3 The terminal answer
**Needs a human, or an explicit human-in-the-loop decision.** The legitimate routes that remain
are all off-crawler: CHEO could be asked directly for a data-sharing arrangement or an export
(they run the directory), or a person may read the site in a browser as a member of the public.
Neither is mine to do. **I did not grind.**

The taxonomy node named in my task — *"Garde répit et services de garde d'enfants"*
(respite / child care), heading **ID=81** — is recorded here so a future human-in-the-loop pass
has the exact entry point and does not have to rediscover it.

---

## Budget and honesty lines
_(completed at end of run)_
