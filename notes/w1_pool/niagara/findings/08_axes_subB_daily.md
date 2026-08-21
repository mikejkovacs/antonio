# 08_axes SUB-AGENT B — Niagara — daily-life axes
**Model: claude-opus-5 (named explicitly on spawn).** Started 2026-08-21.
Axes: (1) fee-for-service agency layer, (2) home-delivered meals, (3) volunteer transport,
(4) adapted sport & recreation, (5) hospice-palliative under 65, (6) food security w/ disability hook.

STATUS: IN PROGRESS — stub written first per working rules.

## AXIS 1 — THE FEE-FOR-SERVICE AGENCY LAYER

### ⭐ SEED SET, FIRST-PARTY: the DSO Hamilton-Niagara "Niagara:" county list, enumerated
`https://www.dsontario.ca/funded-services` — **LOADED-OK** (HTTP 200, 73,072 B, body read, not
status-read). ⚠ `dsontario.ca/sitemap.xml` and `dsontario.ca/wp-json/wp/v2/pages` both **404**
(19,609 B HTML error body) — the agency list is **inline in the funded-services page inside
collapsed accordions** (`css/agencies.css`), i.e. exactly the collapsed-accordion trap. A rendered
read misses it; the raw body carries it.

**The ten MCCSS-funded agencies DSO names under `Niagara:`, with the URLs DSO itself publishes:**

| Agency | DSO's link |
|---|---|
| Bethesda | `bethesdaservices.com` |
| Community Living St. Catharines | `clstcatharines.ca` |
| **Community Living Grimsby, Lincoln, West Lincoln** | `cl-grimsbylincoln.ca` |
| Community Living Fort Erie | `clfe.ca` |
| Community Living Port Colborne – Wainfleet | `portcolbornecommunityliving.com` |
| **Community Living Welland Pelham** | `cl-wellandpelham.ca` |
| **Karis Disability Services** | `karis.org` |
| Family Counselling Centre Niagara: Adult Protective Services | `fccniagara.on.ca/adult-protective-service-worker-program/` |
| **Mainstream** | `mainstreamservices.com` |
| Niagara Training and Employment Agency / Niagara Support Services | `ntec-nss.com` |

Plus, listed one level up under **`Hamilton-Niagara Region:`** (region-wide, so they serve Niagara
too): **Bethesda** and **Willowbridge Community Services** (`willowbridge.ca`).
And under **Children's Services** for the region: **Contact Niagara** (`contactniagara.org`) as the
under-18 access centre.

⭐ **CORRECTION TO `02_211index.md`, both sides quoted.** That file reports the Community Living
bodies "as one block" of **FOUR**. The DSO register names **FIVE separate Niagara Community Living
corporations** — St. Catharines · Grimsby-Lincoln-West Lincoln · Fort Erie · Port Colborne-Wainfleet
· Welland Pelham. **Community Living Grimsby, Lincoln, West Lincoln is the one that matters most**:
those are precisely the three municipalities Phase A measured as having *no Ontario Works counter
and no in-town specialized transit*.

⚠ Per the brief, this register is a **SEED, not an enumeration** — it lists MCCSS-*funded* adult DS
agencies only, so every private/ABA/behaviour vendor that a family buys from with Passport dollars
is structurally absent from it.

(more below — file re-saved as I go)


## HUNT RECORD
(pending)

### ⭐⭐ Mainstream — Passport Program: THREE PURCHASABLE SERVICE TYPES, and a CORRECTION to `02_211index.md`
- **What it is:** the clearest published example in Niagara of an agency **selling** service to a
  family holding Passport dollars — the axis's actual test.
- **Who runs it:** Mainstream (charity / MCCSS-funded DS agency; named by DSO under `Niagara:`)
- **Which municipalities:** office in **Thorold**; catchment region-wide (all twelve)
- **Disability hook, quoted:** *"Mainstream offers services to promote independence and develop
  skills for Niagara individuals with **Passport Funding** through the Ministry of Community &
  Social Services."* · *"Passport is a program that helps adults **18 years or older with a
  developmental difference**"*
- **⭐ The fee-for-service sentence, quoted verbatim:** *"Mainstream provides **three types of
  Passport Services. Individuals can chose to purchase**: **Centred based day program support** ·
  **Individualized Support** · **Accounting Support**."*
  (`chose` is the source's typo, preserved.) **"Accounting Support" = the Passport bookkeeping/
  payroll service** — the same product `06_snowball_subA_funders.md` found at Person Centered Care
  of Niagara. **Two Niagara agencies sell it; neither is in any government index as selling it.**
- **Ages:** Passport 18+. Options Niagara **Transitional: "young adults between the ages of 18 and
  35"**; Options Niagara Enhanced 18+.
- **Cost:** ⚠ **NO RATE PUBLISHED.** The page says "purchase" and names no dollar figure — the
  measured shape of this whole axis.
- **How to apply:** phone/email Mainstream; Passport referral flows via DSOHNR/Passport HN
- **URLs:** `https://www.mainstreamservices.com/site/passport-program` — **LOADED-OK** (200,
  42,082 B) · `https://www.mainstreamservices.com/site/options-niagara` — **LOADED-OK** (200,
  42,473 B) · `https://www.mainstreamservices.com/site/contact` — **LOADED-OK** (200, 39,928 B) ·
  `https://www.mainstreamservices.com/sitemap.xml` — **LOADED-OK after a 301** (30 non-blog URLs;
  ⚠ **the un-followed `https://mainstreamservices.com/sitemap.xml` returns a bare 301 with a
  ZERO-BYTE body** — reads exactly like a dead sitemap. Use `-L`.) ·
  `mainstreamservices.com/passport` and `/options-niagara-enhanced` (no `/site/` prefix) — **404**
  with a 32 KB chrome body, another false-looking read.
- **Contact (from the agency's own contact page):** **(905) 934-3924** · Fax (905) 934-9075 ·
  **15 Pine St S, Thorold, ON L2V 3L1** · **Mon–Thu 8:30am–4:30pm, Fri 8:30am–3pm**
- **⚠⚠ CORRECTION — both sides quoted, per the brief.**
  `02_211index.md` records, from the 211 index: *"263 Pelham Rd, St Catharines L2S 1X7 ·
  905-934-3924 · **Mon–Thu 9–5, Fri 9–3**"* with currency *"updated January 27 – March 2, 2026"*.
  Mainstream's **own contact page** publishes *"**15 Pine St S Thorold, On L2V 3L1**"* and
  *"Monday to Thursday: **8:30am to 4:30pm** · Friday: **8:30am to 3pm**"*. **Different town,
  different postal code, different hours — the phone matches.** The index record is the stale side
  (this is the brief's "a registry is STRONG for existence, WEAK for currency" rule landing on a
  live example). Do not ship the Pelham Rd address.
- **⚠ A SECOND CORRECTION, and it is the axis point.** `02_211index.md` records Options Niagara
  Transitional and Enhanced as **"Fees: Free"** from the index. Mainstream's own site says Passport
  services are things individuals **"purchase."** These are not necessarily contradictory — the
  MCCSS-funded Options streams can be free while the Passport streams are bought — but **the index
  record alone would tell a family everything is free, and the agency's own page does not.**
- **⚠ Internal contradiction on Mainstream's own site (flagged, not smoothed):** the contact page's
  prose says *"Contact our team at Mainstream **in St. Catharines**"* directly above the **Thorold**
  address. Verify by phone before shipping the municipality.
- **Currency evidence:** ⚠ **WEAK.** Newest sitemap item is a 2019 blog post; the site is a
  Squarespace-era build with no `modified` field exposed. Currency rests on the 211 index's
  Jan–Mar 2026 update (a registry, so weak by the brief) and on the DSO register listing it today.
- **Confidence:** **MEDIUM-HIGH** on the service and the fee-for-service framing; **MEDIUM** on
  currency; **HIGH** that the carried address is wrong.
- **Modality + provenance:** DSO `funded-services` Niagara accordion → agency own-site → sitemap.
- **Already carried?** `grep -i mainstream data/` → 3+3 hits, all the generic English word, none
  this agency. **NEW** as a body; **the address/hours are a CORRECTION to a sibling's file.**

### Community Living Fort Erie — Agency Passport Program (Passport Inclusion Facilitators)
- **What it is:** CLFE's own agency-delivered Passport service — staff who accompany a person to
  community activities, purchased with the person's Passport allocation.
- **Who runs it:** Community Living Fort Erie (charity, MCCSS-funded, named by DSO under `Niagara:`)
- **Which municipality:** **Fort Erie**
- **Disability hook, quoted:** *"The Passport program provides **adults with developmental
  disabilities** with resources to participate in meaningful community activities"*
- **⭐ The staffing model, quoted:** *"Our **Passport Inclusion Facilitator's work for our agency**
  and will support people attending recreational programs, community classes, life-skills training,
  sports, volunteer, concerts, or any activity of their CHOICE."* And: *"The **Manager of the
  Passport program meets with each person/family directly** to thoroughly review and assist with any
  requirements needed participate in the Agency Passport program."*
- **Ages:** adults (18+, per the Passport program rule); no upper bound published
- **Cost:** **NOT PUBLISHED** — again no rate card
- **How to apply:** contact CLFE, **905-871-6770**; the Passport Manager meets the family directly
- **URLs:** `https://www.clfe.ca/services/passport-program/` — **LOADED-OK** (200, 115,964 B;
  ⚠ the shorter `clfe.ca/passport-program` also 200s and serves the same page) ·
  `https://www.clfe.ca/wp-json/wp/v2/pages?per_page=100&_fields=link,title,modified` —
  **LOADED-OK, real JSON, 40 pages** (this site's `wp-json` works and is the cheapest currency tool
  on it)
- **Currency evidence:** wp-json `modified` **2025-08-27** for the Passport page; the site as a whole
  is live (contact page modified **2026-08-07**, home **2026-04-23**), footer **© 2026**.
  So: agency HIGH-current, this page a year stale → **MEDIUM**.
- **Confidence:** **MEDIUM-HIGH**
- **Modality + provenance:** DSO Niagara accordion → clfe.ca → wp-json enumeration
- **Already carried?** `grep -i "Community Living Fort Erie" data/` → **0 hits**. The BODY is named
  in five prior findings files; **this Passport service is not in any of them.**
- **Also enumerated on the same wp-json and NOT reported by any prior file:**
  `clfe.ca/services/complex-needs/` (modified 2024-10-03) and `clfe.ca/services/family-support/`
  (modified 2024-09-24) — both loaded 200 with real bodies; flagged as leads for a verifier.

### ⚠ A NAME CROSSWALK the DSO register hides — "Community Living Grimsby, Lincoln, West Lincoln" IS "Inclusion West Niagara"
DSO publishes the agency as **"Community Living Grimsby, Lincoln, West Lincoln"** at
`cl-grimsbylincoln.ca`. That domain **LOADED-OK (200, 229,289 B)** and the body's `<title>` is
**"Inclusion West Niagara – Supporting Dreams, Building Community, Celebrating Abilities."**
Prior findings carry "Inclusion West Niagara" (`02_211index`, `04_provlocal`, `06_snowball`,
`05_news`) and `03_cmsm`/`04_provlocal` carry the `cl-grimsbylincoln` domain — **but no file states
they are the same corporation, and the province's own register still uses the old name.** A
verifier de-duplicating on name alone would author two rows. **This is the agency covering exactly
the three municipalities with no OW counter and no in-town specialized transit.**

---

## AXIS 2 — HOME-DELIVERED MEALS (the test is a DISABILITY, not seniors-only, stream)

### ⭐⭐⭐ THE WHOLE-REGION MEALS MAP, FIRST-PARTY — and every operator has an under-65 disability route
Prior findings mention "Meals on Wheels" 15× and carry **only phone numbers, two of them conflicting**.
**No prior file read the eligibility prose.** I read it on all four operators. Result: **Niagara's
Meals on Wheels layer is NOT seniors-only — three of four operators state a disability route in
their own words, and the fourth is the only seniors-framed one.**

**The per-municipality operator map, quoted verbatim from CSSN's own Meals on Wheels page
(`happyinmyhome.ca/services/meals-on-wheels/`, wp-json `modified` **2026-07-15**):**
> *"For Meals on Wheels in other areas within the Niagara Region, please contact our Meals on
> Wheels partners: **Fort Erie & Greater Fort Erie area: 905-871-9366** · **Niagara
> Falls/Niagara on the Lake: 905-356-7548** · **St. Catharines/Thorold: 905-682-0333** ·
> **Port Colborne/Wainfleet: 905-835-1581**"*

| Municipality | Operator | Corporation |
|---|---|---|
| Welland · Pelham | CSSN ("Happy In My Home") | ext. **771** |
| Grimsby · Lincoln · West Lincoln | CSSN | ext. **752** |
| Niagara Falls · Niagara-on-the-Lake | Meals on Wheels Niagara | 905-356-7548 |
| Fort Erie | Meals on Wheels Fort Erie | 905-871-9366 |
| Port Colborne · **Wainfleet** | Meals on Wheels Port Colborne Inc. | 905-835-1581 |
| St. Catharines · Thorold | (a fifth operator) | **905-682-0333** |

⭐ **Every one of the twelve municipalities is covered, including Wainfleet and West Lincoln** — the
two with no in-town public transport of any kind. That is the answer this axis existed to produce.

⚠⚠ **CORRECTION to `01_municipal_sub_west.md`, both sides quoted.** That file records: *"the Guide
publishes two different Meals on Wheels numbers"* — **905-356-7548** (p.20) and **905-356-9194**
(p.7) — and says "flag both, verify before use." **Settled first-party, two independent ways:**
`mealsonwheelsniagara.ca` publishes **1-905-356-7548** in its own header, footer and contact block,
and **CSSN independently publishes 905-356-7548** for Niagara Falls/NOTL. **7548 is the number.
9194 appears on no first-party surface I loaded.**

⭐ **NEW, in no prior file: 905-682-0333 for St. Catharines/Thorold.** No sweep in this area has a
Meals on Wheels number for the region's largest city. ⚠ **I did not settle which corporation runs
it** — the domain `communitycarestca.ca` fails TLS (`SSL_ERROR_SYSCALL`), and Community Care
St. Catharines & Thorold is the obvious operator but I have NOT verified it. **Lead, not a
candidate, on the operator's identity; the NUMBER is first-party.**

### Meals on Wheels Niagara (Niagara Falls + Niagara-on-the-Lake)
- **What it is:** hot and frozen home-delivered meals, volunteer-delivered, with a security check.
- **Who runs it:** Meals on Wheels Niagara — charity
- **Which municipalities:** **Niagara Falls · Niagara-on-the-Lake**, quoted from its own locations
  page: *"**Not from Niagara Falls or Niagara-on-the-Lake?** Please select the Meals on Wheels
  organization in your area via the map above."*
- **⭐ Disability hook — the eligibility sentence, quoted verbatim and NOT age-gated:**
  > *"**Who is Eligible?** Anyone who has difficulty preparing a nutritionally balanced meal should
  > contact the office for information. This may include the elderly, **the disabled**, homebound
  > people, convalescents or those recently discharged from hospital."*
  And on the home page: *"Meals on Wheels serves mostly senior citizens, **but can also be used by
  younger people who may be dealing with injuries or other issues** that prevent them from either
  cooking for themselves or leaving home to purchase groceries."*
  **→ IN SCOPE. Explicitly not seniors-only.**
- **⭐ Medically-tailored provision, quoted:** *"**Special and therapeutic diets are handled
  individually.**"* Menus *"supervised by a Registered Dietitian."*
- **Ages:** **none published** — no lower or upper bound anywhere on the site.
- **Cost:** ⚠ **NOT PUBLISHED** on this operator's site. A client testimonial says *"The cost was
  nominal"* — that is not a fee schedule. Minimums ARE published: hot meals *"minimum of 2 days and
  the same days each week"*; frozen *"minimum order of 2 entrees."*
- **How to apply:** phone the office; hot meals delivered *"generally between 11:00 and 12:30 pm."*
- **URLs:** `https://www.mealsonwheelsniagara.ca/` — **LOADED-OK** (200, 117,466 B) ·
  `https://mealsonwheelsniagara.ca/programs/` — **LOADED-OK** (the eligibility prose) ·
  `https://mealsonwheelsniagara.ca/locations/` — **LOADED-OK** (⚠ the location map itself is a
  JS/image widget; the operator links are in the NAV, not the map) ·
  `https://mealsonwheelsniagara.ca/wp-json/wp/v2/pages?per_page=100&_fields=link,title,modified` —
  **LOADED-OK, real JSON, 9 pages**
- **Contact:** **1-905-356-7548** · **mealsonwheels.nf@outlook.com** (from the site footer)
- **Currency evidence:** wp-json `modified` — home **2026-04-26**, programs **2026-04-26**,
  Niagara Falls page **2026-06-17**; footer **© 2026**. ⚠ The blog/testimonial content is 2017 and
  reads stale; **the wp-json dates refute that impression** — an instance of "a page that looks
  dead is not dead."
- **Confidence:** **HIGH** on existence, catchment, disability hook and currency. **LOW on cost.**
- **Modality + provenance:** CSSN's partner list → operator own-site → wp-json
- **Already carried?** `grep -i "Meals on Wheels Niagara"` in `data/` → 0. The name appears in 5
  prior findings files **as a phone number only** — the eligibility prose is new.

### ⭐ Meals on Wheels Port Colborne Inc. — Port Colborne AND WAINFLEET, disability named outright
- **What it is:** a separate incorporated Meals on Wheels charity, hot daily + weekly frozen.
- **Which municipalities:** header, verbatim: *"**SERVING PORT COLBORNE AND WAINFLEET**"* ⭐
  — **Wainfleet has no public transport of any kind**, which makes a delivered meal structural.
- **Disability hook, quoted verbatim (twice on the home page):**
  > *"…home delivery of nutritious meal services and personal contact for those at nutritional risk
  > due to age, **living with a physical or cognitive disability**, convalescing from illness or
  > surgery, **and their caregivers**."*
  And: *"Our services are available to individuals who are at nutritional risk because they are
  unable to prepare meals due to an illness or recent surgery, age, **living with a disability** or
  needing support."*
  ⭐ **"and their caregivers" is a caregiver-eligibility clause** — rare and directly on-product.
- **Ages:** **none published.** Age is one risk factor among several, not a gate.
- **Cost:** ⭐ **PUBLISHED — this operator has a dedicated `Costs` page** in its own nav (also
  `FAQs`, `Terms & Conditions`, `Make A Payment`, `Order`). It is described as *"a **paid service**
  available on both a short-term and long-term basis to eligible clients."* ⚠ I enumerated the
  Costs page from the nav but **did not load it** — flagged, not smoothed. A verifier should.
- **Dietary tailoring:** a published client review describes *"they work hard to meet everyone's
  **special dietary needs**"* — supporting, not first-party policy.
- **How to apply:** online **Order** route + phone
- **URLs:** `http://www.mealsonwheelspc.ca` — **LOADED-OK** (200, 110,938 B)
- **Contact:** **Meals on Wheels Port Colborne Inc., 953 Elm St, Port Colborne, ON L3K 4R8 ·
  +1 905 835 1581 · info@mealsonwheelspc.ca**
- **Currency evidence:** footer **© 2026**; a live Instagram feed with an *"Office closure notice"*
  and weekly "What's for lunch Wednesday" posts; *"over 50 years."*
- **Confidence:** **HIGH**
- **Already carried?** `grep -i "Meals on Wheels Port Colborne"` → 0 in `data/`, 0 in findings.

### Meals on Wheels Fort Erie — ⚠ THE SENIORS-FRAMED ONE, and saying so is the finding
- **Which municipality:** *"the **greater Fort Erie** community"*, *"for over 50 years"*
- **⚠ The eligibility prose, quoted:** *"Fort Erie Meals On Wheels provides hot and frozen meals
  throughout the week **for elderly persons living independently in the community**."* — **That is
  the ONLY population statement on the site.** No disability clause, no under-65 route.
  **→ On the brief's scope test this operator's PUBLISHED eligibility is seniors-only and is
  therefore OUT of scope as published.** It is the only one of the four that is.
- **⚠ BUT — do not ship that as settled.** Its own Instagram feed, rendered on the home page,
  carries a truncated post: *"🧠 Did you know **caregivers can receive Meals on Whe**…"* — a
  caregiver-eligibility claim its service prose does not make, cut off at the character limit. And
  `01_municipal_sub_east.md` independently recorded a Town-published line: *"Delivered meal – **fee
  for service, subsidized option** — Call: (905)-871-9366"*, i.e. **a subsidy the operator's own
  site does not mention.** **Disposition: "no programme keyed to disability" on the published
  prose — NOT "no help available." A Fort Erie family under 65 should phone.**
- **URLs:** `http://www.mealsonwheelsforterie.ca` — **LOADED-OK** (200, 183,283 B)
  ⚠ **note the spelling: `mealsonwheelsforterie.ca` — "for" + "terie", not "forterie"→"fort erie".**
- **Contact:** **32 Idylewylde Street, Fort Erie, ON L2A 2L1 · Mon–Fri 8:30am–3:00pm ·
  +1 (905) 871-9366** (email is obfuscated to `[email protected]` in the body)
- **Currency evidence:** footer **© 2026 Meals on Wheels Fort Erie**; Instagram posts referencing
  **June Seniors Month** and **National Volunteer Week**.
- **Confidence:** HIGH on existence/contact; **the age gate is HIGH-confidence as PUBLISHED and
  MEDIUM-confidence as PRACTICE.**

### ⭐ CSSN / "Happy In My Home" — Meals on Wheels for Welland · Pelham · Grimsby · Lincoln · West Lincoln
- **Who runs it:** Community Support Services of Niagara, trading as **Happy In My Home** ⭐
  **`happyinmyhome.ca` IS CSSN's own site** — `cssniagara.com`, `communitysupportservicesniagara.ca`
  and `ccwn.ca` are all **NXDOMAIN**, and `cssn.ca` **resets the connection**. This closes
  `01_municipal_sub_west.md`'s open item #6 ("CSSN's own operational detail… not verified at CSSN
  itself"): **the reason nobody verified it is that the agency's site is under a different name.**
- **Which municipalities (verbatim):** *"Our Meals on Wheels program services the **Welland/Pelham
  and Grimsby/Lincoln and West Lincoln** areas."*
- **⭐ Disability hook, quoted verbatim:** *"Are you an older adult (65+), **or an adult living with
  a disability**, that requires nutritiously balanced meals?"* — **an explicit under-65 disability
  route, stated as an alternative to the age test, not a subset of it.**
- **Ages:** 65+ **OR** adult with a disability. **The disability route has no upper or lower adult
  bound published.**
- **Cost:** *"at a **nominal fee**"*; *"invoices are sent monthly and **billed via Direct Debit**;
  other payment plans may be available, please inquire."* ⚠ **No dollar figure published.**
- **Operational detail a caregiver needs, quoted:** delivery *"Monday through Friday during the
  lunch hour (**11am to 1pm**)"* · *"**must be home to receive your meal**"* · *"Choose your
  preferred menu; **dietary restrictions considered**"* · *"**Pause the program** for planned and
  unplanned absences."*
- **How to apply:** **905-682-3800 · ext. 752 Lincoln/West Lincoln/Grimsby · ext. 771
  Welland/Pelham**; or the on-page Client Interest Form (*"a member of our team will contact you in
  2-3 business days"*); or **"Book Rides & Meals Online"** — an online booking portal.
- **URLs:** `https://happyinmyhome.ca/services/meals-on-wheels/` — **LOADED-OK** (200, 152,458 B) ·
  `https://happyinmyhome.ca/wp-json/wp/v2/pages?per_page=100&_fields=link,title,modified` —
  **LOADED-OK, real JSON, 25 pages** (the cheapest currency tool on this agency)
- **Offices (all three, from the same page):** **St. Catharines: 320 Vansickle Rd., Unit 3** ·
  **Beamsville: 5046 Valleyview Rd.** · **Welland: 800 Niagara St., in the Seaway Mall**
- **Currency evidence:** wp-json `modified` **2026-07-15** — five weeks old, first-party, dated.
- **Confidence:** **HIGH**
- **Already carried?** CSSN is named in 8 prior findings files; **`happyinmyhome.ca` as CSSN's own
  domain, the three offices, the per-municipality extensions and the disability-hook prose are in
  none of them.**
