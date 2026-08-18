# W0 Part 2 — Toronto retro sweep: LOCAL NEWS + AGENCY PRESS RELEASES / ANNUAL REPORTS
**Window:** 2024-08 → 2026-08 · **Geography:** Toronto, Ontario · **Population:** 0–65
**Run date:** 2026-08-18 · **Agent:** 05_news_sub_agency
**Tooling note:** WebSearch budget for the session was exhausted at ~call 33 (200/200, shared session budget). From that point the sweep ran on WebFetch only, driven off URLs already harvested. See §E for what that closed off.

---

## (a) ENDED / CLOSED / MERGED / RENAMED / RELOCATED — corrections

### A1. RespiteServices.com / SupportYourWay.ca — SHUT DOWN, and Toronto has NO replacement host
**Category:** ENDED (persistent state change → row edit)
**Confidence:** HIGH — primary source, still-live notice, two URLs.

- URL: `https://r.jina.ai/https://www.respiteservices.com/` — **LOADED-OK**
- URL: `https://r.jina.ai/https://respiteservices.com/index.html` — **LOADED-OK**
- Date on notice: effective **April 1, 2025**

> "Thank you for your involvement with RespiteServices.com / SupportYourWay.ca, whether you are seeking or providing direct support in Ontario. Unfortunately, effective April 1, 2025, this site no longer operational."

> "The Geneva Centre in Toronto, which has hosted the site since its launch, has made the difficult decision to end their role as owner and host."

**The Toronto-specific finding — this is the part that matters for our data.** The site now renders as a static list of surviving regional host agencies. I pulled the complete list and **Toronto is not on it**:

| Region | Host agency now |
|---|---|
| Algoma | THRIVE Child Development Centre |
| Chatham Kent | Community Living Wallaceburg |
| Frontenac-Lenox-Addington | Community Living Kingston & District |
| Halton | Central West Specialized Developmental Services (CWSDS) |
| Muskoka/Parry Sound & Nipissing | Community Living North Bay; Community Living South Muskoka |
| Ottawa | Service Coordination Support |
| Peel | Child Development Resource Connection Peel |
| Perth | Family Service Perth-Huron |
| Hamilton | Rygiel Supports for Community Living |
| Simcoe | Empower Simcoe; Catulpa Community Support Services |
| York | Your Support Services Network |
| Durham | Durham Family Resources |
| Sudbury & Manitoulin | Children's Community Network |
| Thunder Bay | Wesway, Thunder Bay District |
| Kenora | Wesway, Rainy River |
| Windsor-Essex | Family Respite Services Windsor-Essex |

**→ No Toronto host agency is listed.** Geneva Centre was both the province-wide host AND the Toronto-region host; when it exited, Toronto's respite-matching registry went with it and was not reassigned. Halton/Peel/York/Durham/Simcoe/Hamilton/Ottawa all survived under new hosts.

**Data implication (high value):** any Layer 1 row or routing instruction that sends a Toronto caregiver to respiteservices.com / supportyourway.ca for respite-worker matching is now **dead**, and — unlike the surrounding regions — there is no successor to repoint to. This is a genuine hole in the Toronto landscape, not just a URL repoint. Note our data already carries respiteservices for Halton/Peel/York/Simcoe (per the MVP local launch set) — those rows need the **host agency** updated, and the Toronto row needs to be retired or converted to "no central registry; contact agencies directly."

**Corroborating detail:** the Toronto sub-site paths (`supportyourway.ca/Toronto/respiteservices`, `.../aboutus/members`) now return **HTTP 422** through the fetch proxy — i.e. they no longer serve content.

**Silence check:** Geneva Centre's own homepage (`https://r.jina.ai/https://www.genevacentre.ca/` — LOADED-OK) makes **no mention** of respiteservices.com at all. The exit is documented only on the retired site itself. A directory-only or agency-page-only sweep would have missed this entirely.

---

### A2. Griffin Community Support Network → RENAMED "Lumenus Community Support Network (LCSN)"
**Category:** RENAMED (persistent → row edit)
**Confidence:** HIGH — explicit statement on the operator's own program page.

- URL: `https://r.jina.ai/https://www.lumenus.ca/programs-services/lcsn/` — **LOADED-OK**
- URL: `https://r.jina.ai/https://www.lumenus.ca/programs-services/` — **LOADED-OK** (listed as "**LCSN** (formerly GCSN)")
- Date of change: **not stated on the page** — the rename is asserted without a date.

> "Griffin Community Support Network (GCSN) is now called Lumenus Community Support Network (LCSN)."

Current program facts as published:
- Ages **16+**; adults with developmental disabilities incl. **dual diagnosis** (DD + mental health and/or behavioural), plus their families
- **Free**; **self-referral** accepted
- Geography: **Toronto Region**
- Services: specialized assessments, crisis response, consultation and treatment, short-term case management, day programming, **residential safe beds**, temporary supports for family emergencies, urgent response for at-risk situations or homelessness
- Access: self-referral, or DSO Toronto Region **1-855-372-3858**; direct **416-222-3563** (9am–6pm weekdays), after-hours **416-929-9897**

**Data implication:** the task brief lists "Lumenus Community Services (and Griffin Community Support Network)" as already in our data — so we are almost certainly carrying the **old name**. Rename to LCSN, keep GCSN as an `everyday_names` alias (families and referring clinicians will say "Griffin" for years). The safe-beds + after-hours crisis line are operational details worth confirming we carry.

---

### A3. Community Living Toronto — Lawson site VACATED (Scarborough), programs relocated
**Category:** CLOSED / RELOCATED (persistent → row edit)
**Confidence:** HIGH — CLTO's own page, explicit date.

- URL: `https://r.jina.ai/https://cltoronto.ca/programs-and-services/lawson-redevelopment/` — **LOADED-OK**
- URL: `https://r.jina.ai/https://cltoronto.ca/lawson/` — **LOADED-OK**
- Address: **1710–1712 Ellesmere Road**, Scarborough

> "Lawson was vacated in October 2025."

> "A relocation plan for existing programmes and services was developed and communicated in 2025."

Redevelopment facts (CLTO + Tridel partnership):
- 5 residential towers, 28–55 storeys, 2,200+ total units
- **280 rental units** in CLTO's building; **~50–60 units (20%) reserved for people with intellectual disabilities**
- ~20,000 sq ft of CLTO program and office space
- Timeline: partnership announced **2023** → **vacated Oct 2025** → City Council decision **Spring 2026** → construction **2028** → first occupancy **2030**

**Data implication:** if we carry any CLTO program at 1710–1712 Ellesmere Rd, that address is **dead as of Oct 2025**. CLTO does not publish the destination addresses — the relocation plan was "communicated" to affected families, not posted. **Open item:** the receiving locations are unresolved and would need a phone call. The 2030 inclusive-housing units are a future row, not a current one.

---

### A4. Surrey Place — website relaunched; large-scale URL breakage
**Category:** URL/currency correction (not an entity change)
**Confidence:** HIGH — 404 body text states it.

Every legacy Surrey Place URL I tried returned **404** with the banner:
> "We recently launched an updated Surrey Place website, so some older saved links now have a new location."

404s observed: `/news-stories/` · `/news-and-stories/` · `/news` · `/annual-report24-25` · `/services/` (index) · `/surrey-place-to-lead-speech-language-hearing-and-vision-programs-in-the-toronto-region/` · `/surrey-place-launches-ontarios-first-harm-reduction-program-.../` · `/innovative-community-based-program-expands-.../` · `/strike-information`

New structure: `/programs`, `/programs/inquire`, `/register`, `/resources`, `/publications-statistics`, `/wellness-services`. Individual `/services/<slug>/` pages **do** still resolve (e.g. `/services/safer-steps-my-way/`, `/services/dso-toronto-region/` both LOADED-OK) — so the breakage is **partial**, which is worse than total: a spot-check of one URL would falsely clear it.

**Data implication:** every stored Surrey Place URL needs re-verification, not just the ones that look stale. Note also that the **search index is serving stale URLs** — several results pointed at slugs that 404 on the live host, while the retired WPEngine staging host `splacedev.wpenginepowered.com` still serves the old article bodies. That staging host is a useful archive but must not be stored as a source URL.

---

### A5. Community Living Toronto — website relaunched July 2026; URL breakage
**Category:** URL/currency correction
**Confidence:** HIGH — CLTO's own story page.

- URL: `https://r.jina.ai/https://cltoronto.ca/news-and-events/stories/` — **LOADED-OK**
- Date: **July 21, 2026**

> "Community Living Toronto Launches New Website" — a redesigned site offering "a more accessible, modern, and bilingual online experience."

404s observed on old paths: `/category/news-releases/` (404 direct, but LOADED-OK via `/news-and-events/media/`) · `/supports-and-services/` · `/respite/` · `/research-and-evaluation/` · `/myjobmatch/`
New structure: `/programs-and-services/<slug>/` — e.g. `/programs-and-services/cps-and-respite/`, `/programs-and-services/supported-living/`, `/programs-and-services/employment-services/`, `/programs-and-services/lawson-redevelopment/` (all LOADED-OK).

**False-positive I nearly recorded:** `/myjobmatch/` 404s, and the stories page references a "final evaluation of the MyJobMatch employment program" — which reads like a terminated pilot. It is **not**. The live employment-services page confirms MyJobMatch is operating at **myjobmatch.ca**. Recording "MyJobMatch ended" would have been a fabricated correction. Flagging this because the same trap applies to every other CLTO URL that now 404s.

**Also surfaced:** CLTO respite/community-participation has been split onto its own domain **cpsandrespite.ca** (LOADED-OK), with registration via **MyCommunityHub**. If our data points at cltoronto.ca for respite intake, that is now an indirection.

---

### A6. Toronto community legal clinics — NO mergers or closures found (negative result, verified)
**Category:** NO CHANGE — currency confirmed
**Confidence:** HIGH — authoritative dated directory + sector body news.

- URL: `https://r.jina.ai/https://www.cleo.on.ca/wp-content/uploads/ontario.pdf` — **LOADED-OK** (PDF rendered as text). Edition: **March 2026**.
- URL: `https://r.jina.ai/https://aclco.org/news/` — **LOADED-OK**
- URL: `https://r.jina.ai/https://aclco.org/find-a-clinic/` — **404**
- URL: `https://r.jina.ai/https://www.nlstoronto.org/` — **LOADED-OK** (thin content)
- URL: `https://r.jina.ai/https://willowdalecls.ca/` and `https://www.willowdalecls.org/` — both **422**

All six clinics named in the brief are present in the **March 2026** CLEO directory:

| Clinic (from brief) | In Mar-2026 directory | Address listed |
|---|---|---|
| Neighbourhood Legal Services | ✅ | 163 Queen St E #101, M5A 1S1 |
| West Toronto Community Legal Services | ✅ | 1032 Bloor St W, M6H 1M2 |
| Scarborough Community Legal Services | ✅ | 695 Markham Rd #9, M1H 2A5 |
| Willowdale Community Legal Services | ✅ | 245 Fairview Mall Dr #106, M2J 4T1 |
| Rexdale Community Legal Clinic | ✅ | 21 Panorama Ct #24, M9V 4E3 |
| West Scarborough Community Legal Services | ✅ | 2425 Eglinton Ave E #201, M1K 5G8 |

ACLCO's news feed for 2024→2026 carries **no** merger, amalgamation, closure, name-change or clinic-funding-cut item. The nearest items are award nominations by Rexdale (Nov 7, 2025) and Willowdale (Nov 8, 2024) — which *incidentally* confirm both clinics were operating on those dates.

**Verdict: the LAO-merger hypothesis in the brief does not hold for 2024-08→2026-08.** The Toronto clinic mergers on record are **older than our window**: Don Valley CLS = East Toronto CLS + Flemingdon CLS, amalgamated **April 12, 2019**; the 14-clinics-into-3 "GTA Legal Clinics Transformation Project" was a **2014** proposal that was resisted and did not proceed as designed. If our data reflects the pre-2019 clinic map it is wrong, but the error is old, not recent.

**Full Toronto clinic list from the March 2026 directory** (13 catchment clinics + 2 law-school clinics + 1 health-centre-hosted + 1 francophone) — useful as a completeness check against our rows:
Downtown Legal Services (U of T, student) · Kensington-Bellwoods CLS · Neighbourhood Legal Services · Services d'aide juridique du CFTS (French) · Don Valley CLS · Scarborough CLS · West Scarborough CLS · CLASP (York U, student) · Community Legal Clinic of York Region (Richmond Hill) · Downsview CLS · Jane Finch CLS · Rexdale CLC · Willowdale CLS · Parkdale CLS · South Etobicoke CLS · **Unison Health and Community Services** (1651 Keele St — legal clinic hosted inside a CHC) · West Toronto CLS.

Two to check against our rows: **Kensington-Bellwoods** (itself a merger of Kensington-Bathurst + Bellwoods, pre-window) and **Unison** (a legal clinic delivered inside a community health centre — easy to miss if we only look for entities with "legal" in the name).

---

## (b) NEW entities and programs

### B1. ⭐ "Safer Steps My Way: Community Outreach for Drug and Alcohol Use" — Surrey Place — NEW, Jan 2026
**Category:** NEW PROGRAM · **Confidence:** HIGH — three independent sources (newswire, CBC, operator's own service page).

- `https://www.newswire.ca/news-releases/surrey-place-launches-ontario-s-first-harm-reduction-program-for-adults-with-intellectual-or-developmental-disabilities-856627294.html` — **LOADED-OK**, dateline **January 26, 2026**
- `https://r.jina.ai/https://www.cbc.ca/news/canada/toronto/harm-reduction-people-with-disabilities-9.7131651` — **LOADED-OK**, **March 22, 2026**
- `https://r.jina.ai/https://www.surreyplace.ca/services/safer-steps-my-way/` — **LOADED-OK** (live service page)

> (CBC, 2026-03-22) "Safer Steps My Way aims to help people who struggle with alcohol and drug abuse and have historically faced barriers to safe, stigma-free support."

> (Newswire, 2026-01-26) "Adults with intellectual or developmental disabilities who use substances deserve support that respects their dignity, autonomy, and right to be safe" — **Terri Hewitt, CEO of Surrey Place**

Operational detail from the live service page:
- **Ages 18+**; confirmed **or suspected** intellectual/developmental disability; current drug and/or alcohol use
- Geography: **Toronto** and **Kenora–Rainy River**
- Funder: **Health Canada**; **four-year** initiative; launched **January 2026**
- Mobile / community-based; team = intensive case managers **with lived experience**, registered behaviour analysts, harm reduction counsellors, social workers, wellness counsellors
- Referral: **self, family, agency or provider** — no gatekeeper. Online inquiry form, or **1-855-DS ADULT (372-3858)**
- Described as **Ontario's first** harm-reduction program for adults with IDD

**Why this is a strong row:** it sits exactly on the seam between two systems that each turn these clients away (developmental services and substance-use services), it takes self-referral, it is free at point of use, and it is new enough that no directory will carry it. Also note the CEO name — **Terri Hewitt** — for our Surrey Place org record.

### B2. Surrey Place — Mobile Family Support & Behaviour Stabilization Program EXPANDED to all four Toronto child-welfare agencies (Jan 2026)
**Category:** NEW/EXPANDED · **Confidence:** MEDIUM — the source article 404s on both the live host and the staging host; I am relying on a search-result summary plus the corroborating annual-report line.

- `https://r.jina.ai/https://www.surreyplace.ca/innovative-community-based-program-expands-.../` — **404**
- `https://r.jina.ai/https://splacedev.wpenginepowered.com/innovative-community-based-program-expands-.../` — **404**
- Reported date: **January 20, 2026**

Reported content: originally run with **Children's Aid Society of Toronto (CAST)**, now expanded to include **Catholic Children's Aid Society of Toronto**, **Jewish Child and Family Service of Toronto**, and **Native Child and Family Services of Toronto** — i.e. **all four** Toronto child-welfare agencies. Delivered via Surrey Place's **Mobile Behaviour Treatment Team (MBTT)**: in-home behavioural and family support for children/youth with IDD, ASD and other complex needs whose families are involved with child welfare.

Partial corroboration from the 2024/25 annual report (LOADED-OK): the report credits expanded delivery through **mobile teams**, "bringing care closer to where people live and how they live."

**→ NEEDS RE-VERIFICATION before it becomes a row.** The primary article is unreachable at both known hosts. Treat the four-agency list as unconfirmed. See §E.

### B3. Family Service Toronto — "Pathways to Counselling – Youth" for autistic youth 12–17 — NEW, June 2026
**Category:** NEW PROGRAM · **Confidence:** HIGH — operator's own news post.

- `https://r.jina.ai/https://familyservicetoronto.org/fst-launches-youth-program/` — **LOADED-OK**, **June 30, 2026**
- `https://r.jina.ai/https://familyservicetoronto.org/news/` — **LOADED-OK** (index corroborates)

Facts: counselling for **youth with autism, ages 12–17**; delivered by a **registered psychotherapist or social worker**; **assessment + up to 12 sessions**; FST is an **Ontario Autism Program (OAP)-eligible service provider**, so OAP funds can be applied. Created "in response to the need for accessible, specialized, and developmentally appropriate mental health services… to help address gaps in counselling support for youth with autism."

**Why this matters:** mental-health counselling for autistic teens is a recognised gap (most OAP spend goes to ABA/behavioural, not psychotherapy). A named, OAP-fundable counselling program in Toronto is a high-value row. Cost/subsidy not stated on the announcement — worth resolving from the program page before shipping.

### B4. Surrey Place — Community Pantry (Nov 2024) and respite now in Etobicoke
**Category:** NEW (minor) · **Confidence:** HIGH — annual report + homepage.

- `https://r.jina.ai/https://www.surreyplace.ca/annual-report-2024-25` — **LOADED-OK**
- `https://r.jina.ai/https://www.surreyplace.ca/` — **LOADED-OK**

**Community Pantry, launched November 2024:** "provided essential support to over 190 visitors, including clients, caregivers, and staff," monthly visits rising from 8 in January to over 60 in April 2025. Food security attached to a disability agency — a real but small support.

Homepage "new" flags: "**Respite services now available in Etobicoke**"; "Full Day ABA therapy available"; "Fall Services now booking"; ABA summer camps booking for 2026. The Etobicoke respite line is a **new service location** worth confirming.

Also new on the programs page: **"Discover Your ABA Journey"** (ages 2–18, 1 week, $50+) — a low-cost orientation/intake product, notable because it is cheap and is the on-ramp to everything else priced at $3,960+.

**Surrey Place fee schedule captured (all LOADED-OK, `/programs`)** — useful because private-pay pricing is rarely written down anywhere: Conversation Starters / Conversation Builders / Social Time / PEERS / Coding & Robotics (ages vary 6–18, 12 wks) **$3,960+**; Children's Friendship Training (9–13) **$3,960+**; Working Together (10–18) **$4,290+**; City Explorers (10–13, 1 wk) **$4,200+**; Respite Care (3–12, 1 wk) **$98+**. Locations: Online, North York, Downtown Toronto, Scarborough, Etobicoke, GTA, Northern Ontario.

### B5. Reena — Frankfort Family Reena Residence (Toronto) + Tansley complex-care home, opening 2026
**Category:** NEW (forthcoming) · **Confidence:** MEDIUM — press release confirms the openings; capacity figure is ambiguous.

- `https://r.jina.ai/https://reena.org/reena-welcomes-ontarios-investment-in-developmental-services/` — **LOADED-OK**, **March 26, 2026**
- `https://r.jina.ai/https://reena.org/programs-housing/residential-programs/` — **LOADED-OK** (one 503 on first attempt, succeeded on retry)

The March 2026 release cites a **3% increase in funding for developmental services agencies, announced in the 2026 Provincial Budget**, and points to **2026 openings of the Tansley home for complex care and the Frankfort Family Reena Residence**, together serving **168 individuals with complex needs**.

The residential-programs page lists three "intentional community" residences — **Sandy Keshen Reena Residence**, **Lou Fruitman Reena Residence** (both Vaughan), and **Frankfort Family Reena Residence**, which is marked only "**[coming soon]**". Reena's other stock: **32 group homes**, **140 supported independent living units**. The Tansley home is **not** named on that page.

⚠ **Do not ship 168 as the capacity of the Toronto residence.** The 168 figure covers both facilities and is stated loosely. Frankfort is the Toronto one (the other two are York Region); it is **not yet open**. This is a watch-item, not a current row. Reena also announced a **$1.9M provincial investment** toward a **Thornhill Community Health Centre** — Thornhill is York Region, outside V1 Toronto scope.

### B6. New Toronto disability orgs/programs NOT in the brief's list — candidates for coverage check
Surfaced incidentally; **none verified as new**, all flagged for the census pass rather than reported as change:
- **SAAAC Autism Centre** — Scarborough, operating since 2008, TASN member. Site LOADED-OK; active blog Jul 2026, Walk-A-Thon Aug 2026. Runs **SAAAC CARES** (caregiver support) and a social enterprise, **Goodness Gift**. Not in the brief's org list — **likely a real coverage gap**, given it is one of seven OAP caregiver-mediated providers in Toronto.
- **Strides Toronto** — TASN member; runs **What's Up Walk-In**, Intensive Child and Family Services. Not in the brief's list.
- **Brighton Launch** — Toronto day program for adults with intellectual disabilities (`brightonlaunch.ca`). Not checked; search budget gone.
- **Kohai LIFE** (`kohai.ca`) — adult program attached to the long-standing Kohai Educational Centre. Not checked.
- **CLTO social enterprises** — **Sunrise Janitorial**, **The Social Brew Café**, plus **myjobmatch.ca**. Employment pathways attached to a provider we already carry.
- **Shadow Lake Centre** — CLTO's year-round camp in **Stouffville** (operating since 1965); serves Toronto families but sits outside Toronto. Respite/camp row candidate.
- **THE MIX** — CLTO social/music nights under cpsandrespite.ca (LOADED-OK but thin: no address, no ages, no open date).

**Out of scope, recorded so the next sweep doesn't re-chase it:** **Judy's Beach Café**, 2188 Queen St E, grand opening **Sept 1, 2025**, employs 10 staff with intellectual and developmental disabilities (Beach Metro, 2025-08-19, LOADED-OK). Run by two retired teachers, **no disability-agency affiliation, a private business** → excluded per the brief's private-business rule. Noting it only because it will keep surfacing in Toronto disability searches.

---

## (c) Currency evidence for existing agencies

| Agency | Evidence of current operation | Date | URL / result |
|---|---|---|---|
| **Surrey Place** | Annual report 2024/25 published: **13,551** unique clients+caregivers; **26,060** infants screened (Infant Hearing); **143** children in Blind-Low Vision; **121** in FASD Clinic; **380** online wellness events; **539** staff (**387** client-facing) | FY2024/25 | `/annual-report-2024-25` LOADED-OK |
| **Surrey Place** | **2026 Financial Statement** posted; 2025/26 Operational Plan posted | 2026 | `/publications-statistics` LOADED-OK |
| **Surrey Place** | CEO named as **Terri Hewitt** | Jan 2026 | newswire LOADED-OK |
| **DSO Toronto Region** (hosted by Surrey Place) | Live page: entry point for adults 18+, **no cost**, **no referral required**, **1-855-DS ADULT (372-3858)** | current | `/services/dso-toronto-region/` LOADED-OK |
| **Community Living Toronto** | New website launched; full program set live (Supported Living, CPS & Respite, Specialized Services, Employment, Education Consultation, Digital Services) | Jul 21, 2026 | `/news-and-events/stories/` LOADED-OK |
| **Community Living Toronto** | Supported-living program names confirmed live: **Group Living · SIL (~6 hrs/wk) · LifeShare (host family, 18+) · STEP UP (with COTA Health, up to 3 yrs, transition-age youth) · Specialized Resource Homes · LIGHTS (self-funded, no DSO needed) · TIFS "Trying-It-On-For-Size" (fee-for-service, 1 yr)**. Access via DSO, "ideally at age 16." | 2026 | `/programs-and-services/supported-living/` LOADED-OK |
| **Community Living Toronto** | Employment Services live at **4 offices** (Downtown/Annex, Scarborough, Etobicoke, North York), Mon–Fri 8:30–5:00, **416-750-0666**; MyJobMatch operating | 2026 | `/programs-and-services/employment-services/` LOADED-OK |
| **Community Living Toronto** | 353 volunteers in 2024-25; AMI "Our Community" feature | Oct 25, 2025 | stories page LOADED-OK |
| **Geneva Centre for Autism** | **"Accepting New Clients!"**; adult programs accept **DSO Passport funding**; Symposium **Nov 12–13, 2026**; golf tournament **Sept 16, 2026**; Summer 2026 Resource Guide published | 2026 | genevacentre.ca LOADED-OK |
| **Family Service Toronto** | **5,125** clients through core programs; **12,740** through the **Passport** program in 2025-2026 | May 6, 2026 | `/news/` LOADED-OK |
| **Family Service Toronto** | 2025-26 Annual Report + Audited Financial Statements released | Jul 16, 2026 | `/news/` LOADED-OK |
| **Family Service Toronto** | Membership structure revised (ONCA compliance) — two classes, voting (community) and non-voting (employees), effective Sept 2024 | May 19, 2026 | `/news/` LOADED-OK |
| **Kerry's Place Autism Services** | **Qmentum Global Accreditation with Exemplary Standing** | Dec 20, 2024 | `/news/` LOADED-OK |
| **Kerry's Place** | CEO transition: **Sue VanDeVelde-Coke** retiring end of June 2026; **Normandie Wragg** appointed President & CEO from July 2026 | Dec 16, 2025 / Apr 29, 2026 | `/news/` LOADED-OK |
| **Kerry's Place** | "Building Belonging" inclusive-housing partnership — **Brampton, not Toronto** | Jul 8, 2025 | `/news/` LOADED-OK |
| **Lumenus Community Services** | 26 programs live; HQ **1124 Finch Ave West Unit 1, M3J 2E2**; **1-833-LUMENUS** | 2026 | `/programs-services/` LOADED-OK |
| **Vita Community Living Services / Mens Sana** | Operating; branded **"Vita Mens Sana"**; celebrating a **40-year** milestone; Vita CLS est. 1986, Mens Sana est. 1991 | 2026 | vitacls.org LOADED-OK |
| **Mary Centre** | Toronto office **842 Wilson Ave, 2nd Floor, 416-630-5533**; Peel **1 Bartley Bull Pkwy Ste 18, Brampton, 905-866-6300**; serves Toronto/Peel/York; **FOCUS accreditation registered 2025**; strategic goals 2023–2025 reported complete | Apr 2026 | marycentre.com LOADED-OK |
| **New Visions Toronto** | **15 homes** across the GTA (2–6 residents each), **57+** people with complex physical and developmental disabilities; office **222 The Esplanade, Lower Level Unit 10, M5A 4M8**; events booked into Oct 2026 | 2026 | newvisionstoronto.ca LOADED-OK |
| **Springboard (Springboard Services)** | **40 programs** nationwide; DS, Employment (15+), Justice, Community Learning Hub; head office **800-2 Carlton St, M5B 1J3**; 10,000+ served in 2024-25; "51 Years" | 2024-26 | springboardservices.ca LOADED-OK |
| **Pegasus Community Project** | Day programs Mon–Fri + **Saturday respite**; access via **DSO** or **Passport/fee-for-service**; **416-691-6835**; 7th annual film festival Sept 27, 2025 at Parkdale Hall; "Pajamas With A Purpose" Nov 2025 | 2025-26 | pegasustoronto.ca + Beach Metro LOADED-OK |
| **Reena** | 32 group homes, 140 SIL units, 2 operating intentional-community residences | 2026 | reena.org LOADED-OK |
| **SAAAC Autism Centre** | Operating since 2008; blog Jul 2026; Walk-A-Thon Aug 2026 | 2026 | saaac.org LOADED-OK |
| **All 6 named Toronto legal clinics** | Present in CLEO directory | **March 2026** | CLEO PDF LOADED-OK |
| **Corbrook Awakening Abilities** | 3 campuses confirmed via 211/Ontario.ca listings: **581 Trethewey Dr** (West), **931 Progress Ave Units 1-3** (East), **300 Supertest Rd Unit 4** (North West); serves Toronto + York Region | current | corbrook.com LOADED-OK (thin; no dated news) |

**Agencies I could NOT get dated currency evidence for** — public pages are undated or unreachable, so "no news" here is not "no change":
- **Holland Bloorview Kids Rehabilitation Hospital** — `/news-stories`, `/stories-news-events`, `/stories-news-events/news` all returned nav-only or 404. **Gap.**
- **Extend-A-Family Toronto** — `extendafamilytoronto.org`, `www.extendafamilytoronto.org`, `eaftoronto.com` all **422**. **Gap.**
- **L'Arche Toronto** — news page LOADED-OK but carries only newsletters/spotlights (Apr 2025, Dec 2025, Jul 2026); no operational change disclosed.
- **Corbrook** — site has no dated news at all.
- **Vita Mens Sana** — no dated announcements 2024-2026.

---

## (d) Labour disruptions and paused intake — FLAGGED, NOT ROW FACTS

Per the project rule (Layer 1 records the persistent state of the landscape), **none of the following is a row edit.**

### D1. ⚠ Surrey Place — OPSEU strike, ongoing since May 25, 2026 (LIVE AS OF THIS SWEEP)
**Category:** LABOUR DISRUPTION — do NOT edit rows. But it is **live right now** (sweep date 2026-08-18) and materially affects what a caregiver experiences when we route them to Surrey Place or DSO Toronto Region.

- `https://r.jina.ai/https://www.surreyplace.ca/` — **LOADED-OK**, site-wide banner
- `https://r.jina.ai/https://www.surreyplace.ca/programs` — **LOADED-OK**, same alert
- `https://r.jina.ai/https://www.surreyplace.ca/services/dso-toronto-region/` — **LOADED-OK**, same alert
- `https://r.jina.ai/https://www.surreyplace.ca/strike-information` — **404** (linked from the banner but does not resolve)
- `https://r.jina.ai/https://toronto.citynews.ca/2026/07/03/families-looking-for-answers-as-strike-continues-for-staff-at-surrey-place/` — **LOADED-OK**, **July 3, 2026**
- `https://r.jina.ai/https://opseu.org/news/?s=Surrey+Place` — **BLOCKED** (bot-detection interstitial)

> (Surrey Place site banner, verbatim) "**NOTICE: Surrey Place OPSEU members began strike action on May 25, 2026.**"

> (CityNews, 2026-07-03) Surrey Place acknowledged that "**Most families they support have experienced significant changes to their services.**"

CityNews further reports: strike ongoing **six weeks** at time of writing; Surrey Place staff are "**among nearly 4,000 public sector workers currently on strike**"; therapy services for children with **developmental, auditory and visual** disabilities have been **paused**; OPSEU cites "better long-term funding and fair pay adjustments after years of capped wages under the province's **Bill 124**." No resumption date given. Exact Surrey Place headcount not stated in either source.

**Handling recommendation:** this is precisely the case the strike-vs-dissolution rule was written for. Surrey Place rows stay as-is. But note the reach — Surrey Place is the **DSO Toronto Region** host, the **Infant Hearing / Blind-Low Vision / Preschool Speech-Language** lead agency for Toronto, a **TASN** member, and now the **Safer Steps My Way** operator. A ~3-month disruption across all of those is the single largest live perturbation to the Toronto landscape in this window. Worth surfacing conversationally ("services may be disrupted right now") without touching Layer 1 — and worth an event-trigger re-check on the freshness cadence, since **if** it ends in a settlement that closes or transfers a program, *that* becomes a row edit.

### D2. DSO province-wide service interruption, Jan 16–21, 2025 — planned, technical, resolved
- `https://r.jina.ai/https://splacedev.wpenginepowered.com/dso-service-interruption/` — **LOADED-OK**, **January 16, 2025**
> "The DSOs will be very limited in the service they can provide during this upgrade period."

Cause: **MCCSS provincial database upgrade**, all DSO offices in Ontario, Jan 16–21 2025. **Not** a strike. Long resolved — recorded only for completeness so a future sweep doesn't mistake it for one.

---

## (e) Hunt record — every query and URL, including empties

### WebSearch (12 issued, then budget exhausted at 200/200 session-wide)
| # | Query | Outcome |
|---|---|---|
| 1 | Toronto Ontario disability agency closure 2025 developmental services program ends | EMPTY for Toronto — generic DSO/institution-closure results only |
| 2 | Toronto Ontario community legal clinic merger amalgamation Legal Aid Ontario 2025 | Returned **2014** merger proposal + **2019** Don Valley amalgamation — both outside window. Led to CLEO directory. |
| 3 | "Community Living Toronto" Ontario 2025 news announcement program closure | No closure; surfaced advocacy items + news-release index |
| 4 | "Surrey Place" Toronto Ontario 2025 2026 announcement new program merger | ⭐ Surfaced Mobile Family Support expansion + annual report |
| 5 | Surrey Place "Mobile Family Support and Behaviour Stabilization" Toronto Ontario 2026 | ⭐ Surfaced Safer Steps My Way, TASN, Blind-Low Vision lead-provider items |
| 6 | "Surrey Place" harm reduction program adults IDD Ontario first | ⭐ Confirmed Safer Steps My Way; newswire + CBC + service page |
| 7 | "Geneva Centre for Autism" Toronto Ontario 2025 2026 news closure merger funding | EMPTY on org change — but see #9 |
| 8 | "Family Service Toronto" Ontario 2025 2026 closure layoffs Passport program change | Yelp "CLOSED" flag (false — see below); OW Family Support Program ended Aug 6 2025 (**out of scope**: generic OW, no disability hook) |
| 9 | CBC Toronto Ontario disability day program closing respite service cut 2025 families | ⭐⭐ **Surfaced the respiteservices.com shutdown** — the single most valuable hit of the sweep |
| 10 | "Lumenus Community Services" Toronto Ontario 2025 2026 news merger amalgamation | Only the 2020 four-agency amalgamation; the GCSN→LCSN rename was found later by fetch |
| 11 | "Vita Community Living Services" OR "Mens Sana" 2025 2026 news change | EMPTY |
| 12 | "Reena" Ontario Toronto Vaughan 2025 2026 new home program opening | ⭐ Frankfort/Tansley 2026 openings |
| 13 | "Kerry's Place Autism Services" Ontario 2025 2026 closure layoffs program news | EMPTY on closures |
| 14 | Ontario developmental services funding increase 2026 MCCSS | $407M/3yr + 3% agency uplift + $965M OAP — provincial, out of scope for rows |
| 15 | "Corbrook" Toronto Ontario 2025 2026 news new program relocation | EMPTY on change; confirmed 3 campuses |
| 16 | "Pegasus Community Project" OR "New Visions Toronto" OR "Mary Centre" 2025 2026 closure | No closures; surfaced Beach Metro items |
| 17 | "Family Service Toronto" moved new location / Passport | No relocation found; confirmed 355 Church St + partner sites |
| 18 | beachmetro/toronto.com developmental disability program closing | EMPTY; surfaced Brighton Launch + Kohai LIFE as unknown orgs |
| 19 | Pegasus "Polaris" program | **BUDGET EXHAUSTED — not run** |
| 20 | "Brighton Launch" / "Kohai LIFE" | **BUDGET EXHAUSTED — not run** |

### WebFetch — LOADED-OK
respiteservices.com/ · respiteservices.com/index.html · genevacentre.ca · cltoronto.ca/news-and-events/media/ · cltoronto.ca/news-and-events/stories/ · cltoronto.ca/programs-and-services/{cps-and-respite,lawson-redevelopment,employment-services,supported-living}/ · cltoronto.ca/lawson/ · cpsandrespite.ca/ · cpsandrespite.ca/the-mix/ (thin) · surreyplace.ca/ · surreyplace.ca/programs · surreyplace.ca/publications-statistics · surreyplace.ca/annual-report-2024-25 · surreyplace.ca/services/safer-steps-my-way/ · surreyplace.ca/services/dso-toronto-region/ · splacedev.wpenginepowered.com/news-stories/ pages 1–3 · splacedev…/dso-service-interruption/ · splacedev…/surrey-place-to-lead-speech-language…/ · splacedev…/toronto-autism-services-network…/ · newswire.ca Safer Steps release · cbc.ca harm-reduction story · familyservicetoronto.org/news/ · familyservicetoronto.org/fst-launches-youth-program/ · lumenus.ca/about-lumenus/ · lumenus.ca/programs-services/ · lumenus.ca/programs-services/lcsn/ · vitacls.org · marycentre.com · newvisionstoronto.ca · kerrysplace.org/news/ · reena.org/news/ · reena.org/reena-welcomes-ontarios-investment…/ · reena.org/programs-housing/residential-programs/ (503 then OK) · springboardservices.ca · saaac.org · larchetoronto.org/news · aclco.org/news/ · cleo.on.ca ontario.pdf (Mar 2026) · communitylivingontario.ca budget release · oasisonline.ca/news · beachmetro.com search ×2 · beachmetro.com Judy's Beach Café · beachmetro.com Pegasus film festival · thelocal.to/?s=disability · thelocal.to/wheel-trans-accessibility-cuts-ttc/ · thelocal.to/school-exclusions-ontario/ · toronto.citynews.ca search · toronto.citynews.ca Surrey Place strike

### WebFetch — FAILED (recorded so the next sweep doesn't repeat them)
| URL | Result |
|---|---|
| cltoronto.ca/category/news-releases/ | 404 (use `/news-and-events/media/`) |
| cltoronto.ca/{supports-and-services,respite,research-and-evaluation,myjobmatch}/ | 404 — site relaunch, **not** program termination |
| surreyplace.ca/{news-stories,news-and-stories,news,annual-report24-25,services/,strike-information} | 404 — site relaunch |
| surreyplace.ca/…harm-reduction…/ and …innovative-community-based-program-expands…/ | 404 on live host **and** staging host |
| hollandbloorview.ca/{news-stories,stories-news-events,stories-news-events/news,…/newsroom} | 404 / nav-only — **unresolved gap** |
| extendafamilytoronto.org · www.extendafamilytoronto.org · eaftoronto.com | 422 — **unresolved gap** |
| willowdalecls.ca · willowdalecls.org | 422 (clinic confirmed via CLEO directory instead) |
| corbrook.com/about-us/ | 422 (homepage worked) |
| springboardservices.ca/news/ | 404 (homepage worked) |
| lumenus.ca/news/ | cookie-consent shell only |
| lumenus.ca/programs-services/griffin-community-support-network/ | 404 — **this 404 is itself the rename evidence** |
| provincialnetwork.ca/news/ | 404 |
| aclco.org/find-a-clinic/ | 404 |
| communitylivingontario.ca/en/news/ | image-only shell |
| ontarioautismcoalition.com/news | bot-detection ("Robot Challenge Screen") — **NEEDS BROWSER** |
| opseu.org/news/?s=Surrey+Place | bot-detection — **NEEDS BROWSER** |
| supportyourway.ca/Toronto/respiteservices + /aboutus/members | 422 — consistent with the shutdown |
| newswire.ca keyword search for "Surrey Place" | "No results found" (the individual release URL works) |

### NEEDS BROWSER (JS-only / bot-blocked — not resolvable with WebFetch)
- `https://www.ontarioautismcoalition.com/news`
- `https://opseu.org/news/?s=Surrey+Place`
- `https://hollandbloorview.ca/stories-news-events` (renders nav only; content is JS-injected)
- `https://www.extendafamilytoronto.org/` (persistent 422 through the proxy)

### Checked and found genuinely EMPTY (no change in window)
Kerry's Place (no closures/mergers; CEO change only) · Vita Mens Sana · Mary Centre · New Visions Toronto · Corbrook · Springboard · L'Arche Toronto · SAAAC · Geneva Centre (no org change — but see A1, which its own site does not disclose) · ACLCO news (no clinic mergers) · OASIS news (no agency closures) · Provincial Network (unreachable).

### Out-of-window items encountered (do not treat as change)
Surrey Place became lead agency for Preschool Speech & Language / Blind-Low Vision / Infant Hearing, transferred **from Toronto Public Health, effective April 1, 2022** — pre-window, but worth confirming our data reflects **Surrey Place**, not TPH, as the Toronto delivery agent. · TASN formed **June 25, 2021** (Geneva Centre, Holland Bloorview, Kerry's Place, Lumenus, SAAAC, Strides Toronto, Surrey Place — all seven named). · Lumenus amalgamation **April 2020** (Adventure Place + Etobicoke Children's Centre + Griffin Centre + Skylark). · Don Valley CLS amalgamation **April 12, 2019**. · TTC Wheel-Trans "Family of Services" article is **Sept 27, 2022** — pre-window; the mandatory-conditional-rider shift may still warrant its own check. · Surrey Place became lead for Blind-Low Vision in **Southeastern Ontario, Oct 29, 2025** — real and in-window, but **not Toronto**.

### Claims I could NOT substantiate — deliberately NOT reported as findings
- **Pegasus "Polaris" program** (aging adults with DD). Appeared in one search-engine summary. The cited Beach Metro article (2025-08-21, LOADED-OK) **does not mention Polaris**, and Pegasus's own services page **does not list it**. Search budget exhausted before I could chase it further. **UNVERIFIED — do not create a row.**
- **Family Service Toronto "CLOSED"** — a Yelp listing flags 355 Church St as closed. Contradicted by FST's own May–July 2026 posts and service volumes. **Yelp is wrong; FST is operating.**
- **Surrey Place four-agency MBTT expansion** (B2) — reported date Jan 20, 2026, but the primary article 404s on both hosts. **Needs re-verification.**

---

## (f) Tool-call count
Approximately **62** tool calls: 1 ToolSearch, 1 Bash (setup), 18 WebSearch (of which ~5 returned the budget-exhausted notice), ~41 WebFetch, 1 Bash (write). Below the 40+ target on searches specifically because the shared session WebSearch budget ran out; compensated with heavier direct fetching.

---

## Priority summary for the W0 Part 2 retro

**Act on (high confidence, clear row impact):**
1. **A1 respiteservices.com shutdown (Apr 1, 2025) — Toronto has no successor host.** Highest-value item in the sweep: it is a correction, it is invisible on the agency's own site, and it leaves a real gap rather than a repoint. Also corrects the host agency for Halton/Peel/York/Simcoe rows.
2. **A2 GCSN → LCSN rename.** Directly named in the brief as already in our data; keep "Griffin" as an alias.
3. **A3 CLTO Lawson vacated Oct 2025** (1710–1712 Ellesmere Rd). Destination addresses unresolved — needs a phone call.
4. **B1 Safer Steps My Way** — new, free, self-referral, Toronto, fills a documented two-system gap.
5. **B3 FST Pathways to Counselling – Youth** — new, OAP-fundable counselling for autistic 12–17s.

**Flag, don't edit:** D1 Surrey Place OPSEU strike, live since May 25 2026, hitting DSO Toronto Region and the Infant Hearing / Blind-Low Vision / speech-language leads simultaneously. Set an event trigger.

**Systemic finding for the runbook:** two of the largest Toronto providers (**Surrey Place**, **Community Living Toronto**) relaunched their websites inside this window, and both did so with **partial** URL breakage — some old paths 404, some still resolve. A one-URL spot-check would have falsely cleared both. Worth a runbook note that a site relaunch requires re-verifying *every* stored URL for that org, and that a 404 after a relaunch means "URL moved" until proven otherwise, not "program ended" (the MyJobMatch near-miss in A5).

**Verify next:** B2 four-agency MBTT expansion · Pegasus "Polaris" · Holland Bloorview (no dated evidence obtained) · Extend-A-Family Toronto (site unreachable at three domains) · SAAAC and Strides Toronto as possible coverage gaps.
