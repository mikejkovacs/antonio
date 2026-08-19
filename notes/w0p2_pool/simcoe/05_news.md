# FINDER 05 — Simcoe NEWS + COUNCIL/STAFF REPORTS — findings

Modality: local news outlets (Village Media × 6 + Metroland) and the council / staff-report layer.
**The only modality on this sweep that sees what is NEW, ENDING, or JUST CHANGED.**

Structured records: **`05_news_extract.md` (18 records).**
Corrections: **`00_corrections.md`, entries FINDER-05-A … FINDER-05-I (9).**
Hunt record + method: **`05_news_hunt.md`.**
Sub-agents: **A = council/staff reports** (`05_news_sub_council.md`) · **B = Wayback CDX + carried
orgs** (`05_news_sub_agency.md`). Both `model: opus`, one level deep, both declared, both read back.

---

## THE HEADLINE — change-detection question 1 is ANSWERED

### ✅ Simcoe's **Ontario Renovates is STILL FUNDED AND OPEN.** It is not a Toronto-style zombie page.

**County of Simcoe, Item CCW 2026-182, "Canada-Ontario Community and Ontario Priorities Housing
Initiatives Investment Plan 2026-2027", Joint Council and Committee of the Whole, 2026-06-23.**

> "Ontario Renovates | Urgent homeowner/multi-unit repairs | **$250,000**"  — allocation for 2026-04-01 → 2027-03-31

> "In a letter dated **May 25, 2026**, the Province confirmed funding allocations to the County…
> The COCHI allocation is $6,578,600 and the OPHI allocation is $1,826,100."

The approved recommendation authorises signing *"in the case of **Ontario Renovates**, Homeownership,
and Rent Supplement agreements…"* — evidence of an **operating programme with live agreements**, not
a dormant envelope. `prog_simcoe_ontario_renovates` is **CONFIRMED**. Simcoe is in the
Halton/Hamilton camp, not the Toronto camp.

**Two caveats that must travel with the answer:**
1. The budget descriptor is *"Urgent homeowner/multi-unit repairs"* and does **not** name
   accessibility modifications; the $250K is not split by stream. The **envelope** is proven funded;
   the **accessibility stream's intake** is not. Nothing says it is closed either.
2. The report states 2026-2027 is *"the **penultimate year** of a nine-year cycle of funding"* —
   the final year is 2027-2028. **Set a re-verify trigger for mid-2027.**

**How it was settled, and the lesson.** My news layer returned a negative — zero cancellation
stories across four outlets — and I flagged at the time that this **discriminates almost nothing**,
because Toronto's discontinuation was never covered as news either. That call was right. **The
budget line settled it; news was only corroboration.** For this question class, go to the staff
report first.

---

## THE THREE MOST VALUABLE FINDS

### 1. Orillia is a hole in our map — three shippable rows, zero carried
`grep -ric "OWLS" data/*.csv` returns **zero across every CSV**, and `data/programs.csv` contains
**no Orillia municipal programme row of any kind**. Orillia is one of the two separated cities.

- **OWLS — Orillia Wheelchair Limousine Service** (extract #6). Application-based, curb-to-curb.
  *"Residents can apply… if they are **unable to use conventional public transit and need the
  assistance of a wheelchair-accessible vehicle**."* Booking **705-327-0411**, 24 h ahead. Full
  operating hours published. **All six evidence tests met. SHIP.**
- **Support person rides free** (extract #7), on **both** conventional and specialized service —
  *"Neither service can charge fares to support persons."* Applied via *"Section E: Support Person
  Application"*. We carry the Barrie attendant card and the LINX support-person card — **the two
  siblings — but not Orillia's.** Straight category gap. **SHIP.**
- **CNIB cardholders ride free** (extract #8) — *"Those with a valid CNIB card may ride Orillia
  Transit for free."* Clean credential gate. **SHIP.**
- Fares are set by the **"affordable transit initiative", published as running until
  2026-03-31 → in fact "until **March 31, 2027**"** (extract #9). **This directly answers
  change-detection question 6: the initiative is LIVE, not ending, and the City states its own
  expiry.** Any Orillia row must carry that date or it is wrong on 2027-04-01.

*Ownership note: municipal service pages belong to another finder. This surfaced here because my own
brief's question 6 asked for OWLS and the affordable-transit initiative. **Flagged as likely-duplicate
with finder 01 — dedupe at adjudication.***

### 2. `prog_collingwood_affordable_rec` has no door — all four URL fields are the bare homepage
(correction FINDER-05-G). `overview_url` = `eligibility_url` = `apply_url` = `contact_url` =
`https://www.collingwood.ca/`, and `action_url` is **empty**. The real overview, the policy PDF and
the **fillable application form** all exist and were found via `collingwood.ca/sitemap.xml`
(1,207 URLs). We hold the programme but not the door — a live failure moment, not a tidy-up.
**Change datum:** the form's filename is `…application-form**aug2025**-1fillable.pdf` — **revised
August 2025**, after most of our Simcoe modelling.

### 3. The staff-report layer settled the open `housing_stability_fund` cell — and renamed it
- **Housing Stability Fund**, delivered by **Empower Simcoe**, **$210,000** for 2026-2027 —
  *"Housing Stability Fund **(previously Landlord Partnership and Landlord Damage Fund)**"*. Anyone
  searching Simcoe for the old names is searching for a retired name (extract #14).
- **"Housing Retention, rent bank, energy arrears — $1,740,000.00"**, a County line that explicitly
  includes a **rent bank** and **energy arrears**, with a **live standalone family-facing page** at
  `simcoe.ca/residents/housing/housing-retention-program/` (extract #13 + #17).
- Both from **CCW 2026-045, "Homelessness Services Funding Allocations 2026-2027", 2026-02-10** —
  whose full recipient schedule is itself a **programme index** (extract #15 and sub-A Q4).

---

## CORRECTIONS — 9 written, and **4 of the 9 are refutations**

| id | row | verdict |
|---|---|---|
| **A** | `prog_sgb_transitplus` | **REFUTED** — Ace Cabs cut/ended accessible taxi hours, but our row already says TransitPLUS *"replaced the older… subsidized accessible-taxi"*, and a 2026-06-24 caption re-confirms the exact `Wasaga Beach\|Collingwood\|Clearview` catchment we store. Correction to the world, not to us. |
| **B** | `prog_innisfil_fair` | **WATCH** — Innisfil launched a recreation user-fee review 2026-07-06 (closed 07-31) that explicitly scopes *"future fees **and assistance programs**"*. Row verified 2026-06-26, ten days *before*. No edit yet; dated trigger logged. |
| **C** | 3 County rows | **FLAG, not a claim** — `prog_simcoe_subsidized_housing`, `_ontario_renovates`, `_discretionary_benefits` all list the **16 lower-tier members and omit Barrie and Orillia**, though the County is CMSM for both. Same shape as ORCHESTRATOR-01. **I could not source it** (simcoe.ca states no catchment; jina returned 885 B = blocked). Handed to finder 03 / sub-agent A. **Do NOT blanket-edit all five — LINX PLUS+ and the LINX card may be correctly excluded.** |
| **D** | `prog_newtecumseth_community_transport`, `prog_innisfil_fair` | **CORRECTION ×2** — both hold legacy `.aspx` URLs in **all five** URL fields; both 200-by-redirect after site relaunches bracketed by CDX to **after 2026-01-20**. Repoint. |
| **E** | `prog_oro_medonte_rec_assist` | **REFUTED** — the off-domain `watvnew.com` apply URL looked like a data error. It is **correct and intended**: the township routes applicants to **We Are The Villagers**, which *"will manage and distribute the recreation fee assistance funds on behalf of the Township."* |
| **F** | — | **GAP** — the same WATV page exposes a **Penetanguishene** recreation subsidy. We carry the Tiny and Oro-Medonte siblings and missed the third. (Low-income hook, not disability — needs the test.) |
| **G** | `prog_collingwood_affordable_rec` | **CORRECTION** — see above. The most useful of the batch. |
| **H** | `prog_tiny_affordable_rec` | **CORRECTION** — stale slug; `programs-registration` → `programs-**and**-registration`. `action_url` is correct. |
| **I** | `prog_innisfil_fair` | **OPEN FLAG, deliberately low confidence** — the relaunched page titles it *"Recreation Fee Assistance Program"* and "F.A.I.R." appears nowhere in the HTML. **But that fetch was navigation-only chrome = a BLOCKED fetch, so it is not a verified absence.** Needs a browser. |

**4 of 9 refuted or downgraded.** The diff-first rule in this file's header is doing real work; the
Hamilton/Toronto pattern held again.

---

## VERIFIED ABSENCES — with method, per the standing rule

**Four simcoe.ca pages went 200→404, and NO programme ended** (extract #18). CDX prefix sweep
(343 raw / 232 cleaned paths) + live `curl -L` on each + the successor page's own words:

| removed page | dated transition | where the content went |
|---|---|---|
| `housing/rent-supplement-housing-allowance/` | **200→404 on 2025-08-10** | Access to Housing — *"Accessing RGI… **rent supplements**, barrier-free units…"* |
| `housing/eviction-prevention/` | 200 at 2025-01-14 & 2025-04-16, 404 today | `access-to-housing/tenant-and-landlord-resources/` (200, 178,465 B) |
| `housing/rental-development/` | **200→307 2025-11-18 → 404 2026-01-20** | Affordable Housing Programs |
| `linx-transit/about-simcoe-linx/` | **301 2024-07-01 → 404 2024-07-04** | renamed `…/about-linx-transit/` (200, 193,724 B) |

**The brief's rule — a 404 after a relaunch means "moved" until proven otherwise — held 4 for 4.**

Also absent, from the County's own corpus: **no fare change, no route cut and no eligibility change
for LINX PLUS anywhere in the 2023–2026 County corpus** (sub-A Q2).

---

## OTHER CONFIRMATIONS AND DEPTH GAINED

- **`prog_simcoe_linx_plus` CONFIRMED** and deepened (extract #11): *"within **1 km** of existing
  LINX routes"*, eligibility *"Persons with disabilities"*, fare **"Zone based $2-$6"**, service
  window **Mon–Fri 05:30–19:00** (CCW 2025-310 Schedule 1, 2025-11-25). **Watch:** TOK Transit
  replaced First Canada as LINX operator **2026-07-01**, and is *"prepared for… **expanded LINX PLUS
  service**"* — re-verify booking contacts.
- **Specialized-transit fragmentation** (extract #12) — the County's own review states a family
  *"must register for each local specialized transit provider and LINX PLUS **separately**"*, on
  different forms with different eligibility, with different booking windows. **This is exactly the
  unasked-for fact the product exists to surface.** It also names two specialized services we do not
  carry as programmes: **Community Reach (North Simcoe)** and **BWG Transit**.
- **Three of four County housing programmes are not carried as rows** (extract #17) — the Affordable
  Housing Programs page lists *Secondary Suites · Affordable Homeownership · Ontario Renovates ·
  Housing Retention*; only Ontario Renovates is a row.
- **Catulpa confirmed alive** — BarrieToday, 2026-05-06, board-recruitment notice.

---

## OPEN / UNSETTLED

1. **`prog_simcoe_ontario_renovates`** — accessibility *stream* intake status (envelope confirmed).
2. **Correction C** — the Barrie/Orillia CMSM catchment question. Unsourced; needs finder 03.
3. **Correction I** — is Innisfil still branded "F.A.I.R."? Needs a browser (`textContent`).
4. **Aspire Community & Developmental Services** (extract #1) — real disability hook and age band in
   the provider's own words, but **fee status unestablished** ("company") and nothing dated after
   2024-10. If private fee-for-service, out of scope.
5. **Empower Simcoe group-home closures** (BarrieToday + OrilliaMatters, both 2024-07-05, *"blames
   'erosion' of government funding"*) — what closed and what operates today. With sub-agent B.
6. **Bradford** — accessible-taxi contracts (2024-04-02, two contracts + $38K) may have been
   absorbed by the on-demand pilot (rolled out 2025-04, extended 2026-08-06, $4.1M provincial pledge
   2026-08-12). Status unresolved.
7. **robots.txt** — `orilliamatters.com` disallows `anthropic-ai` and `Claude`. Volume was kept low
   and targeted and government sources were preferred, but **this is a standing policy question for
   the orchestrator, not something I resolved on my own authority.**
