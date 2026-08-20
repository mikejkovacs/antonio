# FINDER 10 / SUB-AGENT A — Axis A2: condition-specific associations, HAMILTON, Ontario

Status: COMPLETE — all 24 assigned items have a verdict. Written to disk at coordinator instruction ("early-write as you go") after the in-message hand-off to the parent failed to deliver (`SendMessage` to `general-purpose` → "No agent named 'general-purpose' is reachable"). My original brief said not to write repo files; this file is **additive** and does not touch FINDER 10's `10_axes*.md`.

Question per item: **HAMILTON-LOCAL** (Hamilton chapter / office / staff / named Hamilton programme delivered locally) vs **PROVINCIAL-ONLY** (serves Hamilton only through province-wide or virtual channels — already covered at the provincial tier, not a local row) vs **NOT FOUND**.

Search-budget line (mandatory): **I did NOT run out of WebSearch.** 6 searches used, all for disambiguation after direct URL probing; no quota error was returned at any point. Tool-call count: **49 total** — 3 ToolSearch, 40 Bash (curl + parse), 6 WebSearch.

No bot check was defeated. `redbook.hpl.ca/node/<id>` returned 200 to plain UA-spoofed curl (the parent's tip, confirmed); I did not touch redbook search, and did not attempt 211ontario.ca records. Facebook and Instagram were login-walled and I left them.

---

## METHOD NOTE — the index that did most of the work

`hnhbhealthline.ca` is the Ontario Health atHome directory whose region **is** Hamilton Niagara Haldimand Brant. Two routes matter:

- **`https://www.hnhbhealthline.ca/alphaListing.aspx?filter=<LETTER>`** — the full A–Z organization index for the whole HNHB region, **with a city column**, server-rendered and plain-curl fetchable. Pulling all 26 letters once and regex-filtering produced most of the verdicts below in two tool calls, far cheaper than per-org probing. This is the enumerable index; it is not keyword-capped.
- **`https://www.hnhbhealthline.ca/displayService.aspx?id=<id>`** — the record, with structured `Eligibility / Target Population`, `Area Served`, `Fees`, `Application`, and a dated `This information was last completely updated on <date>` line. That dated line is my currency evidence throughout.

Two gotchas worth keeping:
1. Hrefs on listing pages are `displayService.aspx` (**capital S**) while external links use `displayservice.aspx` — both resolve, but a case-sensitive regex silently returns zero rows.
2. The site's own search is an **ASP.NET postback** — `searchResults.aspx?q=` 404s. Use `alphaListing`, not search.

**Second cheap trick, reusable:** `<host>/wp-json/wp/v2/search?search=Hamilton` is a fast "does this charity have ANY Hamilton content at all" test on any WordPress site. It returned `[]` for Tourette Canada and DeafBlind Ontario Services, and single fundraising-event hits for Muscular Dystrophy Canada and ALS Canada. **That one endpoint settled four PROVINCIAL-ONLY verdicts.**

Per the parent's mid-task tip, `redbook.hpl.ca/node/<id>` also renders a complete record including a human-readable "Last Full Update" date; I used it on the three items with Hamilton-exchange phone numbers or a Hamilton social handle (32806, 37891, 32651).

---

## 1. VERDICT TABLE (24 items)

| # | Condition | Body | Verdict | Method |
|---|---|---|---|---|
| 1 | Epilepsy | Epilepsy South Central Ontario | **HAMILTON-LOCAL** (regional, no Hamilton site) | own areas-served page + hnhbhealthline 60584 Hamilton line 289-639-8393 |
| 1b | Epilepsy, other bodies | Epilepsy Ontario / Epilepsy Niagara / Cdn Epilepsy Alliance | PROVINCIAL-ONLY or other-area | A–Z "E" sweep; none sited in Hamilton |
| 2 | Cerebral palsy | Ontario Federation for Cerebral Palsy | PROVINCIAL-ONLY (**not** defunct) | hnhbhealthline 14005 = Etobicoke; ofcp.ca live, Aug-2026 social activity, no closure notice. **No Hamilton CP body exists** |
| 3 | Spina bifida / hydrocephalus | Hydrocephalus Canada (ex-SB&H) | PROVINCIAL-ONLY | sbhao.on.ca DNS-dead (HTTP 000); hnhbhealthline 14607 Toronto; no Hamilton chapter in the index |
| 4 | Muscular dystrophy | Muscular Dystrophy Canada | PROVINCIAL-ONLY | muscle.ca WP search "Hamilton" → 1 hit, a Walk & Roll event; hnhbhealthline 13861 = Ontario Regional Office, Toronto |
| 5 | MS | MS Canada | PROVINCIAL-ONLY | mscanada.ca/ms-support-groups LOADED-OK, 20 group slugs, **no Hamilton**; hnhbhealthline 13853 Toronto |
| 6 | ALS | ALS Society of Canada | PROVINCIAL-ONLY | als.ca WP search "Hamilton" → 2 province-wide pages only; hnhbhealthline 12250 Toronto |
| 7 | Parkinson's | Parkinson Canada – Hamilton Support Group | **HAMILTON-LOCAL** | CareFinder record: "Type in-person", "Address Hamilton, ON L8P 2B6" |
| 8 | Arthritis | Arthritis Society Canada – AREP Hamilton | **HAMILTON-LOCAL** | hnhbhealthline 212759, "Area Served: Hamilton and area", updated 2026-04-08 |
| 8b | Juvenile arthritis | McMaster Children's Rheumatology Clinic | **HAMILTON-LOCAL** (hospital) | hamiltonhealthsciences.ca `/medicine/rheumatology-clinic/` LOADED-OK |
| 9 | Diabetes + disability hook | — | **NOT FOUND** | no Hamilton diabetes programme with explicit ODSP/ACSD/disability eligibility in the A–Z sweep |
| 10 | Tourette's | Tourette Canada | PROVINCIAL-ONLY | support-groups page LOADED-OK — all four groups **virtual/national**; WP search "Hamilton" → `[]`. Confirms Red Book 33076 |
| 11 | ADHD | CADDAC (Toronto) | **NOT FOUND** (no Hamilton body) | A–Z: only "Centre for ADHD Awareness, Canada :: Toronto" (196776) |
| 12 | **Learning disabilities** | **LDAO — no Hamilton chapter** | **NOT FOUND** | full ldao.ca chapter list parsed; see §3 |
| 13 | Deafblindness | DeafBlind Ontario Services | PROVINCIAL-ONLY, **no Hamilton location** | WP search "Hamilton" → `[]`; hnhbhealthline 130482 = Newmarket HQ |
| 14 | Rare disease | CORD | PROVINCIAL-ONLY | hnhbhealthline 163953 Toronto; no Hamilton rare-disease programme in the sweep |
| 15 | Stroke <65 | March of Dimes – Hamilton Young Stroke Survivors | **HAMILTON-LOCAL** | hnhbhealthline 181070 |
| 15b | Stroke peer | Hamilton-Wentworth Stroke Recovery Association | **HAMILTON-LOCAL** | own site + hnhbhealthline 180518 |
| 15c | **Aphasia** | **SAM Aphasia Program (Good Shepherd Centres)** | **HAMILTON-LOCAL** | hnhbhealthline 189495 — *settles the critic's thin spot* |
| 15d | Stroke system | Central South Regional Stroke Network | HAMILTON-LOCAL but **clinical system, not a benefit** | hnhbhealthline 223588, 237 Barton St E |
| 16 | Congenital heart | — | **NOT FOUND** | HHS WP search returns only clinical pages; heart/cardiac A–Z sweep found no CHD family charity |
| 17 | Sickle cell / thalassemia | SCAGO PROVINCIAL-ONLY; **HHS Hemoglobinopathy Clinic HAMILTON-LOCAL** | mixed | hnhbhealthline 144513 + 163567; HHS clinic page LOADED-OK |
| 18 | Crohn's & colitis | Crohn's and Colitis Canada – Hamilton Chapter | **HAMILTON-LOCAL (WEAK** — mailing address is Toronto**)** | hnhbhealthline 181024, updated 2026-02-04 |
| 19 | Cystic fibrosis | CF Canada – Hamilton Chapter | **HAMILTON-LOCAL (fundraising only — recommend NOT a row)** | see §4 |
| 20 | Hemophilia | Hemophilia Ontario | PROVINCIAL-ONLY — **SCO Region REFUTED** | see §4 |
| 21 | Scleroderma | Scleroderma Society of Ontario | **PROVINCIAL-ONLY with Hamilton HQ** | see §4 |
| 22 | Lupus | Lupus Ontario | PROVINCIAL-ONLY | WP search "Hamilton" → walk + trial pages only; /support-groups/ 404; hnhbhealthline 13657 Oshawa |
| 23 | Brain tumours | Brain Tumour Foundation of Canada | PROVINCIAL-ONLY for Hamilton | braintumour.ca/support-groups/ no Hamilton; hnhbhealthline has a **Burlington** group (178892), **no Hamilton group** |
| 24 | Spinal cord injury | SCIO – Hamilton and Region office | **HAMILTON-LOCAL** | sciontario.org/contact-us/regions/ + hnhbhealthline 181015 |

**BONUS, outside assignment — check against the pool:** Down Syndrome Association of Hamilton (DSAH), hnhbhealthline id 180758, city Hamilton.

---

## 2. EPILEPSY SOUTH CENTRAL ONTARIO — currency verdict: **HARDENED**

The parent reports the Red Book open-data export contains **zero** records matching `epilep` across all 1,563 records (complete enumeration, no cap). So Hamilton's own community-information index carries no epilepsy record, and any epilepsy row must stand on ESCO's own evidence. It does:

- **Third-party dated:** `https://www.hnhbhealthline.ca/displayService.aspx?id=60584` **LOADED-OK** — "last completely updated on **September 15, 2025**". Record title is literally "Epilepsy South Central Ontario - Halton, Peel, **Hamilton**, Waterloo, Wellington, Dufferin Regions".
- **A dedicated Hamilton phone line, published:** `Hamilton: 289-639-8393` (alongside Halton 289-627-1855, Brantford 226-227-2193, main 905-450-1900). Named exec: David Charchalis, CEO (905-450-1900 ext 203, david@epilepsysco.org); Trevor Gordon, Media & Govt Relations (ext 206).
- **Own-site dated evidence:** `https://epilepsysco.org/` **LOADED-OK** carries a **May 30 2026** OTF grant event post (MPP Rudy Cuzzetto attending), "Applications Now Open for the **2026** Epilepsy Ontario Scholarship", a **2025** HOPE Award winner page, and forward-dated events (**19 Aug 2026**, 16 Sep 2026, 14 Oct 2026). Charitable # 80288 6218 RR0001.
- **Succession established:** ESCO's own WP search API surfaced the post "**Epilepsy Halton Peel Hamilton has changed its name to Epilepsy South Central Ontario**" — it is the successor to the Hamilton-named agency.
- **Catchment, quoted twice on its own site** (`/about/areas-served/` **LOADED-OK** and the site-wide footer): "Epilepsy South Central Ontario serves approximately 40,000 people living with epilepsy in Halton, Peel, **Hamilton**, Brantford, Haldimand/Norfolk, Kitchener/Waterloo, Guelph, Cambridge, and surrounding areas."
- **Eligibility quoted:** "People with epilepsy and their families". **Fees:** "None". **Ages:** cradle-to-grave (day camps for children through a seniors programme).
- **Programmes named:** Clinic to Community (C2C), HOBSCOTCH, Sunny Days Camp, Family & Youth Conference, youth empowerment, adult counselling and peer groups, seniors programme.

**CAVEAT, stated plainly:** no Hamilton **street** address. Offices are Mississauga (250A Lakeshore Rd E, L5G 1G9) and a K-W/Guelph line (519-745-2112). So: a **regional** agency, Hamilton explicitly in catchment, a Hamilton phone line, no Hamilton site. Given Red Book carries no epilepsy record at all, this is the only epilepsy body a Hamilton resident is routed to. **Recommend carrying it, flagged regional-not-sited.**

---

## 3. LDAO HAMILTON CHAPTER — **settled: does not exist**

This was the parent's highest-priority item. It is a clean negative.

- `https://www.ldao.ca/contact-us/ldao-chapters/` **LOADED-OK** (282,544 B; `/about-ldao/chapters/` 404s, `/ldao-chapters/` redirects here).
- Full chapter list parsed from the page: **Chatham-Kent · Durham Region · London Region · Niagara · Ottawa-Carleton · Peel Region · Toronto District · Wellington County · Windsor-Essex County · York-Simcoe.** The page's own prose says "represented in local communities by **11 LDA chapters**"; I recovered 10 names by regex, so one name is unrecovered — but see the next line, which is the decisive test.
- **`Hamilton` appears 0 times and `Halton` appears 0 times in the page text.** So the unrecovered 11th chapter is not a Hamilton one.
- Domain probes: `ldahamilton.ca`, `ldahamilton.org`, `ldahh.ca`, `ldawentworth.ca` **all fail DNS (HTTP 000)**.
- `ldahalton.ca` **is** live (HTTP 200) — but its own words are "providing information, support and programs to the **Halton Region** for more than 45 years… the only **Halton** association". Halton only, not Hamilton.
- hnhbhealthline corroborates: only "Learning Disabilities Association of **Niagara Region** :: St Catharines" (183508) and "LDAO :: Toronto" (112312).

**Verdict: NOT FOUND.** LDAO serves Hamilton residents province-wide only. Note the structural consequence: LDAO chapters are the bodies that sit on local school-board SEACs, so Hamilton's SEAC LD seat is not filled by a Hamilton LDA chapter — worth a cross-check against the SEAC axis.

---

## 4. THE THREE HAMILTON-PHONE / HAMILTON-HANDLE CASES

### HEMOPHILIA — Red Book 32806 hypothesis **REFUTED**
`https://redbook.hpl.ca/node/32806` **LOADED-OK** (HTTP 200, UA-spoofed). It is **not** a South Central Ontario Region chapter record:
- Classifications: "**Summer Camps / Hemophilia / Residential Camps**".
- Address: **1883 Koshlong Lake Rd, Donald, ON K0M 1S0** — a Haliburton-area *camp*, not Hamilton.
- Eligibility quoted: "Camps available for all children, youth, and families with inherited bleeding disorders. Contact for the specific age requirements of each program."
- Fees: "Program fees vary, contact for details". **Last Full Update: October 2, 2025.**

The 905-522-2545 Hamilton-exchange number is a **staff line**: `hemophilia.on.ca/contact-us` **LOADED-OK** shows it belongs to **Luke Chasse, Manager – Programs & Social Media** (his email `LChasse@hemophilia.on.ca` matches the Red Book record exactly) — and hemophilia.on.ca's own news page says **Chasse is leaving the organization in August 2026**. So the number will not survive.

Hemophilia Ontario's own words: "a provincially incorporated charitable organization **headquartered in Toronto** with outreach across all of Ontario." Mailing address 10 Milner Business Court, Suite 300, Toronto M1B 3C6. Wayback CDX for `hemophilia.on.ca/*region*` returns captures only from **1998–2003** — the regional structure is long gone. hnhbhealthline 35343 = Toronto.

**Verdict: PROVINCIAL-ONLY.** The real Hamilton hemophilia presence is the **HHS treatment centre** — `hemophilia.on.ca/treatment_centres/hamilton-health-sciences-corporation/` **LOADED-OK**: McMaster Division 3F Clinic, 1200 Main St W, Hamilton L8N 3Z5; clinic directors Dr. A.K. Chan, Dr. Alfonso Iorio, Dr. Mihir D. Bhatt; nurse coordinator Kay Decker 905-521-2100 ext 75978; social worker Linda Waterhouse ext 76161. That is a hospital clinic, not a charity chapter.

### SCLERODERMA — HQ **confirmed**, but still provincial
`https://redbook.hpl.ca/node/37891` **LOADED-OK**: 41 King William St, Hamilton L8R 1A2 · `Areas Served: Hamilton` · eligibility "Open to all" · classification "Health/Disability Related Support Groups / Scleroderma" · **Last Full Update: November 4, 2025.**
`https://www.hardword.ca/` **LOADED-OK** confirms: "Scleroderma Society of Ontario, #202-41 King William Street, Hamilton, Ontario L8R 1A2, Registered Charitable # 841682818 RR0001".
`hnhbhealthline 112346` **LOADED-OK** (updated **November 11, 2025**): The Empire Times Building, 41 King William St Unit 202 · 905-544-0343 · info@scleroderma.ca · ED **John Malcolmson** · description "Information and resources for people with scleroderma and healthcare professionals * supports and funds scleroderma research * promotes public awareness * list of support groups available on website" · eligibility "People with scleroderma, their famillies and health care professionals" [sic] — **but `Area Served: Ontario`.**

**Verdict: PROVINCIAL-ONLY with a Hamilton head office.** A head office is not a Hamilton-delivered service; there is no named Hamilton programme. Already covered at the provincial tier. Flagging for the parent: if the pool's rule is "office in Hamilton ⇒ local row", this flips — the address is solid and dated. I do not think it should.

### CYSTIC FIBROSIS — chapter **exists**, but is fundraising-only and unevidenceable
`https://redbook.hpl.ca/node/32651` **LOADED-OK**: **Last Full Update September 30, 2025**, `Areas Served: Hamilton`, eligibility "Open to all", classifications "Disease/Disability Information / Cystic Fibrosis" + "Health/Disability Related Support Groups / Cystic Fibrosis" — **but the record carries no phone and no address, only linktr.ee + Facebook + Twitter + Instagram links.**
`https://linktr.ee/cfcanada_hamilton` **LOADED-OK** → points at `facebook.com/CFCHamiltonDistrict`, `instagram.com/cfcanada_hamilton`, `walk.cysticfibrosis.ca`, `cysticfibrosis.ca`. Both social pages are **login-walled even through r.jina.ai** (HTTP 200 but returns the Facebook/Instagram login form).
`cysticfibrosis.ca/get-involved/volunteer/chapters` → **"Sorry! Page Not Found"**. hnhbhealthline carries only "Cystic Fibrosis Canada – **Halton-Peel and District**" (60577) — **no Hamilton chapter record**.
WebSearch (not loadable to a quote) reports the chapter's catchment as Hamilton, Burlington, Waterdown, Ancaster, Flamborough, Dundas, Stoney Creek, and a 2025 Hamilton Walk raising over $146,000. `walk-cysticfibrosiscanada.crowdchange.ca/128180` **LOADED-OK but JS-only**.

**Recommendation: do NOT make this a row.** A Hamilton fundraising chapter exists — the Red Book linktree lead is real — but it delivers no service, has no eligibility prose, no verifiable contact, and no loadable dated evidence. It fails four of the six evidence tests.

---

## 5. EVIDENCE BLOCKS — the six I would actually ship

### E1 — Spinal Cord Injury Ontario, Hamilton and Region  [SPINAL CORD INJURY]
- **Verifiable on a source that is not itself:** hnhbhealthline 181015 (Ontario Health atHome).
- **URLs:** `https://www.sciontario.org/contact-us/` **LOADED-OK** · `https://sciontario.org/contact-us/regions/` **LOADED-OK** · `https://www.hnhbhealthline.ca/displayService.aspx?id=181015` **LOADED-OK**
- **Catchment (source's words):** "Area Served: Brant, Brantford, Burlington, Haldimand, **Hamilton**, and Niagara Region"
- **Disability hook (QUOTED eligibility):** "**Adults 16 years and older with a spinal cord injury**"
- **Services quoted:** "Service Navigation… Peer Support - SCIO Peer Program matches people who are newly injured and their family members to people who have lived experience with a spinal cord injury… Employment Services… Cortree"
- **Contact:** 300 Wellington St N, Rm B1-3 (Regional Rehabilitation Centre), Hamilton ON **L8L 0A4** · hamilton@sciontario.org · 1-877-422-1112 · fax 905-383-5021 — from `sciontario.org/contact-us/regions/`. Hours Mon-Fri 9am-5pm. Wheelchair accessible. **Fees: Free.**
- **Dated evidence:** hnhbhealthline "last completely updated on **February 3, 2026**"; sciontario.org footer "© 2026 Spinal Cord Injury Ontario", "Charitable Registration #118835081 RR 0002".
- **Ages published:** 16+.
- **Strengthener:** the Kingston and London entries on the *same* SCIO regions page are "c/o 520 Sutherland Drive, **Toronto**" — Hamilton is one of the few with a genuine street address, so this is a real office, not a mail drop.

### E2 — March of Dimes Canada, Hamilton Young Stroke Survivors  [STROKE <65]
- **Verifiable on a source that is not itself:** hnhbhealthline 181070.
- **URLs:** `https://www.hnhbhealthline.ca/displayService.aspx?id=181070` **LOADED-OK** · parent org record 180964 **LOADED-OK** · `https://www.afterstroke.ca/` **LOADED-OK** · `https://www.afterstroke.ca/find-support/support-groups/` **LOADED-OK but the peer-support directory is JS-ONLY** (map widget, no server-rendered rows) — which is exactly why the Red Book 40641 lead needed the healthline route.
- **Catchment:** "Area Served: **Hamilton and area**"
- **Disability hook (QUOTED eligibility):** "**Stroke survivors and their caregivers**"; description "Provides stroke survivors and their caregivers with a place to connect with others, share their lived experiences, feel heard, and receive support navigating their stroke recovery journey"
- **Contact:** Deerview Crossing Retirement Residence, 460 Rymal Rd W, Hamilton ON **L9B 0B2** · 1-888-540-6666 · afterstroke@marchofdimes.ca · "Meetings are held at Chartwell Deerview Crossing", **first Wed of the month 1pm-3pm**. **Fees: Free.**
- **Dated evidence:** "last completely updated on **November 26, 2025**". Parent record (March of Dimes Canada – Hamilton Office, 20 Emerald St N Unit 309, Hamilton L8L 8A4, 905-527-6653) updated **July 6, 2026** and lists among its programmes: "**Aphasia Peer Connect** · Halton Stroke Fellowship Stroke Recovery Chapter · **Hamilton Young Stroke Survivors** · Stroke Recovery Burlington · Attendant Care Services - South Central Ontario · Central Place / St John's Place / Villa Verdi Supportive Housing · Jason's House · Employment Services". Its `Area Served`: "Brant, Brantford, Burlington, Haldimand, **Hamilton**, and Norfolk".
- **Ages published:** none. **"Young" is the group's framing, not an explicit age rule** — flag this if the row claims <65.

### E3 — SAM Aphasia Program, Good Shepherd Centres  [APHASIA — settles the critic's thin spot]
- **Verifiable on a source that is not itself:** hnhbhealthline 189495.
- **URLs:** `https://www.hnhbhealthline.ca/displayservice.aspx?id=189495` **LOADED-OK** · `https://goodshepherdcentres.ca/services/sam-aphasia-program/` **LOADED-OK**
- **Catchment:** "Area Served: **Hamilton and area**"; "Location: Hamilton (Blakeley)"
- **Disability hook (QUOTED eligibility):** "**Adults 18 years and older who have an acquired communication disorder such as aphasia, apraxia of speech, and/or dysarthria due to stroke, brain injury, or brain illness** * must be medically stable and live in the community * must be willing to participate in supported conversation groups to improve communication * must be able to participate in a group setting"
- **Service quoted:** "Conversation groups (in-person and virtual) using Supported Conversation Technique (SCA) * run by a speech-language pathologist, communicative disorders assistant, social worker, trained staff, and volunteers… services include: aphasia education and support; conversation training for partner, caregiver, friends, and family members; community education and conversation training; ongoing social worker access; caregiver support"
- **Contact:** Taras Shevchenko Home, **194 Gage Ave S, Hamilton ON L8M 3E2** · SAM Program Office 905-525-5632 · sameastsite@gsch.ca · fax 905-528-6565 · Mon, Tue, Thu · **Wheelchair Accessible**. Fees: "Varies per program".
- **Dated evidence:** "last completely updated on **October 1, 2025**".
- **Ages published:** 18+.
- **Sibling for context:** the ARTC Aphasia Program (`artc.ca/programs/aphasia-program` **LOADED-OK**) is the same "**Hamilton Niagara Haldimand Brant (HNHB) Regional Aphasia Programs**" network but sited in **Brantford and Simcoe**, not Hamilton. SAM is the Hamilton one. A third sibling, Halton-Peel Community Aphasia Programs (H-PCAP), is Burlington/Brampton. So the regional network has exactly one Hamilton site and this is it.

### E4 — Arthritis Society Canada, AREP Hamilton  [ARTHRITIS]
- **Verifiable on a source that is not itself:** hnhbhealthline 212759. Sibling records exist per catchment — AREP Brantford 179044, AREP St Catharines 179162, AREP Mississauga 60568 — so Hamilton has its own record **by design**, not by accident.
- **URL:** `https://www.hnhbhealthline.ca/displayService.aspx?id=212759` **LOADED-OK** (`arthritis.ca/support-education/find-support` **404**)
- **Catchment:** "Area Served: **Hamilton and area**". Access note quoted: "Clients are matched on registration to the closest available site to their home or virtually"
- **Disability hook (QUOTED — from the Service Description, see caveat):** "Range of services **for children and adults with arthritis** * the services provided by Occupational Therapists, Physiotherapists and Social Workers include: consultation and guidance on arthritis self-management in the community/home/workplace, including physical, emotional and psychological management strategies as required; customized arthritis service plan; group education…"
- **Fees quoted:** "**Free to Ontario residents with a valid OHIP card**"
- **Contact:** 1-800-321-1433 ext 3307 · arep@arthritis.ca · fax 1-888-519-6869 · "By appointment only"
- **Dated evidence:** "last completely updated on **April 8, 2026**" — the freshest record in this sweep.
- **Ages published:** "children and adults", no numeric bound.
- **TWO CAVEATS:** (i) no Hamilton street address is published; (ii) **the record's `Eligibility / Target Population` field is GARBLED** — it repeats the French Application text ("Auto-aiguillage ou référence du fournisseur de soins de santé * appelez ou téléchargez le formulaire de référence"). If this row ships, take the disability hook from the Service Description, **not** the Eligibility field.

### E5 — Hamilton-Wentworth Stroke Recovery Association  [STROKE PEER SUPPORT]
- **Verifiable on a source that is not itself:** hnhbhealthline 180518.
- **URLs:** `https://www.hamiltonstrokerecovery.ca/` **LOADED-OK** · `https://www.hnhbhealthline.ca/displayService.aspx?id=180518` **LOADED-OK**
- **Catchment (own words):** "To provide information about stroke, its prevention, treatment, and warning signs, to all persons **within the Hamilton-Wentworth Region**"
- **Disability hook (QUOTED eligibility):** "**Stroke survivors and their families**"
- **Contact:** 70 King St E, Upper level, **Stoney Creek ON L8G 1K2** · 905-662-7819 · hwsra2022@gmail.com · Mon-Fri 9am-3pm · Partially Accessible. Meetings quoted: "General meetings take place on the **last Wed of the month 1pm-3pm** at The Optimist Club at 890 Queenston Rd in Stoney Creek". Officers: Joseph Ssekitto (President), Gayle Tufford (VP), Brenda Webb (Program Co-Ordinator), Joanne Kotska (Secretary).
- **Dated evidence:** hnhbhealthline updated **September 9, 2025**; Wayback CDX shows live 200s at **2025-01-21, 2025-04-09 and 2025-08-05**; the contact email itself is `hwsra2022@`.
- **Ages published:** none.
- **FLAG: `Fees: Membership fees` — this one is NOT free.** Do not render it as a free service.

### E6 — Parkinson Canada, Hamilton Support Group  [PARKINSON'S] — weakest of the six
- **URLs:** `https://carefinder.parkinson.ca/care-finder/hamilton-support-group/` → 301 → `https://www.parkinson.ca/care-finder/hamilton-support-group/` **LOADED-OK** · `https://www.parkinson.ca/resources/support-groups/` **LOADED-OK**
- **Catchment:** "Address: **Hamilton, ON L8P 2B6**" — postal code only, no street.
- **Hook (quoted):** "Categories: **People with Parkinson's Groups**"; "Support Groups are led by trained facilitators, both in-person and virtually. All are designed to provide a safe, comfortable place for people to connect and share with each other on how to live well with Parkinson's."
- **Contact:** 1-888-664-1974 · support@parkinson.ca. "**Type: in-person** · **Cost: free** · Language EN".
- **Dated evidence: WEAK.** The page carries "© 2026" and Parkinson Canada's 2026 AGM notice is live, but **the record publishes no meeting date, time or venue.** hnhbhealthline has sibling records for **Burlington** (179102) and **Haldimand** (180775) but **not** Hamilton, so this rests on Parkinson Canada's own CareFinder alone.
- **Ages published:** none on this record. Parkinson Canada notes elsewhere that "Some groups are subject-specific (e.g., **early onset**, newly diagnosed)" — but not this one, so the under-65 hook is **not** established.

---

## 6. COULD NOT SETTLE — and exactly what is missing

1. **Parkinson Hamilton group venue + schedule.** Missing: a loaded page naming place/day/time. Next: `gaitwayneurophysio.com/your-ticket-to-wellness/parkinsons-disease-support-groups/` (WebSearch says the venue is the "Parkinson's Wellness Innovation Centre" inside Gaitway Neurophysio — **I did not load it**), 211 record 85179009, and `redbook.hpl.ca/node/37826` with the parent's node route.
2. **Crohn's Hamilton Chapter — proof it actually meets.** `crohnsandcolitis.ca/Get-Involved/Chapters` and `/get-involved/volunteer/chapters` both **404**. Next: `crohnsandcolitis.ca/Location/Ontario/Hamilton` (the website field on the healthline record), or a Wayback capture of it. Current record has a named local contact (Nicole Sage, 705-890-9782, nsage@crohnsandcolitis.ca) and `hamilton@crohnsandcolitis.ca`, but its **mailing address is c/o Toronto** and it gives no meeting venue.
3. **CF Hamilton Chapter** — catchment quote, eligibility, and dated operation from a loadable non-social source. All three social endpoints login-walled; chapter index 404s.
4. **Arthritis AREP Hamilton — is there a physical Hamilton site?** The record links a "Flyer" I did not load.
5. **OFCP currency** — I refuted "defunct" from a WebSearch summary, **not** a loaded CRA T3010. If this needs to be hard: CRA registered-charity return for **BN 107797722RR0001**.
6. **March of Dimes "Aphasia Peer Connect"** — listed under the MODC Hamilton Office but has **no separate healthline record**; unclear whether Hamilton-delivered or virtual/national. If Hamilton-delivered it is a second aphasia row alongside SAM.

---

## 7. HUNT RECORD — every URL, with status

LOADED-OK: epilepsysco.org/ · /about/areas-served/ · /contact-us/ · /programs-services/ · /group-support-peer-mentoring/ · epilepsysco.org wp-json search · ldao.ca/contact-us/ldao-chapters/ · ldahalton.ca/ · sciontario.org/contact-us/ · /contact-us/regions/ · hemophilia.on.ca/ · /contact-us · /treatment_centres/hamilton-health-sciences-corporation/ · hemophilia.on.ca wp-json search · hardword.ca/ · linktr.ee/cfcanada_hamilton · mscanada.ca/ms-support-groups · parkinson.ca/resources/support-groups/ · parkinson.ca/care-finder/hamilton-support-group/ · braintumour.ca/support-groups/ · tourette.ca/ · tourette.ca/programs-services/support-groups/ · tourette.ca wp-json search · muscle.ca/ + wp-json search · als.ca/get-support/ · als.ca wp-json search · lupusontario.org/ + wp-json search · sicklecellanemia.ca/ · afterstroke.ca/ · afterstroke.ca/find-support/support-groups/ (JS-only) · afterstroke.ca/support-groups-2/ (JS-only) · artc.ca/programs/aphasia-program · hamiltonstrokerecovery.ca/ · goodshepherdcentres.ca/services/sam-aphasia-program/ · deafblindontario.com wp-json search · hamiltonhealthsciences.ca wp-json searches · hamiltonhealthsciences.ca/mcmaster-childrens-hospital/areas-of-care/cancer-care/hemoglobinopathy-clinic/ · .../medicine/rheumatology-clinic/ · walk.cysticfibrosis.ca/ (JS-only) · walk-cysticfibrosiscanada.crowdchange.ca/128180 (JS-only) · redbook.hpl.ca/node/32806, /37891, /32651 · hnhbhealthline alphaListing A–Z (26 letters) · hnhbhealthline displayService 189495, 212759, 181024, 180518, 112346, 181015, 180964, 223588, 60584, 181070, 130482

**404:** ldao.ca/about-ldao/chapters/ · epilepsysco.org/about-us/ · arthritis.ca/support-education/find-support · crohnsandcolitis.ca/Get-Involved/Chapters · crohnsandcolitis.ca/get-involved/volunteer/chapters · cysticfibrosis.ca/get-involved/volunteer/chapters · tourette.ca/chapters/ · tourette.ca/find-support/ · deafblindontario.com/locations/ · deafblindontario.com/where-we-are/ · lupusontario.org/support-groups/ · hnhbhealthline searchResults.aspx (ASP.NET postback, not a real endpoint) · hemophilia.ca/chapters/ (redirects to bleedingdisorderscanada.ca)

**DNS fail / HTTP 000:** sbhao.on.ca · ldahamilton.ca · ldahamilton.org · ldahh.ca · ldawentworth.ca

**Login-walled (not defeated, left alone):** facebook.com/CFCHamiltonDistrict · instagram.com/cfcanada_hamilton

**Not attempted per instruction:** redbook.hpl.ca search · 211ontario.ca records (bot interstitials)
