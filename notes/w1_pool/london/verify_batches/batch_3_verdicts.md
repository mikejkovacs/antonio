# London — verify batch 3 verdicts (44 rows)

Verifier pass 2026-08-22. Method: all typed URLs re-probed in two bulk `curl` passes with a full
Chrome header set (london.ca's UA gate cleared, as the wave brief predicted); bodies rendered to
text and grepped locally; finder files opened for every row whose register fields were lossy.
Every catchment answered TWICE — City of London family / Middlesex township family.

Byte-count tell applied to every probe: **no sub-1 KB 200 appeared in this batch**, so none of the
three known parked London domains is in it. One real failure: `crestsupportservices.ca` → **HTTP
525, 16 bytes** (TLS handshake failure at origin), exactly as the finder recorded.

---
### L004 Day Camp Inclusion Support — City of London
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of London, a municipal corporation; the programme is published on the City's
     own domain. Governmental by definition. PASS.
  2. *URLs* — parent `https://london.ca/living-london/recreation/day-camps` **200, 228,457 B**
     (full Chrome header set; a default UA is gated, per the wave brief). Child
     `…/day-camps/day-camps-program-registration` **200, 203,989 B** — the finder listed this as
     "in sitemap, not loaded"; **I loaded it.** PASS.
  3. *Catchment* — see below. Corrected.
  4. *In-population* — four verbatim eligibility criteria confirmed word-for-word on the live page,
     including *"Your camper works with and/or is supported by an educational assistant at school."*
     PASS.
  5. *Contact* — `inclusiondc@london.ca` and 519-661-5575 both present on the live page. The
     label beside 519-661-5575 is "Recreation Customer Service … Monday to Friday, 8:30 a.m. to
     6 p.m." — it is a registration line, **not** the inclusion line; the inclusion route is the
     mailbox. PASS with the label recorded.
  6. *Current operation* — **"Last modified: Monday, June 22, 2026"** (the finder cited no
     last-modified at all), plus the live 2026 week grid. PASS.
- **What moved:** a great deal. The finder's block is accurate as far as it goes and materially
  incomplete in four places, one of which would make us give a family a wrong answer.
  - ⚠ **THE AGE BOUND IS WRONG AS A ROW-LEVEL FACT.** The finder wrote *"camps are 4 to 12 … No
    age exceptions; 3-year-olds cannot attend."* The page says that **of the neighbourhood summer
    camps only**. The same page also carries **Surprise Day Camp**, verbatim: *"Surprise day camp
    is a specialized summer day camp program to support youth between the ages of **12 to 21 years
    old with differing abilities**. These programs operate in a **1:3 staff to camper ratio**.
    Surprise day camp staff can support **lifts/transfers, feeding, changing, and toileting**."*
    That is the single most in-population offer on the page and the register row does not contain
    it. A row carrying "4–12, no exceptions" tells the family of a 16-year-old with high physical
    needs that London has nothing, when London has a 1:3-ratio camp built for exactly them.
  - ⚠ **AND ITS EXCLUSION, which is a clinical one:** *"**We cannot support GI tube needs.**"* Must
    ship with the offer, not after it.
  - ⚠ **BOTH INCLUSION OPTIONS ARE CAPPED AT TWO WEEKS AND THE ROW DOES NOT SAY SO.** Verbatim:
    *"1:1 Designated Inclusion Support: available for a **maximum of two (2) weeks each summer**."*
    *"City Funded, Family-Hired Support: the city will accommodate and pay for a camper's support
    worker for a **maximum of two (2) weeks each summer** to attend any location (**limited spots
    available**)."* Only the third option — *"Family Funded, Family-Hired Support"* — is uncapped,
    and it is the one the family pays for. The finder's rationale line ("in one of its three
    variants, the City pays for a support worker the family itself hires") is true and drops the
    cap; the cap is the fact that changes what a parent plans for a ten-week summer.
  - ⚠ **A COST CORRECTION.** Finder: *"Camp fees: PA day camp $32.50; extended care a.m. $5.98 /
    p.m. $5.58."* Those are the **PA-day** numbers and they are right. The page ALSO publishes the
    summer numbers, which the row omits: **Neighbourhood day camp 4-day $135.76 / 5-day $169.70;
    Specialty & Surprise 4-day $156 / 5-day $195; extended care $24.70 AM and $24.70 PM per 5-day
    week.** A family budgeting from "$32.50" is out by a factor of five.
  - ⚠ **A CORRECTION AGAINST THE FINDER, both sides quoted.** Finder wrote: *"Day camp fees are
    covered by the **Play Your Way Fund** (above), so the two stack."* The live page says no such
    thing. Its own words are: *"If you require financial assistance, please visit our **child care
    fee subsidy program** page"* — the same sentence appears on the registration child page. The
    string "Play Your Way Fund" occurs twice in the fetched body and **both are navigation/footer
    links, not body copy about camps.** Do not ship the stacking claim; ship the routing sentence
    the City actually publishes (which points at L012, this batch's row 9).
  - ⚠ **A tension worth carrying:** *"Junior campers must be 'school ready' to register, including
    being **toilet trained**"* sits on the same page as an inclusion criterion of *"requires
    assistance with personal care and hygiene such as **toileting**."* The 1:1 stream is evidently
    the relief valve, but the two sentences read as contradictory to a parent, and the row should
    say the toilet-trained rule is the *general* gate that the designated-support route answers.
  - Confirmed unchanged: the intent-to-register gap the finder flagged is real — the page mentions
    the process **only** in the negative (*"the intent to register process is NOT required for our
    Summer Surprise campers"*) and publishes neither its steps nor its deadline anywhere I could
    load. Ships as a named gap.
  - Confirmed unchanged: the school-year waitlist route (*"send your registration request and
    information to inclusiondc@london.ca to be added to the waitlist"*), and *"Inclusion support
    for PA day and holiday camps are **dependent on staff availability**."*
- **Catchment, per municipality:** **CORRECTED — "City of London only" overstates the source.**
  Every camp site listed is inside the city (17 neighbourhood sites plus Storybook Gardens/St.
  George, Boyle Memorial and Fairmont Forest), so the *service is delivered only in London* — but
  **neither the day-camps page nor the registration page publishes any residency requirement**, and
  I found no resident/non-resident fee split. So:
  - **City of London family:** yes, unambiguously.
  - **Middlesex township family (Strathroy-Caradoc, North Middlesex, Southwest Middlesex,
    Middlesex Centre, Thames Centre, Lucan Biddulph, Adelaide-Metcalfe, Newbury):** **not
    excluded by anything published** — they may register, and the sites are a drive away. Write it
    as *"all sites are inside the city; no residency rule is published"*, **not** as "London
    residents only." Under the addendum's rule 3 this is exactly the place a Middlesex family
    would be wrongly turned away by our own row.
  - ⚠ The one place residency **does** bite is the money: the financial-assistance route the page
    gives is the **City's** child-care fee subsidy, which **is** London-resident-scoped (L012) —
    a Middlesex family goes to the County. So the service is open to the county and the subsidy
    behind it is not. That two-part answer is the row.
- **Dated facts:**
  - Summer 2026 runs **Week 1 Mon 29 June 2026 → Week 10 ending Fri 4 September 2026**. Today is
    2026-08-22, so **weeks 9 and 10 have not yet finished** — phrase as *"the 2026 summer season
    runs to 4 September 2026"*, never as a season that has ended.
  - **PA day camp Friday 29 May 2026 has passed**; the page still lists it. Phrase as *"the only
    PA-day date published for 2026 was 29 May 2026; fall/winter PA-day camps are announced later
    and the 1:1 waitlist is open now by email."*
  - March break camp **registration opens 10 December** (page's own words) — future-dated, safe.
  - Page last modified **22 June 2026**.

---

### L038 London Middlesex Community Support Services (CSS) Network — Central Intake
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — two independent backends, confirmed. First-party `cheshirelondon.ca` (200, 76,350 B)
     carrying **Charitable No. 13180 4940 RR0001** in its own footer — that is the registry
     identifier test 1 asks for — plus a southwesthealthline record, **id 192067 = six digits →
     healthline family, NOT a 211 skin.** Genuine two-backend corroboration. PASS.
  2. *URLs* — both 200. ⚠ **I re-tested the finder's DNS claim and it holds:** `londonmiddlesexcss.ca`
     → **NXDOMAIN** (and `lmcss.ca` → NXDOMAIN). The network has no domain of its own. PASS.
  3. *Catchment* — **"Area Served: London and Middlesex County"** on the healthline record;
     *"Community Support Service providers in **London and Middlesex** work together through a
     centralized intake"* on Cheshire's own page. Area-uniform. PASS — see below for the sting.
  4. *In-population* — *"Adults 55 years and older **and/or adults under 55 with a disability,
     dementia, acquired brain injury or palliative** * supports are also available for caregivers."*
     Verbatim, unchanged. PASS for 18–65.
  5. *Contact* — 519-673-6617 / lmcssintake@cheshirelondon.ca / fax 519-452-1488, labelled
     **"Phone Numbers"** and **"Email"** on the record, i.e. the intake line. PASS **with a caveat
     below.**
  6. *Current operation* — record **"last completely updated on June 9, 2026"**; Cheshire footer
     **"©2009-2026"**; the referral form is live and posts. PASS.
- **What moved:**
  - ⚠ **THE INTAKE NUMBER HAS ONLY ONE WITNESS AND IT IS NOT THE FIRST-PARTY SITE.** I grepped the
    full Cheshire referral page: **the string "673-6617" does not appear on it.** The number the
    Cheshire page displays at the top of every page is **519-439-4246 ext. 310** — Cheshire's own
    switchboard, not the network's central intake. So the 519-673-6617 the finder marked
    "✅ CONFIRMED" is corroborated **only by the healthline record**. It is very likely right (the
    record is dated nine weeks ago and carries the matching `lmcssintake@` mailbox), but it is a
    single-backend fact and must ship labelled that way, with 519-439-4246 ext. 310 as the
    fallback. **This is the batch's clearest example of a "confirmed" contact that isn't
    double-sourced.**
  - ⚠ **The member list is 19 agencies and I enumerated it** (the finder said "19" without naming
    them; the names are the value): Alzheimer Society Southwest Partners – Middlesex · BCG London ·
    Cheshire Independent Living Services · Craigwiel Gardens · Dale Brain Injury Services ·
    Dearness Home · Four Counties Health Services · Hutton House · London InterCommunity Health
    Centre · McCormick Dementia Services · Meals on Wheels London · Over 55 (London) · Regional
    HIV/AIDS Connection – John Gordon Home · St. Joseph's Hospice · Salvation Army – Adult Day
    Program · Southwest Ontario Aboriginal Health Access Centre · Spinal Cord Injury Ontario – SW
    Ontario Regional Office · Third Age Outreach · Victorian Order of Nurses (VON) –
    London/Middlesex. **Four of these are separate rows in this same batch** (Meals on Wheels
    London L040, St. Joseph's Hospice L147/L148, and VON Middlesex-Elgin inside L056), which is a
    live duplicate-authoring risk: they are members reached through one number, not nineteen
    independent doors.
  - ⚠ **THE SENTENCE THAT MAKES THIS NOT AREA-UNIFORM, and it is on the record the finder cited:**
    *"Application: Call, no referral required * **client residence and services needed will
    determine which agency delivers service**."* The **intake** covers London and Middlesex
    equally; the **delivery** does not, because several member agencies are city-only (Meals on
    Wheels London's own eligibility, verified separately in this batch, is *"live in the City of
    London"*). So the honest row is: one number for both, and what you get behind it depends on
    where you live. The finder's flat "the whole service area, including the four municipalities
    with no bus" reads as a promise the network does not make.
  - ⚠ **A CONSENT GATE the row does not carry**, first-party from the referral form: *"We are happy
    to provide anyone with program information, however **before making any referrals we require
    consent from the client or appointed Power Of Attorney/Substitute Decision Maker**."* A
    caregiver phoning about an adult child cannot complete a referral without that consent — this
    is the operational fact most likely to stop a caregiver at the door.
  - ⚠ Added, first-party: the specialised streams are named, and one of them is ours —
    *"Specialized Services: Memory Loss/Dementia · Acquired Brain Injury · **Adults with
    Developmental Disability**."* The row's disability hook currently rests on the eligibility
    sentence alone; this is the service-side proof.
  - ⚠ Language: record says **Languages: English**, with a separate note *"Program registration can
    be done in French."* Registration in French, service in English. Do not upgrade to bilingual.
  - Confirmed unchanged: manager **Shane Smith**, hours Mon–Fri 8:30–16:30, wheelchair accessible,
    fees *"Varies per program/service"*, and the "no referral needed" self-referral route.
- **Catchment, per municipality:**
  - **City of London family:** yes.
  - **All eight Middlesex municipalities** (Strathroy-Caradoc, Middlesex Centre, Thames Centre,
    North Middlesex, Southwest Middlesex, Lucan Biddulph, Adelaide-Metcalfe, Newbury): **yes for
    intake** — "London and Middlesex County" is the record's own Area Served, and **Four Counties
    Health Services (Newbury)** is a named member, which is direct evidence the far south-west
    corner is inside it. **But not uniformly for delivery**, per the residence clause above.
  - ⚠ **Never phrase this as Middlesex being served "through London."** The county family is a
    full member-area resident of the network, not a guest of the city.
- **Dated facts:** healthline record last completely updated **9 June 2026** — a past date, safe as
  written. No forward-dated fact on this row.

---

### L068 Vanier Children's Mental Wellness — CYMH Lead Agency, London-Middlesex
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — `vanier.com` first-party, and its own contact page publishes **Registered Charity
     Number 107653321RR0001** — a CRA registry identifier the finder did not record. That closes
     test 1, which otherwise rested on one domain. PASS.
  2. *URLs* — `/lead-agency` **200, 21,007 B** · `/contact-us` **200, 23,380 B** ·
     `/programs-services` **200, 27,689 B**. All three re-loaded today; the lead-agency prose is
     byte-identical to the finder's quote. PASS.
  3. *Catchment* — two sentences, both live: *"Vanier Children's Mental Wellness is the **multi-
     service lead agency in London and Middlesex County**"* (service area) and *"Our services are
     provided in **London and rural Middlesex communities (Strathroy, Parkhill, Glencoe,
     Dorchester, and Lucan)**"* (delivery sites). PASS.
  4. *In-population* — *"children and youth (**up to 18 years old**) and their families … struggling
     with **social, emotional, behavioural, and mental health issues**."* In-population for the
     mental-health axis; **not** a developmental-disability door on its own wording. PASS with the
     hook stated honestly.
  5. *Contact* — 519.433.3101 labelled **"General Inquiries"**; 519.433.0334 labelled **"Tandem
     Crisis and Intake Line"**. The labels are the row: one is a switchboard, one is the way in.
     PASS.
  6. *Current operation* — footer **"© 2026 Vanier Children's Mental Health"**; the crisis banner
     renders on every page. PASS.
- **What moved:**
  - ⚠ **THE ROUTE IS 24/7 AND THE ROW DOES NOT SAY SO.** Every page carries, above the nav:
    *"**If you are in crisis, contact Tandem 24/7 at 519.433.0334**."* The register row says only
    "through Tandem, not through a Vanier-specific intake". For a caregiver at 2 a.m. the "24/7" is
    the whole fact.
  - ⚠ **Contact detail added, first-party:** fax **519.930.8690**, general mailbox
    **askvanier@vanier.com** (rendered on the page in `[at]`/`[dot]` obfuscation — decode it, do
    not store the obfuscated string), and the charity number above.
  - ⚠ **A privacy instruction that changes how we tell a family to make contact**, verbatim from
    `/contact-us`: *"We caution against sharing sensitive matters through our website… **In-person
    or telephone communication should be used instead of e-mail to discuss sensitive matters.**"*
    So: phone, don't email. That is Vanier's own instruction and we should pass it on rather than
    hand out the web form.
  - ⚠ **Programme set enumerated from `/programs-services`, which the row does not carry:** Family
    Therapy · In Home Family Service · **HOPE ("run by parents, for parents")** · Live-In Treatment ·
    **ACT (Assertive Community Treatment Team)** · Groups and Workshops · **H.A.V.E.N. Eating
    Disorders Program** · **Tele-Mental Health — Ontario's Western Hub, hosted by Vanier** ·
    School Community Intervention Partnership (SCIP) · Child & Family Therapy · Day Treatment ·
    **Drop In Services** ("in various locations across London and rural Middlesex"). Two of these
    matter disproportionately: **HOPE is a caregiver-facing peer programme**, and **Drop In** is
    the only no-appointment door in the set.
  - ⚠ **Cost, held at the source's own hedge:** *"**Most** are supported through provincial funding
    and are offered at no cost to the family."* The finder was right to refuse to upgrade this to
    "free" and I am refusing too — "most" is the published word.
  - **The seven-agency list re-read identically today** (Boys and Girls Club of London · CSCN ·
    Humana Community Services · LHSC Child and Adolescent Mental Health Care Program · Merrymount ·
    St. Leonard's Community Services · Vanier). The finder's MEDIUM on its currency stands — the
    list is still undated on the page — but note it is **cross-corroborated from the other side by
    three rows in this very batch** (CSCN L057, Merrymount L206/L110, Humana L140), which is real
    if partial support that the roster is current.
  - Confirmed unchanged: both names in live use — page `<title>` and footer read *"Vanier
    Children's Mental **Health**"* while body and nav read *"Mental **Wellness**"*. Carry both as
    aliases or a family searching one will not find us pointing at the other.
  - ⚠ **Not re-verified:** the finder's *"French-language line 519-433-3101 poste 228"* comes from
    `/tandem`, which I did not load. Ship it flagged, or drop it — do not present it as confirmed.
- **Catchment, per municipality:**
  - **City of London family:** yes, and in-person.
  - **Middlesex, named delivery sites:** **Strathroy** (Strathroy-Caradoc) · **Parkhill** (North
    Middlesex) · **Glencoe** (Southwest Middlesex) · **Dorchester** (Thames Centre) · **Lucan**
    (Lucan Biddulph) — five of the eight, served **in their own community**.
  - **Adelaide-Metcalfe, Middlesex Centre, Newbury:** **inside the service area** ("London and
    Middlesex County") but with **no named local delivery site** — they travel. That distinction is
    the row; collapsing it either way is wrong.
- **Dated facts:** none forward-dated. Footer year 2026.

---

### L100 Epilepsy Southwestern Ontario (ESWO)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — `epilepsyswo.ca` first-party, and `/about-us/` publishes **Charitable Registration
     No.: 11890-0802-RR0001**. Registry identifier + own domain = test 1 closed. PASS.
  2. *URLs* — **`https://epilepsysupport.ca/` 200 and 301s to `https://epilepsyswo.ca/`, confirmed
     on the wire today** (`url_effective` came back as epilepsyswo.ca). `/about-us/` 200,
     118,524 B · `/contact/` 200, 111,288 B · `/project-uplift/` 200, 129,627 B. PASS. The old
     domain still catching stale referrals is worth carrying and the finder was right to flag it.
  3. *Catchment* — the catchment sentence is live and byte-for-byte as quoted, **"Thames Valley"**
     and all. PASS.
  4. *In-population* — epilepsy, all ages, with published age bounds per programme. PASS.
  5. *Contact* — 519-433-4073 (London exchange) + info@epilepsyswo.ca. ⚠ **The named educators'
     emails render as the obfuscation placeholder `[email protected]`** on the live page — the
     finder did not flag this. **Do not store that string**; store the phone plus the general
     mailbox. PASS with correction.
  6. *Current operation* — the finder's REST-API `modified` dates are the right instrument and I
     did not re-pull them; the live pages, live UPLIFT intake form and 2026 event calendar
     corroborate. PASS.
- **What moved:**
  - ⚠ **UPLIFT IS VIRTUAL AND THE ROW DOES NOT SAY SO.** Verbatim from `/project-uplift/`:
    *"Participants meet once a week for one hour with **groups of 5-8 people over Zoom**"*, and the
    intake form makes it a gate — *"UPLIFT is offered virtually. Please **check this box to confirm
    that you have access to a reliable internet connection**."* In an area where four Middlesex
    municipalities have no transit, virtual delivery is the *good* news; the broadband requirement
    is the bad news, and both belong on the row. Also *"**Commitment to attend each session is
    required**."*
  - ⚠ **THERE IS A CAREGIVER STREAM AND IT IS UNNAMED IN THE ROW.** The UPLIFT form offers
    **"Caregiver UPLIFT"** alongside "Adult UPLIFT (18+)", and the session types include
    *"**Parent of someone with epilepsy** group"*, *"Partner living with epilepsy group"* and
    *"Employment focused group"*. The page's own scope line is *"open to adults (18+) with epilepsy
    **(or their support persons)**"*. For a caregiver-facing product this is the most useful fact
    on the row and it was missing.
  - ⚠ **HOURS CORRECTION, both sides quoted.** Finder: *"Hours Mon–Thu 8:30–16:30, Fri 8:30–16:00."*
    Live `/contact/` body: *"**Monday – Thursday: 8:30 a.m. – 4:30 p.m.**"* in the main block and
    *"Monday – Thursday: 8:30 a.m. – 4:30 p.m. **Friday: 8:30 a.m. – 4:00 p.m.**"* in the footer
    block. **The finder is right and the page states it twice, inconsistently** — the main contact
    block omits Friday entirely. Ship the footer version (it is the fuller one) and note the page
    contradicts itself, because a family phoning Friday afternoon off the main block would think
    the office is shut.
  - ⚠ **THE APPOINTMENT-ONLY / NOT-IN-LONDON WARNING IS CONFIRMED THREE TIMES ON ONE PAGE:**
    *"MAILING ADDRESS 98 Centre St. St. Thomas, ON"* and *"**Our office is only open by appointment
    only**"* appears at the top, in the contact block and in the footer. The finder's ⚠⚠ is exactly
    right and this is a row that must never print a London street address.
  - ⚠ Incidental cross-check worth recording: **98 Centre St., St. Thomas is also the address of
    Elgin-Oxford Legal Clinic (L143 in this same batch).** Two unrelated bodies at one address is a
    shared-building fact, not an error in either row — but if both ship, do not let a merge treat
    the shared address as a duplicate signal.
  - ⚠ Also live and not in the row: the *"Get in Touch"* form promises *"**You will be contacted in
    24-48 business hours**"* — a published response time.
  - The finder's counter-signal handling was correct and I confirm it: the footer still reads
    **"Copyright © 2024"** while the organisation is plainly operating. A footer year is not a
    death signal.
- **Catchment, per municipality:**
  - **City of London family:** yes — covered under the label **"Thames Valley"**, corroborated by
    the 519-433 London exchange and the **"Seize the Day London"** annual event on the live nav.
  - **All eight Middlesex municipalities:** yes, same label, same answer. **Neither "London" nor
    "Middlesex" appears in the catchment sentence** — a keyword sweep for either returns nothing
    and would produce a false absence. This is the single most transferable trap on the row.
  - **Newbury specifically:** covered twice over — the sentence names **both** Erie-St. Clair and
    South West, so ESWO's answer does **not** flip at the Newbury home-care boundary the way the
    Ontario Health atHome answer does. Confirmed as the finder recorded it.
  - ⚠ **No site in the city or the county.** Regional-not-sited, appointment-only, in St. Thomas
    (Elgin). A Middlesex family is served by phone and by virtual programmes, not by a counter.
- **Dated facts:** none forward-dated. Copyright-year footer 2024 is explicitly **not** a currency
  claim in either direction.

---

### L118 TVCC — Entry to School (ETS), Ontario Autism Program
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — the programme is **named on ontario.ca's own provider table** and TVCC is named in
     it as the West-region provider. Governmental source + provider's own domain. PASS.
  2. *URLs* — `https://www.ontario.ca/page/ontario-autism-program-entry-school-program` **200,
     114,986 B loaded directly with a full header set — no r.jina.ai proxy needed**, contrary to
     the finder's method note. `https://www.tvcc.on.ca/intake-referrals` **200, 31,352 B** (I
     loaded the intake page rather than the finder's self-screening page — it is the page a family
     is sent to). PASS.
  3. *Catchment* — corrected, see below.
  4. *In-population* — eligibility and the exclusions confirmed verbatim, including *"Some children
     are **not eligible**… including children: **who are receiving core clinical services** ·
     **who have already started attending school**."* The finder's "live trap" call is right. PASS.
  5. *Contact* — `abs@tvcc.on.ca` and **1-866-590-8822, then press 1** confirmed on the province's
     own table. TVCC's page adds the labelled alternatives below. PASS.
  6. *Current operation* — ⚠ **CORRECTION: the ontario.ca page footer reads "Updated: May 08,
     2026."** The finder recorded only *"Published Time 2022-01-10"* from the proxy, i.e. the
     original publication date, and then had to reach for an inferential currency argument about
     measles guidance on a TVCC screening page. The province's own Updated stamp is four months
     old and settles it directly. PASS, on better evidence than the row carries.
- **What moved:**
  - ⚠ **THE PROGRAMME CALENDAR — the single most actionable omission.** Verbatim: *"Children will
    participate in the group program **6 months before their school start date**. The entry to
    school program **usually starts in March each year** to prepare children to start school in
    September. Some service providers will offer the 6-month group program **twice per year,
    typically beginning in either March or September**."* A family reading our row today (August)
    needs to know the next intake is a September or a March start, not "a 6-month programme".
  - ⚠ **THE SECOND HALF IS TIME-BOUNDED:** *"Families and educators can access consultation services
    from entry to school program staff, as needed, **during a child's first 6 months in school**."*
    The row says "then individual transition support once the child is in school" without the
    six-month bound.
  - ⚠ **TWO ESCALATION CONTACTS THE ROW LACKS, and they are the ones an invitation-less family
    needs:** general questions → **AccessOAP, info@AccessOAP.ca, 1-833-425-2445**; **questions about
    invitations to register → the ministry's Central Resource Team, oap@ontario.ca,
    1-888-444-4530.** Since the whole programme is invitation-gated, "I have not been invited" is
    the commonest caregiver state and the row currently has no answer for it.
  - ⚠ **TVCC's own intake detail, added and correctly separated:** referral by secure online form,
    by mail/fax (**TVCC, 779 Base Line Road E., London ON N6C 5Y6, Attention: INTAKE; fax
    519.685.8705**), or by phone — **519-685-8716 (in London calling area)** / **1-866-590-8822 ext
    58716** / **1-866-590-8822 press 1 for Autism and Behavioural Services**. ⚠ **These are TVCC's
    general intake routes and they are NOT a way into ETS** — ETS admission is by invitation only,
    through AccessOAP. Two doors that look like one; the row must keep them apart or we will send
    a family to make a referral that cannot be accepted.
  - ⚠ Content added: the group programme's **six named skill areas** (communication, play, social
    interaction, functional routines, behavioural self-management, pre-academics) and the
    **multidisciplinary staffing** (ASD, applied behaviour analysis, speech-language pathology,
    occupational therapy, early childhood development). That is what "school-readiness" means in
    practice.
  - Confirmed unchanged: *"The program is offered **free of charge** and is available in English and
    French. Interpretation services for other languages will be available as needed."* The
    co-enrolment rule is also confirmed verbatim — foundational family services and urgent response
    services **can** run concurrently; core clinical services **cannot**.
- **Catchment, per municipality:** ⚠ **This is a live City/County trap and it needed the second
  reading.** The province's provider table says, verbatim: *"TVCC (formerly Thames Valley
  Children's Centre) — Local areas served: **Grey, Bruce, Huron, Perth, Elgin, Oxford, and
  Middlesex counties**."* Read strictly, **"Middlesex County" excludes the City of London**, which
  is a separated single-tier city — and a mechanical reader would conclude London children have no
  ETS provider. That reading is wrong: TVCC is **at 779 Base Line Road E., London**, publishes a
  local intake line described as *"**in London calling area**"*, and runs the ETS classrooms on its
  London site. So:
  - **City of London family:** yes. The province's county-only wording is administrative shorthand,
    not an exclusion, and I am naming that explicitly so no later pass re-derives the false absence.
  - **All eight Middlesex municipalities:** yes, named directly by the province.
  - Same provider, same phone number, same building for both — **this is one of the few rows in
    London where city and county genuinely do not diverge**, and it is worth saying so.
- **Dated facts:**
  - ontario.ca page **Updated: 8 May 2026** — past, safe.
  - TVCC's intake page carries a live notice: *"important information regarding Preschool Speech and
    Language referrals for **the school year starting September 2026**"* — **that school year has
    not started.** Phrase as *"applies to the school year beginning September 2026"*, never as a
    past arrangement.
  - Eligibility age is itself a moving date: *"between three to six years old **as of December 31 in
    the year they are starting school**"* — must be written with the anchor, not as a flat "3–6".

---

### L147 St. Joseph's Hospice of London — the 10-suite residence
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — `sjhospicelondon.com` first-party, footer on **every page**: *"©2026 St. Joseph's
     Hospice of London. All rights reserved. **Charitable Registration #838626109RR0001**."* The
     finder's `rationale` field truncated mid-number; **the full BN is 838626109RR0001.** Test 1
     closed on a CRA identifier. PASS.
  2. *URLs* — `/` 200, 350,575 B · `/accessing-hospice-care` 200, 633,777 B · `/history` 200,
     625,192 B · `/residence` 200, 577,981 B · `/patients-families` 200, 279,851 B · `/about` 200,
     820,279 B. All six re-loaded. PASS **with a freshness warning below.**
  3. *Catchment* — both `/history` sentences re-read verbatim today. PASS, with an important
     qualification below.
  4. *In-population* — life-limiting illness; no published age gate on the residence. PASS, but the
     evidence is weaker than the row implies — see What moved.
  5. *Contact* — **485 Windermere Rd, 3rd Floor, London, Ontario N5X 2T1 · Tel (519) 438-2102 · Fax
     (519) 438-9833** in the footer of every page; tours/admissions **Trang Pham, 519-931-3482,
     trang.pham@sjhospicelondon.com**, labelled *"For more information regarding care at St.
     Joseph's Hospice, or to arrange a tour, please contact"*. The label is right for the use. PASS.
  6. *Current operation* — ©2026 footer, live 50/50 lottery in the nav, live annual-report page.
     PASS.
- **What moved:**
  - ⚠ **THE "ADULTS AND CHILDREN" SENTENCE IS WEAKER EVIDENCE THAN THE ROW MAKES IT.** I read it in
    place. It sits in a **reflective passage on the history page about the Sisters of St. Joseph**,
    describing hospice philosophy — *"In collaboration with physicians and other care providers,
    care is provided in a home-like environment where **adults and children with life-threatening
    illnesses** receive compassionate end-of-life care services."* It is **not an admission rule**
    and it is not on `/residence` or `/accessing-hospice-care`. The defensible finding is the one
    the finder actually stated in the `ages` field — **no age gate is published for the residence,
    and the only sentence anywhere on the site that names children is this one.** Ship it that way.
    Anything stronger risks telling a family a child will be admitted when eligibility is decided
    by Ontario Health atHome, not by this page.
  - ⚠ **THREE ENTRY POINTS, not one — and two are missing from the row.** Verbatim: *"**People can
    transfer to hospice from home, hospital or a retirement residence**"*, and *"For those who are
    in the hospital, the **Care Coordinator assigned to the hospital, along with the Palliative
    Care Referral Team**, can work to explore options and eligibility for accessing a hospice
    bed."* A family whose relative is already an inpatient does **not** start by phoning 519-473-2222
    — they ask the hospital's care coordinator. That is a different first step and it is the
    commoner one.
  - ⚠ **A CAREGIVER-FACING DETAIL WORTH SHIPPING**, from `/residence`: each of the 10 private suites
    has a *"Sitting area with sofa and **reclining sleeper chair for loved ones who wish to stay
    overnight**"*, plus private balcony, accessible washroom, in-suite climate control and a
    call-bell at the bed and in the washroom. For a family deciding between home and hospice, "you
    can sleep in the room" is the operative fact.
  - ⚠ **THE STORED URLS ARE ALREADY LEGACY SLUGS.** The live nav no longer uses them: it now reads
    **About → Our Story · Get Care → Groups & Programs / Accessing Hospice Care / At Hospice**. The
    paths `/history`, `/residence`, `/patients-families`, `/hospice-programs` all still return 200
    (Squarespace keeps old slugs alive), so no link check would flag this — but they are one site
    tidy-up away from breaking. Flag for the freshness pass; prefer `/accessing-hospice-care`,
    which is still in the nav.
  - ⚠ **A catchment nuance on the same page, and it cuts toward L148:** *"For over 25 years, Hospice
    of London provided palliative, caregiver, and bereavement support to hundreds of clients and
    families **in the City of London**."* The organisation's own history describes its *community*
    work as city-scoped, which is consistent with — and independent corroboration of — the 18+/London
    gate that L148 documents today. The **residence** is the London-and-Middlesex half; the
    community programmes are the city half. Two arms, two catchments, one charity.
  - Confirmed unchanged, all verbatim on the live pages: the free-of-charge lines on `/residence`,
    the self-referral permission (*"Anyone can make a referral on your behalf… **or you can make a
    referral for yourself. A valid OHIP card is needed**"*), and **both exclusions** — the
    care-complexity clause and *"Residents who live in a **Long-Term Care setting** will be cared
    for in their current surroundings at the end of life and are **usually not transferred to
    hospice**."*
- **Catchment, per municipality:**
  - **City of London family:** yes, unambiguously — the building is at 485 Windermere Rd.
  - **All eight Middlesex municipalities:** **yes for the residence.** Two independent sides:
    `/history`'s *"unmet healthcare services **in London and Middlesex**"* and *"the **London and
    Middlesex community**"*; and, from the referral side, Ontario Health atHome South West's own
    hospice referral routing which treats **"London Middlesex"** as one sub-area on one number.
  - ⚠ **BUT NOT FOR THE SAME CHARITY'S COMMUNITY PROGRAMMES** (L148), which publish *"if you're 18
    or older and **live in London**."* An answer that says "St. Joseph's Hospice serves London and
    Middlesex" is **true of the building and false of everything the charity does outside it.**
    Per the addendum's rule 2 — catchment is per-ARM — these must ship as two rows with two
    catchments, never merged.
- **Dated facts:** none forward-dated. The historical dates (2012 partnership, residence opened
  13 January 2014, first resident 20 February 2014) are all past and safe.

---

### L148 St. Joseph's Hospice — Community & Supportive Care (the home-visiting arm)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — same charity, same BN **838626109RR0001**. PASS.
  2. *URLs* — `/hospice-programs` 200, 343,003 B · `/volunteer-visting` 200, 266,343 B. ⚠ **The
     misspelled slug is confirmed live** — `visting`, not `visiting` — and it is the only working
     path. PASS.
  3. *Catchment* — the gate sentence re-read verbatim today. PASS.
  4. *In-population* — terminal illness, or bereavement within two years. PASS.
  5. *Contact* — **519-931-3474** and **admin.assistant@sjhospicelondon.com**, labelled *"To connect
     with our team or request more information"*. Note this is a **different number** from the
     residence's 519-438-2102 and from Trang Pham's 519-931-3482 — three numbers, three uses, and
     519-931-3474/519-931-3482 differ by two digits. Store all three with their labels or a
     transposition will send a bereaved caller to the tours line. PASS.
  6. *Current operation* — ©2026 footer; but see the currency trap. PASS-with-caveat.
- **What moved:**
  - ⚠ **THE 2022 CALENDAR TRAP IS REAL AND I CONFIRMED IT TODAY.** `/hospice-programs` renders a
    live-looking events list under a link labelled **"September Calendar"**, and the entries are
    **H.E.A.L. — Mon, Oct 31, 2022 1:00 PM to Mon, Dec 5, 2022 3:00 PM** and **Practicing
    Self-Compassion — Tue, Oct 18, 2022 1:30 PM to Tue, Nov 22, 2022 3:30 PM**, complete with
    working "Google Calendar / ICS" add buttons. **Nearly four years stale, still offering to add
    itself to your calendar.** Ship the programme names and the phone line; never the dates. This
    is the strongest single argument in the batch for "a live page can be the stale source."
  - ⚠ **THE FIVE STREAMS ARE NOW NAMED** (the finder counted them but did not list them):
    **Groups & Wellness Programs · Visiting Program · Counselling & Spiritual Care · Complementary
    Therapies · Resources.** *"Counselling & Spiritual Care"* is a distinct clinical offer that the
    row's volunteer-visiting framing hides entirely.
  - ⚠ **THERE IS A FORMAL INTAKE, not just a phone call:** *"Using a **confidential and thorough
    intake process** we ensure that you, or your loved one, is matched with a volunteer who can
    support your unique needs."* Sets the expectation that this is not same-day.
  - ⚠ Added verbatim, and it is the caregiver-respite proof: the volunteer's activities are listed —
    *"Companionship in the home: Conversation · Reading · Watching movies · **Legacy work (photo
    albums, videos, etc.)**"* and *"Outings in the community: Walks · **Trips to appointments** ·
    Activities (coffee, shopping, etc.)"*
  - Confirmed unchanged and verbatim: *"**If you're 18 or older and live in London**, we welcome you
    to reach out to our Community & Supportive Care team"* · *"grieving the loss of someone due to
    illness **in the past two years**"* · *"All programs are offered at **no cost**"* · and the
    respite framing (*"**respite care for their caregivers and family**"*).
  - The finder's honesty about not phoning to test whether the London-residency line is enforced is
    the right call and I did not phone either. **Log to `notes/phone_ledger.md`:** ask 519-931-3474
    whether a Middlesex resident may enrol in Community & Supportive Care. Given the residence takes
    Middlesex, this is a plausible boilerplate error — but it is what the source publishes and we
    ship what the source publishes.
- **Catchment, per municipality:** ⚠ **This is the sharpest City/County divergence in the batch.**
  - **City of London family:** yes, 18+.
  - **All eight Middlesex municipalities:** **NO, on the published gate.** A family in
    Strathroy-Caradoc, Glencoe, Parkhill, Dorchester, Lucan, Arva, Newbury or Adelaide-Metcalfe can
    be **admitted to the residence** and is **outside the published catchment for home visiting,
    respite, bereavement, counselling and the wellness groups.** The bite is worst exactly where it
    should be least: four Middlesex municipalities have no transit at all, and the service that is
    gated out is the one whose volunteers drive people to appointments.
  - ⚠ Do **not** resolve this by telling a Middlesex family they are "part of London." Tell them the
    residence is open to them, the community programmes publish a London-residency line, and give
    them the number to ask.
- **Dated facts:**
  - The 2022 event dates are **past and must not ship**. If a date is wanted, the row should say
    *"programme dates on the website are not maintained — phone 519-931-3474 for the current
    calendar."*
  - Bereavement eligibility is a **rolling** date — *"in the past two years"* — and must ship with
    that phrasing, not as a fixed cutoff.

---

### L158 La ribambelle, centre préscolaire francophone de London
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — first-party `laribambelle.ca` **plus** the FLSA designation traceable to
     O. Reg. 398/93 (the finder's e-Laws leg). Two independent authorities, one governmental. PASS.
  2. *URLs* — `/` **200, 399,956 B** · `/noncs-de-programme` **200, 1,404,379 B**. ⚠ **The typo-slug
     trap re-confirmed today, and the byte count moved:** `/enonces-de-programme` — the natural
     French slug — is a **404 carrying 191,206 bytes** (the finder measured 36,732 B; the body grew,
     the status did not change). A size check would call this page healthy. `/nos-garderies-london`
     is also a **404 at 191,206 B** — same shell. PASS, with the slug hazard restated.
  3. *Catchment* — *"Nos 9 centres, qui couvrent **les régions de London et Sarnia**, Ontario"* —
     verbatim, live. PASS.
  4. *In-population* — the `intervenante en éducation` prose re-read on the live page today,
     unchanged: her role is *"**connaître tous les services offerts en français et anglais pouvant
     supporter les besoins particuliers de certains enfants**"*, working with *"les partenaires
     communautaires spécialisées."* PASS — it is a navigation-and-support role, not a clinical
     service, and the row should not imply therapy is delivered on site.
  5. *Contact* — **Siège social, 403 Springbank Drive, London ON N6J 1G7 · 1-519-472-2334 · sans
     frais 1-800-575-0674 · télécopieur 1-519-472-1374**, all confirmed in the live footer. PASS.
  6. *Current operation* — live registration funnel (`INSCRIPTION`), live `Portail` login, current
     programme age bands. PASS, currency still **medium** — see below.
- **What moved:**
  - ⚠ **The Sarnia satellite's full contact block was missing and is now complete:** *"Bureau
    satellite 1103 Michigan Ave, Sarnia, Ontario, N7S 2B5 · **1-519-542-2129 · Sans frais:
    1-866-484-9544 · Télécopieur: 1-519-542-4473**."* The finder had the address and main line only.
  - ⚠ **The nav label and the URL disagree, and that is worth carrying.** The menu item renders
    correctly as *"**Énoncés de programme**"* while the only working path is the unaccented,
    mistyped `/noncs-de-programme`. Anyone reconstructing the URL from the visible label gets a 404.
  - ⚠ **Confirmed gap, unchanged:** the nine centre addresses are **not in the static HTML** —
    `Centres ON y va → London / Sarnia` and `Nos garderies → London / Sarnia` are JS-populated
    shells. We cannot publish a list of the nine sites from this source. Named gap; a phone call to
    1-519-472-2334 closes it. **Log to the phone ledger.**
  - Confirmed unchanged and verbatim: the FLSA line (*"le **seul service de garde agréé du Sud-ouest
    de l'Ontario** qui est désigné sous la Loi des services en français"*) and the age bands
    (**Poupons 0–18 mois · Bambins 18–30 mois · Préscolaires 30 mois–5 ans**), plus ON y va.
  - Currency stands at **medium and is not upgraded**: the strongest dated first-party artifact is
    still the *Plan pluriannuel 2022-2027*; nothing 2025/2026-dated surfaced on a second look
    either. Say so on the row rather than leaning on "the site is live."
- **Catchment, per municipality:** ⚠ **The register row's catchment field is right and its framing
  needs one correction.**
  - **City of London family:** yes — head office and the London centres.
  - **All eight Middlesex municipalities:** **no published site.** The organisation's own words name
    *"les régions de London et Sarnia"* and nothing else. **But the finder's inference —
    *"consistent with the O. Reg. 272/25 designated area being the City of London and nothing
    else"* — mixes up two regulations.** O. Reg. 272/25 is the Niagara-designation instrument cited
    in the *Niagara* addendum; the designation relied on here is **O. Reg. 398/93** (consolidation
    period beginning 1 January 2026), which is what the finder's own `currency_evidence` field
    actually cites. Drop the 272/25 sentence; the London designation is not evidenced by it.
  - ⚠ **And the money splits even though the service does not.** A **London** family's fee subsidy
    is the City's (L012, and the City's page says *"Be living in London"*). A **Middlesex** family
    driving into London for francophone care goes to the **County** for subsidy — a different body,
    a different counter. The child-care place is city-sited; the subsidy behind it is not, and
    telling a Middlesex family "the City handles it" is exactly the error the addendum names.
- **Dated facts:** O. Reg. 398/93 consolidation period **beginning 1 January 2026** — current, and
  must be written as *"as consolidated from 1 January 2026"*, not as an event that happened.
  *Plan pluriannuel **2022-2027*** — **still running**; phrase as *"runs to 2027"*, never as expired.

---

### L192 Regional Support Associates (RSA)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — own domain plus **CNSC's (a Crown/federal registry) South West Region accountability
     listing naming RSA**, plus hosting by **Woodstock Hospital** (the `rsaadmin@woodstockhospital.ca`
     mailbox is itself corroboration). Two independent authorities. PASS.
  2. *URLs* — `https://www.regionalsupport.on.ca/` **200, 131,213 B** · `/faq` **200, 114,869 B**.
     ⚠ **I re-tested the finder's CNSC dead-link claim and it reproduces exactly:**
     `http://regionalsupport.on.ca/eng/` → **curl exit 28, connection timed out after 25 s**;
     `https://www.regionalsupport.on.ca/eng/` → **404 carrying 111,832 bytes**. A byte-count or
     "did it respond" check passes both. **Never store the `/eng/` URL.** PASS.
  3. *Catchment* — RSA's own geographic description plus CNSC's district list. PASS.
  4. *In-population* — *"**RSA provides services to adults, aged 18+**"* — now stated as a bare FAQ
     answer, not only implied. PASS, and out of scope for children.
  5. *Contact* — **1-800-640-4108** in the footer labelled *"Call Us"*; **519-421-4248** and
     **rsaadmin@woodstockhospital.ca** at the head of the FAQ labelled *"please feel free to reach
     out to us at"*. PASS.
  6. *Current operation* — footer **"© 2026 RSA"**, live FAQ, live payment page. PASS.
- **What moved:** the route field was one sentence and the FAQ is a whole operating manual. Six
  additions, all verbatim, several of which change what we would tell a family:
  - ⚠ **TWO EXPLICIT "WE CANNOT DO THAT" ANSWERS.** *"**RSA cannot offer support in obtaining a
    residential placement.** Residential Services are accessed through … Developmental Services
    Ontario (DSO)."* And *"**RSA cannot offer support to access Passport Services**; however, you
    can access Passport by contacting your local DSO office."* These are the two things a family
    most often wants from a "specialized services" agency, and RSA does neither. Shipping the row
    without them sends people to the wrong door.
  - ⚠ **A SIX-MONTH RE-ENGAGEMENT DEADLINE, and it is the most operational fact on the row.** For
    Behaviour Support Services: *"you can contact RSA directly **within 6 months of your file
    closure date** … If … your file has been closed for **more than 6 months**, you can contact your
    local DSO Office."* Complex Support Coordination and Health Care Facilitation are contacted
    directly with no window; **DDJCM requires a wholly new referral**; **ECR re-referrals must go
    through DSO.** Four different re-entry rules inside one agency.
  - ⚠ **BEHAVIOUR CONSULTATION IS NOT DIRECT SUPPORT:** *"You can expect RSA's Behaviour Consultation
    services to be **short term and consultative in nature; it does not involve providing direct
    support**."* An expectation-setter that prevents a predictable disappointment.
  - ⚠ **THERE IS A PRIORITISED WAITLIST:** *"RSA maintains a **prioritized waitlist** for clinical
    services including behaviour consultation and psychological assessment. Service is initiated
    based on need and clinical capacity … RSA will reach out periodically to seek an update … those
    on the waitlist are **encouraged to reach out to RSA to advise of any changes to circumstances**."*
    Telling a family that updating RSA can move them up the list is actionable advice.
  - ⚠ **FRENCH-LANGUAGE SERVICE IS AVAILABLE ON REQUEST:** *"At the time of engagement in RSA
    services, **French language services can be requested and will be accommodated** … RSA services
    are provided in designated French Language communities."* Not in the row at all.
  - ⚠ **The service set is five named lines**, which the row does not enumerate: Behaviour Support
    Services · Complex Support Coordination · Health Care Facilitation · Dual Diagnosis Justice Case
    Management (DDJCM) · **Enhanced Community Response (ECR)**. ECR is new relative to the row.
  - Confirmed unchanged and verbatim: the DSO-is-the-only-door rule and its **sole exception**
    (DDJCM, contactable directly), and the catchment sentence — *"the Sarnia and Essex areas to the
    west, south to Haldimand County, and north to Owen Sound and the Bruce Peninsula."*
- **Catchment, per municipality:** **uniform across all nine — and this is one of the few rows where
  city and county genuinely do not differ.**
  - **City of London family:** yes. CNSC names *"London"* as a district of the South West Region.
  - **All eight Middlesex municipalities:** yes. CNSC names *"Middlesex"* separately in the same
    sentence, and RSA's own geographic box contains the whole county.
  - ⚠ But the **door** is the same for both and it is **not RSA** — it is **DSO South West Region
    (1-855-437-6797)**, which is CSCN in London (L057, this batch). Both a London and a Middlesex
    family phone the same London office. No county-tier alternative exists.
- **Dated facts:** none forward-dated. The 6-month re-engagement window is **relative to the
  family's own file-closure date**, so it must ship as a rule, never as a date.

---

### L012 Child Care Fee Subsidy — City of London
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of London, municipal. The **519-661-4834 / childcare@london.ca** pair matches
     the contact the province publishes on its Service System Managers list, so this is
     double-sourced across a municipal and a provincial backend. PASS.
  2. *URLs* — parent **200, 209,754 B** with the full Chrome header set. PASS.
  3. *Catchment* — **explicit, first-party, and it is the split.** See below. PASS.
  4. *In-population* — *"Receiving **Ontario Disability Support Program (ODSP)** benefits"* and
     *"Experiencing a **social or special need (parent/caregiver or child)**"* both confirmed
     verbatim in the "Who can apply" list. PASS.
  5. *Contact* — labelled **"Child Care Fee Subsidy Office"**, so the number is the programme's own,
     not a switchboard. PASS.
  6. *Current operation* — **"Last modified: Wednesday, August 05, 2026"** — seventeen days ago.
     PASS.
- **What moved:** the row captured the front of the page and missed the back of it, where the three
  facts that decide outcomes live.
  - ⚠ **AN EXCLUSION IN CAPITALISED PROSE THAT THE ROW DOES NOT CARRY:** *"**If you're currently
    looking for work, you are NOT eligible for child care subsidy. You will need to wait until you
    have a confirmed work offer before applying.**"* A parent job-hunting — a very common state for
    a caregiver returning to work — is turned away. This belongs beside the eligibility list, not
    after it.
  - ⚠ **THE WAITLIST DATE RULE, which quietly costs families their place in the queue:** *"If funding
    is not available, eligible children will be placed on a waitlist. **Your waitlist date is the
    date all required documents are received.**"* Combined with the two-step portal process
    (*"Your application will not be processed until both steps are complete"*), a family that
    submits the application and uploads documents a month later loses a month of seniority. This is
    the single highest-value sentence on the page and it was not in the row.
  - ⚠ **THERE IS AN APPEAL AND IT HAS A 30-DAY CLOCK:** *"If you disagree with your eligibility
    decision or subsidy amount, you have the right to appeal. **You must submit your appeal in
    writing within 30 days of receiving your decision.**"* To **Manager, Child Care Fee Subsidy,
    355 Wellington St, Suite 248, P.O. Box 5045, London, ON N6A 3N7**, or via the portal with the
    subject line **"APPEAL"**; *"**Appeals are reviewed within 5 business days**."* The row had no
    appeal path at all.
  - ⚠ **AND IT CAN PAY FOR RECREATION, WHICH CLOSES THE L004 LOOP:** *"If eligible, your child will
    be approved for Child Care Fee Subsidy in a licensed Child Care setting **or an approved
    recreation program**."* The City's day-camps page (L004) routes financial assistance *here*, and
    this page confirms the money can reach a recreation programme. So the substance of L004's
    finder claim was right even though its mechanism ("the Play Your Way Fund") was wrong. Ship the
    real chain: **day camp → child care fee subsidy → approved recreation programme.**
  - Confirmed unchanged and verbatim: ages *"12 years or younger"*, the therapeutic referral form by
    its bilingual name, the three forms (therapeutic referral / subsidy application / employment
    package) and the fact they *"can be uploaded through the portal, **mailed, faxed, or dropped off
    in person**"*, the **4 MB / PDF and JPG** upload limits, the **Community Support Associate (CSA)**
    review, and *"Can I contact someone without using the portal? **Yes. You can call or visit the
    office in person.**"*
- **Catchment, per municipality:** ⚠ **The clearest instance of the addendum's headline finding, and
  the source states it in four words.**
  - **City of London family:** yes — the first eligibility bullet is *"**Be living in London** with
    children 12 years or younger."*
  - **All eight Middlesex municipalities:** **NO.** This page is not theirs. **The County of
    Middlesex delivers child-care fee subsidy itself** (Human Services, 399 Ridout Street North,
    London — the County's office is physically in the city, which is itself a confusion the row
    should pre-empt). The pool carries **only the City side of this two-body answer**, exactly as
    the addendum warned, and **the County side is missing entirely** — it is not in this batch and I
    could not supply it from these sources. **Flag as a required companion row before this one is
    answered from.**
  - ⚠ **Never write "London handles child care subsidy for the area."** London holds the service-
    system-manager designation; Middlesex operates its own counter. A Middlesex parent sent to
    519-661-4834 will be redirected and will lose days.
- **Dated facts:**
  - Page last modified **5 August 2026** — past, safe.
  - The **30-day appeal window** and the **5-business-day review** are relative rules, not dates;
    ship them as rules.
  - The **waitlist date** is defined by an event ("the date all required documents are received"),
    not a calendar date — phrase it as the rule, or it will read as stale within a month.

---

### L098 Financial Assistance for Program Activity Fees — Council Policy CPOL.-140(b)-200
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — a **City of London council policy with a by-law number** and a full legislative
     history. Governmental primary source. PASS.
  2. *URLs* — `https://london.ca/council-policies/financial-assistance-program-activity-fees`
     **200, 206,208 B**, loaded with a plain `curl` plus a Chrome header set — **no browser
     needed**, contrary to the finder's "(200, in-browser)" note. PASS.
  3. *Catchment* — **"London residents"**, stated in policy clause 4.1. PASS.
  4. *In-population* — see the resolved 4.11 below. PASS.
  5. *Contact* — ⚠ **the policy page publishes no programme contact at all** — only the City's
     general **300 Dufferin Avenue / 519-661-CITY (2489) / 3-1-1**. The operative route is clause
     4.6's *"any Recreation Customer Service counter"*, i.e. **519-661-5575** (from the recreation
     pages, L004). Ship the recreation number with a note that the policy itself names no line.
     PASS-with-correction.
  6. *Current operation* — dated legislative history plus **"Last modified: Tuesday, April 09,
     2024"** — see the currency correction. PASS.
- **What moved:** **the finder's flagged gap is now closed, and three more clauses came with it.**
  - ✅ **CLAUSE 4.11, THE TRUNCATED TAIL, RESOLVED — verbatim:** *"**Applicants currently receiving
    Ontario Works (OW) or Ontario Disability Support Program (ODSP) benefits are automatically
    eligible for financial assistance.**"* The finder predicted "almost certainly an
    auto-qualification"; it is exactly that. **This is the strongest disability hook on the row and
    it upgrades the finder's MEDIUM to settled.** An ODSP household does not have to prove income —
    they are in.
  - ⚠ **THE $300 IS NOT AN ENTITLEMENT, and the row reads as though it is.** Clause 4.14:
    *"The fund can be accessed prior to the start of each session on a '**first-come,
    first-served basis**' **until it is exhausted. Once the fund is exhausted, applicants may have
    to wait until the following budget year and reapply when funding permits.**"* With 4.12–4.13
    (an annual fund whose size *"may vary yearly as determined by the City's budgeting process"*).
    Apply early in the budget year; the answer in March and the answer in November are different.
  - ⚠ **THE APPEAL TERMS, the finder's second open item, are now closed** (clauses 4.18–4.19):
    written appeal by **letter or email to the Supervisor, Recreation Customer Service**, stating
    full name, address, telephone, **date of initial application**, the reason (*"e.g.,
    extraordinary expenses"*) and all supporting documents; forwarded to the Supervisor **within 5
    days of receipt**; and *"**Appeal decisions will be considered final.**"* No further recourse —
    say so.
  - ⚠ **A PAYMENT-BEFORE-CONFIRMATION RULE** (4.9): *"Participants who are **paying a percentage of
    the course fee must submit payment prior to receiving confirmation of registration** in the
    program."* Partial assistance does not hold your spot.
  - ⚠ **CURRENCY CORRECTION, both sides quoted.** Finder: *"**Last Review Date: July 25, 2023**"* —
    that string is on the page and is correct. But the page **also** carries **"Last modified:
    Tuesday, April 09, 2024"** at the foot, which the finder did not record. Two different dates,
    both real: the policy was last *reviewed* in 2023 and the web page last *edited* in 2024. Carry
    the review date as the policy's currency; do not present the 2024 stamp as a policy review.
  - Confirmed unchanged and verbatim: the **$300 per individual per 12-month period (from date of
    approval)**, the **LICO**-based fee schedule, self-declaration in 4.1, the three documents in
    4.7, the privacy clause in 4.8 (*"No supporting documentation is copied or retained … destroyed"*
    after 1 year), and the applicability sentence carrying **"assistive devices and related
    supports"** — which I re-read in §3 and which is the clause that makes this a disability-relevant
    row rather than a generic low-income one.
- **Catchment, per municipality:**
  - **City of London family:** yes — *"**London residents** who consider themselves or their families
    unable to pay the full registration fee"* (4.1), and 4.7(c) requires **proof of residency**, so
    residency is documented, not merely declared.
  - **All eight Middlesex municipalities:** **NO.** Hard-gated by clause 4.1 and by the 4.7(c)
    document requirement. A Middlesex family attending a City recreation programme pays full price
    here. Their nearest analogue is the **County's Middlesex Supports Program** (L123, this batch),
    delivered by lower-tier municipalities — and **that is a different programme with different
    terms**, not this one under another name.
  - ⚠ This is a genuine city/county divergence and one of the 56%: the recreation *programme* is open
    to a county family (L004), and the *fee help* for it is not.
- **Dated facts:** *"Enacted September 19, 2017 … Amended June 26, 2018 … Amended August 10, 2021 …
  Amended By-law CPOL.-140(b)-200"* and **Last Review Date 25 July 2023** — all past. The
  budget-year cycle in 4.14 is recurring, so phrase it as *"the fund is set annually and can run
  out; applying early in the City's budget year matters"* rather than naming a year.

---

### L168 Quad County Support Services (Wardsville)
- **VERDICT:** SHIP-WITH-CORRECTION — ⚠ **and it is a DUPLICATE of L045 in this same batch.**
- **Six tests:**
  1. *Entity* — `quadcounty.ca` first-party **plus** a southwesthealthline record (**id 14333 — five
     digits, healthline family, not a 211 skin**). Two backends. PASS.
  2. *URLs* — `/` 200, 149,577 B · `/who-we-are/` 200, 134,678 B · `/supports-and-services/` 200,
     105,623 B · `/contact/` 200, 112,141 B · `/page-sitemap.xml` 200, 4,455 B. All five re-loaded
     today. PASS.
  3. *Catchment* — ⚠ **THE FINDER'S "LOW ON CATCHMENT" IS NOW CLOSED.** See below.
  4. *In-population* — *"Empowering **people with developmental disabilities** to live their best
     lives"* (own site) and *"**Adults 18 years and older with a developmental disability**"*
     (record). PASS.
  5. *Contact* — **519-693-4812**, fax 519-693-7055, **P.O. Box 65, 195 Wellington St., Wardsville,
     ON N0L 2N0**; hours **Mon–Fri 8am–4pm** (record; the own site publishes none). PASS.
  6. *Current operation* — own footer **"© 2026 Quad County Support Services"**, a named current
     Executive Director and full board, a linked 2023-2024 annual report; record updated **25 August
     2025**. PASS.
- **What moved:**
  - ⚠ **THE NAMED GAP IS CLOSED, AND THE ANSWER WAS ALREADY IN THE POOL.** The finder wrote *"the
    name implies four counties and the site never says which four — named gap, phone question."* It
    is answered by the healthline record that **row 32 of this same batch (L045) is built on**:
    **"Area Served: Southwest Middlesex, West Elgin, Eastern parts of Kent and Lambton counties."**
    Four counties: **Middlesex, Elgin, Kent (Chatham-Kent) and Lambton.** No phone call needed.
    **This is the "open the other row before you flag a gap" defect, inside one batch.**
  - ⚠ **THE OBFUSCATED EMAIL IS DECODED BY THE SECOND BACKEND.** The finder correctly refused to
    store `[email protected]` (the placeholder Quad County's own pages render). The record supplies
    the real addresses: **info@quadcounty.ca**, and for the ED **l.long@quadcounty.ca**. Store
    those.
  - ⚠ **A SECOND SITE, in a different municipality:** *"Residential Services **203 Main St, Glencoe,
    519-287-2306**."* Glencoe is in **Southwest Middlesex** — so the agency has two Middlesex
    addresses with two phone numbers, and the row carried one.
  - ⚠ **It is a member of Southwest Collaborative Communities** — stated on `/who-we-are/`:
    *"Quad County Support Services is a member of **Southwest Collaborative Communities**, a formal
    collaborative of **five developmental services agencies** in Southwestern Ontario."* That is
    first-party corroboration for **L087** in this batch, and it is how the finder found the `.org`
    domain.
  - ⚠ **Governance named:** Executive Director **Linda Long**; board Brenda Szusz (Chair), Bonnie
    Campbell (Vice Chair), Doug Bartlett, Lyn Moniz, Andrea MacKellar, Laurie Vereecken (Secretary).
  - Confirmed unchanged and verbatim: the DSO route (*"Please visit **Developmental Services
    Ontario** to apply"* / *"Applications are processed through Developmental Services Ontario"* —
    two backends agreeing), and the 1963 origin story.
  - ⚠ **DUPLICATE:** merge with **L045**. They are the same organisation from two sources; L168
    carries the own-site leg and L045 carries the record leg, and **neither is complete without the
    other.** Ship one row.
- **Catchment, per municipality:** ⚠ **This organisation is NOT area-uniform and is one of the most
  narrowly scoped rows in the batch.**
  - **City of London family: NO.** London is not in "Southwest Middlesex, West Elgin, Eastern parts
    of Kent and Lambton". A London family routed here will be sent back to DSO.
  - **Southwest Middlesex (Wardsville, Glencoe):** yes — both offices are here.
  - **Newbury:** the record names *"Southwest Middlesex"*, and Newbury is a **separate village
    municipality** surrounded by Southwest Middlesex, **not part of it.** The record does not name
    Newbury. Given the offices are 12 km away and the collaborative's framing is regional, it is
    likely served — **but the source does not say so and I am not asserting it.** Phone question.
  - **The other six Middlesex municipalities** (Strathroy-Caradoc, Middlesex Centre, Thames Centre,
    North Middlesex, Lucan Biddulph, Adelaide-Metcalfe): **not named, and the record's phrasing is
    specific enough that their absence is meaningful.** Do not write "Quad County serves Middlesex."
  - ⚠ Note this is the **reverse** of the batch's usual failure: here the row would over-claim for
    the *county*, not for the city.
- **Dated facts:** healthline record last completely updated **25 August 2025** — **a year old**, and
  the finder's L045 block marks this "Confidence: HIGH" without noticing the age. The **existence**
  is current (own site © 2026); the **record detail** (hours, emails, the Glencoe number) is a year
  stale. Say which is which.

---

### L017 Family Centres & early learning programs — City of London
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of London, municipal. PASS.
  2. *URLs* — `https://london.ca/family-centres-early-learning-programs` **200, 201,778 B**. ⚠ The
     finder's structural point is confirmed: it is a **top-level path**, not under
     `/living-london/community-services/`, so a subtree crawl misses it. PASS.
  3. *Catchment* — City of London. PASS.
  4. *In-population* — the "Specialized supports and services" list re-read verbatim, including
     **"Developmental screening"** and **"Support for children with disabilities or complex needs."**
     PASS.
  5. *Contact* — ⚠ **the page publishes NO Family Centre phone number and NO addresses** — only the
     City's general 519-661-CITY / 3-1-1. Locations are behind a JS search widget
     (*"Find programs near you - search by location, age group, or type"*). **Named gap: we cannot
     list the Family Centres from this source.** PASS only because the City is the verifiable entity.
  6. *Current operation* — **"Last modified: Tuesday, July 22, 2025"** — **thirteen months old, the
     stalest london.ca page in this batch.** PASS, flagged.
- **What moved:**
  - ⚠ **TWO ACCESS STREAMS THE ROW DOES NOT NAME, and both matter for equity:**
    **"ON y va & Francophone — Find French-language early learning programs for Francophone
    families"** (this is the door to **L158, La ribambelle**, in this same batch), and
    **"Indigenous-led Early Years Programs — Find programs grounded in Indigenous cultures,
    languages, and teachings led by Indigenous organizations. Use the calendar search and filter
    results by 'Indigenous'."** The Indigenous stream comes with an actual instruction (filter the
    calendar by "Indigenous") that a family would never guess.
  - ⚠ **The Community Connector is defined, and the definition sharpens the finder's confusion
    warning:** *"**Community Connectors are the first people to greet you when you enter a Family
    Centre.** They can help link you to programs, services, and resources within your community."*
    Compare Middlesex's Community Connectors, who are **County Library** staff on 519-245-8237.
    Same job title, different employer, different tier, different building. The finder is right that
    these must not collapse into one row.
  - ⚠ **THE OPEN QUESTION IS STILL OPEN, and I looked.** The page says Family Centres offer
    *"**connections** for families who need extra support"* — it does **not** say the City delivers
    speech, screening or disability support. So *who does the developmental screening* remains
    unsettled. **A partial lead, from L110 in this same batch:** Merrymount's All Kids Belong
    Resource Consultants *"**support developmental screening**"* — but AKB works inside licensed
    child-care settings, not in Family Centres, so that is a lead and not an answer. **Ship the row
    with "connections to" phrasing and the gap named; do not tell a parent the City will screen
    their child.**
  - Confirmed unchanged and verbatim: *"birth through the school years"*, the wider-than-EarlyON
    line (*"Family Centres support families with children of **all ages, including school age and
    teens**"* — worth leading with, since a parent who assumes the 0–6 EarlyON rule rules themselves
    out at 7), and *"**Most** programs are free to join and everyone is welcome!"* ("most", not all).
- **Catchment, per municipality:**
  - **City of London family:** yes — *"Family Centres are located **throughout the city**."*
  - **All eight Middlesex municipalities:** **NO — and there is a live, differently-named County
    counterpart.** Middlesex's equivalent is **Middlesex Family Connections**, run by the **County
    Library** (familyinfo.ca, and `middlesex.ca → Library → Middlesex Family Connections` in the
    County's own nav), alongside **Middlesex EarlyON**. A Strathroy family told to "go to a Family
    Centre" will find none.
  - ⚠ The trap is the shared job title, not the shared service. **Middlesex family → the library,
    519-245-8237. London family → a Family Centre.** Never say a Middlesex family is served by
    London's system.
- **Dated facts:** page last modified **22 July 2025** — past, but old enough that the row should
  carry the date so a reader can weigh it.

---

### L040 Meals on Wheels London — Wheels for Wellness
- **VERDICT:** SHIP-WITH-CORRECTION — **the largest correction in the batch, and one of its
  exclusions makes the row dangerous as written.**
- **Six tests:**
  1. *Entity* — `mowl.ca` first-party plus southwesthealthline **id 10763 (five digits, healthline
     family)**. Two backends, and they **disagree** — see below. PASS.
  2. *URLs* — `/wheels-for-wellness-program/` **200, 328,229 B**; healthline record **200, 59,633 B**.
     PASS.
  3. *Catchment* — **City of London only**, stated on both backends. PASS.
  4. *In-population* — ⚠ **PASS ONLY WITH THE EXCLUSIONS ATTACHED.** See below.
  5. *Contact* — **519-660-1430**, and the label matters: *"Call 519-660-1430 **and press 2 for
     transportation** (Monday to Friday, 8:30 am – 4:30 pm)."* The row carried the bare number.
     Address, from the record: **356 Queens Ave, London, ON N6B 1X6**; fax 519-433-1167;
     info@mowl.ca. PASS with correction.
  6. *Current operation* — a **future-dated** Labour Day notice on the live site and a record
     updated **17 February 2026**. PASS.
- **What moved:** almost everything. The register row has **no cost field, no exclusions and no
  booking mechanics**, and the page has all three.
  - ⚠⚠ **THIS IS NOT AN ACCESSIBLE-TRANSPORT SERVICE, AND THE ROW AS WRITTEN WOULD MISLEAD A
    WHEELCHAIR USER.** Eligibility requires that you *"**Can board and exit the vehicle without
    wheelchair or scooter assistance**"*, and the not-a-fit list says *"**Need a wheelchair-accessible
    vehicle (program vehicles are not wheelchair-equipped)**."* The healthline record corroborates
    from the other backend: *"Accessibility: **Not Wheelchair Accessible** … Vehicles are not
    wheelchair accessible"* and *"**wheelchairs cannot be accommodated**."* A row that says
    "door-to-door rides for adults 18+ with disabilities" and stops there sends a wheelchair user to
    a service that will refuse them. **This is the single most consequential correction in the
    batch.**
  - ⚠ **A SECOND CAPACITY GATE, only on the record:** the rider *"**must be able to get in and out of
    a vehicle on their own and left on their own**."* So the passenger must be able to be left
    unattended — that rules out most of our population who need an escort.
  - ⚠ **THREE MORE EXCLUSIONS, first-party:** no ride *"following **day surgery or a procedure
    involving general anesthetic or sedatives**"*; no travel *"**outside the City of London**"*; and
    *"Require transportation for **children or pets**"* — i.e. **under-18 is excluded**, which
    matches the 18+ floor but states it as a refusal.
  - ⚠ **PRICING — the row had none, and it is income-tiered:** **$26** per round trip (household
    income above $36,000 couple / $28,000 single) · **$22** (below $36,000 / $28,000) · **$19**
    (below $30,000 / $23,000). *"You're **billed monthly** for all rides that month — **nothing is
    collected at pickup**."*
  - ⚠ **THE TWO BACKENDS DISAGREE ON THREE FACTS. Do not smooth this — carry both.**
    - *Lead time*: the site says *"The more notice you give, the better"* with no minimum; the
      record says *"**minimum one week advance booking is required**."* A family told "call when you
      get the appointment" may be refused.
    - *Fee*: the site's tiered $26/$22/$19; the record's *"**$26 per trip plus any applicable
      parking fees**"* — **the record discloses a parking charge the site does not mention.**
    - *Eligibility*: the site says *"18 or older with a disability"*; the record says *"adults with
      short or long term disabilities **who are too frail to use public transit and have limited
      access to other means of transportation**"* — a needs test the site omits.
  - ⚠ **REGISTRATION IS NOT AT MOWL — IT IS THROUGH L038.** Verbatim: *"First-time riders register
    once before booking. **Registration is handled through London Middlesex Community Support
    Services — the same intake network used for meal delivery.**"* So the first call is
    **519-673-6617** (CSS Central Intake), and only then 519-660-1430 press 2. Two calls, in order.
    The row's route is incomplete without this and it links the two rows correctly.
  - ⚠ **A HARD DAILY BOUND:** *"**Appointments must wrap up by 4:00 pm.**"* And *"Rides depend on
    volunteer availability and are confirmed once a driver is secured."*
  - ⚠ Trip scope is wider than "medical": *"Family doctor, specialist, and walk-in clinic visits ·
    Dental and vision · Physiotherapy and occupational therapy · **Cancer treatment and dialysis** ·
    **Registered recreation and wellness programs**."*
  - Confirmed unchanged and verbatim: both eligibility lines with *"and live in the **City of
    London**, Ontario"*, the 55+/18+-with-disability split, and 519-660-1430.
- **Catchment, per municipality:**
  - **City of London family:** yes — and residency is a stated eligibility criterion, twice.
  - **All eight Middlesex municipalities:** **NO, doubly.** They fail the residency line
    (*"live in the City of London"*), and they fail the destination line (*"Are travelling **outside
    the City of London**"* is on the not-a-fit list). A Strathroy resident cannot use it, and a
    London resident cannot use it to reach an appointment in Strathroy.
  - ⚠ This is a member agency of the **London-Middlesex** CSS network (L038) whose own service is
    **city-only** — the concrete proof of L038's *"client residence … will determine which agency
    delivers service"* clause. A Middlesex family reaching 519-673-6617 for transport gets routed
    to a different member, not to this one.
- **Dated facts:**
  - ⚠ **Two forward-dated notices on the live page, and today is 2026-08-22 — neither has happened:**
    *"Our office is closed **Mon September 7th, 2026** for the Labour Day Holiday"* and *"If you
    would like delivery Thurs September 10th delivery, please have your frozen meal order in by
    **11:00 on Friday, Sept 4th**."* Phrase as *"the office will be closed Monday 7 September 2026"*,
    never as a past closure. **Better: do not carry transient notices on the row at all.**
  - ⚠ **SUMMER HOURS ARE IN EFFECT RIGHT NOW.** The record: *"Hours Mon-Fri 8:30am-4:30pm **Summer
    Hours: Mon-Thu 8:30am-4:30pm * Fri 8:30am-2pm**"*, *"Dates Available: **Summer hours: Last Friday
    in June until Labour Day**."* Today falls inside that window, so **Friday closing is 2 pm until
    Monday 7 September 2026**, after which the year-round hours resume. Must read true in both
    windows: *"Friday hours are shortened to 2 pm from the last Friday in June until Labour Day."*
  - Record last completely updated **17 February 2026**.

---

### L006 City of London Accessibility office
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. *Entity* — City of London, municipal, AODA-mandated function. PASS.
  2. *URLs* — `https://london.ca/accessibility` **200, 205,207 B**. PASS.
  3. *Catchment* — City of London. PASS.
  4. *In-population* — AODA framing (*"meet the needs of **persons with disabilities**"*), confirmed
     verbatim. PASS — but it is a **rights/accommodation channel**, not a service for a specific
     population.
  5. *Contact* — **accessibility@london.ca** and **519 661 2489 ext. 2425**, labelled on the page as
     the **Accessibility Specialist**. PASS.
  6. *Current operation* — **"Last modified: Wednesday, May 20, 2026"**, with a **2025 Accessibility
     Compliance Report** and a **2025 annual status update** both linked. PASS.
- **What moved:**
  - **I agree with the finder's own recommendation and am recording it as the verdict: this is a
    contact/route, not a benefit.** It ships **THIN** — a named door with a named specialist, no
    eligibility, no money, no application. That is the honest shape.
  - ⚠ **THERE ARE THREE DISTINCT ROUTES, not one, and the page separates them:**
    (a) **Customer Accommodation Request** — *"To report a need for an **accommodation for a city
    program or service**"*; (b) **Accessibility Complaint and Feedback Form** — *"to make a complaint
    about inaccessibility"*; (c) **service-disruption reporting**, which goes through the City's
    **service portal**, not either form. A caregiver whose child needs an accommodation at a City
    day camp wants (a); the row currently blurs all three.
  - ⚠ **AN ADDED ROUTE THE ROW DOES NOT CARRY, and it is the most concretely useful one:**
    *"**Questions about the City's assistive devices** and requests for City of London public
    documents in an **alternate format**. Please contact the Accessibility Specialist at 519 661
    2489 ext. 2425."* Assistive devices, not just documents.
  - ⚠ **A DATED MULTI-YEAR PLAN:** the page names the **"2022-2026 City of London Accessibility
    Plan"** and a *"Multi-Year Accessibility Plan [that] outlines our next phase of changes … over
    the next four years."* Also the **Facility Accessibility Design Standards (FADS)**, approved at
    Council in **early November 2021**, and an **Integrated Accessibility Standards Procedure**.
  - Confirmed unchanged and verbatim: the AODA commitment paragraph, the 2025 compliance report and
    the 2025 annual status update.
- **Catchment, per municipality:**
  - **City of London family:** yes — for City programmes, services and facilities only.
  - **All eight Middlesex municipalities:** **NO.** This office answers for the City corporation.
    The county-side equivalent is **MAAC, the Middlesex Accessibility Advisory Committee** (L122,
    this batch), which is an **upper-tier advisory committee serving all eight lower tiers** — a
    different instrument (advisory, not an accommodation counter), and lower-tier municipalities
    hold their own accessibility policies (Southwest Middlesex's is an appendix to a 2026 report).
  - ⚠ Do **not** send a Strathroy resident to accessibility@london.ca. They go to their **own
    municipal clerk**, and MAAC is the county-level body.
- **Dated facts:** ⚠ **The "2022-2026 City of London Accessibility Plan" is in its FINAL YEAR and has
  NOT expired** — today is 2026-08-22. Phrase as *"the current multi-year plan runs to the end of
  2026"*, never *"the 2022-2026 plan"* in a way that reads as lapsed, and expect a successor plan
  within months (flag for the freshness pass). FADS approved **November 2021** — past.

---

### L077 Crest Support Services (Lucan)
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. *Entity* — `crestsupportservices.com` first-party (200 via `https://www.`). ⚠ **Second
     authority is thin.** The finder cites a Healthline record for the address; the site itself
     publishes **no charity number, no BN, no board list and no incorporation detail** in the static
     HTML I could reach. It is a Wix site whose substance is JS-rendered — my text extraction of the
     574,553-byte homepage yielded **1,299 characters**, essentially the nav plus three sentences.
     **PASS on the finder's Healthline leg, not on mine.** Marked as corroboration I did not
     independently reproduce.
  2. *URLs* — ⚠ **THE THREE-DOMAIN FACT IS CONFIRMED EXACTLY AS THE FINDER STATED IT, ALL THREE TRUE
     AT ONCE:** `https://crestsupportservices.com/` → **200, 574,553 B**, redirecting to
     `https://www.crestsupportservices.com/`; `https://crestsupportservices.ca/` → **HTTP 525,
     16 bytes** (origin TLS handshake failure); and the email domain in use on the live `.com` site
     is **`info@crestsupportservices.ca`**. **Store the `.com` URL and the `.ca` email.** ⚠ Note the
     16-byte body: this is a genuine failure, and it is the only sub-1 KB response in the batch —
     but it is a **525, not a 200**, so it is not one of the parked-domain cases the wave brief
     warns about. PASS.
  3. *Catchment* — ⚠ **NOT ESTABLISHED FROM THE LIVE SITE.** The register row's `catchment` field is
     **empty**, and the provenance heading promises *"AND IT NAMES FOUR OF THE EIGHT"* — a claim that
     did not survive extraction into the row and which **I could not reproduce from the live pages**,
     because the Wix content does not render to text. **Open the finder file
     (`04_provlocal_sub_mccss.md`, CANDIDATE 15) before shipping**; the four named municipalities are
     the load-bearing fact and they are not in the register row. FAIL as carried.
  4. *In-population* — *"We support **adults with a serious mental illness and/or developmental
     disability**"* — re-read verbatim on the live homepage today. And *"For more than 40 years,
     Crest Support Services has provided supports and services to individuals with a **mental health
     and/or developmental disability**."* ⚠ **Note the drift between the two sentences on the same
     page**: "serious mental illness" in one, "mental health … disability" in the other. PASS, and
     the dual-diagnosis offer is genuine.
  5. *Contact* — **519.227.6766 · info@crestsupportservices.ca · 13570 Elginfield Rd., Lucan, ON
     N0M 2J0** — all three re-read in the live footer today, which **upgrades the address from the
     Healthline record to first-party.** PASS.
  6. *Current operation* — live site, live nav including a **Bake Shop** and a **Portal**. ⚠ **No
     dated artifact rendered to text.** The finder's *"'45 years later' phrasing dates that paragraph
     to ~2016"* observation is consistent with what I see — today's homepage now says *"**For more
     than 40 years**"*, a rounder and less datable phrasing. **Currency: medium. Existence: high.**
     PASS-with-caveat.
- **What moved:**
  - ⚠ **The register row is materially incomplete and should not be merged from as-is** — the name
    field literally reads *"CANDIDATE 15 (completed)"* (an extraction artifact), `catchment` is
    empty, and the four named municipalities the provenance heading advertises are missing. This is
    the wave brief's "thin because the pipeline was lossy, not because the finder was" case. **The
    fix is to re-read the finder block, not to re-verify the organisation.**
  - ⚠ Added first-party from the live homepage: the service structure is **Accommodations · Supports
    · Connections**, where *"Crest Support Services **Connections** provides significant **training
    and employment opportunities** for persons accessing our services"* — an employment stream the
    row does not mention.
  - Named staff contact confirmed as still valid to record: **sheryl@crestsupportservices.ca**
    (Sheryl Blair, Director of Finance and Administration) — but note that is an **administrative**
    mailbox, not intake. Per the brief's "read the label" rule, **do not publish it as the way in**;
    the way in is 519.227.6766 / info@.
  - Cost remains **not published**. Unchanged.
- **Catchment, per municipality:** ⚠ **I cannot answer this twice from the sources I loaded, and
  that is the finding.**
  - **Lucan Biddulph:** yes — 13570 Elginfield Rd, Lucan is the head office, so the agency is
    physically in a Middlesex municipality.
  - **City of London family:** **unknown from the live site.** Lucan is 25 km north of London and the
    agency's DS work is regional in character, but nothing published says so.
  - **The other seven Middlesex municipalities:** **unknown from the live site**, except by the
    finder's unextracted "four of the eight" claim.
  - **Do not ship a catchment sentence for this row until the finder block is read.** An unqualified
    "serves London and Middlesex" would be invented.
- **Dated facts:** none dated on the live site. *"For more than 40 years"* / incorporated 1971 are
  both open-ended and safe. **No 2025/2026 artifact found — say so rather than implying currency.**

---

### L110 SPECIAL NEEDS RESOURCING — All Kids Belong (AKB) at Merrymount
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — Merrymount's own site publishes **Charitable registration number 107692303RR0001**
     and **1064 Colborne Street, London, ON N6A 4B3** in its footer — a CRA identifier the row does
     not carry. Corroborated on a **second, governmental backend**: **familyinfo.ca**, which is the
     **County of Middlesex's own** family-information service (Middlesex Family Connections, run by
     the County Library), describes AKB in its own words. **Two backends, one of them the upper-tier
     municipality.** PASS, strongly.
  2. *URLs* — `/all-kids-belong-program` **200, 120,881 B** · familyinfo.ca page **200, 26,127 B** ·
     `/how-to-access-our-services` **200, 129,352 B** · the annual report PDF **200, 8,833,275 B**
     (it 302s to a `static1.squarespace.com` object — store the `/s/…` path, which is stable, not the
     CDN URL). ⚠ **`/programs-services` is not a distinct page — it 301s to
     `/how-to-access-our-services`.** PASS.
  3. *Catchment* — see below; now settled on two sides. PASS.
  4. *In-population* — *"promotes the inclusion of children with **diverse needs** into licensed
     child-care settings"* (Merrymount) / *"children with **special needs**"* (the County). PASS.
  5. *Contact* — ⚠ **THE ROW HAD NO CONTACT AT ALL AND NOW HAS THE RIGHT ONE:** *"A family or service
     provider can make a referral to the program by calling **All Kids Belong 519-434-6848 ext.270**
     or sending an email to **akb@merrymount.on.ca**."* ⚠ **Note the extension collision with L206
     in this batch**, which carries Merrymount's *general* intake as **519-434-6848 ext. 253**. Two
     extensions off one number: **253 = general intake, 270 = All Kids Belong.** Publishing 253 for
     an AKB enquiry is exactly the "the number is live and answered and it is the wrong desk" defect.
     PASS with correction.
  6. *Current operation* — the **2025–2026 annual report** with its dated operating statement, plus
     a live referral route. ⚠ Note the counter-signal: Merrymount's site footer reads **"© 2024
     Merrymount"** while its nav carries a 2026 AGM. A footer year is not a currency signal. PASS.
- **What moved:**
  - ⚠ **THE RESOURCE CONSULTANT'S ROLE IS NOW QUOTED IN FULL, and it is wider than "supports staff":**
    *"Resource Consultants provide **case management for families** using an integrated service
    model. They enhance and support skills development, overall program capacity and strengthen the
    relationship between the family and the program … They provide **referrals to other community
    supports** and share community information. They **deliver training, facilitate transitions,
    support developmental screening**, and support the overall integrated system of services."*
    Three items there are new to the row and each is a reason a family would call: **case management
    for the family**, **facilitating transitions** (child care → school), and **developmental
    screening support**.
  - ⚠ **THE AGE GAP IS STILL OPEN AND I CHECKED A FOURTH PLACE.** Neither Merrymount's AKB page nor
    the County's familyinfo.ca description states an age range. The finder's inference (birth to 12,
    coherent with the fee subsidy's 0–12 and with before/after-school programmes) is **now better
    supported** — the County's own fee-subsidy page states **"children aged 0-12 years"** — but it is
    still an inference. **MEDIUM stands. One phone call to 519-434-6848 ext. 270 closes it; log to
    the phone ledger.**
  - ⚠ **VOCABULARY DRIFT CONFIRMED ON BOTH BACKENDS, exactly as the finder said:** Merrymount writes
    *"diverse needs"* twice; the County writes *"**special needs**"* twice, under the heading
    *"**Children with Special Needs in Licensed Child Care**."* Carry both terms as aliases or a
    family searching the provincial word will not match the operator's.
  - ⚠ **Merrymount publishes French service:** its own nav carries *"**Services sont disponibles en
    Français**."* Not in the row.
  - ⚠⚠ **AND THE BIGGEST FIND ON THIS ROW IS NOT ABOUT THIS ROW.** The County's familyinfo.ca page
    that corroborates AKB also carries **the County child-care fee subsidy that the structural
    addendum records as "missing entirely" from the pool.** I followed it to source and it is live:
    **`middlesex.ca/departments/social-services/child-care/childcare-fee-subsidy-program`**,
    verbatim — *"The County of Middlesex offers a Fee Subsidy Program … You may be eligible for
    childcare fee subsidy if: **- You have children aged 0-12 years - You are a resident of
    Middlesex County - You are working or attending school - You have a referral from a professional
    who is recommending childcare**."* Application at `forms.middlesex.ca/Forms/child-care` (200), a
    working **Childcare Subsidy Calculator** at `middlesex.ca/childcare-subsidy-calculator`, and
    *"families will be **contacted by telephone for an appointment**."* County contact: **399 Ridout
    Street North, London ON N6A 2P1 · 519-434-7321.** **This closes the addendum's named gap and it
    should be authored as the companion row to L012.** See the divergence I set out under L012 —
    **the County's list does NOT name OW or ODSP as a qualifying category, where London's does.**
  - ⚠ **One shared system across the split, which is itself worth a row:** the **OneList** waitlist —
    *"The Waitlist (Also known as the OneList) is an online directory to assist families in finding
    licensed child care programs in the **city of London or county of Middlesex**."* **One waitlist,
    two subsidies.** That is the precise shape of the London/Middlesex answer and a family needs both
    halves.
  - Confirmed unchanged and verbatim: the self-referral permission (*"A family **or** service
    provider can make a referral"* — genuinely different from the fee subsidy's professional
    therapeutic referral), the "no cost" position, and the annual report's dated operating statement
    *"In 2025, we supported **762 children in London-Middlesex** and 190 children in St.
    Thomas-Elgin."*
- **Catchment, per municipality:** **uniform across all nine — and now evidenced from both tiers.**
  - **City of London family:** yes — *"London-Middlesex"* in the annual report; Merrymount is at 1064
    Colborne St, London.
  - **All eight Middlesex municipalities:** yes — and the strongest possible evidence is that **the
    County of Middlesex publishes AKB on its own family-information site, with AKB's direct
    extension, under a Middlesex-County heading.** One agency, one number, both service-manager
    areas. **St. Thomas-Elgin is a separate service area and is not ours.**
  - ⚠ Note this is the *opposite* shape to most rows in this batch: **the special-needs resourcing is
    area-uniform while the money behind the child-care place is not.** Both facts must ship together
    or a Middlesex parent will be told the resourcing is London's.
- **Dated facts:** *"**In 2025**, we supported 762 children in London-Middlesex"* — a past, closed
  statement, safe as written. The report is the **2025–2026** annual report, i.e. a fiscal year that
  **is still running**; phrase as *"the 2025–2026 annual report"*, not *"last year's"*.

---

### L174 New Frontiers Support Services (NFSS)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — `nfss.ca` first-party plus southwesthealthline **id 13885 (five digits, healthline
     family)**. Two backends. The finder additionally cites charitable BN **135633147RR0001**;
     **I did not reproduce that number on either page I loaded** — it is on neither the homepage nor
     the record — so ship it flagged as finder-sourced, or re-check against CRA.
  2. *URLs* — `https://www.nfss.ca/` **200, 176,679 B** (the finder measured 27,516 B; the Squarespace
     payload has grown, the site is the same four-page brochure) · healthline record **200,
     54,294 B**. ⚠ **Re-tested the domain traps: `newfrontiers.on.ca`, `newfrontiers.ca` and
     `newfrontierssupportservices.ca` were the finder's; the live domain is `nfss.ca` and I confirm
     it resolves.** PASS.
  3. *Catchment* — **"Area Served: London"** — confirmed verbatim. PASS, and see below.
  4. *In-population* — *"**Adults with a developmental disability**"* (record). Own site adds
     *"persons with disabilities"* generally. PASS.
  5. *Contact* — **557 Southdale Rd E, Suite 100, London, ON N6E 1A2 · 519-439-8000**, **Wheelchair
     Accessible**, at Jalna Ave and Southdale Rd E. ⚠ **Read the label:** the record's "Email" field
     is **michelle.palmer@nfss.ca** — the **Executive Director's** address, listed as *"Executives:
     Michelle Palmer - Executive Director."* That is an administrative contact, not intake. **The
     intake route is DSO.** PASS with correction.
  6. *Current operation* — record *"last completely updated on **February 19, 2026**"*; live site.
     PASS.
- **What moved:**
  - ⚠ **CORRECTION TO THE FINDER, both sides quoted.** Finder: *"`nfss.ca` LOADED-OK (200, 27,516 b
    — **thin brochure site**: Home / Who We Are / Guiding Principles / Contact Us, **no services
    page**)."* True about the page count and **wrong about the content**: the homepage's own body
    text enumerates the service set, and it is wider than the record's — *"we promote, encourage and
    support persons with disabilities by offering programs and services such as **residential
    support, employment training, recreational programs, training in daily living skills, life
    management, educational and social integration programs, counselling** and support in individual
    development."* The healthline record lists only *"Residential supports including group living
    and semi-independent living options * recreational activities."* **Six service types the record
    omits, on the organisation's own page.**
  - ⚠ **Founding date, first-party: "Founded in 1990."** Not in the row.
  - ⚠ **Leadership settled** — the finder's MEDIUM on leadership closes: **Michelle Palmer, Executive
    Director**, named on the record.
  - ⚠ **A dosing detail from the record worth carrying:** *"**level and duration of support varies
    according to personal needs**."* Not a fixed package.
  - Confirmed unchanged and verbatim: the DSO route (*"Call **Developmental Services Ontario South
    West Region at 1-855-437-6797**"*) and the eligibility line.
- **Catchment, per municipality:** ⚠ **The corporate name lies and the finder caught it. I confirm
  it.**
  - **City of London family:** yes. *"Area Served: **London**."*
  - **All eight Middlesex municipalities:** **NOT SUPPORTED BY THE SOURCE.** The organisation is
    registered on the record as *"New Frontiers Support Services - **London and Middlesex**"* and
    the same record scopes the **service** to **London**. Name ≠ catchment. **Do not tell a
    Strathroy or Parkhill family this agency serves them** on the strength of the letterhead.
  - ⚠ The practical consequence is small — the door for everyone is **DSO SWR / CSCN** either way
    (L057) — but the row must not promise a residential placement in a county town.
- **Dated facts:** record last completely updated **19 February 2026** — past, safe. "Founded in
  1990" — open-ended.

---

### L143 ⚠ Legal clinics — "Services, intake, eligibility, contact"
- **VERDICT:** SHIP-WITH-CORRECTION — **but the row MUST BE SPLIT before it ships, and one of the
  two bodies inside it does not serve this area at all.**
- **Six tests:** applied separately, because this register row is a **lossy merge of at least two
  and probably three different finder blocks** (its `contact` field runs an Elgin-Oxford address
  straight into a London address with no break, and its `[finder's confidence note: …]` refers to
  *"the three-Nation catchment"* — a third subject that is in neither half).
  - **(A) Neighbourhood Legal Services (London & Middlesex) Inc. — "NLSLM". THIS is our clinic.**
    1. *Entity* — `nlslm.com` (apex 301s to `https://nlslm.com/`), a **Legal Aid Ontario-funded**
       community legal clinic — LAO's clinic list is the second, governmental witness. PASS.
    2. *URLs* — `https://www.nlslm.com/` **200, 133,815 B** → `https://nlslm.com/`; `/contact/`
       **200, 124,322 B**. PASS.
    3. *Catchment* — *"low-income residents of **London and Middlesex County**"* — verbatim, twice
       (page title and body). **AREA-UNIFORM.** PASS.
    4. *In-population* — **PASS, strongly.** See below.
    5. *Contact* — **519-438-2890**, labelled *"The best way to get help from us is to call our
       office. We can be reached at 519-438-2890."* PASS. ⚠ The address
       (**Unit 200-717 Richmond St., London N6A 1S2**) and `info@nlslm.com` came from the finder's
       ROT13 decode of `middlesex.ca`; **I did not reproduce either from nlslm.com's own pages** —
       ship flagged.
    6. *Current operation* — footer **"Copyright © 2026"**; the finder's `wp-json` `modified` dates
       (March 2026) are the better instrument and I did not re-pull them. PASS.
  - **(B) Elgin-Oxford Legal Clinic — "EOLC". ⚠ OUT OF AREA.**
    1–2. `https://www.eolc.ca/` **200, 38,165 B**; `/contact-us/` **200, 31,457 B**;
    `/how-we-can-help/` **200 → `/services/how-we-can-help/`**. Live. PASS on existence.
    3. *Catchment* — ⚠⚠ **FAIL FOR THIS AREA.** Verbatim, first sentence on its homepage:
       *"The Elgin-Oxford Legal Clinic is a community legal clinic providing legal services to
       low-income residents of **Elgin and Oxford Counties**."* **Neither London nor Middlesex.**
- **What moved:**
  - ⚠⚠ **THE HEADLINE: A LONDON/MIDDLESEX FAMILY MUST NOT BE SENT TO EOLC.** The register row's
    `contact` field presents EOLC's St. Thomas address and phone **first**, then NLSLM's, as though
    they were one service. **EOLC serves Elgin and Oxford. NLSLM serves London and Middlesex.** If
    this row ships merged, the first number a London caregiver dials is a clinic that will decline
    them on residence. **Split into two rows, or drop the EOLC half from this area's Layer 1
    entirely.**
  - ⚠ **NLSLM'S SCOPE IS NARROW AND SPECIFIC, AND IT IS EXACTLY OUR POPULATION'S PROBLEM SET:**
    *"Primarily, we can assist with **OW, ODSP, and CPP-D appeals**, some employment matters, and
    landlord and tenant disputes."* **CPP-Disability appeals** are named. The register row has no
    scope field at all. This is the most useful sentence about the clinic and it was missing.
  - ⚠ **AUTOMATIC FINANCIAL ELIGIBILITY, verbatim:** *"If you want us to do anything on your behalf
    you must have a low income. **If your income is from Ontario Works or ODSP you are eligible.**
    You may also be eligible if you are on **CPP or WSIB** or if you have a minimal working income."*
    And: *"**You may still be able to receive legal advice from us even if you are employed.**"* An
    ODSP household does not need to prove anything.
  - ⚠ **FRENCH-LANGUAGE SERVICE WITH ITS OWN EXTENSION, and a jurisdictional caveat with it:**
    *"La Clinique offre des services de conseils juridiques sommaires et de représentation **en
    anglais et en français**… **519-438-2890, poste 44**."* Plus: *"**Le droit de la famille et le
    droit pénal ne sont pas compris**… les personnes doivent être dirigées au bureau d'Aide
    juridique Ontario au numéro sans frais **1(800)668-8258**."* Family law and criminal law are out
    of scope in both languages.
  - ⚠ **TENANT DUTY COUNSEL — the operational detail that decides whether a family gets help:**
    *"**TDC is available via telephone only.** Please contact our office to learn more or if you have
    an **accommodation need**."* And *"**TDC is a very popular service and there is no guarantee that
    Duty Counsel will be available** to speak with you. As such, please contact us **as soon as
    possible after you receive your Notice of Hearing** from the LTB."* Sign up by calling
    519-438-2890 **or via `acto.ca`.** The register row mentions TDC in a clause and carries none of
    this.
  - ⚠ **HOURS CONFIRMED, and the Wednesday half-day is real:** Mon 9:00–17:00 · Tue 9:00–17:00 ·
    **Wed 9:00–12:00** · Thu 9:00–17:00 · Fri 9:00–17:00. A caregiver phoning Wednesday afternoon
    gets nobody, and that is not obvious.
  - ⚠ **A "HELP WITH" vs "INFORMATION ONLY" DISTINCTION, on EOLC's site and almost certainly mirrored
    at NLSLM:** EOLC splits its own list into *"We can help you with"* (Affidavits, CPP, Employment,
    Housing, Indigenous Justice Issues, **ODSP**, **OW**) and *"We can give you legal information
    on"* (Abuse and Family Violence, Criminal, Debt, French Language Rights, **Health and
    Disability**, Human Rights, Immigration, Victims of Crime, Refugee, Tribunals and Courts, **Wills
    and Powers of Attorney**). ⚠ **"Health and Disability" and "Wills and Powers of Attorney" are
    information-only** — a family expecting representation on a POA will not get it. That is a
    correction to the natural reading of any legal-clinic row.
  - ⚠ **A PROGRAMME THAT ENDED BUT STILL LOOKS LIVE, confirmed today:** EOLC's main navigation still
    carries a top-level **"YWF Project — About the Your Way Forward (YWF) Project · Funded by the
    Department of Justice · Contact Us"** entry, with its own contact page. The finder found the
    body text saying *"This program is now done."* **The nav does not say so.** Same for the
    **"SHIW Project"** (Sexual Harassment in the Workplace). Do not carry either as live.
  - ⚠ **Cost, verbatim and importantly qualified:** *"All services we provide are free. **However,
    sometimes we have to pay for things needed to help you with your case: for example, a doctor's
    report or court filing fees. If you can afford it, we will ask that you pay us back for those
    expenses.**"* "Free" with a disbursement claw-back is not free, and a family should be told.
  - ⚠ **An incidental cross-check:** EOLC's **98 Centre Street, St. Thomas N5R 2Z7** is the **same
    address as Epilepsy Southwestern Ontario (L100)** in this batch. Shared building, two unrelated
    bodies — do not let a merge treat the coincidence as a duplicate signal.
- **Catchment, per municipality:**
  - **NLSLM — City of London family:** yes.
  - **NLSLM — all eight Middlesex municipalities:** **yes, explicitly** — *"London and Middlesex
    County"*, in the page title and the body. **This is one of the genuinely area-uniform rows**, and
    it is worth saying so out loud because most of this batch is not.
  - **EOLC — City of London family:** **NO.** **EOLC — Middlesex:** **NO.** Elgin and Oxford only.
  - ⚠ The register row as merged would tell a Middlesex family to phone St. Thomas. That is the exact
    failure the addendum is written to prevent, arriving from an unexpected direction — not
    city-vs-county, but **a neighbouring service area smuggled in by an extraction defect.**
- **Dated facts:** the YWF project is **over** and must be written *"the Your Way Forward project has
  ended; the link in EOLC's navigation is stale"* — never as an available programme. NLSLM footer
  **© 2026**.

---

### L175 Community Employment Choices (CEC)
- **VERDICT:** SHIP-WITH-CORRECTION — **the register row is severely lossy (empty catchment,
  disability hook, ages, cost and route) and the finder file contains the whole substance.**
- **Six tests:**
  1. *Entity* — `communityemploymentchoices.ca` first-party, **and the decisive second witness is
     Quad County Support Services' own annual report**, which states the operating relationship (see
     below). Employment Ontario delivery agent. PASS.
  2. *URLs* — `/` **200, 46,657 B** · `/contact-us/` **200, 47,947 B**. Both re-loaded today.
     (The finder measured 10,922 / 11,799 B — the payload grew; the content is the same.) PASS.
  3. *Catchment* — ⚠ **THE ROW'S CATCHMENT FIELD IS EMPTY AND THE ANSWER IS IN THE PAGE TITLE.** See
     below. PASS after correction.
  4. *In-population* — ⚠ **FAILS ON THE SITE AND PASSES ON THE OPERATOR.** See below.
  5. *Contact* — **519-245-4500 ext. 200** / toll-free **1-888-478-2111 ext. 200** / fax
     519-245-4507 / **16 B Second Street, Strathroy, ON N7G 3H8**, hours **Mon–Fri 9:00–16:30**, all
     re-read on `/contact-us/` today under the label *"For more information or to make an
     appointment."* ⚠ **Email renders as `[email protected]` — do not record that string.** The
     usable substitute is the site's **contact form**, whose subject options are *"Book an
     Appointment / Register for an Event / General Information."* PASS.
  6. *Current operation* — news post **"Posted: July 8, 2026"**; footer **"© CEC 2026"**. PASS.
- **What moved:**
  - ⚠⚠ **THE DISABILITY HOOK IS INVISIBLE ON CEC'S OWN SITE AND IT IS THE REASON THE ROW EXISTS.**
    I swept the homepage and contact page: **there is no disability wording anywhere.** CEC reads as
    a generic Employment Ontario storefront, which is why a prior pass scored it "general". The
    finder file supplies the missing fact, quoted from **Quad County Support Services' Annual Report
    2025-2026, p.7**: *"**Since 1999, Quad County Support Services has operated Community Employment
    Choices (CEC), a separate program that shares the same Board of Directors and Executive
    Director.**"* **CEC is run by a developmental-services agency**, and Quad's own case study shows
    the warm handoff in use — a supported person whose cleaning job ended was connected with a CEC
    employment advisor, and CEC's wage incentive created the new position. **Without that sentence
    this row fails the disability-relevance inclusion rule; with it, it passes.** Ship the operator
    relationship on the row itself, or the row is indefensible.
  - ⚠ **THE FIVE LOCATIONS — a correction the finder made against an earlier file, and I verified it
    live today.** CEC's own site header, footer and job-board location filter all read
    **"Strathroy • Parkhill • Lucan • Glencoe • Dorchester"**, and the filter's options are literally
    `Dorchester / Glencoe / Lucan / Middlesex County / Parkhill / Strathroy / All`. The earlier
    write-up in `04_provlocal.md` said **three** (*"the Parkhill Library, in Strathroy and the
    Glencoe Library"*). **Both sides quoted; the source says five.**
  - ⚠ **WHY THE COUNT MATTERS, and it is a per-municipality fact:** **Dorchester is in THAMES CENTRE**
    and **Lucan is in LUCAN BIDDULPH.** The three-location version leaves Thames Centre with no CEC
    presence. The five-location version gives it one, and per the finder it is the **only physical,
    staffed service point found in Thames Centre anywhere in the DS/employment layer.**
  - ⚠ **COST — the row had none, and it is free on both sides:** *"**Job Seeker Services are available
    at no-cost**"* and *"**Employer Services are available at no-cost**."*
  - ⚠ **SERVICE SET, first-party:** for job seekers — *"Job search support · Career planning ·
    Training information · Job placement opportunities"*; plus **Better Jobs Ontario** and
    **Apprenticeship** streams, a **Job Board**, workshops and employment counselling; for employers
    — *"**Incentives to support wages, apprenticeship and placement**"* (the wage incentive named in
    Quad's case study).
  - ⚠ Confirmed dead: `cecjobs.ca`, `cec-jobs.ca`, `cecemployment.ca` do not resolve (finder's probe,
    not re-run). The only live domain is the long one.
- **Catchment, per municipality:** ⚠ **This is a COUNTY service, not a London one — the inverse of
  most rows in this batch.**
  - **City of London family: NO.** The site's own `<title>` is *"Community Employment Choices |
    **Employment Services for Middlesex County** Ontario Canada"*, the body says *"Providing Job
    Seekers in **Middlesex County communities**"*, and **no London location exists.** A London
    jobseeker with a developmental disability goes elsewhere (LEADS, L064, has a London presence;
    Hutton House is the other London door).
  - **Strathroy-Caradoc (Strathroy):** yes — head office. **North Middlesex (Parkhill):** yes.
    **Lucan Biddulph (Lucan):** yes. **Southwest Middlesex (Glencoe):** yes. **Thames Centre
    (Dorchester):** yes.
  - **Middlesex Centre, Adelaide-Metcalfe, Newbury:** **no site**, but the filter carries a
    *"Middlesex County"* option and the service is county-scoped, so they are **inside the catchment
    and travel to one of the five.** State it that way.
- **Dated facts:** news post **8 July 2026** — past. Footer © 2026. Nothing forward-dated.

---

### L087 Southwest Collaborative Communities
- **VERDICT:** REJECT — as a family-facing Layer 1 row. **Keep the membership list as context.**
- **Six tests:**
  1. *Entity* — real. `https://www.southwestcollaborative.org/` **200, 183,536 B** (the finder
     measured 35,006 B). A registered address and two phone numbers that are specific, non-template
     content. PASS.
  2. *URLs* — the `.org` is live. ⚠ **Re-confirmed the domain trap:** `southwestcollaborative.ca`
     and `www.southwestcollaborative.ca` **do not connect (TLS refused)** — probing the obvious `.ca`
     first fails, and the real link came off **Quad County's `/who-we-are/` href set**, which I also
     verified today (*"Quad County Support Services is a member of **Southwest Collaborative
     Communities**, a formal collaborative of **five developmental services agencies** in
     Southwestern Ontario"*). PASS.
  3. *Catchment* — ⚠ **FAIL. There is none.** The site states no service area at any grain.
  4. *In-population* — ⚠ **FAIL as a service.** The disability sentence is about its **members'**
     commitment, not about anything the collaborative does: *"Southwest Collaborative Communities'
     members share a commitment of providing person-directed supports to individuals with
     developmental disabilities."* **There is no programme, no eligibility and no intake.**
  5. *Contact* — an address and numbers exist (**459 King Street, London, Ontario N6B 1S8** ·
     **519-433-2801** / **226-239-4882** · **info@southwestcollaborative.org**) but there is nothing
     to contact them *about* as a family. ⚠ Note the registered address is **in London**, not in
     Wardsville — a useful correction to the assumption that it is a Quad County shell.
  6. *Current operation* — ⚠ **WEAK, and I reproduced every one of the finder's tells on the live page
     today:** *"Photo By: **John Doe**"* four times · bare *"**Button**"* labels nine times ·
     a *"**Get a Quote**"* call-to-action on a non-profit collaborative's site · two identical
     placeholder blog posts about *"eating right or **cleaning out the garage**"* · footer
     *"**Copyright 2024**"*. This is a substantially unfinished template.
- **If REJECT — the evidence, not the impression:** the body exists and is corroborated first-party
  by a member agency, so **this is not an "absent organisation" finding.** It is rejected because it
  **fails tests 3 and 4 outright**: no catchment, no service, no eligibility, no intake. A family
  cannot be sent here for anything. Shipping it would put a row in Layer 1 that answers no question,
  and its "Get a Quote" button would actively mislead.
- **What moved:** the register row lost the two facts that make the find worth anything, and I have
  restored both.
  - ⚠ **THE MEMBER LIST — and the live site names only FOUR, not five.** Verbatim from *"Our members
    include:"*: **Alice Saddy Association** (London) · **Ingersoll Support Services** (Oxford) ·
    **Community Living St. Marys and Area** (Perth) · **South-East Grey Support Services** (Grey).
    **Quad County Support Services is the fifth and it is absent from that list** — its membership is
    evidenced from *Quad's own site*, not from the collaborative's. Two sources, one list each,
    slightly different. Say five, cite both.
  - ⚠ **The value of this find is the list, and one name on it is a London DS agency we should check
    we carry — Alice Saddy Association.** (It is also named in L131's finder context as an agency
    with an unpublished administration fee.)
  - Formed **2020**, per the finder file.
- **Catchment, per municipality:** **none published, at any grain, for either the city or the
  county.** Recording "unstated" is the finding; inventing "southwestern Ontario" from the member
  addresses would be exactly the error the brief warns about.
- **Dated facts:** placeholder blog posts dated **19 October 2023**; footer **Copyright 2024**. Neither
  is a currency signal in either direction, but together with the template content they are why
  currency is **LOW**.

---

### L140 §C25 Humana Community Services — Parkhill Therapeutic Care Residence
- **VERDICT:** SHIP-THIN
- **Six tests:**
  1. *Entity* — Humana Community Services is corroborated independently in this batch by **Vanier's
     lead-agency page**, which names *"Humana Community Services"* as one of the seven funded CYMH
     agencies for London-Middlesex (I re-read that list live today). The Parkhill site itself is
     named by **TVDSB's Educational Programs for Pupils page** — a school board, i.e. a governmental
     source. Two witnesses. PASS.
  2. *URLs* — ⚠ **I COULD NOT ESTABLISH AN OWN DOMAIN.** `humana.on.ca`, `humanacommunityservices.ca`
     and `humanacs.ca` all fail DNS. Per test 1's rule I stopped there rather than keep guessing —
     **a domain reached by guessing is never verified by loading it.** **The row must ship with no
     URL**, or with TVDSB's page as its only link. FAIL on own-site; the row survives on the two
     institutional witnesses.
  3. *Catchment* — see below. PASS.
  4. *In-population* — a **Therapeutic Care Residence hosting a board-taught classroom**, i.e.
     children/youth with mental-health and behavioural needs. Vanier's list places Humana in the
     CYMH system. PASS, but the row carries no eligibility prose at all and none was available to me.
  5. *Contact* — **258 Hastings Street, Parkhill N0M 2K0 · 519-435-1099**, from TVDSB's page. Plus
     four London sites: **Belton House, 70 Riverside Dr, London N6G 5R3** · **Maitland Street
     Residence, 372 Maitland Street, London N6B 2Y9, 519-432-2209 x3601** · **Hardes Geddes House,
     507 Queens Ave., London N6B 1Y3, 519-432-2209** · **King Street** (address not published in the
     source). PASS — but every number is board-published, not agency-published.
  6. *Current operation* — the board page is **2026**-dated. PASS, thin.
- **What moved:**
  - ⚠ **The register row is a fragment.** It has a `catchment` field and nothing else — no hook, no
    ages, no cost, no route, no URL, no contact. **The four London addresses and the Parkhill phone
    number are in the finder file and not in the row**, and they are the whole substance. Merge from
    the finder block, not the register row.
  - ⚠ **The row cannot answer "how do I get in".** No route is published on either side. For a
    treatment residence this is the missing fact. **SHIP-THIN with the route named as a gap**, and
    log a phone question to 519-435-1099. The likely answers are the child's school board (for the
    classroom) and CYMH intake through **Tandem, 519-433-0334** (for the treatment) — but I am not
    asserting either.
  - ⚠ **The finder's own confidence note is the honest read and I endorse it:** *"high for the
    addresses (board page, 2026); **medium for what each site does**."* Four of the five sites are
    named with no function at all.
- **Catchment, per municipality:** ⚠ **This row exists BECAUSE of the county side, and the register
  row states it correctly.**
  - **North Middlesex (Parkhill):** the residence is **physically here** — *"Parkhill is in the
    Municipality of **NORTH MIDDLESEX** — not London, and **not 'part of London'**."* Per the
    addendum's rule 3, that phrasing is exactly right and should survive to the row.
  - **City of London:** four separate Humana sites, all in the city.
  - **The other seven Middlesex municipalities:** **no site, and no published catchment.** A
    residence is not a catchment service — you are placed in it, you do not walk into it — so the
    right answer for a Strathroy family is *"the nearest Humana bed is in Parkhill; placement is not
    something a family arranges directly."*
  - ⚠ The value of this row is the **geography**: it is one of very few disability treatment beds
    physically inside the eight rural municipalities, and no municipal or CMSM file in the sweep
    names it.
- **Dated facts:** the TVDSB source is the **2026** ECPP page — past-dated, safe.

---

### L094 ⚠ "What LDCSB's roster adds over TVDSB's"
- **VERDICT:** SHIP-WITH-CORRECTION — **but this is NOT ONE ROW.** It is a multi-subject extraction
  blob and must be split into at least five before anything ships.
- **Six tests:** cannot be applied to the register row as a unit — it has **no catchment, no hook,
  no ages, no cost, no route, no URLs and no contact**, and its `rationale` field is seven different
  subjects concatenated with `·` separators, each with its own confidence note. What it actually
  contains:
  - **(a) Robarts School for the Deaf** — a Provincial School, London.
  - **(b) Amethyst Demonstration School** — severe learning disabilities, London.
  - **(c) The Infant Hearing / in-home service for deaf children "from the age of initial
    diagnosis".**
  - **(d) An annual community-agency showcase evening for students** (2026-27 dated).
  - **(e) A local cross-sector transition framework, published in a PARENT version and another.**
  - **(f) The LDCSB-vs-TVDSB roster comparison itself**, which is the heading.
  - **(g) A name correction on Autism Ontario.**
  Applied to the two I could verify:
  1. *Entity* — ⚠ **VERIFIED, and I went to the operator rather than the board.** The
     **Provincial and Demonstration Schools Branch's own site, `pdsbnet.ca` (200, © 2026
     SchoolMessenger)**, lists in its school selector: *"Amethyst Demonstration School · Ernest C.
     Drury School for the Deaf · **Robarts School for the Deaf** · Sagonaska Demonstration School ·
     Sir James Whitney School for the Deaf · Trillium Demonstration School · W. Ross Macdonald
     School for the Blind"*, under **"Provincial and Demonstration Schools Branch, 255 Ontario
     Street South, Milton, ON L9T 2M5, Phone (905) 878-2851."* **Both schools exist and are
     Ministry-operated.** PASS.
  2. *URLs* — ⚠ `robarts.pdsbnet.ca` and `amethyst.pdsbnet.ca` **do not resolve (DNS failure)**;
     the branch site's own `/en/schools/robarts/` path **200s but renders a login/selector shell
     with no school content**. **There is no usable public page for either school.** The addresses
     and phones exist only in *board* documents.
  3. *Catchment* — *"Robarts School for the Deaf in London (**serving western Ontario**)"* — all
     nine municipalities are inside it. PASS.
  4. *In-population* — *"Provide education for students who are deaf or blind, or who have **severe
     learning disabilities**"*; ASL/English bilingual-bicultural. PASS.
  5. *Contact* — **Robarts School for the Deaf, 1515 Cheapside Street, London N5Y 3N9, 519 453-4400**
     and **Amethyst School, 1515 Cheapside Street, London N5Y 3N9, 519 453-4408**. ⚠ **Same street
     address, two different phone numbers** — a genuinely useful operational fact that no single
     board page states. PASS on the board document; **not confirmed from the schools' own surface**,
     because they have none.
  6. *Current operation* — LDCSB's **Special Education Plan and Report 2026-2027** carries a dated
     headcount, *"Number of students from the London District Catholic School Board attending …
     **in 2026-27**: The Robarts School for the Deaf, London, Ontario — **0 students**."* PASS.
- **What moved:**
  - ⚠⚠ **TWO HIDDEN BENEFITS THAT CHANGE THE ANSWER FOR EVERY RURAL FAMILY**, verbatim: *"Provide
    **residential facilities five days per week** for those students who do not live within
    reasonable commuting distance from the school"* and *"**Transportation to Provincial Schools for
    students is provided by school boards.**"* For a Strathroy-Caradoc, North Middlesex or Newbury
    family that is the difference between accessible and not, and neither is guessable.
  - ⚠ **THE ROUTE IS NOT A PARENT APPLICATION, and families get this wrong:** *"Admittance … is
    determined by the **Provincial Schools Admission Committee** in accordance with … **Regulation
    296** and an **IPRC recommendation as per PPM 1**"*, and *"All considerations for admission need
    to proceed through a process which begins with a **district school board personnel contacting
    resource services** at the Provincial/Demonstration School."* **The route runs through the
    child's own school board.** A parent phoning 519 453-4400 cannot start the process.
  - ⚠ **A NAME CORRECTION WITH BOTH SIDES QUOTED, and it should be applied:** TVDSB's 2021 handbook
    carries *"**Autism Ontario, 1340 Dundas Street East, London N5W 3B6, (519) 433-3390**"*; LDCSB's
    current page carries *"**Autism Ontario - Western Region**"* with no address. **The London
    address is the stale side** and the London chapter no longer exists as a chapter. Do not publish
    the Dundas Street address.
  - ⚠ **A ROSTER-WEIGHT FINDING that should govern how the area's SEAC evidence is used:** *"LDCSB's
    SEAC has only **FIVE** local associations against TVDSB's **twelve**."* Not an absence — a
    smaller board — but **the TVDSB roster is the load-bearing one for this area**, and any
    completeness claim built on LDCSB alone is structurally thin.
  - ⚠ **A SOURCE-PROVENANCE WARNING.** The Robarts/Amethyst addresses come from *"Viamonde's Plan
    annuel 2026-2027"*. **The verifier brief names `viamonde.ca` as a parked domain FOR SALE; the
    real board is `csviamonde.ca`.** If that PDF was reached through the wrong host the citation is
    unsafe. **Re-cite from `csviamonde.ca` before shipping the addresses**, or cite LDCSB's plan
    instead. I flag this rather than assume the finder fell for it — but it is the exact trap.
  - ⚠ Contextual, verified today, and it corroborates a fact in a different row: **the "0 students"
    figure is for LDCSB only** and says nothing about TVDSB attendance. Do not read it as "nobody
    goes there."
- **Catchment, per municipality:** **Robarts and Amethyst serve western Ontario — all nine
  municipalities, city and county alike.** The **site** is in the City of London (1515 Cheapside
  Street), and the **five-day residential provision plus board-provided transportation** are what
  make it genuinely reachable from the eight rural municipalities. **This is one of the few rows
  where the county family gets MORE than the city family** — a London child commutes, a Newbury
  child gets a residential place and a bus.
- **Dated facts:** *"Special Education Plan and Report **2026-2027**"* and the *"in **2026-27**"*
  headcount — **that school year has not started** (today is 2026-08-22). Phrase as *"for the
  2026-27 school year"*, never as a completed year. **Regulation 296** and **PPM 1** are standing
  instruments, no date needed.

---

### L095 ⚠ "A TRAP ON THIS SITE, recorded for the trap list"
- **VERDICT:** REJECT as a row — **it is not a candidate at all.** ⚠ **This is an extraction
  artifact and it should never have entered the register.**
- **Six tests:** not applicable. The `name` field is a **section heading from a trap list**, and the
  register row has **no catchment, no hook, no ages, no cost, no route, no URLs and no contact**.
  Its only populated fields are `confidence`, `already_carried` and a `rationale` that concatenates
  **four unrelated subjects** with `·` separators and **three separate confidence notes** — a
  board-run summer camp, an epilepsy body, LDA London, and a precedent note.
- **If REJECT — the evidence, not the impression:**
  - I opened the provenance (`06_snowball_sub_seac.md :: ⚠ A TRAP ON THIS SITE, recorded for the
    trap list`). **The block is a methodological warning, not a service.** Its subject is that
    Providence's navigation carries a link labelled **"Partenaires communautaires"** which is *not*
    a partner list — `…/index.jsp?uREC_ID=1122244&type=d` is a **sponsorship application page**
    (*"Providence commandite parfois des activités et des événements communautaires"*, a $2,000
    threshold and a form). *"A finder skimming link text would log a community-partner directory
    that does not exist."*
  - **That is a real and valuable finding — for the trap list, not for Layer 1.** No family can be
    sent anywhere on the strength of it.
  - ⚠ **The four subjects the extractor swept into the `rationale` field are separate candidates and
    at least two are genuinely in-population** (a board-run summer camp for students with special
    education needs at five sites; **LDA London**, which the L094 block independently corroborates
    from two boards' documents five years apart). **They must be recovered from the finder file as
    their own rows.** Rejecting this register row must not be read as rejecting them.
- **What moved:** the finding is that the register row is **junk while the finder block is not** —
  the mechanical extractor's known error mode, and this is the batch's cleanest example. **Do not
  merge. Do re-extract the underlying subjects.**
- **Catchment, per municipality:** n/a — there is no service in this row for either the city or the
  county.
- **Dated facts:** none.

---

### L105 N'Amerind (London) Friendship Centre — Life Long Care Program
- **VERDICT:** SHIP-WITH-CORRECTION — and **PHONE** the unresolved eligibility question before we
  tell anyone under 65 they qualify.
- **Six tests:**
  1. *Entity* — `namerind.on.ca` first-party; an **OFIFC member Friendship Centre**, i.e. a
     recognised federation listing. Two authorities. PASS.
  2. *URLs* — `/programs/life-long-care` **200, 513,840 B** · `/sitemap.xml` **200, 20,179 B**
     (complete Squarespace sitemap). PASS.
  3. *Catchment* — see below. PASS with a correction.
  4. *In-population* — ⚠ **THE CONTRADICTION IS REAL AND I RE-READ BOTH SENTENCES ON THE LIVE PAGE
     TODAY.** Sentence one: *"holistic support for Indigenous **elders, chronically ill, and
     disabled individuals**."* Sentence two, immediately after: *"**Direct service users are
     Indigenous seniors and at-risk individuals** who require assistance in maintaining their health
     and independence."* **The programme description names disabled individuals; the service-user
     description names seniors.** The finder refused to resolve it silently and so do I.
     **CONDITIONAL PASS — this is a phone question, and it is on the eligibility of our exact
     population.**
  5. *Contact* — **Laurel Day, Program Coordinator, lday@namerind.on.ca, 519-672-0131 ext. 139** and
     **Mimi Tooshkenig, Program Assistant, ext. 105** — ⚠ **and her email is published too and the
     finder did not record it: `mtooshkenig@namerind.on.ca`.** Main office **260 Colborne St.,
     London, ON N6E 1V8, 519-672-0131**, Mon–Fri 8:30–16:30. PASS.
  6. *Current operation* — ⚠ **WEAKER THAN THE ROW SAYS, and the row already says weak.** The finder
     flagged sitemap `lastmod` values running only to **2024-10-23**. **I found a second, worse
     signal: the site footer reads "Website © **2023** N'Amerind (London) Friendship Centre Inc."**
     Named staff with live extensions remain the strongest positive. **Currency: WEAK, and labelled
     as such rather than upgraded.** PASS-with-caveat.
- **What moved:**
  - ⚠ **A THIRD OFFICE, which the finder did not record, and it is out of area:** *"**Windsor
    Office: Aboriginal Child Resource Centre, 763 Giles Blvd., Windsor, ON N9A 4E5, 519-282-9183**."*
    Together with the courthouse office that is three sites, one of them in Windsor. The finder
    warned of "a catchment caution" for the Windsor office; here it is, with the address.
  - ⚠ The **Courthouse Office, 80 Dundas St., London N6A 6B4, 519-432-4104** is confirmed and it
     matters for the justice axis — the centre's programme families are grouped as *Children & Youth
     · Healing and Wellness · Health and Social · **Justice Programs***.
  - ⚠ **What the programme actually delivers, verbatim:** *"**transportation, home visits, caregiver
    support, and hospice care**."* **"Caregiver support" is named on the programme's own page** and
    is not in the row's summary — for a caregiver-facing product that is the headline.
  - ⚠ Route confirmed as *"Program Intake: Contact Below"* — i.e. **direct to the named coordinator,
    no central intake and no referral.** Low-barrier, and worth saying.
  - Cost remains **not published**. Unchanged.
  - **PHONE LEDGER, two questions for 519-672-0131 ext. 139:** (1) does Life Long Care serve a
    **non-senior Indigenous adult with a disability** — i.e. which of the two sentences governs;
    (2) is the catchment **London only** or does it extend into Middlesex.
- **Catchment, per municipality:**
  - **City of London family:** yes — 260 Colborne St., and the centre is *the* London Friendship
    Centre.
  - **All eight Middlesex municipalities:** ⚠ **UNSTATED, and I will not infer it.** The site says
    only that the centre is in London and runs a Windsor office; **no service-area sentence exists
    at any grain.** Friendship Centres generally serve the urban Indigenous population of their
    area, and Chippewas of the Thames, Oneida Nation of the Thames and Munsee-Delaware Nation are
    all adjacent to Middlesex — but *the source does not say so*, and inventing "London and
    Middlesex" here would be the same error the addendum forbids in the other direction.
  - ⚠ **And a structural caution the addendum implies:** services flowing to First Nations members
    run **by community, not by municipality** (the Durham addendum states this rule explicitly and
    it holds here). A member of Chippewas of the Thames is not "a Middlesex Centre resident" for
    this purpose.
- **Dated facts:** none forward-dated. Sitemap `lastmod` to **October 2024**; footer **© 2023**.
  Both are past and both are why currency is weak — say the date, do not smooth it.

---

### L156 Community Living London — Social Sexual Awareness Classes
- **VERDICT:** SHIP-WITH-CORRECTION — ⚠ **and the row's own caveat is now obsolete: I DID re-load
  `cll.on.ca` today, so the evidence date is 2026-08-22, not pass 1's.**
- **Six tests:**
  1. *Entity* — Community Living London, **Registered Charitable # 10808 7222 RR0001**, read in the
     live page footer today — **matching the finder's number exactly.** Plus Community Living
     Ontario / Inclusion Canada federation membership. PASS.
  2. *URLs* — `https://www.cll.on.ca/community-services` **200, 1,482,512 B**. ⚠ **A METHOD NOTE
     THAT MATTERS:** a naive HTML-to-text pass on this page **returns the programme list truncated
     and would read as an absence** — the ten-item list lives in a Squarespace JSON block. I found it
     by grepping the **raw HTML**, not the rendered text. Anyone re-verifying this row with a text
     extractor will wrongly conclude the programme is gone. PASS.
  3. *Catchment* — see below. PASS as *unstated*.
  4. *In-population* — **verbatim, re-read live today, byte-identical to pass 1:** *"**Social Sexual
     Awareness Classes** — Educational workshops designed to inform **people with disabilities**
     about building **healthy relationships**."* PASS.
  5. *Contact* — **519-686-3000 / info@cll.on.ca**, published as the service contact directly under
     the Community Services block. PASS.
  6. *Current operation* — ⚠ footer **"© 2023 Community Living London"**; Squarespace publishes no
     `lastmod`. The positive signals are a live enquiry form and the fact the full programme list
     still renders. **Currency: MEDIUM, upgraded from the finder's "weak-to-medium" only because
     the page was re-read today, not because a dated artifact appeared.** PASS-with-caveat.
- **What moved:** a great deal, because I recovered the whole list the row reduced to one line.
  - ⚠⚠ **"THE FOLLOWING ACTIVITIES CAN BE ACCESSED WITH NO WAITING LIST"** — verbatim, and it is the
    heading over the list that contains Social Sexual Awareness Classes. **The finder flagged cost
    and access as unknown; this answers the access half outright**, and in a landscape where almost
    everything is waitlisted it is the single most valuable sentence on the row.
  - ⚠ **THE FULL LIST, all under "Other Programs Related to Community Centres … available through
    Community Access Services":** **Snoezelen** (*"an environment where primary senses can [be]
    stimulated helping people overcome physical and mental barriers"*) · ⚠⚠ **Summer Leisure
    Program** — *"a **specialized day camp for school-aged children and teens with developmental
    disabilities**"* · **Augmentative Communication** (*"Trained staff work **one on one** with
    people who have a developmental disability to create an augmentative communication plan"*, with
    a dedicated room) · **Adult Resource Lending Library** · **Community Leisure Connections**
    (*"**Paid** seasonal activities"*) · **Access Extra** · **Club at the Hub** (*"adults **18 and
    over on the Autism Spectrum** … an evening of fun and socialization"*) · **Social Sexual
    Awareness Classes** · **F.Y.I. – Facilitating Your Independence** (*"Adults (**18+**) with a
    developmental disability … leisure, practical learning, volunteering, and **public
    transportation instruction**"*).
  - ⚠⚠ **THE SUMMER LEISURE PROGRAM IS A SEPARATE, HIGH-VALUE CANDIDATE AND IT IS NOT IN THE
    REGISTER.** A specialized day camp for school-aged children and teens with developmental
    disabilities, in London, with **no waiting list**, sitting beside the City's own camps (L004).
    **Author it as its own row.**
  - ⚠ **THE DAY-PROGRAM SITES CARRY GATES THE ROW DOES NOT MENTION**, and two are exclusions:
    **Horton Access** — *"People must meet the criteria of **45 years and older**, able to fit in
    with an aging population and able to navigate between activities with minimal support.
    **Participants must purchase a membership for the Horton Street Senior's Centre**"* (an age
    floor **and** a fee); **The Hub** — *"people must be able to **navigate around the building** to
    get from one activity to the next with **minimal assistance**"* (a mobility/independence gate).
    Staffing is *"1 to 4, 1 to 2 and 1 to 1 ratios"* by support need.
  - ⚠ **CORRECTION to the finder's sitemap claim, and it strengthens their point:** they noted
    `cll.on.ca/sitemap.xml` contains **no URL matching `sexual`, `relationship`, `dating` or
    `consent`**. That is still true, and now I can say *why*: **the programme has no page of its
    own — it is one line inside a JSON-embedded list on `/community-services`.** No URL-level,
    sitemap-level or text-extraction sweep can find it. Record that as the method finding.
  - Fee-for-service remains **flagged, not asserted** — the string "Fee For Service" appears on the
    page but the classes are not priced.
- **Catchment, per municipality:**
  - **City of London family:** yes — CLL is London's Community Living association and the sites
    (The Hub, Ford, Adelaide Access, Horton Access) are all in the city.
  - **All eight Middlesex municipalities:** ⚠ **UNSTATED — and the finder's instruction is the
    right one: "London only" must NOT be written as an exclusion.** CLL publishes **no catchment
    sentence at all**, anywhere. That is the finding, not a gap. The county's own Community Living
    association is a **separate charity — Middlesex Community Living** (L043, this batch), which
    serves *"Strathroy and the northern and western areas of Middlesex County"* — so a county family
    has its own body, and whether CLL would also take them is simply not published.
  - ⚠ Do not resolve the silence in either direction.
- **Dated facts:** none. Footer **© 2023** is not a currency claim in either direction; the events
  calendar carries 2026 entries.

---

### L021 Lucan Summer Day Camp — Township of Lucan Biddulph
- **VERDICT:** SHIP-THIN — ⚠ **and the disability hook the finder recorded is NO LONGER ON THE PAGE.**
- **Six tests:**
  1. *Entity* — Township of Lucan Biddulph, a municipal corporation. PASS.
  2. *URLs* — ⚠ **THE SITE IS PARTIALLY UA/BOT-GATED AND THE PATTERN IS UNUSUAL.**
     `https://www.lucanbiddulph.on.ca/articles/news/summer-day-camp-information` → **200,
     67,432 B**; but the **site root** `https://www.lucanbiddulph.on.ca/` → **403, 40 bytes**, and
     `/en/rentals-and-registration/day-camps.aspx` → **403, 40 bytes**, with a full Chrome header
     set. **Store the article path; a root-first crawl of this domain returns a 40-byte 403 and
     would record the township as dead.** PASS on the path that works.
  3. *Catchment* — see below. PASS.
  4. *In-population* — ⚠ **FAIL AS THE ROW IS WRITTEN.** See below.
  5. *Contact* — ⚠ **the row has NO contact and the page has one:** *"Township of Lucan Biddulph,
     **270 Main St., Lucan ON N0M 2J0**, Telephone **519-227-4491**, Fax 227.4998."* PASS after
     correction.
  6. *Current operation* — **"Posted date: May 24, 2026"**, plus the full 2026 week grid. PASS, and
     on better evidence than the finder had.
- **What moved:** ⚠ **THE PAGE HAS BEEN REWRITTEN SINCE THE FINDER SAW IT, AND THE CHANGE CUTS
  AGAINST US.**
  - ⚠⚠ **CORRECTION, both sides quoted. Finder:** *"The page body is **EMPTY** — all the substance
    is in two attached JPEG posters, which I downloaded and read … A text-only scrape of this page
    returns nothing and would have produced a false absence."* **Today the body is full text** —
    posted **24 May 2026** — and it carries the general information, the fee, the registration route
    and all ten weekly themes in HTML. The poster-only problem is solved.
  - ⚠⚠ **BUT THE INCLUSION LANGUAGE WENT WITH IT.** I grepped the live body for `inclusi`,
    `disab`, `accommodat`, `special needs`, `1:1`, `one to one`, `HIGH FIVE` and `PHCD`: **every one
    returns ZERO.** The finder's quoted hook — *"an **inclusive**, enjoyable environment"*, *"a safe
    and **inclusive** program"*, and the staff-training list naming *"**inclusion**"* — **was on the
    JPEG posters, not in the page, and the posters are gone.** So the row's already-weak,
    already-generic hook is now **not published at all**. Under the disability-relevance inclusion
    rule this is a **generic municipal camp**: routing knowledge, not a disability programme.
  - ✅ **WHAT SURVIVES, AND IT IS THE REASON TO KEEP THE ROW: the finder's NEGATIVE finding.** There
    is **no 1:1 support policy either way — no offer of it, and, unlike Strathroy-Caradoc (L029),
    no published refusal of it.** That contrast is the answer a caregiver needs, and it is only
    visible because both municipalities were checked. **Ship it as: "Lucan Biddulph runs a summer
    camp and publishes nothing about accommodating a child who needs support — you must ask
    519-227-4491."** That is a real, useful, honestly-labelled absence at the right grain.
  - ⚠ **A COST THE ROW DOES NOT CARRY, and it is a second $80/week:** *"**CAMP SWIMMING LESSONS** —
    5 lessons per week, 45 minutes each, Monday to Friday **during camp hours**. Cost is **$80 per
    week**. Lessons are built into the camp day, so there's no extra travel or scheduling needed."*
    Add-on, opt-in, and for many families the reason the camp works.
  - ⚠ **REGISTRATION URL CORRECTION.** Finder gave the vendor backend `lucanbiddulph.perfectmind.com`.
    The page's own instruction is *"follow the link provided below:
    `https://www.lucanbiddulph.on.ca/community-services/rentalsregistration` … Select **Camps** under
    **Programs** … Choose the weeks … Complete the registration steps."* **Store the township path,
    not the vendor's.**
  - ⚠ **"Spots fill quickly and early registration is strongly recommended."** With registration
    opening **1 April** and camp running from late June, a family finding us in August has missed it.
  - Confirmed unchanged: ages **4+**, **$200/week**, *"Discounts available for multiple children"*,
    Mon–Fri **8:00 AM – 5:00 PM**, Lucan Biddulph Community Memorial Centre, camp registration opens
    **1 April**, aquatic **15 April**.
- **Catchment, per municipality:**
  - **Lucan Biddulph:** yes — a township programme at the township's own centre.
  - **The other seven Middlesex municipalities and the City of London:** ⚠ **no residency rule is
    published for the camp itself.** The only residency requirement on the page attaches to the
    **LIT (Leaders in Training) volunteers**, who *"are 14–15 and **must be residents**."* So the
    camp appears open and the volunteer role is not. Do not write "Lucan residents only".
  - ⚠ **And there is no fee subsidy on this side.** The finder's point holds: *"**No fee subsidy is
    published — there is no Lucan Biddulph equivalent of 'Can I Play, Too?'**."* The County's
    **Middlesex Supports Program** (L123) is delivered *by lower-tier municipalities* and
    Strathroy-Caradoc has one; **Lucan Biddulph is not shown as a Middlesex Supports service
    provider**, so a Lucan family pays $200 (+$80) a week with no published help. That is a genuine
    per-municipality inequality and it belongs in the answer.
- **Dated facts:** the 2026 season runs **29 June – 4 September 2026**; today is 2026-08-22, so
  **weeks 9 and 10 are still to run.** *"No camp Wednesday, July 1"* and *"No camp Monday, August 3"*
  are both past. Registration dates (**1 April**, **15 April**) are annual and recur — phrase as
  *"registration opens 1 April each year"*, not as a 2026 event.

---

### L061 Child and Parent Resource Institute (CPRI)
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — ⚠ **stronger than the row says: CPRI is not a funded agency, it is the government.**
     Verbatim: *"The Child and Parent Resource Institute (CPRI) is **directly operated by the
     Ministry of Children, Community and Social Services (MCCSS)**"* and *"directly operated by the
     **Government of Ontario**."* Primary governmental source. PASS.
  2. *URLs* — `https://cpri.ca` **301s to** the ontario.ca page (finder's probe, not re-run);
     `…/page/child-and-parent-resource-institute-cpri` **200, 106,852 B**;
     `…/page/make-referral-child-and-parent-resource-institute-cpri` **200, 101,283 B**. Both loaded
     directly. PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — verbatim and unchanged, including both constraints the finder flagged:
     *"**All of our services are voluntary**"* and *"**We do not do risk assessments, emergency or
     crisis intervention or parent or custody assessments**."* PASS.
  5. *Contact* — ⚠ **THE ROW HAS NO ADDRESS AND THE SOURCE PUBLISHES ONE:** *"Mail: **CPRI, Intake
     Department, 600 Sanatorium Rd. London, Ontario N6H 3W7**."* Plus **519-858-2774 ext. 2024**
     (labelled *"intake coordination clerk"* / *"For additional questions or comments about
     referrals"*), fax **519-858-2115**, **CPRI.Intake@ontario.ca**. PASS after correction.
  6. *Current operation* — ⚠ **CURRENCY CORRECTION, both sides.** Finder: *"referral page footer
     **Updated: April 20, 2026** · Published: July 26, 2021."* Correct for that page — but the
     **main CPRI page carries "Updated: June 15, 2026 · Published: November 26, 2021"**, which is
     two months more recent and which the row does not have. Cite the newer stamp. PASS.
- **What moved:**
  - ⚠ **THE PROGRAMME SET IS NAMED, WITH AGES, AND THE ROW HAS NONE OF IT:** **Inpatient Services**
    (≤18) · **Agency to Agency Community Consultation** · **ACES — Attachment Consultation and
    Education Service** (≤18, *"suspected of having an attachment disturbance or disorder"*) ·
    **The Brake Shop** (≤18, *"a diagnosed or suspected **tic disorder** and those with
    **disinhibition disorders (OCD, BFRB)**"*) · **Dual Diagnosis Behaviour & Anxiety Clinic**
    (**age 2 up to 18**, *"an **intellectual disability** along with severe psychiatric concerns,
    behaviour problems or emotional disorders"*) · **General Clinical Services** (≤18) ·
    **Interdisciplinary Autism Services (IAS)** · **Mood and Anxiety Clinic** · **Pratten One
    complex Inpatient services team** · **Sanctuary model** · ⚠⚠ **"Homeshare for children with
    multiple disabilities."**
  - ⚠⚠ **"HOMESHARE FOR CHILDREN WITH MULTIPLE DISABILITIES" IS THE FIND ON THIS ROW.** A
    government-operated home-sharing arrangement for children with multiple disabilities, listed on
    ontario.ca's own related-information block, and it appears nowhere in the register. **Author it
    as its own candidate.**
  - ⚠ **THE AUTISM-DIAGNOSIS DOOR, and its gate:** the **Tertiary Medical Consultation Service**
    *"can also include **diagnostic opinion/interdisciplinary ASD diagnostic assessment**"* — but
    *"**Referrals will only be accepted from a medical specialist** (for example, paediatrician,
    psychiatrist, neurologist, geneticist)"*, *"The child or youth **will be required to attend**"*,
    and *"All recommendations are provided back to **the referring specialist**"*. A family doctor
    cannot refer to it.
  - ⚠ **A ONE-TIME-ONLY LIMIT ON BOTH CONSULTATION SERVICES, repeated verbatim twice:** *"Should
    further CPRI services be required, **regular CPRI intake processes apply and a full intake
    package must be submitted**."* The consultations are not a way in.
  - ⚠ **AND THE AGENCY-TO-AGENCY CONSULTATION EXCLUDES THE FAMILY:** *"This is a one-time
    consultation specifically designed for clinical discussion only … **Clients and/or guardians do
    not attend.**"*
  - ⚠ **"Pratten 1 accepts outpatient referrals"** — the one inpatient team that takes outpatient
    referrals, which is a real routing shortcut.
  - ⚠ **THE CONSENT MACHINERY, expanded:** *"The **Health Care Consent Act (HCCA)** governs
    determinations of capacity to consent to or refuse a treatment or ask for an alternative"*, and
    clinicians must explain eight named things including *"the alternatives to having the service"*
    and *"**the limits of confidentiality**, or circumstances when confidentiality is not possible."*
  - ⚠ **Outpatient care can happen off-site:** *"Consultation, education, and behavioural support may
    happen at CPRI, **virtually**, and/or **in the community, such as at a child's or youth's home
    or school**."* For a rural Middlesex family that is the whole difference.
  - Confirmed unchanged and verbatim: *"**All referral forms must be signed by the child or youth's
    doctor**"*, and the Single Point Access routing for inpatient referrals.
- **Catchment, per municipality:** **all nine — and the route is identical for both, which is the
  point.**
  - **City of London family** and **all eight Middlesex municipalities:** the Single Point Access
    agency for this service area is **CSCN** (L057, this batch), whose own Children's Services page
    I verified today and which lists *"**Access to Inpatient Services at CPRI** — Coordinates
    referrals for developmental disability inpatient services at CPRI"* among its six programmes.
    **Two sides, one answer.** No county-tier alternative and no county satellite.
  - ⚠ The clearest published sub-catchment is the finder's **HVPI** quote — *"For children up to age
    6 … in **London-Middlesex, Oxford, Elgin, Huron and Perth counties**"* — which again treats
    London-Middlesex as one unit.
  - ⚠ **The building is in London (600 Sanatorium Rd).** For an inpatient stay a Newbury family
    travels ~70 km; the outpatient-in-the-community option above is the mitigation and should be
    surfaced with it.
- **Dated facts:** main page **Updated 15 June 2026**; referral page **Updated 20 April 2026**. Both
  past. No forward-dated fact.

---

### L119 Independent Living Assessment — City of London Housing Access Centre
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — City of London Housing Access Centre, acting under the **Housing Services Act
     (2011) ss.169-176**, on a City-numbered form. Primary governmental source. PASS.
  2. *URLs* — the PDF **200, 63,731 B, `application/pdf`, 2 pages**; parent
     `london.ca/business-development/resources-community-housing-providers` **200, 238,840 B**.
     **I re-extracted the PDF with `pypdf` and read both pages.** PASS.
  3. *Catchment* — **all nine, and the form says so twice.** See below. PASS.
  4. *In-population* — the three requirements confirmed word-for-word, including the
     substitute-decision-maker question. PASS, **read as an exclusion, which is what it is.**
  5. *Contact* — **Housing Access Centre, Citi Plaza | 355 Wellington Street, Suite 248, 2nd Floor |
     London ON N6A 3N7 · Tel 519 661-0861 · hac@london.ca** — printed in the form's own header on
     both pages. ⚠ Note **355 Wellington Street, Suite 248 is the same City counter as the Child
     Care Fee Subsidy appeal address (L012)** — one building, two programmes. PASS.
  6. *Current operation* — **"Form no. 3008 (rev.2017.06)"**, cited against the Housing Services Act
     (2011) and the Residential Tenancies Act (2006); the RGI Implementation Update to CPSC
     **2026-04-13** discusses this exact test as live and under review. PASS.
- **What moved:**
  - ⚠ **A WITNESS SIGNATURE IS REQUIRED AND THE ROW DOES NOT SAY SO.** The form's declaration block
    ends *"Name of witness: _______ **Signature of witness**: _______"* alongside the applicant's
    own date and signature. An applicant filling this in alone cannot complete it — they need
    another person present. For an isolated applicant that is a real barrier and it is invisible
    from any web page.
  - ⚠ **AND A BROAD CONSENT TO DISCLOSURE:** *"I hereby authorize the release of **any required
    information** to the Housing Access Centre … and provide a copy to the **Housing Provider** if
    requested."* The privacy notice adds that information *"may be disclosed to **housing providers,
    other municipal or provincial departments and agencies** that assist in the provision of social
    housing and **social agencies providing social assistance**"*, and that *"**All applicants must
    consent** to the verification, disclosure and the transfer of information."* Consent is not
    optional.
  - ⚠ Confirmed exactly as the finder read it, and it remains the most useful thing on the row:
    requirement 3 (*"**Be in receipt of any needed support services**"* — case management, life
    skills training, social or vocational/rehabilitation services, treatment programme) **plus** the
    sentence *"**If support services are required they must be arranged for by the applicant prior
    to housing**"* means **the supports must be in place BEFORE the housing application can
    succeed.** The sequencing is the answer and it appears on no web page.
  - ⚠ Requirement 1's list is the operative test and should ship verbatim: able to manage
    **mobility · budgeting · housekeeping · cooking · personal hygiene**; requirement 2 is the
    capacity to hold a tenancy under the RTA and/or the Co-operative Corporations Act *"including
    paying rent/member charge and maintaining the unit in a good state of repair."*
  - ⚠ **The finder's `confidence` field is at odds with itself and I am resolving it:** the register
    row shows `confidence = medium` while the `currency_evidence` field ends *"**Confidence:
    HIGH**."* Having read the form, **HIGH is right** for the content — it is a first-party
    government form read end to end. The `medium` is a normalisation artifact.
- **Catchment, per municipality:** ⚠ **This is one of the rare rows that is genuinely area-uniform,
  and the form states it twice.**
  - **City of London family:** yes.
  - **All eight Middlesex municipalities:** **yes** — *"Housing Access Centre (HAC) **for the City of
    London & County of Middlesex**"* in the header of both pages, and *"collected by the City of
    London Housing Access Centre **on behalf of Housing Providers in the City of London and the
    County of Middlesex**, pursuant to the Housing Services Act (2011) Sections 169-176"* in the
    collection notice.
  - ⚠ **This is the exception that proves the addendum's rule.** Housing is one of the four "split
    social services" the addendum flags — and on **this** instrument it is *not* split: the City
    runs one access centre for both tiers. **The split in housing is in delivery and in
    discretionary benefits, not in the RGI waiting list.** Saying so precisely prevents the opposite
    error.
- **Dated facts:** the form is **rev. 2017.06** — nine years old and still the current instrument;
  say the revision date rather than implying it is new. The **RGI Implementation Update of
  2026-04-13** describes the test as *"live and under review"*, and the report's own line —
  *"Households with assessed higher support needs will continue to be **redirected toward
  alternative affordable options**"* — is **forward-looking**: phrase as *"the City's April 2026
  update says higher-support households will continue to be redirected"*, not as a completed change.

---

### L045 Quad County Support Services (healthline record)
- **VERDICT:** EDIT — ⚠ **DUPLICATE of L168 in this same batch. Merge; do not ship two rows.**
- **Six tests:** as L168, plus what this record adds. Record **id 14333 — five digits, healthline
  family**, so L168's own-site leg and this record are **two genuine backends**, not one published
  twice. PASS on all six via the merged pair.
- **What moved:**
  - ⚠ **THIS ROW ANSWERS L168'S NAMED GAP AND L168 ANSWERS THIS ROW'S THIN CONTACT.** Neither is
    complete alone: L045 has the **Area Served** sentence that L168 records as "genuinely not
    stated"; L168 has the sitemap, the board, the DSO route in the agency's own words and the
    Southwest Collaborative membership. **Merge into one row.**
  - ⚠ **A ROUTE CORRECTION AGAINST THE FINDER'S OTHER QUAD ROW.** This record's Application field is
    *"**Applications are processed through Developmental Services Ontario**"* — matching the agency's
    own *"Please visit Developmental Services Ontario to apply."* Two backends agree: **you cannot
    apply to Quad County.**
  - ⚠ **THE EMAIL DECODE:** **info@quadcounty.ca** and **l.long@quadcounty.ca**, against the
    `[email protected]` placeholder the agency's own pages render. Store these; never store the
    placeholder.
  - ⚠ **Second site, second number:** *"Residential Services **203 Main St, Glencoe, 519-287-2306**."*
  - ⚠ **Hours Mon–Fri 8am–4pm**, Wheelchair Accessible, ED **Linda Long**.
  - ⚠⚠ **AND THE BIGGEST CORRECTION IS NOT IN EITHER ROW: QUAD COUNTY'S DAY PROGRAMS HAVE ENDED.**
    From the finder file (`06_snowball_sub_dd.md`), two first-party statements two years apart:
    *"Part of this growth was **saying goodbye to a piece of our past with the sale of our day
    program buildings in Wardsville**. While that chapter is closed…"* (Annual Report 2023-2024) and
    *"**Since our day programs closed during COVID**, we've seen a gradual shift in culture."*
    (Annual Report 2025-2026). **Nothing on `quadcounty.ca` says the day programs ended** —
    `/supports-and-services/` simply does not list one, which reads as an omission rather than a
    closure, and I confirm that page today lists no day programme. **A caregiver told "the local
    agency runs a day program" would be sent to a building that has been sold.** The replacement is
    individualised *"Community Participation"* (35 people in 2023-24 and again in 2025-26). **This
    must ship on the merged row as an explicit absence.**
  - ⚠ **A FORWARD-LOOKING ADDRESS WARNING:** *"we're looking to **move our administrative offices
    under one roof in Glencoe**"* (2025-26 report). **Flag the Wardsville address for
    re-verification; do not pre-emptively change it.**
- **Catchment, per municipality:** as L168 — *"**Southwest Middlesex, West Elgin, Eastern parts of
  Kent and Lambton counties**."* **City of London: NO.** **Southwest Middlesex: yes.** **Newbury:
  not named — likely but unevidenced.** **The other six Middlesex municipalities: not named.**
  ⚠ The finder's L045 line *"the only DD agency whose catchment covers the Newbury corner"* is an
  **inference from proximity, not from the record**, which names Southwest Middlesex and not
  Newbury. Soften it or evidence it.
- **Dated facts:** record last completely updated **25 August 2025** — **a year old**, against the
  finder's unqualified *"Confidence: HIGH"*. The **day-programme closure** must be phrased as a
  completed past event (*"the Wardsville day-programme buildings were sold; day programmes closed
  during COVID and have not resumed"*), and the **Glencoe office consolidation** as a stated
  intention that has not happened.

---

### L063 St. Joseph's Health Care London — Parkwood Institute Adult Wheelchair and Seating Program
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — a public hospital corporation, plus a southwesthealthline record (**id 14630 — five
     digits, healthline family**). Two backends. ⚠ **`grep` on our data finds one hit for "St.
     Joseph's Health Care" — `prog_osp_west_hamilton`, the Hamilton Ontario Structured Psychotherapy
     row.** That is a **different programme in a different area** that happens to name the same
     hospital. **This is a NEW row, not an EDIT** — the finder's `already_carried` field was
     truncated mid-sentence and could be misread as "already shipped". PASS.
  2. *URLs* — record **200, 64,227 B**; `sjhc.london.on.ca/areas-of-care/rehabilitation/
     wheelchair-and-seating-program/what-to-expect` **200, 44,804 B** (apex 301s to `www.`). PASS.
  3. *Catchment* — ⚠ **CORRECTION: "Area Served: Southwestern Ontario"**, not London. Wider than
     the row implies. PASS.
  4. *In-population* — *"therapists assess and prescribe wheelchairs and related seating equipment
     to **adults with complex seating needs**"*; eligibility *"Adults who require an assessment …
     **must have a valid OHIP card (or alternate payment plan)**."* PASS.
  5. *Contact* — **519-646-6100 ext 42199**, fax 519-685-4560. ⚠ **I checked the label specifically,
     because this is the exact defect class the brief warns about.** On the healthline record the
     number sits under **"Phone Numbers"** for the *Adult Wheelchair and Seating Program* under
     *Parkwood Institute / Ambulatory Care* — it is the programme line. The hospital page separately
     carries a *"Patient and Family Feedback: Contact **Patient Relations**"* link, which is a
     **different** route and must not be stored as intake. **The row's number is correct.** ⚠ **The
     row has no address and the record has two:** mailing **Main Bldg, PO Box 5777, Stn B, London,
     ON N6A 4V2**; street **550 Wellington Rd, Rm B2-125, London** (Wellington Rd and Commissioners
     Rd E). PASS after correction.
  6. *Current operation* — record *"last completely updated on **August 20, 2026**"* — **two days
     before this pass, the strongest currency evidence in the batch.** PASS.
- **What moved:**
  - ⚠ **THE ADP AUTHORIZER FACT, which is what makes this the right door:** *"therapists are
    **registered authorizers with the Assistive Devices Program**."* Not in the row. An ADP claim
    needs an authorizer; this clinic has them.
  - ⚠ **THE FUNDING SEQUENCE, and it is the trap in the whole process:** *"**Funding for your
    prescribed wheelchair and/or seating equipment needs to be in place BEFORE the vendor can order
    your new equipment.** You need to discuss and confirm with your vendor how the equipment costs
    will be funded/paid for."* · *"The funding process may take **a few weeks to a few months**
    depending on the resources used."* · ⚠⚠ *"**You need to let your vendor know when you have
    received the necessary funding for your equipment (except ADP and ODSP)** so the equipment can
    be ordered."* **That parenthetical is the operational gold**: ADP and ODSP funding flows without
    the family chasing it; every other source requires the family to notify the vendor, and nobody
    tells them.
  - ⚠ **THE APPOINTMENT CHAIN — four or more visits, not one.** (1) assessment, *"scheduled by the
    program secretary who will contact you **approximately 1 month prior**"*, *"usually takes **1½
    to 2 hours**"*, *"conducted by **two** Seating Program therapists"*, and includes *"**you
    identifying your choice of vendor**"*; (2) *"a **second appointment** where the prescription
    process is started"*, with the vendor present; (3) equipment trials *"over **one or several more
    appointments**"*; (4) fitting — *"It may take **several appointments** to complete the fitting."*
    Plus the headline: *"**Please note the process takes several months.**"*
  - ⚠ **THE FEE ANSWER IS TWO-SIDED AND BOTH SIDES ARE TRUE:** record — *"**Set fees** * publicly-
    funded services available to those who are eligible * funding may be available through the
    Assistive Devices Program"*; clinic page — *"**There is no fee for the service provided by these
    therapists.**"* **The therapists are free; the equipment is not.** Ship both or a family will
    be surprised by an invoice.
  - ⚠ **"Interpretation available upon request"** (record). Not in the row.
  - Confirmed unchanged and verbatim: the two-part referral rule (*"Client, healthcare professionals,
    care providers, or family may request an assessment * **medical referral required** for
    wheelchair/seating assessment"* — a family **can** initiate and a doctor's referral is **still**
    needed), and the **World Health Organization (2008) guidelines** framing.
  - ⚠ Administration hours: **Mon–Fri 8am–4pm** — not on the row.
- **Catchment, per municipality:** **all nine, and wider — "Southwestern Ontario."**
  - **City of London family:** yes; **all eight Middlesex municipalities:** yes. Same clinic, same
    extension, same building at 550 Wellington Rd.
  - ⚠ **No county-side alternative exists** and the assessment is on-site at Parkwood — so the
    several-months process involves **repeated trips into London** for a rural family, and the
    transport rows that could help (L040 Meals on Wheels) **exclude wheelchair users by design.**
    Those two rows must not be read as complementary; they are the opposite.
- **Dated facts:** record updated **20 August 2026** — past, two days ago. *"the process takes
  several months"* is a duration, not a date — ship it as such.

---

### L141 §C27 Diversified Dynamic Care (DDC) — Arva
- **VERDICT:** SHIP-WITH-CORRECTION — ⚠ **and its corroboration collapses to ONE backend on my
  evidence.**
- **Six tests:**
  1. *Entity* — ⚠ **WEAK.** `ddchealthservices.com` is a **private for-profit company** — the nav
     carries *"Healthcare Staffing"*, *"Post a Review"*, *"Subscribe for Updates"* and the site is
     *"Created with Marketing 360"*. **I found no charity number, no BN, no registry entry and no
     government listing.** The finder's second witness is *"LDCSB's 2026 page linking it"*, which I
     did not reproduce. **On my evidence this is a single-domain body.** Flag it; do not
     silently pass test 1.
  2. *URLs* — `/adult-day-program/developmental-services` **200, 45,763 B**. PASS.
  3. *Catchment* — none published at any grain. See below.
  4. *In-population* — ⚠⚠ **THE PAGE CONTRADICTS ITSELF AND THE FINDER QUOTED ONLY ONE SIDE.**
     The heading and the first paragraph are developmental: *"Developmental Services — **Day Program
     for Individuals living with Developmental Disability** … our Day program is designed for
     **individuals with developmental disabilities**."* **The same page's operative description is
     about seniors:** *"The Adult Day Program occupies 11,000 square ft and provides a highly
     stimulating and interactive environment geared toward the social, physical, mental, and
     emotional needs of **seniors in our community**"*, and it closes *"**If you're looking for a
     place that can help a senior in your life** and keep them safe and stimulated, Diversified
     Dynamic Care can help."* The site nav even files the Adult Day Program under a sub-item
     **"For Seniors"**. **This is a seniors' adult day programme with a developmental-services
     marketing page on top.** Given the V1 population bound (≤65) that matters: an under-65 adult
     with a developmental disability is named in the heading and not in the description.
     **CONDITIONAL PASS — phone question.**
  5. *Contact* — **11 St Johns Dr, Arva, ON N0M 1C0 · (519) 643-0001**, ⚠ **plus published hours the
     row does not carry: "Hours – 8:00AM - 10:00PM."** PASS.
  6. *Current operation* — ⚠ **WEAK, confirmed: footer "©2023 Diversified Dynamic Care"** and no
     dated item anywhere on the page. A published Monthly Calendar and Monthly Newsletter are linked
     but not dated on this page. PASS-with-caveat; the finder's **medium** is right.
- **What moved:**
  - ⚠⚠ **THE SENIORS FRAMING, above — the single most important correction on this row**, because
    the finder's block quotes only the developmental sentences and a reader of the row would send an
    under-65 adult with a developmental disability to a seniors' day centre.
  - ⚠⚠ **AND THE RESPITE OFFER, which is genuinely valuable and is nowhere in the row:** *"Our
    **early drop-off and late pick-up** are designed to accommodate **caregivers who have work
    responsibilities or who need extended respite**. **We are open as needed on Saturdays.**"* With
    hours of **8:00 AM – 10:00 PM**, this is by some distance the longest-hours day programme in the
    area, and weekend availability is close to unique. For a caregiver-facing product that is the
    headline — **it just may not be for our age group.**
  - ⚠ **IT IS A COMMERCIAL SERVICE and the row should say so.** The company also sells **Healthcare
    Staffing · Home Care Services · Residential Placement · Respite Care Services · Training**. The
    finder's cost note (*"none published … Some can be paid for using **Passport funding** or by
    paying a fee"*) is right and should be stated as *"privately operated, fee-for-service; Passport
    funding may be usable"*, not left blank.
  - ⚠ Facility detail confirmed and refined: **12,000 sq ft total, of which the Adult Day Program
    occupies 11,000 sq ft**; *"Our facility is **wheelchair accessible** and a **Semi-lockdown
    facility** so we can accommodate the needs of those that have **physical and cognitive
    needs**."* The semi-lockdown design is a wandering-risk answer and should be surfaced as such.
  - ⚠ **PHONE LEDGER, for (519) 643-0001:** does the Adult Day Program accept adults **under 65**
    with a developmental disability, and can **Passport funding** be used?
- **Catchment, per municipality:** ⚠ **No catchment is published at any grain — but the geography is
  the reason the row exists.**
  - **Middlesex Centre (Arva):** the facility is **physically here**. Verbatim from the site:
    *"located at **11 St. Johns Drive Arva, Ontario (North of London)**."* ⚠ **At the grain this
    task demands: a Middlesex Centre family has an adult day programme in their own municipality**,
    and **no municipal or CMSM file in this sweep names it.** That is the find.
  - **City of London family:** Arva is ~5 km north of the London boundary — closer than several
    London-side programmes — but **nothing published says the service is open to them or not.**
    Record as unstated.
  - **The other seven Middlesex municipalities:** unstated. It is a private business; it presumably
    takes anyone who pays, but I am not asserting a catchment the source does not state.
- **Dated facts:** none. Footer **©2023** is the only year on the page, and it is a weak signal in
  either direction — the row must not lean on it.

---

### L043 Middlesex Community Living
- **VERDICT:** SHIP-WITH-CORRECTION — ⚠ **and the catchment in the register row is WRONG-BY-
  NARROWING; the organisation's own site says more than the index record does.**
- **Six tests:**
  1. *Entity* — ⚠ **NOW MUCH STRONGER THAN THE ROW.** I found the organisation's own site and its
     footer carries **"Reg. Charitable No. 10804 0791 RR0001"**, plus *"Middlesex Community Living
     is **affiliated with both Inclusion Canada and Community Living Ontario**"* — a CRA identifier
     **and** two recognised federations, alongside the healthline record (**id 13765 — five digits,
     healthline family**). Three independent authorities. PASS, emphatically.
  2. *URLs* — ⚠⚠ **THE DOMAIN IS `middlesexcl.on.ca` AND IT RESOLVES ON THE APEX ONLY.**
     `https://middlesexcl.on.ca/` → **200, 38,771 B**. `https://www.middlesexcl.on.ca/` →
     **DNS failure (NXDOMAIN)**. `https://www.middlesexcl.com/` → **DNS failure.** **Store the bare
     apex.** A `www`-normalising link checker records this live agency as dead — the exact inverse
     of the wave brief's "others fail only on the apex (use `www`)" warning. **The register row
     carries NO url field at all.** PASS after correction.
  3. *Catchment* — ⚠ **CORRECTED, both sides quoted.** See below.
  4. *In-population* — *"**Adults with a developmental disability**"* (record) / *"serving **adults
     with developmental disabilities**"* (own site). PASS.
  5. *Contact* — **82 Front St W, Strathroy N7G 1X7 · 519-245-1301**, ⚠ **plus, from the record and
     not in the row: fax 519-245-5654, email `mclgeneral@middlesexcl.on.ca`, and an accessibility
     note that matters — "Wheelchair Accessible … **Elevator on 1st Fl * administrative offices on
     2nd Fl**."** PASS after correction.
  6. *Current operation* — own footer **"© 2026 Middlesex Community Living"**; record last completely
     updated **22 January 2026**. Two independent 2026 signals. PASS.
- **What moved:**
  - ⚠⚠ **THE CATCHMENT CORRECTION — this is the consequential one.** **Register row / healthline
    record:** *"Area Served: **Strathroy-Caradoc**."* **The organisation's own homepage:**
    *"Middlesex Community Living is a non-profit organization and registered charity serving adults
    with developmental disabilities in **Strathroy and the northern and western areas of Middlesex
    County**."* **Both sides quoted, and the org's own words are much broader** — "northern and
    western Middlesex" reaches **North Middlesex, Lucan Biddulph, Adelaide-Metcalfe, Middlesex
    Centre and Southwest Middlesex**, not just Strathroy-Caradoc. Shipping the record's one-word
    catchment would tell a Parkhill or Ailsa Craig family they are out of area when the agency says
    they are not.
  - ⚠⚠ **A ROUTE CORRECTION.** Register row: *"**How to apply:** call."* Healthline record:
    *"Application: **Call Developmental Services Ontario (DSO) South West Region at
    1-855-437-6797**."* **Calling the agency is not the route** — it is DSO, as with every other DS
    agency in this batch. The row as written sends families to the wrong number.
  - ⚠ **A FEE-FOR-SERVICE STREAM EXISTS**, against the row's *"cost: not published"*: the site's own
    "I'm looking for" menu offers **"Purchase Services & Programs"** alongside "Support Services".
    So there is a purchasable tier and it is not priced. Name the gap.
  - ⚠ **A HOST FAMILY PROGRAM**, from the site's *"Become a **Host Family Partner**"* — the same
    room-and-board alternate-living model Quad County runs. Not in the row.
  - ⚠ **Funding model, first-party:** *"funded by the **Ministry of Children Community and Social
    Services, membership fees and fundraising events**."* Membership matters — the site also offers
    *"Become a Member"*, and in other areas a membership requirement has turned out to gate a
    benefit.
  - Confirmed unchanged: the service list — *"caregiver respite, employment assistance,
    person-directed planning, residential supports, social and recreational activities"* — and that
    it is an **independent local charity, not a branch of Community Living London.** The distinct
    charity number proves it.
- **Catchment, per municipality:** ⚠ **Answer it from the agency, not the index.**
  - **Strathroy-Caradoc:** yes — office at 82 Front St W.
  - **North Middlesex, Lucan Biddulph, Adelaide-Metcalfe, Middlesex Centre:** **"northern … areas of
    Middlesex County"** — inside the agency's own stated area.
  - **Southwest Middlesex, Newbury:** **"western areas"** on the agency's wording — but this is the
    corner **Quad County** (L045/L168) explicitly names, so the practical answer for Wardsville,
    Glencoe and Newbury is likely Quad County. **Both agencies overlap here and neither says so.**
  - **Thames Centre (Dorchester):** **east** of Strathroy — **not covered by "northern and western"**,
    and not named by either agency. **A genuine gap for Dorchester in the DS layer**, and worth
    flagging.
  - **City of London family: NO.** London's association is **Community Living London** (L156), a
    separate charity with a separate number. ⚠ **Do not merge the two Community Livings**; the names
    invite it and the charity registrations (10804 0791 RR0001 vs 10808 7222 RR0001) forbid it.
- **Dated facts:** record last completely updated **22 January 2026**; site footer **© 2026**. Both
  past, both current. No forward-dated fact.

---

### L056 ⚠ "Medical and equipment detail worth carrying (Admissions & Care page, VERBATIM)"
- **VERDICT:** SHIP-WITH-CORRECTION — **and this is FOUR ROWS, not one.** The register row's
  `rationale` field concatenates **Strathmere Lodge · VON Accessible Transportation · County Connect
  (Voyago/Blaise) · Middlesex Family Connections**, each with its own confidence note. Split before
  merging.
- **Six tests:** applied to the two that carry real weight.
  - **(A) VON Accessible Transportation Program (Middlesex-Elgin) — ⚠ the most valuable thing in
    this row and it is buried in the `rationale` field.**
    1. *Entity* — **Victorian Order of Nurses (VON) Canada — Middlesex-Elgin**, charity
       **Registration # 13750 8057 RR0001**, publicised by the **County of Middlesex** (upper-tier
       municipality). Registry identifier + governmental publisher. PASS.
    2. *URLs* — ⚠ **I RE-FETCHED THE SOURCE PDF AND VERIFIED EVERY QUOTED TERM.**
       `https://www.middlesex.ca/sites/default/files/2024-05/Accessible%20TRANS%20Middlesex%20Letter.pdf`
       → **200, 239,922 B, `application/pdf`, 2 pages**, extracted with `pypdf`. **All twelve
       load-bearing strings present: `$6.30`, `$0.60`, `$15.00`, `48 hours`, `24 hours`,
       `anaesthetic`, `3 stops`, `five (5)`, `519-245-3170`, `274 Head`, `Invoices`, `never to
       lift`.** Reached via `middlesex.ca/node/1435`, a 302. ⚠ **It is an unlabelled `/node/` link
       on a Long-Term Care page** — no sweep keyed to service names would find it. PASS.
    3. *Catchment* — **274 Head Street N., Strathroy, ON N7G 4L7 — inside the eight** — *"Serves
       Middlesex and Elgin."* PASS.
    4. *In-population* — **accessible, door-to-door transport**, which is precisely what L040
       (Meals on Wheels London) refuses to provide. PASS.
    5. *Contact* — *"Call the VON office at **(519) 245-3170** or Toll Free at **1-800-265-7058**
       and **ask for Accessible Transportation**."* Coordinator **Liz Dupuis**, ext 248. The label
       (*"and ask for Accessible Transportation"*) is part of the instruction — store it. PASS.
    6. *Current operation* — file path **2024-05**, still linked from a County page updated
       **August 2026**. **Medium currency — the fees should be re-verified with VON**, and I am not
       upgrading that. PASS-with-caveat.
  - **(B) Strathmere Lodge (County of Middlesex long-term care)** — six County pages LOADED-OK per
    the finder; **family newsletters published monthly through August 2026** and a **CQI report
    2025-2026** are strong, dated, first-party currency. PASS.
- **What moved:** the register row kept the *medical detail* and dropped the *transport programme*,
  which is the inverse of the value order.
  - ⚠⚠ **THE ANAESTHETIC RULE — carry it verbatim, because it silently cancels rides:** *"If a
    client is attending an appointment where an anaesthetic is being used the client **MUST have a
    caregiver present during the ride. A ride request will not be accepted unless this is
    confirmed.** If VON is not notified of this and the ride does take place the driver will notify
    the office immediately and **the client will be responsible to arrange their own transportation
    home**."* Compare L040, which simply refuses post-anaesthetic rides. **Two transport services,
    two different rules, and a family needs to know which applies.**
  - ⚠ **FEES, verbatim and precise:** *"**Under 10 kilometres round trip: $6.30 flat rate. Above 10
    kilometres round trip: $0.60 per kilometre. Mileage starts at 274 Head St. N, Strathroy.**"*
    Waiting: *"no charge for the first hour that a Driver is waiting … the cost will be **$15.00 per
    hour or $7.50 per half hour**."* Parking is the client's. **Long appointments:** *"if the
    duration of the appointment is greater than **five (5) hours** from the time of pick up to drop
    off, the client is billed for a **four-way ride**."*
  - ⚠ **BILLING BY INVOICE — a real accessibility feature:** *"**Invoices are sent by mail each
    month. There is no need to bring along money for payment on the day of the ride** except for the
    cost of parking."* No money changes hands at the door.
  - ⚠ **BOOKING RULES:** *"All clients must be **registered** and provide **48 hours minimum (or two
    business days)** to request a drive."* *"Requests for rides must be made with the VON office
    **and not with the drivers**."* Max **3 stops** per ride. **Cancellation:** *"a minimum of **24
    hours** notice … If a ride is not cancelled and a VON driver arrives … the client **will be
    billed for the mileage incurred**."*
  - ⚠ **A CAPABILITY LIMIT:** *"**Staff are instructed never to lift or move a client.**"*
  - ⚠ **AND THE SCOPE IS WIDER THAN "MEDICAL":** *"Do you place priority on medical appointments?
    **Yes. However, we also accommodate ride requests for shopping, errands and social outings.**"*
  - ⚠ **STRATHMERE — the clause to surface, verbatim:** *"**Dental care is not provided and is the
    responsibility of the resident.** Our staff will assist with making dental appointments and
    provide **transportation within Strathroy**."* Dental is out of pocket and the transport help
    stops at the town line. Also: *"Each resident will be assigned a physician; however, **residents
    may continue with their own physician with their agreement**"*, RN/RPN on duty 24 hours,
    *"**Most medications are provided without charge under the Ontario Drug Benefit Plan**"*, and
    *"**Our staff will help arrange for custom wheelchairs and other mobility devices, dentures,
    glasses, and hearing aids.**"* Five 32-bed home areas (Hickory Woods, Arbour Glen, Parkview
    Place, Bear Creek, Sydenham Meadows); a **Residents' Council** and a published **Family Council
    brochure**.
  - ⚠ **A VERIFIED ABSENCE ATTACHED TO THIS CLUSTER, and it is method-solid:** the finder tested for
    a County adult day programme five ways — a 1,568-URL sitemap grep, an `adult day` grep across
    every fetched page, the six-page Long-Term Care tree read in full, the County's own **Community
    Supports directory** read in full, and a 2,460-file media-store filename scan — all zero.
    **Verdict: the County runs no adult day programme; respite in Middlesex is a Strathmere
    short-stay bed at $44.38/day, or nothing County-run.** That is an absence at the right grain,
    with the method named, and it is exactly what the brief asks for. ⚠ **It is also NOT the whole
    picture and the row must say so** — **Diversified Dynamic Care in Arva (L141)** runs a private
    adult day programme inside Middlesex Centre. *"No County-run adult day programme"* and *"no
    adult day programme"* are different findings.
  - ⚠ **A second accessibility defect worth logging:** the **Dental Hygiene Services** notice beside
    the VON PDF (`/sites/default/files/2024-05/RDH.pdf`) is **image-only with zero extractable
    text.** Content unknown. Two image-only PDFs on one County page is a pattern.
- **Catchment, per municipality:**
  - **VON Accessible Transportation — all eight Middlesex municipalities plus Elgin:** yes, and
    **mileage is measured from Strathroy**, so the cost rises with distance from the county's
    centre. Newbury (~40 km round trip) pays roughly **$24** where a Strathroy resident pays
    **$6.30**. That is a real per-municipality difference and it should be in the answer.
  - **VON — City of London family: NOT SERVED** by this programme (Middlesex and Elgin). Their
    equivalents are London Transit's specialized service and L040, and L040 excludes wheelchairs.
  - **Strathmere Lodge — County of Middlesex long-term care**, in Strathroy. Open to the county;
    **its dental-appointment transport is "within Strathroy" only**, which is a fact about the town,
    not the county.
- **Dated facts:** the VON PDF's own path is **2024-05** — over two years old and still the linked
  document. **Print the fees with their date** (*"as published by the County in May 2024"*) rather
  than as current, and log a phone question to 519-245-3170. Strathmere newsletters run **monthly
  through August 2026** — i.e. current as of this month.

---

### L123 Middlesex Supports Program — County of Middlesex
- **VERDICT:** SHIP-WITH-CORRECTION — as **routing knowledge**, not as a disability benefit row.
- **Six tests:**
  1. *Entity* — County of Middlesex and the Municipality of Strathroy-Caradoc, evidenced by a
     **staff report (CS-2026-40), a signed funding agreement and a by-law (No. 55-26)** in the
     municipality's own eSCRIBE repository. Primary governmental sources. PASS.
  2. *URLs* — ⚠ **RE-PROBED: `pub-strathroy-caradoc.escribemeetings.com/FileStream.ashx?
     DocumentId=33951` → 200, 231,940 B, `application/pdf`** — the funding agreement resolves
     exactly as recorded. PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — ⚠ **FAILS ON ITS OWN WORDS, and the finder said so plainly.** The agreement
     says *"eligible **low-income** individuals and families in accordance with the Program
     Guidelines established by the County"*; the council report says *"supporting families
     **experiencing financial difficulties** by helping offset registration fees."* **There is no
     disability hook in the instrument.** Under the project's disability-relevance inclusion rule
     that makes it **routing knowledge, not a row on its own** — but it is the mechanism behind the
     recreation subsidy a disabled child's family will actually use, so it must be described
     correctly rather than dropped. **CONDITIONAL PASS as routing.**
  5. *Contact* — **County: Joe Winser, Director, Human Services, County of Middlesex, 399 Ridout
     Street North, London ON N6A 2P1, jwinser@middlesex.ca. Municipality: Paul Lattimore, Manager
     of Community and Culture, Strathroy-Caradoc, 52 Frank Street, Strathroy ON N7G 2R4,
     plattimore@strathroy-caradoc.ca.** ⚠ **Read the label: these are the agreement's SIGNATORIES,
     not a family-facing intake.** A parent should be routed to **Strathroy-Caradoc Recreation,
     519-245-1105 / recreation@strathroy-caradoc.ca**, whose own site carries a **"Subsidy
     Program(s)"** page — I saw that item in the live recreation navigation today. **Do not publish
     a director's mailbox as an application route.** PASS after correction.
  6. *Current operation* — a **2026-06-15** council meeting and a by-law of the same year. PASS.
- **What moved:**
  - ⚠ **THE EMAIL-OBFUSCATION FACT IS A GENERAL RULE FOR THIS AREA, not a footnote:**
    **`middlesex.ca` ROT13-obfuscates every email address on its web pages; the council PDFs do
    not.** That is why the agreement is the source for these addresses, and it is the same class of
    trap as Quad County's and CEC's `[email protected]` placeholders. **Three Middlesex-area bodies,
    three different email-obfuscation schemes** — worth carrying as a method note for the whole area.
  - ⚠ **THE FUND IS SMALL AND CAPPED, and the row should lead with that rather than with the
    schedule:** *"approved for funding **up to a maximum of TEN THOUSAND DOLLARS ($10,000.00)**"*
    for one municipality for one year. Split into **five equal instalments of $2,000**, each
    released against a **quarterly report** — *"$2,000 on execution; $2,000 on the first quarterly
    report **due June 30, 2026**; $2,000 on the second **due September 30, 2026**; $2,000 on the
    third **due December 31, 2026**; $2,000 on the final **due March 31, 2027**."* ⚠ **Those are the
    SERVICE PROVIDER'S reporting deadlines, not a family's application deadlines**, and the row must
    not let them read as such.
  - ⚠ **THE PROGRAM GUIDELINES ARE THE MISSING DOCUMENT.** *"in accordance with the **Program
    Guidelines established by the County**"* — referenced but not attached, and **not published
    anywhere I could reach.** If a disability stream exists it is in there. **Named gap; a phone
    question for the County's Human Services, 519-434-7321.**
  - ⚠ **THE COUNTY-WIDE-BY-DESIGN POINT MATTERS AND THE FINDER FLAGGED IT CORRECTLY:** at least two
    lower tiers are service providers (Strathroy-Caradoc under this agreement; Southwest Middlesex
    runs a *"Can I Play, Too?"*), and **the County's programme is county-wide by design — the other
    six should be TESTED against it rather than recorded as having nothing.** I did not test them
    and I am flagging that as unfinished, not as an absence.
- **Catchment, per municipality:** ⚠ **This is a two-tier instrument and the two tiers do different
  things.**
  - **County of Middlesex:** funds and sets the guidelines (upper tier).
  - **Strathroy-Caradoc:** **delivers**, under By-law No. 55-26 and this agreement. A Strathroy
    family applies to their own municipality.
  - **Southwest Middlesex:** delivers, under its own *"Can I Play, Too?"*.
  - **The other six** (Middlesex Centre, Thames Centre, North Middlesex, **Lucan Biddulph**,
    Adelaide-Metcalfe, Newbury): **unknown — untested.** ⚠ **Lucan Biddulph matters most**, because
    L021 in this batch shows a $200/week camp with **no published subsidy of any kind**; if Lucan
    Biddulph is not a Middlesex Supports provider, a Lucan family has no fee help at all.
  - **City of London family: NO.** London is a single tier with its **own** recreation fee assistance
    (L098, $300/person/12 months, ODSP auto-qualifying). **Different programme, different terms,
    different counter.** Never route a London family here or a county family to L098.
- **Dated facts:** ⚠ **Today is 2026-08-22 and TWO of the four reporting deadlines have not yet
  fallen** — 30 September 2026, 31 December 2026 and 31 March 2027 are all future; only 30 June 2026
  is past. Phrase the schedule as *"instalments run to 31 March 2027"*, never as a completed
  programme. **The funding agreement therefore runs into the 2027 fiscal year and is live.**

---

### L029 Municipal day camps — Strathroy-Caradoc
- **VERDICT:** SHIP-WITH-CORRECTION — **ships as a NEGATIVE finding, which is its whole value.**
- **Six tests:**
  1. *Entity* — Municipality of Strathroy-Caradoc, municipal corporation. PASS.
  2. *URLs* — `/recreation-community-culture/recreation-day-camps-and-aquatics/day-camps/`
     **200, 81,996 B**; registration portal `app.univerusrec.com/strathroycaradocpub`. PASS.
  3. *Catchment* — see below. PASS.
  4. *In-population* — ⚠ **A PUBLISHED REFUSAL, re-read verbatim on the live page today:**
     *"**Prerequisites: Must be toilet trained. Special needs must be shared with program
     administrator prior to registration. Our camps are not able to provide one to one care and all
     special needs accommodations must be pre-planned to support the camper and the staff team.**"*
     PASS **as an exclusion**, which is exactly what a caregiver needs before registering.
  5. *Contact* — ⚠ **the row has none and the page has two, with different labels:**
     **Community Services, Recreation — 52 Frank Street, Strathroy ON N7G 2R4, 519-245-1105,
     recreation@strathroy-caradoc.ca** (the programme desk) and the municipality's general
     **519-245-1070, fax 519-245-6353**. The programme desk is the one to publish. PASS after
     correction.
  6. *Current operation* — the **Summer 2026** themes for weeks 1–10 are live, and the site carries
     a dated banner (*"Property Tax Payment Reminder (Due Aug 31)"*). PASS.
- **What moved:**
  - ⚠ **A PLACEMENT CAVEAT ON THE REFUSAL, and I am recording it because it changes how firmly we
    can state it.** On the live page the **Prerequisites block sits under the "PA Day and March
    Break Camps" heading**, after that section's description — **not under "Summer Day Camps"**. The
    finder presented it as governing the camps generally. It probably does (it is the only
    prerequisites block on the page) but **the layout does not put it beyond doubt for summer
    camps.** Ship it as *"the municipality publishes, under its PA-Day and March-Break camps, that
    its camps cannot provide one-to-one care"* — accurate either way — and log a phone question to
    519-245-1105 for the summer programme.
  - ⚠ **THERE IS A SUBSIDY PAGE AND THE ROW SAYS THERE ISN'T.** The finder's note reads *"the 'Can I
    Play, Too?' subsidy above is the fee route; there is **no separate camp subsidy** published."*
    True as far as it goes — but **the live recreation navigation carries a top-level "Subsidy
    Program(s)" item** under *Recreation, Day Camps and Aquatics*, alongside Registration, Day
    Camps, Recreation Programs and Registration FAQ. **The fee route is signposted from the camps
    tree itself**, and this is also the delivery arm of the County's **Middlesex Supports Program**
    (L123). Point the family at it.
  - ⚠ **CANCELLATION IS ITS OWN POLICY:** *"**Need to Cancel For Any Reason?** Visit our Cancellation
    Policies webpage"* — a separate page, and refunds are a live question for a family whose child
    may not cope.
  - ⚠ Added, first-party, and useful: *"Certain times of year may include **swimming and skating**
    during camps, when available. **You will be notified by email prior to camp.**"* And the kit
    list — *"Indoor and outdoor shoes, Lunch and water bottle, Extra clothes encouraged, Sunscreen,
    **Medications if needed**."* The medication line implies medication administration is
    contemplated, which sits oddly beside "cannot provide one to one care"; worth the phone question.
  - Confirmed unchanged and verbatim: the age bands (Summer Jr. **4–7** Aquatic / **6–8** other;
    Sr. **8–12** Aquatic / **9–14** other; PA Day and March Break **4–12**), **After Care 4:30–6:00
    pm at $7/camper**, drop-off from **7:00 am**, pick-up **4:00–4:30 pm**, and the ten 2026 themes.
  - ⚠ **The accessibility surface beside it, worth its own row:** *"**Accessible formats and
    communication supports are available upon request**"*; complaints to
    **accessibility@strathroy-caradoc.ca**, Legal & Legislative Services, with a published service
    standard — *"A response to your feedback will be provided **within five (5) business days** of
    receipt"*; and the municipality is **party to the Middlesex County Joint Accessibility Plan
    2022-2027**, which I independently confirmed today on the County's own accessibility page
    (see L122). **Two-sided corroboration of the joint plan.**
- **Catchment, per municipality:**
  - **Strathroy-Caradoc:** yes — *"at various locations throughout the **Municipality**."*
  - **The other seven Middlesex municipalities and the City of London:** **no residency rule is
    published** for the camps themselves. Do not write "residents only."
  - ⚠ **The per-municipality contrast is the finding, and it needs both rows to see it:**
    **Strathroy-Caradoc publishes a refusal of 1:1 care. Lucan Biddulph (L021) publishes nothing
    either way. The City of London (L004) publishes three inclusion-support options including one
    the City pays for.** Three neighbouring municipalities, three completely different answers, and
    a family moving 20 km changes their child's summer. **That comparison is worth more than any of
    the three rows on its own.**
- **Dated facts:** the 2026 summer season's ten weeks are live and **weeks 9 and 10 have not
  finished** (today is 2026-08-22). The site banner *"Property Tax Payment Reminder (Due **Aug
  31**)"* is a future date — transient, do not carry it.

---

### L064 LEADS Employment Services — Strathroy office
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — `leadsservices.com` first-party plus a southwesthealthline record. Two backends.
     ⚠ **I re-ran the dedup check because `grep -i leads` returns 3 and 4 hits in our CSVs: every
     one is the English word "leads" inside other areas' prose** (`loc_ctn_simcoe_york`,
     `prog_goodwill_pathways`, etc.). **LEADS Employment Services is genuinely NEW** — the finder's
     "0 grep hits" is right and the raw count is a false alarm. PASS.
  2. *URLs* — ⚠ **THE REGISTER ROW HAS NO `urls` FIELD AT ALL**, and two obvious paths are dead:
     `https://www.leadsservices.com/` **200, 18,860 B**; `/about-us/` **200, 26,273 B** (301s to
     `/about-us`); but **`/contact` → 404 (13,332 B)** and **`/locations/` → 404 (13,361 B)**.
     **Store the root and `/about-us`; do not store a contact or locations path.** PASS after
     correction.
  3. *Catchment* — ⚠ **CORRECTED AND WIDENED.** See below.
  4. *In-population* — **first-party and unambiguous:** *"LEADS Employment Services is a **not for
     profit** employment and skills development agency. **Since 1986**, we have been providing
     specialized and customized services for **people with disabilities and/or employment-related
     barriers** throughout Southwestern Ontario."* PASS.
  5. *Contact* — toll-free **1-866-95-LEADS (1-866-955-3237)** ⚠ **the vanity form is published and
     the row does not carry it — a caller reading "1-866-955-3237" and a caller reading
     "1-866-95-LEADS" need to know they are the same number.** Email renders as `info2 [at]
     leadsservices.com` → **info2@leadsservices.com** (the finder decoded it correctly; do not store
     the obfuscated string). Fax **519-245-5065**. ⚠ The Strathroy street detail in the row —
     *"(Frank St and Front St W)"* — is an **intersection from the healthline record, not an
     address**, and I could not confirm a street number from the agency's own site. Ship the
     intersection labelled as such, or omit it. PASS with caveats.
  6. *Current operation* — footer **"© 2026"**; a live event dated **"SAVE THE DATE: August 15,
     2026"** (Pawlooza); *"London inc Magazine (**BEST OF LONDON 2026 Edition**)"*; and the record
     *"last completely updated **November 6, 2025**."* PASS.
- **What moved:**
  - ⚠ **FRENCH-LANGUAGE SERVICE, published and not in the row:** *"**Si vous souhaitez être servi en
    français, veuillez composer le numéro indiqué ci-dessus.**"* French service on the same
    toll-free line.
  - ⚠ **THE EXCLUSION THE FINDER CAUGHT IS REAL AND SHOULD LEAD:** *"People **15 years and older**
    with disabilities or employment-related barriers, of legal working age and **not attending full
    time school or training**; must be resident of Ontario and eligible to work in Canada."*
    **A 17-year-old still in secondary school does not qualify** — which is precisely the age at
    which a family starts transition planning. Pair it with the school-based transition routes
    rather than leaving it as a dead end.
  - ⚠ **SCALE, first-party and dated:** *"**30,000+** Hired since 1986 · **3500+** Hired since March
    15, 2020 · **600+** Youth volunteer placements since March 15, 2020."* There **is** a youth
    volunteer stream, which sits interestingly against the not-in-full-time-school exclusion.
  - ⚠ **Application route:** *"Call for appointment"*, hours *"**By appointment**"* — i.e. **no
    walk-in**, and the row should say so. **Wheelchair Accessible** per the record.
  - ⚠ Employer-side detail on the live site (*"Interested in a Job at Home Depot?"*, "Post a Job",
    workshops) indicates active placement partnerships — context, not a row fact.
- **Catchment, per municipality:** ⚠ **The row is titled "Strathroy office" and the agency is far
  bigger than that.**
  - **All eight Middlesex municipalities:** yes — the Strathroy office is inside the county, and the
    agency serves *"throughout **Southwestern Ontario**."*
  - **City of London family:** **yes** — same sentence, and LEADS is a London-headquartered agency.
    ⚠ **This is the important correction against L175 (CEC), which is Middlesex-County-only with no
    London site.** For a London jobseeker with a disability, **LEADS is a door and CEC is not.**
    Ship the pair together.
  - ⚠ No county/city divergence in the service; the divergence is in **which office you walk into**,
    and hours are by appointment either way.
- **Dated facts:** the record is *"last completely updated **6 November 2025**"* — **nine months
  old**, and the row's *"Confidence HIGH"* should be qualified accordingly. The Pawlooza date
  (**15 August 2026**) is now **past** — do not carry it. *"Since 1986"* is open-ended and safe.

---

### L196 ⚠ Middlesex County property-tax assistance — By-law 5576 (Municipal Act s.319)
- **VERDICT:** SHIP-THIN — ⚠ **and the row's own confidence caveat must survive to Layer 1 verbatim.**
- **Six tests:**
  1. *Entity* — the County of Middlesex, acting under **Municipal Act, 2001 s.319**, evidenced by a
     **County Council staff report dated 2026-02-10** reached through the eSCRIBE calendar API.
     Primary governmental source. PASS.
  2. *URLs* — ⚠ **the register row has NO `urls` field**, only a `modality` note naming the eSCRIBE
     route (`pub-middlesexcounty` → County Council 2026-02-10 → agenda item 5.a.3). **The staff
     report's own FileStream URL is not recorded and must be, or the row is unciteable.** ⚠ **And
     By-law 5576's text is published nowhere the finder could reach — I did not find it either.**
     FAIL on citability as carried; fixable by recording the report URL.
  3. *Catchment* — the eight Middlesex lower tiers. See below. PASS.
  4. *In-population* — **explicit and strong:** *"If your property is assessed at **$150,000 or
     less** and you receive either the **Guaranteed Income Supplement** for seniors or **if you have
     a disability, and you receive support through the Ontario Disability Support Program**, you may
     be eligible for property tax assistance. Please contact the municipal office for information."*
     A named ODSP hook on a property-tax instrument. PASS.
  5. *Contact* — *"contact your **local** municipal office (not the County), naming By-law 5576."*
     ⚠ **That is a routing instruction, not a contact** — the row names no phone number for any of
     the eight. **Thin.** PASS only as routing.
  6. *Current operation* — a County Council report dated **2026-02-10** citing the by-law as
     operative. PASS.
- **What moved:**
  - ⚠ **THE FINDER'S OWN CAVEAT IS THE MOST IMPORTANT SENTENCE ON THE ROW AND IT MUST NOT BE
    DROPPED IN THE MERGE:** *"**Confidence that these terms are the COUNTY's terms rather than
    Middlesex Centre's own: MEDIUM.** By-law 5576's text is not published anywhere I could reach.
    The terms are consistent with a County instrument administered locally, and s.319 attaches to
    the upper tier — but I did not read the by-law, and **I am not asserting the $150,000 figure
    binds the other seven.**"* That is exactly right, and a Layer 1 row that prints "$150,000"
    flatly for all eight municipalities would be asserting something no source supports. **Ship the
    $150,000 threshold attributed to the municipality whose page it came from, with the by-law
    number as the thing to ask about.**
  - ⚠ **THE HEADLINE — and it is a genuine structural correction:** *"**IT IS A COUNTY BY-LAW**,
    which flips the practical answer for seven municipalities."* If the instrument is the County's,
    then a resident of any of the eight can ask about it, and the natural assumption (that each
    lower tier has its own scheme or none) is wrong. **s.319 attaches to the upper tier** — that
    reasoning is sound and it is why the row matters.
  - ⚠ **A DEFERRAL IS A DEBT.** Municipal Act s.319 relief is typically a **deferral of the tax
    increase**, not a forgiveness — the Waterloo wave measured exactly this class of trap (*"a tax
    deferral … becomes a debt payable the moment you stop receiving ODSP"*). **The report's wording
    here says "property tax assistance" without specifying.** **Do not describe this as money the
    family keeps until the by-law is read.** Named gap; this is the single most consequential thing
    to settle before the row is answered from.
  - ⚠ **NEXT STEP, concrete:** request By-law 5576 from the County Clerk (Legislative Services,
    519-434-7321) or via the County's eSCRIBE by-law repository. One document settles the threshold,
    the eight-municipality scope, and the deferral-vs-grant question.
- **Catchment, per municipality:**
  - **The eight Middlesex lower tiers:** the row's claim, and the s.319 reasoning supports it — but
    **only Middlesex Centre's wording is evidenced.** State it as *"the County enacted By-law 5576
    under s.319; the published terms come from one municipality's page and the other seven should be
    asked directly."*
  - **City of London family: NO — explicitly.** *"**NOT the City of London** — London is a single
    tier with its own s.319 programme, and **the two have different terms**."* A London resident
    naming By-law 5576 at a City counter will get nowhere. ⚠ **This is a clean example of the
    addendum's rule 1: an answer true in the county and false in the city.**
- **Dated facts:** the report is dated **10 February 2026** — past, and it cites the by-law as
  **operative now**. Phrase as *"a County Council report of February 2026 describes By-law 5576 as
  in force"*, not as an enactment date.

---

### L057 Community Services Coordination Network (CSCN)
- **VERDICT:** SHIP-WITH-CORRECTION — ⚠ **this is the most under-populated important row in the
  batch: three MCCSS mandates, and the register row has a catchment field and a URL list.**
- **Six tests:**
  1. *Entity* — an MCCSS transfer-payment agency holding the **DSO South West Region** designation,
     the **Passport** agency role and **Children's Services** coordination. Named independently by
     **Vanier's lead-agency page** (verified today) and by **RSA's FAQ** as the access point. Three
     witnesses. PASS.
  2. *URLs* — `/contact` **200, 755,710 B** · `/passport-program-1` **200, 712,019 B** ·
     `/children-s-services` **200, 733,034 B** · `/developmental-services-ontario-1` **200,
     734,755 B**. ⚠ **A method note: these are Wix pages whose text extracts to ~1.5–3 KB from a
     ~750 KB payload** — a size check says "rich page", a text check says "nearly empty". Read the
     content, not the bytes. ⚠ **And the two-domain fact, re-confirmed today:
     `cscn.on.ca/en/passport-program/` returns 200 but redirects to `https://www.cscn.ca/` — the
     ROOT, not the Passport page.** Store `cscn.ca` URLs and the `cscn.on.ca` email. PASS.
  3. *Catchment* — ⚠ **CORRECTED: there are TWO catchments, not one.** See below.
  4. *In-population* — developmental disability (DSO/Passport, adults 18+) and children/youth with
     complex needs. PASS.
  5. *Contact* — ⚠⚠ **THE ROW HAS NO ADDRESS AND NO PHONE NUMBER, AND THERE ARE TWO NUMBERS AT ONE
     ADDRESS.** Verbatim from `/contact`:
     **Community Services Coordination Network — 171 Queens Avenue, Suite 750, London, Ontario N6A
     5J7 · Phone 519.438.4783 · Toll-free 1.877.480.2726**
     **Developmental Services Ontario – South West Region — 171 Queens Avenue, Suite 750, London,
     Ontario N6A 5J7 · Phone 519.963.1891 · Toll-free 1.855.437.6797**
     Plus, from `/children-s-services`: fax **519.673.1509**, toll-free fax **1-877-462-1509**,
     email **info@cscn.on.ca**. Hours *"Services available from **8:30 a.m. to 4:30 p.m. Monday to
     Friday**."* **Same suite, two mandates, two different numbers** — publishing one for the other
     is the "right building, wrong desk" defect. PASS after correction.
  6. *Current operation* — the finder's Wix `pages-sitemap.xml` **lastmod 2026-08-18** (four days
     before this pass) and a linked **"DSO 2025-2026 Year In Review"**, which I confirmed is on the
     live DSO page. PASS.
- **What moved:**
  - ⚠⚠ **SIX NAMED CHILDREN'S SERVICES PROGRAMMES, none of them in the row, and two are major:**
    **Residential Placement Advisory Committee** (*"Ensuring that children and youth in out-of-home
    care receive the quality of services and support they need"*) · **Access to Inpatient Services
    at CPRI** (*"Coordinates referrals for developmental disability inpatient services at CPRI"* —
    the other side of L061) · ⚠ **Complex Special Needs Funding** (*"Supports families of children
    and youth with complex special needs"*) · ⚠ **Future Ready** (*"Supporting youth with complex
    needs as they **transition to adulthood**"*) · **Fetal Alcohol Spectrum Disorder Services
    Coordination** (*"short term supports"*) · **Shared Solutions** (*"Facilitates cross-sector
    collaboration for complex service coordination needs"*). **Complex Special Needs Funding and
    Future Ready are exactly the two things a caregiver of a disabled teenager is looking for**, and
    neither appears anywhere in the register.
  - ⚠ **THE CHILDREN'S SERVICES ROLE, verbatim:** *"CSCN Children's Services connects children,
    youth, and families with complex needs to the programs, services, and supports that best meet
    their unique circumstances. Through **information, referrals, service coordination, and system
    navigation**, we help families access the resources they need."* And: *"For additional
    information please **call the CSCN London office to speak with a Children's Services Intake
    Worker**."*
  - ⚠ **A PRIVACY-DRIVEN CONTACT LIMITATION:** *"(We use a **dropdown box instead of a written
    message** so we can protect your privacy. Thank you for understanding)"* — **you cannot send
    CSCN a free-text enquiry through its website.** Phone or nothing.
  - ⚠ **Published resources not in the row:** *"Children's Rights Resource Poster (**EN**)"* and
    *"(**FR**)"*, plus *"Children's and Young Persons' Rights Resource Ontario"*, and a live
    *"**Developmental Services Ontario (DSO) Experience Survey**"*.
  - ⚠ **Three other DSO offices with their own numbers, none in Middlesex:** Owen Sound
    (**519-371-8428**), Stratford (**519-272-0500**), Windsor (**519-945-3797**). Confirms the
    finder's point that there is no county satellite — now with the evidence attached.
  - ⚠ **A small but real site-maintenance signal:** every CSCN page's `<title>` is the **unset Wix
    default — "Contact | Mysite", "Children's Services | Mysite", "Developmental Services Ontario |
    Mysite."** On the agency holding three MCCSS mandates for this area. Not a currency signal
    either way, but worth noting beside the 2026-08-18 sitemap date.
- **Catchment, per municipality:** ⚠ **TWO DIFFERENT CATCHMENTS UNDER ONE ROOF, and the row states
  only one.**
  - **CSCN Children's Services — verbatim:** *"Our Children's Services team offers services to the
    following areas: **Elgin County · Huron County · London-Middlesex · Oxford County · Perth
    County**."* Five areas.
  - **DSO South West Region — verbatim:** *"DSO South West Region includes **London/Middlesex,
    Windsor/Essex, Chatham/Kent, Sarnia/Lambton, Elgin, Oxford, Huron, Perth, Grey and Bruce
    Counties**."* Ten.
  - **City of London family:** yes, both mandates. **All eight Middlesex municipalities:** yes, both
    mandates — **"London-Middlesex" is treated as a single unit by both.**
  - ⚠ **AND THIS IS THE ROW'S SHARPEST POINT, which the register got right and should keep:**
    *"A Strathroy-Caradoc, Newbury or Parkhill family deals with the **SAME London office** as a
    London family. There is no county-tier alternative and no satellite."* **171 Queens Avenue,
    Suite 750, London** is the door for all nine — which, for a Newbury family 70 km away with no
    transit, is a real burden and should be said plainly rather than presented as convenient
    uniformity.
- **Dated facts:** sitemap lastmod **2026-08-18** — past. The **"DSO 2025-2026 Year In Review"**
  covers a **fiscal year that has ended**; phrase as *"the 2025-2026 year in review"*, and expect a
  2026-2027 edition — flag for the freshness pass.

---

### L122 MAAC — Middlesex Accessibility Advisory Committee
- **VERDICT:** SHIP-WITH-CORRECTION — ⚠ **and I found first-party corroboration the finder did not
  have, which turns a meeting-agenda inference into a stated fact.**
- **Six tests:**
  1. *Entity* — County of Middlesex, Legislative Services; an AODA-mandated municipal accessibility
     advisory committee. PASS.
  2. *URLs* — ⚠ **the register row cites only eSCRIBE FileStream document IDs, and I re-probed one:
     `pub-middlesexcounty.escribemeetings.com/FileStream.ashx?DocumentId=18659` → 200, **30,760,971
     bytes**, `application/pdf` (the finder recorded "291 pages" — consistent with a ~30 MB agenda
     package). Live.** ⚠ **But there is a far better URL and the row does not have it:
     `https://www.middlesex.ca/accessibility` → 200, 108,752 B — a stable, human-readable County
     page.** ⚠ **Note the trap beside it: `middlesex.ca/departments/legislative-services/
     accessibility` is a 404 carrying 90,500 bytes** — another body-is-not-a-status case on this
     domain, alongside `…/human-services/ontario-works` (a **404 at 90,475 bytes**). **On
     `middlesex.ca`, a 404 looks exactly like a page.** PASS after correction.
  3. *Catchment* — **the eight Middlesex lower tiers plus the County.** Now evidenced. See below.
  4. *In-population* — an accessibility **advisory and compliance** function, not a service. Real
     but structural. PASS as a routing/rights row.
  5. *Contact* — ⚠ **the row names five officials from three different municipalities and no way in
     for a family.** The usable routes are on the County page: the **Online Accessible Feedback
     Form**, or a **printable accessible feedback form** by mail/fax; County administration
     **399 Ridout Street North, London ON N6A 2P1, 519-434-7321, fax 519-434-0638.** PASS after
     correction.
  6. *Current operation* — an agenda dated **2026-07-28** (three weeks before this pass), plus the
     County page's run of **Joint Annual Accessibility Status Reports 2022, 2023, 2024 and 2025**.
     PASS, on better evidence than the row carries.
- **What moved:**
  - ⚠⚠ **THE "SINGLE COMMITTEE SERVING THE COUNTY AND ALL EIGHT LOWER TIERS" CLAIM IS NOW
    FIRST-PARTY.** The finder inferred it from meeting agendas. The County's own accessibility page
    states the instrument by name: **"Middlesex County and LMPs Joint Multi-Year Accessibility Plan
    2022-2027"** — *LMPs* being the lower-tier municipal partners — with **Joint Annual Accessibility
    Status Reports for 2022, 2023, 2024 and 2025** and **Middlesex County Accessibility Compliance
    Reports for 2023 and 2025**. ⚠ **And it is corroborated from the other side**: Strathroy-Caradoc's
    accessibility page describes itself as *"party to the **Middlesex County Joint Accessibility
    Plan 2022-2027**"*. **Upper tier and lower tier, same instrument, two sources.**
  - ⚠ **A POLICY-LAYER CORRECTION.** The register row's `catchment` field is not a catchment at all —
    it is three **agenda items** about **lower-tier** policies: *"Review of Updated Accessibility
    Policy **LS09**"* replacing **CP-A-3.1** (effective 9 May 2016, revised 9 January 2017);
    *"2026 Municipal Election Accessibility Plan"* from two different clerks; and *"Appendix A –
    **Southwest Middlesex** Accessibility Policy"*, updated **21 May 2026**. **The County's own
    instrument is a different document — "Legislative Policy 7.01 Corporate Accessibility Policy"**,
    named on its accessibility page. **Do not present LS09 as the County's policy.** Two tiers, two
    policies, and the row currently mixes them.
  - ⚠ **THE COUNTY'S OWN ACCESSIBILITY COMMITMENTS, verbatim and useful to a family:** *"**Allow
    people with disabilities to use their own personal assistive devices** to obtain, use or benefit
    from the services offered by the County"*; *"**Accommodate the accessibility needs** of people
    with disabilities to ensure they can obtain, use or benefit from the County's goods, services,
    programs and facilities"*; *"**Accessible formats and communication supports are available to
    the public upon request.**"*
  - ⚠ **A NOTICE-OF-DISRUPTION STANDARD with five required elements** — *"Type of Disruption · Reason
    for Disruption · Disruption Duration · Alternate Facilities/Services · Contact Information"* —
    and a **"Disaster Preparedness for those with Special Needs"** section. Neither is in the row.
  - ⚠ **The 2026 municipal election accessibility plans** appear twice in the agenda material, from
    two different lower-tier clerks — **an election is being run this year** and accessible-voting
    arrangements are live. Worth surfacing seasonally.
- **Catchment, per municipality:**
  - **All eight Middlesex lower tiers:** yes — the Joint Multi-Year Accessibility Plan is expressly
    County-and-LMPs, and MAAC is the single advisory committee for them.
  - ⚠ **But complaints and accommodation requests still go to the LOWER tier for lower-tier
    services.** Strathroy-Caradoc has its own **accessibility@strathroy-caradoc.ca** with a
    **five-business-day** response standard; Southwest Middlesex has its own policy. **A joint plan
    is not a joint counter.**
  - **City of London family: NO.** London is a single tier with its **own** Accessibility Advisory
    Committee function and its own office (**L006**, accessibility@london.ca, 519 661 2489 ext.
    2425) and its own **2022-2026** plan. **Two separate plans, two separate committees, two
    separate compliance reports.** Never route a Londoner to MAAC or a county resident to L006.
- **Dated facts:** ⚠ **The "Middlesex County and LMPs Joint Multi-Year Accessibility Plan 2022-2027"
  is CURRENT and runs into 2027** — today is 2026-08-22. Phrase as *"the current joint plan runs to
  2027"*, never as a lapsed document. (Contrast **London's 2022-2026 plan (L006), which is in its
  final year** — the two neighbouring plans expire a year apart, which is itself worth knowing.)
  Latest status report **2025**; latest County compliance report **2025**; agenda **28 July 2026**.

---

### L189 MCCSS West Region office — the ACSD / SSAH body
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — **Ontario. Ministry of Children, Community and Social Services – West Region.** The
     province itself. The record points at `ontario.ca/page/regional-offices-ministry-chil…` as the
     organisation's website — a governmental second witness. PASS.
  2. *URLs* — record **id 14064 (five digits, healthline family)** → **200, 63,020 B**. ⚠ **The
     register row has NO `urls` field** — the healthline URL is buried in `currency_evidence`.
     Record it properly. PASS after correction.
  3. *Catchment* — ⚠ **NOW STATED IN FULL, and the row does not have it.** See below.
  4. *In-population* — ⚠ **the record's service description is more explicit than the row:**
     *"Regional office of provincial ministry * **provides financial assistance to families with
     children who have disabilities** * information and referral for supports for children and
     youth."* PASS.
  5. *Contact* — **PO Box 5217, London N6A 5P9**; street **217 York St, Suite 203, London**
     (Wellington St and York St, London Central); **519-438-5111**; toll-free **1-800-265-4197**;
     ⚠ **TTY 519-907-0205** (the finder is right that this is not on the ministry's office finder —
     I confirm it appears only on the healthline record); fax 519-672-9510;
     **mcsinfo@mcys.gov.on.ca**. Hours **Mon–Fri 8:30am–5pm**. **Wheelchair Accessible.**
     ⚠ **The row's second mailbox, `acsdssah.london@ontario.ca`, is NOT on this record** — it must
     come from another source. Ship it flagged, or drop it; do not present two mailboxes as equally
     evidenced. PASS with correction.
  6. *Current operation* — the record is live and the office finder corroborates the main number.
     ⚠ **The record shows no "last completely updated" date in the block I read** — weaker currency
     than the row's flat *"Confidence: HIGH"*. PASS-with-caveat.
- **What moved:**
  - ⚠ **COST — the record says it outright and the row does not: "Fees: **Free**."** For a row whose
    whole subject is two funding programmes, "free to apply" is worth stating.
  - ⚠ **THE FULL SERVICE AREA, verbatim, and it is eleven areas not nine:** *"Area Served: **London,
    Middlesex, Elgin, Oxford, Grey, Bruce, Huron, Perth, Chatham-Kent, Sarnia-Lambton,
    Windsor-Essex**."* The row implies a London-Middlesex scope; the office runs the whole west.
  - ⚠ **LANGUAGES: "English * French"**, with *"Interpretation available upon request."* The row has
    the language pair but reads it as a cost field; it is a service fact.
  - ⚠ **Application route: "Call or visit website"** — the record's own words. The row gives no route
    at all.
  - Confirmed unchanged and verbatim: *"Services and Programs: **Assistance for Children with Severe
    Disabilities · Special Services at Home · Youth Justice Services**."* **This is the province's
    own statement that ACSD and SSAH for all nine of our municipalities are administered from
    217 York St, London** — which is the reason the row exists and it holds.
  - ⚠ **A naming caution for the merge:** the record's organisation name is *"Ontario. Ministry of
    **Children, Community and Social Services** - West Region"*. Our row says "MCCSS West Region
    office". Both fine, but a family searching "MCYS" (the old acronym, still in the
    `mcys.gov.on.ca` mailbox) should also match. Carry the alias.
- **Catchment, per municipality:** **all nine, uniformly — and this is the correct answer to give.**
  - **City of London family:** yes. **All eight Middlesex municipalities:** yes — *"London,
    Middlesex"* are named separately and first in the record's own list.
  - ⚠ **One office, one counter, for both tiers — and it is at 217 York St in downtown London.** A
    Newbury or Parkhill family applying for **ACSD or SSAH** deals with the same London address as a
    Londoner. That is genuine uniformity, and it is worth saying because most of this batch is not.
  - ⚠ **But note what this does NOT cover.** ACSD and SSAH are provincial. **Ontario Works,
    child-care subsidy, discretionary benefits and housing are the four services that DO split** —
    London for the city, the County of Middlesex for the eight. Do not let this row's uniformity
    bleed into those.
- **Dated facts:** none dated on the record block I read — **which is itself the finding.** Do not
  print a currency claim for this row; print the office details and the province as the source.

---

### L131 FSTV Passport Program Services — Family Service Thames Valley
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — `fstv.ca` first-party, footer **"Family Service Thames Valley - Charitable No.
     107376154RR0001"** — a CRA identifier, matching the finder's. PASS.
  2. *URLs* — ⚠ **URL CORRECTION, verified on the wire.** The finder's path
     `fstv.ca/programs/passport-program/` **200s but 301s to
     `https://fstv.ca/developmental-services/passport-program-services/`** — the live canonical
     path. **Store the destination, not the redirect.** Root `www.fstv.ca` → 200, 144,614 B → `fstv.ca`.
     PASS after correction.
  3. *Catchment* — ⚠ **NOT PUBLISHED ON THE PAGE.** See below.
  4. *In-population* — **verbatim:** *"Passport Program provides individualized funding to people
     **over the age of 18** with a **confirmed developmental disability** … It can be used to access
     community support and participation, **caregiver respite**, or to **hire a support worker**."*
     PASS.
  5. *Contact* — **500 South Street, Suite 2, London, ON N6B 1C3 · 519-433-0183 ·
     reception@fstv.ca**. ⚠ **Read the label: `reception@` is a switchboard mailbox, and FSTV's own
     page says referrals do not come to it** (below). PASS with correction.
  6. *Current operation* — ⚠ **WEAKER THAN THE ROW ADMITS, and the row has no currency field at
     all.** Footer **"© Copyright 2023"**, and the homepage's impact statistic is sourced to
     **"Annual Report 2022/2023"** — *"almost 28,500 hours of care provided to 2,764 clients in the
     last year"*, against a three-year-old report. **The latest dated first-party artifact on this
     site is from 2023.** The programme is plainly running (it is a designated Passport agency
     partner) but **currency is MEDIUM and must be labelled**. PASS-with-caveat.
- **What moved:**
  - ⚠⚠ **YOU CANNOT COME TO FSTV DIRECTLY, AND THE ROW DOES NOT SAY SO.** The page splits its own
    route in two, verbatim: *"**I currently have passport funding**"* → *"If you currently have
    Passport funding and are looking for coordination support, please contact **Community Services
    Coordination Network (CSCN) at 1-877-480-2726**. **We receive referrals through CSCN.**"*; and
    *"**I do not have passport funding yet**"* → *"Contact **Developmental Services Ontario** to
    apply for adult developmental services, including Passport."* **FSTV is a service provider you
    are referred to, not a door you knock on.** Phoning 519-433-0183 for Passport coordination will
    be redirected.
  - ⚠ **A NUMBER-LABEL FLAG worth carrying.** The number FSTV publishes for CSCN is
    **1-877-480-2726**, which — per CSCN's own contact page, verified today — is **CSCN's general /
    Children's Services toll-free line**, not the **DSO South West Region** line
    (**1-855-437-6797**) that governs adult developmental services. **Both reach CSCN at 171 Queens
    Avenue, Suite 750**, so the caller will not be lost, but the row should carry both numbers with
    their labels rather than reproducing a partner's possibly-mislabelled link.
  - ⚠ **THE DEAD-END LINK IS REAL AND I REPRODUCED IT TODAY.** FSTV's page offers *"**Visit CSCN**"*
    → `https://cscn.on.ca/en/passport-program/`. That URL returns **200 and redirects to
    `https://www.cscn.ca/` — the home page, not the Passport page.** The working page is
    `https://www.cscn.ca/passport-program-1` (200, 712,019 B). **CSCN has two domains and the older
    one collapses deep links to the root** — so a family clicking a partner's link lands somewhere
    that looks right and isn't. **Carry this as an alias/routing fact.**
  - ⚠ **THE ADMINISTRATION-FEE GAP IS CONFIRMED, not closed.** The page publishes **no
    administration fee** for Passport transfer-payment management — the same gap as Hutton House and
    Alice Saddy. Since the fee is deducted from a family's Passport allocation, this is money and it
    is invisible. **Phone question for 519-433-0183; log to the phone ledger.**
  - ⚠ **WHAT FSTV ACTUALLY DOES, verbatim and unchanged:** *"Family Service Thames Valley can help
    families **manage their Passport funding** through **coordination of supports, hiring and
    supervising support staff and managing the Passport funding** according to the Ministry of
    Community and Social Services guidelines."* ⚠ *"Ministry of **Community and Social Services**"*
    is the **pre-2018 ministry name** — a small staleness marker on the same page as the © 2023
    footer.
  - ⚠ **FSTV is bigger than this row:** the site's own service tree is **Counselling** (including
    *Single Session Counselling*, *Group Counselling*, *Employer Funded*, *Mental Health First Aid
    Training*) and **Developmental Services** (*Passport Program Services · Family Services ·
    Individual Services*). **"Family Services" and "Individual Services" under Developmental
    Services are two more candidates not in the register.**
- **Catchment, per municipality:** ⚠ **The page states none — and the name is not evidence.**
  - **City of London family:** yes in practice — the office is at 500 South Street, London, and
    Passport coordination is provided to CSCN-referred clients.
  - **All eight Middlesex municipalities:** ⚠ **unstated on the page.** The organisation's name is
    *"Thames Valley"*, which is the London-Middlesex label (the same shorthand ESWO uses in L100),
    and the referring body (CSCN) covers all nine — so a county family is very probably served.
    **But the source does not say it, and per L174's lesson in this same batch (New Frontiers
    "London Middlesex" serving London only) a name is not a catchment.** Record as unstated, with
    the CSCN referral route as the reliable part.
  - ⚠ The practical answer for both is identical anyway: **it starts at CSCN, not at FSTV.**
- **Dated facts:** *"Annual Report **2022/2023**"* — three years old; if we cite the 28,500 hours /
  2,764 clients figure it must carry that year. Footer **© 2023**. **No forward-dated fact.**

---

### L092 Challenger Baseball London
- **VERDICT:** SHIP-WITH-CORRECTION — ⚠ **the register row's own provenance heading, "2026 season
  open, priced", is FALSE TODAY. The season is closed, full, and over.**
- **Six tests:**
  1. *Entity* — ⚠ **THIN AND I AM SAYING SO.** The only first-party surface is a **free
     WordPress.com blog** (*"Create a free website or blog at WordPress.com"*) with no charity
     number, no incorporation, no address for the organisation and no named body behind it beyond a
     first name and a Gmail address. The finder's second witness is a **Community Living London
     newsletter (April 2026)**. Challenger Baseball is a **Jays Care Foundation** national programme,
     which would be the federation witness — **I did not verify the Jays Care listing** and am not
     asserting it. **Two weak witnesses; no registry.** CONDITIONAL PASS. (Note the repo already
     carries `prog_challenger_baseball_barrie`, so the pattern is modelled — **this is a NEW row,
     not an EDIT**, and the Barrie row may show how the federation leg was evidenced there.)
  2. *URLs* — `/` **200, 152,483 B** · `/register-a-player/register-a-player-2/` **200, 155,741 B**
     · `/contact/` **200, 165,545 B**. ⚠ **`/about-cbl/` → 404 carrying 136,730 bytes**, and
     **"About CBL" is a live item in the site's own menu** — the nav links to a page that does not
     exist. Another body-is-not-a-status case; a size check calls it healthy. PASS with the broken
     nav item recorded.
  3. *Catchment* — *"Making baseball accessible for all in the **London ON area**!"* — the only
     statement, and it is loose. PASS as stated.
  4. *In-population* — **verbatim, re-read today:** *"Challenger Baseball is a league designed to
     provide fun athletic and social activities for **physically and/or cognitively challenged
     youth** in an encouraging, supportive atmosphere."* PASS.
  5. *Contact* — ⚠ **THE ROW HAS NONE AND THE PAGE HAS ONE:** *"For more info please contact
     **Sean at Challengerlondon@gmail.com**."* Plus a working contact form. ⚠ **A first name and a
     Gmail address is the entire published contact** — no phone, no organisation address. Ship it
     as-is and label it: this is a volunteer-run league, not an agency.
  6. *Current operation* — **live and dated, and the dating is the problem.** PASS.
- **What moved:** ⚠⚠ **the single most time-sensitive correction in the batch.**
  - ⚠⚠ **VERBATIM, ON THE REGISTRATION PAGE TODAY (2026-08-22): "REGISTRATION FOR THE 2026 Season is
    CLOSED. **Registration is FULL** for the 2026 Challenger Baseball London season."** The finder's
    provenance heading reads *"⭐ Challenger Baseball London — **2026 season open, priced**"* and the
    row's `route` field points at the registration page. **A family sent there today finds a closed,
    full season.** Both sides quoted; the source has changed under the row.
  - ⚠ **AND THE SEASON HAS ALSO FINISHED.** *"We will be returning to Tuesday nights. Our first
    Tuesday night will be **May 26th, at 6pm** … During the **first two weeks** we will aim to teach
    the kids about the game through fun drills and activities. For the **six weeks following** we
    will divide into two groups and play games."* Two weeks plus six is an **eight-week season
    starting 26 May 2026** — it ended in mid-July. This is the *"a row saying a still-existing pass
    had ENDED"* rule running the other way: the **league** is alive and well; **its 2026 season** is
    over. Both halves must be in the sentence.
  - ⚠ **A VENUE AND TIME, first-party, and the row has neither:** *"We will be returning to the
    **Northridge Fields (1400 Adelaide St N, London)** from **6pm-8pm**."* **Tuesday evenings.**
  - ✅ **THE FEE IS NOW FIRST-PARTY.** The finder sourced *"$60 per player"* to a **CLL April 2026
    newsletter** — a second-hand route. The league's own page says *"The registration cost for the
    season is **$60/player**."* **Same number, better source**, so the row's corroboration is
    genuine and not a single witness.
  - ⚠ **A PAYMENT-TIMING NOTE:** *"Registration payments deadline will be **closer to our start
    date**"* — i.e. you register first and pay later, which lowers the barrier and is worth saying.
  - ⚠ **Ages remain unbounded.** The site says *"youth"* and nothing numeric — unchanged, still a
    gap, and worth an email to Sean rather than an inference.
- **Catchment, per municipality:**
  - **City of London family:** yes — the field is at 1400 Adelaide St N, London, and the league
    describes itself as serving *"the London ON area"*.
  - **All eight Middlesex municipalities:** ⚠ **"the London ON **area**" is deliberately loose and I
    will not narrow it.** Nothing published excludes a Middlesex family, and *"area"* reads
    inclusively — but it is a Tuesday-evening 6–8pm commitment at a north-London field for eight
    weeks, which is a real barrier from Glencoe or Newbury and an easy drive from Arva or Lucan.
    **Say: not excluded; entirely a travel question.** Do not write "London only."
- **Dated facts:** ⚠ **This row must be phrased to survive its dates and the current draft does
  not.** Correct phrasing: *"Challenger Baseball London runs an eight-week season on Tuesday
  evenings, 6–8 pm, at Northridge Fields (1400 Adelaide St N). **The 2026 season began 26 May 2026
  and registration for it closed as full**; the cost was $60 per player. Email Sean at
  Challengerlondon@gmail.com to ask about the next season."* Never *"registration is open"*, and
  never *"the league has ended"*.

---

### L206 Merrymount Family Support and Crisis Centre
- **VERDICT:** SHIP-WITH-CORRECTION
- **Six tests:**
  1. *Entity* — own site footer: **"1064 Colborne Street, London, ON N6A 4B3 · 519-434-6848 ·
     Charitable registration number 107692303RR0001"**, plus **Vanier's lead-agency page names
     Merrymount as one of the seven funded CYMH agencies** (verified live today), plus the **County
     of Middlesex's familyinfo.ca** describes its All Kids Belong arm. **Three independent
     witnesses, one governmental.** PASS.
  2. *URLs* — `/` **200, 227,811 B** · `/child-mental-wellness-program` **200, 111,215 B** ·
     `/how-to-access-our-services` **200, 129,352 B** · the **2025–2026 annual report PDF 200,
     8,833,275 B**. ⚠ **CORRECTION: `/programs-services` is NOT a distinct page — it 301s to
     `/how-to-access-our-services`.** The finder's URL list treats them as two. PASS after
     correction.
  3. *Catchment* — see below; the two sources disagree and both must ship. PASS with correction.
  4. *In-population* — ⚠ **the finder's own hedge is right and I am keeping it:** the **Child Mental
     Wellness Program** is mental-health-shaped, not disability-keyed; the **disability-explicit arm
     is All Kids Belong (L110)**. Under the disability-relevance rule, **this row ships on the
     strength of the population the pool already serves** (crisis/child mental wellness, alongside
     Reach Out 24/7 and Vanier), **not on a disability hook it does not have.** Say so on the row.
     CONDITIONAL PASS.
  5. *Contact* — **519-434-6848 ext. 253** for Intake. ⚠ **Read the label against L110: ext. 253 is
     general Intake; ext. 270 is All Kids Belong**, with its own mailbox `akb@merrymount.on.ca`.
     Two extensions, two desks, one number. Also *"If you or someone you know is experiencing a
     family crisis call us: **519 434 6848**"* — the bare number is the crisis route. PASS after
     correction.
  6. *Current operation* — ⚠ **MUCH STRONGER THAN THE ROW, and it corrects a bad signal.** Live news
     posts dated **19 August 2026** (three days before this pass), **5 August 2026**, and **17 July
     2026 — "Highlights from Our 2026 Annual General Meeting"**. ⚠ **Against a site footer that
     still reads "© 2024 Merrymount."** **A footer year is not a currency signal; the news feed is.**
     PASS, emphatically.
- **What moved:**
  - ⚠⚠ **THE CHILD MENTAL WELLNESS PROGRAM INCLUDES AN OVERNIGHT STAY, AND NOTHING IN THE ROW SAYS
    SO.** From the live homepage, describing an orientation video: *"It's Freddy's first time at
    Merrymount, and this video follows along from the moment Freddy arrives for programming through
    a typical day **and overnight stay**. Along the way, Freddy gets familiar with the space, enjoys
    meals, takes part in activities, **gets ready for bed**, and experiences the morning routine."*
    **This is residential/overnight care for children — i.e. genuine caregiver respite** — and it
    reframes the row entirely. The row currently reads as an outpatient crisis service.
  - ⚠ **AND THERE IS AN ORIENTATION RESOURCE BUILT FOR EXACTLY OUR USER:** *"The video was created
    to help **children and caregivers** become more familiar with what to expect **before coming**
    to Merrymount's Child Mental Wellness Program, making **the intake process and first visit** a
    little easier to understand."* Funded by an **Engagement Grant from the Knowledge Institute on
    Child and Youth Mental Health and Addictions**. For a product whose job is reducing a family's
    burden, "there is a video that shows your child what will happen" is a first-class answer.
  - ⚠ **THE FULL PROGRAMME SET, from the live nav, and the row names two of seven:** **Child Mental
    Wellness Program · Parenting Groups · Children's Groups · Community Outreach · Supervised Access
    Program · All Kids Belong · Community Partners**, plus **"Services sont disponibles en
    Français."** ⚠ **The Supervised Access Program** (court-ordered/supervised parenting time) and
    **French service** are both absent from the row.
  - ⚠ **Address precision:** the row says *"1064 Colborne St, London"*; the footer gives
    **N6A 4B3**. ⚠ Note this differs from the postal code implied elsewhere — use the footer's.
  - ⚠ **Founded 1874**; *"2024 is the 150th anniversary."* Deep institutional continuity, and useful
    for trust.
  - ⚠ **Cost is still not stated on any page I read** — the row says so and it remains true. **Named
    gap, phone question for ext. 253.**
- **Catchment, per municipality:** ⚠ **Two sources, two different catchments, and the row carries
  both without resolving them — which is right, but it should say which is which.**
  - **Own site:** *"Families throughout **London and the surrounding communities**"* — loose,
    inclusive, unbounded.
  - **The community-index record** (per `02_211index.md`): *"**London, Middlesex, Elgin and
    Oxford**"*, children **13 and younger**.
  - **The 2025–2026 annual report**, on the All Kids Belong arm: **"London-Middlesex"** and **"St.
    Thomas-Elgin"** as **two distinct service areas.**
  - **City of London family:** yes, all sources.
  - **All eight Middlesex municipalities:** **yes** — named by the index record and by the annual
    report, and **corroborated from the County's own side** (familyinfo.ca publishes Merrymount's
    AKB under a Middlesex County heading). ⚠ **But note the arms differ**: AKB is evidenced
    county-wide; the **Child Mental Wellness Program's** own pages state no catchment at all, and
    the building is in London. Per the addendum's rule 2, **verify the arm, not the organisation** —
    ship AKB as county-wide and Child Mental Wellness as *"London and surrounding communities,
    unbounded"*.
  - **Elgin and Oxford** appear in the index record but are **outside our area** — do not import
    them.
  - ⚠ **Ages diverge across arms too:** 0–5 (Sunrise), 4–12 (Skyscrapers), **≤13** per the index
    record, while AKB's ages are still unpublished. Do not print a single age range for the
    organisation.
- **Dated facts:** *"**2024** is the 150th anniversary"* is a past statement about a past year —
  phrase as *"founded 1874; it marked its 150th anniversary in 2024"*, not as a current campaign.
  The **2025–2026 annual report** covers a fiscal year that **is still running**. News to
  **19 August 2026**. Footer **© 2024** — explicitly not a currency claim in either direction.

---

## Batch 3 roll-up

**Counts:** 44 rows · **SHIP-WITH-CORRECTION 36 · SHIP-THIN 5 · REJECT 2 · EDIT (duplicate) 1 ·
SHIP (clean) 0.**

**Moved: 44/44 = 100%.** Split: **CORRECTION 42/44 = 95.5%** (36 SWC + 5 SHIP-THIN, every one of
which carries substantive completions, + 1 EDIT) · **REJECTION 2/44 = 4.5%** (L087, L095).
**Zero rows were refuted as non-existent** — consistent with Waterloo. **Zero clean SHIPs**, and I
looked for them: the closest were **L119** (a government form that read true line-for-line, and even
it was missing the witness-signature requirement) and **L189** (a provincial office record that was
right and incomplete).

**City ≠ county:** **26 of 44 rows (59%) give a different answer to a City of London family than to
a Middlesex township family** — above the addendum's 56% and consistent with it.

**Corroboration collapsed to ONE backend on 5 rows:** L141 (Diversified Dynamic Care — a private
company's own domain; the LDCSB link was not reproduced) · L140 (Humana Parkhill — no own domain
found; board-published only) · L092 (Challenger Baseball — a free WordPress blog plus a partner
newsletter; no registry) · L077 (Crest — the `.ca`/`.com`/525 tangle; the second witness is the
finder's Healthline leg, which I could not reproduce from the JS-rendered site) · L038 (the
**intake number** specifically — 519-673-6617 appears on the Healthline record and **not** on
Cheshire's own site). **No 211 skins appeared in this batch:** every corroborating record id was
**five or six digits (healthline family)** — 192067, 10763, 13885, 14333, 14630, 13765, 14064 — and
none was the 8-digit 211 shape.

**Three most consequential changes**
1. **L040 Meals on Wheels London / Wheels for Wellness is NOT wheelchair-accessible**, and the row
   as written — *"door-to-door rides for adults 18+ with disabilities"* — would send a wheelchair
   user to a service that refuses them. Confirmed on **both** backends (*"program vehicles are not
   wheelchair-equipped"*; *"wheelchairs cannot be accommodated"*), plus a second capacity gate only
   on the record (*"must be able to get in and out of a vehicle on their own **and left on their
   own**"*), plus an undisclosed-on-the-site parking charge and a one-week minimum booking the site
   does not mention.
2. **The County of Middlesex child-care fee subsidy — recorded by the structural addendum as
   "missing entirely" — exists and I found it**, with its eligibility verbatim
   (`middlesex.ca/…/childcare-fee-subsidy-program`: *"aged 0-12 · resident of Middlesex County ·
   working or attending school · **a referral from a professional who is recommending childcare**"*),
   a live application form and a working subsidy calculator. **It differs materially from London's:
   the County's list does NOT name OW or ODSP as a qualifying category, where London's does.** One
   shared **OneList** waitlist spans both; two separate subsidies sit behind it.
3. **L004's age bound is wrong in a way that costs families a service.** The row says *"4 to 12, no
   age exceptions"*; the same City page carries **Surprise Day Camp — "youth between the ages of 12
   to 21 years old with differing abilities", 1:3 staffing, staff who "can support lifts/transfers,
   feeding, changing, and toileting"** (and cannot support GI tubes). Both 1:1 inclusion options are
   also **capped at two weeks per summer**, which the row omits.

**Runners-up worth the orchestrator's attention:** **L143** is a lossy merge that would send a
London family to the **Elgin-Oxford** legal clinic (*"low-income residents of Elgin and Oxford
Counties"*) — it must be split, and the London-Middlesex clinic (NLSLM) handles **OW, ODSP and
CPP-D appeals** with automatic eligibility for OW/ODSP households. **L092** advertises a 2026
season that is **closed, full and finished**. **L043**'s catchment is wrong-by-narrowing — the index
says "Strathroy-Caradoc", the agency's own site says *"Strathroy and the northern and western areas
of Middlesex County"*.

**New candidates surfaced that are not in the register** (each first-party, each worth authoring):
**Homeshare for children with multiple disabilities** (CPRI/ontario.ca) · **CSCN's Complex Special
Needs Funding** and **Future Ready** · **CLL's Summer Leisure Program** (a specialized day camp for
school-aged children and teens with developmental disabilities, **no waiting list**) · **County of
Middlesex child-care fee subsidy** · **VON Accessible Transportation (Middlesex-Elgin)**, buried as
an unlabelled `/node/1435` link · **FSTV's Developmental Services "Family Services" and "Individual
Services"**.

**What I could not settle**
- **L077 Crest** — catchment. The finder's provenance promises *"AND IT NAMES FOUR OF THE EIGHT"*;
  the register row's catchment field is empty and the live Wix site renders no extractable content.
  **Read `04_provlocal_sub_mccss.md` CANDIDATE 15 before shipping any catchment sentence.**
- **L105 N'Amerind** — whether Life Long Care serves a non-senior disabled adult. Two adjacent
  sentences on one page disagree; unresolvable without a call.
- **L141 DDC** — whether the Arva adult day programme takes adults under 65 with a developmental
  disability, given the page's own seniors framing; and whether Passport pays.
- **L196 By-law 5576** — the by-law text is unpublished. Unsettled: whether the **$150,000**
  threshold binds all eight municipalities, and **whether s.319 relief here is a grant or a deferral
  that becomes a debt.** The second question is the one that could hurt a family.
- **L110 All Kids Belong** — ages, checked in four places and stated in none.
- **L029** — whether the published "cannot provide one to one care" refusal, which sits under the
  PA-Day/March-Break heading, also binds the summer camps.
- **L017** — who actually performs the developmental screening a Family Centre "connects" you to.
- **L094** — whether the Robarts/Amethyst addresses were sourced through `viamonde.ca` (a parked
  for-sale domain per the verifier brief) rather than `csviamonde.ca`. **Re-cite before shipping.**

**Phone ledger items raised:** L038 (confirm 519-673-6617 first-party) · L105 (×2, eligibility and
catchment) · L110 (AKB ages) · L141 (age + Passport) · L148 (whether the London-residency line is
enforced) · L158 (the nine centre addresses) · L131 (Passport administration fee) · L206 (cost) ·
L029 (summer-camp 1:1) · L056 (VON fees, published May 2024) · L196 (grant or deferral).

**Method notes for the wave**
- `london.ca` UA gate cleared with a full Chrome header set — **no browser needed**, and two rows
  (L098, L118) carry finder notes claiming a browser or an `r.jina.ai` proxy was required. It was
  not.
- **On `middlesex.ca` a 404 looks exactly like a page**: `…/human-services/ontario-works` → **404 at
  90,475 B**, `…/legislative-services/accessibility` → **404 at 90,500 B**. Also measured this
  batch: a **404 at 191,206 B** (laribambelle), **136,730 B** (challengerbaseball), **13,3xx B**
  (leadsservices), and a **403 at 40 bytes** (lucanbiddulph root, while an article path 200s).
- **`middlesexcl.on.ca` resolves on the APEX ONLY — `www.` is NXDOMAIN.** The inverse of the wave
  brief's warning; a `www`-normalising checker records a live agency as dead.
- **Three different email-obfuscation schemes in one area**: `[email protected]` placeholders
  (Quad County, CEC, ESWO), `[at]`/`[dot]` (Vanier, LEADS), and **ROT13 on every `middlesex.ca`
  page**. Never store the placeholder; the second backend usually decodes it.
- **Byte size is not content on Wix/Squarespace**: CSCN's pages are ~750 KB of payload yielding
  ~2 KB of text, and **CLL's Social Sexual Awareness Classes only appear in the RAW HTML** — a
  text-extraction pass returns the list truncated and would record the programme as absent.
- **Tool calls: ~60. Elapsed: roughly 2 hours.** Two bulk `curl` passes (66 + 12 URLs) carried most
  of it, at well under 1.5 calls per row. **WebSearch: zero calls used — I did not run out, I did
  not need it.** Everything was reached by direct fetch, sitemap/href traversal, the two index
  backends, `pypdf` on three PDFs, and four finder files opened where the register row was lossy.
