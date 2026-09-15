# W2 Windsor pass 2 — 13_pass2_index_snowball: indexes and the leads, exhausted

Three-way sweep: the orchestrating agent (item 4 — one more snowball level on every named LEAD)
plus two declared **claude-sonnet-5** sub-agents — "Windsor healthline + funder grant indexes"
(items 1 and 3) and "Windsor OHT partners + CL child pages" (items 2 and 5). All three read
`register_names.txt` (the 145-name pass-1 register) before writing anything up, and grepped
`data/local_resources.csv` / `data/programs.csv` per candidate. Full method detail, every host
hit, and every cap/truncation is in the companion hunt file, `13_pass2_index_snowball_hunt.md`.

**Method-correcting finding (read before reusing this modality's approach elsewhere):** pass 1's
healthline sweep used `alphaListing.aspx?region=WindsorEssex&letter=<A-Z>` — this parameter is
**silently ignored** by the site (all 26 letters render byte-identical content, confirmed by diff:
only the hidden `__VIEWSTATE` blob differs). The working parameter is `filter=`, not `letter=`
(`alphaListing.aspx?filter=<A-Z>&region=WindsorEssex`). Re-running the full alphabet with the
correct parameter recovered **1,184 unique `displayService.aspx?id=` records**, not the partial
set pass 1's `06_snowball_sub_healthline.md` covered (12 letters + a keyword subset). See the hunt
file for the full detail — this is a load-bearing instrument finding for any future
eriestclairhealthline.ca sweep.

**Region-split finding (brief item 1):** the healthline exposes exactly **four** `region=` values,
confirmed from the page's own `<a href>` set on every letter: `WindsorEssex`, `ChathamKent`,
`SarniaLambton`, and a broader `ErieStClair` (all three combined). There is **no** further split of
`WindsorEssex` into a Windsor-city-only or Essex-County-only region value — city is only visible
per-record (and, per the hunt file, the listing's city column reflects the registrant's
HQ/mailing address, not necessarily the delivery city — a real method trap, documented below).

---

## Candidates

### Ontario Health atHome — Erie St. Clair

- **What it is:** The Erie St. Clair region's home-and-community-care access point (the former LHIN
  / Home and Community Care Support Services, rebranded "Ontario Health atHome" province-wide). A
  Windsor-Essex Ontario Health Team (WEOHT) partner. Assigns a Care Coordinator who assesses need
  and arranges in-home nursing/therapy, specialized community services, school health supports,
  adult day programs, and supportive housing placements — the parent access point for the three
  child programmes below.
- **Who runs it:** Ontario Health atHome (provincial agency), Erie St. Clair local office.
- **Which municipality/municipalities:** Serves all of Windsor-Essex (Erie St. Clair region also
  covers Chatham-Kent, Sarnia-Lambton).
- **Catchment:** Erie St. Clair LHIN-successor region.
- **Disability hook:** Core mandate is people with physical, cognitive, and complex health needs
  living at home; explicit intake stream for disability-related home/community care.
- **Ages:** All ages (a distinct Child & Youth Services stream — School Health Support Services
  below — plus adult/senior streams).
- **Cost / value:** Publicly funded; no fee for care-coordination or assessed services.
- **How to apply:** Self-referral, family referral, or referral from any health provider.
- **URLs:** `https://healthcareathome.ca/region/erie-st-clair/` ;
  `https://ontariohealthathome.ca/care-coordination/`
- **Contact:** Via regional office locator on site; no single phone number captured this pass.
- **Currency evidence:** Fetched live 2026-09-14, plain curl, no block.
- **Confidence:** High — matches an already-established, already-carried pattern exactly (Ontario
  Health atHome rows already exist for Hamilton Niagara Haldimand Brant, North Simcoe Muskoka,
  Toronto, York/south Simcoe, Peel/Halton, and Champlain — Erie St. Clair is a genuine gap in that
  pattern).
- **Modality + provenance:** 13_pass2_index_snowball — WEOHT partner-list snowball (sub-agent
  "Windsor OHT partners + CL child pages," claude-sonnet-5).
- **Already carried?** `grep -i "ontario health athome\|home and community care support" data/*.csv`
  → rows exist for six OTHER regions, none for Erie St. Clair / Windsor-Essex. NEW, following an
  established pattern.

### Ontario Health atHome — Adult Day Programs

- **What it is:** Partial/full-day supervised community-based programming for adults living at
  home, explicitly including people with physical disabilities, those recovering from stroke or
  brain injury, and people with Alzheimer's/related dementias — recreational/social activities,
  meals, personal care, and caregiver respite.
- **Who runs it:** Ontario Health atHome, Erie St. Clair (delivered via contracted community
  agencies; specific Windsor-Essex delivery site(s) not named on the fetched page).
- **Which municipality/municipalities:** Windsor-Essex (exact site locations not listed).
- **Catchment:** Erie St. Clair region.
- **Disability hook:** Explicit — physical disabilities, stroke/brain injury recovery, dementia.
- **Ages:** Adults (no explicit bound stated).
- **Cost / value:** Not stated on the fetched page.
- **How to apply:** Through a Care Coordinator assessment (parent row).
- **URLs:** `https://ontariohealthathome.ca/supportive-living/adult-day-programs/`
- **Contact:** Via Care Coordination intake.
- **Currency evidence:** Fetched live 2026-09-14, plain curl.
- **Confidence:** High on existence/eligibility; medium on Windsor-Essex-specific site details (not
  named on page).
- **Modality + provenance:** 13_pass2_index_snowball — WEOHT partner-list snowball, child of
  Ontario Health atHome — Erie St. Clair.
- **Already carried?** No.

### Ontario Health atHome — Supportive Housing

- **What it is:** Supported independent-living housing for people with physical or cognitive
  disabilities, mental health issues, HIV/AIDS, and other conditions, in shared or apartment-style
  accommodation with on-site personal support (24-hour staff response) arranged through Ontario
  Health atHome. Buildings are owned/operated by non-profits; rent is geared-to-income or
  subsidized.
- **Who runs it:** Ontario Health atHome (funder/coordinator of the personal-support component) +
  independent non-profit housing operators.
- **Which municipality/municipalities:** Windsor-Essex (specific buildings not named).
- **Catchment:** Erie St. Clair region.
- **Disability hook:** Explicit — physical/cognitive disabilities, mental health, HIV/AIDS.
- **Ages:** Adults (seniors also served).
- **Cost / value:** Rent income-geared or subsidized; personal support itself has no fee.
- **How to apply:** Care Coordinator determines eligibility and connects to a building/unit.
- **URLs:** `https://ontariohealthathome.ca/supportive-living/supportive-housing/`
- **Contact:** Via Care Coordination intake.
- **Currency evidence:** Fetched live 2026-09-14, plain curl.
- **Confidence:** High on programme existence; low on which specific Windsor-Essex buildings
  participate (essentially a routing layer over locally-carried supportive-housing buildings —
  **check for overlap with the already-carried "CHR-WEC Special Needs Housing" and "Windsor Essex
  Community Housing Corporation" rows** before finalizing, this may describe the same buildings
  from the coordination side).
- **Modality + provenance:** 13_pass2_index_snowball — WEOHT partner-list snowball.
- **Already carried?** No standalone row for this coordination layer.

### Ontario Health atHome — School Health Support Services

- **What it is:** In-school medical and rehabilitative assistance for students with complex health
  problems and disabilities (public, private, and home-schooled students), enabling attendance and
  participation in school routines. Priority-needs basis; a Care Coordinator builds a supportive
  care plan per student.
- **Who runs it:** Ontario Health atHome, Erie St. Clair.
- **Which municipality/municipalities:** Windsor-Essex school boards (public/Catholic/private/
  home-school streams all referenced).
- **Catchment:** Erie St. Clair region.
- **Disability hook:** Explicit — "students with complex health problems and disabilities,"
  developmental delays.
- **Ages:** School-age (JK–12, home-school included).
- **Cost / value:** Publicly funded, no fee.
- **How to apply:** Referral/assessment process differs by stream.
- **URLs:** `https://ontariohealthathome.ca/community-care/school-supports/school-support-services/`
- **Contact:** Via Care Coordination intake.
- **Currency evidence:** Fetched live 2026-09-14, plain curl.
- **Confidence:** High — a well-documented, named provincial programme with a clear disability
  gate; fills a real query gap for caregivers of school-age kids with complex needs. Note the
  already-carried programme `prog_oh_athome_school_health` exists for **another region** (Hamilton
  Niagara Haldimand Brant) — this is the Erie St. Clair-specific equivalent, follow that row's
  schema.
- **Modality + provenance:** 13_pass2_index_snowball — WEOHT partner-list snowball.
- **Already carried?** `grep -i "school health support" data/programs.csv` → `prog_oh_athome_school_health`
  exists for HNHB only. NEW for Erie St. Clair, same programme pattern.

### University of Windsor — Student Accessibility Services (SAS)

- **What it is:** Academic accommodations office for University of Windsor students with
  disabilities — intake/assessment for accommodations, exam/test scheduling accommodations,
  transition programmes, and faculty-facing accommodation coordination.
- **Who runs it:** University of Windsor.
- **Which municipality/municipalities:** Windsor (main campus).
- **Catchment:** University of Windsor students only (not a general community programme).
- **Disability hook:** Explicit — academic accommodations for students with disabilities (physical,
  sensory, learning, mental-health, chronic-illness).
- **Ages:** Post-secondary students (typically 18+).
- **Cost / value:** Free to enrolled students.
- **How to apply:** Intake Questionnaire; deadlines first Friday of November (Fall) / first Friday
  of March (Winter); case-by-case for temporary/intersession accommodations.
- **URLs:** `https://www.uwindsor.ca/studentaccessibility/`
- **Contact:** Not captured this pass.
- **Currency evidence:** Fetched live 2026-09-14; intake deadlines quoted are dated to the current
  academic year on the live page — refresh annually if carried.
- **Confidence:** High on existence/process.
- **Modality + provenance:** 13_pass2_index_snowball — WEOHT partner-list snowball.
- **Already carried?** No. Distinct from the already-carried "APEX — Adaptive Physical Exercise
  Program (University of Windsor / Community Living Windsor-Essex)," which is a recreation
  programme, not the academic-accommodations office.

### Community Living Windsor — Respite (respite apartment)

- **What it is:** A dedicated respite apartment offering short-term, one-on-one-supported stays in
  a private, accessible setting (entry ramp, high-low bed, ceiling lifts, widened doorways). One
  person supported at a time.
- **Who runs it:** Community Living Windsor (parent org already carried).
- **Which municipality/municipalities:** Windsor.
- **Catchment:** Families already connected with CLW ("only families connected with CLW are
  eligible").
- **Disability hook:** Intellectual/developmental disability; not suitable for some challenging
  behavioural needs.
- **Ages:** Not specified.
- **Cost / value:** Full cost ~$745/night; **member rate $10/night** (staffing included). Free CLW
  membership required first.
- **How to apply:** Online membership application, then a service-procedures/fee-schedule review
  before booking.
- **URLs:** `https://www.clwindsor.org/respite`
- **Contact:** 7025 Enterprise Way, Windsor, ON N8T 3N6; 519-974-4221; Mon–Fri 8:30am–4:30pm.
- **Currency evidence:** Fetched live 2026-09-14 via WebFetch (curl alone returned only a JS shell —
  see hunt log).
- **Confidence:** High.
- **Modality + provenance:** 13_pass2_index_snowball — Community Living Windsor child-page sweep.
- **Already carried?** Parent org carried; this specific programme page/fee detail is new
  granularity.

### Community Living Windsor — Fee-for-Service (incl. event-based support)

- **What it is:** Purchase of individualized or small-group support from a trained CLW employee —
  ongoing recurring support (re-planned every 4 months) or one-off event-based support (e.g. a
  community outing). A cost calculator on-site estimates fees by need level.
- **Who runs it:** Community Living Windsor.
- **Which municipality/municipalities:** Windsor(-Essex).
- **Catchment:** Not explicitly stated; implicitly Windsor-Essex.
- **Disability hook:** Intellectual/developmental disability.
- **Ages:** Not specified.
- **Cost / value:** Three weekly tiers — Group-Independent $70–$1,120/wk; Group-Direct Support
  $123–$1,960/wk; 1:1 Direct Support $175–$2,800/wk. Event-based example (Bright Lights Windsor):
  $40 (1:5 ratio) or $120 (1:1) — a rare hard-dollar data point for this landscape.
- **How to apply:** Free membership first, then log in as member to purchase support; ~2-week
  implementation.
- **URLs:** `https://www.clwindsor.org/feeforservice` ;
  `https://www.clwindsor.org/ffs-member-eventbasedsupport`
- **Contact:** Org-wide contact above; event bookings via Katie McIntosh, 519-890-4961 /
  katie.mcintosh@clwindsor.org.
- **Currency evidence:** Fetched live 2026-09-14 via WebFetch.
- **Confidence:** High.
- **Modality + provenance:** 13_pass2_index_snowball — Community Living Windsor child-page sweep.
- **Already carried?** Parent org carried; new granularity.

### Community Living Windsor — Employment Support

- **What it is:** Free job-coaching and career-support — job development/matching, job search help,
  resume/interview prep, on-site coaching, transportation/independence-skills training.
- **Who runs it:** Community Living Windsor.
- **Which municipality/municipalities:** **Windsor only** — the page explicitly states CLW "only
  support[s] people in Windsor, Ontario" for this service and cannot help with jobs outside that
  area.
- **Catchment:** City of Windsor only — **narrower than CLW's general Windsor-Essex catchment, a
  material distinction.**
- **Disability hook:** Explicit — "adults with an intellectual disability."
- **Ages:** Adults.
- **Cost / value:** Free.
- **How to apply:** Contact form specifying job-seeker status and intellectual disability.
- **URLs:** `https://www.clwindsor.org/employmentsupport`
- **Contact:** Erica Taylor, Manager of Employment — erica.taylor@clwindsor.org, (519) 567-7734.
- **Currency evidence:** Fetched live 2026-09-14 via WebFetch.
- **Confidence:** High.
- **Modality + provenance:** 13_pass2_index_snowball — Community Living Windsor child-page sweep.
- **Already carried?** Parent org carried; **the Windsor-only catchment restriction is a material
  correction** against assuming all CLW services are Windsor-Essex-wide. A parallel Essex-County-only
  Career Compass employment programme exists at Community Living Essex County (below) — the two
  together cover the whole area, but as two distinct, non-overlapping services.

### Community Living Windsor — Remote Supports

- **What it is:** Short remote check-ins (phone/text/video) for tasks not requiring an in-person
  supporter — medication reminders, task prompts, cooking guidance, tech support, activity
  planning.
- **Who runs it:** Community Living Windsor.
- **Which municipality/municipalities:** Windsor(-Essex).
- **Catchment:** Not explicitly stated.
- **Disability hook:** Intellectual/developmental disability.
- **Ages:** Not specified.
- **Cost / value:** Tiered by call length: 3-min $4.50, 5-min $7.50, 10-min $14.50. CLW maintains a
  small technology fund for those who can't afford a device; Passport funding can also cover tech
  costs.
- **How to apply:** Contact form; individual planning meeting to set up preferences.
- **URLs:** `https://www.clwindsor.org/remote-supports`
- **Contact:** Org-wide contact above.
- **Currency evidence:** Fetched live 2026-09-14 via WebFetch.
- **Confidence:** High.
- **Modality + provenance:** 13_pass2_index_snowball — Community Living Windsor child-page sweep.
- **Already carried?** Parent org carried; new granularity.

### Community Living Windsor — Government Support (DSO/Passport navigation)

- **What it is:** CLW's free facilitation service for accessing Developmental Services Ontario
  (DSO) funding — Passport funding (minimum $5,500/year for eligible adults), community
  participation funding, caregiver respite funding, housing supports (group living, SIL, host
  family), employment assistance funding, person-directed planning, specialized/behavioural
  services access.
- **Who runs it:** Community Living Windsor (facilitator; DSO South West Region, already carried,
  is the funder).
- **Which municipality/municipalities:** Windsor-Essex (via DSO South West).
- **Catchment:** Windsor-Essex / DSO South West region.
- **Disability hook:** Explicit — adults with intellectual/developmental disabilities.
- **Ages:** Adults.
- **Cost / value:** Free facilitation; Passport funding itself minimum $5,500/year.
- **How to apply:** Contact DSO directly (1-855-437-6797) or via CLW's free navigation support.
- **URLs:** `https://www.clwindsor.org/government-support`
- **Contact:** Org-wide contact above.
- **Currency evidence:** Fetched live 2026-09-14 via WebFetch.
- **Confidence:** High; **cross-check the $5,500 Passport minimum against the already-carried
  Passport programme row for currency/consistency.**
- **Modality + provenance:** 13_pass2_index_snowball — Community Living Windsor child-page sweep.
- **Already carried?** Parent org and DSO South West Region both carried; this is CLW's own
  navigation/facilitation layer, new granularity.

### Community Living Windsor — Personalized Service Navigation

- **What it is:** A free, ongoing "Personal Service Navigator" who helps apply for DSO/government
  funding, connects people to services, and adjusts support as needs change over a lifetime.
- **Who runs it:** Community Living Windsor.
- **Which municipality/municipalities:** Windsor-Essex.
- **Catchment:** Windsor-Essex.
- **Disability hook:** Intellectual/developmental disability.
- **Ages:** Not specified.
- **Cost / value:** Free.
- **How to apply:** Phone 519-974-4221 ext. 221 to be matched with a navigator.
- **URLs:** `https://www.clwindsor.org/servicenavigation`
- **Contact:** family@clwindsor.org (24/7 email); Manager Katie McIntosh, ext. 260.
- **Currency evidence:** Fetched live 2026-09-14 via WebFetch.
- **Confidence:** High.
- **Modality + provenance:** 13_pass2_index_snowball — Community Living Windsor child-page sweep.
- **Already carried?** Parent org carried; new granularity — a distinct, nameable standing human
  intake point, the kind of "navigator" row this project tracks elsewhere.

### Community Living Windsor — Family Support

- **What it is:** Support for families caring for a loved one with an intellectual disability at
  home — invoice/balance management for purchased supports (online portal) and connection to CLW's
  broader services.
- **Who runs it:** Community Living Windsor.
- **Which municipality/municipalities:** Windsor-Essex.
- **Catchment:** Windsor-Essex.
- **Disability hook:** Intellectual/developmental disability.
- **Ages:** Not specified.
- **Cost / value:** Fee-for-service billing/invoicing layer.
- **How to apply:** Contact directly; portal access via timms.mybsc.ca.
- **URLs:** `https://www.clwindsor.org/familysupport`
- **Contact:** family@clwindsor.org; org-wide phone; 5 named Managers of Supports with individual
  extensions (221, 232, 235, 260, 326, 423).
- **Currency evidence:** Fetched live 2026-09-14 via WebFetch.
- **Confidence:** Medium — mechanically clear (billing portal) but thin on what "support" beyond
  invoicing consists of.
- **Modality + provenance:** 13_pass2_index_snowball — Community Living Windsor child-page sweep.
- **Already carried?** Parent org carried; new granularity.

### Community Living Windsor — Financial Planning (DTC / RDSP / Henson Trust guidance)

- **What it is:** Informational/navigation support pointing families to the Disability Tax Credit,
  Registered Disability Savings Plans (federal matching contributions, 10-year hold), and Henson
  (absolute discretionary) Trusts that protect ODSP eligibility while allowing supplementary family
  financial support.
- **Who runs it:** Community Living Windsor (information/navigation only — DTC is CRA, RDSP is
  federal, trusts require a lawyer).
- **Which municipality/municipalities:** Windsor-Essex.
- **Catchment:** Windsor-Essex (informational — no geographic restriction on the underlying federal
  programmes).
- **Disability hook:** Explicit — DTC/RDSP/Henson Trusts are core disability-financial-planning
  tools.
- **Ages:** Not specified.
- **Cost / value:** Free guidance; underlying tools have their own fee/legal-cost structures.
- **How to apply:** Contact CLW; consult a lawyer for trust set-up.
- **URLs:** `https://www.clwindsor.org/financialplanning`
- **Contact:** Org-wide contact above.
- **Currency evidence:** Fetched live 2026-09-14 via WebFetch.
- **Confidence:** Medium-high — matches known programme mechanics but is CLW's own summary; source
  DTC/RDSP/Henson Trust facts to the primary federal pages if carried.
- **Modality + provenance:** 13_pass2_index_snowball — Community Living Windsor child-page sweep.
- **Already carried?** The underlying federal/provincial programmes (DTC, RDSP, Henson Trusts) are
  very likely already carried elsewhere in Layer 1 — this row is specifically **CLW's own local
  navigation/guidance service** pointing to them. **De-dup check needed** against existing DTC/RDSP/
  Henson rows before ingest.

### Community Living Windsor — Bursaries

- **What it is:** Four distinct annual awards: (1) Richard Ruston After High School Education
  Award — for people with intellectual disabilities pursuing post-secondary education; (2) CLW
  Employee Education Bursary — $1,000 × up to 5/year, staff studying disability-related fields
  (not client-facing); (3) Malcolm Jeffreys Memorial Leadership Award — $1,000/year, students
  showing leadership (deadline June 1); (4) CLW Scholarship — 2nd-year Developmental Service
  Worker diploma students at St. Clair College with demonstrated commitment to people with
  intellectual disabilities.
- **Who runs it:** Community Living Windsor.
- **Which municipality/municipalities:** Windsor (St. Clair College scholarship tied to the Windsor
  campus).
- **Catchment:** Varies by award; #1 and #4 are the client/community-facing ones.
- **Disability hook:** #1 explicit; #4 indirect (rewards commitment to the sector, not itself
  disability-gated for the recipient).
- **Ages:** Not specified (post-secondary-age implied for #1 and #4).
- **Cost / value:** $1,000/year (#3); amount not stated for #1; up to 5 × $1,000 (#2, staff-only).
- **How to apply:** PDF applications on-site; St. Clair College's own portal for #4.
- **URLs:** `https://www.clwindsor.org/bursaries`
- **Contact:** Org-wide contact above.
- **Currency evidence:** Fetched live 2026-09-14 via WebFetch.
- **Confidence:** Medium — a genuinely low-profile find (small bursaries families wouldn't find on
  their own), but low-reach (annual, competitive, small dollar amounts).
- **Modality + provenance:** 13_pass2_index_snowball — Community Living Windsor child-page sweep.
- **Already carried?** No.

### Community Living Windsor — MyCommunityHub

- **What it is:** A registration/discovery tool (CLW: "separate from CLW, but we are excited to
  provide you with the resource") helping people find and register for free and paid community/
  virtual programmes, filterable by cost, with virtual offerings available province-wide.
- **Who runs it:** MyCommunityHub (a separate platform CLW promotes/uses; also used by Community
  Living Essex County — see its Virtual Supports row below).
- **Which municipality/municipalities:** Windsor-Essex based; virtual programmes may be province-
  wide.
- **Catchment:** Windsor-Essex (in-person) / Ontario-wide (virtual).
- **Disability hook:** Indirect — a general registration tool, but CLW/CLEC use it to list their
  own disability-specific virtual programming.
- **Ages:** Not specified (broad).
- **Cost / value:** Mixed — filterable free vs paid.
- **How to apply:** Self-serve via mycommunityhub.ca.
- **URLs:** `https://www.clwindsor.org/mycommunityhub`
- **Contact:** Org-wide contact above.
- **Currency evidence:** Fetched live 2026-09-14 via WebFetch.
- **Confidence:** Medium — a real, distinct tool, but its own eligibility/fee structure is
  inherently generic (an index, not a programme).
- **Modality + provenance:** 13_pass2_index_snowball — Community Living Windsor child-page sweep.
- **Already carried?** No.

### Community Living Essex County — Access Services (DSO intake facilitation)

- **What it is:** Facilitates the DSO intake process — completing the Application for
  Developmental Supports and Services (ADSS) and the Support Intensity Scale (SIS) assessment
  across two meetings, producing an assessor's report used for service planning.
- **Who runs it:** Community Living Essex County (parent org already carried).
- **Which municipality/municipalities:** Essex County.
- **Catchment:** Essex County (DSO itself serves all of Ontario; this is CLEC's local facilitation).
- **Disability hook:** Explicit — requires "completed psychological assessment confirming
  developmental disability."
- **Ages:** 18+ (explicit).
- **Cost / value:** Not stated (DSO intake itself is free).
- **How to apply:** Two meetings with DSO assessors; also linked via dsontario.ca.
- **URLs:** `https://communitylivingessex.org/services/access-services/`
- **Contact:** Shelbey Pillon, 519-776-6483 ext. 276, spillon@communitylivingessex.org.
- **Currency evidence:** Fetched live 2026-09-14 via WebFetch.
- **Confidence:** High — concrete, well-specified eligibility.
- **Modality + provenance:** 13_pass2_index_snowball — Community Living Essex County child-page
  sweep.
- **Already carried?** Parent org and DSO South West Region both carried; this is CLEC's own
  facilitation layer, new granularity (parallel to CLW's Government Support row above).

### Community Living Essex County — Accommodation Supports

- **What it is:** 24-hour staffed support for youth and adults living in a CLEC-owned home —
  daily living, medical care, financial management, active-living/life-skills support.
- **Who runs it:** Community Living Essex County.
- **Which municipality/municipalities:** Essex County.
- **Catchment:** Essex County.
- **Disability hook:** "Any adult who does not live in their family home, cannot live independently
  and needs 24-hour support" — intellectual/developmental disability.
- **Ages:** Youth and adults.
- **Cost / value:** Not stated.
- **How to apply:** Information form on site; manager follow-up.
- **URLs:** `https://communitylivingessex.org/services/accommodation-supports/`
- **Contact:** Shelbey Pillon (as above).
- **Currency evidence:** Fetched live 2026-09-14 via WebFetch.
- **Confidence:** High.
- **Modality + provenance:** 13_pass2_index_snowball — Community Living Essex County child-page
  sweep.
- **Already carried?** Parent org carried; new granularity.

### Community Living Essex County — Career Compass Employment Supports

- **What it is:** CLEC's Employment Ontario-funded employment service ("Real work for real pay!")
  — job development, on-site coaching, skills training, resume/interview prep, career pathway
  planning, work experience, small-business-startup support. Includes a Youth in Action summer
  work-experience stream and a jobPath training component.
- **Who runs it:** Community Living Essex County; part-funded by Employment Ontario.
- **Which municipality/municipalities:** Essex County.
- **Catchment:** Essex County.
- **Disability hook:** Explicit — "people with intellectual disabilities," "Creating a Diverse &
  Inclusive Workforce across Essex County."
- **Ages:** Not specified (Youth in Action implies a youth stream alongside the general adult
  service).
- **Cost / value:** Not stated (typically free to job seekers).
- **How to apply:** Via CLEC's general contact form.
- **URLs:** `https://communitylivingessex.org/services/career-compass-employment-supports/`
- **Contact:** General CLEC contact form.
- **Currency evidence:** Fetched live 2026-09-14 via WebFetch.
- **Confidence:** High on scope; low on contact specifics.
- **Modality + provenance:** 13_pass2_index_snowball — Community Living Essex County child-page
  sweep.
- **Already carried?** Parent org carried; new granularity. Note the parallel to CLW's Employment
  Support (Windsor-only) above — this is the Essex County equivalent, worth keeping distinct given
  CLW's explicit Windsor-only catchment restriction.

### Community Living Essex County — Community Participation Supports

- **What it is:** Connects adults with intellectual disabilities to leisure, recreation, practical
  learning, and volunteer opportunities in the community, matched to individual interests via a
  support worker.
- **Who runs it:** Community Living Essex County.
- **Which municipality/municipalities:** Essex County (multiple community-based locations).
- **Catchment:** Essex County.
- **Disability hook:** Explicit — "adults who have an intellectual disability."
- **Ages:** Adults.
- **Cost / value:** Not stated (passport/personal funds referenced).
- **How to apply:** Inquiry form; manager follow-up. A downloadable Community Resources and
  Activities Guide is also available.
- **URLs:** `https://communitylivingessex.org/services/community-participation-supports/`
- **Contact:** Shelbey Pillon (as above), for passport/personal-funds purchase.
- **Currency evidence:** Fetched live 2026-09-14 via WebFetch.
- **Confidence:** High.
- **Modality + provenance:** 13_pass2_index_snowball — Community Living Essex County child-page
  sweep.
- **Already carried?** Parent org carried; new granularity.

### Community Living Essex County — Enhanced Specialized Services (ESS)

- **What it is:** Intensive clinical support, assessment, and short-term treatment for people with
  dual diagnosis (intellectual disability + mental health/challenging behaviours) whose needs
  exceed the current support system's capacity — an "urgent" (not emergency-crisis) service. Three
  delivery modes: In-Home Support, Safe Space Services (24-hour residential, typically up to 2
  weeks), and Treatment Space Services (secure residential, typically up to 3 months, max 1 year).
  Clinical supervision from Regional Support Associates (RSA), already carried as a standalone
  entity.
- **Who runs it:** Community Living Essex County, clinically supervised by Regional Support
  Associates (RSA).
- **Which municipality/municipalities:** Essex County.
- **Catchment:** Essex County.
- **Disability hook:** Explicit — intellectual disability diagnosis + challenging behaviours or
  dual diagnosis.
- **Ages:** 18+.
- **Cost / value:** Not stated.
- **How to apply:** Contact RSA for urgent clinical response; 24-hour weekday response depending
  on urgency.
- **URLs:** `https://communitylivingessex.org/services/enhanced-specialized-services/`
- **Contact:** Shelbey Pillon (purchase-with-funds); RSA for urgent clinical access.
- **Currency evidence:** Fetched live 2026-09-14 via WebFetch.
- **Confidence:** High — one of the more operationally detailed finds this pass (explicit
  eligibility, three named service tiers with duration caps).
- **Modality + provenance:** 13_pass2_index_snowball — Community Living Essex County child-page
  sweep.
- **Already carried?** Parent org and RSA both already carried separately; this row documents the
  specific CLEC-delivered/RSA-supervised programme connecting the two — **also see the correction
  below: RSA's own `serves_municipalities` field does not currently list any Windsor/Essex
  municipality (a gap flagged in `06_snowball.md`); this ESS row depends on that gap being fixed.**

### Community Living Essex County — Family Home Program

- **What it is:** Matches people with intellectual disabilities to host families/individuals
  willing to share their home, after a thorough screening process (criminal/character checks,
  family interviews, capability evaluation, environmental assessment, service agreement,
  orientation/ongoing training).
- **Who runs it:** Community Living Essex County.
- **Which municipality/municipalities:** Essex County.
- **Catchment:** Essex County.
- **Disability hook:** Explicit — people with intellectual disabilities.
- **Ages:** Not specified.
- **Cost / value:** Not stated.
- **How to apply:** Information form; manager follow-up.
- **URLs:** `https://communitylivingessex.org/services/family-home-program/`
- **Contact:** Shelbey Pillon (as above).
- **Currency evidence:** Fetched live 2026-09-14 via WebFetch.
- **Confidence:** High on existence/screening process; low on age/fee.
- **Modality + provenance:** 13_pass2_index_snowball — Community Living Essex County child-page
  sweep.
- **Already carried?** Parent org carried; new granularity. This "host family" model parallels
  what CLW's Government Support page calls "host family supports" under DSO housing options —
  **cross-check they're not duplicate descriptions of the same underlying provincial model.**

### Community Living Essex County — Personal Outcomes Planning

- **What it is:** Individualized planning process with a facilitator to identify a person's goals
  around Personal Choice, Independence, Rights, and Social Inclusion, then connect them to
  matching services/resources.
- **Who runs it:** Community Living Essex County.
- **Which municipality/municipalities:** Essex County.
- **Catchment:** Essex County.
- **Disability hook:** Intellectual disability (CLEC's core population).
- **Ages:** Not specified.
- **Cost / value:** Not stated.
- **How to apply:** Online form; manager follow-up, or direct contact for passport/personal-funds
  purchase.
- **URLs:** `https://communitylivingessex.org/services/personal-outcomes-planning/`
- **Contact:** Shelbey Pillon (as above).
- **Currency evidence:** Fetched live 2026-09-14 via WebFetch.
- **Confidence:** Medium — real and distinct, but thin (largely a planning methodology, not a
  service with hard eligibility/fee facts).
- **Modality + provenance:** 13_pass2_index_snowball — Community Living Essex County child-page
  sweep.
- **Already carried?** Parent org carried; new granularity.

### Community Living Essex County — Respite Supports (in and out of home)

- **What it is:** Two respite models: In-Home Respite (a CLEC support worker in the person's own
  home/community) and Out-of-Home Respite (stays at CLEC-owned respite homes — three children's
  homes and two adult homes across Essex County). Friday evening–Sunday afternoon stays, year-round
  except holiday weekends, plus extra March Break and two summer weeks. A "Select-a-Break" flexible
  model (evening/overnight, daytime, host-family, home-based) is described as upcoming/in
  development.
- **Who runs it:** Community Living Essex County.
- **Which municipality/municipalities:** Essex County (5 respite homes distributed across the
  county — specific towns not named on the page fetched).
- **Catchment:** Essex County residents only — explicit: "caregivers of children and adults with
  intellectual disabilities residing in Essex County."
- **Disability hook:** Explicit — intellectual disability, both child and adult streams.
- **Ages:** Two explicit streams — Children's Respite (under 18) and Adult Respite (18+).
- **Cost / value:** Not stated (**compare against the already-carried "Family Respite Services
  (FRS)" row for possible overlap/fee data**).
- **How to apply:** Not detailed; directed to general Contact Us page.
- **URLs:** `https://communitylivingessex.org/services/respite-supports-in-out-of-home/`
- **Contact:** communitylivingessex.org/contact/contact-us/.
- **Currency evidence:** Fetched live 2026-09-14 via WebFetch.
- **Confidence:** High on structure (two age streams, weekend cadence, 5 homes); the
  "Select-a-Break" flexible model is explicitly upcoming, not yet live — flag as a near-term
  freshness trigger if carried.
- **Modality + provenance:** 13_pass2_index_snowball — Community Living Essex County child-page
  sweep.
- **Already carried?** Parent org carried; new granularity. **Cross-check against "Family Respite
  Services (FRS)"**, already in the register as a separate org — confirm these are genuinely
  distinct respite providers (CLEC operating its own homes vs. FRS as a separate agency) rather
  than the same underlying homes described twice.

### Community Living Essex County — Supported Independent Living

- **What it is:** Individualized support for people living on their own — personal health
  management (understanding conditions, finding providers, medication management), financial
  management (budgeting, bill/rent payment), and active living (recreation, relationships, meal
  prep, housing help). Frequency flexes daily/weekly/monthly by need.
- **Who runs it:** Community Living Essex County.
- **Which municipality/municipalities:** Essex County.
- **Catchment:** Essex County.
- **Disability hook:** Intellectual disability (implied, not explicitly restated on this page).
- **Ages:** Not specified.
- **Cost / value:** Not stated; passport/personal funds referenced.
- **How to apply:** Contact form, or Shelbey Pillon directly for funded purchase.
- **URLs:** `https://communitylivingessex.org/services/supported-independent-living/`
- **Contact:** Shelbey Pillon (as above).
- **Currency evidence:** Fetched live 2026-09-14 via WebFetch.
- **Confidence:** High.
- **Modality + provenance:** 13_pass2_index_snowball — Community Living Essex County child-page
  sweep.
- **Already carried?** Parent org carried; new granularity.

### Community Living Essex County — Virtual Supports

- **What it is:** Online activity programming (50+ sessions/month) covering connection, creativity,
  learning, and recreation, launched during COVID-19 and continued since. Registration through
  MyCommunityHub (the same platform CLW uses/promotes — see CLW MyCommunityHub above).
- **Who runs it:** Community Living Essex County, delivered via the MyCommunityHub platform.
- **Which municipality/municipalities:** Essex County.
- **Catchment:** Essex County (platform itself may have province-wide reach).
- **Disability hook:** Indirect on this page — page notes registration "for ages 1-100" per system
  settings, suggesting the platform is not itself age- or disability-gated even though CLEC's use
  of it is.
- **Ages:** Very broad per platform settings; not disability-specific-gated on this page.
- **Cost / value:** Not stated.
- **How to apply:** Create a MyCommunityHub.ca account, browse, register.
- **URLs:** `https://communitylivingessex.org/services/virtual-supports/`
- **Contact:** Shelbey Pillon (purchase-with-passport-dollars); general site form otherwise.
- **Currency evidence:** Fetched live 2026-09-14 via WebFetch.
- **Confidence:** Medium — real and distinct, but the disability-gating is weaker than other CLEC
  rows (reads more like a general community-activities index CLEC curates for its own clients).
- **Modality + provenance:** 13_pass2_index_snowball — Community Living Essex County child-page
  sweep.
- **Already carried?** Parent org carried; new granularity.

### Pozitive Pathways Community Services

- **What it is:** Support services (non-clinical) for people living with HIV (PHAs) and those
  affected, in Windsor-Essex and Chatham-Kent — case management, medical-appointment
  accompaniment, government-forms assistance, medication-adherence support, wellness checks, food/
  nutrition support, peer-led social programming, and a Needle Syringe Program (harm reduction).
- **Who runs it:** Pozitive Pathways Community Services (independent non-profit), a WEOHT partner.
- **Which municipality/municipalities:** Windsor (511 Pelissier Street); serves Windsor-Essex and
  Chatham-Kent.
- **Catchment:** Windsor-Essex + Chatham-Kent.
- **Disability hook:** HIV/AIDS as a chronic illness — a recognized ODSP/AODA disability category
  in principle; also serves people affected by HIV more broadly. **⚠ Judgment call, flagged for the
  verifier:** the org's own homepage mission/vision language (independently fetched by the
  orchestrating agent, see hunt file) does not itself use disability framing — it describes "client
  advocacy, support, harm reduction, health promotion and education services for people living
  with, affected by, or at-risk of HIV, Hepatitis C and other sexually transmitted blood borne
  infections (STBBIs)." The support-services detail page this sub-agent read DOES gate more
  specifically on HIV as the qualifying condition. Ship per the verifier's own read of the
  disability-relevance inclusion rule — this project already carries other chronic-illness
  condition-associations (ALS, lupus, epilepsy, Parkinson's) on the same "chronic illness as
  disability" logic, which weighs toward inclusion.
- **Ages:** Not age-restricted (a separate Youth Services stream also exists per nav).
- **Cost / value:** Free; Needle Syringe Program also free.
- **How to apply:** supportservices@pozitivepathways.com ; phone 519-973-0222.
- **URLs:** `https://www.pozitivepathways.com/support-services/`
- **Contact:** 511 Pelissier Street, Windsor, ON N9A 4L2. Phone 519-973-0222, Fax 519-973-7389.
  Mon–Fri 9am–5pm.
- **Currency evidence:** Fetched live 2026-09-14, plain curl.
- **Confidence:** Medium-high on existence/scope; the disability-hook judgment call above is the
  open item.
- **Modality + provenance:** 13_pass2_index_snowball — WEOHT partner-list snowball.
- **Already carried?** `grep -i "pozitive pathways" data/*.csv` → no hit. NEW, with the flagged
  judgment call.

### Bulimia Anorexia Nervosa Association (BANA) — Windsor Essex Intensive Outpatient Program (WEIOP)

- **What it is:** A Windsor-based charity providing specialized clinical treatment and health
  promotion for eating disorders, including a named Windsor-Essex Intensive Outpatient Program
  (WEIOP), a speakers bureau, and an Eating Disorders Ontario prevention arm for Ontario West.
- **Who runs it:** Bulimia Anorexia Nervosa Association (BANA) — charity, a WEOHT partner.
- **Which municipality/municipalities:** Windsor (1500 Ouellette Avenue, Suite 100); serves
  Windsor-Essex directly (per the WEIOP name) and a wider Ontario West prevention mandate through a
  separate stream.
- **Catchment:** "Windsor Essex Intensive Outpatient Program" — named, county-specific clinical
  service; the "Eating Disorders Ontario — Prevention (Ontario West)" stream is broader-than-county
  and should be labelled separately if carried.
- **Disability hook:** Eating disorders are a recognized disability category under Ontario
  disability-benefit and accessibility frameworks (chronic, diagnosable, functionally impairing
  mental-health condition). Own site, quoted (bilingually): "Our mission is to provide
  compassionate, evidence-based prevention and treatment for eating disorders."
- **Ages:** Not stated on the pages read — a verifier should check the Clinical Services page for
  an age range.
- **Cost / value:** Not published.
- **How to apply:** General inquiries 519-969-2112; intake line 1-855-969-5530; online intake via
  bana.ca.
- **URLs:** `https://www.bana.ca/`
- **Contact:** 519-969-2112 (general); 1-855-969-5530 (intake); 1500 Ouellette Ave, Suite 100,
  Windsor, ON N8X 1K7.
- **Currency evidence:** Site CMS byline "webgeeks 2026-02-13T08:48:40-05:00" (live-dated earlier
  this year).
- **Confidence:** High — first-party site, explicit named Windsor-Essex programme, dated CMS
  timestamp, full address/phone.
- **Modality + provenance:** 13_pass2_index_snowball — WEOHT partner-list snowball (address/phone)
  cross-verified by the orchestrating agent's own leads-chase (which recovered the site directly via
  plain curl after it had been named as an unresolved LEAD in `06_snowball_sub_healthline.md`).
  **Host note:** a full Chrome User-Agent curl and a plain browser-UA curl both returned HTTP 403
  (WAF/bot-challenge); WebFetch (browser-equivalent) succeeded on the first try — rotate to WebFetch
  for this host.
- **Already carried?** `grep -i "bana\|bulimia anorexia" data/*.csv` → no hit. NEW.

### Mental Health Connections (MHC)

- **What it is:** A Windsor-Essex psychosocial rehabilitation ("Recovery Strategies") centre for
  adults living with mental health issues — Healthy Mind classes (self-esteem, anxiety/depression,
  recovery strategies, understanding grief/triggers), Healthy Body (fitness, aquafit, Zumba, yoga,
  nutrition), Leisure Activities, Peer Led Groups, Family Support and Education (individual/group,
  monthly family meetings, periodic 8-week Family Education classes), and a time-limited paid
  Vocational Program (hands-on paid-position training — kitchen, janitorial — building workplace
  structure, confidence, coping skills). A WEOHT partner.
- **Who runs it:** Mental Health Connections — charity, established April 2004 from the
  integration of three predecessor groups: Programmed Activity for Therapy and Health (PATH),
  Consumer Survivor Alliance of Windsor-Essex County (CSAW), and the Family Mental Health Network
  (FMHN). Executive Director Jean Laforge.
- **Which municipality/municipalities:** Windsor (City Centre office, 370 Erie Street East) and
  Leamington (a separate Leamington group/calendar per the org's own site) — two confirmed
  physical/programming presences.
- **Catchment:** "Windsor and Essex County area" (own site, About Us, quoted).
- **Disability hook:** Mental illness/mental-health disability, explicit and central to the org's
  mandate. Own site, quoted: "provides integrated psychosocial rehabilitation services (recovery
  strategies) in the Windsor-Essex County area to adults living with mental health issues."
- **Ages:** Adults; not numerically age-gated on the pages read.
- **Cost / value:** Free — own site, quoted: "There are no costs to clients or family members for
  services at Mental Health Connections."
- **How to apply:** Call for intake.
- **URLs:** `https://www.mentalhealthconnections.ca/` ;
  `https://mentalhealthconnections.ca/client-programs` ;
  `https://mentalhealthconnections.ca/client-programs/vocational-program`
- **Contact:** 370 Erie Street East, Windsor, ON N9A 3X3; (519) 256-4854, fax 519-256-3431. Hours
  Mon–Fri 8:30am–4pm.
- **Currency evidence:** healthline record "last completely updated on June 12, 2025"; own site
  references resumption of in-person 8-week Family Education classes "in January 2023" (a little
  dated — a verifier should look for a more recent dated artifact).
- **Confidence:** High — strong, explicit disability hook, three independent confirmations (own
  site, healthline record id 40862, WEOHT partner listing), full contact and address.
- **Modality + provenance:** 13_pass2_index_snowball — found independently by all three legs of
  this sweep: the orchestrating agent's leads-chase (org merger history, "no cost" quote), the
  "Windsor OHT partners" sub-agent (vocational-programme URL), and the "healthline + funders"
  sub-agent (full programme list, healthline record, address/fax/hours) — merged here into one
  entry.
- **Already carried?** `grep -i "mental health connections" data/*.csv` → no hit. NEW. (Not to be
  confused with the separately-carried-candidate CMHA Windsor-Essex — a distinct organisation.)

### Vision Loss Rehabilitation Canada — Windsor

- **What it is:** CNIB's spun-off provincial vision-rehabilitation service (VLRC is a distinct
  legal entity from CNIB, created in Ontario in 2016 to deliver publicly funded low-vision rehab)
  — helps people with low vision maintain safety and independence: choosing low-vision aids/
  assistive devices, safe meal prep and appliance use, organising/identifying household items,
  indoor navigation, falls prevention; a Specialized Services stream for long-term goals (daily
  living skills, independent travel, assistive-device use); an Early Intervention stream for
  children with low vision and their families.
- **Who runs it:** Vision Loss Rehabilitation Canada (VLRC) — matches the pattern of VLRC rows
  already carried for Hamilton, Kitchener, Ottawa and St. Catharines.
- **Which municipality/municipalities:** Windsor (office).
- **Catchment:** "Windsor and Essex County" (healthline `Area Served` field).
- **Disability hook:** "Eligibility / Target Population: People who have low vision" — explicit.
- **Ages:** Not age-limited; Early Intervention stream explicitly serves children.
- **Cost / value:** Free.
- **How to apply:** Call or visit website; accepts community and medical referrals.
- **URLs:** `https://eriestclairhealthline.ca/displayService.aspx?id=40440` ; own site
  `https://visionlossrehab.ca/en/locations` — independently lists "Windsor — 633 Ouellette Ave,
  Suite 307, Windsor ON, N9A 4J4" with identical phone/fax — second-source confirmed.
- **Contact:** Toll-free 1-844-887-8572; fax 519-253-4440; info@vlrehab.ca; 633 Ouellette Ave,
  Suite 307, Windsor, ON N9A 4J4. Hours Mon–Fri 8:30–4:30 by appointment.
- **Currency evidence:** healthline record "last completely updated on February 9, 2026"; own
  site's locations page carries a live 2026 "Important Updates" service-outage banner.
- **Confidence:** High — matching address on two fully independent sources, an already-established
  carried-row pattern.
- **Modality + provenance:** 13_pass2_index_snowball — found independently by both the healthline
  sub-agent (record id 40440) and the orchestrating agent's own leads-chase (named as a LEAD in
  `06_snowball_sub_healthline.md`, "high-value next target since VLRC... already have sister-region
  rows carried elsewhere") — merged here.
- **Already carried?** `grep -i "vision loss rehabilitation" data/*.csv` → Halton/Peel, Kitchener,
  Ottawa, St. Catharines rows exist; **no Windsor row.** NEW, following the exact established
  pattern. NOTE for a verifier: distinguish from "CNIB — Windsor," already in the register — related
  but not the same legal entity or service (CNIB retains advocacy/peer support/tech training; VLRC
  is the clinical rehab-therapy arm).

### Windsor District Ostomy Support Group

- **What it is:** A support group for people who have had, or are about to have, a colostomy,
  ileostomy, or urostomy, and their caregivers — a Visiting Program and monthly in-person support
  meetings.
- **Who runs it:** Windsor Ostomy Support Group, affiliated with Ostomy Canada Society.
- **Which municipality/municipalities:** Windsor (meetings at St. Mark's/St. David's Anglican
  Church, 3401 Byng Rd); mailing address in Cottam.
- **Catchment:** "Windsor and area" (healthline `Area Served`).
- **Disability hook:** "Eligibility / Target Population: People who have had or are about to have
  colostomy, ileostomy, or urostomy surgery" — explicit chronic-illness/ostomy population.
- **Ages:** Not age-limited.
- **Cost / value:** Not published (Ostomy Canada affiliate groups are typically free to attend).
- **How to apply:** Call, visit website, or the group's Facebook page.
- **URLs:** `https://eriestclairhealthline.ca/displayService.aspx?id=41299` ; independently
  confirmed via `https://www.ostomycanada.ca/blog/chapters/windsor-peer-support-group/` with a live
  event listing ("Ostomy Windsor Monthly Meeting," 3401 Byng Rd, Windsor, dated September 27, 2026)
  — matches the healthline's address and meeting cadence exactly.
- **Contact:** 519-839-4980; c/o Windsor Ostomy Support Group, Box 11, Cottam, ON N0R 1B0.
- **Currency evidence:** healthline record "last completely updated on February 27, 2026"; live
  September 27, 2026 event confirmed independently.
- **Confidence:** High.
- **Modality + provenance:** 13_pass2_index_snowball — healthline alphaListing letter W (id 41299).
- **Already carried?** `grep -i "ostomy" data/*.csv` → no hit. NEW. (Named as a LEAD in
  `06_snowball_sub_healthline.md`; now fully developed.)

### Mental Health Consumer Survivor Employment Association of Essex County — Ten Friends Diner

- **What it is:** A supported-employment/peer-support social enterprise — a functioning diner
  creating employment and training opportunities for people living with mental illness who are
  "consumer survivors" of mental health services, with client-driven peer-to-peer support for
  coping with triggers/stress; the diner is open to the public.
- **Who runs it:** Mental Health Consumer Survivor Employment Association of Essex County (MHCSEA),
  operating as Ten Friends Diner — Executive Director Carolyn Burton.
- **Which municipality/municipalities:** Windsor (Walkerville).
- **Catchment:** "Windsor and Essex County" (healthline `Area Served`).
- **Disability hook:** "Eligibility / Target Population: People aged 16 to 55 years old with a
  verifiable mental illness * applicants must be stabilized on their medication" — explicit,
  diagnosis-gated. Named as a high-priority LEAD in `06_snowball_sub_healthline.md` ("recommend a
  follow-on finder prioritize this one") — now fully developed.
- **Ages:** 16–55 explicit for the employment/training programme.
- **Cost / value:** None.
- **How to apply:** Call; assessment done by the applicant's psychiatrist; waiting period generally
  1–2 weeks to start in-service training.
- **URLs:** `https://eriestclairhealthline.ca/displayService.aspx?id=40863` (rich eligibility
  detail). Own site `https://tenfriendsdiner.ca/` — LOADED-OK (200) but reads as a generic, thinly
  developed restaurant-template WordPress site (no disability-programme content beyond a phone
  number and email matching the healthline record — confirms the organisation/domain exists but
  adds no independent programmatic detail).
- **Contact:** 519-254-3000; tenfriendsdiner@hotmail.com; c/o Carolyn Burton, 1412 Wyandotte St E,
  Windsor, ON N9A 3K9. Hours Sun, Tue–Sat 9am–2pm, closed Mondays.
- **Currency evidence:** healthline record "last completely updated on October 24, 2025."
- **Confidence:** Medium-high — explicit, strong disability/mental-illness eligibility criteria and
  a live phone/address, but the org's own website is thin and does not independently corroborate
  programme content — a verifier should call to confirm the programme is still active given the
  thin web presence.
- **Modality + provenance:** 13_pass2_index_snowball — healthline alphaListing letter M (id 40863).
  **Cross-modality note for the orchestrator merging pool files:** the extractor
  (`w1_extract_pool_candidates.py --dry-run`) independently recognises a block for "Mental Health
  Consumer/Survivor Employment Association of Essex (MHCSE...)" (id W159) sourced from
  `11_pass2_gapfill.md`/`12_pass2_angles.md` — this is the SAME real-world organisation, found via a
  different modality. Reconcile at pool-merge time so only one candidate row is ingested; this
  write-up (from the healthline record) has the richer eligibility/hours/contact detail and should
  likely be the surviving version.
- **Already carried?** `grep -i "consumer survivor\|ten friends" data/*.csv` → no hit. NEW, subject
  to the cross-modality reconciliation above.

### Lupus Ontario — Windsor Support Group

- **What it is:** A monthly virtual peer support group for anyone affected by lupus.
- **Who runs it:** Lupus Ontario (provincial charity), Windsor chapter — Group Facilitator Andrea
  Ou-Hingwan.
- **Which municipality/municipalities:** Windsor (virtual; open to Windsor-Essex).
- **Catchment:** healthline `Area Served`: "Windsor"; `Language Notes` field additionally states
  "Windsor-Essex."
- **Disability hook:** "Anyone affected by lupus is welcome to attend" — chronic-illness/
  autoimmune disease support, explicit condition scope.
- **Ages:** Not age-limited.
- **Cost / value:** Free.
- **How to apply:** Email support@lupusontario.org to register; virtual meetings third Wednesday of
  the month.
- **URLs:** `https://eriestclairhealthline.ca/displayService.aspx?id=193570` ; own site
  `https://lupusontario.org/support/` — independently confirmed via an `event-category-windsor`
  tag on the support-groups listing page.
- **Contact:** support@lupusontario.org (no direct phone for this chapter; provincial numbers
  905-415-1099 / 1-877-240-1099 apply to the parent org).
- **Currency evidence:** healthline record "last completely updated on November 5, 2025."
- **Confidence:** High — explicit condition-based hook, independently corroborated via the parent
  org's own site categorisation, live virtual meeting cadence stated.
- **Modality + provenance:** 13_pass2_index_snowball — healthline alphaListing letter L (id
  193570).
- **Already carried?** `grep -i "lupus" data/*.csv` → no hit. NEW.

### Crown Accessible Medical Transportation

- **What it is:** A private, 24/7 non-emergency medical transportation service using fully equipped
  wheelchair-accessible vans, plus medical equipment/supplies sales and rentals (wheelchairs, bath
  chairs, other assistive devices).
- **Who runs it:** Crown Accessible Medical Transportation — private business (not a charity).
- **Which municipality/municipalities:** Windsor (University neighbourhood; head office).
- **Catchment:** healthline `Area Served`: "Windsor." Own site: "Windsor, Ontario and surrounding
  areas throughout Canada" (broader reach for long-distance transport; core service area Windsor).
- **Disability hook:** Own site: "help transport infirm or disabled people safely and comfortably
  to their destination." Healthline: "Fully equipped wheel chair accessible vans."
- **Ages:** Not age-gated.
- **Cost / value:** Not published on either source — private-pay, fee not stated.
- **How to apply:** Call for information/booking; book months ahead or last-minute.
- **URLs:** `https://eriestclairhealthline.ca/displayService.aspx?id=177603` ; own site
  `https://crownaccessible.com/`.
- **Contact:** 519-977-0666 (toll-free 1-855-977-0666); 1329 Crawford Ave, Windsor, ON N8X 2A7.
  Hours Fri–Sat 24hrs, other days 5am–11pm.
- **Currency evidence:** healthline record "last completely updated on September 8, 2025"; own
  site copyright year 2026.
- **Confidence:** Medium — clear, explicit disability/mobility hook and two independently loaded
  sources, but a for-profit vendor with no published fee schedule or diagnosis-based eligibility
  (open to anyone needing accessible transport).
- **Modality + provenance:** 13_pass2_index_snowball — healthline alphaListing letter C (id
  177603). **Host note:** a full Chrome-UA curl was blocked (403, WAF); a **plain curl with NO
  User-Agent header succeeded** — the reverse of the usual rotation order, worth remembering for
  this host.
- **Already carried?** `grep -i "crown accessible\|medical transport" data/*.csv` → no hit. NEW.

### In Honour of the Ones We Love Inc.

- **What it is:** A Windsor-Essex charitable fundraising organisation (founded 1997) supporting
  pediatric and family cancer patients — "Kids Beating Cancer" Honourable Ninjas (a **therapeutic
  martial arts programme for individuals of all abilities**, per its listing on Up About Down's
  community-partners page), a Speech Therapy programme, Meals From The Heart (for families at
  Ronald McDonald House Windsor), a Breakfast Programme at the Regional Children's Centre
  (Hôtel-Dieu Grace Healthcare), Cooking Classes, a Comfort Carts Programme, Blankets for Palliative
  Patients, and "Play McGivney" (a partnership with the already-carried John McGivney Children's
  Centre).
- **Who runs it:** In Honour of the Ones We Love Inc. — volunteer-founded charity, President/
  Founder Anita Imperioli.
- **Which municipality/municipalities:** Windsor & Essex County.
- **Catchment:** "Supporting Cancer Patients in Windsor & Essex County" (own site homepage
  headline).
- **Disability hook:** Serious/chronic pediatric illness (cancer) as a disability-relevant
  population, plus an explicit adaptive/therapeutic programme — Up About Down's community-partners
  page, quoted: "offers a therapeutic martial arts program to individuals of all abilities" — and
  speech-therapy support. Independently corroborated by an **Ontario Trillium Foundation grant
  record**: $180,000 CI-Grow grant, 2016-2017, region "Essex, Kent, Lambton," `population_served`
  = "People living with disabilities."
- **Ages:** Child/family-focused ("Kids Beating Cancer"); not formally age-gated across all
  programmes.
- **Cost / value:** Not published; donation-funded, appears free to families served.
- **How to apply:** Contact form on own site; no formal referral process published.
- **URLs:** `https://www.inhonour.ca/` ; `https://www.inhonour.ca/contact` (contact widget's
  phone/address did not render in the static-HTML extract — a verifier with a browser tool should
  re-pull).
- **Contact:** Not independently captured (contact form only located this pass).
- **Currency evidence:** Own site lists live 2026 events ("Viva il Vino 2026," "2026 In Honour
  Charity Golf Cup") and a dated news item.
- **Confidence:** Medium-high — well-corroborated (own site + Up About Down's partner listing + an
  OTF grant record, three independent sources) with an explicit adaptive-programme hook, but direct
  contact info was not captured this pass.
- **Modality + provenance:** 13_pass2_index_snowball — named in the brief's item 4 as one of Up
  About Down's ~10 unexplored partners; the orchestrating agent fetched the site directly (via
  `upaboutdown.org/resources/community-partners/`'s own outbound link) and — reading only the
  homepage's cancer-support framing — initially judged it out of scope for lacking a disability
  hook; the "healthline + funders" sub-agent independently surfaced the SAME organisation via the
  Ontario Trillium Foundation's grants-awarded database (filtered on `population_served` = "People
  living with disabilities," region "Essex, Kent, Lambton") and found the stronger adaptive-
  programme evidence (the therapeutic martial-arts quote + the $180,000 disability-tagged OTF
  grant) that overturns the initial exclusion. **This is a good example of why a second independent
  angle catches what a single-source read misses — logged here rather than silently dropping the
  earlier "excluded" call.**
- **Already carried?** `grep -i "in honour" data/*.csv` → no hit. NEW.

### Bryerswood Youth Camp Optimist Club

- **What it is:** "The Premier Youth Camp of Essex County" — a not-for-profit, charitable youth
  camp for ages 4–18, providing structured outdoor programmes (self-esteem, leadership, life
  skills, outdoor skills, environmental education). An active fundraising campaign is specifically
  to renovate the camp's Activity Centre for accessibility: "insulation, a heating system and
  modifications to the building, both to the interior and the exterior so that all can access the
  building and enjoy the use of it." Tagline: "Accessible To All."
- **Who runs it:** Bryerswood Youth Camp Optimist Club — registered charity.
- **Which municipality/municipalities:** McGregor (Town of Essex), Essex County.
- **Catchment:** "The Premier Youth Camp of Essex County" — Essex County-wide framing.
- **Disability hook:** An explicit, funded accessibility-renovation programme (own site donation
  appeal) plus the "Accessible To All" self-description; a **$150,000 Ontario Trillium Foundation
  CI-Capital grant** (2023-2024, region "Essex, Kent, Lambton," `population_served` = "People living
  with disabilities") independently corroborates that this accessibility work is externally
  recognised as disability-relevant, not just marketing language.
- **Ages:** 4–18 (within the V1 population bounds).
- **Cost / value:** "Affordable & Available Year-Round" (own site); exact camper fees not
  published; Camper Sponsorship donation stream suggests fee assistance is available.
- **How to apply:** "Reservations & Registrations" page named on own site nav (not independently
  opened this pass).
- **URLs:** `https://bryerswood.com/` ; `https://bryerswood.com/contact/`. Not found on the
  eriestclairhealthline.ca alphaListing sweep (a gap in that index, not this org's existence).
- **Contact:** 519-726-6266; info@bryerswood.com; 6480 Texas Rd, McGregor, ON N0R 1J0.
- **Currency evidence:** Own site's donation appeal is live/current (2025 copyright footer); OTF
  grant dated 2023-2024 provides a specific, dated, independent funding event.
- **Confidence:** Medium — clear, well-corroborated accessibility-specific funded initiative and
  verifiable address/contact, but the camp's general population is not disability-specific (a
  general youth camp actively becoming accessible) and exact fees/eligibility for the accessibility
  accommodations were not independently confirmed.
- **Modality + provenance:** 13_pass2_index_snowball — surfaced via the Ontario Trillium
  Foundation's grants-awarded database (`population_served` = "People living with disabilities,"
  region "Essex, Kent, Lambton") — an org not found via the healthline sweep or the WEOHT/register
  modalities. **This candidate is itself the best demonstration that the OTF grants database is a
  genuinely new discovery instrument for this landscape** (per the brief's framing) — it surfaced
  two organisations (this one and In Honour of the Ones We Love, above) that NO other modality
  across W1 or W2 found.
- **Already carried?** `grep -i "bryerswood" data/*.csv` → no hit. NEW.

### IndustryMOVERS (Industry Dance Co.)

- **What it is:** An adaptive dance programme run inside a commercial Windsor dance studio — "built
  on our belief that every dancer deserves equal opportunities to learn, grow, and shine," using
  rhythm exploration, motor-skill development and therapeutic movement.
- **Who runs it:** Industry Dance Co. — private for-profit dance studio, with IndustryMOVERS as a
  named, distinct programme line (clears the brief's private-business caution because it is a
  disability-specific programme line, not a generic business — same test already applied to All
  Level CrossFit in `06_snowball.md`).
- **Which municipality/municipalities:** Windsor.
- **Catchment:** Windsor/Windsor-Essex (studio's own framing).
- **Disability hook:** "We proudly support dancers with a wide range of developmental and physical
  abilities" — explicit, quoted verbatim from the programme's own page.
- **Ages:** Not stated (studio separately runs "CHILDREN & TEENS" recreational classes).
- **Cost / value:** Not published; registration-based.
- **How to apply:** "REGISTER NOW" on-site.
- **URLs:** `https://www.industrydanceco.ca/specialneedsdanceclasses`
- **Contact:** Not captured this pass.
- **Currency evidence:** Footer copyright "© 2025 Industry Dance Co."; live "CHILDREN & TEEN
  FALL/WINTER REGISTRATION NOW OPEN" banner (current-season).
- **Confidence:** High — first-party page, explicit disability-specific programme name and
  description, live registration banner.
- **Modality + provenance:** 13_pass2_index_snowball — Up About Down community partners page
  (`upaboutdown.org/resources/community-partners/`, links to `industrydanceco.ca`).
- **Already carried?** `grep -i "industry dance\|industrymovers" data/*.csv` → no hit. NEW.

### Sunshine Dance Studios

- **What it is:** "An inclusive dance studio inspired by those with intellectual disabilities" —
  in-person and virtual (Zoom) dance classes building physical fitness, motor skills, confidence
  and creativity.
- **Who runs it:** Sunshine Dance Studios — founded by Taya Agius.
- **Which municipality/municipalities:** Not stated on the homepage; named as a Windsor-Essex
  community partner by Up About Down.
- **Catchment:** Not enumerated; offers virtual/Zoom classes alongside in-person.
- **Disability hook:** Own homepage, quoted verbatim: "Sunshine Dance Studios is an inclusive dance
  studio inspired by those with intellectual disabilities. We create accessible and inclusive
  opportunities for dancers (or non-dancers) to realize their potential."
- **Ages:** Not stated.
- **Cost / value:** Not published.
- **How to apply:** Email contact (via nav CTAs); no direct address captured this pass.
- **URLs:** `http://www.sunshinedancestudios.com/`
- **Contact:** Not captured this pass.
- **Currency evidence:** Two dated radio interviews with the founder, Feb 2022 and July 2026 —
  **weaker currency than most candidates here**; a verifier should find something more recent (a
  current class schedule) before shipping as "currently operating."
- **Confidence:** Medium-high — explicit, unambiguous disability hook, but currency evidence is
  older and contact info is uncaptured.
- **Modality + provenance:** 13_pass2_index_snowball — Up About Down community partners page.
- **Already carried?** `grep -i "sunshine dance" data/*.csv` → no hit. NEW.

### Essex County Heroes Athletic Club

- **What it is:** A non-competitive basketball programme (formerly "Amherstburg Heroes Athletic
  Club") for people with an intellectual disability, run jointly with Community Living Essex County
  and local police; expanded into summer baseball at the Libro Centre and community outings (hockey
  games, bowling).
- **Who runs it:** A joint partnership between Community Living Essex County and local police
  services; established 2004.
- **Which municipality/municipalities:** Amherstburg (Wednesday-night basketball at General
  Amherst High School) and Essex (Tuesday-night basketball at Essex District High School); summer
  baseball at the Libro Centre, Amherstburg.
- **Catchment:** Essex County (per its joint-partnership structure with county-wide Community
  Living Essex County).
- **Disability hook:** Own page, quoted verbatim: "provides opportunities to those with an
  intellectual disability to participate in exercise, sportsmanship and recreational
  opportunities... a non-competitive basketball program for people with an intellectual
  disability."
- **Ages:** Not stated.
- **Cost / value:** Not published.
- **How to apply:** Contact Michelle Jones-Rousseau, michelle@communitylivingessex.org.
- **URLs:** `https://www.communitylivingessex.org/partners/essex-county-heroes-athletic-club/` —
  the raw HTML is JS-rendered and unreadable via plain curl (named as an unresolved rotation gap in
  `06_snowball.md`); recovered via the WordPress REST API:
  `https://www.communitylivingessex.org/wp-json/wp/v2/pages?slug=essex-county-heroes-athletic-club`
  — full page content recovered by stripping Visual Composer `[vc_...]` shortcodes from the
  returned `content.rendered` field. **Method note for future finders hitting the same JS-rendered
  WordPress wall: try `/wp-json/wp/v2/pages?slug=<slug>` before reaching for a browser tab — it's
  faster and equally first-party.**
- **Contact:** michelle@communitylivingessex.org.
- **Currency evidence:** Not independently dated this pass.
- **Confidence:** High — first-party page (via API), explicit disability hook, named contact.
- **Modality + provenance:** 13_pass2_index_snowball — named as an unresolved LEAD in
  `06_snowball.md`; rotation completed via WordPress REST API.
- **Already carried?** `grep -i "essex county heroes" data/*.csv` → no hit. NEW.

### New Day — Leaders of Today

- **What it is:** A self-advocacy group of people with intellectual disabilities who receive
  supports from Community Living Essex County — members meet monthly, attend conferences/retreats/
  workshops, network with other self-advocacy groups across Canada, and work from a
  member-developed "Bill of Rights."
- **Who runs it:** Community Living Essex County (the self-advocacy group operates under/through
  CLEC).
- **Which municipality/municipalities:** Essex County (CLEC's catchment).
- **Catchment:** People with intellectual disabilities who receive supports from Community Living
  Essex County specifically (not a general open-membership group).
- **Disability hook:** Own page, quoted verbatim: "New Day is a self-advocacy group involving
  people with intellectual disabilities who receive supports from Community Living Essex
  County... informing and teaching others about rights, duties and how to advocate for
  themselves."
- **Ages:** Not stated (adult self-advocacy group).
- **Cost / value:** Not published — a member activity/programme of CLEC.
- **How to apply:** Phone 519-776-6483 ext 267, or email newday@communitylivingessex.org.
- **URLs:** `https://www.communitylivingessex.org/partners/new-day-leaders-of-today/` — recovered
  via `https://www.communitylivingessex.org/wp-json/wp/v2/pages?slug=new-day-leaders-of-today`
  (same JS-rendering workaround as Essex County Heroes above).
- **Contact:** 519-776-6483 ext 267; newday@communitylivingessex.org.
- **Currency evidence:** Not independently dated this pass.
- **Confidence:** High — first-party page (via API), explicit disability hook, named phone/email.
- **Modality + provenance:** 13_pass2_index_snowball — named as an unresolved LEAD in
  `06_snowball.md`; rotation completed via WordPress REST API.
- **Already carried?** `grep -i "new day" data/*.csv` → no hit. NEW. Consider whether this should
  ship as its own row or be folded into the Community Living Essex County row as a named
  self-advocacy sub-programme — verifier's call.

### Chasing Hazel Foundation

- **What it is:** A Down syndrome inclusion/advocacy foundation building community relationships
  and programmes (named as running "play-groups to CrossFit").
- **Who runs it:** Chasing Hazel Foundation — charity.
- **Which municipality/municipalities:** Not independently confirmed on-site (no address found on
  Home, Contact, or two guessed About/Get-Involved URLs, both 404). Corroborating evidence for
  Windsor-Essex placement: named as a community partner on Up About Down's (a Windsor-Essex
  organisation's) community-partners page.
- **Catchment:** Not stated on the pages read.
- **Disability hook:** Own homepage, quoted verbatim: "Promote an inclusive community. Build
  relationships. Support individuals with Down syndrome... we advocate for inclusion on all levels
  and compassion as a means to strengthen our community as a whole."
- **Ages:** Not stated.
- **Cost / value:** Not published; runs a branded merchandise shop as a fundraising arm.
- **How to apply:** Email contact form; no address/phone found.
- **URLs:** `https://chasinghazelfoundation.org/` ; `/pages/contact` (contact FORM only, no
  address); `/pages/about`, `/pages/get-involved`, `/pages/our-story` all 404 (guessed paths
  wrong).
- **Contact:** Not captured — no phone/email/address found in the pages fetched.
- **Currency evidence:** Footer "© 2026, Chasing Hazel Foundation."
- **Confidence:** Medium — clear, explicit disability hook and a plausible Windsor-Essex placement
  (via UAD's own partner listing), but NO independent confirmation of catchment, contact, or
  physical presence in Windsor-Essex was found on the org's own site — a verifier should locate the
  real "Programs" page (linked from the homepage nav but not the guessed URLs above) before
  shipping as fully confirmed.
- **Modality + provenance:** 13_pass2_index_snowball — Up About Down community partners page.
- **Already carried?** `grep -i "chasing hazel" data/*.csv` → no hit. NEW, with the catchment
  caveat above.

### Sharing A Purpose (SAP)

- **What it is:** A support-services programme and charity providing daily, curriculum-based
  workshops (mornings) and recreational activities (afternoons), Monday to Friday, to help adults
  with exceptionalities (disabilities) develop independent-living skills, build community
  connections, and prepare for volunteering/independent living. Intake via a "Holistic
  Assessment." Runs a "Make-It-Happen Benefit" funding-assistance stream.
- **Who runs it:** Sharing A Purpose — charity; CEO Gabrielle Saroli.
- **Which municipality/municipalities:** Not independently confirmed on-site (own site frames its
  vision as "across Canada," which is broader marketing language; no physical address found on
  Home, About, Contact or Workshop-Application pages fetched). Corroborating evidence for
  Windsor-Essex placement: named as a community partner on Up About Down's community-partners
  page.
- **Catchment:** Not itemized; the "across Canada" framing should NOT be taken as the operational
  catchment without confirmation.
- **Disability hook:** Own site, quoted verbatim: "Sharing A Purpose is a support services program
  & charity that was created to provide purpose and meaning to persons with exceptionalities
  (disabilities) as youth and adults... build a meaningful community for adults with
  exceptionalities."
- **Ages:** "Youth and adults" per the org's own framing; the detailed workshop description centres
  on adults.
- **Cost / value:** Daily curriculum-based workshops; a "Make-It-Happen Benefit" application exists
  for financial assistance — exact fee schedule not published.
- **How to apply:** Workshop Application page — a contact form, not a full application (thin
  content, likely JS-rendered below the fold).
- **URLs:** `https://sharingapurpose.com/` ; `/about-us` ; `/workshop-application` ; `/contact`
  (404).
- **Contact:** sap.gabrielle@outlook.com (CEO/general); sapcharity@outlook.com
  (fundraising/events) — both personal-looking outlook.com addresses for a registered charity.
- **Currency evidence:** Footer "Copyright © 2026 Sharing A Purpose."
- **Confidence:** Medium — clear, explicit disability hook, but catchment is unconfirmed and
  contact info is personal-email only — a verifier should locate a physical Windsor-Essex address
  before shipping as fully confirmed geographic scope.
- **Modality + provenance:** 13_pass2_index_snowball — Up About Down community partners page.
- **Already carried?** `grep -i "sharing a purpose" data/*.csv` → no hit. NEW, with the catchment
  caveat above.

---

## Corrections / enrichments to already-carried entries and pass-1 candidates

1. **APEX — Adaptive Physical Exercise Research Group** (already a pass-1 candidate in
   `windsor_pool_v2.csv`) — richer detail recovered via the same WordPress REST-API trick used
   above (`communitylivingessex.org/wp-json/wp/v2/pages?slug=apex`): direct contact emails
   `apex@uwindsor.ca` and `fit.together@communitylivingessex.org`; confirms the partnership dates
   to 2011; names a specific programme, "Fit Together" — one-on-one fitness training at the
   University of Windsor's fitness facility, **funded by the Ontario Trillium Foundation**.
   Recommend folding this contact/programme detail into the existing candidate.
2. **HDGH Dual Diagnosis Outreach Service** (named as an open pass-1 gap in the brief: "Two 404s
   that read live in snippets... `hdgh.org/dualdiagnosisoutreachservice`") — **re-confirmed still
   gone**: the URL returns HTTP 200 but silently redirects (`curl -L` final URL =
   `https://www.hdgh.org/`) to the HDGH homepage template; "dual diagnosis" does not appear
   anywhere in the fetched homepage body. `https://www.hdgh.org/sitemap.xml` returns 404 — no
   sitemap available to locate the page's current URL. **Not resolved this pass** — a verifier
   should use HDGH's own on-site search or "Areas of Care → Mental Health & Addictions" nav path,
   not the dead direct URL.
3. **Windsor-Essex County ALS Society** (already a pass-1 candidate, W127 in `windsor_pool_v2.csv`,
   found via a different route — the healthline's "W" listing under axis-1 condition
   associations). The healthline sub-agent independently re-found the SAME organisation via the
   full 26-letter sweep and confirms — no disagreement, same catchment quote both times ("Chatham-
   Kent, Windsor, and Essex County" / own site "since 1983") — but ADDS: the healthline record id
   (178263), co-presidents' names (Sharon Colman and Kerry Wall), and an independent funder
   corroboration — a **WindsorEssex Community Foundation Inspiration 100™ grant of $15,000**,
   announced September 25, 2025, to "A.L.S Society of (Windsor) Essex." Fold these into the
   existing pass-1 candidate rather than treating as new — **the coordinator's handoff message
   described this as one of "10 new candidates"; on inspection it is a re-confirmation/enrichment
   of an existing pass-1 find, not a new organisation — flagged here for accuracy.**
4. **Parkinson Society Southwestern Ontario** (already a pass-1 candidate for its Windsor-Essex
   chapter, catchment quoted identically — "Windsor and Essex County" — by both pass 1 and this
   sub-agent) — ADDS chapter-level programme detail not in the pass-1 write-up: two distinct
   support groups, "Parkinson's Support Group - Windsor-Essex" (healthline id 144875; 3rd Tuesday
   monthly 1–2:30pm, Optimist Community Centre, 1075 Ypres Ave, Windsor; excludes July/August) and
   "Parkinson's Support Group - Leamington" (id 182597; 1st Tuesday monthly 11:30am–12:30pm, MacKay
   Centre for Seniors/Half Century Club, 160 Talbot St E, Leamington; French interpretation
   available on request). Both share contact 519-652-9437 / 1-888-851-7376 / info@psso.ca. Fold in
   as programme-level detail under the existing candidate.
5. **Alzheimer Society of Windsor and Essex County** (already a pass-1 candidate, register note
   "young-onset dementia only") — the healthline's own listing for this org (id 40040) describes
   general Alzheimer's/dementia caregiver support (Adult Day Programs, Caregiver Support Services,
   In-Home Respite Program, Public Awareness) with **no young-onset-only restriction stated on that
   page**. This does not necessarily contradict pass 1's framing (V1's population bounds are ≤65,
   so the disability-relevant angle for this org is specifically its young-onset programming even
   though the org's general offering is broader) — flagging for a verifier to confirm the
   register's young-onset-only framing is intentional scoping, since the healthline page itself
   does not surface that restriction. Also independently named as a past WindsorEssex Community
   Foundation Inspiration 100™ grant recipient (year/amount not specified in the source article).
6. **March of Dimes Canada** (already a pass-1 candidate for its Windsor After Stroke programme,
   catchment quoted "Windsor Essex and the surrounding area") — the healthline independently
   confirms the SAME After Stroke Windsor peer-support group (id 41184) with ADDED detail: meets
   near Talbot Rd. and Cabana Rd. (Roseland area), second Thursday of the month 2–4pm,
   afterstroke@marchofdimes.ca / 1-888-540-6666, healthline currency "last completely updated on
   June 19, 2026" (very recent). Fold into the existing pass-1 candidate.
7. **Regional Support Associates (RSA)** — no new information this pass, but flagging again since
   the Enhanced Specialized Services candidate above (Community Living Essex County) depends on it:
   `06_snowball.md` already found RSA's `serves_municipalities` field lists zero Windsor/Essex
   municipalities despite RSA's own site naming "the Sarnia and Essex areas" as in-catchment — that
   correction should land before or alongside this modality's CLEC-ESS row.
8. **OTF-grant currency/corroboration enrichments** on 11 already-carried or already-found
   entries, all region "Essex, Kent, Lambton," `population_served` = "People living with
   disabilities" (Ontario Trillium Foundation grants-awarded database, no content changes needed,
   dated funding events only):
   - Brain Injury Association of Windsor and Essex County (BIAWE) — $87,700 (2021-22, Resilient
     Communities Fund, closed), $69,600 (2020-21, Resilient Communities Fund, closed).
   - Learning Disabilities Association of Windsor Essex (LDAWE) — $74,900 (2024-25, CI-Seed,
     active), $109,800 (2024-25, CI-Capital, closed), $83,800 (2021-22, Resilient Communities
     Fund, closed).
   - Harmony in Action — $71,800 (2024-25, CI-Capital, closed), $83,200 (2023-24, CI-Capital,
     closed), $137,600 (2020-21, Resilient Communities Fund, closed).
   - Community Living Essex County — $104,000 (2023-24, Resilient Communities Fund, closed),
     $74,000 (2016-17, Other-Ontario150, closed).
   - John McGivney Children's Centre — $17,300 (2023-24, CI-Capital, closed).
   - Windsor-Essex Therapeutic Riding Association (WETRA) — $146,100 (2021-22, Resilient
     Communities Fund, closed), $97,100 (2021-22, Community Building Fund-Operating, closed),
     $26,000 (2016-17, Other-Ontario150, closed).
   - Family Respite Services Windsor Essex — $62,900 (2020-21, Resilient Communities Fund,
     closed).
   - Epilepsy Southwestern Ontario (ESWO) — $263,400 (2017-18, CI-Grow, closed).
   - Assisted Living Southwestern Ontario (ALSO) — $68,900 (2015-16, CI-Seed, closed).
   - Italian-Canadian HandiCapable Association (ICHA) — $10,000 (WindsorEssex Community
     Foundation's Inspiration 100™ fund, announced September 25, 2025).

---

## LEADS — chased and named so a future finder does not re-spend the search

- **iCan Shine** (`icanshine.org`) — a US-based national/international host-model charity running
  bike/swim/dance camps for people with disabilities; linked by Up About Down. The homepage
  contains zero mentions of "Windsor" and the camp locator is a JS/map-based tool not present in
  the raw HTML fetched via curl — cannot confirm whether a current Windsor-Essex host exists.
- **Down Syndrome Association of Ontario (DSAO)**, `dsao.ca` — the PROVINCIAL umbrella body; Up
  About Down (already carried) IS the local Windsor-Essex delivery agent. Excluded as out of
  scope, per the project's convention that province-wide parent bodies are not themselves
  area-specific candidates.
- **Canadian Down Syndrome Society (CDSS)**, `cdss.ca` — a national advocacy/awareness org, not
  Windsor-Essex-specific. Excluded as out of scope.
- **Specs4us** (`specs4us.com`) — a commercial eyewear brand for Down syndrome, sold via a
  dealer network; a product, not a local service. Excluded as out of scope.
- **Ontario Association for Infant and Child Development (OAICD)**, `oaicd.ca` — a PROVINCIAL
  professional association, not itself a direct service; the already-carried "Connections Early
  Years Family Centre" very likely already fills the Windsor-Essex ICDP function. Excluded as out
  of scope.
- **Sandwich Teen Action Group** — RE-CONFIRMED exclusion from `06_snowball_hunt.md`'s own prior
  finding: generic youth-enrichment programme, no disability hook found.
- **Windsor Essex Employment Group (WEEG)**, `weeg.ca` — RE-CONFIRMED genuinely unreachable across
  **eight independent method-attempts over two passes**: plain curl, curl with a Chrome
  User-Agent, `--http1.1`, and plain `http://` (all four: "Connection timed out after 20s"); plus
  WebFetch (`ECONNREFUSED`), `r.jina.ai` (15s `TimeoutError`), and a real browser tab
  (`mcp__Claude_Browser__navigate`, "navigation... denied or failed"). Dead/unreachable by every
  available method; do not re-chase without a different discovery channel (e.g. Wayback Machine,
  out of scope for direct-URL-only tooling).
- **Reach for the Skye Windsor** — still Facebook-only; no first-party domain found via plausible
  guesses (`reachfortheskye.ca/.org`, both "Could not resolve host").
- **Abode Respite** — still Facebook-only; two plausible domain guesses
  (`abaderespiteservices.ca`, `abode-respite.ca`) both failed to resolve.
- **Mary Anne Askin Wheelchair Curling Program** — still email-only contact; not re-chased (no
  plausible domain to guess).
- **Tecumseh United FC — "All Abilities Soccer League"** — RE-CONFIRMED pass-1 finding: the club's
  own site's sitemap still contains no abilities/special/inclusive page. Not a verified absence.
- **Transition to Betterness** (WindsorEssex Community Foundation Inspiration 100™ 2025 grant
  recipient, $10,000) — a serious/chronic-illness family-support charity; not fetched, disability
  hook not established.
- **Polish Peoples' Home Association** (OTF grant, $150,000 CI-Capital 2018-19, Essex/Kent/
  Lambton, tagged "People living with disabilities") — likely an accessibility-renovation grant to
  a cultural hall; not fetched, no disability programme identified.
- **Community Services Recovery Fund — Culmination of 51 Projects** (WindsorEssex Community
  Foundation Impact Story, live per the Impact Stories index, dated June 28, 2024) — exact URL not
  located this pass (guessed slug 404'd); could itemize 51 funded projects, potentially including
  disability-relevant ones.
- **Bryerswood Youth Camp's fee schedule and Reservations/Registrations page** — named on nav but
  not opened this pass.
- **A cluster of private hearing-aid/physiotherapy clinics** surfaced across the full 26-letter
  healthline sweep (Barraco Physiotherapy, Bayshore Therapy and Rehab, Clear Hearing Centre,
  Connect Hearing, HearingLife ×4 locations, Sound Hearing Care, Wellness and Mobility ×3
  locations, Hearing & Dizziness Clinic ×4 locations, etc.) — deliberately NOT written up as
  candidates: private, fee-for-service commercial healthcare vendors without diagnosis-gated
  eligibility or a distinct programme, consistent with this project's scope. Flagged in case a
  future pass wants a different judgment call.
- **Windsor Regional Hospital — Stroke Program / Mental Health Medicine Program**, **Windsor
  Family Health Team — Team Care Centre**, **House of Sophrosyne**, **Brentwood Recovery Centre**,
  **Windsor Essex Community Health Centre (weCHC) — Mental Health Care**, **SE Health — Inclusive
  Living** — all real, found via the WEOHT partner list, but judged borderline/out of this
  modality's scope (acute/inpatient programmes, generic allied care, addiction/trauma recovery
  without an explicit disability gate, or seniors/palliative-skewed branding) — flagged for owner
  judgment or a hospital-surfaces-focused pass (this project's `12_pass2_angles` item 5 explicitly
  owns hospital A–Z surfaces).
- **St. Clair College — Accessibility/Disability Services office** — could not be located via curl
  or WebFetch nav-read within the no-WebSearch budget (6 URL guesses, all 404). Virtually certain
  to exist (standard for an Ontario college) — flag for a follow-up pass with WebSearch enabled.
- **Children First — Autism Diagnostic Hub** — Children First (already carried via the register's
  "Inclusion...Children First" line) runs a designated Autism Diagnostic Hub node (funded through
  McMaster Children's Hospital/Ron Joyce Children's Centre) for ages 0-6, offering timely autism
  diagnostic assessments — a materially specific service not obviously captured by the existing
  register description ("0-6 special-needs resource consulting"). Flagged as a likely **material
  addition** to the existing Children First carry rather than a new top-level row.
- **CHS Windsor (Canadian Hearing Services office)** — `chs.ca` homepage fetched (200) but the raw
  HTML contains zero mentions of "Windsor" — the locations/find-a-clinic feature is JS-rendered.
  Truncation, not a verified absence. "Canadian Hearing Services" (generic, no city) is already a
  name in `windsor_pool_v2.csv`, so a confirmed Windsor address would be an enrichment of that row.
- **Erie Shores HealthCare** (Leamington's hospital) — homepage fetched but not deep-dived; belongs
  to `12_pass2_angles` item 5's explicit scope, not duplicated here.

## Verified absences (dated, with method)

- **HDGH Dual Diagnosis Outreach Service page** — confirmed as of 2026-09-14: the named URL
  silently redirects to the HDGH homepage; "dual diagnosis" does not appear on that homepage; no
  sitemap available. Not a resolved page, a correction target.
- **Windsor Essex Employment Group (WEEG)**, `weeg.ca` — re-confirmed genuinely unreachable by
  eight independent method-attempts across two passes (see LEADS above).
- **VOICE for Deaf and Hard of Hearing Children — no Windsor-Essex chapter.** The healthline record
  (id 112348) lists the org's own "Ontario Chapters" (Halton/Hamilton/Niagara/Peel, Kawartha/
  Durham, London, Near North, Ottawa, Toronto, Thunder Bay, Waterloo/Wellington) — no Windsor-Essex
  chapter named; HQ in Oakville. This project already carries a distinct Ottawa chapter. Method:
  read the healthline's own detail page field-by-field, September 2026.
- **United Way Windsor-Essex — no disability-specific funded agency** in the 2024-25 Impact Report
  or the 2025 audited Financial Statements' itemized Schedules 1–3. Method: full pypdf text
  extraction of both PDFs, keyword-scanned and eyeballed every named line item, September 2026.
- **WindsorEssex Community Foundation's 2025 Community Impact Grant cycle — no disability-specific
  recipient** (7 named recipients, none disability-specific). Method: read the org's own November
  5, 2025 impact-story post in full, September 2026.
- **OTF grants-awarded, `population_served` = "People with Disabilities" (exact wording),
  "Families with members living with disabilities or special needs," and "People living with
  mental health challenges/addiction"** — zero results for the "Essex, Kent, Lambton" region
  across all three exact tag values (the disability-relevant grants that do exist in this region
  are all tagged "People living with disabilities" instead). Method: live database query via the
  site's own GET-parameter filtering, September 2026. **Note: three further disability-adjacent
  `population_served` values were NOT tried** ("Living with disabilities or special needs between
  the ages of 6 to 29," "Youth living with disabilities or special needs between the ages of 12 to
  29," "Parents, guardians, and caregivers and/or their children living with disabilities or
  special needs") — an incomplete leg for a follow-on finder, not a checked absence.
- **Access County Community Support Services** (Kingsville) — checked and confirmed NOT
  disability-specific (general youth outreach/housing agency). Method: read the healthline's own
  detail page in full, September 2026.
- **St. Clair College accessibility-services page** — the college's site was reachable and
  browsable, but no page matching that function could be located under 6 plausible URL slugs —
  logged as a capped search-miss, not a confirmed absence (WebSearch, which would likely resolve
  this in one query, was off-limits this session).
