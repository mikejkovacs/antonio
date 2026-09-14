# London batch 1 — EDITs, merge notes and named gaps

Authored 2026-08-28 from `notes/w1_pool/authoring/london_batch1_INPUT.csv` (84 verified rows).
Output: `london_batch1_programs.csv` (38 rows), `london_batch1_local_resources.csv` (48 rows).

---

## 1. EDIT verdicts

**None.** All 84 input rows carried `SHIP-WITH-CORRECTION` (77) or `SHIP-THIN` (7). No row folded
into an already-carried row, and `grep -i` against `data/programs.csv` and
`data/local_resources.csv` found **no existing London or Middlesex row of any kind**. Every row in
this batch is new.

Near-misses checked and cleared:

| Candidate | Existing row that looked like a collision | Verdict |
|---|---|---|
| Epilepsy Southwestern Ontario | `loc_epilepsy_sco` — Epilepsy **South Central** Ontario (Hamilton) | Different organisation. New row `loc_epilepsy_swo`. |
| Challenger Baseball London | `prog_hamilton_challenger_sports`, `prog_challenger_baseball_barrie` | Different leagues, different areas. New row. |
| Cheshire Independent Living Services | `loc_capability_support_services` (Hamilton, matches the string "Cheshire" in its notes) | Different organisation. New row. |
| Community Legal Services (Western Law) | 7 rows named "Community Legal Services" in other areas | Different clinic. **Must be disambiguated as "Western Law" if ever shortened** — generic-name collision risk is high. |

---

## 2. Rows merged during authoring (14 inputs → 6 rows)

The pool carried the same body under several candidate ids. Merging was required, not optional —
duplicate authoring is a measured ~18% defect.

- **L001 + L098** → `prog_london_play_your_way_fund`. Same programme; L001 is the public page and
  L098 is the governing council policy CPOL.-140(b)-200. L098's clause 4.11 tail closed L001's
  open question ("ODSP/OW recipients are **automatically eligible**").
- **L044 + L077 + L167** → `loc_crest_support_services`. One organisation, three candidate rows,
  one of which reached the register with the literal name "CANDIDATE 15 (completed)" and an empty
  catchment field.
- **L047 + L192** → `loc_regional_support_associates`. L194 (Enhanced Specialized Services) stays
  a separate **programme** row.
- **L057 + L165** → `loc_cscn`. The "Need Help Now?" urgent line is an arm of CSCN, not a body.
- **L061 + L169** → `loc_cpri`. The Dual Diagnosis Behaviour and Anxiety Clinic is one of twelve
  named CPRI programmes and is folded into the institute row.
- **L008 + L106** → `loc_middlesex_community_navigator`. Two candidate ids, one County service.
- **L156 + L198** → `loc_community_living_london` (plus `prog_london_cll_summer_leisure`, below).

---

## 3. Rows authored on a verifier's explicit instruction (not in the pool as their own candidates)

- **`prog_london_cll_summer_leisure`** — Community Living London's Summer Leisure Program,
  a specialised day camp for children and teens with developmental disabilities, 1:2 ratio,
  Junior site 7–13 and Senior site 14–20, **$40/day**. Surfaced inside the CLL community-services
  list and the April 2026 Family Support newsletter; the verifier wrote *"Author it as its own row."*
- **`loc_reporton`** — the provincial anonymous-reporting line for abuse or neglect of an **adult
  with a developmental disability** (1-800-575-2222 / TTY 1-844-309-1025 /
  reportONdisability@ontario.ca). The verifier wrote *"should be its own row, not a footnote."*
  Authored as `jurisdiction=provincial_on`, `geography_type=province`, empty `serves_municipalities`.
- **`prog_mpac_disability_property_tax_exemption`** — authored **provincially**, with empty
  `serves_municipalities`, on the verifier's explicit instruction: *"it is not a London-area row at
  all. Build it provincially and let every area inherit it."*

---

## 4. ⚠ REQUIRED CROSSWALK ADDITIONS — blocking an honest OW answer

`data/geography_crosswalk.csv` carries **no row for Munsee-Delaware Nation and no row for Oneida
Nation of the Thames**. The crosswalk holds exactly nine London-area rows — `London` plus the eight
Middlesex lower tiers — and no First Nation. **Both Nations run their own Ontario Works offices**,
and Oneida runs a parallel home-care system.

Two rows in this batch expose it and cannot fix it:

- `loc_munsee_delaware_ow` — the Nation's own OW office, which also administers a **Transitional
  Support Fund** for utility and rent arrears, and whose page states that **ODSP** recipients (not
  only OW recipients) get discretionary benefits *through this office*. A Munsee-Delaware member on
  ODSP who walks into the County of Middlesex's or the City of London's discretionary-benefits
  counter is at the wrong counter.
- `loc_chippewa_transit` — the Chippewas of the Thames / Oneida commuter bus into London.

**Interim treatment, and it needs a reviewer's eye.** Both rows carry `serves_municipalities` set
to all nine **as a retrieval key only**, with `geography_type=custom`, a `service_system_region`
naming the Nation, and a `plain_language_summary` and `notes` that open by stating the row is *not*
a County or City service and that the Nation is *not* part of either. That is the least-bad option:
leaving the field empty makes the correction invisible to a family in the area, and naming the
neighbouring townships would read as "Munsee is part of Southwest Middlesex", which rule 3 forbids.
**Once the spine carries the two Nations, both rows should be re-pointed at their own crosswalk
rows and the retrieval-key note removed.**

---

## 5. Named gaps and phone-ledger items produced by this batch

Each is written into the relevant row's `notes` as a gap, not glossed.

| Item | Row | Number to call |
|---|---|---|
| Is CMS Dental Hygiene still attending Strathmere Lodge? (the Lodge's Aug 2026 newsletter does not mention it) | `loc_cms_dental_hygiene` | 519-245-2520 |
| Does the TVCC **Strathroy** satellite still run tykeTALK? (the directory record has been deleted; archive-only evidence stamped Feb 2024) | `loc_tvcc_strathroy`, `prog_london_tyketalk` | 519-245-0999 / 519-663-0273 |
| All Kids Belong **age range** — unpublished in four places checked | `prog_london_all_kids_belong` | 519-434-6848 ext. 270 |
| County of Middlesex **Middlesex Supports Program Guidelines** — referenced in the funding agreement, published nowhere. If a disability stream exists it is in there. | `prog_middlesex_supports_program` | 519-434-7321 |
| County of Middlesex **Burial Assistance Fee Schedule** — the maximum is "prescribed" but not published | `prog_middlesex_burial_assistance` | 519-434-7321 |
| Passport **administration fees** — unpublished at Family Service Thames Valley, Salvation Army London Village and Hutton House. The fee comes out of the family's allocation, so this is invisible money. | `loc_family_service_thames_valley`, `loc_salvation_army_london_village` | 519-433-0183 / 519-455-4810 |
| CNIB Transit Pass **application counter** — the City report does not name it | `prog_london_cnib_transit_pass` | CNIB London 519-685-8420 |
| Merrymount **cost** — not stated on any page read | `loc_merrymount` | 519-434-6848 ext. 253 |
| Humana **Parkhill route** — no route into the Therapeutic Care Residence is published on either side | `loc_humana_community_services` | 519-435-1099 |
| GOADogs **cost** — not published anywhere, including on the recovered Programs page. Do not imply the dog is free or not free. | `loc_goadogs` | 519-670-1809 |
| Challenger Baseball London **ages** — site says only "youth" | `prog_london_challenger_baseball` | Challengerlondon@gmail.com |
| SWOMFRC **second phone number** (5196605275 in CFMWS's locations dataset vs 519-660-5366 on the contact page) and an uncorroborated second site at 650 Catherine St N, Hamilton | `loc_swomfrc` | 519-660-5366 |
| London Middlesex CSS **central intake number** has one witness (the directory record) and does **not** appear on Cheshire's own site | `loc_london_middlesex_css` | 519-439-4246 ext. 310 (fallback) |
| Reach Out's **rural-Middlesex-youth transport** — one backend only; not on Reach Out's own pages | `loc_reach_out_247` | 519-433-2023 |
| **CCFL francophone shuttle** for medical appointments and groceries — appears nowhere else in the sweep, but only on a page whose body is four years stale. Not shipped as a row. | lead only | 519-854-4130 |
| RSA **Enhanced Specialized Services streams** — the eligibility list and the three streams are switched off in the page builder (`[vc_row disable_element="yes"]`) and are **not visible on the live page**. The shipped content is authentic RSA copy read from the CMS. Confirm by phone before telling a family the streams exist. | `prog_rsa_enhanced_specialized_services` | 1-800-640-4108 |
| City day camp **"intent to register"** process — mentioned only in the negative; neither steps nor deadline are published anywhere loadable. A family that misses it may lose the supported spot. | `prog_london_day_camp_inclusion` | inclusiondc@london.ca |
| LTC page's **Seniors' Public Transit Tax Credit** block (a provincial credit "introduced in July 2017") — deliberately **not shipped**. Could not be confirmed as still claimable, is 65+ only, and publishing a possibly-repealed credit is a live harm. | `prog_london_ltc_fares_concessions` | open question |

---

## 6. Leads surfaced by this batch that belong to another owner

These are real and evidenced, and each is outside this batch's scope. Recording them so they are
not lost.

1. **CPRI "Homeshare for children with multiple disabilities"** — a government-operated
   home-sharing arrangement for children with multiple disabilities *"who aren't able to remain with
   their own families"*, listed on ontario.ca's own related-information block. It appears nowhere in
   Layer 1. **Author it as its own candidate.**
2. **Federal Excise Gasoline Tax Refund** — a real federal refund for people with a permanent
   mobility impairment, named in LIFE*SPIN's video series, surfacing almost nowhere. **Layer 1
   census lead.**
3. **CSCN Children's Services: Complex Special Needs Funding** and **Future Ready** — two named
   MCCSS-funded children's programmes, neither in the register, and both are exactly what a
   caregiver of a disabled teenager is looking for.
4. **Women's Rural Resource Centre of Strathroy & Area** — 145 Beech Street, Strathroy N7G 1K9;
   crisis 1-800-265-5390, general 519-246-1526; *"services for individuals and families impacted by
   violence against women in Middlesex County"*; disability hook not found. Its metadata was
   swallowed by an extractor merge into the Day Break row (see §7) and should not be lost.
5. **Middlesex Community Living** — the county's own Community Living association, serving
   *"Strathroy and the northern and western areas of Middlesex County"*. Named in this batch as the
   county-side counterpart to Community Living London; not authored here.
6. **Neighbourhood Legal Services London and Middlesex (NLSLM)** — the ODSP / Social Benefits
   Tribunal clinic for this area, and the *only* one. Named in `loc_cls_western_law`'s notes as the
   correct referral for an ODSP denial; not authored here.
7. **FSTV "Family Services" and "Individual Services"** under Developmental Services — two more
   candidates not in the register.
8. **Middlesex County Connect** — the County's inter-community transit. Its facts are distributed
   across three pool rows in this batch and are carried inside `prog_middlesex_library_bus_pass`
   and `loc_middlesex_accessibility` rather than in a standalone row, because **L015 (the County
   Connect / Community Supports candidate) is not in this batch** and authoring it here would risk
   duplicating another batch. **If a County Connect row is authored elsewhere, it must carry:**
   $5.00 one-way flat on Routes 1–3; Route 4 distance-fared $5–$20 (London–Komoka–Mount
   Brydges–Strathroy–Sarnia); a 30-day pass at $120, **app-only purchase** through Blaise Transit,
   non-refundable and non-cancellable; exact change, drivers carry none; children 12 and under must
   be accompanied; **support persons, children 5 and under, and veterans ride free**; and the
   capacity constraint that appears only in the County's Joint Accessibility Plan — *"Each of the
   two busses are wheelchair accessible with high floor ramp access, with **2 wheelchair seats per
   bus**"*, contracted to Voyago, service animals welcome on all buses.

---

## 7. Source and pipeline defects recorded in row notes

Carried so the next pass does not re-derive them.

- **`london.ca` 403s a default user agent** — a Chrome UA clears it. (Confirmed by the finder's
  sitemap enumeration of 3,570 URLs.)
- **`middlesex.ca` ROT13-obfuscates every email address on its web pages** as the literal string
  `@email`, with the real value in a `data-mail-to` attribute using `/at/` and `/dot/` separators.
  A scraper reading rendered text records "@email" and silently loses every County email address.
  The County's council PDFs publish the addresses in the clear.
- **Three Middlesex-area bodies use three different email-obfuscation schemes.** Method note for
  the whole area.
- **`crestsupportservices.ca` returns HTTP 525** (real Cloudflare SSL failure) — never store the
  `.ca` as a website. **But both published mailboxes are on `.ca`.** Store `.com` as the site and
  `.ca` as the email domain, or the next agent will "fix" the addresses.
- **`cscn.on.ca` collapses deep links to the root.** `cscn.on.ca/en/passport-program/` returns 200
  and redirects to the cscn.ca home page. The working page is `cscn.ca/passport-program-1`.
- **`swomfrc.ca` is a parked ad page** (200, 581 bytes, "This site is under development") while
  `programs@swomfrc.ca` is a live mailbox. The email is good; the URL is not.
- **`goldenopportunity.ca` is a parked lander** (114 bytes, JS redirect). The working domain is
  `goadogs.ca`. And `/html/programs.html` was a **false absence** — the real path is
  `/html/programs.HTM` with an **uppercase extension**, 200 / 36,715 bytes, linked from every page's
  nav. Method note: on hand-built static sites, try the uppercase extension before recording a 404.
- **`rhac.ca` fails TLS**; use `hivaidsconnection.ca`.
- **`hivaidsconnection.ca` has SEO spam injected inside its own page bodies**, confirmed live in two
  places (an online-casino sentence inside the "Our Mission" paragraph, and a fabricated paragraph
  with an essay-mill link between the Transitional Care and Respite Care sections). **Never quote
  those pages verbatim without a human reading what is being quoted.**
- **`regionalsupport.on.ca/eng/`** — the URL CNSC publishes for its own South West accountability
  agency — times out on http and 404s on https. Never store it.
- **`ontario.ca/page/child-and-parent-resource-institute`** (without the `-cpri` suffix) 404s. The
  suffix is load-bearing.
- **404s carrying large bodies of chrome, which defeat a byte-floor liveness check:**
  `autismdogservices.ca/apply/` = 404 / 115,906 b (largest measured this wave);
  `cfmws.ca/southwestern-ontario/support-to-families-with-special-needs` = 404 / 231,496 b;
  `law.uwo.ca/current_students/.../community_legal_services/index.html` redirects to a 404;
  `cfmws.ca/southwestern-ontario/locations` = 404 / 24,627 b.
- **`familyinfo.ca` record 172662 (TVCC Strathroy) has been deleted** — the live URL, the newer
  slug and the bare id all 404. Wayback-recovered only.
- **The County's Long Term Care page publishes the Warden's email as `sclarke@middesex.ca`** — a
  misspelling of the County's own domain. Do not carry it.
- **Middlesex Centre's own application form gives the recreation email as
  `recreation@middlsexcentre.ca`** (missing an `e`) in its submission instructions, against the
  correct address in the same document's footer. A family copying it will bounce.
- **LTC's Support Person application still reads "Return the completed application to
  `<transit system>`"** — an unfilled template placeholder that survives into the July 2026 revision.
- **`southwesthealthline.ca` and `eriestclairhealthline.ca` serve the same record ids from the same
  backend.** One witness on two hostnames is **not** two witnesses.
- **Extractor defect, recorded because it nearly caused a wrong rejection:** pool row L084 (Day
  Break) carried a `confidence` note reading *"high it exists...; **low that it is in scope. Verdict:
  LEAD**"* — that note belongs to the **Women's Rural Resource Centre of Strathroy & Area**, the next
  block in the finder file. Day Break's own finder note carries no such doubt. See §6 item 4.
- **Community Living London's Social Sexual Awareness Classes have no page of their own** — the
  programme is one line inside a JSON-embedded list on `/community-services`, and `cll.on.ca`'s
  complete 125-URL sitemap contains no match for `sexual`, `relationship`, `dating` or `consent`.
  No URL-, sitemap- or text-extraction sweep can find it.
- **RSA's Enhanced Specialized Services content is switched off in the page builder** — see §5.
- **`epilepsyswo.ca` footer reads "Copyright © 2024"** while the site's own WordPress REST API shows
  pages modified through 2026-08-17. **A footer year is not a currency signal in either direction.**
- **`goadogs.ca` is the mirror image** — every footer reads "Copyright 2007", the site is NetObjects
  Fusion 8, the newest news item is 2014, and the events page carries 2026 dates. **A dead-looking
  site for a live organisation is as costly as the reverse**, and an automated freshness pass would
  prune it.

---

## 8. Dated facts that had to be re-phrased to survive their date

Every one of these is written into the row so it reads true in both windows.

- **Thames Centre Playground Camp** — the 2026 season **ended 21 August 2026**. Written as "runs
  each year; the 2026 season ran 29 June to 21 August and the calendar is posted in spring".
- **Challenger Baseball London** — registration for 2026 is **CLOSED and FULL** and the eight-week
  season that began 26 May 2026 has finished. The *league* is alive; its *season* is over. Both
  halves are in the sentence.
- **SARI Therapeutic Riding** — the published 2025/26 fee schedule has **fully elapsed** and the
  2026/27 schedule is not yet posted. Fees are carried as "the fee schedule on the site is the
  2025/26 one; confirm the current season".
- **City/County agency agreements** — the predecessor agreements ran to 31 December 2025; the new
  four-year agreements were passed 14 October 2025 and are **in force now**. Never "the agreements
  expire 31 December 2025".
- **CNIB Transit Pass** — running today at $10/year; the April 2026 review recommended that staff
  *bring back options*. **No change has been approved.** Must not read as "the pass is being cut".
- **Middlesex Supports Program** — 30 September 2026, 31 December 2026 and 31 March 2027 are all
  future; and they are the **service provider's reporting deadlines, not a family's application
  deadlines**.
- **Autism Dog Services** — "closed to new autism service dog applications as of 19 August 2026,
  with no reopening date published". Never a permanent closure, never open. And the closure is
  **scoped**: the Facility Dog Program **is** accepting applicants.
- **CLS Western Law** — its only currency anchor ("Notarial services will be available as of June
  2026") has **expired and now points the other way**: a notice still promising June in late August
  is evidence the page is unmaintained. Not carried as currency; not carried as a coming service.
- **Play Your Way Fund** — income bands phrased as "built on the 2024 After-Tax LICOs", not "the
  2024 bands".
- **City of London Accessibility Plan 2022-2026** — in its **final year**, not expired. "The current
  multi-year plan runs to the end of 2026", and expect a successor within months.
- **Middlesex Joint Accessibility Plan 2022-2027** — "the current joint plan runs to 2027", not
  "expires 2027". The AODA's own "accessible by 2025" target, quoted inside it, has passed and must
  not be repeated as a forward-looking promise.
- **Meals on Wheels London summer hours** — "Friday hours are shortened to 2 pm from the last Friday
  in June until Labour Day", which reads true in both windows.
- **Salvation Army Activity Night** — "runs Wednesday evenings from September to June, so it is not
  sitting in July or August".
- **DSO 2025-2026 Year In Review** — a fiscal year that has ended; flag for the freshness pass.
- **Merrymount / Merrymount AKB 2025-2026 annual report** — a fiscal year that is **still running**.
- **London Blizzard** — "the season fee is $500, or $450 if paid in full before 17 September 2026",
  not "early bird ends September 17".
- **SWOMFRC AGM 21 September 2026** — "scheduled for", not past.
- **Strathroy-Caradoc Snow Angels** — the October 2025 posting is the most recent pre-season one and
  no 2026-27 posting had appeared. Written as "ran the programme in the 2025-26 winter and its
  registration form is live; call to confirm the coming season".
- **Fanshawe CICE** — "the September 2026 intake is currently open; the September 2025 intake is
  closed", paired with the recurring 1 February application-timing criterion.

---

## 9. Two rows shipped as provincial, deliberately

`prog_mpac_disability_property_tax_exemption` and `loc_reporton` both carry an **empty
`serves_municipalities`** and are not London-area rows. They reached Layer 1 through this sweep
(Adelaide-Metcalfe's tax page routes to MPAC; CSCN publishes ReportON) and shipping either as a
London row would duplicate it and imply a local entitlement that is province-wide. Flagged here for
whoever owns provincial Layer 1.
