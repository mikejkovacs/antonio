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
