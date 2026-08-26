# W1 · NIAGARA · verifier pass 17 — the `community_legal_clinic` grid cell (two deferred rows)

**Scope:** N148 (Niagara Community Legal Clinic) and N203 (Queer Justice Project), both cut from
the verified subset. Verified 2026-08-26 against live first-party and Crown-agency sources.
**WebSearch used: 3 of budget — did NOT run out.** Everything else was direct fetch
(`curl -L --http1.1`, no hand-set `Accept-Encoding`), Wayback CDX, and WordPress REST enumeration.

**Headline:** the cell is real and it is the best-covered small-municipality cell found in Niagara
so far — but **both rows are wrong about the satellites, in opposite directions**, and the row
that matters carries a live suspension of exactly the service our families need most.

---

## ⚠ THE FINDING THAT GOVERNS BOTH ROWS — there are THREE conflicting satellite lists on ONE live site

All three pages are live, all three are reachable from the site's own navigation, and they
disagree. Ranked by the site's own WordPress `modified` field:

| page | `modified` | what it lists |
|---|---|---|
| `/contact-us/satellite-offices/` | **2025-06-09** | **FIVE venues**, with addresses and monthly schedule |
| `/services/get-legal-help/` | 2022-07-26 | **SEVEN town names** — Niagara Falls, Beamsville, **Grimsby**, **Port Colborne**, **Thorold**, Crystal Beach, Fort Erie |
| `/` (home) | **2026-08-26** | a **catchment** sentence naming ten communities (not satellites) |

And a fourth, historical: the Wayback capture of the satellite page at **20250513170002** — i.e.
the version immediately *before* the 2025-06-09 edit — listed **SEVEN VENUES**, not five.

**This is where both rows' satellite claims come from, and why they disagree.** N148's "five" is
the current page. N203's "seven" is the *pre-June-2025* venue list. Neither finder was inventing;
one of them read a page the clinic has since revised.

### What the 2025-06-09 edit actually did (Wayback diff, both sides quoted)

Removed from the satellite list:
- **Centre de Santé Communautaire du Niagara — 810 East Main Street, Welland, ON L3B 3Y4**
- **Niagara Regional Native Centre Literacy & Employment — 140 Welland Ave, St. Catharines, ON L2R 2N6**

Kept: Niagara Falls Library · Community Care of West Niagara (Beamsville) · Fort Erie Native
Friendship Centre · NCLC–BUSU (Brock) · Quest CHC (St. Catharines).

**Both removals sit in municipalities that still have another door (Welland main office;
St. Catharines main office + two other satellites), so the removals do not change the municipality
count.** The three towns in the stale 2022 list that DO change the count — **Grimsby, Port Colborne
and Thorold** — are named as satellites *only* on the 2022 page and are absent from the 2025 one.
**Publishing them would send a family to a town door the clinic no longer lists.**

---

### N148 Niagara Community Legal Clinic / Clinique juridique communautaire de Niagara

- **VERDICT: SHIP-WITH-CORRECTION** (confidence: raise `medium` → **high** on existence, catchment
  and contact; the practice-area availability needs a `PHONE` item, below)

#### Six tests

1. **Real, independently verifiable entity — PASS.** Org-owned domain
   `https://www.niagaracommunitylegalclinic.com/` (200, 53,749 B, © 2026 footer) **plus a Crown-agency
   listing**: Legal Aid Ontario's clinic directory,
   `https://www.legalaid.on.ca/legal-clinics/niagara-community-legal-clinic/` (200, 70,933 B,
   "Legal Aid Ontario © 2026"), which publishes the address, phone, TTY, hours, languages and
   accessibility services. A **third, municipal** witness for the Niagara Falls satellite: Niagara
   Falls Public Library (a City of Niagara Falls board), below. ⚠ Domain trap re-confirmed — the
   `.COM` is the clinic; the finder's warning about `niagaralegal.ca` stands and was not re-probed.
2. **Every typed URL live, parent and child, each on its own — PASS WITH CORRECTION.** All four
   child pages 200 **but every one of the finder's URLs 301s to a nested path**:
   - `/satellite-offices/` → **`/contact-us/satellite-offices/`** (200, 51,576 B)
   - `/financial-eligibility/` → **`/services/financial-eligibility/`** (200, 42,071 B)
   - `/how-we-help/` → **`/services/how-we-help/`** (200, 43,675 B)
   - `/get-legal-help/` → **`/services/get-legal-help/`** (200, 41,945 B)
   Carry the destination paths, not the redirecting ones.
3. **Documented catchment — PASS, and it is per-municipality.** Verbatim from the home page,
   `modified` **2026-08-26** (sitemap `lastmod 2026-08-26T07:19:10+00:00` — edited the day of this
   pass): *"We provide free legal services to low-income residents of the Niagara region including
   the communities of **Welland, St. Catharines, Beamsville, Grimsby, Niagara Falls,
   Niagara-on-the Lake, Port Colborne, Thorold, Fort Erie, and Crystal Beach**."* And
   `/services/how-we-help/`: *"We provide free legal services to low-income residents of the
   Niagara region."* ⚠ **Read "including" as illustrative, not exhaustive** — the catchment claim
   is *the Niagara region*, so **all 12 lower-tier municipalities are in catchment**, and
   `serves_municipalities` must carry all 12. Crystal Beach is an alias of Fort Erie in
   `data/geography_crosswalk.csv`, not a 13th place.
4. **In-population service match — PASS, strongly, in the source's own words.** Practice menu names
   **Ontario Disability Support Program (ODSP)** and **Canada Pension Plan – Disability (CPP-D)**
   as separate practice areas; `/services/financial-eligibility/` verbatim: *"If your main source of
   income is one of the following, then you qualify financially for our service: … **Ontario
   Disability Support Program (ODSP)** …"* — **an ODSP recipient does not have to prove income;
   receipt of ODSP is itself the test.** The clinic's own values statement adds: *"we are
   particularly sensitive to the fact that a significant number of our clients and colleagues live
   with mental health disabilities."* LAO's own listing categorises it under *"Income, disability
   and social assistance"*. This is the body that runs ODSP appeals in Niagara, confirmed on both
   the clinic's and the library's pages.
5. **Verifiable contact — PASS WITH ONE CORRECTION. Label read, per the brief.** **905-682-6635** is
   labelled *"For Legal Help, call"* and *"our main clinic intake number"* — it is the intake line,
   not a complaints line. Toll-free **1-877-801-5956** in the site header. TTY **711** (LAO).
   ⚠ **FAX DISCREPANCY, both sides quoted:** clinic's own site (every page footer, site edited
   2026-08-26) says **Fax: 905-732-6133**; LAO's directory says **Fax: (905) 682-3411**. Carry the
   clinic's own. Offices: **Welland — 15 Burgar Street, Suite 100** · **St. Catharines — 8 Church
   Street, 2nd Floor, L2R 3B3** (LAO gives the postal code and geocode 43.1574098 / -79.2490575).
6. **Evidence of current operation — PASS, with a dated 2026 artifact.** Three independent dated
   signals: (a) the site's own `page-sitemap.xml` `lastmod` **2026-08-26T07:19:10+00:00**; (b) LAO's
   Crown-agency directory, © 2026, publishing current hours; (c) **Niagara Falls Public Library
   publishing FUTURE session dates** — see below. ⚠ **Counter-signal, recorded honestly:** the
   clinic's News & Events is frozen — `post-sitemap.xml` `lastmod` **2022-12-02**, newest visible
   item *"Christmas Shutdown … re-open on Tuesday, January 3rd, 2023."* **The news feed is stale;
   the clinic is not.** Do not read the 2022 news as evidence of dormancy, and do not quote it.

#### What moved

Plenty. Ranked:

1. **⚠ WILLS & POWERS OF ATTORNEY ARE SUSPENDED — and this is on the page edited TODAY.** The
   finder listed *"Wills and Powers of Attorney · Affidavits and Notary Services"* as available
   practice areas with no caveat. The home page (`modified` **2026-08-26**) reads, verbatim:
   *"**Wills and Powers of Attorney (Temporarily Suspended)**"* · *"**Affidavits and Notary Services
   (Limited Service)**"* · *"Immigration Law (Limited Service)"* · *"Refugee Law (Limited Service)"*.
   `/services/how-we-help/` (2022-12-01) says the same: *"Wills and Powers of Attorney – Temporarily
   Suspended"*, *"Affidavits and Notary Services – Limited Services"*. **For our families this is the
   single most consequential fact on the row** — POA, wills and guardianship are exactly what a
   parent of an adult with a developmental disability comes to a legal clinic for. Sending them for
   a suspended service is a failure moment. ⚠ The nav menu still lists both without the caveat, so
   the site contradicts itself. → **`notes/phone_ledger.md`: confirm whether Wills/POA is still
   suspended, 905-682-6635.**
   **Dated-fact phrasing that survives its date:** *"As of 2026-08-26 the clinic's own site lists
   Wills and Powers of Attorney as temporarily suspended and Affidavits/Notary as limited service —
   it has not been withdrawn, and it has not resumed; call 905-682-6635 to check before you go."*
2. **The satellite list is right at five, and "seven" is stale** — see the three-list finding above.
   The row's *"two main offices plus five monthly satellite clinics"* is **CORRECT as to count** and
   should be kept, with one wording fix: **BUSU is not monthly.** Verbatim: *"Located in BUSU
   **twice a month on a Thursday**"*. So: four monthly satellites plus one twice-monthly.
3. **The Niagara Falls satellite is independently corroborated with future dates and a TIME the
   clinic does not publish.** Niagara Falls Public Library (City-funded library board, Registered
   Charity #107773400RR0001), `https://nflibrary.ca/programs/niagara-community-legal-clinic-3997857`
   (200, 85,056 B), verbatim: *"**Free satellite legal clinic brought to you by Niagara Community
   Legal Clinic.** Advice in housing/tenancy law, **ODSP appeals**, human rights, and select other
   areas of civil law. **Drop-in or call 905-682-6635 to pre-register.**"* · *"Victoria Avenue
   Library"* · **"1:00pm – 3:00pm"** · *"Drop-in Program. No registration necessary."* ·
   **Upcoming dates: 27 Aug 2026 · 3 Sep 2026 · 24 Sep 2026 · 29 Oct 2026 · 26 Nov 2026.**
   - **The 1–3pm time is a completion** — the clinic's own satellite page publishes no times at all.
   - Aug 27, Sep 24, Oct 29 and Nov 26 are each the **last Thursday** of their month, so the
     clinic's *"Last Thursday of every month"* holds; **Sep 3 is an extra, off-pattern session.**
   - The library also narrows the satellite's practice scope — housing/tenancy, **ODSP appeals**,
     human rights, "select other areas of civil law" — which is **narrower than the full clinic
     menu**. Carry that: a satellite is not the whole clinic.
   ⚠ **`nflibrary.ca` 403s WebFetch and serves 200 to a normal browser UA over `--http1.1`.** Another
   instance of the bot-block false-negative pattern.
4. **⚠ THE TWO SATELLITES THAT MATTER MOST FOR THE SMALL MUNICIPALITIES ARE SINGLE-WITNESS — and
   the hosts do not confirm them.** I went to each host's own surface, not another probe:
   - **Community Care of West Niagara (Beamsville / Lincoln)** — the live domain is
     **`communitycarewn.ca`** (`ccwn.ca` and `communitycareofwestniagara.ca` both return curl exit
     000). Its indexed page `/site/financial-legal-services` **301s to `/site/programs`**, and the
     current programs page lists Food, Housing Assistance, Income Tax Preparation, Canada Learning
     Bond, Mobile Dental, Back to School, Holiday Hampers — **no legal clinic**. Site is current
     (events dated Sept/Dec 2026; CRA #119019891RR0001). **The host has dropped the legal-services
     page.**
   - **Fort Erie Native Friendship Centre** — live domain **`fenfc.org`** (`feindianfriendshipcentre.com`
     returns 000). I enumerated its full program sitemap: **18 programs, none a legal clinic.** There
     is an *Indigenous Criminal Courtwork Program*, which is criminal, not poverty law, and is a
     different service.
   **Neither absence refutes the satellite** — NCLC is the provider and the host is only the venue —
   but it means **Lincoln's and Fort Erie's doors rest on one witness, the provider's own page.**
   Contrast Niagara Falls, where the venue publishes dates. → **`notes/phone_ledger.md`: confirm the
   Beamsville (last Wed) and Fort Erie (first Tue) satellites are still running, 905-682-6635.**
5. **The stale dollar figures are confirmed and must not be published.** `/services/financial-eligibility/`,
   WordPress `modified` **2019-04-02**, still prints *"a single person … could have an income up to
   **$21,144** per year. A single parent with two children … up to **$39,143** per year."* Seven
   years old. **Publish the ODSP/OW auto-qualify (which does not date); route the income test to the
   phone.** The finder's call here was right and is re-confirmed verbatim.
6. **Two access facts the finder had right and that no directory carries** — re-confirmed verbatim:
   *"Monday to Thursday: 8:30 to noon and 1:00pm to 4:00pm · **Friday: Offices closed.** Appointments
   scheduled via telephone from 8:30 to noon."* LAO's own listing agrees (Mon–Thu 8:30 am–4:00 pm,
   **Friday Closed**). **Closed Fridays and closed over lunch.**
7. **One internal tension on walk-ins, both sides quoted.** The satellite page's own header says
   *"**All appointments are booked at these locations by phoning our main line at 905-682-6635.**
   Please leave a message…"*, while each of the four non-BUSU entries says *"**Walk-ins accepted.**
   You can also book an appointment in-advance."* The library's independent page resolves it for
   Niagara Falls at least: *"Drop-in Program. No registration necessary."* Phrase it as: **walk-ins
   are accepted at the satellites; everything else is booked by phone.**
8. **Not carried anywhere.** `grep -ri 'niagaracommunitylegalclinic\|Niagara Community Legal' data/`
   → **0**. Genuinely NEW. Slot alongside the existing `advocacy_legal` rows
   (`loc_hamilton_legal_clinic`, `loc_halton_legal`, `loc_clcyr`, `loc_simcoe_legal_clinic`) with
   `parent_org: Legal Aid Ontario` and `contact_url` pointing at the LAO directory record, matching
   how `loc_simcoe_legal_clinic` is built.

#### Catchment, per municipality — 5 of 12 have a named local door

Niagara has **twelve** lower-tier municipalities (all twelve present in
`data/geography_crosswalk.csv`).

| municipality | named NCLC door | what it is |
|---|---|---|
| **St. Catharines** | ✅ ×3 | Main office 8 Church St, 2nd Fl · NCLC–BUSU, 1812 Sir Isaac Brock Way (twice monthly, Thu, appt preferred) · Quest CHC, 145 Queenston St (last Thu) |
| **Welland** | ✅ | Main office 15 Burgar St, Suite 100 |
| **Niagara Falls** | ✅ | Victoria Avenue Library, 4848 Victoria Ave — **last Thu, 1–3 pm, drop-in**; venue-confirmed to 26 Nov 2026 |
| **Lincoln** | ✅ (single-witness) | Community Care of West Niagara, 4309 Central Ave, Beamsville — last Wed |
| **Fort Erie** | ✅ (single-witness) | Fort Erie Native Friendship Centre, 796 Buffalo Rd — first Tue |
| Grimsby | ❌ | in catchment (named on the 2026 home page); satellite listed **only** on the stale 2022 page |
| Port Colborne | ❌ | same — in catchment, satellite only on the 2022 page |
| Thorold | ❌ | same — in catchment, satellite only on the 2022 page |
| Niagara-on-the-Lake | ❌ | in catchment (named on the 2026 home page); no door |
| **Pelham** | ❌ | **not named anywhere on the site** |
| **Wainfleet** | ❌ | **not named anywhere on the site** |
| **West Lincoln** | ❌ | **not named anywhere on the site** |

**⚠ Verified absence, at the right grain, by full own-site enumeration — not a fetch-only 404.**
Method: WordPress REST page enumeration (`/wp-json/wp/v2/pages?per_page=100` → 19 pages), then each
of the 19 URLs fetched individually and concatenated (847,412 bytes), then grepped. Counts:
**Wainfleet 0 · Pelham 0 · West Lincoln 0 · "Lincoln" as a standalone word 0** (the town is only
ever called *Beamsville*) — against Fort Erie 5 · Beamsville 4 · Grimsby 3 · Port Colborne 3 ·
Thorold 3 · Crystal Beach 3 · Niagara-on-the-Lake 2. Cross-checked against the LAO Crown-agency
record, which publishes **no service-area list at all** and names only the St. Catharines office —
so LAO does not add a municipality either.

**But this is not "no help available", and the row must not say so.** Catchment is *the Niagara
region*; all twelve municipalities are served **by phone from one number, 905-682-6635 /
1-877-801-5956**, with the appointment then held at whichever office or satellite is arranged. For
the seven towns without a door the honest sentence is: *"they serve you — you just travel or phone."*
Every one of the twelve is within roughly twenty minutes of a door (Wainfleet and Pelham → Welland;
West Lincoln and Grimsby → Beamsville; Thorold and NOTL → St. Catharines; Port Colborne → Welland).
**Wainfleet still gets no in-town door here** — the previous batch's finding stands — but it does
get a named, free, region-wide ODSP-appeals service reachable by one phone call, which is more than
the Wainfleet cell had before.

#### Dated facts, each phrased to survive its date

- *"Wills and Powers of Attorney is listed as **temporarily suspended** and Affidavits/Notary as
  **limited service** on the clinic's own site as at 2026-08-26 — not withdrawn, not resumed. Call
  905-682-6635 before relying on it."*
- *"The Niagara Falls Library satellite **is running** — the library publishes sessions on 27 August,
  3 September, 24 September, 29 October and 26 November 2026, 1–3 pm, drop-in. Dates past 26 November
  2026 are not yet published; the pattern is the last Thursday of each month."*
- *"The financial-eligibility income figures on the clinic's page ($21,144 / $39,143) were last
  edited 2 April 2019 and **should not be quoted**; the ODSP/OW/GIS/WVA/WSIB auto-qualify on the
  same page does not date."*
- *"The clinic's News & Events feed stops at 2 December 2022. That is a **stale feed, not a closed
  clinic** — the site itself was edited 26 August 2026 and Legal Aid Ontario lists the clinic as
  current."*

#### One French-language note, consistent with what is already settled

The clinic carries a French legal name, lists *French Language Services* as a practice area, and
LAO records its languages as **English and French** with interpretation otherwise. **That is a
service-language fact, not a designation claim** — and the 2025-06-09 edit in fact *removed* the
**Centre de Santé Communautaire du Niagara (Welland)** satellite. Nothing here contradicts
O. Reg. 272/25 designating Port Colborne and Welland only, and the row must not imply otherwise.

---

### N203 Queer Justice Project

- **VERDICT: REJECT as a standalone Niagara resource row.** It is **real and reasonably current** —
  this is not a Project-Lifesaver-shaped death. It fails **test 4** (required), adds **no new door
  and no new municipality**, and is **run out of Hamilton**, which the Niagara structural rule
  forbids authoring locally. Its usable content belongs as one clause on N148.

#### Six tests

1. **Real, independently verifiable entity — PASS, but not the entity the row names.** The project
   has its own domain, **`https://queerjustice.ca/`** (200), whose every page footer reads:
   *"**The Queer Justice Project** · **Hamilton Community Legal Clinic** · 100 Main St E, Suite 203
   (2nd Floor) · Hamilton ON L8N 3W4 · **905-527-4572**"* · *"**Regional Partners: Niagara**"* ·
   *"**Funding provided by the Government of Ontario**"* · *"© 2026 Hamilton Community Legal Clinic."*
   **⚠ THE QUEER JUSTICE PROJECT IS A HAMILTON COMMUNITY LEGAL CLINIC PROJECT, NOT AN NCLC PROGRAMME.**
   NCLC is its **Niagara regional partner**. The row records it as NCLC's own service.
2. **Every typed URL live — PASS WITH CORRECTION.** `/queer-justice-project-niagara/` **301s to
   `/blog/queer-justice-project-niagara/`** (200, 43,365 B) — it is a **blog post**, displayed with
   the date **02.09.2021**, that is also pinned into the nav under *About* and into the *Our
   Services* sidebar. `https://queerjustice.ca/en/about-niagara/` is live (200, 26,397 B).
3. **Documented catchment — FAIL AS RECORDED.** The row says *"Welland and St. Catharines plus the
   **seven satellites**."* **The page names no municipality and no satellite at all.** Its only
   geographic prose is *"Niagara's diverse Two Spirit and LGBTQ+ communities"* and *"Niagara
   peninsula"*. The "seven satellites" is imported from the pre-June-2025 version of a *different*
   page and is **stale twice over** — the current count is five, and QJP never claimed the satellites
   in the first place. Access is *"our **main clinic intake number**"* — i.e. **the same single phone
   number as N148**, from the same two offices.
4. **In-population service match — FAIL. This is the disqualifying test.** The finder said so
   honestly: *"⚠ none published. This is on the sexuality axis … not a disability-keyed one."* The
   page's eligibility prose is *"to **all members of the trans community** who need assistance in
   this area"* — identity-keyed, ability-neutral. The nearest hooks are the project's own
   *"intersectional, anti-colonial and **anti-ableist** approach to justice"* and disability
   appearing in its Discrimination page's list of Code grounds. **Neither is a disability-keyed
   service.** Under the disability-relevance inclusion rule this is **routing knowledge, not a row**.
5. **Verifiable contact — PASS.** **(905) 682-6635**, labelled *"our main clinic intake number"* —
   correct label, and identical to N148's intake line. No separate QJP number, worker or email is
   published on either site.
6. **Evidence of current operation — PARTIAL, and better than the finder had.** The finder's
   `medium-low (currency)` rested on NCLC's wp-json `modified` of **2021-11-24**. Two new signals
   raise it but do not settle it:
   - `queerjustice.ca`'s **page sitemap `lastmod` is 2025-10-30**, and three of its pages (Hamilton,
     Community Resources, Support) were edited that day. The **Niagara** partner page was **kept and
     not removed**, though its own `modified` is **2021-08-09**.
   - NCLC's header nav still carries *"Queer Justice Project Niagara"* on a site whose page sitemap
     `lastmod` is **2026-08-26**.
   **Still no 2026-dated artifact naming the project itself.** Both first-party publishers froze the
   Niagara text in 2021 and neither has removed it. → `notes/phone_ledger.md` if it is ever revisited.

#### What moved

1. **Owner corrected: Hamilton, not Niagara.** Row says *"Who runs it: Niagara Community Legal
   Clinic, partnered with OutNiagara."* Source says *"© 2026 Hamilton Community Legal Clinic"* with
   *"Regional Partners: Niagara."* Per `notes/w1_structural_addenda.md § NIAGARA`, a
   Hamilton-run body must have its **catchment extended, not a Niagara duplicate authored** —
   `loc_hamilton_legal_clinic` already exists in `data/local_resources.csv` (905-527-4572,
   100 Main Street East Suite 203, `serves_municipalities: Hamilton`).
2. **⚠ A CITATION THAT DOES NOT EXIST.** The row states *"the page also cites
   `https://queerjustice.ca/en/about-niagara/`."* **It does not.** I extracted every `href` on the
   page: the only external links are `cleo.on.ca`, `legalaid.on.ca`, and two `tel:` links. Grepping
   the raw HTML for the string `queerjustice` returns **zero hits**. The relationship runs the other
   way — **queerjustice.ca republishes NCLC's text** on its Niagara partner page (near-verbatim, with
   "OutNiagara" restyled "OUTNiagara"). This is the "domain reached by guessing a name" trap in a mild
   form: the domain is real and related, but the cited link was never on the page.
3. **"Seven satellites" traced to source and refuted** — see the three-list finding above.
4. **The `OutNiagara` lead is blocked by an expired certificate.** `outniagara.ca` 301s to
   `outniagara.org`, and **`outniagara.org`'s TLS certificate expired 2026-06-13**
   (`CN=*.outniagara.org`, `notAfter=Jun 13 23:52:50 2026 GMT`). The site serves a full page over
   `-k` (*"OUTniagara – Connecting and Supporting Niagara's 2S&LGBTQQIA+ people and communities"*),
   so **the organisation is alive, but a caregiver hits a browser security interstitial.** Record it
   that way; do not record OutNiagara as dead, and do not publish either URL as a link a family can
   follow today.
5. **The "thirteen municipalities" oddity is in the source, both sides.** Both sites say OUTNiagara
   raises the flag *"at the seats of government of Niagara's **thirteen** municipalities."* Niagara
   has **twelve** lower-tier municipalities plus the Region = 13 seats of government. The finder's
   guess was right; it is not an error in our data.

#### Recommended disposition instead of a row

One clause on N148's `notes`, not a resource of its own:

> *Runs the **Queer Justice Project** in Niagara as regional partner to Hamilton Community Legal
> Clinic (`queerjustice.ca`, © 2026, Government of Ontario–funded) — 2SLGBTQ+ legal help including
> **free affidavit help for a gender-identity change**, staff with Two Spirit and LGBTQ+ Safer Space
> training. Same intake line, 905-682-6635. Page last edited 2021; confirm by phone.*

That keeps the fact reachable for a 2SLGBTQ+ family who is also disabled — who, as the finder put it,
*"reaches it through the same door as everyone else"* — without asserting a disability-keyed
service, without a duplicate Hamilton door, and without adding a municipality that is not there.

---

## Corroboration audit (per the brief's backend rule)

- **Independent by BACKEND: 3.** (1) clinic's own domain; (2) **legalaid.on.ca** — Crown agency;
  (3) **nflibrary.ca** — municipal library board, and the only witness publishing session times and
  future dates.
- **`niagara.211centralsouth.ca` record `65804236` — 8 digits = the 211 backend. ONE witness, not
  three**, however many 211 skins repeat it. Not counted above; not needed.
- `niagara.cioc.ca` (record shape `NIA0190`) is the healthline/cioc family — a genuinely different
  backend, available if a fourth witness is ever wanted. Not used here.
- Host-side corroboration **attempted and not found** for the Beamsville and Fort Erie satellites —
  the load-bearing gap on this row.

## To `notes/phone_ledger.md` — 905-682-6635

1. Is **Wills and Powers of Attorney** still suspended, and is **Affidavits/Notary** still limited?
2. Are the **Beamsville (last Wed)** and **Fort Erie (first Tue)** satellites still running — neither
   host site lists them.
3. Is there still any door in **Grimsby, Port Colborne or Thorold**, or did the 2022 page lapse?
4. Current income-eligibility figures (the published ones are from 2019).
5. Is the **Queer Justice Project** still operating in Niagara?
