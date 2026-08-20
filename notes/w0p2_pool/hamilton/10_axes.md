# Hamilton W0P2 — FINDER 10: the ZERO-COVERAGE AXES sweep (critic F1 · F2 · S2 · S3)
STATUS: COMPLETE 2026-08-19 (written early per brief; re-saved as work proceeded)

Two jobs, both named by the adversarial critic:
- **JOB 1** — the CONDITION-SPECIFIC axis, epilepsy first, then the whole association layer.
- **JOB 2** — the FULL SERVICE LIST of every multi-service agency the pool already covers (S2:
  the 211/Red Book work enumerated the right agencies but only their disability-*titled* lines).

The method spine for both is the **Red Book open-data export** (ArcGIS FeatureServer, 5,508 raw
rows → **1,563 distinct records** after collapsing on OBJECTID sequence). ⚠ The export is a
**SUBSET of the live index** (HPL's own 2018 announcement says "more than 4,000 records"), and
`Rygiel Supports` and `Woodview` return ZERO hits in it although both plainly serve Hamilton.
**An absence measured only against the export is NOT a verified absence** — every absence below
says which method backs it.

---

# JOB 1 — THE CONDITION-SPECIFIC AXIS

## 1.0 The headline measurement: epilepsy is absent from the LOCAL INDEX too, not just from our pool

The critic measured "epilepsy" appearing in ~250 pool records only inside the HSR Sunflower
example list. I measured the same word against the index Hamilton actually runs on:

> **`epilep` matches 0 of 1,563 Red Book records** (full-record regex across every field —
> NAME, ALTERNATE_NAMES, DESCRIPTION, ELIGIBILITY, CLASSIFICATIONS_TERM_NAME,
> CLASS_TARGET_POP_NAME, APPLICATION_INSTRUCTIONS). Method: local regex over the complete
> grouped export, not a paginated search — no cap applies.

So the pool's zero is not a finder failure; **Hamilton's own community-information index carries
no epilepsy record either.** That is a materially different finding from "our sweep missed it",
and it raises the bar on any epilepsy row we ship: it must stand on the org's own evidence.

Same measurement, same method, for the conditions with NO target-population node in the export:

| term searched (full record, regex) | records matched |
|---|---|
| `epilep` | **0** |
| `cerebral palsy` | **0** |
| `spina bifida` / `hydroceph` | **0** |
| `muscular dystroph` | **0** |
| `sickle cell` / `thalassem` | **0** |
| `crohn` / `colitis` / `inflammatory bowel` | **0** |
| `congenital heart` | **0** |
| `rare disease` / `rare disorder` | **0** |
| `ADHD` / `attention deficit` | **1** (Centre for Diverse Learners — already carried, 02 #53) |

## 1.1 The AIRS target-population worklist, pulled

The hunt record's Step-3 counts were a worklist. I pulled the actual records behind every
condition-specific target-population node. **19 records** carry one. Disposition per record is in
`10_axes_extract.md`; the condition-by-condition verdict table is in `10_axes_hunt.md`.

⚠ **Scoping rule applied literally throughout:** a national or provincial charity with no
Hamilton chapter, office, staff or named Hamilton programme is **NOT a local row** — it is
already covered at the provincial tier. Each block below says which of the two it is.

**What the export shape itself tells you before any web work.** Of the 19 condition-specific
records, **12 are a provincial or national body's support group or information line with an
`AREAS_SERVED_AREA` of "Hamilton" or "Hamilton | Ontario" and a 1-800 number** — Tourette Canada
("**Virtual** Support Groups"), Lupus Ontario ("**Online** Support Groups"), MS Canada, Parkinson
Canada, Brain Tumour Foundation, ALS Canada, Cystic Fibrosis Canada, NEDIC, IDA Ontario, War Amps
×… These are the provincial tier wearing a local area tag, and the scoping rule disposes of them
unless a chapter is found. **Only three records break that pattern**, and they break it in ways
worth chasing:

1. **A Hamilton-exchange phone number published against a provincial charity.** Hemophilia
   Ontario carries **905-522-2545**; the Scleroderma Society of Ontario carries **905-544-0343**.
   A national body does not publish a local exchange unless something local answers it. This is
   the cheapest available tell for a real chapter and it is the highest-yield lead on this axis.
2. **A chapter-shaped link handle.** Cystic Fibrosis Canada's record points at
   `https://linktr.ee/**cfcanada_hamilton**`.
3. **A programme that is rehabilitation, not peer support.** Arthritis Society Canada's **AREP**
   (Arthritis Rehabilitation and Education Program) is OT and PT, catchment "Burlington |
   Hamilton | Niagara", and — the load-bearing clause — "**Services are funded by OHIP**". An
   OHIP-funded rehab programme with a documented Hamilton catchment is a benefit, not a listing.

**Two records I can call in-scope from the export alone, because the delivering body IS a
Hamilton institution:**

- **MacMS-FITT Exercise Program for Adults with MS** (McMaster Physical Activity Centre of
  Excellence, node 10866). "Open to all adults with Multiple Sclerosis who can be cleared by a
  physician for physical activity." AREA Hamilton · 905-525-9140 · fee-for-service (initial
  assessment plus monthly membership) · LAST_UPDATED 2025-10-07. **The pool already carries
  MacWheelers from the same centre (02 #49) and missed this one — the JOB 2 silent-truncation
  shape occurring inside a single agency, on the JOB 1 axis.**
- **Spinal Cord Injury Ontario — Hamilton programmes** (node 38441). Eligibility quoted: "Adults
  **16 years and older, who have a physical disability that affects their mobility — and their
  families**." AREA Hamilton · LAST_UPDATED **2026-05-19** (the freshest condition record in the
  export) · free. The "and their families" clause makes it a caregiver-facing service, not only a
  care-receiver one. Whether SCIO staffs a Hamilton regional office is the sub-agent's question.

## 1.2 The verdict: **11 HAMILTON-LOCAL · 12 PROVINCIAL-ONLY · 4 NOT FOUND**

Full table with per-row methods in `10_axes_hunt.md` §1a; evidence blocks at extract #28–#37.
The scoping rule did most of the work — two thirds of the "Hamilton"-tagged condition records are
the provincial tier wearing a local area tag, exactly as the export's shape predicted.

### 1.2a Epilepsy South Central Ontario — **NOT hardened. It stays soft, and that is the answer.**

The critic asked for the currency to be hardened or refuted from a source that is not the
third-party directory. **It is neither.** A targeted hunt for a 2025/2026 event, newsletter,
annual report, CRA T3010, job posting, funder announcement or dated social post **found none**;
the org's own `/contact-us/` still shows "**© 2022**"; the only dated evidence remains
hnhbhealthline 60584's "last completely updated **September 15, 2025**". What *did* firm up is
the catchment — `epilepsysco.org/about/areas-served/` LOADED-OK names Hamilton explicitly, and
the Epilepsy Ontario slug preserves the former name **Epilepsy Halton Peel Hamilton**.

**Per my brief, a phone number goes to the ledger rather than a row shipping on soft currency.**
Disposition: **PHONE — put 289-639-8393 in `notes/phone_ledger.md`; ship nothing.**

Two facts make the softness matter more, not less. **(1)** The Red Book export carries **zero**
epilepsy records, so nothing corroborates locally. **(2)** The HNHB A–Z sweep found **no other
epilepsy body sited in Hamilton** — Epilepsy Ontario is in Concord, Epilepsy Niagara serves
Niagara. **If this organisation is dormant, Hamilton has no epilepsy body at all**, and that is
itself the answer a caregiver needs. One phone call decides which.

### 1.2b The axis is NOT empty — it was being looked for in the wrong place

Epilepsy stayed soft, but the generalised sweep the brief demanded ("one organisation is not a
sweep") produced **seven shippable finds on conditions nobody had asked about**, and it settled
the critic's own open question:

- **SAM Aphasia Program (Good Shepherd Centres)** — hnhbhealthline 189495 + own page, both
  LOADED-OK. **This settles the thin spot the critic named and could not establish either way**:
  "adult acquired-communication support (aphasia/stroke peer programmes)". `aphasia` greps to 0
  across the whole pool. And it sits at an agency already in the pool whose service list nobody
  had walked — a JOB 1 and JOB 2 find in one.
- **March of Dimes Canada — Hamilton Young Stroke Survivors** (hnhbhealthline 181070) and the
  **Hamilton-Wentworth Stroke Recovery Association** (own site + 180518). The stroke axis went
  from zero to three finds from one targeted sweep — and the *Young* in the first one matters,
  because our population is 0–65 and stroke supports skew to seniors.
- **Spinal Cord Injury Ontario — Hamilton and Region office.** A provincial charity with a real
  staffed regional office. Eligibility, quoted: "Adults 16 years and older, who have a physical
  disability that affects their mobility — **and their families**." Free. Red Book LAST_UPDATED
  **2026-05-19**, the freshest condition record in the export.
- **Arthritis Society Canada — AREP, Hamilton**, plus **McMaster Children's Rheumatology Clinic**
  for juvenile arthritis. AREP is the one condition-specific find that is *rehabilitation, not
  peer support*: OT and PT, "Area Served: Hamilton and area", and — the load-bearing clause —
  "**Services are funded by OHIP**". Two independent dated sources four months apart.
- **MacMS-FITT (McMaster PACE)** — the pool carried MacWheelers from the same centre and missed
  this one. The JOB 2 truncation shape occurring inside a single agency, on the JOB 1 axis.

### 1.2c The method lesson: a Hamilton phone number is a LEAD, never evidence

The two strongest-looking signals in the export split in opposite directions from
identical-looking tells, and **neither produced a row**:

- **Hemophilia Ontario — REFUTED.** The South Central Ontario Region chapter is **gone**. The
  charity is "headquartered in Toronto with outreach across all of Ontario", and **905-522-2545
  is one named staff member's desk line — a person leaving in August 2026**. Wayback CDX for the
  region pages returns captures only from 1998–2003.
- **Scleroderma Society of Ontario — CONFIRMED, and still not a row.** There genuinely is a
  Hamilton head office (41 King William St Unit 202, ED John Malcolmson). But "Area Served:
  Ontario" and no Hamilton-specific programme. **The scoping rule is about service delivery, not
  about where the filing cabinet sits.**

### 1.2d The best verified absence of the sweep

**There is no Learning Disabilities Association chapter for Hamilton.** `ldao.ca`'s own chapter
index LOADED-OK and parsed: Chatham-Kent · Durham · London · Niagara · Ottawa-Carleton · Peel ·
Toronto District · Wellington · Windsor-Essex · York-Simcoe — **zero occurrences of "Hamilton",
zero of "Halton"**. Four candidate domains (`ldahamilton.ca/.org`, `ldahh.ca`, `ldawentworth.ca`)
**all DNS-fail**; `ldahalton.ca` is live and scopes *itself* to "the Halton Region".
**This is the strong kind of absence — stated by the responsible body's own list, not inferred
from a failed fetch.** Routing consequence: an LDAO-shaped question from a Hamilton family goes
to the **Centre for Diverse Learners** and the **Dyslexia Resource Centre** (both already
carried), *not* to LDA Halton.

*(The axis-extension table — 16 further target-population nodes my assigned list did not name —
is in `10_axes_hunt.md` §1b. Its best find: **Lynwood Charlton's Forest Avenue Program**, free
out-of-home respite for youth 10–18 **with a dual diagnosis**, invisible to every prior pass
because the programme is named after a street.)*

---

# JOB 2 — THE FULL-SERVICE-LIST WALK (critic §S2)

**The shape, restated:** for each multi-service agency already in the pool, retrieve its
*complete* service list — its own site's services index **and** its full record set in the Red
Book export (`AGENCIES_LOCATIONS_AGENCY` groups every service line for one agency) — and report
every line whose **eligibility prose** names disability, mobility, cognitive impairment, mental
health, ODSP, or a support person, **regardless of the service's title**.

**Result: the shape is real and it is not confined to meals.** 15 agencies walked, **156 service
lines retrieved from the export plus 8 more that exist only on the agencies' own sites = 164**,
**68 with a disability hook in the eligibility prose**, of which **26 are NEW to the pool**. The
two meal programmes the critic found are two of *dozens*.

**It also has a second, worse half the critic did not name:** at three of the four
former-municipality bodies the **agency's own site carries service lines the Red Book export does
not have at all**. Flamborough Connects publishes 14 service pages; the export holds 6. So
"walk the agency's full list" cannot mean "group the index by agency" — it needs the agency's own
site as well. That is a method correction for Peel/York/Simcoe, not just a Hamilton finding.

## 2.1 The critic's F2 evidence — CONFIRMED, and both records are BIGGER than reported

### F2(a) VON Hamilton — Meals on Wheels: **CONFIRMED, and confirmed from VON's OWN page**
The critic's evidence rested on hnhbhealthline record 180887 plus a 200 on von.ca. I loaded
`https://von.ca/en/von-care/Meals-on-Wheels-Hot` (curl UA-spoofed, **LOADED-OK 200**) and read
the body: the eligibility sentence is on VON's own page, not only in the directory —
> "Our Meals on Wheels meal delivery service provides affordable, hot and nutritious meals to a
> range of clients, including **older adults, adults with disabilities** or those recovering from
> illness or surgery."

and the page's own **Service Locations** list names **Hamilton** among 15 sites. Red Book record
**2091** (`https://redbook.hpl.ca/node/2091`, LAST_UPDATED **2026-04-23**) carries the same
clause, gives the address **414 Victoria Ave N, Hamilton ON L8L 5G8**, phone **905-522-1022**,
"Contact for meal pricing. Recipients are invoiced monthly", and — the part the critic's record
missed — **the Hamilton record covers BOTH the hot and the frozen line under one node**
(`WEBSITES_URL` holds `…/Meals-on-Wheels-Hot` *and* `…/meals-wheels-frozen`).

### F2(b) Glanbrook Community Services — Meals on Wheels: **CONFIRMED, and there are TWO programmes plus a SUBSIDY the critic did not reach**
The critic found the **Frozen** line. Glanbrook runs **Hot as well** (Red Book **2061**;
`https://glanbrookcommunityservices.ca/services/meals-on-wheels-hot/` **LOADED-OK 200**), with
the same disability clause verbatim:
> "Meals on Wheels (MOW) delivers nutritious, delicious and affordable meals to seniors,
> **people living with physical disabilities and cognitive impairments**, individuals suffering
> from illnesses and recovering from surgeries, and those who need special dietary planning and
> assistance."

**And the hot page carries a means-tested SUBSIDY the frozen page the critic read does not
advertise** — this is the genuinely shippable half:
> "Glanbrook Community Services (GCS), is committed to ensuring that our Meals on Wheels program
> remains accessible to all who may benefit from it. … **All applications will be reviewed by our
> Executive Director, utilizing a formula based on the Government of Canada's Low-Income Cut-Off
> (LICO) guidelines.**"

Cost **$8.00, delivery included**; catchment "Residents of this program must reside in the
**Binbrook / Mt. Hope / Glanbrook** Areas"; 3-day wait before meals start; 24-hour cancellation
or you are charged. Register: **905-692-3464** / `carole@glanbrookcommunityservices.ca`.
Red Book 2061 LAST_UPDATED **2026-02-12**.

## 2.2 The equivalent meal / home-help lines at the other former-municipality bodies

### Ancaster Community Services — meals on wheels AND frozen meals, both with the clause
`https://ancastercommunityservices.ca/programs-services/meals-on-wheels/` **LOADED-OK 200**.
Eligibility, verbatim from the agency's own page (a bulleted list, not a title):
> "Seniors who are finding it challenging preparing their own meals · Adults who are chronically
> ill · **Adults living with a disability** · Adults recovering from surgery or illness · Adults
> undergoing medical treatment"

$8.75/meal, invoiced monthly, Mon–Fri 11:00–12:30, prepared by Set The Table Kitchen & Co,
24 hours' notice to start or cancel. Register: Kristin Shuttleworth **905-648-6675**.
**Dated currency, from the page itself:** "From April 2024 to March 2025 … 70 unique clients
served · 4,068 meals delivered · 70+ volunteers · 8,537 KM driven."
Frozen line (`…/frozen-meals/` **LOADED-OK 200**), Red Book **2046** eligibility: "Ancaster
residents who are seniors, **have a disability**, or are confined to home." **$7.25 entrée /
$3.25 soup / $2.75 dessert**, sold separately, soft-texture (pureed) menu available, prepared by
Ina Grafton Gage Village. **Currency: "Beginning the week of August 17, 2026, frozen meals will
be ordered two weeks in advance"** — a forward-dated operational change, five days before this
sweep. Catchment (Red Book 631): "Ancaster residents (including **Alberton, Lynden, Jerseyville,
and Carluke**)" — again a sub-municipal zone a municipality list cannot express.

### Dundas Community Services — hot + frozen meals, and a SOURCE CONFLICT worth flagging
Red Book **2056** (hot, LAST_UPDATED 2026-01-12): "**Seniors or adults living with a disability.**
Must be residents of Dundas and do not live beyond the railway line at Sydenham and York Road or
beyond the Conservation Area on Governor's Road."
**But the agency's own live page contradicts it.** `https://dundascommunityservices.on.ca/meals-on-wheels/`
**LOADED-OK 200**, FAQ "Who is eligible to receive meals?":
> "**Seniors or older adults** living in Dundas and not beyond the railway line at Sydenham and
> York Road or beyond the Conservation Area on Governor's Road (Ask the coordinator to see if you
> qualify)."

**The disability clause is present in the Red Book record and ABSENT from the agency's own page.**
This is the uwhh failure shape pointed the other way — the directory is more generous than the
responsible body's current page. **Do not ship a disability hook for Dundas hot meals on the
directory alone**; it needs a phone confirmation. Fee $7.50 (subject to change); meals prepared
at **Wentworth Lodge**; special diets incl. diabetic/vegetarian/gluten-free/low-salt and
chopped/minced/pureed; 905-627-5461.

### Flamborough Connects — the export UNDER-COUNTS this agency by more than half
Red Book holds **6** Flamborough Connects lines; the agency's own `/our-services/` index
(**LOADED-OK 200**) publishes **14**, including **Community Services · Food Bank Delivery ·
Senior Services · Seniors Social Connection Program · In-Home Help · Information & Referral ·
Community Guide** — none of which are in the export. Findings from walking them:

- **Snow Angels — the pool's record (02 #64) is materially thin.** The own page
  (`…/our-services/snow-angels/` **LOADED-OK 200**) publishes the full eligibility, including an
  **interaction with a row we already carry**:
  > "Applicants must: Be a senior (65+) **or identify as a person with a disability** · Live on a
  > low income (**annual income of $40,000 or less for an individual or $50,000 or less for a
  > couple**) · Have no one in the household physically able to remove snow · Reside in the home
  > throughout the winter months · **Not be receiving the City of Hamilton Snow Clearing
  > Subsidy** · **Live in Waterdown**"
  >
  > "Flamborough Connects may request proof of eligibility, such as a Notice of Assessment,
  > **ODSP or CPP Disability statement, or Disability Tax Credit approval**."
  >
  > "The Snow Angels program in Flamborough is **free** and runs from **November 1 to March 31**."

  Three things our record does not have: the income test, the **mutual exclusion with
  `prog_hamilton_snow_clearing_subsidy`**, and the **Waterdown-only** restriction (the Red Book
  says "Waterdown"; the own page says "Flamborough Connects delivers this program for **Waterdown
  residents only**"). The ODSP/CPP-D/DTC proof list is an exact disability hook.
- **In-Home Help** (`/in-home-help/` **LOADED-OK 200**) — a referral page, not a service:
  "Services to help individuals and families who are **frail, elderly or disabled** remain
  independent and in their own homes." It names the **Ontario Home and Vehicle Modification
  Program** (a zero-coverage axis the critic flagged as `vehicle modification` = 0 in the pool)
  and three private fee-for-service home-care firms with a disclaimer. ⚠ **The page is STALE**:
  it calls OHVMP a programme of the "Ministry of Community and Social Services" (renamed MCCSS)
  and names "**Home and Community Care Support Services**" (renamed **Ontario Health atHome**).
  Treat as routing knowledge with a currency warning, not a row.
- **Seniors Social Connection Program — QUIETLY ENDED, with a live-looking page.** "**THIS
  PROGRAM IS CURRENTLY PAUSED** … funding for the initiative has concluded." Ontario Seniors
  Community Grant funded. Seniors-framed, so out of our population anyway — recorded because it
  is exactly the shape the brief tells us to hunt.
- Office: **163 Dundas Street East, Waterdown** · **905-689-7880** · admin@flamboroughconnects.ca.

## 2.3 The other agencies — the hooks that were NOT in a disability-titled line

- **Banyan Community Services — Grocer-Ease (grocery shopping and delivery).** NEW; nothing in
  the pool. Own page **LOADED-OK 200**: "Grocer-Ease is a community support service for **eligible
  seniors and adults with disabilities** who live within the **City of Hamilton**." Running since
  **1986**; Mon–Fri 8:30–16:30; service fee scaled to the grocery bill, extra charge where the
  program shops for a client who does not control their own finances (i.e. it works with the
  **caregiver**). 905-545-1175. Red Book **401**, LAST_UPDATED 2025-08-12. ⚠ The page's funder
  line is stale twice over ("Home and Community Care Support Services" and "United Way Halton &
  Hamilton") — see the standing fact on UWGH.
- **St. Joseph's Home Care — Home Maintenance Program.** NEW, and it carries an **age conflict
  that must be settled before shipping.** Red Book **5206** (LAST_UPDATED 2026-04-30) eligibility:
  "**Adults with permanent disabilities** or seniors ages 60 and older." The agency's own page
  (`https://www.stjosephshomecare.ca/client-services/help-at-home/home-maintenance`
  **LOADED-OK 200**) opens "specially designed to meet the needs of **seniors and adults with
  disabilities** living independently in their own homes or apartments" but its **Referral
  Process** says "**Clients must be 60 years of age or older to be eligible for this service.**"
  **If the 60+ gate is real, the whole programme is out of our 0–65 population except 60–65.**
  Services: minor plumbing/electrical/carpentry, heavy cleaning, closet/basement/garage
  organising, **snow removal**, landscaping, move/downsizing prep; discounted rates; one-hour
  minimum. 905-522-6887 ext. 2252 / vsheweli@stjhc.ca. ⚠ Funder named as "Home and Community Care
  Support Services" — stale name.
- **Glanbrook Community Services — Foot Care Clinic.** My keyword net **missed this one** and the
  manual read caught it, which is the whole argument for the walk: "Open to adults who are unable
  to otherwise access footcare due to **physical, mental, or financial limitations**." Nurse
  practitioner, GCS office 4280 Binbrook Rd (wheelchair accessible), every third Tuesday of every
  other month. ⚠ **Currency soft: the own page's posted schedule is 2025 dates only** (Feb 18 →
  Dec 9 2025), no 2026 schedule, though the Red Book record was refreshed 2026-02-12.
- **VON Hamilton — six more hooked lines beyond the four the pool carries.** Nursing at Home
  ("Seniors and persons with disabilities, or convalescing persons requiring home nursing
  support"; **referral route: Ontario Health atHome 905-523-8600**) · Telephone Assurance
  ("Seniors and people with disabilities living alone") · Volunteer Visiting ("elderly, or those
  **with disabilities** living alone in their own home, with no or non-supportive relatives …
  **Anyone can make a referral**") · Hospice/Palliative Volunteer Visiting (includes "**respite
  support for caregivers**") · Specialized Palliative Care · Adult Day Program (55+, "living with
  long-term health conditions" — weak hook, seniors-framed). Catchment in VON's own words
  (`von.ca/en/site/hamilton` **LOADED-OK 200**): "VON services are available in these cities:
  **Ancaster · Binbrook · Dundas · Flamborough · Stoney Creek · Waterdown**" — i.e. the whole
  amalgamated city by former-municipality name. Every VON Hamilton record LAST_UPDATED
  **2026-04-23**.
- **Good Shepherd Centres — Non-Profit Homes.** "Open to all low income applicants, as well as
  those who have been homeless, **who are living with a mental illness and/or physical
  disabilities**, street youth, victims of domestic violence, the frail elderly, and individuals
  living with HIV/AIDS." 905-525-5188. Distinct from the carried Barrett Centre / youth mental
  health rows; a housing row, not a crisis row.
- **Wesley — Supportive Housing** (289-639-2928) and **Special Care Unit** ("anyone 18 and older
  who has an addiction **and serious medical conditions**", 905-528-5629).
- **Community Living Hamilton — Child Care Supports** ("Children with **special needs** in
  licensed community child care settings") — this is CLH's Special Needs Resourcing contract for
  the City, already reached from the other side at 06 #9; the two records should be merged, not
  duplicated.
- **Hamilton Public Library** — full list walked (8 Red Book lines + the site's Services tree).
  Only **Home Library Service** carries an eligibility hook ("Hamilton residents who are homebound
  or institutionalized for three months or longer because of **age, illness, frailty, or caregiver
  responsibilities**" — note it is framed on *homebound-ness*, not disability). The Accessibility
  Services branch (**LOADED-OK 200**, hub + Tools + Accessible Collections + HPL AODA + CELA) is
  **already fully captured by gapfill #5/#6** — no new children. Bookmobile, Rural Extended
  Access, Makerspaces, Lendporium, Free Museum Access: **no disability eligibility prose**
  (NO-ELIGIBILITY-PROSE).
- **Rygiel Supports — the export's recall hole confirmed, and their own site has no service pages
  either.** `rygiel.on.ca` **does not resolve** (curl exit 000); the carried URL `rygiel.ca` is
  live and its `wp-sitemap.xml` **LOADED-OK 200** lists **33 pages with no services section at
  all** — who-we-are, image gallery, accountabilities, resources, contact, events, a "new-era"
  page. **Rygiel publishes no service list.** Any Rygiel depth must come from DSOHNR/Passport or a
  phone call, not the web. (Recorded so nobody re-sweeps it.)
- **Canadian Red Cross Hamilton Branch** — Transportation is the only hooked line ("Service aimed
  toward **seniors and people with disabilities**", 289-443-9474) and the pool already carries it
  (02 #65). The branch page itself **403s to curl** (recorded, not worked around).
- **Compass Community Health** — 15 lines walked, **no disability-specific eligibility prose in
  any of them**; Mental Wellness Services is "Open to all". Compass is carried as an org (06 #21);
  no new hooked service line. This is a *negative* result worth recording.
- **YWCA Hamilton** — 25 lines walked. The only disability-gated line is **The Opportunities
  Program** ("Applicants must be: **a person with a self-disclosed disability**; legally entitled
  to work in Ontario; **not eligible for EI** benefits…") which the pool already carries (06 #15).
  The other hooked lines gate on newcomer/gender status, not disability.

## 2.4 Generalising S2 properly — the silent set, measured index-wide

The per-agency walk proves S2 for 15 agencies. Before Peel/York/Simcoe inherit the finding it
needs to be a number, so I measured the shape against the whole index:

> **153 of 1,563 records carry a disability hook in their ELIGIBILITY prose. 56 of those 153 —
> 37% — have NO disability keyword in their name, their AIRS classification, OR their
> target-population tag.**

**A keyword-driven sweep of a community index is structurally blind to more than a third of the
disability-relevant records in it, however good the keywords are.** That is the portable version
of S2. I read all 56; most are rows the pool already holds, **nine are new** (extract #18–#26),
three are disposed out-of-scope (#27). Three of the nine matter beyond Hamilton:

- **Stoney Creek Seniors Outreach Services — this CLOSES critic S7's stated residual.** S7
  recorded Dundas, Ancaster, Glanbrook and Flamborough as each having a community-services body
  in the pool, with **Stoney Creek** carrying only HBIA, a soccer club and Trans-Cab. Stoney Creek
  has one too: "Seniors and people with disabilities who live in **Stoney Creek and Winona**."
  Every pass missed it because the title says "Seniors". **Hamilton's former-municipality axis is
  five bodies, not four.**
- **HART Hub Hamilton — and behind it a whole missing agency.** Its host, **Hamilton Urban Core
  Community Health Centre**, returns **0 hits across the entire pool and 0 in
  `data/local_resources.csv`**, while the sweep found Compass and CSCHN. A Hamilton CHC was
  simply never reached.
- **Farley Foundation — a hole in the PROVINCIAL register, surfaced by a local sweep.** An
  Ontario-wide veterinary-cost subsidy whose eligibility names "recipients of the **Ontario
  Disability Support Payment (ODSP) or Canada Pension Plan Disability Payment (CPP Disability)**",
  applied for **by your veterinarian, not by you** — and it returns **0 hits in
  `notes/provincial_funder_register.md`**, which the standing facts describe as already built.

**The recurring sub-shape, and the one line to carry forward:** *a seniors-framed title with an
in-population disability clause in the body.* It caught this sweep at least four times — Stoney
Creek **Seniors** Outreach · Wheels for **Seniors** · Heritage Green **Seniors** Apartments · and
every single meal programme. The brief's carve-out ("a seniors-framed service that explicitly
names people with disabilities in its eligibility **is IN scope**") is not an edge case in
Hamilton. **It is where a large share of the yield lives**, and a title-level seniors filter would
have thrown all of it away.
