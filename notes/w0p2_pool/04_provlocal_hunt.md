# Toronto retro sweep — finder 04-provlocal — HUNT RECORD
# SAVE 1 (partial, kept updated). Written 2026-08-18.

## Method
Worked down the provincial programme list from the task and resolved each to its Toronto
delivery body plus the source that designates it. WebFetch/WebSearch only — no browser (shared
pane contention). "Ontario" appended to every web search.

## Interruption / budget notes — READ THESE
1. **The run was interrupted by a host sleep** mid-write. Output files were re-saved
   immediately on resume. **Both sub-agents survived and completed after the resume** — see
   the Sub-agents section below. An earlier save of this file said they had been killed; that
   was written before their completion notifications arrived and is superseded.
2. **The session's WebSearch budget was exhausted (200/200) partway through**, shared with the
   other finders running in parallel. Everything after that point was WebFetch-only against
   URLs already surfaced or guessed. This is the binding constraint on the unresolved items,
   not a judgement that they don't exist.

## Queries run (all with "Ontario" appended) and what they returned
| # | Query | Result |
|---|---|---|
| 1 | Ontario Autism Program Toronto foundational family services provider list | AccessOAP providers page; Surrey Place, Strides Toronto, Toronto Autism Services → led to the Network |
| 2 | Employment Ontario Service System Manager Toronto Employment Services Transformation | **WCG Services = Toronto SSM**; 15 catchment areas; live 1 Mar 2025 |
| 3 | ontario.ca list of orgs providing OAP entry to school / caregiver-mediated early years Toronto | surfaced "Toronto Autism Services Network… seven agencies" |
| 4 | Ontario Health atHome Toronto branch home and community care catchment | Toronto Central + find-my-hccss |
| 5 | ODSP Toronto local offices addresses list | officelocator.mcss.gov.on.ca (TLS-blocked); Golden Mile, Yorkgate, Parkdale, Toronto West |
| 6 | Toronto children's treatment centre SmartStart Hub Surrey Place child and youth access point | **Surrey Place = Toronto SmartStart Hub** |
| 7 | Toronto Preschool Speech and Language lead agency / Infant Hearing / Blind-Low Vision | **Surrey Place = lead agency for all three, from 1 Apr 2022, taking over from Toronto Public Health** |
| 8 | ADP authorizer list Ontario find an authorizer Toronto | ontario.ca ADP pages, centralhealthline ADP-Authorizers-for-Mobility listing, assistivedevicesprogram.ca (unofficial). **No official authorizer list located.** |
| 9 | The Access Point Toronto coordinated access supportive housing | **The Access Point** — strong find |
| 10 | "Early Abilities" Surrey Place preschool speech language infant hearing blind low vision referral | confirmed the TPH→Surrey Place transfer; 1-833-575-KIDS |
| 11 | child and youth mental health lead agency Toronto MCCSS designated | **Strides Toronto = CYMH lead agency since 2015**, 23 Core Service Providers + 5 Indigenous agencies |
| 12 | Passport program Toronto agency Family Service Toronto how to apply | FST; **PassportONE is province-wide, not Toronto**; passportfunding.ca agency page |
| 13 | DSO Toronto Region operated by host agency Surrey Place | **DSO Toronto Region administered by Surrey Place** |
| 14 | Special Services at Home Toronto regional office MCCSS | **375 University Ave 5th Fl** regional office |
| 15 | Toronto Renovates homeowners program accessibility modifications Ontario Renovates | programme description + first hint of discontinuation |
| 16 | data.ontario.ca dataset developmental services agencies funded transfer payment recipients | MCCSS Service Objectives doc; transfer-payment datasets (see OPEN DATA below) |
| 17 | "Toronto Renovates" discontinued no longer accepting applications provincial funding | **explicit discontinuation wording, attributed to the toronto.ca 311 KB article** |
| 18 | City of Toronto staff report "Toronto Renovates" discontinued housing secretariat legdocs (site:toronto.ca) | repeated the discontinuation wording; no staff report located |
| 19 | OAP Urgent Response Service Toronto region lead agency | **Surrey Place coordinates all Toronto URS requests** |
| 20 | South Asian Autism Awareness Centre SAAAC Toronto OAP | SAAAC entity + programme list |
| 21 | Surrey Place OPSEU strike May 2026 services affected | **strike began 25 May 2026, ~350 workers, 6–8 week URS delay** |
| 22 | 211central ODSP office Toronto Yorkgate Golden Mile Parkdale Metro Hall | led to the MCCSS agency profile → all 7 office records |
| 23 | ARCH / HALCO / IAVGO / Injured Workers specialty legal clinic Toronto | LAO specialty-clinic page + ARCH + HALCO |
| 24 | IAVGO / Injured Workers intake CPP disability WSIB | **BUDGET EXHAUSTED — search not performed** |

## URLs that blocked me, and how I got round them (or didn't)
| URL | Problem | Workaround |
|---|---|---|
| https://accessoap.ca/providers/ | TLS: "unable to verify the first certificate" | **SOLVED** via `https://r.jina.ai/https://accessoap.ca/providers/` |
| https://stridestorontoautismservices.ca/programs-services/ | same TLS error | **SOLVED** via r.jina.ai |
| http://www.officelocator.mcss.gov.on.ca/?q=toronto | same TLS error | **NOT SOLVED** — authoritative provincial OW/ODSP office locator. NEEDS BROWSER. Worked around by enumerating from 211 Central instead (which turned out better: it carries postal-code catchments the locator does not publish). |
| https://www.toronto.ca/home/…/article/?kb=kA06g000001cw0zCAA | JS-only Salesforce KB; both WebFetch and r.jina.ai returned generic sibling content | **NOT SOLVED** — the Toronto Renovates discontinuation sentence is visible only in search indexing. **NEEDS BROWSER — highest priority.** |
| https://www.surreyplace.ca/services/smartstart-hub/ | 404 | worked round via the `/programs/inquire/…/smartstart-hub` record |
| https://www.surreyplace.ca/services/early-abilities/ | 404 | worked round via the PSL programme pages |
| https://www.surreyplace.ca/surrey-place-to-lead-…-toronto-region/ | 404 (the designation announcement) | designation corroborated from live PSL pages + third-party dated posts |
| https://iavgo.org/ | **DNS ENOTFOUND** — domain does not resolve | NOT SOLVED. NEEDS BROWSER / current domain unknown. |
| https://www.disabilityresources.ca/…/toronto-renovates-homeowners-program | 404 | n/a |
| https://211central.ca/results/?searchTerm=…&searchLocation=Toronto | returns "No Resources Found" for a URL-constructed query — the search UI is JS-driven and does **not** accept `searchTerm` as a GET param | worked round by using the **agency profile** page `/record/<id>/agency/`, which enumerates every site. **Recorded here as a trap: a zero-result 211 Central URL query is a tooling artefact, not an absence.** |

## The 211 Central record-ID pattern (reusable for other areas)
211 Central publishes two records per office: `/record/<n>/site/` (thin stub — address only) and
`/record/<n+2>/` (the service record, carrying phone, TTY, hours, **postal codes served** and a
last-updated date). The agency profile lists only the `/site/` URLs. **Add 2 to get the useful
record.** Verified on all seven ODSP offices. This is how the complete Toronto ODSP routing
table was recovered.

## Cap check (the 145-record CIOC ceiling)
No keyword search I ran returned 145 or any suspiciously round ceiling. The 211 Central work
was done by agency-profile enumeration rather than keyword search, so the cap did not apply.
**No absence in this file is asserted off a capped or keyword-only query.**

## OPEN DATA / MINISTRY FUNDED-AGENCY LISTS — what I found and what I could not
This is the highest-value class for this modality, so the negative results matter.
- **MCCSS Service Objectives (2026–2027), "Children and Community Supports"** —
  https://www.ontario.ca/document/2026-2027-mccss-service-objectives-children-community-supports/69 — LOADED-OK.
  A 98-page ministry manual, one page per funded service line. **It defines each service and
  states that "URS lead organizations in each MCCSS-defined region are accountable to the
  ministry" — but it does NOT name transfer-payment recipients or break down by region.**
  Useful as the authoritative definition of what each provincial service line *is*; useless for
  resolving who delivers it locally. Sibling pages /12 and /25 cover Developmental Services.
  A 2025–2026 edition exists at /document/2025-2026-mccss-service-objectives-community-services/.
- **data.ontario.ca "Transfer payment data set"** — https://data.ontario.ca/en/dataset/transfer-payment-data-set — LOADED-OK but **the data is NOT publicly available**: access restricted by the Ministry of Health under the Digital and Data Directive; no file formats, no download URLs; last validated 31 July 2018. Dead end.
- **data.ontario.ca "Transfer payment organization reporting"** — indexed; described as "under review for public availability." Not fetched (budget).
- **data.ontario.ca "Transfer payment agency major capital projects"** — indexed; capital funding only, not service designations. Low value for this modality.
- **open.canada.ca / data.ontario.ca "Autism service regions"** — https://open.canada.ca/data/en/dataset/595381fc-ea0b-40d5-91d0-13b94a7b2a22 — **LOADED-OK. This is the real thing, and it is the closest match in the sweep to the "lead-agency designation buried in a provincial open-data file" pattern.** It maps the ministry-defined autism service regions and, per the metadata, identifies **"a lead Transfer Payment Agency" responsible for coordinating services in each defined region and ensuring core services are implemented across providers.** Open Government Licence – Ontario. Caveats: it is a **vector GIS dataset on Ontario GeoHub**, not a table, and **download requires registration (name, organisation, email)** — so WebFetch cannot pull it and I did not register. The individual field/attribute names are not published on the metadata page. It is also MCYS-era, so the region definitions may predate AccessOAP.
  - GeoHub resource: https://geohub.lio.gov.on.ca/datasets/mcys-autism-service-region — **NOT FETCHED (registration wall)** → **NEEDS BROWSER + a decision on whether to register.** If pulled, it would settle the Toronto OAP region boundary and give a province-wide lead-agency-per-region table in one file — i.e. it would do for every other area what I did by hand for Toronto.
- **data2.ontario.ca "non-profit organization funding to children and youth services transfer payment agencies"** — https://data2.ontario.ca/dataset/data-on-non-profit-organization-funding-to-children-and-youth-services-transfer-payment-agencies — **403 Forbidden** on direct fetch **and through the r.jina.ai proxy** (the host refuses robots outright). NOT RESOLVED → NEEDS BROWSER.
- **data.ontario.ca "Employment Ontario (EO) service providers"** — LOADED-OK by sub-agent: *"This data is not available right now. We are reviewing the data to determine if it can be made open to the public"*, last validated **17 November 2016**. Sibling `third-party-employment-service-providers` XLSX last updated **8 April 2014**, pre-IES. **No current open EO provider dataset exists.**
- **Ontario Central Forms Repository** — https://forms.mgcs.gov.on.ca/en/dataset/?q=assistive+devices — 15 ADP forms including "Authorizer Agreement with the Assistive Devices Program" (014-0406-67). Confirms authorizers are individually registered under agreement, which is *why* no public authorizer roster exists in the way a vendor roster does.
- **NET ASSESSMENT:** the designation layer for Toronto was recovered almost entirely from the
  **designated bodies' own published lists** (Surrey Place's PSL provider list, the Toronto
  Autism Services Network membership, Strides' Core Service Provider list, passportfunding.ca's
  agency page, 211 Central's agency profile) rather than from provincial open data. **Ontario
  does not publish a machine-readable funded-agency register for these programmes.** The
  lead-agency's own partner page is the reliable artefact class — that is the transferable
  lesson for the next area.

## VERIFIED ABSENCES (with method)
1. **`home_accessibility_repair` — Toronto: the City programme has ENDED, not "not found."**
   Method: (a) the former programme URL now 404s/redirects to a successor page; (b) that
   successor page — LOADED-OK in full, no accordions, no JS-hidden content per the fetch —
   lists every homeowner financial support the City offers and contains **no** renovation or
   accessibility-modification programme; (c) the City's 311 KB article states the programme "has
   been discontinued and is not expected to be reactivated" due to insufficient provincial
   funding. Three independent signals. **Not fetch-only on a single page.** Still flagged
   NEEDS BROWSER for the 311 sentence because I could not load it directly.
2. **Passport — Toronto has exactly ONE agency, not more than one.**
   Method: passportfunding.ca's per-region agency page for DSO Toronto Region lists Family
   Service Toronto and nothing else. This is the funder's own register, not a search.
3. **ODSP — Toronto has exactly SEVEN offices; there is no separate "Toronto West" office.**
   Method: the MCCSS agency profile on 211 Central enumerates all sites; the seven Toronto
   offices' published postal-code lists **partition every Toronto FSA with no gap and no
   overlap**, including all of Etobicoke (M8/M9). A "Toronto West Office" appearing in a
   third-party directory is a stale alias. This is an enumeration, not a keyword search.
4. **No public ADP authorizer roster exists.** Method: ontario.ca's ADP tooling is a *vendor*
   finder, not an authorizer finder; the Central Forms Repository shows authorizers register
   individually by signed agreement (form 014-0406-67); the only aggregate authorizer lists are
   third-party (assistivedevicesprogram.ca, which itself states its data is "obtained using
   public data or volunteer basis"). **Partial** — a per-device-class Toronto authorizer list
   may still be recoverable from healthline directories; see UNRESOLVED.

## NOT IN SCOPE — tripped over, one line each
- Advocacy Centre for the Elderly (LAO specialty clinic): 60+/65+ only → outside V1's ≤65 bound.
- Home Energy Loan Program, Emergency Energy Fund, Toronto Hydro assistance: generic low-income energy, no disability hook.
- assistivedevicesprogram.ca and equipment vendors: private/commercial, and the brief asks for authorizers not vendors.
- endthewaitontario.com OAP provider directory: advocacy-run aggregator, not an authoritative designation source.

## UNRESOLVED — what a follow-up should pick up first
1. ~~WCG's Toronto provider list~~ — **RESOLVED** by sub-agent (eoworks.ca roster). Residual: the
   **"Disability" filter on https://eoworks.ca/jobseekers/locations/ is JS-only** and is the
   authoritative disability tagging. **NEEDS BROWSER — highest-value single browser action for the
   employment layer.** Also unresolved: whether each of the ~94 roster sites is currently open (no
   per-site currency evidence), and the names behind five roster addresses inferred as The Career
   Foundation. And **the ODSP-ES status question above remains genuinely open.**
2. ~~ADP authorizers by device class~~ — **RESOLVED structurally** (no public list exists; AAC is the
   one enumerable class). Residual gaps: the **"ADP designated centres" for high-technology visual
   aids** (implied by ontario.ca's visual-aids page, list never located — biggest remaining ADP gap);
   six device-class pages never fetched (diabetes, respiratory, home oxygen, enteral, garments/braces,
   prostheses); no Toronto seating-clinic register (gtarehabnetwork.ca/resources/seating-clinics 404s,
   though the GTA Rehab Network referral form is used by Bridgepoint so a directory likely exists at
   another path); westpark.org refused the connection.
3. ~~HBHC Toronto~~ — **RESOLVED**: Toronto Public Health. Residual: whether **Strides Toronto's
   "Babies Best Start / Healthy Babies Healthy Children"** is a second Toronto delivery agent —
   search-snippet only, one fetch would settle it.
4. ~~HVMP status~~ — **RESOLVED**: open but discretionary, need-prioritised, income-tested. Residual:
   **the current dollar maximums are unverified** (only source is a 2020 CIOC record giving
   $15,000/$15,000 — flagged do-not-publish). The March of Dimes FAQ PDF is the likely home for the
   current numbers and was never fetched.
5. **The internal Toronto boundaries between the four Ontario Health atHome branches.** The
   four-branch split is established; the dividing lines are not. find-my-hccss's postal-code
   lookup is JS-driven → NEEDS BROWSER.
6. **Whether the Surrey Place OPSEU strike is still ongoing as of 18 Aug 2026.** Material to
   every Surrey Place-fronted answer. https://www.surreyplace.ca/OPSEU-Strike → NEEDS BROWSER.
7. **The five SmartStart Hub drop-in locations** in Toronto.
8. **The postal-code map Surrey Place uses to route PSL referrals** to the seven agencies —
   published nowhere I could find; may only exist internally.
9. **IAVGO's current web domain** (iavgo.org does not resolve) and the Injured Workers Community
   Legal Clinic's own site, to settle whether either has a disability hook beyond WSIB.
10. **oapproviderlist.ca** — the province's voluntary OAP clinician directory (RBAs, SLPs, OTs),
    filterable by location. Never loaded; almost certainly JS. **NEEDS BROWSER** — this is the
    one artefact that would give a Toronto-filtered list of individual OAP practitioners.
11. **The two open-data files that would generalise this modality beyond Toronto:**
    (a) **MCYS Autism Service Region** on Ontario GeoHub — metadata confirms it names a **lead Transfer
    Payment Agency per region**, but download is behind a registration wall;
    (b) **data2.ontario.ca non-profit funding to children-and-youth TPAs** — **403 to both direct fetch
    and the r.jina.ai proxy.**
    Both need a browser. (a) is the higher prize: one file, every region's lead agency.

## NEEDS BROWSER — exact URLs, in priority order
1. https://www.toronto.ca/home/311-toronto-at-your-service/find-service-information/article/?kb=kA06g000001cw0zCAA — confirm the Toronto Renovates discontinuation sentence verbatim + date
2. https://www.surreyplace.ca/OPSEU-Strike — is the strike still on?
3. https://www.oapproviderlist.ca/ — filter to Toronto
4. http://www.officelocator.mcss.gov.on.ca/ — authoritative OW/ODSP office locator (TLS-blocked to WebFetch)
5. https://ontariohealthathome.ca/find-my-hccss/ — postal-code lookup, to draw the four Toronto branch boundaries
6. https://www.halco.org/contact — HALCO phone/intake
7. https://www.torontocentralhealthline.ca/ and https://www.centralhealthline.ca/listservices.aspx?id=11231 — ADP authorizer listings by device class
8. https://saaac.org/ — SAAAC contact, fees, intake

## Sub-agents (2 spawned, 1 level deep, both completed; neither spawned any of its own)

### 04-sub-employment — Toronto employment delivery agents
**Asked for:** WCG Toronto's contracted Employment Ontario provider list; evidence for/against the
claim that the old ODSP Employment Supports model is retired; Toronto employment agencies with
disability streams, with quoted eligibility prose not titles.
**Returned:** ~69 tool calls (1 ToolSearch, 5 WebSearch — 1 refused on budget, ~60 WebFetch, 2 Bash,
1 Write). Output file `04_sub_employment.md` (427 lines), read back in full by me.
**What it delivered:**
- **The published Toronto provider roster — found.** Not on wcgservices.com but on WCG's jobseeker
  brand site **eoworks.ca/about-us/service-providers/** (LOADED-OK): ~94–99 Toronto sites with street
  addresses, grouped TORONTO / PEEL / YORK / OTTAWA. Machine-readable handle
  `eoworks.ca/wp-sitemap-posts-s-provider-1.xml` (90 provider URLs).
- **Centralised IES intake** (1-888-353-8140 / ServiceCentre@eoworks.ca) for every provider.
- **A correction to my task premise** — see below. This is the most consequential thing either
  sub-agent produced.
- Eleven Toronto EO providers with disability specialisation, six of them absent from the inventory.
- Confirmed **no current open dataset** of EO providers exists: `data.ontario.ca/en/dataset/employment-ontario-eo-service-providers`
  LOADED-OK but says *"This data is not available right now. We are reviewing the data to determine if
  it can be made open to the public,"* last validated **17 November 2016**; the sibling
  `third-party-employment-service-providers` XLSX was last updated **8 April 2014** (pre-IES, useless).

### ⚠ PREMISE CORRECTION — "the old ODSP Employment Supports model is RETIRED"
My task carried this as an established prior-area finding and told me not to carry retired-model rows.
**The sub-agent could not evidence it and found contrary evidence.** The MCCSS ODSP-ES directives are
live and **last updated 10 March 2026**; directive 3.1 still describes the separate provider-choice
pathway verbatim; directive 1.1 contains no transition language; ontario.ca's ODSP page (30 June 2026)
does not say ODSP-ES ended; and live agency ODSP streams persist (ACCES, JVS Toronto). Only the weaker
structural statement is sourced (IES "combines employment services for social assistance clients with
other government employment services under Employment Ontario"). **Recommendation to the orchestrator:
do not encode "retired", and re-open whichever prior area's row asserted it.** Confidence medium-low;
the missing artefact is an MCCSS/MLITSD transition bulletin.

### 04-sub-adp-hbhc — ADP authorizers, HBHC, HVMP
**Asked for:** Toronto ADP authorizers by device class (authorizers, not vendors); the HBHC Toronto
delivery body; and the Ontario Home and Vehicle Modification Program's status for Toronto, with care
taken over whether it is actually accepting applications.
**Returned:** ~45 tool calls (1 ToolSearch, 4 Bash, 4 WebSearch, 36 WebFetch). Output file
`04_sub_adp_hbhc.md` (~420 lines), read back in full by me.
**What it delivered:**
- The **structural finding** that Ontario publishes no public ADP authorizer list — same "email
  adp@ontario.ca" instruction repeated across four device-class pages, all dated 2025–2026. That
  converts an apparent gap into a verified absence with a stated reason.
- A **trap caught**: the healthline "ADP Authorizers for Mobility – Toronto Central" page lists three
  *vendors*, not authorizers. Would have been ingested wrongly.
- The **one enumerable class** — communication aids — recovered from a province-published CEP PDF
  (Sept 2024), extracted locally with pypdf: six Toronto AAC clinics with verbatim mandates,
  one corroborated by a first-party page dated September 2025.
- **HBHC = Toronto Public Health**, with the Early Years Check-In as the developmental hook, and three
  independent dated sources (Oct 2025 / Feb 2026 / Apr 2026).
- **HVMP is income-tested and ontario.ca omits it** — the ontario.ca page is stale (21 Sept 2022) and
  carries neither the income bands nor the amounts. Status established as *open but discretionary,
  need-prioritised, with a 1 Apr–31 Oct seasonal window for outdoor ramps* — which is the honest framing
  and neither "open" nor "waitlisted". Dollar maximums explicitly flagged as unverified (only source is
  a 2020 record) with a do-not-publish warning.

**Both sub-agents independently hit the same session WebSearch ceiling (200/200)**, which is the single
biggest constraint on this whole sweep: three agents shared one budget, and roughly half of all fetches
after that point were URL-guessing (hence the 404 volume in all three hunt logs).

## Tool-call count and duration
**Mine: ~58 tool calls** — 24 WebSearch, ~24 WebFetch, 2 Agent spawns, 5 Bash (including local pypdf
extraction of a City of Toronto staff-report PDF), 3 file writes/edits.
**Sub-agents: ~69 + ~45 = ~114.**
**Total for this modality: ~172 tool calls.** Roughly 55 minutes wall-clock, interrupted once by a host
sleep.

## Local-tool notes worth reusing
- `pdftotext` is **not installed** on this machine; **`pypdf` is**. WebFetch returns City of Toronto
  legdocs PDFs as unparsed binary but **saves them to disk** and prints the path — extract locally:
  `python3 -c "import pypdf; ..."`. That is how the 2023 Employment Services Transformation staff report
  and the CEP AAC-clinic mandate PDF were both read. Any finder hitting a "corrupted PDF" message from
  WebFetch should do this rather than giving up.
