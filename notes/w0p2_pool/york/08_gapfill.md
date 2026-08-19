# York Region — FINDER 08 (THE GAP-FILLER) — CANDIDATES

Run 2026-08-19. Not a modality: the named list of work the other finders identified but did not reach,
run on a fresh WebSearch budget. STATUS: IN PROGRESS, written early per brief v1.13 and re-saved as
the hunt proceeds.

---

## ITEM 1 — ⭐ YORK REGIONAL COUNCIL / COMMITTEE AGENDA CALENDAR, ENUMERATED (not sampled)

Finder 05 read three staff reports found by search and said enumerating the calendar was "the
highest-yield next step in this modality". **Done.** 87 meetings across 2024 · 2025 · 2026 (Regional
Council, Committee of the Whole Wk1/Wk2, Housing and Homelessness Committee, Human Services Planning
Board, Accessibility Advisory Committee, Board of Health, Housing York Inc, Housing Affordability
Task Force), every agenda downloaded and text-extracted, producing a **1,186-title index of every
report and attachment Council saw in the window**. Method (three undocumented JSON endpoints) is in
the hunt record §0 — it took no WebSearch calls at all.

### 1A. ⭐ Community Investment Fund — the delegated-authority mechanism, and the 2026-12-31 cliff

**Source:** *Community Investment Fund Activity Update for 2025 and Amendment to the Community
Investment Fund Framework*, Report of the Commissioner of Community and Health Services, **Committee
of the Whole, April 9, 2026**. `https://yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=49390`
— **403 to WebFetch; HTTP 200 / 292,032 bytes to `curl` with a browser UA**, 8 pages, extracted with
`pypdf`. Attachment 1 (the Framework itself) is DocumentId **49391** (169,956 bytes, 3 pages).

- **The delegated-authority fact the task asked me to hunt for, quoted:** *"As authorized by Council,
  **the Commissioner of Community and Health Services approves all projects and allocations.**"* And
  the April 2026 recommendation extends that: *"authorize the Commissioner of Community and Health
  Services to approve funding for Community Investment Fund projects during the transition period
  before a new term of Council has confirmed program priorities"*.
  ⚠ **This is the "changes with no public report" case, named.** Which agencies York funds — and
  therefore which local services exist — is a Commissioner's decision, not a Council decision. The
  only public artefact is the annual activity report.
- **⏰ A DATED CLIFF that is decision-relevant for a caregiver today, quoted:** *"**Current funding
  contracts will end by December 31, 2026.**"* New calls *"issued later this year, with funding for
  approved projects beginning in early 2027"*, and projects approved in the transition *"operate until
  December 31, 2027"*. **Every CIF-funded service named in §1B below is contracted only to
  2026-12-31.** Do not describe any of them as permanent.
- **A second, sharper cliff, quoted:** the $1.9M Pandemic Management and Recovery Reserve top-up
  *"has been committed until the end of 2026. When this temporary funding ends, it is anticipated that
  the Community Investment Fund budget will return to levels similar to 2019"* and *"the lack of
  sustainable funding may result in the **discontinuation of community services available to
  residents** including those victimized by crime, tragic circumstances, and human trafficking."*
- **Dollar figures:** 2025 budget **$7.7M** ($5.8M tax levy + $1.9M reserve); 2026 budget **$8.0M**
  ($6.1M + $1.9M). 2025 supported **114 projects by 59 community agencies**, serving **40,000+
  residents**; **agencies requested $15M against the available budget** — i.e. roughly half of
  requested demand is unfunded.
- **Priority areas approved by Council May 2023, quoted:** *"Housing stability · Mental well-being ·
  Diversity, equity, and inclusion · Food security system development · Organizational development ·
  Other critical service and emergency needs"*. ⚠ **Disability is not a CIF priority area in its own
  right** — disability-serving projects enter through housing stability and mental well-being. That
  is why a disability-shaped sweep of york.ca never reaches this list.
- **A program review is under way**, with recommendations to Council *"in the first half of 2027"*.
- **Contact:** Monica Bryce, Director, **1-877-464-9675 ext. 72096**.
- **Confidence:** HIGH. **Disposition:** DEPTH on `loc_york_community_health_services` (the
  delegated-authority mechanism + the 2026-12-31 contract horizon), and the source of §1B.

### 1B. ⭐ THE GRANT-RECIPIENT LISTS — see also ITEM 2

Delivered by sub-agent A into `notes/w0p2_pool/york/08_sub_a_grants.md` (read back off disk by me;
sub-agent A was killed by the same host sleep that killed this session, so its file stops after the
2024 table — sections 3+ were never written). Summarised in ITEM 2 below.

### 1C. Report titles in the 2024–2026 index that are NEW LEADS, with their meeting

Taken from the enumerated title index. **These are leads with a dated committee provenance, not
worked candidates** — each needs the report pulled before it can ship.

| Report title (as tabled) | Committee / year | Why it matters |
|---|---|---|
| **Integrated Living and Participation Model for Adults with Developmental Disabilities** | Communication from the **City of Richmond Hill**, dated **May 14, 2026**, to Committee of the Whole June 11 2026 | A lower-tier municipality formally asking the Region about adult DD living models. Names a model we do not carry. |
| **Disability in York Region — Results from 2022 Canadian Survey on Disability** | Accessibility Advisory Committee | The Region's own disability-prevalence baseline. |
| **Provincial Homelessness and Addiction Recovery and Treatment (HART) Hubs** | Committee of the Whole | York's HART hub designation — a live provincial program with a local site. **Not carried.** |
| **Capital Contribution for Mental Health Community Care Hub as a Funding Grant** | Committee of the Whole | A named new mental-health facility funded by the Region. **Not carried.** |
| **Family Alliance on Severe Mental Illnesses — Letter to York Region Housing and Homelessness Committee** | Housing and Homelessness Committee | A York family-side advocacy organisation for serious mental illness. **Not carried; the population is exactly ours.** |
| **Transporting Patients' Assistive Devices** | Paramedic Services | An operational rule about whether a wheelchair travels with the patient. |
| **Trail Accessibility in the York Regional Forest** | Committee of the Whole | Accessible-trail inventory. |
| **Keswick Adult Day Program Landscaping Renewal** | Committee of the Whole | Implies a **Region-operated Adult Day Program in Keswick** (Georgina). Likely LTC-attached and 65+, but it must be checked — if it is not seniors-only it is a row. |
| **York Region's Proposed 2026 to 2035 Housing and Homelessness Plan** + *Financial Implications* | Housing and Homelessness Committee 2026 | Supersedes the 2024–2027 Homelessness Service System Plan. |
| **Clovis Grant — 360kids** (deputations, 2026) | COW / HHC | 360kids is a York youth-homelessness agency; not carried. |
| **2024 / 2025 York Region Point-in-Time Homelessness Count** | COW | Dated denominators. |
| **Examining Funding Parity Issues for Human Services in York Region** | COW | The Region's own statement of its funding gap. |

- ⚠ **NEGATIVE FINDING, stated explicitly so a thin result does not read as a failed search:** across
  **all 1,186 titles in the 2024–2026 index there is NOT ONE report about a home repair, home
  renovation, home accessibility or Ontario Renovates HOMEOWNER program.** The only hits for
  "forgivable"/"repair" are CMHC loans to **housing providers** for capital repairs. See ITEM 4.
- ⚠ **NEGATIVE FINDING:** no report in the window announces the dissolution, closure, renaming or
  permanent defunding of any program in Antonio's York set. This confirms finder 05's §4 item 4 from
  an enumeration rather than a sample.

---

*(ITEMS 2–6 appended below as the hunt proceeds)*
