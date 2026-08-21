# Waterloo Region — CMSM Children's Services silo (03_cmsm sub-agent B, Opus)
STATUS: **COMPLETE** — 2026-08-21. ~38 tool calls, 0 WebSearch (cap 25 unused). No sub-agents.
See §8 Hunt Record for the full URL list, three verified absences, and sibling de-confliction.

## HEADLINE STRUCTURE (settled)
Waterloo Region does NOT run a four-agency SNR panel like Durham. It runs a **two-agency
Special Needs Resourcing Collaborative (SNRC)** — **KidsAbility** (the SPOT clinical team) and
**KW Habilitation** (the ELCCFR Resource Consultants) — behind **ONE single access point, SNAP**,
hosted at KW Habilitation. Region-wide, all seven municipalities. Children **up to age 12**.
Funded by the Region of Waterloo and the Province of Ontario.
Separately, **KW Habilitation** also runs the **Infant and Child Development Program (ICDP)**
for 0–6s NOT yet in licensed child care — a different door, different eligibility.

---

## Candidates

### Special Needs Resourcing Collaborative of Waterloo Region (SNR Collaborative / SNRC)
- **What it is:** The partnership of two agencies that puts resource consultants and clinical
  therapists into licensed child care across Waterloo Region so a child with special needs can
  take part, at no charge to the family.
- **Who runs it:** KidsAbility + KW Habilitation jointly (charity/agency tier), funded by the
  Region of Waterloo as CMSM and by the Province of Ontario.
- **Which municipality/municipalities:** Cambridge, Kitchener, Waterloo, North Dumfries,
  Wellesley, Wilmot, Woolwich — the whole Region.
- **Catchment:** "The SNR Collaborative provides support to Licensed Child Care Programs across
  Waterloo Region for children up to 12 years of age." (site footer, every page)
- **Disability hook:** KW Hab arm — "designed to support licensed early learning and child care
  programs in meeting the needs of children from 0-12 years of age **who have any identified need
  OR who struggle in any area of their development**." KidsAbility arm — "SPOT supports children
  with physical, communication, behavioural, or developmental challenges – **regardless of
  diagnosis or not**." → **NO DIAGNOSIS REQUIRED.** Stated twice, independently, by both arms.
- **Ages:** 0–12. KW Hab Resource Consultants: Tiers 1–3 for ages 0–4 (birth to school entry);
  **Tiers 1 and 2 ONLY for ages 4–12 in licensed after-school programs** (a real, published
  service ceiling worth carrying).
- **Cost / value:** No fee is published anywhere on the site and the service is described as
  provincially/regionally funded consultation delivered into the child care program. **Treat
  "free to the family" as HIGH-confidence-implied but NOT verbatim-quoted** — see Unsettled.
- **How to apply:** Everything goes through SNAP. "A referral can be made by a parent, physician,
  community agency, or early learning and child care centre with written consent from you, the
  parent/guardian." Parents CAN self-refer.
- **URLs:**
  - https://snrcwaterlooregion.ca/ — LOADED-OK (200, 21,725 bytes)
  - https://snrcwaterlooregion.ca/about/ — LOADED-OK
  - https://snrcwaterlooregion.ca/supports-available/ — LOADED-OK
  - https://snrcwaterlooregion.ca/what-are-tiered-services/ — LOADED-OK (full Tier 1/2/3 checklists)
  - https://snrcwaterlooregion.ca/referrals/ — LOADED-OK
  - https://snrcwaterlooregion.ca/contact/ — LOADED-OK
  - https://snrcwaterlooregion.ca/kidsability/ — LOADED-OK
  - https://snrcwaterlooregion.ca/kw-habilitation/ — LOADED-OK
  - Region parent page: https://www.regionofwaterloo.ca/programs-and-services/public-health/pregnancy-parenting-and-child-health/children-with-special-needs/ — LOADED-OK (200)
- **Contact:** SNAP **519-514-7627** ("519-514 7627 (SNAP)") / **snap@kwhab.ca**;
  KidsAbility arm **spotservices@kidsability.ca**; KW Hab arm **earlylearning@kwhab.ca**.
  All from https://snrcwaterlooregion.ca/contact/
- **Currency evidence:** WordPress `wp-json` `modified` timestamps — `/snap-referral/`
  **2026-08-20**, `/tips-and-resources/` 2026-08-19, `/kidsability/` 2026-08-17,
  `/referrals/` 2026-08-13. Site footer reads "© 2026". Home page has live counters for
  "RC Referrals in 2025" and "SPOT Referrals in 2025". KidsAbility SPOT brochure is filed under
  `/wp-content/uploads/2026/06/` — i.e. re-issued June 2026.
- **Confidence:** HIGH on existence, structure, catchment, ages, referral route, contact.
  MEDIUM on the explicit no-cost statement.
- **Modality + provenance:** Region of Waterloo "Children with Special Needs" page → SNAP link →
  snrcwaterlooregion.ca; page inventory pulled from `wp-json/wp/v2/pages` (46 pages, with
  `modified` dates), NOT from site search.
- **Already carried?** `grep -i` on data/programs.csv + data/local_resources.csv:
  **KidsAbility 0 hits, "Kids Ability" 0 hits.** SNRC not present. NEW.

### KidsAbility — SPOT (Supporting Participation and Occupational Therapy team) in child care
- **What it is:** KidsAbility's clinical consultation arm inside the SNRC — SLPs, OTs, PTs,
  recreation therapists and instructor therapists who advise child-care staff and caregivers so a
  child can take part.
- **Who runs it:** KidsAbility (children's treatment centre, charity tier) as an SNRC partner.
- **Which municipality/municipalities:** all seven (region-wide via SNRC).
- **Catchment:** "part of the SNR Collaborative in Waterloo Region"; SNRC footer = "across
  Waterloo Region".
- **Disability hook:** "SPOT supports children with physical, communication, behavioural, or
  developmental challenges – regardless of diagnosis or not."
- **Ages:** up to 12 (SNRC-wide).
- **Cost / value:** not published on the SNRC page — see Unsettled.
- **How to apply:** SNAP referral only.
- **URLs:** https://snrcwaterlooregion.ca/kidsability/ — LOADED-OK;
  https://www.kidsability.ca/spot — **404** (299,268-byte body with a 404 status — SNRC's /about/ page links to a DEAD KidsAbility URL; worth passing on);
  SPOT brochure PDF http://snrcwaterlooregion.ca/wp-content/uploads/2026/06/Updated-SPOT-Brochure-1.pdf — **LOADED-OK (200, 3,705,272 B, text extracted)**; it confirms the five clinician types and "All referrals for licensed child care programs will go through SNAP", and **states no fee either way** — the cost question stays open (see §7 item 1)
- **Contact:** spotservices@kidsability.ca (SNRC /contact/)
- **Currency evidence:** page `modified` 2026-08-17; brochure re-uploaded 2026/06.
- **Confidence:** HIGH.
- **Modality + provenance:** SNRC site.
- **Already carried?** KidsAbility = **0 hits** in data/. NEW. ⚠ KidsAbility is the children's
  treatment centre for Waterloo AND Wellington/Guelph — flag to the parent as a MULTI-AREA body.

### KW Habilitation — Early Learning, Child Care and Family Resources (ELCCFR) / Resource Consultants
- **What it is:** The resource-consultant service that visits licensed child care programs and
  builds individual support plans for children who need them.
- **Who runs it:** KW Habilitation (charity), SNRC partner.
- **Which municipality/municipalities:** all seven (region-wide).
- **Catchment:** "licensed Early Learning and Child Care programs across Waterloo Region".
- **Disability hook:** "children from 0-12 years of age who have any identified need OR who
  struggle in any area of their development."
- **Ages:** 0–4 → Tiers 1, 2 and 3; 4–12 → "Resource Consultants are able to offer **Tier 1 and
  Tier 2 supports** to licensed after-school child care programs." (individual Tier-3 support is
  NOT offered to the 4–12 after-school band — high-value operational fact)
- **Cost / value:** not published — see Unsettled.
- **How to apply:** SNAP.
- **URLs:** https://snrcwaterlooregion.ca/kw-habilitation/ — LOADED-OK;
  http://kwhab.ca — NOT LOADED (kwhab.ca itself is covered in 02_211index.md / 04_provlocal.md);
  brochures http://snrcwaterlooregion.ca/wp-content/uploads/2019/11/KW-HABILITATION-ELCCFR.pdf and
  .../2021/08/ELCCFR-RESOURCE-CONSULTATION.pdf — **LOADED-OK (200, 2,866,429 B, text extracted)**
- **Contact:** **earlylearning@kwhab.ca** · **99 Ottawa Street South, Kitchener, N2G 3S8** ·
  kwhab.ca — address and email from the ELCCFR Resource Consultation brochure PDF (LOADED-OK,
  2,866,429 bytes, text extracted), which also gives the fullest eligibility line of any source:
  "Resource Consultants support the needs of **all children from 0-12 years of age who have a
  social, emotional or developmental need** attending licensed child care programs in Waterloo
  Region. Our role is dependent on the need of the children, families and the ELCC program."
- **Currency evidence:** page `modified` 2026-08-13.
- **Confidence:** HIGH.
- **Already carried?** "KW Habilitation" / "kwhab" → **0 hits** in data/. NEW.
  ⚠ But NOT new to this sweep: `02_211index.md` has the 211 record (id 214069, 519-744-6307,
  info@kwhab.ca) and `04_provlocal.md` lists `loc_kw_habilitation`. **This ELCCFR/Resource
  Consultant service line is the part they do not have.**

### SNAP — Special Needs Access Point
- **What it is:** The single front door for special-needs support in licensed child care in
  Waterloo Region — and, notably, a coordinator who will also meet families who are NOT yet in
  child care.
- **Who runs it:** SNRC, hosted at KW Habilitation.
- **Catchment:** "a single access point for children up to 12 years of age who are currently
  attending or seeking to enrol in a licensed childcare program in Waterloo Region."
- **Disability hook:** referral triggered by "concerns regarding their child's development".
- **The high-value bit:** "SNAP Coordinators will meet with families **when they are not in a
  licensed childcare** and may require extra supports and services such as: special/social needs,
  **subsidy referrals**, registering for childcare programs etc." — so SNAP is also a subsidy and
  child-care-navigation door, not only an in-centre one.
- **How to apply:** parent, child-care program or community agency; forms at /referrals/;
  parent-specific form at /snap-contact-parent/.
- **URLs:** https://snrcwaterlooregion.ca/snap/ — LOADED-OK;
  https://snrcwaterlooregion.ca/referrals/ — LOADED-OK;
  https://snrcwaterlooregion.ca/snap-referral/ — modified 2026-08-20, TO LOAD;
  https://snrcwaterlooregion.ca/snap-contact-parent/ — TO LOAD;
  https://snrcwaterlooregion.ca/special-needs-subsidy-referral-request/ ("Subsidy Only Referral") — TO LOAD
- **Contact:** 519-514-7627 / snap@kwhab.ca
- **Confidence:** HIGH.
- **Already carried?** no.

### Infant and Child Development Program (ICDP) — Waterloo Region
- **What it is:** Home-visiting developmental support for babies and preschoolers with a
  suspected or confirmed delay who are NOT yet in licensed child care or kindergarten.
- **Who runs it:** KW Habilitation (charity), named as the delivery agent on the Region's own page.
- **Which municipality/municipalities:** all seven.
- **Catchment:** "children from birth to six years old who live in Waterloo Region and are not yet
  in licensed child care or kindergarten."
- **Disability hook:** "Caregivers are eligible for ICDP support if their child: Is 0–6 years old
  (birth to school entry); Lives in Waterloo Region; **Has a suspected or confirmed developmental
  delay, or is at risk of developmental delay**." → no diagnosis required, "at risk" qualifies.
- **Ages:** 0–6 (birth to school entry).
- **Cost / value:** not stated on the Region page; kwhab.ca not loaded by me. `04_provlocal_subB_children.md` covers ICDP cost.
- **How to apply:** "Referrals can be made by parents, caregivers or professionals using the
  online referral form" → https://kwhab.ca/icdp-referral/ ; email icdp@kwhab.ca.
- **URLs:** Region page LOADED-OK (200); https://kwhab.ca/ and https://kwhab.ca/icdp-referral/ — NOT LOADED BY ME (deliberate: settled in `04_provlocal_subB_children.md`)
- **Contact:** icdp@kwhab.ca (Region page).
- **Currency evidence:** TO ESTABLISH (Region page carries no date).
- **Confidence:** MEDIUM-HIGH pending kwhab.ca load.
- **Modality + provenance:** Region "Children with Special Needs" page.
- **Already carried?** `prog_icdp` exists as a bare provincial row with no Waterloo agent.
  ⚠ **DO NOT AUTHOR — `04_provlocal_subB_children.md` has already modelled Waterloo ICDP in full**,
  including the OAICD member-directory record and the PSL-vs-ICDP distinction. My block here is the
  CMSM-side corroboration (the Region names KW Habilitation as the delivery agent on its own
  Children with Special Needs page, with the eligibility criteria quoted verbatim) — **merge, do
  not duplicate.**

### Extend-A-Family Waterloo Region / KidsAbility / Waterloo Region Family Network — named by the Region
The Region's Children with Special Needs page lists three "Community Supports":
http://www.eafwr.on.ca/ , http://www.kidsability.ca/ , https://wrfn.info/ .
⚠ data/ already carries **Hamilton & District Extend-A-Family** (`loc_extend_a_family`) and
**Extend-A-Family Toronto** (`loc_extend_a_family_toronto`) — the Waterloo Region body is a
SEPARATE organisation and would be a NEW row, not a duplicate — confirmed at §6, and `02_211index.md` reaches the same conclusion independently from the 211 record.
WRFN and the SNRC's own list also name **Sunbeam Developmental Resource Centre** (https://www.sdrc.ca/)
and **Front Door** (https://www.frontdoormentalhealth.com). **RESOLVED at §6** — all five are already in `02_211index.md` / `04_provlocal.md`; cross-referenced, not duplicated. NOTE: data/ has 1 hit each
for "Sunbeam" but they are incidental substring matches, not the Waterloo body (Waterloo's Sunbeam entities are `loc_sdrc` and `loc_sunbeam_community` in `04_provlocal.md`).

---
## Hunt record
(in progress — see bottom of file at completion)

---
## 2. CHILD CARE FEE SUBSIDY — Region of Waterloo

### Region of Waterloo Child Care Subsidy — the special/social-need route
- **What it is:** The Region's fee subsidy for licensed child care, before/after-school programs
  and summer camps — and a child's special or social need is by itself an eligible REASON for
  needing child care, so a parent does not have to be working or in school.
- **Who runs it:** Region of Waterloo Children's Services (CMSM), regional tier.
- **Which municipality/municipalities:** all seven.
- **Catchment:** "You live in Waterloo Region."
- **Disability hook (VERBATIM, the four-part test):** "Your household may be eligible for Child
  Care Subsidy if you meet all four (4) of the following in the next six months (26 weeks):
  You have one or more children who are **0-12 years of age**, and you have a start date or need
  for child care; You live in Waterloo Region; You (and your spouse) have an eligible reason for
  needing child care from this list: Currently working (full-time or part-time); Currently working
  (self-employed); Attending school or a training program; **Your child has a special or social
  need**; **You are ill, experiencing stress or have a family circumstance and have a doctor or
  other professional recommending licensed child care**; and 4. Your household is financially
  eligible."
  → **TWO disability doors: the CHILD's special/social need, and the PARENT's own illness or
  disability.** Both are stand-alone eligible reasons. **Income test still applies to both** —
  "Financial support for special or social need placement is subject to financial eligibility"
  (referral PDF, p.1). No waiver, no auto-qualification, no extended income ceiling published.
- **ODSP/OW interaction:** receipt of OW, TCA or **ODSP** is itself a listed eligible reason for
  needing child care, AND it removes the Notice-of-Assessment requirement: "If you are receiving
  benefits through the Ontario Works (OW) program, including Temporary Care Assistance (TCA), or
  through Ontario Disability Support Program (ODSP), you may apply **without your most recent
  Income Tax Notice of Assessment (NOA)**." OW recipients can also skip the application entirely:
  "you can also connect with your Case Worker to complete a referral on your behalf. If you choose
  this option, **you do not need to submit an application**."
- **Ages:** 0–12. **No published extension past 12 for a child with special needs** — see the
  verified-absence note in the hunt record. What DOES exist instead is an indefinite-duration
  provision inside the band (below).
- **⚠ FORM-ONLY FACT (not on any web page) — the indefinite school-age referral.** The referral
  PDF asks: "Type of Care Supported by Referral Source (Select all that apply): ☐ Centre/Home
  Based Care (0-4 years) ☐ School Age (4-12 years) Summer Care" and then: "**For school-aged only,
  is the referral to support an indefinite need? ☐ Yes ☐ No – Reassessment in 12 months ☐ N/A
  (0-4 years)**". So a school-age special-needs referral can be written as INDEFINITE, escaping
  annual reassessment. This appears nowhere in the web prose.
- **⚠ SECOND FORM-ONLY FACT — the fee gotcha.** Parent Medical Form, p.1: "**Child Care Subsidy
  will not reimburse any fees charged for completing this form.**" A family can be billed by the
  professional who fills it in. Also on that form: "Start Date … Update Required/End Date …
  **(12 month maximum)**" — the parent-medical route is capped at 12 months; the child-special-need
  route is not.
- **Referral categories, form-only (referral PDF p.2):** Special Need — Expressive/Receptive
  Language · Cognitive Skills · Visual/Hearing Requirements · Gross/Fine Motor Skills · Speech
  Skills · Medical Need · Other. Social Need — Behaviour Management · Family Supports ·
  Stimulating Environment · Social Skills · Self-Help Skills · Other.
- **CWELCC interaction (verbatim):** "Financial support provided through Child Care Subsidy is not
  the same as the fee reductions provided by the Canada-Wide Early Learning and Child Care Plan
  (CWELCC). Fee reductions through CWELCC are automatically applied to all children age 0-6
  attending participating licensed child care. There is no need to apply for CWELCC." And:
  "In addition to reduced fees through the CWELCC program, families may also be eligible for
  further financial support through the Region of Waterloo's Child Care Subsidy program."
  → They STACK; CWELCC first (0–6, automatic), subsidy on top.
- **What it covers:** "licensed child care, **before or after school programs, and/or summer
  programs**." Summer camps must be on the Region's approved list (see below).
  Restriction: "Child Care Subsidy can only be issued for licensed child care programs that have a
  **Purchase of Service Agreement** with the Region of Waterloo."
- **How to apply:**
  1. Estimate with the calculator → https://webroa.regionofwaterloo.ca/childcare-subsidy-calulator
     (note the typo "calulator" is the REAL path)
  2. Create a Child Care Subsidy Account → https://webroa.regionofwaterloo.ca/childrensservices/en-ca/services
     ("As of July 23, 2024, all documents are required to go through your Child Care Subsidy Account.")
  3. Apply online, or **by phone at 519-575-4400**
  4. Upload documents **within 30 days** (max 4 MB, PDF/JPG only)
  5. Caseworker eligibility appointment. Processing "up to 10 business days".
  - Special/social-need referral: **for a child UNDER 4 → contact SNAP** (snrcwaterlooregion.ca/snap/
    or 519-514-7627). For a child 4+, "A child care referral can also be submitted by a community
    agency or health professional who is working with your family." Form returned by the REFERRING
    SOURCE to ccs@regionofwaterloo.ca or **fax 519-746-7382**.
  - You may apply up to **26 weeks (6 months)** before care starts, and **without a confirmed
    space** ("Your selection does not impact your eligibility").
- **Appeal:** "you can request an appeal through an **Internal Review** … This applies to the
  following: You apply and are determined to be ineligible; or Your subsidy payments have been
  changed or cancelled." Call 519-575-4400 or
  https://forms.regionofwaterloo.ca/External/Community-Services/Request-for-Review-of-Child-Care-Subsidy
- **URLs:**
  - https://www.regionofwaterloo.ca/programs-and-services/children-and-youth/child-care-and-early-learning/help-paying-for-child-care/ — LOADED-OK (200, 286 KB raw; the six "Steps" and the ten FAQs are in COLLAPSED ACCORDIONS — `collapse_9cfda598-…` / `collapse_9da3d64c-…` — and were recovered from raw HTML, exactly the measured hazard)
  - Child Care Referral Form (special/social need) PDF — **LOADED-OK, 200, 166,192 bytes, text extracted**
    https://www.regionofwaterloo.ca/media/vq3fhdws/child_care_subsidy_referral_to_child_care_subsidy_for_child_with_social_or_special_need_june2024.pdf
  - Parent Medical Form PDF — **LOADED-OK, 200, 184,306 bytes, text extracted**
    https://www.regionofwaterloo.ca/media/0fspccac/child_care_subsidy_parent_guradian_illness_disability_physical_limitation_form_june2024.pdf
  - Employment Verification Form /media/5h1kbsrx/…june2024.pdf ; Self-Employment Questionnaire
    /media/xtefrqli/self-employment-questionnaire.pdf ; Declaration of Family Composition
    /media/u22bay30/…june2024_.pdf — listed, not loaded (not disability-relevant)
  - Calculator https://webroa.regionofwaterloo.ca/childcare-subsidy-calulator — NOT LOADED
  - OneList https://regionofwaterloo.onehsn.com/ux_2_0/Landing/IndexMultiTenant — NOT LOADED
- **Contact:** Child Care Subsidy — **519-575-4400** (Mon–Fri 8:30 a.m.–4:30 p.m.),
  **ccs@regionofwaterloo.ca**, fax **519-746-7382**. Statutory contact on both forms:
  "Manager, Child Care Subsidy, **150 Main Street, Cambridge, Ontario N2J 4G6**, telephone
  (519) 575-4400 **ext 5518**". In person: Region of Waterloo **Welcome Spaces** (first floor),
  Cambridge, Kitchener and Waterloo.
  ⚠ NOTE a source defect worth flagging to the verifier: both PDFs print the Cambridge street
  address with the WATERLOO postal code (150 Main Street, Cambridge **N2J 4G6** — N2J 4G6 is the
  Region's 99 Regina St. S., Waterloo code; Cambridge Main Office is 150 Main St., **N1R 6P9**
  per the Region's own site footer). Carry the phone and email, not that address.
- **Currency evidence:** forms are all dated **june2024** in the filename and carry internal
  "Version: 5" / "Version: 7"; the account-migration date "As of July 23, 2024"; the 2026 summer
  camp lists are live and dated.
- **Confidence:** HIGH.
- **Already carried?** No Waterloo child care subsidy row. Analogue carried elsewhere:
  `prog_toronto_every_child_belongs`. NEW.

### Child Care Subsidy — Summer Camp approved list (2026), incl. the four townships
- **What it is:** The Region publishes, per municipality, which 2026 summer camps it will pay fee
  subsidy toward. It sits on a **`/workflow/` path that is NOT in the sitemap**.
- **Route:** register with the camp yourself, then "connect with your Child Care Subsidy
  Caseworker, so they can assess your subsidy eligibility and issue a **Confirmation of Fee
  Assistance letter** that can be provided to the camp." Withdrawal after the letter issues
  "will require four weeks notice. You will be required to pay your parent contribution (if
  applicable) for the withdraw notice period."
- **4-year-old rule:** "For camps that are offered for 4 year olds, the child must be entering
  Senior Kindergarten in September 2026 to be able to register for camp."
- **URLs (all LOADED-OK, 200):**
  - parent https://www.regionofwaterloo.ca/workflow/child-care-subsidy-summer-camp-resources-for-parents-and-caregivers/
  - .../cambridge-summer-camps/ · .../kitchener-summer-camps/ · .../waterloo-summer-camps/ ·
    .../region-of-waterloo-township-summer-camps/
- **Township page catchment (verbatim):** "Below is a list of organizations in **North Dumfries,
  Wellesley, Wilmot and Woolwich** offering summer camps in 2026 that qualify for fee assistance
  through the Child Care Subsidy Program." (e.g. RisingOaks Early Learning – St. Brigid, 50 Broom
  Street, Ayr; JK to Grade 2, born 2018-2021; CWELCC eligible: Yes)
- **Currency evidence:** "About the 2026 Summer Camps … Some summer camps open registration as
  early as **January 1, 2026**."
- **Confidence:** HIGH.

### ⚠ CROSS-MODALITY — City of Waterloo camp inclusion support CHANGED in September 2025
Found on the Region's `/workflow/waterloo-summer-camps/` page, which the 01_municipal siblings did
not load. **Verbatim:** "In previous years, inclusion support for City of Waterloo camps was
arranged through the **City of Kitchener**. **Beginning September 2025, the City of Waterloo is
arranging its own inclusion support.** Families must now register directly with the City of
Waterloo for inclusion support." / "City of Waterloo inclusion support workers can provide **up to
2 weeks of support**, based on availability, at any City of Waterloo camp (Fun Centres, Variety Day
Camp, and Summer Adventure Camp). **There is no additional cost** to access inclusion support." /
"Families must complete a City of Waterloo **Inclusion Membership Form** … available on our website
at https://www.waterloo.ca/inclusion. An active inclusion membership is required to register for
inclusion support."
Kitchener's equivalent, verbatim from the same source: "If you have a child with a **disability or
special needs**, City of Kitchener support staff will help make your camper's summer fun and safe.
You can register your child for **up to 2 weeks** of summer camp inclusion support each year,
subject to availability. There is no [additional charge]." Kitchener also runs dedicated
**"Inclusive Camp"** streams at **Williamsburg Community Centre — Explorers** and **Youth Sense**.
Cambridge lists a separate "- Inclusion" entry at each of six sites (Dickson Arena, Duncan McIntosh
Arena, Fountain Street Soccer Complex, Hespeler Arena, Preston Auditorium, WG Johnson).
→ **Hand to 01_municipal for merge.** The Sept-2025 Kitchener→Waterloo handover is NOT in
`01_municipal.md`, `01_municipal_sub_kw.md` or `01_municipal_sub_cambridge.md` (grepped
"September 2025" / "arranging its own" — 0 relevant hits).

---
## 3. EarlyON Child and Family Centres — Waterloo Region

### EarlyON Child and Family Centres — Waterloo Region (YMCA of Three Rivers as lead)
- **What it is:** Free drop-in early-years centres, 0–6, with a disability-relevant clinical layer
  bolted on top (see On-Site Services below).
- **Who runs it:** "**The YMCA of Three Rivers leads the delivery of EarlyONs in Waterloo Region.
  Anishnabeg Outreach operates the Indigenous-led Child and Family Centre.**" Region of Waterloo
  is the CMSM funder.
- **Ages:** "children from birth to age six, as well as the adults who care for them."
- **Cost:** "free drop-in programs".
- **The ELEVEN Waterloo sites, with township coverage (from earlyyearsinfo.ca/waterloo/locations/,
  LOADED-OK):**
  | Site | Address | Municipality |
  |---|---|---|
  | EarlyON \| Cedar Creek | 55 Hilltop Drive, **Ayr** | **North Dumfries** |
  | EarlyON \| Oak Creek | 80 Tartan Ave., Kitchener | Kitchener |
  | EarlyON \| Riverside | 250 William St., **Elmira** | **Woolwich** |
  | EarlyON \| Roger Street | 161 Roger St., Waterloo | Waterloo |
  | EarlyON \| St. Boniface | 225 Starlight Avenue, **Breslau** | **Woolwich** |
  | EarlyON \| Water Street | 73 Water St. N., Unit 105, Cambridge | Cambridge |
  | EarlyON at Baden Public School | 155 Livingston Blvd., **Baden** | **Wilmot** |
  | EarlyON at the Stork Family YMCA | 500 Fischer-Hallman Rd N., Waterloo | Waterloo |
  | EarlyON at Victoria Hills Community Centre | 10 Chopin Dr., Kitchener | Kitchener |
  | EarlyON at Wellesley Recreation Complex | 1401 Queens Bush Road, **Wellesley** | **Wellesley** |
  | Indigenous-Led EarlyON at Anishnabeg Outreach's Centre for Healing | 236 Woodhaven Road, Kitchener | Kitchener |
  → **ALL FOUR TOWNSHIPS have a site.** Woolwich has two (Elmira and Breslau).
  ⚠ The same site's location filter also lists **Stratford / Huron-Perth** sites (Anne Hathaway PS,
  SERC, Stratford YMCA, Huron-Perth CAS, The Local Community Food Centre, Upper Queen's Park,
  Wildwood CA) — those are OUT of Waterloo Region. The YMCA of Three Rivers runs both; do not merge.
- **URLs:** https://www.regionofwaterloo.ca/programs-and-services/children-and-youth/earlyon-child-and-family-centres/ — LOADED-OK ·
  https://earlyyearsinfo.ca/ — LOADED-OK · https://earlyyearsinfo.ca/waterloo/locations/ — LOADED-OK ·
  https://earlyyearsinfo.ca/waterloo/on-site-services/ — LOADED-OK ·
  http://aocan.org/about-family-centre.html — NOT LOADED
- **Contact:** EarlyON 519-741-8585 ext. **3001**, earlyyearsinfo@ymcathreerivers.org
- **Currency evidence:** wp-json `modified` — `/waterloo/on-site-services/` **2026-08-18**,
  `/waterloo/earlyon-programs/` 2026-08-17; the locations page lists live drop-ins dated
  **August 22/24, 2026** and September 16/18/21/22, 2026.
- **Confidence:** HIGH.
- **Already carried?** "YMCA of Three Rivers" 0 hits, "Anishnabeg" 0 hits. NEW.

### ⭐ EarlyON On-Site Services — the disability layer inside EarlyON (BEST FIND)
A single page carries seven named clinical/navigation partners who hold appointments INSIDE
EarlyON centres. This is where a family with a young child and a developmental concern is
actually met, and none of it is visible from the Region's EarlyON page.
- **KidsAbility Intake Appointments** — *"KidsAbility is a **SmartStart Hub for Waterloo Region**
  and provides a range of therapy services to children and youth aged **birth to 18 (or until age
  21 if attending a publicly funded school in our area)**."* 45-minute developmental-screening
  intake with a KidsAbility **Intake Social Worker**, on site at EarlyON. Explicit caveat: *"this
  is not a therapy assessment."* Booking: https://form.jotform.com/241414779863265
  → **This is the SmartStart Hub designation for Waterloo Region, and the 21-if-in-school age
  extension — both high-value and both carried for other areas (`prog_hamilton_smartstart_hub`,
  `loc_ctn_simcoe_york`) but NOT for Waterloo.**
- **Special Needs Resourcing (SNR) drop-in** — *"Drop in to an EarlyON Centre and spend time
  talking with **Early Learning Resource Consultants from Special Needs Resourcing (SNR)**! …
  They will have a resource table, and will be available to answer your questions regarding child
  development."*
  → **ANSWERS THE TASK'S QUESTION: SNR reaches EarlyON, but as an informal drop-in presence, NOT
  as the SNAP-referred tiered service — the SNAP service is scoped to LICENSED CHILD CARE only.**
- **Monarch House Screening Clinics** — *"Board-Certified Behaviour Analysts® and speech-language
  pathologists will meet with you and your child for 15-30 minutes … Monarch House offers
  developmental screening clinics – **free of charge**. They will use screening tools such as the
  **LookSee checklist**."* Booking https://form.jotform.com/233463135240245 · monarchhouse.ca
  ⚠ Monarch House is a PRIVATE (CBI Health) clinic — but this specific clinic is free and hosted
  by the CMSM-funded EarlyON, so it is a program candidate even though the operator is private.
- **Waterloo Region Family Network — Family Resource Coach** — *"This service focuses on
  supporting **all families impacted by special needs; with or without a diagnosis**. Waterloo
  Region Family Network supports families in making connections and navigating community resources
  in Waterloo Region."* 30-minute appointments, must be booked and attended by a family member.
  https://wrfn.info/Family-Resource-Coach-Team.htm · booking https://form.jotform.com/253524092324250
- **Quick Response Counselling (Woolwich Counselling Centre)** — *"children and youth **up to the
  age of 18**, and/or their families, a brief consultation and counselling session … offered
  through a partnership with **Camino Wellbeing + Mental Health**."* Youth 12+ may attend alone;
  16+ may enter EarlyON without an adult. https://woolwichcounselling.org/
- **Public Health Neighbourhood Nurses** — *"Services are **free, and a health card is not
  needed**" … "**Childhood development** – Nurses can help you identify development concerns for
  your child."* phnnt@regionofwaterloo.ca · 519-575-4400 ext. 5897
- **Early Years and Child Care (EYCC) Navigators** — see own block below.
- **Breastfeeding Buddies**, **smallTalk**, **Kinder Cookers**, **Family Resource Coach** also listed.
- **URL:** https://earlyyearsinfo.ca/waterloo/on-site-services/ — LOADED-OK (200, 88,459 bytes;
  `modified` 2026-08-18)
- **Confidence:** HIGH.
- **Already carried?** KidsAbility **0** · WRFN **0** · Woolwich Counselling **0** · Camino **0** ·
  RisingOaks **0**. Monarch House → **1 hit, `loc_monarch_house_oakville` only** (a private autism
  clinic in Oakville) — the org is carried, this free Waterloo EarlyON screening clinic is not.
  All NEW.

### Early Years and Child Care (EYCC) Navigators — YMCA of Three Rivers
- **What it is:** Region-funded navigators who help a family find child care, apply on OneList and
  apply for subsidy — and who explicitly connect families to special-needs resources.
- **Who runs it:** YMCA of Three Rivers, funded by the Region of Waterloo.
- **Catchment:** Waterloo Region. "We can meet your family in person (in your neighbourhood or at
  a community site), over the phone or online. **Language support is available.**"
- **Disability hook:** "EYCC Navigators can help you by: … **Connecting with other services like
  special needs resources**, EarlyON Child and Family Centres, and Public Health." (Note: the
  role's stated equity target is "Black, Indigenous, 2SLGBTQIA+, and other equity deserving
  populations" — disability is not in the target list, so this is a ROUTING body with a special-
  needs referral function rather than a disability-specific programme. Flag for the scope critic.)
- **Ages:** "EYCC Navigators support families with children **under 6 years of age**."
- **Cost:** free.
- **How to apply:** request form (https://share.teamforms.app/form/Nzc3MzJi… or
  https://form.jotform.com/251823743286260), phone **519-741-8585 ext. 3008**,
  **elccnavigator@ymcathreerivers.org** (older pages still show `elccnavigator@ytr.ymca.ca` — the
  ymca.ca form is the STALE one; both are printed on live Region pages)
- **URLs:** https://earlyyearsinfo.ca/waterloo/early-years-and-child-care-eyccn-navigators/ —
  LOADED-OK (`modified` **2026-08-14**) · https://www.ymcathreerivers.ca/community-programs/elcc-navigators — NOT LOADED
- **Currency evidence:** the page lists free virtual "OneList 101" sessions dated **September 29th,
  October 28th, November 26th** with live registration links.
- **Confidence:** HIGH.
- **Already carried?** No. NEW.

---
## 4. HOME CHILD CARE, and the answers to the two scope questions the task asked

### ⭐ DOES SNR COVER HOME CHILD CARE? — YES. Three independent sources, one of them policy-only.
1. **Parent Guide to Licensed Quality Child Care in Waterloo Region (PDF, p.~4)** carries a
   comparison table across *Licensed centre-based / Licensed home-based / Unlicensed home-based*:
   > "Fee subsidy available — **Yes Yes No**" · "**Special needs resources available — Yes Yes No**"
   → The Region tells families, in print, that special-needs resourcing IS available in licensed
   HOME child care and is NOT available in unlicensed care.
2. **Access and Inclusion Plan (Dec 2023, PDF p.23), action 16 — POLICY-ONLY, on no web page:**
   > "In 2023, **two additional resource consultants began supporting children with special needs
   > in all licensed home child care agencies as part of a one year pilot**. Given the unique
   > arrangements within licensed home child care, including variable hours, ages of care and
   > locations, this pilot represents an opportunity to better address the unique needs of children
   > in those settings. In addition, all licensed home child care agencies have been given funding
   > to support a one-year pilot to implement **a unique model of enhanced staffing** … Both pilots
   > will have ongoing evaluation and **long term feasibility will be evaluated in 2024**."
   ⚠ **UNSETTLED: this was a ONE-YEAR PILOT reviewed in 2024 and the outcome is not published.**
   Phase 2 of the plan, promised in the same document, is not on the site. Do not assert the two
   extra home-child-care consultants are still funded.
3. **SNAP's own scope** covers "licensed childcare programs" without excluding home care.

### ⭐ SNAP'S PUBLISHED EXCLUSION — school-board-operated programs (PDF-only fact)
Parent Guide, "Special needs supports" (p.10), verbatim:
> "If you have concerns about your child's development, call the Special Needs Access Point (SNAP)
> at **519-514-SNAP**, visit the Special Needs Access Point website, or email: **snap@kwhab.ca**.
> SNAP is a single point of access for referrals to services and supports for children **0-12 years
> of age** who are attending or planning to attend licensed child care program or Before or After
> School Program within Waterloo Region (**except School Board operated programs**). The SNAP
> Resource Coordinator will contact you to discuss your concerns and explain what supports are
> available to help your child."
→ **A child in a WRDSB/WCDSB-run extended-day program is OUTSIDE SNAP.** This exclusion is on NO
web page — only in this PDF. It is exactly the kind of fact that makes an answer wrong.
The Guide gives the board route instead: WCDSB Extended Day, extended.day@wcdsb.ca, 519-578-3660.
- **URL:** https://www.regionofwaterloo.ca/media/2t1jnvoe/138799-design-update-for-parent-guide-to-accessing-licensed-child-care_accessibility.pdf — **LOADED-OK** (200, 580,816 bytes, 12 pages, text extracted). Parent page https://www.regionofwaterloo.ca/…/parent-guide-to-licensed-quality-child-care-in-waterloo-region/ — LOADED-OK. Also published in Arabic, French, Hindi, Ojibwe, Rohingya, Spanish, Ukrainian and Urdu (separate URLs, not loaded).

### Region of Waterloo Home Child Care (directly operated licensed home child care agency)
- **What it is:** The Region itself is licensed by the Ministry of Education as a home child care
  agency — not a regulator of one. "Over 350 caregivers contract with us to provide quality care to
  more than 1,000 children in Waterloo Region."
- **Who runs it:** Region of Waterloo Children's Services, regional tier, directly operated.
- **Ages:** "children from birth to age 12."
- **Disability hook:** indirect — it is the setting the two special-needs resource consultants were
  placed into (AIP action 16), and the Parent Guide's table says special-needs resources are
  available in licensed home care. On its own page the hook is only "Our program is available to
  **all families, even if you need help to pay for it**."
- **Cost / value (published base fees, and the CWELCC effect):** H1 before-and-after-school —
  preschool age $12.29, school age $26.00 → **$28.00 effective April 1, 2025**. H2 (0–10 hours) —
  infant (3–18 mo) $25.99 → **$22.00**, toddler (18–30 mo) $23.15 → **$22.00**, preschool
  (30–72 mo) $22.21 → **$22.00**, school age $45.00 → **$47.00 effective April 1, 2025**.
  Note the shape: CWELCC pushed the UNDER-SIX rates DOWN to a flat $22/day and the SCHOOL-AGE rates
  went UP — a school-age child with a disability in before/after care is on the rising side of that.
  "Any fees for insufficient funds are considered non-base fees and are **not** eligible for a
  reduction under the Canada Wide Early Learning and Child Care Agreement."
- **How to apply:** OneList. "Home Child Care differs from centre care in the sense that we do not
  have the same waitlist process. We will let you know what spaces are available in your area closer
  to the time that you require care."
- **URL:** https://www.regionofwaterloo.ca/programs-and-services/children-and-youth/child-care-and-early-learning/find-child-care/home-child-care/ — LOADED-OK (200)
- **Currency evidence:** rate table carries three dated columns, latest "Effective April 1, 2025".
- **Confidence:** HIGH on facts; MEDIUM on whether it belongs in Layer 1 (the disability hook is
  a setting-level provision, not an eligibility rule). **Flag to the scope critic.**
- **Already carried?** No.

### The SNR service-model evaluation — a dated outcome measurement (AIP action 15, PDF-only)
> "A **tiered service model was introduced in 2019** … Findings from the evaluation found that
> educators consistently reported that after making a referral to the Special Needs Resourcing team
> they felt supported. **More than 80% of educators reported that the tiered system addresses their
> concerns** … The evaluation did identify several areas for improvement including: increased
> clarity of roles in the system; **the referral form completion process**; and **coordination of
> services between tiers**. Next steps and recommended changes will be included in Phase 2."
- **URL:** https://www.regionofwaterloo.ca/media/54vgnmp5/access-and-inclusion-plan-final-access_dec2023.pdf — **LOADED-OK** (200, 3,469,630 bytes, 26 pages, text extracted)
- Use: this is the currency + credibility anchor for SNRC, and it also names the known weak point
  (the referral form) that a family may hit.

---
## 5. PUBLIC HEALTH — the local delivery agents

### Healthy Babies Healthy Children (HBHC) — Region of Waterloo Public Health
- **What it is:** The provincial home-visiting programme, delivered here directly by Region of
  Waterloo Public Health — a public health nurse plus a family visitor visit eligible families at
  home.
- **Who runs it:** Region of Waterloo Public Health (regional tier, direct delivery — NOT contracted out).
- **Which municipality/municipalities:** all seven.
- **Catchment:** Waterloo Region (the health unit's boundary is coterminous with the Region).
- **Disability hook (as published):** the visit content includes "**Your child's development and
  growth**" and "Services available to you and your child in the community". ⚠ The page does NOT
  publish a screening/eligibility rule — it says only "**eligible families**" without defining
  eligibility. Treat the disability hook as DEVELOPMENTAL-SCREENING-adjacent, not disability-specific.
- **Ages:** "a free program for **pregnant people and families with young children up to age six**."
- **Cost:** "**free**" — stated verbatim.
- **How to apply:** self-refer or professional refer — "Fill out our online referral form or, Call
  519-575-4400 and ask for a referral to the program."
  Referral form: **https://ocean.cognisantmd.com/eRequest/e8962a32-d6ea-4e3a-9d7b-5bebfee68ea0**
  (a CognisantMD Ocean eRequest — the same pattern as an EMR referral; a family CAN use it)
- **URLs:** https://www.regionofwaterloo.ca/programs-and-services/public-health/pregnancy-parenting-and-child-health/parenting-programs-and-supports/ — LOADED-OK (200) ·
  parent https://www.regionofwaterloo.ca/programs-and-services/public-health/pregnancy-parenting-and-child-health/ — LOADED-OK
- **Contact:** 519-575-4400.
- **Currency evidence:** WEAK — no date on the page. The live Ocean referral endpoint is the best
  currency signal. **Flag for the verifier.**
- **Confidence:** HIGH on delivery agent and route; MEDIUM on currency; MEDIUM on scope-fit.
- **Modality + provenance:** Region Public Health nav enumeration.
- **Already carried?** "Healthy Babies" → 0 Waterloo hits; the only local analogue carried is
  `prog_smdhu_hbhc` (Simcoe Muskoka). **NEW, and it is the same row shape as the Simcoe one.**
  Not covered by any sibling file (grepped 01_municipal, 02_211index, 04_provlocal,
  04_provlocal_subB_children — **0 hits each**).

### The 18-month developmental checklist — Region of Waterloo Public Health
- **What it is:** The 18-month enhanced well-baby developmental check, with Public Health mailing
  or phone-administering the checklist.
- **Disability hook (verbatim):** "When your child turns 18 months old, book an appointment with a
  health care provider to check your child's development … you can complete an 18-month
  developmental checklist. **Call Public Health at 519-575-4400 to have the checklist mailed to you
  or to complete it over the phone with a public health nurse.**" And: "If you have questions or
  concerns about your child's development **at any age**, speak to your health care provider or call
  Public Health at 519-575-4400 to speak with a nurse. **Don't wait and see if they will 'catch up'
  to other children their age.**"
- **Tools named:** the **Looksee Checklist** (lookseechecklist.com) and Nutri-eSTEP.
- **URL:** https://www.regionofwaterloo.ca/programs-and-services/public-health/pregnancy-parenting-and-child-health/child-growth-development-parenting/ — LOADED-OK (200)
- **Confidence:** HIGH on the facts. LOW-MEDIUM on whether it is a Layer 1 row vs routing knowledge —
  it is a universal service with a developmental-concern door. **Flag to the scope critic** (the
  brief's rule: "a universal service is not an absence", and a phone number a worried parent can
  call at any age is arguably worth carrying).
- **Already carried?** No.

### Public Health Neighbourhood Nurses — Region of Waterloo Public Health
- **What it is:** Outreach nurses who meet people where they are, including at EarlyON centres.
- **Disability hook:** "**Childhood development** – Nurses can help you identify development
  concerns for your child. They can connect you with community organizations for support."
- **Cost:** "Services are **free, and a health card is not needed**."
- **Contact:** **phnnt@regionofwaterloo.ca**, **519-575-4400 ext. 5897**
- **URLs:** described in full on https://earlyyearsinfo.ca/waterloo/on-site-services/ — LOADED-OK.
  The Region link printed there is the OLD-CMS form
  `https://www.regionofwaterloo.ca/en/health-and-wellness/neighbourhood-health-programs.aspx` —
  **NOT LOADED; likely a stale pre-relaunch `.aspx` path.** Flag for the verifier.
- **Confidence:** MEDIUM-HIGH (single source, but a first-party partner page dated 2026-08-18).
- **Already carried?** No.

### Infant Hearing / Blind-Low Vision / Preschool Speech and Language — NOT MINE, already found
Deliberately not duplicated. `04_provlocal_subB_children.md` settled these for Waterloo Region:
PSL lead agency = **KidsAbility** (intake 519-886-8886 ext. 1214); **IHP and BLV referrals go to
ErinoakKids first** (1-877-374-6625 press 1) while KidsAbility delivers locally — and it raises a
catchment EDIT on `loc_erinoakkids`. The Region's own children's-services pages name **none** of
these three programmes anywhere — a real gap in the CMSM/Public Health surface, recorded as a
disposition below, not as a finding of absence in the landscape.

---
## 6. THE REGION'S NAMED COMMUNITY PARTNERS — cross-reference, NOT duplicated
The Region's "Children with Special Needs" page names exactly three community supports:
**Extend-A-Family Waterloo Region** (http://www.eafwr.on.ca/ → resolves to https://www.eafwr.on.ca/,
**LOADED-OK 200**, 406,847 bytes), **KidsAbility** (http://www.kidsability.ca/ — covered elsewhere)
and **Waterloo Region Family Network** (https://wrfn.info/ — **403 Cloudflare, see hunt record**).
The SNRC's own family-resources page adds **Sunbeam Developmental Resource Centre** (sdrc.ca) and
**Front Door** (frontdoormentalhealth.com, child and youth mental health access).
All five are already in sibling files (`02_211index.md`, `04_provlocal.md`) with 211 records,
addresses and phone numbers. **I am not authoring duplicate blocks.** What I add is the
provenance fact that matters for a row's weight: **the CMSM itself points families at these five
from its own special-needs page**, which is a first-party endorsement of catchment and relevance.
For my silo specifically, EAFWR's own nav (read from the live page) shows the children/youth side:
*Summer Program · SEEDS (Supported Extended Experiences and Discoveries) · Teen Hangout Group ·
WALES Group · Weekend Social Club · KW Apartment Respite · TIFS (Trying It On for Size) ·
FamilyHome · Passport · Special Services at Home*, phone **(519) 741-0190**.

### Anishnabeg Outreach — Indigenous-led Child and Family Centre
- **What it is:** The Indigenous-led EarlyON, operated by Anishnabeg Outreach at its Centre for
  Healing, 236 Woodhaven Road, Kitchener.
- **Who runs it:** Anishnabeg Outreach (Indigenous organisation), named by the Region as the
  operator: "Anishnabeg Outreach operates the Indigenous-led Child and Family Centre."
- **URLs:** https://aocan.org/about-family-centre.html — **LOADED-OK (200, 79,735 bytes)** ·
  https://earlyyearsinfo.ca/locations/indigenous-led-earlyon-at-anishnabeg-outreachs-centre-for-healing/ — listed, not loaded
- **Confidence:** MEDIUM — existence and operator role are HIGH (two first-party sources), but I did
  not read a disability-specific eligibility line, so the disability hook is inherited from EarlyON
  rather than stated. **Flag for the scope critic.**
- **Already carried?** "Anishnabeg" → 0 hits. NEW.

---
## 7. UNSETTLED — hand these to the verifier
1. **⚠ SNR's cost to the family is never stated in words anywhere I looked** — not on
   snrcwaterlooregion.ca (10 pages), not in either brochure PDF, not on the Region's page. The
   funding line ("Funding for the SNR Collaborative is provided by the Region of Waterloo and the
   Province of Ontario") and the service model (consultation delivered INTO the child care program,
   not sold to the parent) make free-to-family near-certain, but **I could not quote it**. One phone
   call to 519-514-7627 settles it. Do NOT ship the word "free" on my evidence alone.
2. **No published age extension past 12 for a child with special needs.** See the verified-absence
   entry in the hunt record for the grain and method. What exists instead is the PDF-only
   indefinite-duration school-age referral (4–12).
3. **The home-child-care special-needs pilot (2 extra resource consultants) was a ONE-YEAR 2023
   pilot** with feasibility "evaluated in 2024" and **no published outcome**. Phase 2 of the Access
   and Inclusion Plan is promised in the document and is not on the site. Currently unresolvable
   from the web.
4. **`https://wrfn.info/` is behind a Cloudflare interstitial** for both plain curl and
   `r.jina.ai`. Sibling `02_211index.md` has WRFN via the 211 record; a browser client would settle
   the first-party side.
5. **Correction to a note I made earlier in this same file** (recording it rather than silently
   editing, per the both-sides rule): I flagged the Region link on the EarlyON on-site-services page,
   `regionofwaterloo.ca/en/health-and-wellness/neighbourhood-health-programs.aspx`, as a likely stale
   pre-relaunch path. **That is wrong.** Loaded with `-L` it **301s to a live current page**,
   `https://www.regionofwaterloo.ca/programs-and-services/public-health/public-health-neighbourhood-programs/`
   (200), whose bus schedule runs to **October 1st** of the current season. The `.aspx` link is a
   working legacy redirect, not a dead one. (Measured instance of the brief's "a 301's body is the
   redirect page — always `curl -L`" rule catching my own inference.)
6. **A source defect in the Region's own subsidy forms:** both PDFs print "150 Main Street,
   Cambridge, Ontario **N2J 4G6**". N2J 4G6 is the WATERLOO office postal code (99 Regina St. S.);
   the Region's site footer gives Cambridge Main Office as 150 Main St., **N1R 6P9**. Carry phone
   and email, not that address.
7. **Scope calls I am NOT making** — hand to the critic: Region of Waterloo Home Child Care (setting
   with a special-needs provision, not a disability eligibility rule); the 18-month developmental
   checklist (universal with a concern door); EYCC Navigators (routing body, equity-targeted, with a
   special-needs referral function); Anishnabeg Outreach EarlyON (hook inherited, not stated).

---
## 8. HUNT RECORD

**Modality:** 03_cmsm sub-agent B — Region of Waterloo Children's Services silo.
**Model:** Opus (named explicitly by parent). **Sub-agents spawned: NONE** (forbidden by my task).
**Approximate tool calls: 38.** **Ran roughly 50 minutes.**
**WebSearch calls used: 0 of my 25 cap. → I did NOT run out of search.** Every entity was reached
by direct URL probing, nav-href enumeration out of raw HTML, `wp-json` page inventories, sitemap
reads and PDF extraction. Stated explicitly because a zero-search sweep must be distinguishable
from a starved one: **I ran out of search — NO. I did not run out of search, and I did not use any.**

### Method notes worth reusing
- **`wp-json/wp/v2/pages?per_page=100&_fields=link,title,modified` beat every other route on the two
  WordPress sites.** It returned SNRC's complete 46-page inventory and earlyyearsinfo.ca's 19-page
  inventory *with `modified` timestamps*, giving both a full enumeration AND per-page currency
  evidence in one call each, with zero WebSearch spend. It also surfaced pages that are not linked
  from any nav: `/crisis-spaces/`, `/tier-2-request/`, `/special-needs-subsidy-referral-request/`,
  `/therapeutic-recreation-tr-leisure-group-referral/`, `/snap-contact-parent/`, `/eyipc/`.
- **The accordion hazard fired exactly as the brief predicted.** The subsidy page's six application
  Steps and ten FAQs are inside `collapse_9cfda598-…` / `collapse_9da3d64c-…` containers. Extracting
  from `<main>` in the RAW HTML recovered all of it; the whole eligibility test, the ODSP provisions,
  the SNAP-for-under-4 rule and the appeal route are in there.
- **`/workflow/*` is real and is NOT in the sitemap.** Four summer-camp pages hang off it, and one of
  them carried the single best cross-modality find (the Sept-2025 Waterloo/Kitchener inclusion
  handover). Reached only because the task named the parent path.
- **Three of my highest-value facts exist ONLY in PDFs:** the indefinite school-age subsidy referral
  and the referring-professional fee warning (subsidy forms); SNAP's school-board exclusion and the
  licensed-home-care special-needs table (Parent Guide); the home-child-care resource-consultant
  pilot and the SNR model evaluation (Access and Inclusion Plan). None of the three is on any web page.

### Every URL probed, with result
**Region of Waterloo — LOADED-OK (200):**
`/programs-and-services/children-and-youth/child-care-and-early-learning/planning-access-and-inclusion/` (251,330 B raw) ·
`/programs-and-services/public-health/pregnancy-parenting-and-child-health/children-with-special-needs/` ·
`/programs-and-services/children-and-youth/child-care-and-early-learning/help-paying-for-child-care/` (286,865 B raw) ·
`/programs-and-services/children-and-youth/earlyon-child-and-family-centres/` ·
`/programs-and-services/children-and-youth/child-care-and-early-learning/` ·
`/programs-and-services/children-and-youth/child-care-and-early-learning/find-child-care/home-child-care/` ·
`/programs-and-services/children-and-youth/child-care-and-early-learning/find-child-care/parent-guide-to-licensed-quality-child-care-in-waterloo-region/` ·
`/programs-and-services/public-health/pregnancy-parenting-and-child-health/` ·
`/programs-and-services/public-health/pregnancy-parenting-and-child-health/child-growth-development-parenting/` ·
`/programs-and-services/public-health/pregnancy-parenting-and-child-health/parenting-programs-and-supports/` ·
`/programs-and-services/public-health/pregnancy-parenting-and-child-health/now-your-baby-is-here/` ·
`/workflow/child-care-subsidy-summer-camp-resources-for-parents-and-caregivers/` + its four children
(`cambridge-`, `kitchener-`, `waterloo-`, `region-of-waterloo-township-summer-camps`) ·
`/en/health-and-wellness/neighbourhood-health-programs.aspx` → **301 → 200** at
`/programs-and-services/public-health/public-health-neighbourhood-programs/`

**Region of Waterloo PDFs — LOADED-OK + text extracted with `pypdf`:**
`/media/vq3fhdws/child_care_subsidy_referral_to_child_care_subsidy_for_child_with_social_or_special_need_june2024.pdf` (166,192 B, 2 pp, "Version: 7") ·
`/media/0fspccac/child_care_subsidy_parent_guradian_illness_disability_physical_limitation_form_june2024.pdf` (184,306 B, 2 pp, "Version: 5" — note the Region's own filename typo `guradian`) ·
`/media/54vgnmp5/access-and-inclusion-plan-final-access_dec2023.pdf` (3,469,630 B, 26 pp) ·
`/media/2t1jnvoe/138799-design-update-for-parent-guide-to-accessing-licensed-child-care_accessibility.pdf` (580,816 B, 12 pp)

**SNRC (snrcwaterlooregion.ca) — LOADED-OK (200), 10 pages + inventory:**
`/` · `/about/` · `/contact/` · `/snap/` · `/referrals/` · `/supports-available/` ·
`/what-are-tiered-services/` · `/kidsability/` · `/kw-habilitation/` · `/resources-for-parents/` ·
`/sitemap_index.xml` (200) · `/wp-json/wp/v2/pages?per_page=100` (200, 46 pages with `modified` dates)
Brochure PDFs LOADED-OK + extracted: `/wp-content/uploads/2021/08/ELCCFR-RESOURCE-CONSULTATION.pdf`
(2,866,429 B) and `/wp-content/uploads/2026/06/Updated-SPOT-Brochure-1.pdf` (3,705,272 B).

**EarlyON (earlyyearsinfo.ca) — LOADED-OK (200):** `/` · `/waterloo/locations/` ·
`/waterloo/on-site-services/` (88,459 B) · `/waterloo/early-years-and-child-care-eyccn-navigators/` ·
`/wp-json/wp/v2/pages?per_page=100` (19 pages with `modified` dates)

**Other — LOADED-OK (200):** `https://www.eafwr.on.ca/` (406,847 B) ·
`https://aocan.org/about-family-centre.html` (79,735 B) · `https://www.kidsability.ca/` (72,384 B) ·
`https://www.kidsability.ca/sitemap.xml` (15,848 B)

**EMPTY / 404 / BLOCKED — recorded, none silently dropped:**
- `https://www.kidsability.ca/spot` → **404** (a 299,268-byte 404 page — a textbook "big body, wrong
  status" case; the link is printed on SNRC's own /about/ page, so **SNRC links to a dead KidsAbility
  URL**. Worth passing to whoever owns KidsAbility.)
- `https://wrfn.info/` → **403 Cloudflare interstitial** ("Just a moment… Enable JavaScript and
  cookies to continue"). **Circumvention attempted and FAILED:** `https://r.jina.ai/https://wrfn.info/`
  also returned **403** with the same challenge body. Two independent clients, same origin block →
  recorded as **the host challenging datacentre egress**, NOT as a dead site. A browser client is
  the next step. (Also: the 403 body is 3,208 B of real HTML — had I checked status only, or body
  size only, I would have mis-read it. Checked the body.)
- `https://snrcwaterlooregion.ca/eyipc/` → 200 but **password-protected**: "This content is
  password-protected." Professional-facing, not family-facing. No family content lost.
- `https://snrcwaterlooregion.ca/crisis-spaces/`, `/special-needs-subsidy-referral-request/`
  ("Subsidy Only Referral"), `/therapeutic-recreation-tr-leisure-group-referral/` → 200 but the
  bodies are **title + a `forms.com/f/seamless.js` embed only**. Content is inside a third-party
  form widget, i.e. **JS-only**. Titles alone establish that (a) SNRC brokers **crisis child-care
  spaces**, (b) there is a **subsidy-only** referral path through SNAP, and (c) KidsAbility runs a
  **Therapeutic Recreation leisure group** referable through SNRC. **All three are LEADS, not finds —
  I have a name and no eligibility, age, cost or catchment for any of them.** Highest-value
  unfinished business in my scope.

**NOT LOADED (listed, deliberately left to another modality or low value):**
`webroa.regionofwaterloo.ca/childcare-subsidy-calulator` · `webroa.regionofwaterloo.ca/childrensservices/en-ca/services` ·
`regionofwaterloo.onehsn.com/...` (OneList) · `forms.regionofwaterloo.ca/.../Request-for-Review-of-Child-Care-Subsidy` ·
`kwhab.ca` and `kwhab.ca/icdp-referral/` (ICDP is fully covered in `04_provlocal_subB_children.md`) ·
`ymcathreerivers.ca/community-programs/elcc-navigators` · `monarchhouse.ca/services` ·
`woolwichcounselling.org` · `sdrc.ca` · `frontdoormentalhealth.com` · the eight translated Parent
Guide pages · the three employment/self-employment/custody subsidy forms (not disability-relevant).

### VERIFIED ABSENCES (grain + method + source, per the brief's bar)

**1. There is NO published child-care fee subsidy age extension past 12 for a child with special needs.**
- **GRAIN:** the Region of Waterloo Child Care Subsidy programme, region-wide, all seven
  municipalities. This is the correct grain — subsidy is a single CMSM programme, not a per-town one.
- **METHOD:** (a) read the full eligibility test in the raw HTML of the accordion on the subsidy
  page — it states "0-12 years of age" with no exception clause; (b) read the FULL TEXT of the
  application form that a special-needs referral goes on — its only age boxes are "Centre/Home Based
  Care (0-4 years)" and "School Age (4-12 years) Summer Care", again with no exception;
  (c) read the Parent Guide PDF cover-to-cover — SNAP is stated as "0-12"; (d) `grep -inE
  "13 years|age 13|over 12|beyond 12|older than 12|up to 18|until 18"` across every extracted text I
  hold from this sweep — **zero hits**. Four independent artifacts, two of them the operative forms.
- **SOURCE:** the subsidy page, the referral form PDF, the Parent Guide PDF, the SNRC site footer.
- **⚠ NOT an absence of help.** The brief's rule applies: what the Region publishes INSTEAD is the
  indefinite-duration school-age referral (no annual reassessment), which is a different and
  genuinely valuable provision. A family asking "does it go past 12?" should be told "no, and here
  is the thing that does exist" — not "no".
- **Confidence: HIGH.** This is stronger than a fetch-only absence because it rests on the
  application form, not on a service page.

**2. The Region's Children's Services and Public Health pages name NO local delivery agent for
Preschool Speech and Language, the Infant Hearing Program or Blind-Low Vision.**
- **GRAIN:** the Region of Waterloo's own web surface only — NOT the landscape.
- **METHOD:** enumerated every `/programs-and-services/children-and-youth/*` and
  `/programs-and-services/public-health/pregnancy-parenting-and-child-health/*` href out of raw
  HTML and loaded the whole children's + child-health branch; none of the three programmes appears.
- **⚠ THIS IS A GAP IN THE CMSM'S SIGNPOSTING, NOT AN ABSENCE IN THE LANDSCAPE.** All three DO run
  in Waterloo Region and `04_provlocal_subB_children.md` settled them (PSL = KidsAbility;
  IHP + BLV intake = ErinoakKids at 1-877-374-6625 press 1, delivered by KidsAbility). Recorded
  here only so nobody later reads the Region's silence as evidence of nothing.

**3. SNAP does not serve school-board-operated before/after-school programs.**
- **GRAIN:** SNAP, region-wide. **METHOD:** first-party, verbatim, from the Region's own Parent
  Guide PDF — an explicit written exclusion, not an inference from silence. **SOURCE:** Parent
  Guide p.10. This is a POSITIVE finding of an exclusion, which is the strongest form of absence.

### Sibling-file de-confliction I performed (so the parent doesn't merge duplicates)
`grep`ed all four existing Waterloo findings files before writing. **KidsAbility (83 hits) and
KW Habilitation (14) are exhaustively covered by `04_provlocal_subB_children.md`** — sites, catchment,
OAP, Foundational Family Services, Entry to School, SBRS, the ASD diagnostic hub, the paused ABA
service, and ICDP. **I did not re-author any of it.** `SNRC`/`Special Needs Resourcing` = **0 hits**
in that file, so the entire SNR Collaborative / SNAP structure in this document is additive.
Likewise **EarlyON = 1 passing hit across all four files**, **Healthy Babies Healthy Children = 0
hits in all four**, **Monarch House Waterloo = 0 hits in all four**. EAFWR, WRFN, Sunbeam and Front
Door are covered in `02_211index.md` / `04_provlocal.md` and are cross-referenced above, not duplicated.

### `grep` against `data/` — every org I flagged as new
Run: `grep -i '<org>' /Users/michaelkovacs/Developer/Antonio/data/programs.csv /Users/michaelkovacs/Developer/Antonio/data/local_resources.csv`
- **0 hits (NEW):** KidsAbility · "Kids Ability" · KW Habilitation · kwhab · SNRC / Special Needs
  Resourcing Collaborative · SNAP · Waterloo Region Family Network · wrfn · YMCA of Three Rivers ·
  Anishnabeg · eafwr · "Extend-A-Family Waterloo" · Woolwich Counselling · Camino · RisingOaks ·
  "Healthy Babies" (for Waterloo)
- **HITS, and why they are NOT duplicates:**
  - **Extend-A-Family** → `loc_extend_a_family` (Hamilton & District) and
    `loc_extend_a_family_toronto`. **Different corporations.** EAFWR is a new row, not an edit.
  - **Monarch House** → `loc_monarch_house_oakville` only. The org is carried; the **Waterloo
    EarlyON screening clinic is a new local instance**, and note the Oakville row describes a
    *private autism clinic* while the Waterloo item is a *free screening clinic hosted by a
    CMSM-funded EarlyON* — same operator, materially different offer.
  - **Sunbeam / Christian Horizons** → the Christian Horizons hit is `loc_karis` (Karis Disability
    Services, adults 18+); the Sunbeam hits are incidental substring matches, not the Waterloo body.
    Waterloo's Sunbeam bodies are already handled in `04_provlocal.md` (`loc_sdrc`,
    `loc_sunbeam_community`).
- **Analogue rows that show the shape a verifier should copy:** `prog_toronto_every_child_belongs`
  (Toronto's SNR equivalent) · `prog_york_infant_child_development` · `prog_smdhu_hbhc` (the HBHC
  local-agent row shape) · `prog_hamilton_smartstart_hub` and `prog_erinoak_smartstart_hub`
  (the SmartStart Hub row shape — Waterloo's is KidsAbility and is currently missing) ·
  `loc_cdrcp` (Peel's CMSM-adjacent children's charity).

### Tooling hazards from the task that FIRED, and what happened
- **"Grep the raw HTML — content hides in collapsed accordions."** ✅ FIRED. The entire subsidy
  application process and FAQ set. Recovered.
- **"A 200 is verified by its body."** ✅ FIRED TWICE — `kidsability.ca/spot` served a 299 KB body
  with a 404 status, and `wrfn.info` served a 3.2 KB Cloudflare challenge. Both read from the body.
- **"A 301's body is the redirect page — always `curl -L`."** ✅ FIRED, and it corrected an inference
  I had already written down (item 5 in Unsettled).
- **"Use `--compressed`."** Used on every single request. No gzip-binary false blocks.
- **"Read the POLICY and the APPLICATION FORM, not only the service page."** ✅ FIRED HARDEST — this
  rule produced three of my best five facts (see Method notes). It was worth more than every web
  page I loaded.
- **Durham's four-hidden-SNR-agencies warning** — checked for and **did not reproduce here.** I
  grepped the raw HTML of the Region's page and of all ten SNRC pages for additional agency names;
  Waterloo genuinely runs a **two-agency** collaborative, stated as such on the SNRC home page
  ("Together, KidsAbility and KW Habilitation make up the SNR Collaborative") and again in the SPOT
  brochure PDF. Two first-party sources, one of them a print artifact. **Not a missed-agency case.**
- **"Append Ontario to every web search."** Not applicable — 0 searches run.
