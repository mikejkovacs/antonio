# York — CORRECTIONS proposed by FINDER 08 (THE GAP-FILLER)

⚠ House rule applied: **every claim below is diffed against the row as it actually stands in `data/`,
with the carried field quoted beside the claim.** Three correction claims were already refuted on this
run because the row said it better than the correction did, so I checked first and I have marked the
one place I could not.
**I did not edit anything under `data/`.**

---

## C1. ⭐ `prog_york_home_repair_program` — THE ROW PRESENTS A DEAD PROGRAM AS LIVE. Highest-severity item in this file.

**What the row carries today** (`data/programs.csv`, `last_verified_date` **2026-06-23**,
`confidence` **medium**):
- `plain_language_summary`: *"If you own your home in York Region and need to make it safer or more
  accessible — grab bars, a ramp, a bathtub-to-shower conversion, a stair lift, or an urgent repair
  like a failing furnace — **this program gives eligible low- and moderate-income homeowners a grant
  (not a loan you repay)** to cover the work."*
- `typical_annual_value_high`: **5000** · `typical_annual_value_notes`: *"Council-set grants up to
  $5,000 for accessibility modifications or critical home repairs. Income and home-value thresholds
  are indexed annually, so current exact figures are not published on the live landing page."*
- `overview_url` = `eligibility_url` = `apply_url` = `action_url` = **`https://www.york.ca/support/housing/`**
  — all four the same generic hub.
- `funding_period_rules`: *"Continuous budget; **applications accepted year-round**; pre-approval of
  quotes mandatory before work starts."*
- `notes`: *"…Continuous intake; pre-approval before work. Access York 1-877-464-9675. Current indexed
  figures not published — confirm with Housing Services."*

**The claim:** the program is **not live**, and the row's four URLs point at a hub that does not name
it. Established on three independent enumerations, none of them a guessed URL:
1. **`https://www.york.ca/sitemap.xml` (pages 1 + 2), `lastmod 2026-08-19T10:00:11-04:00` — all 3,292
   URLs dumped.** No home-repair/renovation/home-modification page exists. The `/support/housing/`
   subtree is fully enumerable from it and contains no such child.
2. **The Region's `/resource/` document index, 582 documents**, enumerated from the same sitemap — no
   home-repair form, policy, guideline or fact sheet.
3. **York Regional Council's own "H" Subject Index for the whole term, "Nov. 17, 2022 to Jun. 25,
   2026"** (eSCRIBE DocumentId 51290, 29 pages) — **no "Home Repair Program" entry.** Under H it lists
   *Home Now · Housing Accelerator Fund · Housing Affordability Resource Program · Housing Provider
   Loan Program · Housing Solutions: A place for everyone · Housing York Inc.*
   Plus: a keyword pass over the **1,186 report titles** I enumerated from all 87 Council/committee
   agendas 2024–2026 returns nothing, and eSCRIBE full-text search for the exact phrase
   `"Home Repair Program"` across the entire portal returns **one record — the Committee of the Whole
   agenda package of 2023-04-13**, and nothing since.

**⚠ WHAT I AM NOT CLAIMING:** I did not find a Region source that says the program ended, and I have
no termination date. Finder 05 separately showed the only two Wayback captures of `york.ca/homerepair`
(both 2024-05-18) were **already 404**.

**PROPOSED EDIT (for the row build, not applied):** move the row to an ABSENCE/discontinued shape —
keep the entity so a family who has heard of it gets a true answer, drop the four dead URLs, and say
plainly that York Region no longer publishes a home repair or home-accessibility grant and that the
live routes are provincial/federal (OHVMP via March of Dimes, ADP, Home Accessibility Tax Credit).
**Do NOT keep `typical_annual_value_high 5000` and `"applications accepted year-round"` as live facts.**
→ one PHONE call (Access York 1-877-464-9675) to date the ending.

---

## C2. `prog_york_play` — the row's siblings and the ACSD auto-qualifier

**UNVERIFIED-AGAINST-ROW in part.** I read the row's `name`/`short_name` only (*"Recreation Subsidies
(PLAY) — York Region"* / *"York PLAY"*) and did not diff its full text against my evidence, because
**finder 05 already owns this correction** (its block on the two camp streams and the ACSD
auto-qualifier). I am not duplicating it. **What I add is only the cross-program pattern:** ACSD is a
named direct key in **four** York programs — Healthy Smiles Ontario, PLAY + camp subsidies, the OW
Adult Dental Program, and now (C3) funerals and burials. That belongs in the York area prose, not in
any one row.

---

## C3. `loc_york_community_health_services` — three additions, each with a document behind it

**What the row carries today:** `loc_york_community_health_services`, *"York Region — Community and
Health Services (Income Support / Access York)"*, kind `program_administrator`. (Full field text not
diffed line by line — I read the inventory entry, not the CSV row, so treat the *phrasing* of any
overlap as **UNVERIFIED-AGAINST-ROW**; the three facts themselves are sourced.)

1. **The appeal rule, in York's own words** (`york.ca/support/ontario-works/appealing-decisions`,
   LOADED-OK): *"**You cannot appeal an eligibility decision for a benefit that is discretionary.**"*
   plus *"**You have 30 days** from the day the eligibility decision was made to file a request for an
   internal review."* — this is the mandatory-vs-discretionary distinction that decided the Toronto
   answer, stated locally, with the clock.
2. **The delegated-authority mechanism** (CIF report, COW 2026-04-09, eSCRIBE 49390): *"As authorized
   by Council, **the Commissioner of Community and Health Services approves all projects and
   allocations**."* — i.e. York's community-agency funding changes without a public Council report.
3. **A dated horizon:** *"**Current funding contracts will end by December 31, 2026.**"*

---

## C4. `loc_loft_community_services` — a SECOND LOFT service in York the row does not name

**Carried field, quoted from the inventory/orchestrator pass:** the row was already corrected today
(orchestrator §B4) for the routing error — York routes via **YSSN Streamlined Access**, not The Access
Point. **UNVERIFIED-AGAINST-ROW** on the CSV text, since that correction may not yet be applied.

**What I add:** York Region Public Health publishes a live page for the **LOFT Crosslinks Street
Outreach Van** (`https://www.york.ca/support/street-outreach`, LOADED-OK) with an operating schedule
and a dispatch number the row does not carry: **1-866-553-4053, or text 416-274-4972**, *"Seven days a
week from 2 p.m. to 9 p.m. excluding STAT holidays."* Staff *"can include: mental health workers, harm
reduction and outreach workers, peer support workers, housing outreach workers"*; *"no cost to
eligible clients"*.
⚠ **Currency flag, not a correction:** sub-agent A found *"Crosslinks Street Outreach"* ($410,751) in
York's **2024** Community Investment Fund recipient table and **not** in the 2025 table, while this
Region page is live. → NEEDS-VERIFICATION before the phone number ships.

---

## C5. Media-release ferry hours are WRONG by 30 minutes — prefer the council memo

**Not a row correction — a correction to the evidence another finder collected.** The orchestrator's
§B9 quotes the 2025-10-29 media release: *"The island is serviced by a ferry that operates from
**6:30 a.m.** to 11:30 p.m."* The **council memo behind that release** (Commissioner of Community and
Health Services, 2025-09-25, eSCRIBE DocumentId 48012) says: *"The ferry is operational daily between
**6:00 a.m.** and 11:30 p.m."* **Use 6:00 a.m.** if the hours are carried in prose.

---

## C6. ⚠ RUNBOOK FLAG (not a row) — `ldayr.org` is a hijacked domain

Sub-agent A reports that **`ldayr.org` now serves a Turkish casino site**; the Learning Disabilities
Association of York-Simcoe's real domain is **`ldays.org`**.
**I checked `data/` myself: `grep -rn "ldayr" data/` returns nothing**, so **no Antonio row cites it**
and there is nothing to fix. Recorded so a future pass that finds the old URL in an external directory
does not repoint a row onto a hijacked host. (I did not independently verify the hijack; it is
sub-agent A's observation.)

---

## C7. ⚠ A METHOD CORRECTION to sub-agent A's own file

`08_sub_a_grants.md` states that **"eSCRIBE has no public search endpoint, so document discovery had
to run through WebSearch and is not exhaustive."** **That is wrong.** eSCRIBE exposes
`GET /GetSearchData.asmx/GetSearchMeetingData` (full-text, across every document in the portal) and
`POST /MeetingsCalendarView.aspx/PastMeetings` (complete meeting + attachment enumeration) — both
answer to plain `curl` with a browser UA. See `08_gapfill_hunt.md` §0. **Sub-agent A's coverage of the
Council record should therefore be treated as a sample, not an enumeration**, and its "could not
settle whether a Region purchased-services list exists" is re-openable cheaply.
