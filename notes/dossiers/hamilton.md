# Hamilton — evidence dossier (W0 Part 2 retro sweep, 2026-08-19)

**Status: DRAFT IN PROGRESS.** Modalities 01–04 complete, 05/06 running, critic not yet run.
Sections marked ⏳ are placeholders and will be filled before this dossier is final.

Pool: `notes/w0p2_pool/hamilton/` (committed, uncurated, with hunt records).

---

## 0. The headline ⏳ (counts pending 05/06 + critic)

| | |
|---|---|
| Modalities run | 6 measured + orchestrator browser pass + gap-fill + adversarial critic ⏳ |
| Agents | ⏳ |
| Tool calls (self-reported across the tree) | ⏳ vs E0c's 2,715 baseline |
| Candidates surfaced | ⏳ |
| Corrections found | **15 recorded**, one of them against a *binding standing fact of the whole wave* |
| New rows built | **0** — this session is a research sweep + critic only; no `data/` edits, no golden run |
| Critic verdict | ⏳ |
| Coverage cell settled | **`community_info_211`** — Hamilton's one undispositioned cell, now filled on both heads |

---

## 1. ⏰ The finding that changes other areas, not just this one

**A binding standing fact pasted into every W0 Part 2 finder's task is wrong.**

The inventory told every finder, in every area:
> "United Way Halton & Hamilton dissolved 2026-04-01 — do not cite it as a live body."

**It did not dissolve. It merged.** On 2026-04-01 United Way Halton & Hamilton combined with Brant
United Way, United Way of Haldimand and Norfolk, and United Way Niagara to become **United Way Golden
Horseshoe** (`uwgh.ca`), with **Brad Park**, the former UWHH CEO, as interim president and CEO. Same
office (4210 South Service Rd, Unit 101, Burlington), same phones (905-635-3138 / 1-844-392-7639), and
a **catchment that now explicitly includes Hamilton**: Brant · Haldimand · Halton · Hamilton · Niagara ·
Norfolk.

Evidence: Halton's own CIOC record `hipinfo.ca/record/BTN1902`, last updated **2026-03-31**, carries the
merger verbatim in a former-name field. Corroborated by local news and by the survival of the office,
phone and CEO.

**Why it matters beyond a name.** "Dissolved, do not cite it" tells a family a funder and its funded
programmes are gone. The opposite is true — the body is larger and still serves them.

**The trap that made this hard to see, and it is a method finding.** The legacy site `uwhh.ca` is
**still live**, carries **no merger notice**, is branded "© 2024 United Way of Halton & Hamilton", and
advertises a **future-dated event (2026-09-11)**. Every signal an automated freshness check reads as
healthy. A live Red Book record dated **2026-07-15** and live 211 agency profiles say the same. Only a
curated directory record with an explicit former-name field caught it.
> **A surviving website is not evidence that the organisation behind it still exists under that name** —
> and a stored URL that never breaks is the worst failure shape, because nothing will ever flag it.

**Caught because a finder refused a briefed fact.** Finder 02 hit three live sources contradicting the
standing fact and filed it `NEEDS-VERIFICATION` rather than deciding either way. That is the behaviour
the evidence bar is supposed to produce, and it is worth naming.

⚠ **Wave-level action for the coordinating session** (this dossier cannot do it): re-check the
standing-facts block in every `notes/w0p2_pool/00_inventory_*.md`, `notes/provincial_funder_register.md`,
any Halton or Hamilton row citing UWHH, and any stored `uwhh.ca` URL. **Halton is the most exposed area.**

---

## 2. What verification changed — in both directions

Full evidence in `notes/w0p2_pool/hamilton/00_corrections.md` (15 items, C1–C15). Every item states
what we appear to carry, what the source says, **and how confident I am that it applies to US** —
because W0 Part 1 measured that roughly a third of flagged "corrections" are corrections to the world,
not to us, and applying those blind damages a correct row. **Nothing here has been applied to `data/`.**

### 2a. The corrections most likely to change an answer

| row | what the source says | confidence it applies to us |
|---|---|---|
| `prog_hamilton_housing_emergency_fund` | **Three intake doors, and the ODSP door is not the City.** OW → Housing Services 905-546-4800; **low-income and ODSP → Hamilton Housing Help Centre, 905-526-8100**; **Indigenous residents → Hamilton Regional Indian Centre, 905-548-9593**. Also: "The Housing Emergency Fund **has replaced** the Housing Stability Benefit and Rent Ready programs." | **HIGH** — our whole population is ODSP, and neither named body is carried |
| `loc_oh_athome_hnhb` | The carried **1-866-790-4642 is the PATIENT RELATIONS line**. Intake is **1-833-515-1234**, 7 days, 365 days | **HIGH** — and invisible to every automated check, because the wrong number is live |
| `prog_hamilton_special_supports` | **Three eligibility streams, not one** — OW · ODSP · **low-income 18+ who receive neither**, at the StatCan LIM — with three different item lists and two different application channels | **HIGH** on structure; the item lists are DEPTH |
| `prog_hamilton_home_management` | "a short-term life skills programme that works with people who **have the capacity and ability to perform the tasks independently**", on a **different, lower** income table | **HIGH** on the facts; **MEDIUM-HIGH** that it means Hamilton's `homemaking_support` cell is an absence rather than a fill |
| `prog_hamilton_property_tax_deferral` | **Two programmes** — interest-free increase-only deferral, and full deferral at **4.45% compounding (2026)**. Income **$44,568**; deferrals capped at **40% of assessed value**; deadline the **last business day of February**; **emailed applications no longer accepted** | HIGH on facts, MEDIUM that our row is wrong rather than thin |
| `prog_hamilton_access_to_housing` | **No disability or medical priority category exists**, and the terminal-illness stream says: "**This is not meant for people who may be suffering from a serious chronic condition, illness or disease.**" Also: applicants must be "16 years of age or older **and be able to live independently**" | **HIGH** — families ask this constantly and the generic Ontario answer is misleadingly hopeful |
| ASCY's three lead-agency programmes | **Three different catchments.** Blind-Low Vision → Hamilton, Niagara, Brant, Haldimand-Norfolk · **Early Words → Hamilton only** · Infant Hearing → Hamilton, Brant, Haldimand-Norfolk, Niagara | HIGH — one service area for all three is wrong on at least one |
| `prog_hamilton_snow_clearing_subsidy` | **$225 × 2 = $450**, second instalment gated on an expense log; intake **Nov 1 – Mar 31**; under-65 route is "**a physical disability**"; requires **no other adult in the home physically able** | HIGH on facts, MEDIUM that our row misstates them |
| `prog_hamilton_ats_darts` | "Eligibility … **is not based on a particular disability or income level**." ATS decides, **DARTS is the contractor**; 14 calendar days; **Unconditional / Conditional / Seasonal**; assessor may be a physician, NP, RN, chiropractor, physiotherapist, OT **or MSW** | HIGH — correction if our row implies a diagnosis or income test |
| `prog_hamilton_rcf_subsidy` | Order of operations is inverted from expectation: **the family gets admitted first and the OPERATOR refers to the subsidy**. Admission needs a **Schedule 20 assessment**, 18+, and "**able to maintain personal mobility at the time of admission**" | HIGH; mostly DEPTH, the mobility clause is the correction |

### 2b. A correction to a finder, by the orchestrator
Finder 04 recorded ASCY as the sole lead agency for all three early-intervention programmes — correct —
but summarised them as sharing a catchment. ASCY's own site shows they do not (above). Recorded as C15.

### 2c. Recorded as *not* ours to fix
The City's RCF page still names "**Home & Community Care Support Services**", an organisation renamed
**Ontario Health atHome**. That is a correction to the world; our row already uses the current name.
Worth carrying only because a family reading the City's page will search the dead name.

---

## 3. Verified absences (each with the method named)

1. **The City of Hamilton has NO services-for-people-with-disabilities index.** Method: browser read of
   `/people-programs/inclusion-diversity-equity-accessibility/accessibility-services` (mod 2023-06-14)
   and its whole subtree. Its entire contents are the Multi-Year Accessibility Plan, accessibility
   policies, a feedback form, Barrier-Free Guidelines and a link to the disability advisory committee.
   **Not one service or benefit appears on it.**
   ⚠ **Cross-jurisdiction asymmetry the build must encode:** Toronto's equivalent page is a curated
   programme index and was that sweep's single most productive page. Hamilton's is AODA compliance.
   **"Check your city's accessibility page" is good advice in Toronto and useless in Hamilton** — here
   the programmes live in silos (Financial & Stability Supports · Housing & Shelter · HSR · Recreation ·
   Public Health), which is exactly why a disability-shaped crawl of hamilton.ca under-recalls.
2. **Access to Housing has no disability or medical priority category** (six categories: Special
   Priority, Urgent, Homeless, Newcomer, Youth 16–17, Chronological, plus a Terminal Illness stream that
   explicitly excludes chronic conditions). Method: browser read of the Priority Applications page, all
   accordions.
3. **Hamilton Police Service runs no vulnerable person registry.** Three legs: the service's own site
   and community-programme list read in full; a targeted search returning Halton's and Peterborough's
   registries but not Hamilton's; and `vulnerablepersonsregistry.ca` stating a coverage area (Waterloo,
   Guelph, Stratford, Brantford, South Simcoe) that excludes Hamilton.
   **What exists instead is a find:** *MedicAlert Connect Protect* — see §4.
4. **MyCommunityHub is not a usable purchasing channel for a Hamilton family today.** Method: full API
   enumeration plus browser network capture, not a keyword search — `agencyIds` and Hamilton's `cityId`
   both return `totalCount: 0`; the only "Hamilton"-matching programmes are four Community Living
   Cambridge theatre outings at a Cambridge venue named "Hamilton Family Theatre". Rygiel is registered
   on the platform and lists nothing. (Finder 06.)
5. **No separate Hamilton ADP ministry office.** Method: whole-table read of the ontario.ca ADP parent
   and all 12 device child pages; the only address published anywhere is 5700 Yonge Street, Toronto.
   A source-stated absence, not a fetch-only null. (Finder 04 + sub-agent A.)

### Deliberately NOT claimed as absences
- **Special-needs resourcing / resource consultation in licensed child care.** Six City pages read in a
  browser — the three family-facing child-care pages and all three EarlyON provider pages — and **no
  programme and no contracted agency is named anywhere**. But the service demonstrably exists in some
  form (a **Resource Consultant** attends EarlyON "Ask a Professional" sessions), so the honest finding
  is **"not published", not "not there"**. → phone ledger H3, with a named contact.
- **`earlywords.ca`.** Two independent transport-level failures ("Socket is closed"; browser navigation
  denied), no HTTP status at all — and ASCY's own live page publishes Early Words' address, two phones,
  a fax and an email. **The site is unreachable; the programme is live.** Do not store the domain.

---

## 4. The best structural facts the sweep produced

**(a) A programme chain no directory states.** Hamilton's Special Supports item list funds a
**"Medicalert bracelet"** for Ontario Works clients. Hamilton Police's **MedicAlert Connect Protect**
gives officers *"direct 24-hour access to a registered MedicAlert member's photo, identity and medical
information"* for *"children and adults living with autism, seniors affected by dementia, and others
living with cognitive disorders"*, explicitly **regardless of age**. So a Hamilton family on OW with a
child who wanders can have the safety mechanism **paid for by the City and activated by the police** —
and neither programme's page mentions the other. This is the sweep's strongest argument for carrying
operational item-lists rather than programme summaries.

**(b) The City publishes an accessibility rating for every subsidised supportive-housing bed — and the
aggregate is damning.** Of the **44 Residential Care Facilities in the subsidy programme** (out of 70+
in the city), exactly **one is rated "Fully" accessible** — Residence on Aikman, and it is 55+ — about a
dozen are "Limited", and the rest are "Not Accessible". **Hamilton's subsidised supportive-housing stock
is effectively closed to wheelchair users under 55**, stated by the City's own data, and no directory
says it. (Eight of the 44 are operated by a single operator, Kelly's Residence.)

**(c) Three of the City's own pages route ODSP recipients to an organisation we do not carry.** The
Hamilton Housing Help Centre appears as the Housing Emergency Fund's ODSP door, as "Hamilton's Tenant
Helpline" on the RCF resource list, and via its own site. Three independent namings, zero coverage.

**(d) The seasonal calendar is the thing families get wrong.** Camp Kidaca 2026/2027 registration opens
**2026-09-16/17**, but the **1:1 inclusion-support waitlist for the following summer opens the preceding
January**. A parent who waits for camp registration has already missed the support waitlist. Similarly:
the Special Supports **air-conditioner window is June 1 – September 30** (open now), the **snow-clearing
window is November 1 – March 31** (closed now), the **COHB renewal deadline is September 1**, and the
adapted-swim **1:1 support programme is suspended over the summer** because staff are redeployed to
Camp Kidaca. None of this is visible in a programme summary.

---

## 5. Method findings (candidates for the runbook)

1. **⚠ The browser assignment for this area was based on a false premise, and the correction is the
   reusable part.** The task assigned hamilton.ca to the orchestrator's browser because it "WAF-blocks
   fetch-only agents". **It blocks on USER-AGENT.** `curl -A "<a desktop Chrome UA>"` returns 200 with
   full server-rendered Drupal 10 HTML *including accordion bodies*. Two finders established this
   independently within the hour. The runbook already says *a 403 on a gov host is usually bot-blocking,
   not death*; extend it: **before assigning a browser, spend one probe on a normal User-Agent.**
   Cost of not doing so: ~50 orchestrator tool calls spent obtaining content a header would have served.
2. **A full mega-menu is a one-call IA harvest, but it is not an enumeration.** `querySelectorAll('a')`
   on hamilton.ca's home page yields **1,487 unique navigable paths**; the sitemap holds **5,024**.
   Both are useful and they answer different questions — what a person can reach by clicking, versus
   what is published. Say which you mean.
3. **Same-origin `fetch()` from an already-loaded page pulls many pages per tool call** and returns
   accordion-hidden content. `article.innerText` on the Special Supports page is 2,199 characters;
   `innerHTML` is 32,246, and the difference is the entire benefit menu.
4. **Before establishing a community index's search cap, check whether it publishes open data.** The
   whole `community_info_211` question was answered by downloading the Red Book's ArcGIS FeatureServer
   (5,508 raw rows → 1,564 records, paged, nothing truncated) rather than by measuring a keyword cap.
   A full export beats the best taxonomy dump and is the only provably complete route. **The brief's
   "establish ITS cap empirically" step correctly has no answer here.**
5. **eScribe council archives have an undocumented JSON API**, and its `type` parameter must be the
   **plain-English committee name** — the GUID forms return `{"Meetings":[],"TotalCount":0}`, a silent
   empty rather than an error. (Found by finder 03's sub-agent; the silent-empty is the dangerous part.)
6. **The ADP vendor/authorizer registries are machine-readable open data** on `data.ontario.ca`, dated
   in the filename (`*_march_2026.csv`), schema `Vendor, Device, Address, City, Postal Code, Telephone,
   E-mail`. A whole-file enumeration, no search needed. **Recommend adopting the 12 datasets as standing
   `layer1-refresh` sources** — filename dating makes drift detectable by re-running `package_show`.
7. **Bot-detection was hit and not bypassed, twice, and that is recorded rather than worked around.**
   The live Red Book (`redbook.hpl.ca`) is behind a Sucuri WAF that 403s curl, WebFetch and `r.jina.ai`,
   and presents a human-verification button in a real browser. Neither the finder nor the orchestrator
   clicked it. The consequence is stated in the disposition rather than hidden: the open-data export is
   **near-complete, not complete**, and an absence measured only against it is not a verified absence.

---

## 6. The `community_info_211` cell — settled, both heads

Full evidence: `notes/w0p2_pool/hamilton/00_community_info_211_cell.md`.

1. **The local directory is the Red Book of Community Information, operated by Hamilton Public Library**
   (`redbook.hpl.ca`, `redbook@hpl.ca`), on **Drupal 8/Pantheon** — *not* OpenCIOC and *not* the
   Findhelp stack, so both platform guesses in the shared brief were wrong for Hamilton. Successor to
   **Information Hamilton**, which served the city from 1970 and wound down in early 2019. **No United
   Way dependency.** Currency: mirror last modified **2026-08-17**; 1,005 records carry a 2026 stamp.
   Federated with 211 — it carries records maintained by Findhelp (39), Community Navigation of Eastern
   Ontario (16), ON211 (3) and Contact Brant (2).
2. **The 211 body that answers a Hamilton call is 211 Central South, operated by INCommunities** —
   2-1-1, or 905-682-6611 / 1-800-263-3695, 24/7/365, 150+ languages; catchment *"Niagara, Hamilton,
   Haldimand-Norfolk, Brantford-Brant, Guelph-Wellington, Halton and Waterloo Regions"*.
   **`211central.ca` — the instance Toronto's build shipped as `loc_findhelp_211_central` — serves
   Toronto, Durham, Peel and York, and NOT Hamilton.** `hamilton.211centralsouth.ca` is NXDOMAIN.
   So a single "call 211" answer is fine; a single **directory** answer is wrong.

**Open, and bounded rather than unknown:** HPL's 2018 announcement said the Red Book held "more than
4,000 records"; the export holds 1,564. Rygiel Supports is present in the **live** index
(`redbook.hpl.ca/node/36466`, seen via search indexing) and **absent from the export**, and the live
site still serves legacy `…/redbook/record/HAM####` URLs the export does not contain. Reading: the
export is a subset. → phone ledger H1.

---

## 7. Candidate layers found, not yet built ⏳
*(to be completed once 05/06 and the critic land — see the pool extracts for the full set)*

---

## 8. What is NOT done, and why ⏳

---

## 9. Timings and cost ⏳
