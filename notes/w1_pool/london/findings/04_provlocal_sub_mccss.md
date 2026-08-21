# 04_provlocal / SUB — MCCSS adult developmental services, respite, CNSC, DD crisis
# Area: City of London (single-tier) + County of Middlesex's eight lower-tier municipalities
# (Adelaide-Metcalfe, Lucan Biddulph, Middlesex Centre, Newbury, North Middlesex,
#  Southwest Middlesex, Strathroy-Caradoc, Thames Centre)
# Agent: Opus (claude-opus-5). No sub-agents spawned (forbidden by task).
STATUS: **COMPLETE** 2026-08-21. Written early per the brief and re-saved ~12 times as work proceeded.
30 candidates, 4 verified absences, 4 WebSearch calls used of ~35, did not run out of search.

⚠ **THE BRIEF'S PREMISE IS WRONG AND THAT IS THE HEADLINE.** I was told no MCCSS
transfer-payment-agency register is published, so this would be a SEED SET. **There is a
register.** `https://www.dsontario.ca/funded-services` publishes DSO's own list of
ministry-funded partner agencies **by region and by county**, revised **2026-03-23**, with a
sub-heading that reads literally `London– Middlesex:` and **19 agencies** under it. It is inside
collapsed accordions, which is presumably why it has read as absent — but the full text ships in
the HTML and `curl` enumerates it. **§1 below is an ENUMERATION of the MCCSS adult-DS provider
set for this area, not a seed set.** What it does NOT settle is which of the nine municipalities
each agency serves; that took the own-site leg, and the answers are non-uniform and often
narrower than the agency names imply.

**CANDIDATE INDEX (30)** — 1–5 VON Middlesex-Elgin (SSAH · Host Family Respite · Familyhome ·
Passport supports · Overnight/Weekend Respite) · 6 CSCN urgent line · 7 REACH OUT crisis line ·
8 Regional Support Associates (CNSC South West) · 9 Dual Diagnosis Justice Case Management ·
10 Enhanced Community Response · 11 Enhanced Specialized Services (In-Home/Safe Space/Treatment)
· 12 Complex Support Coordination · 13 Health Care Facilitation · 14 **Middlesex Community
Living** (Strathroy) · 15 **Crest Support Services** (Lucan) · 16 **Quad County Support
Services** (Wardsville) · 17 **Salvation Army London Village Respite** (the only county-wide
one) · 18 Community Living London Respite · 19 Hutton House "Day Break" · 20 **St. Joseph's
Parkwood Dual Diagnosis Program** · 21 **CPRI DDBAC** · 22 Kids Country Club (PTDCO) ·
23 Bluewater Respite · 24 Merrymount · 25 **VON Strathroy day programme + 3 overnight respite
beds** · 26 VON Dorchester day programme · 27 **Four Counties Health Services, Newbury** ·
28 Craigwiel Gardens (Ailsa Craig) · 29 Dale Brain Injury Services · 30 New Frontiers Support
Services. Plus 3 extension-not-new flags: **Karis** (London = its South District), **Goodwill
Ontario Great Lakes**, **Recreational Respite**.

## 1. Repo pre-check results (per candidate)
(filled in below)

## 2. Candidates
(follow)

## 3. Hunt record
(follows)

---
## REPO PRE-CHECK (done first, per the brief) — 2026-08-21
`grep -ic` over `/Users/michaelkovacs/Developer/Antonio/data/local_resources.csv` and
`/Users/michaelkovacs/Developer/Antonio/data/programs.csv`, then every hit read in context:

| Candidate | grep hits | What the hits actually are | New for London? |
|---|---|---|---|
| Hutton House | 0 | — | YES, new |
| Participation House | 6+2 | **Participation House Markham** + **Participation House Toronto** only. NOT the London & Area body. | YES, new (⚠ NAME-COLLISION RISK: three unrelated corporations share the "Participation House" name) |
| Community Living (any) | 49 | Hamilton/Toronto/Peel/Simcoe/York bodies + Community Living Ontario | Community Living **London** = 0 hits → new |
| L'Arche | 20 | **L'Arche Hamilton** (`loc_larche_hamilton`) only | L'Arche London = new |
| Christian Horizons / Karis | 6+1 | `loc_karis` — **Karis Disability Services (formerly Christian Horizons)**, carried with contact 3660 Hurontario/Toronto address and district scoped "**Halton-Peel, Hamilton-Niagara & Waterloo-Wellington**" (WEST DISTRICT) | ⚠ **DUPLICATE RISK — the org IS carried.** London is a different district; if Karis operates in London the correct action is to EXTEND the carried row's catchment, not author a new org. |
| March of Dimes | 20+28 | `loc_modc_employment` = **Hamilton** employment office; MODC also carried as the provincial administrator of the Ontario Assistive Devices/HCRP | ⚠ same: org carried, London office would be a new SITE not a new ORG |
| Cheshire | 1+1 | **False positive** — a Hamilton note that names "Cheshire Independent Living Services" only to REJECT it as an unevidenced alias of Thrive Group | Cheshire (London) = new |
| Dale Brain Injury Services | 0 | — | YES, new |
| WOTCH / CMHA Thames Valley | 0 / 15 (other CMHA branches) | CMHA Hamilton/Peel/etc. | CMHA Thames Valley = new |
| Craigwood Youth Services | 0 | — | YES, new |
| Madame Vanier | 0 | — | YES, new |
| Family Service Thames Valley | 24 ("Family Service") | Family Service Toronto (Passport agency), Family Service Perth-Huron | FS Thames Valley = new |
| Community Networks of Specialized Care | 2 | `loc_cnsc_central_east` ONLY (host = a Central East agency) | South West network = new — see §CNSC below for whether it is a separate body |
| respiteservices.com / supportyourway.ca | 8+5 / 5+4 | Carried extensively as a **DEAD** registry, with the Hamilton/Peel/Simcoe host agencies already recorded and a standing rule **"NEVER STORE A supportyourway.ca URL"** | see §2 — the London answer INVERTS the pattern again |

**Net: zero London/Middlesex bodies carried.** Two live duplicate risks (Karis, March of Dimes)
are province-wide orgs carried under other areas — flagged, not re-authored.

---
## §2 RESPITE — the dead-registry problem: ⚠ LONDON/MIDDLESEX WAS NEVER ON IT

**This is the most important single finding in this file and it inverts the brief's premise.**

`https://www.respiteservices.com/` → **HTTP 200, 5,357 bytes, LOADED-OK** (redirects to
`/index.html`); `https://respiteservices.com/` → identical body. Verified BY ITS BODY, not its
status. Verbatim:

> "Unfortunately, effective April 1, 2025, this site no longer operational. The Geneva Centre
> in Toronto, which has hosted the site since its launch, has made the difficult decision to
> end their role as owner and host of this site. Please contact your local host agency for
> further information regarding supports in your community."

The notice then carries a **complete, unpaginated host-agency table**. I enumerated it in full
rather than grepping it for "London" (per the brief's register rule). **All 16 communities:**

Algoma (THRIVE Child Development Centre) · Chatham Kent (Community Living Wallaceburg) ·
Frontenac-Lenox-Addington (Community Living Kingston & District) · Halton (Central West
Specialized Developmental Services) · Muskoka/Parry Sound & Nipissing (Community Living North
Bay + Community Living South Muskoka) · Ottawa (Service Coordination Support) · Peel (Child
Development Resource Connection Peel) · Perth (Family Service Perth-Huron) · Hamilton (Rygiel
Supports for Community Living) · Simcoe (Empower Simcoe + Catulpa) · York (Your Support
Services Network) · Durham (Durham Family Resources) · Sudbury & Manitoulin (Children's
Community Network) · Thunder Bay (Wesway) · Kenora (Wesway, Rainy River) · Windsor-Essex
(Family Respite Services Windsor-Essex).

### ⚠ VERIFIED ABSENCE (high confidence) — ⚠⚠ READ THE CORRECTION DIRECTLY BELOW THIS BLOCK BEFORE QUOTING IT. The absence is in the SUCCESSOR list only; a London/Middlesex sub-site DID exist and ran to 2024.
**Grain:** the province-wide RespiteServices.com host-agency network, at the community grain
the notice itself uses.
**Method:** full enumeration of the register (all 16 rows read), not a place-name grep.
**Source:** `https://www.respiteservices.com/index.html`, LOADED-OK 2026-08-21, © 2025.
**Finding:** **there is NO London, NO Middlesex and NO "South West"/"London-Middlesex" host
agency on the list.** Neighbouring Chatham-Kent, Windsor-Essex and Perth ARE on it — so the
absence is not a coverage gap in the notice, it is a real structural fact: **London-Middlesex
families were never routed through respiteservices.com.**

**Consequence for an answer:** telling a London or Strathroy-Caradoc family "the respite
registry shut down, contact your local host agency" leaves them nowhere — **the notice names no
host agency for their area.** The live door has to be supplied by us. See the correction and the
respite candidates below — **we can name the host agency the notice omits.**

### ⚠ CORRECTION TO MY OWN ABSENCE, made before it left this file
The absence above is true of the **closure notice's host list**, but it is NOT true that
London/Middlesex was never on the network. **Wayback CDX proves a full London/Middlesex
sub-site existed and was live into 2024:**

`curl "https://web.archive.org/cdx/search/cdx?url=respiteservices.com*&filter=original:.*(middlesex|elgin|southwest).*&collapse=urlkey&fl=original,timestamp"`
→ 48 distinct URLs under `www.respiteservices.com/LondonMiddlesex/`, earliest capture
**2008-09-11**, latest capture **2024-07-19**. Also `www.respiteservices.com/elgin` (2016).

**So the correct statement — and it is worse for families than a plain shutdown:**
London/Middlesex WAS a member community of respiteservices.com for ~16 years, and the
**2025 closure notice OMITS it from the 16-community successor list**. Chatham-Kent,
Windsor-Essex, Perth and Huron's neighbours are all named; **London/Middlesex is not.**
A London family who follows the notice's instruction — "contact the host agency from your
area" — finds no host agency named. **We can name it. That is the value of this row.**

### 🔑 THE LONDON/MIDDLESEX RESPITE HOST AGENCY = **VON Middlesex-Elgin**
Verbatim, from the archived London/Middlesex "Contact Us" page
(`https://web.archive.org/web/20230325045720/https://www.respiteservices.com/LondonMiddlesex/index.aspx?ArticleID=1407&lang=en-CA`
— LOADED-OK, 7,935 bytes):

> "If you have any questions or require more information on any of the Respite Services,
> please contact us at: **Eric Nigh, Manager Family Supports Program, VON Middlesex-Elgin,
> 101-1151 Florence Street, London, ON N5W 2M7, 519-657-4570 extension 22334**"

And from the archived "About Us" page (ArticleID=1399, LOADED-OK):

> "respiteservices.com consists of agencies funded by the Ministry of Community and Social
> Services and the Ministry of Children and Youth Services. We are collaborating to develop a
> more dynamic respite network for both children and adults in **London/Middlesex**. …
> **Access Facilitators** are available to provide support in developing respite options on
> behalf of families in London/Middlesex. Short term coordination will be provided in order to
> overcome barriers to respite. This short term coordination includes assisting families with
> funding forms, contacting agencies on behalf of families and assisting to connect with
> workers."

### 🔑 SSAH's LOCAL DELIVERY AGENT for London-Middlesex = **VON Middlesex-Elgin** (same body)
Archived SSAH page (ArticleID=1411, capture 2024-04-20, LOADED-OK, 9,138 bytes), verbatim:

> "**How do I apply?** You can apply by filling out an application on your own or with the
> assistance of an agency or professional. **Please contact VON Middlesex-Elgin at
> 519-657-4570 to apply for the Special Services at Home Program.**"

and the VON partner record (ArticleID=1414&agencyId=100263, capture 2023-10-01, LOADED-OK):

> Agency: **VON Middlesex Elgin** · Address: **100-1151 Florence Street, London, ON N5W 2M7** ·
> Community Regions: **London** · Respite Contact: **Gonzalez, Claudia**,
> claudia.gonzalez@von.ca · Phone **519 657 4570** · Fax 519 657 8031 · Website http://www.von.ca
> Eligibility: "Children (18 and under) with a developmental or physical disability … may
> qualify for SSAH program. Adults (18 and over) with a developmental disability need to
> contact **Developmental Services Ontario** to apply for Passport funding."
> Age Category(ies): Preschool, School Aged, Adolescent, Young Adult, Adult 22-30, Adult 31-50, Seniors
> Type of Respite: Community, Day Respite (Monday to Friday), Evening Respite

⚠ **CURRENCY IS NOT YET ESTABLISHED for VON Middlesex-Elgin** — VON Canada restructured its
Ontario branches. Live verification below before this ships.

### The London/Middlesex Community Respite Partner list (archived, 2023-11-28, LOADED-OK)
`…index.aspx?ArticleID=1403&lang=en-CA`, verbatim — "The following is a list of Respite
Partners in the London/Middlesex Community … Those providing a respite service are marked
with an asterisk (**)". **All seven carry the asterisk:**

1. **Community Living London** **
2. **Craigwood Youth Services** **
3. **Kids Country Club** **
4. **The Salvation Army London Village** **
5. **Vanier Children's Services** **
6. **VON Middlesex Elgin** **
7. **Western Area Youth Services (WAYS)** **

And the archived Respite Options table (ArticleID=1402, capture **2024-04-20**, LOADED-OK,
8,916 bytes) gives the actual named programs, split by **Region: London** and
**Region: Middlesex** — which is exactly the London-vs-the-eight distinction this area needs:

**Region: London**
- Community Living London — *Adult Retreat* (Young Adult, Adult 22-30, Adult 31-50; Fridays 4pm
  to Sundays 6pm; ongoing) · *Glenroy – Weekend Relief* (Preschool, School Aged, Adolescent;
  Fri 4pm–Sun 6pm) · *Summer Leisure Program* (School Aged, Adolescent, Young Adult; 8:30–3:30)
  · *Trafalgar – Parent Relief* (Preschool→Adult 31-50; **overnight**; ongoing)
- Kids Country Club — *Kids Country Club* (Preschool, School Aged, Adolescent; short-term,
  **overnight**; ongoing)
- The Salvation Army London Village — *Activity Night* (Young Adult, Adult 22-30/31-50, weekly)
  · *ASD – Saturday Program* (School Aged, Adolescent, 9am–3pm) · *ASD – Summer Teen Camp*
  (Adolescent, 8:30–4:30) · *In-Center Respite Program* (School Aged→Adult 31-50, throughout the
  year) · *SIBSHOPS* (School Aged, designated P.A. days)
- VON Middlesex Elgin — *Special Services at Home Program*

**Region: Middlesex** (i.e. what a family in the eight lower-tier municipalities could reach)
- The Salvation Army London Village — *ASD – Summer Teen Camp*
- VON Middlesex Elgin — *Special Services at Home Program*

⚠ **THE ASYMMETRY IS THE FINDING.** Even at its fullest, the registry listed **four** provider
organisations for London and **two** for Middlesex — and the only Middlesex out-of-home respite
option was a summer camp for adolescents. A Strathroy-Caradoc or Newbury family and a London
family are NOT getting the same answer.

### Passport / SSAH against respite — the funding hook, in the source's words
Same VON partner record: SSAH funds "primary caregiver relief and related supports or for
activities of personal growth or development including camps and recreational activities";
Passport "also provides funding for **caregiver respite** services and supports for primary
caregivers of an adult with a developmental disability." **Children → SSAH via VON
Middlesex-Elgin. Adults → Passport via DSO South West (CSCN is the Passport agency — see
Phase A).** That is the split a family needs and it is sourced.

### ✅ VON Middlesex-Elgin IS LIVE IN 2026 — and its Family Supports suite is the answer
`https://von.ca/en/locations/middlesex-elgin` — **HTTP 200, 11,585 bytes, LOADED-OK**
(`https://www.von.ca/en/site/middlesex-elgin` 301s here — the OLD path still resolves).

> "**London Office: 100-1151 Florence St, London, ON N5W 2M7** · Phone: **519-659-2273,
> option 0** · Toll free: **1 (866) 559-5532, option 0** · Home care: 1-866-865-6711 ·
> Fax: 519-659-6191 · Hours of Operation: **Monday to Friday 8:30am to 4:30pm**"

**Catchment, in VON's own words** (this page, verbatim):
> "VON services are available in these Middlesex Elgin communities: **Elgin · London ·
> Strathroy · Thames Centre**"

⚠ **Read that catchment carefully — it is NOT the nine.** VON names **London, Strathroy
(= Strathroy-Caradoc) and Thames Centre** plus all of Elgin County. It does **not** name
Adelaide-Metcalfe, Lucan Biddulph, Middlesex Centre, Newbury, North Middlesex or Southwest
Middlesex. Whether that is a service boundary or a shorthand for "where our offices are" is
**not settled from this page** (the branch is literally named "Middlesex-Elgin", and the 2025
fundraiser below was held in **Mount Brydges, which is in Middlesex Centre**, a community the
list omits). Treat the four named communities as certain and the other five as **phone to
confirm**, not as excluded.

⚠ **The phone number CHANGED.** Archived respiteservices/VON records give **519-657-4570**;
the live VON page gives **519-659-2273 option 0**. Both sides quoted, per the correction rule.
Ship the live one; keep 519-657-4570 as a secondary.

**Currency evidence (first-party, dated):** `https://von.ca/en/news/26th-annual-activity-
challenge-raises-30k-von-middlesex-elgin-programs` — **HTTP 200, LOADED-OK**, dated
**Oct 6, 2025**, describing an event on **September 27, 2025** at **Mount Brydges Lions Park**
(Middlesex Centre), and naming the program by name:
> "yard games hosted by **VON Family Supports**" … "These funds will directly support local
> VON Middlesex-Elgin programs and services such as SMART® exercise classes, Meals on Wheels,
> client transportation, **Family Supports** and so much more."

---

### ⭐ CANDIDATE 1 — VON Middlesex-Elgin, Family Supports: **Special Services at Home (SSAH)**
- **What it is:** The **local delivery agent for the province's SSAH program** for
  London-Middlesex — VON takes the application, helps you complete it, and coordinates the
  purchased supports.
- **Who runs it:** VON Canada (Victorian Order of Nurses), Middlesex-Elgin branch — **charity,
  MCCSS transfer-payment-funded, delivering a provincial program locally**.
- **Which municipalities:** London and, per the branch page, **Strathroy(-Caradoc) and Thames
  Centre**; SSAH itself is province-wide so a family in the other six is eligible for the
  PROGRAM — the open question is only whether VON or another agency takes their file.
- **Catchment (source's words):** "VON services are available in these Middlesex Elgin
  communities: Elgin, London, Strathroy, Thames Centre" (von.ca location page).
- **Disability hook (quoted eligibility prose):** "Our Special Services at Home Program (SSAH)
  provides personalized support for **children with developmental and/or physical disabilities,
  up until the age of 18**. This program is funded by Ontario's **Ministry of Children,
  Community and Social Services** to help the child learn new skills or abilities or to provide
  respite support for the family."
- **Ages:** 0–17 ("up until the age of 18").
- **Cost / value:** SSAH funding is provincial and allocated per approved plan; VON's
  coordination is free to the family (no fee published on any VON page I loaded).
- **How to apply:** "We can help you apply for this funding and support you through every step
  of the process." Phone the branch: **519-659-2273 option 0** / toll-free **1-866-559-5532**.
  Archived route said "contact VON Middlesex-Elgin at 519-657-4570 to apply".
- **URLs:** `https://von.ca/en/von-care/family-supports-special-services-home` **LOADED-OK**
  (200, 12,878 b) · `https://von.ca/en/locations/middlesex-elgin` **LOADED-OK** (200) ·
  `https://von.ca/en/service-categories/respite-and-caregiver-support` **LOADED-OK** (200) ·
  archived `…LondonMiddlesex/index.aspx?ArticleID=1411` **LOADED-OK** via Wayback
- **Contact:** 100-1151 Florence St, London ON N5W 2M7 · 519-659-2273 opt 0 · 1-866-559-5532 ·
  fax 519-659-6191 — all from `https://von.ca/en/locations/middlesex-elgin`.
  (Archived staff contacts, for a verifier only: Eric Nigh, Manager Family Supports,
  ext. 22334; Claudia Gonzalez, claudia.gonzalez@von.ca — **both from 2023 archives, do not
  ship a named staffer without re-confirming**.)
- **Currency evidence:** the Oct 6 2025 news item naming Family Supports as a funded program.
  The program page's own "Service Locations" block lists **Middlesex-Elgin** and Oxford.
- **Confidence:** **HIGH.** Six tests met; two independent first-party surfaces (program page +
  location page) plus a dated 2025 news artifact.
- **Modality + provenance:** 04_provlocal. Found by reading the respiteservices.com closure
  notice → Wayback CDX → the archived London/Middlesex SSAH page → VON's live site. **Not
  reachable from any London front page.**
- **Already carried?** No. `grep -i "VON \|Victorian Order"` — see hunt record; zero
  London/Middlesex VON rows.

### ⭐ CANDIDATE 2 — VON Middlesex-Elgin **Host Family Respite Program**
- **What it is:** Matched **overnight** respite in a screened host family's own home, up to one
  weekend a month, for people with developmental disabilities.
- **Who runs it:** VON Canada, Middlesex-Elgin branch (charity / MCCSS-funded).
- **Which municipalities:** London + Strathroy-Caradoc + Thames Centre per the branch catchment.
- **Catchment (source's words):** "**Service Locations — Offered in the following locations:
  Middlesex-Elgin**" — ⚠ **and that is the ONLY location listed for this program in all of
  Canada.** Every sibling program lists 2–8 branches; this one lists one.
- **Disability hook (quoted):** "Our Host Family Respite program provides regular respite care
  for **individuals who have developmental disabilities**. We match a client to a host provider
  or family who provide **overnight respite in their home**. … Respite is provided **up to one
  weekend a month**."
- **Ages:** not published on the page — "individuals", no age bound stated. **Ask on the phone.**
- **Cost:** not published.
- **How to apply:** branch phone 519-659-2273 option 0.
- **URLs:** `https://von.ca/en/von-care/family-supports-host-family-respite-program`
  **LOADED-OK** (200, 12,724 b)
- **Contact:** as Candidate 1.
- **Currency evidence:** live program page + the Oct 2025 Family Supports news item.
- **Confidence:** **HIGH** on existence and catchment; **MEDIUM** on operational detail (no
  ages, no cost, no named intake worker published).
- **Modality + provenance:** 04_provlocal, via VON's respite service-category page.
- **Already carried?** No.
- 🔑 **This is the out-of-home respite bed answer the brief asked for, and it is invisible from
  every London-facing surface.**

### ⭐ CANDIDATE 3 — VON Middlesex-Elgin **Familyhome Program**
- **What it is:** A **permanent** shared-living placement — an adult with a developmental
  disability is matched to live as part of a screened family's household.
- **Who runs it:** VON Canada, Middlesex-Elgin branch.
- **Which municipalities:** London + Strathroy-Caradoc + Thames Centre per branch catchment.
- **Catchment (source's words):** "Service Locations — Offered in the following locations:
  **Middlesex-Elgin, Oxford**".
- **Disability hook (quoted):** "The Familyhome program matches **adults with a developmental
  disability** with a family looking to open their home… The Familyhome Program provides a
  safe, healthy and respectful home to **individuals with developmental disabilities**."
- **Ages:** adults (18+ implied by "adults"; no upper bound published).
- **Cost:** not published.
- **How to apply:** branch phone. Screening described: "a criminal reference check and a
  personal interview" — that is the HOST family's screening, not the client's.
- **URLs:** `https://von.ca/en/von-care/family-supports%3A-familyhome-program` **LOADED-OK**
  (200, 12,993 b)
- **Confidence:** **HIGH** on existence; **MEDIUM** on how a family gets in (no intake route,
  no waitlist statement).
- **Already carried?** No.
- ⚠ **This is a RESIDENTIAL option that is not a group home** — it is the kind of row a family
  asking "what happens when we can't do this any more" needs and will never find alone.

### ⭐ CANDIDATE 4 — VON Middlesex-Elgin **Passport Program supports** (⚠ NOT the Passport agency)
- **What it is:** VON acts as a **Passport service provider / broker** — it helps an adult who
  already HAS Passport funding spend it: plan, find support workers, arrange caregiver respite.
- **Who runs it:** VON Canada, Middlesex-Elgin branch.
- **Catchment (source's words):** "Offered in the following locations: **Middlesex-Elgin, Oxford**".
- **Disability hook (quoted):** "The Passport program supports community involvement and
  independent living for **adults with developmental disabilities**. … **Adults with
  developmental disabilities 18 years and older are eligible to apply.**"
- **Ages:** 18+.
- **How to apply:** "Passport funding is available from the Ministry of Community and Social
  Services, **through Developmental Services Ontario**" — so **DSO first, VON second**.
- **URLs:** `https://von.ca/en/von-care/family-supports-passport-program` **LOADED-OK** (200).
- **Confidence:** HIGH.
- ⚠ **DO NOT COLLAPSE THIS WITH CSCN.** Phase A establishes **CSCN is the Passport AGENCY**
  (holds the funding agreement, 1-519-438-4783 ext 1). VON is a **provider you can spend
  Passport money with**. Two different roles, both real, and a family that phones the wrong one
  is bounced.
- **Already carried?** No.

### ⭐ CANDIDATE 5 — VON **Overnight / Weekend Respite** centre (Middlesex-Elgin)
- **What it is:** A staffed overnight respite centre — "several centres where seniors, people
  with **intellectual or cognitive challenges** or people with chronic conditions can receive
  overnight respite care in a home-like setting."
- **Catchment (source's words):** "Offered in the following locations: Hamilton · Hastings
  Northumberland Prince Edward · **Middlesex-Elgin** · Napanee (Greater Napanee) · Oxford ·
  Perth-Huron · Simcoe County · Sudbury"
- **Disability hook (quoted):** "people with **intellectual or cognitive challenges**" — ⚠ this
  is a MIXED-population service, not disability-only; a verifier should confirm the local site
  takes under-65s. The brief's trap-4 applies: the title says respite, the eligibility says
  seniors-and-others.
- **URLs:** `https://von.ca/en/von-care/overnight-weekend-respite` **LOADED-OK** (200, 12,953 b)
- **Confidence:** **MEDIUM** — existence high, in-population match not proven for a 0–65 Care
  Receiver, and the physical location of the Middlesex-Elgin centre is not published.
- **Already carried?** No. ⚠ Hamilton IS in this list and Hamilton is a carried area — a
  verifier should check whether Hamilton's VON overnight respite was picked up in W0.

### ❌ VERIFIED ABSENCE — VON **In-home Adult Respite** is NOT offered in Middlesex-Elgin
- **Grain:** VON's own per-program service-location list, at the branch grain VON itself uses.
- **Method:** read the program page's "Service Locations" block in full (8 branches enumerated).
- **Source:** `https://von.ca/en/von-care/home-adult-respite` LOADED-OK 200, 13,145 b, 2026-08-21.
- **Finding:** locations are Hamilton · Hastings Northumberland Prince Edward · Kingston,
  Lanark, Leeds and Grenville · Napanee · Peterborough Victoria Haliburton · Simcoe County.
  **Middlesex-Elgin is absent, while it IS present on five sibling programs' lists** — so this
  is a real programmatic gap, not a page that forgot to list branches.
- **What to tell a family:** in London-Middlesex, VON's respite is **out-of-home** (host family
  or overnight centre), **not** a worker coming to your house. In-home hours come from Passport
  / SSAH dollars spent on a provider, which is a different mechanism.

---
## §1 MCCSS TRANSFER-PAYMENT AGENCIES — ⚠ IT IS **NOT** A SEED SET. THERE IS A REGISTER.

**The brief said no TPA register is published and that this would have to be a seed set. That
is wrong, and finding the register is the most valuable thing in this file.**

### 🔑 THE REGISTER: `https://www.dsontario.ca/funded-services`
**HTTP 200, 18,336 bytes, LOADED-OK** (curl, browser UA, `--compressed`). Footer: **"Revised
March 23, 2026"** — five months old at time of reading, first-party, dated.

It is DSO Ontario's own answer to "What agencies provide these services and supports?":
> "Your area DSO works with a variety of **ministry-funded agencies** across the province to
> help connect you to services and supports. To find out what agencies they partner with in
> your community please click on your area DSO below."

The agency lists are in **collapsed accordions** (`Close` / `-->` markers in the DOM) — exactly
the brief's "program inside a collapsed accordion" case — but the full text ships in the HTML,
so `curl` + tag-strip enumerates all ten regions without a browser. **I enumerated the whole
register (all 10 DSO regions, ~250 agency names) rather than grepping it for "London"**, per
the register rule; that is how the Elgin/Oxford and Chatham-Kent neighbours below surfaced.

### ⭐⭐ THE LONDON–MIDDLESEX LIST — verbatim, complete, 19 agencies
Heading in the source is literally `London– Middlesex:` (its own sub-heading, sibling to
"Elgin and Oxford Counties", "Huron and Perth Counties", "Sarnia – Lambton", "Windsor – Essex",
"Chatham-Kent", "Bruce and Grey Counties" under **DSO South West Region**):

1. **Alice Saddy Association**
2. **Community Living London**
3. **Crest Support Services**
4. **Family Services Thames Valley**
5. **Forward House of London**
6. **Goodwill Industries, Ontario Great Lakes**
7. **Humana Community Services**
8. **Hutton House**
9. **L'Arche London**
10. **Leads Employment Services London**
11. **Middlesex Community Living**
12. **New Frontiers Support Services London-Middlesex**
13. **Participation House Support Services – London & Area**
14. **Quad County Support Services**
15. **Karis Disability Services – London**
16. **Salvation Army London Village**
17. **St. Leonard's Community Services**
18. **The Canadian National Institute for the Blind – Ontario Division**
19. **Victorian Order of Nurses Middlesex – Elgin Branch**

**What the register settles and what it does not.** It settles (a) that these 19 are
**MCCSS-funded partners of DSO SWR for London–Middlesex**, i.e. the adult-developmental-services
provider set for this area, and (b) at a March 2026 date. It does **NOT** settle which of the
nine municipalities each one serves, nor which service type each delivers — those need the
agency's own site, and that is the leg below.

**Names the task brief guessed that are NOT on the register** (and what that means):
- **Community Living Strathroy-Caradoc** — no such body on the register. The county-side body
  is listed as **"Middlesex Community Living"** (⚠ note the word order — it is NOT "Community
  Living Middlesex"; searching the wrong order finds nothing). **This is the single most
  useful correction for a Strathroy-Caradoc family.**
- **Community Living Central Middlesex / North Middlesex** — not on the register. The register
  carries exactly two Community Living bodies for the area: **Community Living London** and
  **Middlesex Community Living**.
- **Dale Brain Injury Services**, **Cheshire Independent Living**, **WOTCH / CMHA Thames
  Valley**, **Craigwood Youth Services**, **Madame Vanier Children's Services** — none on the
  London–Middlesex list. That is **not evidence they don't exist or don't serve the area**; it
  is evidence they are **not MCCSS adult-developmental-services partner agencies of DSO SWR**.
  Dale/Cheshire are ABI and physical-disability bodies; CMHA Thames Valley is mental health;
  Craigwood and Vanier are children's mental-health agencies (and both DO appear on the
  archived London/Middlesex respite partner list above — a different, children's, funding
  stream). Handle them under the correct modality, not this one.
- **Christian Horizons** appears on the register **only under its new name, as "Karis
  Disability Services – London"** — ⚠ and `loc_karis` is ALREADY CARRIED in our data with a
  district scoped to "Halton-Peel, Hamilton-Niagara & Waterloo-Wellington". **The register
  shows Karis on SEVEN of the ten DSO regions' lists** (Central East/York, Central West × all
  four, Hamilton, Niagara, Northern/Sudbury, South East × 2, South West × Kent, Elgin-Oxford,
  London, Sarnia-Lambton, Windsor-Essex). **Action: extend the carried row's catchment; do not
  author a second Karis org.** This is exactly the ~18% duplicate defect the brief warns about.

### Neighbour lists that matter for this area (also enumerated from the same register)
- **Elgin and Oxford Counties:** Community Living Elgin · Community Living Tillsonburg ·
  Ingersoll Support Services Inc. · Karis Disability Services Elgin-Oxford · Oxford Elgin Child
  and Youth Centre (Oxford APSW Program) · **Regional Support Associates (Woodstock General
  Hospital)** · **Victorian Order of Nurses – Oxford Branch** · Woodstock and District
  Developmental Services.
  🔑 **"Regional Support Associates (Woodstock General Hospital)"** is the South West's
  specialized-supports body — see §3, it is the region's dual-diagnosis / behavioural answer.
- **Chatham-Kent:** Community Living Chatham-Kent · **Community Living Wallaceburg** (= the
  respiteservices host agency for Chatham Kent, relevant only if Newbury's routing follows the
  Erie St. Clair line Phase A could not settle) · Family Service Kent · Karis Disability
  Services-Kent · St. Francis Advocates Chatham-Kent.

### DSO South West Region itself — the front door (a carried-pattern row)
`https://www.dsontario.ca/agencies/dso-southwest` — **HTTP 200, 10,232 bytes, LOADED-OK**,
footer **"Revised April 29, 2026"**.
- **Catchment, verbatim ("We serve"):** "Windsor · Sarnia · London · Perth · Huron · Lambton ·
  Kent · Chatham · Essex · Grey · Oxford · Bruce · Elgin · **Middlesex**"
- **Main Office:** 171 Queens Ave, Ste. 750, London, ON N6A 5J7 (⚠ **the same suite as CSCN** —
  Phase A gives CSCN at 171 Queens Ave Suite 750; they are one operation)
- **Phone 1-855-437-6797 · Fax 519-673-1509 · Mon–Fri 8:30–4:30** · a staff email is exposed in
  the page source: `NataliaGancarz@dsoswr.ca` (note the **dsoswr.ca** domain).
- **Who runs it, verbatim:** "DSO SWR is funded by the Ministry of Children, Community and
  Social Services, and is **administered by Community Services Coordination Network (CSCN)**."
- **Compliance artifact (currency, first-party, dated):**
  `https://www.dsontario.ca/assets/images/banners/Compliance-Letter_DSO-SWR_06Jun24.pdf` —
  MCCSS found DSO SWR "in compliance with Ontario Regulation 299/10 of SIPDDA".
- **Already carried?** No DSO SWR row. (Phase A carries CSCN as the Passport agency.)

---
## §4 ADULT CRISIS / URGENT RESPONSE for developmental disability — ⚠ THERE **IS** ONE, AND IT IS NOT A SEPARATE BODY

### ⭐ CANDIDATE 6 — CSCN "Need Help Now?" **urgent-support line 1-877-480-2726**
- **What it is:** The area's urgent-response door for a developmental-disability crisis. It is
  **not** a separately-branded crisis service like Toronto's Griffin/Lumenus LCSN — it is a
  dedicated urgent line **inside CSCN / DSO South West**.
- **Who runs it:** Community Services Coordination Network (CSCN) — MCCSS-funded charity that
  administers DSO SWR and is the region's Passport agency.
- **Which municipalities:** all nine (CSCN/DSO SWR catchment includes London and Middlesex).
- **Disability hook + eligibility, verbatim from the page:**
  > "**If you are in urgent need of support (i.e. your unpaid caregiver is no longer able to
  > care for you, you are homeless, or your well-being is at risk), please call us at
  > 1-877-480-2726.**"
  ⚠ Note what that sentence actually triggers on — **caregiver collapse, homelessness, or
  personal safety.** That is the DS urgent-response test, and it is the sentence a family in
  the middle of it needs quoted back to them.
- **Ages:** not stated on this page; CSCN serves children AND adults (it runs Children's
  Services and DSO), so treat as all ages pending confirmation.
- **URLs:** `https://www.cscn.ca/need-help-now` **LOADED-OK** (200, 169,036 bytes — Wix site,
  heavy but the text ships in the HTML).
- **Currency:** page footer "© 2025 by CSCN"; CSCN's `pages-sitemap.xml` gives
  **lastmod 2026-08-18** for the page set — i.e. touched three days before I read it.
- **Confidence:** **HIGH.**
- **Already carried?** No.

### ⭐ CANDIDATE 7 — **REACH OUT** — the 24/7 mental-health crisis line for Elgin/Middlesex/Oxford/London
- **What it is:** The single local mental-health-and-addictions crisis line covering the whole
  area, named by CSCN as the one to call.
- **Which municipalities:** all nine, plus Elgin and Oxford.
- **Catchment, verbatim (CSCN's own crisis page):**
  > "Call your local crisis service: **Elgin, Middlesex, Oxford and London – REACH OUT
  > 519-433-2023 or 1-866-933-2023**"
- **Disability hook:** ⚠ **NOT disability-specific** — it is a general MH crisis line. It earns
  its place here because **CSCN, the DS body, publishes it as the number a DS family calls.**
  A verifier should decide whether it ships as a row or as routing knowledge; my read is that
  it ships, because the DD-crisis answer for this area is a two-number answer
  (CSCN 1-877-480-2726 for the DS/caregiver-collapse side, REACH OUT for the MH side).
- **URLs:** `https://www.cscn.ca/need-help-now` **LOADED-OK**. (REACH OUT's own site not yet
  loaded — see open items.)
- **Already carried?** No. (The three "REACH OUT" grep hits in our data are **ROCK, Reach Out
  Centre for Kids, Halton** — a completely different organisation. Do not merge them.)
- **Confidence:** MEDIUM-HIGH — the number is first-party-sourced from CSCN but I have not yet
  loaded REACH OUT's own site for hours/eligibility.

### Also on that page (provincial, check before authoring)
- **ReportON** — abuse/neglect reporting for adults with a developmental disability:
  **1-800-575-2222**, TTY 1-844-309-1025, reportONdisability@ontario.ca. **Provincial, and our
  data already mentions ReportON** (in a Family Services of Peel note) — so this is a provincial
  row question, not a London row.
- 911 · 988 Suicide Crisis Helpline · Kids Help Phone (text CONNECT to 686868 / 1-800-668-6868)
  · ConnexOntario 1-866-531-2600 — all provincial/national, out of scope for this area.

### ❌ What is genuinely ABSENT — no Griffin/LCSN analogue is published for South West
- **Grain:** the DSO-published ministry-funded partner list, at the DSO-region-and-county grain
  the register itself uses.
- **Method:** full enumeration of `dsontario.ca/funded-services` (all 10 regions).
- **Source:** `https://www.dsontario.ca/funded-services` LOADED-OK, revised 2026-03-23.
- **Finding:** DSO Central West's Peel list explicitly names **"Peel Crisis Capacity Network"**
  and **"Centre for Addictions and Mental Health Dual Diagnosis Program"** as funded partners.
  **DSO South West's London–Middlesex list names no crisis network and no dual-diagnosis
  programme at all.** So the named-crisis-agency pattern that exists in Peel and Toronto **does
  not exist here in that form**; what exists instead is the CSCN urgent line + REACH OUT +
  Regional Support Associates (below). **This is a "no programme keyed to X" finding, NOT a
  "no help available" finding** — say it the second way to a family.

---
## §3 COMMUNITY NETWORKS OF SPECIALIZED CARE (South West) + the DUAL-DIAGNOSIS PATHWAY

### The repo question, answered: **YES, it is a genuinely separate body from `loc_cnsc_central_east`**
`https://www.community-networks.ca/network-regions/` — **HTTP 200, 51,042 bytes, LOADED-OK**.
Verbatim opening: "**Eight CNSC agencies** are serving as accountability agencies to the
Ministry of Children, Community and Social Services (MCCSS) for funding, coordinating and
overseeing the delivery of the four functions under the refreshed CNSC mandate."

I enumerated all eight (register rule):
| CNSC region | Accountability agency |
|---|---|
| Central East | **CLH Developmental Support Services** (= what our `loc_cnsc_central_east` row hangs on) |
| Central West | Central West Specialized Developmental Services |
| South Eastern | Ongwanada |
| Eastern | Valor & Solutions |
| North | Hands The Family Help Network |
| Southern | Bethesda Services |
| **South West** | **Regional Support Associates (RSA)** |
| Toronto | Surrey Place |

**So Central East and South West are two of eight separate accountability agencies with
different hosts. Do NOT extend `loc_cnsc_central_east`; author a new South West row.**

### ⭐ CANDIDATE 8 — **Regional Support Associates (RSA)** — accountability agency, CNSC South West
- **What it is:** The region's specialized clinical + case-management body for adults with an
  intellectual/developmental disability and complex needs — psychological assessment (the
  assessment DSO uses to decide eligibility), behavioural clinical services, urgent
  short-term stabilisation, and the CNSC network functions.
- **Who runs it:** Regional Support Associates, **hosted by Woodstock Hospital** (its admin
  email is `rsaadmin@woodstockhospital.ca`; the DSO register lists it as "Regional Support
  Associates (Woodstock General Hospital)"). MCCSS-funded. Director: **Jason Young**.
- **Which municipalities:** all nine, plus the rest of south-western Ontario.
- **Catchment — TWO first-party statements, both quoted:**
  - CNSC: "**South West Region covers the districts of Bruce, Chatham-Kent, Elgin, Essex, Grey,
    Huron, Lambton, London, Middlesex, Oxford, Perth, Sarnia and Windsor. Accountability
    Agency: Regional Support Associates.**"
  - RSA's own About page (modified **2026-05-22**): "RSA provides specialized services for
    people who live with an intellectual/developmental disability living within RSA's catchment
    area – **the Sarnia and Essex areas to the west, south to Haldimand County, and north to
    Owen Sound and the Bruce Peninsula.**"
- **Disability hook (quoted):** "Clinical services include assessment, treatment, and related
  education for **adults who have an intellectual disability and are experiencing emotional,
  behavioural and/or medical difficulties**." And: "Regional Support Associates is proud to
  provide **short term** clinical services to **adults aged 18+** within the South West Region
  of Ontario."
- **Ages:** **18+**. (⚠ so RSA is out of scope for a child — the children's specialized-services
  answer for this area is a different body and I did not settle it; see open items.)
- **Cost:** not published (MCCSS-funded; there is a `/pay` page, which suggests some
  fee-for-service training, not client fees).
- **How to apply — ⚠ THE ROUTE IS THE FINDING.** FAQ, verbatim: "**Developmental Services
  Ontario (DSO) … provides access to ALL RSA services.** … **The sole exception** to contacting
  the DSO for access to RSA services is **Dual Diagnosis Justice Case Management (DDJCM). This
  program can be accessed by contacting RSA directly at rsaadmin@woodstockhospital.ca.**"
  So: **everything goes through DSO SWR (1-855-437-6797) except DDJCM, which you can call
  directly.** A family that phones RSA about anything else is sent to DSO.
- **URLs:** `https://www.regionalsupport.on.ca/` **LOADED-OK** (200, 131,213 b, "© 2026 RSA") ·
  `…/about` · `…/clinical-services` · `…/assessment-services` · `…/case-management-services` ·
  `…/enhanced-specialized-services` · `…/faq` — all **LOADED-OK** via the site's
  `wp-json/wp/v2/pages` REST endpoint (200, 223,441 b, which also yields `modified` dates free).
  ⚠ **`http://regionalsupport.on.ca/eng/` — the URL CNSC publishes — TIMES OUT (curl 28) on
  plain http, and `https://…/eng/` returns a 404 body of 111,832 bytes.** The live root is
  `https://www.regionalsupport.on.ca/`. **CNSC is publishing a dead link to its own South West
  accountability agency.** Never store the `/eng/` URL.
- **Contact:** **1-800-640-4108** (site footer + assessment page) · **519-421-4248** and
  **rsaadmin@woodstockhospital.ca** (FAQ page).
- **Currency evidence:** `about` modified **2026-05-22**, `case-management-services` modified
  **2026-05-11**, `rsa-conference` modified **2026-08-17**, footer "© 2026 RSA" — all from the
  site's own REST `modified` field, not a footer year.
- **Confidence:** **HIGH.**
- **Already carried?** No. `grep -i "Regional Support Associates"` → 0 in both CSVs.

### ⚠ A NAME COLLISION A VERIFIER MUST NOT SMOOTH OVER
CNSC's register calls RSA's network the **South West Region**. **RSA's own site calls it the
"Southern Network of Specialized Care (SNSC)"** — twice, verbatim: "RSA also operates the
**Southern Network of Specialized Care (SNSC)** – a service that provides support coordination,
health care facilitation and assistance with the justice system to people with the most complex
needs", and the `case-management-services` page carries a section literally headed **"SOUTHERN
NETWORK OF SPECIALIZED CARE"**. Meanwhile CNSC's register assigns **"Southern Region"** to a
DIFFERENT agency, **Bethesda Services** (Brant/Haldimand-Norfolk/Hamilton/Niagara). **Two live
first-party sources use "Southern" for two different networks.** Both sides quoted; do not pick
one silently. Ship RSA under its own name and note the network alias.

### ⭐ CANDIDATE 9 — **Dual Diagnosis Justice Case Management (DDJCM)** — RSA
- **What it is:** Case management for adults with a **dual diagnosis** who have come into
  contact with the criminal justice system — "We support people through the justice process and
  can intervene at any point – whether that be while the person is in custody, upon release
  from custody or at any court hearing".
- **Disability hook (quoted):** "provides support to **adults who have a dual diagnosis** and
  have come into contact with some aspect of the criminal justice system."
- **Ages:** adults 18+.
- **How to apply:** 🔑 **the ONLY RSA service you can self-refer to — email
  `rsaadmin@woodstockhospital.ca` or phone 519-421-4248 / 1-800-640-4108.** No DSO referral
  needed. **This is the single most actionable sentence on RSA's site and it sits inside a
  collapsed FAQ accordion.**
- **URLs:** `https://www.regionalsupport.on.ca/faq` (LOADED-OK via wp-json) ·
  `…/case-management-services` (LOADED-OK, modified 2026-05-11) ·
  `…/dual-diagnosis-justice-case-management` (page exists, **body empty in the REST payload** —
  the content lives on the case-management-services page).
- **Confidence:** HIGH.
- **Already carried?** No.

### ⭐ CANDIDATE 10 — **Enhanced Community Response (ECR)** — RSA, South West
- **What it is:** Time-limited multi-agency coordination when an adult with a developmental
  disability has urgent/complex needs.
- **Disability hook + the caveat, quoted in full because it is the bit families get wrong:**
  > "Enhanced Community Response (ECR) facilitators support collaboration among developmental
  > service providers and broader community service systems to address the specific **urgent and
  > complex** support needs of adults who have a developmental disability, on a time-limited
  > basis, in order to mitigate risk. ECR follows a consistent and standardized approach across
  > the **Southwest Region of Ontario**. **It is not a crisis service, does not provide direct
  > service, and does not operate after-hours.**"
- **How to apply:** DSO initiates it — "**Developmental Services Ontario … initiates an ECR
  referral if eligibility criterion is met.** It is important to ensure the DSO is aware of your
  unique needs and circumstances so that they can ensure timely engagement of ECR when
  appropriate." So a family's action is: **tell DSO SWR the full situation.**
- **Confidence:** HIGH. **Already carried?** No.

### ⭐ CANDIDATE 11 — **Enhanced Specialized Services (ESS)** — RSA: In-Home / Safe Space / Treatment
- **What it is:** The region's **short-term out-of-home stabilisation beds** for adults with a
  developmental disability in behavioural crisis — three streams, escalating.
  - **ESS In-Home** — "short-term support provided in the person's own home, typically for a
    period of **two to four weeks**", ESS staff under an RSA clinical consultant.
  - **ESS Safe Space** — "a **secure supportive living environment operated by one of our ESS
    Community Partner agencies** … length of stay is typically between **two & four weeks**."
  - **ESS Treatment** — "a secure and supportive living environment with intensive specialized
    supports … length of stay is typically measured in **months**."
- **Disability hook / eligibility, verbatim** (this is the eligibility prose, not the title —
  the brief's test 4):
  > "To receive ESS a person must: **have a diagnosis of a developmental disability · be 18
  > years of age or older · Must already be involved with RSA behavioural services** · have
  > special needs resulting from challenging behaviors or a **mental health need (dual
  > diagnosis)** that place the individual or others at immediate risk, and are beyond the
  > capacity of the person's current support system to manage · **remain in or have a residence
  > to return to** during or upon completion of ESS"
- ⚠ **THE DISCLAIMER IS THE MOST IMPORTANT LINE FOR A FAMILY AND IT IS EASY TO MISS:**
  > "**ESS is NOT a crisis service, emergency admission program, a long-term treatment program,
  > or a respite program.**"
  A family reading "Safe Space, secure living environment, 2–4 weeks" will hear *emergency
  placement*. It is not one, and it requires you to already be an RSA behavioural client and to
  have a home to go back to. **Say both halves or the answer does harm.**
- **How to apply:** DSO SWR → RSA behavioural services first. "Urgent Clinical Services" stream:
  "The DSO determines there is an urgent need for RSA's clinical services and facilitates a
  referral to RSA (applies to people **not** already involved in or on the waitlist for RSA's
  clinical services)."
- **Confidence:** HIGH on content; **the page's `modified` is 2023-09-06**, the oldest of the
  RSA pages I read — flag for re-verification, though the parent case-management page
  (2026-05-11) still lists the same four case-management streams.
- **Already carried?** No.

### ⭐ CANDIDATE 12 — **Complex Support Coordination (CSC)** and ⭐ CANDIDATE 13 — **Health Care Facilitation (HCF)** — RSA / SNSC
- **CSC:** "case management for adults with developmental disabilities who have **high-support
  and complex care needs that exceed the supports and services available to them**, and/or
  require collaboration with cross-sector service providers". ⚠ Honest limit, quoted: "CSC
  advocates for people to receive necessary services and supports, **though we cannot influence
  wait times or access funding.**"
- **HCF:** "provides services to people with **complex health needs** … We begin with a health
  review … may coordinate cross-sectoral services … **act as a direct resource to hospital and
  community service agencies** … navigate service systems … advocate."
- **How to apply (both):** DSO SWR initiates.
- **Confidence:** HIGH. **Already carried?** No.

### ❌ The hospital dual-diagnosis question — NOT SETTLED, stated plainly
The task asked whether there is a specialized dual-diagnosis service at a London hospital
(Regional Mental Health Care London / St. Joseph's Health Care London / LHSC). **I did not
settle it.** What I established instead: the **region's** dual-diagnosis specialist body is RSA,
hosted by **Woodstock Hospital**, not a London hospital; and the DSO register's London–Middlesex
list contains **no hospital and no dual-diagnosis programme**, where Peel's list explicitly
contains "Centre for Addictions and Mental Health Dual Diagnosis Program". That is suggestive
but it is **not a verified absence** at the hospital grain — I never loaded sjhc.london.on.ca or
lhsc.on.ca. **Named gap, not a finding.** Next step: `sjhc.london.on.ca` sitemap (Regional Mental
Health Care London is an St. Joseph's site) and search its programme index for "dual diagnosis".

---
## §1b THE AGENCY BLOCKS — ⚠ THE COUNTY-SIDE ONES FIRST, because they are the ones a Strathroy or Lucan family cannot find

### ⭐⭐ CANDIDATE 14 — **Middlesex Community Living** (Strathroy) — the county's own DS agency
🔑 **THE NAME IS THE FIND.** It is **"Middlesex Community Living"**, not "Community Living
Middlesex" and not "Community Living Strathroy-Caradoc". Every guess in the task brief was the
wrong word order, and the wrong order returns nothing.
- **What it is:** The MCCSS-funded developmental-services agency based in Strathroy — group
  living, supported independent living, **community respite with a published fee**, community
  participation, supported employment, host family, person-centred planning, Passport
  administration.
- **Who runs it:** Middlesex Community Living — not-for-profit charity, **Reg. Charitable No.
  10804 0791 RR0001** (from its own contact page footer), MCCSS transfer-payment funded.
- **Which municipalities:** ⚠ **Strathroy-Caradoc, explicitly and repeatedly. NOT county-wide
  in its own words.** See the catchment quote — this is the answer to the brief's central
  question, and it is narrower than the name suggests.
- **Catchment (source's words, its own Who We Are page):**
  > "Middlesex Community Living is a not-for-profit charitable organization that supports and
  > advocates for the rights of adults with developmental disabilities and their families.
  > **Currently we assist over 90 people in the Strathroy-Caradoc community** to live
  > independent lives."
  and on respite: "respite services for **eligible families in Strathroy**"; on accommodation:
  "Middlesex Community Living **operates several homes in Strathroy**".
  ⚠ **So an Adelaide-Metcalfe, Newbury, North Middlesex, Southwest Middlesex, Lucan Biddulph,
  Middlesex Centre or Thames Centre family is NOT inside MCL's stated catchment.** Whether it
  takes them anyway is a phone question. Do not tell a Newbury family "Middlesex Community
  Living covers you" — the source does not say that.
- **Disability hook (quoted eligibility prose):** "We support people who have a variety of
  developmental disability diagnoses including; general developmental delay, Down syndrome,
  Fetal Alcohol syndrome, Autism, Cerebral Palsy, as well as many others." **Adults.**
- **Ages:** adults with developmental disabilities (no numeric bound published).
- **Cost / value — 🔑 A PUBLISHED FEE SCHEDULE, which is rare and is also the currency evidence:**
  > "**Program Fees: $40 per day** – includes meals and transportation within Strathroy during
  > your stay. Additional costs apply for certain activities. This includes: Admission fees ·
  > Parking · Mileage for out-of-town travel. **Please Note: Specialty food items are not
  > included in the daily fee.**"
  (Person Centred Planning: "Program fees may apply." Passport One Administration: fee not
  published.)
- **How to apply — quoted, and it is the gate:**
  > "**All programs funded by MCCSS that are offered by Middlesex Community Living MUST be
  > applied for through Developmental Services Ontario (DSO).**"
  So: **DSO SWR 1-855-437-6797 first**, MCL second. (Host Family *partners* — i.e. families
  offering a home — apply direct to MCL.)
- **The respite offer, quoted in full because it is the county's only local out-of-home respite:**
  > "Middlesex Community Living offers a range of respite services for eligible families in
  > Strathroy, including **overnight, weekend, and weekly care**. Our respite service allows
  > participants the opportunity to explore their independence in a safe and supportive
  > environment, away from their usual caregivers. **With 24-hour support**, our dedicated staff
  > plan and facilitate a variety of fun and engaging activities tailored to each person's
  > interests."
- **Also runs a Host Family programme** (a second one in this area, alongside VON's):
  > "The program identifies and matches people who would like to live in a supportive family
  > environment with families who are looking to offer support and assistance to people with
  > developmental disabilities." Screening: "a questionnaire, a personal interview and a
  > **Vulnerable Sector Police Check for everyone in your home**."
- **Passport, and the CSCN relationship stated correctly by MCL itself:**
  > "**Passport One Administration*** … Middlesex Community Living can help you manage your
  > Passport Funding … **Coordinated by CSCN**, the Passport program supports adults with
  > developmental disabilities…"
  → confirms Phase A's CSCN-is-the-Passport-agency finding from a second, independent, local
  first-party source.
- **Community Participation:** "We offer services at **three unique locations**" — in-house
  activities, life skills, money & time management, community engagement (nature walks,
  picnics, swimming, shopping, "rides on the rickshaw bike", library visits). Out-of-town
  excursions are extra-cost and optional with on-site staff for non-participants.
- **Supported Employment:** job coaching, resume/interview prep, volunteer placements.
  ⚠ Published limit: "**Middlesex Community Living does not provide transportation as part of
  this service.**" That matters a lot in a rural municipality.
- **URLs (all `curl --compressed`, browser UA):**
  `https://middlesexcl.on.ca/` **LOADED-OK** 200 · `/who-we-are/` **LOADED-OK** 200, 7,267 b ·
  `/support-services/` **LOADED-OK** 200, 9,909 b · `/what-we-do-2/` **LOADED-OK** 200, 7,599 b ·
  `/address/` **LOADED-OK** 200, 6,552 b · `/get-involved/become-a-host-family-partner/`
  **LOADED-OK** 200, 6,662 b · `https://middlesexcl.on.ca/wp-sitemap-posts-page-1.xml`
  **LOADED-OK** (23 pages enumerated).
  ⚠ `https://middlesexcl.ca/` (no `.on`) **fails to resolve** — the domain is `middlesexcl.on.ca`.
  ⚠ `/purchase-services-and-programs/` is a **200 with an empty body** (5,290 b of chrome only) —
  a sixth variant of the blocked/empty 200 for Phase A's list.
- **Contact:** Administration Office, **82 Front Street West, Strathroy, ON N7G 1X7** · (P)
  **519-245-1301** · (F) 519-245-5654 — from `https://middlesexcl.on.ca/address/`.
  ⚠ The email renders as `[email protected]` (an email-obfuscation placeholder, NOT a real
  address — the brief's "silently records @email" trap in a new form). A 211 Ontario record
  gives **mclgeneral@middlesexcl.on.ca**; that is second-party, so mark it medium and confirm.
  ⚠ 211/YellowPages give the address as **18 Front St E** and **82 Front St W** in different
  records; **the org's own page says 82 Front Street West** — use that.
- **Currency evidence:** "© 2026 Middlesex Community Living" on every page + a live, specific
  **$40/day** fee + a current SIL description written in present tense.
- **Confidence:** **HIGH** on everything except the email.
- **Modality + provenance:** 04_provlocal. Found on the DSO funded-services register, then one
  WebSearch to resolve the domain (my guesses `middlesexcl.ca` / `middlesexcommunityliving.ca` /
  `mclonline.ca` all failed to resolve).
- **Already carried?** No. `grep -i "Middlesex Community Living"` → 0.

### ⭐ CANDIDATE 15 — **Crest Support Services** (Lucan) — the ONLY DS provider physically in the eight, outside Strathroy
- **What it is:** A developmental-services agency with accommodation/community-living supports,
  **based at 13570 Elginfield Rd, Lucan** — i.e. inside **Lucan Biddulph**.
- **Which municipalities:** located in Lucan Biddulph; catchment not yet quoted (see block).
- **Independent verification (test 1):** listed on **BOTH** the DSO register
  (London–Middlesex) **and** the South West Healthline node "Housing and Residential Services
  for People with Developmental Disabilities", region=London: "**Crest Support Services -
  Community Living, 13570 Elginfield Rd, Lucan, ON N0M 2J0, 519-227-6766**".
- **URLs:** ⚠ **`https://crestsupportservices.ca/` returns HTTP 525** (Cloudflare SSL handshake
  failure) — a real block, not a bot-block. **The live site is
  `https://www.crestsupportservices.com/` — HTTP 200, 152,500 bytes, LOADED-OK.** Its
  `pages-sitemap.xml` enumerates 16 pages including `/services`, `/accommodations-supports`,
  `/connections`, `/resources`. **NEVER store the `.ca` domain.**
- **Contact:** 519-227-6766 (healthline record).
- **Confidence:** **MEDIUM pending the own-site leg** — existence and location are HIGH (two
  independent registers), but I have not yet quoted its catchment or eligibility prose from its
  own pages. **Flagged as unfinished, see open items.**
- **Already carried?** No.

### ⭐⭐ CANDIDATE 15 (completed) — **Crest Support Services** (Lucan) — ⚠ AND IT NAMES FOUR OF THE EIGHT
Own-site leg done. `https://www.crestsupportservices.com/` **LOADED-OK** (200, 152,500 b);
`/services` **LOADED-OK** (200, 156,966 b); `/about` **LOADED-OK** (200, 151,738 b);
`/accommodations-supports` **LOADED-OK** (200, 151,784 b). Wix site; text ships in the HTML.

- **What it is:** A **dual-ministry** agency — developmental services AND serious-mental-illness
  residential — operating out of the Elginfield Road property near Lucan.
- **Which municipalities — 🔑 quoted verbatim, and this is the best county-side catchment
  sentence I found anywhere:**
  > "**Community Living** — Residential supports are provided to **adults who have a
  > developmental/intellectual disability. Supports are provided in the communities of
  > Ilderton, Ailsa Craig, Granton, and Lucan.** Supports are provided on a 24 hour model as
  > needed. Leisure, recreation, vocational and **Supported Independent Living** supports are
  > also provided."
  Mapping those four hamlets to the eight lower-tier municipalities:
  **Ilderton → Middlesex Centre · Ailsa Craig → North Middlesex · Granton → Lucan Biddulph
  (on the Lucan Biddulph/Thames Centre edge) · Lucan → Lucan Biddulph.**
  So Crest is the DS residential provider for the **north-central** county, exactly where
  Middlesex Community Living (Strathroy) is not.
- **Funding, verbatim — the two-ministry structure matters for routing:**
  > "Crest Support Services is unique in that it is **funded by two ministries**. Funding for
  > people supported primarily because of **development needs comes from the Ministry of
  > Children, Community and Social Services**. Funding for people supported primarily because
  > of **mental health needs comes from the Ministry of Health and Long Term Care, through the
  > South West Local Health Integration Network (SWLHIN)**."
  ⚠ **SWLHIN was dissolved into Ontario Health in 2021** — the funder name on this page is
  stale even though the service is not. Do not repeat "SWLHIN" as current.
- **Disability hook (quoted):** "We support **adults with a serious mental illness and / or
  developmental disability** by providing quality services that foster personal growth and
  participation as full citizens in their communities." And: "For more than 40 years, Crest
  Support Services has provided supports and services to individuals with a **developmental
  and/or mental health disability**."
- **🔑 DUAL DIAGNOSIS, named, with beds, and self-referral accepted:**
  > "Crest Mental Health residential services are located at Elginfield Road property near
  > Lucan, Ontario. **Crestview** is a group living situation that focuses on health
  > stabilization, life skill development, and community re-integration. **Crestwood** is an
  > **8-unit apartment building**. Supports focus on increased independence. **Both locations
  > provide 24-hour support for persons with serious mental illnesses, including those with a
  > dual diagnosis (mental health and developmental disability).** Case Management and Community
  > Support are provided to a number of individuals living in our surrounding communities.
  > **Referrals are accepted from a number of sources including area hospitals, service
  > providers, families, and self referrals.**"
  **This is a real dual-diagnosis residential answer for London-Middlesex and it is inside the
  county, not in London.** It is also a rare **self-referral** door in a sector where everything
  routes through DSO.
- **⚠ THE TWO ROUTES ARE DIFFERENT AND THE PAGE SAYS SO — get this wrong and the family waits
  in the wrong queue:**
  > "To apply for our **Mental Health Accommodation Supports**, or for more information, contact:
  > **info@crestsupportservices.ca**. For **Developmental Services**, applications **must go
  > through MCCSS Developmental Services Ontario (DSO)**."
- **Other services listed:** person-centred life planning · volunteer recruitment/training ·
  Summer Career Employment Experience · community development/special projects · leisure and
  recreational activities · employment and career support · accommodation supports · **case
  management**. Plus **"Connections"** — "individualized and group supports that assists persons
  to access a range of agency and community based, **vocational, educational and
  recreational/leisure activities**" (i.e. its community-participation/day stream).
- **Ages:** adults.
- **Cost:** not published.
- **Contact:** **519.227.6766** · **info@crestsupportservices.ca** · staff contact
  `sheryl@crestsupportservices.ca` (Sheryl Blair, Director of Finance and Administration) ·
  13570 Elginfield Rd, Lucan, ON N0M 2J0 (address from the Healthline record).
  ⚠ **The website is `.com`, the email domain is `.ca`, and `https://crestsupportservices.ca/`
  returns HTTP 525.** All three facts are true at once. Store the `.com` URL and the `.ca` email.
- **Currency evidence:** incorporated 1971 per its own history; the site is a live Wix instance
  with a working `pages-sitemap.xml`; a family-visiting policy written in present tense.
  ⚠ **The "45 years later" phrasing on /about dates that paragraph to ~2016** and SWLHIN is
  stale — so the ORG is clearly live but this page has not been rewritten in a while. Medium on
  currency of detail, high on existence.
- **Confidence:** **HIGH** on existence, catchment and the dual-diagnosis offer; **MEDIUM** on
  page currency.
- **Already carried?** No. `grep -i "Crest Support"` → 0.

### ⭐⭐ CANDIDATE 16 — **Quad County Support Services** (Wardsville) — ⚠ BASED IN SOUTHWEST MIDDLESEX
🔑 **Its administration office is in Wardsville, which is in the Municipality of Southwest
Middlesex — another of the eight.** Three of the four DS agencies with a physical base in the
county are now accounted for (Strathroy / Lucan / Wardsville).
- **What it is:** A DS agency running residential supports, family supports, employment and
  Passport administration out of rural south-west Middlesex.
- **Which municipalities:** office in **Southwest Middlesex (Wardsville)**. ⚠ **Catchment is NOT
  stated in municipality terms anywhere on its site** — the closest it comes is "With our roots
  in **rural Ontario**, community connection is at the centre of our work … governed by a Board
  of Directors made up of leaders from the communities in which we serve." **The name implies
  four counties and the site never says which four.** Named gap — phone question.
- **Disability hook (quoted):** "Empowering **people with developmental disabilities** to live
  their best lives." · "From our beginnings in **1963**, Quad County Support Services has
  evolved from a school for children with developmental disabilities to providing **supported
  independent living and in community resources**."
- **Services, quoted:**
  - **Residential supports** — "personalized to meet the needs of the individual so they can
    live independently… **Families interested in this service must apply through Developmental
    Services Ontario** who determines the allocation of supports."
  - **Family Supports** — "**For adults who are living with their families**, our staff helps
    individuals with planning as well as fostering connections with their friends."
  - **Employment** — interest-mapping, skill development, employer connection, in-role support.
  - **Passport** — "**How you want us to be involved in your Passport funding is up to you. We
    can administer the funding and provide support workers or offer individualized supports,
    with families managing the Passport program. Your funding, your choice.**"
- **Ages:** adults.
- **How to apply:** "Interested in any of the supports and services listed above? Please visit
  **Developmental Services Ontario** to apply."
- **URLs:** `https://quadcounty.ca/` **LOADED-OK** 200, 24,694 b · `/who-we-are/` **LOADED-OK**
  200, 23,352 b · `/supports-and-services/` **LOADED-OK** 200, 22,513 b · `/contact/`
  **LOADED-OK** 200, 20,962 b · `/page-sitemap.xml` **LOADED-OK** (9 pages).
- **Contact:** **P.O. Box 65, 195 Wellington St., Wardsville, ON N0L 2N0** · **519-693-4812** ·
  fax 519-693-7055. ⚠ Email renders as the placeholder `[email protected]` on all three pages —
  same obfuscation trap as Middlesex Community Living. **Do not record "[email protected]".**
- **Currency evidence:** "© 2026 Quad County Support Services"; a named current Executive
  Director (**Linda Long**) and a full board; a linked **2023-2024 Annual Report**.
- **Worth knowing:** "Quad County Support Services is a member of **Southwest Collaborative
  Communities**, a formal collaborative of **five developmental services agencies** in
  Southwestern Ontario." — a five-member collaborative is itself a small register worth chasing
  (I did not identify the other four; named gap).
- **Confidence:** **HIGH** on org, services and route; **LOW on catchment** — genuinely not
  published.
- **Already carried?** No.

---
## §1c THE LONDON-SIDE AGENCY BLOCKS

### ⭐⭐⭐ CANDIDATE 17 — **The Salvation Army London Village — Respite Program** (the area's biggest respite offer, and it IS county-wide)
- **What it is:** A six-stream respite + day-support operation for children and adults with a
  developmental disability, on a 1954 campus at Dundas & Highbury in east London.
- **Who runs it:** The Salvation Army (charity, MCCSS-funded; on the DSO London–Middlesex
  register). Charitable Number **10795 1618 RR0001**.
- **Which municipalities — 🔑 ALL NINE.**
- **Catchment (source's words):** **"Area(s) Served: London and Middlesex County"** — from its
  community-index record, which also carries **"last completely updated on: 6/8/2026"**.
  ⚠ This is the ONLY body in this file whose own published catchment is the whole service area.
- **Disability hook (quoted eligibility prose):** "**Eligibility - Population(s) Served: Children
  and adults 5 years and older with a developmental disability.**" And the description:
  "Short-term relief services for **children and adults with developmental disabilities**."
- **Ages:** **5 and older.** Children's streams 5–17; adult streams 18+.
- **The six streams, verbatim:**
  - **In-Centre** — "Overnight program with **24-hour support** and assistance with personal
    care, daily living routines and leisure opportunities"
  - **Activity Night** — "Offers **young adults** a night out each week … program operates
    **Wed evenings from Sep-Jun**"
  - **Saturday Hangouts** — "Offers **adults** the opportunity to 'hang out' with friends …
    program operates **2 Saturdays per month**"
  - **Adult Day Program** — "Offered **weekdays** for adults who have **graduated high school**
    and are looking for meaningful day supports … education, leisure, and life skills …
    **individualized/enhanced supports available**"
  - **Autism Respite** — "**Saturday programs, Summer Teen Camp, and overnight weekend respite
    for children and youth 5 to 17 years with a diagnosis of Autism Spectrum Disorder**"
  - **Sibshops** — "Workshops for children/youth who have a brother or sister with special needs
    … **no cost for workshop but pre-registration is required**"
- **Cost:** "**Fees: Varies per program**" (Sibshops explicitly free). No dollar figures published.
- **How to apply:** "**Information package and medical form required.**" For adults, the DSO
  gate: adults 18+ contact **DSO South West Region — 519-963-1891 or 1-855-437-6797**.
  ⚠ **519-963-1891 is a LOCAL DSO SWR number I did not see on dsontario.ca** — worth carrying
  alongside the toll-free.
- **Accessibility (published, and it matters):** "**Wheelchair Accessible** … Accessibility
  Notes: **Cottages are accessible \* administration building is not accessible.**"
- **Languages:** English; French.
- **URLs:** `https://www.salvationarmyvillage.ca/services` **LOADED-OK** (200, 29,421 b;
  ⚠ the services detail is JS-rendered — curl returns the footer/contact block only, so treat
  the org site as **JS-only for programme detail**) ·
  `https://www.informationlondon.ca/Services/Display/14414/` **LOADED-OK** (200, 5,528 b — full
  structured record, this is where the detail above comes from) ·
  `https://www.southwesthealthline.ca/printService.aspx?id=14414` (same record, sister index) ·
  ⚠ `https://www.salvationarmy.ca/londonvillage/` **404**; `salvationarmylondonvillage.ca`,
  `londonvillage.salvationarmy.ca`, `londonvillage.ca` **all fail to resolve.** The live domain
  is **salvationarmyvillage.ca**.
- **Contact:** **1340 Dundas Street East, London, ON N5W 3B6** · **519-455-4810** · fax
  519-659-4192 · `Lv.Generalinquiries@salvationarmy.ca` (org site footer). Named supervisors
  from the index record: **Ray Boersma, ext 324, ray.boersma@salvationarmy.ca** and
  **Kara Walls, ext 325, kara.walls@salvationarmy.ca**. Office Mon–Fri 8:30–4:30.
- **Currency evidence:** index record "last **completely** updated on: **6/8/2026**" (two months
  before I read it) + "© 2026 The Salvation Army" on the org site.
- **Confidence:** **HIGH.**
- **Modality + provenance:** DSO register → one WebSearch to find the domain → the org's own
  site (JS-limited) → `informationlondon.ca` record 14414 for the structured detail.
- **Already carried?** No. ⚠ Our data DOES carry **Salvation Army Lawson Ministries (Hamilton)**
  and **Salvation Army Broadview Village (Toronto)** contexts — same denomination, different
  corporations/programmes. Do not merge.
- 🔑 **This plus VON's Host Family plus Middlesex Community Living's $40/day is the whole
  respite answer for this area, and none of the three is findable from a London front page.**

### ⭐ CANDIDATE 18 — **Community Living London — Respite Services** (three homes)
- **What it is:** Centre-based respite in three dedicated homes.
- **Catchment:** ⚠ **not published on cll.on.ca in municipality terms.** Named gap.
- **Disability hook (quoted):** "Respite services offer temporary respite for caregivers by
  providing **center-based care to people with a developmental disability**. Community Living
  London has **three unique homes** with qualified staff members to provide care to **people of
  all ages and needs**."
- **The three homes, verbatim:**
  - **Children's Relief** — "offers **children under 18** respite opportunities from **Friday
    evening through Sunday evening**, as well as **seven extended opportunities from Sunday
    evening to Friday morning**. This home can accommodate **up to seven children each
    weekend**. Respite is provided all year long **except for holiday weekends**."
  - **Extended Relief** — "This **fully accessible** home accommodates **up to five people of
    any age**. Flexible, extended respite is offered year round except for holidays."
  - **Adult Retreat** — "Offers **adults respite in an apartment setting two weekends per
    month**. We focus on developing independent living skills…"
  ⚠ Note the **change since the 2024 registry snapshot**: the archived respiteservices listing
  named *Adult Retreat, Glenroy – Weekend Relief, Summer Leisure Program, Trafalgar – Parent
  Relief*. The live site names *Children's Relief, Extended Relief, Adult Retreat*. **Both sides
  quoted. Glenroy and Trafalgar are almost certainly the same two homes renamed by function
  rather than by street — but that is an inference, not a sourced fact.** Do not print the old
  house names as current.
- **Ages:** all ages (children's stream <18; Adult Retreat adults; Extended Relief any age).
- **Cost:** not published on the respite page. A separate **Fee For Service** stream exists:
  "If you have **passport dollars or personal funds** to purchase services contact Community
  Living London" — purchasable items listed: Person Centered Planning, **In Home Support**,
  Employment Services, Skill Development and Lifelong Learning Classes, Club at the Hub.
- **Other CLL services:** Accommodation Services (190 Adelaide St S) · Employment Services ·
  Person Centered Planning · **Child & Youth Services** (incl. a **Family Support** programme —
  "Our Family Support Workers assist with advocacy, planning, and linking to community and
  government resources" — and a **Summer Leisure Program**) · **Community Access Services**
  (day programmes at named centres — see the eligibility trap below) · Snoezelen ·
  Augmentative Communication.
- ⚠ **AN ELIGIBILITY TRAP INSIDE CLL'S DAY PROGRAMMES, quoted:** "**Horton Access:** Shared
  space with the Horton Street Senior's Centre located in Central London. **People must meet the
  criteria of 45 years and older**, able to fit in with an aging population and able to navigate
  between activities with minimal support. **Participants must purchase a membership for the
  Horton Street Senior's Centre**…" — a 45+ floor AND a paid third-party membership, on a page
  that otherwise reads as open to all adults. Other centres: **Ford Access** (north-west London;
  wet and dry Snoezelen, Augmentative Communication room, woodworking; staff ratios 1:4, 1:2,
  1:1) and **The Hub** at the Centre of Learning and Innovation (central-east London; ⚠ "people
  must be able to **navigate around the building** to get from one activity to the next with
  **minimal assistance**" — a mobility/independence floor).
- **URLs:** `https://www.cll.on.ca/respite-services` **LOADED-OK** 200, 47,333 b ·
  `/services` **LOADED-OK** 200 · `/community-services` **LOADED-OK** 200, 52,900 b ·
  `/child-youth-services` **LOADED-OK** 200 · `/fee-for-service` **LOADED-OK** 200 ·
  `/contact` **LOADED-OK** 200 · `sitemap.xml` **LOADED-OK** (43 pages).
  ⚠ `https://www.communitylivinglondon.ca/` returns a **200 with a 114-byte body** — a parked
  stub, not the site. **Never store it.** The real domain is `cll.on.ca`.
- **Contact:** **190 Adelaide St. S, London, ON N5Z 3L1** · **519-686-3000** · **info@cll.on.ca**
  · Executive Director **Michelle Palmer** ext. 330, michelle.palmer@cll.on.ca, **after-hours
  cell 519-670-6504** · Accommodations **John McVeigh** ext. 345 · Community Services **Laurie
  Baker** ext. 333 · Quality Assurance Maureen Tomchick. (From `cll.on.ca/contact`.)
  Charitable # **10808 7222 RR0001**.
- **Currency evidence:** ⚠ **the site footer says "© 2023 Community Living London"** — weaker
  than most here. Corroborated live by an independent index (Healthline "Community Living London
  - Accommodation Services, 190 Adelaide St S, 519-686-3000") and by a **2026 event listing**
  ("Community in Motion: The Serious(ly) Fun Run") in its own nav.
- **Confidence:** **HIGH** on existence and services; **MEDIUM** on currency of the respite
  detail (2023 footer + a changed programme list vs 2024).
- **Already carried?** No.

### ⭐ CANDIDATE 19 — **Hutton House — "Day Break" day respite** ⚠ funded by Ontario Health atHome, NOT MCCSS
- **What it is:** A weekday day-respite programme for young adults with complex needs, at a
  dedicated accessible building.
- **Disability hook (quoted):** "Our respite care program, **Day Break** is an individualized
  program for **young adults with complex needs**. Day Break provides opportunities for
  individuals to be more involved in the community. **It will also give families respite time
  for other activities.**"
- **🔑 THE FUNDING MECHANISM IS THE FINDING AND IT IS NOT WHAT ANYONE EXPECTS:**
  > "Individuals can attend Day Break **up to 20 hours of funding per week through Ontario
  > Health @Home**. **Additional hours may be available for a fee through Hutton House. Fee for
  > service is offered if space is available.**"
  So this day-respite is bought with **home-care hours**, not Passport and not SSAH. A family
  told "respite comes from DSO" will never find it. (Hutton House is nonetheless on the DSO
  MCCSS register — it runs other MCCSS-funded streams.)
- **Ages:** "young adults" — no numeric bound published.
- **Cost:** free up to the OH-atHome allocation; **fee-for-service beyond that, amount not
  published**.
- **Published limits, quoted:** "Day Break is a program that runs **Monday thru Friday 9am to
  4pm**." · "**Individuals are responsible for their own lunch and transportation to and from
  Hutton House.**" · there is a **waitlist** ("New to Us - Get Added to the Waitlist!").
- **The facility (useful for a family judging fit):** "140 Ann Street near downtown London …
  Day Break has its **own wheelchair-accessible van**" for outings; on site — "Two large
  accessible bathrooms · Open leisure areas · **Lifts and lift tracks throughout** · A computer
  lab · **Snoezelen room** · **Spa room** · Games and crafts area · Large, open kitchen ·
  Community garden."
- **Hutton House's other programmes:** Employment Services ("individuals with disabilities **and
  mental health barriers**") · Adult Education · Creative Arts/ARTworks/Fitness · **LIFEworks**
  life skills · Community Pottery Classes · urban agriculture (The ORCHARD, PATCH ED, The PATCH,
  Nathan's Urban Farm at The Grove).
- **Sites, enumerated from its own Locations page (all in London):** Main Building **654
  Wonderland Rd N, N6H 3E5** (ARTworks, Pottery, LIFEworks, Fitness, Nutrition, Admin) ·
  Learning Center **499 Hill St, N6B 1E8** ("**We've moved!**" — Employment Services + Adult
  Education) · **Respite Care 140 Ann St, N6A 1R3** (Day Break) · Employment Innovation Hub
  **379 Dundas Street, Suite 210, N6B 1V5** · The Grove at Western Fair **900 King Street,
  N5W 5K3** · The PATCH – Cavendish Community Food Hub **136 Cavendish Crescent, N6H 1B7**.
  ⚠ The "We've moved" note means **any older Hutton House address for Employment Services is
  stale**.
- **Catchment:** ⚠ **not published.** All six sites are in the City of London; nothing says
  whether a Middlesex family can attend. Named gap.
- **URLs:** `https://www.huttonhouse.com/respite` **LOADED-OK** 200, 51,691 b · `/about`
  **LOADED-OK** 200 · `/programs` **LOADED-OK** 200 · `/locations` **LOADED-OK** 200 ·
  `sitemap.xml` **LOADED-OK** (38 pages).
- **Contact:** **519-472-6381** · **hhservices@huttonhouse.com** · 654 Wonderland Road North.
  Registered Charitable **#108071861RR0001**.
- **Currency evidence:** its sitemap carries **"Golf Tournament Registration 2026"** and
  "**Welcoming Our New Executive Director**" (with a sibling page "Celebrating the Retirement of
  Executive Director Jeanette Dutot") plus a **2025 Holiday Party** event — i.e. a live,
  currently-maintained site with a leadership transition in progress.
  ⚠ **Do not print a Hutton House Executive Director's name — it changed recently.**
- **Confidence:** **HIGH** on the programme; **catchment unknown**.
- **Already carried?** No. `grep -i "Hutton"` → 0.

---
## §3b ⭐⭐⭐ THE HOSPITAL DUAL-DIAGNOSIS QUESTION: **SETTLED — IT EXISTS, AND IT IS AT ST. JOSEPH'S**
I said above I could not settle this. I then found the route that settles it: the South West
Healthline's taxonomy node **"Mental Health for People with Developmental Disabilities"**
(`listServices.aspx?id=10273&region=London`) — a node I reached by enumerating the index's
taxonomy tree from its homepage (`listCategories.aspx?id=10014` → 22 child nodes), **not** by
keyword search. **Node 10273, scoped to London and Middlesex, returns exactly three records and
I read all three.**

### ⭐⭐ CANDIDATE 20 — **St. Joseph's Health Care London — Parkwood Institute — Dual Diagnosis Program**
- **What it is:** A **12-bed specialist inpatient unit** plus an **Outreach and Consultation
  Team**, for adults who have BOTH a developmental disability and a mental illness.
- **Who runs it:** St. Joseph's Health Care London (hospital), at Parkwood Institute Mental
  Health Care Building. **Hospital-tier, OHIP-funded — not MCCSS**, which is exactly why it is
  invisible on the DSO agency register.
- **Which municipalities:** all nine and beyond.
- **Catchment (source's words):** **"Area Served: Southwestern Ontario."** And the programme's
  own About text: "The Dual Diagnosis Program offers professional **multi-sensory** assessments
  and treatments for patients **across Southwestern Ontario**."
- **Disability hook (quoted eligibility prose — this is the exact test):**
  > "**Eligibility / Target Population: Adults 18-64 years, with both a developmental disability
  > and diagnosed mental illness or symptoms consistent with mental illness**"
  ⚠ **The 18–64 band sits precisely inside this project's 0–65 Care Receiver scope.**
- **Ages:** **18–64.**
- **Cost:** **"Fees: Covered by OHIP."**
- **How to apply:** "**Call \* medical referral required**" — **Referral/Program Admission,
  Coordinated Access Team: 519-631-6568 ext 48000.**
- **Service detail, quoted:** "**12-bed inpatient unit** provides specialized (multisensory)
  assessment, treatment, rehabilitation and support services. **Outreach and Consultation
  Team** – Provides consultation, assessment and treatment support in multiple settings *
  settings include onsite ambulatory clinics, community settings, **family and group homes**,
  and telephone support"
- **Address:** Finch Family Mental Health Care, **550 Wellington Rd, G5, London** (Wellington Rd
  & Commissioners Rd E), London (South). **Wheelchair accessible.**
  Visiting hours published: Mon–Fri admin 8am–4pm; **visiting daily 1pm–8:30pm including
  weekends**.
- **Second listed number:** 519-455-5110 ext 47697 (from the node listing).
- **URLs:** `https://www.southwesthealthline.ca/displayService.aspx?id=14655` **LOADED-OK**
  (200, 19,647 b). ⚠ I did NOT load `sjhc.london.on.ca` itself — the first-party hospital page
  is an open leg (see open items). This record is an **index**, so per the brief it is STRONG
  for existence/catchment and would normally be WEAK for currency — **except that this one
  carries "This information was last completely updated on August 20, 2026", i.e. the day
  before I read it.** That is unusually strong for an index record and I am treating it as
  medium-strong currency, not weak.
- **Confidence:** **HIGH** on existence, eligibility, ages, cost and referral route;
  **MEDIUM** until a first-party St. Joseph's page corroborates.
- **Already carried?** No. `grep -i Parkwood` → 0; `grep -i "St. Joseph"` → 6 hits, all
  Hamilton/other-area St. Joseph's bodies.

### ⭐⭐ CANDIDATE 21 — **CPRI — Dual Diagnosis Behaviour and Anxiety Clinic (DDBAC)** (children's side)
- **What it is:** Assessment and treatment for **children and youth** with a developmental
  disability AND mental-health concerns, at the Child and Parent Resource Institute in London.
- **Who runs it:** Child and Parent Resource Institute (CPRI) — **a provincially-operated
  MCCSS facility physically located in London**.
- **Catchment (source's words):** **"Area Served: Ontario."** ⚠ So it is a **provincial**
  facility that happens to sit in this service area — in scope per the brief's "bodies serving
  it from outside" rule, but it should be authored as provincial-with-a-London-site, not as a
  London-only body.
- **Disability hook (quoted):** "**Eligibility / Target Population: Children 2-18 years with a
  developmental disability and mental health concerns, behaviour problems, or emotional
  disorders.**" Service: "Assessment and treatment of children and youth with a developmental
  disability and mental health concerns \* clinicians meet with parent/caregiver and child to
  discuss needs and concerns, and create service plan."
- **Ages:** **2–18.**
- **How to apply:** "**Fill out outpatient referral form \* must be signed by child's doctor.**"
- **Address:** **600 Sanatorium Rd, London, ON N6H 3W7** (Sanatorium Rd & Oxford St W), London
  (West). **Wheelchair accessible.** Office Mon–Fri 8:30am–5pm. **519-858-2774.**
- **Languages:** English \* French — "French website \* French interpretation available upon
  request".
- **Currency:** record "last **completely** updated on **August 7, 2026**".
- **URLs:** `https://www.southwesthealthline.ca/displayService.aspx?id=12654` **LOADED-OK** (200,
  16,713 b). First-party cpri.ca not loaded — open leg.
- **Confidence:** **MEDIUM-HIGH** (index-sourced, freshly dated, but no first-party leg).
- **Already carried?** No. `grep -i CPRI` → 0.
- 🔑 **CPRI is the children's answer where RSA is the adults' answer (RSA is 18+).** Together
  they close the age gap this file otherwise had.

### RSA — the index record adds four facts its own website does not publish
`https://www.southwesthealthline.ca/displayService.aspx?id=14356` **LOADED-OK** (200, 18,476 b),
"last completely updated on **August 10, 2026**":
1. **🔑 RSA HAS A LONDON SATELLITE OFFICE.** "Head Office located in Woodstock. **Satellite
   offices located in Windsor, Chatham, London and Walkerton.**" So a London-Middlesex family
   is not being sent to Woodstock for everything.
2. **Cost, stated:** "**Fees: Free for people residing in catchment area.**" (Not on rsa's site.)
3. **Catchment enumerated by county:** "**Area Served: Oxford, Elgin, Perth, Huron, Middlesex,
   Essex, Kent, Lambton, Grey and Bruce Counties.**" ⚠ Note it names **Middlesex** but not
   "London" separately — read as the county-plus-city unit, consistent with CNSC's own list
   which names both.
4. **Named executive + direct line:** "**Jason Young - Director, 519-421-4248 ext 7216 \*
   jyoung@woodstockhospital.ca**"; head office **333 Athlone Ave, Unit 201, Woodstock, ON
   N4V 0B8**; wheelchair accessible with elevator; Mon–Fri 8:30–4:30.
   Application: "**Call Developmental Services Ontario 1-855-437-6797**" — consistent with the
   FAQ's DSO gate.
   Eligibility: "**Adults 18 years and older with a developmental disability or dual diagnosis
   (mental and developmental disability) and their families \* supporting agencies**".

---
## §1d THREE MORE PROVIDERS THE DSO REGISTER DOES **NOT** CARRY — found by taxonomy enumeration
Node `10929` (**Respite Care for Children with Disabilities**, region=London) and node `10276`
(**Respite Care Facilities for Adults with Disabilities**, region=London) each returned records
that are absent from the DSO MCCSS register — because they are not MCCSS adult-DS partner
agencies. **This is the payoff of driving the taxonomy instead of trusting one register.**

- ⭐ **CANDIDATE 22 — Parents of Technologically Dependent Children of Ontario — "Kids Country
  Club"**, 87 Chestnut Hill, London, ON N6K 4J7, **519-473-1598**. 🔑 **This finally names the
  operator of "Kids Country Club"**, which appeared on the 2023 respiteservices London/Middlesex
  partner list with no parent organisation attached. **Already carried? No** (grep 0).
- ⭐ **CANDIDATE 23 — Bluewater Respite**, 30 Clarendon Cres, Suite 24, London, ON N6C 5Y1,
  **226-962-0420**. Not on the DSO register, not on the 2023 respite partner list. **New to
  every source I hold.** **Already carried? No** (grep 0).
- ⭐ **CANDIDATE 24 — Merrymount Family Support and Crisis Centre — Child Mental Wellness
  Program**, 1064 Colborne St, London, ON N6A 4B3, **519-434-6848 ext 300**. **Already carried?
  No** (grep 0). ⚠ Disability hook not yet verified — it is indexed under children's respite but
  its name is generic family-crisis. **Read its eligibility before shipping.**
- ⚠ **DUPLICATE RISK — "Recreational Respite", Alliston, ON, 1-877-855-7070** appears on BOTH
  respite nodes under the heading "**These services are located outside of London and Middlesex,
  but provide service to London and Middlesex**". Our `data/programs.csv` **already carries a
  Recreational Respite row** (with a detailed note about its four seasonal intakes and a
  `/respite/overnight` slug), authored under a Simcoe-area pass. **Action: extend that row's
  catchment to London-Middlesex; do NOT author a second one.**

### ⚠ KARIS — the precise action, both sides quoted
- **What the register says:** the DSO London–Middlesex list carries "**Karis Disability
  Services – London**"; the Healthline node 10882 gives the site as "**Karis Disability
  Services - South District Office, 4053 Meadowbrook Dr, Unit 114, London, ON N6L 1E9,
  519-652-3663**".
- **What we carry:** `loc_karis`, address "2972 Islington Ave, Unit 2-5, Toronto, ON",
  416-633-0614, districts field "Central (Toronto, Simcoe & York) · West (Halton-Peel,
  Hamilton-Niagara & Waterloo-Wellington) · **plus Central East, East, North and South
  districts**", verified 2026-08-20.
- **The difference:** our row already ANTICIPATES a South district but carries no London
  municipalities and no South District address or phone. **This is an EXTENSION with concrete
  new contact data, not a correction and not a new org.** London sits in Karis's **South
  District**.

### Addresses harvested for the remaining register agencies (Healthline node 10882, region=London, "located in", read in full — 10 records)
All **LOADED-OK** from `https://www.southwesthealthline.ca/listServices.aspx?id=10882&region=London`
(200, 19,154 b), © 2026. Each is on the DSO register too, so this is the two-source leg:
| Agency | Address | Phone |
|---|---|---|
| **Alice Saddy Association** | 457 King St, London, ON N6B 1S8 | 519-433-2801 |
| Community Living London | 190 Adelaide St S, London, ON N5Z 3L1 | 519-686-3000 |
| Crest Support Services | 13570 Elginfield Rd, Lucan, ON N0M 2J0 | 519-227-6766 |
| **Forward House of London** | Westmount Shopping Centre, 785 Wonderland Rd S, Suite 229, London, ON N6K 1M6 | 519-455-0020 |
| **Humana Community Services – Developmental Services** | 371 Princess Ave, London, ON N6B 2A7 | 519-435-1099 |
| Karis Disability Services – South District Office | 4053 Meadowbrook Dr, Unit 114, London, ON N6L 1E9 | 519-652-3663 |
| **L'Arche London** | 4448 Colonel Talbot Rd, London, ON N6P 1B6 | 519-652-9778 |
| Middlesex Community Living | 82 Front St W, Strathroy, ON N7G 1X7 | 519-245-1301 |
| Quad County Support Services | 195 Wellington St, Wardsville, ON N0L 2N0 | 519-693-4812 |
| Developmental Services Ontario | (no address in record) | — |

⚠ **A TRAP I ALMOST FELL INTO AND AM RECORDING SO NOBODY ELSE DOES.** I resolved "Forward House
of London" to the domain **`forwardhouse.ca`** on a plain domain guess — it returns HTTP 200 and
looks plausible. **It is the WRONG ORGANISATION.** `forwardhouse.ca` is a faith-based
**transitional housing programme for men** (its sitemap: `/serving-those-in-need/transitional-
housing-for-men/`, `/who-we-are/our-statement-of-faith/`). The DS agency "Forward House of
London" is at **Westmount Shopping Centre, 785 Wonderland Rd S, Suite 229, 519-455-0020** — a
completely different address and service. **Never store forwardhouse.ca against this agency.**
This is the brief's test-4 failure mode (name looks right, service is not) reached through a
domain guess instead of a page.

### Short blocks for the remaining register agencies (own-site leg done, catchment weak)
- **Alice Saddy Association** — `https://www.alicesaddy.com/ourservices` **LOADED-OK** (200,
  44,494 b); sitemap **LOADED-OK** (16 pages). "We provide **person-directed supports for people
  with developmental disabilities**." **Since 1973 the focus has been supported independent
  living: "Do you operate group homes? Since 1973, our focus has been on supported independent
  living… While we don't provide group home living, we do support people to find secure housing.
  We work closely with London/Middlesex Housing Authority."** Support intensity: "**from a few
  hours a week to 24-hours a day**." Also runs a **"Share Your Home Program"** — ⚠ **a THIRD
  host-family/shared-living programme in this area**, alongside VON's Familyhome and Middlesex
  Community Living's Host Family. Route: "Families must apply through **Developmental Services
  Ontario**." Catchment not published. **Already carried? No.**
- **Humana Community Services** — `https://www.humanacs.org/adult-developmental-services`
  **LOADED-OK** (200, 35,746 b); sitemap **LOADED-OK**. "Humana Community Services provides
  **community residential living, supported independent living, and community-based services for
  transition-age youth and adults with developmental disabilities, and mental health
  challenges**… Programs are funded through the **Ministry of Children, Community and Social
  Services (MCCSS)**. **Passport funding is also provided to individuals to assist with
  recreation and leisure**…" It also runs **Children & Youth Mental Health** and a **Transition
  Age** stream and **fostering** — i.e. it spans the 18-transition, which is a high-value shape.
  ⚠ Domain trap: `humanacommunityservices.ca` and `humanacs.ca` **do not resolve**; the live
  domain is **humanacs.org**. **Already carried? No.**
- **L'Arche London** — `https://larchelondon.ca/about-larche/about-us/` **LOADED-OK** (200,
  110,657 b). "L'Arche London is a not-for-profit organization supporting **people with
  intellectual disabilities** and creating community through our **homes and day programs**."
  Charitable registration **891835241 RR0001**; footer "© 2026". Address 4448 Colonel Talbot Rd
  (Healthline), 519-652-9778. ⚠ **`larchelondon.org` does not resolve — the domain is
  `larchelondon.ca`.** ⚠ **`larchelondon.ca/our-homes-and-programs/` currently renders L'ARCHE
  CAPE BRETON's content** ("L'Arche Cape Breton 6 homes are located in Iron Mines and
  Orangedale…") — a live cross-community content bug on their own site. **Do not scrape homes or
  programme names from that page; they are the wrong community's.** **Already carried?** ⚠ Our
  data carries **`loc_larche_hamilton`** — same federation, different member community and
  different charity number. **New org, not a duplicate.**
- **Family Service Thames Valley (FSTV)** — `https://fstv.ca/developmental-services/`,
  `/passport-program-services/`, `/family-services/` all **LOADED-OK** (200, ~20 KB each);
  `page-sitemap.xml` **LOADED-OK**. Its DS arm is the **Community Integration Program**:
  "supports **children, adults and their families who have a developmental disability**. We help
  link people to community resources, support planning and advocacy, and provide limited
  non-financial support." Two streams: **Individual Services** — "Supporting **adults** who have
  a developmental disability with community referrals, advocacy, **crisis management**, life
  planning, and **support through the criminal justice process**" (this is the APSW function) —
  and **Family Services** — "Supporting **families who have a child** with a developmental
  disability to link to natural community supports, crisis and case management, and referrals."
  **Direct line for the Family Support Worker: "Please call 519-433-0183 x 8512."**
  🔑 **Passport routing, verbatim, and it corroborates CSCN from a third source:** "If you
  currently have Passport funding and are looking for **coordination support**, please contact
  **Community Services Coordination Network (CSCN) at 1-877-480-2726. We receive referrals
  through CSCN.**" Address **500 South Street, Suite 2, London, ON N6B 1C3**; 519-433-0183;
  reception@fstv.ca. ⚠ `familyservicethamesvalley.com/.ca` **do not resolve** — domain is
  **fstv.ca**. **Already carried?** No — the 24 "Family Service" grep hits are Family Service
  Toronto and Family Service Perth-Huron.
- **PHSS (Participation House Support Services – London & Area)** —
  `https://www.phsscommunity.com/options-for-support/` **LOADED-OK** (200, 305,660 b).
  🔑 **Two facts that change how a family reaches it, both verbatim:**
  > "We **do not have our own waitlist or intake**. We are only able to provide supports and
  > services to individuals through the **Development Services Ontario (DSO)** and **Ontario
  > Health atHome (OHAH)** waitlists. Note: This does **not** include our **fee-for-service day
  > supports at Community Place North**, which we **can intake directly**."
  and
  > "**Agency coordinators may refer to PHSS as 'Participation House London' in their systems.**"
  ⚠ **That alias is a landmine given our data already holds Participation House Toronto and
  Participation House Markham.** Three unrelated corporations, one name. Store the alias
  explicitly so an answer never merges them.
  Funding: "PHSS is funded through **Ministry of Children, Community and Social Services (MCCSS)
  and the Ministry of Health**." Honest caveat published: "neither Development Services Ontario
  or Ontario Health atHome **can make placement promises**."
  Healthline gives three separate PHSS service records for London-Middlesex: **Assisted Living**,
  **Day Respite and Adult Day Program**, and **Overnight Respite Services** — all at
  **620 Colborne St, Unit 101, London, ON N6B 3R9, 519-660-6635**; info@phsscommunity.com;
  footer "© 2025 PHSS". **Already carried?** No (the Toronto/Markham rows are different orgs).

---
## §1e DAY PROGRAMS & COMMUNITY PARTICIPATION — ⚠ THE COUNTY ONES EXIST AND THEY RUN ON **ONTARIO HEALTH atHOME**, NOT MCCSS
Enumerated from Healthline node **10347 "Adult Day Programs", region=London** (12 records, all
read) and node **10883 "Community Support Services", region=London**, plus node **10296
"Independent Living Supports"**. Each individual record below was opened; the fees, ages and
areas-served are quoted from the record, not from the listing line.

### ⭐⭐ CANDIDATE 25 — **VON Middlesex-Elgin, Middlesex-STRATHROY Office — Adult Day Program + 3 overnight respite beds**
🔑 **VON has TWO county offices I did not know about from von.ca — Strathroy and Dorchester.**
That materially changes the catchment caveat I raised earlier.
- **Address:** **274 Head St N, Strathroy, ON N7G 4L7** (Head St N & Kittridge Ave E) ·
  **519-245-3170** · Wheelchair accessible · Admin Mon–Fri 8am–4pm · Program Supervisor
  **Meghan Lee**.
- **Catchment (source's words):** **"Area Served: Strathroy ; Adelaide-Metcalfe (Rural
  Middlesex) and area"** — ⚠ **the ONLY source in this entire sweep that names
  Adelaide-Metcalfe.**
- **Disability hook (quoted eligibility):** "**Older adults and adults with disabilities, who
  need physical, social, or emotional supports** \* Ontario Health atHome care coordinators
  assess the needs of applicants" — **not seniors-only, so in scope**, but mixed-population.
- **🔑 THREE OVERNIGHT RESPITE BEDS, quoted:** "**Three overnight respite beds available for
  registered clients (four times per month)** \* **Snoezelen room** used by day program and
  overnight respite clients". Service details flag: Overnight Respite · Meal · Medication
  Assistance · Mobility Assistance · Incontinence · **Secured Environment** · Transportation.
- **Cost:** "**Set fee per day \* additional fee for transportation and bathing**" (amount not
  published in this record).
- **How to apply:** "**Contact the Ontario Health atHome South West area**" — ⚠ **not DSO.**
- **Currency:** record "last completely updated on **September 24, 2025**".
- **URL:** `https://www.southwesthealthline.ca/displayService.aspx?id=10848` **LOADED-OK** (200,
  19,400 b). **Already carried?** No.

### ⭐ CANDIDATE 26 — **VON Middlesex-Elgin, Middlesex-DORCHESTER Office — Adult Day Program**
- **Address:** **Dorchester Community Centre, 2066 Dorchester Rd, Dorchester, ON N0L 1G2** ·
  **519-268-7028**. **Dorchester is in THAMES CENTRE** — another of the eight.
- **URL:** `…displayService.aspx?id=10847` (listed; record not individually opened — flagged).
- **Confidence:** MEDIUM (listing-level only). **Already carried?** No.

### ⭐⭐ CANDIDATE 27 — **Four Counties Health Services — Community Support Services — Adult Day Away Program (NEWBURY)**
🔑 **A programme physically in Newbury — the hardest municipality in this area to serve — with a
published $13/day fee.**
- **Address:** **1824 Concession Dr, Newbury, ON N0L 1Z0** (Middlesex County St 14 & County St
  11); the record's own Location field says **"Southwest Middlesex"**. **519-693-4441 ext 2443**
  (ext 2478 for the parent Community Support Services). Wheelchair accessible.
- **Hours:** **Wed and Thu 10am–3pm** only.
- **Catchment (source's words):** "**Area Served: Chatham-Kent ; Elgin County ; Lambton County ;
  Middlesex County and area**" — county-wide, and it straddles the Chatham-Kent line, which is
  relevant to Phase A's unresolved Newbury/Erie-St-Clair question.
- **Disability hook (quoted eligibility):** "**Older adults and adults with disabilities, who
  need physical, social, or emotional supports** \* care coordinators assess the needs of
  applicants." Mixed population; in scope but not disability-only.
- **Cost:** **"$13 per day \* additional fee for transportation"**; "Whirlpool bath available for
  an additional fee"; "Wheelchair accessible, door-to-door service for an additional fee".
- **What you get:** "friendship and leisure activities · personal care · counseling · exercise
  program · outings and recreational activities weather permitting · blood pressure checks and
  weight monitoring"; "**caregivers are given respite**, support information and appropriate
  agency referral"; "Hot meals with supervision".
- **How to apply:** "**Contact Ontario Health atHome South West area**". Coordinator **Amanda
  Starling, amanda.starling@mha.tvh.ca** (⚠ note the `@mha.tvh.ca` domain — Four Counties is
  part of the **Middlesex Hospital Alliance / Thames Valley** family).
- **Currency:** record "last completely updated on **October 21, 2025**".
- **URL:** `…displayService.aspx?id=11125` **LOADED-OK** (200, 19,372 b). **Already carried?** No.

### ⭐ CANDIDATE 28 — **Craigwiel Gardens — Adult Day Programs (AILSA CRAIG)**
- **Address:** **221 Ailsa Craig Main St, RR 1, Ailsa Craig, ON N0M 1A0** — **North Middlesex** —
  **519-293-3215**. Two records: the general Adult Day Programs and an **"Alzheimer's and
  Special Needs Program"**.
- **Confidence:** MEDIUM (listing-level; individual records not opened). ⚠ The "Alzheimer's"
  framing means the **eligibility must be read before shipping** — it may be seniors-only, which
  is out of scope. **Named gap.** **Already carried?** No.

### ⭐ CANDIDATE 29 — **Dale Brain Injury Services — Group Services** (ABI, self-referral accepted)
- **What it is:** "Group programming for **adults with an acquired brain injury** … social,
  recreational, wellness, skill building, exercise, and therapeutic activities \* services
  available on a **short-term, transitional, or life-long basis**." Named site: "**Nigel and
  Rhonda Gilby Centre for New Tomorrows** – London-based adult day program for adults with an
  acquired brain injury \* **Life After Stroke** specialized day program \* variety of group
  services offered **five days a week with occasional evening and weekend activities**".
- **Disability hook (quoted eligibility, and it is a demanding one — read it before referring):**
  "**Adults 18 years and older with an acquired brain injury** \* must be **medically stable** \*
  must [have] identified rehabilitation or quality of life goals \* must have needs that can be
  address[ed] through group programming \* must have demonstrated **ability to learn and/or
  benefit from staff interventions** \* must be able to appropriately contribute, participate,
  and benefit in a group services setting \* must meet **at least one** of the following:
  potential to improve through the rehabilitation process · **caregiver requires respite** ·
  requires support to maintain or increase quality of life"
  🔑 **"caregiver requires respite" is an explicit qualifying route** — that is exactly the kind
  of clause a family never finds.
- **🔑 SELF-REFERRAL, with a county-specific number:** "Accepts referrals from Ontario Health
  atHome care coordinators and hospitals. **Self-referrals** and referrals from physicians and
  other professionals not associated with a hospital: Call for services in the following
  counties: **London Middlesex: 519-673-6617**; Oxford 1-888-866-7518; Grey Bruce 1-833-659-5491;
  Huron Perth 1-844-482-7800; Elgin 1-888-866-7527."
- **Address:** 345 Saskatoon St, London, ON N5W 4R4 · 519-668-0023 (ext 1126 group services) ·
  Mon–Fri 10am–4pm · Manager of Group Services **Kim Hathaway, ext 342, kimk@daleservices.on.ca**.
- **Cost:** "Set fees" (amount not published). **Area Served: "London and area."**
- **Languages:** English \* French, interpretation on request.
- **URL:** `…displayService.aspx?id=12042` **LOADED-OK** (200, 18,713 b). **Already carried?** No.

### 🔑 A ROUTING NUMBER WORTH A ROW OF ITS OWN
**519-673-6617** appears as (a) the phone for "**London Middlesex Community Support Services
Network**" (listed on nodes 10347, 10883 AND 10296) and (b) Dale Brain Injury Services' own
**London-Middlesex self-referral line**. It looks like a **shared community-support-services
intake line for London and Middlesex**. I did not confirm what sits behind it. **High-value
open lead.**

### ⚠⚠ A TRAP: THE SALVATION ARMY LONDON VILLAGE HAS **TWO** ADULT DAY PROGRAMS AND ONLY ONE IS IN SCOPE
Both sides quoted, because collapsing them would send a 30-year-old with a developmental
disability into a dementia programme:
- **IN SCOPE** — the **Respite Program's Adult Day Program** (record 14414): "Offered weekdays
  for **adults who have graduated high school**…"; population "**Children and adults 5 years and
  older with a developmental disability**"; phone **519-455-4810**; supervisors Ray Boersma /
  Kara Walls.
- **OUT OF SCOPE** — a separate **Adult Day Program** (record 10784): "social/recreational
  supports in a group setting for **older adults with Alzheimer's disease or related dementia,
  frail elderly and/or chronic illness**"; eligibility "**Older adults and people with
  dementia**"; **$15 per day**; phone **519-455-5177**; Program Director Sherry Rowland,
  supervisors Suzanne Bowen / Katelyn Rozenveld; apply via **Ontario Health atHome**.
  ⚠ Its description does say "**inclusive programming with adults with a developmental
  disability**" — i.e. the two programmes share activities — but the **eligibility line is the
  filter, and it is dementia/older adults.** Same campus, same address, different phone,
  different funder route, different population.

### Other bodies surfaced on node 10883 (Community Support Services, region=London) worth routing to other modalities
Not written up here because they are not MCCSS adult-DS bodies, but they are real, in-area and
disability-relevant, and no other finder may reach them:
- **Cheshire Independent Living Services — 1111 Elias St, Unit 2, London, ON N5W 5L1,
  519-439-4246 ext 310.** 🔑 **This RESOLVES an open question in our own data.** A Hamilton note
  in `local_resources.csv` records that "Cheshire Independent Living Services" is **NOT** an
  alias of Thrive Group and that the claim was unevidenced. **That rejection was correct — and
  the reason is that Cheshire is a LONDON organisation.** Both sides quoted: our note says the
  alias "is NOT evidenced — the org's own WordPress search API returns an empty array for it";
  the Healthline shows a live London body of that exact name at an Elias St address.
  **Action: keep the Hamilton rejection, and author Cheshire as a London body.**
- **Alzheimer Society Southwest Partners – Middlesex Office** (435 Windermere Rd, 519-680-2404)
  — likely 65+, check.
- **BGC London** (184 Horton St E, 519-434-9114) · **Canadian Hearing Services – London Region**
  (301 Oxford St W Unit 4, 1-866-518-0000) · **London InterCommunity Health Centre** (659 Dundas
  St, 519-660-0874) · **Meals on Wheels London** (356 Queens Ave, 519-660-1430).
- **McCormick Care Group / McCormick Dementia Services** and **Dearness Home** — **seniors/
  dementia, OUT OF SCOPE per the brief**, noted so nobody re-sweeps them.

### ⭐ CANDIDATE 30 — **New Frontiers Support Services — London Middlesex**
- **What it is:** "**Residential supports including group living and semi-independent living
  options** \* recreational activities \* level and duration of support varies according to
  personal needs." Own site: "**Founded in 1990**, we promote, encourage and support persons
  with disabilities by offering programs and services such as **residential support, employment
  training, recreational programs, training in daily living skills, life management, educational
  and social integration programs, counselling and support in individual development**…"
- **Catchment (source's words):** **"Area Served: London."** ⚠ Despite the corporate name
  "London Middlesex", the index record scopes the SERVICE to London.
- **Disability hook (quoted):** "**Eligibility / Target Population: Adults with a developmental
  disability.**"
- **How to apply:** "**Call Developmental Services Ontario South West Region at
  1-855-437-6797.**"
- **Contact:** **557 Southdale Rd E, Suite 100, London, ON N6E 1A2** · **519-439-8000** ·
  charitable BN **135633147RR0001**.
- **URLs:** `https://www.nfss.ca/` **LOADED-OK** (200, 27,516 b — thin brochure site: Home /
  Who We Are / Guiding Principles / Contact Us, **no services page**) ·
  `https://www.southwesthealthline.ca/displayService.aspx?id=13885` **LOADED-OK** (200, 15,735 b,
  "last completely updated on **February 19, 2026**"). ⚠ `newfrontiers.on.ca`,
  `newfrontiers.ca`, `newfrontierssupportservices.ca` **all fail to resolve** — the domain is
  **nfss.ca**.
- **⚠ A NAME COLLISION A VERIFIER MUST CHECK, both sides quoted:** the NFSS record names
  "**Michelle Palmer - Executive Director**" and the search index surfaces
  **michelle.palmer@nfss.ca**; **Community Living London's own contact page** also names
  "**Michelle Palmer, Executive Director, michelle.palmer@cll.on.ca**". Two agencies, one
  Executive Director name, two different email domains. This is either (a) a genuine shared
  executive / shared-services arrangement — plausible, since CLL's own finance contact is
  `Raid.Nazzali@myCTS.ca`, a third-party back office — or (b) a stale index record. **Do not
  print an ED name for either agency until this is settled.**
- **Confidence:** **HIGH** on existence/eligibility/route; **MEDIUM** on leadership and on
  whether it serves the county.
- **Already carried?** No.

---
## OPEN ITEMS — named gaps, not unfinished work
1. **Crest Support Services' own catchment sentence.** I quoted its four service communities
   (Ilderton, Ailsa Craig, Granton, Lucan) but it never states a catchment boundary. Phone
   519-227-6766.
2. **The first-party St. Joseph's / Parkwood Dual Diagnosis page.** I have the Healthline record
   (updated 2026-08-20) but never loaded `sjhc.london.on.ca`. One fetch closes it.
3. **CPRI's own site** (`cpri.ca`) — same: index-only.
4. **RSA's London satellite office address.** The Healthline record says a London satellite
   exists; neither source gives its address.
5. **What sits behind 519-673-6617** ("London Middlesex Community Support Services Network" /
   Dale's London-Middlesex self-referral line). Record `displayService.aspx?id=192067` exists
   and I did not open it.
6. **Craigwiel Gardens (Ailsa Craig) eligibility** — may be seniors/dementia-only, i.e. out of
   scope. Record `id=11810` / `11811` not opened.
7. **VON Middlesex-Dorchester Adult Day Program** record (`id=10847`) not opened — fees, ages
   and area-served unread.
8. **Middlesex Community Living's real email.** Its own page renders the obfuscation placeholder;
   a 211 record gives `mclgeneral@middlesexcl.on.ca` (second-party).
9. **Quad County's real email** — same placeholder problem, no second source found.
10. **Quad County's catchment.** Genuinely unpublished. Also: the other four members of
    "**Southwest Collaborative Communities**" are unidentified — that five-agency list is a
    small register worth enumerating.
11. **Merrymount Family Support and Crisis Centre's disability hook** — indexed under children's
    respite, name is generic. Read eligibility before shipping.
12. **Bluewater Respite** — a wholly new body; nothing but an index line and a phone.
13. **The Michelle Palmer double-ED question** (above).
14. **Whether VON's four named communities (Elgin/London/Strathroy/Thames Centre) are a service
    boundary or an office list.** The Strathroy office record naming **Adelaide-Metcalfe**
    suggests the latter, but it is not settled.
15. **Register agencies I did not open a site for at all:** Goodwill Industries Ontario Great
    Lakes (London), Leads Employment Services London, St. Leonard's Community Services, CNIB
    Ontario Division, Forward House of London. All four of the first are **employment/vocational**
    and belong to the employment modality; **Goodwill and CNIB are already carried under other
    areas** (`prog_goodwill_pathways` Hamilton; 79 CNIB mentions in `programs.csv`) and are
    **extension candidates, not new orgs**.

---
## HUNT RECORD

### Tool-call count and shape
**≈68 tool calls** over one continuous run on 2026-08-21. Roughly: 3 file reads, 12 file
writes/appends to the deliverable, ~45 `curl`/Bash fetch batches (each batch containing 1–6
URLs, so **~110 distinct URL fetches**), 5 repo `grep`/python passes, **4 WebSearch calls**.
**No sub-agents spawned** (forbidden by my task, and I did not).

### WebSearch budget
**I used 4 of my ~35 allowance.** Every one carried "Ontario". They were:
1. `"Middlesex Community Living" Strathroy Ontario developmental services website` — returned
   the domain `middlesexcl.on.ca` plus 211/familyinfo records. **Decisive** — my six domain
   guesses had all failed.
2. `"Participation House Support Services" "London" Ontario developmental disabilities website`
   — returned `phsscommunity.com`, `humanacs.org`, `fdalondon.ca` and the southwesthealthline
   taxonomy node `id=10295`, which is what opened the whole Healthline enumeration route.
3. `"Salvation Army" "London Village" Ontario respite developmental disabilities program` —
   returned `salvationarmyvillage.ca` and `informationlondon.ca/Services/Display/14414`.
4. `"New Frontiers Support Services" London Middlesex Ontario developmental services` —
   returned `nfss.ca` and healthline record 13885.

**I did not run out of search.**

### Every source I ran, including the empty ones
**Registers enumerated in full (never grepped for the area name):**
- `https://www.respiteservices.com/index.html` — 200, 5,357 b, LOADED-OK. **16 host communities
  enumerated.** London/Middlesex absent.
- `https://www.dsontario.ca/funded-services` — 200, 18,336 b, LOADED-OK, revised 2026-03-23.
  **All 10 DSO regions and ~250 agency names enumerated.** The London–Middlesex sub-list has 19.
- `https://www.community-networks.ca/network-regions/` — 200, 51,042 b, LOADED-OK. **All 8 CNSC
  accountability agencies enumerated.**
- South West Healthline taxonomy: `listCategories.aspx?id=10014` (People with Disabilities, 22
  child nodes) and `id=402553` (Respite Care, 10 child nodes) — **both enumerated**; then nodes
  **10295, 10276, 10929, 10273, 10882, 10883, 10296, 10347** each fetched with
  **`&region=London`** and read in full, plus the unscoped (area-served) variant of 10295 for
  comparison.
- Sitemaps enumerated: `von.ca/sitemap.xml` · `cscn.ca/sitemap.xml` + `pages-sitemap.xml` ·
  `middlesexcl.on.ca/wp-sitemap-posts-page-1.xml` · `crestsupportservices.com/pages-sitemap.xml` ·
  `quadcounty.ca/page-sitemap.xml` · `alicesaddy.com/sitemap.xml` · `cll.on.ca/sitemap.xml` ·
  `huttonhouse.com/sitemap.xml` · `larchelondon.ca/page-sitemap.xml` · `forwardhouse.ca/page-
  sitemap.xml` · `humanacs.org/sitemap.xml` · `fstv.ca/page-sitemap.xml` ·
  `regionalsupport.on.ca/wp-sitemap.xml`.
- **WordPress REST used instead of site search (cost 0 WebSearch):**
  `regionalsupport.on.ca/wp-json/wp/v2/pages?per_page=100&_fields=slug,modified,content` — 200,
  223,441 b, **37 pages with `modified` dates**, which is how I dated RSA's content precisely.
- **Wayback CDX:** `web.archive.org/cdx/search/cdx?url=respiteservices.com*&filter=original:.*(middlesex|elgin|southwest).*`
  — 48 URLs, 2008-09-11 → **2024-07-19**. This is what **refuted my own first absence claim**
  before it left the file.

**Wayback pages read (all LOADED-OK):** `LondonMiddlesex/index.aspx` ArticleIDs **1142** (welcome),
**1147** (site map), **1399** (About Us — Access Facilitators), **1402** (Respite Options, capture
2024-04-20), **1403** (Community Respite Partners), **1407** (Contact Us → **VON**), **1411**
(SSAH → **VON**), **1414&agencyId=100263** (VON partner record), **2688** (respitecourse.ca).

**Empty / failed / blocked, recorded per the brief:**
| URL | Result | What I did |
|---|---|---|
| `https://www.communitylivinglondon.ca/` | **200 with a 114-byte body** — parked stub | used `cll.on.ca` |
| `https://middlesexcl.on.ca/purchase-services-and-programs/` | **200, 5,290 b, chrome only** | content is on `/support-services/` |
| `https://crestsupportservices.ca/` | **HTTP 525** (Cloudflare TLS handshake failure) | live site is `crestsupportservices.com` |
| `http://regionalsupport.on.ca/eng/` | **curl 28, timeout** | — |
| `https://regionalsupport.on.ca/eng/` | **404 with a 111,832-byte body** (a full themed 404) | root `https://www.regionalsupport.on.ca/` is 200 |
| `https://www.salvationarmy.ca/londonvillage/` | **404, 29,958 b** | `salvationarmyvillage.ca` |
| `https://www.von.ca/en/site/middlesex-elgin` | 301 → `von.ca/en/locations/middlesex-elgin`, 200 | old path still works |
| `https://von.ca/en/locations/607/services` | **HTTP 400** (the numeric-id path in VON's own HTML) | services reached via `/en/service-categories/…` |
| `https://www.dsontario.ca/sitemap.xml` | **404 carrying a 5,947-byte HTML page** | enumerated from page links |
| `https://www.cscn.ca/member-profiles_p_first-chunk-sitemap.xml` | 200 but **zero `<loc>` entries** | — |
| `community-networks.ca` `wp-sitemap-posts-page-1.xml` and `-contact-1.xml` | **200s returning IDENTICAL lists** — a misconfigured sitemap | used homepage nav |
| `https://www.networksofspecializedcare.com/` | curl 000, no DNS | — |
| Non-resolving domain guesses (curl 000): `middlesexcl.ca`, `middlesexcommunityliving.ca`, `mclonline.ca`, `larchelondon.org`, `larchelondon.com`, `newfrontiers.on.ca`, `newfrontiers.ca`, `newfrontierssupportservices.ca`, `phssla.com`, `phsupportservices.ca`, `participationhouselondon.ca`, `humanacommunityservices.ca`, `humanacs.ca`, `humana.on.ca`, `familyservicethamesvalley.com`, `familyservicethamesvalley.ca`, `fsthamesvalley.com`, `goodwill.on.ca`, `londonvillage.ca`, `salvationarmylondonvillage.ca`, `londonvillage.salvationarmy.ca`, `salvationarmylondon.ca`, `rsaonline.ca`, `rsa.on.ca`, `regionalsupportassociates.ca`, `southwestnetwork.ca` | all **curl 000** | resolved 4 of them by WebSearch, the rest are simply not domains |
| `https://www.salvationarmyvillage.ca/services` | **200, 29,421 b but JS-rendered** — curl returns nav + footer only | used `informationlondon.ca/Services/Display/14414/` |
| `https://larchelondon.ca/our-homes-and-programs/` | 200 but **renders L'Arche CAPE BRETON's content** — a live cross-community bug | did not use it |

### New blocked/empty-200 variants for the shared trap list
Phase A recorded a fifth variant (a middlesex.ca 200 carrying "Page not found"). **This pass adds
three more:**
6. **A 200 with a 114-byte body** — a parked domain that looks like a redirect target
   (`communitylivinglondon.ca`).
7. **A 404 carrying a 111,832-byte fully-themed page** — larger than most real pages, so a
   size-based sanity check reads it as success (`regionalsupport.on.ca/eng/`).
8. **HTTP 525 (Cloudflare "SSL handshake failed")** on `crestsupportservices.ca` — distinct from
   both a 403 bot-block and a dead domain, and the org is very much alive on another TLD.
Plus a content trap: **the email-obfuscation placeholder `[email protected]`** rendered as
literal text by two agency sites (Middlesex Community Living, Quad County). It is the same class
as Phase A's middlesex.ca ROT13 finding — **a text scrape silently records a fake address.**

### Verified absences — grain, method, source
1. **No London/Middlesex host agency on the respiteservices.com closure notice.**
   Grain: the province-wide host network at the community grain the notice uses.
   Method: full enumeration of all 16 rows. Source: `respiteservices.com/index.html`, 2026-08-21.
   ⚠ **Correctly scoped**: this is NOT "London/Middlesex was never on the registry" — Wayback
   proves a LondonMiddlesex sub-site ran to 2024-07-19. The absence is in the SUCCESSOR list.
2. **VON does not offer In-home Adult Respite in Middlesex-Elgin.**
   Grain: VON's per-programme service-location list at VON's own branch grain.
   Method: read the full 8-branch list on `von.ca/en/von-care/home-adult-respite`.
   Source: that page, 200, 13,145 b, 2026-08-21. Strengthened by the fact that Middlesex-Elgin
   IS present on five sibling programmes' lists.
3. **No named DD crisis-response agency (Griffin/LCSN or Peel-Crisis-Capacity analogue) for
   London–Middlesex.**
   Grain: DSO's published ministry-funded partner list, at the DSO-region/county grain.
   Method: full 10-region enumeration of `dsontario.ca/funded-services`.
   Source: that page, revised 2026-03-23. Contrast leg: Peel's list DOES name "Peel Crisis
   Capacity Network" and a CAMH Dual Diagnosis Program.
   ⚠ **Stated the second way:** a family is not without help — CSCN's urgent line
   (1-877-480-2726), REACH OUT (519-433-2023), RSA's ECR and ESS, and St. Joseph's Dual
   Diagnosis Program all exist. **"No programme keyed to X" ≠ "no help available."**
4. **"Community Living Strathroy-Caradoc" / "Community Living Middlesex" / "Community Living
   North Middlesex" / "Community Living Central Middlesex" do not exist.**
   Grain: the DSO ministry-funded agency register for London–Middlesex, plus the Healthline
   "Community Living Services" node scoped to London and Middlesex (10 records, read in full).
   Method: two independent full enumerations. Sources: `dsontario.ca/funded-services`
   (2026-03-23) and `southwesthealthline.ca/listServices.aspx?id=10882&region=London` (© 2026).
   The county body is **Middlesex Community Living**.

### Things I did NOT do, so nobody assumes otherwise
- I did not phone anyone.
- I did not use a browser; everything is `curl --compressed` with a browser User-Agent, plus
  Wayback and WordPress REST. Two sites (salvationarmyvillage.ca services, and CNSC's contact
  filter) are JS-rendered and I worked round them via indexes rather than rendering them.
- I did not open `sjhc.london.on.ca`, `cpri.ca`, `daleservices.on.ca`, `informationlondon.ca`'s
  full taxonomy, or five of the register's employment agencies.
- **I did not run out of search.**
