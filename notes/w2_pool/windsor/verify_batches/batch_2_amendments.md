# batch_2 — AMENDMENTS from passes 2–3 and the critic, per row

**Read this before any verdict.** The batch CSV carries each row's PASS-1 values. Every block
below was written later, against that row, and quotes both sides. Where the two disagree,
the LATER block is the claim to test — and your 'what moved' line says which of the two the
source actually supports.

## W117 — Psychological Services and Research Centre (PSRC)
### from `12_pass2_angles.md` — Correction to pass-1 candidate W117 — Psychological Services and Research Centre (PSRC)
Sub-agent 2 independently re-found the University of Windsor PSRC while working angle 5 and
initially wrote it up as a new candidate. **As first verifier I caught that this is the SAME
organization already in the register as W117** (sub-agent 2's own grep against
`data/local_resources.csv`/`data/programs.csv` correctly excluded the University of Ottawa's
unrelated equivalent clinic, but did not check it against `windsor_pool_v2.csv` itself, where
W117 already carries this exact org). Not folded in as a new `### ` heading — quoting both
sides here under the pass-1 name instead, per the brief's correction convention.

- **W117 (pass 1) says:** "referral by schools, community agencies, or professionals
  (psychologists, social workers, counsellors, physicians); self-referral not explicitly ruled
  in/out." Cost: "fee-for-service to community members; $10 no-show fee (<24h notice)." Catchment
  drawn from the org's FAQ: "Approximately 70% of PSRC clients are adults and children (ages 6
  and up) from Windsor and Essex county, including refugees and victims of human trafficking."
- **Sub-agent 2 (pass 2, this session) adds/corrects:** "For community members (non-students),
  the PSRC currently offers **psychological assessment services only** — explicitly does NOT
  offer individual psychotherapy to adults from the community (therapy is for enrolled UWindsor
  students only)." And, on the application route: "Referral routes named on-page include family
  doctor, case worker, or a community agency such as Ontario Works or the Learning Disabilities
  Association of Windsor-Essex — **or self-referral directly to the PSRC**" — i.e., sub-agent 2's
  read of the live Community Members/FAQ pages states self-referral IS explicitly permitted,
  resolving W117's "not explicitly ruled in/out" hedge. Also names the current Office Coordinator
  contact (Carolin Lekic, clekic@uwindsor.ca) matching W117's contact field, confirming both
  reads hit the same live page set. Sub-agent 2 did not independently re-confirm the $10 no-show
  fee or the 70%-community-client FAQ statistic (not re-quoted in its read).
- **Net effect for a verifier:** treat W117 as current and corroborated by an independent
  same-session re-fetch; update its "How to apply" field to state self-referral is explicitly
  permitted, and note the psychotherapy-is-student-only exclusion explicitly if not already
  captured elsewhere in the row's full text.

---

### from `12_pass2_angles.md` — University of Windsor Psychological Services and Research Centre (PSRC) — DUPLICATE, not folded in as new
See the "Correction to pass-1 candidate W117" section above — sub-agent 2 independently
re-found this exact organization; it is already W117 in the register. Merged as a correction,
not a new row.

### from `16_critic.md` — Loop audit — claims in the pool that do not check out
**L1. Pass-2 and pass-3 corrections were written correctly and never landed (W2 audit 1).** Sample of nine correction/amendment blocks — W002 (APP fee), W049 (Children First Kingsville office), W117 (PSRC self-referral), W008 (by-law 2021-05), W011 (Handi-Transit/LaSalle), W054 (CNIB suite/phone), W186 (Crown ODSP billing), W036 (RSH per-diem), W113 (CCÉS rosters): **9/9 quote both sides; 9/9 name a row that exists; 0/9 changed the named row.** The frozen register still says W002 "$63.00" (council schedule: "$60.18"), W049 contact "105-2565 Ouellette Ave" only (home page: "1620 Jasperson Drive in Kingsville"), W186 cost "private-pay, fee not stated" (Crown: "DIRECT BILLING … FOR THE ONTARIO DISABILITY SUPPORT PROGRAM"), W036 cost with no per-diem ($60→$65 from 2026-04-01), W054 contact still flagged "not independently corroborated" (pass 3 corroborated it three ways). `windsor_verify_selected.csv` (214 rows) inherits every stale value — the verifiers will re-verify pre-correction numbers. Mechanism: the extractor's `clean_name` drops the "— CORRECTION to Wnnn" tail and `already_present` then suppresses the block as a duplicate of the row it was meant to amend; no one folded corrections by hand. The commit message's "+44 → +36" counts blocks that survived that filter, so amendments are invisible to the curve too.

**L2. One correction is itself half-refuted.** 15_pass3_records says W008 "does not carry this amendment at all". W008's `rationale` reads "By-law 04-2004 as amended by By-law 2021-05", and Phase A line 114 already states "2021-05 removed the old rule that all arrears be paid first". What the register genuinely lacks is the arrears CLAUSE in `route`/`cost`. The correction's claim of difference is overstated — the brief's "a difference cannot be evidenced from one side" rule, in its mild form.

**L3. A finished, evidenced find was lost at ingest and the extractor reports nothing missing.** 09_axes_b `### MS Canada — Windsor office` (full six-field block, medium-high) is in no register row. Reproduced with the script's own functions: `clean_name("MS Canada — Windsor office")` → "MS Canada" → `tokens` → `['canada']` (the 2-letter "MS" is dropped) → `already_present` against the name+urls haystack (line 463) is True because "canada" occurs in "Kidney Foundation of Canada", "March of Dimes Canada", "Vision Loss Rehabilitation Canada". The dry run printed "extractor found 0 candidate blocks not represented" — a well-formed zero. Defect class: any name whose only ≥3-character non-stop token is a generic word is silently suppressed. Same rule suppressed 11's "Windsor After Stroke (March of Dimes Canada)" under W056.

**L4. Phase-A-named leads that no finder wrote.** Phase A's extractor note lists eleven Phase-B leads "to be written as `### <Name>` blocks by the finder". Written: P2P (W001), Snow Angels (W009), windrow (W010), County tax by-law (W008/W038), Sun Parlor (W163), community paramedicine (inside W035), RSH (W036), WEC CONNECT (W158), Caldwell health (W104), CSC CareLink (W097). **Not written: ACS CareLink and SECC Erie Shore transit (2 of "CareLink ×3") and Access County T.H.R.I.V.E.** I checked Access County (healthline id 41341, `accesscounty.ca`): youth outreach + transitional housing, "Children and youth", no disability hook — correctly droppable, but it was never dispositioned, and the other two are the finds above.

**L5. Register hygiene.** (a) `proposed_disposition` is `VERIFY-FIRST` for 228/228 rows — the finders' own dispositions (lead / scope-out / contrast / absence) were flattened; (b) non-candidate headings ingested as rows: W110 "Legal finding", W114 "Contrast", W115 "Lead, not evidenced as a fee-for-service FI" (the finder's disposition became the NAME), W113 "Csc Providence & Viamonde" (two boards, one row), W155 (flagged "likely scope-out") — W110 and W114 are in `windsor_verify_selected.csv`; (c) seven names truncated at an em-dash inside a parenthesis (W032, W080, W130, W135, W138, W156, W168); (

### from `16_critic_hunt.md` — Loop audit — method
- **Audit 1 (corrections quote both sides / row exists / landed):** located every "CORRECTION|amendment|enrichment" heading in files 11–15 by grep; read nine blocks in full (W002, W049, W117, W008, W011, W054, W186, W036, W113); checked each named id exists in the register (python); checked the named field for the corrected value by regex (`60\.18`, `Jasperson`, `2021-05|arrears`, `laserfiche`, `253-1900|Suite 200`, `ODSP|direct billing`, `\$65|per diem`, `self-referral`, `CCÉS|roster`). Result: 9/9 both-sided, 9/9 rows exist, 0/9 landed. Same regex on windsor_verify_selected.csv W002: stale.
- **Extractor:** ran `python3 scripts/w1_extract_pool_candidates.py --area windsor --pool-dir notes/w2_pool --dry-run` (flags as documented; output: "selftest OK … register has 228 rows; extractor found 0 candidate blocks not represented in it"). Imported the script as a module and called `clean_name` / `tokens` / `already_present` on "MS Canada — Windsor office", "Windsor After Stroke (March of Dimes Canada) — weekday RESOLVED", "Amherstburg Community Services", "South Essex Community Council", "Erie Shores HealthCare" against (a) register names, (b) name+urls haystack (script line 463). MS Canada: False vs names, True vs haystack → the suppression. Read lines 53–133, 163–210, 418–470, 560–575 of the script.
- **Heading-vs-register reconciliation:** my own python over every non-hunt finder file — every block with a `**What it is / Catchment / Disability hook**` field, name cleaned at the em-dash, token-matched to register names. Six unmatched: Karis edit (present as W115 under a label name), WEEG (unreachable lead), PSAP statement (scope fact), Windsor After Stroke, UWindsor SAS (students only — out of scope), IndustryMOVERS special-needs classes (present as W190). ⚠ My first version of this check treated an empty token set as present — the same bug as the extractor's; caught by grepping the register for "MS Canada" directly. MS Canada was then confirmed missing by three independent greps.
- **Duplicates:** Jaccard/containment over cleaned names → 9 exact-org pairs + 6 org/programme-list pairs (listed in the report). False pairs rejected by reading: COHB/WEHB, CLEC/CLW, WPS VPR/LaSalle VPR.
- **Audit 2 (absences after the search wall):** grep of all 24 hunt files for "ran out of search|budget|200 of 200|exhaust"; read the surrounding sections in 03, 04 (lines 170–200, 295–325, 555–575), 05, 06, 06_sub_seac, 06_sub_healthline, 08, 09, 10 (15–60, 200–260), 13, 14 (1–130). Traced each named post-wall absence to its later disposition (report L6).

## W118 — APEX — Adaptive Physical Exercise Program (University of Windsor / Community Living Windsor-Essex)
### from `13_pass2_index_snowball.md` — University of Windsor — Student Accessibility Services (SAS)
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

### from `13_pass2_index_snowball.md` — Community Living Windsor — Respite (respite apartment)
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

### from `13_pass2_index_snowball.md` — Community Living Windsor — Fee-for-Service (incl. event-based support)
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

### from `13_pass2_index_snowball.md` — Community Living Windsor — Employment Support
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

### from `13_pass2_index_snowball.md` — Community Living Windsor — Remote Supports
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

### from `13_pass2_index_snowball.md` — Community Living Windsor — Government Support (DSO/Passport navigation)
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

### from `13_pass2_index_snowball.md` — Community Living Windsor — Personalized Service Navigation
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

### from `13_pass2_index_snowball.md` — Community Living Windsor — Family Support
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

### from `13_pass2_index_snowball.md` — Community Living Windsor — Financial Planning (DTC / RDSP / Henson Trust guidance)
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

### from `13_pass2_index_snowball.md` — Community Living Windsor — Bursaries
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

### from `13_pass2_index_snowball.md` — Community Living Windsor — MyCommunityHub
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

## W133 — Special Olympics Leamington-Essex
### from `05_news.md` — Leamington — Accessible Customer Service Policy updated (2026-06-23) — context, not a standalone candidate
Council meeting 2026-06-23 ("Council Matters"): *"Updated the Accessible Customer Service
Policy which emphasizes the Municipality's aim to meet and exceed AODA requirements, focusing
on respect, equal opportunity and service integration"* and amended the Accessibility Award
Framework to exclude sitting Accessibility Advisory Committee-appointed Council members from
winning their own committee's award. URL: `leamington.ca/news/posts/council-matters-june-23-2026/`.
Confidence: high on quote/date, low-medium relevance — internal AODA-compliance/governance
housekeeping, not a concrete program a caregiver would act on differently because of it. Not
written as a candidate; noted in case a future Leamington-specific AODA-complaint-process
answer needs the policy's update date.

## W149 — Essex County Heroes Athletic Club
### from `13_pass2_index_snowball.md` — Community Living Essex County — Access Services (DSO intake facilitation)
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

### from `13_pass2_index_snowball.md` — Community Living Essex County — Accommodation Supports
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

### from `13_pass2_index_snowball.md` — Community Living Essex County — Career Compass Employment Supports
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

### from `13_pass2_index_snowball.md` — Community Living Essex County — Community Participation Supports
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

### from `13_pass2_index_snowball.md` — Community Living Essex County — Enhanced Specialized Services (ESS)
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

### from `13_pass2_index_snowball.md` — Community Living Essex County — Family Home Program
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

### from `13_pass2_index_snowball.md` — Community Living Essex County — Personal Outcomes Planning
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

### from `13_pass2_index_snowball.md` — Community Living Essex County — Respite Supports (in and out of home)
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

### from `13_pass2_index_snowball.md` — Community Living Essex County — Supported Independent Living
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

### from `13_pass2_index_snowball.md` — Community Living Essex County — Virtual Supports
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

### from `13_pass2_index_snowball.md` — Essex County Heroes Athletic Club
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

## W156 — Windsor Essex Community Health Centre (weCHC) [merged
### from `12_pass2_angles.md` — Windsor Essex Community Health Centre (weCHC) — merged with sub-agent-1 finding (see below)
See the combined write-up under "Windsor Essex Community Health Centre (weCHC)" in the
sub-agent-1 section — both the primary agent (via the H4 partner roster) and sub-agent 1 (via
its own City sitemap sweep AND independently via Ontario Public Accounts CKAN data)
independently found this organization. Merged facts appear once, below, under sub-agent 1's
entry, with the primary agent's corroboration folded in.

## W178 — Ontario Health atHome
### from `13_pass2_index_snowball.md` — Ontario Health atHome — Adult Day Programs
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

### from `13_pass2_index_snowball.md` — Ontario Health atHome — Supportive Housing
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

### from `13_pass2_index_snowball.md` — Ontario Health atHome — School Health Support Services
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

## W182 — Vision Loss Rehabilitation Canada
### from `register row W219 (duplicate)` — Vision Loss Rehabilitation Canada -- Windsor site services (Primary + Specialized Services)
cand_id: W219
name: Vision Loss Rehabilitation Canada -- Windsor site services (Primary + Specialized Services)
kind: resource
modality: Task-brief URL + one-level-deeper snowball into VLRC's own service-tier pages.
catchment: Windsor (633 Ouellette Ave, Suite 307). · Page states VLRC serves "clients anywhere in Canada by phone, online, in their homes or within community locations," with the Windsor clinic as one of many named Ontario locations for in-person appointments; no Windsor-Essex-specific catchment restriction quoted.
disability_hook: Vision loss/blindness; "Specialized Services also addresses the needs of children, as well as adults with vision loss and a dual diagnosis such as mental health, cognitive disease, acquired brain injury, or chronic disease conditions including diabetes or cardiac disease."
ages: All ages — Early Intervention Services specifically serves children.
cost: Not stated on these specific pages.
route: "Refer a patient" via the site; intake through the Contact Centre routing to the Windsor office.
urls: https://visionlossrehab.ca/en/locations (LOADED-OK, 10,534 b) -> https://visionlossrehab.ca/en/primary-services-content (LOADED-OK, 9,508 b) -> https://visionlossrehab.ca/en/programs-and-services/specialized-services (LOADED-OK, 11,427 b).
contact: 633 Ouellette Ave, Suite 307, Windsor, ON N9A 4J4; Telephone 1-844-887-8572; Fax 519-253-4440; Hours Services by Appointment, Monday to Friday, 8:30-4:30.
currency_evidence: Site footer "Copyright © 2026 Vision Loss Rehabilitation Canada"; charitable registration no. 708628896RR0001 given.
confidence: medium-high
already_carried: parent org (W182) already carried; this is new DEPTH on the same org — likely best treated as an enrichment to W182 rather than a separate row.
proposed_disposition: DUPLICATE-OF W182
provenance: 14_pass3_thin_axes.md :: Vision Loss Rehabilitation Canada -- Windsor site services (Primary + Specialized Services)

## W189 — IndustryMOVERS (Industry Dance Co.)
### from `14_pass3_thin_axes.md` — IndustryMOVERS (Industry Dance Co.) -- Special Needs Dance Classes
- **What it is:** "An adaptive dance program built on our belief that every dancer deserves equal
  opportunities to learn, grow, and shine... support dancers with a wide range of developmental
  and physical abilities... rhythm exploration, motor-skill development, and therapeutic
  movement."
- **Who runs it:** Industry Dance Co. ("Windsor's Hottest Dance Studio") — private dance
  studio/business, not a charity.
- **Which municipality/municipalities:** Windsor (1250 Tecumseh Rd. East).
- **Catchment:** Not separately quoted; implied Windsor per the studio's own branding and address.
- **Disability hook:** "We proudly support dancers with a wide range of developmental and physical
  abilities."
- **Ages:** Not age-gated on this page.
- **Cost / value:** Not stated on this page — a general "Pricing Packages" page exists in the nav
  but was not independently fetched.
- **How to apply:** "REGISTER NOW" button (online registration system, not itself fetched).
- **URLs:** Parent https://www.industrydanceco.ca/specialneedsdanceclasses (LOADED-OK, 220,887 b)
  -> https://www.industrydanceco.ca/contact (LOADED-OK, 220,418 b).
- **Contact:** 1250 Tecumseh Rd. East, Windsor, ON N8W 1B6, Canada; Phone (519) 551-2355;
  industrydanceco.windsor@gmail.com; inquiries@industrydanceco.ca.
- **Currency evidence:** Site footer "2025 Industry Dance Co." (fetched 2026-09-14, one year
  stale but plausibly just an un-updated copyright line — the studio's general offerings pages are
  live and current-structured).
- **Confidence:** medium-high — genuine disability-specific offering, live URLs, address/phone
  confirmed, but no fee published and this is a private for-profit studio rather than a
  charity/publicly funded service.
- **Modality + provenance:** Task-brief URL, read to full depth + one-hop to contact page.
- **Already carried?** Parent org already carried as W189; this is confirmation/depth of the same
  specific class, not a new sub-programme.

## W205 — Ontario Health atHome Mental Health and Addictions Nursing (school-based)
### from `13_pass2_index_snowball.md` — Ontario Health atHome — Erie St. Clair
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

### from `13_pass2_index_snowball.md` — Ontario Health atHome — Adult Day Programs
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

### from `13_pass2_index_snowball.md` — Ontario Health atHome — Supportive Housing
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

### from `13_pass2_index_snowball.md` — Ontario Health atHome — School Health Support Services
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

## W210 — weCHC Eating Disorder Counselling Program
### from `14_pass3_thin_axes.md` — weCHC General Counselling Program
- **What it is:** Short-term mental-health counselling for ages 12+ with mild-to-moderate mental
  health issues, "self-esteem, depression, anxiety, relationship stressors, school issues, family
  dynamic stressors, self-injury, identify, coping, phobias, and trauma."
- **Who runs it:** weCHC.
- **Which municipality/municipalities:** Windsor and Leamington locations named.
- **Catchment:** "Services are accessible to individuals who reside in Windsor-Essex... in person
  at either our Windsor or Leamington locations, by phone, or through a secure video platform."
- **Disability hook:** Mental-health counselling — in-population.
- **Ages:** 12+ (Teen Health site specifically serves 12-24).
- **Cost / value:** Not stated; publicly funded.
- **How to apply:** "Contact weCHC at 519-962-2284 and speak with the reception team at our Teen
  Health location to initiate a self-referral."
- **URLs:** https://wechc.org (general).
- **Contact:** 519-962-2284; Teen Health, 1361 Ouellette Avenue, Unit 101, Windsor N8X 1J6.
- **Currency evidence:** Live WEConnectKids directory entry, fetched 2026-09-14; address
  cross-confirmed on weCHC's own site.
- **Confidence:** high.
- **Modality + provenance:** WEConnectKids directory + weCHC own-site cross-check.
- **Already carried?** grep clean — new.

