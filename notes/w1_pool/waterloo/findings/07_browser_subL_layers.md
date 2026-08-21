# waterloo — 07_browser SUB-AGENT A (subL): the hidden-layer leg
Model: claude-opus-5. Run 2026-08-21. Skeleton written before research; re-saved as work proceeded.

Five assigned items: (1) WRFN · (2) `forms.*` hosts · (3) GovStack accordions · (4) Wellesley Hospice ·
(5) any new disability-gated municipal programme.
**CLOSED: 1, 2, 4.  PARTLY CLOSED: 3 (largely pre-worked by `01_municipal`).  5: no new municipal
programme — see the honest negative in the hunt record.**

---

## ⭐⭐ ITEM 1 — THE WRFN HOUSING RESOURCE LIST IS OPEN. It is 9 pages, dated **9 February 2026**, and nobody had read it.

### How it was got (the prior agent's blocker, solved)
`https://wrfn.info/userContent/documents/source%20-%20housing%20list%20of%20resources%20for%20website%20(updated).pdf`
- `curl --compressed` + full browser UA + `Referer` → **403, 6,057 b, Cloudflare "Just a moment…"**. Same 403 on
  `/wp-json/wp/v2/pages`, `/sitemap.xml` and `/robots.txt`. **The whole origin is Cloudflare-gated to the shell.**
- `r.jina.ai` → the measured interstitial-200 (349 b CAPTCHA body). Not retried; the brief already records it.
- ⭐ **WHAT WORKED, and it is a reusable method:** load `https://wrfn.info/` in a real browser (Cloudflare
  clears in ~10 s), then **same-origin `fetch()` with `credentials:'include'`** → `status 200`,
  `content-type application/pdf`, **229,903 bytes**, magic `%PDF-1.6`. Then — instead of shipping 306 KB of
  base64 back through the tool channel — **`import()` pdf.js (4.6.82) into the page and extract the text in
  the browser**, returning only ~22 KB of text. `{pages: 9, chars: 22383}`.
  ⚑ **Rule for the pool: when a PDF is reachable only from inside the browser, extract it inside the browser.
  Dynamic-import pdf.js from a CDN, run `getTextContent()` per page, return text — not bytes.** This turns an
  "I can fetch it but can't get it to disk" dead end into a solved problem, and it is ~14× cheaper in context.

### Currency — first-party and strong
Page header, every page, verbatim: *"Created May 2021 for A New Chapter group; **Updated February 9, 2026** by
A New Chapter volunteer."* That is a **dated first-party artifact six months old** — the six-test bar's
weakest leg, satisfied.
Compare the **archived** copy (`WRFN List of Housing Resources.pdf`, Wayback `20220528170521`, 7 pages,
LOADED-OK) whose header reads *"Updated **June 3, 2021**"*. **The two differ substantially** — see the
"what changed" list below. ⚠ **The archived copy is NOT currency evidence and must not be cited as one.**

### What the document is
- **What it is:** A 9-page, plain-language, curated list of every housing route in Waterloo Region for an
  adult or youth with a lifelong disability — DSO-funded, non-DSO, fee-for-service, creative/private, and
  homelessness-adjacent — written by parents for parents.
- **Who runs it:** **Waterloo Region Family Network (WRFN)** — charity — for its **"A New Chapter"** group.
- **Catchment (source's words):** compiled *"for A New Chapter – a peer led group for parents/caregivers
  interested in preparing for the future of their youth/adult with a lifelong disability. This group
  represents a diverse range of ages and exceptionalities."* Region of Waterloo throughout.
- **Disability hook (quoted):** *"youth/adult with a **lifelong disability**"*; the DSO section gates on
  *"clients eligible for DSO"*.
- **Cost:** free. **How to get it:** the PDF link on wrfn.info; corrections to **info@wrfn.info**.
- **URLs:** the PDF above — **LOADED-OK (200, 229,903 b) IN-BROWSER ONLY; 403 to every shell client.**
  ⚑ Flag on any row: **this URL cannot be verified by a fetch-only re-check.**
- **Confidence:** **high.** **Already carried?** `grep -i 'WRFN' / 'Waterloo Region Family Network' data/local_resources.csv data/programs.csv` → **0 / 0 both.** NEW.

### ⭐ THE ENUMERATION — every named housing body, with the grep result
`grep -ic '<name>' data/local_resources.csv data/programs.csv`. **Every non-zero hit below is a DIFFERENT
AREA'S body, verified row-by-row — not one is the Waterloo entity.** (`Sunbeam`→"DSO Central West" + a
Halton respite programme; `Christian Horizons`→"Karis Disability Services"; `Extend-A-Family`→Hamilton and
Toronto; `Adults In Motion`→Oakville and Hamilton; `Indwell`→"Indwell Community Homes — Hamilton".)
**So every Waterloo housing body in this document is NEW to `data/`.**

**DSO-funded residential providers (all accessed through DSO, 1-888-941-1121):**
Sunbeam Community **0/0*** · Parents for Community Living (PCL) **0/0** · KW Habilitation **0/0** ·
Community Living Cambridge **0/0** · Elmira District Community Living (EDCL) **0/0** ·
Karis Disability Services (*"formerly Christian Horizons"*) **1/2*** · Aldaview Services
(*"under Tri-County Mennonite Homes"*) **0/0** · Extend-A-Family Waterloo Region **2/1***.
**Named sub-programmes, none carried:** Community Living Cambridge *"Independent Living Choices"* (two group
homes geared to independent-living skills) **0/0** · EDCL *"Trying It On for Size"* **0/0** ·
Extend-A-Family *"Trying It On for Size KW – partnership with EDCL"* **0/0** ·
Extend-A-Family **Apartment Respite** **0/0** · KWHab **Complex Care Initiative** — *"specialized
accommodations intended to support individuals with extremely challenging behaviours that have exceeded the
capacity of their caregivers"* **0/0** · Sunbeam **Medically Fragile / Technologically Dependent** homes
*"(also some have licenced children's beds)"* **0/0** · Sunbeam specialized behaviour group home for adults
**0/0** · EDCL **Reid Woods** *"individuals with greater care and medical needs"* **0/0** ·
EDCL **Assisted Living Centre** (*"seniors, complex care, or palliative care"* — 65+-leaning, flagged).

**⭐ DSO CENTRAL WEST HOUSING NAVIGATOR — a named person and a direct line, and we carry neither:**
*"**Christina Hall – Central West Region Housing Navigator** – by phone at **1-888-941-1121** or by email at
**c.hall@sunbeamcommunity.ca**"*. `grep -ic 'Housing Navigator' data/*` → **0/0**. Also named:
*"**DSO Central West Housing Resource Guide for Waterloo Region** – explains the full continuum from homeless
to market home ownership (created by DSO but not about DSO-funded housing)"* — **a Waterloo-specific guide we
do not carry.** ⚠ The 2021 copy named a *different* navigator (Amber Armstrong); the person changed — do not
ship the archived name.

**Intentional communities (housing applications NOT through DSO):**
- **Elmira Developmental Support Corporation (EDSC)** — *Snow Goose* and *Field of Dreams*. **0/0.**
  The 2026 copy carries operational rules the 2021 copy did not: *"housing applications are directly to
  Elmira Developmental Support Corporation (EDSC), not through DSO"*; eligibility *"DSO eligible **and
  approved for affordable housing by Region of Waterloo Community Housing**"*; ⚠ *"**EDSC has a waitlist of
  names but do not accept applications until there's a vacancy, because the turnover is so low**"*;
  *"You do not have to be supported by EDCL to be accepted into EDSC housing. You do have to be DSO
  eligible… since **EDSC does not provide support**"*; and the *"good neighbour units are **not subsidized by
  the Region**."* ⚑ **The "we don't take applications until there's a vacancy" line is exactly the kind of
  fact a family cannot find and that changes what they do this month.**
- **KWHab 108 Sydney Street** **0/0** — *"listed on the Region's Housing Selection list, **Kitchener BAMR
  (Below Average Market Rent)**, as a K-W Habilitation Services building."*
- ⭐ **KWHab 878 Frederick Street** **0/0** — *"**to be completed in May 2026** – 4 storeys, 18 units,
  visitable, 1&2 bedroom."* **A dated forward commitment inside the next 9 months.**
- **PCL / Menno Homes / St. Paul's, 544 Bridgeport Rd** **0/0** — *"544 Bridgeport is **completed and fully
  inhabited**… 48 units (10 designated for PCL clients)"*, listed as *"a **Beyond Housing** building on the
  Kitchener BAMR list."* (The 2021 copy said only "ten PCL clients & program space" — it has since been built.)
- **Indwell** — *"three buildings locally, including St Mark's, King St beside the hospital."*

**Non-DSO / fee-for-service:**
Extend-A-Family fee-for-service SIL **0/0** · ⭐ **Extend-A-Family FACILITATION — *"plans to launch their
facilitation supports in **April 2026**, and they will be open to fee-for-service clients as well"*** (a
dated, imminent new service; `grep` 0/0) · ⚠ *"There are some private local facilitators but **most are not
currently accepting new clients**"* · In-home providers named: **Right At Home Kitchener Waterloo 0/0**,
**Community Support Connections 0/0**, **Active Caregiving 0/0**.

**⭐⭐ A RENAME THE POOL DOES NOT HAVE — quoted BOTH SIDES as the brief requires:**
> **Source (WRFN, 9 Feb 2026):** *"**Starling (formerly Lutherwood)** - Housing Services, Waterloo Region -
> Starling Community Services"* and *"**Starling Safe Haven (formerly Lutherwood Safe Haven)**."*
> **What the archived 2021 copy said:** *"**Lutherwood** – Housing Resource Centre – Housing (lutherwood.ca)"*
> and *"**Lutherwood** – Safe Haven Life Launch."*
> **What `data/` carries:** `grep -ic 'Lutherwood' data/local_resources.csv data/programs.csv` → **0/0**, and
> `grep -ic 'Starling' → 0/0`. **Neither name is carried, so this is not a stale-row correction — it is a
> naming warning for whoever authors the row: author it as *Starling Community Services*, and expect every
> older source in this area (including the DSO/211/CHPCA layer) to say *Lutherwood*.**
- **Starling housing services (quoted):** *"assists with housing searches and options, navigating/accessing
  regional housing services including affordable housing and supportive housing, **rent bank**, acuity
  assessments for **PATHs list**… **accessible to anyone in the community** (individuals and families)…
  helps with landlord/tenant issues."*
- **Starling Safe Haven Youth Services (quoted, with the age gate):** *"provides **crisis, respite and life
  launch** services to youth between the ages of **12 and up to their 18th birthday** living in **Waterloo
  Region**"*; life launch is *"(ages 16&17)"*. ⚑ Respite for 12–17 — squarely in the 0–65 population.

**Other specialised housing (all 0/0 unless noted):**
**Traverse Independence** — ABI + physical disabilities; four distinct service lines named (Ministry-funded
ABI, **privately funded ABI**, ABI affordable home, physical-disabilities supportive housing); *"apply
through Home and Community Care Support Services (formerly the LHIN) **1-888-883-3313**"*; two Kitchener
sites where *"can apply for rent-geared-to-income through **Kitchener Housing (for Union Lane)** or through
**Region of Waterloo (for Strasburg Rd)**"* — **two different RGI landlords for two buildings of the same
programme**, which is exactly the sort of routing detail that misroutes a family.
**Independent Living Centre Waterloo Region (ilcwr.org)** — *"attendant outreach services for people with
physical disabilities **who can direct their own care**"* (⚠ read as an exclusion: self-direction required),
plus 24/7 Assisted Living at three named buildings — **Shamrock Housing Cooperative (Waterloo)**,
**Kiwanis Village (Cambridge)**, **Mooregate Crescent Apartments (Kitchener)**. All 0/0.
**Sunbeam Lodge** — *"a private service provider for **medically fragile individuals, from infancy into
adulthood**… focus is on complex medical needs (**not behaviour concerns, since residents are fragile**);
includes a classroom and an **adult day program**."* ⚠ An explicit exclusion, and an adult day programme
hiding inside a housing entry. **0/0.**
**oneROOF Youth Services** — *"emergency shelter · supportive housing · **host homes** · family reconnect."* **0/0.**
**Thresholds Homes and Supports** — already written up by the sibling registry leg; corroborated here.

**Homelessness-adjacent (in the source; mostly routing knowledge, recorded so nobody re-sweeps):**
SHOW – Supportive Housing of Waterloo **0/0** · **House of Friendship** *"offers both shelter care and
supportive housing, in partnership with Region of Waterloo"* **0/0** · **Indwell Magnolia Apartments** at
St. Peter's Lutheran, Queen St Kitchener — *"41 affordable housing units… construction well underway – **hope
to open in 2026**"* **0/0** · **A Better Tent City 0/0** · **The Working Centre** — *"tiny homes community on
Erb St… supportive housing… health-based housing… **44 affordable units at their Making Home project, 97
Victoria St**"* **0/0** · **Beyond Housing** *"14 buildings in Waterloo Region"* **0/0** ·
**Maxwell Building Consultants 0/0** · Union Sustainable Development Co-operative **0/0**.
⭐ **St. Andrew's Presbyterian Church, Kitchener** — quoted in full because it is dated **January 2026** and
is the kind of thing only an insider knows: *"Kitchener City Council members recently voted unanimously in
favour of demolishing two heritage houses owned by the church, with the goal of building a **6-storey
apartment building which will include an undetermined number of affordable units for individuals who need
support**… there will be some units at **market rate, potentially for family members to live in the same
building, but separately from, their loved one**"* (update provided as of January 2026). **0/0.**
⚑ Family-adjacent-unit-for-a-disabled-adult is a recognised housing pattern and this is a live local instance.

**Money routes named (federal/provincial — carried already; local numbers are what matter):**
⚠⚠ **A CORRECTION-GRADE NUMBER CHANGE, both sides quoted:**
> **2021 copy:** *"**Secondary Suites Program**: … provides funding of **up to $30,000 per unit** for the
> creation of a secondary or garden suite."*
> **2026 copy:** *"**Secondary Suites Program**: provides funding of **up to $25,000 per unit** for the
> creation of a secondary or garden suite / in-law suite."*
> **What `data/` carries:** `grep -ic 'Secondary Suites' data/*` → **0/0** — not carried, so no stale row.
> Recorded so that whoever authors it takes **$25,000**, not the $30,000 that is still all over the web.
⚠ **A hard end-date and a hard mutual exclusion on COHB, from the 2026 copy and absent from the 2021 copy:**
*"However, **you can't be on an affordable housing waitlist while receiving COHB**, and **COHB will end in
March of 2029**."* ⚑ Both facts change advice. `grep -ic 'COHB\|Canada-Ontario Housing Benefit'` → see hunt record.
⚠ **RDSP Homeownership Plan** — the 2021 copy called it *"* proposed *"*; the 2026 copy adds
*"**proposed but no action so far – may never happen**."* **A quiet death, still linked.** Do not ship it as live.
Also named: Region of Waterloo **Funding for Home Repairs**; **Ontario Home and Vehicle Modification Program**
(March of Dimes); **Family-Managed Home Care** (*"Also known as self-managed attendant services or direct
funding self-managed care"* — three separate Ontario Health atHome documents linked, including an SDM
eligibility fact sheet); ODSP and OW shelter allowances (*"Includes shelter allowance to support housing,
**but doesn't provide actual housing**"*).
**Region of Waterloo instruments named:** Community Housing Access Centre **0/0** · **Housing Catalogue**
(*"search the Region of Waterloo community housing list using a filter for location, number of bedrooms…
and see where they are on a map"*) **0/0** · The Renter's Toolkit · Affordable Housing Plan ·
the **ROWCAS Building Selection Form (non-senior households)**.
**H.A.N.D. – Housing Alternatives New Directions** — a closed Facebook group; **out of scope per the brief**
(no Facebook groups), but the 2026 copy changes its gate: *"co-ordinators for H.A.N.D. are the **Housing
Navigators** but **it's not just for DSO-eligible people**."* Recorded, not swept.

### ⭐ THE WRFN WAYBACK `userContent/` DOCUMENT LAYER — enumerated, and it is real
`curl 'https://web.archive.org/cdx/search/cdx?url=wrfn.info/userContent*&output=text&collapse=urlkey&limit=4000&fl=timestamp,original,statuscode,mimetype'`
→ **200. 455 unique URLs. Complete (the 4,000 limit was never approached).**
- **By type: 258 `application/pdf`**, 112 png, 82 jpeg, 1 docx, 1 html, 1 webp.
- **Date span 2018 → 2025**, by capture year: 2018 (11) · 2019 (11) · 2020 (44) · 2021 (80) · **2022 (130)** ·
  2023 (66) · **2024 (109)** · **2025 (4)**.
- ⚠⚠ **CURRENCY, STATED PLAINLY: these are ARCHIVED captures. An archived PDF is NOT currency evidence, and
  the collapse to 4 captures in 2025 means the layer is thinly covered at the recent end.** The *only*
  document below with first-party currency is the live housing list above (Feb 2026, fetched live today).
- **Shape of the corpus:** it is dominated by a monthly newsletter — **~55 distinct "Family Pulse" issues,
  Jun 2018 → Feb 2025** — plus ~40 "Event Posters", job postings, and advocacy letters. **Most of it is
  dated ephemera, not standing programmes**, which is the honest read and is why I pulled ten rather than
  sweeping all 258.
- **Ten pulled to disk and text-extracted** (`https://web.archive.org/web/<ts>id_/<url>`, all **200**):
  `WRFN List of Housing Resources.pdf` (2022-05-28) **OK, 7 pp** — the archival twin above ·
  `WWR-Community_Supports.pdf` (2022-08-10) **OK, 3 pp** · `Event Posters pdf/WRFN Resource List - ASD and
  Employment - May 2022.pdf` **OK, 3 pp** · `Accessible Services in the Region Of Waterloo session, Feb 4,
  2023.pdf` **OK, 1 p** · `Exploring Affordable Rental Options Feb 15 20.PDF` **OK** · `Blog/On the
  House.pdf` **OK** · `Assessing-Trans-Autistic-Support_GENIK.pdf` (2025-09-01, the most recent capture in
  the whole layer) **OK, 22 pp**.
  ⚠ **THREE FAILED, and the failure is a measurable Wayback trap worth recording:**
  `DSO_Housing_Forum_ROW_Housing_Services_and_CHAC_Presentation.pdf`, `waterloo_forum_2023.pdf` and
  `_Family Pulse Final February 2025` each returned **exactly 1,048,576 bytes** — a clean 1 MiB — and
  `pypdf` then raised `PdfStreamError: Stream has ended unexpectedly` while `file` still reported a valid
  page count. ⚑ **Wayback `id_` truncates at 1 MiB and the truncated file still parses as a PDF header.
  `file` saying "23 pages" is not evidence the download completed — check for the exact 1048576.**
  The DSO Housing Forum deck is the one worth re-pulling with a Range-request retry; **left OPEN.**

---

## ITEM 2 — the `forms.*` hosts: mapped at DNS level for all eight. **The task's "NEVER EXPLORED" premise is refuted.**
`grep -rhoi 'forms\.[a-z0-9]*\.ca' notes/w1_pool/waterloo/findings/` → the pool **already names all eight**
(`form.woolwich.ca` ×8, `forms.waterloo.ca` ×7, `forms.regionofwaterloo.ca` ×7, `forms.wilmot.ca` ×6,
`forms.woolwich.ca` ×4, `forms.wellesley.ca` ×4, `forms.northdumfries.ca` ×1, `forms.kitchener.ca` ×1,
`forms.cambridge.ca` ×1), and `01_municipal.md` line 429 already worked
`forms.wilmot.ca/Finance/Grant-Funding-Programs/Financial-Assistance-Application-2026`. **I did not re-do it.**
What I add is the **infrastructure map**, which nothing in the pool has:

| host | DNS | root request | note |
|---|---|---|---|
| `forms.regionofwaterloo.ca` | `digital-fd-ca-lgcy-001-….azurefd.net` → 150.171.110.22 | **301 → `http://www.regionofwaterloo.ca/`** | eSolutions "legacy" front door |
| `forms.waterloo.ca` | same front door → 150.171.110.17 | **301 → `http://www.waterloo.ca/`** | |
| `forms.woolwich.ca` | `fdep-ca-p-govstack-001-….azurefd.net` → 150.171.109.69 | **308 → `https://form.woolwich.ca/`** | ⚑ **redirects to the SINGULAR host** |
| `forms.wilmot.ca` | `forms-001-ca.govstack.com` → **20.116.156.90** | **301 → `https://www.wilmot.ca/`** | |
| `forms.wellesley.ca` | `forms-001-ca.govstack.com` → **20.116.156.90** | **301 → `http://www.wellesley.ca`** | |
| `forms.northdumfries.ca` | `forms-001-ca.govstack.com` → **20.116.156.90** | **301 → `http://www.northdumfries.ca/`** | |
| **`forms.kitchener.ca`** | **NXDOMAIN — no DNS record at all** | `curl 000` | **does not exist** |
| **`forms.cambridge.ca`** | **NXDOMAIN — no DNS record at all** | `curl 000` | **does not exist** |

⚠⚠ **THE TRAP, MEASURED HERE: every resolving `forms.*` host returns a clean `200` at `/` — and the body is
the MAIN SITE HOMEPAGE, not a form index.** `forms.wellesley.ca/` → 200, 77,196 bytes, and every byte of it
is `www.wellesley.ca`. An agent recording "forms.wellesley.ca → 200, 77 KB" has recorded nothing. **This is
the brief's "a 200 is verified by its body" rule in its most seductive form, because the body is a real,
rich, correct municipal page — just not the one requested.**
- **There is no form index and no REST endpoint.** `forms.regionofwaterloo.ca/sitemap.xml` → **404**;
  `forms.regionofwaterloo.ca/Waste-Management` (the parent of a known-good child) → **404**;
  `form.woolwich.ca/sitemap.xml` → **404**. **Form URLs are only reachable by being linked from the main
  site.** The route in is `grep -o 'https://forms\.[a-z.]*\.ca/[^"]*'` over the main-site HTML.
- **Three lower tiers share ONE GovStack forms server** (20.116.156.90), so a form-slug convention learned on
  Wilmot should be tried verbatim on Wellesley and North Dumfries.
- **`forms.*` URLs appear in ZERO of the eight sitemaps** (6,431 `<loc>` entries swept). Confirms the premise
  even though the hosts themselves were already known.

### ⭐ A HIDDEN "I want to…" MEGA-MENU on the Region's site — not in the 1,249-URL sitemap
Rendered into every Region page's DOM but not linked as a page. Its **Apply** list is a ready-made
disability-gated inventory: *"Affordable Transit Program · Child Care Subsidy · Community Housing ·
**Medical Waste Exemption Program** · **MobilityPLUS** · Ontario Works · **Supports for Children with Special
Needs** · Water Softener Plumbing Rebate Program."* Its **Find** list adds *"Emergency Shelters and
Transitional Housing · **Warming, Cooling and Clean Air Spaces**."*
- **Assisted Waste / Medical Exemption** — `forms.regionofwaterloo.ca/Waste-Management/Assisted-Waste-and-Medical-Exemption`
  **LOADED-OK (200, 101,471 b)**. Gate text verbatim: *"This form is for Waterloo Region residents applying
  for or renewing the **Medical Exemption Program and/or the Assisted Waste Collection Service**. If you are
  a new applicant, please have your **medical confirmation** ready. **This is required to complete your
  application. Returning applicants do not need to provide a new medical confirmation.**"* Municipality
  selector lists all seven lower tiers. ⚑ **The "returning applicants do not need a new medical confirmation"
  rule is a real annual-renewal fact and I did not find it in the pool.**
  **Already covered:** yes — `03_cmsm.md` carries the programme; `data/programs.csv` has 2 hits on
  "Assisted Waste" / 1 on "Medical Exemption" (other areas). **Not re-authored; the renewal rule is offered
  to whoever owns that row.**

---

## ITEM 3 — the GovStack accordion layer: 20 pages across the four TOWNSHIPS + the Region, fully expanded
Method: `curl --compressed` then strip **all** tags regardless of visibility, then subtract any line
appearing in >45% of the 20 pages (the nav/footer chrome). **GovStack accordions are server-rendered — the
collapsed content IS in the delivered HTML**, so no clicking was needed; what defeats a naive agent is the
*text extractor*, not the transport. Accordion-element counts found: North Dumfries taxes **29**,
Woolwich water-billing **19**, Woolwich snow **14**, Wilmot rec programmes **11**, and so on; four pages had
**0** accordions despite "assistance" titles.

**⚠ HONEST RESULT: `01_municipal.md` and its two sub-agents had already worked this layer, and worked it
well.** I re-derived and can confirm — not claim as new — Wilmot's Financial Assistance Program income table
(`01_municipal.md` line 19 already carries every band: 1 person under $22,175 … 6+ under $52,049) and the
**$2,500-per-annum township-wide cap** (line 20). Woolwich's **Adult Accessing Recreation** (adults only,
via Woolwich Community Services, 5 Memorial Ave Elmira, **519-669-5139**, *"call to book a confidential
assessment"*) and the **PAL card** are likewise already in `01_municipal.md`. **I am reporting a confirmed
overlap rather than re-authoring, and the accordion layer for these four townships should be treated as
CLOSED, not as an open seam.**

### The one thing the accordion sweep did surface that is genuinely a provenance finding
**Kiwanis Transit's full eligibility list is inside a collapsed accordion on the Township of Wellesley's
*Accessibility* page — filed under `council-and-administration/`, i.e. nowhere near transit.** Verbatim:
> *"**Kiwanis Transit** provides **specialized transit services** for residents who can answer **yes to one
> of the following**: 65 years of age or older (proof of age required) · **Canadian National Institute for
> the Blind registrant (proof of registration required)** · **Physically disabled** · **Developmentally
> disabled** · **Have a temporary disability that affects mobility**."*
- ⚑ **Why this matters beyond the text:** `07_browser.md` records that **Wellesley has no GRT service at
  all**. So this accordion, on a page about AODA compliance, holds the *only* transit eligibility rule for
  an entire township. **A "no municipal transit in Wellesley" absence written from the transit pages would
  be wrong, and it would be wrong in the exact way the brief warns about.**
- **Already carried?** In the pool **yes** — `01_municipal.md`, `02_211index.md`, `04_provlocal_subA_adp_odsp.md`
  and `05_news.md` all name Kiwanis Transit. In `data/`: `grep -ic 'Kiwanis' data/local_resources.csv
  data/programs.csv` → **0/0. NEW to the repo.** Offered to the owner of that row as a second, independent,
  municipal-first-party source for the eligibility list, with a **URL a verifier will not guess**:
  `https://www.wellesley.ca/council-and-administration/accessibility/` — **LOADED-OK (200, 76,802 b)**.
- ⚠ Note the age gate reads *"65 or older"* **OR** a disability test — so it is **not** a 65+-only service and
  stays in the 0–65 population.

### Verified empty (recorded so nobody re-sweeps them)
- **`wellesley.ca/recreation-parks-and-leisure/help-corner/`** — **LOADED-OK (200, 56,757 b), 0 accordions.**
  Its entire content is a phone number and: *"**More step by step instructions coming soon!**"* ⚑ **The
  brief's "coming soon" trap, live in Waterloo.** A promising URL with nothing behind it.
- **`wellesley.ca/home-property-and-roads/grants-and-special-assistance/`** — 0 accordions. Contains
  **Wellesley's only property-tax disability route, and it is a pure hand-off, quoted:** *"**Property Tax
  Assistance** — Links for special property tax assistance programs: **Tax relief for low income seniors
  and/or disabled persons from the Regional tax relief program** · MPAC assessment procedures for senior or
  disabled property tax relief in Ontario."* **Wellesley runs no tax-relief programme of its own; it routes
  to the Region's.** That is a *universal-service-is-not-an-absence* finding, at the grain of Wellesley's own
  published grants page.
- **`woolwich.ca/apply-register/grants-and-special-assistance/`** — 0 accordions. Eight grant streams; ⚠
  **the window is shut**: *"Annual Grants Application window is now closed"* / *"Starting on **July 1st to
  July 31st**."* Two are open to individuals — **Travel Assistance Grant** (*"individuals or sports teams…
  provincial, national or international competitions"*) and **Grants-in-Kind** (*"help offset the cost of any
  fees or charges that may be levied by the Township for the use of facilities"*) — **neither disability-gated**,
  so routing knowledge, not rows. Already in `01_municipal.md`. **EDIB Grant** likewise not disability-gated.

---

## ⭐⭐ ITEM 4 — WELLESLEY HOSPICE: **SETTLED.** It is **"Woolwich and Wellesley Hospice"**, it is LIVE in WCHC's own site today, and it currently has NO SCHEDULED DATES.

`06_snowball.md` left this **"UNSETTLED, leaning stale"** on the grounds that *"WCHC's own site does not
mention a hospice anywhere I could reach — not in the 58-page `page-sitemap.xml`…"*. **That absence was
correctly reasoned and is now refuted, and the reason is structural.**

### Why the sitemap leg missed it — a reusable finding
**WCHC's `sitemap_index.xml` has EIGHT sitemaps** — `post-`, `page-`, `product-`, `category-`,
`wpa-stats-type-`, `product_cat-`, `media_category-`, `author-`. **There is no `event-` or `event-type-`
sitemap at all.** The hospice is a **WordPress custom taxonomy term** (`event-type`), and **that entire
taxonomy is absent from every sitemap Yoast publishes on this site.** Enumerating `page-sitemap.xml` — even
perfectly — could never have reached it.
⚑ **Rule: on a WordPress site, read `sitemap_index.xml` and check which post types and taxonomies are
MISSING from it. The custom-post-type layer is this CMS's equivalent of the Drupal `/media/<N>/download`
document layer the brief already names.**

### What settles it (first-party, live, today)
- ⭐ **`https://wchc.on.ca/event-type/woolwich-and-wellesley-hospice/` — LOADED-OK, 200, 13,431 bytes,
  fetched 2026-08-21.** Page `<title>`: **"Woolwich and Wellesley Hospice Archives - Woolwich Community
  Health Centre."** Heading: *"Event Categories: **Woolwich and Wellesley Hospice**."*
- **It is a CURRENT, selectable category in WCHC's live events filter**, listed alongside evidently-running
  programmes (Community Diabetes Program, Community Airway Clinics, Ontario Seniors Dental Care, Wellesley
  Youth Council, Mindful Way through Stress Anxiety and Depression, HUGS, Gesundheit Für Kinder…). **It has
  not been deleted from the taxonomy.**
- ⚠⚠ **AND THE PROGRAMME HAS NO NEXT DATE. Verbatim, from that live page:**
  > *"**We have not set the next date for this program. Please check back in the coming weeks for future
  > program dates.**"*
- **Corroborating history, Wayback CDX on `wchc.on.ca*` (6,000 rows enumerated):**
  `/event-type/woolwich-and-wellesley-hospice/` **200** at `20220706080946` and again `20240210210110`;
  `/events/hospice-101/` **200** at `20240203205657`; `/events/managing-grief/` **200** at `20211208225605`;
  `/events/navigating-holiday-stress-grief/` **200** at `20231205092551`;
  `/community-programs/healthy-aging/healthy-aging_woolwich-wellesley-hospice-brochure/` **301** at `20240210210128`.
- **Live re-probe of the two content URLs: `/events/hospice-101/` → 404. The brochure page → 404.**
  Per the brief a 404 after a rebuild means "moved", not "ended" — and here the taxonomy term itself is
  still 200, which is the stronger signal.

### The disposition, stated at its grain
**Not stale, not dead, and NOT currently scheduled.** The body exists, WCHC still owns the category, and the
last dated public activity reachable first-party is the **Feb 2024** capture of `hospice-101`. **This is a
dormant/unscheduled programme, not a defunct one.**
- ⚠ **A row must NOT be written as an available service.** If it ships at all it ships as *"a WCHC programme
  that is currently between sessions — no dates set as of Aug 2026; call 519-664-3794."*
- ⚠ **The CHPCA directory record is now demonstrably behind the first-party site** — it lists the programme
  at *"10 Parkside Drive, St. Jacobs · (519) 664-3794"* with no indication that it is unscheduled. **Textbook
  "registry STRONG for existence, WEAK for currency."** Both sides quoted: CHPCA says *"Wellesley Hospice /
  Woolwich Community Health Centre… Age groups served: Adults"*; WCHC's own live page says *"We have not set
  the next date for this program."*
- **Also corrected: the NAME.** CHPCA and the pool both call it **"Wellesley Hospice."** WCHC calls it
  **"Woolwich and Wellesley Hospice"** — a two-township programme, not a Wellesley one. **Searching the
  pool's name is why it looked absent.**
- **What I did NOT do:** phone 519-664-3794. **Liveness of the *current session* still needs the call**, but
  existence and catchment no longer do.
- **Already carried?** `grep -ic 'hospice' / 'Woolwich Community Health' data/…` — see hunt record.

### ⚠ A side finding on WCHC — a FIFTH site the pool does not have
`06_snowball.md` quotes WCHC's partnerships page as *"one or more of our **three sites**"* and describes
*"one organisation with **four sites**."* **The live footer on every WCHC page today lists FOUR addresses and
one of them is new to the pool:**
> *"**WCHC – New Hamburg Site · 145 Peel Street, New Hamburg, ON N3A 1E7 · (Temporary Location)**"* ·
> WCHC – Linwood Site, 3777 Manser Road · WCHC – Wellesley Site, 1401 Queen's Bush Rd, **519-656-9025** ·
> WCHC – St. Jacobs Site, 10 Parkside Drive, **519-664-3794**.
**New Hamburg is in WILMOT township** — so WCHC's footprint reaches a fourth municipality, and the pool's
Woolwich/Wellesley framing understates it. Flagged, **not asserted as a correction to a shipped row**
(nothing is shipped): the site nav still lists only three sites while the footer lists four, so the two
first-party surfaces disagree with each other and a verifier should ask which is current.
Footer also dates the site: *"**© 2026** Woolwich Community Health Centre"* and *"funding for this website
has been provided in part by **Ontario Health West**."*

---

## ITEM 5 — no new disability-gated MUNICIPAL programme. Stated as a negative, with the grain.
Across 6,431 sitemap URLs (8 hosts), 20 fully-expanded accordion pages, and the `forms.*` layer, **every
disability-gated municipal programme I reached was already in the pool** (PAL card, Leisure Access, Every
Kid Counts, Textnet, Life Made Accessible, Inclusion Support, Wilmot Financial Assistance, Woolwich Adult
Accessing Recreation, Cambridge Snow Removal Assistance, Kiwanis Transit, MobilityPLUS, Assisted Waste /
Medical Exemption, GRAAC). **Grain: the eight municipal web properties' own published pages, expanded
accordions included, on 2026-08-21.** ⚠ This is **not** an absence claim about the municipalities — it is a
claim that *this modality is converged against the pool*, which is the useful thing to report.

---

# ⭐⭐ ADDENDUM — the two "truncated" decks are LIVE on wrfn.info and are now READ IN FULL
Listed as OPEN in my first save; **closed on a second pass.** The browser same-origin route works for these
too, and it proves the Wayback finding was an artifact:
- `DSO_Housing_Forum_ROW_Housing_Services_and_CHAC_Presentation.pdf` → **live 200, `application/pdf`,
  2,073,846 bytes**, 23 pages, 10,564 chars extracted.
- `Waterloo Forum Presentation - 2023.pdf` → **live 200, 1,373,187 bytes**, 20 pages, 4,787 chars.
⚠ **Wayback served 1,048,576 bytes for BOTH. Confirmed: the truncation was Wayback's, not the documents'.**
⚑ **And note the currency upgrade this produces: these are not archival documents at all — they are
CURRENTLY PUBLISHED on wrfn.info today.** An agent that had only the Wayback copy would have (a) failed to
read them and (b) mis-labelled them archival.

## ⭐⭐ Region of Waterloo — Community Housing Access Centre (CHAC): the waitlist numbers, which the pool does not have
- **What it is:** The Region's single shared waitlist for all community (subsidised) housing in Waterloo Region.
- **Who runs it:** Region of Waterloo, Housing Services (regional tier).
- **Which municipalities:** all seven lower tiers.
- **Source:** *"Housing Services & Community Housing Access Centre"*, a Region of Waterloo deck published on
  wrfn.info. **LOADED-OK (live, 200, 2,073,846 b).**
- ⚠⚠ **THE NUMBER A FAMILY NEEDS, verbatim from slide 18 — "Minimum wait times by unit size":**
  > **1 Bedroom Non-Senior: 8 years · Senior-Only: 6 years · 2–3 Bedroom: 5 years · 4–5 Bedroom: 8 years**
  ⚑ **A single disabled adult needs a 1-bedroom non-senior unit — the LONGEST wait on the board, tied at
  8 years.** Any answer that says "apply for community housing" without this number is materially misleading.
  `grep` for these figures across the pool: **absent.** `grep -ic 'CHAC' data/*` → **0/0.**
- **Scale (slide 19, "2022 Statistics"):** *"**8,000** Active on the Waitlist · **2,500** New Applications
  Annually · **16%** Application Volume Increase."*
- ⚠⚠ **THE ONE-OFFER POLICY — a trap that costs a family its place in the queue, and it is in NO pool file
  (`grep -ril 'one offer' notes/…` → 0):**
  > *"**Effective July 1, 2020** · Applicants are given **first available unit** from building selections
  > chosen · **Refusal of a valid offer results in: Loss of application date. Loss of subsidy for current
  > tenants in subsidized housing** (only applies if overhoused) · Below Average Market Rent units are not included."*
- **Eligibility (slide 11), quoted — and the age gate is disability-relevant:**
  > *"At least one household member must be **16 years of age or older (able to live independently with or
  > without supports)**"* · all members citizens/PR/refugees or applied · no enforceable removal order ·
  > *"No member of the household has outstanding arrears for rent or damage to any publicly funded housing
  > program"* · no misrepresentation-of-income conviction · *"**If any property (suitable for year round
  > living) is owned, applicants must agree to sell it within 6 months of being housed**."*
  ⚑ **"16+ able to live independently *with or without supports*" explicitly admits a supported applicant** —
  that phrase is the disability hook and it is easy to miss.
- ⚠ **A 30-day cliff (slide 12):** *"Applicant does not respond within 30 days. **Application is cancelled**."*
  And on staying active: *"**Report changes within 30 days** to maintain eligibility."*
- **The five community-housing types, with two screening rules a family would not expect (slide 9):**
  Waterloo Region Housing (*"around **2,591 RGI units**"*) · Non-Profit · **Co-Operative** — ⚠ *"**Applicants
  can be refused housing if not likely to participate**"* · **Rent Supplement** (*"around **900+ units**"*) —
  ⚠ *"**Landlords have the right to screen for suitability**"* · **Below Average Market Rent (BAMR)** —
  private landlords, fixed rents. ⚑ **This is the vocabulary the WRFN housing list uses ("Kitchener BAMR
  list") without ever defining it. The two documents interlock.**
- **How to apply (slide 15):** online (*"fastest processing time"*) · **housingapplication@regionofwaterloo.ca**
  · in person at **150 Main St, Cambridge · 235 King St E, Kitchener · 99 Regina St S, Waterloo**
  (*"Can use computers on site… Option to receive assistance with completing forms"*) · fax **519-893-8648**.
- **Documents required (slide 14):** proof of status + age (⚠ *"**No health cards**"*), Notice of Assessment,
  proof of custody, **medical forms**, *"Additional Bedroom requests"*. ⚠ Assets *"**Not currently taken into
  account, but changing around July 2023**"* — a dated forward change; **verify what the asset rule is now.**
- ⚠ **CHAC IS NOT EMERGENCY HOUSING (slide 20), and it names the alternatives:**
  *"**CHAC ≠ Emergency Housing**"* → First Connect *"Support individuals 18+"*; **Here 24/7 1-844-437-3247**;
  Reception House 519-743-2113 (Government Assisted Refugees); shelters *"Cambridge Shelter/Bridges · Working
  Centre/King Street · SHIP · YWCA · HOF · oneRoof."*
  ⚠⚠ **A TYPO IN THE SOURCE, flagged with both sides:** the deck prints First Connect as **"529-624-9133"**.
  **529 is not a valid area code.** `07_browser_sub_registry.md` records First Connect as
  **"519-624-9133"** from Thresholds' live site. **The deck is wrong; do not lift that number from it.**
- **Currency:** **MEDIUM, and dated by content, not by metadata.** *"2022 Statistics"*, *"changing around
  July 2023"*, first archived 2023-10-05 → **the deck is a 2023 artifact still published in 2026.** The
  wait times and the 8,000 figure must be re-verified against the Region before shipping. **Structural facts
  (one-offer policy, eligibility, 30-day rule, the five housing types) are far more durable than the numbers.**
- **Confidence:** **high** that a Region of Waterloo deck says this; **medium** that the 2022/2023 numbers hold.
- **Already carried?** `Community Housing Access Centre` **0/0** · `CHAC` **0/0** · `Waterloo Region Housing`
  **0/0** · `BAMR` / `Below Average Market Rent` **0/0** · `First Connect` **0/0**. **All NEW to `data/`.**
- **Region's own scale claim (slides 5, 7, 21):** *"Building Better Futures: create **2,500 new affordable
  homes in 5 years (2021-2026)**"*, *"**1,825 are currently in development or occupied**"*; *"Administer over
  **2,800 housing units** owned + operated by the Region."* Current redevelopments named: **416 Kingscourt
  (73 net new) · 82 Wilson – Senior only (32) · 581-595 Langs (98) · "Coming Soon!" (TBD)**.

## ⭐ MCCSS — APSW & DSO Housing Navigator Expansion Project (Central West / Waterloo Region)
From *"Waterloo Forum Presentation - 2023.pdf"* (**live 200, 1,373,187 b**), presented by **Christina Hall,
DSOCWR Housing Navigator** — the same person the Feb 2026 WRFN housing list names. **Two independent sources,
three years apart, agree on the role and the person.**
- **What it is:** An MCCSS-funded expansion pairing a **DSO Housing Navigator** with an **Adult Protective
  Service Worker (APSW)** to move adults with developmental disabilities toward independent living.
- **Purpose (quoted):** *"The Ontario government (Ministry of Children, Community and Social Services -
  MCCSS) is investing in support for individuals with developmental disabilities who wish to live more
  independently in the community."*
- ⚠⚠ **ELIGIBILITY — AND IT GATES ON THE *CAREGIVER'S* AGE, which is the most unusual rule I found all run:**
  > *"Adults with developmental disabilities who have **lower support needs** (based on their **Supports
  > Intensity Scale**), who are **living with a caregiver(s) (55 years+)** and on the Developmental Services
  > Ontario (DSO) Supported housing registry and want to live more independently in the community."*
  ⚑ **Four simultaneous gates, and the family cannot self-assess two of them.** Note the direction: the
  *care receiver* is in our 18–65 band while the *caregiver* must be 55+. **A programme keyed to the ageing
  of the parent — exactly the "what happens when I'm gone" case — and its own page never says so plainly.**
  ⚠ Also note *"lower support needs"* is an **exclusion** for anyone with high SIS scores.
- **What the Navigator does (quoted):** *"Help people with a developmental disability and their families
  and/or caregivers navigate the DSO housing toolkit · Provide information about housing options · **Host
  webinars and a workshop series** to support the creation of housing and support plans · Provide
  opportunities to meet others… who may be looking for partners · Advocate for the housing needs of people
  with a developmental disability."*
- **What the APSW does (quoted):** *"Looking for housing, **but do not provide housing** · Informal
  budgeting, money management… · Linking with medical and dental services · Linking with legal services,
  parenting support, advocacy regarding child protection services · Linking with mental health professionals
  · Developing supports with family/friends and community and supportive counselling · Finding social,
  recreational, and skill building activities."*
- **Contact:** Christina Hall, **1-888-941-1121**, **c.hall@sunbeamcommunity.ca** (from the Feb 2026 WRFN
  list); `www.dsontario.ca/find-your-dso`.
- **Already carried?** `Housing Navigator Expansion` **0/0** · `Supportive Housing Registry` **0/0** ·
  `Supports Intensity Scale` **0/1**. `Adult Protective Service` **3/6** and `APSW` **5/4** — **carried, but
  for other areas; the Waterloo/Central-West delivery and this housing-expansion pairing are new.**
- **Confidence:** **medium-high** — a named provincial programme presented by its named local worker, but
  the deck is 2023 and I have no 2026 first-party page for the *Expansion Project* specifically.

## ⭐ Waterloo Region MCCSS Supportive Housing Registry — the actual queue, by municipality
Same deck, slide 7, *"** all number are approximate and taken in **May 2023**"*:
| | Group Living | SIL | Family Home |
|---|---|---|---|
| **Total** | **333** | **328** | **51** |
| Kitchener | 155 | 154 | 27 |
| Cambridge | 66 | 85 | 10 |
| Waterloo | 56 | 59 | 11 |
| other | 56 | 30 | 3 |
⚑ **712 people waiting for MCCSS-funded supportive housing in Waterloo Region as of May 2023**, and the
Region-run CHAC list is a *separate* 8,000-person queue. **A family is often on both and is rarely told
they are different systems.** This table is not in the pool (`Supportive Housing Registry` → 0 files) and
not in `data/`. ⚠ **Dated May 2023 and explicitly "approximate" — a lead-grade number, not a shippable one.**
