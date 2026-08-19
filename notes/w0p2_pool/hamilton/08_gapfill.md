# Hamilton — finder 08 GAP-FILLER (punch-list)

Not a modality. A named punch-list of work six finders left unfinished. Worked in the
priority order given. Every item below is answered explicitly, including the ones I could
not settle.

**Status: IN PROGRESS — re-saved as work proceeds.**

---

## A. Unsettled facts that block a row

### 1. Hamilton's Infant and Child Development Program (ICDP) designation — **SETTLED**

**Answer: the Infant-Parent Program at Ron Joyce Children's Health Centre (Hamilton Health
Sciences / McMaster Children's Hospital) IS Hamilton's ICDP.**

Source that states it: the **Ontario Association for Infant and Child Development (OAICD)
member directory**, which is the directory ontario.ca's own ICDP page points families to.
I loaded `https://www.oaicd.ca/memberdirectory` **directly (HTTP 200, no proxy)**. Its
region filter carries a `Hamilton` region, and its member list carries exactly one Hamilton
entry:

> `Infant-Parent Program Hamilton` — region `Hamilton`

OAICD's own home page (`https://www.oaicd.ca/`, LOADED-OK) states what the designation
means and what its eligibility is:

> "The Ontario Association for Infant and Child Development (OAICD) represents Infant and
> Child Development Programs (ICDPs) in Ontario that are funded by the Ministry of
> Children, Community and Social Services."
> "A diagnosis is not required for access to infant and child development service. Your
> child is eligible if you have concerns for your child's development."
> "Infant & Child Development Programs provide primarily home-based services including
> support, information and early intervention services to children from birth to school
> entry who have a developmental disability or risk of developmental delay."
> "ICDPs are required partners for the SmartStart Hubs and may act as the first point of
> contact with the children's service sector for many families."

**This independently corroborates finder 04's record #25** (`04_provlocal_extract.md`),
which reached the same answer by the same directory. Two agents, same source, loaded
independently — I did NOT take 04's word for it.

**The age discrepancy is real and must NOT be averaged.** HHS's own Infant-Parent Program
page says "children 0-30 months old"; the provincial/OAICD band is "birth to school entry".
Carry the local 0–30 months as the local intake band and note that ICDP's provincial band
runs to school entry. I did not find a source that reconciles them, so this stays a flagged
discrepancy, not a resolved one.

**Ship instruction:** ship the designation. Do NOT write "the designation is unstated" —
it is stated, just not on the hospital's own page. HHS deliberately does not use the
provincial programme name, which is exactly why fetch-only work on hamiltonhealthsciences.ca
kept coming up empty.

### 2. Is Banyan Community Services the SOLE APSW holder in Hamilton? — **PARTLY SETTLED. The provider is confirmed. "Sole" is NOT confirmable, and should not be published.**

**Confirmed, from Banyan's own site** (`https://banyancommunityservices.org/what-we-do/helping-adults/developmental-services/`, LOADED-OK 200):

> "Funded by the Ministry of Children, Community and Social Services, Banyan's Adult
> Protection Service Workers (APSW) enhance the quality of life for individuals with
> developmental disabilities and their families…"
> "**Developmental Services Ontario (DSO) determines eligibility and makes referral to Banyan
> Community Services.**"

**Confirmed, from ontario.ca's APSW policy guidelines** (LOADED-OK 200, read end to end):

> "The DSO will refer eligible individuals to local APSW agencies, following the
> prioritization process and **within available resources**."
> "Eligible adults **18 years of age or older with a developmental disability** are suitable
> for the APSW program if the involvement of the APSW would not duplicate or replace a
> similar program that is currently in place…"
> "The primary focus of the APSW program is supporting eligible adults who have a
> developmental disability **who live on their own in the community**." And, importantly for
> a caregiver: "**Ongoing service provision for eligible adults who continue to live at home
> with their family is not the focus of the APSW program.**"

**NOT confirmable: "sole".** Method and its limit:
- **Banyan's own page makes no exclusivity claim.** I read it in full. The phrase finder 04
  quoted ("one agency providing APSW services in the Hamilton-Niagara region") is not on it.
- **ontario.ca's APSW policy guidelines name no agencies at all** — anywhere in the document.
  What they do give is the reason a single generic agency tends to hold it: "the agency that
  sponsors the APSW program would… offer **'generic' community services rather than
  delivering developmental services**. The rationale is to mitigate against conflict of
  interest situations where the APSW, in advocating on behalf of an individual, comes into
  conflict with the services offered by the sponsoring agency." That explains why a generic
  agency like Banyan holds it and a developmental-services provider like Community Living
  Hamilton does not — but it is a design rule, not a roster.
- **MCCSS publishes no APSW agency list**, and the regional index (hnhbhealthline.ca) puts
  its search behind an ASP.NET postback that a fetch client cannot drive. **So this is not a
  verified absence of other providers — it is an absence of a published list.**

**Ship instruction:** carry Banyan as *the* Hamilton APSW agency, named by the provider
itself and reached only through DSOHNR (1-877-376-4674 · info@dsohnr.ca). **Do not publish
the word "sole" or "only".** Settling that would take a call to DSOHNR, which is the body
that actually knows.

**Two things I did find that finder 04 did not:**

1. **The APSW programme's street address.** Finder 04 recorded "Banyan street address not on
   the page" — it is on the *contact* page, under "OUR PROGRAM LOCATIONS":
   > "**The Manor — 500 Mohawk Road West, Hamilton, ON, Canada. P 289.246.9064 F
   > 905.549.9011**" — and the programme list under it begins "Adult Protection Service
   > Worker (APSW)".
   Main switchboard 905 545 0133. Site footer "© 2026 Banyan Community Services", Registered
   Charity #887355881RR0001.

2. **Free APSW self-help toolkits, downloadable with no referral and no DSO gate.** Banyan
   publishes six: "Toolkit Guidance How-to · Toolkit – Budgeting and Banking · Toolkit –
   Cooking and Kitchen Skills · Toolkit – Grocery Shopping · Toolkit – Household Cleaning and
   Laundry · Toolkit – Safety Awareness". Given that APSW itself is DSO-gated, prioritised
   and rationed "within available resources", these are the thing a family can actually use
   the day they hear about it. Candidate block in the extract (record 4).

### 3. RJCHC address discrepancy (325 Wellington St N vs 237 Barton St E) — **SETTLED. DO NOT MERGE.**

**Answer: 325 Wellington St N is the family-facing service address. 237 Barton St E is
Hamilton General Hospital's address, used by the ADP vendor registry as the corporate
address for the registered vendor entity "Hamilton Health Sciences Corp".**

Both facts come from Hamilton Health Sciences' own location pages, each loaded directly:

- `https://www.hamiltonhealthsciences.ca/about-us/our-organization/our-locations/ron-joyce-childrens-health-centre/` — **LOADED-OK 200.** Publishes **325 Wellington St N, Hamilton**. Describes the site: "The state-of-the-art Ron Joyce Children's Health Centre (RJCHC), a site of McMaster Children's Hospital (MCH), offers outpatient services focused on child rehabilitation and developmental, behavioural and mental health." Its "Health Care at Ron Joyce Children's Health Centre" list includes the Adult Complex Wheelchair and Seating Clinic, Audiology Clinic, Autism Program, ASD Diagnostic Hub – West Region, and the Child and Youth Mental Health Day Treatment and Outpatient Clinic — i.e. the ADP-authorizing clinics Antonio already carries.
- `https://www.hamiltonhealthsciences.ca/about-us/our-organization/our-locations/hamilton-general-hospital/` — **LOADED-OK 200.** Publishes **237 Barton St E, Hamilton**, the Hamilton General Hospital campus.

So the ADP registry line "Hamilton Health Sciences Corp c/o RJCHC, 237 Barton St E" pairs a
**programme name** (RJCHC) with a **corporate/registry address** (the General's). It is a
billing/vendor-registry address, not a place a family goes.

**Ship instruction:** on any RJCHC-delivered row (Technology Access Clinic, Audiology,
School Based Rehab, Children's Developmental Rehabilitation, Infant-Parent Program, CYMH
Day Treatment and Outpatient), the address is **325 Wellington St N, Hamilton ON L8L 0A4**.
Never publish 237 Barton St E to a family as an RJCHC address. If the ADP-vendor fact is
carried at all, carry it as "registered under Hamilton Health Sciences Corp's corporate
address (237 Barton St E, the Hamilton General campus)" with the service address stated
separately. Do NOT silently merge the two into one row.

### 4. Fedcap Canada's currency as Employment Ontario SSM for Hamilton — **SETTLED to 2025. Yes, still the SSM — and the catchment is WIDER than the 2020 designation.**

**Answer: yes.** Two independent 2025-dated sources, and the correct catchment is now
**Hamilton, Niagara AND Halton**, not "Hamilton-Niagara".

1. **fedcapcanada.org itself is live and 2025-stamped.** Footer: "**© 2025 Fedcap Canada**",
   with two live regional numbers — "Hamilton: 289.246.9063 · Halton: 289.815.5944" — and
   two offices: "Hamilton Head Office: 225 King William Street, Unit 301 Hamilton, ON L8R
   1B1" and "Halton Hub: 105 Cross Ave, Unit A7, Oakville ON, L6J 2W7".
   Its live provider directory (`/find-a-service-provider`, LOADED-OK 200) has a working
   region picker — "Hamilton · Brantford · Niagara North · Niagara South · Halton · Haldimand
   Norfolk" — and lists Hamilton providers by name (AGILEC · Amity Goodwill Career Centre –
   King William · Amity Goodwill Career Centre – Mountain, among others). A live, filterable
   provider roster is operational evidence, not just a claim.

2. **A dated third-party certifier profile.** Fedcap Canada's Great Place To Work Canada
   certified-company page (LOADED-OK 200) carries a **September 2025 certification badge**
   (`certification_badge_september_2025.svg`) and an **October 2025** profile-image path, and
   states:
   > "Fedcap Canada is the **Service System Manager for employment services in the Hamilton,
   > Niagara, and Halton regions of Ontario Canada**. We oversee a network of **45 providers
   > and over 600 staff** who delivery [sic] employment services to jobseekers…"

⚠ **What I could NOT get: a ministry-published 2026 confirmation.** Both government routes
failed and both failures are worth recording, because they will fail for the next finder too:
- `https://www.ontario.ca/page/employment-ontario-transformation` → **404**.
- `https://eopg.labour.gov.on.ca/en/topics/province-wide-rollout/` → **HTTP 200 but the page
  body is literally "Nothing here."** This is the URL finder 04 recorded as
  "index-confirmed, NOT fetched". It is an empty page. Fetching it would have told them
  nothing; the index entry was not evidence.
- The Employment Ontario Partners' Gateway posts index is stale at the top — its most recent
  transformation posts are 2023-dated ("Selection of Phase 2 Service System Managers",
  February 9 2023).

**Ship instruction: UPGRADE finder 04's record #10 from NEEDS-VERIFICATION to SHIP**, with
the catchment corrected to "Hamilton, Niagara and Halton" and the network size (45 providers)
carried. Finder 04 held it back only because its evidence was 2020-dated; that is fixed.

### 5. Disability relevance of three child/youth mental-health providers — **SETTLED for two of three**

**Alternatives for Youth (AY) — RULED OUT.**
`https://ay.on.ca/` **LOADED-OK 200** (UA-spoofed curl). Its own prose, quoted:

> "Alternatives for Youth provides community-based substance use and addiction treatment
> services that engage and mobilize youth and their families."
> "Alternatives for Youth (AY) is a non-profit agency that provides substance use and
> concurrent mental health treatment to children, youth and young adults who are
> experiencing difficulties related to the use of alcohol, tobacco and any other
> substances."
> (FACE Program) "committed to providing substance use treatment services for youth aged 12
> to 25 years and those who care for them"

Every eligibility statement on the org's own site gates on **substance use**. "Concurrent
mental health" is named only as a co-occurring condition alongside substance use, never as
an independent door. There is no disability criterion, no disability stream, no
support-person or accommodation provision. **OUT-OF-SCOPE** under the
disability-relevance rule — routing knowledge, not a row.

**One correction worth recording anyway:** AY **has moved**. Its own home page carries a
dated notice — "The Alternatives for Youth offices have moved! After 10 years of being
co-located with Youth Wellness Centre, we've moved to a new site... Please visit us at our
new location: 460 Main Street East, Suite 304". Current published contact: **460 Main
Street East, Suite 304, Hamilton ON L8N 1K4 · 905-527-4469 · fax 1-905-234-1515**, hours
Mon 8:30–17:00, Tue/Wed 8:30–20:00, Thu/Fri 8:30–17:00, "An intake worker is available
during business hours at the main office". Currency: the site carries a **2026** notice,
"2026 Accreditation Complete — Alternatives for Youth is proud to have been awarded a
four-year accreditation by the Canadian Centre for Accreditation (CCA)". This confirms
finder 04's index-sourced address against the org's own page, which was the open question.

**Good Shepherd Centres — Youth Services Mental Health Program — RULED OUT.**
`https://goodshepherdcentres.ca/services/youth-services-mental-health-program/`
**LOADED-OK 200.** Its eligibility prose, quoted verbatim from the page:

> "To be eligible, the young person must be:
> • Between the ages of 16-21
> • Living in Hamilton or the surrounding area
> • Experiencing homelessness or precarious housing
> • Interested in accessing the program"

Four conditions, all mandatory, none of them disability. The gate is **housing status**.
This is the exact title-versus-prose trap the brief names: a "Mental Health Program" whose
door is homelessness. **OUT-OF-SCOPE** as a disability row. (Contact captured for the
record, which finder 04 could not get: **905-308-8090**, Director Norma Joaquim. Referral
routes: "referrals from Good Shepherd Youth Services Programs, the Street Youth Planning
Collaborative (SYPC), and direct self-referrals". Free/cost still not stated on the page.)

**Centre de santé communautaire Hamilton/Niagara (CSCHN) — SPLIT RULING. The ORGANISATION is
out; two of its PROGRAMMES are in.**

The organisation's own eligibility gate is **language, not disability**
(`https://www.cschn.ca/apercu-des-services/`, LOADED-OK 200), quoted:

> "**Pour qui?** Les services et programmes du CSCHN sont offerts à toute personne francophone
> qui habite dans les régions de Hamilton ou du Niagara."
> "**Admissibilité** : Les clients du CSCHN doivent être des individus d'expression française
> capables de communiquer en français et qui acceptent de se faire servir en français."
> "**Territoire desservi** : Le CSCHN dessert le territoire desservi par le RLISS HNHB. Les
> services sont offerts à partir de deux points de services principaux dont Hamilton et
> Welland."

Its "Accessibilité" section is **AODA premises compliance** — wheelchair access, reserved
parking, elevator, ramp — which is a building fact, not a disability service. On the
organisation alone, finder 04's instinct was right: routing knowledge, not a row.

**But finder 04 stopped at the org.** Driving the site's own link tree surfaced two
programmes that do clear the bar:

**(a) Services d'ergothérapie — SHIP.** (`https://www.cschn.ca/clinique-medicale/services-dergotherapie/`, LOADED-OK 200)
> "Évaluation de la mobilité et sécurité à domicile · **Assistance pour l'obtention
> d'équipement d'aide à la mobilité (cannes, marchettes, fauteuils roulants, etc.) et
> équipement de sécurité à domicile** · **Évaluation cognitive (troubles de mémoire)** ·
> Éducation de gestion de la douleur chronique et hygiène posturale · Navigation des soins à
> domicile/services communautaires"
> "**Pour qui** : Le programme s'adresse aux adultes 18 ans et plus"
> "**Admissibilité** : Toutes les personnes francophones des régions de Hamilton et du
> Niagara, **client ou non de l'équipe médicale du CSCHN**."

Two things make this a real row. It is **open to non-patients** — you do not have to join the
health centre first. And its own Resources block links "**Programme d'appareils et accessoires
fonctionnels**", i.e. it positions itself as a francophone route into ADP. Named clinician
with a direct line: **Karine Wibrin, OT Reg. (Ont.), 905-528-0163 ext. 3236** (Hamilton).

**(b) Santé mentale enfance et jeunesse — NEEDS-VERIFICATION.** (`https://www.cschn.ca/sante-mentale-enfance-et-jeunesse/`, LOADED-OK 200)
> "Le CSCHN offre un ensemble de programmes et de services en matière de prévention, de
> sensibilisation et de traitement de difficultés en santé mentale pour les enfants, les
> adolescents et leurs familles."
> "**Tous les services sont gratuits, confidentiels et offerts en français.**"

Eight sub-streams (case management, parenting skills, individual therapy, school-based
service, community programme, workshops, family engagement). The hook is a mental-health
presenting need plus francophone status — **no disability wording** — so the verifier should
apply one consistent rule: Antonio already carries Lynwood Charlton and the McMaster CYMH
Program on the same basis. Held at NEEDS-VERIFICATION for one concrete reason: **the phone
number published on the CYMH page is the Welland number (905-734-1141 ext. 2222), not the
Hamilton one.** A Hamilton family needs the right number before this ships.

⚠ **Currency flag:** cschn.ca still describes its catchment as "le territoire desservi par le
**RLISS HNHB**". The LHINs were dissolved into Ontario Health. The geography is unchanged, but
do not repeat "RLISS" in a Layer 1 row.

---

## B. Named pages nobody reached

### 6. HHS Specialized Developmental and Behavioural Services — **SLUG FOUND; THE PAGE IS AN EMPTY STUB**

**Real slug (finder 04's guess 404'd because the programme is filed under
`/healthcare-providers/`, not under McMaster Children's Hospital's areas-of-care tree):**

`https://www.hamiltonhealthsciences.ca/healthcare-providers/information-about-pediatrics/specialized-developmental-behaviour-services/` — **LOADED-OK 200.**
(Note the actual slug is `behaviour`, singular-adjectival, not "behavioural"; page title is
"Specialized Developmental Behaviour Services".)

Found by enumerating `https://www.hamiltonhealthsciences.ca/page-sitemap.xml` (542 page
URLs) rather than by guessing — the sitemap route is the reliable one on this host.

**The answer to "get its eligibility prose, ages, catchment and cost" is: the page publishes
none of it.** The full body content is:

> "Specialized Developmental Behaviour Services
> More information coming soon.
> For more information, visit the Developmental Pediatrics and Rehabilitation page for
> patients and families.
> **Patients/Conditions To Refer** — More information coming soon.
> **Referral & Contact Information** — Referrals: Phone: 905-521-2100 ext. 77297.
> Download referral form and fax to ______.
> **Assessment Options** — More information coming soon.
> **Estimated Wait Times** — More information coming soon."

Note the literal unfilled blank in "fax to ______" — this is an unfinished page, and it is
**clinician-facing** (it sits in the `/healthcare-providers/` tree), not family-facing.

**Ship instruction: DEPTH-ONLY / do not ship as a family-facing row.** There is no
eligibility prose, no age band, no catchment and no cost to carry, and the only actionable
fact — the referral extension **905-521-2100 ext. 77297** — is for a referring clinician,
not a parent. A family reaching this page gets nothing. The right disposition is a phone
call to ext. 77297 or to the Developmental Pediatrics and Rehabilitation programme, which
is the routing the page itself gives.

### 7. The six McMaster Children's Hospital mental-health sub-pages — **SETTLED, all loaded**

The parent (`.../mcmaster-childrens-hospital/areas-of-care/mental-health/`) carries no
eligibility, ages, catchment or cost — finder 04 was right. **The children do.** All five
child pages that exist were enumerated from `page-sitemap.xml` and loaded 200:

| Sub-page | URL | Result |
|---|---|---|
| Outpatient Clinic | `.../mental-health/outpatient-clinic/` | LOADED-OK 200 |
| Mental Health Consultation Services | `.../mental-health/hamilton-psychiatry-consultation/` | LOADED-OK 200 |
| Assessment Unit (MAU) | `.../mental-health/assessment-unit/` | LOADED-OK 200 |
| Inpatient Unit | `.../mental-health/inpatient-unit/` | LOADED-OK 200 |
| Day Treatment | `.../mental-health/day-treatment/` | LOADED-OK 200 |
| Community Education Service | — | **NOT A PAGE.** Named on the parent, but no URL exists anywhere in HHS's 542-URL page sitemap. Verified absence by full sitemap enumeration, not by a failed fetch. |

So it is **five sub-pages, not six** — the sixth name on the parent has no page behind it.
The sixth *named* item resolves to "Mental Health Consultation Services", whose slug is the
legacy `hamilton-psychiatry-consultation`.

**The catchment and age prose that was missing — quoted:**

> (Outpatient Clinic) "Mental Health Outpatient Services are offered for the City of
> Hamilton and the region of Niagara, Haldimand, Brant, Burlington and Norfolk. These
> services are available to children and youth, **up to their 18th birthday**."

And the outpatient page splits its service menu by catchment — a real operational fact:

> "**Outpatient Services for City of Hamilton Residents** — These services are available to
> children and youth, up to their 18th birthday, that live in the city of Hamilton. Mental
> Health Consultation and Assessment · Individual, Family, and Group Treatment · **Clinical
> Outreach Services** · **Psychological Testing and Consultation Services** · Brief
> Intervention Services"
> "**Regional Outpatient Services** — These services are available to children and youth
> that live in the region of Niagara, Haldimand, Brant, Burlington and Norfolk. Mental
> Health Consultation and Assessment · Individual, Family, and Group Treatment · Brief
> Intervention Services"

**i.e. Hamilton residents get two services regional residents do not — Clinical Outreach
and Psychological Testing/Consultation.** That is precisely the kind of local-delivery
distinction Layer 1 exists to hold, and it is invisible from the parent page.

Per-sub-page detail (ages, cost, route, contact, currency) is in `08_gapfill_extract.md`.

### 8. Hamilton Public Library accessibility services beyond Home Library Service — **SETTLED. There is a whole Accessibility Services branch nobody had reached.**

Method: enumerated HPL's two-part sitemap (`https://www.hpl.ca/sitemap.xml?page=1` and
`?page=2`, both LOADED-OK 200) → **7,129 URLs**, then filtered. HPL's accessibility layer is a
hub with three children, all loaded:

| Page | URL | Result |
|---|---|---|
| **Accessibility Services** (hub) | `https://www.hpl.ca/access` | LOADED-OK 200 |
| Accessibility **Tools** | `https://www.hpl.ca/articles/accessibility-tools` | LOADED-OK 200 |
| **Accessible Collections** | `https://www.hpl.ca/articles/accessible-collections` | LOADED-OK 200 |
| **CELA** (Centre for Equitable Library Access) | `https://www.hpl.ca/articles/cela-centre-equitable-library-access` | LOADED-OK 200 |
| HPL AODA | `https://www.hpl.ca/articles/aoda-accessibility-ontarians-disabilities` | in sitemap, NOT fetched |

**The hub's own statement of who it is for**, quoted:
> "The Hamilton Public Library is committed to accessibility when developing services for
> **people with disabilities, their families and their caregivers**."

**CELA is the strongest single row here — it is disability-gated in the source's own words:**
> "Do you have difficulty reading print? **If you have trouble reading print because of a
> visual, physical or learning disability** the Hamilton Public Library offers lots of other
> ways to read. As a member of CELA, we offer: Titles for all ages in audio, e-text and
> braille · More than 85,000 books, magazines and newspapers · Materials in English and
> French, with expanding access to other languages."
Route: "Register for CELA service using the new self-registration form found at the CELA
website" or "contact your local library branch or email askhpl@hpl.ca."
Note the breadth — **visual, physical AND learning** disability. That reaches far more
families than a blind/low-vision framing would.

**Accessibility Tools names actual equipment a caregiver can plan around:**
> "Service animals and service animals in-training are welcome · Wheelchair accessibility ·
> Automatic doors at entrances · Elevators · **Hearing Loop** · **Accessible Catalogue Only
> computers** · Accessible Checkout stations · Computer workstations are wheelchair
> accessible · Headphone accessibility for all Internet workstations · Magnifying sheets and
> handheld magnifiers"
> "**Aroga Merlin Text Enlarger** features brightly lit large screen with adjustable or
> stationary platform, custom text blocking, use of lines to assist with tracking of text,
> background colour change options. It is available at the following branches: **Central, Red
> Hill and Dundas**."
> "**C-Pens**: The C-Pen Reader is a small, compact pen-like device that scans text and reads
> it out loud. (Available at **Central Library**.)"
Plus Magnifier / Narrator / On-Screen Keyboard in a desktop accessibility folder on every
public computer.

**Accessible Collections:** "Audio-described DVDs · Books on CD · Closed Captioned DVDs ·
**Daisy Books** · eAudioBooks · eBooks · Large Print Books".

**Currency:** the hub carries live service alerts dated **August 4–13, 2026**, several of them
accessibility-specific (accessible washroom and accessible door outages by branch). The
accessibility layer is actively maintained, not a legacy page.

All free; HPL is a City board. Two candidate blocks in the extract (records 5 and 6).

⚠ **What I could NOT settle: sensory / autism-friendly programming.** No standing page for it
exists anywhere in the 7,129-URL sitemap. **But this is NOT a verified absence**: HPL's event
calendar is JavaScript-driven — `https://www.hpl.ca/events?keys=<term>` returns the same
32,414-byte shell for every term (I tried `sensory`, `autism`, `accessible`, `adapted`), so a
fetch client cannot enumerate programmes. A web search for it returned **Hamilton East Public
Library in the United States** — the namesake collapse the brief warns about, and it survived
appending "Ontario". **This needs a browser pass on hpl.ca/events.** Flagged for the
NEEDS-BROWSER list.

---

## C. Finder 05's own named next steps

### 9. Hamilton Brain Injury Association (HBIA) — **SETTLED from hbia.ca itself**

`https://hbia.ca/` **LOADED-OK 200** (UA-spoofed curl; note `hbia.ca/sitemap.xml` and
`hbia.ca/contact` both 404 — the real paths are `/programs/...`, taken from the page's own
nav hrefs).

**Contact, from the site's own "Contact Us" block on the home page:**
> "Contact Us — **B-20 King Street West, Stoney Creek, ON L8G 1G8, Canada. Phone: +1
> 289-442-4023**"
(The same address appears a second time on the page as "Address B-20 King St. W. Stoney
Creek, ON L8G 1G8".)

⚠ **Note the location: Stoney Creek, not downtown Hamilton.** Stoney Creek is a former
municipality amalgamated into Hamilton in 2001, so it is in-area — but families searching a
Hamilton address will not recognise it, and it is worth carrying the former-municipality
name.

**Disability hook, quoted:** "HBIA IS DEDICATED TO IMPROVING THE LIVES OF PERSONS WITH
ACQUIRED BRAIN INJURIES IN HAMILTON." / "HBIA is a community non-profit organization
supporting people living with the effects of acquired brain injury."

**Cost, quoted:** "All programs are free to attend unless otherwise specified." and "We
offer **free** drop-in Groups and Clubs to people living with brain injury."

**Route, quoted:** "Programs are facilitated by a staff member, trained volunteer or board
member. **A formal intake will be conducted after a trial of our programs is completed.**"
— i.e. you may try before intake. Online referral form at
`https://hbia.ca/programs/participant-referral-form` (LOADED-OK 200).

**What it actually runs** (from `https://hbia.ca/programs/support-programs`, LOADED-OK 200):
Activity Day (Mondays 9:30–12:00 or 13:00–15:30) · Women's Support Group (Tuesdays 10:30) ·
Men's Support Group (third Wednesday 10:30) · Brain Injury Support Group (Thursdays 10:30) ·
Online Evening Group (second Tuesday 19:00) · Online Spousal Support Group (second Thursday
19:00) · In-Person Spousal Support Group (fourth Thursday 19:00). Plus a telephone Peer
Support Program "available to people living with the effects of acquired brain injury,
**unpaid caregivers and family members**" and a Family Support / Spouse Support stream.

**Currency evidence:** the site publishes a live "**Twelve Months of Giving 2026**" sponsor
list naming January/February/March 2026 sponsors, and a current Program Calendar link.
Founded 1986.

**Ship instruction: SHIP.** This clears the bar on all six tests from the org's own site.
It also carries a caregiver-facing service (peer support explicitly open to unpaid
caregivers and family members), which is directly on Antonio's value prop.

### 10. RHYC Able Sail and S.W.A.M. Hamilton fees and age bands — **RHYC FULLY SETTLED. S.W.A.M. ages settled, fee genuinely not published.**

#### 10a. RHYC Able Sail — fees and ages captured in full

`https://www.rhyc.ca/able-sail` is a **JS-only Vue single-page app** — a plain fetch returns
only the contact block. `https://r.jina.ai/https://www.rhyc.ca/able-sail` returned a
**Cloudflare challenge (403)** — noteworthy, because the brief's method note says jina clears
most 403s; on this run **jina itself was the thing being challenged**. I got the content by
URL-decoding the `column_prop` attributes inside the raw 1.2 MB HTML, which is where the Vue
components carry their text.

**Ages, quoted:**
> "For more than 25 years, Able Sail at RHYC has been creating life-changing opportunities for
> **individuals aged 8 and up with physical or developmental disabilities** through accessible
> sailing."

**2026 fees, quoted in full:**
> "**Membership & Fees** — **Full Season (June 30 – August 22): $257.** Participate in any
> program stream. One sail per week (additional sails available based on availability). Mix
> and match program types.
> **Half Season — $153.** Session 1: June 30 – July 25. Session 2: July 28 – August 22 (except
> Civic Holiday Monday). One sail per week (additional sails available based on availability).
> **Single Sail — $40.** A pay-as-you-play with one-time sailing sessions.
> **Free Trial Sail — $0.** First time participants* are welcome to try a free trial sail
> with, no cost or obligation… *including sailors who have not participated in at least 2
> years!"
> "Important Information — To ensure safety, sessions are weather-dependent and may be
> cancelled. **Cancelled or missed sessions cannot be refunded.**"

**The provision that matters most to a caregiver, quoted:**
> "Our family-focused approach also allows **parents and caregivers to learn alongside
> participants at no extra cost**, making it easier to support and enjoy sailing together."

**Published limit — carry it, quoted:**
> "We do not currently offer **electric or sip-and-puff control systems**, but we are
> committed to helping connect individuals with programs across Ontario that do."

Schedule: "Evenings (Racing / Introductory / Select Programs): Monday & Wednesday — 1:00 PM to
8:30 PM. Daytime (Lessons / Recreation): Tuesday, Thursday, Friday — 9:00 AM to 4:00 PM."
Streams: recreational sailing · CANSail 1 & 2 certification · racing. Fleet: "Hansa Access 2.3
and 303, Martin 16s, and our new-for-2026 Freedom Independence 20", delivered through the
Greater Hamilton Community Sailing School to Sail Canada standards, from a
"wheelchair-accessible facility, combined with specialized transfer lifts developed and
designed through our program".
Currency: banner reads "**2026 Registration is Open**"; "The 2026 John Farrell Memorial Regatta
will be held on July 4th and July 5th."
Programme contact: **ablesail@rhyc.ca** (distinct from the club's general sail@rhyc.ca) · 555
Bay Street North, Hamilton ON L8L 1H1 · 1.905.528.8464.

#### 10b. S.W.A.M. Hamilton — ages settled; **the fee is not published anywhere**

**Ages, quoted from the national eligibility page** (`https://www.swamcanada.ca/our-lessons`,
LOADED-OK 200) — the Hamilton chapter page states none:
> "SWAM lessons are open to children and youth (**typically ages 3–18**) with a wide range of
> disabilities. This may include, but is not limited to: ADD & ADHD · Autism spectrum disorder
> (ASD) · Cerebral palsy · Developmental or intellectual disabilities · Down syndrome ·
> **Medical conditions that make traditional lessons inaccessible** · Physical disabilities ·
> Sensory differences"

**Fee: NOT SETTLED, and that is the finding.** The only cost statement anywhere is
> "Affordable — Programs are offered at a low cost (**price is chapter dependant**)."

I checked, and all returned 200: the Hamilton chapter site
(`hamilton.on.swamcanada.ca` — its `/frequently-asked-questions/` and `/register/` paths
return the **same single-page content**; the "FAQ" is an anchor, not a page), the national
`swamcanada.ca/swam-hamilton` page, `/our-lessons`, and the full `swamcanada.ca/sitemap.xml`
(19 URLs, no fee page; `/faq` **404**). **The fee is disclosed inside the Winter 2026
registration form, `https://forms.gle/3e8knBqnxTethiXP9`.** Carry cost as "low, chapter-set,
disclosed at registration" — do not invent a figure. A search engine surfaced a claim about a
flexible payment plan and a toll-free number; **neither appears on any page I loaded, so I am
not carrying them.**

Venue and two disclaimers worth shipping, quoted:
> "Our lessons take place at the Boys and Girls Club Hamilton-Halton Pool, located at **45
> Ellis Avenue, Hamilton, ON**." · "*Please note that **S.W.A.M. Hamilton is not a Boys and
> Girls Club program and does not have a presence at the Hamilton-Halton pool except during
> lessons**." (so a family must not phone the Boys and Girls Club) · "Registration is done on a
> first come, first serve basis. Please note that **the demand for the program often exceeds
> our capacity, so a spot is not guaranteed**."
Contact: **hamilton@swamcanada.ca**. Volunteer-run by McMaster University students, so
capacity tracks the academic year.

### 11. CNIB Hamilton "Mobile Hub" — **SETTLED. The programme is real. It is ITINERANT, and the bigger fact is that CNIB has no Hamilton office at all.**

**Finder 05 was right to refuse to call it ended, and that refusal is now vindicated.** The
Mobile Hub is a live national CNIB service today, confirmed from CNIB's own programme page
(`https://www.cnib.ca/en/programs-and-services/live/cnib-mobile-hub`, LOADED-OK 200), quoted:

> "Meet the CNIB Mobile Hub – **a new program delivery model where we visit your community to
> deliver in-person programming at no cost to you**. Drop in to meet CNIB staff and learn more
> about free programs and resources for **people who are blind, Deafblind, or have low
> vision**. Enjoy a day of recreational and social activities, technology workshops, and much
> more."

Its live Upcoming Events list runs through **September 24, 2026** and includes ten Ontario and
Maritime stops (Kingston Sep 1 · Chatham Sep 3 · Kenora Sep 14 · Bracebridge Sep 15 · Sioux
Lookout Sep 15 · Dryden Sep 16 · Timmins Sep 17 · Goderich Sep 24, among others). **No
Hamilton date is in the current list.**

**So the absence from the 2026 City grant register meant nothing about the programme** — it is
a national CNIB delivery model, not a City-funded Hamilton programme. Finder 05's instinct
(one call settles it) was correct; what settles it is CNIB's own page, not the register.

**The much more consequential fact, which nobody had, is on CNIB's own news page**
(`https://www.cnib.ca/en/news/cnib-foundation-transitions-its-hamilton-programs-hybrid-community-resource-access-and-virtual`, LOADED-OK 200), quoted:

> "**CNIB Foundation Hamilton will be transitioning to a hybrid community resource access, and
> virtual program delivery model, as of November 1, 2020.**"
> "Please note: **Effective January 2021, the Vision Loss Rehabilitation Ontario Hamilton
> office will be relocating to 565 Sanitorium Road. The new office will be open by appointment
> only.**"

**Ship instruction:** do **not** ship "CNIB Hamilton Mobile Hub" as a standing local
programme. Attach to the carried CNIB Hamilton row that **there is no CNIB office in
Hamilton** — the routes are virtual programmes plus itinerant Mobile Hub visits whose dates
are published on cnib.ca. ⚠ A Hamilton visit was reported (Chartwell Deerview Crossing
Retirement Residence, 460 Rymal Road W) but **the CNIB event page and the tour-schedule page
both 403'd to me**, so that specific date is UNVERIFIED and should not be published.

⚠ **Separate flag for the verifier:** Antonio carries "Vision Loss Rehabilitation Canada —
Vision Loss Rehabilitation Services (Hamilton)". Its address and its **by-appointment-only**
status should be re-checked against visionlossrehab.ca — the 565 Sanitorium Road relocation is
2021-dated and I did not verify it against VLRC's current site.

### 12. July 2026 Public Works myRide report + Schedule 25 accessible-taxi review — **BOTH SETTLED**

Method: finder 05's `attach_index.tsv` survived on disk (7,380 rows, 11 committee names,
2024–2026: 685 rows dated 2024, 3,832 dated 2025, 2,863 dated 2026). I grepped it rather
than re-crawling, then pulled the PDFs by DocumentId via
`https://pub-hamilton.escribemeetings.com/filestream.ashx?DocumentId=<id>` (UA-spoofed
curl, all 200, `application/pdf`) and extracted with `pypdf`.

#### 12a. The July 2026 Public Works myRide report EXISTS.

**Report PW26031, "Preparing for a Future Integrated Transit Pilot", Public Works Committee,
July 6, 2026** (DocumentId 499726, 10 pages, LOADED-OK). Four appendices, all in the same
agenda: "A – Peer Agency Interview Details and Comparison Table" (499727), "B – Map of HSR
Next On-Demand Zones" (499728), "C – Map of Initial Stoney Creek and Mount Hope Zones for
Consultation" (499729), "D – Evaluation Framework Core Values and Measurement Structure"
(499730).

⚠ **It is a Report *for Information*, not a recommendation report.** Its only
recommendation is "a) That Report PW26031 be received for information." So the punch-list's
phrasing ("recommendation report") should be corrected: **nothing was recommended for
approval in July 2026.**

What it establishes, quoted:

> "Staff will capitalize on the myRide expansion to design a future integrated transit pilot
> shaped by specialized transit users by offering additional transit options to persons with
> disabilities in these zones and obtaining feedback to inform the future pilot."
> "**Voluntary Travel on myRide** — While broader trip modernization progresses, staff will
> encourage, support, and gather feedback from customers with disabilities within planned
> myRide zones to try on-demand transit if desired."
> "Through HSR Next, **five additional myRide on-demand zones will be added across Hamilton,
> including in Mount Hope, Stoney Creek, Heritage Green, Ancaster, and Dundas**."
> "**Stoney Creek and Mount Hope zones will open for use in September 2027, subject to 2027
> budget approval.** New zones will gradually be added over the course of HSR Next
> implementation. Customers with disabilities are invited to try the service for trips
> within each zone and to connect with accessible fixed-route transit if desired."
> "MyRide operates as a **stop-to-stop service** ... Since launching in 2021, the myRide
> on-demand pilot in **Waterdown** has settled into maturity."
> "Onboarding of software for on-demand use is anticipated for **September 2027**."
> "Recommended service changes for Year 1 of HSR Next, at a total cost of $1.2 million,
> includes the first additional myRide zones, and will be presented in the Transit Annual
> Service Plan for consideration in the **2027 budget** process."

⚠ **FUTURE-DATED — phrase true in both windows.** Correct phrasing for a row: *"Today,
myRide on-demand runs only in the Waterdown zone. Five more zones (Mount Hope, Stoney
Creek, Heritage Green, Ancaster, Dundas) are planned under HSR Next; Stoney Creek and Mount
Hope are scheduled to open September 2027 subject to 2027 budget approval. Riders with
disabilities will be invited — voluntarily, never instead of ATS — to try myRide inside
those zones."* Do NOT write that the zones exist.

It also confirms and dates two facts other finders raised:
- **The 18-submission RFI** finder 05 recorded is RFI **C11-36-25**, released March 2025:
  "Across the eighteen (18) submissions received, all respondents indicated that they
  already provide paratransit services".
- **Why ATS is under review at all:** "Between 2020 and 2025, several audits (AUD20009,
  AUD22007, AUD22009, and AUD25001) were conducted and recommended alternative options for
  the delivery of specialized transit be investigated."
- ACPD's Transportation Working Group saw this on **May 26, 2026**, and "identified that
  **navigating to an on-demand stop could be a barrier for individuals with vision loss**" —
  a live accessibility objection on the record, worth carrying as a caveat.
- Summer 2026 public consultation on stop placement for the Stoney Creek and Mount Hope
  zones is under way now.

#### 12b. The Schedule 25 accessible-taxi review is OVERDUE. Finder 05 was right, and it is now documented.

**Verified absence, by method:** I grepped all 7,380 rows of the 2024–2026 attachment index
across all eleven committees for `taxi`, `licens`, `vehicle for hire`, `transportation
network`, `schedule 25`. **The only accessible-taxi items in three years of agendas are
three ACPD items, all from one meeting on December 9, 2025.** No Planning Committee report
on Licensing Code Schedule 25 has come forward in 2024, 2025 or 2026. This is an index-wide
enumeration, not a failed fetch.

The three December 2025 items, loaded and read:

**ACPD item 9.3 — "Delegation to the Planning Committee respecting Accessible Taxis"**
(DocumentId 478152, LOADED-OK), quoted:
> "WHEREAS, the Accessibility Committee for Persons with Disabilities (ACPD) has significant
> reservations about the current state of Accessible Taxis in the City of Hamilton;
> WHEREAS, **By-law and Licensing is reviewing the City's Licensing Code, Schedule 25, which
> includes the Financial Incentive Program for Accessible Taxis**;
> WHEREAS, **there are currently 14 Accessible Taxis participating in the Accessible Taxi
> Financial Incentive Program**, including both Blue Line and Hamilton Cab;
> WHEREAS, **if there is no effort made to correct the situation, the city will have no more
> Accessible Taxis on the road by 2027** and there needs to be a plan to rectify this
> situation."

**ACPD item 9.4 — "Correspondence respecting Lack of On Demand Transport and the Collapse of
the Accessible Taxi Financial Incentive Program"** (DocumentId 478153 + Appendix A 478154,
both LOADED-OK), quoted:
> "WHEREAS, the ride share companies are not providing accessible services in accordance
> with the Accessibility for Ontarians with Disabilities Act, and must either pay their full
> share or provide full service; and WHEREAS, our **taxi industry is quickly reaching a
> crisis** and needs support and Accessible On-Demand Transportation is required to fill the
> many gaps in our conventional accessible transit and paratransit services."

**Ship instruction:** this hardens finder 05's "Accessible Taxi Financial Incentive Program
— COLLAPSING, not yet ended" into something dated and quantified: **14 accessible taxis
enrolled as of December 2025**, the City's own accessibility committee on the record that
the fleet reaches **zero by 2027** absent intervention, and the Schedule 25 review that
would fix it **still not before Planning Committee as of late July 2026**.
⚠ Phrase true in both windows: *"The Accessible Taxi Financial Incentive Program is still
open, with 14 accessible taxis enrolled as of December 2025. The City's accessibility
committee has formally warned Council that without action there will be no accessible taxis
on the road by 2027. A review of Licensing Code Schedule 25, which contains the incentive,
was under way at By-law and Licensing in December 2025 and had not returned to Planning
Committee as of the July 27, 2026 agenda."* Do NOT write that the programme has ended.

---

## D. If budget remains

### 13. City Enrichment Fund grantee list as a programme index — **DONE. One new agency, and a useful negative.**

Method: finder 05's extraction of the 2026 CEF recommendations survived on disk
(`cef2026_appA.txt`, 3,276 lines = REVISED Appendix "A" to report GRA26003, 47 pages, dated
2026-05-20). I mined it **as a name index**, not as a funder sweep, per the standing fact that
the province-wide funder register is already built. I grepped the whole appendix for
disability, accessibility, autism, Deaf, blind, wheelchair, special-needs, inclusion, adaptive,
brain-injury, Down syndrome, cerebral, mental-health, respite, caregiver and ability terms, and
read every hit in context.

**The one new agency: Grace Anglican Church — Graceful Abilities Day Program.**
> "MYF - CS - E11 · **Grace Anglican Church** · **Graceful Abilities Day Program** · rating A ·
> 2025 $13,921 · programme budget $110,781 · amount requested $25,781 · **2026 recommended
> $13,921**" (multi-year funded)

Verified independently and in full — see extract record 1. It is an adult day program for
adults with developmental disabilities, running Wednesdays and Fridays 9:30–16:30 out of Grace
Anglican Church, **157 Mill Street North, Waterdown** (Waterdown is in former Flamborough,
amalgamated into the City of Hamilton in 2001 — **in area**), at **$715 per month for two days
a week**, with intake by emailed application to Tracey Adomeit,
dayprogram@graceanglicanwaterdown.org · (905) 689-6715 ext. 83. Its own page states it is
"funded in part by the City of Hamilton Enrichment Fund", and a second independent source (the
Diocese of Niagara's news site) covers it. Not in the inventory and not in any of the six
finders' extracts.

**The useful negative: the "Accessibility" stream is fully covered already.** The SAL-E
Accessibility stream has exactly **four** grantees in 2026, and **all four are already in the
pool** (finder 05 has them):
> "SAL - E1 Flamborough Dundas Soccer Club — Sport & Active Lifestyles · **SAL - E2 Royal
> Hamilton Yacht Club — RHYC Able Sail** · SAL - E3 Hamilton Aquatic Club — HAC Para Ready
> Program · SAL - E4 TEAD Therapeutic Riding Centre — Subsidies. Accessibility Total $28,500 →
> $19,497."

**And a trap worth recording so nobody re-sweeps it: SAL-D "Sport Development/Inclusion" is not
a disability stream.** It has 40 grantees, and "inclusion" there means equity-deserving groups
broadly — Black youth, francophone, newcomer, queer, women's leagues. Reading the eligibility
rather than the stream title, **only one of the 40 is disability**: "SAL - D27 Saltfleet Stoney
Creek Soccer Club — **SSC - Special Needs & All Abilities Program**", already in the pool. This
is the title-versus-prose rule applied to a funding stream name.

Everything else the disability-term grep surfaced across all 47 pages was already carried or
already in the pool: Disability Justice Network of Ontario ("Disabled Youth in Action –
Organizing Care in Times of Crisis", CCH-B43) · Hamilton Brain Injury Association (MYF-CS-F4) ·
The Down Syndrome Association of Hamilton ("O.W.L.S.", CS-H26, rated D, **$0 recommended**) ·
Hamilton Roundtable for Poverty Reduction / Hamilton Community Legal Clinic ("Canada Disability
Benefit Outreach in Hamilton", CS-H4) · Canadian Mental Health Association · Compass Community
Health · St. Matthew's House · Flamborough Connects · Glanbrook / Dundas / Ancaster Community
Services. One out-of-scope hit: "CS - H14 Sai Dham Food Bank — Seniors & Disabled Grocery
Delivery Program", rated C with **$0 recommended** and no evidence of Hamilton delivery — not
pursued.
