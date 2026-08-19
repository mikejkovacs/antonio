# CORRECTIONS — FINDER 05 (local news + council/staff reports) — PEEL

Source of every correction below is a **dated Region of Peel staff report** pulled from the
eScribe agenda portal (`pub-peelregion.escribemeetings.com`) by `curl` with a browser
User-Agent. WebFetch 403s that host; see `05_news_hunt.md` for the method.

**No `data/` file was edited.**

---

## C1 — `prog_peel_renovates`: the FIFTH leg. Peel's own mandatory housing plan update to the province enumerates every housing program and contains NO renovation or home-repair program at all.

The orchestrator had four legs (dead vanity URL with no 200 in the Wayback record; absent from a
complete 3,349-URL sitemap; absent from the A–Z index; `"Ontario Renovates"` returns zero site-wide).
This is the council-record leg it asked for, and it is stronger than a single decision would have been:

1. **Zero hits for `renovat` across 75 Regional Council and committee agendas, 2024–2026.**
   Method: eScribe `PastMeetings` JSON enumeration of every meeting of Regional Council, the Region
   of Peel Accessibility Advisory Committee, the Health System Integration Committee and the
   Diversity, Equity and Anti-Racism Committee for 2024, 2025 and 2026 (561 meeting-document rows,
   75 distinct agendas), each agenda's full HTML downloaded and its text searched for
   `renovat|Home in Peel|Second Unit|home repair|accessib\w* modification`. The only `renovat`-adjacent
   hits in three years are about **state of good repair of Peel's own community-housing stock**, not a
   homeowner program.
2. **The 2024 Housing Services Annual Report contains no renovation or repair program.** This is the
   report Council forwards to MMAH **"as the Region of Peel's annual and mandatory housing and
   homelessness plan update"** — i.e. the one document that must enumerate what Peel actually runs.
   It lays out the whole menu: new community/supportive/affordable builds, PARIP, portable subsidies,
   CASP, COHB, the End of Mortgage Strategy, the centralized waiting list. **A homeowner accessibility-
   and-repair grant appears nowhere in it.**
   `FileStream.ashx?DocumentId=42211` — LOADED-OK — Regional Council **2025-11-13**, item 8.2.
3. **The companion "Overview of Peel Housing Subsidies" report and its Appendix I "Subsidy
   Administration Subtypes" enumerate every subsidy instrument Peel operates.** Renovation/repair is
   not among them. `DocumentId=42207` and `42208` — both LOADED-OK — Regional Council 2025-11-13, item 17.2.

**Disposition: this is now enough to stop the carried row asserting a live route, but it is still not
a positive statement of death.** Peel never announced an ending in its council record either — the
program simply stopped being mentioned. Recommend the row be rewritten to describe the program as
**not currently published or administered by Peel Region**, with the phone number retained as the
only route, rather than either "apply here" or "discontinued". The PHONE disposition from
`00_corrections_03_cmsm.md` C1 still stands as the way to close it: 905-793-9200.

---

## C2 — `prog_peel_housing_subsidy_cwl` (Housing Subsidy / Centralized Waiting List): current scale figures, and they are stark

From "Overview of Peel Housing Subsidies", Regional Council **2025-11-13** (`DocumentId=42207`):
- **32,329 households on Peel's centralized waiting list.**
- **Over 101,000 households** estimated to be in core housing need in Peel.
- Council's 2025 subsidy investment **$113 million** (total budget $128,161,472), supporting
  **10,834 subsidies** in 2025.
- Breakdown of that $128.2M / 10,834: Community Housing Providers $83,168,272 / 6,740 ·
  Private $30,720,143 / 3,006 · Portable $12,233,057 / 960 · CASP $2,050,000 / 128.
- Average market rent for a **bachelor** apartment in Peel is **$1,779/month**; the report states an
  individual would need "three full-time minimum wage jobs to afford this rent."

**Why this matters for our row:** the carried row describes a waiting list. It should carry the
32,329 figure, because the honest answer to "should I apply?" is "yes, and also pursue a portable
subsidy, because the list is 32,329 households long."

---

## C3 — `prog_cohb_peel` / the COHB local-administration row: the allocation is tiny, and Peel's own regional programs are ~14× larger

Finder 03 correctly established that Peel COHB is **referral-only** — a resident cannot apply.
The council record supplies the number that makes that concrete. In **2024**, of 553 net new
portable subsidies issued in Peel:
- **260** were funded by **Peel's own Community Agency Subsidy Program (CASP)**
- **174** were regionally funded needs-based portable subsidies
- **88–92** were updated legacy portable subsidies
- **31** were funded by the province under **COHB**

Source: 2024 Housing Services Annual Report (`DocumentId=42211`) and Overview of Peel Housing
Subsidies (`DocumentId=42207`), both Regional Council 2025-11-13. (The two reports differ trivially
on the legacy/regional split — 92/170 vs 88/174 — but agree exactly on **31 COHB** and **260 CASP**.)

Corroborating provincial correspondence exists on the council record and is worth pulling if a
dollar allocation is wanted: Robert Flack, Minister of Municipal Affairs and Housing, **letter dated
2025-09-18, "Confirmed Funding Allocations for the Canada-Ontario Housing Benefit (COHB)"**, and an
earlier **2025-07-18** letter on the 2025-26 COCHI/OPHI allocation and expansion target. Both are
communications items on Regional Council agendas in the enumerated set.

**Consequence:** COHB should not be presented to a Peel caregiver as the housing-benefit route.
CASP and the regional needs-based portable subsidy are, by volume, ~14× more likely to be the answer.

---

## C4 — `prog_transhelp`: TransHelp's future is SETTLED (it stays regional), a Specialized Transit Master Plan is being written, and there is a delivery agent in Caledon we do not carry

Three dated facts, all from the council record:

**(a) The delivery-model question is closed.** "TransHelp Service Delivery Review", Regional Council
**2025-09-25**, item 8.2 (`DocumentId=41287` — LOADED-OK; final consultant report at `41289`, 20.4MB).
Council had directed the study by Resolution **2025-237** (2025-04-10). Consultant: Left Turn Right
Turn. Finding: **"The study recommends that Peel Region continue delivering TransHelp services."**
Transferring delivery to Brampton Transit / MiWay / Caledon was costed at **"at least $6.5 million
more annually"** and would create "significant new barriers to inter-municipal trips."
So: **TransHelp is not being broken up.** Any hedge in our row about Peel dissolution or municipal
transfer should be removed — and note separately that the province confirmed on 2023-12-13 that
**Peel will not be dissolved** (recorded in the Bill 112 section of `DocumentId=33423`).

**(b) A Specialized Transit Master Plan IS coming, and it is the thing currently out for public
comment** (MiWay newsroom: "Share your feedback on Peel Region's Specialized Transit Master Plan for
TransHelp"). The 2025-09-25 report's proposed direction (d): **"Complete a Specialized Transit Master
Plan that reviews, in detail, the existing operations of the service, forecasts rider needs, and
integrates with the Region's 20-year Strategic Plan and Multi-Year Accessibility Plan."** Funding for
it already exists in the approved capital budget.
**⚑ Phrasing rule (future effective date):** no eligibility, fare or service change has been adopted.
Write the row as: TransHelp's rules are **as published today**, and a master plan that may change
them is **in progress and open for input** — true in both windows.

**(c) Caledon Community Services is the TransHelp agent in Caledon.** See the candidate block in
`05_news.md`. Our TransHelp row presents a single regional service; for a Caledon family the
eligibility screening, booking and first point of contact are all CCS. Contract awarded 2024-05-23
for a 12-month term from 2024-06-01 at ~$500,000/yr, plus up to three 12-month extensions
(`DocumentId=33423`).

**(d) Two operational facts from the review that shape how we should answer:** approximately
**25 per cent of all TransHelp trips are inter-municipal**, and **65+ riders make up 72 per cent of
TransHelp riders** — so a working-age disabled rider is in a 28% minority and cross-boundary travel
is normal, not exceptional.

---

## C5 — SCOPE FLAG on the carried "Peel Region Adult Day Services": it is a SENIORS service

"2024 Virtual Adult Day Services Program Update", **Health System Integration Committee 2025-10-02**,
item 5.3 (`DocumentId=41361` — LOADED-OK), from the Commissioner of **Health** Services.
The in-person Adult Day Services are **co-located at each of Peel's five Long Term Care centres**, and
the report frames the whole program around seniors: "Seniors in Peel are the fastest growing age
group…". Referral pathways are Ontario Health atHome, Central Registry and Community Paramedicine.

Numbers, if the row is kept: **405 unique individuals across the five in-person programs in 2024**
(32,661 visits); **waitlists exceeding 600 individuals across the five centres as of April 2025**.

There is also a **Virtual Adult Day Services** program — one-to-one and group programming by phone or
Zoom, monthly activity kits mailed to clients, and a **free Technology Lending Library** — which
served **101 unique clients through 10,521 visits in 2024**. It is described as "a unique model in
Ontario". **But it is a seniors program too.**

**Recommendation: OUT-OF-SCOPE for the 0–65 population.** If the carried Adult Day Services row does
not say "seniors", it is misleading a caregiver of a working-age adult — who should be pointed to
**Applewood Centre for Adult Learning**, **Luso** or **DEEN** instead (see `05_news.md`). Flagging
rather than deciding, since Finder 03 owns that row.

---

## C6 — The Community Investment Program is itself a missing routing fact

"Community Investment Program 2025 Fund Update", Regional Council **2026-06-25**, item 13.2
(`DocumentId=46508`; allocations at `46509`). Peel Region distributed **$14.9 million through 188
grants to 152 unique not-for-profits** in 2025, and its allocation table carries an explicit sector
column whose values include **"Disability to Accessibility"**.

This is not a benefit a family applies to, so it is not a row on its own. But the **appendix is a
verified, dated, Region-published index of which agencies actually serve disabled residents in each
of Brampton, Mississauga and Caledon** — including five we do not carry — and it should be treated as
a standing source for future Peel refreshes, in the same way the province-wide funder register is.

Earlier editions exist for cross-year diffing: 2024 (`DocumentId=42269`, report `42268`) and 2023
(`DocumentId=32503`, report `32502`). Both downloaded and extracted; their layout differs from 2025
and a like-for-like recipient diff was **not** completed — logged as unfinished in the hunt file.
