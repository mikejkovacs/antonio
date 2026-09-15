# Windsor — modality 11_pass2_gapfill — candidates and amendments

Model: claude-sonnet-5 (lead, this file). One sub-agent spawned (claude-sonnet-5, declared in
the hunt record) for the browser/JS-rendered/Cloudflare-walled leads; its output is separate
files `11b_gapfill_browser.md` / `11b_gapfill_browser_hunt.md`, cross-referenced here where its
result changes this file's status on an item.

⛔ No WebSearch used anywhere in this file's research (budget banned/exhausted per the brief).
Every fact below comes from a direct URL fetch, a PDF opened locally with pypdf, or the coe-pub
eSCRIBE POST search re-using pass 1's already-reverse-engineered `escribe_search.py`.

---

### City of Windsor Tax Relief Program — Extreme Poverty or Sickness (Section 357(1)(d.1))

⚠ **Promotion, not a fresh find.** W007's own `already_carried` field already named this exact
program in passing ("Same page, worth flagging alongside — not a separate row — see note: the
s.357(1)(d.1) 'Extreme Poverty or Sickness' relief..."), and pass 1 deliberately declined to
author it as its own row. Because W007's row text already contains "tax", "relief" and
"program", the extractor's own `already_present()` token-containment check will (correctly, by
its own stated logic) match this heading against W007 and NOT list it as a new candidate in a
dry-run — this is flagged here explicitly so a human verifier reads this block rather than
assuming the extractor's silence means nothing changed. What follows is the full six-test
evidence pass 1 chose not to gather; a verifier should decide whether this ships as its OWN row
(distinct eligibility, distinct application window, distinct outcome — cancellation, not
deferral) or as an expanded note on W007. This project's own judgment: it should ship separately
— a deferral and a cancellation are different benefits with different forms and different
outcomes for a family, and conflating them under one row would bury the sickness/disability
stream a caregiver searching "tax relief disability Windsor" needs to find.

- **What it is:** An annual property-tax cancellation/reduction program for owner-occupiers in
  extreme poverty or sickness, run alongside (but distinct from) the Tax Deferral program
  (already carried as W007). Two eligibility streams: Category 1 (income below a published
  low-income table) and Category 2 (sickness, via an optional Attending Physician's Form), both
  requiring Category 3 (asset ceiling) and Category 4 (home CVA ceiling).
- **Who runs it:** City of Windsor, Office of the City Treasurer / Property Valuation &
  Administration (municipal, direct administration; adjudicated by City Council itself, not
  delegated).
- **Which municipality/municipalities:** City of Windsor only (this is the City's own s.357
  instrument, distinct from the County of Essex's s.319 by-law that the seven lower-tier towns
  administer — already carried as W008/W038).
- **Catchment:** City of Windsor property owners, "City Wide" per the council report title.
- **Disability hook:** Category 2 (Sickness) requires "a completed Compassionate Appeal –
  Attending Physician's Form"; the Financial Disclosure Form's income-type checklist explicitly
  lists "Accident/Disability Benefits" as a recognized income source; the Attending Physician's
  Form asks whether "the illness/accident and/or treatment prescribed seriously affected the
  patient's ability to work and perform" and whether the patient will ever be able to resume
  work — i.e. this is explicitly built to accommodate a disabling illness or accident, not only
  poverty.
- **Ages:** Not age-restricted (unlike the Tax Deferral program's senior/GIS stream, this
  application form carries no age test — Category 1/2/3/4 apply to "a single residential
  property owner" of any age).
- **Cost / value:** CVA (Current Value Assessment) ceiling $168,000, confirmed maintained for a
  third consecutive cycle by council motion: "maintaining the home assessment value threshold at
  $168,000 for the 2026 Tax Relief Program – for 2025 taxes" (Sept 8, 2025 minutes) and again
  "for the 2027 Tax Relief Program; for 2026 taxes" (July 27, 2026 minutes). Real dollar
  outcomes, quoted: "approval of five (5) applications for total tax relief of $10,905" and
  "denial of thirteen (13) applications" (Sept 8, 2025, Decision CR346/2025); "approval of seven
  (7) applications for total tax relief of $16,479" and "denial of fourteen (14) applications"
  (July 27, 2026, Decision CR335/2026). Income thresholds (Category 1, family size 1–7):
  $30,526 / $38,002 / $46,720 / $56,724 / $64,336 / $72,560 / $80,784.
- **How to apply:** Submit the "Tax Relief Application - Sec 357 - 2026" form plus the
  "Compassionate Appeal – Financial Disclosure Form" (both signed, notarized-style declaration)
  and, optionally, the "Compassionate Appeal - Attending Physician's Form" (patient consents
  under PHIPA s.29 for the physician to release information to the City). Mail/email/in-person to
  Assessment Division, 350 City Hall Sq. W., Suite 410, Windsor N9A 6S1 /
  propertytax@citywindsor.ca / drop box at the counter, 8:30am–4:30pm weekdays. Council can
  delegate late-cycle approval authority to the City Treasurer "should there be a 'lame duck'
  council" (July 27, 2026 minutes) — i.e. the deadline/approval mechanics can shift year to year.
- **URLs:**
  - `https://www.citywindsor.ca/city-hall/taxes-and-assessment/tax-rebates-and-relief` —
    LOADED-OK (curl, 200, 63,825 b) — parent page linking all four forms below.
  - `https://www.citywindsor.ca/documents/city-hall/taxes-and-assessment/Tax-Documents/Tax%20Relief%20Application%20-%20Sec%20357%20-%202026.pdf`
    — LOADED-OK (curl, 200, 419,413 b; extracted with pypdf, 1 page, 3,561 chars).
  - `https://www.citywindsor.ca/documents/city-hall/taxes-and-assessment/Tax-Documents/Financial%20Disclosure%20Form%202026.pdf`
    — LOADED-OK (curl, 200, 523,869 b; pypdf, 2 pages, 4,552+2,364 chars) — the Category 1–4
    eligibility text and the income thresholds live here.
  - `https://www.citywindsor.ca/Documents/city-hall/taxes-and-assessment/ATTENDING%20PHYSICIAN%20FORM.pdf`
    — LOADED-OK (curl, note capital-D `/Documents/` path; 200, 372,544 b; pypdf, 2 pages).
  - Council operational record (application/approval counts, CVA threshold, delegation clause):
    `council_pdfs/Council_2025_09-08_Minutes.pdf` (from
    `https://www.citywindsor.ca/documents/city-hall/city-council-meetings/Council%202025/09-08/Minutes.pdf`,
    Decision CR345/2025 & CR346/2025) and
    `council_pdfs/Council-2026_07-27_Minutes.pdf` (from
    `.../Council-2026/07-27/Minutes.pdf`, Decision CR335/2026, CR336/2026, CR337/2026) — both
    LOADED-OK, downloaded and grepped locally with pypdf.
- **Contact:** Manager, Property Valuation & Administration, Suite 410, 350 City Hall Square
  West, Windsor; 519-255-6100 ext. 6170; general 311 / (519) 255-2489.
- **Currency evidence:** Two consecutive annual council decisions eleven months apart (Sept 8,
  2025 and July 27, 2026) both actively adjudicating real applications with real dollar amounts
  and denials, plus a "2026 Tax-Documents" folder path and a form file literally dated
  "Tax Relief Application - Sec 357 - 2026" — this is a live, currently-administered program,
  not a dormant by-law.
- **Confidence:** high — first-party forms opened and read in full, plus two independent
  council-minutes confirmations of the program actually being adjudicated with real numbers.
- **Modality + provenance:** 11_pass2_gapfill, item 3 of the pass-2 brief's named-gap list
  ("Forms never opened ... Windsor's s.357(1)(d.1) Extreme Poverty/Sickness tax-relief forms")
  plus item 1 (Windsor's own council business, never opened by pass 1). Pass 1's `01_municipal.md`
  had already flagged this program's existence on the same page as the Tax Deferral program
  (W007) but explicitly declined to write it up as its own row ("worth flagging alongside — not
  a separate row — see note"); this block promotes it to a full candidate given the forms and
  the council record now in hand.
- **Already carried?** `grep -i 'extreme poverty\|357(1)\|s\.357' data/local_resources.csv
  data/programs.csv` → no hits. NEW (as its own row; W007 in the register covers only the
  Tax Deferral program, a different s.319/s.357 instrument with different eligibility, a
  different application window, and a different outcome — deferral vs cancellation).

---

### Affordable Pass Program (APP) — CORRECTION to W002 (fee figures)

**What pass 1 recorded (W002, `cost` field):** "Windsor: adult 30-day pass $63.00 (vs full
~$123.50 at 49% off), youth $43.50 (Phase A figures, not re-verified this session — flag for the
extractor/verifier to re-check against a live fare page)."

**What the City's own council-approved 2025 fee schedule says, verbatim (extracted from
`council_pdfs/Council_2025_02-24_ConsolidatedAgenda.pdf`, the 2025 User Fees By-law schedule
tabled and carried at the Feb 24, 2025 Council meeting):** "Transportation City Service Adult 30
Day Affordable Pass Program (APP) N $60.18 30 Days" and "Transportation City Service Youth 30
Day Affordable Pass Program (APP) N $41.31 30 Days."

**Both sides, reconciled:** the figures differ by a few dollars ($63.00 vs $60.18 adult; $43.50
vs $41.31 youth) and are NOT simply a stale-vs-current split — the council fee schedule is
council-APPROVED but the citywindsor.ca fare page Phase A read may reflect a subsequent in-year
adjustment (HST-inclusive vs ex-HST presentation is one plausible explanation; the by-law
schedule's "N" flag in the HST column for this line was not resolved this pass) or the two
sources may simply be for different pass-cycle years. Recorded as an open discrepancy, not
silently resolved either direction — a verifier should pull the CURRENT (2026) fee by-law
schedule and reconcile before this ships.
- **URLs:** `council_pdfs/Council_2025_02-24_ConsolidatedAgenda.pdf`, from
  `https://www.citywindsor.ca/documents/city-hall/city-council-meetings/Council%202025/02-24/ConsolidatedAgenda.pdf`
  — LOADED-OK (curl, 200, 5,675,230 b; pypdf-extracted, fee schedule appears mid-document).
- **Confidence:** medium — the by-law text is unambiguous; the reconciliation with the fare page
  is not yet resolved.
- **Modality + provenance:** 11_pass2_gapfill via the council-business sweep (pass-2 brief item
  1), an unplanned bonus find from the same PDF batch, not one of the brief's named gaps.

---

### County of Essex Residential Services Homes Program — AMENDMENT to W036 (per-diem rate)

**What pass 1 recorded (W036, `cost` field):** only the resident's income cap ("Subsidized
clients keep a small allowance each month... maximum monthly income amount is $1,854.00") — the
per-diem rate PAID TO PROVIDERS was not captured; the pass-2 brief named this exact gap
("read it: what is the rate, who sets it, which homes").

**What the newly-opened County finance report says, verbatim** (Report #2026-0304-FIN-R07-MR,
"Update-City of Windsor 2026 Budget-Residential Services Homes (RSH) Per Diem Rate," Essex
County Council, March 4, 2026):
> "As part of the 2026 Budget process, County Council approved the inclusion of $309,620 (April 1
> to December 31, 2026) to fund a potential increase in the RSH per diem rate from $60 to $65 per
> resident per day. This approval was conditional upon the City of Windsor approving and funding
> the same increase within its 2026 Budget... The City has approved an increase to the RSH per
> diem rate to $65, effective April 1, 2026... The intent was to ensure the continued financial
> viability of RSH providers and maintain the County's established 226-bed capacity."

**Who sets it:** the rate is set JOINTLY — the County of Essex funds its share from municipal
levy (report confirms "no additional County funding is required beyond what has already been
approved") and the City of Windsor separately approves and funds a matching increase in its own
budget; neither body can raise the rate alone. **Capacity:** 226 beds county-wide (this updates
Phase A's own uncertainty — Phase A's original County page said "11 homes provide housing to more
than 200 people," and this report gives the precise current figure, 226 beds). The report also
names the reason for the increase: "inflationary pressures, wage increases (including minimum
wage impacts), food and utility cost escalation, and higher mortgage renewal rates," and that the
City separately continues to give the County "$2.4 million in HPP funding for the period April
2026 to March 2027 to support the County's homelessness programs" (Homelessness Prevention
Program, a related but distinct funding stream).
- **URL:** `https://coe-pub.escribemeetings.com/FileStream.ashx?DocumentId=28388` — LOADED-OK
  (curl with browser UA, 200, `content-type: application/pdf`, 185,088 b; filename header itself
  named the report: "2026-0304-FIN-R07-MR-Update-City of Windsor 2026 Budget-Residential Services
  Homes (RSH) Per Diem Rate.pdf"). pypdf-extracted in full, 3 pages, all read.
- **Currency evidence:** dated March 4, 2026, reporting a rate change effective April 1, 2026 —
  current within this project's timeframe.
- **Confidence:** high.
- **Modality + provenance:** 11_pass2_gapfill, pass-2 brief item 2 (named explicitly: "The
  County's RSH per-diem PDF ... read it").
- **Already carried?** Confirmed via W036's existing `already_carried` field: hits exist only for
  Ottawa's differently-scoped program; this is an amendment to the existing Windsor-Essex row,
  not a new one.

---

### Lola's Round Table — CORRECTION to W083 (this is the SAME org as pass 1's "Lola's Round Table"; name-spelling caught by the extractor dry-run, not by reading)

⚠ Caught only by running the extractor dry-run, exactly as the brief warns: this pass initially
drafted the block below as a brand-new candidate under the org's own homepage spelling,
**"Lola's Roundtable"** (one word). The dry-run's `already_present` check found nothing — until a
manual `grep -i lola` against `windsor_pool_v2.csv` (not just `data/`) turned up **W083, "Lola's
Round Table"** (two words), already found by pass 1's `06_snowball.md` via the JMCC rec guide's
"Respite Services for Adults" listing. Same organisation, same URL family, two different spellings
in two different sources. Renamed to match W083's exact register spelling so this merges instead
of duplicating.

**What pass 1 recorded (W083):** catchment "Windsor-Essex (per the JMCC rec guide's 'Respite
Services for Adults' listing)... Own meta description: 'Developmental Services & Programs.'"
Disability hook: "Developmental disability (by name/meta description); exact eligibility text not
captured this pass." Ages/cost/route: "Not captured this pass" (all three). URL:
`lolasroundtable.com/` — 200 LOADED-OK; `dateModified: 2025-12-08`. Contact: "Not captured this
pass — follow-up." Confidence: medium.

**What this pass adds, first-party, quoted from the org's own current home page (real content,
not a meta tag):**
> "Lola's Roundtable provides group respite services for adults with disabilities, offering a
> supportive and engaging environment to foster friendships and build social connections beyond
> paid caregivers. Our program emphasizes independence, social skill development, and meaningful
> interactions with peers and the broader community... Lola's Roundtable is dedicated to creating
> and fostering meaningful experiences that empower individuals with disabilities to reach their
> fullest potential."

- **Contact (new):** 69 Talbot St N, Essex, ON N8M 1A2 · 519-999-8617 (pass 1 had none).
- **Which municipality (new/sharper):** Town of Essex (physical address) — pass 1 only had
  "Windsor-Essex" by inference from the JMCC guide's regional listing; the org's own site
  narrows the physical location to Essex specifically. Wider catchment is not itself enumerated
  on the pages read this pass — a follow-up should open "Apply for Programs" to check for a
  residency test.
- **Disability hook (sharper):** pass 1 had "developmental disability... exact eligibility text
  not captured"; the current site's own language is broader — "adults with disabilities"
  generally, not developmental-disability-specific — a genuine sharpening, not a contradiction
  (a 2025-12 meta description reading "Developmental Services" vs a 2026-09 homepage reading
  "adults with disabilities" is plausibly just narrower marketing copy at one point in time; flag
  for a verifier rather than silently picking one).
- **Ages (new):** Adults (no numeric band published).
- **Cost / value (new, partial):** Not fully captured — a "Payment Methods" footer note ("All
  prices are listed in Canadian dollars") implies a paid program, not free; the actual fee is
  still not captured, same gap pass 1 had.
- **How to apply (new):** "Apply for Programs" link in the site header; a password-protected
  "Let's Get Started" area also exists (likely for already-approved families) — the public
  application route itself was not opened this pass (time-boxed).
- **URLs:** `https://lolasroundtable.com` — LOADED-OK (curl, 200, 301-redirected from a
  bare-domain probe to itself; 150,394 b raw / 2,595 b after stripping script+style, WordPress) —
  same domain family as pass 1's `lolasroundtable.com/`, confirming this is the same org, not a
  coincidentally-similar name.
- **Currency evidence (sharper):** footer "© 2026 Lola's Roundtable" (up from pass 1's
  `dateModified: 2025-12-08`); live "Apply for Programs" and "Donate" calls to action; an Annual
  Golf Tournament event page with registration/sponsorship sub-pages in the nav.
- **Confidence:** medium-high (up from medium) — first-party existence, disability hook and
  contact are now solid; catchment enumeration and fee are still not captured.
- **Modality + provenance:** 11_pass2_gapfill, pass-2 brief item 13_pass2_index_snowball's named
  lead list (this org's name — under its OWN spelling — also appears in that list, which is
  exactly what sent this pass looking for it independently of realizing it was already W083 until
  the extractor/grep check caught the duplicate).
- **Already carried?** `grep -i lola data/local_resources.csv data/programs.csv` → no hits (org
  not yet in shipped data — correct, matches W083's own note); `grep -i lola
  notes/w2_pool/windsor/windsor_pool_v2.csv` → **W083, "Lola's Round Table" — ALREADY IN THE
  POOL.** This block is a correction/amendment to W083, not a new row.

---

### Rose City Riot (ParaSport club — wheelchair basketball) — AMENDMENT to W080

**What pass 1 recorded (W080):** existence and disability hook only, via the site's own meta
description; "contact/fee/eligibility detail is a follow-up before shi[pping]"; "Not captured
this pass" for ages, cost, route and contact; "Not independently dated this pass" for currency.

**What this pass adds, first-party, quoted:**
> "The Rose City Riot Parasports Club is a volunteer-run organization striving to bring
> accessible sports opportunities to Windsor and Essex County. Founded by players from the now
> defunct LaSalle Lightning Wheelchair Basketball Team, Rose City Riot membership is open to
> those both with and without physical disabilities. Our basketball program is open to
> individuals of all ages and levels of experience. A limited number of sports chairs are
> available for members to use. The ability to self-propel is required."

- **Contact (new):** phone (519) 562-7100, found on `/about` (no email published there; a
  "Contact Us" form/page exists in the nav but was not separately opened).
- **Ages (new):** "all ages and levels of experience" — no numeric band, membership open to
  non-disabled players too (an inclusive/mixed club, not disability-exclusive).
- **Route (new):** "Interested individuals are invited to attend a practice ... Book a Demo" — a
  come-and-try model, not a formal referral/application.
- **Currency evidence (new):** an active September 2026 events calendar and a current news item
  ("OCA Features Rose City Riot Coach") dated within this project's live window — the club is
  currently operating, not dormant (the footer copyright year "© 2024" is stale relative to the
  content and should not be read as the currency signal; the news/calendar dates are).
- **URLs:** `https://rosecityriot.ca` — LOADED-OK (curl, 200, 41,028 b); `https://rosecityriot.ca/about`
  — LOADED-OK (curl, 200).
- **Confidence:** high (up from medium).
- **Modality + provenance:** 11_pass2_gapfill, pass-2 brief item 13_pass2_index_snowball's named
  lead list.

---

### Windsor-Essex Down Syndrome Association ("Up About Down") — AMENDMENT to W069 (contact)

**What pass 1 recorded:** "Contact: Not captured this pass — needs a follow-up fetch of a contact
page."

**What this pass adds, first-party, quoted from the org's own Contact page:**
> "Mailing Address: The UPS Store C/O The Windsor-Essex Down Syndrome Association, 5060 Tecumseh
> Road East, PO Box 206, Windsor, ON N8T 1C1. Email: info@upaboutdown.org."

No phone number is published anywhere on the Contact page — this is a stated absence, not a
missed find (the page carries only a mailing address, an email, and a contact form).
- **URL:** `https://upaboutdown.org/contact/` — LOADED-OK (curl, 200, 386,615 b raw / 5,343 b
  after stripping scripts).
- **Confidence:** high for the address/email; the absence of a phone number is itself confirmed
  at the grain of this one page.
- **Modality + provenance:** 11_pass2_gapfill, pass-2 brief item 8 ("Contacts never captured:
  Windsor-Essex Down Syndrome Association...").

---

### Brain Injury Association of Windsor Essex County (BIAWE) — AMENDMENT to W070 (contact)

**What pass 1 recorded:** "Contact: Not captured this pass."

**What this pass adds, first-party, quoted from the org's own Contact page:**
> "Mailing address only: 1100 University Ave W, Windsor ON N9A 5S7. info@biawe.com. Phone:
> (519) 981-1329."

- **URL:** `https://biawe.com/contact/` — LOADED-OK (curl, 200, 119,591 b).
- **Confidence:** high.
- **Modality + provenance:** 11_pass2_gapfill, pass-2 brief item 8.

---

### Children First in Essex County — CORRECTION to W049 (Kingsville office)

**What pass 1 recorded (W049, `catchment` field):** "A passing 'Windsor and Kingsville'
reference on the org's own About page is UNCONFIRMED — the org's own /contact/ page lists ONLY
the Windsor address (105-2565 Ouellette Ave)... Kingsville office left UNCONFIRMED / flagged for
phone check" (the Kingsville-office WebSearch query that would have settled this hit the
tree-wide exhausted WebSearch budget last pass).

**What this pass found, first-party, quoted from the org's own HOME page (a different page from
the `/contact/` page pass 1 checked — this is the actual resolution, not a repeat of the same
dead end):**
> "Meet You Where You Are. Our main office is located at 2565 Ouellette Avenue in Windsor, and we
> are also located at 1620 Jasperson Drive in Kingsville by appointment only."

**Both sides reconciled:** the Contact page genuinely lists only the Windsor address (confirmed
again this pass) — but the Home page's separate "Meet You Where You Are" section confirms the
Kingsville location is real, current, and simply not duplicated onto the formal Contact page.
Ship BOTH: Windsor is the main office (all formal correspondence), Kingsville (1620 Jasperson
Drive) is a genuine by-appointment-only satellite.
- **URL:** `https://www.children-first.ca/` — LOADED-OK (curl, 200; the Kingsville sentence sits
  in the page body, not behind any JS gate — a plain fetch was sufficient).
- **Confidence:** high (up from "unconfirmed").
- **Modality + provenance:** 11_pass2_gapfill, pass-2 brief item 8 ("Children First's claimed
  Kingsville office").

---

### Windsor After Stroke (March of Dimes Canada) — weekday RESOLVED

**What pass 1 recorded (in `04_provlocal.md`'s sub-agent A hunt record, not written as its own
register row):** a conflict between a directly-fetched page ("Second Tuesday of each month,
2-4pm") and an earlier WebSearch-engine paraphrase that said "Thursday" — flagged as
unresolved, not silently picked.

**Re-fetched this pass, same page, same quote confirmed verbatim:**
> "Dates & Times: Second Tuesday of each month, from 2 pm – 4 pm. Who would benefit from this
> group? Anyone living in Windsor Essex and the surrounding area who has been impacted by
> stroke."

**Resolution: TUESDAY is correct** — the org's own current page is unambiguous and was read
twice, by two different agents, on two different passes, with the same result. The "Thursday"
value was a WebSearch-engine artifact and should not be carried anywhere.
- **What it is / Who runs it:** A peer support group for stroke survivors, operated by March of
  Dimes Canada (already carried org, W056) under its "After Stroke" program brand.
- **Which municipality/municipalities:** Windsor (meeting location not captured this pass).
- **Catchment:** "Anyone living in Windsor Essex and the surrounding area who has been impacted
  by stroke" (org's own words).
- **Disability hook:** stroke-impact peer support, explicit.
- **URL:** `https://www.afterstroke.ca/supportgroups/windsor-after-stroke/` — LOADED-OK (curl,
  200).
- **Confidence:** high on the weekday; the venue/registration route was not re-captured this pass
  (out of scope for this specific gap).
- **Modality + provenance:** 11_pass2_gapfill, pass-2 brief item 8 ("the Windsor After Stroke
  weekday").
- **Already carried?** Parent org March of Dimes Canada is W056; this specific support-group
  detail is a sub-fact of that row, not a separate candidate.

---

### Essex County Council decision that ended LTW (Leamington-to-Windsor) transit funding

Not a new resource/program row — this closes a named geography/absence gap from Phase A and the
pass-2 brief item 10 ("the County decision that actually ended LTW funding"), and belongs beside
the transit trap-2 findings already in `00_phase_a.md` and the register's transit rows.

**Sequence of County Council decisions on the record, most recent first:**
1. **October 1, 2025, Essex County Council, Decision 285-2025** (Moved By Larry Verbeke,
   Seconded By Joe Bachetti): "That County Council approve up to $130,000 in the 2026 Budget
   toward funding the Leamington to Windsor Transit operating deficit from the Rate Stabilization
   Reserve." **In Favour (6): Joe Bachetti, Sherry Bondy, Hilda MacDonald, Dennis Rogers, Rob
   Shepley, and Larry Verbeke. Opposed (7): Tracey Bailey, Chris Gibb, Gary McNamara, Crystal
   Meloche, Michael Prue, Kirk Walstedt, and Mark Carrick. LOST.** — this is the actual decision
   that left LTW with no approved 2026 funding, directly explaining the service's 2026-04-30 end
   date that Phase A sourced only from leamington.ca/kingsville.ca's own pages.
2. **February 5, 2025, Essex County Council, Decision 040-2025** (Option B, Moved By Chris Gibb,
   Seconded By Michael Prue): "That County Council approve the funding of 50% of the 2025 net
   operating deficit costs of the LTW regional transit service up to a maximum of $100,000 ...
   Transfer from the Rate Stabilization Reserve." **Carried 8–5.** — this is the 2025 bridge
   funding pass 1's sub-agent had already found; a companion motion, **039-2025 (Option A, a
   50%-County-only alternative), LOST 3–10** at the same meeting.
3. Same Feb 5, 2025 meeting, Report 2025-0205-IPS-R03-AB stated plainly, first-party, quoted:
   "If the County does not proceed with support for this service, the line will cease operating.
   Grant funding has come to an end, and there is not currently another option available for
   funding the service" — confirming LTW had no funding source of its own by 2025 and was
   entirely dependent on this annual County vote.
- **URLs:** `oct1_2025_minutes.pdf`, from
  `https://coe-pub.escribemeetings.com/FileStream.ashx?DocumentId=27661` — LOADED-OK (curl,
  browser UA, 200); `ltw_feb5_2025_minutes.pdf`, from
  `https://coe-pub.escribemeetings.com/FileStream.ashx?DocumentId=26406` — LOADED-OK (same
  method). Both found via the eSCRIBE hidden-POST full-text search (reused pass 1's own
  `escribe_search.py`, host `coe-pub`, terms `"Leamington-Windsor"` and `"LTW transit"`, both
  since `2024-01-01`), not WebSearch.
- **Confidence:** high — primary meeting minutes, roll-call votes, verbatim quotes.
- **Modality + provenance:** 11_pass2_gapfill, pass-2 brief item 10, verbatim: "the County
  decision that actually ended LTW funding (not the Oct-2025 bridge)" — resolved: it IS the
  Oct-2025 (specifically Oct 1, 2025) decision, just the LOSING vote on the NEXT year's funding,
  not a bridge. Both records are real and both matter — the Feb 2025 vote funded 2025, the Oct
  2025 vote failed to fund 2026.

---

### Kingsville "Union" alias — RECOMMEND DROP (unsourced)

Phase A flagged "Union" as an unsourced alias item for Kingsville, Wikipedia-only. This pass ran
a full-text search of Kingsville's own 2023 Official Plan (192 pages, pypdf-extracted in full,
not sampled) for "Union" — **zero hits naming "Union" as a hamlet or settlement.** The only two
occurrences of the string "Union" in the entire document are infrastructure names: "Union IPZ-1,
IPZ-2, IPZ-3" (Intake Protection Zones, a drainage/wellhead-protection designation) and the
"Union Water Treatment Plant located south of the Hamlet of Ruthven." Kingsville's own
`our-town/history/` page (re-fetched this pass) also carries zero mentions of "Union" as a place.
- **URLs:** `https://media-003-ca.cdn.govstack.com/kingsville-ca/media/debm014y/official-plan-2023.pdf`
  — LOADED-OK (curl, 200, 6,078,281 b; pypdf full-text search across all 192 pages);
  `https://www.kingsville.ca/our-town/history/` — LOADED-OK (curl, 200; zero hits for "Union").
- **Confidence:** high that "Union" is not a Kingsville settlement name in either of the town's
  own authoritative documents — recommend the alias list DROP "Union" rather than carry it
  unsourced, per the brief's own rule ("do not ship without a source").
- **Modality + provenance:** 11_pass2_gapfill, pass-2 brief item 14 ("Kingsville 'Union' (a
  first-party source or drop)").

---

### Amherstburg / Tecumseh council record on the s.319 tax-relief non-publication

Not a candidate — closes the pass-2 brief's item "any 2025–26 council record on
Amherstburg's/Tecumseh's non-publication of the s.319 relief."

**Amherstburg** is on eSCRIBE (`pub-amherstburg`). Ran the same hidden-POST full-text search
(`escribe_search.py`, reusing pass 1's tool) for `"tax relief"` and `"319"`, both since
`2024-01-01`. **`"319"` returns zero records** (`iTotalRecords=0`) — the by-law number has never
appeared in any Amherstburg council agenda, minutes, or report in the platform's indexed history.
`"tax relief"` returns 399 total records but every one of the 20 most relevant (date-sorted)
is about the Municipal Accommodation Tax (a hotel tax, unrelated), routine tax-rate by-laws, or a
Heritage Tax Rebate program (a different, architecture-conservation instrument) — **zero hits
relate to the County's s.319 low-income/disability property-tax-relief by-law.** Verified absence
at the grain of Amherstburg's own full council-business text index, 2024–present: the Town's
council has never discussed, adopted a local implementing motion for, or explained its own
non-publication of the s.319 by-law on its public agenda or minutes record.

**Tecumseh** is NOT on eSCRIBE (Govstack/eSolutions CMS; its site search is a client-side Google
CSE widget that returns an empty shell to `curl`, per pass 1's own platform table — unchanged this
pass, not re-probed with a browser given the sub-agent's remaining capacity was spent on its own 9
items). **This sub-item STAYS OPEN for Tecumseh**: no equivalent full-text enumeration route was
available without a browser session, and none was spent on it this pass.
- **URLs / method:** `escribe_search.py pub-amherstburg "tax relief" 2024-01-01` and
  `escribe_search.py pub-amherstburg "319" 2024-01-01` (the hidden `GetSearchData.asmx/GetSearchMeetingData`
  POST endpoint, zero WebSearch cost) — both LOADED-OK.
- **Confidence:** high for Amherstburg's absence; Tecumseh unresolved.
- **Modality + provenance:** 11_pass2_gapfill, pass-2 brief item 14 ("Records: ... any 2025–26
  council record on Amherstburg's/Tecumseh's non-publication of the s.319 relief").

---

### N8L router gap (Belle River / Lakeshore) — report only, no new fact

Per the pass-2 brief's own instruction ("the N8L router gap (report only)"), this is a restatement,
not new research: Phase A already fully documented that seven N8L postal-code probes against the
Ontario Health atHome `FindMyRegion` router all return `HTTP 404, empty body` (two sourced real
addresses plus five FSA fillers), while the older rural code covering the same street
(N0R 1A0, Belle River) and every surrounding code correctly return Erie St. Clair. The crosswalk
value (Erie St. Clair for Lakeshore) is unaffected and safe to ship; the practical note for a
Belle River family using the router's own postal-code lookup box is that an N8L code will return
nothing and the family should be told to phone 1-888-447-4468 instead. No new tool calls were
spent confirming this — Phase A's finding stands and is not re-litigated here.
