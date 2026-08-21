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

---

## ⚠ A SECOND METHOD FAILURE OF MY OWN — the accordion trap, and I walked into it

I recorded `middlesex.ca/humanservices/communitysupports` in the section above as **"effectively an empty landing page — the extracted body is navigation only, no directory content"**, and I flagged Phase A's description of it as possibly wrong.

**I was the one who was wrong.** The page is a **20,206-character directory held in seventeen collapsed `<details>` accordions**. My extractor had the content the whole time; I judged the page by reading its head and its tail and never read the middle. Going back to the raw HTML recovered the entire directory — including the **Transportation section that confirms Phase A's headline claim**, and **INsite**, a free weekly walk-in mental-health clinic running in five Middlesex towns that appears nowhere else in this sweep.

This is precisely the measured trap the brief warns about — *"a competent fetch-only agent wrote that a town had no recreation fee-assistance program while the program sat in a collapsed JavaScript accordion on another page"* — and the fact that I hit it **after quoting that warning approvingly** is the useful part. **Two rules for the next agent:**
1. **Never conclude "empty page" from a `head`/`tail` of extracted text.** Check the character count first: a 131 KB page yielding 27 KB of text is not empty, whatever its first and last twenty lines say.
2. **`<details>`/`<summary>` accordions ARE in the DOM and DO extract** — the failure was mine, not the tool's. Grep the extracted text for `<summary>` boundaries rather than eyeballing it. I now convert `<summary>` to a visible `=== SECTION:` marker before reading, which makes the structure obvious.

The findings file has been corrected; the earlier "empty result" line is left in place above **with this correction attached**, rather than quietly deleted, because the failure is the useful record.

## ⚠ INDEPENDENT CONFIRMATION of the `london.ca` User-Agent correction

My tooling note 1 above is no longer a single measurement. **Sub-agent 1 reached the same conclusion independently**, without being told my result — it reported: *"london.ca 403s are **UA-triggered, not transient**. Default-UA curl 403'd with a 17-byte body three times running with pauses on two paths; a browser User-Agent returned 200/38,334 B on the first try. Retrying does not help; changing the UA does."*

So the correction to Phase A now rests on **two independent measurements, on different paths, with matched positives** — mine (15 controlled negatives across 4 URLs with 6-second pauses, then 200/365,214 b and 200/298,765 b with a Chrome UA) and the sub-agent's (3 negatives on 2 paths, then 200/38,334 b). **This is the fifth rule derived for this host and the first one with a controlled negative behind it. It should replace the "retry" advice in the runbook.**

---

## SUB-AGENTS — both declared

**Both were spawned on OPUS, named explicitly on the spawn** (an unstated model is inherited and silently invalidates the arm). **Both were one level deep and neither was permitted to spawn children.** Two is the brief's cap and I did not exceed it. ⚠ **A process note:** my two spawns were issued in a single parallel block and **the second was rejected with "Concurrent subagent limit reached… Do not retry."** The limit was not actually exhausted — it was a race between two spawns in the same message. I did other work and re-issued the second spawn alone a few minutes later, and it launched normally. **A parallel double-spawn can spuriously fail; issue the second separately or verify it launched.**

### Sub-agent 1 — TRANSPORTATION layer (Opus). COMPLETE.
*What I asked:* the whole transportation layer to operational depth — LTC Specialized/paratransit (eligibility, form structure, fares, support-person rule, booking, appeals, shuttles), LTC Community Bus 51–56, LTC conventional fares, the City's Income Related Transit Pass and its London-residency gate; Middlesex County Connect (fares, concessions, per-route wheelchair accessibility, booking, the Library Bus Pass Loan Program); and **the highest-value item — the volunteer-driver and community-transportation answer for the four municipalities with no route at all** (VON Middlesex-Elgin, Four Counties, the London Middlesex CSS Network front door), per municipality, with eligibility, cost and booking; plus the two stale municipal transit pages advertising the withdrawn HSAT Route 4/Route 2 Lucan stop.

*Three mid-task relays I sent it* (each because I turned the lead up on a surface it was not sweeping): (1) a County news item announcing **County Connect system-wide service improvements effective 17 August 2026 — four days before this sweep** — with the instruction to reconcile the route table against it before writing anything, plus ~12 other County transit paths and the correction that **Strathroy-Caradoc has its own police service, not OPP**; (2) **the full extracted text of VON's own client letter and FAQ**, a PDF I had already pulled off the County's LTC page (`/node/1435` → `…/2024-05/Accessible TRANS Middlesex Letter.pdf`), with the note that it contains **no eligibility prose and no catchment list**, so the catchment question remained open; (3) the **three-route vs four-route discrepancy** between the County's own Community Supports directory and Phase A's table.

*What came back:* **~60 tool calls, 8 WebSearch calls, did not run out of search.** A 98 KB file at `findings/01_municipal_sub_transport.md`, sectioned A–F plus a hunt record. **9 HIGH-confidence finds, 3 MEDIUM, 1 lead, 12 private operators ruled out of scope one line each, 5 verified absences.** Its three most valuable results:
1. **The four un-served municipalities have an answer and it is one phone number** — CSS Network Central Intake **519-673-6617**, *"no referral required… client residence and services needed will determine which agency delivers service"*, eligibility *"Adults 55 years and older **and/or adults under 55 with a disability**, dementia, acquired brain injury or palliative * **supports are also available for caregivers**"*, with 19 member agencies including VON, Four Counties, BGC London and Meals on Wheels London. **One call reaches the whole layer without the family knowing which township maps to which charity.**
2. **A second VON transport office nobody had named** — **VON Middlesex-Dorchester, 2066 Dorchester Rd, 519-268-7028**, covering *"Dorchester, London, Thorndale and surrounding areas"* — so **Thames Centre families should call Dorchester, not Strathroy.** Plus **Meals on Wheels London "Wheels for Wellness"** with an explicit *"18 or older with a disability"* door and income-graded $19/$22/$26 fares — **but it excludes wheelchair users outright and stops at the London city limit.**
3. **County Connect changed system-wide on 2026-08-17 and three of the County's own live pages are now stale and contradict each other.** `/fares-passes` is authoritative; `/fares`, `/county-connects-faq` and `/schedules` are wrong. **Route 4 is current** (now distance-based $5–$20, 3 weekend round trips) and Route 3 gained a Victoria Hospital stop. **Routes and municipalities did NOT change — the four-municipality gap was re-tested and stands.**

*Corrections it made to the brief I gave it:* Route 4 **is** wheelchair accessible (the R1/R2 qualifier attaches to the **bike rack** only, not accessibility) · the $120 pass is real but **Blaise-app-only and Routes 1–3 only** · the Community Bus is **not bookable** and 519-451-1347 is general Customer Service · the LTC Specialized form is **Parts B+C applicant, D health professional** (the web page itself is wrong) · VON's coordinator is now **Kelly Noakes ext. 6410**, not Liz Dupuis · the anaesthetic penalty is **being stranded at the hospital**, not a refused booking.

*What it could not settle:* the exact Strathroy→London Route 4 fare (**published only as an image**) · **whether VON or Four Counties will actually serve Adelaide-Metcalfe, North Middlesex, Southwest Middlesex or Newbury** — neither names them, both have language broad enough to include them, and it says this **needs a phone call** · Dial-A-Daughter's charity-vs-business status. It was explicit that hospital-based volunteer driver programmes, Red Cross and church/legion schemes were **unsearched, and therefore NOT recorded as absences** — the right call.

### Sub-agent 2 — THE EIGHT MIDDLESEX MUNICIPALITIES (Opus). Status recorded below.
*What I asked:* all eight lower-tier municipalities swept **separately on their own sites**, organised by municipality with all eight present even where the section is an absence — recreation fee assistance (confirming Middlesex Centre, Strathroy-Caradoc and Southwest Middlesex first-party with amounts, and **settling the Strathroy-Caradoc 50%-vs-75% contradiction** if possible), the **s.319 property-tax by-law tier question** (County by-law or Middlesex Centre by-law — which changes the answer for seven municipalities), snow/windrow assistance, adapted and inclusive recreation, camp subsidy and camp inclusion, accessible parking beyond the provincial permit, water/utility relief, home-accessibility and CIP accessibility grants, and any municipal/fire/OPP vulnerable-person or special-needs registry — plus the **2022-2027 Middlesex County Joint Accessibility Multi-Year Plan** lead, which could cover eight towns in one finding. With **explicit instruction not to thin Newbury for its size.**

*Two mid-task relays I sent it:* (1) a **correction to my own brief** — I had told it the OPP polices all eight, and **Strathroy-Caradoc has its own municipal police service**, so the registry body differs and policing should be verified per municipality rather than assumed; plus the real sitemap-sourced County accessibility paths, including the Accessibility Advisory Committee **Terms of Reference** (note the typo `accessiblity` is in the genuine URL) as the document most likely to enumerate which municipalities are party to the joint plan. (2) The framing fact that **the City of London runs a s.319 deferral programme that appears nowhere on its own 3,570-URL website** — so in this area "not on the website" demonstrably does not mean "does not exist", which raises the value of its council-minutes leg and supports a "phone your office and ask" answer over a "you don't have this" answer.

*What came back:* **COMPLETE. ~85 tool calls, 5 WebSearch calls, did not run out of search** (its cap was ~35; it led with sitemap and nav enumeration and spent search only on five disambiguation queries, **every one appended with "Ontario"**, with no namesake contamination reaching a finding). A **116 KB / 1,475-line file** at `findings/01_municipal_sub_eight.md`, organised by municipality with **all eight present**, plus 7 cross-cutting sections and a full hunt record. **14 HIGH-confidence finds, 3 MEDIUM, 2 LOW, 8 verified absences, and 12 results deliberately labelled the weaker "not published" rather than "verified absent."**

*Its three most valuable results:*
1. **The joint accessibility plan lead paid off, and bigger than I framed it.** The **Middlesex County and Local Municipal Partners Joint Multi-Year Accessibility Plan 2022–2027** names **all eight** as Local Municipal Partners **with a section each — Newbury on p.52** — settling the party-list question outright. It also found the **2025 Joint Annual Status Report dated 20 November 2025**, which re-confirms the party list with office addresses and enumerates what each town actually built. And it moved the **support-person admission-fee waiver from 3-of-8 to 7-of-8 published first-party** — because **three of those seven publish it only inside linked policy PDFs, one of them a by-law.** Opening the linked documents, rather than reading the pages, is what found them.
2. ⚠ **It REFUTED a claim in the brief I gave it: Adelaide-Metcalfe also publishes the s.319 "Seniors and Disability Tax Assistance" programme — so TWO of the eight publish it, not one — and it does so on a page its own `sitemap.xml` OMITS.** Combined with my london.ca finding, **that is the second confirmed case in this area of a real programme invisible to a sitemap sweep.**
3. **It found Southwest Middlesex's missing percentage** — *"generally covers **50%** … to a maximum subsidy of **$300.00 per child or $900.00 per family per year**"*, with an office-use line *"Play it Forward Amount (up to 35% of basketball, soccer and hockey)"*.

*The two questions I asked it to settle:*
- **The Strathroy-Caradoc 50%-vs-75% rate — materially advanced, honestly NOT declared settled.** The Southwest Middlesex form shows the structure that reconciles the numbers: **these are two STACKABLE streams**, "Can I Play, Too?" being the ~50% base and "Play It Forward" topping it up to a 75% ceiling capped at $500/child and $1,000/family. **But no dated Strathroy artifact states a current combined rate, and the Jan-2020 PDF — though older than the web page — is still the only form the municipality hands out.** It declined to assert a single number. **That is the right call and it is what the brief asks for.**
- **The s.319 by-law tier question — NOT settled, but the evidence now leans COUNTY.** It enumerated Middlesex Centre's **complete** by-law index and found only Tax Rate By-law 2025-100 and Interim Tax Levy By-law 2025-092 — **no relief or deferral by-law at all.** *"A municipality that publishes the programme but holds no by-law for it is administering someone else's by-law."* It was blocked from proving it: `middlesex.ca/laws` **404** (genuine "Page not found" body), `/by-laws` **403**, `/departments/legislative-services/by-laws` **404**, and the escribe meetings host **refused connection**. The County's own treasury property-tax page loads (200, 22,279 b) with **zero** relief content. **It wrote the operational answer explicitly — "phone your office and ask for the treasurer or tax clerk, and say 'Seniors and Disability Tax Assistance' and mention ODSP" — rather than "you don't have this", citing my London deferral finding as the warrant.**

*Corrections it made to the brief I gave it, all worth carrying:* only-Middlesex-Centre-publishes-s.319 is **wrong (two do)** · Middlesex Centre's $300 credit is **per eligible household member, not per household** · Southwest Middlesex's sitemap is **689 URLs, not ~200** · `strathroy-caradoc.ca/sitemap.xml` returns **300 at the apex domain** so the `www` host must be used · **`adelaidemetcalfe.on.ca/sitemap.xml` is INCOMPLETE — it omits the entire `/services/*` tree**, which is where the tax page carrying the s.319 programme lives.

*⚠ Its most important open gap, which I endorse:* **North Middlesex's and Lucan Biddulph's Community Guides were identified and not read** (the North Middlesex guide page renders with no body; the Lucan guide is a 2023 PDF on the County origin). **A community guide is exactly where an unpublished fee-assistance line hides**, and it named this as the biggest remaining hole in its own sweep. Also open: North Middlesex camps · the two "Middlesex County – Accessible Playground" documents · water/utility hardship on 7 of 8 · whether Adelaide-Metcalfe's tax item is s.319 or the MPAC exemption · the policing body for 6 of 8.

*⚠ And one area-wide negative it was careful about:* **no vulnerable-person or special-needs registry was found anywhere across the eight**, but it labelled that **"NOT PUBLISHED / NOT FOUND — explicitly not 'verified absent'"**, which is the correct weaker claim. **The only registry in the whole service area is the City of London Police ASD Registry on my surface.**

*On Newbury specifically, which the task singled out:* it did **not** thin the village. It enumerated 25 real paths from the Wix bundle after **every sitemap variant failed** (`/sitemap.xml` 404, `/pages-sitemap.xml` 404, `/blog-posts-sitemap.xml` 404, `/sitemap-index.xml` 400, `robots.txt` 200 naming no sitemap), and when Newbury's by-law PDFs turned out to be **scanned images with no extractable text** (7 characters across 8 pages), it **split them page-by-page with `pypdf`, rendered each page to JPEG with `sips`, and read them as images** — independently arriving at the same scanned-PDF workaround I used for the dental-hygiene document. That produced a genuine **by-law-grain verified absence** on accessible parking (§4(viii), §5 and a §3(v) winter overnight ban **with no disability exemption**) and on discretionary fee waivers, plus the **Newbury Services Office**, which offers *"assistance filling out money orders, cheques and applications"* — **form-filling help in a village of 439, and the closest thing to a local navigator that municipality has.**

---

## ⚠ TOOLING FACT 6 — a scanned image PDF on a municipal site can be read with NOTHING INSTALLED, on macOS

The brief covers PDFs that `pypdf` can extract. It does not cover the case that blocked me: **a scanned image PDF, where `pypdf` reports 2 pages and exactly 1 extractable character**, and every text-extraction route returns nothing. `tesseract`, `ocrmypdf` and `pytesseract` are all **absent** on this machine, and installing them was not appropriate.

**macOS ships the Vision framework, and it is reachable from a 13-line Swift script with no dependencies:**
```
sips -s format png --out page1.png file.pdf        # renders page 1 only
swift ocr.swift page1.png                          # VNRecognizeTextRequest, .accurate
```
```swift
import Vision
import AppKit
import Foundation
let args = CommandLine.arguments
guard args.count > 1, let img = NSImage(contentsOfFile: args[1]),
      let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { print("NOIMG"); exit(1) }
let req = VNRecognizeTextRequest { r, _ in
  guard let obs = r.results as? [VNRecognizedTextObservation] else { return }
  for o in obs { if let t = o.topCandidates(1).first { print(t.string) } }
}
req.recognitionLevel = .accurate
req.usesLanguageCorrection = true
try? VNImageRequestHandler(cgImage: cg, options: [:]).perform([req])
```
Two gotchas that cost me a call each:
- **`import Vision, AppKit, Foundation` on one line does not compile in Swift** — each import needs its own line.
- **`sips` renders only page 1 of a multi-page PDF.** For later pages, split first with `pypdf` (`PdfWriter().add_page(reader.pages[1])`) and run `sips` on the one-page file. **Page 2 is where the answer was** — page 1 was an unsigned marketing letter and **page 2's consent form carried the business's actual name**.
- `timeout` is not present on macOS by default (`command not found`); use the Bash tool's own timeout parameter instead.

**Result:** this turned the single blocked artifact on my surfaces into a full finding — and **overturned my own inference about it.** I had reasoned that because the County links it as "Dental Hygiene" immediately beside VON's transportation letter, both filed in the same month, it was *"a **VON** dental hygiene service."* **It is not VON.** It is **CMS Dental Hygiene Services**, an independent Registered Dental Hygienist in private practice. **The adjacency was the whole basis of the inference and the inference was wrong** — a clean illustration of why the brief insists a page that exists is not evidence of what it contains. It survived only because I recorded it as a LEAD with "I could not read it and I am not guessing at its contents" rather than writing the plausible version.

## Updated counts
- **My own WebSearch count: still 0.** Everything on my three surfaces came from direct URL probing, four sitemap enumerations, PDF extraction and OCR.
- **My own tool-call count: approximately 60** (up from the ~45 recorded above, after the accordion re-read, the County directory extraction, the OCR work and the corrections).
- **Whole-tree WebSearch: 8 (sub-agent 1) + sub-agent 2's count as declared in its own file + 0 (me).** **No agent in this tree ran out of search.**
