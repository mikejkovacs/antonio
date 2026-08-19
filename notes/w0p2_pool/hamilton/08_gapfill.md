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

### 2. Is Banyan Community Services the SOLE APSW holder in Hamilton? — **PARTLY SETTLED / "sole" NOT CONFIRMABLE**

See the hunt record for method. Result recorded there and in the extract.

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

### 4. Fedcap Canada's currency as Employment Ontario SSM for Hamilton — **see below**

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

**Centre de santé communautaire Hamilton/Niagara (CSCHN) — see below.**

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

### 8. Hamilton Public Library accessibility services beyond Home Library Service — **see below**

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

### 10. RHYC Able Sail and S.W.A.M. Hamilton fees and age bands — **see below**

### 11. CNIB Hamilton "Mobile Hub" — **see below**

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

### 13. City Enrichment Fund grantee list as a programme index — **see below**
