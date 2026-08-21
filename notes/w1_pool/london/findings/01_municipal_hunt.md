# London area — modality 01_municipal — HUNT RECORD

STATUS: IN PROGRESS (started 2026-08-21). Model: **Opus** (named explicitly on spawn).

## Method
Nine municipal surfaces + the County of Middlesex, swept separately. Sitemap-first
(direct URL probing + `sitemap.xml` enumeration), search only for disambiguation.
Host gotchas applied from Phase A: middlesex.ca 200-with-"Page not found"-body →
use its sitemap; london.ca 403 is transient rate-limiting → retry/r.jina.ai;
"Ontario" appended to every web search (worst namesake area in the province).

## Log

## Division of the ten surfaces

The task named **nine sweeps** (nine municipalities), plus the County as a **tenth** service-provider surface. Split three ways so no surface was skimmed:

| surface | swept by |
|---|---|
| **City of London** (london.ca) | **me (lead, Opus)** |
| **County of Middlesex** (middlesex.ca) + MLPS + County Library | **me (lead, Opus)** |
| **London Police Service** (londonpolice.ca) | **me (lead, Opus)** — added because the registry question needed a police surface |
| Adelaide-Metcalfe · Lucan Biddulph · Middlesex Centre · **Newbury** · North Middlesex · Southwest Middlesex · Strathroy-Caradoc · Thames Centre | **sub-agent 2 (Opus, declared below)** |
| the whole transportation layer across all nine + the volunteer-driver answer for the four no-transit municipalities | **sub-agent 1 (Opus, declared below)** |

---

## ⚠ TOOLING — five measured facts from THIS run, three of them corrections

**1. ⚠ CORRECTION TO PHASE A'S CORRECTION #3: `london.ca` IS User-Agent gated. It is not (only) transient rate-limiting.**
Both sides of the difference, because a correction cannot be evidenced from one side:
- **What Phase A carried:** *"london.ca rate-limits, and the 403 clears on retry… It is not UA-gated and not path-gated. **Rule to carry forward: on london.ca, a 403 is not evidence of anything. Retry it.**"*
- **What I measured today:** `curl --compressed` with its **default User-Agent** returned **403 with a 17-byte body on 15 consecutive attempts** — 3 paths (`/sitemap.xml`, `?page=1`, `?page=2`, `?page=3`) × 5 retries each, with a 6-second pause between every attempt. **Retrying did not clear it.** The *same URLs*, fetched moments later from Python with a **Chrome User-Agent** plus `Accept`/`Accept-Language` headers, returned **HTTP 200 / 365,214 bytes** and **200 / 298,765 bytes**.
- **Revised rule: send a browser User-Agent to `london.ca`. Retrying a default-UA request is a waste of calls.** r.jina.ai also works and was used as the tie-breaker (it returned the sitemap as markdown). Phase A's "retry" advice is not wrong so much as insufficient — it presumably got a lucky 200 through a sampled WAF rule. **This is now the fourth different rule three agents plus me have derived for this one host; the difference is that this one is backed by 15 controlled negatives and a matched positive.**
- With the browser UA, `london.ca/sitemap.xml?page=N` paginates: page 0 and pages 3–5 return a 544-byte empty shell; **page 1 = 2,000 URLs, page 2 = 1,568 URLs → 3,570 unique.** (Phase A reported 3,573 — a 3-URL drift, consistent with a live site.)

**2. ⚠ `middlesex.ca` obfuscates EVERY email address, and a text scrape silently records the literal string `@email` as the contact.**
Not previously recorded anywhere. The rendered text of every County page shows `@email` where an address should be. The real value is in a **`data-mail-to` attribute, ROT13-encoded, with `/at/` for `@` and `/dot/` for `.`**:
`data-mail-to="pbzzhavglanivtngbe/ng/zvqqyrfrk/qbg/pn"` → ROT13 → `communitynavigator/at/middlesex/dot/ca` → **`communitynavigator@middlesex.ca`**.
**Any agent reading `middlesex.ca` through a text extractor loses every County email address without any error.** I wrote a decoder (`re.sub` on `data-mail-to`, `codecs.decode(..., 'rot_13')`, then the two separator replacements) and recovered the addresses reported in the findings. **Note that Strathmere Lodge's staff page is NOT obfuscated** — those 15 addresses render as plain text — so the obfuscation is per-field, not site-wide, and its absence on one page is not evidence it is absent on another.

**3. ⚠ `middlesex.ca` `/node/NNNN` links 301-redirect to the real file, and a non-following fetch returns a ~500-byte HTML stub that reads like a dead link.**
`curl -s` (no `-L`) on `/node/1434`, `/node/1435`, `/node/2365` returned **301 / 486 b, 630 b, 570 b, `content-type: text/html`** — which looks exactly like a broken link. With **`-L`** all three resolve to real PDFs: `…/sites/default/files/2024-05/RDH.pdf` (1.8 MB), `…/2024-05/Accessible TRANS Middlesex Letter.pdf` (240 KB), `…/2026-08/FamilyNewsletter-Aug2026.pdf` (339 KB). **This is a sixth variant of the misleading-status problem to add to the brief's five.** Note also that the **file path encodes the upload date** (`/files/2026-08/`), which is free currency evidence.

**4. Phase A's `middlesex.ca` "200 carrying a Page-not-found body" finding held, and I built around it rather than re-testing it.** Every County path in my findings came from `https://www.middlesex.ca/sitemap.xml` (200, **30,422 b** today vs Phase A's 30,215 b — the sitemap is live and growing), never from a guessed menu path.

**5. ⚠ A METHOD FAILURE OF MY OWN, recorded because it nearly cost the best find on my surfaces.**
My first grep of the London Police sitemap piped through `sort -u | head -40`. Sorted alphabetically, `/about/…` and `/community/…` filled all 40 lines and **`/services/autism-spectrum-disorder-registry/` was cut off below the fold.** I read the truncated output as "LPS has no registry" and spent a call on `/community/programs/persons-at-risk/` (which turned out to be a sex-trade outreach programme, not a registry) before re-running the grep unbounded and finding it.
**The general lesson: a `head -N` on a sorted URL list is a silent under-recall that presents as a clean negative.** It is the same failure mode as the brief's capped-keyword-search warning, in a shell pipeline instead of a search box. **Never cap a URL enumeration you are about to reason about negatively.**

---

## Sources loaded, with what each returned

### City of London — `london.ca`
Sitemap enumerated to **3,570 URLs** (browser UA; see tooling note 1). All pages below **HTTP 200, verified by body content quoted in the findings file**:
- `/living-london/recreation/play-your-way-fund` (214,399 b) — LICO tables, documents, six service desks, "Last modified June 02, 2026"
- `/council-policies/financial-assistance-program-activity-fees` (206,183 b) — the **governing council policy**, s.4.11 ODSP auto-eligibility, s.4.14 fund exhaustion, s.4.18 appeal, "Last modified April 09, 2024". **Reached from the sitemap; it is not prominently linked from the programme page.**
- `/application/waiving-or-reducing-fees` (218,176 b) — WORF, organisation-facing, no disability hook found
- `/living-london/building-renovating/home-repair-accessibility-funding` — Ontario Renovates, full eligibility/exclusions, "London or Middlesex County"
- `/newsroom/applications-now-open-2026-ontario-renovates-home-repair-accessibility-funding` — dated **Monday, June 15, 2026**
- `/living-london/recreation/day-camps` — inclusion criteria, three support models, 2026 week-by-week schedule
- `/accessibility` — Accessibility Specialist ext. 2425, accommodation + complaint forms, "Last modified May 20, 2026"
- `/living-london/parking/accessible-veterans-parking` — meter and lot exemptions, "Last modified July 04, 2024"
- `/living-london/community-services/senior-supports/dearness-home/adult-day-program` — "Last modified July 02, 2025"
- `/living-london/community-services/child-care-early-learning-programs/child-care-fee-subsidy-program` — therapeutic referral form, 30-day appeal, "Last modified August 05, 2026"
- `/living-london/water-environment/your-water-bill` — leak allowance + $100k fund + 2026 rate table, "Last modified August 05, 2026"
- `/living-london/roads-sidewalks-transportation/maintenance-reporting/winter-maintenance` — raw HTML inspected to confirm the Snow Angels **anchor destination**, "Last modified February 07, 2025"
- `/stoptolerhating/experienced-hate/resources-londoners-disabilities` — the City's curated list of London disability agencies, "Last modified June 11, 2025"
- `/living-london/community-services/homeless-prevention-housing/community-supports-services` (215,314 b) — housing/homelessness agency list; **read and largely rejected** (see empty results below)

### County of Middlesex — `middlesex.ca`
`sitemap.xml` (200, 30,422 b) enumerated. All below **HTTP 200, body verified**:
- `/humanservices/communitysupports` (131,376 b) — ⚠ **effectively an empty landing page**: the extracted body is navigation only, no directory content. Recorded as an empty result.
- `/community-navigator` (185,789 b) — universal, free, no eligibility test; email recovered by ROT13 decode
- `/departments/human-services/discretionary-benefits` (111,185 b) — **ODSP named**; London residents explicitly excluded; burial assistance; hygiene initiative
- `/departments/library/middlesex-family-connections` (287,821 b) — Community Connectors, 519-245-8237
- `/departments/library/middlesex-earlyon` (104,056 b) — **library-delivered EarlyON**, 0–6
- `/departments/human-services/childrens-services/middlesex-childrens-services-network` + `/mcsn-contacts` — professional network, **not family-facing**
- `/departments/long-term-care` (121,657 b) — Strathmere Lodge, **15 named staff with extensions and emails**
- `/departments/long-term-care/admissions-care` (113,591 b) — ⚠ **routes admissions to "Home and Community Care Support Services South West (HCCSS)", an organisation since renamed Ontario Health atHome**
- `/departments/long-term-care/services` (113,414 b) — dining, laundry, Lodge bus, guest meals $9
- `/news/middlesex-london-paramedic-service-expands-care-through-community-paramedicine-long-term-care` — CPLTC+, **September 9, 2024**, $500,000, Strathmere Lodge + Dearness Home
- `/node/2365` → `/sites/default/files/2026-08/FamilyNewsletter-Aug2026.pdf` — **4 pages extracted with `pypdf`**, dated **August 2026**, events through 29 Aug 2026, statement-delivery change effective 1 July 2026
- `/node/1435` → `/sites/default/files/2024-05/Accessible TRANS Middlesex Letter.pdf` — **2 pages, 5,128 chars extracted**; the full VON client letter + FAQ. **Relayed verbatim to sub-agent 1** rather than written up by me (transport is its scope)
- `/node/1434` → `/sites/default/files/2024-05/RDH.pdf` — ⚠ **1.8 MB scanned IMAGE PDF: 2 pages, exactly 1 extractable character.** `pypdf` recovers nothing. **BLOCKED — needs OCR or a browser read.** Recorded as a lead, not a find.

### Middlesex-London Paramedic Service — `mlps.ca`
- `sitemap.xml` (200, 9,788 b) enumerated. ⚠ **Result was largely EMPTY for my purposes: the site contains NO service page for community paramedicine.** Its content is news releases, annual performance reports 2014–2020, and clinical documents (BLS/ALS PCS, CTAS charts, scope of practice, ACR manual). **There is no public referral route published for community paramedicine.**

### London Police Service — `londonpolice.ca`
- ⚠ bare `londonpolice.ca/sitemap.xml` **308-redirects**; `www.londonpolice.ca/sitemap.xml` returns **200, 87,904 b, 403 URLs**
- `/services/autism-spectrum-disorder-registry/` (76,330 b) — **the best find on my surfaces**; full process, privacy answer and the counterweight sentence
- `/community/programs/persons-at-risk/` — **read and REJECTED**: a 2005 sex-trade outreach programme (Sgt. Luanne Devine, ~150 women). **No disability hook. Not in scope.** Recorded so nobody re-checks it.
- `/about/accessibility-standards/` — AODA commitment prose only; no registry, no concrete family-facing entitlement
- Full-sitemap grep for `regist|vulnerab|disab|autis|lifesaver|wander|dementia|alzheim|special.need|safe.return` across all 403 URLs returns exactly four: the ASD Registry, the **529 Garage Bike Registry**, a **Level 3 Vulnerable Sector Check** (a record-check product, not a registry), and one news post about a missing vulnerable person. **No Project Lifesaver, no general vulnerable-person registry.**

### Third-party
- `https://familyinfo.ca/en/86/Middlesex_Family_Connections/` (200, 23,129 b) — the County Library's services portal; category list captured. Treated per the brief as **STRONG for existence/catchment, WEAK for currency**.
- `https://snowangelscanada.ca/` — **not loaded**; identified only as the destination of the City's snow-help anchor, extracted from raw HTML.
- `https://www.coplogic.ca/dors/startreport/115589600/116825601` — the ASD Registry form host; **not loaded**, flagged for a verifier.

### Repo
- `data/programs.csv` (509 lines) and `data/local_resources.csv` (245 lines) grepped for: london · middlesex · VON · "Four Counties" · Cheshire · Hutton · "Dale Brain" · Strathroy · Voyago · "Play Your Way" · "Snow Angel" · Paramedic · Strathmere · renovates · dearness · "Community Living London" · AboutFace · ATN · "Independent Living" · healthline · registry · discretionary · inclusion.
- `git log --oneline -1 -- data/programs.csv` → **`4e8bb65` "York accessible parking: grain closed across all nine municipalities, roll-up shipped"** — the timestamp guard, run before I made any claim about what the repo does or does not carry.

---

## ⚠ A CORRECTION TO MY OWN EARLIER CLAIM, quoting both sides

I wrote into the findings file that Ontario Renovates was **"not carried — `grep -i 'renovates'` returns nothing."** **That was wrong and I caught it by running the grep I had asserted.** The actual result is **6 hits**: `prog_hamilton_ontario_renovates_pwd`, `prog_peel_renovates`, `prog_simcoe_ontario_renovates`, `prog_york_home_repair_program`, plus a mention inside `loc_county_simcoe_social`. The correct finding is not "not carried" but **"carried three times over as one row per service manager, and never for London/Middlesex"** — which is far more useful to a verifier, because it fixes the row shape. **I patched the findings file rather than leaving the wrong line in.** Recorded here because the brief is explicit that an unverified negative claim about the repo is a defect class, and I produced one.

---

## Empty and negative results (recorded, per the brief)

- `middlesex.ca/humanservices/communitysupports` — **empty of content.** A 131 KB page whose extracted body is navigation only. Phase A described this as a "Community Supports directory listing County Connect as the only transportation"; **what I loaded has no directory in it at all.** Either the directory is JS-rendered, or it lives on a child path, or it has been emptied. **Unresolved — flagged rather than smoothed over.**
- `mlps.ca` — no community paramedicine service page (above).
- `london.ca` — no snow-assistance page, no s.319 tax relief/deferral page, no application form, no by-law (both written up as verified absences with their grain).
- `londonpolice.ca` — no general vulnerable-person registry (only the ASD-specific one).
- `london.ca/living-london/community-services/homeless-prevention-housing/community-supports-services` — read in full and **mostly rejected**: Unity Project, Housing Stability Bank (Salvation Army Centre of Hope — rental arrears / emergency utility costs), Youth Opportunities Unlimited, Northwest London Resource Centre and Glen Cairn Neighbourhood Resource Centre all describe **financial hardship / housing instability with no disability hook in the eligibility prose**. Per the inclusion rule these are **generic low-income = routing knowledge, not rows.** The one partial exception is **Regional HIV/AIDS Connection** (HIV, hepatitis C, harm reduction, and the **John Gordon Home** transitional housing "for people living with HIV or HCV") — a health-condition hook, serving *"London and surrounding counties"*. **Handed over as a cross-modality lead, not written up.**
- `london.ca/application/waiving-or-reducing-fees` — loaded, **no disability hook found**; left as LOW confidence.
- Middlesex Children's Services Network — loaded, **deliberately NOT written up as a family-facing service.**

## I did NOT run out of search
**My own WebSearch count: 0.** Every source on my three surfaces was reached by **direct URL probing and `sitemap.xml` enumeration**, exactly as the brief advises — four sitemaps (london.ca 3,570 URLs · middlesex.ca 30,422 b · mlps.ca 9,788 b · londonpolice.ca 403 URLs) did all the work. The namesake hazard ("append Ontario to every search") therefore never bit me, because I did not search. Sub-agent search counts are declared with each sub-agent below.

## My own tool-call count
Approximately **45 tool calls** as lead, over roughly one hour: ~30 Bash calls (curl/python fetches, sitemap enumerations, PDF extraction, repo greps, file writes), 2 file reads, 2 sub-agent spawns, 3 SendMessage relays, 1 ToolSearch, and 4 commits.
