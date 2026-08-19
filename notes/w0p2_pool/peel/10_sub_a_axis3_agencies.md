axis 3 agency side: SWEPT, 7 found

*(Provisional verdict written at tool-call ~10; hunt continues below — Community Living Ontario, GOALS, Karis, Peel Public Health, BCCL and the off-host leg are appended as they complete.)*

---

## BROWSER-NEEDED

1. **`https://bramptoncaledoncl.ca/` (and `/programs-services/`, `/sitemap_index.xml`, `/wp-json/wp/v2/pages`)**
   — **Question:** does Brampton Caledon Community Living publish any programme of its own on sexuality, healthy relationships, personal safety or abuse prevention (as opposed to the two recreation groups it co-delivers with Kerry's Place, which I did capture)?
   — **Why:** the whole host is behind Cloudflare bot-verification. `curl` with a browser UA returns **403** on `/`, `/sitemap.xml`, `/sitemap_index.xml`, `/wp-sitemap.xml` and `/wp-json/wp/v2/pages`. `https://r.jina.ai/https://bramptoncaledoncl.ca/sitemap_index.xml` returns the interstitial ("Performing security verification… This page maybe requiring CAPTCHA"). This is a **fetch-block, not an absence** — no absence claim is made for BCCL.

2. **`https://karis.org/our-services`** — **Question:** does Karis Disability Services' Peel/Halton service list include a relationships, sexuality, personal-safety or abuse-prevention offering? `karis.org` root loads 200 but is a JS-rendered app: the served HTML contains only two internal links (`/our-services`, `/get-involved/family-camp`); there is no sitemap (`/sitemap.xml` → 404 soft page) and no WP REST. Server-rendered text is not retrievable by curl.

3. **`https://www.peelregion.ca/health/sexuality/` (and Peel Public Health sexual-health clinic pages)** — **Question:** does Peel Public Health publish a **disability accommodation or adapted stream** for its sexual-health education/clinic services (e.g. an accessible clinic, an adapted curriculum, a DD-specific referral path)? See HUNT RECORD for what the fulltext search parameter returned; a rendered read is needed to be sure the accommodation prose is not JS-injected.

---

## HUNT RECORD

**Tool calls used: 18 (Bash 16, Write 2). WebSearch calls used: 0.**
**I ran out of search: NO.**

### Domain / tooling corrections found the hard way
- `communitylivingmississauga.ca` **does not exist** (NXDOMAIN). Community Living Mississauga's live domain is **`www.clmiss.ca`**; `communitylivingmississauga.com` 301-redirects to it. Both loaded **200**.
- `bramptoncaledoncl.ca` is Cloudflare-gated → 403 to curl and to r.jina.ai on every path tried. See BROWSER-NEEDED #1.
- `cwsds.ca` has **no sitemap at all** (`/sitemap.xml` 404, `/sitemap_index.xml` 404, `/wp-sitemap.xml` 404) — enumerated instead via `wp-json`.
- `karis.org` — no sitemap; JS-rendered. See BROWSER-NEEDED #2.
- WP REST `?page=2` on several hosts returns **HTTP 400** once the result set is exhausted — that is "no more items", not an error.

### Sources swept, with what each returned
| Source | Method | Result |
|---|---|---|
| `www.clmiss.ca` (Community Living Mississauga) | `wp-json/wp/v2/pages` (59 pages) + `posts` (172 posts, 2 pages of results) — **full body text** grepped against 19 vocabularies | **ZERO** sexuality / relationships / abuse-prevention education programme. Programme pages enumerated in full: Residential Supports, Supported Independent Living, Family Home, Residential Support–POS, Community Base Sites, Day Supports, Social/Recreational, Child and Youth Programs, Community Supports, Links Program, Job Path, Community on Campus, Community Engagement Resource Initiative, Community Engagement Teen Initiative, ECE Resource Services, Summer Teen Activity Program, Summer Work Experience, Summer Support, Weekend Respite Programs, Planning Services, Service Coordination, Parent Groups, Information Sessions, Sibling Workshop. None is an axis-3 programme. |
| `www.marycentre.com` (Mary Centre — Toronto/York/**Peel**) | `wp-json` pages (36) + posts (20), full body text, same 19 vocabularies | **ZERO.** Whole programme set is: Adult DD Respite (Toronto/York/Peel), Day Programs, Community Connections Support, Faith Inclusion-Outreach, Planning with a DD Adult. No sexuality/relationships/safety education. |
| `cwsds.ca` (Community Western Services for Developmental Services — Peel + Halton) | `wp-json` pages (17) + posts (4), full body text | **ZERO.** Site is thin: About/History/Team/Programs and Services/How To Access Services/Careers/Donate. Only hits were "consent" in Terms of Use and "boundaries" in a job ad. |
| `kerrysplace.org` (Kerry's Place Autism Services) | Yoast sitemap index → `location-sitemap.xml` (15 locality terms, **`peel` present**), `product-sitemap.xml` (98 programmes), `page-sitemap.xml` (114), `resource-sitemap.xml` (66); then `wp-json/wp/v2/product` pulling **all 98 programme records with full body text + `location` / `age` / `audience` / `format` / `topic` taxonomy IDs**; taxonomy terms resolved via `wp-json/wp/v2/{location,age,audience,format,topic}` | **7 axis-3 finds.** 46 of 98 programmes are Peel-tagged (`location` term id **111**). The `topic` taxonomy has a dedicated term **125 = "Sexuality"** and **105 = "Safety"**. Detail below. |
| `kerrysplace.org/about-us/ontario-autism-services-near-you/` | curl, LOADED-OK 200 | Confirms a **physical Peel office: Brampton — 178 John St, Suite 300, Brampton ON L6W 2A4, (905) 457-8711**, inside the Central Region branch which "serves several municipalities, including: Dufferin Halton **Peel** Simcoe County Waterloo Wellington York Region". |
| `bramptoncaledoncl.ca` | curl + r.jina.ai, all paths | **403 / CAPTCHA interstitial — NO absence claimed.** BCCL programming is nonetheless partly visible off-host: Kerry's Place names BCCL as the **co-delivery partner** for *Life Skills* (with the Town of Caledon) and *F.I.T.* |
| `karis.org` | curl root + sitemap probe | JS-rendered, unreadable — **NO absence claimed.** |

### Queries that came back empty (recorded because empties are evidence)
Against the full body text of clmiss / marycentre / cwsds: `healthy relationship`, `relationships and sexuality`, `sexual health`, `sexuality`, `abuse prevention`, `personal safety`, `consent`, `boundaries` / `healthy boundaries`, `dating`, `friendship and dating`, `circles curriculum`, `body safety`, `social skills`, `self-advocacy` / `self advocacy`, `puberty`, `intimacy`, `exploitation`, `safe relationships`. The only non-noise near-miss was **`clmiss.ca/reporton/`** — that is the provincial **ReportON** abuse-reporting line (MCCSS), i.e. a reporting duty page, not an education programme; and `clmiss.ca/complaint-process/`.

### Not yet swept when this section was written
Community Living Ontario (provincial), GOALS (Peel autism adult services), Peel Public Health / Region of Peel disability accommodation, the Circles / SIECCAN / Healthy Relationships Plus curricula, and the off-host verification leg — appended below.

---

## STRUCTURED RECORDS

### 1. PEERS® for Young Adults — Kerry's Place Autism Services
KIND: program
CATCHMENT: "Regions Dufferin, Halton, **Peel**, Simcoe, Toronto, Waterloo, Wellington, York" (programme page's own Regions field). Delivered from the Central Region branch, whose Peel site is the Brampton office at 178 John St, Suite 300.
DISABILITY_HOOK: "The Program for the Education and Enrichment of Relational Skills (PEERS®) for Young Adults is a group program for Autistic adults ages 18 – 35 who want to learn and practice the social skills connected with developing and maintaining both friendships and dating relationships." — audience field: "Autistic Adults 18+"
AGES: 18–35 (age taxonomy: 18, 19–29, 30+; audience "Autistic Adults 18+")
COST: "Cost $2000" (as published on the programme page). 16 weeks, 1.5 hr/week.
ROUTE: "Registering with our Intake Team is the first step to receiving services from Kerry's Place. Haven't registered? Fill out our intake form to get started." Active sessions listed on My Community Hub.
URLS: https://kerrysplace.org/product/peers-for-young-adults/ — LOADED-OK 200 (child) · https://kerrysplace.org/autism-services-ontario/groups/ — parent, LOADED-OK 200 · https://kerrysplace.org/about-us/ontario-autism-services-near-you/ — LOADED-OK 200 (Brampton address) · https://kerrysplace.org/product-sitemap.xml — LOADED-OK 200
CONTACT: 1-833-77-KERRY / 1-833-775-3779 · info@kerrysplace.org · Brampton office (905) 457-8711, 178 John St Suite 300, Brampton ON L6W 2A4
CURRENCY_EVIDENCE: WP `modified` = **2026-08-04**; programme is listed live in the Yoast product sitemap regenerated 2026-08-19.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: **This is the axis-3 find.** It is the only Peel-delivered programme located anywhere in this sweep that teaches **dating and romantic-relationship skills** to adults with a developmental disability, and it is an evidence-based, RBA-supervised curriculum (PEERS®, UCLA). It is exactly the thing the index side (all 563 healthline records across 20 taxonomy nodes) failed to surface — because no healthline taxonomy node for sexuality/relationships education for people with disabilities exists. Note the $2000 price: it is a purchased service, plausibly Passport- or OAP-fundable, which is itself caregiver-relevant.
SOURCE_SECTION: kerrysplace.org `product` REST records filtered on `location` term 111 (peel)

### 2. PEERS® for Adolescents — Kerry's Place Autism Services
KIND: program
CATCHMENT: "Regions Dufferin, Halton, **Peel**, Simcoe, Toronto, Waterloo, Wellington, York"
DISABILITY_HOOK: "PEERS® is a group social intervention program for Autistic teens ages 13 – 17 who want to learn and practice the social skills connected with developing and maintaining friendships." — Additional Information: "**ASD diagnosis**"
AGES: 13–17
COST: "Cost $1,325" · 14 weeks, 1.5 hr/week · In-Person & Virtual
ROUTE: Kerry's Place Intake Team / intake form; sessions on My Community Hub. Includes parallel caregiver ("social coach") sessions.
URLS: https://kerrysplace.org/product/peers-for-adolescents/ — LOADED-OK 200 · parent https://kerrysplace.org/autism-services-ontario/groups/ — LOADED-OK 200
CONTACT: 1-833-775-3779 · info@kerrysplace.org · Brampton (905) 457-8711
CURRENCY_EVIDENCE: WP `modified` = 2026-04-06; live in the 2026-08-19 sitemap.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The adolescent half of the same evidence-based relational-skills curriculum. Friendship-formation only (no dating module at this age band) — so it is the "relationships" side of axis 3 without the sexuality side, and should be described that way rather than over-claimed.
SOURCE_SECTION: same

### 3. My Safe Life — Kerry's Place Autism Services (with SophiaSafety)
KIND: program
CATCHMENT: "Regions Durham, Halton, **Peel**, Toronto, Wellington"
DISABILITY_HOOK: "This group program is for **Autistic children ages 5-9** who want to learn the facts about staying safe online and offline." — Additional Information: "**ASD diagnosis**"
AGES: 5–9
COST: "Cost $260" · 2 hours/week for 10 weeks · In-Person group
ROUTE: Kerry's Place Intake Team / intake form; sessions on My Community Hub.
URLS: https://kerrysplace.org/product/my-safe-life/ — LOADED-OK 200 · parent https://kerrysplace.org/autism-services-ontario/groups/ — LOADED-OK 200
CONTACT: 1-833-775-3779 · info@kerrysplace.org · Brampton (905) 457-8711
CURRENCY_EVIDENCE: WP `modified` = 2026-01-15; live in the 2026-08-19 sitemap.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The **personal-safety / body-safety** end of axis 3 for young children with a DD. Its own topic list is "Home safety, **People safety**, Online safety, Travel safety, Fire safety, Injury prevention, Emergencies versus non-emergencies" — "people safety" is the abuse-prevention-adjacent content, delivered in partnership with SophiaSafety. Do not over-claim it as sexuality education; it is personal-safety education.
SOURCE_SECTION: same

### 4. Home Safety — Kerry's Place Autism Services (with SophiaSafety)
KIND: program
CATCHMENT: "Regions Durham, Halton, **Peel**, Toronto, Wellington"
DISABILITY_HOOK: "This group program is for **Autistic youth and teens ages 10-14** who want to grow their independence and safety." — Additional Information: "**ASD diagnosis**"
AGES: 10–14
COST: "Cost $260" · 2 hours/week for 10 weeks · In-Person group
ROUTE: Kerry's Place Intake Team / intake form; My Community Hub.
URLS: https://kerrysplace.org/product/home-safety/ — LOADED-OK 200 · parent https://kerrysplace.org/autism-services-ontario/groups/ — LOADED-OK 200
CONTACT: 1-833-775-3779 · info@kerrysplace.org · Brampton (905) 457-8711
CURRENCY_EVIDENCE: WP `modified` = 2026-01-15; live in the 2026-08-19 sitemap.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The 10–14 continuation of the same personal-safety strand: "Street smarts / **People safety** / Community safety / Online safety / Fire safety / Accident prevention and first aid / Weather safety / Emergencies versus non-emergencies"; participants receive the Home Alone Safety manual and a certificate.
SOURCE_SECTION: same

### 5. Online Safety and Video Gaming — Kerry's Place Autism Services
KIND: program
CATCHMENT: "Regions Durham, Halton, **Peel**, Toronto, Wellington"
DISABILITY_HOOK: "This group session is for **Autistic youth and teens ages 10-17** who want to stay safe while using social media, apps and video games." — Additional Information: "**ASD diagnosis**"
AGES: 10–17
COST: "Cost $220" · 2 hours/week for 10 weeks
ROUTE: Kerry's Place Intake Team / intake form; My Community Hub.
URLS: https://kerrysplace.org/product/online-safety-and-video-gaming/ — LOADED-OK 200 · parent https://kerrysplace.org/autism-services-ontario/groups/ — LOADED-OK 200
CONTACT: 1-833-775-3779 · info@kerrysplace.org · Brampton (905) 457-8711
CURRENCY_EVIDENCE: WP `modified` = 2026-01-15; live in the 2026-08-19 sitemap.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Online exploitation/cyberbullying is the modern front of abuse-prevention education for this population, and this is the only Peel-delivered instance of it found. Content: "cyberbullying, using apps, sharing on social media, internet exploration and online gaming."
SOURCE_SECTION: same

### 6. Supporting the Self: A Self-Advocacy Group — Kerry's Place Autism Services
KIND: program
CATCHMENT: "Regions Durham, Halton, **Peel**, Toronto, Wellington"
DISABILITY_HOOK: "This hands-on group is designed to enhance self-knowledge and develop self-advocacy skills in **Autistic youth and teens ages 8-12**." — Additional Information: "**ASD Diagnosis required**"
AGES: 8–12 (age taxonomy also carries 13, 14 — treat 8–12 as the published band)
COST: "Cost $220" · 2 hours/week for 10 weeks · In-Person group
ROUTE: Kerry's Place Intake Team / intake form; My Community Hub.
URLS: https://kerrysplace.org/product/supporting-the-self-a-self-advocacy-group/ — LOADED-OK 200 · parent https://kerrysplace.org/autism-services-ontario/groups/ — LOADED-OK 200
CONTACT: 1-833-775-3779 · info@kerrysplace.org · Brampton (905) 457-8711
CURRENCY_EVIDENCE: WP `modified` = 2026-01-13; live in the 2026-08-19 sitemap; the programme's own category list includes "Safety".
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Self-advocacy is the named upstream capability in abuse prevention for people with DD — "learn how to 'put it all together' to create a personal profile that they can use to advocate for their needs at school, recreational activities, and in the community." Kerry's Place itself files it under the Safety category.
SOURCE_SECTION: same

### 7. Autism, Gender and Sexuality: Understanding the Connection — Kerry's Place Autism Services
KIND: program
CATCHMENT: "Regions **Province-Wide (Ontario)**" — delivered virtually by Kerry's Place, whose Peel local delivery agent/office is Brampton (178 John St, Suite 300). Peel families are in scope.
DISABILITY_HOOK: "This workshop introduces participants to how **a diagnosis of Autism** may influence or impact a child or youth's journey with gender and sexual identity." — Who is this for: "**Caregivers of Autistic Children Under 18**"; Additional Information: "Foundational Family Service, Caregivers of children Under 18, Caregivers of children/youth identifying as 2SLGBTQ+"
AGES: caregiver-facing (18+ audience) about children/youth under 18
COST: "**Cost FREE**" · 2.5 hrs · Virtual workshop · flagged "Foundational Family Service" (i.e. OAP FFS-funded)
ROUTE: Kerry's Place intake form / My Community Hub session listing.
URLS: https://kerrysplace.org/product/autism-gender-and-sexuality-understanding-the-connection-workshop/ — LOADED-OK 200 · parent https://kerrysplace.org/autism-services-ontario/learning-and-development/ — LOADED-OK 200
CONTACT: 1-833-775-3779 · info@kerrysplace.org
CURRENCY_EVIDENCE: WP `modified` = 2026-02-12; live in the 2026-08-19 sitemap; carries the site's dedicated `topic` term **"Sexuality"**.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The **only free, explicitly sexuality-titled** offering reachable by a Peel family with a disabled child found in this whole sweep. It is caregiver-facing rather than person-facing — describe it as such — and it is an OAP Foundational Family Service, so it costs the family nothing.
SOURCE_SECTION: kerrysplace.org `product` records carrying `topic` term 125 ("Sexuality")

### 8. Letting In: Supporting 2SLGBTQ+ Autistic Youth — Kerry's Place Autism Services
KIND: program
CATCHMENT: "Regions Province-Wide (Ontario)" — virtual; Kerry's Place Peel office Brampton.
DISABILITY_HOOK: "This workshop is geared towards **parents and caregivers of 2SLGBTQ+ Autistic youth**, 18 years and younger, who want to learn best practices for supporting their child."
AGES: caregiver-facing, about youth ≤18
COST: "**Cost FREE**" · 2.5 hrs · Virtual workshop + post-group consult · Foundational Family Service
ROUTE: Kerry's Place intake form / My Community Hub.
URLS: https://kerrysplace.org/product/letting-in-supporting-2slgbtq-autistic-youth-workshop-and-post-group-consult/ — LOADED-OK 200 · parent https://kerrysplace.org/autism-services-ontario/learning-and-development/ — LOADED-OK 200
CONTACT: 1-833-775-3779 · info@kerrysplace.org
CURRENCY_EVIDENCE: WP `modified` = 2026-02-04; live in the 2026-08-19 sitemap; `topic` term "Sexuality".
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Second of the two sexuality-tagged caregiver workshops; free, and the companion youth group (*Queerly Autistic*, ages 8–17, virtual, FREE, OAP-eligible — https://kerrysplace.org/product/queerly-autistic/, LOADED-OK 200) gives the person-facing counterpart. Ship the pair or ship this with Queerly Autistic named in the route.

### 9. Life Skills — Kerry's Place Autism Services **with Brampton Caledon Community Living and the Town of Caledon**
KIND: program
CATCHMENT: "Regions **Peel**" (sole region on the record — `location` = [111] only). Delivered in Caledon.
DISABILITY_HOOK: "This 10-week recreation and respite group supports **autistic youth and teens ages 12–17** through engaging activities within the community focused on independence and social connection." Audience terms: "Autistic Children and Youth" / "Autistic Children/Youth 12-17".
AGES: 12–17
COST: not published on the programme page (no Cost field rendered) — NEEDS-VERIFICATION by phone
ROUTE: Kerry's Place Intake Team / intake form; My Community Hub. Co-delivered with BCCL + Town of Caledon.
URLS: https://kerrysplace.org/product/life-skills/ — LOADED-OK 200 · parent https://kerrysplace.org/autism-services-ontario/groups/ — LOADED-OK 200
CONTACT: 1-833-775-3779 · info@kerrysplace.org · Brampton (905) 457-8711
CURRENCY_EVIDENCE: WP `modified` = 2026-02-25; live in the 2026-08-19 sitemap.
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: Included for axis 3 because its own description names "**personal safety**" among the skills built ("money management, personal safety, community awareness, and social interaction"), and because it is the **only route by which Brampton Caledon Community Living's own programming became visible at all**, BCCL's site being fetch-blocked. Peel-only catchment. Cost unpublished.
SOURCE_SECTION: kerrysplace.org `product` REST, `location` = [111]

---

*(sweep continues — remaining agencies and the off-host leg appended below)*

### RAW LEAD (being verified): Peel Behavioural Services — "Preventative Sexual Health Education Program"
WebSearch surfaced `https://www.peelbehaviouralservices.ca/services` describing individualized education on "boundaries/relationships/social skills, consent/assent, healthy sexual expression, and abuse prevention", with clients required to be in day or work programs at **Community Living Mississauga** and **Brampton-Caledon Community Living**. Verifying now.

### ✅ LEAD CONFIRMED — Peel Behavioural Services, Preventative Sexual Health Education Program
`curl` and `r.jina.ai` BOTH 403 on peelbehaviouralservices.ca (Cloudflare/CDN "Robot Challenge Screen"), but **WebFetch got through** and returned the page. Full record below (record #10). Programme list on that page: Core Program (Pre-School, Child, Adult), **Preventative Sexual Health Education Program**, Foundations Program, Children's Therapeutic Respite Program, Take Charge Groups.
