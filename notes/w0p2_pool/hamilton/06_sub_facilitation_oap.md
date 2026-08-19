# FINDER 06 sub-sweep — Hamilton, Ontario
## AXIS A: independent facilitation / person-directed planning · AXIS B: Ontario Autism Program providers

Run date: 2026-08-19. Care Receiver age band 0–65.
Scope discipline: private for-profit clinics EXCLUDED; only non-profits / charities / public agencies kept.

---

# HEADLINE VERDICTS

**AXIS A — There is NO independent facilitation ORGANISATION based in or serving Hamilton.**
Ontario's named independent-facilitation sector has exactly two organisations on the field's own
register (OIFN's "Independent Facilitation Organizations" list): **Facile Futures** (Stratford —
London-Middlesex / Huron-Perth / Grey-Bruce) and **Windsor Essex Brokerage for Personal Supports**
(Windsor-Essex). Neither serves Hamilton. What Hamilton has instead is **two individual sole
practitioners** physically inside the City of Hamilton — Tina Santarelli (Binbrook) and Carrie Leo
(Stoney Creek) — each listed on a different provincial directory. Method for the absence is in the
HUNT RECORD (four independent enumerations, not a fetch-only miss).

**AXIS B — AccessOAP does NOT publish a provider directory on accessoap.ca. The real public
directory is a SEPARATE SITE: `https://oapproviderlist.ca/search/` (LOADED-OK, server-rendered,
geo-filterable, paginated).** The earlier /service-provider-directory and /find-a-provider guesses
were never real routes on that host. Route established from accessoap.ca's own `/providers/` page,
which links out to it in its own words. The directory is a **voluntary list of INDIVIDUAL
CLINICIANS** (behaviour analysts, SLPs, OTs), not agencies — and within 25 km of Hamilton it returns
**110 clinician cards / ~356 org mentions, of which the overwhelming majority are private for-profit
clinics and therefore OUT of scope.** The in-scope non-profit yield is four organisations, and three
of those four had to come from **ontario.ca's OAP delivery-agent tables**, not from the provider list.

---

# AXIS A — CANDIDATES

## A1 — Tina Santarelli, Independent Facilitator  · CONFIDENCE: MEDIUM
- **Entity**: Individual sole practitioner. Independently verifiable via the Ontario Independent
  Facilitation Network's public listings directory (an OIFN-run register, not a self-published page).
- **URLs loaded**:
  - `https://oifn.ca/independent-facilitator-listings/tina-santarelli/` — **LOADED-OK (200)**
  - `https://oifn.ca/wp-json/wp/v2/wpbdp_listing?per_page=100` — **LOADED-OK (200)**, JSON
- **Catchment IN THE SOURCE'S WORDS**: listing field `Coverage Area` = **"Hamilton-Niagara"**.
  Listing field `City` = **"BINBROOK"**, `Postal Code` = **"L0R 1C0"**. Binbrook is inside the City
  of Hamilton (former Glanbrook, amalgamated 2001) — so this is a Hamilton-resident facilitator whose
  own declared coverage area names Hamilton.
- **Disability eligibility QUOTED from the listing's own prose** (not inferred from the name):
  > "I specialize in person-centered planning, supporting individuals particularly those with
  > developmental disabilities and complex needs to define their vision for the future and take
  > meaningful steps toward their goals."
  and
  > "I use a strengths-based, trauma-informed approach, focusing on building natural supports,
  > fostering inclusion, and connecting people to their communities."
- **Verifiable contact + the page it came from**: Phone **9053798422**, published in the `Phone` field
  of `https://oifn.ca/independent-facilitator-listings/tina-santarelli/`. No website field populated;
  OIFN also exposes a "Contact listing owner" message form on that same page.
- **DATED thing showing it currently operates**: WP REST `date` / `modified` =
  **2026-04-29T13:12:12 / 2026-04-29T13:12:13** — the listing was created and last touched four
  months ago. OIFN's directory sitemap (`https://oifn.ca/sitemap-1.xml`) carries
  `lastmod 2026-08-13`, i.e. the register itself is actively maintained.
- **Scope caveat for the orchestrator**: independent facilitation in Ontario is a **non-regulated,
  fee-charging private practice** — OIFN says so itself (see A-NOTE-1). A sole practitioner billing
  families/Passport funds is arguably a "private for-profit business" under this sweep's exclusion
  rule. Flagging rather than deciding: she is the single best Hamilton-resident hit on the axis as
  briefed, but she is not an organisation and not a charity.

## A2 — Carrie Leo, Independent Facilitator  · CONFIDENCE: MEDIUM-LOW
- **Entity**: Individual sole practitioner. Independently verifiable via **Partners for Planning
  (P4P) Planning Network**'s "Independent Facilitators and Planners" directory — a *different*
  provincial register from OIFN, so this is genuine cross-source corroboration that Hamilton has
  practitioners even though it has no organisation.
- **URLs loaded**:
  - `https://www.planningnetwork.ca/get-connected/facilitators` — **LOADED-OK (200)**; page body is
    **JS-only**, records extracted from the embedded `__NEXT_DATA__` JSON payload.
  - `https://www.planningnetwork.ca/sitemap.xml` — **LOADED-OK (200)**
  - `https://planningnetwork.ca/en-ca/` — **LOADED-OK (200) but JS-only** (renders "Loading…" to a
    fetcher; the `www.planningnetwork.ca` host is the one that server-renders the payload)
  - `https://r.jina.ai/https://planningnetwork.ca/en-ca/about-us` — **403** (jina proxy itself
    challenged: "Enable JavaScript and cookies to continue") — not needed, direct fetch worked
- **Catchment IN THE SOURCE'S WORDS**: directory record fields `city` = **"Stony Creek"**,
  `postalCode` = **"L8J 3Y8"**. Stoney Creek is inside the City of Hamilton (amalgamated 2001).
  Note the record's `regionID` is **null** — P4P did not assign her a region, so there is **no
  explicit coverage-area sentence** for her. Her Hamilton connection is by *address*, not by a
  declared catchment. This is exactly why her confidence is a notch below A1.
- **Disability eligibility QUOTED**: the P4P record carries **no eligibility prose at all** — the
  entry is name/city/postal/phone/email only. The only eligibility statement available is the one
  governing the directory as a whole, from P4P's own page title/heading:
  > "Find Planning Supports in Ontario"
  > "Check out this directory to find planning supports that can help you and your family member
  > with a disability to create a vision for their future…"
  **Do not upgrade this candidate without pulling disability-eligibility prose from a source of her
  own.** Per the evidence bar, name-based inference is not permitted and I have not made one.
- **Verifiable contact + the page it came from**: Phone **905-912-0610**, email
  **careuniqueplanning@hotmail.com**, both from the `ProfessionalService` record on
  `https://www.planningnetwork.ca/get-connected/facilitators`. Her `website` field points back at the
  P4P directory itself (i.e. she has no independent site).
- **DATED thing**: the P4P sitemap gives `lastmod 2026-08-19T18:07:45Z` for
  `/planners-and-facilitators` — the directory was regenerated **today**. That dates the *register*,
  not her individual entry; P4P exposes no per-record date. Weaker dating than A1.

## A3 — Helen Sanderson Associates (HSA) Canada / Barb Swartz-Biscaro  · CONFIDENCE: LOW
- **Entity**: A named consultancy, listed on BOTH provincial registers (OIFN listings + P4P
  facilitators), so the entity is real and independently verifiable.
- **URLs loaded**:
  - `https://oifn.ca/independent-facilitator-listings/barb-swartz-biscaro-2/` — **LOADED-OK (200)**
  - `https://oifn.ca/allies-helpful-connections/` — **LOADED-OK (200)**
- **Catchment IN THE SOURCE'S WORDS**: OIFN listing field `Coverage Area` =
  **"Central East , Central West , Hamilton-Niagara , North East , Northern , Toronto"** — Hamilton
  is explicitly inside the declared coverage. But `City` = **"Dunchurch"**, `Postal Code` =
  **"P0A1G0"** (Parry Sound district, ~350 km from Hamilton), and the bio confirms
  > "She lives with her family on their hobby farm in Dunchurch, ON."
- **Disability eligibility QUOTED** from the listing bio:
  > "Barb has experience with supporting people with developmental disabilities, acquired brain
  > injury, mental health needs, sexual violence, end of life/long-term care and in the education
  > sector."
- **Verifiable contact**: Phone **705-773-9736**, website **https://www.hsacanada.ca** — both from
  the OIFN listing page above. P4P gives email **barbs@hsacanada.ca**.
- **DATED thing**: WP REST `date`/`modified` = **2026-05-01T14:21:08** (listing refreshed 3½ months
  ago).
- **Why LOW**: this is a *travelling provincial consultancy that will take Hamilton work*, not a
  Hamilton service. OIFN's own allies page describes HSA Canada as
  > "an international training, development and consultancy team"
  — i.e. a **for-profit consultancy**, which puts it squarely inside this sweep's exclusion rule.
  Recorded for completeness of the axis, recommended for exclusion.

## A4 — "Parents Reaching Out" (Dundas)  · CONFIDENCE: LOW — DO NOT SHIP AS-IS
- **Entity**: Listed as a family network on P4P's Family Networks directory with `city` = **"Dundas"**
  (inside the City of Hamilton). This is the ONLY entry in a 43-row provincial family-network
  directory that sits in Hamilton.
- **URL loaded**: `https://www.planningnetwork.ca/get-connected/family-networks` — **LOADED-OK (200)**,
  records from `__NEXT_DATA__`.
- **Fails the evidence bar on three counts**: (a) **no verifiable contact** — the record's `telephone`
  and `email` fields are both null; (b) the only `website` is a **private Facebook group**
  (`https://www.facebook.com/groups/2015800721977223/`), which is not an independently verifiable
  entity and cannot be fetched for eligibility prose; (c) **no disability eligibility prose exists**
  in any loadable source, so shipping it would require exactly the name-based inference the bar
  forbids. Logged so the next pass does not re-discover it; **not** proposed as a row.

## A-NOTE-1 — provincial bodies checked, and what each actually is
Recorded because the brief named these specifically and the orchestrator should not re-hunt them:
- **OIFN (oifn.ca)** — the network itself; publishes the facilitator register, **not** a member-
  organisation directory (the post type is literally `wpbdp_listing`, "Independent Facilitator
  Listings", and it holds exactly **4** records province-wide). OIFN disclaims any vetting:
  > "OIFN does not oversee, evaluate, or certify the work of independent facilitators or Independent
  > Facilitation Organizations."
  > "As Independent Facilitation is a non-regulated practice, and there is no universally recognized
  > local, regional, or federal body that holds the liability or provides monitoring for independent
  > facilitators…"
  This is the sector's own statement that it is unregulated private practice — it is why A1/A2 carry
  a for-profit caveat.
- **Partners for Planning / P4P / planningnetwork.ca** — a Toronto non-profit (290 Carlaw Ave,
  Suite 207, Toronto M4M 3L1; info@p4p.ca; 416.232.9444) publishing **province-wide free resources**
  and three directories. It is a **provincial resource publisher, not a Hamilton delivery agent** —
  out of scope as an entity itself under the "only the LOCAL DELIVERY AGENT counts" rule. Its value
  here was as a directory (A2, A4).
- **Microboards Ontario** — **the .ca domain does not exist** (`microboardsontario.ca` and
  `www.microboardsontario.ca` both return **NXDOMAIN — no A record**). The live site is
  **`https://www.microboardsontario.com/`** — **LOADED-OK (200)**. Provincial, not Hamilton-specific;
  self-describes as helping families incorporate
  > "a group of committed family and friends who join with a person with a developmental disability
  > to create a supportive not-for-profit corporation."
  Currently operating — dated evidence on the homepage: *"Our first cohort starts August 24"* and
  *"Sept 16-17 - Community Living Ontario Conference"*. **No Hamilton catchment statement anywhere on
  the page.** Provincial body → out of scope as a local row, but worth knowing it is alive.
- **Families for a Secure Future** — **could not be reached and I am NOT calling it closed.**
  All four domain variants return **NXDOMAIN (no DNS A record)**: `familiesforasecurefuture.ca`,
  `www.familiesforasecurefuture.ca`, `familiesforasecurefuture.com`, `familiesforasecurefuture.org`.
  A WebSearch result still surfaces `https://www.familiesforasecurefuture.ca/independent-facilitation/`
  as a live title, so the likely reading is a **domain lapse or migration**, not a wind-up. Per the
  standing rule (a fetch-only miss is not a verified absence, and post-relaunch 404s mean "moved"),
  this one is **UNRESOLVED — needs a browser check**, not an absence claim. Its historic base is
  Halton/Peel, so even if recovered it is unlikely to be a Hamilton row.
- **PLAN (Planned Lifetime Advocacy Network) affiliates** — the Ontario expression of this is P4P
  (above); no separate Hamilton PLAN affiliate appeared in any of the four enumerations.
- **Deohaeko Support Network** — did not appear in ANY of the four provincial enumerations
  (OIFN listings, OIFN allies, P4P facilitators, P4P family networks). It is a Durham/Pickering
  entity; **no Hamilton evidence found and none claimed.** Not separately fetched — flagging that
  this specific name is the one gap in my AXIS A coverage.
- **Individualized Funding Coalition for Ontario (individualizedfunding.ca)** — **LOADED-OK (200)**.
  Checked because it is the other body that might hold a facilitator register. **It does not** — its
  independent-facilitation page routes readers to OIFN:
  > "Connect with the Ontario Independent Facilitation Network."
  No directory of its own, so no additional Hamilton names. Dead end, closed.

---

# AXIS B — CANDIDATES

## B1 — McMaster Children's Hospital Autism Program (Hamilton Health Sciences)  · CONFIDENCE: HIGH
- **Entity**: Public hospital programme — Hamilton Health Sciences / McMaster Children's Hospital,
  based at Ron Joyce Children's Health Centre. Not a foundation, not for-profit → in scope.
  Corroborated three ways: its own HHS page, ontario.ca's OAP delivery tables, and ~20 separate
  clinician records on the OAP Provider List naming it as their organisation.
- **URLs loaded**:
  - `https://www.hamiltonhealthsciences.ca/mcmaster-childrens-hospital/areas-of-care/autism-program/`
    — **LOADED-OK (200)**
  - `https://www.ontario.ca/page/ontario-autism-program-foundational-family-services` — **LOADED-OK (200)**
  - `https://www.ontario.ca/page/ontario-autism-program-entry-school-program` — **LOADED-OK (200)**
  - `https://www.ontario.ca/page/ontario-autism-program-urgent-response-services` — **LOADED-OK (200)**
- **Catchment IN THE SOURCE'S WORDS** (HHS's own page):
  > "We serve families in Hamilton, Burlington, Oakville, Brantford, Niagara, and surrounding areas."
  And from ontario.ca's Entry to School table, where HHS is the **West region lead**:
  > "Local areas served: Hamilton, Niagara, Haldimand-Norfolk, Brant, Six Nations of the Grand River,
  > Mississaugas of the Credit First Nation"
  > "Partnered with: Bethesda Community Services Inc., Haldimand-Norfolk Resource Education and
  > Counselling Help (H-N REACH), Lansdowne Children's Centre, Niagara Children's Centre, Six Nations
  > Health S[ervices]"
- **Disability eligibility QUOTED from eligibility prose**:
  > "Our services are available to autistic children and youth up to the age of 18, with some
  > services available for young adults up to age 21."
  > "Prior to accessing Autism services at McMaster Children's Hospital, children must receive an
  > Autism Spectrum Disorder (ASD) diagnosis."
  > "Once a child has received an ASD diagnosis by a qualified professional, they are eligible for
  > the Ontario Autism Program (OAP)."
  Age band sits inside the 0–65 Care Receiver bound.
- **What it delivers, in its own words** (this is the OAP-funding hook the axis asked for):
  > "The MCH Autism Program offers a broad range of funded services and supports under the Ontario
  > Autism Program (OAP) including Foundational Family Services, Caregiver Mediated Early Years
  > (CMEY) Services, the Entry to School (ETS) Program, School Support Program, Urgent Response
  > Services, and Fee-Based Core Clinical Services."
  It is additionally the **ASD Diagnostic Hub lead for the provincial West Region**:
  > "McMaster Children's Hospital serves as the ASD Diagnostic Hub lead for the provincial West
  > Region, where it partners with organizations across the region to provide ASD diagnostic
  > assessments for children and youth close to home."
- **Verifiable contact + the page it came from**:
  - Foundational Family Services row, ontario.ca FFS table: *"McMaster Children's Hospital / Ron Joyce
    Children's Health Centre || 325 Wellington Street North, Hamilton, Ontario || 905-521-2100
    ext. 78972 || Western"*
  - Entry to School, ontario.ca ETS page: **entrytoschool@hhsc.ca**, **905-521-2100 ext. 70019**
  - Switchboard **905.521.2100**, from the HHS page header.
- **DATED thing showing it currently operates**: live site-wide operational banner on the HHS page —
  *"Hamilton General Hospital parking garage closure June 22 - October 2026."* Plus its presence in
  the currently-published ontario.ca OAP delivery tables.

## B2 — Woodview Mental Health and Autism Services (Hamilton site)  · CONFIDENCE: HIGH
- **Entity**: Registered Canadian charity — **Charitable Registration Number 119303923RR0001**,
  printed in the site footer. Non-profit → in scope. **This is the strongest genuinely-community
  (non-hospital) AXIS B find, and it covers ADULTS, which B1 does not.**
- **URLs loaded**:
  - `https://woodview.ca/` — **LOADED-OK (200)**
  - `https://woodview.ca/autism-services/` — **LOADED-OK (200)**
  - `https://woodview.ca/hamilton-autism-services/` — **LOADED-OK (200)**
  - `https://woodview.ca/hamilton-autism-services/life/` — **LOADED-OK (200)**
  - `https://woodview.ca/sitemap_index.xml` + `https://woodview.ca/page-sitemap.xml` — **LOADED-OK (200)**
    (note: `<loc>` values are CDATA-wrapped, so a naive `<loc>[^<]+</loc>` grep silently returns
    nothing — this cost me one empty pass, recorded in the HUNT RECORD)
- **Catchment IN THE SOURCE'S WORDS**: Woodview runs three separate geographic streams and states
  each one's catchment explicitly on `/autism-services/`:
  > "Brantford Autism Services — We serve families in Brantford, the County of Brant, and Paris, Ontario."
  > "Halton Autism Services — We serve families in Burlington, Oakville, Milton, Halton Hills, and
  > Georgetown. We are also able to serve families from all over Ontario through the virtual services
  > that we offer"
  Hamilton is its own third stream with its own intake line and its own address:
  > "Hamilton 905-527-9771 ext. 182 hamiltonintake@woodview.ca"
  > "Hamilton Services are now located at 1353 Barton Street East, Hamilton."
  And, importantly, residency is NOT required — from the L.I.F.E. programme page:
  > "Participants are not required to be a Hamilton resident."
- **Disability eligibility QUOTED from eligibility prose** (L.I.F.E. Adult Day Program):
  > "It is a fee-for-service daily group designed to support adult individuals with Autism Spectrum
  > Disorder (ASD) and / or other neurodivergencies. No referral is needed"
  > "The L.I.F.E. program provides learning opportunities and community-based experiences that
  > promote skill development in individuals with Autism Spectrum Disorder and / or other
  > neurodivergencies."
  And the Hamilton stream overall:
  > "Hamilton Autism Services offer supportive services to children, youth, and adults with autism to
  > help them achieve positive outcomes as well as increased quality of life and independence."
- **OAP-funding hook, in its own words** — this is why it belongs on AXIS B:
  > "We have a variety of Fee for Service Adult Programs and a mix of Funded and Fee For Service
  > Child and Youth autism services based out of our new location at 1353 Barton Street East in
  > Hamilton!"
  ("Fee for service" here = purchasable with an OAP core-clinical funding allocation, per the OAP
  rule that families may buy eligible services from providers of their choice.)
- **Hamilton programme inventory** (from `page-sitemap.xml`, all under `/hamilton-autism-services/`):
  PEERS® Social Skills for Teens (12–18) · Transition to High School (Gr 7–10) · After School Social
  Skills Respite Group (7–17) · PEERS® for Adults (18+) · L.I.F.E. Adult Day Program (18+) ·
  One-to-One Support (18+) · Young Adult Social Group · Social & Recreational Program (18+) ·
  R.I.S.E. Program (18+) · Manor Residential Program · Supported Independent Living.
  Two of these are described as *"8 majority-subsidized programs at various community locations"*.
- **Verifiable contact + the page it came from**: **1353 Barton Street East, Hamilton**;
  **905-527-9771 ext. 182**; **hamiltonintake@woodview.ca** — all from
  `https://woodview.ca/hamilton-autism-services/`. Head office 69 Flatt Road, Burlington L7P 0T3.
- **DATED thing**: footer *"Copyright © 2025 Woodview Mental Health and Autism Services"*; homepage
  carries a dated live event, *"Walk & Roll for Woodview … September 12, 2026"*; and the Hamilton page
  advertises the Barton Street move as recent ("are now located at").
- **NB for the orchestrator**: Woodview also appears on ontario.ca's Caregiver-Mediated Early Years
  table, but there its *"Local areas served: Halton"* — **Halton only**. Do not let the CMEY row leak
  a Hamilton claim; Woodview's Hamilton entitlement comes from its own Hamilton stream, not from CMEY.

## B3 — Contact Brant  · CONFIDENCE: HIGH (for the Hamilton catchment claim)
- **Entity**: Non-profit child-and-youth service access agency. In its own words:
  > "Contact Brant is funded by the Ministry of Children, Community and Social Services."
  Not for-profit → in scope.
- **URLs loaded**:
  - `https://www.contactbrant.net/` → redirects to `https://contactbrant.net/` — **LOADED-OK (200)**
  - `https://www.ontario.ca/page/ontario-autism-program-urgent-response-services` — **LOADED-OK (200)**
- **Catchment IN THE SOURCE'S WORDS** — from ontario.ca's OAP Urgent Response Services table, West
  region, where Contact Brant is the **lead organisation**:
  > "Contact Brant — Local areas served: Brant/Brantford, Haldimand/Norfolk, Hamilton, and Niagara"
  **This is the load-bearing sentence**: Contact Brant's *own* website is Brant-focused and does not
  name Hamilton, so the Hamilton catchment rests on the authoritative provincial table, not on the
  agency's self-description. Recorded plainly so nobody later "corrects" it away.
- **Disability eligibility QUOTED from eligibility prose** (ontario.ca URS page):
  > "To be eligible for OAP urgent response services, you/your child must be: registered in the OAP
  > experiencing one or more key high-risk factors that: have started or worsened in the last 14 days
  > can be supported by OAP urgent response services"
  > "High-risk factors include: aggression property destruction violent thinking fire setting harm to
  > animals risk of exploitation self-injurious behaviour suicidal thoughts or behaviour
  > inappropriate sexual behaviour flight risk"
  Access route, in the source's words:
  > "you can contact the lead organization for urgent response services in your area yourself to
  > start the intake process"
  — i.e. **self-referral is permitted**, which is the operationally useful fact for a caregiver.
- **Agency self-description of who it serves** (contactbrant.net):
  > "Find support for children and youth, including those with Autism, FASD, developmental
  > challenges, special needs, and cross-sectoral service needs."
- **Verifiable contact + the page it came from**: **information@contactbrant.net**, **519-758-8228**,
  toll-free **1-877-613-3422**, `www.contactbrant.net` — the email/phone appear both in the ontario.ca
  URS table and in contactbrant.net's own header.
- **DATED thing**: site footer *"Contact Brant ©2025 – All Rights Reserved"*; and it is named as a
  current lead agency in the live ontario.ca URS table.

## B4 — SAAAC Autism Centre (delivering with AlphaBee)  · CONFIDENCE: MEDIUM
- **Entity**: Registered charity — **Charity #822333829RR0001**, printed in its site footer.
  Non-profit → in scope. Scarborough-based.
- **URLs loaded**:
  - `https://www.saaac.org/` → redirects to `https://saaac.org/` — **LOADED-OK (200)**
  - `https://www.ontario.ca/page/ontario-autism-program-caregiver-mediated-early-years-programs`
    — **LOADED-OK (200)**
- **Catchment IN THE SOURCE'S WORDS** — ontario.ca Caregiver-Mediated Early Years table:
  > "South Asian Autism Awareness Centre (SAAAC) partnered with AlphaBee — Program offered: JASPER —
  > Local areas served: Toronto, York, Peel, Halton, and **Hamilton**"
  > "Service available in the following language(s): English. Translation support will be available
  > as needed for French, Tamil, Urdu, Hindi, Mandarin, Bengali, Farsi, Malayalam and Kannada."
  > "Online/virtual programs: yes, for families located anywhere in Ontario as space allows"
- **Disability eligibility QUOTED**: from SAAAC's own homepage —
  > "Helping individuals, caregivers & families on their autism journey."
  > "At SAAAC Autism Centre, we have been igniting hope and empowering families with our
  > evidence-based and culturally responsive support since 2008."
  Programme-level eligibility for the Hamilton-serving stream comes from the OAP CMEY rules
  (children **12–48 months**, per AccessOAP: *"Caregiver-mediated Early Years programs support
  eligible families with children between 12-48 months of age"*). Inside the 0–65 bound.
- **Verifiable contact + the page it came from**: SAAAC publishes a "Contact us" route and a
  "New to SAAAC? Register now" intake CTA on `https://saaac.org/`. **Weakness: I did not extract a
  direct phone/email** — the homepage routes through a contact page I did not load. **This is the one
  unmet field on B4** and the reason it is MEDIUM, not HIGH.
- **DATED thing**: footer *"© SAAAC Autism Centre 2026"*; homepage news item
  *"A Community Showed Up: 2026 Walk-A-Thon Raises Over $143,000"*.
- **Caveat**: the Hamilton service is **one JASPER programme delivered in partnership with AlphaBee**
  (a for-profit clinic), not a SAAAC Hamilton site. Treat as "provincial charity with a named Hamilton
  catchment for one OAP stream", not as a Hamilton agency.

## B-EXCLUDED — what the OAP Provider List actually returned, and why almost none of it ships
The 25 km / Hamilton geo-query returned **110 clinician cards across 11 pages**. Recording the
exclusion explicitly so a later pass does not re-mine this seam expecting a yield:
- **Private for-profit clinics (EXCLUDED by brief)** — the bulk. Hamilton-located examples:
  Behaviour Innovations (57 Young St), AlphaBee Centre (440 Main St E), Momentum Autism Services
  (620 Upper James St), Positive Behavior Supports Corp. (26 Bruce Park Dr), Elevate Behavioural
  Services, Niche Speech-Language Therapy (23 East 22nd St), Teach Me My Way (550 Fennell Ave E),
  Lear Communication (310 Limeridge Rd W), Incredible Speech & Co. (1000 Upper Gage Ave),
  Mountain Speech Language Services (16 Harlowe Rd), Collaborative Approach Therapy Services
  (40 Centennial Pkwy N), Future Bookworm (409 Charlton Ave W), Anderson Therapy Services (Dundas),
  Zebra Therapy (Dundas), Virtual Speech Therapy Canada (Ancaster), Kaili Ets Family Wellness
  (Stoney Creek), Always Connected Treatment Network (420 Crerar Dr), plus a long Burlington/Oakville
  tail (S.L. Hunter SpeechWorks, Elemenoe, Canoe Therapy, SMILE Therapy for Kids, Monarch House,
  PATHways Centre, Bonds Autism Centre, Missing Links Autism, The ABA Shala, Endless Abilities…).
- **School boards (out of scope — employers of clinicians, not disability service agencies)**:
  Hamilton Wentworth District School Board (20 Education Court), Halton District School Board.
- **Non-Hamilton catchment despite appearing in the radius**: ErinoakKids Centre for Treatment and
  Development — Brampton / Mississauga / Oakville; ontario.ca puts its areas served at
  *"Peel, Dufferin, Halton"* and *"York, Simcoe, Peel, Halton, Dufferin/Wellington, Waterloo"*.
  **ErinoakKids is NOT Hamilton's children's treatment centre — McMaster Children's Hospital is.**
  Flagging because the two are easy to conflate and ErinoakKids surfaces in a Hamilton radius search.
- **Seen but unresolved**: "Central west specialised developmental services" appeared as an
  organisation string on one clinician card with **no address and no catchment prose**. Not chased.
  Left as a lead, not a claim.

---

# HUNT RECORD

## Every URL loaded, with status

### AXIS A
| URL | Status |
|---|---|
| `https://oifn.ca/sitemap.xml` | **LOADED-OK 200** — sitemap index, `lastmod 2026-08-13` |
| `https://oifn.ca/sitemap_index.xml` | **404** (wrong convention; the Jetpack site uses `sitemap.xml` → `sitemap-1.xml`) |
| `https://oifn.ca/sitemap-1.xml` | **LOADED-OK 200** — 71 URLs, full site enumerated |
| `https://oifn.ca/wp-json/wp/v2/types` | **LOADED-OK 200** — revealed post type `wpbdp_listing` |
| `https://oifn.ca/wp-json/wp/v2/wpbdp_listing?per_page=100` | **LOADED-OK 200** — **count = 4**, the whole register |
| `https://oifn.ca/independent-facilitator-listings/` | **LOADED-OK 200 but JS-only listing grid** ("Independent Facilitator Listings (4)"; individual entries not in HTML) |
| `https://oifn.ca/find-an-independent-facilitator/` | **LOADED-OK 200** — same JS-only grid |
| `https://oifn.ca/independent-facilitator-listings/tracey-doncses/` | **LOADED-OK 200** |
| `https://oifn.ca/independent-facilitator-listings/eric-burgin/` | **LOADED-OK 200** |
| `https://oifn.ca/independent-facilitator-listings/tina-santarelli/` | **LOADED-OK 200** |
| `https://oifn.ca/independent-facilitator-listings/barb-swartz-biscaro-2/` | **LOADED-OK 200** |
| `https://oifn.ca/allies-helpful-connections/` | **LOADED-OK 200** — the "Independent Facilitation Organizations" list |
| `https://oifn.ca/other-resources/` | **LOADED-OK 200** — publications only, no orgs |
| `https://www.planningnetwork.ca/` | **LOADED-OK 200** (6.4 MB) |
| `https://www.planningnetwork.ca/sitemap.xml` | **LOADED-OK 200** |
| `https://www.planningnetwork.ca/sitemap_index.xml` | **200 but SPA shell** (Next.js HTML, not XML) |
| `https://www.planningnetwork.ca/robots.txt` | **200 but SPA shell** (Next.js HTML, not robots) |
| `https://www.planningnetwork.ca/get-connected/facilitators` | **LOADED-OK 200, JS-only body** — 23 records via `__NEXT_DATA__` |
| `https://www.planningnetwork.ca/get-connected/family-networks` | **LOADED-OK 200, JS-only body** — 43 records via `__NEXT_DATA__` |
| `https://planningnetwork.ca/en-ca/` | **200 but JS-only** — renders "Loading…" |
| `https://r.jina.ai/https://planningnetwork.ca/en-ca/about-us` | **403** — proxy itself challenged |
| `https://microboardsontario.ca/` · `https://www.microboardsontario.ca/` | **DNS NXDOMAIN — no A record** |
| `https://www.microboardsontario.com/` | **LOADED-OK 200** — the live site |
| `https://www.familiesforasecurefuture.ca/` (+ `/independent-facilitation/`, `.com`, `.org`) | **DNS NXDOMAIN — all four variants** |
| `https://individualizedfunding.ca/about/independent-facilitation/` | **LOADED-OK 200** — no directory, routes to OIFN |

### AXIS B
| URL | Status |
|---|---|
| `https://www.accessoap.ca/robots.txt` | **LOADED-OK 200** — **no `Sitemap:` directive** |
| `https://www.accessoap.ca/sitemap.xml` | **200 but redirects to `/page-not-found`** — no sitemap exists |
| `https://www.accessoap.ca/` | **LOADED-OK 200** — full nav enumerated (12 routes) |
| `https://www.accessoap.ca/providers/` | **LOADED-OK 200** — **the page that names the real directory** |
| `https://www.accessoap.ca/oap-services/` | **LOADED-OK 200** — five service streams |
| `https://www.oapproviderlist.ca/` → `https://oapproviderlist.ca/` | **LOADED-OK 200** |
| `https://www.oapproviderlist.ca/robots.txt` | **LOADED-OK 200** — `Allow: /` |
| `https://www.oapproviderlist.ca/sitemap.xml` → `/sitemap_index.xml` | **LOADED-OK 200** |
| `https://oapproviderlist.ca/page-sitemap.xml` | **LOADED-OK 200** — 55 pages, **no provider profiles indexed** |
| `https://oapproviderlist.ca/search/` | **LOADED-OK 200** — **results server-rendered in HTML** |
| `https://oapproviderlist.ca/wp-content/themes/digia/assets/js/search.min.js` | **LOADED-OK 200** — revealed `lat`/`lng` URL params |
| `https://oapproviderlist.ca/search/?address=…&lat=43.2557&lng=-79.8711&distance=25&pg=1..11` | **LOADED-OK 200 ×11** — 110 cards |
| `https://www.ontario.ca/page/ontario-autism-program` | **LOADED-OK 200** — child-page index |
| `…/ontario-autism-program-foundational-family-services` | **LOADED-OK 200** |
| `…/ontario-autism-program-entry-school-program` | **LOADED-OK 200** |
| `…/ontario-autism-program-caregiver-mediated-early-years-programs` | **LOADED-OK 200** |
| `…/ontario-autism-program-urgent-response-service` (singular) | **404 — URL MOVED, not ended** |
| `…/ontario-autism-program-urgent-response-services` (plural) | **LOADED-OK 200** — the live page |
| `https://www.hamiltonhealthsciences.ca/mcmaster-childrens-hospital/areas-of-care/autism-program/` | **LOADED-OK 200** |
| `https://woodview.ca/` · `/autism-services/` · `/hamilton-autism-services/` · `/hamilton-autism-services/life/` | **LOADED-OK 200 ×4** |
| `https://woodview.ca/robots.txt` · `/sitemap_index.xml` · `/page-sitemap.xml` | **LOADED-OK 200 ×3** |
| `https://www.contactbrant.net/` → `https://contactbrant.net/` | **LOADED-OK 200** |
| `https://www.saaac.org/` → `https://saaac.org/` | **LOADED-OK 200** |
| `https://www.autismontario.com/robots.txt` · `/sitemap.xml` | **LOADED-OK 200 ×2** |
| `https://www.autismontario.com/chapters/central-west-region` · `/region/west` | **LOADED-OK 200 but JS-only** — no Hamilton text server-side |

## Blocks hit, and how each was got round
1. **AccessOAP has no sitemap and no provider directory.** `sitemap.xml` 200s but lands on
   `/page-not-found`; `robots.txt` carries no `Sitemap:` line. **Got round it by enumerating every
   `href` in the homepage HTML** — the whole public site is 12 routes, so the nav *is* the sitemap.
   That enumeration is what proved no directory route exists on the host and simultaneously found the
   outbound link to the real one.
2. **OIFN's facilitator listings are JS-only.** The page renders "Independent Facilitator Listings
   (4)" but no entries in the HTML. **Got round it via the WordPress REST API**: queried
   `/wp-json/wp/v2/types` to discover the custom post type (`wpbdp_listing` — Business Directory
   Plugin), then pulled `/wp-json/wp/v2/wpbdp_listing?per_page=100`. This also **hardened the count**:
   the API returned exactly 4, matching the page's own "(4)" — so the register is provably complete,
   not truncated. Per-listing structured fields (City / Postal Code / **Coverage Area**) then came
   from the individual listing pages, which *are* server-rendered.
3. **The OAP Provider List ignored a plain `?address=` query.** First Hamilton attempt returned a
   byte-identical result set to the unfiltered page (same 11 "Accepting new clients", same
   Oshawa/Keswick/Markham cards) because the address box is a Google Places widget that supplies
   coordinates. **Got round it by reading the theme's `search.min.js`**, which revealed the page
   rehydrates from `URLSearchParams` keys **`lat` and `lng`**. Re-issuing with
   `lat=43.2557&lng=-79.8711` changed the payload (182 KB → 197 KB, card set changed) — filter
   confirmed working. The same JS dump gave `page_param: "pg"`, which made all 11 pages fetchable
   server-side. **This is the reusable trick for this site.**
4. **Woodview's sitemap `<loc>` values are CDATA-wrapped** (`<loc><![CDATA[https://…]]></loc>`), so a
   standard `<loc>[^<]+</loc>` grep returns **zero rows and looks like an empty sitemap**. Got round
   it by matching the bare URL pattern instead. Recording it because this is a silent false-negative,
   not a visible error — the exact failure mode the "fetch-only miss ≠ absence" rule exists for.
5. **ontario.ca URS page 404'd on the singular URL.** Applied the standing rule (post-relaunch 404 =
   moved) and **got round it by enumerating OAP child pages from the parent hub**
   `https://www.ontario.ca/page/ontario-autism-program`, which gave the plural
   `-urgent-response-services`. That page is what yielded B3.
6. **`/tmp` is shared across this agent tree.** A `curl` that failed with HTTP 000 left a *stale
   sibling-written file* in place, and my extractor happily printed a 211 record about "United Way
   Halton and Hamilton" as though it were the Families-for-a-Secure-Future homepage. Caught it because
   the content was nonsensical for the URL. **Got round it by moving all scratch files to this
   session's private scratchpad and by treating HTTP 000 as "no file written".** Worth propagating to
   the other sub-agents — this could silently contaminate a finding.
7. **`r.jina.ai` did not clear planningnetwork.ca** (403, "Enable JavaScript and cookies to
   continue" — the proxy itself was challenged). Got round it by not needing the proxy: the
   `www.` host server-renders a `__NEXT_DATA__` JSON blob containing every directory record.

## Verified absences, each with its method
- **No independent facilitation ORGANISATION in/serving Hamilton.** Method = four independent
  enumerations, each complete rather than sampled: (1) **OIFN's own "Independent Facilitation
  Organizations" list** on `/allies-helpful-connections/` — names exactly two, Facile Futures
  (Stratford; "serving people with a disability and their families across London, Middlesex,
  Huron-Perth, Grey & Bruce counties") and Windsor Essex Brokerage ("available in Windsor and Essex
  County"); (2) **OIFN's full facilitator register via WP REST**, complete at n=4 with the API count
  matching the page's own "(4)" — Coverage Areas are Central East/North East, Eastern,
  Hamilton-Niagara, and a six-region multi — organisations: none Hamilton; (3) **P4P's facilitator
  directory**, complete at n=23 from `__NEXT_DATA__` — the organisation-shaped entries are York Region
  Lifetime Independent Facilitation (Newmarket), Facile Futures (Stratford), I CAN DECIDE (Newmarket),
  HSA Canada (Dunchurch), Imagine Consultations (Caledon), Branching Out (Orangeville), STEPZ (Fergus),
  Integrated Behaviour Consulting (Barrie), C Fast Consulting (Welland), My Life My Way (Stevensville)
  — **none in Hamilton**; (4) one **WebSearch** ("independent facilitation" organization Hamilton
  Ontario person-directed planning developmental disability), which surfaced only provincial bodies
  and returned no Hamilton organisation. Two named individuals inside Hamilton (A1, A2) were found;
  **zero organisations.**
- **No public provider directory on accessoap.ca.** Method = complete `href` enumeration of the
  homepage AND `/providers/` HTML (identical 12-route nav: `/`, `/about-us/`, `/accessibility/`,
  `/contact-us/`, `/downloads/`, `/families/`, `/faqs/`, `/for-families-already-registered-with-oap/`,
  `/for-families-new-to-the-oap/`, `/fr/`, `/independent-review/`, `/oap-services/`, `/privacy/`,
  `/providers/`) — no directory route among them; **plus** `robots.txt` fetched and confirmed to carry
  **no `Sitemap:` directive**; **plus** `sitemap.xml` confirmed to resolve to `/page-not-found`;
  **plus** the positive finding that `/providers/` links out to a different host. This is a
  structural enumeration, not a fetch-and-shrug.
- **No provider profiles are indexed on oapproviderlist.ca.** Method = fetched
  `sitemap_index.xml` → it declares only two children, `page-sitemap.xml` and `bitforms-sitemap.xml`;
  pulled `page-sitemap.xml` (55 URLs, all pages/forms/applications, zero provider profiles). So the
  directory is **search-only** — there is no crawlable per-provider URL set to enumerate. Any complete
  extraction must go through `/search/` with `lat`/`lng`/`pg` as documented above.
- **No Hamilton chapter on Autism Ontario's site.** Method = fetched `sitemap.xml` (360 KB) and
  grepped all `<loc>` values for `hamilton|chapter|region` — the regional structure is
  East / South / Central East / Central West / North / Toronto / West with **no Hamilton chapter URL**;
  the two candidate region pages were then fetched directly and both are **JS-only with no Hamilton
  text server-side**. **This is an UNRESOLVED absence, not a verified one** — the region pages did not
  render, so Autism Ontario's Hamilton catchment remains unconfirmed either way and needs a browser.

## Not chased — declared gaps
- **Deohaeko Support Network** was never fetched directly; its absence rests only on it not appearing
  in the four provincial enumerations.
- **Families for a Secure Future** is DNS-dead on all four TLD variants but a search result still
  shows a live page title — **treat as moved/lapsed, unresolved, needs a browser**, not as closed.
- **SAAAC's direct phone/email** was not extracted (contact page not loaded) — the one unmet evidence
  field on B4.
- **Autism Ontario's Hamilton catchment** — JS-only, unresolved (see above).
