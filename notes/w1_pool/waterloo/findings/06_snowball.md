# Waterloo — 06_snowball (the agency snowball)

STATUS: IN PROGRESS (started 2026-08-21). Model: **Opus**.
Method: walk partner lists, referral pages, newsletters, annual reports and funder grantee
lists on agencies already known in this area, then one level deeper into whatever they name.

(Candidates appended below as they are verified. LEADS section at the bottom.)

---

## CANDIDATES

### Canadian Mental Health Association Waterloo Wellington (CMHA WW) — ADULT stream, Waterloo Region
- **What it is:** The area's CMHA branch — adult mental-health case management, assertive community
  treatment, justice supports, peer support and supportive housing, run from two Waterloo Region
  offices (Cambridge and Kitchener) plus four Wellington ones.
- **Who runs it:** Canadian Mental Health Association, Waterloo Wellington Branch — charity
  (Charitable Registration **11883 4183 RR0001**, published in its own site footer).
- **Which municipality/municipalities:** Cambridge and Kitchener offices; catchment named as
  Waterloo Region as a whole (see below). Wellington/Guelph offices are a different catchment.
- **Catchment (the source's words, and it is NOT uniform across streams):**
  - Adult peer support: *"Groups are for adult residents of Waterloo-Wellington ONLY. Unfortunately,
    we cannot accept participants from outside of **Waterloo Region**, Guelph and Wellington County."*
    (`/services/self-help-peer-support/`)
  - Locations page, verbatim: **"Waterloo Region — Cambridge … Programs & Services for Adults Living
    in Cambridge: FACTT, Here 24/7, Mental Health & Justice, Self-Help Peer Support Services, SOS
    (Specialized Medical Addictions & MH Outreach Services)"** and **"Kitchener … Programs & Services
    for Adult & Seniors Living in Kitchener/Waterloo: FACTT, IMPACT, Here 24/7, Mental Health &
    Justice, Self-Help & Peer Support, Skills for Safer Living, Seniors Services (IGSW)"**.
- **Disability hook:** *"Self Help & Peer Support services are provided BY people who experience
  mental health and/or substance use health or addiction challenges FOR people who experience mental
  health and/or substance use health or addiction challenges."* FACTT: *"a multidisciplinary
  team-based approach to support individuals living in the community who are dealing with
  significant mental health issues."* 1st Step: *"an assessment and treatment program for people who
  are experiencing a first episode of psychosis."*
- **Ages:** adult (the adult stream). Seniors Services (IGSW) sits alongside it in Kitchener.
- **Cost / value:** not published per-service on the pages read; peer support is drop-in group based.
- **How to apply:** Here 24/7, **1-844-437-3247** (the Waterloo Wellington access line) for most
  streams; branch line **1-844-CMHA-WW3**.
- **URLs:** `https://cmhaww.ca/` **LOADED-OK** · `/contactus/locations/` **LOADED-OK** (18,927 b) ·
  `/services/` **LOADED-OK** · `/services/adults/` **LOADED-OK** (17,531 b) ·
  `/services/self-help-peer-support/` **LOADED-OK** (19,490 b).
- **Contact:** Cambridge **9 Wellington St (Suite 3), Cambridge, ON N1R 3Y4**, fax 519-740-0461 ·
  Kitchener **55 King St W (2nd Floor), Kitchener, ON N2G 4W1**, fax 519-744-7066. Both from
  `/contactus/locations/`.
- **Currency evidence:** WordPress `modified` dates off `wp-json`: `/services/` 2026-06-25,
  `/contactus/locations/` 2026-04-24, `/find-info/family-caregiver-resources/` 2026-07-23,
  `/aboutus/board-of-directors/` 2026-08-17. Live August-2026 peer-support calendars are linked on
  the peer-support page. Site footer reads "© 2026 CMHA WW".
- **Confidence:** **HIGH** for existence, offices, contact and adult catchment.
- **Modality + provenance:** snowball — Woolwich Community Services' own
  `/mental-health-addictions-counselling` resource page → `here247.ca` → the CMHA WW branch site.
- **Already carried?** `grep -i "canadian mental health\|cmha" data/*.csv` returns CMHA rows for
  **Hamilton** and **Simcoe County** only. **No CMHA Waterloo Wellington row exists.** The pool files
  mention Here 24/7 in passing but carry **no block for the branch that operates it**. NEW.

### ⚠⚠ CMHA Waterloo Wellington's CHILDREN & YOUTH stream EXCLUDES Waterloo Region — read this before writing any CMHA row
This is the single most mis-writable fact I found. The branch is called **Waterloo Wellington** and a
family will reasonably assume the whole branch serves them. It does not.

- `/services/children-youth-families/` (**LOADED-OK**, 22,789 b), verbatim:
  **"Our services are provided in Guelph and Wellington County."** The listed services — Walk-In
  Clinic/Single Session, Strong Beginnings Clinic, Children's Crisis, Children's Mental Health
  Counselling and Treatment, Mental Health Consultation in Child Care, Youth Mental Health and
  Justice, Youth Outreach — all sit under that sentence.
- **Family Support Options (SSAH + MFTD)** `/services/children-youth-families/family-support-options/`
  (**LOADED-OK**, 26,461 b): *"Family Support Options offers a range of supports to families who are
  caring for a child, up to the age of 18, with a developmental or physical disability living in
  **Wellington County**"*, and the referral gate repeats it: *"if a child (ages birth to 17 years of
  age) is eligible … and the child lives in **Guelph and/or Wellington County**"*. Mail-in address
  234 St Patrick St E, Fergus. **A Waterloo Region family cannot use CMHA WW to administer SSAH.**
  ⭐ This independently CORROBORATES `04_provlocal.md`'s finding that Waterloo's SSAH delivery agent
  is an office in Mississauga — from the opposite side, on the neighbouring agency's own page.
- **Supporting Kids in Camp (SKIC)** `/services/children-youth-families/skic/` (**LOADED-OK**,
  21,614 b) — a free 1:1 camp support worker, *"no cost to families"*, funded by MCCSS, ages 6–17,
  *"Your child has two of the following: physical, cognitive, or behavioural challenges"*. Looks
  perfect for this population — **and the first eligibility bullet is "Your child lives in the
  Guelph-Wellington region"**, with *"We support day camps in the Guelph-Wellington region."*
  **OUT OF SCOPE for Waterloo.** Recorded because the name and the funder both invite the mistake.
- **Care and Treatment Education Programs (Pathway / Gateway)**
  `/services/children-youth-families/care-and-treatment-education-programs/` (**LOADED-OK**,
  18,672 b) — Section-23-style classroom treatment, ages 7–12, and: *"Children in both programs are
  in the **Upper Grand District School Board or Wellington Catholic District School Board**. They
  live in Guelph or Wellington County."* Not a Waterloo route.

**Writing instruction:** a CMHA WW row must be scoped to the ADULT (and seniors) stream for Waterloo
Region, and must NOT imply the children's, SSAH/MFTD, SKIC or Care-and-Treatment programs are
available here. Grain of the exclusion: CMHA WW's own service pages, per stream. Method: first-party
own-site read of every child-stream page, quoting the eligibility sentence in each.

### ⭐ SNOWBALL LEAD OUT OF CMHA — its supportive-housing partners
`/services/adults/` names the partnership explicitly: *"Supportive Housing … It is a collaborative
partnership with: **Stonehenge Therapeutic Community**, **Thresholds Homes and Supports**, **Dunara
Homes for** …"* (the sentence is truncated in the card teaser). Thresholds is already in the pool.
`grep -ic "Dunara\|Stonehenge" data/local_resources.csv data/programs.csv` → **0 / 0.** Both are
one-level-deeper candidates; see LEADS.

### Hospice Waterloo Region
- **What it is:** Free community hospice-palliative programs for anyone in Waterloo Region living
  with a life-threatening illness, their families and their caregivers — including a **caregiver
  respite day program** running in both Kitchener-Waterloo and Cambridge.
- **Who runs it:** Hospice Waterloo Region — charity, region-wide (accredited; publishes
  "Reports & Accreditations").
- **Which municipality/municipalities:** Head office in **Waterloo**; Cambridge office at the
  **Langs Community Hub**; the residential hospice (Cook Family Residence) is at the Waterloo site.
  Programs described as running "in Waterloo Region".
- **Catchment (source's words):** *"Hospice Waterloo Region offers all programs and services to
  residents of the **Region of Waterloo** at no charge."*
- **Disability hook / eligibility, quoted:** *"Hospice palliative care is appropriate for any patient
  / client and or family affected by a life-threatening illness due to **any diagnosis, with any
  prognosis, regardless of age**."* And: *"programs and services … designed to help and support
  individuals who are living with a life-threatening illness, their families, and their care
  providers."*
- **Ages:** ⭐ **no age gate — "regardless of age" is explicit.** Children's streams exist (Healing
  Little Hearts under Peer Support Groups; a Youth Volunteers stream).
- **Cost / value:** **free** — "at no charge", verbatim, on the FAQ page.
- **How to apply:** ⭐ **self-referral is explicitly allowed for community programs** —
  *"You or anyone you know (family, friend, healthcare professional) can refer you to Hospice
  Waterloo Region"* — **but not for a bed**: *"the referral for a hospice bed must come from your
  medical care team."* A form exists but *"Community members looking for help do not need to fill in
  a form."* Phone 519-743-4114.
- **Named programs read off `/client-services/`:** Volunteer Visiting (weekly in-home visits);
  **Day Away Program** — *"A weekly program … The Day Away program is offered in Kitchener-Waterloo
  and Cambridge"*; Complementary Therapies (massage, therapeutic touch, reflexology, reiki);
  **Transportation** — *"Volunteer Drivers available for medical appointments and hospice programs,
  for clients enrolled with HWR"*; Hair Salon; Vigiling; Legacy Activities; Bereavement Walking
  Group; One-to-One Bereavement Support; Professional Counselling.
- **URLs:** `https://www.hospicewaterloo.ca/` **LOADED-OK** · `/client-services/` **LOADED-OK**
  (48,438 b) · `/faqs/` **LOADED-OK** (47,918 b) · `/contact/` **LOADED-OK** (48,999 b) ·
  `/peer-support-groups/healing-little-hearts/` **LOADED-OK** (47,857 b).
- **Contact:** **100 Solstice Way, Waterloo, ON N2K 0G3 · 519-743-4114** (from `/client-services/`).
  **Cook Family Residence: 226-666-3547.** Cambridge office: **Langs Community Hub, 1145 Concession
  Road, Cambridge, ON N3H 4L5.**
- **Currency evidence:** `wp-json` `modified` dates — homepage 2026-08-07, `/peer-support-groups/`
  2026-07-30 with individual groups modified **2026-08-19 and 2026-08-20** (two days before this
  sweep), `/contact/` 2026-07-13, `/about-us/reports-accreditations/` 2026-06-26. A live 2026 event
  series (Hike for Hospice 2026, Handbags for Hospice) is on the site.
- **Confidence:** **HIGH.**
- **Modality + provenance:** snowball — Woolwich Community Services' `/adults-seniors-and-families`
  resource page named a "Woolwich Wellesley Hospice" and linked a CHPCA directory listing, which
  separated the township hospice (a Woolwich CHC programme) from the regional body; the regional
  body's own site then verified.
- **Already carried?** `grep -i hospice data/*.csv` → rows for **Darling Home for Kids, Matthews
  House (Alliston), Hope House (Aurora), Margaret Bahen (Newmarket)** — all other areas. **No
  Waterloo hospice row.** The whole pool mentions "hospice" **zero** times. NEW.

### Waterloo Region Family Network — Coffee Club
- **What it is:** A free drop-in social group for youth and adults with disabilities, in person twice
  a month and on Zoom weekly.
- **Who runs it:** Waterloo Region Family Network (WRFN) — charity, region-wide.
- **Which municipality/municipalities:** WRFN is at 500 Hallmark Drive, Waterloo (the KidsAbility
  Waterloo building). Region-wide membership.
- **Catchment:** WRFN describes itself as *"the go-to resource and trusted voice for families with
  special needs"* in **Waterloo Region**.
- **Disability hook (quoted):** *"This drop-in social group is **open to people with disabilities who
  are age 16 and older**."*
- **Ages:** **16+** — squarely in the 0–65 window and, notably, it is one of very few things in this
  area open to a 16–17-year-old alongside adults.
- **Cost / value:** drop-in; no fee published on the page.
- **How to apply:** drop in. *"Coffee Club meets in person two Mondays each month from 7 to 9 pm …
  Coffee Club also meets virtually every Thursday from 3 to 4 pm."* Facilitator named on the page
  (Carmen Sutherland); a phone number 519-500-7153 appears in the same block.
- **URLs:** `https://wrfn.info/Programs.htm` **LOADED-OK via browser** — ⚠ `curl` and `r.jina.ai`
  both get **HTTP 403 / a bot-verification interstitial**; see the hunt record.
- **Contact:** 500 Hallmark Drive, Waterloo, ON N2K 3P5 · **519.886.9150** · info@wrfn.info
  (from `Supports.htm`).
- **Currency evidence:** the site carries "Strategic Priorities 2024–2028" and an "Evening of
  Elegance **2026**" page in its live nav.
- **Confidence:** **HIGH** for the programme; medium on cost (not stated).
- **Modality + provenance:** snowball — WRFN reached from Woolwich Community Services' resource
  chain, then its own `Supports → Programs` page.
- **Already carried?** WRFN the ORG is already in the pool (`02_211index`, id 216090, with Education
  Support and Family Resource Coach). **Coffee Club is not** — `grep` of `data/` for "Coffee Club" → 0.

### Waterloo Region Family Network — School Issues Support Group
- **What it is:** A monthly peer-led support group for parents dealing with school problems affecting
  a child with exceptionalities.
- **Who runs it:** WRFN — charity.
- **Which municipality/municipalities:** Waterloo Region-wide (WRFN, Waterloo).
- **Disability hook (quoted):** *"This peer-led group provides support, advice and a safe environment
  for parents who have questions or concerns about school issues affecting their **children with
  exceptionalities**."* ("Exceptionality" is the Ontario special-education term — the hook is stated,
  not inferred.)
- **Ages:** parents/caregivers of school-age children.
- **Cost / value:** not published.
- **How to apply:** *"Please email lisa.cook@wrfn.info to join the next meeting."* Meetings *"monthly
  on the last Wednesday evening from 7 - 8:30 pm."*
- **URLs:** `https://wrfn.info/Programs.htm` **LOADED-OK via browser** (403 to curl).
- **Confidence:** **HIGH** for existence and route.
- **Already carried?** 0 in `data/`; not in the pool.

### Waterloo Region Family Network — "A New Chapter: Families Moving Forward" + the Caregiver Guide
- **What it is:** A peer-led future-planning group for parents/caregivers of an **adult (18+) family
  member with a lifelong disability**, plus a free written Caregiver Guide the group produced.
- **Who runs it:** WRFN, through an "A New Chapter Planning Team" — charity.
- **Which municipality/municipalities:** Waterloo Region-wide.
- **Disability hook (quoted):** *"This peer-led group is for parents/caregivers interested in
  preparing for the future of their **youth/adult (18+) family member with a lifelong disability**."*
- **Ages:** the family member is 18+; the participants are the caregivers.
- **Cost / value:** the Guide is downloadable in PDF and .doc at no stated cost.
- **How to apply:** email **ANC@wrfn.info** (published as a heading on `Programs.htm`).
- **Currency evidence:** *"Since 2021, A New Chapter's Planning Team has been working on the
  Caregiver Guide"* — a dated, continuing initiative with a live download page.
- **URLs:** `https://wrfn.info/Programs.htm` and `https://wrfn.info/a-new-chapter-caregiver-guide`
  — both **LOADED-OK via browser**, both **403 to curl**.
- **Confidence:** **HIGH.**
- **Already carried?** 0 in `data/`; not in the pool.
- **Why it matters here:** the DSO Central West Year in Review says Waterloo Region declared **0
  respite resources against 713 requests** and had **220 people waiting for an application package**.
  A free, peer-run future-planning group and a written guide is not a substitute for service — but it
  is one of the very few things a family on that waitlist can actually reach this month.

### Woolwich Community Health Centre — System Navigation (the three-township navigation door)
- **What it is:** A free system-navigator who will connect any resident of the three western
  townships to community and social supports, and help fill in the forms.
- **Who runs it:** Woolwich Community Health Centre (WCHC) — charity / Ontario Health-funded CHC.
- **Which municipality/municipalities:** **Woolwich, Wellesley and Wilmot** — all three, named.
- **Catchment (source's words):** *"System navigation is available to **anyone** living within the
  Townships of Woolwich, Wellesley, and Wilmot."*
- **Disability hook:** ⚠ **there is none stated, and that is the finding.** This is a UNIVERSAL
  service, not a disability-gated one. Per the brief's absence rule ("a universal service is not an
  absence"), it belongs in the pool as *the* answer for a township family who cannot find a
  disability-specific door: *"Referrals to additional health care services such as dietitians, or
  mental health counsellors … Assistance with completing forms for things such as Ontario Works or
  Canada Pension Plans … Connecting with transportation assistance for medical appointments or
  recreational needs."* The CPP form help is the closest thing to a disability hook — CPP-Disability
  applications are the hard form in this population — but the page says "Canada Pension Plans", not
  CPP-D, so do not over-read it.
- **Ages:** none published.
- **Cost / value:** free (no fee mentioned; CHC services are not billed).
- **How to apply:** *"please call **519-664-3794 ext. 237**."*
- **URLs:** `https://wchc.on.ca/community-programs/system-navigation/` **LOADED-OK** (12,055 b);
  a duplicate at `/registered-client-services/system-navigation/` also exists.
  `https://wchc.on.ca/sitemap_index.xml` → `page-sitemap.xml` **LOADED-OK**, 58 pages with lastmods.
  ⚠ `https://wchc.on.ca/wp-json/wp/v2/pages` returns **HTTP 401** — the REST route is authenticated
  on this host; the Yoast sitemap is the way in.
- **Contact:** see the four sites below.
- **Currency evidence:** sitemap `lastmod` **2026-04-13** on both system-navigation pages.
- **Confidence:** **HIGH** for existence/catchment/route; the disability relevance is
  routing-knowledge, not a hook.
- **Modality + provenance:** snowball — WCS resource page → `wchc.on.ca` → its Yoast page sitemap.
- **Already carried?** WCHC the ORG is in the pool (id 208343). System Navigation is not; the pool
  mentions "system navigation" **zero** times.

### ⭐ Woolwich Community Health Centre — Gesundheit Für Kinder (GFK)
**Recorded as a LEAD on the six-test bar (no disability hook), but as a HIGH-VALUE WRITING FACT.**
- **What it is:** A prenatal/postpartum health programme delivered in **Low German**, running since
  1995, funded by the Public Health Agency of Canada as a Canadian Prenatal Nutrition Program site.
- **Catchment / population, quoted:** *"Since 1995, the Woolwich Community Health Centre has offered
  this prenatal/postpartum program for **Low German Speaking Mennonite (LGSM) women and children from
  Mexico and Latin America**."* *"The program runs in St. Jacobs on Wednesday mornings. Participants
  are those from the LGSM community who are pregnant, postpartum or have young children.
  **Childcare is provided for 3-5 year olds. Transportation to the program may be available.**
  Translation services are provided. Families may access a **pediatric nurse practitioner** during the
  program."* Topics include "Mental Health" and "Child Health".
- ⚠⚠ **THE DISTINCTION THAT MATTERS AND THAT PHASE A'S FRAMING WOULD BLUR.** Phase A established the
  **Old Order Mennonite** population of Woolwich and Wellesley as a structural fact. **GFK is not for
  them.** It is for **Low German Speaking Mennonites from Mexico and Latin America** — a different
  community, a different migration history, a different language situation. Waterloo Region contains
  BOTH. A row that treats "Mennonite" as one population will send an Old Order family in Elmira to a
  Spanish/Low-German migrant health programme, and will imply the Old Order community has a
  first-party service instrument when what exists is this one, aimed elsewhere. **Two populations,
  two programmes, do not merge them.** (Woolwich Community Services' separately-carried "Low German
  Family Support", `02_211index.md` §1, is the same LGSM population — not the Old Order one.)
- **URLs:** `https://wchc.on.ca/community-programs/gesundheit-fur-kinder-gfk/` **LOADED-OK**
  (12,836 b). Sitemap `lastmod` **2026-01-14**.
- **Confidence:** HIGH on the facts, and it is a LEAD not a find because no disability eligibility
  prose exists.

### ⚠ Woolwich Community Health Centre now has FOUR sites, and the fourth is in WILMOT
Read verbatim off the site footer on every page loaded (and from `/about/service-delivery-partnerships/`):
- **WCHC – New Hamburg Site, 145 Peel Street, New Hamburg, ON N3A 1E7 *(Temporary Location)*** — this
  is in the **Township of Wilmot**, and it is not in the site's own `page-sitemap.xml` location list
  (only Wellesley, St. Jacobs and Linwood have location pages). A sitemap-only enumeration misses it.
- WCHC – St. Jacobs Site, 10 Parkside Drive, P.O. Box 370, St. Jacobs, ON N0B 2N0 · (519) 664-3794 ·
  fax (519) 664-2182
- WCHC – Wellesley Site, 1401 Queen's Bush Rd., P.O. Box 187, Wellesley, ON N0B 2T0 · (519) 656-9025 ·
  fax (519) 656-9027
- **WCHC – Linwood Site, 3777 Manser Road, Linwood, ON N0B 2A0** — ⚠ cross-reference: **N0B 2A0 is the
  exact postal code Phase A found routing to Ontario Health atHome SOUTH WEST, not Waterloo
  Wellington.** So the CHC has a site in the one Wellesley community whose home-care region is in
  doubt. Worth carrying together.
The pool carries WCHC (id 208343) and "Wellesley Township CHC" (id 208347) as separate bodies. On the
CHC's own site they are **one organisation with four sites** — check that before authoring two rows.

### ⭐ SNOWBALL OUTPUT — WCHC's own partner list (`/about/service-delivery-partnerships/`, LOADED-OK, 12,323 b)
Quoted premise: *"One way that WCHC partners with other agencies is by providing office or meeting
space at one or more of our three sites. This way, other agencies can have a physical presence in a
rural township where they don't have an office."* Agencies named as delivering AT WCHC sites:
- **Waterloo Region Public Health** — well-water testing drop-off (St. Jacobs only, Tuesdays
  9:00 a.m.–4:30 p.m.), the **Healthy Smiles Program**, and the **Ontario Seniors Dental Care Program**.
- **Langs** — *"Langs funds the Community Diabetes Program"* (Langs is already in the pool; this is a
  township-delivery fact about it that the pool does not have).
- **Public Health Agency of Canada** — funds GFK.
- ⚠ **"Waterloo Regional Health Network offers the following at our sites: airways testing (Asthma,
  COPD), and mobile echocardiogram services."** **Waterloo Regional Health Network** is the
  post-merger name of the Grand River Hospital / St. Mary's entity. `01_municipal.md` and
  `04_provlocal_subA_adp_odsp.md` carry **"Grand River Hospital"**. Flagged for the orchestrator as a
  possible naming-drift issue, **not** asserted as a correction — I did not open a hospital-side page
  to quote the other side, and the correction rule requires both.
- Four **tenant** services at St. Jacobs, explicitly *"not managed by WCHC"*: Martin's Guardian
  Pharmacy, St. Jacobs Midwives, St. Jacobs Naturopathic Clinic, St. Jacobs Dental Care. Private
  businesses — out of scope, recorded so nobody re-sweeps them.

### ⚠ Wellesley Hospice / Woolwich Community Health Centre — a directory record I could NOT confirm first-party
- The Canadian Hospice Palliative Care Association's directory carries
  **"Wellesley Hospice / Woolwich Community Health Centre"**, *"Age groups served: Adults"*,
  **10 Parkside Drive, St. Jacobs, Ontario N0B 2N0 · (519) 664-3794 · fax (519) 664–2182** —
  i.e. WCHC's St. Jacobs address and main line.
  `https://www.chpca.ca/listing/wellesley-hospice-woolwich-community-health-centre/` **LOADED-OK**
  (28,046 b). CHPCA site footer reads **"© 2024"**.
- ⚠ **WCHC's own site does not mention a hospice anywhere I could reach** — not in the 58-page
  `page-sitemap.xml`, not on `/community-programs/`, and **not on its own
  `/about/service-delivery-partnerships/` page**, which is precisely where a hosted partner programme
  would be listed and which was updated 2026-07-29.
- **Disposition: UNSETTLED, leaning stale.** Grain: WCHC's own published programme and partner lists.
  Method: full Yoast sitemap enumeration plus a first-party partnerships page read. This is exactly
  the brief's "a provider registry is STRONG for existence, WEAK for currency" case, and I have not
  phoned. **Do not write a Wellesley Hospice row on the CHPCA record alone**; and equally, do not
  record it as ended — 519-664-3794 settles it in one call.

### ⭐ KidsAbility Resource Centre — an equipment and materials lending library OPEN TO NON-CLIENTS
- **What it is:** A free lending library of over 6,000 items — including **therapy equipment
  (standers, walkers, wheelchairs), augmentative communication devices**, books, games and toys —
  that you may borrow **without being a KidsAbility client**.
- **Who runs it:** KidsAbility Centre for Child Development (the region's CTC) — charity.
- **Which municipality/municipalities:** pick-up at **Kitchener, Cambridge, Waterloo** (and Guelph,
  outside this area) — the four sites are named on the borrowing instructions.
- **Catchment:** KidsAbility's, i.e. Waterloo Region + Guelph-Wellington.
- **Disability hook (quoted):** *"Our resources include a wide selection of books, games, toys, and
  augmentative devices. In addition, we have a wide range of **therapy equipment, such as standers,
  walkers, wheelchairs, and more**!"*
- **⭐ The line that makes this valuable, verbatim:** *"Did you know that you have access to over
  6,000 resources in our resource centre at no cost and that **you do not need to be a client** to
  use these resources?"*
- **Ages:** not gated on the page.
- **Cost / value:** **free.** Borrow up to 4 items for 2 weeks, extendable by 1 week by emailing
  rcentre@kidsability.ca.
- **How to apply:** set up a Resource Centre account — on-site with the receptionist, or via the
  online form. Online browse + in-person pick-up is also offered; email naming which of Guelph,
  Kitchener, Cambridge or Waterloo you want to collect from.
- **⚠ Published restriction, read for exclusions:** *"The Resource Centre is not staffed by
  therapists. Families are welcome to access any materials they wish from the Resource Centre
  **except for therapeutic equipment. For therapeutic equipment such as walkers, bikes, sledges,
  wheelchairs, etc., please consult with your therapist.**"* So the non-client access is real for
  books/toys/AAC browsing, and **gated behind a therapist for the equipment itself.** Do not write
  "borrow a wheelchair with no referral."
- **URLs:** `https://www.kidsability.ca/resource-centre/` **LOADED-OK** (75,141 b) ·
  `https://www.kidsability.ca/sitemap_index.xml` **LOADED-OK** (15,848 b, a flat urlset).
  ⚠ `https://www.kidsability.ca/parent-caregiver-resources/` **404** — guessed from WRFN's prose;
  the live path is `/resource-centre/`. `/apply-for-a-bursary/` **404** likewise; the live path is
  `/get-involved-give/carol-shantz-bursary-award/`.
- **Contact:** rcentre@kidsability.ca; org line 519-886-8886 / 1-888-372-2259.
- **Currency evidence:** site footer "Copyright © 2026 KidsAbility"; the sitemap carries 2026 news
  items (e.g. a June 2026 Rotary Club of Waterloo partnership piece).
- **Confidence:** **HIGH.**
- **Modality + provenance:** snowball — WRFN's `Resources.htm` says *"KidsAbility hosted a series of
  workshops to inform parents & caregivers of the inclusive and accessible summer camp options in
  Waterloo Region and beyond … on their Parent & Caregiver Resources page"*; chasing that page gave
  a 404 and the sitemap gave the real one.
- **Already carried?** KidsAbility is in the pool extensively (OAP, FFS, CMEY, ETS, SBRS, SPOT,
  Seating & Mobility). **The Resource Centre is not in any pool file** and `grep` of `data/` for
  "resource centre" finds nothing for this org. NEW.

### KidsAbility Foundation — Carol Shantz Bursary Award
- **What it is:** A post-secondary bursary of **at least $1,000** for KidsAbility client youth and
  alumni going on to college, university or trade school.
- **Who runs it:** KidsAbility Foundation — charity. *"administered by KidsAbility Foundation for
  over 20 years."*
- **Which municipality/municipalities:** KidsAbility's catchment (Waterloo Region + Guelph-Wellington).
- **Disability hook:** the eligibility gate is being a **KidsAbility current client youth or alum** —
  i.e. a child who has received children's-treatment-centre services. *"It's for you—KidsAbility
  current client youth and alum—who show effort, perseverance, and determination to reach your goals
  and realize your learning potential."*
- **Ages:** high-school graduates heading to post-secondary, *"whether you're heading into first-year
  in September or already a returning student"*.
- **Cost / value:** **a minimum of $1,000**, verbatim.
- **How to apply:** download the Bursary Information Sheet (PDF) and complete the Bursary Digital
  Application Form; send it and supporting documents to **foundationoffice@kidsability.ca**.
  *"Even if you haven't yet received your post-secondary acceptance letter, we want to hear from you."*
- **URLs:** `https://www.kidsability.ca/get-involved-give/carol-shantz-bursary-award/`
  **LOADED-OK** (69,335 b).
- **Currency evidence:** ⭐ **"Applications are now open until April 24, 2026."** A dated, open
  application window on the page itself. The sitemap also carries
  `/2026/06/celebrating-the-2026-kidsability-foundation-bursary-recipients/`.
- **Confidence:** **HIGH.**
- **Modality + provenance:** snowball — KidsAbility sitemap enumeration off the WRFN trail.
- **Already carried?** 0 in `data/`; not in any pool file.
- ⚠ **Sibling overlap flagged:** sub-agent B found four separate **Waterloo Wellington Down Syndrome
  Society** bursaries. These are different instruments from different bodies — four WWDSS + this one
  = five local disability bursaries in this area. Do not merge them.

### Woolwich Counselling Centre — ADHD Services, and the ODSP fee hook
This completes the seam sub-agent A flagged as "one page from being a township find". The ORG appears
in `03_cmsm_subB_children.md` (Quick Response Counselling); **the ADHD stream, the fee mechanics and
the three sites do not.**
- **What it is:** Occupational-therapy-led ADHD support for adults and children, from a rural
  township counselling charity, on a sliding scale with an explicit ODSP-funded route.
- **Who runs it:** Woolwich Counselling Centre — charity, Charitable Registration **11930 2099 RR0001**.
- **Which municipality/municipalities:** **Woolwich** (Elmira and St. Jacobs sites, plus Breslau) —
  three sites, all inside Woolwich Township.
- **Catchment (source's words):** the free-first-session offer names it precisely — *"if you are a
  resident of **Woolwich or Wellesley Township**"*. Fee-paying service is not geographically gated
  on the page.
- **Disability hook (quoted, two independent ones):**
  1. The service itself: *"Adults with **Attention-Deficit/Hyperactivity Disorder (ADHD)** … may find
     it challenging to manage their emotions, build and maintain relationships, handle work or school
     tasks"*; the OT works on *"executive function skills like time management, planning, prioritizing,
     and organization"* and *"coping tools for sensory issues (like feeling overwhelmed by sounds or
     textures)"*. A children's stream is on the same page.
  2. ⭐ The fee page states an **ODSP-recipient funding route**: *"we … offer **subsidized or funded
     counselling provided through specific programs such as some doctor's referrals, Ontario Works,
     **Ontario Disability Support Program**, or Victim's Services**."* That is the brief's
     "income-based WITH a disability hook" test met explicitly.
- **Ages:** adults and children (two sections on the page).
- **Cost / value:** *"fees are calculated on a sliding scale according to family income and number of
  family members"*; covered under most extended health benefits and various EAPs; **free first
  session for Woolwich or Wellesley residents with no other funding source**; 24-hour cancellation
  policy with full fee charged for a no-show.
- **How to apply:** phone **519-669-8651**, or the contact form; info@woolwichcounselling.org.
- **URLs:** `/adhd-services/` **LOADED-OK** (168,901 b) · `/fees/` **LOADED-OK** (152,464 b) ·
  `/contact-us/` **LOADED-OK** · `/sitemap_index.xml` → `/page-sitemap.xml` **LOADED-OK**, 38 pages
  with lastmods.
- **Contact / three sites, all first-party from `/contact-us/`:**
  **Elmira 65 Memorial Ave, Elmira, ON N3B 2R9** (free parking) ·
  **Breslau 10 Dolman St, Breslau, ON N0B 1M0 (inside Achieve Balance)** ·
  **St. Jacobs 1440 King St N, Unit 5, St. Jacobs, ON N0B 2N0 (inside Hallow Wellness)**.
  Hours Mon–Thu 9 a.m.–8 p.m., Fri 9:30 a.m.–3:30 p.m., closed weekends. Fax 519-669-0980.
- **Currency evidence:** sitemap `lastmod` — `/adhd-services/` **2025-02-25**, `/contact-us/`
  **2026-01-06**, `/about-us/our-staff/` **2026-04-09**, `/upcoming-events/` **2026-08-21** (the day
  of this sweep). Footer "Copyright © Woolwich Counselling Services 2026".
- **Confidence:** **HIGH.**
- **Already carried?** `grep -i "woolwich counselling" data/*.csv` → **0**.

### ⚠ Woolwich Counselling Centre — Autism Services is a LIVE PAGE WITH NO PROGRAM ON IT
`https://woolwichcounselling.org/autism-services/` returns **HTTP 200, 143,491 bytes**, sits in the
site's own sitemap with `lastmod` **2024-09-20**, and its entire body content is:
> *"Autism Services — Information on our Autism Services coming soon!"*
Nothing else. Two years old. This is the brief's test 6 in its purest form — **a page that exists is
not evidence that a program runs**, and here the page itself says so if you read the body rather than
the URL. **Do not author an autism row for this agency.** Recorded so a later name-search on
"autism + Woolwich" does not produce one.

---

## EDITS TO CARRIED ROWS (both sides quoted, per the correction rule)
**Timestamp guard run first:** `git log --oneline -3 -- data/local_resources.csv` → see the hunt
record; both rows below are live in the current W1/R1 head, not stale artifacts.

### EDIT CANDIDATE — `loc_bob_rumball_milton` / `loc_bob_rumball_toronto`: the province lists Bob Rumball as a **Waterloo Region** MCCSS-funded agency
- **The source's claim.** `https://www.dsontario.ca/funded-services` (**LOADED-OK**, 73,072 b),
  under **"DSO Central West Region → Waterloo Region:"**, lists eleven agencies, and the second is
  **"Bob Rumball Canadian Centre of Excellence for the Deaf."** The same page lists it under Peel,
  Halton, Wellington and Dufferin — i.e. all five Central West counties.
- **The value we carry.** `loc_bob_rumball_milton`: `serves_municipalities` = **`Milton`**;
  `service_system_region` = **`Region of Halton`**; notes: *"Stated catchment 'Burlington to
  Guelph'."* `loc_bob_rumball_toronto`: `serves_municipalities` = **`Toronto`**. **Neither mentions
  Waterloo, Kitchener, Cambridge or any township.**
- **⚠ THE COUNTER-EVIDENCE, and it is why I am filing this as a CANDIDATE, not a correction.**
  The organisation's **own site never says Waterloo**. `https://www.bobrumball.org/wp-json/wp/v2/search?search=Waterloo`
  returns **`[]`** — an empty result set across the whole 97-page site. `/contact-us/`
  (**LOADED-OK**, 23,274 b) lists exactly four locations: North York (2395 Bayview Ave), Milton
  (7801 No. 5 Sideroad), Barrie (1 Royal Parkside Drive) and Parry Sound. `/adult-developmental-services/`
  describes the population — *"Tailored programs for Deaf, deafened and Hard of Hearing individuals
  who also have a developmental disability and/or dual diagnosis"* — with no geography at all.
- **Disposition.** A provincial register is **STRONG for existence and catchment, WEAK for currency**,
  and here it is the only side asserting Waterloo. **Do not silently extend the row.** The likely
  truth is that Bob Rumball takes DSO Central West referrals region-wide and delivers from Milton /
  North York — which would be a *catchment* extension without a *site* in Waterloo, and the row
  should say so in those words. **One call to 416-449-9651 settles it.** I did not phone.
- ⭐ **A free, clean correction on the same row while we are here.** Our `loc_bob_rumball_milton`
  `address` field reads **"Milton, ON"** — no street. The organisation's own `/contact-us/` page
  publishes **"Milton — 7801 No. 5 Sideroad, Milton, ON, CA"**. Both sides quoted; this one is
  unambiguous and does not depend on the register.

### ✅ NOT AN EDIT — `loc_kerrys_place`'s omission of Waterloo is CORRECT, and here is the evidence to stop someone "fixing" it
`loc_kerrys_place` carries 31 municipalities across Toronto, York, Peel and Simcoe, and **no Waterloo
municipality**. Kerry's Place is province-wide and a later agent will be tempted to add Waterloo.
**The province's own funded-agency register lists Kerry's Place Autism Services under Peel, Halton,
Wellington AND Dufferin — every other DSO Central West county — and NOT under Waterloo Region.**
Grain: MCCSS-funded adult developmental services, by county, as DSO publishes them. Method: full
enumeration of the page's eleven regional blocks. This does not prove Kerry's Place has no presence
here in any form; it proves the province does not name it as a Waterloo funded agency, which is the
grain our `serves_municipalities` column is about.

### ✅ RESOLVED — `01_municipal_hunt.md` open question 7, the Wilmot resource centre name/domain mismatch
The open question was: *"The `wilmotfamilyresourcecentre.ca` name/domain mismatch — the Township calls
it 'Wilmot & Wellesley Resource Centre' and links a domain saying 'family resource centre.' Not
resolved; do not assume either name."*
**Resolved by following the redirect.** `https://www.wilmotfamilyresourcecentre.ca/` **301s to
`https://wilmotwellesleyrc.ca/`** (curl `--compressed -L`, final effective URL recorded,
119,163 bytes). The organisation renamed and moved; the old name is a live alias, the new canonical
domain is **`wilmotwellesleyrc.ca`**, and its own page is titled *"About Wilmot & Wellesley Resource
Centre"*. `wp-json` enumeration of the new site returns **30 pages** with modified dates from
2024-10 to **2026-08-06**.
⚠ **And a stale referral falls out of it:** Woolwich Community Services' live
`/children-and-youth-resources` page still links
`https://wilmotfamilyresourcecentre.wordpress.com/programs-services/rory-project-2/`, which returns
**HTTP 404** ("Oops! That page can't be found"). The **"Rory Project"** appears nowhere on the new
site's 30-page list. Recorded as an unresolved former programme — **not** as a verified ending; I did
not check Wayback for it.

---

## LEADS (short of the six-test bar — do not ship without more work)

- **Stonehenge Therapeutic Community** — named by CMHA WW as a supportive-housing partner.
  `https://www.stonehengetc.com/` **LOADED-OK** (52,552 b); its address is **Guelph, ON N1H 7X3** and
  its territorial acknowledgement is Guelph-specific. Sub-agent A independently found that CMHA's
  supportive-housing page is **Wellington-only despite the Waterloo-Wellington branding**. **Checked
  and ruled OUT for Waterloo** on both legs. `grep` of `data/` → 0. Recorded so nobody re-sweeps it.
- **Dunara Homes for Recovery** — the third CMHA supportive-housing partner. `dunara.ca` and
  `dunarahomes.ca` **both fail to connect (curl 000)**. Per the brief, the next step is a REGISTRY,
  not another domain probe — I did not have budget to run one. `grep` of `data/` → 0. **Unsettled.**
- **Interfaith Counselling Centre, New Hamburg (Wilmot)** — real, live, independently linked from
  Woolwich Community Services' mental-health resource page. **23B Church Street, New Hamburg, ON
  N3A 1J1**, phone published two different ways on its own site (**519-662-3092** in the footer and
  on the services page, **519-662-4313** in the contact block — a first-party conflict). Member of
  **Family Service Ontario**; 2025 Annual Report on the site; established 1981. Fee prose: *"Part of
  our intake process will determine eligibility for partial or fully subsidized services… **No one
  will be turned away based on financial need.**"* **It is a LEAD and not a find for one reason: I
  found no disability eligibility prose anywhere on it.** Generic counselling with an income
  subsidy = routing knowledge under the scope rule. If someone reads its Annual Report PDF and finds
  a disability stream or an ODSP fee route (as Woolwich Counselling has), it becomes a find.
- **The Literacy Group of Waterloo Region** — named on Woolwich Community Services' `/partner-programs-1`
  page as delivering at WCS: *"The Literacy Group provides a variety of programs for adults to learn
  and improve on their literacy skills."* 519-743-6090, 151 Frederick St. Suite 200, Kitchener.
  ⚠ **Two defects on that page as published:** the email is rendered **`info2tlgwr.ca`** (an `@`
  lost), and the postal code given is **N3H2M2**, which is a **Cambridge** code, not a Kitchener one.
  Adult literacy programs frequently carry a developmental-disability stream (LBS funding does), but
  **no disability hook is stated on the page I read.** LEAD.
- **Autism in High School** (`autisminhighschool.ca`) — one of only four outbound links on WRFN's
  `Community-Links.htm`. `grep` of `data/` → 0. Not opened; no budget. LEAD.
- **Children and Youth Planning Table of Waterloo Region** (`childrenandyouthplanningtable.ca`) —
  named on two separate Woolwich Community Services resource pages. A planning table is usually
  system infrastructure rather than a family-facing service, but it publishes local data and member
  lists and is a further snowball surface. Not opened. LEAD.
- **WRFN Housing Resource List (PDF)** — ⚠ **identified but NOT extracted, and I am saying so rather
  than absorbing it.** `https://wrfn.info/userContent/documents/source%20-%20housing%20list%20of%20resources%20for%20website%20(updated).pdf`
  fetches **HTTP 200, `application/pdf`, 229,903 bytes** *inside the browser*, but WRFN sits behind a
  bot-verification service that 403s `curl` and returns an interstitial to `r.jina.ai`, so I could not
  get the bytes to disk for `pypdf`. In-browser extraction failed too: it has **57 streams**, none of
  which `DecompressionStream('deflate'|'deflate-raw')` would open, and `/URI (…)` regex returns 0 —
  i.e. object streams, compressed. Base64-chunking it out would have cost roughly 77K tokens of
  context for one list, which I judged not worth it against the rest of the sweep. **This is a
  curated local disability-housing resource list and it is worth one more pass with a tool that can
  write the bytes to disk.**
- **`/a-new-chapter-caregiver-guide`'s PDF and .doc downloads** — same host, same block; the page text
  was read, the documents were not.
- **Waterloo Region Public Health as a WCHC-site deliverer** — Healthy Smiles and the Ontario Seniors
  Dental Care Program delivered *at* WCHC's rural sites. OSDCP is 65+, out of scope. **Healthy Smiles
  Ontario** is a children's dental program with a low-income gate — the disability hook, if any, is in
  the provincial program, not in this delivery arrangement. LEAD, low value.

---

## ADDITIVE DETAIL ON BODIES ALREADY IN THE POOL (not new candidates — do not author second rows)

### Community Care Concepts of Woolwich, Wellesley and Wilmot — own-site read (pool id 209219)
The pool holds this body from the healthline. Its **own site** adds the following, and one caution.
- **Catchment, in its own words:** *"Community Care Concepts provides high quality support services
  throughout the Townships of **Woolwich, Wellesley and Wilmot**. This enables **seniors and special
  needs clients** to remain as independent as possible in their own homes."* — "special needs clients"
  alongside seniors is the disability hook, stated by the source.
- **Senior Day / Alzheimer Program** (`seniorday.htm`, 200): *"The focus is on maintenance and
  management of existing abilities in **the elderly and disabled adults**. The program also provides
  **relief and ongoing support for caregivers**. Transportation is arranged through Assisted
  Transportation and/or Specialized Transit. A hot noon meal is provided through the Meals on Wheels
  program."* ⭐ **No age floor is published** — read the URL-path trap here: the file is called
  `seniorday.htm` and the program explicitly includes disabled adults. This is one of very few
  caregiver-respite day programmes reachable in the three western townships.
- **Assisted Transportation** (`assistTransport.htm`, 200): *"Our minivan is now available for door
  to door service for medical appointments … This service is available Monday to Friday. There is a
  minimal fee for this service with an additional small fee for extra stops. We also require **at
  least 48 hours notice**."*
- **Homemaking** and **Inside/Outside Maintenance**: both *"a low priced hourly rate that is **paid
  directly to the service provider**"* — i.e. the agency brokers, it does not bill. Homemaking is
  described as matching a homemaker *"with the senior"* only.
- **Home at Last:** hospital-discharge support, *"if you are an **older adult**"* — age-gated, unlike
  Senior Day. Note the inconsistency inside one agency.
- **Contact, first-party (`contact.htm`, 200):** **929 Arthur St. S., Elmira, ON N3B 2Z2 ·
  519-664-1900 · fax 519-664-1944 · toll-free 1-855-664-1900 · info@communitycareconcepts.ca**
- ⚠ **CURRENCY CAUTION, and it cuts both ways.** The site is **HTTP-only** (no working TLS at all)
  and visibly ancient — the careers link is `Job092010.html` and the banner reads "celebrate 30 years
  of serving the community". Fee amounts, hours and eligibility are nowhere on it. **Do not date this
  agency from its website, in either direction:** the site being old is not evidence the agency is
  gone, and the site being up is not evidence any of these fees are current. The healthline record
  and a phone call are the currency instruments here.
- This also **partly refutes `01_municipal_hunt.md` open question 2** ("its site has literally no
  per-service pages — the nav items carry no hrefs"). The hrefs are in the served HTML at the foot of
  `services.htm`, behind a `mm_menu.js` drop-down; all nine resolve 200. What remains true is the
  substance of that open question — **no eligibility, no fee, no booking rule, no hours.**

### Waterloo Region Community Legal Services — the Elmira outreach location
`02_211index.md` §G2 flagged "RURAL MOBILE LEGAL CLINICS — the township arm, and a first-party absence
inside it". Woolwich Community Services' `/partner-programs-1` page names WRCLS as one of the
community partners **accessible within WCS's own agency**, with its scope quoted: it helps with
*"Tenancy Issues · **Ontario Disability Support Program** · Ontario Works · Employment · **Canada
Pension Plan – Disability** · Employment Insurance · Criminal Injuries Compensation · Consumer
Protection · Immigration"* and explicitly does **not** do *"Criminal Law · Real Estate · Family Law ·
Personal Injury"*. Route given on that page: **WCS Info Centre 519-669-5139**. So the township door to
the ODSP/CPP-D appeals clinic is the WCS number, not the Kitchener office number.

### Langs — a township-delivery fact
`wchc.on.ca/about/service-delivery-partnerships/`: *"**Langs funds the Community Diabetes Program**"*
delivered at Woolwich Community Health Centre's rural sites. Langs is in the pool as a Cambridge /
North Dumfries body; that it funds a programme running in Woolwich/Wellesley is not.

---

## ⚠ DE-CONFLICTION NOTE FOR THE ORCHESTRATOR — CMHA Waterloo Wellington is written up TWICE in this modality
`06_snowball_subA_funders.md` and this file both carry CMHA WW, and they are **complementary, not
duplicate**. Sub-agent A holds FACTT (with the finding that its catchment sentence **omits all four
townships**), Mental Health & Justice, the adult-abuse reporting route, and the supportive-housing
exclusion. This file holds the branch itself — offices, contact, charitable number, adult
peer-support catchment — and, separately, **the children / SSAH / SKIC / Care-and-Treatment
exclusion**, which sub-agent A did not cover. **Author ONE agency row with per-stream catchments.**
The streams genuinely disagree with one another, and a single flat "serves Waterloo Wellington" line
would be wrong for four of the programmes named across the two files.
