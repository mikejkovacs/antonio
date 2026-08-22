# Durham W1 pass 2 — thin-axes drill: HUNT RECORD

**Agent:** `15_pass2_thin_axes`, model `claude-opus-5`. Started 2026-08-21.
**Status:** IN PROGRESS — written before research per the write-early rule.
**Output file:** `notes/w1_pool/durham/findings/15_pass2_thin_axes.md`

## Ran out of search?
TBD — will be stated explicitly at the end.

---

## ⭐⭐⭐ THE HEADLINE FINDING, FOUND IN THE FIRST TEN MINUTES: five of my nine "thin" axes are not thin. They are INVISIBLE.

`notes/w1_pool/durham/findings/08_axes_sub_stigma2.md` is **46,665 bytes** of finished, evidenced
candidate work covering **exactly five of my nine axes** — sexuality, justice, DTC/RDSP,
food-security and service-dogs. It contributed **ZERO rows** to `durham_pool_v2.csv`.

```
$ grep -c 'stigma2' notes/w1_pool/durham/durham_pool_v2.csv
0
```

**Mechanism, confirmed from the parser source.** `scripts/w1_extract_pool_candidates.py`,
`parse_blocks()`:

```python
parts = re.split(r'^#{3,4}\s+', text, flags=re.M)[1:]
```

It matches `###` and `####`. **`08_axes_sub_stigma2.md` writes every one of its candidate blocks at
`##`.** Its field lines are perfectly formatted; its headings are one hash too shallow. The file is
well-formed to a human reader and structurally invisible to the register.

So the pass-2 brief's own diagnosis — "pass 1 searched for it the way an index describes it and
walked past it" — is not what happened in Durham on these five axes. **Pass 1 found the things.
The register never saw them.** This is the same defect class as the append that dropped 42 of 55
blocks, arriving by a different route (heading depth rather than a lost append).

**What that means for my pass, and I am changing my plan because of it:** the highest-value work
available to me is not re-searching those five axes from zero. It is to **re-verify the recovered
blocks first-party and re-emit them at `###`** so they enter the register, then spend the remaining
budget on the axes that genuinely were never worked. Copying without re-verifying would make me a
transcription step; every block I re-emit below carries URLs I loaded myself, this session, and I
mark any claim I could not re-confirm.

### Second, smaller instance of the same class, same area
`08_axes_sub_franco.md` is a **six-axis** task (francophone · EarlyON specialized developmental
streams · condition associations · **home-delivered meals** · volunteer transport · adapted sport).
The file is 190 lines and **stops dead at the end of axis 1**; its hunt record's last line is
`- (initialising)`. That agent was killed mid-run. **Axes 2–6 of that task were never worked at
all** — which is precisely why `earlyon-dev` and `meals`, two of my targets, read as zero. Those
two ARE genuine blind spots. The five stigma2 axes are not.

---

## Log (append-only)

### AXIS 1 — earlyon-dev. **BLIND SPOT, now closed. 3 candidates.**
- `durham.ca/en/living-here/earlyon-child-and-family-centres.aspx` **LOADED-OK (200, 25,592 b)**.
  ⚠ **Instrument correction for the shared brief:** other Durham finders recorded the `/en/….aspx`
  pattern as the DEAD old-site pattern. On this page the reverse is true — the `.aspx` URL serves
  the full live page and the *new*-pattern `durham.ca/living-here/earlyon-child-and-family-centres/`
  returns the 404 body. **Durham runs both patterns and neither is reliably the live one; probe
  both.**
- `durham.ca/media/2gvfod4j/program-descriptions-2023.pdf` **LOADED-OK (200, 181,851 b, 3 pp)** —
  the Region's full EarlyON programme catalogue. This is the Drupal/CMS **document layer** the
  shared brief keeps flagging: the two disability-specific streams (**Special Connections**,
  **Connections café**) exist ONLY in this PDF, nowhere in any HTML page on `durham.ca`. A sitemap
  sweep, a site search and every index would all miss them. ⚠ Its `/ModDate` is **2023-06-02** —
  strong for programme wording, useless for currency, so I went and got currency separately.
- ⭐ **NEW INSTRUMENT, province-wide, zero WebSearch cost: KEyON is an Angular SPA with an open REST
  API.** `keyon.ca/calendar` is a 9 KB JS shell; `main.27b5e342c415641e.js` names the endpoints.
  Anonymous and unauthenticated:
  · `GET /api/regions/getregiondropdown` → **28 Ontario regions** (`regionId 79 = Durham Region`)
  · `GET /api/site/getsitesformap` → **325 EarlyON sites province-wide** with id, region, lat/long,
    postal code, phone and bilingual name/address — **12 of them in Durham**
  · `GET /api/program/calendar-programs?selectedSite=<id>&username=&start=<d>&end=<d>` → every dated
    event with its **full description HTML**, capacity, participants, cancelled flag.
  A bare `/api/program/calendar-programs` 500s (params required) — **a 500 here means "real endpoint,
  wrong call", not "no endpoint"**. Pulled all 12 Durham sites twice (803 events for Aug–Oct 2026;
  1,007 for Sep 2025–Jun 2027 — note the wider window returned barely more, so **the endpoint
  appears to cap; do not read either number as an enumeration**).
  **This resolves EarlyON currency for every Ontario area the project will ever onboard.**
- The 12 Durham EarlyON sites, from the API: North Oshawa (1205 Simcoe St N) · Central Oshawa
  (425 Wilson Rd N) · South Oshawa (155 Gibb St) · Pickering (1911 Dixie Rd) · Whitby (250 Michael
  Blvd) · Ajax (75 Centennial Rd) · Scugog (494 Queen St, Port Perry) · Courtice (600 Townline Rd S)
  · Bowmanville (600 Townline Rd S) · Newcastle (20 King Ave W) · Brock (91 Elliot St, Cannington) ·
  Uxbridge (64 Victoria Dr). **Two operators only:** YMCA Family Support and Enrichment Programs
  (Pickering/Ajax/Whitby/Oshawa/Port Perry/Clarington) and Durham Farm and Rural Family Resource
  (Uxbridge, Brock-Beaverton, Cannington, Sunderland).
- **Special Connections** confirmed live in **four** municipalities (Ajax, Oshawa, Whitby, Scugog)
  with events dated **2026-08-06 / 08-20 / 08-27**. **Connections café** is published in the
  catalogue but I found **no scheduled instance** — recorded as unscheduled, not as absent.
- `grandviewkids.ca` WP REST (`wp-json/wp/v2/pages?search=speech`, `wp-json/wp/v2/search?search=
  preschool+speech`) **LOADED-OK** — zero search cost. **Resolved a question pass 1 left open:**
  `02_211index_smartstart_subagent.md` scanned 183 index records over three tokens for the
  MCCSS-named *"Durham Preschool Speech and Language program"* and concluded **"NOT IN THE INDEX"**.
  It is not an agency at all — it is a **named programme inside Grandview Kids**, which is the
  **lead agency for preschool speech and language in Durham Region** in its own words. An
  agency-name search could never have found it.

### AXIS 2 — meals. **BLIND SPOT, now closed. 1 candidate + a bounded absence.**
- `communitycaredurham.on.ca` **403s to `curl` (Cloudflare)** → read via `r.jina.ai` (22,534 b).
  ⚠ **But `/wp-content/uploads/…pdf` serves cleanly to plain `curl`** — the WAF filters the HTML
  routes, not the uploads directory. Worth carrying: the dated fact sheet that answered the axis
  was reachable when the page was not.
- **The answer to the axis question is in the PDF and not on the web page.** The web page never
  states a population; the fact sheet's population line reads **"Meals on Wheels — Seniors and
  Adults (16 +)"**, and it carries **"Brock Township delivers hot meals on Wednesdays only."**
  Neither fact is anywhere in the HTML.
- ⚠ **NAMESAKE TRAP, hit live, exactly as the shared brief warns.** A search for Durham meals
  returns **`mowdurham.org` — "Meals on Wheels of Durham"** at the top. **That is Durham, North
  Carolina.** The brief lists Durham among the poisoned names; this is the concrete instance.
- **Bounded absence — a SECOND non-commercial home-delivered-meals provider.** Grain: the Central
  East Healthline's *Meal Delivery Services* leaf for both Durham slugs (read via
  `caregiverexchange.ca/Services/List/10107/…`, LOADED-OK, which is the healthline's own data on a
  different skin). **Durham North East:** CCD Clarington · CCD Scugog · CCD Uxbridge · Heart To Home
  Meals. **Durham West:** CCD Ajax and Pickering · CCD Oshawa · CCD Whitby Hub · Shirley's Baked
  Goods. **Every non-commercial record is Community Care Durham.** Heart To Home and Shirley's are
  private businesses — out of scope by the brief. So: **one charitable home-delivered-meals provider
  serves all eight municipalities, and it is not seniors-only.** ⚠ Absence weakened in the usual
  way: a closed-door meal service inside a disability agency would carry its hook in eligibility
  prose only. `08_axes_sub_stigma2.md` already found exactly that shape on the food axis (DMHS runs
  a meal program; ACDR and CMHA run client-only food banks).

### AXIS 3 — sexuality (⚠ stigmatised class). **NOT thin — invisible. 1 candidate + 1 defect note.**
- The candidate (LRCSS S.A.F.E. Hub) was already found by `08_axes_sub_stigma2.md`. I re-verified
  it first-party today: `lrcss.com/safe-sexuality` **200, 93,876 b** and `lrcss.com/sitemap.xml`
  **200, 62,340 b, 1,007 URLs**, which enumerates the whole nine-page service line. The main-line
  phone on the hub page footer is **905-666-9688 / lrcss@lrcss.com** — *different* from the
  programme-page contact pass 1 recorded (343-227-6822 / adultgroups@lrcss.com). **Carry both.**
- **THE MANDATORY OWN-SITE LEG OF THE PROVIDER SET — run by me today, this is the part that makes
  the "LRCSS is the only one" statement a finding rather than a guess.** Domain probes
  (`curl --compressed`, real title read):
  `communitylivingoc.ca` **200** "Community Living OC" · `cldn.ca` **200** "Community Living Durham
  North" · `clapw.org` **200** (redirects to `cl-apw.org`) · `durhamfamilyresources.org` **200**
  "Durham Farm & Family Resources" · `abilitiescentre.org` **200** · `durhamchc.ca` **200** ·
  `dafrs.com` **403 Cloudflare "Just a moment..."** · `communitylivingajaxpickeringwhitby.ca`,
  `participationhousedurham.com`, `phpdurham.ca`, `preciousminds.ca`, `karis.ca` all **000**
  (wrong guessed domains).
  Then the **sitemap sweep**, filtered for `sex|relationship|dating|puberty|consent|intimacy|abuse`:
  · `clapw.org/sitemap.xml` **200, 50 URLs** — full page inventory read; **nothing on the axis**
    (its closest pages are `heros-self-advocates-group`, `individual-transition-planning`).
  · `communitylivingoc.ca/sitemap.xml` **200**, a WP sitemap index (8 children) — **no hits**.
  · `durhamfamilyresources.org/sitemap.xml` **200, 28 URLs** — **no hits**.
  · `cldn.ca/sitemap.xml` **404** (a real 404 page, "Community Living Durham North - 404") ·
    `abilitiescentre.org/sitemap.xml` **404** (ASP.NET site, no sitemap) ·
    `durhamchc.ca/sitemap.xml` **404** and the site carries `<meta name='robots'
    content='noindex, follow'>` — **enumerate those three by WP REST, not by sitemap.**
- **Conclusion for the axis:** across the Durham developmental-disability provider set, **LRCSS is
  the only body publishing sexuality/relationships programming.** ⚠ **Three providers are UNREAD:
  DAFRS (Cloudflare-blocked), Community Living Durham North and Abilities Centre (no sitemap; I did
  not spend the budget on a WP-REST leg for them).** So this is a **bounded** statement, not a
  region-wide verified absence, and I am saying so rather than rounding up.
- ⚠ The stigmatised-class under-recall was re-measured in this area by pass 1 and I did not
  re-run it: Central East Healthline node **10455 LGBTQ+ returns ZERO Durham-addressed records**
  in both region slugs (22 records, all Toronto/Ottawa) while **Pflag Durham Region** has met
  monthly in Oshawa since 2003 (`pflagdurhamregion.com`, **re-probed by me today: 200, 40,543 b,
  title "Pflag Durham Region"**) and **Durham Alliance Outreach** runs a 2SLGBTQI food bank in
  Oshawa. **Two independent refutations of one index null, in one area.**

### AXIS 4 — dtc/rdsp. **INVISIBLE, not thin. 1 candidate + 1 verified absence + 1 coverage gap.**
- `durham.ca/living-here/living-with-low-income/disability-tax-credits-and-benefits/`
  **LOADED-OK re-read today (200, 141,744 b)** — the decisive quote and the seven out-of-province
  navigator organisations re-read verbatim from the served body.
- `durham.ca/living-here/living-with-low-income/id-and-benefits-access-hubs/` **LOADED-OK (200,
  160,194 b)** — Umbraco renders accordions server-side, so the full services-by-hub table is in
  the HTML.
- `dafrs.com` **re-probed today: 403, 5,463 b, title "Just a moment..."** — the one hole in the
  provider-set leg is still open. It needs a real browser and it is the only reason this absence is
  medium-high rather than high.

### AXIS 5 — service-dogs. **INVISIBLE, not thin. 1 candidate (improved) + 1 verified absence + 2 flags.**
- ⭐ **Closed a URL pass 1 left open.** `dogguides.com/programs/` and `/our-programs/` both **404**
  (confirmed by me). The live page is **`dogguides.com/get-a-dog-guide/` (200, 44,428 b)** — found
  off the homepage link set, not by search. It carries all seven programmes with **first-party age
  gates**, which is how I caught the correction below.
- ⚠ **CORRECTION, both sides quoted.** Pass 1 recorded *"Seizure Response 10+"* from a search leg.
  The organisation's own current page says **"Canadians (14 years or older) diagnosed with
  intractable epilepsy."** Also first-party and new: Hearing **16+**, Service **14+**, Diabetes
  Alert **14+**, Canine Vision **14+**, Autism Assistance **3–12**.

### AXIS 6 — military/MFRC. **NOT an absence — Durham is inside a named catchment. 2 candidates + 1 verified absence.**
- ⚠ **A REGISTER-SUPPRESSION FINDING, not a search finding.** `08_axes.md` §17 found the Toronto
  MFRC and wrote it at `### E1.` — a heading depth the parser DOES read — and it still contributed
  **zero rows**. Only 6 of that file's 34 `###` headings reached the register; the rest were dropped
  by `already_present()`'s generic-token matching. **So Durham has TWO independent invisibility
  mechanisms in play — `##` heading depth in `08_axes_sub_stigma2.md`, and matcher over-suppression
  in `08_axes.md` — and they are different bugs.**
- `cfmws.ca/toronto/welcome-to-toronto/about-the-greater-toronto-area` **LOADED-OK (200, 35,263 b)**
  — the Durham sentence and the CAF-unit list (**The Ontario Regiment (33 CBG)**, Oshawa) re-read
  first-party today. ⚠ **Five obvious paths 404 first:** `/toronto/about`, `/toronto/about-us`,
  `/toronto/contact-us`, `/toronto/our-community`, `/toronto/who-we-are`.
- `supportourtroops.ca/Get-Support/Special-Needs-Grant` **LOADED-OK (200, 28,464 b)** — the
  **FY2026-27 windows (15 Jun–3 Jul 2026 · 15 Oct–5 Nov 2026 · 15 Feb–5 Mar 2027)**, the $1,500 /
  $1,000 split, the no-pre-approval rule and the donation-funded cap all re-read today.
- ⚠ **Path/name mismatch to carry:** the URL still says `Special-Needs-Grant`; the programme is
  named *National Child and Youth Disability Reimbursement Program*. Findable by neither alone.

### AXIS 7 — francophone. **2 candidates; one of them is a real Durham SERVICE the pool only had as a name.**
- `08_axes_sub_franco.md` did outstanding legal work (full enumeration of O. Reg. 272/25 and
  O. Reg. 398/93) and correctly identified **Centres d'Accueil Héritage** as FLSA-designated
  (item 63) with an Oshawa site and **0 grep hits** — but wrote **no candidate block** for it.
  I went to CAH's own site: `caheritage.org/service-de-jour-sdj` **LOADED-OK (200, 40,792 b)**,
  `caheritage.org/services-aux-aidants/` **LOADED-OK (200, 41,150 b)**, `caheritage.org/`
  **LOADED-OK (200, 252,381 b)**. **The Oshawa service, its address, its Tue–Thu hours, its $17/day
  fee with income subsidy, its transport and its intake extension were nowhere in the pool.**
  ⚠ `centredaccueilheritage.ca` **does not resolve (000)** — `caheritage.org` is the live domain.
- ⚠ **The contrast worth carrying:** the pass-1 francophone file measured that Durham's *designated*
  agency (Catholic Family Services of Durham) publishes **eight French pages that are all Lorem
  Ipsum**. CAH's French site is fully built and current. **Two designated agencies, opposite
  outcomes for a francophone family** — and the one that actually works is the one nobody wrote a
  block for.
- **Jouer pour apprendre** — a French-language EarlyON at **École élémentaire Viola-Léger, 116
  Ontario Street, Bowmanville**, 17 dated events in the KEyON API. ⚠ **This corrects the Phase A
  file**, which lists no French-language school in Clarington and says the nearest is
  Pickering/Whitby/Oshawa. Both sides quoted in the candidate block.

### AXIS 8 — justice (⚠ stigmatised class). **INVISIBLE, not thin. 2 candidates + 1 verified absence + 1 do-not-ship.**
- ⚠⚠ **INSTRUMENT CORRECTION.** Pass 1 recorded `jhsdurham.on.ca/durham/justice-services/` and
  `johnhoward.on.ca/jhs-office/durham-region/` as **"JS-only (nav-only partial render)"**. They are
  not JS-only. The live content sits at **`johnhoward.on.ca/durham/…`** and plain `curl --compressed`
  gets it: `/durham/justice-services/` **200, 29,712 b of real prose**, and
  `/durham/wp-json/wp/v2/pages?per_page=100` **200 with 36 pages and `modified` dates**.
  `jhsdurham.on.ca` is an alias into that path.
- **That WP REST inventory sharpens pass 1's currency doubt into evidence.** The **Sex Trade
  Housing Support Program** — the only JHS Durham card with a disability-inclusion clause — is
  **absent from the Durham office's own 36-page inventory**. Its housing pages today are Housing
  Services (2023-09-19), Housing Outreach Services (2025-11-11), Youth Transitional Housing
  (2025-09-17), Harm Reduction Services (2025-11-11). Separately, **all 365 provincial JHS programme
  cards carry the identical bulk `modified` stamp `2025-06-21T02:01:3x`** — a migration, not a
  review, so the provincial card is worthless as currency evidence. **Do not ship STHS.**
- `dmhs.ca` **LOADED-OK (200, 155,235 b)** and it DOES name the justice line by title —
  *"Justice Initiatives"*, *"Durham Mental Health Services Court Support Program"*, *"Durham Mental
  Health Services - Release From Custody Program"* — plus **Safe Beds**, which pass 1 did not have:
  *"short-term residential crisis beds for individuals living with mental health problems, who are
  in contact with the justice system… a safe alternative to incarceration or hospitalization."*
  **Pass 1's confidence was medium precisely because it could not reach this page. It is high now.**
- **Developmental-disability justice specifically:** the Community Networks of Specialized Care
  Central East toolkit is explicitly *"specifically for professionals working in the justice
  system"* — professional-facing, not a family row. **I found no family-facing
  developmental-disability justice programme in Durham**, and I am recording that as UNSETTLED
  rather than as an absence, because I did not run an own-site leg on the DSO/Passport agencies for
  it.

### AXIS 9 — food-security. **INVISIBLE, not thin. 7 candidates.**
- `r.jina.ai/https://www.communitycaredurham.on.ca/services/community-food-box/` **LOADED-OK (200,
  22,692 b)** — *"Available for all residents of Durham Region!"*, **$39.00 / $25.00**, *"There is
  no charge for delivery"*, Friday delivery, Thursday-noon order cut-off, all re-read today.
- The **catchment conflict** stands, both sides quoted in the block: the operator says universal,
  the Central East Healthline record says *"Adults with needs related to aging or physical or mental
  health."*
- I split pass 1's single multi-organisation "closed-door food programmes" block into **five
  separate candidates** (CMHA Durham · DMHS · ACDR · Durham CHC · DAO) so each can be dispositioned
  and so three of them survive the extractor. `durhamchc.ca` **re-probed today: 200, 155,679 b**.

---

## Instruments — a consolidated list for the shared brief

1. ⭐⭐ **KEyON has an open REST API and it covers EVERY Ontario region.** `keyon.ca/calendar` is a
   9 KB Angular shell; `main.*.js` names the endpoints. Anonymous:
   `/api/regions/getregiondropdown` (28 regions) · `/api/site/getsitesformap` (325 sites with
   address, phone, lat/long, region) · `/api/program/calendar-programs?selectedSite=<id>&username=
   &start=<d>&end=<d>` (dated events with full descriptions). **This is how you get EarlyON
   currency, and it costs no WebSearch.** ⚠ A bare call to the calendar endpoint returns **500**
   (params required) — a 500 here means "real endpoint, wrong call", not "no endpoint". ⚠ The
   endpoint appears to cap: a 3-month window returned 803 events, a 22-month window only 1,007.
   **Do not read either as an enumeration.**
2. ⚠ **`durham.ca` runs BOTH URL patterns and neither is reliably the live one.** For EarlyON the
   old `/en/….aspx` path serves the **live** page and the new `/living-here/…/` path serves the
   **404** body. Other Durham finders recorded the reverse. **Probe both, always.**
3. ⭐ **The Region's document layer holds programmes that exist in no HTML page.** Both
   disability-specific EarlyON streams (**Special Connections**, **Connections café**) live only in
   `durham.ca/media/2gvfod4j/program-descriptions-2023.pdf`. A sitemap sweep, a site search and
   every index miss them.
4. ⚠ **Cloudflare on `communitycaredurham.on.ca` filters the HTML routes but NOT `/wp-content/
   uploads/`.** The page 403s; the dated fact-sheet PDF that answered the whole meals axis serves
   cleanly to plain `curl`. **When a WAF blocks a page, try its uploads directory before reaching
   for a proxy.**
5. ⚠ **`johnhoward.on.ca/durham/` is not JS-only** (pass 1 said it was) — plain `curl --compressed`
   gets the body and a working WP REST index. **A "JS-only" verdict from a previous pass is worth
   re-testing once, cheaply.**
6. ⚠ **Bulk `modified` timestamps are not currency.** All 365 provincial John Howard programme cards
   share one second-level timestamp. **A uniform `modified` date across an entire collection is a
   migration artifact and proves nothing about any programme.**
7. ⚠ **The Durham namesake trap is live.** `mowdurham.org` — "Meals on Wheels of Durham" — is
   Durham, **North Carolina**, and it ranks above the real Ontario provider.
8. ⚠ **Three Durham disability sites have NO sitemap**: `cldn.ca`, `abilitiescentre.org` (ASP.NET),
   `durhamchc.ca` (which also serves `robots: noindex`). Enumerate them by WP REST or by link
   harvest, not by sitemap.

## 211
**Not used for discovery.** Nothing in this pass was found through the 211 family. Where a
`211central.ca` or `211ontario.ca` URL appeared in a search result list I did not open it.
**The recall loss is stated, not absorbed:** three of my four absence-shaped findings (DTC/RDSP,
service dogs, Victim Services) turn on a disability hook that would live only in an agency's
eligibility prose — the exact layer measured at 37–76% of records in the banned index and reachable
by no replacement instrument I have. **Those three absences are weaker than they would have been
before 2026-08-21 and must not be read as settled.**

## Did I run out of search?
**No.** I spent **2 WebSearch calls** in the whole pass (one on Durham meal delivery, one on the
Toronto MFRC catchment sentence). Everything else was direct URL probing, sitemap and WP REST
enumeration, the KEyON REST API, one PDF extraction and one `r.jina.ai` proxy read. The pass was
not truncated by budget.

## Cost and shape
~90 tool calls, roughly two hours. **No sub-agents spawned** (this was a drilling pass, not a
fan-out, and the recovery work was serial by nature). Output written incrementally throughout —
both files existed on disk before the first candidate was researched.

## The one thing I would tell the next agent
**Check the register before you re-run an axis.** Half of this pass's value was not new research;
it was discovering that 46 KB of finished, evidenced work had been written one hash-level too
shallow and had therefore never existed as far as the pool was concerned. **`grep -c '<file stem>'
<area>_pool_v2.csv` on every finder file is a two-second check and it would have caught this
before pass 2 was ever commissioned.** Run it across every area in the wave.

---

## ⚠⚠ THE SAME DEFECT IS IN THREE OTHER AREAS — checked before I finished, because a one-area bug is a fluke and a four-area bug is the wave

I ran the heading-depth check across every area in `notes/w1_pool/`. **Files that contributed ZERO
rows to their area register AND contain no `###` headings at all** — i.e. structurally invisible to
`w1_extract_pool_candidates.py`, and re-running the extractor will NOT fix them:

| area | file | size | `###` | `##` |
|---|---|---|---|---|
| **durham** | `08_axes_sub_stigma2.md` | 46,665 b | **0** | 25 |
| **niagara** | `08_axes_subC_identity2.md` | 96,444 b | **0** | 36 |
| **waterloo** | `09_axes_gapclose.md` | 25,492 b | **0** | 9 |
| **waterloo** | `09_axes_gapclose_subA.md` | 20,573 b | **0** | 5 |
| **waterloo** | `09_axes_gapclose_subB.md` | 14,399 b | **0** | 8 |

**~204 KB of finished finder work across three areas, ~83 candidate blocks, none of it in any
register.** Note the pattern: **every one of them is a late gap-closing / axis-sweep file** — the
pass whose whole purpose is to catch what the earlier passes missed. **The files most likely to
hold the rare finding are the ones most likely to be invisible**, because they were written late,
by continuation agents, without re-reading the format rule.

**The fix is mechanical and I have deliberately NOT applied it outside my own area:** promote `##`
to `###` on the candidate blocks in those five files and re-run the extractor. That is a one-line
`sed` per file, but it is another area's artifact and a blind promotion would also promote their
section headers. **Flagging, not touching.**

**Separately and less serious:** all five registers are simply STALE — the extractor's dry run
today finds unappended blocks in every area (durham 13, niagara 14, ottawa 8, waterloo 7,
london 4), including a whole `15_pass2_thin_axes.md` in niagara. **Those need only
`--append`.** Distinguish the two: staleness is fixed by re-running; heading depth is not.

**A cheap standing guard for the next wave:** after every finder file lands,
`grep -c '<file stem>' <area>_pool_v2.csv`. Zero means either stale or invisible, and
`grep -c '^### '` on the file tells you which in one more second.
