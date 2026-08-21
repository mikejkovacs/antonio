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
