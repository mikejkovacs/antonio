# York W0P2 — CORRECTIONS from FINDER 16 (axes Z1 + Z2)

Every correction below is diffed against the row **as it stands in `data/`**, with the carried
field quoted, or is explicitly marked **UNVERIFIED-AGAINST-ROW**. `data/` was read directly at
**2026-08-19 21:52**. **Nothing under `data/` was edited.**

---

## C-16-1 ⭐ `prog_york_mobility_on_request` — the carried fare figures are PRE-INCREASE and the row's own note says the increase was coming

**Carried field, quoted verbatim from `data/programs.csv` (read 21:52):**
> `typical_annual_value_notes` = *"Fare is the same as a regular YRT trip (**$4.12 PRESTO / $4.50
> cash** adult, as of 2026; **YRT fares increase July 1, 2026**). No separate registration fee.
> There is no standalone fare page for paratransit — the fare lives on the general YRT fare chart."*
> `last_verified_date` = **2026-06-15**

**What the source now says (first-party, loaded 21:47):**
`https://www.yrt.ca/en/fares-and-passes/fare-chart.aspx` — curl + browser UA, HTTP 200, 106,103 B.
Banner, verbatim: *"**Fares increased on July 1, 2026.** Learn more about the fare changes."*
The published table, verbatim:

| Payment method | Adult | Youth | Senior | Child |
|---|---|---|---|---|
| **PRESTO** | **$4.24** | $3.29 | $2.60 | $2.60 |
| **Cash, Credit or Debit** | **$4.65** | $4.65 | $4.65 | $4.65 |

**The diff:** carried **$4.12 / $4.50** → live **$4.24 / $4.65**. The row was verified 2026-06-15,
*before* the July 1 increase it itself predicted, and has not been re-verified since.

**Why it is worth a correction rather than a shrug:** the row's own note is a **dated trigger that
has now fired** — this is exactly the event-trigger case the freshness commitment exists for. It also
propagates: `prog_york_tap`'s value is expressed as *"50% off the adult single-ride PRESTO fare"*,
so TAP's real-world value moved with it.

**Also correctable on the same fetch, and cheaper than a second visit:** the row's
`typical_annual_value_notes` says *"There is no standalone fare page for paratransit — the fare lives
on the general YRT fare chart"*. **Confirmed still true** — the fare chart carries no paratransit
line. No change needed; recorded so the next agent does not re-derive it.

**Confidence: HIGH.** First-party, dated, on the operator's own fare chart.

---

## C-16-2 `loc_ctn_simcoe_york` — the carried row does not know CTN holds money for families

**Carried fields, quoted from `data/local_resources.csv` (read 21:52):**
> `plain_language_summary` = *"CTN is the children's treatment network for York Region and Simcoe
> County — rehab, diagnostic and autism-diagnosis services for kids and youth. Its SmartStart Hub is
> a single front door, and its Coordinated Service Planning builds one 'Single Plan of Care' …"*
> `notes` = *"Children's treatment network (ctc_name in the crosswalk). Host/lead agency is YSSN.
> SmartStart Hub single point of access 1-866-377-0286 … Birth–19 (to 21 if in school)…"*
> `last_verified_date` = **2026-06-15**

**The gap (additive, NOT a contradiction):** neither field, nor any other field on the row, mentions
the **CTN Family Fund** — quoted from `ctnsy.ca/About-Us/CTN-Family-Fund.aspx` (LOADED-OK 21:50):
*"The CTN Family Fund helps address some of these pressures by providing modest, financial support
for essential needs not fully funded through other sources"* … *"Support may be used for items such
as transportation to appointments, therapeutic or safety equipment and some medications"* … *"If you
are a family that would like to apply for support from the CTN Family Fund, please **talk with one of
your current service providers**."* Contact **CTNfamilyfund@ctnsy.ca**.

**Instruction:** this is a **§4A-gated edit** if it becomes a served field — Antonio currently
presents CTN purely as a *routing* body, and adding "it also holds a discretionary fund you can only
reach through your provider" changes what the model will say about money. Treat as an extension of
`loc_ctn_simcoe_york` **or** as a new program row; **do not author a duplicate CTN resource row.**

**Confidence: HIGH** on the fund's existence, route and contact; **MEDIUM** on operation (no caps,
no criteria, no disbursement figures are published anywhere public — the policy lives on CTN's
provider-only Network Hub).

---

## C-16-3 Sub-agent A cites the **superseded** YRP Vulnerable Person Registry URL — the exact path critic #3 told the sweep not to store

**The claim on disk (`16_sub_a_z1_fire.md`, §1, written 21:5x):** the summary line points a
non-Vaughan York family to *"York Regional Police's regional Vulnerable Person Registry
(`yrp.ca/en/community/vulnerable-person-registry.asp`)"*.

**What critic #3 established (`15_critic3.md` F3-1, read in full 21:39):** the live path is
`yrp.ca/reports-and-services/registration-services/vulnerable-person-registry` (LOADED-OK by the
critic at 21:25) and — quoted from that file — *"⚠ Old path `yrp.ca/en/community/vulnerable-person-
registry.asp` still circulates (Vaughan's own fire page links it) — **store the new path**."*
Critic #3 also recorded that a guessed `/en/…aspx` variant **404s**: *"the live tree drops `/en/` and
`.aspx`."*

**Fix:** in any fold-in of Z1, replace the `.asp` URL with the live path. **This is a small error
with a real mechanism behind it** — the stale `.asp` URL is *published by Vaughan's own fire page*,
so an agent reading municipal fire pages (which is precisely what sub-agent A did) will keep
re-acquiring it from a first-party source. Worth a standing note, not just a one-off fix.

**Confidence: HIGH.** UNVERIFIED-AGAINST-ROW — I did not re-load either YRP URL myself; this
correction is a disk-to-disk diff between two files in this pool, not a new web finding.

---

## C-16-4 RUNBOOK / STRUCTURAL — `centralyorkfire.ca` does not resolve; Central York Fire Services is `cyfs.ca`, and it is ONE service for TWO towns

**Established by sub-agent A** (file read back by me at 21:53), from both towns' own pages:
> *"Central York Fire Services (CYFS) is a full time Fire Department that provides protection to the
> **Town of Aurora and the Town of Newmarket**, in York Region, Ontario, Canada. CYFS serves a
> combined population of approximately 146,000 and covers an area of 90 square kilometres."*
> — `newmarket.ca/resident-services/emergency-services-preparedness/fire-police`, LOADED-OK, 135 KB
> *"On January 1, 2002, the Aurora and Newmarket Fire Departments officially joined forces to form
> Central York Fire Services (CYFS)."* — `aurora.ca/town-services/central-york-fire-services/`, LOADED-OK

⚠ **`centralyorkfire.ca` DOES NOT EXIST** — curl exit 6 / HTTP 000, DNS does not resolve. The live
host is **`cyfs.ca`**. Contact: **984 Gorham Street, Newmarket ON L3Y 1Y8 · 905-895-9222 ·
info@cyfs.ca** (from `aurora.ca/town-services/emergency-preparedness/fire-and-emergency-services/`,
LOADED-OK).

**Why this is a correction and not trivia:** every "nine municipalities × one service each" sweep
shape on this pool silently assumes nine independent fire services. **There are eight** for the nine
lower tiers (Aurora and Newmarket share CYFS) — plus a **tenth body inside York Region that belongs
to none of the nine**: **Georgina Island Fire Department** (Chippewas of Georgina Island First
Nation), named on Wikipedia's York fire-service list and **unswept by anyone**. The Georgina Island
jurisdiction has already bitten this sweep once — Georgina Island ODSP-ES is the standing three-null
open item (critic #3, C3-8). **UNVERIFIED-AGAINST-ROW:** no `data/` row is contradicted; this is a
geography-crosswalk-adjacent structural note.

**Confidence: HIGH** on CYFS; **MEDIUM** on the Georgina Island fire service (single source, not
independently corroborated, and I did not load it).

---

## NOT CORRECTED — checked and found sound (do not re-litigate)

- **`prog_york_tap`'s anti-double-dip rule** — quoted carried prose: *"NB this excludes ONLY those
  already getting OW/ODSP transit help; being on OW/ODSP per se does NOT exclude you; it is an
  anti-double-dip rule, the inverse of the Peel/Halton OW/ODSP auto-qualify bypass."* Nothing on
  YRT's live fares-and-passes tree contradicts it; the section's own words are *"YRT offers **two**
  special discount programs"*, consistent with the carried row. **No change.**
- **`prog_york_yrt_support_person_card`** — the 10-year validity, the Part-B health-professional
  certification and the free card are all consistent with what YRT publishes today. **No change.**
- **`prog_york_homemakers_services`** — Toronto's Homemakers and Nurses Services analogue is
  carried; no gap, no contradiction. **No change.** (The row's `age_max: 65` against its own note
  *"No age cap published"* is the standing V1 population bound, not a data error.)
- **The absence of a disability fare on YRT** (extract record 10) **contradicts no carried row** —
  no York row claims one. It is additive.

---

## FROM SUB-AGENT B (Ontario Works benefit items) — file read back by me in full at 21:59–22:02

## C-16-5 ⭐⭐ `york.ca`'s on-site search does NOT index PDF text — which QUALIFIES pool row Y240 and every other York absence-by-search

**The pool claim (Y240, read 21:39):** *"York Region publishes NOTHING on hearing aids, prosthetics,
the ADP consumer share, medical transportation, guide dogs or employment expenses — ABSENCE OF
PUBLICATION"*, resting on *"THREE COMPLETE ENUMERATIONS OF REGION-PUBLISHED INDEXES"*: the
`/support/ontario-works/` pages, the **3,292-URL sitemap**, and the **582-item `/resource/` index**.

**What sub-agent B measured, three ways:** the phrases **"clergy honorarium"** and **"Bereavement
Authority"** — both verbatim in York's own May-2025 Funerals handbook (`/media/96421`) — and
**"refractive error"** — verbatim in York's Vision Care Fee Schedule (`/media/108786`) — each return
**0 results** on `york.ca/search?search=…`. The one `"AccertaWorX"` hit is the **HTML page** that
links the dental handbook, not the PDF.

**The correction:** an absence established from york.ca's on-site search is an absence **from HTML
pages only**. Neither the sitemap nor the `/resource/` index reaches a `/media/<id>/download`
document that is **attached to a page rather than filed as a resource node** — and that is exactly
where York's operational prose lives. **Y240's conclusion is not overturned in substance** (B ran
four independent legs per item and still found no York figure for guide dogs, medical transportation
or prosthetics) **but its stated METHOD is weaker than it claims, and two documents were recovered
from the unreached space** — see C-16-6 and C-16-7. **Fix: keep Y240's finding, restate its method
as "absent from York's HTML estate and from the two indexes", and record that the `/media/` space is
only enumerable by following anchors out of raw HTML.**
**Confidence: HIGH.** Reproduced on three distinct phrases from two different York PDFs.

---

## C-16-6 ⭐⭐ A benefit that QUIETLY ENDED and is still being offered on a live-linked York document

**No carried `data/` row is contradicted — UNVERIFIED-AGAINST-ROW by construction**: Antonio carries
**no** York Full-Time Employment Benefit row. This is a correction to the *landscape*, and a warning
to whoever builds the York OW rows.

**Link 1 — the provincial rule.** OW Policy Directive **7.1** (LOADED-OK, **Updated: May 20, 2026**),
footnote 3, quoted: *"**Effective March 1, 2025, the Full-time Employment Benefit is no longer
available in Integrated Employment Services (IES) sites.**"* Directive **7.4** (LOADED-OK, 144,232 B):
*"**The Full-Time Employment Benefit (FTEB) is not available in the IES sites.**"*
**Link 2 — York is an IES site.** WCG Canada to York Region's Human Services Planning Board,
2022-09-16 (`yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=36897`, PDF-EXTRACTED,
1,016,288 B, 12 pp): *"Awarded the contract as Service System Manager for the Employment Services
Transformation contract in the **York region catchment**."*
**Link 3 — York still publishes it.** The **York Region Job Search Handbook**
(`york.ca/media/80791/download`, 21 pp), linked **today** as a Related Resource from the live page
`york.ca/support/ontario-works/moving-towards-employment`: *"If you will be working full time you may
be eligible for a one-time benefit, depending on what you need to start your new job, such as the
cost of uniforms, safety equipment, tools, etc."*

**→ Telling a York family "you can get help with work boots when you start the job" has been wrong
since 2025-03-01.** What replaced it (Directive 7.4, quoted): the **Participation Benefit–OEEAAB**,
*"up to **$253** in a 12-month period"*, tied to *"an approved employment assistance activity"*
rather than to starting a job — **different trigger, different money, different name** (the old FTEB
was up to **$500**).

⚠ **The same document is HALF-CURRENT, and that is the sharper finding.** Its *other* sentence —
*"you may still be eligible to receive benefits for up to six months, which could include a drug
card, dental and vision care. These benefits could only be available if your employer is not
offering them"* — **B tested against Directive 7.3 (updated 2026-04-14) and it SURVIVES.** One
sentence right, the sentence beside it now wrong, in a 2014 document York links as current guidance.
**A builder must not treat the handbook as wholesale current or wholesale stale.**

⭐ **I closed one of B's own open items against disk, and it did not resolve the way B hoped.** B
marked *"who the York SSM is today"* UNRESOLVED. **Pool row Y187 already carries it — "Employment
Ontario Service System Manager for York Region — WCG Services", SHIP** (read 21:59:50) — sourced to
**the identical eSCRIBE document, DocumentId=36897**, which Y187 reached via `r.jina.ai` after a 403
where B used curl + a browser UA (**both routes work — record both**). ⚠ **But Y187 shares B's doubt
rather than settling it**, in its own currency cell: *"⚠ THE QUOTED TERM IS 'April 2022 – March 2024
+ 2 years extension period' — base plus full extension runs to MARCH 2026, WHICH IS NOW PAST. The
contract's current status is a genuine open question and must not be papered over."* **Two agents
independently hit the same wall on the same document — a convergence signal, not a gap.** Build
instruction: say *"no longer available in York"* and **name no current provider**.
**Confidence: HIGH** on the provincial rule and on York's IES status; **MEDIUM** on the composite,
for the contract-term reason above. Phone item filed.

---

## C-16-7 ⭐ `Y238` (Breast Pump Discretionary Benefit) — the "NOWHERE ELSE" claim is REFUTED by a document on york.ca

**The pool claim (Y238, read 21:39, disposition PHONE):** *"NO-ELIGIBILITY-PROSE — the program is
NAMED on the Region's own Ontario Works benefits page **AND NOWHERE ELSE**. No criteria, cap, form or
child page exists anywhere on york.ca, **checked against the COMPLETE 3,292-URL sitemap and the
582-item /resource/ index**."* Finder 03 §5 and Finder 08 §3A carry the same conclusion.

**What sub-agent B recovered:** `york.ca/media/113011/download?attachment` — **PDF-EXTRACTED** (curl
+ browser UA, HTTP 200, `application/pdf`, **132,793 bytes**, 2 pages, pypdf). PDF `/Title` =
*"Breast Pump Discretionary Benefit Application"*, **CreationDate 2023-04-04**. It is the **Breast
Pump Discretionary Benefit Information Sheet**, and it carries eligibility prose, the assessors, a
**monthly-reassessment rule** and a **free collection kit**. **It is linked directly from the OW
benefits page as the anchor text of the fourth bullet** — the anchor no prior finder followed.

**Why it happened, and it is C-16-5 in action:** Y238's method was exactly the two index enumerations
that **cannot see the `/media/` space**. The sitemap and `/resource/` index were complete *for what
they cover*. **The claim "nowhere else on york.ca" was true of the indexes and false of the site.**

**Fix:** Y238 moves from **PHONE (everything unknown)** to **SHIP-with-one-gap** — eligibility, route
and mechanics are now documented; **only the cap or amount is still missing** (phone item filed).
⚠ **One substantive nuance B flagged: the benefit is recipients-only**, which **cuts against** the
open-door pattern Y164 establishes for York's dental and funeral benefits. Do not generalise York's
"the door is open to non-recipients" finding across the whole benefit set.
**Confidence: HIGH** (first-party York document, extracted, with a creation date).

---

## C-16-8 RUNBOOK — eSCRIBE HAS a working full-text search API, and it indexes PDF bodies

**Refutes a prior finding on this pool** that eSCRIBE offers no search endpoint.
**Endpoint:** `POST https://yorkpublishing.escribemeetings.com/GetSearchData.asmx/GetSearchMeetingData`
— returns **200 JSON** (500 twice while B was learning the parameters). B **validated it against a
control**: Finder 08's "Home Repair Program" query returns **1 record**, matching the known result.
Unlike york.ca's Solr, **it indexes PDF bodies** — so it reaches council-package attachments that no
municipal site search can see.
**Value:** this is the instrument for every future "did a benefit schedule or a cap ever go to
council" question, on any Ontario municipality using eSCRIBE. Pair it with the standing rule that
eSCRIBE **403s WebFetch and returns 200 to curl with a browser UA**.
**UNVERIFIED-AGAINST-ROW** — a method finding; no `data/` row is affected.
**Confidence: HIGH** (validated against a known-answer control).

---

## C-16-9 The Toronto-only sibling rows that make this whole block a coverage asymmetry

**Read directly from `data/programs.csv` at 21:59:59, fields quoted:**
- **`prog_toronto_extended_health_benefit`** — *"Extended Health Coverage on Leaving Ontario Works
  (Toronto)"*, `serves_municipalities` = **Toronto**, `last_verified_date` = **2026-08-19**. Its
  `typical_annual_value_notes` already carries the full structure York families cannot reach:
  *"six months, extendable by six more … up to 12 months; ODB for the first six, then Trillium, with
  the Trillium deductible payable by the City on request."*
- **`prog_toronto_guide_dog_benefit`** — `serves_municipalities` = **Toronto**,
  `last_verified_date` = **2026-08-19**, carrying *"$84.00 per month, per dog, per benefit-unit
  member; reviewed every 12 months; no receipts required"*, the accreditation rule, and the
  litigation layer (*Ontario v. Robinson-Cooke*, 2024 ONSC 3556).

**The asymmetry, stated plainly:** these are **mandatory, province-wide, SBT-appealable** benefits.
Antonio can answer them in detail for a Toronto family and **not at all for a York family** — and the
reason is not that York lacks the benefit but that **York does not publish it**. This is the exact
shape of the Z2 axis and the strongest argument for building the York rows from the provincial
directives with a **"York publishes no local figure"** qualifier attached, rather than leaving the
cells empty. ⚠ **The publish-vs-provide distinction must survive into the rows verbatim** —
*"York does not publish this"* and *"York does not provide this"* are different claims, and
conflating them would tell a family something false about a benefit they can appeal.
**UNVERIFIED-AGAINST-ROW for York** (no York row exists to diff); the Toronto fields are quoted above
from `data/` as read.
