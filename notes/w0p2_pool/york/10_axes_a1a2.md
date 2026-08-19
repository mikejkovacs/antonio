# York W0P2 — FINDER 10 — AXES A1 + A2 — CANDIDATES

STATUS: IN PROGRESS (2026-08-19). Written early per v1.13; re-saved as work proceeds.

Axis A1 = the school-board special-education layer (YRDSB · YCDSB · CS Viamonde · CSC MonAvenir).
Axis A2 = condition-specific parent/family associations beyond epilepsy and autism.

**Standing structural finding that frames both axes (established from `data/local_resources.csv`,
2026-08-19):** Antonio ALREADY carries a school-board special-education row shape —
`loc_hwdsb_specialed`, `loc_hwcdsb_specialed`, `loc_csviamonde_specialed`,
`loc_cscmonavenir_specialed` — all four scoped `serves_municipalities: Hamilton`. **There is no
equivalent row for ANY York board.** A1 is therefore not a speculative axis: it is a carried
category with a missing area. Likewise `loc_halton_down_syndrome` and `loc_centre_diverse_learners`
(ex-Learning Disabilities Association of Halton-Hamilton) are carried for Halton — the York
analogues (DSAYR, LDA York-Simcoe) are the same shape and are absent.

---

## A1 — SCHOOL-BOARD SPECIAL-EDUCATION LAYER

### A1-1 ⭐ York Region District School Board — Special Education (and its SEAC)
- **What it is:** York's English public school board's special-education service — IPRC
  identification/placement, IEP, and a Special Education Advisory Committee whose 14 member
  organisations are themselves an agency index for York disability families.
- **Who runs it:** York Region District School Board (school board tier).
- **Catchment:** York Region (all nine municipalities), the English public system.
- **Disability hook (quoted, `.../special-education` LOADED-OK):** see verbatim quote in the
  Special Education section block below (transcribed 2026-08-19).
- **Ages:** 4–21 (school-age; Ministry exceptionalities).
- **Cost:** none (publicly funded).
- **How to apply:** through the school principal → IPRC; Student Services `special.ed@yrdsb.ca`.
- **URLs:**
  - `https://www2.yrdsb.ca/student-support/special-education` — LOADED-OK (curl + browser UA, 200)
  - `https://www2.yrdsb.ca/student-support/special-education/special-education-advisory-committee-seac` — LOADED-OK (200)
  - `https://www2.yrdsb.ca/student-support/special-education/special-education-advisory-committee-seac/seac-members-list` — LOADED-OK (200)
  - `https://www.yrdsb.ca/programs/special-education/...` — 404 (guessed path; the live tree is `/student-support/…`, NOT `/programs/…`)
  - `https://www2.yrdsb.ca/sitemap.xml` — 404 (board publishes no sitemap at root)
- **Contact:** Student Services `special.ed@yrdsb.ca`; Principals of Student Services
  905-895-7227 ext. 3460 / 3219 / 3863; SEAC admin 905-727-0022 ext. 2242. Education Centre,
  Aurora. (All from the SEAC Members List page.)
- **Currency evidence:** the SEAC Members List page is stamped **"Updated August 10, 2026"** — nine
  days before this sweep. Roster term "2022-2026 Public List".
- **Confidence:** HIGH.
- **Modality + provenance:** direct URL probing after a WebSearch located the live path; the
  members list was transcribed in full.
- **New?** YES — no York school board appears in `00_inventory_york.md` and no `loc_*` row exists
  for any York board (the four carried board rows are all Hamilton).

#### The YRDSB SEAC member roster — VERBATIM, all 14 member organisations
Source: `https://www2.yrdsb.ca/student-support/special-education/special-education-advisory-committee-seac/seac-members-list`, LOADED-OK 2026-08-19, page stamped "Updated August 10, 2026", heading "Special Education Advisory Committee Membership 2022-2026 Public List".

| # | Member organisation (verbatim) | Address as published | Carried by Antonio? |
|---|---|---|---|
| 1 | Association for Bright Children - York Region North | c/o 4 Simpson Road, Bolton, ON L7E 1G9 · abcyorknorth@abcontario.ca | NO |
| 2 | Association for Bright Children - York Region South | c/o 4 Simpson Road, Bolton, ON L7E 1G9 · abcyorksouth@abcontario.ca | NO |
| 3 | Autism Ontario Central East Region | 1179 King St. West, Suite 004, Toronto, Ontario **M6K 3C5** · 1-800-472-7789 · seac@autismontario.com | NO (already a finder-02 candidate) |
| 4 | Children's Treatment Network of Simcoe York (CTN) | Richmond Hill Multi-Service Hub, 13175 Yonge Street, Richmond Hill L4E 0G6 · 1-866-377-0286 | **YES** `loc_ctn_simcoe_york` |
| 5 | Community Living Georgina | 26943 Highway 48, P.O. Box 68, Sutton West, Ontario L0E 1R0 · 905-722-8947 | NO |
| 6 | Community Living Central York | 575 Penrose Street, Newmarket L3Y 5L5 · 905-898-3000 ext. 23 · Toronto Line 905-773-6346 · jasmine.macmillan@clcy.ca | **YES** `loc_community_living_central_york` |
| 7 | Community Living York South | 101 Edward Avenue, Richmond Hill L4C 5E5 · 647-504-6370 | **YES** `loc_community_living_york_south` |
| 8 | Down Syndrome Association of York Region | P.O. Box 2063, Station B, Richmond Hill L4E 1A3 · 1-800-649-3639 · www.dsayr.ca | NO — see A2-1 |
| 9 | Early Intervention Services of York Region | The Regional Municipality of York, Gates of York Plaza, 17320 Yonge Street, Unit 9, Newmarket L3Y 7R9 · Maria.skidelsky@york.ca | partial (the Region is carried as `loc_york_community_health_services`; this named unit + address is not) |
| 10 | Easter Seals Ontario | One Concorde Gate, Suite 700, Toronto **M3C 3N6** · 416-421-8377 · 1-800-668-6252 | provincial — carried as programs (`prog_easterseals_on_equipment`, `prog_access2`); NOT a York-local body |
| 11 | Learning Disabilities Association of York-Simcoe (SEAC Chair, Lynn Ziraldo) | 9040 Leslie Street, Unit 208, Richmond Hill **L4B 3M4** · 905-884-7933 · info@ldays.org | NO — see A2-2 |
| 12 | Ontario Parents of Visually Impaired Children (OPVIC) | PO Box 298, Oil Springs, ON N0N 1P0 · 519-616-4397 · https://opvic.ca/ | NO — see A2-3 |
| 13 | VOICE for Deaf and Hard of Hearing Children | 478 Dundas St. West, P.O. Box 30045, Oakville L6H 6Y3 · 1-866-779-5144 · admin@voicefordeafkids.com | NO — see A2-4 |
| 14 | Your Support Services Network | 240 Edward Street, Unit 3, Aurora L4G 3S9 · 905-898-6455 · 1-866-257-9776 · helloyssn@yssn.ca | **YES** `loc_yssn_passport`, `loc_yssn_crisis` |

⚠ **M-postal rule applied:** #3 Autism Ontario Central East (M6K) and #10 Easter Seals Ontario
(M3C) publish **Toronto** addresses on York's SEAC roster — they hold York SEAC seats from a
Toronto base. Neither is a York-headquartered body. #12 OPVIC (N0N, Oil Springs — Lambton) and
#13 VOICE (L6H, Oakville — Halton) are likewise **out-of-York bodies with a York SEAC seat**;
they are in scope only on the finder-brief rule that "a regional body based elsewhere whose
catchment includes this area is IN scope" — flagged explicitly in each block.

---

## A2 — CONDITION-SPECIFIC PARENT/FAMILY ASSOCIATIONS

(blocks below; sub-agent B covers CP / spina bifida / MD / MS / ALS / Tourette / FASD / rare
disease and writes to `10_sub_b_conditions.md`.)
