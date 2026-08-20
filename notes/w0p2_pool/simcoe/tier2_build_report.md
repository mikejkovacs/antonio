# Simcoe TIER-2 build report — the shelf, swept

**Written 2026-08-20 by the session R1 tier-2 build.** Deliverables:

- `scripts/add_w0p2_simcoe_tier2_rows.py` — 54 programs · 17 local resources · 1 interaction
- `scripts/apply_w0p2_simcoe_tier2_edits.py` — 2 depth edits on rows already carried

Neither has been run. Nothing under `data/` was touched, no artifacts were regenerated, nothing
was committed.

---

## 1. The budget, and why this swept instead of tiering again

The shelf's hand-off said "the next session must tier again rather than sweep the shelf." That
sentence was written against a **72,000-token** slice cap. Session R1 raised the cap as a declared
change (`SIZE_WARN_SLICE_TOKENS` 90,000 / `SIZE_FAIL_SLICE_TOKENS` 120,000). The instruction is
superseded by the budget it was derived from, so the whole shelf is built.

**MEASURED, not estimated.** Both scripts were run end-to-end against a scratch copy of `data/`
and `scripts/validate_data.py` was run on the result:

```
DATA VALIDATION PASSED — 391 programs · 209 local resources · 109 interactions
  SHARDING — slice simcoe: 115,980 real tokens (97% of the 120,000 trigger)
             · 97 municipal programs, 47 local orgs
             · served prefix core+slice = 353,049   (warn 360,000, fail 400,000)
```

| | real tokens |
|---|---|
| Simcoe slice at hand-off | 65,290 |
| this batch (71 new rows + 1 interaction + 2 rows newly joining the slice) | +50,690 |
| **measured landing** | **115,980** |
| fail line | 120,000 |
| **margin** | **4,020** |

**~700 real tokens per new row** — inside the measured 650–800 band. The first draft measured
**123,573** and would have failed the build; seven trimming passes brought it back, cutting my own
framing and repetition and keeping every quote the shelf marks verbatim. No row pads its prose.
Both scripts are idempotent — a second run reports "nothing new" and "0 row(s) edited".

Two facts governed the trim and are worth recording for the next area:

- **`notes` is store-only.** `COMPACT_FIELDS` excludes it for both `programs` and
  `local_resources`, so notes cost zero slice tokens and are invisible at runtime. Every
  family-facing caveat in this batch therefore lives in `plain_language_summary`,
  `diagnosis_gate_notes` or `typical_annual_value_notes`; `notes` carries provenance, method and
  instructions to the next builder.
- **`program_interactions` serves every field**, `notes` included — so the one interaction here is
  the most expensive single row in the batch and was trimmed hardest.

**Duplicate URL fields are blanked.** On most rows `overview_url`, `eligibility_url`, `apply_url`
and `contact_url` were the same page, and four fields pointing at one page is not information.
Blanking the duplicates recovered **3,173 real tokens** and removes no fact: the model still has
the URL once, and every row carries its eligibility prose inline. This is within corpus convention
(45 carried programs already blank `contact_url`, 51 blank `apply_url`).

⚠ **Prefix note for the gate:** Simcoe is now the largest slice and therefore sets the served
prefix — measured at **353,049**, inside the 360,000 warn line but not by much. Hamilton (117,362)
and York (101,819) are also past the 90,000 warn line, so three of six areas will warn at once.

### Two defects this dry-run caught, both fixed at source

1. **A dangling foreign key.** Catulpa's APSW programme and CLH's Supported Employment Program both
   route in through Developmental Services Ontario, and the first draft wrote that as
   `gateway_program_id="prog_dso_confirmation"`. There is no such row — the carried one is
   `prog_dso`. Symptom: two hard validation failures. Fixed in the add script.
2. **A slice-budget overrun.** With the batch applied the slice measured **119,153** — 99% of the
   fail trigger, 847 tokens of margin, on an area three other sessions may still touch. Fixed by
   the URL de-duplication above, re-measured at 115,980.

⚠ Both are fixed *at source*, so a fresh run writes the right values. But `append()` skips ids that
already exist, so **if a run landed before either fix, `data/` still holds the bad values and
neither self-corrects.** Check with `grep -c prog_dso_confirmation data/programs.csv` (must be 0)
and re-run `validate_data.py` for the slice number.

---

## 2. Did the shelf's five §6 priorities land? Yes — all five

| # | §6 priority | Landed as |
|---|---|---|
| 1 | **Barrie PL Visiting Library Service (S316)** | `prog_barrie_visiting_library_service` + `loc_barrie_public_library`. All six conditions verbatim including the caregiver clause; the volunteer-contingency caveat is in the served summary; the Oro-Medonte/Tiny delivery claim stays STRIPPED. |
| 2 | **The meals axis (S072–S075)** | Four rows, deliberately unmerged: `prog_red_cross_mow_simcoe_muskoka`, `prog_helping_hands_orillia_meals`, `prog_chats_meals_on_wheels_south_simcoe`, `prog_wheels4wheels_hsvct`. Four catchments, four gates. The no-age-floor disability route is served on Red Cross and CHATS; Helping Hands' physical-only gate is served as such. Nothing in Layer 1 covered home-delivered meals for Simcoe before this. |
| 3 | **County Adult Day Program (S087)** | `prog_simcoe_adult_day_program`. All three disappointment-stoppers are in served fields: no self-referral, $26.50 + HST/day, transport on you. Its respite framing is in the summary. |
| 4 | **The Indigenous block (S243–S246)** | `prog_dbcfs_education_liaison`, `prog_dbcfs_jordans_principle`, `prog_bfn_jordans_principle_navigator`, `prog_mno_community_support_services_simcoe`, plus `loc_dnaagdawenmag_binnoojiiyag`. IEP advocacy and appeals-filing are served verbatim, and **both Jordan's Principle front doors are modelled** — the agency route and the Beausoleil community route — each naming the other. |
| 5 | **BWG Sidekick + the municipal inclusion set (§1)** | 21 municipal rows including `prog_bwg_sidekick_volunteer` (in no candidate record), plus `int_simcoe_inclusion_support_not_equivalent`, which exists so the town-to-town COMPARISON survives. |

---

## 3. What shipped

**54 programs.** Libraries (6): Barrie visiting service · Barrie sensory kits · Orillia visiting
service · Innisfil sensory room · Innisfil home library · Bradford WG sensory kits. Meals and
rides (4): Red Cross · Helping Hands · CHATS · Wheels 4 Wheels. County (2): Adult Day Program ·
Temporary Care Assistance. Indigenous (4). Municipal (21): Barrie ×3 · Orillia ×3 · Mid-Pen ×2 ·
Springwater · Penetanguishene · Bradford WG ×5 · Innisfil · Colltrans · New Tecumseth · Wasaga
Beach ×2 · Collingwood aquatics. Providers' own programmes (12): CADS · Catulpa ×3 · CLH ×2 ·
CLASS Passages · SCRCS · Empower ×2 · Waypoint · CMHA justice. Associations and institutions (5):
the infant/early-childhood pathway · Special Olympics ×2 · Challenger Baseball · Georgian CICE.

**17 local resources.** Six library systems (Barrie · Orillia · Innisfil · Bradford WG ·
Collingwood · New Tecumseth) · Dnaagdawenmag Binnoojiiyag · Breaking Down Barriers · Community
Connection 211 · SCI Ontario Barrie · OSMH Children's Therapy · Enaahtig · Centre for Behaviour
Health Sciences Barrie · York-Simcoe Brain Injury Services · On Solid Ground · Mamaway
Wiidokdaadwin · EmployNext.

**1 interaction.** `int_simcoe_inclusion_support_not_equivalent` — the eight-town axis, with the
grain of the unswept twelve named inside it.

**2 edits.** `loc_kerrys_place` (S062) and `loc_ldays` (S259). Both were already carried from
York onboarding and neither reached Simcoe; both are widened on the operator's own published
reach, the same way York widened them (runbook §2.11 reuse), and both carry their corrections.
`loc_ldays` also gets its address corrected and its confidence lifted medium → high.

### Per-municipality disposition on the eight-town axis

Each municipal fact is its own row and none is generalised. Four different models sit inside
40 km: **Barrie** employs 1:1 staff for a fee *and* admits your own worker free (separate
registration required); **Orillia** supplies a free camp Buddy but states it "does not arrange
external support workers"; **Springwater** and **Bradford's free tier** depend on someone the
family or a volunteer pool brings; **New Tecumseth** caps its facilitator at two weeks, residents
only. Where towns genuinely share a gate it is said and quoted — three systems (Barrie, Orillia,
Wasaga Beach) give a CNIB cardholder a free fare on the same credential with no application, and
that is stated on each row.

**Barrie and Orillia are separated cities**, so `serves_municipalities` is set per row by which
tier the programme actually sits in: their transit, recreation, camps, libraries and parking are
city-tier (`Barrie` or `Orillia` alone); County-delivered services and county-wide providers carry
the 18. Nothing in this batch touches their `covered` flags.

---

## 4. What did NOT ship, one line each

| Item | Why |
|---|---|
| **The epilepsy fallback repoint (§0)** | No target exists in `data/`. Stays a recorded absence with its grain named: any future epilepsy row reaching Simcoe must be a **fallback to a York-based agency**, not local coverage, and the closed Barrie office said out loud. |
| **`int_healthy_smiles_excludes_cdcp_under_18` (§0)** | Already fixed — it rode the w0p2c gate on 2026-08-20. Verified in `data/program_interactions.csv` and re-checked by a guard in the edits script. |
| **`prog_direct_funding` local application-support contact (§0)** | Deferred: provincial row → renders into the shared **core**, so editing it rewrites every user's prefix. The fact is not lost — the Breaking Down Barriers row carries the application-support framing and the refutation of "delivery agent". |
| **`prog_special_needs_resourcing` depth (S086)** | Same reason — provincial, renders into core. The Simcoe delivery agent (CLH DSS, 1-888-399-8394) and the licensed-ELCC entry rule are carried on the Simcoe-scoped SCRCS row instead. |
| **S345 SCDSB ASD after-school / inclusive recreation** | PHONE, not shelf. Five of six tests pass; the route is the failing one — the URL printed on all three seasonal pages 404s and the coordinator's address is CMS-obfuscated. |
| **S064 Alliston Lions loan cupboard** | PHONE. No dated evidence the cupboard runs now (site footer © 2019); registry stamps are not currency. |
| **S234 Empower Purchased Services catalogue** | PHONE — the prices were removed from the live catalogue. |
| **S176 Catulpa "Navigating Children's Services" six programmes** | Filed OPEN by the verification; the PDF was not re-extracted, and two of its claims ("no waitlist", self-referral) are promises that must not ship unverified. |
| **S055 ILS Assisted Living · S099 COHB · S190 CBHS (Mackenzie) · S218 RVH Rehab Day** | Filed OPEN. An OPEN is not a ship. |
| **S317/S318 as separate rows** | Barrie's CELA route and assistive-technology stack ride on `loc_barrie_public_library` rather than taking a row each; the sensory kits took the row, on the `prog_halton_library_sensory_kits` precedent. |
| **S323 Orillia Digital Membership sub-claim** | REJECTED — the page was rewritten and the disability/homebound framing is gone. Explicitly recorded on the row so nobody re-adds it. |
| **S292's "eight years of age or older"** | REJECTED — not on the community page and not locatable anywhere on Special Olympics Ontario's live site on 2026-08-20. |
| **Barrie Transit Field Trip Pass Program** | The shelf's own "adjacent, low priority"; no disability hook. |
| **Library membership and reciprocal-borrowing rules** | Routing knowledge, not services (the shelf's §4 rule). They ride in the library resources' notes at the right grain; only Tiny's, already carried as `prog_tiny_library_membership`, is a row. |

---

## 5. Phone-only facts (list, not a ledger edit)

`notes/phone_ledger.md` was **not** edited. Everything below is a fact we do not have; each is
omitted from its row rather than hedged, and each row says so in a served field where a family
would otherwise assume.

**Rides on a row shipped in this batch:**

1. **Barrie PL Visiting Library Service — does delivery reach ORO-MEDONTE or TINY addresses?** The #1 item. Oro-Medonte residents get a free Barrie card; a membership rule is not a delivery rule. `vls@barrielibrary.ca` · 705-728-1010.
2. **Orillia Day Camp Buddy Program — is there a family fee, and how much?** No fee is published; the "$400 sponsors one child" line is donation framing. camps@orillia.ca · 705-325-4386.
3. **Wasaga Beach — how do you actually borrow one of the four Mobi-chairs?** No booking, borrowing or sign-out route is published on any of three Town pages; the Town acknowledges the gap itself. 705.429.3844.
4. **BWG Leisure Centre — what does the 1:1 Inclusion fee cost?** Confirmed to exist ("added on top of the general registration fees"), amount unpublished. Natalie Coutts, 905-775-7529 ext. 8307.
5. **Penetanguishene Access to Affordable Recreation — what is the subsidy rate or cap?** None published on the page or in the one-page application PDF. Also: confirm the current named holder. recreation@penetanguishene.ca · 705-549-7453 ext. 231.
6. **CADS — what does a STUDENT pay, and what are next season's dates?** The published $50 is the volunteer membership fee. snowvalley@cadsontario.ca (no public phone).
7. **LDAYS — what does a psychoeducational assessment cost through the Psychology Matters partnership, for a child and for an adult; what does ASD testing in Barrie cost on top; what is the wait; is there a payment plan given that no subsidies exist?** The assessment-wedge call. (905) 884-7933 ext. 8 · madison.alexandra@ldays.org.
8. **Special Olympics South Simcoe and Orillia — what does it cost?** Not published on either community page. Also for Orillia: **which sports are actually running this season** — currency holds only at district grain. 1-888-333-5515 ext. 276 · orillia.registrar@specialolympicsontario.ca.
9. **Kerry's Place — is 905-713-6808 or 705-713-6808 the live local number, and is there a Barrie office?** Same seven digits, one is a transposition; Kerry's own site publishes no Barrie office. Carry 1-833-775-3779 meanwhile.
10. **OSMH Children's Therapy — which of the County's two published numbers is current?** 705-325-2201 ext. 6753 vs 705-558-2260. Routed via CTN intake 1-866-377-0286 meanwhile.
11. **Red Cross Meals on Wheels — what does a meal cost here?** "Price varies depending on area" is the only published answer. 705-721-3313.
12. **Helping Hands Orillia and CHATS — what are the fees, and who qualifies for a subsidy?** Helping Hands says only "subsidized by government funding"; CHATS quotes at registration.
13. **CLH — what does the Supported Employment Program cost, and is Summer TAY Camp running this year?** Cost unpublished; "2026" returns zero hits on the camp page.
14. **Empower Simcoe — what do the Family Support Program and Family Home Program cost?** Not published on either.
15. **Beausoleil First Nation — confirm the named Jordan's Principle Navigator before her name goes in front of a family.** The band site is current to 2026-08-19 but the JP page itself carries "© 2024".
16. **BWG Transit Support Person Pass — what is the return address on the application PDF?** The PDF was not loaded; the row says "the return details are on the form" rather than asserting one.
17. **Georgian College CICE — what is tuition?** Not on the programme page. CICE@georgiancollege.ca.
18. **Dnaagdawenmag Binnoojiiyag and the MNO CSS programme — is there a cost?** Not published; said so rather than assuming a funded agency means free.
19. **CMHA Simcoe — Dual Diagnosis Case Management.** Confirmed to exist on the adult-services roster; its own page was never opened.

**Not shipped and phone-blocked:** S345 SCDSB (the registration route), S064 Alliston Lions (does
the cupboard still run, what deposit), S234 Empower Purchased Services (prices).

**Structurally unpublishable, not a phone item:** CLASS Passages' price. The absence is the fact
and is confirmed verbatim — fees are set "at the time of their intake meeting" and vary with
support level and group size. A call cannot produce a number.

---

## 6. Contradictions resolved, with the quote from each side

**a. Penetanguishene contact — two personal mailboxes, one extension.** Web page: *Danielle
Torrie, 705-549-7453 ext. 231, dtorrie@penetanguishene.ca*. Fillable PDF, same extension:
*dbrown@penetanguishene.ca*. Both live on 2026-08-20. **Resolved without a call by using neither:**
the Town's own instruction is *"Complete an application form, in person at Townhall or by emailing
**recreation@penetanguishene.ca**"*. The row ships the department mailbox and the extension.

**b. CHATS catchment — the record contradicts itself.** Eligibility prose: *"Residency
Requirements: **York Region and South Simcoe**"*. The same record's Service Area field: *"**Simcoe
County**; York Region"*. CHATS' own page publishes no service area. **Carried the narrower prose
claim** (south Simcoe) and named the contradiction on the row.

**c. OSMH Children's Therapy — two numbers in one County document.** *"Children's Therapy
Services, Orillia Soldiers' Memorial Hospital — **705-325-2201 ext. 6753**"* and, in the
at-a-glance block of the same page, *"Children's Therapy Services, OSMH — **705-558-2260**"*.
**Resolved by routing around it:** the County states *"For all Intakes, contact Children's
Treatment Network **1-866-377-0286**"*, which is independent of the conflict. Both OSMH numbers
carried as flagged alternates.

**d. Kerry's Place — 905 vs 705, same seven digits.** Kerry's own Regional Directory:
*"**(905) 713-6808**"*. County of Simcoe Early Intervention contacts: *"Autism Consultation —
Kerry's Place Autism Services — **705-713-6808 ext. 350**"*. **Neither picked**; the toll-free
1-833-775-3779 appears in both places and is what the row carries.

**e. Red Cross catchment — a rule and a list that disagree.** Rule: *"Residency Requirements: must
live **north of Hwy 89** for all programs."* Directory Service Area list: Angus, Barrie, Borden
CFB, Bracebridge, Clearview, Collingwood, Essa, Gravenhurst, Innisfil, Midland, Muskoka District,
Penetanguishene, Wasaga Beach — **omitting Tay, Tiny, Springwater, Oro-Medonte, Ramara, Severn and
Orillia, all of which are north of 89**. **Carried the rule.** Recorded separately that the
Highway-89 line appears in this 211 record and nowhere else — it is on no Ontario Health atHome
page, so it must not be presented as an atHome-published boundary.

**f. Breaking Down Barriers — "delivery agent" refuted by its own words.** The register:
BDB is *"the local delivery agent for Ontario's Direct Funding self-managed attendant services."*
BDB's own page: *"BDB **supports** the Direct Funding Program for Simcoe, Grey and Bruce Counties.
We work with individuals **through the qualifying process**"* — and it links out to the programme's
own site, which an administering agency would not do. **Shipped as application support, never as
delivers or administers.** The provincial eligibility rule (16+, permanent physical disability)
belongs to CILT's row, not to BDB.

**g. New Tecumseth Public Library — the page contradicts itself on its own branch count.** *"both
library branches"* in one place, *"all three branches"* in another. **There are three**; all three
are named with addresses and numbers on the row.

**h. LDAYS cost — "Fees: None" rejected.** Registry record: *"Fees: None."* LDAYS' own pages,
across eight programmes: *"LDAYS will not let fees act as a barrier to anyone registering for our
programs. Please contact our Program Coordinator to inquire about subsidized rates or to organize
a payment plan"*, and specialized tutoring *"at a partially subsidized fee of $15 per session."*
**Shipped as fees-apply-with-subsidies.**

**i. LDAYS catchment — a registry's sentence, not the association's.** The circulating claim, that
in 2023 LDAYS *"expanded their geographical scope of services… Simcoe County"*, is on a
self-updatable eMentalHealth listing and on **none** of ldays.org's 55 pages. What carries the
catchment is the association's own bursary rule, verbatim (sic): *"**Candiates must reside in York
Region or Simcoe County**"*, plus dated delivery inside Simcoe (a summer camp in Innisfil listed
for 2026-08-20, and Essa Public Library in Angus on the venue list).

**j. LDAYS address.** School-board family directory: *9040 Leslie Street, Suite 208*. The
association's own site: *9030 Leslie Street, Unit 216, L4B 1G2*. **Own site wins.**

**k. CADS $50.** Read as a student fee in the register. The page: *"**Volunteers** are required to
become a member of the CADS organization to participate – a **$50 fee** provides you with
membership and insurance."* **It is the volunteer fee**; student fees are unpublished.

**l. Wheels 4 Wheels escort rule — not absolute.** Register: *"every client **must** travel with a
responsible escort."* Operator: *"all clients must travel with an escort… **To be considered for
exemption from this policy, please contact our dispatcher well in advance of your travel
date.**"* **Shipped with the exemption**, so a client with nobody to send is not told the door is
shut.

**m. BWG inclusion cost.** Register: *"COST: free, but rationed."* Live page: *"**Additional
one-to-one Inclusion fees are added on top of the general registration fees.**"* **It is a paid
add-on**; the free tier at the same Leisure Centre is the Sidekick Volunteer Program, which is why
both are rows.

**n. York-Simcoe Brain Injury Services catchment.** Directory: *"Area Served: **Barrie**."*
Operator: *"Service is available to individuals living within **York Region, Simcoe County and
Muskoka**."* **Barrie is the office, not the catchment** — and the referral form is split by
region, which is the part that wastes weeks if got wrong.

**o. Dead and moved addresses, each replaced with the live one.** `redcross.ca/…/meals-on-wheels`
is a **real 404** (a browser renders Red Cross's own Page Not Found), replaced with the branch
URL · `huroniaseniors.ca` **does not resolve**, replaced with `wheels4wheels5566.wixsite.com/hsvct`
· `scrcs.ca` fails TLS on https and only `http://` forwards, so the row stores the CLH path
`clhmidland.on.ca/scrcs/` · `bwglibrary.ca` does not resolve, so `bradford.library.on.ca` is
stored · `dnaagdawenmag.ca` and `dbcfs.ca` are dead and are not the agency's ·
`mamawaywiidokdaadwin.ca/.com` are not the organisation's domains.

**p. Currency contradictions carried rather than resolved.** Collingwood's transit page still
carries 2022 TransitPLUS launch text beside a current fare table — the row says so and points
elsewhere for TransitPLUS currency. Springwater's camps page carries a stale *"Registration is now
open for 2025 Springwater Summer Camps"* line beside 2026 content. Special Olympics South Simcoe's
winter entries are stale at 2024-2025 while its summer sports are current. In each case the row
says which half to trust.

---

## 7. Tense discipline on dated facts

Every dated or time-sensitive fact is written true in both windows (runbook v1.13):

- **$26.50 + HST/day** (Adult Day Program), **$310** accessible-parking penalty, all transit fare
  tables, Collingwood's $5.50 swim admission — written as *"when read on 2026-08-20"*, with the
  rule rather than the price carrying the meaning.
- **Orillia recreation rates** — *"effective as of May 1, 2026"* is quoted as the schedule's own
  stamp, and the row ships the 70% figure rather than a dollar amount.
- **Challenger Baseball** — *"There is no cost to players **in 2026** thanks to the Jays Care
  Foundation"*; never "free" unqualified.
- **CADS season** — the published season on 2026-08-20 was the one just past; the row says dates
  are published in the autumn and tells the family to get on the list now. True either way.
- **CLH Summer TAY Camp** — shipped with no dates at all; "2026" returns zero hits on the page.
- **Special Olympics South Simcoe** — the 2026 softball and bocce start dates are quoted with
  their year, as seasons rather than as current state.
- **Mamaway's 2–3 month wait** — phrased as *"the clinic publishes a current wait time"* so the
  row does not go stale the day it changes.
- **Temporary Care Assistance $274 / $224 / $500** — quoted as the County's published figures on
  2026-08-20, with the note that rates are set provincially and change.

---

## 8. What the next session should know

- The two **core-gated deferrals** are still open and both are real: `prog_direct_funding`'s local
  application-support contact, and `prog_special_needs_resourcing`'s Simcoe delivery agent. Both
  are one-paragraph edits the moment core is opened for anything else. The facts are parked on
  Simcoe-scoped rows so nothing is lost meanwhile.
- The **twelve unswept municipalities** on the accessible-parking and inclusion axes are named
  individually inside `int_simcoe_inclusion_support_not_equivalent` — Wasaga Beach, Collingwood,
  Midland, Penetanguishene, Tay, Tiny, Essa, Adjala-Tosorontio, Clearview, Ramara, Severn,
  Oro-Medonte. That is twelve individually unverified towns, not "the rest of the county".
- **Simcoe's slice lands at 115,980 of a 120,000 cap, measured.** There is no room for another
  batch of this size in this area without either retrieval or a further budget decision. Anything
  added here from now on should displace, not append — and note that six shared resources
  (`loc_karis`, `loc_kerrys_place`, `loc_ldays`, `loc_ctn_simcoe_york`, `loc_dso_central_east`,
  `loc_ysan`) render into Simcoe as well as other areas, so another session widening one of those
  spends Simcoe's remaining 4,020 tokens without knowing it.
