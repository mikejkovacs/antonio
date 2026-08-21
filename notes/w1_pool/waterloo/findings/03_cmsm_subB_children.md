# Waterloo Region — CMSM Children's Services silo (03_cmsm sub-agent B, Opus)
STATUS: IN PROGRESS — 2026-08-21. Re-saved as work proceeds.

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
  https://www.kidsability.ca/spot — linked from SNRC /about/, TO VERIFY;
  SPOT brochure PDF http://snrcwaterlooregion.ca/wp-content/uploads/2026/06/Updated-SPOT-Brochure-1.pdf — TO VERIFY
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
  http://kwhab.ca — TO VERIFY;
  brochures http://snrcwaterlooregion.ca/wp-content/uploads/2019/11/KW-HABILITATION-ELCCFR.pdf and
  .../2021/08/ELCCFR-RESOURCE-CONSULTATION.pdf — TO VERIFY
- **Contact:** earlylearning@kwhab.ca
- **Currency evidence:** page `modified` 2026-08-13.
- **Confidence:** HIGH.
- **Already carried?** "KW Habilitation" — TO GREP.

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
- **Cost / value:** not stated on the Region page — TO VERIFY on kwhab.ca.
- **How to apply:** "Referrals can be made by parents, caregivers or professionals using the
  online referral form" → https://kwhab.ca/icdp-referral/ ; email icdp@kwhab.ca.
- **URLs:** Region page LOADED-OK; https://kwhab.ca/ and https://kwhab.ca/icdp-referral/ — TO VERIFY
- **Contact:** icdp@kwhab.ca (Region page).
- **Currency evidence:** TO ESTABLISH (Region page carries no date).
- **Confidence:** MEDIUM-HIGH pending kwhab.ca load.
- **Modality + provenance:** Region "Children with Special Needs" page.
- **Already carried?** TO GREP.

### Extend-A-Family Waterloo Region / KidsAbility / Waterloo Region Family Network — named by the Region
The Region's Children with Special Needs page lists three "Community Supports":
http://www.eafwr.on.ca/ , http://www.kidsability.ca/ , https://wrfn.info/ .
⚠ data/ already carries **Hamilton & District Extend-A-Family** (`loc_extend_a_family`) and
**Extend-A-Family Toronto** (`loc_extend_a_family_toronto`) — the Waterloo Region body is a
SEPARATE organisation and would be a NEW row, not a duplicate. TO VERIFY each.
WRFN and the SNRC's own list also name **Sunbeam Developmental Resource Centre** (https://www.sdrc.ca/)
and **Front Door** (https://www.frontdoormentalhealth.com) — TO VERIFY. NOTE: data/ has 1 hit each
for "Sunbeam" — TO CHECK whether that is the Waterloo body or a different one.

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
- **Already carried?** KidsAbility 0 · Monarch House TO GREP · WRFN 0 · Woolwich Counselling TO
  GREP · Camino TO GREP. All appear NEW.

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

