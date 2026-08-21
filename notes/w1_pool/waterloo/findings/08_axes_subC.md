# 08_axes — SUB-AGENT C (model: claude-opus-5, named explicitly by parent) — Waterloo Region
# (Cambridge, Kitchener, Waterloo, North Dumfries, Wellesley, Wilmot, Woolwich)

STATUS: **COMPLETE** (2026-08-21). Sub-agents: **NONE** (forbidden by my brief).
Every axis ends in candidates, a verified absence, or an explicit not-settled with the next instrument named.
**WebSearch calls used: ZERO.** See `08_axes_subC_hunt.md` for the method, the 211 recall-loss
statement, and the full list of what I did not settle.

## Summary — 11 candidates (9 high / 2 medium), 4 verified absences, 4 corrections
Best three: (1) **Lisaard & Innisfree Hospice** — two free residential hospices, in Kitchener AND
Cambridge, whose catchment is keyed to *the caregiver's* address, and which the pool had abandoned as
a failed domain guess; (2) **both service-dog organisations serving Waterloo Region have CLOSED
intake**, contradicting a carried index record that says "no referral required"; (3) **Conestoga's
CICE certificate** — a two-year college programme for people with intellectual disabilities running
in Kitchener at a published $4,281.54/yr, in no index as a disability service.
Corrections: CSC's transport catchment (Waterloo is genuinely excluded) · NSD's intake status ·
Lisaard's referral route vs the healthline record · **`grhosp.on.ca` is dead — GRH + St. Mary's are
now `wrhn.ca`**.

My six axes: 7 SEAC rosters · 8 volunteer transport · 10 hospice-palliative under 65 ·
16 service dogs · 18 institutions as provider surfaces · 2 francophone.

⚠ **DE-DUP NOTE UP FRONT.** SEAC (axis 7) was already run to completion by a *different*
modality's sub-agent — `06_snowball_subB_seac.md` — across all four boards. I did **not** redo the
roster extraction. My axis-7 contribution is the leg that file did **not** do: the
`grep` of every named member association against `data/` and against the pool, plus the own-site
chase of the associations nobody had chased.

---

# AXIS 10 — HOSPICE-PALLIATIVE UNDER 65

`06_snowball.md` line 98 wrote up Hospice Waterloo Region. I confirm it and **extend it in two
directions the existing block does not carry: the Day Away Program's actual siting, and the
PAEDIATRIC / under-18 stream.**

### ⭐⭐ Healing Little Hearts — Hospice Waterloo Region's CHILDREN'S grief program (ages 4–12)
**The single most valuable thing on this axis, and nothing in the pool or in `data/` mentions it.**
- **What it is:** a 7-week group grief program for children **aged 4–12 and their parents/caregivers**,
  led by professional therapists plus trained volunteers.
- **Who runs it:** Hospice Waterloo Region (charity; accredited; CRA 140415795 RR0001).
- **Which municipalities:** region-wide; the org's two service sites are **Waterloo** (100 Solstice
  Way, the Gies Family Centre) and **Cambridge** (Langs Community Hub, 1145 Concession Road).
- **Catchment, in the source's words:** the org-level statement quoted in `06_snowball.md` —
  all programs and services offered *"at no charge"* to people in Waterloo Region *"regardless of age"*.
- **Disability hook / in-population prose, quoted:** *"Healing Little Hearts is a 7-week program for
  **children ages 4-12 and their parents/caregivers**. The goal of the program is to help children
  learn about grief and how to cope when someone in their life dies. It is a supportive space for
  children to share their experiences of death and grief with their peers."* And the operational
  detail a caregiver needs: *"Children take part in one of two age-appropriate groups. We recommend
  any 4-year-olds registered for Healing Little Hearts be attending kindergarten. The children's
  programs are led by **professional therapists** and 1-2 trained volunteers."*
- **Ages:** 4–12 (children), plus the parent/caregiver alongside.
- **Cost:** free — the org-level "no charge" statement; no fee appears on the program page.
- **How to apply:** self-register. *"This referral form is to be used by health care professionals
  who are making a referral. **Community members looking for help do not need to fill in a form.
  Please call us directly.**"* → **519-743-4114**.
- **URLs:** `https://www.hospicewaterloo.ca/peer-support-groups/` **LOADED-OK** (299,274 b, body read)
  · `https://www.hospicewaterloo.ca/peer-support-groups/healing-little-hearts/` — the real child URL,
  obtained from `wp-json` `link` (⚠ the guessed top-level `/healing-little-hearts/` returns a
  **zero-byte body on a 200-class fetch** — a textbook "verify a 200 by its body" instance).
- **Contact:** 100 Solstice Way, Waterloo ON N2K 0G3 · 519-743-4114. Cambridge office: Langs
  Community Hub, 1145 Concession Road, Cambridge ON N3H 4L5.
- **Currency evidence:** `wp-json` `modified` for the `healing-little-hearts` page = **2026-08-19**;
  `peer-support-groups` = **2026-07-30**. Two days and three weeks old at time of reading.
- **Confidence:** **high**.
- **Modality + provenance:** axis sweep — `hospicewaterloo.ca/wp-json/wp/v2/pages?per_page=100`
  (70 pages, slug + modified), which is how the four peer-support children appeared at all.
- **Already carried?** `grep -ril "Healing Little Hearts" notes/w1_pool/waterloo/findings/ data/`
  → **0 hits. NEW.**

### Hospice Waterloo Region — the other three peer grief groups (all adult, one paediatric-adjacent)
Same org, same free/self-referral route, same two sites. All read verbatim off `/peer-support-groups/`.
- **Living with Loss** — *"a peer grief support group for adults 18+… grieving a death of any kind.
  **It runs three times per month from 7:00 to 9:00 p.m.** You do not have to attend every group."*
  Led by two trained peer-support volunteers. `modified` **2026-08-20**.
- **Grieving the Death of a Child (age 3 or older)** — *"for individuals and couples who have
  experienced the death of a child age 3 or older, **including adult children**. The 8-week program
  is led by trained peer support volunteers who have also experienced the death of their child."*
  ⚠ **"2026 dates to be determined"** — currency caveat, quote it on the row. `modified` **2026-08-20**.
- **Death by Substance** — *"a peer grief support group for adults 18+ grieving a death by drugs or
  alcohol. The goal of this group is to **lessen stigma** and encourage dialogue…"* ⚠ **stigmatised
  class** (the parent holds that axis; recording it here per instruction). Also **"2026 dates to be
  determined"**. `modified` **2026-08-20**.
- Route for all: email `[email protected]` as rendered / **call 519-743-4114**.
- **Confidence:** high on the prose; **medium on currency** for the two "dates TBD" groups — that is
  the source's own words, not my inference.

### Day Away Program — CONFIRMED, with the two cities and the respite framing the task asked for
- **Which two cities, quoted:** *"Each week, we welcome people to our Day Away Program at **The Gies
  Family Centre in Waterloo** and **Langs Community Hub in Cambridge**."*
- **Is it respite for the caregiver? YES, and the source says so explicitly:** *"It is not just a
  'day away' for those who attend, but also for their caregivers. It connects people and gives them
  opportunities to stay engaged in the community, **while providing precious respite time for family
  members**."* Corroborated by the client quote on the same page: *"his family gets a much-needed
  break. His wife and son don't have to worry about him for a few hours."*
- **Ages:** **not published on this page.** The only age statement anywhere on the site is the
  org-level *"regardless of age"*. **Do not write an age gate for Day Away; a verifier must phone.**
- **Cost:** **not published on this page.** Falls under the org-level "no charge" statement only.
- **Referral route:** the site-wide banner — health professionals use the referral form; *"Community
  members looking for help do not need to fill in a form. Please call us directly."*
- **URL:** `https://www.hospicewaterloo.ca/day-away-program/` **LOADED-OK** (51,076 b, body read).
  ⚠ `https://www.hospicewaterloo.ca/day-away/` **redirects** to it — record the `-program` slug.
- ⚠⚠ **CURRENCY IS THE WEAK LEG AND IT MUST BE FLAGGED.** The Day Away page is **a blog post dated
  `Nov 8, 2022`** — the page's own byline reads *"Nov 8, 2022 | Blog"*. It is *not* a service page.
  It is corroborated as still-current only indirectly (the Cambridge/Langs address is in the live
  site-wide footer of every page I loaded, and `06_snowball.md` independently found the Day Away
  Program on `/client-services/`). **Confidence high that the program exists and is sited in those
  two places; MEDIUM that its schedule/eligibility are current. Phone before shipping a schedule.**

### ⚠ AXIS-10 — THE REST OF THE PROVIDER SET, and what I could and could not settle
(see the hunt record for the full method)

---

# AXIS 8 — VOLUNTEER TRANSPORT

`07_browser.md` closed **Community Care Concepts** for Woolwich/Wellesley/Wilmot (http-only, no
TLS). Not redone. Below is the rest: **North Dumfries + the urban/regional layer.**

### ⭐⭐ Community Support Connections — Transportation. **NORTH DUMFRIES IS COVERED, and the pool's open catchment contradiction is now RESOLVED first-party.**
- **What it is:** a volunteer-driver program taking people to *"local or out of town medical
  appointments"*, door to door.
- **Who runs it:** Community Support Connections – Meals on Wheels and More (charity; CRA
  **129621298 RR 0001**), 61 Woolwich St N, Breslau (i.e. **inside Woolwich Township**).
- **Which municipalities — quoted, and this is the load-bearing sentence:** *"This service is
  offered in **Cambridge, Kitchener, and North Dumfries**. **If you live in Waterloo, we can connect
  you to Waterloo Home Support's transportation services.**"*
- ⚠⚠ **THIS SETTLES `02_211index.md` §"Community Support Connections (id 100543)".** That block
  flagged a contradiction: the index PARENT record says *"Kitchener, Waterloo, Cambridge, North
  Dumfries"* while the index TRANSPORTATION CHILD record (id 155122) says *"Kitchener, Cambridge,
  North Dumfries"* — Waterloo missing — and read the omission as a probable index defect that would
  *"drop a City-of-Waterloo family from the one service they need."* **The child record is RIGHT and
  the parent record is wrong for this service.** CSC's own first-party service page states the
  three-municipality list and hands City-of-Waterloo residents to a *different provider*. Both sides
  quoted, per the correction rule. **The right row says: CSC transport = Cambridge, Kitchener,
  North Dumfries; City of Waterloo residents → Waterloo Home Support Services.**
- **Disability hook:** the eligibility prose on the service page is need-based, not
  disability-keyed — *"People who have limited options for transportation to local or out of town
  medical appointments."* The disability hook sits at the ORGANISATION level, in the index record
  the pool already quotes: *"Older adults * **adults 18 years and over with disabilities**."*
  ⚑ This is precisely the "37% recall" class: **a disability-hooked service whose own service page
  carries no disability keyword.**
- **READ FOR EXCLUSION (the brief's test 4) — three real gates, all quoted:**
  (a) *"our drivers will only provide **door-to-door** service, which means that they can accompany
  you to the door, but **they cannot come in with you**. If you require assistance beyond the door of
  your destination, we encourage you to ask a family member, friend, or support worker to go to the
  appointment with you as an escort."* (b) But the escort is free: ***"There is no service charge for
  an escort."*** (c) The driver may not wait: *"Scheduled for one leg of the trip? **The driver will
  not wait for you.**"*
- **Ages:** 18+ with disabilities (org-level eligibility); no age stated on the service page.
- **Cost:** *"There are fees for this service. Please see the fees for services page for pricing."*
  The `/fees/` page states the model: *"Effective July 1st 2019, we have **seven different fee levels
  based on client income**. **Income verification is not a requirement** to receive Community Support
  Connections' services; however, if you choose to not share your income information, you will be
  charged the standard fee… Once your income has been verified, your approval **covers all programs
  for at least one year**."* ⚠ The transportation dollar figures themselves did not render in my
  text extraction of `/fees/` (the table is not in the extracted text); the extracted figures are
  the **independent-contractor** rates: *"Light homemaking is $24 per hour, heavy cleans are $26 an
  hour, and crisis cleans are $28 per hour. Yard work, home maintenance, and snow removal
  appointments are $22 per hour of service if the worker is using the client's equipment… If the
  worker is using their own equipment the cost is $25-$30 per hour."* **Do not ship a transport fare
  from this page without re-reading the table in a browser.**
- **How to apply:** *"Simply call our office to arrange a convenient intake appointment. From there,
  you just call our office whenever you need a ride."* → **(519) 772-8787**.
- **URLs:** `https://communitysupportconnections.org/transportation/` **LOADED-OK** (234,847 b) ·
  `/fees/` **LOADED-OK** (181,790 b) · `/caregiver-support/` **LOADED-OK** (233,343 b) ·
  `/wp-json/wp/v2/pages?per_page=100` **LOADED-OK** (57 pages enumerated).
- ⚠⚠ **A DOMAIN TRAP WORTH CARRYING: `cscmow.org` IS DEAD OVER TLS.** Measured 2026-08-21:
  `https://cscmow.org/` → **`000`, no body**. `https://www.cscmow.ca/` → **`000`**.
  `http://www.cscmow.org/` → **302s through to `https://communitysupportconnections.org/` (200,
  34,462 b)**. The org's own footer still prints **`info@cscmow.org`** as its email, and the index
  record the pool quotes carries `cscmow.org` as the website. **Store
  `communitysupportconnections.org`; an https-only prober records this live agency as dead.**
  (Same class as the `communitycareconcepts.ca` TLS failure `07_browser.md` measured — **two of the
  region's three volunteer-transport providers are false-dead to an https-only tool.**)
- **Currency evidence:** `/fees/` `modified` **2026-05-14**; `/meals-on-wheels/` and `/careers/`
  **2026-08-10**; `/class-cancellations/` **2026-08-19**; site root **2026-07-29**. Actively maintained.
- **Confidence:** **high** on catchment, route and the fee model; **medium-low** on transport dollar
  figures (table did not extract).
- **Modality + provenance:** axis sweep — domain probe after `cscmow.org` failed, then `wp-json`.
- **Already carried?** `grep -i "Community Support Connections" data/*.csv` → **0. NEW to `data/`**;
  present in the pool only as an index record (`02_211index.md`), never own-sited until now.

### ⭐ Community Support Connections — Caregiver Support (FREE, and it names North Dumfries)
- **Quoted:** *"Caregivers who provide practical or emotional supports to a family member, friend,
  or neighbour."* / *"A series of **four weekly, two-hour sessions** are offered at a variety of
  times and at accessible community locations… **One-on-one support is available over the phone,
  in-home, or via video chat** for those unable to attend group sessions. Services are offered in
  **Cambridge, Kitchener, North Dumfries, and Waterloo**. **This is a free service.**"*
- ⚠ **READ FOR EXCLUSION — and this one prevents a wrong answer:** *"When can I begin to get respite
  services through Community Support Connections? **Unfortunately, we do not provide respite
  services for Caregivers.** Our program is a support network that includes education sessions
  regarding caregiving and group support sessions. If you require respite, we can get you connected
  with the appropriate agencies."* **This is a caregiver EDUCATION/SUPPORT program, not respite.**
  A row that files it under respite misroutes the exact family that needs respite.
- **Note the catchment difference:** caregiver support = **four** municipalities (Waterloo INCLUDED);
  transportation = **three** (Waterloo excluded). Same agency, different footprints per service.
  ⚑ A single `serves_municipalities` value at the organisation level would be wrong either way.
- **How to apply:** call the office, ask for the **Client and Caregiver Engagement Specialist** — 519-772-8787.
- **URL:** `https://communitysupportconnections.org/caregiver-support/` **LOADED-OK**.
- **Confidence:** high. **Already carried?** 0 hits in `data/`.

### Canadian Cancer Society — Ontario Driving Program (a.k.a. Wheels of Hope) + Travel Treatment Fund
- **What it is:** a volunteer-driver program to cancer treatment, plus a separate cash travel fund.
- **Who runs it:** Canadian Cancer Society (national charity, provincially administered).
- **Catchment / municipalities:** **no Waterloo-specific catchment is published.** The Ontario block
  is province-wide and names only Northern Ontario separately (Air Daffodil). Record it as a
  **province-wide charity program available to Waterloo Region residents**, not as a local body.
- **Eligibility, quoted — and READ FOR EXCLUSION, because it disqualifies much of our population:**
  *"To use our driving program, **you must be able to get in and out of a vehicle without
  assistance**. If you cannot travel independently, you must bring a travel escort (**at least 18
  years of age**) with you in the vehicle to each of your appointments. Please note, **we are unable
  to transport wheelchairs.**"* ⚠⚠ **A wheelchair user cannot use this program.** That is the single
  most important sentence for us on the whole page and it is easy to miss.
- **How to apply — NOT self-referral:** *"Clients need to be **referred to our volunteer driver
  program by a member of their healthcare team** at the hospital or cancer clinic where they are
  receiving treatment. Healthcare Professionals can request a copy of our referral form by
  contacting transportation@cancer.ca."*
- **Travel Treatment Fund (a cash benefit, separate):** *"short-term financial assistance to offset
  some travel costs when traveling to cancer treatments. This includes expenses like fuel and taxi
  or public transit fares. It is available to people in Canada who are currently or will soon be
  undergoing cancer treatment."* Apply by the Travel Treatment Fund Application Form + a VOID cheque.
  ⚠ No dollar amount is published in the Ontario block.
- **URLs:** `https://cancer.ca/en/living-with-cancer/how-we-can-help/transportation` **LOADED-OK**
  (159,126 b, Ontario block read verbatim) · `https://cancer.ca/en/living-with-cancer/how-we-can-help`
  **LOADED-OK** (151,682 b) · `https://cancer.ca/sitemap.xml` **LOADED-OK** (2,117,547 b).
  ⚠ **Two guessed URLs 404'd with a full 80,644-byte body** (`/en/support-and-services/support-services/transportation-ontario/`
  and `/en/living-with-cancer/how-we-can-help/transportation-and-lodging`) — the sitemap gave the
  real path. Another "a big body is not a 200" instance, inverted.
- **Contact:** Cancer Information Helpline **1-888-939-3333** · transportation@cancer.ca.
- **Currency:** the sitemap carries `lastmod` values into 2026 and the site publishes 2026 news items
  about Wheels of Hope; the transportation page itself does not print a review date.
- **Confidence:** **high** on the program text and the exclusions; **medium** that a Waterloo-based
  driver roster exists — the page does not say so, and a verifier should confirm with the helpline.
- **Already carried?** `grep -ci "Canadian Cancer Society" data/local_resources.csv data/programs.csv`
  → **0 and 0**, and **zero pool files mention it.** ⚑ A whole national charity's transport +
  travel-cash layer is absent from Layer 1.

### City of Waterloo — Home Support Services rides (the destination CSC hands Waterloo residents to)
Already partly in the pool (`01_municipal_sub_kw.md` line 520 quotes its transit limit). Recording
here only the axis-8 fact that closes the loop: **CSC's own transportation page names "Waterloo Home
Support's transportation services" as the City-of-Waterloo alternative.** The municipal page's own
limit, quoted from the pool file: *"We are unable to accommodate wheelchairs or rides to day
programs. For accessible transportation, contact Mobility Plus."* ⚑ **Both volunteer-driver
providers serving the City of Waterloo exclude wheelchairs.** For a wheelchair user in Waterloo
Region the volunteer-driver layer does not exist; MobilityPLUS is the only route. That is a
structural answer the landscape should carry.


### ⭐⭐ Lisaard & Innisfree Hospice — TWO residential hospices, one in Kitchener and one in Cambridge. **This closes a lead `06_snowball_hunt.md` abandoned.**
- ⚠⚠ **A DOMAIN-GUESS CORRECTION.** `06_snowball_hunt.md` line 158 records
  `https://www.lisaardhospice.ca/ | 000 | guessed name, abandoned`. **The org is real and its site
  is live — the guess was simply wrong.** I measured four dead guesses of my own
  (`lisaardhospice.com`, `lisaardhouse.com`, `lisaardinnisfree.com`, `innisfreehouse.com` — all
  `000`) before reaching the true domain **from a third-party link**, the `wwhealthline.ca`
  record's own `Website:` field: **`lisaardandinnisfree.com`** (LOADED-OK, 18,968 b).
  ⚑ **The rule fires exactly as written: an org reached by guessing a domain is never verified by
  loading it — and an org NOT reached by guessing a domain is not thereby absent.**
- **What it is:** a two-house residential hospice charity providing free end-of-life care, plus
  community bereavement, social work, spiritual care and music therapy.
- **Who runs it:** Lisaard & Innisfree Hospice (charity, **Registered Charity #87274 9536 RR0001**),
  *"Supported by Ontario Health atHome"*. **HPCO-accredited** — the site carries a post
  *"We did it again — three-year HPCO accreditation achieved"*.
- **Which municipalities — TWO SITES, and the pool has neither:**
  - **Lisaard House — 990 Speedsville Rd, CAMBRIDGE N3H 4R6** · Reception **519.650.1121** ·
    fax 519.650.8058 · **six private rooms**
  - **Innisfree House — 2375 Homer Watson Blvd, KITCHENER N2P 0E9** · Reception **519.208.5055** ·
    fax 519.208.5455 · **ten private rooms**
  (both read off the site-wide footer; the Kitchener address is corroborated by the healthline record)
- ⚠⚠ **CATCHMENT — AND IT IS KEYED TO THE CAREGIVER, NOT THE PATIENT. Quoted:** *"Do residents have
  to live in the Region of Waterloo to access care at Lisaard & Innisfree Hospice? **The short
  answer is, no. If the primary caregiver or family members live in the Region of Waterloo, you're
  eligible for a referral** to Lisaard & Innisfree Hospice."* ⚑ **This is a genuinely unusual
  eligibility rule and exactly the kind a family never discovers.** The healthline record's own
  catchment line reads *"Waterloo Region and surrounding area/townships"* — narrower, and it does
  not carry the caregiver rule at all.
- **Disability / in-population hook, quoted:** *"Companionship, respite care, and emotional support
  to people and their family/caregivers dealing with a **life-threatening illness**"* (healthline);
  first-party: *"individuals living with a **terminal illness**"* and *"individuals whose death is
  approaching, as well as support for their loved ones."* **No age gate is stated anywhere** — so
  it is in scope for a working-age adult or a young person under the axis-10 test.
- **Cost, quoted first-party — and note the tail, which is the part that costs a family money:**
  *"While there is **no overall charge** to residents or families for their time at Lisaard &
  Innisfree Hospice, **there may be some expenses related to the care needs of individual
  residents**, which might include: **Medical transport to the Houses · Medication not covered by
  the Ontario Drug Benefit or your third-party insurance · Personal [supplies]**…"*
- ⚠⚠ **A CORRECTION TO THE INDEX RECORD, BOTH SIDES QUOTED — the referral route is the opposite of
  what the index says.**
  - `wwhealthline.ca` record 218650 (updated **May 27, 2026**): *"Application: **Call * no referral
    required**."*
  - The org's own FAQ: *"**All referrals for hospice palliative care will be completed through a
    patient's physician, nurse practitioner, or through a specific community service provider such
    as Ontario Health atHome.** Because referrals are triaged daily, one of our Clinical Resource
    Nurses will call the patient and/or their family… When a bed becomes available, our Clinical
    Resource Nurse will again reach out to the patient to offer a bed."*
  **A family told "no referral required" will call and be turned back to their doctor.** Ship the
  first-party route. The org does invite the call for navigation help: *"If you'd like more
  information on this process, or need some help navigating the referral system, please give us a
  call at **519.208.5055 x253**."*
- **Access details a caregiver actually needs, quoted:** *"Lisaard House is at 990 Speedsville Road
  in Cambridge, Innisfree House is at 2375 Homer Watson Boulevard in Kitchener, and **both
  locations are accessible by Grand River Transit**."* / *"**Free parking, including accessible
  spaces**, are available at both."* / All rooms private with ensuite.
- **Staffing (why it is a real clinical service, not a residence):** *"Nurses, Personal Support
  Workers, Social Workers, Music Therapist, Bereavement Coordinator, Spiritual Care Providers, and
  visiting pet therapy… a team of **four palliative care physicians** who participate in one-month
  rotations, visiting the Houses twice weekly, and providing **twenty-four-hour coverage, seven days
  a week** … over **150 volunteers**."*
- **URLs:** `https://lisaardandinnisfree.com/` **LOADED-OK** · `/faqs-2/` **LOADED-OK** (120,488 b,
  the FAQ that carries catchment, referral and cost) · ⚠ `/faq/` returns a **ZERO-BYTE body** —
  the live FAQ slug is `faqs-2`. `https://www.wwhealthline.ca/displayService.aspx?id=218650`
  **LOADED-OK**.
- **Contact:** intake@lisaardandinnisfree.com · 519-208-5055 (x253 intake) · ED Maria Empringham,
  519-208-5055 ext 216, ed@lisaardandinnisfree.com.
- **Currency evidence:** healthline record *"last completely updated on **May 27, 2026**"*; site
  footer **"© 2026"**; a current HPCO three-year accreditation post.
- **Confidence:** **high**.
- **Already carried?** `grep -i "Lisaard\|Innisfree" data/*.csv` → **0**. Pool: mentioned **only** as
  a failed domain guess in `06_snowball_hunt.md`. **NEW.**

### Waterloo Wellington Hospice Palliative Care Consultation Services — the regional consult team
- **What it is:** the region's palliative pain-and-symptom-management consultation programme,
  including palliative-care training for providers.
- **Eligibility, quoted — and this is a REFUSAL a family needs to hear early:**
  *"Eligibility / Target Population: **Service providers offering end-of-life care**."*
  ⚑ **This is a provider-facing service, NOT a family door.** Recorded so nobody routes a caregiver
  into it. *"Fees: Free · Application: Call * no referral required."*
- **Location / area served, quoted:** *"**Kitchener (Bridgeport East)**"*.
- **URL:** `https://www.wwhealthline.ca/displayService.aspx?id=209418` **LOADED-OK** (62,018 b).
- **Currency:** *"last completely updated on **December 2, 2025**"*.
- **Confidence:** high on the record; **medium** overall — **no own-site leg**, and the six-test bar
  requires one. A registry is STRONG for existence/catchment, WEAK for currency. Lead, not a find.

### AXIS-10 — the rest of the enumerated provider set, and the two things I could NOT settle
Method: `wwhealthline.ca` taxonomy (NOT keyword), node `listCategories.aspx?id=10020` "Palliative and
End-of-Life Care", which resolves to **15 sub-nodes**; I enumerated five of them at the
`region=WaterlooWellington` grain. ⚠ **The two-alphabetical-run trap fired exactly as the brief
describes** — under *Hospice Palliative Care Residences* the list reads "Hospice Waterloo Region ·
Hospice Wellington · Hospice Wellington-Palliative Support · Lisaard and Innisfree Hospice ·
Lisaard and Innisfree Hospice – Innisfree House" **and then restarts at "Ian Anderson House"**
(Oakville). Reading it as one list would have put an Oakville hospice in Waterloo Region.
- **Hospice Palliative Care Residences (id 11236):** Hospice Waterloo Region (carried by
  `06_snowball.md`) · **Lisaard and Innisfree Hospice** (above, NEW) · Hospice Wellington (Guelph,
  out of area) · Ian Anderson House (out of area).
- **Inpatient Hospice Palliative Care Units (id 10168):** **Waterloo Regional Health Network (WRHN)
  — WRHN at Chicopee — Palliative Care** is the only in-area entry (see axis 18: the hospital is now
  WRHN, not "Grand River Hospital"). ⚑ Also in this node: **Children's Hospital, London Health
  Sciences Centre — Quality of Life and Advanced Care Team** — the region's **PAEDIATRIC** palliative
  route, based in London and reachable from Waterloo. Recorded as the paediatric answer to this axis.
- **In-Home Hospice Palliative Care (id 10166):** **Ontario Health atHome — Cambridge Office —
  Palliative Care** and **— Waterloo Office — Palliative Care** (the two in-area public routes);
  plus purchasable private providers **ParaMed Home Health Care — Kitchener, Manitou St — Palliative
  Home Care Services** and **Promyse Home Care**.
- **Wish Granting Programs (id 10252)** — an axis-10-adjacent node nobody in this pool has swept:
  **Make-A-Wish Canada — Southwestern Ontario Region · Shine Foundation · Starlight Children's
  Foundation Canada — Ontario Office · Guelph Wish Fund for Children** (Guelph-based; check whether
  its catchment reaches Waterloo). These are **cash/experience benefits for children with
  life-threatening or severe conditions** and none is in `data/`. **Handed to the orchestrator as a
  live lead, not claimed as a find** — I did not own-site any of them.
- ⚠ **NOT SETTLED — "Wellesley Hospice / Woolwich Community Health Centre."** `06_snowball.md` §305
  and `07_browser_sub_registry.md` both worked this and could not confirm it first-party. **It does
  NOT appear in the `wwhealthline` residences node, the in-home node, or the inpatient node** at the
  `WaterlooWellington` grain. That is one more negative at a new grain, from a platform neither of
  them used — but a taxonomy null is not a disproof, and I did not phone. **Still open.**
- ⚠ **NOT SETTLED — the WRHN "Chicopee — Palliative Care" record.** Registry-only; I could not read
  the hospital's own service page (see axis 18: the site 403s the shell behind Cloudflare and its
  service list is an accordion the sitemap does not enumerate).


---

# AXIS 16 — SERVICE-DOG ORGANISATIONS

**Result: TWO organisations serving Waterloo Region, both verified first-party, and — the finding
that matters — BOTH HAVE CLOSED THEIR INTAKE. A family told to "apply for a service dog" today
cannot.**

### ⭐⭐ National Service Dogs (NSD) — headquartered in CAMBRIDGE, with a second site in KITCHENER
`02_211index.md` §"National Service Dogs (id 13880)" carries the directory record. **This is the
first-party leg it lacked, and it changes three material facts.**
- **What it is:** an accredited service-dog school breeding, training and placing Labrador and
  Golden Retrievers, since 1996.
- **Who runs it:** National Service Dogs — charity, **Charitable Registration 898029228 RR0001**.
  ⚑ *"NSD receives **no government funding** and relies entirely on donations."*
- **Which municipalities — TWO addresses, and the pool has only one:**
  - Mailing / main: **1286 Cedar Creek Rd, Cambridge ON N1R 5S5**
  - ⭐ **Dog Education Centre: 1440 King St E, Kitchener ON N2G 2N7** — **not in the index record.**
- **Catchment:** the org places *"across Canada"* (622 dogs in 28 years), but the operative gate is
  the **Skilled Companion** page's: *"**Live within 2-hours of NSD**"* — a radius from
  Cambridge/Kitchener, so every municipality in Waterloo Region qualifies trivially. Team Training
  is held **in Kitchener**.
- **Programmes (all first-party pages, `modified` 2025-11-24 to 2026-06-16):**
  - **Service Dogs for Autism** — *"increase the safety of children by acting as an anchor when
    tethered to the child… NSD dogs are tethered to the child, trained to anchor them and take
    commands from the parent."* *"the first service dog provider in the world to provide this
    service to families with children on the Autism spectrum."*
  - **Skilled Companion Dogs** — the widest eligibility, quoted in full because it is the row:
    *"Skilled Companion Dogs are matched with **Children under the age of 18 who have been diagnosed
    with a disability, including mental health diagnosis. Adults over 18 years of age who have been
    diagnosed with a developmental disability may also qualify.**"*
  - **Canine Assisted Intervention (CAI)** — facility dogs, *"mental health support services to
    people of all ages"*; sub-streams **Education Facility Dogs · Operational Stress Intervention
    Dogs (OSID) · Justice Facility Dogs**. (⚑ The Justice stream touches the stigmatised-class axis
    the parent holds; recorded here per instruction.)
  - **PTSD Service Dogs** (veterans / first responders) and **VIP Dogs** — out of our population.
- **READ FOR EXCLUSION — the applicant-side obligations, quoted:** *"Individuals must: **Be able to
  provide a doctor's note** pertaining to their diagnosis · **Be able to support the daily care of a
  dog**, including covering the cost of all food, grooming and vet care · **Live within 2-hours of
  NSD** · **Have no more than two personal dogs living in their home** · **Not leave the dog home
  alone for more than 8 hours a day**."* ⚑ The 8-hour rule quietly excludes many working
  single-parent households.
- **Cost — free dog, real out-of-pocket, quoted:** *"Each NSD Service and Facility Dog Partnership is
  valued at **$50,000**; including all ongoing support services over the **eight year partnership**,
  but **provided at no charge to clients**. Once partnered… clients are responsible for: **A $250
  equipment fee** · **Travel, lodging and food costs associated with the week they attend Team
  Training in Kitchener, Ontario** · The day to day costs associated with the dog's care."*
  *"**NSD retains ownership of all working service and facility dogs.**"*
  Skilled Companion Dogs are *"valued at $30,000"*; **application fee $50** at the detailed-application step.
- **Application process, quoted:** *"**Eligibility questionnaire** to see if you/your family
  qualifies · **Phone interview** · **Detailed application including reference letters, vulnerable
  sector check, and doctor's notes. The application fee for this step is $50** · **In-home
  interview** · Final acceptance is determined following the in-home interview; **applicants may be
  disqualified at any time during the application process.**"*
- ⚠⚠ **THE CORRECTION, AND IT IS THE FIND. BOTH SIDES QUOTED.**
  - **What the pool carries** (`02_211index.md`, index record updated **September 29, 2025**):
    *"Apply: **No referral required * application and interview process * visit website.**"*
  - **What NSD's own Autism programme page says** (`nsd.on.ca/programs/autism/`, `modified`
    **2025-11-24**): *"The demand for our services currently exceeds our capacity and we work on a
    **referral and quota process** for new applicants aligned with the number of dogs in development
    at any given time. **Our application process is currently closed.**"*
  **Two defects at once: "no referral required" is contradicted by "a referral and quota process",
  and intake is CLOSED.** The index record is two months older than the first-party page.
- **URLs:** `https://nsd.on.ca/` **LOADED-OK** (21,632 b) · `/wp-json/wp/v2/pages?per_page=100`
  **LOADED-OK** (44 pages, slugs + `modified`) · `/programs/autism/` **LOADED-OK** (76,487 b) ·
  `/programs/skilled-companions/` **LOADED-OK** (79,075 b) · `/programs/canine-assisted-intervention/`
  **LOADED-OK** (77,923 b) · `/contact/` **LOADED-OK** (78,641 b).
- **Contact:** (519) 623-4188 · info@nsd.on.ca · the two addresses above (from `/contact/`).
- **Currency evidence:** `wp-json` `modified` — site root **2026-04-21**, `/about/team/`
  **2026-08-11**, `/paws-in-motion/` **2026-06-16**, the three programme pages **2025-11-24/26**.
- **Confidence:** **high** on everything above, including the closure.
- **Modality + provenance:** axis sweep; reached from the pool's own index record (a third party),
  then `wp-json` enumeration. **Already carried?** `grep` `data/` → **0. NEW to `data/`.**

### ⭐ Autism Dog Services (ADS) — Brantford-based, and **its published territory NAMES Kitchener-Waterloo and Cambridge**
- **What it is:** *"Southwestern Ontario's leader in providing service dogs for individuals and
  families living with autism and other related disorders."*
- **Who runs it:** Autism Dog Services — charity, 102 North Park St, Brantford ON N3R 4K1.
  **Based outside the area, catchment includes it — flagged explicitly per the brief.**
- **Catchment, quoted verbatim (this is the sentence that puts it in scope):** *"Autism Dog Services
  provides service to **Kitchener-Waterloo, Cambridge**, Guelph, most parts of the GTA, Hamilton,
  London, Brantford, Niagara and surrounding areas. **Please note that we cannot provide service
  outside of our territory.** To find out if you live in our area of service please email:
  allison@autismdogservices.ca."*
- **Programmes:** **Autism Service Dogs** (child tethered to the dog by *"a special belt and
  tether"*; deep-pressure behaviour modification) · **Skilled Companion Plus Dogs** · **Facility
  Dogs** · plus Pet and Companion Dog **Adoptions**.
- **Eligibility / READ FOR EXCLUSION — six numbered requirement blocks, quoted in part:**
  *"**Home Environment**: Dogs must live in a **safe, smoke-free home**. **Access to a secure, fenced
  outdoor area is required.**"* · *"**Resources and Care**: Annual costs for food, veterinary care,
  treats, toys, and bedding are approximately **$2,000–$2,500**, not including emergency care. **Pet
  insurance is strongly recommended, averaging $65–$140 per month.**"* · *"**Support**: All household
  members must support and assist with the training, care, and ongoing maintenance… Applicants must
  have evidence that they have a support system in place."* · *"**Engagement Before Placement**: The
  applicant and/or support person(s) must **participate in preparatory workshops in Brantford**
  prior to receiving the service dog."* · *"**Ongoing Engagement**: Annual veterinary reports…"*
  ⚑ **A fenced yard and a smoke-free home are hard gates that exclude many apartment families.**
- **Cost, quoted (Skilled Companion Plus):** *"There is a **$75 application fee**. There is another
  fee of **$3500 when you are matched up** with a Companion Plus Dog… This fee also includes eight
  weeks of free trial pet insurance. **After the first year, you will be eligible to adopt the dog
  for no charge.**"*
- ⚠⚠ **INTAKE IS ALSO CLOSED, quoted:** *"***PLEASE NOTE THAT WE ARE NOT ACCEPTING NEW APPLICANTS AT
  THIS TIME. PLEASE CHECK BACK HERE FOR UPDATES.***"* and *"…for a future date to be posted for when
  we will be open to accepting new application requests."*
- **A genuinely useful onward route the org publishes itself:** *"For a list of other accredited
  autism service dog providers please visit: **https://assistancedogsinternational.org/**"*
- **URLs:** `https://autismdogservices.ca/` **LOADED-OK** (29,916 b) · `/services/` **LOADED-OK**
  (which carries the catchment, the fees and the closure).
- **Contact:** 102 North Park St, Brantford ON N3R 4K1 · **(519) 722-2685** ·
  info@autismdogservices.ca · allison@autismdogservices.ca (catchment enquiries) · Mon–Fri 9–5.
- **Currency evidence:** a **March 2026** press item on the home page announcing the 2026 Ambassador
  (*"SOUTHWESTERN, ONTARIO, MARCH 2026"*), and 2026-dated images in `wp-content/uploads/2026/03/`.
- **Confidence:** **high**. **Already carried?** `grep -i "Autism Dog" data/*.csv` → **0**; zero pool
  files. **NEW.**

### AXIS 16 — the rest of the candidate set, disposed of
- **Lions Foundation of Canada Dog Guides (Oakville).** ⚠⚠ **`https://www.dogguides.com/` returns
  HTTP 200 with 41,650 bytes, and the body is a CLOUDFLARE "Sorry, you have been blocked" page**
  (*"You are unable to access wpenginepowered.com … Cloudflare Ray ID: a2ed1237a867a392"*). A
  status-only check records this as a healthy read. Via `r.jina.ai` I reached the navigation
  (`/get-a-dog-guide/`, `/about-us/faqs/` etc.) but **not** a catchment statement. **UNSETTLED — I
  did not establish whether its catchment names Waterloo, and I am not asserting either way.** Next
  step for a verifier: `r.jina.ai/https://www.dogguides.com/get-a-dog-guide/`. `grep` `data/` → 0.
- **K-9 Country Inn Working Service Dogs.** `https://www.k9countryinn.com/` → **`000`, no body.**
  Per the brief the next step after a failed domain probe is a **registry**, not another domain
  probe — **I did not have budget to run that registry leg, so this is NOT recorded as an absence.**
  Left explicitly open.
- **Thames Centre** — a municipality in Middlesex County, ~100 km from Waterloo. Not swept: outside
  any plausible catchment of a Waterloo family, and no service-dog body of that name surfaced.

---

# AXIS 2 — THE FRANCOPHONE AXIS

**The headline is a VERIFIED ABSENCE at the strongest possible grain — the law itself — corroborated
first-party by the region's own French-language health planning body. And it comes with the two
francophone organisations to route a family to instead.**

### ⭐⭐ VERIFIED ABSENCE — **Waterloo Region is NOT a designated area under the French Language Services Act.** Two independent legal sources plus a first-party corroboration.
The axis warns that *designation is a LEGAL STATUS — check the regulation*. I checked it.
1. **The Act's own SCHEDULE** (the designated-areas list), read from the last version that carried
   it — Wayback capture `20220201074039id_` of `ontario.ca/laws/statute/90f32`. **Full enumeration**
   (not a place-name grep — I read all 24 rows): Greater Sudbury · Hamilton (as at 31 Dec 2000) ·
   Ottawa · Toronto · Niagara (Port Colborne, Welland) · Peel (Brampton, Mississauga) · York
   (Markham) · Dundas · Essex · Frontenac (Kingston) · Glengarry · Kent · Middlesex (London) ·
   Prescott · Renfrew · Russell · **Simcoe (Penetanguishene, Tiny, Essa)** · Stormont · Algoma ·
   Cochrane · Kenora (Ignace) · Nipissing · Parry Sound (Callander) · Sudbury District · Thunder Bay
   · Timiskaming. **Neither Waterloo, Kitchener, Cambridge nor any Waterloo township appears.**
2. **O. Reg. 407/94 "DESIGNATION OF ADDITIONAL AREAS"** (LOADED-OK via `r.jina.ai`) — the *only*
   additional areas are **Brampton, Kingston, London, Markham, Sarnia, Peel, York**. Not Waterloo.
   **O. Reg. 793/21**, the most recent amendment (in force 01/11/2024), is also titled
   "DESIGNATION OF ADDITIONAL AREAS" and does not add it.
3. **O. Reg. 398/93 "DESIGNATION OF PUBLIC SERVICE AGENCIES"** (LOADED-OK via `r.jina.ai`,
   64,914 b) — **enumerated, not grepped for the area name**: **340 numbered entries, 303 distinct
   bodies.** No entry names Kitchener, Waterloo, Cambridge or a Waterloo township, and the
   region-scoped francophone bodies in it are all elsewhere (Estrie, Hamilton/Niagara, Grand
   Sudbury, Nipissing Ouest, Témiskaming, Kapuskasing, Timmins, Niagara). ⚑ The two whose *names*
   could be read as reaching this area — **"Carrefour des Femmes du Sud-Ouest de l'Ontario"** and
   **"Réseau-femmes du Sud-Ouest de l'Ontario"** — are the ones to check for a Waterloo catchment;
   `https://reseaufemmes.ca/` → **`000`**, `https://carrefourfemmes.on.ca/` → **200, 16,349 b** and
   I did not have budget to read its catchment. **Open, flagged, not asserted.**
4. ⭐ **FIRST-PARTY CORROBORATION from the region's own French-language health planning entity**,
   quoted verbatim from `entitesante2.ca/services/sources-en-sante/` under the heading **"Région
   Waterloo Wellington"**: *"**La grande Région de Waterloo ne figure pas sur la liste.**
   L'**Association des francophones de Kitchener-Waterloo (AFKW)** et le **Centre communautaire
   francophone de Cambridge (CCFC)** ont entrepris des démarches en février 2010 auprès de l'Office
   des Affaires francophones (OFA) pour que la Région de Waterloo obtienne cette désignation."*
   (= "The greater Region of Waterloo does not appear on the list"; AFKW and CCFC petitioned for
   designation in February 2010.) By contrast the same page names, for Hamilton Niagara, *"deux
   fournisseurs de services de santé… désignés"* — **Centre de santé communautaire Hamilton/Niagara**
   and **Foyer Richelieu Welland** — neither of which is in Waterloo Region.
   ⚠ **This page is STALE and I am flagging it rather than absorbing it:** it names *"la ministre
   déléguée aux Affaires francophones, Madame Madeleine Meilleur"*, who left that office in 2016.
   It is a valid first-party statement of non-designation as at that date; the e-Laws enumeration
   above is what makes it current.
- **The grain, stated:** the absence is asserted at the grain of **FLSA legal designation**, over the
  complete statutory list and the complete public-service-agency register. It is **not** a claim that
  no French-language service exists — see below.
- ⚑ **"No programme keyed to designation" ≠ "no help available."** What actually exists is real,
  and the routing answer is: **AFKW (Kitchener-Waterloo), CCFC (Cambridge), the two French school
  boards, and `lignesanteww.ca`.**

### ⚠⚠ A CLOSURE NOBODY IN THIS POOL HAS: **the six regional French-language health planning entities were ABOLISHED on 1 September 2025**, and Entité 2's site is still up
Quoted verbatim from `entitesante2.ca` (home page, "CPSSF" block): *"Le **Centre de planification des
services de santé en français** est opérationnel depuis le **1er septembre 2025**… **Le Centre
remplace les six entités régionales de planification des services de santé en langue française** qui
remplissaient leurs fonctions respectives depuis 2010. **Le personnel des six entités existantes a
été transféré au Centre** afin de minimiser les chevauchements et de réduire les charges
administratives. Pour plus d'information, visitez **www.cpssf.ca** ou contactez **Annie Boucher,
Directrice régionale** par courriel **annieboucher@cpssf.ca**."*
- **Which entity this was:** *"**Entité² – Entité de planification des services de santé en français
  pour les régions de Waterloo, Wellington, Hamilton, Niagara, Haldimand, Brant**"* — **this is the
  south-western/centre-south entity my brief asked me to find**, and it confirms the brief's warning:
  the *Réseau du mieux-être francophone du Nord de l'Ontario* is **not** this area's.
- ⚠ **`https://www.cpssf.ca/` → `000`, no body** from this host. So the successor's site could not be
  reached and the successor is NOT confirmed live by me — only asserted by the predecessor. The
  named human contact (**annieboucher@cpssf.ca**) is the durable artifact.
- **This is a textbook live-looking page for a body that has been folded up.** `entitesante2.ca` still
  serves a full site, 2026 copyright, a June-2025 AGM release. Anyone landing there today would take
  it for the operating body.
- **URLs:** `https://www.entitesante2.ca/` **LOADED-OK** (13,621 b) ·
  `/services/sources-en-sante/` **LOADED-OK** (40,473 b) · `/carte-regionale/` **LOADED-OK**
  (32,374 b, no in-area content). ⚠ `/les-services/` and `/ressources-en-sante/` (guessed) **404**;
  the real path is `/services/sources-en-sante/`, taken from the page's own hrefs.

### ⭐ Association des francophones de Kitchener-Waterloo (AFKW)
- **What it is:** the francophone community association for Kitchener-Waterloo; runs activities and
  publishes a French-language services directory for the area.
- **Which municipalities:** Kitchener and Waterloo (self-described *"Vivre en français au coeur de la
  diversité de KW"*).
- ⚠⚠ **A DOMAIN TRAP, MEASURED:** `https://www.afkw.org/` returns **HTTP 200 with a TWO-BYTE BODY.**
  The live site is **`https://afkw.ca/`** (200, 23,033 b). *(The org's own membership link still
  points at `afkw.org/adhesion/devenir-membre`.)* **Store `afkw.ca`.**
- **What it publishes that is useful to us** (`/services-en-francais`, LOADED-OK, 82,376 b): a
  first-party roster of **the French-language schools in Waterloo AND Wellington with addresses and
  phone numbers** — *"Dans les régions de Waterloo et Wellington nous avons 6 écoles élémentaires,
  2 écoles secondaires, qui enseignent exclusivement en français"* — CSC MonAvenir's
  **Cardinal-Léger** (345 The Country Way, Kitchener, 519-742-2261), **Mère-Élisabeth-Bruyère**
  (280 Glenridge Dr, Waterloo, 519-880-9859), **Saint-Noël-Chabanel** (640 Trico Dr, Cambridge,
  519-650-3219), **Saint-René-Goupil** (Guelph), secondary **Père-René-de-Galinée** (450 Maple Grove
  Rd, Cambridge, 519-650-9444); Viamonde's **l'Harmonie** (158 Bridgeport E, Waterloo, 519-746-7224),
  **L'Odyssée** (Guelph), secondary **David-Saint-Jacques** (80 Burlington Dr, Kitchener,
  226-215-3325). ⚑ **This is the per-school grain a francophone family needs and it is not in the
  pool** (`06_snowball_subB_seac.md` worked the boards' CCÉS committees, not their school lists).
- **Disability hook:** **NONE stated.** Per the brief this is **routing knowledge, not a row** — but
  it is the francophone door for this area, and the axis exists to find exactly that.
- **Currency evidence:** `wp-content/uploads/2026/06/Franco-Foire-2026-Apercu.png`, a live
  "Franco-Fête 2026" volunteer call, and an "États généraux de l'Ontario français" link.
- **Confidence:** high on existence and the school roster; **it is a LEAD, not a find** (no
  disability eligibility prose).
- **Already carried?** `grep -i "AFKW\|Association des francophones" data/*.csv` → 0.

### Centre communautaire francophone de Cambridge (CCFC)
- Named first-party by Entité 2 as one of the two bodies that petitioned for FLSA designation.
- ⚠ `https://www.ccfcambridge.ca/` (a **guessed** domain) → **`000`**. Per the rule, a failed domain
  guess is **not** evidence of absence and I am not asserting one. **Open lead for Cambridge.**

### ⭐ METHOD FIND — `lignesanteww.ca`, and the exact trap the axis names, measured
**`lignesanteww.ca` is a live, free, uncapped, non-211 French-language index covering this region**
— the French face of `wwhealthline.ca`, on the same `thehealthline.ca` ASP.NET platform, datestamped
**21 août 2026** on load. It carries the same region splitter (**Cambridge–Dumfries-Nord ·
Guelph–Puslinch · Wellington · Kitchener–Waterloo–Wellesley–Wilmot–Woolwich**) and French taxonomy
nodes including **"Personnes handicapées"**, **"Soins de relève"** (respite), **"Soins palliatifs et
de fin de vie"**, **"Mauvais traitements et agression sexuelle"** and **"Communautés autochtones"**.
⚠⚠ **AND HERE IS THE TRAP, DISPROVED FIRST-PARTY.** Its own "Avis-Langue française" page
(`/about.aspx`, LOADED-OK, 27,288 b) says: *"**Plus de 3000 services y sont énumérés**, décrivant les
organisations et programmes axés sur les personnes qui vivent dans les secteurs de Cambridge,
Kitchener-Waterloo, Guelph et Wellington."* — i.e. **it is the SAME 3,000-record database rendered in
French, not a list of French-language services.** A keyword sweep that treats a `lignesante*` hit as
a French *service* claim will be wrong every time. **The French interface is not a French service.**
This is precisely the axis's stated failure mode, and it is now measured rather than assumed.

### Francophone axis — what I did NOT do
- I did **not** work `cscmonavenir.ca` / `csviamonde.ca` family-services pages: `06_snowball_subB_seac.md`
  already carries both boards' **CCÉS/comité consultatif de l'éducation spécialisée** rosters, and
  redoing them is duplicate work. (Both domains re-probed live today: **200 / 22,274 b** and
  **200 / 17,933 b**. ✅ The parked-domain trap was avoided — I used `csviamonde.ca`, never `viamonde.ca`.)
- I did **not** find an **ACFO** chapter or a "Carrefour communautaire francophone" in the region.
  **This is NOT recorded as an absence** — I ran no own-site leg over an enumerated francophone
  provider set for the region, and I had no search budget left for it. The instruments a verifier
  should use are named in the hunt record.

---

# AXIS 18 — INSTITUTIONS AS PROVIDER SURFACES

### ⭐⭐ Conestoga College — Community Integration through Co-operative Education (CICE), Kitchener–Doon campus
**A two-year Ontario College Certificate designed for people with intellectual disabilities and
significant learning challenges, running in Kitchener, with published tuition — and it is in no
index as a disability service. This is the axis working exactly as intended.**
- **What it is, quoted:** *"The Community Integration through Co-operative Education (CICE) program
  is a **two-year program designed to provide individuals with exceptionalities and other
  significant learning challenges** the opportunity to experience college life and enhance their
  academic and vocational skills with **modified programming and support from Learning
  Strategists.**"*
- **What it actually contains, quoted:** *"core courses common to all CICE students in topics such as
  **human relations and communications, job skills, life skills, computer skills, and health and
  wellness**. Other courses will be drawn from a number of current programs… **intentionally modified
  to suit the unique learning needs of each individual**… students will participate in **work
  placements**… with the goal of **transitioning to volunteer or paid employment or further academic
  studies.**"*
- **Who runs it:** Conestoga College (public college; Academic School of **Community Services**).
- **Which municipality:** **Kitchener – Doon campus.** (Conestoga also has Cambridge, Waterloo,
  Guelph, Brantford, Ingersoll, Milton and Stratford campuses; **CICE is offered only at Doon**.)
- **Ages:** *"Ontario Secondary School Diploma (OSSD) or Ontario Secondary School Certificate (OSSC),
  or equivalent, **or 19 years of age or older**."*
- ⚠⚠ **READ FOR EXCLUSION — two admission criteria will disqualify a large share of the families who
  would most want this, and neither is in the title. Quoted:**
  *"**A level of independence that does not require constant support or supervision**"* and
  *"**The ability to manage transportation to the college and to any field placements or off-campus
  activities**."* Plus *"Demonstrated academic needs which require curriculum modifications in order
  to succeed"* and *"The ability to take part in an interview to determine program suitability."*
  ⚑ **A student who needs a support worker present, or who cannot travel independently, is out.**
  This is the same class as the measured "Developmental Disabilities Employment Skills" trap.
- **Cost — published to the line item.** 2026-27 Canadian, 2 terms: **Tuition $2,696.00 · Ancillary
  Fees $1,585.54 · Total $4,281.54 per year.** Ancillary detail includes CSI Extended Health & Dental
  $300, Work-Integrated Learning Documentation Fee $86, Technology Enhancement $110, Recreation/
  Athletics $70.50, and optional items ($70 Welcome Kit, $30 Events, $5 Sustainability, $4 Clubs).
  *"Additional costs for books and supplies may apply."* Plus a stated device requirement:
  *"This program requires you to have a device that meets certain specifications… this cost is in
  addition to the tuition & fees listed above."*
- **Placement prerequisites (a real barrier, quoted):** *"**TB Testing**: Evidence of current 2-step…
  **A Police Check for Vulnerable Sector Screening (VSS). Police Checks must be clear of any
  unpardoned criminal offences.** An unclear criminal record may result in the inability to
  participate in field placement/clinical… Students with criminal records are advised to meet with
  the program chair for academic counselling."*
- **How to apply, quoted:** *"**Apply online through ontariocolleges.ca. The CICE program will
  contact you to schedule an interview to determine suitability.**"* Domestic applicants may also
  apply by phone at **1-888-892-2228**.
- **URLs (child paths from the site's own sitemap, not guessed):**
  `https://www.conestogac.on.ca/fulltime/community-integration-through-co-operative-education/description?id=26778`
  **LOADED-OK** (122,904 b) ·
  `…/admissions?id=26778` **LOADED-OK** (97,115 b) · plus `/courses`, `/careers`, `/moreinfo` at the
  same `id`. `https://www.conestogac.on.ca/sitemap.xml` **LOADED-OK** (1,944,237 b).
  ⚠⚠ **THE GUESSED URL 404s WITH A 72,035-BYTE BODY:** `…/community-integration-through-cooperative-education`
  (no hyphen in "co-operative") returns a full-looking page that is a 404. The real slug is
  **`co-operative`**. *A 404 can carry 72 KB; a body is not a status.*
- **Contact:** **cice@conestogac.on.ca** · admissions@conestogac.on.ca · program **Code 1343**.
- **Currency evidence:** the intake selector on the live page reads **"AD | SEP 2026 | Kitchener –
  Doon"** and the fee table is headed *"the 2026-2027 academic year (September 2026 to August 2027)"*.
  ⚠ **But the description body is still headed "Program description - September 2023" and "Start:
  September 2023"** — the college is serving a 2023-vintage description under a 2026 intake. Quote
  the fees from the 2026-27 table, not the 2023 header.
- **Confidence:** **high**.
- **Already carried?** `grep -i "Conestoga" data/local_resources.csv data/programs.csv` → **0 and 0.**
  Six pool files mention Conestoga; **no pool file has a `###` heading for it** — nobody has read the
  college as a provider surface. **NEW.**
- ⭐ **A SECOND CONESTOGA ITEM, found in the same sitemap and not chased for budget:**
  `https://www.conestogac.on.ca/student-financial-services/awards/accessibility-registered-students`
  — an awards page **scoped to students registered with Accessible Learning**, i.e. disability-gated
  money. ⚠ It returned a **ZERO-BYTE body** to my fetch (a 200-class response with nothing in it).
  **Handed on as a live, named, high-value lead** — a bursary list keyed to disability registration is
  exactly the class Layer 1 wants. Sister page: `/about/college-initiatives/accessibility-at-conestoga`.
  Accessible Learning itself lives at `https://studentsuccess.conestogac.on.ca/accessible-learning`
  (**LOADED-OK**, 13,708 b) — ⚠ note the **different subdomain**; the guessed
  `conestogac.on.ca/accessibility-services` **redirects** there.

### ⚠⚠ AXIS 18 — A NAMING CORRECTION THAT AFFECTS TWO CARRIED POOL BLOCKS: **"Grand River Hospital" and "St. Mary's General" are now ONE body, `wrhn.ca`, and `grhosp.on.ca` IS DEAD**
`06_snowball.md` §"WCHC's own partner list" flagged this as *possible* naming drift and correctly
declined to assert it without the other side. **Here is the other side, measured 2026-08-21.**
- **What the pool carries:** `04_provlocal_subA_adp_odsp.md` §522 has a **"Grand River Hospital —
  Communication Technology Centre"** row; `01_municipal.md` also uses "Grand River Hospital".
- **What is measured now:** `https://www.grhosp.on.ca/` → **`000`, no body.** `https://grhosp.on.ca/`
  → **`000`.** `https://www.smgh.ca/` (St. Mary's General) → **302s to `https://www.wrhn.ca/`**.
  `https://www.wrhn.ca/` → **live**, titled *"Waterloo Regional Health Network (WRHN)"*, `r.jina.ai`
  reports **Published Time 2025-07-02**, logo asset dated `wp-content/uploads/2025/06/`.
  Corroborated by WCHC's partner page: *"**Waterloo Regional Health Network** offers the following at
  our sites: airways testing (Asthma, COPD), and mobile echocardiogram services."*
  And by the `wwhealthline` inpatient-palliative node, whose in-area record is
  **"Waterloo Regional Health Network (WRHN) — WRHN at Chicopee — Palliative Care"**.
- ⚑ **ACTION FOR THE VERIFIER: every carried URL on `grhosp.on.ca` or `smgh.ca` needs re-pointing to
  `wrhn.ca`, and the org name needs an alias.** Per the brief's relaunch rule, **a 404/000 after a
  merger means "URL moved", never "program ended"** — do not delete the Communication Technology
  Centre row, re-point it.
- **Also worth carrying:** WRHN publishes its site in **eleven languages** — English, Français,
  Español, Deutsch, Soomaaliga, Türkçe, العربية, ትግርኛ, 中文, فارسی, ਪੰਜਾਬੀ — which is a real access
  fact for a newcomer family. And the site currently carries a **security-incident** notice:
  *"Keeping your personal health information safe is very important to us. For patients who have
  questions about the **security incident**, please visit our frequently asked questions page."*
- ⚠⚠ **UNFINISHED, AND I AM NAMING THE INSTRUMENT SO THE NEXT AGENT DOES NOT REDISCOVER IT.**
  `https://www.wrhn.ca/` **403s to a plain shell fetch behind Cloudflare** (200-status body reading
  *"Sorry, you have been blocked… You are unable to access wpewaf.com"* — **another 200-that-is-a-block**).
  `r.jina.ai` clears it. But **the `/healthcare-services` programme list is a JS accordion**: jina
  surfaced only 11 children (cancer, cardiac ×5, chest unit, childbirth, children-and-youth ×2,
  emergency), `wp-json/wp/v2/pages?per_page=100` and `page-sitemap.xml` return **only ~70 URLs and
  do not include the service children**. **The hospital's outpatient / ABI / rehab / mental-health
  day-programme layer is therefore NOT enumerated and I do NOT record an absence for it.**
  Next instruments, in order: `https://www.wrhn.ca/resources-sitemap.xml` (its `lastmod` is
  **2026-08-21T18:00**, i.e. today — it is the live document layer), then the WordPress
  custom-post-type REST routes under `wp-json/wp/v2/` other than `pages`, then a real browser.

### Cambridge Memorial Hospital — confirmed a SEPARATE body from WRHN, and it is `cmh.org`
- `https://www.cmh.org/` → **200, 365,720 b**, and **verified by its body**: the page title reads
  *"Cambridge Memorial Hospital | Cambridge Memorial Hospital"* and it carries a live ED-volume
  notice (*"Emergency Departments are experiencing high volumes… Please be prepared to wait."*).
  ⚑ Worth recording *because* `cmh.org` is a bare three-letter `.org` that looks like a US hospital;
  I confirmed by body, not by name. **CMH did NOT merge into WRHN** — Waterloo Region has two
  independent hospital corporations. `grep -i "Cambridge Memorial" data/*.csv` → **0.**
- **Not enumerated:** its outpatient/rehab/mental-health day-programme list. **No absence claimed.**

### Institutions checked and disposed of, with the check
- **KidsAbility** — **already worked to real depth by the pool**, in 5 files with 11 `###` blocks
  (`04_provlocal_subB_children.md` has the OAP delivery agency, Foundational Family Services, CMEY/
  SCERTS, Entry to School, the **paused ABA service**, and the ASD Diagnostic Hub;
  `06_snowball.md` has the lending library and the Carol Shantz Bursary;
  `04_provlocal_subA_adp_odsp.md` has Seating & Mobility). **Deliberately not redone.** (0 rows in
  `data/` — it is a pool candidate, not a carried body.)
- **Langs** — in 10 pool files; `01_municipal.md` §290 establishes **North Dumfries Community Health
  Centre is a SATELLITE OF LANGS**, and `06_snowball.md` §604 has the township-delivery fact. Not
  redone. ⚑ One axis-18 cross-link I *can* add: **Langs Community Hub, 1145 Concession Road,
  Cambridge, is also Hospice Waterloo Region's Cambridge office and one of its two Day Away sites**
  (Hospice's own site-wide footer). One building, two organisations' services.
- **Woolwich Community Health Centre** — worked hard by `06_snowball.md` (System Navigation, the
  four sites incl. the New Hamburg/Wilmot site, the partner list) and `02_211index.md`. Not redone.
- **⚠⚠ THE TWO MENNONITE POPULATIONS — the programme exists, it is already in the pool, and I confirm
  the distinction rather than re-reporting it.** `06_snowball.md` §245 carries **Gesundheit Für
  Kinder (GFK)** at WCHC, and states its population in the source's own words: *"Since 1995, the
  Woolwich Community Health Centre has offered this prenatal/postpartum program for **Low German
  Speaking Mennonite (LGSM) women and children from Mexico and Latin America**."* **That is the
  Low-German-from-Latin-America population, NOT the Old Order community of Woolwich and Wellesley.**
  The two are one word apart and merging them misroutes families — the pool already states this
  correctly and I am corroborating, not correcting. (Woolwich Community Services' "Low German Family
  Support", `02_211index.md` §1, is the same LGSM population.) GFK carries **no disability
  eligibility prose** — LEAD, not a row.
- **Kitchener Downtown Community Health Centre** — appears in 1 pool file, 0 rows in `data/`.
  **Not swept by me; no absence claimed.**
- **University of Waterloo** — `https://uwaterloo.ca/accessability-services/` **LOADED-OK**
  (14,495 b). `grep` `data/` → 0; two pool files mention UW, **no `###` block anywhere**. I did not
  read it, the Centre for Bioengineering, or the UW autism research/clinic layer. **Explicitly
  UNSWEPT — no absence claimed.**
- **Wilfrid Laurier University** — **zero hits in `data/` AND zero across every pool file** — the
  only in-area institution with no mention anywhere. ⚠ `https://www.wlu.ca/services/accessible-learning/index.html`
  **404s** (redirects to a `/404/404.html` handler with the requested path echoed in the query
  string — a relaunch artefact; per the brief, **a 404 after a relaunch means "URL moved"**).
  **UNSWEPT, and the highest-value untouched institution in the area.**

---

# AXIS 7 — SEAC ROSTERS

⚠ **ALREADY DONE, BY A DIFFERENT MODALITY, TO A HIGH STANDARD.**
`06_snowball_subB_seac.md` (status COMPLETE, 2026-08-21, 59 KB) ran **all four boards** —
WRDSB (403 cleared via `r.jina.ai`), WCDSB (plain `curl --compressed`, 1,286,232 b), **Conseil
scolaire Viamonde** (⚠ it records avoiding the `viamonde.ca` parked-domain trap and using
`csviamonde.ca`) and **Csc MonAvenir** (CCÉS roster via `wp-json`). It produced 6 HIGH + 2 MEDIUM
finds, 4 edits to carried rows, 4 verified absences, and it identified the highest-yield artifact on
this axis: **the "Association Reports" block inside each monthly WRDSB SEAC minute PDF**, a dated
first-party programme calendar per member association.
**I did not re-extract any roster. Re-running it would have been duplicate work, not coverage.**
My contribution is the leg that file did not run: **the de-duplication check of every named member
association against `data/` and against the rest of the pool.** Below is that check, in full.

### The check — every association named on any of the four rosters, `grep`-ed against `data/local_resources.csv`, `data/programs.csv`, and `notes/w1_pool/waterloo/findings/`
| association (as named on a roster) | `local_resources` | `programs` | pool files |
|---|---|---|---|
| Autism Ontario – Waterloo Region | (carried; see the `loc_autism_ontario` EDIT in the SEAC file) | — | 6 |
| Easter Seals Ontario | **2** | **6** | 3 |
| Epilepsy South Central Ontario (K-W) | **1** | 0 | 3 |
| FASD ONE / FASD Ontario Network of Expertise | **0** | **0** | 1 |
| Learning Disabilities Association of Wellington County | **3** (org family) | 0 | 2 |
| Ontario Federation for Cerebral Palsy | **0** | **0** | 2 |
| Ontario Parents of Visually Impaired Children (OPVIC) | **0** | **0** | 1 |
| Waterloo Wellington / Waterloo Regional Down Syndrome Society | **5** | **7** | 6 |
| Waterloo Region Family Network | **0** | **0** | 7 |
| YMCA of Three Rivers | **0** | **0** | 5 |
| Association for Bright Children of Ontario | **1** | 0 | 2 |
| Tourette Syndrome Foundation of Canada (lapsed member) | **0** | **0** | 4 |
| VIEWS for the Visually Impaired | **0** | 6 (unrelated string matches) | 3 |
| VOICE for Hearing Impaired Children | **0** | **0** | 2 |
| International Dyslexia Association Ontario | **3** | **5** | 2 |
| Centre for ADHD Awareness (CADDAC) | **0** | **0** | 2 |
| Parents for Children's Mental Health (lapsed member) | **0** | **1** | 3 |
| **Waterloo Regional Police** (a SEAC seat on WCDSB) | **0** | **0** | 8 |
| Family and Children's Services of Waterloo Region | — | — | (in pool) |
| Carizon → **Camino Wellbeing + Mental Health** | — | — | (in pool, incl. the rename) |

**What the check yields:**
1. **Six associations hold a SEAC seat in this region and appear NOWHERE in `data/`:** **FASD ONE ·
   Ontario Federation for Cerebral Palsy · OPVIC · VOICE for Hearing Impaired Children · CADDAC
   (Centre for ADHD Awareness) · Tourette Syndrome Foundation of Canada.** All six are live
   domains (probed today: `ofcp.ca` 200/52,150 · `opvic.ca` 200/15,900 · `voicefordeafkids.com`
   200/11,143 · `caddac.ca` 200/43,231 · `idaontario.com` 200/27,449; ⚠ **`viewsontario.ca` → `000`**,
   a failed guess, not an absence). **`06_snowball_subB_seac.md` records a verified absence of a
   *local Waterloo delivery arm* for the provincial associations on the rosters, and I do not
   contradict that** — what I add is that the *provincial* bodies themselves are not carried at all,
   which is a different gap and a cheap one to close.
2. ⭐ **The most interesting single row on any roster: WCDSB seats the WATERLOO REGIONAL POLICE on
   its SEAC** (Amanda Hennig, 519-579-9668). Eight pool files mention the police, **zero rows in
   `data/`.** ⚑ **This is a live thread straight into the axis-13 *emergency-services registry*
   question** (a vulnerable-person registry held by police) — which is the **parent's** axis, so I
   am handing it over rather than working it: *the police service that would hold such a registry
   sits on a school board's special-education committee, and its named contact is published.*
3. **VIEWS is a naming hazard:** `grep -i "VIEWS"` returns 6 hits in `programs.csv` that are the
   ordinary English word, not the organisation. Anyone de-duplicating on that string will get a
   false positive.
4. **The two names for one Down Syndrome society** (*Waterloo Wellington* / *Waterloo Regional*,
   both at 519 896 4488) is already flagged in the SEAC file; the `data/` grep confirms we carry it
   under one name only, so **the alias is worth adding**.

