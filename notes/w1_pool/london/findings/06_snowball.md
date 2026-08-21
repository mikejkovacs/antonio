# London / Middlesex — modality 06 SNOWBALL (agency-lists-agency) — findings

STATUS: IN PROGRESS (started 2026-08-21). Written early per the brief; re-saved as work lands.
Model: **Opus** (claude-opus-5). Sub-agents: declared in the hunt record.

Scope reminder: **NEW candidates only** — the five prior modality files (01_municipal,
02_211index, 03_cmsm, 04_provlocal and their sub-files) were indexed by heading before any
work started, and anything already written up there is NOT repeated here.

---

## ⭐ THE SNOWBALL'S FIRST PAYLOAD — TVCC's "Community Recreation Links" page

**This is the modality working exactly as designed.** A single, unlinked-from-the-front-page
resource page on the children's treatment centre's site names **nine adapted-recreation
organisations for children and youth with disabilities in this area**. None of them appears in
any of the five prior modality files, and several have no presence in any register, funding
list or municipal page — they exist, findable, only because TVCC lists them.

Source page: `http://www.tvcc.on.ca/resource/community-recreation-links` — **LOADED-OK**
(HTTP 200, 36,569 bytes, read as text). Reached by enumerating TVCC's `sitemap.xml`
(HTTP 200, 8,538 bytes, ~272 URLs), not by search.

Verbatim, the entire list as TVCC publishes it (name · site · phone):

| organisation | as TVCC gives it |
|---|---|
| Intro to ParaSwim | introtoparaswim [at] gmail.com · 519-494-0628 |
| London Blizzard Sledge Hockey | www.londonblizzard.com · 519-432-0258 |
| London Cannon Balls Boccia Club | www.londoncannonballs.ca |
| London Wheelchair Basketball Association | www.lwba.ca · 519-281-4337 |
| Making Waves | www.makingwaveslondon.org |
| N'Amerind Friendship Centre | www.namerind.on.ca · 519-672-0131 |
| SARI (horseback riding) | www.sari.ca · 519-666-1123 |
| Special Olympics | www.soolondon.com · 519-455-3323 |
| Track 3 Ski School | www.londontrack3.ca · 519-657-2554 |

Per-organisation first-party verification follows below. **A TVCC listing is provenance, not
evidence** — each is chased to its own site against the six-test bar.

TVCC also runs a matching **Therapeutic Recreation Community Connections** page
(`/resource/therapeutic-recreation-community-connections`, **LOADED-OK**, 39,274 bytes), which
is the *event* half of the same snowball and is itself worth carrying as a routing fact:

> "On the fourth Thursday of September, the Therapeutic Recreation team hosts an open house
> for children and youth with disabilities, their families and their service providers to
> learn about all the recreation, leisure and sport programs available at TVCC and in our
> community. All are invited to attend and connect with the coaches and community leaders
> from **over 30 different programs**."
> "On the fourth Thursday in January, the Therapeutic Recreation team hosts an open house …
> summer camp opportunities both at TVCC and in the community."

Contact for the team: `tr [at] tvcc.on.ca`. ⚠ **"Over 30 different programs" against a
published list of nine is a measured recall gap in TVCC's own published list** — the other
~21 exist and are named only at the open house and on a Pinterest board
(`pinterest.com/TRatTVCC/recreation-leisure-and-sport-programs-for-children/`). That is the
honest state of this list, recorded rather than smoothed over.

## ⭐ TVCC HAS **TEN** SITES, AND TWO OF THEM ARE NEW TO THIS SWEEP

`http://www.tvcc.on.ca/maps-and-directions` — **LOADED-OK** (HTTP 200, 34,695 bytes).
Complete site list, verbatim:

- **London – South: 779 Base Line Road East, London ON N6C 5Y6** · 519.685.8700 · toll-free 1.866.590.8822
- ⭐ **London – North: 745 Fanshawe Park Road West, Unit 4, London ON N6G 5B4 · 519.930.2533**
  — **NEW.** Phase A and every prior modality carried only the Base Line Road address. A
  second London TVCC site with its own phone number is an operational fact a family needs.
- ⭐ **Strathroy: 114 Albert St., Strathroy ON N7G 1V5 · 519.245.0999** — first-party
  confirmation of the site, **with a postal code the sweep did not previously have (N7G 1V5)**.
- Out of area (recorded so nobody re-derives them): Chatham-Kent 220 Riverview Dr N7M 5Z8 ·
  Owen Sound 1717 Second Ave E Ste 200 N4K 6V4 · St. Thomas 34 Churchill Cres N5R 1N9 ·
  Sarnia 1086 Modeland Rd, 1020 Bldg Ste 100 N7S 6L2 · Stratford 59 Lorne Ave E Units C&D
  N4Z 1A1 · Windsor 3295 Quality Way Ste 401 N8T 3R9

⚠ **THE AREA'S HIGHEST-VALUE OPEN ITEM IS STILL OPEN, AND I CAN NOW SAY EXACTLY WHERE IT IS
NOT.** *What runs at 114 Albert St, Strathroy* is **not published on tvcc.on.ca** — not on
`/maps-and-directions` (address and phone only, no program list), and **not on `/fax-numbers`**
(HTTP 200, 29,255 bytes), which enumerates eleven per-department fax lines but **only for
779 Base Line Road East** and names no other site at all. That is now three independent
surfaces on which the Strathroy program list does not appear: two indexes (recorded by the
earlier passes) and TVCC's own site.

---

## ⭐⭐ SARI Therapeutic Riding — a disability-specific program **physically inside Middlesex Centre**

- **What it is:** A registered charity running adaptive horseback riding, plus OT/PT services, for people with physical, cognitive or emotional disabilities.
- **Who runs it:** SARI Therapeutic Riding — charity (Registered Charity No. **119159283 RR 0001**, printed in its own site footer).
- **Which municipality:** ⚠ **Middlesex Centre** — **12659 Medway Road, Arva, ON N0M 1C0.** Arva is a Middlesex Centre settlement area (Phase A, OP §5.1). **This is NOT "London"** and must not be recorded as such. It is one of very few disability-specific services with a physical site in the eight county municipalities.
- **Catchment:** in its own words, *"SARI is an Ontario-based nonprofit that provides adaptive equine experiences for people with disabilities."* ⚠ **It states no geographic catchment at all** — province-wide by self-description, drive-in by practice. Recorded at the grain the source gives.
- **Disability hook (quoted):** *"Adaptive horseback riding is a recreational activity that teaches riding skills to people with physical, cognitive, or emotional challenges, using specially trained horses and adaptive equipment as needed."* and, decisively, *"**This program is reserved for participants with a disability.**"*
- **Ages:** not stated on the Adaptive Riding page.
- **Cost / value (as published, 2025/26):** Fall session (Sept 8 – Dec 12), weekly 30-minute lessons, 13 lessons Mon–Fri / 12 lessons Sat–Sun: **$676 Mon–Fri, $624 Sat–Sun**. Winter (Jan 5 – Mar 16), 8 lessons Mondays / 9 lessons Tue–Sun: **$416 Mondays, $468 Tue–Sat**; fees due **Friday, December 5th**. Spring (Mar 23 – Jun 12), 9 lessons Mondays / 11 lessons Tue–Fri. ⚠ Session breaks published, including a "Horse Vacation Week".
- **How to apply:** contact the office; no online intake form found on the pages read.
- **URLs:** `https://www.sari.ca/` **LOADED-OK** (200, 72,490 b) · `https://www.sari.ca/adaptive-riding/` **LOADED-OK** (200, 74,105 b — the fee schedule above) · `https://www.sari.ca/contact-us/` **LOADED-OK** (200, 47,814 b).
- **Contact:** **519-666-1123** · Office@SARI.ca · 12659 Medway Road, Arva, ON N0M 1C0 — all three from `/contact-us/`.
- **Currency evidence:** a **2025/26 fee schedule with dated sessions** and a dated fundraiser on the home page ("2026 Artisan Auction & Line Dancing Party … October 17th, 2026"). This is a first-party dated artifact, not a registry record.
- **Confidence:** **high** — first-party site, published fees, published address, charity number, dated events.
- **Modality + provenance:** snowball. Named on TVCC's `/resource/community-recreation-links`; chased to its own site.
- **Already carried?** `grep -i` on `data/local_resources.csv` + `data/programs.csv` → **0 hits**. New.

## London Track 3 Adaptive Snow School

- **What it is:** Volunteer-instructor adaptive ski/snowboard school.
- **Who runs it:** London Track 3 Adaptive Snow School — charity/volunteer club.
- **Which municipality:** London (organisation); the hill itself is not named on the page read.
- **Catchment:** not stated. ⚠ Recorded as unstated rather than inferred.
- **Disability hook:** the school's own framing — *"Skiing is for Everyone!"* — plus its teaching-resources page carrying "Autism Awareness videos, CSIA documentation … CADS information" (CADS = Canadian Adaptive Snowsports). Hook is **adaptive-instruction by design**, stated indirectly; a verifier should pull the Students page in full.
- **Ages:** not stated on the home page.
- **Cost:** **$300** for the program. ⚠ Load-bearing caveat, verbatim: *"Registration does not guarantee a spot in the program. **We are limited by how many volunteers we have.**"* — a capacity gate a family must be told about.
- **How to apply:** *"Registration opened on October 1, 2025."*
- **URLs:** `https://www.londontrack3.ca/` **LOADED-OK** (200, 61,146 b) · child `/page/show/8088372-students` seen linked, not loaded.
- **Contact:** none on the home page — ⚠ **fails test 5 as read.** TVCC gives **519-657-2554**.
- **Currency evidence:** the dated 2025 registration opening on the live home page.
- **Confidence:** **medium** — real, current and priced, but contact and catchment are not on the page I read.
- **Already carried?** 0 hits. New.

## London Blizzard Sledge Hockey Club

- **What it is:** Para ice hockey (sledge hockey) club, three divisions.
- **Which municipality:** London — home arena **Western Fair Sports Centre, 865 Florence Street, London**.
- **Disability hook (quoted):** *"Our mission is to make hockey inclusive and accessible to as many **physically challenged** individuals as possible."*
- **Ages (quoted):** *"welcoming both males and females from **age 6 through adulthood**"* — Junior / Intermediate / Open divisions.
- **Cost:** "Registration Now Open — Register Early & Save with Early Bird Pricing!" — ⚠ no dollar figure on the home page.
- **URLs:** `https://www.londonblizzard.com/` **LOADED-OK** (200, 1,426,799 b, Wix).
- **Contact:** TVCC gives 519-432-0258; ⚠ not confirmed on the page I read.
- **Currency evidence:** strong and dated — *"London Blizzard 21th Anniversary Tournament: **January 29 – 31, 2027**"* and open registration.
- **Confidence:** **medium-high** — current and clearly operating; cost and first-party contact not captured.
- **Already carried?** 0 hits. New.

---

## ⚠⚠ THE STALE HALF OF THAT SAME LIST — three of the nine links are dead, and one now points at an unrelated commercial site

This is the other half of the snowball finding, and for a caregiver it matters more than the
live half. **TVCC's Community Recreation Links page is live, current-looking, and partly
wrong.** Method: domain probe → **registry** (Wayback CDX), never domain probe alone; then a
search for a live SUCCESSOR before recording anything as ended.

### 1. ⚠ "Making Waves" — THE ORGANISATION NO LONGER EXISTS IN LONDON, and the successor confirms it
- TVCC publishes `www.makingwaveslondon.org`. **DNS does not resolve** (`nodename nor servname provided`). **Wayback CDX returns ZERO captures for that host** — so it is not merely down.
- **Successor chain, both hops sourced:** Making Waves Canada → renamed **SwimAbility Canada** (2016) → now **S.W.A.M. Canada** (`swamcanada.ca`).
- **S.W.A.M. Canada is alive and enumerates its own chapters completely.** `https://www.swamcanada.ca/all-chapters` — **LOADED-OK** (200, 529,172 b): *"S.W.A.M. Canada is made up of **8 student-run chapters** across the country, each one **hosted by a post-secondary institution**."* The eight, verbatim: **Hamilton · Halifax · Kingston · Montréal · Ottawa · Saint John · Sudbury · Toronto**. Its partner list names McMaster, Dalhousie, Queen's, McGill, uOttawa, UNB, Laurentian and U of T. Corroborated by `sitemap.xml` (200, 9,820 b), which carries chapter pages for six and none for London.
- ⚠ **VERIFIED ABSENCE — grain: the national body's own complete chapter enumeration.** **There is no London chapter.** Western University appears neither as a chapter host nor as a partner. Method: first-party enumeration on the successor's site + sitemap corroboration + dead domain + zero Wayback captures. **A family following TVCC's link is chasing a programme that ended.**
- (The historical description, for a verifier: a student-run club at the Western Student Recreation Facility pool, ~$30 per 8-lesson season, one-to-one instruction for children with disabilities.)

### 2. ⚠⚠ "London Cannon Balls Boccia Club" — THE DOMAIN IS NOW SOMEONE ELSE'S BUSINESS
- `https://www.londoncannonballs.ca/` — **DNS does not resolve** today.
- Wayback CDX shows captures right through **2025-08-02**, and every one is a **301**. Following the archived redirect: `location: https://…/https://www.**masteringonlineprofits.ca**/`.
- **So the club's domain lapsed and was re-registered by an unrelated commercial site, and TVCC still links to it.** ⚠ This is the sharpest caregiver-facing defect in the modality: a parent looking for a boccia club for a child with cerebral palsy is delivered to an online-money-making site. **Do not ship this URL under any circumstances.**
- **Not recorded as a dissolution.** Boccia clubs commonly move to Facebook-only. The club's *status* is UNSETTLED; only its web presence is settled. Named as an open item.

### 3. ⚠ London Wheelchair Basketball Association — server has been erroring for ~2 years
- `https://www.lwba.ca/` — **connection reset** to two clients; `r.jina.ai` returns **422** on this host.
- Wayback CDX, the registry leg: last **200** capture **2023-03-30**; captures on **2024-01-23**, **2025-07-31** and **2025-08-15** all return **500**.
- **Finding: the site has been returning 500 for roughly two years.** Per the brief this is NOT evidence the association is defunct — it is evidence the web presence is broken. Status UNSETTLED; TVCC's phone number (519-281-4337) is the live route to try.

### Still to verify from that list (leads, not finds)
**Intro to ParaSwim** (email + phone only, no site — a lead by construction) · **Special Olympics London** (`soolondon.com` **LOADED-200 but JS-only** — body renders as the two words "Special Olympics Ontario/London"; needs a browser) · **N'Amerind Friendship Centre** (`namerind.on.ca` — Indigenous friendship centre, London; in scope only if a disability hook is stated on its own pages).

---

## ⭐⭐ Brain Injury Association of London and Region (BIAL&R)

Found on TVCC's `/resource/brain-injury-links` — the only Ontario-local body on a list that is
otherwise American universities and national associations. **Not the same body as Dale Brain
Injury Services**, which the sweep already carries; BIAL&R is the peer-support/education
association, Dale is the service provider, and BIAL&R's own directory lists Dale.

- **What it is:** A charitable association providing brain-injury peer support groups, a peer mentor program, social leisure groups, education and a services directory.
- **Who runs it:** Brain Injury Association of London and Region — charity, **Charitable Registration No. 139093736 RR 0001** (own site footer). "Proud Affiliate Of" `brainhealthnetwork.ca`.
- **Which municipalities:** City of London (office) — and **the eight Middlesex municipalities are inside its named service area**, see catchment.
- **Catchment (its own words):** *"Support Groups are offered virtually and in the counties of **Huron, Perth, London & Middlesex, Oxford and Elgin**."* ⚠ Note the grain: it writes "**London & Middlesex**" as ONE unit, which is how this whole region's agencies name it — a Strathroy family is inside the catchment.
- **Disability hook (quoted):** *"If you or someone you love has experienced a brain injury, you may benefit from participating in one of our many Support Groups… offer people who live with the effects of a brain injury the chance to meet and discuss common issues."*
- **Ages:** not stated (adult-oriented in practice; not published).
- **Cost:** none published for support groups; pre-registration required.
- **How to apply (the actual route, quoted):** *"We require all prospective members to **pre-register** before attending a meeting… please click on the button below which will take you to our online **Support Group Participant Form**. We will review your information and forward to the appropriate Group Leader who will contact you."* Form is a Google Form linked from `/support-groups`.
- **The one meeting a London/Middlesex family attends — verbatim:** *"**London / Middlesex County Support Group** — First Tuesday of each month, 6:30pm – 8:30pm, **Lerners LLP, 85 Dufferin Ave, London, ON N6A 1K4**"*; group leader Emily McCullough, co-facilitator Stephanie Coppens. ⚠ **"NO MEETINGS: DECEMBER, JULY AND AUGUST"** — a three-month gap a caregiver needs to know about.
- **Other programs named on its own nav:** Peer Support Mentor Program · Social Leisure Groups · Virtual Support Group · **Virtual Concussion Program (VCP)** · Virtual Yoga Series · **RenewED** · Brain Basics Training (OBIA) · **Helmets on Kids** · Resource Centre · annual + provincial conferences.
- **URLs:** `http://www.braininjurylondon.on.ca/` **LOADED-OK** (200, 979,453 b, Wix) · `/about-us` **LOADED-OK** · `/contact-us` **LOADED-OK** · `/support-groups` **LOADED-OK** · `/community-services` **LOADED-OK** · `/services-directory` **LOADED-OK**.
- **Contact:** **201 King Street, London, ON N6A 1C9** · **(519) 642-4539** · info@braininjurylondon.on.ca — all three from `/contact-us`. ⚠ Its own published expectation, verbatim: *"our phones are answered when staff are available. The best way to reach us is by sending an email or leaving a voicemail. **We aim to respond to all messages within 5 business days.**"* And the escalation it names: *"If your matter is urgent … please contact the **Ontario Brain Injury Association through their 24/7 Helpline at 1-800-263-5404**."*
- **Currency evidence:** "**© 2026** Brain Injury Association of London and Region", "Thank you to our **2026** Annual Sponsors", and a live 2026 golf-classic event registration page.
- **Confidence:** **high**.
- **Modality + provenance:** snowball — TVCC `/resource/brain-injury-links` → own site.
- **Already carried?** `grep -i 'brain injury association'` on both CSVs → **0 hits**. New.

**Its Service Directory is a snowball surface I deliberately did not mine.** `/services-directory`
is a faceted directory ("Services Provided" / "Areas Served") whose visible entries are
overwhelmingly **private businesses** — personal-injury law firms (Cohen Highley, Lerners,
McKenzie Lake), accountants (Davis Martindale), private rehab vendors — which the brief puts
out of scope. One useful thing did come out of it: it carries **Dale Brain Injury Services**'
fullest catchment statement, *"across **Middlesex, Oxford, Elgin, Huron, Perth, Grey and Bruce
counties**"*, plus its address **345 Saskatoon Street, London, ON N5W 4R4** and phone
**519-668-0023** — offered as corroboration for the row another modality is writing, not as a
new candidate.

## TVCC Dental Funding clinic — a funding assessment nobody in this sweep has written up

- **What it is:** *"Assessment of eligibility for funding for dental services for CLP, craniofacial anomalies, congenital oral defects and acquired facial/oral defects."*
- **Who runs it:** Thames Valley Children's Centre (the CTC) — provincially funded, delivered locally.
- **Catchment (verbatim, and it is explicitly county-level):** *"Specialty Clinic Services are available for clients and families in Southwestern Ontario in the following counties: **Middlesex**, Elgin, Oxford, Perth, Huron, Bruce, Grey, Essex, Kent and Lambton."* — so all nine municipalities of this service area are in.
- **Disability hook:** the diagnostic gate itself — cleft lip and palate, craniofacial anomalies, congenital oral defects, acquired facial/oral defects.
- **How to apply:** ⚠ **not parent-initiated** — *"A **doctor, dentist or orthodontist referral** is required for this clinic."* (`/intake-referrals`.)
- **What to expect:** *"Dental Specialists: Paediatric Dentist and Orthodontist. TVCC Staff: Clinic Assistant… Other disciplines (for example Social Worker or Speech Language Pathologist) may also be available."*
- **URLs:** `http://www.tvcc.on.ca/program/dental-funding` **LOADED-OK** (200, 32,046 b).
- **Contact:** clinic@tvcc.on.ca · **519-685-8700 Ext 54086** — from the page itself.
- **Confidence:** **medium-high** — first-party and specific; the page carries no date, so currency rests on the live sitemap and the site's dated 2026 news items.
- **Already carried?** `grep -il 'dental funding'` across all 14 prior findings files → **no hits**; repo grep → 0 hits. New.

## TVCC "Funding for Families" — the funding-source snowball, and its own three documents

`/resource/funding-families` (**LOADED-OK**, 200, 40,551 b) is TVCC's own answer to "who pays for
equipment", and it names the funder set a caregiver is expected to work through: **ADP**,
**ACSD**, **Easter Seals Ontario**, employee benefit plans — then, verbatim and worth carrying
because it is unusually honest: *"If more funding is needed, you may have to get creative! Some
people have had good luck with fundraisers (e.g., GoFundMe, bottle drives), community groups or
clubs (e.g., **Rotary Club, Mocha Shriners**), your family's place of worship, extended family
and employee or union groups."*

Three first-party documents hang off it, all worth a verifier's time:
- **The TVCC Funding Guide** — `https://www.tvcc.on.ca/sites/default/files/Funding%20Guide%202023.07.pdf` (648 kb PDF), described as *"This extensive guide was made to answer any questions families may have about financial support and funding options available"*. ⚠ **Dated 2023.07 in its own filename** — three years old; treat as a provider-set generator, not as current terms.
- **Funding 101** — `/sites/default/files/files/Funding%20101_2.pdf`, *"the most common funding sources for families of children/youth with disabilities."*
- **Funding Equipment Worksheet** — `/sites/default/files/files/Funding%20Equipment%20Worksheet_2.pdf`.
- Route to help, quoted: *"ask your TVCC therapist about a **referral to our Social Work team**."*

---

## ⚠⚠⚠ CRAIGWOOD — a 70-year children's mental-health agency **IN NORTH MIDDLESEX** THAT CLOSED, and the sweep had not noticed

**This is the single most consequential thing in this modality**, and it is a negative finding.

- **What it was:** *"Craigwood has been helping young people and their families to find their way to a better future with improved mental health since 1953"* — a fully accredited children's mental-health centre serving London and Middlesex, with **residential programs on a 57-acre campus outside Ailsa Craig**, an on-site school, community counselling, day treatment, intensive family counselling, **Talk-In clinics** and youth justice services. Address: **26996 New Ontario Road, R.R. #1, Ailsa Craig, ON N0M 1A0** — i.e. **the Municipality of North Middlesex**, one of the eight.
- **What happened:** it **closed**. CBC London, **2024-12-09**, verbatim: *"A London area organization for youth in trouble with the law or in need of mental health care is closing its doors after more than 70 years of operation. Craigwood Youth Services had provided support for children and teens in the London region since 1954."* Its interim executive director is quoted: *"Craigwood is closing due to a combination of financial challenges in how youth services are delivered in Ontario."* The wind-down had begun the month before — CBC reported in **November 2024** that youth were being moved from the Ailsa Craig facility, *"that also acted as a provincial jail"*, **to Sault Ste. Marie**; the facility *"had 12 beds for female young offenders"*.
- **Its web presence is gone, and gone in a way that reads as a glitch rather than a closure.** `https://www.craigwood.on.ca/` and `https://www.craigwood.ca/` both return **HTTP 200, 1,920 bytes** — a **cPanel "Default Web Site Page"** whose body reads *"SORRY! If you are the owner of this website, please contact your hosting provider… The IP address may have changed."* ⚠ **This is a sixth variant of the blocked/empty 200 for the shared trap list: a hosting-provider default page served at 200 on a dead organisation's domain.** An automated liveness check keyed on status code would score Craigwood as alive.
- ⚠ **And the province was still paying it in the fiscal year that is currently the most recent published one.** The 2023-24 **Public Accounts detailed schedule of payments** lists **"Craigwood Youth Services"** as an MCCSS transfer-payment recipient. So the register that the brief recommends as *"dated proof a body was operating in the funded year"* proves it was operating in **2023-24** and says nothing about 2026 — **exactly the currency trap, caught in the act.** A finder using the public accounts alone would have authored a row for a closed agency.
- **What this means for the sweep:** any Layer 1 row, index record, school-board resource list or partner page naming Craigwood is **stale**. It should be authored as a **routing negative**, not a service row.
- **⚠ WHAT I COULD NOT SETTLE — and it is the important half:** **who absorbed its services.** Craigwood ran community counselling and **Talk-In clinics** in London and rural Middlesex; Vanier Children's Mental Wellness (the MCCSS-designated CYMH Lead Agency for London-Middlesex, already written up by `04_provlocal_sub_children`) runs Talk-In/Drop-In clinics on the same pattern. **Whether Vanier picked up Craigwood's clinics, or whether the rural Middlesex clinic sites simply ended, is unverified and is a live gap for a family in Ailsa Craig or Parkhill.** The one call that settles it: Vanier / Tandem coordinated access.
- **URLs:** `https://www.craigwood.on.ca/` **200-but-dead** (cPanel default) · `https://www.craigwood.ca/` **200-but-dead** (same) · CBC `…/craigwood-youth-services-closes-after-70-years-1.7405634` **LOADED-OK** via r.jina.ai (200, 6,383 b) · CBC `…/workers-worry-parents-sound-alarm…-1.7382463` (Nov 2024, seen linked, not loaded).
- **Confidence: high** that it closed (dated first-party news quoting its own interim ED + both domains dead). **Medium** on the successor question — untested.
- **Already carried?** `grep -i craigwood` → **0 hits** in both CSVs. **Good news: we were never going to ship it.** The risk is the opposite one — a future finder pulling the public accounts and adding it.

---

## THE PROVINCIAL REGISTER THE BRIEF SAID HAD NOT BEEN PULLED — **now pulled, and enumerated, not grepped**

`public-accounts-detailed-schedule-of-payments` on data.ontario.ca. Method, stated because the
brief forbids the shortcut: I did **not** grep it for "London" or "Middlesex". I filtered to
**Ministry of Children, Community and Social Services + Ministry for Seniors and Accessibility**,
took the **Transfer Payments** category, and **read all 1,259 recipient names end to end**.

- Dataset: `data.ontario.ca/api/3/action/package_search` → package `public-accounts-detailed-schedule-of-payments` (**LOADED-OK**, JSON). Most recent English resource: **2023-24** (`tbs-public-accounts-detailed-schedules-payments-2023-24-en.csv`, **LOADED-OK**, 1,831,590 bytes, 14,735 data rows).
- Shape: `Amount $, Ministry, Category, Payment Detail, Recipient, Statutory, Additional Detail`. ⚠ **There is NO location column** — which is why a place-name grep under-recalls badly here: `Crest Support Services (Meadowcrest) Inc`, `Alice Saddy Association`, `Karis Disability Services`, `Quad County Support Services` and `Hutton House Association for Adults with Disabilities` all serve this area and **none of them contains a place name in the register.**
- MCCSS rows: 1,387 total → **1,225 Transfer Payments** (+34 from Seniors and Accessibility = 1,259 read).

**Corroborated (already written up elsewhere in this sweep — listed so a verifier can use the register as the dated-currency leg the six-test bar is weakest on):** Middlesex Community Living · Quad County Support Services · **Crest Support Services (Meadowcrest) Inc** · Community Living London · Community Living – South Huron · Community Services Coordination Network (Ontario) · Thames Valley Children's Centre · Family Service Thames Valley · Hutton House Association for Adults with Disabilities · Humana Community Services · New Frontiers Support Services – London Middlesex · Karis Disability Services · Alice Saddy Association · Participation House Support Services – London and Area · Merrymount Children's Centre · Leads Employment Services London Inc · Victorian Order of Nurses for Canada – Ontario Branch · The Corporation of the City of London (two rows) · Chippewas of the Thames First Nation · Oneida Nation of the Thames · Munsee-Delaware Nation · Delaware Nation Council Moravian of the Thames.

⚠ **One name to hand to the DD sub-agent:** the register's legal name is **"Crest Support Services (Meadowcrest) Inc"**, not plain "Crest Support Services". The parenthetical is the operating/holding name and **must be checked for a name collision before a row is authored**.

**NEW bodies the register surfaced that no prior modality file names** (each still needs the six-test bar; `grep` against both CSVs returned **0 hits for every one**):

| recipient (register spelling) | why it is a candidate | status here |
|---|---|---|
| **Craigwood Youth Services** | children's mental health, **Ailsa Craig / North Middlesex** | ⚠ **CLOSED** — written up above |
| **L'Arche London** | L'Arche community for adults with intellectual disabilities | ⚠ **the repo already carries L'Arche Hamilton (`loc_larche_hamilton`) and L'Arche Toronto (`loc_larche_toronto`)** — this is the brief's cross-area duplication case; author as a **third area instance**, do not re-model the body |
| **Assisted Living Southwestern Ontario** | attendant/assisted-living services, London-based | worked below / handed on |
| **Women's Rural Resource Centre of Strathroy & Area** | ⭐ physically **in Strathroy-Caradoc**; VAW agency — needs a stated disability hook to be in scope | LEAD |
| **Victim Services of Middlesex County** | ⭐ county-grain body; in scope only with a disability hook | LEAD |
| **Mnaasged Child and Family Services** | Indigenous CFS, Muncey (Chippewas of the Thames) | LEAD |
| **Southwest Ontario Aboriginal Health Access Centre (SOAHAC)** | Indigenous health access centre, London | LEAD |
| **Atlohsa Family Healing Services Inc** | Indigenous, London | LEAD |
| **London Family Court Clinic Incorporated** | clinical assessment/court, children and youth | LEAD |
| **London Intercommunity Health Centre** | CHC; disability hook needs checking | LEAD |
| **St Leonard's Society of London** · **John Howard Society of London and District** · **Youth Opportunities Unlimited** · **Children's Aid Society of London and Middlesex** · **CMHA Thames Valley Addictions and Mental Health Services** · **Anova** · **London Abused Women's Centre** | London-serving MCCSS recipients; each needs an eligibility-prose read for a disability hook | LEADS |
| **Brac Audiology Professional Corporation (O/A London Audiology Consultants)** | ADP hearing vendor | corroborates the ADP vendor leg |

⚠ **Honest limit of this register:** it is a **payments** list. It proves a body existed and was
funded in **2023-24** and nothing more — Craigwood is the proof of that, sitting in the 2023-24
file and closed by December 2024. **Never use it as currency evidence on its own.**

---

## ⭐⭐ HUTTON HOUSE — **A THIRD PASSPORT ADMINISTRATOR IN THIS AREA**, and five programs nobody has written up

Prior modality files carry exactly one Hutton House item: "Day Break" day respite. Walking the
agency's own site (sitemap `https://huttonhouse.com/sitemap.xml`, **LOADED-OK**, 200, 11,362 b,
38 URLs) turns up considerably more — including one thing that changes the Passport answer for
this whole area.

### ⚠ Hutton House Passport Administration Program — the headline
Verbatim from `https://www.huttonhouse.com/additional-services` (**LOADED-OK**, 200, 349,757 b):

> "Passport funding is available through the Ontario Government to help adults with
> developmental disabilities access the community and live as independently as possible.
> **Hutton House's Passport Administration Program can help with making purchases, submitting
> receipts and connecting to a support worker.** Additionally, **most Hutton House programs and
> services can be paid for using Passport funds.** To find out if you are eligible for Passport
> funding, please contact Developmental Services Ontario (DSO). For more information on Hutton
> House's Passport Administration Program, please contact our **Passport Facilitator**."

⚠ **This is the third Passport-administration route the sweep has found in this one area**, and
the three do different things:
1. **CSCN** — the **Passport agency** proper (funder-side; you do not apply to it, you apply through DSO SWR). Phase A.
2. **VON Middlesex-Elgin** — Passport **administration at an 8% fee**. `04_provlocal`.
3. **Hutton House** — Passport **administration**, ⚠ **no fee published anywhere on the page**.
**A family choosing who administers their Passport funds has at least three options here and the fee differs between them.** That is a real, decision-shaped fact and no single source states it — it only exists once you walk three agencies' own sites. **⚠ Do not assert Hutton House is free** — the absence of a published fee is not a published zero. It is an open item worth one phone call.

### Hutton House — the rest of the program set (all `/programs`, **LOADED-OK**, 200, 238,329 b)
Its own framing: *"Hutton House offers a comprehensive array of programs designed to support individuals with disabilities… employment assistance, day respite, adult education, recreation and leisure programs, as well as urban agriculture opportunities."*
- **Employment Services** — *"empower individuals with disabilities **and mental health barriers** to develop job skills, gain meaningful employment"* (`/employmentservices`). ⚠ The mental-health barrier clause widens the eligibility beyond developmental disability.
- **Adult Education** (`/adulteducation`) — *"empower individuals with disabilities to enhance their skills, knowledge, and independence."*
- **Creative Arts, Recreation and Fitness — ARTworks + Fitness** (`/recreationleisure`).
- **LIFEworks** (`/lifeskills`) — life-skills program.
- **Community Pottery Classes** — ⚠ note the different audience: *"Come learn in our state-of-the-art, **fully accessible** pottery studio. Classes and workshops are held on evenings and weekends and are op[en]…"* — a community-facing accessible class, not a disability-gated program.
- **Social Work Services** — *"individual counselling for personal issues, various challenges, and **referrals to community resources** to **registered, active participants of Hutton House**. Workshops cover topics like healthy relationships and self-esteem, while **advocacy support is available for completing forms and addressing rights issues**."* ⚠ **Gated on being an active Hutton House participant** — read the exclusion, not just the inclusion.
- **First Aid Training** — open to *"participants and community members"*.
- **The ORCHARD · PATCH ED · The PATCH** — urban-agriculture / social-enterprise streams, run out of the Innovation Hub, The Grove and the Cavendish Community Food Hub.

### Hutton House — six sites, all in the City of London (`/locations`, **LOADED-OK**, 200, 211,315 b)
- **Main Building — 654 Wonderland Rd N, London N6H 3E5** (ARTworks, Pottery, LIFEworks, Fitness, Nutrition, Admin, Shop Pottery)
- **Learning Center — ⚠ "We've moved!" 499 Hill St, London N6B 1E8** (Employment Services, Adult Education) — a **relocation** that will make older listings wrong
- **Respite Care — 140 Ann St, London N6A 1R3** (Day Break)
- **Employment Innovation Hub — 379 Dundas Street, Suite 210, London N6B 1V5** (The ORCHARD, PATCH ED)
- **Nathans Urban Farm / The Grove at Western Fair — 900 King Street, London N5W 5K3**
- **The PATCH – Cavendish Community Food Hub — 136 Cavendish Crescent, London N6H 1B7**
- **Contact:** **519-472-6381** · hhservices@huttonhouse.com · **Registered Charity #108071861 RR 0001**.
- ⚠ **VERIFIED ABSENCE at the grain of the agency's own complete location list: Hutton House has NO site in Middlesex County.** All six are in the City of London.
- ⚠ **And Hutton House states NO geographic catchment anywhere on `/about`** (**LOADED-OK**, 200, 376,147 b — mission, vision, values, philosophy, and not one geographic word). Recorded as *unstated*, not as "London only".

### Day Break — deepened (prior files have the program; these operational facts are new)
`/respite` **LOADED-OK** (200, 350,532 b). *"an individualized program for **young adults with complex needs**"* at **140 Ann Street near downtown London**. Purpose-built: *"Two large accessible bathrooms… **Lifts and lift tracks throughout**… a computer lab, **Snoezelen room**, **spa room**, games and crafts area, large open kitchen, community garden"*, plus *"its own **wheelchair-accessible van**"* for outings.
⚠ The operational terms a caregiver needs, verbatim: *"Day Break is a program that runs **Monday thru Friday 9am to 4pm**. Individuals can attend Day Break **up to 20 hours of funding per week through Ontario Health @Home**. **Additional hours may be available for a fee** through Hutton House. **Fee for service is offered if space is available.** Individuals are **responsible for their own lunch and transportation** to and from Hutton House."* And there is a **waitlist** ("New to Us - Get Added to the Waitlist!").
⚠ **Transport is the family's problem, and Day Break is in London** — for a Middlesex family that puts it behind the transportation gap Phase A documented.
- **Already carried?** `grep -i 'hutton'` → 0 hits in both CSVs.

---

## Women's Rural Resource Centre of Strathroy & Area — a county-grain body, hook UNPROVEN

Surfaced from the public-accounts enumeration. Recorded honestly as a **LEAD**, because it fails
test 4 on the pages I read.

- **Who runs it / where:** independent charity, **145 Beech Street, Strathroy, ON N7G 1K9** — physically in **Strathroy-Caradoc**.
- **Catchment (its own words):** *"we provide education, prevention, and support services for individuals and families impacted by violence against women **in Middlesex County**."* ⚠ **County grain, stated first-party** — one of very few bodies in this sweep that names Middlesex County as its service area in its own mission.
- **Disability hook:** ⚠ **NONE STATED** on `/about-us`. Violence-against-women services are in the brief's "generic … no disability hook = routing knowledge, not a row" class unless the agency publishes a disability provision (accessible shelter beds, a disability-specific stream, an ODSP carve-out). **I did not find one and I did not read every page** — so this is *not published as far as I read*, which is weaker than an absence.
- **URLs:** `https://wrrcsa.org/` **LOADED-OK** (200, 9,547 b) · `https://wrrcsa.org/about-us/` **LOADED-OK** (200, 32,716 b).
- **Contact:** **Crisis 1-800-265-5390** · general **519-246-1526** · fax 519-246-1422 · info@wrrcsa.org · Mon–Fri 9:00–5:00.
- **Confidence:** **high** it exists and serves Middlesex County; **low** that it is in scope. **Verdict: LEAD** — one page (`/programs` or a shelter-accessibility page) would settle it either way.
- **Already carried?** 0 hits.

---

## ⚠ ALICE SADDY ASSOCIATION — closing an open item another modality left open, with BOTH SIDES quoted

`04_provlocal_sub_mccss.md` wrote Alice Saddy up well and ended with: **"Catchment not
published."** That is the value we currently hold. **The same page does publish a catchment —
for one of its programs — and it is a COUNTY-grain catchment.** Both sides, as the brief
requires:

- **What that file says:** *"Catchment not published."* and *"Route: Families must apply through **Developmental Services Ontario**."*
- **What the source says**, verbatim from `https://www.alicesaddy.com/ourservices` (**LOADED-OK**, 200, **200,404 b** — note that file recorded 44,494 b for the same URL, so the page has grown or renders differently; I read the larger body):
  - Supported independent living: *"We create individualized support plans for people living in their own homes **throughout London**."* → **City of London grain.**
  - ⭐ Long-term-care advocacy: *"We provide individualized supports and advocacy for people living in **long-term care facilities in London and Middlesex County**. Supports can range from accompanying people to activities in their home or in community."* with a *"Referral for Community Participation Support in Long Term Care and link to application form"* → ⭐ **Middlesex County grain, first-party.** This programme reaches **Strathmere Lodge in Strathroy** — the County-owned LTC home Phase A documented — which makes it operationally relevant to a Middlesex family in a way nothing else found so far is.

**So the correction is not "the catchment is X" but "the catchment is per-programme, and one of
them is county-wide."** That is a different and more useful fact than either "London only" or
"not published".

### ⚠ AND ALICE SADDY IS A **FOURTH** PASSPORT ROUTE IN THIS AREA
Same page, its own words: *"**There are two ways we can help — we can manage your Passport
funding for you, or assist individuals and families manage their funding.**"* Agency-managed
means *"You can access our employees for your support needs… We will look after scheduling,
supervising and eval[uating]"*. It also states plainly what Passport can be spent on
(community participation, programme fees, event admission, employment training, **transportation
costs**, support-worker wages, **respite for caregivers "day, evening, weekend at home, or
out-of-home"**, person-directed planning, and **administration — "employer costs such as
Employment Insurance, WSIB premiums and CPP contributions… bank fees, bookkeeping costs, fees
for scheduling support workers"**).

**Running total for this one service area: FOUR Passport-related bodies with different roles —
CSCN (the agency) · VON Middlesex-Elgin (administration, 8% fee) · Hutton House
(administration, no published fee) · Alice Saddy (management, two modes, no published fee).**
No single source names all four. This is the clearest thing the snowball modality produced, and
it is the kind of choice a caregiver never learns they had.

### ⚠ A stale name on Alice Saddy's own live page — both sides quoted
- **Source says:** *"We work closely with **London/Middlesex Housing Authority**."*
- **What this sweep established:** the body is **London & Middlesex Community Housing (LMCH)** (`03_cmsm_sub_city.md` §A3.6), and the application route is the **City of London Housing Access Centre**.
- **"London/Middlesex Housing Authority" is a superseded name.** Flagged, not corrected in their data — the practical risk is a family phoning a body under a name that no longer exists.

### Independent confirmation of another agent's trap (worth recording, since it cost me the same two calls)
`04_provlocal_sub_mccss.md` warns that `forwardhouse.ca` is **the wrong organisation** for
"Forward House of London". **I hit it independently before reading that warning and confirm it:**
`https://www.forwardhouse.ca/` **LOADED-OK** (200, 22,381 b) and is *"a second stage transitional
housing program for men who have completed detox and treatment"* — with a **Winnipeg** land
acknowledgement (*"Treaty 1 Territory… homeland of the Métis Nation"*) and **Manitoba (204)
crisis numbers**. **Two independent agents, same wrong domain.** The real Forward House of
London is at Westmount Shopping Centre, 785 Wonderland Rd S, Suite 229, per that file.

## Assisted Living Southwestern Ontario — surfaced, NOT resolved
From the public-accounts enumeration. **Four domain guesses all failed DNS** (`alsogroup.ca`,
`assistedlivingsouthwesternontario.ca`, `alsontario.ca`, `also.on.ca` — all `000`). Per the
brief, the next step is a **registry**, not a fifth domain probe. **Handed on as an open item**;
it is a London-based assisted-living/attendant-services body funded by MCCSS in 2023-24 and
plausibly relevant to adults with physical disabilities in this area.

---

## ⭐⭐ THE SNOWBALL'S CANONICAL INDEX FOR THIS AREA — CSCN's `/resources` page

`https://www.cscn.ca/resources` — **LOADED-OK** (200, 719,601 b; reached by enumerating
`cscn.ca/sitemap.xml` → `pages-sitemap.xml`, both **LOADED-OK**). Its own framing:

> "**Adult Developmental Services Resource Information for the South West Region** — Below, **by
> community**, please find links to developmental services agencies funded by the **Ministry of
> Children, Community and Social Services**."

**This is the single most useful snowball surface in the area**, and it is not the same list as
`dsontario.ca/funded-services`. It is grouped **by county**, it is maintained by the body that
runs both DSO SWR and Passport, and — critically — **it gives each agency's OWN domain**, which
is what a finder actually needs and what the registers do not carry.

**The "London- Middlesex" block, complete and verbatim (18 entries, with the URLs as CSCN gives them):**

| agency | URL CSCN publishes |
|---|---|
| Alice Saddy Association | alicesaddy.com |
| Community Living London | **cll.on.ca** |
| Crest Support Services | **crestsupportservices.com** |
| Family Service Thames Valley | **fstv.ca** |
| Forward House of London | ⭐ **forwardhouseoflondon.com** |
| Goodwill Industries | goodwillindustries.ca |
| Humana | humanacs.org |
| Karis Disability Services (Formerly Christian Horizons) | karis.org |
| L'Arche | ⭐ **larchelondon.ca** |
| Leads | **leadsservices.com** |
| New Frontiers | **nfss.ca** |
| Middlesex Community Living | **middlesexcl.on.ca** |
| Participation House Support Services | **phsscommunity.com** |
| Quad County Support Services | **quadcounty.ca** |
| The Salvation Army Village | salvationarmyvillage.ca |
| St. Leonard's Community Services | **slcs.ca** |
| VON | von.ca/en/locations/middlesex-elgin |

**Plus a "Regional" block that applies to all nine municipalities:** Passport Funding Program
(`passportfunding.ca`) · **Regional Support Associates** (linked, notably, to its
`southwesthealthline.ca` record rather than an own site) · ⭐ **DeafBlind Ontario Services**
(`deafblindontario.com`).

Three things this page settles that cost other agents real time:
1. ⭐ **`forwardhouseoflondon.com` is the correct domain for Forward House of London** — CSCN's own link. **Two agents in this tree independently landed on the wrong `forwardhouse.ca` (a Winnipeg men's transitional-housing charity).** The correct domain was sitting on the Passport agency's resource page the whole time.
2. ⭐ **`larchelondon.ca`** (not `.org`, which does not resolve) — I probed `.org` and got nothing.
3. ⚠ **A NAME COLLISION TO CHECK, NOT TO SMOOTH OVER.** The 2023-24 public accounts recipient is **"St Leonard's Society of London"**; CSCN links **"St. Leonard's Community Services"** at **`slcs.ca`**, which is a **Brantford**-headquartered agency. **These may be two different corporations both operating in London**, and `03_cmsm_sub_city.md` separately records "St Leonard's Community Services" as a City housing-with-supports partner. **Do not merge them without checking.**

⚠ **Honest limit:** the page is headed *"Adult Developmental Services"* — it is a **developmental-disability** list, not a disability list. It will not surface physical-disability, ABI, sensory or children's bodies, and it is scoped to **MCCSS-funded** agencies, so anything funded by Ontario Health atHome (Hutton House's Day Break, the CSS Network) is out of it by construction.

## CSCN's Residential Placement Advisory Committee (RPAC) — a statutory right, deepened

`04_provlocal.md` names RPAC in one line off a landing page. The dedicated page carries the part
a family can act on. `https://www.cscn.ca/residential-placement-advisory-committee` —
**LOADED-OK** (200, 683,067 b). Verbatim:

> "The Residential Placement Advisory Committee (RPAC) is **a service required by law** under the
> Child and Family Services Act. It ensures that children **up to 18 years old** living in
> out-of-home care, such as **group homes or foster care**, are being well supported."
> "RPAC reviews happen for each child or youth who moves into a live-in program **licensed for 10
> or more people** when the stay is **longer than 3 months**. **Any child or youth in foster care
> or a group home, regardless of size, can request a review—it's their right!**"
> "At CSCN, we coordinate and conduct these reviews for children from **London/Middlesex, Elgin,
> Oxford, Huron, Perth, Grey, Bruce, Windsor-Essex, Sarnia-Lambton, and Chatham-Kent, no matter
> where in the province your child is placed.**"
> "Additional reviews are conducted **every 9 months** until your child moves or turns 18."

- **Why it matters here, concretely:** CSCN's catchment follows the CHILD, not the placement — so a Middlesex child moved to a home in **Sault Ste. Marie** (which is exactly what happened to the young people at Craigwood in November 2024) is **still reviewed by CSCN**. Those two findings sit together and neither is visible from the other's source.
- ⚠ **A citation defect on CSCN's own page, both sides quoted:** the overview cites the **"Child and Family Services Act"**; two paragraphs later the same page says *"CSCN operates RPAC under the **Child, Youth and Family Services Act**."* The CFSA was replaced by the CYFSA (2017). **The second is right; the first is a stale statute name on a live page.**
- **Confidence:** high (first-party, statutory, catchment enumerated).

---

## ⭐ DeafBlind Ontario Services — supported living homes **in London**, surfaced only by CSCN's "Regional" block

Pure snowball: this body appears on **no** London/Middlesex agency list, no municipal page and
no county directory found in this sweep. It appears in three words in the "Regional" column of
the Passport agency's resource page — and it has homes in the city.

- **What it is:** A provincial charity running **supported living homes** (24/7 staffed, barrier-free housing) plus supported independent living, for people who are deafblind and for people with a developmental disability who are Deaf or hard of hearing.
- **Which municipality:** **City of London** — see catchment. No Middlesex County location named.
- **Catchment (verbatim, and it enumerates by region):** *"This service is available in: North: Sudbury, Greater Sudbury · East: Ottawa, Vars, Embrun · Central East: Peterborough, Oshawa · Central: Barrie, Innisfil, Georgina · **West: London, Kitchener, Waterloo, Ayr**."*
- **Disability hook (verbatim, and note it is WIDER than the name suggests):** *"This service is a good fit for individuals who: **Are deafblind, as well as those living with a developmental disability who are Deaf, hard of hearing, or use non-traditional forms of communication**."* ⚠ **Read for the inclusion here, not the exclusion: a family whose adult child has a developmental disability and uses non-speech communication is eligible even without deafblindness** — which is not what the organisation's name implies, and is exactly the kind of eligibility that sits only in prose.
- **What the service is (verbatim):** *"Supported living homes provide **accessible, barrier-free, affordable housing and access to support services 24/7**."*
- **Other services in its own nav:** **Tremplin** (a French-language service) · **Supported Independent Living** · Bridge: Community Training · Organization Partnerships · Supported Volunteer Placements.
- **How to apply:** its own `/apply-for-service/` page (*"Begin your journey here"*), plus a `/deafblind-service-locations/` finder. ⚠ **Not read in full** — a verifier should pull both; the locations finder is where a London address would be.
- **URLs:** `https://deafblindontario.com/wp-sitemap.xml` **LOADED-OK** (200, 424 b) → `/page-sitemap.xml` **LOADED-OK** · `/services-for-individuals/deafblind-supported-living-homes/` **LOADED-OK** · `/apply-for-service/` **LOADED-OK** · ⚠ `/where-we-are/` **404** (a guessed path; the real one is `/deafblind-service-locations/`).
- **Contact:** ⚠ **not captured** — I did not load a contact page. **Fails test 5 as read; this is a LEAD-to-candidate, one page short.**
- **Currency evidence:** live WordPress sitemap plus a current "Reasons for Joy: Katie's Story" impact feature; no dated artifact captured. **Weak on test 6 as read.**
- **Confidence:** **medium** — the catchment and eligibility are first-party and unambiguous; contact and a dated artifact are missing.
- **Modality + provenance:** snowball — `cscn.ca/resources` "Regional" block → own site.
- **Already carried?** `grep -i deafblind` on both CSVs → **0 hits.** New.

## Special Olympics London — real, blocked, handed on

- Named on TVCC's recreation list as "Special Olympics · www.soolondon.com · 519-455-3323".
- `https://soolondon.com/sitemap.xml` — **LOADED-OK** (200, 456 b), and the sitemap is substantive: `/become-an-athlete`, `/become-a-coach`, `/become-a-volunteer`, `/sports-competition`, `/sport-schedule`, `/registration`, `/our-athletes`, `/about-intellectual-disabilities`, `/meet-our-council`, `/contact-us`, `/resources`.
- ⚠ **But every page is JS-only**: `/`, `/become-an-athlete` and `/contact-us` each return HTTP 200 (~34 KB) whose extractable text is **the page heading and the words "Special Olympics Ontario/London" and nothing else.** Platform is `assets.mywebsitebuilder.com`; **no `/api/`, `/svc/`, `wp-json` or JSON payload is present in the delivered HTML**, so the brief's "a JS-only page is a REST endpoint you haven't found" did not pay off here.
- **Currency signal, weak but real:** the builder asset carries `v=g-202606041306322559` — a **June 2026** build, so the site is maintained.
- ⚠ **`/about-intellectual-disabilities` in the sitemap is the disability hook** and `/registration` is the intake route — both are almost certainly what a caregiver needs, and both are behind the JS.
- **Verdict: LEAD.** Needs a browser pass. Do not write it off — a locally-run Special Olympics community with a sport schedule is a strong recreation row for the City of London.

---

## ⭐⭐ FAMILY SERVICE THAMES VALLEY — a **FIFTH** Passport body, and the referral rule nobody has written down

Prior files carry FSTV for its free **Adult Protective Service Worker (APSW)**. Walking its own
sitemap (`fstv.ca/sitemap.xml` → `page-sitemap.xml`, both **LOADED-OK**, 200) turns up a
developmental-services division with three more doors, **including a Passport service whose
intake rule is the interesting part**.

### FSTV Passport Program Services
`https://fstv.ca/developmental-services/passport-program-services/` — **LOADED-OK** (200, 123,446 b).
- **What it is (verbatim):** *"Family Service Thames Valley can help families **manage their Passport funding** through **coordination of supports, hiring and supervising support staff and managing the Passport funding** according to the Ministry of Community and Social Services guidelines."*
- ⚠ **THE ROUTING RULE, and it is the thing to carry:** *"If you currently have Passport funding and are looking for coordination support, please contact **Community Services Coordination Network (CSCN) at 1-877-480-2726**. **We receive referrals through CSCN.**"* — **you do not approach FSTV directly for this.** No other source in this sweep states that.
- **Eligibility, as FSTV states it:** *"Passport Program provides individualized funding to people **over the age of 18** with a **confirmed developmental disability**."* Uses: *"community support and participation, **caregiver respite**, or to hire a support worker."*
- **Cost:** ⚠ **no administration fee published** — the same gap as Hutton House and Alice Saddy.
- **Contact:** **500 South Street, Suite 2, London, ON N6B 1C3** · **519-433-0183** · reception@fstv.ca · **Charitable No. 107376154 RR 0001**.
- ⚠ **A dead-end link on FSTV's live page, both sides:** it offers *"Visit CSCN"* → `https://cscn.on.ca/en/passport-program/`. That URL **200s but redirects to `https://www.cscn.ca/` — the home page, not the Passport page.** The working page is `https://www.cscn.ca/passport-program-1` (**LOADED-OK**, 200, 172,286 b). So **CSCN has two domains and the older one collapses deep links to the root** — worth carrying, because a family clicking a partner's link lands somewhere that looks right and isn't.
- **Corroboration for a number the sweep already holds:** `04_provlocal` recorded **1-877-480-2726** as CSCN's intake/"Need Help Now" line and flagged that CSCN's own visible number and `tel:` href disagree. **A third party — FSTV — independently publishes the same number as the Passport-coordination referral line.** That strengthens the number and slightly widens what it is for.

### ⭐ FSTV Family Support Worker — the CHILDREN's counterpart to the APSW
`https://fstv.ca/developmental-services/family-services/` — **LOADED-OK** (200, 112,153 b).
- **What it is (verbatim):** *"Supporting families who have **a child with a developmental disability** to link to natural community supports, crisis and case management, and referrals to community services."*
- **What the worker actually does, verbatim:** *"Resource Information and Referral… **Case Management** – Assisting individuals and their families to develop support plans of their choosing… **Advocacy** – Advocating with or on behalf of people **having difficulty accessing service**… **Crisis** – Providing crisis management in situations where there has been a **drastic change in support needs**… Community Development/Education."*
- **How to apply — a direct line, which is rare and worth carrying:** *"Please call **519-433-0183 x 8512** to speak with the Family Support Worker."*
- ⚠ **This is a DIFFERENT service from the APSW the sweep already carries.** APSW = adults; **Family Support Worker = children.** Same agency, same building, two different populations and two different routes. Do not merge them.
- **Cost:** none published (FSTV's APSW is documented free by prior modality work).
- **Confidence:** **medium-high** — first-party, specific, with a direct extension. ⚠ **Currency caveat, stated:** the site footer reads **"© Copyright 2023"**, so the strongest dated artifact on these pages is three years old; the sitemap and live pages are current, but a verifier should get one dated confirmation.
- **Also on this site, not worked:** `/developmental-services/individual-services/` · `/counselling-services/single-session-counselling/` (a walk-in model) · `/counselling-services/groups/` · `/counselling-services/mhfa/` · `/about-us/crisis-resources/` (another snowball list) · **a full French-language mirror** (`/fr/services-aux-personnes-ayant-une-deficience-intellectuelle/`), which matters here because two of the four school boards are French.

---

## ⭐⭐⭐ THE STRUCTURAL FINDING OF THIS MODALITY: **FIVE Passport bodies in one service area, and no source names more than one**

Assembled only by walking five separate agencies' own sites. Nothing in the province's
registers, the county's directory or the CMSM's pages shows this:

| body | role | fee | route in |
|---|---|---|---|
| **CSCN** | the **Passport agency** (funder-side) | n/a | you do **not** apply here — apply through **DSO SWR** |
| **VON Middlesex-Elgin** | administration | ⭐ **8%** (published) | direct |
| **Hutton House** | administration ("purchases, submitting receipts, connecting to a support worker") | **not published** | Passport Facilitator |
| **Alice Saddy Association** | management, **two modes** (agency-managed, or assist-you-to-manage) | **not published** | direct |
| **Family Service Thames Valley** | management/coordination (hiring + supervising staff) | **not published** | ⚠ **referral via CSCN only** |

**Why this is worth a row rather than a footnote:** every family receiving Passport must choose
how the funding is administered, the choice has a real cost (VON's 8% of the allocation), and
the only body most families ever hear of is the one that assessed them. **One of the five will
not even take a direct call.** ⚠ **Open item: the four unpublished fees.** Four phone calls
would produce a genuinely unique comparison, and "not published" must never be shipped as "free".

### ⭐ DeafBlind Ontario — the count, and a precise negative alongside it
`https://deafblindontario.com/deafblind-service-locations/` — **LOADED-OK** (200; the correct path,
after `/where-we-are/` 404'd). It enumerates its whole network by town, and the counts are explicit:

> **Supported Living Homes:** Ayr · Barrie · Embrun · Georgina (3) · Innisfil · Kitchener ·
> **London (3)** · Oshawa · Ottawa · Peterborough (5) · Sudbury (3) · Vars · Waterloo
> **Community Services:** Belleville · Burlington · Casselman · Hawkesbury · Iroquois Falls (2) ·
> Kitchener · Lakeshore · Newmarket · Ottawa (3) · Pic River · Timmins

- ⭐ **THREE supported living homes in the City of London.**
- ⚠ **And the precise negative that sits beside it: London is NOT in the Community Services list.**
  So in this area DeafBlind Ontario offers **homes, not community/outreach services** — a
  distinction that decides whether the body is any use to a family who is not looking to move.
- **No Middlesex County town appears in either list.** *Grain:* the provider's own complete
  province-wide location enumeration. *Method:* first-party page read in full.
- This raises the candidate to **medium-high**; the only remaining gap is a local phone/address and
  a dated artifact.

---

## ⭐ LONDON CANNONBALLS BOCCIA CLUB — the club is ALIVE; it is the DOMAIN that died. And a NEW REGISTRY for this wave.

Following the brief's rule — *"when a domain probe fails, the next step is a REGISTRY, not another
domain probe"* — the boccia club resolves cleanly, and the answer reverses my earlier reading.

- **Registry record (first-party to the registry):** `https://parasportontario.ca/clubs/london-cannonballs-boccia-club` — **LOADED-OK** (200, 91,906 b; ⚠ the club content sits under a very large nav — a text-extract of the first 2,000 characters returns **only navigation**, which is a soft version of the blocked-200 and cost me two calls). Club id 163. Verbatim from the record:
  > "The London Cannonballs Boccia Club was **founded in 1989 by Canadian Paralympian Debbie Willows**. It is a local club that caters to athletes with disabilities. **Boccia is played indoors with leather-like balls. It is a game that anyone at any age can play, whether you can throw, kick, or use a ramp.**"
  > **Sports:** Boccia · **Disability Specific: Any , CP** · **Options: Recreational**
- ⚠ **THE DEFECT IS NOW DOUBLE-SOURCED, WHICH MAKES IT WORSE, NOT BETTER.** ParaSport Ontario's own "Find Us" button on that record **also points at `https://londoncannonballs.ca/`** — the domain that no longer resolves and whose last archived state was a **301 to `masteringonlineprofits.ca`**. **Two independent, respectable surfaces — the children's treatment centre and the provincial parasport body — both send a family to a hijacked domain.** ⚠ **Never ship that URL. Ship the registry record.**
- **Ages:** *"anyone at any age"* (registry's words). **Disability hook:** explicit — *"Any, CP"* (cerebral palsy), i.e. the club is disability-gated by design, which is what test 4 needs.
- **Unverified (from search-engine cache of the dead site and a third-party article, NOT first-party live):** practices *Wednesdays 6–8 pm at Stronach Community Centre*; email *londoncannonballs@gmail.com*; annual *Boccia Blast* tournament; an active Facebook page. ⚠ **The cached site still carried a "Boccia Blast 2024" notice, so the site was already stale before the domain lapsed.** Recorded as unverified precisely because a cache is not a source.
- **Confidence:** **medium-high that the club exists and is disability-specific** (independent registry + a Boccia Canada article on "28 Years of Boccia in London"); **low on current schedule and contact** — no live first-party surface exists.
- **Correction to my own earlier block in this file:** I recorded the Cannon Balls entry as "status UNSETTLED, web presence dead". **The web presence is dead; the club is not.** Both halves stand, but the emphasis was wrong and the registry settled it.

### ⭐⭐ NEW INSTRUMENT FOR THE WAVE — `parasportontario.ca` is a filterable adapted-sport club and venue registry
Not named anywhere in the finder brief's tooling section, and it is directly on-population:
- **`/clubs`** — *"Teams and Clubs. **Sort based on sports, options, location and disabilities served.**"* Club records carry sport, **disabilities served**, recreational-vs-competitive, and a link.
- **`/venues`** — *"Community centres, sports facilities and other **accessible venues**."*
- **`/sports`**, **`/services/adaptive-equipment`**, **`/our-services/equipment-rentals`** (*"Adaptive equipment for rent. Daily, weekly or monthly basis."*), **`/play-to-podium-fund`** (**grants**), **`/resource-centre/funding`**, **`/our-services/try-it-sessions`**, and **`/get-involved/join`** — *"**Membership is free**"*.
- ⚠ **This is the natural registry for the whole adapted-recreation class that TVCC's page only partially and stalely covers**, and it would independently re-derive London Blizzard, LWBA, Track 3 and the Cannonballs with current data. **Strongly recommended for the recreation modality in this and every remaining area.** I did not enumerate it — out of my lane and it deserves a proper pass, including establishing whether `/clubs` caps its result set.

---

# SUMMARY OF THIS MODALITY (my own leg; the two sub-agent legs have their own files)

**My leg — candidates by confidence:**
- **HIGH (5):** SARI Therapeutic Riding (⭐ physically in **Middlesex Centre**) · Brain Injury Association of London and Region · Hutton House **Passport Administration** · CSCN `/resources` as the area's canonical agency index · Family Service Thames Valley **Passport Program Services** (with the CSCN-referral-only rule)
- **MEDIUM-HIGH (5):** TVCC **Dental Funding** clinic (county catchment naming Middlesex) · London Blizzard Sledge Hockey · DeafBlind Ontario Services (**3 supported living homes in London**) · FSTV **Family Support Worker** (children's counterpart to the APSW) · London Cannonballs Boccia Club (registry-verified)
- **MEDIUM (2):** London Track 3 Adaptive Snow School · TVCC's **London-North** site (745 Fanshawe Park Rd W)
- **NEGATIVE / ENDED (3, and these are the valuable ones):** **Craigwood Youth Services — CLOSED Dec 2024** (Ailsa Craig, North Middlesex) · **Making Waves / SwimAbility — NO London chapter** (verified against the successor's complete enumeration) · **londoncannonballs.ca — domain hijacked**, linked by two respectable surfaces
- **CORRECTIONS/DEEPENINGS (4):** Alice Saddy's catchment is **per-programme** and one programme is **county-wide** (closes a prior file's "not published") · Alice Saddy's own page names a superseded body ("London/Middlesex Housing Authority") · CSCN's RPAC page cites a superseded statute · RPAC deepened from a one-liner to its statutory terms
- **LEADS (9):** Intro to ParaSwim · Special Olympics London (JS-only) · London Wheelchair Basketball Association (500s for ~2 years) · N'Amerind Friendship Centre · Women's Rural Resource Centre of Strathroy & Area (county grain, hook unproven) · Victim Services of Middlesex County · Assisted Living Southwestern Ontario (domain not found) · Mnaasged / SOAHAC / Atlohsa · London Family Court Clinic

**My three best finds:**
1. ⚠⚠ **Craigwood closed** — a 70-year children's mental-health agency **inside one of the eight**, still funded in the most recent published Public Accounts, still serving a 200-status page. It is the sweep's clearest proof that the register the brief recommends for currency **is not currency evidence**.
2. ⭐⭐⭐ **Five Passport bodies in one service area** (CSCN · VON at 8% · Hutton House · Alice Saddy · FSTV), each with a different role, only one published fee, and **one reachable only by CSCN referral**. Assembled from five agencies' own sites; no source names more than one.
3. ⭐⭐ **TVCC's Community Recreation Links page** — nine adapted-recreation organisations that exist nowhere else in this sweep, including **SARI in Arva (Middlesex Centre)** — and **three of the nine links are dead, one now pointing at an unrelated commercial site.** The same page is simultaneously the best find and the clearest defect.

**Who covers Adelaide-Metcalfe / Thames Centre / Middlesex Centre** — see `06_snowball_sub_dd.md` §A
for the full evidence. In short: **the question is malformed at the municipal grain** (DSO South
West allocates by county and matches by vacancy); **Middlesex Centre is covered outright** (Crest
Support Services names **Ilderton**); **Adelaide-Metcalfe and Thames Centre are named by no agency
and excluded by none** — and Thames Centre additionally has a **Community Employment Choices office
in Dorchester**.
---

## ⭐⭐ I THEN ENUMERATED THAT REGISTRY, and it holds a parasport club **inside Middlesex County**

`https://parasportontario.ca/clubs` — **LOADED-OK** (200, **326,527 bytes**). ⚠ **Cap test, per the
brief:** the whole directory renders on **one page** — **225 unique `/clubs/<slug>` hrefs**, no
pager, no round-number repetition, so this is an enumeration rather than a capped search. (The 225
mixes individual clubs with sport-category hub pages such as `boccia-clubs`, `sledge-hockey-clubs`,
`wheelchair-basketball-clubs`.)

**The complete London / Middlesex set in that enumeration — SEVEN clubs:**

| club | sport | what the record says |
|---|---|---|
| ⭐⭐ **Ilderton Curling Club** | **Wheelchair Curling** | **Ilderton is in MIDDLESEX CENTRE** — a parasport club physically in one of the eight. Record: *"Sports: **Wheelchair Curling** · **Disability Specific: Any** · **Options: Competitive and Recreational**"*, and *"Be a part of our growing community and join over 3,000 curlers from around the province. See our website for league options and member rates."* **LOADED-OK.** |
| ⭐ **London Phantoms Goalball** | Goalball | *"Sports: Goalball · **Disability Specific: Any , Blind** · Options: Recreational."* *"London Goalball offers a fun, recreational goalball experience… **NCCP goalball coaches and an experienced referee** run the practices which consist of a mixture of drills and game time."* **LOADED-OK.** **Not named on TVCC's list; new to this sweep.** |
| ⭐ **London Western Track & Field Club** | Athletics | in the enumeration; record not read. **New to this sweep.** |
| London Cannonballs Boccia Club | Boccia | worked above |
| London Blizzard Sledge Hockey | Para ice hockey | worked above |
| London Track 3 | Adaptive snowsports | worked above |
| London Wheelchair Basketball Association | Wheelchair basketball | worked above — ⚠ **the registry carries it, so the association is listed as current even though its own server has 500'd for ~2 years.** That is the registry doing exactly the job the brief describes: **STRONG for existence, WEAK for currency.** |

⚠ **Two honest limits on this enumeration.** (1) **SARI is NOT in it** — the province's parasport
registry does not carry the therapeutic-riding centre in Arva, although it carries five other
therapeutic-riding bodies (PARD, Prance, Pride Stables, Sunrise, WETRA). **No single registry covers
this class**, which is the brief's "treat any one alone as a seed set" rule showing up again.
(2) **No Strathroy, Glencoe, Parkhill, Lucan, Dorchester or Newbury club appears** — *grain:* the
registry's complete province-wide club enumeration; *method:* single-page enumeration of 225 slugs.
**Ilderton is the only Middlesex County entry.** That is a "not in this registry" finding, not a
finding that no adapted sport exists in those towns.

**London Western Track & Field Club — record read (LOADED-OK).** *"We cater to **all ages and
abilities, including para-athletes**, and across all event disciplines within the sport. Sports:
Athletics · **Disability Specific: Any** · Options: Competitive and Recreational."* Plus: *"We are
**London's ONLY full-service track and field club**, meaning we have a full coaching staff to cater
to all event disciplines."* ⚠ Note the shape of the hook: this is an **inclusive mainstream club**
rather than a disability-gated programme — a distinction worth preserving in a row, because the two
answer different caregiver questions.

**N'Amerind Friendship Centre — checked, remains a LEAD.** `https://www.namerind.on.ca/` **LOADED-OK**
(200, 45,918 b). Self-description: *"a non-profit organization committed to the promotion of
physical, intellectual, emotional and spiritual well-being of Indige[nous]…"* with four programme
folders — **Children & Youth · Healing and Wellness · Health and Social · Justice**. ⚠ **No
disability keyword appears anywhere on the home page** (`disab`, `accessib`, `special needs` all
return nothing). So: **TVCC lists it on a page for families of children with disabilities, but
N'Amerind's own front page states no disability stream.** That is exactly the brief's 37%
eligibility-prose case — the hook, if it exists, will be inside a programme page, and the four
programme pages were not read. **Handed on with the specific pages named.**

