# niagara — 07_browser findings
Modality: 07_browser (real browser + varied clients, **model claude-opus-5**). Only browser finder in this area.
Status: RUNNING (resumed 2026-08-21 after a usage limit killed the first attempt at the stub stage).
File written early per the brief rule; re-saved as work proceeds.

## Work list (each item is closed below as RENDERS / GONE / BLOCKED)
1. NT+ re-certification terms (⚠⚠ deadline reported as 30 Aug 2026 — nine days out)
2. Stale COVID "closed to the public" banner on all six Community Service Office pages
3. Three broken links on the Region's social-services surface
4. CivicWeb agendas: Niagara Falls, Pelham, Wainfleet
5. Lincoln + Niagara Falls — the two municipalities `08_axes.md` left UNSETTLED
6. Fees & Charges by-laws (never fetched; weakest link in three absence bars)

## Candidates
(appended below as found)

---

# ITEM 1 — ⚠⚠ THE NT+ RE-CERTIFICATION TERMS — **CLOSED**

**The question:** Fort Erie AAC minutes of 30 June 2026 (`05_news.md` §4) report a named Committee
Chair, herself an NT+ user, saying she must reapply with a new doctor's letter and *"if you do not
reapply by August 30, 2026, you are off the program"* — while `nrtransit.ca` carried no warning.
**Today is 2026-08-21. Nine days.** I was asked to check the live NT+ pages and any application PDF
for the actual terms.

## VERDICT: the re-certification is REAL and first-party corroborated. The 30 AUGUST DATE IS NOT PUBLISHED ANYWHERE.

### What the live site says — four surfaces read in body, 2026-08-21
| URL | result | re-certification notice? |
|---|---|---|
| `https://www.nrtransit.ca/specialized-transit/` | **200, 28,260 B, RENDERS** (31,671 chars of text) | **NONE** |
| `https://www.nrtransit.ca/specialized-transit/specialized-transit-application/` | **200, 9,568 B, RENDERS** (2,878 chars) | **NONE** |
| `https://www.nrtransit.ca/news/` | **200, 11,854 B, RENDERS** | **NONE** |
| `https://www.nrtransit.ca/service-alerts/` | **200, 8,467 B, RENDERS** | **NONE** |

**The news index is the strongest negative.** Its most recent nine items run **Jul 31 · Jun 11 ·
Apr 24 · Apr 10 · Apr 10 · Apr 02 · Mar 26 · Feb 12 · Jan 15, all 2026** — i.e. the whole of 2026 to
date in one page — and **not one concerns eligibility, re-certification or a deadline.** The three
live service alerts likewise carry nothing. **A rider who checks the website learns nothing.**

### ⭐ THE APPLICATION PDF IS THE CORROBORATION, and it is dated
`https://www.nrtransit.ca/media/ju1lhtdz/specialized-application-form_niagara-transit-plus.pdf`
— **LOADED-OK, HTTP 200, 388,354 B, `application/pdf`, 17 pages**, extracted locally with `pypdf`.
- **`Last-Modified: Tue, 04 Aug 2026 18:15:05 GMT`**
- **PDF `/Title`: `NT+Specialized-Application-Form_Final_Acc_04_23_2026`**; `/CreationDate` 2026-08-04.
**A form finalised 23 April 2026 and posted to the website 4 August 2026 — three weeks before the
reported deadline.** That is the dated artifact the six-test bar wants, and it dates the wave.

**1. The form has an EXISTING-CUSTOMER field. Verbatim:**
> *"Date of birth (DD/MM/YY): **Are you an existing customer (Y/N): If yes, enter your Client ID:**"*

A new-applicant form does not ask for your existing Client ID. **This is first-party proof that
current riders are being pushed back through the full application**, which is exactly what the
minutes describe and what no page states.

**2. It also names the renewal channel, verbatim:**
> *"Please ensure your cellphone and email address are active to receive information about trip
> updates and **eligibility renewals** from NT."* (printed twice — applicant block and designate block)

**3. ⭐ THE GRADED / SEASONAL ELIGIBILITY THE CHAIR DESCRIBED IS ON THE FORM, VERBATIM.** She said the
form asked *"if she needs help never, sometimes or only in winter"* and feared she *"may only
qualify for rides in the winter."* The form's Section 2 Q7:
> *"**When do you need NT+ specialized services? Check all that apply.** ☐ **Cold, icy, and/or snowy
> weather.** ☐ **Hot weather.** ☐ When I am travelling to/from a medical treatment (e.g., dialysis or
> chemotherapy). ☐ When I am travelling to/from a day program. ☐ When the stop/station I am departing
> from or arriving to is not accessible. ☐ **I can never ride Niagara Transit conventional buses.**"*

and Q1:
> *"☐ Yes, I have a disability that **always** prevents me from using conventional transit. ☐ Yes, I
> have a disability that **sometimes** prevents me from using conventional transit. ☐ No, I do not
> have a disability that prevents me from using conventional transit."*

Part B confirms the model in the professional's own instructions:
> *"There are different kinds of eligibility including **temporary, conditional, and unconditional**."*
> *"Decisions are made on a case-by-case basis and are based on the applicant's **functional ability
> to use conventional transit some or all the time.** It is **not a medical decision** deemed by the
> applicant's healthcare provider."*

**The Chair's account is accurate. Weather-conditional eligibility is a published check-box.**

**4. ⚠ WHAT IS *NOT* IN THE PDF: any deadline at all.** No "August 30", no return date, no
re-certification instructions, no statement of what happens to a non-responder. **The 30 August 2026
date exists ONLY in the mailed notice**, which the minutes record and which the Committee Chair
undertook to supply (*"Lori will send a copy of the letter she received in order to verify the
details"*). **I could not obtain the notice.** The absence bar applies to my own claim here: I have
read the four live pages and the form in full; the date is not on any of them.

### ⚠ FOUR OPERATIONAL FACTS THE PDF ADDS THAT NO FINDER FILE HAS

**(a) The 75-minute ride window is OFFICIAL, not a rider's impression.** The Chair reported being
told to allow 75 minutes; `05_news.md` flagged it as her account. The form states it as policy:
> *"Specialized Transit is considered a **shared ride service**… Your route of travel may not be
> direct and may be altered so other rider(s) can be accommodated. **You may be on board for up to
> 75 minutes.** The vehicle may stop and pick up other riders as it travels to your destination."*
Also: *"these riders may be other specialized transit customers **or microtransit customers**"* — the
services are mixed in one vehicle.

**(b) ⚠⚠ THE INCOMPLETE-APPLICATION RULE — the single most dangerous sentence for a re-certifying
rider, verbatim:**
> *"It is **your responsibility** to ensure your application is completed in full, including the
> portion of the application your Registered Professional is responsible for. **If you submit an
> incomplete application, it will not be assessed, and Niagara Transit will not follow up with the
> next steps.**"*
plus *"Please **keep a copy** of the entire completed application for your records **in the event the
application does not reach NT+**."* A rider who returns Part A and whose doctor is slow with Part B
gets **silence**, not a reminder — against a deadline that removes them from the programme.

**(c) ⚠ A CORRECTION to the Registered-Professional list, both sides quoted.**
*We carry* (`01_municipal.md`, from the eligibility policy): *"Licensed Physicians · Physiotherapist ·
Registered Nurse · Licensed Chiropractor · Occupational Therapist · Certified Psychologist/
Psychiatrist · Licensed Optometrist/Ophthalmologist · **Ontario Disability Support Program Social
Worker · Dialysis Registered Social Workers**."*
*The application form (04 Aug 2026) says:* the same list but ending
*"· **Ontario Disability Support Program Social Worker**, and · **Social Worker/Social Service
Worker**."*
**The form is BROADER and NEWER: any Social Worker or Social Service Worker may sign, not only an
ODSP or dialysis one.** For a family without a family doctor — and against a paid-doctor's-letter
cost the minutes flag (*"there is also a charge by the doctor for a letter"*) — that is the material
difference. **Publish the form's list.** Note the "Dialysis Registered Social Workers" line survives
only in the policy; it is a subset of the form's wider category, not a conflict.

**(d) ⚠ A DISQUALIFIER ON THE PROFESSIONAL, verbatim, that a family will trip over:**
> *"To complete this form, you must: … Know the client/patient **in a professional capacity**… Be able
> to speak about the barriers (functional limitations) that the applying client/patient **currently**
> experiences… and **Not have a pre-existing personal relationship with the client/patient.**"*
**A parent who is themselves a nurse or social worker cannot sign for their own child.**

### ⚠ TWO LIVE CONTRADICTIONS ON NT+'s OWN SITE — this REFUTES a prior ruling
**The application email address.** `01_municipal.md` ruled: *"Publish `applications@nrtransit.ca`; the
`niagaratransit.ca` variant appears **only in the PDF**."* **That ruling is now wrong.**
- `…/specialized-transit/` (live page) → **`applications@nrtransit.ca`**, three times.
- `…/specialized-transit/specialized-transit-application/` (live page, the page a re-certifying
  rider is actually sent to) → **`applications@niagaratransit.ca`**, three times.
- the application PDF → **`applications@niagaratransit.ca`**, twice.
**Both sides quoted. Two adjacent pages on one site disagree.** Both domains resolve
(`niagaratransit.ca` 301s to `nrtransit.ca`), so mail to either is likely to land — **publish the
PHONE (`1-833-678-5463`, Option 1) as the primary route and both addresses as alternates**, rather
than picking a side. Against a nine-day deadline, "your email may have gone to the wrong address" is
not an acceptable failure mode.
**Hours, too:** the application page says the mail-delivery line runs *"Monday to Saturday, from
**7 a.m. to 11 p.m.**"*; every footer on the same site says *"Monday to Saturday : 7 a.m. - 7 p.m."*
**Publish 7 a.m.–7 p.m.** (the footer is site-wide and corroborated on four pages).

### Other new operational detail from the PDF
- **Specialized Transit Office address: 8208 Heartland Forest Rd., Niagara Falls, ON L2H 0L7** —
  same as the appeals address, so it is one office, not two.
- **"Universal Support Person Pass"** is the form's name for the support-person card:
  *"I acknowledge that I must **carry my Universal Support Person Pass** with me, otherwise my
  accompanying support person **will be required to pay a fare**."* ⚠ Our data says "a support person
  card is issued and shown at boarding" — same object, and **the form's name is the one printed on
  it**. Also note Part B's parenthetical *"(Note that **NT+ does not provide support persons**)"* —
  NT+ carries a support person free, it does not supply one.
- **Driver assistance is door-to-door, not room-to-room:** *"Specialized Transit drivers assist
  passengers from the **first accessible door** at the pickup location to the first acce[ssible door]…"*
- **Privacy/FOI route:** *"Niagara Region… Access and Privacy Office at **905-980-6000, ext. 3779** or
  **FOI@niagararegion.ca**"* — the form is administered under the Municipal Act by the REGION.
- **The online form is a third-party host:** the "Apply Online" button goes to
  `https://ridecocan.my.salesforce-sites.com/forms/apex/VisualAntidote__HostedFastForm?h=2S0QH#specform`
  — a **RideCo Salesforce-hosted** form, not an `nrtransit.ca` page. Worth knowing when a family says
  "the link looks wrong": it is legitimate.

### What to write, and what never to write
Keep `05_news.md`'s wording — it is still right — and **add the corroboration**: the re-application
form is real, dated 4 Aug 2026, asks existing customers for their Client ID, and grades eligibility
by weather and trip purpose. **Never write "the deadline has passed and you are off the programme":**
the 30 August date is reported from a notice, is on no published page, and nothing in any record
says NT+ withdrew service from a non-responder.
**Refresh trigger 2026-09-08** stands, method = phone 1-833-678-5463 Option 1.
- **Confidence:** **HIGH** that a re-certification of existing customers is under way with a
  registered-professional letter and graded/seasonal eligibility (form + minutes, two independent
  first-party sources). **MEDIUM** on the 30 August date itself — single-sourced to a minute quoting
  a notice, and **absent from every NT+ surface I read.** Say that out loud in any row.
- **Already carried?** `grep -i 'recertif\|reapply' data/*.csv` → 0 hits (per `05_news.md`). The
  form, the existing-customer field, the graded checkboxes, the incomplete-application rule, the
  wider professional list and the email contradiction are **all NEW**.
- **Modality + provenance:** 07_browser — `curl --compressed` on four live pages, then the media-path
  PDF harvested from the application page's `href` set. **No WebSearch spent.**

---

# ITEM 2 — ⚠ THE STALE COVID BANNER ON THE COMMUNITY SERVICE OFFICE PAGES — **CLOSED: THE BANNER DOES NOT RENDER**

**The worry, correctly stated:** a *"facilities are closed to the public"* banner appearing on the
six Community Service Office surfaces — six counters serving twelve municipalities — would, if
copied into a row, tell families the door is shut.

## VERDICT: THE DOORS ARE OPEN. The banner is commented-out markup and NO USER EVER SEES IT.

**And the string *"closed to the public"* does not appear on these pages at all** — not in the
visible text and not in the comments. The banner that is there says something milder, and it is
disabled.

**Method — and the method IS the finding.** The Region's template carries two disabled banners:
```html
<!-- <p CLASS="warning_cancellation">
    Learn about our <A HREF="/service-disruptions/default.aspx">closures and service
    disruptions due to COVID-19</A>.
</p>    -->
```
```html
<!-- <DIV STYLE="background:#ffd440; …"><STRONG>Due to winter weather, some programs and services
    may be closed or cancelled. <a href="/service-disruptions/default.aspx">Learn about service
    disruptions</a>.</STRONG> </DIV> -->
```
Both are **well-formed HTML comments** — I checked for an early `-->` that could terminate them
prematurely; there is none. **They do not render.**

⚠⚠ **THIS IS A NEW MEASURED TRAP, AND IT IS THE ONE THAT PRODUCED THIS FLAG.** A regex
tag-stripper (`re.sub(r'<[^>]+>', '', html)`) removes `<!--` because it looks like a tag, leaves the
text, and emits a dangling `-->`. **The stale banner is an artifact of the EXTRACTOR, not of the
site.** Sitting beside the known nav-only partial render, this is its mirror image: **content that is
in the bytes but not on the page.** The tell is a bare `-->` in extracted text — treat it as a
signal that the preceding sentence is disabled markup.
**The fix, and I used it as my second client:** parse with `html.parser.HTMLParser`, which routes
comments to `handle_comment` and never to `handle_data`. Helper: `scratchpad/lead_render.py`.

## What the six offices actually say — LIVE, read 2026-08-21
`https://www.niagararegion.ca/social-services/work-locations.aspx?q=Community+Service+Office`
— **200, 13,908 B, RENDERS** (1,405 chars visible). Column heading: **"Hours of operation today"**.

| Community Service Office | address | phone | hours today |
|---|---|---|---|
| Administration | 1815 Sir Isaac Brock Way (Thorold) | 905-984-6900 | 8:30 a.m. – 4:30 p.m. |
| **Fort Erie** | 1264 Garrison Rd. Unit 12 | **905-354-3561** | 8:30 a.m. – 4:30 p.m. |
| **Niagara Falls** | 5853 Peer St. | **905-354-3561** | 8:30 a.m. – 4:30 p.m. |
| **Port Colborne** | 92 Charlotte St. | **905-734-7975** | 8:30 a.m. – 4:30 p.m. |
| **St. Catharines** | 234 Bunting Rd. | 905-641-9960 | 8:30 a.m. – 4:30 p.m. |
| **Welland** | 250 Thorold Rd. West | **905-734-7975** | 8:30 a.m. – 4:30 p.m. |

⭐ **Two phone numbers each serve TWO offices** — Fort Erie + Niagara Falls share **905-354-3561**;
Port Colborne + Welland share **905-734-7975**. Do not publish them as four distinct lines.
**Five counters + head office for twelve municipalities**; there is **no** Community Service Office in
St. Catharines' west, Thorold, Grimsby, Lincoln, West Lincoln, Pelham, Wainfleet or NOTL — the same
west-Niagara service hole `08_axes.md` found in transit and OW.

**Third leg — the authoritative page, and it closes the question outright.**
`https://www.niagararegion.ca/service-disruptions/default.aspx` — **200, 11,741 B, RENDERS.** Visible
text in full: **"Service Closures and Disruptions — There are no major service disruptions at this
time."** Neither COVID nor closure appears anywhere in the rendered body.
**Bonus:** the all-facilities page (`work-locations.aspx`, 200, 38,523 B) is clean too and adds the
**five Regional Childcare Centres** (Branscombe 6271 Glengate St 905-356-7677 · Fort Erie 94
Catherine St 905-871-7706 · Port Colborne 214 Steele St 905-835-2394 · St. Catharines 179 Carlton St
905-684-9927 · Welland 25 Bruce St 905-735-2665), all **7:30 a.m.–6 p.m.**

- **Disposition: RENDERS — verified open.** GRAIN: all six Community Service Offices, from the
  Region's own locator, plus the all-facilities page and the service-disruptions page. METHOD:
  `curl --compressed` with a browser UA, then a comment-aware HTML parse (a genuinely different
  client from the regex strip that produced the flag). **Write the hours. Never write the banner.**

---

# ITEM 3 — THE BROKEN LINKS ON THE REGION'S SOCIAL-SERVICES SURFACE — **CLOSED: IT IS FIVE, NOT THREE, AND THEY WERE DELIBERATELY WITHDRAWN**

## First, the fingerprint — now exact
Every dead URL on `niagararegion.ca` returns **HTTP 200 with a body of EXACTLY 9,913 bytes**,
`md5 f5bc365efa67422ed96cb06b024edf83`, titled *"Page not Found - 404 Error"*. I proved it is a
constant by inventing a URL that never existed
(`/social-services/thisurldoesnotexist-control.aspx`) — **byte-identical, same MD5.**
**`/sitemap.xml` returns the same 9,913-byte HTML body under 200** — that is the "fake sitemap":
not a fabricated XML file, but **the 404 page served where XML is expected**, which a parser reports
as malformed and a status check reports as fine. Same for **`/a-z/default.aspx`**.
✅ **A cheap, reliable test for this host: `size == 9913` (or that MD5) means DEAD.**
⚠ `robots.txt` (200, 1,106 B) is real and disallows `/search/`, `/ajax/`, `/Forms/`, `/council/`
among others — so the site search is not an enumeration route.

## ⭐ THE ACTUAL FINDING: the tiles are COMMENTED OUT IN THE SOURCE
On `https://www.niagararegion.ca/social-services/default.aspx` (**200, 15,008 B, RENDERS**) the
withdrawn top tasks are still in the HTML, wrapped in `<!-- … -->`, e.g.
```html
<!-- <LI STYLE="background-image:url(/art/icon/help.png);">
     <A HREF="/social-services/emergency-assistance.aspx"><SPAN>Emergency Assistance</SPAN><BR>
     Financial help in a crisis or emergency for those not receiving social assistance</A></LI> -->
```
**This is not rot. Someone disabled the tile AND deleted the page.** The same comment-aware parse
from Item 2 separates what a family sees from what an extractor sees:

| target | tile | page today | verdict |
|---|---|---|---|
| `/social-services/emergency-assistance.aspx` | **commented out** | 200 / **9,913 = DEAD** | **GONE** |
| `/social-services/employment-skills.aspx` | **commented out** | 200 / **9,913 = DEAD** | **GONE** |
| **`/social-services/family-support-program.aspx`** ⭐ | **commented out** | 200 / **9,913 = DEAD** | **GONE — NOT PREVIOUSLY FLAGGED** |
| **`/social-services/employment-addiction-services.aspx`** ⭐ | **commented out** | 200 / **9,913 = DEAD** | **GONE — NOT PREVIOUSLY FLAGGED** |
| `/health/castle.aspx` | (health section) | 200 / **9,913 = DEAD** | **GONE** |
| `/social-services/discretionary-benefits/default.aspx` | commented out of the LIST | **200 / 13,192 RENDERS** | **ALIVE** — still linked from the banner button and the sidebar |
| `/social-services/ontario-works.aspx` | live | 200 / 24,129 RENDERS | ALIVE |
| `/social-services/leap.aspx` | live | 200 / 11,330 RENDERS | ALIVE |

**So the count is FIVE dead pages, not three** — `family-support-program.aspx` and
`employment-addiction-services.aspx` are new to this sweep — and **one false alarm**
(`discretionary-benefits` is merely de-tiled and is alive).
⚠ **Note the direction of travel in what survived:** the "Apply for Social Assistance / Ontario
Works" tile no longer points at a Region page at all — it now goes to
**`https://www.ontario.ca/page/social-assistance`**. Intake is migrating to the province.

## ⚠⚠ A NEW MEASURED TRAP: THE FAKE-200 POISONS THE WAYBACK CDX INDEX
I dated the deletions with `web.archive.org/cdx`. **Every dead page shows `statuscode 200` in CDX for
snapshots taken long after it died**, because the crawler faithfully archived the site's 200-with-a-
404-body. Fetching `…id_/` returns the archived 404. **On a fake-200 host you cannot date a
disappearance from the CDX status column — you must diff the LENGTH column and then fetch and read
the body.** The length series is unambiguous where the live page was large:
- **`employment-skills.aspx`**: ~5,480 B through **2025-09-17**, then ~4,000 B from **2025-11-15**.
  **Died between 17 Sep and 15 Nov 2025.**
- **`castle.aspx`**: ~4,390 B through **2025-11-14**, ~4,039 B from **2026-02-12**.
  **Died between 14 Nov 2025 and 12 Feb 2026.**
- **`emergency-assistance.aspx`**: ~4,320 B through **2025-10-11**; dead by **2026-05-16**.
⚠ Where the live page and the 404 are close in size the length test is weak — say so rather than
over-reading it. (Wayback also rate-limited me after a burst; `--retry --retry-all-errors` recovered.)

## ⭐⭐ WHAT WAS ON THE DELETED PAGES — recovered, and one of them matters a lot

### CASTLE Program — Niagara Region Public Health — **a NAVIGATION service, deleted from the web**
Recovered from `https://web.archive.org/web/20251114053003id_/https://www.niagararegion.ca/health/castle.aspx`
(**LOADED-OK, 11,411 B**). Verbatim:
> *"**Healthy Communities, One Castle at a Time.** The Niagara Region Public Health CASTLE program
> has **community health brokers** that work in **identified priority neighbourhoods**. They
> **support and advocate for residents as they navigate health and social services.** Community
> health brokers connect residents with agencies and resources through **referrals, partnerships and
> on-site programming.** Their goal is to increase: Social connectedness through community
> development · **Skill development and self-advocacy skills** · Health and wellbeing of the
> community."*
> *"To find out more about the CASTLE program or services offered by Community Health Brokers, call
> **905-688-8248 ext. 7410** or toll-free **1-888-505-6074**."*
- **This is a publicly-funded human navigator — the same job this project does** — and it is now
  invisible on the Region's website.
- **Is it still running? UNRESOLVED, and I will not guess.** Three negative legs, all first-party:
  the page is dead; **`/health/default.aspx` (200, 20,050 B) does not mention it**;
  **`/health/equity/default.aspx` (200, 11,400 B) — the division CASTLE belongs to — does not
  mention it**; and **`/government/departments/public-health-emergency-services.aspx` (200,
  18,979 B), which enumerates every Public Health division, does not mention it.**
- ⚠ **The brief's rule holds: after a relaunch a 404 means "moved" until proven otherwise, and I
  have not proven otherwise.** One WebSearch returned a matching description of CASTLE, but its
  sources were a 211 record (⛔ excluded by owner decision) and a **2017** community report — neither
  is currency evidence. **Disposition: page GONE, programme currency UNVERIFIED. The check that
  would settle it is a phone call to 905-688-8248 ext. 7410.** Do not ship a row on this without it.
- **Already carried?** `grep -ic 'castle' data/local_resources.csv data/programs.csv` → **0 / 0.**
  `grep -ic 'health broker'` → **0 / 0. NEW either way** — as a live row or as a documented loss.

### Education and Job Skills for Employment — recovered
`https://web.archive.org/web/20250917113140id_/…/employment-skills.aspx` (**LOADED-OK, 14,906 B**):
> *"If you're an Ontario Works participant and don't have your high school diploma or if you're
> applying for social assistance, you may be asked to complete a brief **literacy screening
> questionnaire**… whether difficulty with reading or writing is a barrier for you to get and keep a
> job. The results may show that you should take part in a **literacy assessment** and / or a
> training program… We can help you create a plan for: **General Education Diploma · High school
> credits and workplace skills · English as a Second Language · Adult learning.** Your **casemanager**
> has information about program options and locations across Niagara."*
- ⚠ **A literacy screening administered at social-assistance intake is a disability-adjacent
  screening** — for an adult with an undiagnosed learning disability it is often the first formal
  flag anyone raises. **Its removal from the web is worth recording even though the row is thin.**
- **Likely cause, NOT verified:** Ontario's Employment Services Transformation moved Ontario Works
  employment services from municipalities to provincial Service System Managers, which fits both the
  deletion and the re-pointing of the intake tile to `ontario.ca`. **I did not confirm Niagara's SSM
  and I am not asserting it** — flagged for the verifier as the single highest-value follow-up on
  this surface, because it decides who a Niagara OW client now phones for employment help.

### The other two — recorded, content not recovered
`family-support-program.aspx` (tile text: *"Help with family-related issues, such as divorce, child
custody and legal matters"*) and `employment-addiction-services.aspx` (tile text: *"Get addiction
services support, including referral, assessment and treatment plan, if needed"*). **The tile prose
above is first-party** (it is in the live page's own commented markup) — the pages themselves I did
not recover before the Wayback rate limit; both are worth one snapshot fetch each at verification.
`grep -ic 'family support program' data/` → **lr=1, prog=1 — CHECK THE CATCHMENT before treating
that as coverage**; it is very unlikely to be the Niagara Ontario Works one.

- **Disposition: 5 × GONE (dated), 1 × false alarm (RENDERS), 1 × currency-unverified programme
  (CASTLE).** METHOD: byte/MD5 fingerprint against an invented control URL · comment-aware parse of
  the live source · Wayback CDX length-series + body reads · three parent-section pages read in body.
  **No WebSearch spent except one on CASTLE.**
