axis 3 agency side: SWEPT, 11 found

---

## BROWSER-NEEDED

1. **`https://bramptoncaledoncl.ca/en/support-services/community-living-supports/`** (and `/`, `/sitemap_index.xml`, `/wp-json/wp/v2/pages`)
   — **Question:** does Brampton Caledon Community Living publish a programme of its own on sexuality, healthy relationships, personal safety or abuse prevention — separate from (a) the two Kerry's Place recreation groups it co-delivers and (b) its role as the day/work-programme host for Peel Behavioural Services' Foundations Program?
   — **Why:** the whole host is behind Cloudflare bot-verification. `curl` with a browser UA returned **403** on `/`, `/sitemap.xml`, `/sitemap_index.xml`, `/wp-sitemap.xml` and `/wp-json/wp/v2/pages`; `https://r.jina.ai/https://bramptoncaledoncl.ca/sitemap_index.xml` returned the interstitial ("Performing security verification… This page maybe requiring CAPTCHA"). **This is a fetch-block, not an absence — no absence is claimed for BCCL.**

2. **`https://karis.org/our-services`** — **Question:** does Karis Disability Services' Peel service list include a relationships, sexuality, personal-safety or abuse-prevention offering of its own? (Karis is confirmed active in Peel — Peel Behavioural Services names it as the partner on both the Children's Therapeutic Respite Program and the Take Charge Groups.) `karis.org` root loads 200 but is a JS-rendered app: the served HTML contains only two internal links (`/our-services`, `/get-involved/family-camp`); `/sitemap.xml` 404s; no WP REST. **No absence claimed for Karis.**

3. **`https://www.peelbehaviouralservices.ca/9-workshops/15-clientgroup-sessions`** — **Question:** does the "Client Group Sessions" workshops page list a *group-delivered* sexual-health / healthy-relationships session (as opposed to the individualized Preventative Sexual Health Education Program on `/services`), and does it give session dates, cost, or a self-referral route? The host 403s to curl AND to r.jina.ai; **WebFetch got through to `/services` and `/` but is the only working channel**, and a rendered read would confirm.

4. **`https://www.peelbehaviouralservices.ca/services`** — **Question:** is the "temporarily pausing new referrals … [including the] adult preventative sexual health education program" notice still current as of the read date? This is the single most consequential operational fact in this file and it should be confirmed visually before shipping.

---

## HUNT RECORD

**Tool calls used: 44 (Bash 32, Write 3, Read 1, WebSearch 4, WebFetch 3, ToolSearch 1).**
**WebSearch calls used: 4 of the ~12–15 budget. I ran out of search: NO.**

### Tooling / domain corrections found the hard way (worth carrying forward)
- **`communitylivingmississauga.ca` does not exist — NXDOMAIN.** Community Living Mississauga's live domain is **`www.clmiss.ca`**; `communitylivingmississauga.com` 301-redirects to it. Both loaded 200. The task brief's domain was wrong.
- `bramptoncaledoncl.ca` — Cloudflare-gated, 403 to curl **and** to r.jina.ai. See BROWSER-NEEDED #1.
- `peelbehaviouralservices.ca` — 403 to curl (Cloudflare) **and** r.jina.ai ("Robot Challenge Screen"), but **WebFetch retrieved it cleanly**. Where curl and jina both fail, try WebFetch before declaring a page unreadable.
- `cwsds.ca` has **no sitemap at all** (`/sitemap.xml`, `/sitemap_index.xml`, `/wp-sitemap.xml` all 404) — enumerated via `wp-json` instead.
- `karis.org` — no sitemap, JS-rendered. See BROWSER-NEEDED #2.
- WP REST `?page=N` returns **HTTP 400** once the result set is exhausted; that means "no more items", not a failure.
- `peel.cioc.ca` has **no `/search?q=` endpoint** (404). Its working paths are `/browsebyorg.asp?Let=X`, `/browsebysubj.asp?Let=X`, `/bresults.asp?SubjID=N`, `/record/<ID>`.
- `centralwesthealthline.ca/searchResults.aspx?q=` is a **404** — that is not the search endpoint.
- `peelregion.ca` search parameter `search_api_fulltext` confirmed working: `healthy+relationships`→40, `sexual+health`→90, `sexuality`→94, `abuse+prevention`→16, `developmental+disability`→11, `disability+accommodation`→49. Sane counts, no 2,881-record blowout.

### Sources swept — every one, including the empties

| Source | Method | Result |
|---|---|---|
| **`www.clmiss.ca`** (Community Living Mississauga) | `wp-json/wp/v2/pages` (**59 pages**) + `posts` (**172 posts**, 2 result pages) — full body text, grepped against 19 vocabularies | **ZERO axis-3 programme of its own.** Complete programme set enumerated: Residential Supports, Supported Independent Living, Family Home, Residential Support–Purchase of Service, Community Base Sites, Day Supports, Social/Recreational, Child and Youth Programs, Community Supports, Links Program, Job Path, Community on Campus, Community Engagement Resource Initiative, Community Engagement Teen Initiative, ECE Resource Services, Summer Teen Activity Program, Summer Work Experience Program, Summer Support, Weekend Respite Programs, Planning Services, Service Coordination, Parent Groups, Information Sessions, Sibling Workshop. **But see record #1 — CLM is a day/work-programme host through which its clients reach Peel Behavioural Services.** |
| **`www.marycentre.com`** (Mary Centre — Toronto/York/**Peel**) | `wp-json` pages (**36**) + posts (**20**), full body text, same 19 vocabularies | **ZERO.** Whole programme set: Adult Developmental Disability Respite (Toronto/York/Peel), Day Programs, Community Connections Support, Faith Inclusion-Outreach, Planning with a DD Adult. No sexuality/relationships/safety education. |
| **`cwsds.ca`** (CWSDS — Peel + Halton) | `wp-json` pages (**17**) + posts (**4**), full body text | **ZERO.** Thin site: About/History/Team/Programs and Services/How To Access Services/Careers/Donate/Project Transform. Only hits: "consent" in Terms of Use, "boundaries" in a job ad. |
| **`communitylivingontario.ca`** (provincial) | `wp-json` pages (**110**) + posts (**231**), full body text, 14 vocabularies | **ZERO programme, and no Peel local delivery.** Hits were advocacy/press content only (human trafficking of people with intellectual disabilities, *The Right to Decide*, legal capacity). CLO is an association of member agencies; it does not deliver locally. **OUT-OF-SCOPE, recorded as record #14.** |
| **`kerrysplace.org`** (Kerry's Place Autism Services) | Yoast sitemap index → `location-sitemap.xml` (15 locality terms, **`peel` present**), `product-sitemap.xml` (98 programmes), `page-sitemap.xml` (114), `resource-sitemap.xml` (66); then `wp-json/wp/v2/product` pulling **all 98 programme records with full body text plus `location`/`age`/`audience`/`format`/`topic` taxonomy IDs**, with the terms resolved via `wp-json/wp/v2/{location,age,audience,format,topic}` | **9 axis-3 finds.** 46 of 98 programmes are Peel-tagged (`location` term **111**). The site has a dedicated `topic` term **125 = "Sexuality"** (3 programmes) and **105 = "Safety"** (15 programmes). |
| `kerrysplace.org/about-us/ontario-autism-services-near-you/` | curl, LOADED-OK 200 | **Physical Peel office confirmed: Brampton — 178 John St, Suite 300, Brampton ON L6W 2A4, (905) 457-8711**, within the Central Region branch that "serves several municipalities, including: Dufferin Halton **Peel** Simcoe County Waterloo Wellington York Region". |
| **`peelbehaviouralservices.ca`** | curl 403 → r.jina.ai 403 → **WebFetch 200** on `/services` and `/` | **THE FIND: the Preventative Sexual Health Education Program.** Record #1. Full programme list on `/services`: Core Program (Pre-School/Child/Adult), **Preventative Sexual Health Education Program**, Foundations Program, Children's Therapeutic Respite Program, Take Charge Groups. |
| **`peelregion.ca`** — Peel Public Health | `search_api_fulltext` × 6 vocabularies (counts above); then direct loads of `/health/sexual-health` (200), `/health/sexual-health/your-sexual-health` (200), `/business/teachers-educators/healthy-schools/school-health-program` (200); `/health/sexual-health/sexual-health-clinics` 404 → live path is `/services/healthy-sexuality-clinics` | **NO published disability-adapted stream.** The only "accessib\*" matches on all three loaded pages were the site-wide footer "Accessibility" link and, on the School Health Program page, generic prose about "activities regardless of their gender, size, or ability". Off-host corroboration: the peel.cioc.ca record for the Brampton Healthy Sexuality Clinic (CWL0844) gives Eligibility as **"People who need sexual health services"** and Accessibility as **"Fully Accessible"** — i.e. physical accessibility only, no adapted educational stream, no DD eligibility hook. Record #13. |
| **`peel.cioc.ca`** (Community Information Partners Peel / CDRCP — the **off-host index leg**) | `/browsebysubj.asp?Let={A,R,S}` to enumerate the subject taxonomy, then `/bresults.asp?SubjID=` for each matching node; plus `/browsebyorg.asp?Let=P` and `/record/CDR1762`, `/record/CWL0844` | Subject taxonomy **does** carry "Sex education", "Sexuality", "Sexual assault", "Abuse", "Safety", "Advocacy". **"Sex education" = 2 records; "Sexuality" = 8 records; "Safety" = 18 records — and NOT ONE is a disability-specific programme.** Full enumeration below. |
| **`bramptoncaledoncl.ca`** | curl (403) + r.jina.ai (CAPTCHA) on 4 paths | Unreadable — **NO absence claimed.** Partly visible off-host: Kerry's Place names BCCL as co-delivery partner for *Life Skills* (with the Town of Caledon) and *F.I.T.*; Peel Behavioural Services names BCCL as a host of the day/work programmes its Foundations clients must attend. |
| **`karis.org`** | curl root 200 (JS shell) + sitemap probe (404) | Unreadable — **NO absence claimed.** Confirmed active in Peel via Peel Behavioural Services' own text. |
| **GOALS** (named in the brief as "Peel autism adult services") | 2 WebSearches | **NOT LOCATED as a Peel entity.** Neither search surfaced any organisation or programme of that name in Peel. Not an absence — an unresolved name. Record #15. |
| Province-wide curricula delivered by a Peel agency — Circles, SIECCAN, Planned Parenthood, Healthy Relationships Plus | Vocabulary grep across all five agency corpora (clmiss / marycentre / cwsds / clo / kerrysplace, ~1,000 records of full body text) + 2 WebSearches | **No Peel agency names any of them.** The only branded curricula found delivered in Peel are **PEERS®** (UCLA relational-skills, Kerry's Place) and the **SophiaSafety** personal-safety materials (Kerry's Place). The one adjacent curriculum surfaced was the **Centre for Sexuality's** "Education for People with Intellectual & Developmental Disabilities" — that organisation is **Calgary-based, not an Ontario delivery agent**; out of scope, recorded at #16. |

### The off-host index enumeration, in full (this is the absence leg)

`peel.cioc.ca` → **"Sex education" (SubjID=1919), 2 records:**
1. Peel Health Services Department, Public Health, Sexual Health & Communicable Disease Division (`/record/MHL0707`)
2. Peel Public Health (`/record/BRA0083`)

`peel.cioc.ca` → **"Sexuality" (SubjID=1928), 8 records:**
1. Lesbian Gay Bi Trans Youth Line (`/record/CMH0019`)
2. Multi-Speciality Medical Clinic (`/record/MHL0647`)
3. Peel Health Services Dept, Public Health, Peel Works Needle Exchange Program (`/record/CMH0050`)
4. Peel Health Services Dept, Public Health, Sexual Health & Communicable Disease Division (`/record/MHL0707`)
5. Peel Public Health (`/record/BRA0083`)
6. Peel Public Health – Fairview Clinic, Sexual Health Clinic (`/record/MHL0587`)
7. Region of Peel, Peel Public Health, Healthy Sexuality Clinic – Brampton (`/record/CWL0844`)
8. Rexdale Community Health Centre, Health Care Services – Sexual Health Clinic (`/record/CWL0848`)

`peel.cioc.ca` → **"Safety" (SubjID=1861), 18 records:** Brain Injury Association of Peel & Halton; Distress Centres of Greater Toronto (Brampton); Ontario Federation of Anglers and Hunters; MOE Spills Action Centre; Peel Regional Police ×8 incl. Peel Children's Safety Village; Region of Peel Family Health Division; SOS First Aid; St John Ambulance ×2; War Amputations of Canada.

**Not one of the 28 records is a sexuality / relationships / abuse-prevention programme for people with a developmental disability.** Note especially that **Peel Behavioural Services' Preventative Sexual Health Education Program is not indexed there either** — nor was it in the index side's 563-record healthline sweep. The programme exists and is invisible to every index. That is the precise reason the agency side had to be swept separately, and it is the reusable lesson from this axis.

### Vocabularies queried (all 19, against every corpus, including the ones that returned nothing)
`healthy relationships` · `sexual health education developmental disability` · `relationships and sexuality` · `sexuality` · `sexual` · `abuse prevention` · `abuse` · `personal safety` · `consent` · `healthy boundaries` / `boundaries` · `friendship and dating` / `dating` · `circles curriculum` · `body safety` · `social skills` · `self-advocacy` / `self advocacy` · `puberty` · `intimacy` · `exploitation` · `safe relationships`.
Empty across clmiss / marycentre / cwsds / clo: **all of them**, except noise (privacy-policy "consent", fundraising "friendship", staff-screening "sexual", job-ad "boundaries"). The only near-miss worth naming is `clmiss.ca/reporton/` — that is the provincial **ReportON** abuse-reporting duty page (MCCSS), not an education programme.

---

## STRUCTURED RECORDS

### 1. Preventative Sexual Health Education Program — Peel Behavioural Services
KIND: program
CATCHMENT: "All adult clients must reside in the **Peel region**". Peel Behavioural Services is a Peel-wide specialized behavioural service; its `/services` page names Community Living Mississauga, Brampton-Caledon Community Living and Karis Disability Services as partner agencies on its other programmes.
DISABILITY_HOOK: "Our clients are adults 18 years of age and up who would benefit from learning preventative sexual health education. **All adult clients must reside in the Peel region and been deemed eligible for services through Developmental Services Ontario (DSO).**"
AGES: 18 and over
COST: not published on the page. Structurally it is an MCCSS-funded specialized developmental service accessed through DSO, so almost certainly no fee to the individual — but **do not assert that**; it is unstated. NEEDS-VERIFICATION by phone.
ROUTE: "**Referral for this program must be completed by DSO directly.**" The family cannot self-refer; the path is DSO Peel eligibility first, then a DSO referral. ⚠ **The site states: "we have temporarily pausing new referrals for the preschool, children, and adult core services along with adult preventative sexual health education program."** Any answer naming this programme must carry that caveat.
URLS: https://www.peelbehaviouralservices.ca/services — **LOADED-OK 200 via WebFetch** (curl 403, r.jina.ai 403) · https://www.peelbehaviouralservices.ca/ — LOADED-OK 200 via WebFetch (parent) · https://peel.cioc.ca/record/CDR1762 — LOADED-OK 200 (off-host organisational record, "Last Full Update: 27 Jul 2026")
CONTACT: **905-712-4124** (ext. 2201 given on the home page). Website http://www.peelbehaviouralservices.ca. Off-host record: "Primary Contact Peel Behavioural Services; Phone: (905) 712-4124". Referrals go through **Developmental Services Ontario Central West Region** (Peel office), not to PBS directly.
CURRENCY_EVIDENCE: the capacity/pause notice is a live, dated-behaviour statement on the current page; the off-host peel.cioc.ca organisational record shows **Last Full Update 27 Jul 2026**.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: **This is the axis-3 answer for Peel and the highest-value single record in this file.** A dedicated, individualized sexual-health-education programme for adults with a developmental disability, delivered in Peel, with the full axis-3 curriculum stated by the source: "Social Media/Internet Safety, Boundaries/Relationships/Social Skills, Anatomy, Puberty and Hygiene, Consent/Assent, **Abuse Prevention & When/How to say 'No'**, Pregnancy/Birth Control/STIs, Healthy Sexual Expression, Gender Identity and Expression, Self Regulation Skills, and Delayed Gratification." It is invisible to **every** index we sweep — absent from the 563 healthline records on both healthlines, and absent from peel.cioc.ca's own "Sex education" and "Sexuality" subject nodes. Ship it with the DSO-referral-only route and the referral-pause caveat both stated plainly.
SOURCE_SECTION: peelbehaviouralservices.ca/services via WebFetch; corroborated off-host at peel.cioc.ca

### 2. PEERS® for Young Adults — Kerry's Place Autism Services
KIND: program
CATCHMENT: "Regions Dufferin, Halton, **Peel**, Simcoe, Toronto, Waterloo, Wellington, York" (the programme page's own Regions field). Peel delivery site = the Brampton office, 178 John St, Suite 300.
DISABILITY_HOOK: "The Program for the Education and Enrichment of Relational Skills (PEERS®) for Young Adults is a group program for **Autistic adults ages 18 – 35** who want to learn and practice the social skills connected with developing and maintaining both friendships and **dating relationships**." Audience field: "Autistic Adults 18+".
AGES: 18–35
COST: "**Cost $2000**" · 16 weeks, 1.5 hr/week · In-Person & Virtual
ROUTE: "Registering with our Intake Team is the first step to receiving services from Kerry's Place. Haven't registered? Fill out our intake form to get started." Sessions listed on My Community Hub. Includes parallel "social coach" (parent/caregiver) sessions.
URLS: https://kerrysplace.org/product/peers-for-young-adults/ — LOADED-OK 200 (child) · https://kerrysplace.org/autism-services-ontario/groups/ — LOADED-OK 200 (parent) · https://kerrysplace.org/about-us/ontario-autism-services-near-you/ — LOADED-OK 200 (Brampton address) · https://kerrysplace.org/product-sitemap.xml — LOADED-OK 200
CONTACT: 1-833-77-KERRY / **1-833-775-3779** · info@kerrysplace.org · Brampton office **(905) 457-8711**, 178 John St Suite 300, Brampton ON L6W 2A4
CURRENCY_EVIDENCE: WP `modified` **2026-08-04**; listed in the Yoast product sitemap regenerated **2026-08-19**.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The only Peel-delivered programme found anywhere that teaches **dating and romantic-relationship skills** to adults with a developmental disability, and it is an evidence-based RBA-supervised curriculum. Complements record #1 exactly: PBS is DSO-gated, individualized, currently paused; PEERS is open-access, group, running, and $2000. A caregiver asking about relationship supports in Peel needs both.
SOURCE_SECTION: kerrysplace.org `product` REST records, `location` term 111 (peel)

### 3. PEERS® for Adolescents — Kerry's Place Autism Services
KIND: program
CATCHMENT: "Regions Dufferin, Halton, **Peel**, Simcoe, Toronto, Waterloo, Wellington, York"
DISABILITY_HOOK: "PEERS® is a group social intervention program for **Autistic teens ages 13 – 17** who want to learn and practice the social skills connected with developing and maintaining friendships." Additional Information: "**ASD diagnosis**".
AGES: 13–17
COST: "**Cost $1,325**" · 14 weeks, 1.5 hr/week · In-Person & Virtual
ROUTE: Kerry's Place Intake Team / intake form; sessions on My Community Hub. Includes parent/caregiver sessions.
URLS: https://kerrysplace.org/product/peers-for-adolescents/ — LOADED-OK 200 · https://kerrysplace.org/autism-services-ontario/groups/ — LOADED-OK 200 (parent)
CONTACT: 1-833-775-3779 · info@kerrysplace.org · Brampton (905) 457-8711
CURRENCY_EVIDENCE: WP `modified` 2026-04-06; live in the 2026-08-19 sitemap.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The adolescent half of the same curriculum. **Friendship formation only — no dating module at this age band.** Describe it that way; do not let it inherit the adult programme's framing.
SOURCE_SECTION: same

### 4. My Safe Life — Kerry's Place Autism Services (with SophiaSafety)
KIND: program
CATCHMENT: "Regions Durham, Halton, **Peel**, Toronto, Wellington"
DISABILITY_HOOK: "This group program is for **Autistic children ages 5-9** who want to learn the facts about staying safe online and offline." Additional Information: "**ASD diagnosis**".
AGES: 5–9
COST: "**Cost $260**" · 2 hours/week for 10 weeks · In-Person group
ROUTE: Kerry's Place Intake Team / intake form; sessions on My Community Hub.
URLS: https://kerrysplace.org/product/my-safe-life/ — LOADED-OK 200 · https://kerrysplace.org/autism-services-ontario/groups/ — LOADED-OK 200 (parent)
CONTACT: 1-833-775-3779 · info@kerrysplace.org · Brampton (905) 457-8711
CURRENCY_EVIDENCE: WP `modified` 2026-01-15; live in the 2026-08-19 sitemap.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The **personal-safety / body-safety** end of axis 3 for young children with a DD — the earliest-age entry point found. Stated topics: "Home safety, **People safety**, Online safety, Travel safety, Fire safety, Injury prevention, Emergencies versus non-emergencies"; "people safety" is the abuse-prevention-adjacent content. Delivered with SophiaSafety. Do **not** over-claim it as sexuality education.
SOURCE_SECTION: same

### 5. Home Safety — Kerry's Place Autism Services (with SophiaSafety)
KIND: program
CATCHMENT: "Regions Durham, Halton, **Peel**, Toronto, Wellington"
DISABILITY_HOOK: "This group program is for **Autistic youth and teens ages 10-14** who want to grow their independence and safety." Additional Information: "**ASD diagnosis**".
AGES: 10–14
COST: "**Cost $260**" · 2 hours/week for 10 weeks · In-Person group
ROUTE: Kerry's Place Intake Team / intake form; My Community Hub.
URLS: https://kerrysplace.org/product/home-safety/ — LOADED-OK 200 · https://kerrysplace.org/autism-services-ontario/groups/ — LOADED-OK 200 (parent)
CONTACT: 1-833-775-3779 · info@kerrysplace.org · Brampton (905) 457-8711
CURRENCY_EVIDENCE: WP `modified` 2026-01-15; live in the 2026-08-19 sitemap.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The 10–14 continuation of the same personal-safety strand: "Street smarts / **People safety** / Community safety / Online safety / Fire safety / Accident prevention and first aid / Weather safety / Emergencies versus non-emergencies". Participants receive the Home Alone Safety manual and a certificate of completion.
SOURCE_SECTION: same

### 6. Online Safety and Video Gaming — Kerry's Place Autism Services
KIND: program
CATCHMENT: "Regions Durham, Halton, **Peel**, Toronto, Wellington"
DISABILITY_HOOK: "This group session is for **Autistic youth and teens ages 10-17** who want to stay safe while using social media, apps and video games." Additional Information: "**ASD diagnosis**".
AGES: 10–17
COST: "**Cost $220**" · 2 hours/week for 10 weeks
ROUTE: Kerry's Place Intake Team / intake form; My Community Hub.
URLS: https://kerrysplace.org/product/online-safety-and-video-gaming/ — LOADED-OK 200 · https://kerrysplace.org/autism-services-ontario/groups/ — LOADED-OK 200 (parent)
CONTACT: 1-833-775-3779 · info@kerrysplace.org · Brampton (905) 457-8711
CURRENCY_EVIDENCE: WP `modified` 2026-01-15; live in the 2026-08-19 sitemap.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Online grooming and exploitation is the modern front of abuse prevention for this population, and this is the only Peel-delivered youth instance found. Content: "cyberbullying, using apps, sharing on social media, internet exploration and online gaming."
SOURCE_SECTION: same

### 7. Supporting the Self: A Self-Advocacy Group — Kerry's Place Autism Services
KIND: program
CATCHMENT: "Regions Durham, Halton, **Peel**, Toronto, Wellington"
DISABILITY_HOOK: "This hands-on group is designed to enhance self-knowledge and develop self-advocacy skills in **Autistic youth and teens ages 8-12**." Additional Information: "**ASD Diagnosis required**".
AGES: 8–12 as published (the age taxonomy also carries 13 and 14; treat 8–12 as the stated band)
COST: "**Cost $220**" · 2 hours/week for 10 weeks · In-Person group
ROUTE: Kerry's Place Intake Team / intake form; My Community Hub.
URLS: https://kerrysplace.org/product/supporting-the-self-a-self-advocacy-group/ — LOADED-OK 200 · https://kerrysplace.org/autism-services-ontario/groups/ — LOADED-OK 200 (parent)
CONTACT: 1-833-775-3779 · info@kerrysplace.org · Brampton (905) 457-8711
CURRENCY_EVIDENCE: WP `modified` 2026-01-13; live in the 2026-08-19 sitemap; the programme's own category list includes "Safety".
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Self-advocacy is the named upstream capability in abuse prevention for people with a DD — "learn how to 'put it all together' to create a personal profile that they can use to advocate for their needs at school, recreational activities, and in the community". Kerry's Place itself files it under the **Safety** category, which is why it sits in this axis rather than a generic social-skills one.
SOURCE_SECTION: same

### 8. Autism, Gender and Sexuality: Understanding the Connection — Kerry's Place Autism Services
KIND: program
CATCHMENT: "Regions **Province-Wide (Ontario)**", delivered virtually. The local delivery agent for Peel is Kerry's Place's Brampton office (178 John St, Suite 300); Peel families are in scope.
DISABILITY_HOOK: "This workshop introduces participants to how **a diagnosis of Autism** may influence or impact a child or youth's journey with gender and sexual identity." Who is this for: "**Caregivers of Autistic Children Under 18**". Additional Information: "Foundational Family Service, Caregivers of children Under 18, Caregivers of children/youth identifying as 2SLGBTQ+".
AGES: caregiver-facing (18+), about children/youth under 18
COST: "**Cost FREE**" · 2.5 hrs · Virtual workshop · flagged **Foundational Family Service** (OAP FFS-funded)
ROUTE: Kerry's Place intake form; session dates on My Community Hub.
URLS: https://kerrysplace.org/product/autism-gender-and-sexuality-understanding-the-connection-workshop/ — LOADED-OK 200 · https://kerrysplace.org/autism-services-ontario/learning-and-development/ — LOADED-OK 200 (parent)
CONTACT: 1-833-775-3779 · info@kerrysplace.org
CURRENCY_EVIDENCE: WP `modified` 2026-02-12; live in the 2026-08-19 sitemap; carries the site's dedicated `topic` term **"Sexuality"**.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The only **free** explicitly sexuality-titled offering a Peel family with a disabled child can reach. Caregiver-facing, not person-facing — say so — and as an OAP Foundational Family Service it costs the family nothing, which makes it the natural first step to offer while PBS (record #1) is paused.
SOURCE_SECTION: kerrysplace.org `product` records carrying `topic` term 125 ("Sexuality")

### 9. Letting In: Supporting 2SLGBTQ+ Autistic Youth — Kerry's Place Autism Services
KIND: program
CATCHMENT: "Regions Province-Wide (Ontario)", virtual; Peel local delivery agent = Kerry's Place Brampton office.
DISABILITY_HOOK: "This workshop is geared towards **parents and caregivers of 2SLGBTQ+ Autistic youth**, 18 years and younger, who want to learn best practices for supporting their child."
AGES: caregiver-facing, about youth ≤18
COST: "**Cost FREE**" · 2.5 hrs · Virtual workshop plus a post-group consult · Foundational Family Service
ROUTE: Kerry's Place intake form; My Community Hub.
URLS: https://kerrysplace.org/product/letting-in-supporting-2slgbtq-autistic-youth-workshop-and-post-group-consult/ — LOADED-OK 200 · https://kerrysplace.org/autism-services-ontario/learning-and-development/ — LOADED-OK 200 (parent)
CONTACT: 1-833-775-3779 · info@kerrysplace.org
CURRENCY_EVIDENCE: WP `modified` 2026-02-04; live in the 2026-08-19 sitemap; `topic` term "Sexuality".
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: Second of the two sexuality-tagged caregiver workshops. Teaches "the concept of 'letting in' – a reframing of 'coming out'", and "how to respond when a child shares their gender and/or sexual identity". Its person-facing counterpart is **Queerly Autistic** (record #11) — ship them as a pair, or name Queerly Autistic in the route.
SOURCE_SECTION: same

### 10. Life Skills — Kerry's Place Autism Services **with Brampton Caledon Community Living and the Town of Caledon**
KIND: program
CATCHMENT: "Regions **Peel**" — the sole region on the record (`location` = [111] only). Delivered in Caledon.
DISABILITY_HOOK: "This 10-week recreation and respite group supports **autistic youth and teens ages 12–17** through engaging activities within the community focused on independence and social connection." Audience terms: "Autistic Children and Youth" / "Autistic Children/Youth 12-17".
AGES: 12–17
COST: not published (no Cost field renders on the page)
ROUTE: Kerry's Place Intake Team / intake form; My Community Hub. Co-delivered with BCCL and the Town of Caledon.
URLS: https://kerrysplace.org/product/life-skills/ — LOADED-OK 200 · https://kerrysplace.org/autism-services-ontario/groups/ — LOADED-OK 200 (parent)
CONTACT: 1-833-775-3779 · info@kerrysplace.org · Brampton (905) 457-8711
CURRENCY_EVIDENCE: WP `modified` 2026-02-25; live in the 2026-08-19 sitemap.
FINDER_CONFIDENCE: medium
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: In axis 3 because its own description names "**personal safety**" among the skills built ("money management, personal safety, community awareness, and social interaction"), and because it is one of only two routes by which **Brampton Caledon Community Living's own programming became visible at all** — BCCL's site being fetch-blocked. Peel-only catchment. Cost unpublished, so it cannot ship as-is.
SOURCE_SECTION: kerrysplace.org `product` REST, `location` = [111]

### 11. Queerly Autistic — Kerry's Place Autism Services
KIND: program
CATCHMENT: "Regions Province-Wide (Ontario)", virtual; Peel local delivery agent = Kerry's Place Brampton office.
DISABILITY_HOOK: "this is your space to connect with other incredible **youth aged 8-13 and 14-17 in the 2SLGBTQ+ community**" — Who is this for: "Autistic Children/Youth 8-17"; Additional Information: "OAP eligible service, Foundational Family Service, Children under 18, Children/youth identifying as 2SLGBTQ+".
AGES: 8–17 (run in two bands, 8–13 and 14–17)
COST: "**Cost FREE**" · 1.5–2 hrs, monthly · Virtual group
ROUTE: Kerry's Place intake form; My Community Hub.
URLS: https://kerrysplace.org/product/queerly-autistic/ — LOADED-OK 200 · https://kerrysplace.org/autism-services-ontario/groups/ — LOADED-OK 200 (parent)
CONTACT: 1-833-775-3779 · info@kerrysplace.org
CURRENCY_EVIDENCE: WP `modified` 2026-01-13; live in the 2026-08-19 sitemap.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The person-facing counterpart to record #9, and the only free identity-focused peer group in this axis reachable from Peel. Kerry's Place also runs a standing **Gender Identity, Sexuality and Inclusivity Committee** (https://kerrysplace.org/our-gender-identity-sexuality-and-inclusivity-committee/) — organisational infrastructure rather than a programme; noted, not shipped.
SOURCE_SECTION: same

### 12. Keeping Safe in a Digital World — Kerry's Place Autism Services (with Halton Regional Police Services)
KIND: program
CATCHMENT: "Regions Province-Wide (Ontario)", virtual; Peel local delivery agent = Kerry's Place Brampton office. **Note the curriculum was co-developed with *Halton* Regional Police, not Peel Regional Police** — delivered to Peel families, but not a Peel-police product.
DISABILITY_HOOK: Who is this for: "**Caregivers of Autistic Children Under 18**"; Additional Information: "Foundational Family Service, Caregivers of children under 18".
AGES: caregiver-facing, about children under 18
COST: "**Cost FREE**" · 2.5 hrs · Virtual workshop · Foundational Family Service
ROUTE: Kerry's Place intake form; My Community Hub.
URLS: https://kerrysplace.org/product/keeping-safe-in-a-digital-world/ — LOADED-OK 200 · https://kerrysplace.org/autism-services-ontario/learning-and-development/ — LOADED-OK 200 (parent)
CONTACT: 1-833-775-3779 · info@kerrysplace.org
CURRENCY_EVIDENCE: WP `modified` 2026-02-12; live in the 2026-08-19 sitemap.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: SHIP
RATIONALE: The caregiver-side companion to record #6, free, and the only police-co-developed online-safety material reaching Peel families with a disabled child: "developed in collaboration with Halton Regional Police Services to provide participants with information and strategies to help safely navigate a child or youth's online presence and enhance cyber safety."
SOURCE_SECTION: kerrysplace.org `product` records, `topic` term 105 ("Safety")

### 13. Peel Public Health sexual-health services — no published disability-adapted stream
KIND: absence
CATCHMENT: Region of Peel (Mississauga, Brampton, Caledon)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — and that is precisely the finding. The Brampton Healthy Sexuality Clinic's eligibility, as published in the off-host directory, is **"People who need sexual health services"**, with **no** disability criterion, adaptation, or DD referral path anywhere in the published service description.
AGES: n/a (all ages served, generically)
COST: "Free testing and treatment of sexual transmitted infections"; "birth control methods and options at a reduced cost"
ROUTE: "Appointment or walk-in options * no referral required * no identification required for testing". "Health card (OHIP) is not required to receive services at Healthy Sexuality Clinics."
URLS: https://peelregion.ca/health/sexual-health — LOADED-OK 200 · https://peelregion.ca/health/sexual-health/your-sexual-health — LOADED-OK 200 · https://peelregion.ca/services/healthy-sexuality-clinics — the live path (the brief's `/health/sexual-health/sexual-health-clinics` **404s**) · https://peelregion.ca/business/teachers-educators/healthy-schools/school-health-program — LOADED-OK 200 · https://peel.cioc.ca/record/CWL0844 — LOADED-OK 200 (off-host)
CONTACT: 905-791-5905 or 905-799-7700 (Brampton and Mississauga); 905-584-2216 (Caledon); toll free 1-888-919-7800; peelhealth@peelregion.ca. Brampton clinic: 10 Peel Centre Drive, Suite A-101, Brampton ON L6T 4G4. **Accessibility: "Fully Accessible"** — i.e. physical access only.
CURRENCY_EVIDENCE: off-host record CWL0844 "Last Modified: 13 Mar 2026 / Last Full Update: 02 Feb 2026"; the peelregion.ca pages all loaded 200 on the sweep date.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: ABSENCE
RATIONALE: Absence method meets the bar — **≥2 vocabularies** (`disabilit*`, `developmental`, `accommodat*`, `adapted`, `special need*`, `autis*`, `intellectual`, `plain language`, `easy read` grepped across four loaded peelregion.ca pages, plus six `search_api_fulltext` queries including `developmental+disability`→11 and `disability+accommodation`→49, none yielding an adapted stream) **AND ≥1 off-host index** — **peel.cioc.ca**, whose record for the clinic states the eligibility verbatim and carries only physical-accessibility information. Worth carrying as routing knowledge: the clinic is free, walk-in, no OHIP, no ID, fully wheelchair accessible and 2SLGBTQ+ positive — genuinely usable by a person with a disability — but publishes **no adapted educational stream**, so a caregiver seeking DD-appropriate sexual-health *education* belongs at record #1 or #2, not here.
SOURCE_SECTION: peelregion.ca + peel.cioc.ca

### 14. Community Living Ontario — provincial association, no Peel local delivery
KIND: absence
CATCHMENT: Province of Ontario (association of member agencies)
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE — CLO publishes no programme with eligibility criteria at all; it is an advocacy and member-services body.
AGES: n/a
COST: n/a
ROUTE: n/a — a family in Peel reaches services through its **member agencies** (Community Living Mississauga, Brampton Caledon Community Living), not through CLO.
URLS: https://communitylivingontario.ca/sitemap_index.xml — LOADED-OK 200 · https://communitylivingontario.ca/wp-json/wp/v2/pages — LOADED-OK 200 (110 pages) · https://communitylivingontario.ca/wp-json/wp/v2/posts — LOADED-OK 200 (231 posts)
CONTACT: n/a for this purpose
CURRENCY_EVIDENCE: sitemap and REST both live on the sweep date; corpus includes 2026-dated posts.
FINDER_CONFIDENCE: high
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Swept in full (341 records of body text, 14 vocabularies) and it carries **no** sexuality/relationships/abuse-prevention programme and **no local delivery in Peel**. Its only axis-adjacent material is advocacy writing on the trafficking and exploitation of people with intellectual disabilities and on legal capacity / *The Right to Decide*. Per the scope rule (provincial bodies carried only through their local delivery agent), there is nothing to carry.
SOURCE_SECTION: communitylivingontario.ca wp-json

### 15. "GOALS" (Peel autism adult services) — entity not located
KIND: absence
CATCHMENT: unknown
DISABILITY_HOOK: NO-ELIGIBILITY-PROSE
AGES: unknown
COST: unknown
ROUTE: unknown
URLS: none — no host resolved to this name
CONTACT: none
CURRENCY_EVIDENCE: none
FINDER_CONFIDENCE: low
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: NEEDS-VERIFICATION
RATIONALE: **This is an unresolved name, not a verified absence — I am explicitly not claiming GOALS does not exist.** Two WebSearches ("GOALS Peel adult autism services Mississauga Brampton program list Ontario"; "'GOALS' developmental disability adult day program Peel Region Mississauga Ontario agency") returned no organisation or programme of that name in Peel. Adjacent Peel adult DD day providers that *did* surface and are not otherwise in this file — **Applewood Centre for Adult Learning** (Mississauga, adults 21+), **Rosa's Centre** (Brampton), **Family Services of Peel Developmental Services** (18+, Brampton/Mississauga/Caledon/Bolton) — are day-programme providers with no published axis-3 content; they belong to whichever finder owns the day-programme axis, not this one. Whoever picks this up should first confirm the correct expansion of the acronym.
SOURCE_SECTION: WebSearch ×2

### 16. Centre for Sexuality — "Education for People with Intellectual & Developmental Disabilities"
KIND: absence
CATCHMENT: Calgary, Alberta — **not Ontario**
DISABILITY_HOOK: described by its own site as free education for people with intellectual and developmental disabilities who would benefit from accessible relationship and sexual health education.
AGES: not assessed
COST: free (per the source)
ROUTE: n/a in Ontario
URLS: https://www.centreforsexuality.ca/programs-services/education-people-with-intellectual-and-developmental-disabilities/ — surfaced via WebSearch, deliberately not loaded (out of scope, not worth a call)
CONTACT: n/a
CURRENCY_EVIDENCE: n/a
FINDER_CONFIDENCE: high (on the out-of-scope determination)
ALREADY_CARRIED: no
SUGGESTED_DISPOSITION: OUT-OF-SCOPE
RATIONALE: Recorded only to close the loop and stop a future sweep re-chasing it. It is the most on-point programme in Canada for this axis and it has **no Ontario delivery agent** — which is itself the shape of the gap. Do not ship; do not re-hunt.
SOURCE_SECTION: WebSearch

---

## WHAT THIS AXIS ACTUALLY LOOKS LIKE IN PEEL (one paragraph for the orchestrator)

There **is** a dedicated sexuality-and-abuse-prevention education programme for adults with a developmental disability in Peel — **Peel Behavioural Services' Preventative Sexual Health Education Program** — and it is invisible to every index we sweep: absent from all 563 healthline records on both healthlines, and absent from `peel.cioc.ca`'s own "Sex education" and "Sexuality" subject nodes. It is DSO-referral-only and **currently paused for new referrals**. Around it, **Kerry's Place Autism Services** carries the entire rest of the axis for Peel from its Brampton office, and does so with a dedicated "Sexuality" topic taxonomy on its own site: PEERS® for Young Adults (the only dating-skills curriculum found, $2000), PEERS® for Adolescents ($1,325), a SophiaSafety-partnered personal-safety ladder for ages 5–17 (My Safe Life → Home Safety → Online Safety), a self-advocacy group, and four **free** OAP Foundational Family Service workshops/groups on gender, sexuality and online safety. **Community Living Mississauga, Mary Centre and CWSDS run nothing of their own in this axis** (all three swept exhaustively via wp-json). **Peel Public Health's sexual-health clinics are free, walk-in, no-OHIP, no-ID and physically accessible, but publish no disability-adapted stream.** **Brampton Caledon Community Living and Karis Disability Services could not be read** — both fetch-blocked, both confirmed active in Peel, both needing a browser pass before this axis can be called complete.
