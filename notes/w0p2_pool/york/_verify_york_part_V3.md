# Verifier V3 — York providers / agencies cluster (W0 Part 2)

**⚠ WHO WROTE THIS AND WHY IT MATTERS.** This cluster was to be a fourth verifier sub-agent. **The
spawn was REFUSED — `Concurrent subagent limit reached` (2026-08-20 08:57).** That is the exact
constraint the York sweep measured as its binding one (*"at wave scale, parallelism — not search —
is what rations a sweep"*), firing again one wave later. Per the pattern finder 08 established, the
**orchestrator executed this cluster's scope itself** and records the refusal rather than silently
dropping the cluster. Coverage is therefore narrower here than in V1/V2/V4 and the gaps are named
at the end rather than hidden.

**Verified live 2026-08-20.** Every probe below carries the clock time it was run.

---

## A. Kinark — BUILD-BLOCKING, re-verified first-party today

**Verdict: `NV-HOLD` on Y080 as written · the discontinuation is `DEPTH-EDIT` material for every
row that could route to Kinark.**

**Six tests**
1. **Entity** — Kinark Child and Family Services / Kinark Autism Services; MCCSS Lead Agency for
   child and youth mental health in York. Real, independently verifiable.
2. **URL, loaded today** — `https://kinarkautismservices.ca/news/kinark-autism-services-update/`
   **200, real body** (2026-08-20 08:59). Not a shell, not a challenge.
3. **Catchment** — York Region among its service areas.
4. **In-population** — *"Children and youth birth-18 years, who are experiencing emotional and/or
   behavioural problems, and their families"* (211central 70329065).
5. **Contact** — `autisminfo@kinark.on.ca` · **1-800-283-3377** · 7271 Warden Ave, Markham L3R 5X5
   · 905-479-0158.
6. **Currency** — **first-party and dated: the notice is dated February 18, 2026** and is live
   today. This is a VERIFIED PROGRAMME ENDING of the strongest kind — an absence stated by the
   provider, dated, in the provider's own words, with its own redirection advice. It needs no
   registry leg.

**What the page says today, re-fetched 2026-08-20 08:59** (the sweep's quotation, re-confirmed;
one wording difference recorded rather than smoothed):
- Discontinued, **effective immediately**: *"Speech-Language Pathology (SLP), Occupational Therapy
  (OT), or Psychological Assessment services."*
- Site closure: the page as served today reads **"Thornhill ABA Centre will shut down by March 31,
  2026"** and adds *"Programs and services previously delivered at this location will conclude or
  shift to alternate delivery models."* The corrections register quoted *"by the end of March
  2026"*. **Same fact, and both are now in the past** — the closure completed ~5 months ago.
- Stated rationale, which the sweep did not carry: *"organizational realignment to focus resources
  on core program areas."*
- Redirection: *"connect with community-based providers offering these supports."*
- **The limiting sentence, still there:** *"All other Kinark sites and programs remain operational."*

**Consequences for the build (all three stand, re-confirmed):**
1. **The discontinuation is AGENCY-WIDE, not site-specific** — *"effective immediately"*, not "at
   Thornhill". SLP, OT and Psychological Assessment are gone from **every** Kinark location.
2. **Thornhill is IN YORK REGION** (it straddles Markham and Vaughan). This is a York site closure,
   not a Simcoe fact that happens to touch York.
3. **Psychological Assessment is the one that hurts most** — directly adjacent to the
   psychoeducational-assessment work this project treats as the most-leveraged clinical paperwork
   in the landscape. Anything in our data or answers routing a family to Kinark for an assessment
   is now wrong.

**Y080's own currency evidence is contaminated and must be rebuilt before it ships.** The record's
strongest leg reads:
> *"the OAP Provider List carries 32 Markham + 32 Oak Ridges + **30 Thornhill** clinician listings
> plus Concord and Richmond Hill sites — roughly **95 currently-listed clinicians**, which is
> live-operation evidence of an unusually strong kind"*

Nearly **a third of that "unusually strong" evidence is for a site that shut five months ago and is
still listed.** Required before Y080 ships: drop Thornhill from the site list · remove the
clinician count as a currency leg (or re-derive it excluding Thornhill) · delete SLP / OT /
Psychological Assessment from any service list · re-verify the remaining four York sites against
Kinark's own pages, not the provider list. **Disposition stays NEEDS-VERIFICATION.**

**⚠ Do NOT carry the OPSEU Local 355 strike** (Simcoe CYMH, 2026-05-25 → ended 2026-08-07).
**Strikes never hedge a row; DISCONTINUATIONS do.** The strike is resolved and was never in York.

**Pool row Y132** lists Kinark among York's five RESPITE routes. Respite is **not** among the
discontinued services, so Y132 is not falsified — but the 2026-02-18 notice must attach to whatever
Y132 becomes.

---

## B. `ldayr.org` — the squatted domain, re-measured today (SAFETY)

**Verdict: correction spec — remove or repoint `ldayr.org` wherever we cite it; ship LDAYS on
`ldays.org` with the LDAYR alias.**

Probed 2026-08-20 09:00:52, curl with a browser UA, following redirects:

| domain | status | bytes | `<title>` | reading |
|---|---:|---:|---|---|
| `https://ldayr.org/` | **200** | **11,338** | **`Abebet Casino`** (`<html lang="tr-TR">`) | **SQUATTED.** Byte-identical in size to the sweep's 2026-08-19 measurement — same page, still live. |
| `https://ldays.org/` | **200** | **100,937** | `Learning Disabilities Association of York-Simcoe – The right to learn, the power to achieve` | **LIVE.** The sweep measured 100,159 bytes; it has grown 778 bytes in a day, which is itself a liveness signal. |
| `https://dani.org/` | **200** | **7,460** | `Exploring Life Through Travel, Lifestyle, and Personal Growth` | **SQUATTED / repurposed** — the travel-blog case, confirmed today. Touches Y103. |

**The live failure moment is not ours — it is the school boards'.** YRDSB's family-facing directory
publishes *"The Learning Disabilities Association of York Region … 9040 Leslie Street, Suite 208,
Richmond Hill … **info@ldayr.org**"*. A caregiver following their own school board's index reaches
a Turkish casino. **Flagging this to YRDSB is not ours to do** — it is recorded as an external
defect. Our obligation is (a) never store `ldayr.org`, and (b) carry the **LDAYR alias** on any
LDAYS row so old referral lists resolve — the treatment C-CRIT-9 prescribed for Blue Hills → York
Hills.

**A 200 is verified by its BODY, never by its status.** Two of the three probes above returned a
perfectly healthy 200 for an organisation that is not there.

---

## C. `loc_reena` — York-as-Toronto scoping (CORRECTION SPEC, both sides quoted)

**Verdict: `DEPTH-EDIT` on `loc_reena` — a §4A reclassifying catchment edit, a FULL GATE. Do NOT
author a duplicate row for Y209.**

**Carried row, `data/local_resources.csv`, read 2026-08-20 09:00:49 EDT** (timestamped per the
standing rule), quoted verbatim:
- `serves_municipalities` = **`Toronto`**
- `geography_type` = `municipal`
- `service_system_region` = `GTA (HQ Vaughan)`
- `address` = **`927 Clark Avenue West, Thornhill, ON L4J 8G6`**
- `plain_language_summary` = *"Reena supports people with developmental disabilities — including
  complex needs, dual diagnosis, autism, and aging — with residential, community, employment, and
  mental-health programs. **It serves Toronto residents from a hub just north of the city.**"*
- `notes` = *"Major DD provider with complex-needs / dual-diagnosis depth; **serves Toronto
  residents (HQ in Vaughan/Thornhill, just north of Toronto)**. … Six-test: HIGH **(catchment
  GTA-wide)**."*
- `last_verified_date` = `2026-06-03`

**The other side.** The address in the row's own `address` field — **927 Clark Avenue West,
Thornhill, L4J 8G6** — is in **Vaughan, inside York Region** (an `L` postal code; York is `L`,
Toronto is `M`). Reena's own Family Handbook gives catchment **"Toronto and York Region"**, with
programs published in Vaughan, Markham, Richmond Hill and Thornhill.

**So the row contradicts itself in three fields:** `serves_municipalities` says Toronto, `address`
is in York, and `notes` says GTA-wide. A geography-matched retrieval for a York family **misses the
region's largest Jewish developmental-services provider, whose buildings are in York** — with the
added absurdity that the organisation's HQ municipality is one we serve.

**⚠ And the pool's `already_carried` column is FALSE on this row.** Y209's `already_carried` reads
*"no — finder 02's UNVERIFIED list mentions 'Reena (York presence)' only"*. `loc_reena` predates
the sweep. **The Hamilton lesson has a consolidation-side variant: the carried row refutes the
pool's `already_carried` column, not just the pool's correction claims.**

**Fix:** extend `loc_reena`'s `serves_municipalities` to the York municipalities where Reena
publishes programs, rewrite the "serves Toronto residents" sentence, and set `geography_type` to
`custom`. **Attach in the same edit:** the ASAC guide places a March-of-Dimes attendant-service
allocation inside Reena's **Lou Fruitman Residence, 919 Clark Ave W** — that is a
`program_interaction`, not a second row.

---

## D. March of Dimes Canada — the York attendant-services delivery arm, and Participation House Markham

**Verdict: `BUILD-PROVIDER` ×2 (MoD York attendant arm · Participation House Markham) + `DEPTH-EDIT`
on `loc_cilt` + `PHONE` on the toll-free number. NEW ROWS — the register has no id for these.**

**⚠⚠ REGISTER STATE — THIS PARAGRAPH WAS STALE WITHIN TWO MINUTES OF BEING WRITTEN, AND IT IS
RECORDED RATHER THAN QUIETLY FIXED.** As first written, at **2026-08-20 08:52** (re-derived from
disk, not inherited), this said: *the final fold has not landed; `york_pool.csv` was last modified
2026-08-19 21:04:43 and holds 353 rows, Y001–Y353; a pool-wide grep for attendant candidates returns
zero; these records exist only in `13_critic2.md` F2-3 and `00_corrections_14_axes.md` N1 and have
no register id at all.* **That was true when written and false by 09:01:24**, when the
`14_axes_n1n3` fold committed (`9b4a967`) and took the register to **394 rows**. The attendant
records now have ids: **Y354** (MoD Attendant Outreach), **Y355** (MoD York Region Supportive
Housing, 3 sites), **Y357** (MoD Vaughan Congregate Care), **Y358/Y359** (Participation House
Markham), **Y362** (York U–Seneca, OUT-OF-SCOPE), **Y365** (the verified absence: MoD owns no
supportive housing in York).

**This is the SEVENTH instance of the stale-disk-claim pattern in the York record** (critic #1 on
the pool CSV · critic #2 on finder 12's corrections file · the orchestrator on the Karis fix · the
orchestrator's `13_critic2.md` annotation · finder 14's sub-agent B on Kayla's and Reena · and now
twice here). It fired on me nine minutes after I quoted the rule that predicts it. **The rule is not
hard to follow; it is hard to remember to follow when the fact feels settled.**

**⚠ AND AN INHERITED CLAIM THAT DOES NOT HOLD — re-derived, not repeated.** The coordinator's
hand-off states the register is *"complete at Y394"* with the tail comprising *"critic-3 finds, the
14_axes_n1n3 records … and the 15/16 Z1-Z2 records incl. CTN Family Fund and the FTEB-gone
correction."* **Checked on disk at 2026-08-20 09:04:04: all 41 tail rows (Y354–Y394) carry modality
`14_axes_n1n3`. Not one row anywhere in the 394 carries a `15_` or `16_` modality.** Targeted
name/rationale greps return: "Vulnerable Person" → 1 hit, and it is **Y269's rationale**, i.e. the
*unworked lead* critic #3 named, not a record · "Lifesaver" → the same Y269 · "Vaughan Fire" → 0 ·
"Vision Loss" / "VLRC" → 0 · "FTEB" → 0. **The fold that landed is `14` only; `15/16` did NOT.**

**This is the second PRESENCE-asserting instance** (critic #3's C3-6 was the first, and named it as
the worse direction — *"it tells readers they may skip the source file"*). **Consequence for the
build, stated so nobody inherits the gap:** the Z1/Z2 material still has **no register id** and must
be read from `15_critic3.md` §3 and `00_corrections_16_axes.md` directly — see §H below.

### D1. The structure our data is missing
We carry the **front door** — `loc_cilt` (ASAC), whose `serves_municipalities` already lists all
nine York municipalities — and `prog_direct_funding`. We carry **zero of the delivery layer**.
**Exactly two organisations deliver attendant services in York: March of Dimes Canada and
Participation House Markham**, across **nine sites, every postal code `L`**. Every other provider in
the ASAC guide is Toronto-located.

### D2. MoD Outreach Attendant Services — York Region and South Simcoe (six tests, loaded today)
`centralhealthline.ca/displayservice.aspx?id=131079` — **200 LOADED-OK, real body, 2026-08-20 09:01**.
1. **Entity** — March of Dimes Canada – Richmond Hill. ✓
2. **URL** — the record above; MoD's own parent page **could not be loaded today** (see D5). ✓/⚠
3. **Catchment, quoted** — *"York Region and South Simcoe"*. ✓
4. **In-population, quoted** — *"Adults **16 years and older living with a permanent physical
   disability**"* — inside 0–65. ✓
5. **Contact** — 905-773-7758 · 13311 Yonge St, Suite 203, Richmond Hill L4E 3L6 · Community
   Services Navigator Lyndsy Moffitt ext. 6216, lmoffitt@marchofdimes.ca · second site 351 Crowder
   Blvd, Suite 414, Newmarket. ✓
6. **Currency** — record *"Last Updated: May 19, 2026"*, **re-confirmed as still May 19, 2026
   today**. ⚠ **This is a registry leg, and registries are weak for currency.** The first-party leg
   is CILT's ASAC Application Guide *"Revised: 2026 06"*, which names the program. **Two legs, one
   first-party — passes.**
- **Fees, quoted:** *"Free."* **How to apply, quoted:** *"Complete the Centre for Independent
  Living, Toronto ASAC application"* — i.e. exactly the door `loc_cilt` already holds open.

**⭐ The number that decides a family's answer, first-party from the 2026 guide:** *"The monthly
maximum number of Attendant Outreach Service hours available is **90** (Approximately 3 hours
daily)."* Pre-scheduled only, **6 am–midnight**, *"cannot provide service on an on-call basis"*.
**The cap is NEW in the 2026 guide** — dated by diffing against a 2021 copy mirrored on March of
Dimes' own site. The other eight sites give *"pre-scheduled and **on-call 24-hour**"* care **only if
you move into that specific building**. Outreach lets you keep your housing and caps at ~3 hrs/day;
the buildings give 24-hour care and require moving. **That distinction is routinely flattened and
it is the whole answer.**
⚠ The 2021 guide framed the catchment via the **Central LHIN** with a now-dead URL; the 2026 guide
drops it and renames the block "CENTRAL ONTARIO HEALTH". **Never store the LHIN URL.**

### D3. ⛔ "Marshall Supportive Housing" — the critic's framing is WRONG and would send a family to the wrong landlord
`centralhealthline.ca/displayservice.aspx?id=131080` — **200 LOADED-OK, 2026-08-20 09:01.**
Quoted: service *"Marshall Supportive Housing - Attendant Services Program"*, operator *"March of
Dimes Canada - Richmond Hill"*, Area Served **Richmond Hill**, eligibility *"Adults **16 years or
older living with the effects of an acquired brain injury or a permanent physical disability**"*,
*"Support services are free"*, application *"Complete the Centre for Independent Living, Toronto
ASAC application"*, **Last Updated May 19, 2026**. ⚠ **The record publishes MoD's own office address
(13311 Yonge St), not the site's, and does not say who owns the building.**

**Critic #2 wrote it as an MoD-owned supportive-housing site. Finder 14 broke that, first-party:**
MoD's own Non-Profit Housing Corporation page (`marchofdimes.ca/en-ca/programs/acsh/nphl`)
enumerates its **entire owned portfolio** — Bishop Alexander Carter House (Sudbury), Jason's House
(Hamilton), Jean and Howard Caine Apartments (Oakville), Standing Oaks (Sarnia), Wade Hampton House
(Sudbury). **No York site.** CILT's guide does not use the name "Marshall Supportive Housing" at
all — it says *"1. Richmond Hill — **25 Marshall Street**"* under "MARCH OF DIMES CANADA - YORK
REGION PROGRAM". **At 25 Marshall St, 65 Founders Way and 919 Clark Ave W, MoD delivers the
attendant service; it is not the landlord.**

**Build instruction: these are TWO applications, not one.** ASAC for the attendant service, **York
Region RGI for the rent** — quoted from the 2026 guide: *"**Rent subsidies may be available through
an application for Rent-Geared-to-Income (RGI) housing for York region.**"* (The 2021 guide said
flatly *"Rent subsidies are available"* — **the claim got weaker and the route got explicit**.) We
already carry `prog_york_housing_subsidy`, so this is a **`program_interaction`**, not a new
program: *being accepted for attendant services at a York supportive-housing site does not carry a
rent subsidy with it; RGI is a separate York Region application and the two waitlists are
independent.* **Do not write "apply to March of Dimes for the apartment."**

### D4. ⚠ The toll-free conflict — CONFIRMED LIVE TODAY, and it STAYS PHONE
Measured by me, 2026-08-20 09:01, on the two records:

| record | toll-free |
|---|---|
| 131079 (Outreach Attendant Services) | **1-800-537-0315** |
| 131080 (Marshall / York Region Program) | **1-800-567-0315** |

Critic #2's instruction was *"take the number from marchofdimes.ca, not from either record."*
**That instruction is not executable and is not sufficient**, for two independent reasons:
1. **Finder 14 showed the conflict is not a registry transcription error** — it is inside CILT's own
   current first-party guide: the 2026-06 ASAC guide prints **537** in the Attendant Outreach and
   Vaughan Congregate blocks and **567** in the York Region Program block, while the 2021 guide and
   `marchofdimes.ca/en-ca/programs/acsh/attendantcare` both use **567** throughout. Most likely a
   digit transposition introduced in the 2026 revision — **but CILT's guide is the document the
   family is actually handed**, so a family may well dial 537.
2. **`marchofdimes.ca` cannot be read by any fetch lane available to me today** (see D5).

**Verdict: PHONE, and it stays PHONE.** Dial both; record which answers as March of Dimes York
Region. Do not silently pick one. If 567 is correct, this is a live wrong number in the current
application guide for the door our own `loc_cilt` row sends every York family through.

### D5. ⚠ A FOURTH costume of the "a 200 is not a fetch" class — measured today
The sweep recorded three: nav-chrome 200, squatted 200, security-challenge 200. Two more measured
here, 2026-08-20 09:01:

| host | lane | result | reading |
|---|---|---|---|
| `marchofdimes.ca/en-ca/programs/acsh` | curl + browser UA | **HTTP 200, 847 bytes**, body is `<iframe>` + `NOINDEX,NOFOLLOW` | **Imperva/Incapsula challenge wearing a 200.** An agent checking status sees success; there is no content. |
| same | WebFetch | 200, **empty content** — the tool reported *"the web page content section is empty"* | Same block, different symptom. **An "empty page" report is a BLOCK signal, not an absence.** |
| `cilt.ca` | curl + browser UA | **403**, 5,666 B, Cloudflare *"Just a moment…"* | blocked |
| `cilt.ca` | `r.jina.ai` | **403**, 5,716 B, same Cloudflare interstitial | blocked — ⚠ **and this differs from the sweep's measurement**, which recorded a **200 of 482 bytes** reading *"Performing security verification"*. **The same block returns different status codes on different days.** Status-code-based block detection is unreliable in both directions. |

**`loc_cilt`'s stored fetchability note is CORRECT on the curl/WebFetch/r.jina.ai half and I
re-confirmed all three today.** Finder 14's N1-C5 amendment stands and should be applied: r.jina.ai
returns a **blocked** response (a 200 carrying an interstitial *or* a 403 — treat either as BLOCKED,
never as thin), and **the ordinary browser pane clears it with no grant and no extension** —
navigate, wait ~6 s for the JS challenge, then read.

### D6. `loc_cilt` — DEPTH, not a defect. ⛔ Do not re-file the refuted headline.
The sweep's own orchestrator filed *"we point York families at the ASAC door and do not say who it
shuts out"* as a headline finding. **The row refutes it in the first field a reader sees**, quoted
from `data/local_resources.csv` as read **2026-08-20 09:00:49**:
> *"**Read the gate before you invest time:** attendant services here are for people **16 and older
> with a permanent physical disability who can direct their own care** and have an OHIP card.
> **Despite the words 'Independent Living' in the name, this is not the route for someone whose
> disability is only developmental.**"*
It is one of the better-written rows we ship. **Four DEPTH items, all additive:**
1. **The respite exclusion by name — the row's one real gap.** The warning is about the *applicant's
   diagnosis*; it says nothing to a **caregiver seeking respite**, whom the ASAC Application Guide
   (*"Revised: 2026 06"*) excludes explicitly: *"Professional Services such as nursing care,
   physiotherapy, occupational therapy, physician services; **respite care**; short term temporary
   services; **supervision**; 'care' or taking responsibility for the person with a disability."*
   Plus the guide's warning to referrers: *"the organizations listed in this Application Guide
   **specialize in providing a service (as directed by the consumer; doing with the consumer) and
   not in providing 'care' … or 'supervision'**."* **A caregiver arriving at this door for respite
   is the likeliest wrong turn our data can currently produce.**
2. **The delivery layer** (D1–D3) — two organisations, nine `L`-postal sites. The summary says *"one
   application covers every attendant-service agency in both regions"* and **then names no agency**.
3. **The 90-hour cap and the stay-vs-move distinction** (D2).
4. **The phrasing anchor**, the guide's own register: *"**IF YOU DO NOT MEET THE ABOVE ELIGIBILITY
   REQUIREMENTS YOUR APPLICATION FOR ATTENDANT SERVICES WILL NOT BE ACCEPTED.**"* The cost of a
   wrong application here is a wait, not just a refusal.
5. **`intake_url` upgrade:** currently a third-party registry record
   (`torontocentralhealthline.ca/displayservice.aspx?id=166582`). A first-party alternative exists
   and is corroborated by Participation House Markham's own live page:
   `https://cilt.ca/programs-and-services/asac/asac-application-and-guide/`. **Store the PAGE, not
   the version-stamped PDF** (today `…/wp-content/uploads/2026/07/ASAC-Application-Guide-2026-06.pdf`).

### D7. Participation House Markham — `BUILD-PROVIDER`, and a live NAME-COLLISION trap
**Carried row `loc_participation_house_toronto`, read 2026-08-20 09:00:49**, quoted:
`name` = *"Participation House Toronto"* · `serves_municipalities` = *"Toronto"* · `address` =
*"1 Burnview Crescent, Toronto, ON M1H 1B4"* · `notes` = *"⚠ **DO NOT STORE**
participationhousetoronto.org, phtpa.ca, www.phtpa.ca or participationhousetoronto.ca — all DNS
FAIL. **THIS ORG HAS NO LIVE WEBSITE OF ITS OWN**…"*

**Participation House Markham is a DIFFERENT registered charity** — **#118848738 RR0001**, a live
and actively maintained site (`participationhouse.net`, sitemap lastmods through **2026-06-26**),
379 Church St Suite 402, Markham L6B 0T1, **905-294-1008**, with 3 group homes and 4 assisted-living
buildings, serving **York Region**. Both organisations appear in CILT's 2026-06 ASAC guide, in
different geographic sections.

**The carried row's emphatic "THIS ORG HAS NO LIVE WEBSITE OF ITS OWN" is correct for the Toronto
body and is exactly the sentence that would make a future agent dismiss `participationhouse.net` as
a mis-hit.** Add a `⚑ SIBLING-NAME WARNING` to the Toronto row's notes — the shape
`loc_bob_rumball_toronto` already uses for its Milton sibling, except that here the two are **not
the same organisation**, which makes the warning more important, not less.

**Two open items on PHM, both PHONE:**
- **St. Luke's Lodge address conflict.** CILT's 2026-06 guide: *"49 Green Lane, **Markham**, ON
  **L3T 5W4**"*. PHM's own contact page (lastmod 2026-05-28): *"205-49 Green Lane, **Thornhill**,
  Ontario **L3T 7M9**"*. CILT's 2021 guide agreed with the operator. **CILT moved away from what the
  operator still publishes.** Thornhill straddles Markham/Vaughan so both municipality labels are
  defensible; **the postal codes cannot both be right.** Per S2-6, ship the **operator's** address as
  primary (205-49 Green Lane, Thornhill L3T 7M9, 905-731-0792) with CILT's variant noted.
- **Tony Wong Place age band moved 55+ (2021 guide) → 30+ (2026 guide)** — a 25-year change in who
  is eligible. **This is the strongest single vindication of the registry-currency rule in the York
  record.** Confirm with PHM 905-513-9660.

### D8. York University–Seneca College Attendant Care Program — REJECT for York, with the reason
Record 131081. **Two independent disqualifiers:** it is **student-scoped**, and it carries an **`M`
postal code**, which disqualifies a York address (York Region is `L`, Toronto is `M`). Separately,
finder 14 established it is **present in the 2021 ASAC guide and ABSENT from the 2026 guide** —
folded, moved or discontinued is unknown. **REJECT as a York row; keep the absence recorded so the
next sweep does not re-find it**, and leave the "what happened to it" question on the phone ledger
(ASAC ext. 225 / asac.info@cilt.ca) rather than answering it by inference.

---

## E. The registry-currency re-marked rows — worked to the rule, one first-party dated leg each

**The rule being applied**, quoted from the register's own re-marking text:
> *"currency_evidence is a third-party registry date only. A registry is strong for EXISTENCE and
> CATCHMENT and weak for CURRENCY — it updates on the registry's schedule, not the provider's, and
> outlives closures by months (measured: a Kinark record listed 30 clinicians at a site that closed
> March 2026). Needs ONE first-party dated signal before it ships."*

All probes below run **2026-08-20 09:05–09:12**.

| id | org | first-party dated leg found today | verdict |
|---|---|---|---|
| Y095 | Giant Steps Toronto/York Region | **© Copyright 2026** on the operator's own site + spring/summer 2026 newsletter + 2nd Annual Golf Tournament May 29 | **SHIP** |
| Y096 | Wayne's Cup Café and Life Skills Centre | ⛔ **none — the operator's own footer reads "© Copyright 2020"** and its most recent dated content is a blog post **"23 February 2017"** | **PHONE** |
| Y097 | Clarico Place of York Region | ⚠ **© 2024** + a news post dated **April 6, 2017** — dated and first-party, but two years outside the trust window | **PHONE** |
| Y098 | Waves of Changes for Autism | own site live (`wavesofchanges.ca`); no dated item recovered before the fetch dropped | **NV-HOLD** |
| Y100 | Achēv — Specialized Employment Services | **a hiring event dated August 26, 2026 on the operator's own service page** | **SHIP** |
| Y101 | Oak Valley Health — Child Development Programs | **`sitemap_index.xml`: page-sitemap `lastmod` 2026-03-06T14:54:34Z, resource-sitemap `lastmod` 2026-05-11T14:17:17Z** | **SHIP** |
| Y103 | DANI | ⛔ **none** — own site publishes no date, **no addresses at all**, and no eligibility prose | **PHONE** |
| Y104 | Krasman Centre | ⚠ own site tops out at 2022–2025 (see E6) — but the **Region's 2026 Community Investment Fund funded-projects roster** names two current Krasman projects | **SHIP on a FUNDER-DATED leg** (new class, argued below) |
| Y109 | Home on the Hill Supportive Housing | ⛔ **no date on the own site** — but the site is live and carries a decisive operational fact (E7) | **NV-HOLD → PHONE** |
| Y271 | March of Dimes — Richmond Hill, Brain Injury Outreach | ⛔ **unobtainable: `marchofdimes.ca` is bot-blocked to every fetch lane I have** (§D5). **That is a BLOCK, not an absence.** | **NV-HOLD (blocked, not negative)** |
| Y272 | March of Dimes — Richmond Hill, Aphasia and Communication | ⛔ same block, same reason | **NV-HOLD (blocked, not negative)** |
| Y273 | Alzheimer Society of York Region — Young-Onset | own event page live; recurring schedule published, **but the dates carry no year** (E8) | **NV-HOLD → PHONE** |
| Y274 | Huntington Society of Canada — Resource Centre | not reached (404 on the guessed path); no leg | **NV-HOLD** |
| Y302 | Variety Village / Variety Ontario | **© 2026 + a 2026 Impact Report on the operator's own site** | **SHIP** (with the caveat at E9) |

**Score: 5 of 14 recovered SHIP** (Y095 · Y100 · Y101 · Y104 · Y302). **Nine did not**, and — this is the
point of the exercise — **not one of the nine failed for a reason a registry date would have
revealed.**

### ⭐ E1. The measurement that vindicates the whole re-marking: TWO operators whose own estates are STALER than the registry record about them

| id | registry says "Last Updated" | the operator's own site says | gap |
|---|---|---|---|
| **Y096 Wayne's Cup** | **May 22, 2026** | **© Copyright 2020**; newest post **23 Feb 2017** | **~6 years** |
| **Y097 Clarico Place** | **July 9, 2026** | **© 2024**; newest news post **6 Apr 2017** | **~2 years** |

**The registry record is fresher than the organisation.** That is the failure mode stated exactly:
a third-party index updates on *its* schedule, and its freshness is a fact about the indexer, not
about the service. A row built on either of these dates would have carried a 2026 confidence badge
over a fee schedule and an age gate nobody has touched since before the pandemic. **Y079 is the
same shape and is still SHIP** (registry-only, last updated 2025-09-02, outside the six-month
window) — critic #3's C3-7 called it the one missed demotion by the rule's own letter; it sits in
V1's cluster and should be demoted or the exemption stated.

### ⭐ E2. Y096 Wayne's Cup — an AGE GATE that differs between the registry and the operator
- **Registry (211central 69803368), quoted:** *"day program for adults with special needs includes,
  but is not limited to autism spectrum disorder, Asperger syndrome and developmental delay,
  **ages 18 to 64**"*
- **The operator's own site, quoted:** *"adults with special needs which includes, but is not
  limited to, autism spectrum disorder, Asperger syndrome and developmental delay"* — and, on
  programme availability, ***"adults over the age of twenty-one"***.

**A family with a 19-year-old is told YES by the registry and NO by the operator.** Per critic #2's
S2-6 tie rule, neither source resolves the other: **ship the conflict stated, with a phone flag** —
or hold. Given the operator's estate is also six years stale, **hold: PHONE** (905-471-0808 /
info@waynescup.com). Confirmed unchanged: 9889 Markham Rd Unit 4, Markham L6E 0B7; Mon–Fri
08:30–16:00 (the site says 16:15, the registry 16:00 — a second, minor divergence).

### ⭐ E3. Y097 Clarico Place — a RENAME, a FEE SCHEDULE we do not carry, and a RESPITE programme nobody found
- **Rename:** formerly **"Vaughan in Action Community Program Inc."**, renamed **Clarico Place of
  York Region in April 2017**. Any old referral list uses the former name — **carry it as an alias**,
  the Blue Hills → York Hills treatment.
- **⭐ The fees, first-party from `claricoplace.com`, and the pool row carries NONE of them:**
  Day Program **$76/day** · After-School **$50/day** · **Saturday Respite Program $50/day** ·
  Holiday Programs "call for pricing" · **High School Transition FREE** · **Job Training FREE**.
  ⚠ A third-party summary gives the day rate as **$90**; the operator's own page says **$76**.
  **Take the operator's figure and flag the divergence** — a day rate is exactly the fact a family
  cannot recover from if it is wrong, and it is two years old on a © 2024 page. **PHONE.**
- **⭐ A Saturday RESPITE programme at $50/day that the register does not carry at all.** York's
  `respite_provider` cell was filled by YSSN/Respite Now; this is a *purchasable* respite option, of
  the kind Passport dollars are spent on. It is a new row, not a depth item.
- **Ages, first-party:** **16+** for after-school, day and holiday programmes; **18+** for the rest.
  The registry said only *"some programs for adults 18 years and older"* — the 16–17 band is real
  and uncarried, and it sits inside our population.
- **Address:** the operator writes **Concord, ON L4K 2C8**; the registry writes **Vaughan**. Concord
  is in Vaughan — both defensible, same shape as the Thornhill/Markham case at St. Luke's Lodge.
  Languages: **English, Farsi, Italian.** Two numbers: 905-761-2139 (general) · 905-597-0051 (direct).

### ⭐ E4. Y098 Waves of Changes — the CATCHMENT IN OUR REGISTER IS TOO WIDE, and the org contradicts itself on the age gate
- **Catchment, first-party:** the organisation funds *"families residing in **Vaughan**, Ontario"* and
  describes itself as founded *"to bring hope and relief to **Vaughan** families"*. **This is a
  VAUGHAN-only program, not a York Region one.** Filing it as regional would tell eight
  municipalities' families to apply for something they cannot have.
- **Age gate — the operator's own site says both:** *"a child **under the age of 13**"* in one place
  and *"**13 years of age or younger**"* in another. **Those are different gates**, and a
  13-year-old's family is on the wrong side of one of them. **PHONE / NV-HOLD.**
- What is funded, worth carrying: ABA/IBI therapy · Speech and Language Therapy · camps (summer or
  winter) · Occupational Therapy (motor skills) · **communication devices** · support equipment.
  Contact 905-597-9283 · info@wavesofchanges.ca · 260 Edgeley Blvd Unit 32, Vaughan.

### E5. Y100 Achēv and Y101 Oak Valley Health — both SHIP, both with a correction attached
**Y100 → SHIP.** Eligibility, quoted first-party: *"In receipt of Ontario Disability Support Program
(ODSP)"* | *"Able to self Identify as a person with a disability"* | *"A resident of Ontario"* |
*"Legally entitled to work in Canada (Open work permit, if applicable)"*. **Two new operational
facts the pool row lacks:** the Richmond Hill office is **by appointment only**, and the York
contact is **YorkES@achev.ca / 855-330-8655** (the pool row carried an address and no phone). Named
manager: Amira Masud, Employment Services Toronto/PWD York, 365-440-7057, AMasud@achev.ca.
⚠ The pool row's suite is *"204B-203"*; the operator publishes *"Suite 204B"*.

**Y101 → SHIP, and RENAME THE ROW.** The register calls it *"Markham Stouffville Hospital — Child
Development Programs"*. **The operator is Oak Valley Health** — `childdevelopmentprograms.ca` is
titled *"Oak Valley Health Child Development Programs"*. **Markham Stouffville Hospital → Oak Valley
Health is a RENAME, not a new body**; carry the former name as an alias.
**⚠ And this settles correction C4, first-party: the York Region Preschool Speech and Language
Program is operated by OAK VALLEY HEALTH, not by York Region.** Do not attribute it to the Region.
Catchments, quoted from the operator: **Speech and Language → York Region**; **Tri-Regional Infant
Hearing and Tri-Regional Blind-Low Vision → "York & Durham Regions; Peterborough, Northumberland,
Haliburton Counties & City of Kawartha Lakes"**. Single front door for all three:
**1-888-703-KIDS (5437)** — the same number as pool row Y142, which confirms Y142 and Y101 are one
door, not two.

### ⭐ E6. Y104 Krasman — SHIP on a FUNDER-DATED leg, and why that is a real evidence class
Krasman's own estate, enumerated today, tops out **below the trust window**: 2023-2024 audited
financial statements (uploaded April 2025) · 2023 Accessibility Compliance Report · Accreditation
Report **2022** ("Accredited with Commendation") · **Strategic Plan 2022 to 2025 — which expires
this year**. The homepage's newest asset is a **2024** image path. **I re-derived the sweep's "NO
2026-DATED ITEM FOUND" rather than inheriting it, and it holds.**

**But the 2026 leg that exists is not a registry.** Krasman appears on **York Region's 2026 Community
Investment Fund funded-projects roster with two named current projects** — a *funder's* dated
record. **A funder is not an indexer.** A registry outlives a closure because nothing forces it to
look; a **funder disburses public money against a current agreement and is legally obliged to know
the recipient is operating**. That is a materially stronger currency signal than a directory date,
and weaker than the provider's own dated page.

**Proposed as a named third class between the two: FUNDER-DATED.** It is enough to ship an
*existence-and-operation* claim and **not** enough to ship a *service-detail* claim (hours, fees,
intake). Krasman ships on it; its **published drop-in hours** do not, and go to the phone item.
⚠ Also note Krasman publishes **no street addresses** on its About page — locations named as
"Richmond Hill" and "Alliston" only; service area quoted as *"communities across York Region, parts
of Simcoe County, and North Toronto"*. Office **1-888-780-0724**.

### E7. Y109 Home on the Hill — the site is live, the row's address is right, and the answer has CHANGED
`homeonthehillsupportivehousing.com` **200 LOADED-OK, real body** (2026-08-20 09:10).
- **Confirms the register:** 10825 Yonge St., Suite 201, Richmond Hill L4C 3E3 · 905-737-0825. (A
  third-party directory gives *"209 Harding Blvd West"* — **stale; do not propagate.**)
- **⭐ MOVEMENT, and it is the whole answer: "Supportive Housing (currently full)".** A row that
  offers supportive housing without that sentence sends a family to a closed door. Undated, so it
  cannot carry a confidence badge — but it must reach served prose as a "confirm before you apply".
- **⭐ A CONTACT NAME CHANGED.** Register: *"Joni **Dulberg**, Family Support Worker, 416-953-7836"*.
  Live site: *"Joni **Richardson** (Caregiver Support): 416-953-7836"*. Same number, different
  surname. Take the operator's.
- **The eligibility the register carries is the registry's, not the operator's.** Registry: *"Individuals
  **21 years and older** living with severe mental health disorders and their families and
  caregivers"*. The operator publishes only a mission sentence — *"Our goal is to provide a safe,
  caring, stable home environment for persons with serious mental illness"* — **which is not an
  eligibility gate.** The 21+ gate rests on the registry alone. Ship the gate with that attribution
  or phone it.
- Programmes the register does not carry: Monday **Caregiver Mingle** · Wednesday Art Creations ·
  Thursday Peer Support Group · Friday Music Jam · family respite community activities · the
  **Robert Veltheer Lecture Series on Mental Illness**. Additional contacts: Maggie Veltheer (Board
  Director) 416-509-6137.

### E8. Y273 Alzheimer Society of York Region — a domain trap and a self-contradicting event page
- **⛔ THREE domain forms, one of them dead — and the dead one is the obvious guess.** The website is
  **`alzheimer.ca/york`** (a path on the national society's domain, not a standalone site). The
  staff email domain is **`alzheimer-york.com`** (hyphenated) — *ajohnston@alzheimer-york.com*. And
  **`alzheimeryork.com` (unhyphenated) is NXDOMAIN** — I guessed it, it failed, and it is recorded
  here so the next agent does not guess it too. **Store `alzheimer.ca/york/en`.**
- **The young-onset offering is real and in-population**: young-onset dementia is *by definition*
  onset before 65, so the person with dementia sits inside V1's 0–65 band — one of the few dementia
  facts that does. A weekly virtual support group for people with young onset dementia runs in York.
- **⚠ The event page contradicts itself on the time**: *"Thu, May 20, **6:30 pm - 7:30 pm**"* against
  *"the third Thursday of the month from **7:30 to 8:30 p.m.**"* — **and the date carries no year.**
  An undated recurring schedule is not a currency leg. **PHONE** (Angela,
  ajohnston@alzheimer-york.com). Address 2-240 Edward St, Aurora L4G 3S9 — ⚠ **the same building as
  YSSN** (Y001, 240 Edward Street Unit 3, Aurora), which is worth knowing and is not in either row.

### E9. Y302 Variety Village — currency SHIPS, the York catchment does not come from the operator
**© 2026 and a 2026 Impact Report on `varietyontario.ca`** — a clean first-party dated leg, so the
currency re-mark clears. **But the operator's own site does not name York Region**, and the
organisation is at **3701 Danforth Avenue, Scarborough M1N 2G2** — an **`M` postal code**. The York
catchment in our register comes from a registry record. **That is the correct division of labour:
registries are strong for CATCHMENT and weak for CURRENCY, and here each source is being used for
the thing it is good at.** Ship, and say in the row that this is a Toronto facility a York family
travels to — not a York service.

---

## F. Y354–Y361 — the attendant-services delivery layer, now with register ids

The `14_axes_n1n3` fold (09:01:24) gave the records specced in §D their ids. Mapping, so the build
does not author duplicates of work already specced above:

| id | disposition | maps to |
|---|---|---|
| **Y354** | SHIP | MoD Attendant Outreach — §D2. **90-hour cap, 6 am–midnight, no on-call, region-wide, you keep your housing.** |
| **Y355** | SHIP | MoD York Region Supportive Housing, 3 sites — §D3. **MoD delivers the service and is NOT the landlord.** |
| **Y356** | DEPTH | Lou Fruitman Reena Residence, 919 Clark Ave W — attaches to the **`loc_reena` edit** (§C), not to a new row. |
| **Y357** | SHIP | MoD Vaughan Congregate Care Program, 49 Lebovic Campus Drive. |
| **Y358 / Y359** | SHIP | Participation House Markham — §D7. Y359 is **Tony Wong Place**, whose age band moved **55+ → 30+** between guide editions. |
| **Y360 / Y361** | NEEDS-VERIFICATION | Victoria House (Keswick, Georgina) · Botsford Place (Newmarket). |
| **Y362** | OUT-OF-SCOPE | York U–Seneca — §D8, `M` postal + student-scoped + absent from the 2026 guide. |
| **Y363/Y364/Y365** | ABSENCE | ⭐ **Y365 is the register's own version of §D3**: *"March of Dimes Canada owns no supportive housing in York Region."* It corroborates the N1-C2 correction from the register side. |
| **Y366** | DEPTH | NOT ESTABLISHED — deliberately left open. **Do not close it in either direction.** |

**The one thing the build must not do here:** collapse Y354 and Y355/Y357 into a single "March of
Dimes attendant services" row. **They are opposite answers to the same question.** Outreach lets a
person stay in their own home anywhere in York and caps at 90 hours a month (~3 hrs/day, no
on-call); the building programmes give 24-hour on-call care **only if the person moves into that
specific building**. A merged row answers neither family.

---

## G. What I did NOT get to, named so a truncated pass is distinguishable from a converged one

- **20 SHIP provider rows** in this cluster (Y002 Y004 Y090 Y106 Y108 Y110 Y111 Y115 Y203 Y204 Y205
  Y209 Y220 Y222 Y229 Y234 Y251 Y270 Y284 Y285) were **not individually re-driven**. The cluster's
  named sub-jobs were prioritised over breadth because the spawn refusal cut the budget for this
  cluster to what one orchestrator could run alongside assembly. **They remain at the register's
  disposition, unverified by this pass** — that is a stated gap, not a silent pass.
- **The CHATS no-wheelchair trap (Y285) WAS re-driven — see §J. The sweep's version is too absolute
  and would produce a wrong answer in the hardest case.**
- **Routes CC (Y284) re-driven — see §J.**
- **Mackenzie Health's five OAP stream pages** were not walked. Correction C4 stands unverified by
  me: **"York-Simcoe Brain Injury Services" is a stream inside Mackenzie Health's Centre for
  Behaviour Health Sciences, not a free-standing agency** → ONE organisation row with ABI inside it
  (that is Y093's disposition), not a second agency row.
- **The YSAN 10-vs-11 count.** Unresolved and it must stay that way until YSAN's **own** membership
  page is read. One member's number against another's is not decisive.
- **Oak Valley Health's designations** — partly established (E5): the operator's own site confirms
  the three programmes and their two distinct catchments. The full designation enumeration was not
  completed.
- **Y274 Huntington Society** — one 404 on a guessed path; no second attempt.

## H. The register moved FOUR times while this file was written — the log, once, not four times

`york_pool.csv`, re-derived from disk each time (never inherited):

| clock | rows | what landed |
|---|---:|---|
| 08:52 | **353** | state at batch-1 launch |
| 09:01:24 | **394** | `14_axes_n1n3` (`9b4a967`) — the attendant/board/camp fold |
| 09:08:23 | **428** | `16_axes_z1z2` + `15_critic3` §3 + `13_critic2` leads — **FINAL** |
| 09:12 | 428 | confirmed stable; SHIP **120**, NV **143**, ABSENCE **75**, DEPTH **50**, OUT-OF-SCOPE **24**, PHONE **16** |

**§H as originally written said the Z1/Z2 material "has no register id and will be invisible to
anyone building from the CSV alone." That is now false, and it is replaced rather than deleted.**
The residue has ids: **Y421** YRP Vulnerable Person Registry · **Y422** YRP Project Lifesaver ·
**Y423** Vaughan Fire and Rescue VPR · **Y424** Vision Loss Rehabilitation Canada Newmarket ·
**Y425** YRP Remote Care Monitoring · **Y426** the Richmond Hill Fire absence · **Y415** the
quietly-ended FTEB · **Y395** CTN Family Fund.

**The honest reading of all four moves, stated once.** Every "not on disk" claim in this file was
re-derived at the moment of writing and was still overtaken. **That is not a failure of the rule —
it is the rule working.** The claims are dated, so each one can be checked and superseded instead of
silently misleading a builder. The failure mode the York record keeps measuring is the *undated*
claim. **Nothing here should be read as an argument for checking less; it is an argument for
timestamping everything, because on a day when several agents write to one repo, a disk fact has a
half-life measured in minutes.**

---

## I. The Z1/Z2 and critic-3 rows — verified live today (the sibling-analogue cluster)

### ⭐ I1. Y421 York Regional Police — Vulnerable Person Registry — **BUILD-PROGRAM**
`yrp.ca/reports-and-services/registration-services/vulnerable-person-registry` — **200 LOADED-OK,
real body, 2026-08-20 09:12.**
1. **Entity** — York Regional Police, one of seven registration services on the parent page. ✓
2. **URLs** — parent + child both live. ⚠ **The old path `yrp.ca/en/community/vulnerable-person-registry.asp`
   still circulates and Vaughan's own fire page links it. Store the new path only.** ✓
3. **Catchment, quoted as the page words it today** — the person must *"**reside, attends school,
   works or otherwise regularly visits York Region**"* [sic — the page's own subject-verb slip].
   **Wider than residency**, which is a shape a municipality list cannot express. ✓
4. **In-population, quoted** — *"A vulnerable person may include someone with a **cognitive,
   developmental or physical disability, or a medical condition that affects their behaviour,
   mobility or communication**."* ✓
5. **Contact** — 1-866-876-5423 ext. 6877 · vpr@yrp.ca. ✓
6. **Currency** — © 2026 footer + a live application portal. ✓
- **The operational trap, published:** **under 16 → renew ANNUALLY on the birthdate; 16+ → every two
  years on the birthdate.** A lapsed registration fails silently.
- **Application** requires *an up-to-date JPEG photo* — a small fact that stops a family part-way
  through the form.
- ⛔ **THE ONE THING NOT TO ASSERT: no fee or cost is stated anywhere on the page. I checked
  specifically.** Halton's analogue is free; **do not infer York's is.** One-line phone confirm.

### ⭐⭐ I2. Y422 YRP Project Lifesaver — **BUILD-PROGRAM, and shipping it ARMS A DEFECT IN A CARRIED ROW**
`…/registration-services/project-lifesaver` — **200 LOADED-OK, real body, 2026-08-20 09:12.**
- **In-population, quoted** — *"Be living with a **cognitive, physical, intellectual or
  developmental disability, or other condition which may place them at an increased risk of
  wandering**."*
- **Catchment, quoted** — *"**Reside in York Region**."* ⚠ **Narrower than the VPR's**, which admits
  work/school/regular-visit. Two programmes from the same police service with two different
  catchment shapes — **do not flatten them into one "YRP" answer.**
- **Three further gates, quoted** — *"Be monitored by a caregiver"* · *"Not be involved in
  unescorted activities that would increase the risk of wandering"* · *"Not operate a motor
  vehicle."*
- **⭐ THE CAREGIVER OBLIGATIONS, quoted, and absent from the register** — *"Wear the equipment at
  all times and not remove the device"* · *"Keeping the equipment in good working order, **including
  regular battery changes**"* · *"Testing the equipment regularly to make sure it's working
  properly"* · *"Contacting York Regional Police right away if the equipment is missing, not worn or
  not working."* **This is the layer that decides whether a family can sustain the programme**, and
  the battery obligation is what the fee question is actually about.
- **Fee: the page states none. The registry record says *"set fees"* with no amount. → PHONE**, and
  it stays PHONE. The equipment/battery cost is the operative family fact.
- **Apply:** `event.yrp.ca/PLS/authorizationform`. **Contact:** 1-866-876-5423 ext. 6668 ·
  projectlifesaver@yrp.ca · TTY 1-800-668-0398.

**⛔ THE CORRECTION THIS ROW CREATES — `prog_hrps_vulnerable_person_registry` (Halton).** Read
**2026-08-20 09:12:50**, its `notes` field says, quoted:
> *"W0 verification: **Project Lifesaver Halton** … **is VERIFIED ABSENT** — its halton.ca URL
> dissolves into the parent page, its HRPS URL 404s, it is missing from the fully-enumerated HRPS
> services menu, and its community-index record carries the directory's retirement disclaimer.
> **This registry is what a family should be pointed to instead.**"*

That sentence is **true about Halton and wrong as a general statement**, and **York has the live
programme.** Today the defect is **DORMANT** — the Halton row's `serves_municipalities` is
`Oakville|Burlington|Milton|Halton Hills`, so no York family reads it. **It arms the moment Y422
ships.** Per Standing Rule 3, **bind the fix to the edit that arms it**: when the York Lifesaver row
lands, scope the Halton sentence to Halton in the same commit. **A cross-area answer that treats
Project Lifesaver as dead everywhere is wrong in York, and only this pairing prevents it.**

**And the divergence is worth carrying in both rows, because it is the answer:** Halton's registry
**expires every year** for everyone; **York's is age-differentiated** (annual under 16, biennial
16+). Same category, different renewal clock, in two adjacent regions.

### I3. Y423 Vaughan Fire and Rescue Service — Vulnerable Persons Registry — **BUILD-PROGRAM**
Not re-driven by me (`vaughan.ca` needs the `r.jina.ai` lane and the register's own load is dated
2026-08-19, inside the window). **The load-bearing sentence, quoted:** *"**Please note: the City's
registry is separate from York Regional Police's registry.**"* — **a Vaughan family must register
TWICE for full coverage, fire and police.** That two-registry fact exists nowhere else in our data
and is precisely the multi-hop answer the product exists to give.
**The operational trap, published:** *"update this information annually as **the list is retained
for a period of one year from the date received**"* — an unrenewed entry silently disappears.
⚠ The page's "Additional Resources" block **links YRP's old `.asp` VPR URL** — do not follow it into
our data. **Within-region divergence confirmed: Vaughan yes, Richmond Hill no (Y426), seven others
absent (Y413).** One fire registry in nine municipalities is itself the answer to "does my town
have one?"

### I4. The three build-edit flags from the fold — all three check out, and all three are APPEND-ONLY ARTEFACTS
The consolidation is append-only by rule, so a row's **disposition and flags stayed frozen while its
`rationale` gained the very evidence that should move them.** All three are build edits, correctly
left for this pass:

- **Y094 Kayla's Children Centre → SHIP.** The re-mark demanded *"ONE first-party dated signal"*.
  The merged rationale supplies it: `/about/` **page-dated 2026-05-28**, quoted — *"Kayla's Children
  Centre is a school, therapy clinic, recreation and respite centre, and camp for children with
  disabilities and complex medical needs. Our centre supports children aged **6 weeks to 21 years**…"*
  with the programme list (*"a licensed daycare and specialized school; an accredited high school;
  an on-site therapy clinic; early intervention for infants; **overnight and weekend respite**;
  adapted sports; life skills programs for teens; a state-of-the-art hydrotherapy pool"*).
  **The age band is the movement**: the registry says *"Infants, youth and teens"*; the operator
  publishes **6 weeks to 21 years**. Note also the unusually open second clause the register flagged
  — *"therapy clinic open to the public - no diagnosis or disability necessary"* — which widens who
  can walk in and should reach served prose. Y379/Y380/Y381 (Camp18 with the CWELCC fee cap, Camp
  Lionheart, and the **$50/night respite apartment**) attach here. **MERGE, do not duplicate.**
- **Y082 Participation House Markham → SHIP**, and it supplies the fact §D7 was missing.
  First-party, quoted: *"Participation House Markham offers a home to more than 100 adults with
  disabilities in York Region. We have **three group homes and four assisted living locations** in
  Markham, Ontario"*. **⭐ THE TWO-DOOR INTAKE SPLIT, which the registry record does not carry:
  assisted living applies through ASAC** — quoted from PHM's own page, *"For more information, or to
  apply, please visit https://cilt.ca/programs-and-services/asac/asac-application-and-guide"* —
  **while the group homes do not.** A York delivery agency's own live page confirming our carried
  `loc_cilt` route is current is an unusually good corroboration, and **the split is the answer**: a
  family told "apply through ASAC" for a group home has been sent to the wrong door.
- **Y268 YCDSB Pathways to EmployABILITY → the `NO-ELIGIBILITY-PROSE` flag is now WRONG and must be
  cleared at build.** The prose exists, recovered from raw HTML inside a `javascript:void(0)`
  accordion — quoted: *"Ideal student candidates for the PEP are: **at least 16 years old**;
  typically participating in non-credit programs; **identified with a Mild Intellectual Disability
  (MID), Developmental Disability (DD) or Autism Spectrum Disorder (ASD)**…"* **Ages 16+,
  published.** A named funded support, quoted: *"**Providing funding for transit as a means to
  travel to and from the workplace**"* — plus transit/pedestrian training, AAC devices and assistive
  technology. Route, quoted: *"Admission into this program is via application in consultation with
  the Itinerant Work Experience Teacher and Special Education teacher."* Contact 320 Bloomington Rd
  W, Aurora L4G 0M1 (`L`-postal ✓) · 905-713-1211 · **pep@ycdsb.ca**.
  ⚠ **Currency is mixed and must be stated, not smoothed:** the flyer is *"Revised Jan 2022"* —
  outside the trust window — **upgraded by a live 2026 mailbox** evidenced at the 2026-05-07 YCDSB
  transition symposium. **Ship the eligibility; date it to the 2022 flyer.**
  ⚠ **And the structural defect the register names is real and should reach the row's notes:** *"a
  board program whose only description lives on Google Drive and Canva cannot be verified or
  monitored."* Off-domain flyer hosting means this content can vanish without the board's site
  changing at all.

### I5. Y415 — a benefit that QUIETLY ENDED and that York still offers in a live-linked document
**VERIFIED ABSENCE, and the strongest currency finding in the Z2 axis.** MCCSS Directive 7.1
(*"Updated: May 20, 2026"*), footnote 3, quoted: *"**Effective March 1, 2025, the Full-time
Employment Benefit is no longer available in Integrated Employment Services (IES) sites.**"*
Directive 7.4 corroborates. **And York's own Job Search Handbook — linked TODAY from a live York OW
page — still offers it.** Any answer built from that handbook offers a family a benefit that ended
eighteen months ago. **This is the inverse of the Kinark case**: there, a registry outlived a
closure; here, **the service manager's own live-linked document outlives the province's rule
change.** First-party is not automatically current either — *a document is only as fresh as the last
time someone re-read it*, and York links a **2014** handbook (cover code `6367 01_2014`, PDF
CreationDate 2014-01-27) as current guidance.
**⚠ Consequence for Y414** (extended health on leaving OW, SHIP from **page 19 of that same 2014
handbook**): the handbook is demonstrably stale in at least one place. Y414's sub-agent did the
right thing — it **tested the prose against the current directive** rather than trusting the PDF.
**Any other fact taken from that handbook needs the same treatment, individually.** Do not ship
handbook facts as a block.

### I6. Y424 Vision Loss Rehabilitation Canada — Newmarket — the refutation that cuts both ways
Left at **NEEDS-VERIFICATION** by the fold and it should ship on the evidence recorded: VLRC's
**own locations page** lists *"Newmarket: 1091 Gorham St, Suite 202"*, and centralhealthline 130378
(updated **2026-05-27**) enumerates **all nine municipalities by name** in Area Served, with
*"Fees: Free."* **This simultaneously fills the adult half of the vision-loss cell and refutes
critic #2's N4**, which closed the axis with *"No York-located CNIB/VLRO office found … the adult
side is a routing row on the provincial register, not a York row."* **It is a York office.**
The lesson is critic #2's own S2-6 in reverse: **he closed an axis on a null search while the
registry AND the operator's own site both carried the positive.** A null search is not an absence.

---

## J. ⭐ The transportation cluster — and the CHATS trap is REAL but STATED TOO ABSOLUTELY

### J1. ⛔ CHATS (Y285) — the sweep's sentence would give the wrong answer in exactly the hard case
**The sweep's version, carried through two files and my own brief:**
> *"CHATS is unable to provide wheelchair-accessible transportation to residents of York Region."*

**What CHATS's own document says, recovered and quoted today (2026-08-20 09:15):**
> *"CHATS has no service available for wheelchair dependent clients in York Region, **unless the
> client is going to a location not serviced by Mobility Plus (YRT+)**."*

**The exception is the whole answer.** The absolute version tells a wheelchair user "CHATS is not
for you". The real rule says CHATS **is** their option **precisely when York's own paratransit
cannot take them** — i.e. the **out-of-region trip**, which is the hard case: the out-of-town
specialist appointment, the hospital in another region. **Our data would have shut the one door that
was open**, and it would have done so with a quoted sentence, which is the most convincing way to be
wrong.

**How it was recovered, and it is a new trap in its own right.** `https://www.chats.on.ca/transportation`
**301-redirects to `http://chats.on.ca/transportation`** — an **HTTPS→HTTP downgrade** — and that
page-shaped path serves **`application/pdf`, 219.8 KB**, not HTML. An agent expecting a web page
gets binary and is likely to record it as empty or unreadable. Extracted with `pypdf`.

**⚠ Two corrections this forces:**
1. **`00_corrections_11_axes.md` B-2 attached the https→http 301 warning to the WRONG HOST.** It
   says the warning on **`routescc.org`** *"DID NOT REPRODUCE"* — correct, and I confirm it: Routes
   loaded cleanly over HTTPS today. **The host that actually does it is `chats.on.ca`.** The
   observation was real and the attribution was wrong, which is why it looked like a false alarm.
2. **⚠ CURRENCY — the quoted document is FIVE YEARS OLD.** PDF metadata: `/CreationDate
   D:20201015`, `/ModDate D:20210611`, `/Author DONNA`, Microsoft Word. **It is linked from a live
   path today**, which is exactly the Y415/FTEB shape — *a document is only as fresh as the last
   time someone re-read it*. **Ship the exception, and date the quote to 2021.** Then phone it: the
   Mobility Plus carve-out is the kind of interagency arrangement that changes without a web edit.

**Also recovered from the same document, none of it in the register, all quoted:**
- **Persons Served:** *"Older adults, and persons over the age of 18 with a physical or cognitive
  condition needing a non-medical escort, who find it physically/financially difficult to use taxis,
  or are ineligible for municipal accessible transit."* — **18+ with a physical OR COGNITIVE
  condition**, which is a wider disability hook than the register carries.
- **Eligibility:** *"Persons over 55 **and** adults who are ineligible for or unable to use other
  publicly funded transportation services due to physical or other barriers"* — **note the `and`:
  this is not a 55+ programme**, and reading it as one (the obvious skim) excludes our whole
  population.
- **The four gates that decide whether a person can actually use it**, quoted: *"be able to enter
  and exit the agency vehicles with limited assistance (i.e. arm for support)"* · *"not require
  continuous supervision, unless an escort is present"* · *"meet CHATS guidelines for wheelchair
  transport, if a wheelchair is required"* · *"have a pathway from his/her door to the vehicle that
  is safe and free of obstacles and hazards"* · *"consent to participate in a telephone assessment,
  or at the Service Coordinator's discretion, a home visit"*.
  **"Not require continuous supervision" is this project's most-measured trap, hit again** — the
  third door in York (after ASAC and "Independent Living") that excludes much of the
  developmental-disability population by a capability test rather than a diagnosis test. **The
  escort clause is the mitigation and must travel with the gate**: supervision is disqualifying
  *unless an escort comes along*.
- **Exclusions:** those who *"demonstrate behaviour that may put others/himself/herself at risk"*
  and those who *"are eligible for municipally funded accessible transportation services"* — the
  second is the mirror of the Mobility Plus carve-out and confirms the logic: **CHATS is designed to
  sit where the municipal service does not reach.**

### J2. Routes Connecting Communities (Y284) — clean, and the age claim is confirmed STRONGER
`routescc.org/transportation` — **200 LOADED-OK over HTTPS, real body, 2026-08-20 09:15** (no
downgrade; B-2 confirmed).
- **Eligibility, quoted:** *"residents of York Region who cannot, because of their financial,
  physical or mental challenges, travel by conventional transit or taxi."*
- **⭐ NO AGE REQUIREMENT IS STATED ANYWHERE ON THE PAGE.** That confirms correction **B-1** — *"the
  Routes CC age claim is understated, and the correct version is stronger"* — from the operator's own
  current page. In a service class where nearly everything else is gated at 55+ or 65+, **an
  all-ages community transportation service in York is a materially different answer** and must not
  be flattened into the seniors category by association.
- **Catchment:** York Region, destinations *"within 160km round trips"* — so out-of-region medical
  travel is in scope, which pairs directly with the CHATS carve-out above.
- **⚠ The fee structure has a rule a family will not expect, quoted in substance:** self-funded
  clients pay by distance, and **a one-way trip is billed at the two-way distance**. Extra stops $2
  each (max 2); an appointment exceeding 2 hours incurs **double fare** minus an admin fee. **Fee
  subsidy assistance is available for those in financial need** — that last clause is the row's most
  useful sentence and is absent from the register.
- **⭐ The booking window is the operational fact that decides the answer: rides must be booked by
  4 PM Wednesday for the following week** (dispatch Thursdays); last-minute requests *may* be
  accommodated with confirmation the day prior. **This is not a service you can use for an
  appointment booked on short notice**, and a caregiver needs to know that before they rely on it.
- **Currency:** no explicit date or copyright year; the fee graphic is named **`NEWFEES2026`** — a
  first-party 2026 signal, but a filename is thin. **Treat as adequate for existence, not for the
  fee figures**; the fees go to the phone item.
- **⚠ Registry-richer-than-operator, the Doane House shape:** the accessibility specifics the sweep
  carried — **one accessible van**, *"up to 3 wheelchairs … and 3 walk-ons"*, **"all wheelchair
  clients must be accompanied by caregiver"**, and the exclusion of *"those using wheelchairs wider
  than 28 inches"* — **are NOT on the operator's own page**, which mentions only an *"Accessibility
  Vehicle"* option. Per S2-6, **ship both with attribution**: the operator for the service, the
  registry for the specifications, and neither presented as resolving the other. **The 28-inch limit
  and the mandatory caregiver are the two facts most likely to turn a booking into a refusal at the
  door**, so they must reach served prose even though they are registry-sourced.

### J3. The York wheelchair-transport answer, assembled
Putting J1, J2 and the municipal cluster's Y405/Y406 together gives the honest picture, which no
single row states:
- **Mobility Plus (YRT+)** is the municipal paratransit and the default.
- **CHATS** is available to a wheelchair user **only for destinations Mobility Plus does not serve**
  (2021 document — confirm).
- **Routes CC** has **one** accessible van, needs a caregiver, excludes chairs wider than 28 inches,
  and needs a week's notice.
- **Vaughan** offers accessible taxis at meter rate (Y404).
- **There is no disability fare on YRT conventional service (Y405) and no taxi scrip in York
  (Y406).**

**That is a thin answer, and the thinness is itself the finding.** It should be stated plainly to a
family rather than concealed by listing four providers as though each were a full option.

---

## K. The camp cluster (Y379–Y393) — entity confirmed, and the two pricing traps stand UNRE-VERIFIED BY ME

### K1. Shadow Lake Centre (Y382) — entity and location confirmed first-party today
`shadowlakecentre.ca/welcome-to-shadow-lake-centre` — **200 LOADED-OK, real body, 2026-08-20 09:17.**
- **Entity/location:** *"15041 9th Line, Stouffville, ON **L4A 3E4**"* — an **`L` postal, so the
  facility is in York Region** (Whitchurch-Stouffville), operated by **Community Living Toronto**.
  905-640-6432 · shadowlake.office@cltoronto.ca. Operating *"Since 1965"*.
- **In-population, quoted:** camps for *"people with an intellectual disability"*; the site also says
  it *"offers camp experiences for people of all abilities"* and the PA Day Camps are for *"children
  and youth of all abilities."* **Both framings are on the operator's own page** — the row must carry
  the intellectual-disability programme as the disability-specific offer and not let the
  "all abilities" marketing line blur it.
- **Programmes:** Summer (June–August) · **Year-Round Day, Weekend and Week-Long camps
  (September–April)** · PA Day Camps (September–May) · facility rentals. **The year-round weekend and
  week-long camps are the respite-shaped offer** and are the part a caregiver actually needs.

**⭐ Why eleven finders missed it, and the rule that follows.** Community Living Toronto's
MyCommunityHub agency record carries postal **M5R 2S7** — **so any operator-postal filter puts a
York facility in Toronto.** Finder 14 measured the scale of this: **36 of 91 York-facility
programmes (40%) have an out-of-York operator.** **Every prior modality filtered on operator.**
**Consequence for the grid: the `camp_subsidy` and `respite_provider` cells were assessed against a
systematically incomplete camp set.** The rule is *enumerate by FACILITY address, not by operator*
— and finder 14 generalises it further: **five OCA records matched a York place-name but resolved
outside York, and one is slugged "Richmond Hill" for a Vaughan address. Only the street address is
reliable** — the `M`/`L` postal rule extended to slugs and place-name fields.

### K2. ⚠ THE TWO PRICING TRAPS — I did NOT re-verify them today, and I am saying so rather than restating them as verified
My guessed path `shadowlakecentre.ca/camp-fees` **404s** (recorded so nobody guesses it again). The
fee ladder lives behind a page I did not locate, so **the following stand on finder 14's first-party
work of 2026-08-19, not on mine.** They are build-critical and should be re-confirmed at build:

1. **The booking platform under-states the price by 2.4×.** Shadow Lake's own site publishes a
   **six-tier 2026 support ladder — 1:1 $5,500 down to 8:1 $2,250 — and MyCommunityHub lists only
   the 8:1 tier.** A family pricing an overnight respite week off the platform budgets **$2,250** for
   a child who needs 1:1 and will be charged **$5,500**. **Rule: for any camp, the operator's fee
   page beats the booking platform, and any price we publish must name the support ratio it is
   for.** Converse case, same operator: the **PA Day Camp ($75/day, ages 5+, 2026 dates Jan 30 /
   Jun 5 / Jun 26) exists ONLY on the operator site and not on the platform.** **Neither source is
   complete alone** — which is the general finding, and it applies to `mycommunityhub.ca` (Y229)
   wherever we cite it.
2. **⛔ DO NOT TELL A FAMILY A SHADOW LAKE SUBSIDY EXISTS.** The camp's own fee page says
   *"**Financial assistance through Shadow Lake is not available at this time**"* and routes families
   to the **Choices that Can Change Lives Fund** — **whose own page says it is paused until October
   2026, while the camp still advertises a September 30 deadline.** **The camp advertises a deadline
   for a fund that is not open.** Ship the negative, name the fund as a watch-item with its stated
   pause, and **do not publish the Sept 30 date as if actionable.** (That fund is **Y383**, correctly
   left at NEEDS-VERIFICATION.)
3. **The scheduling fact that matters more than price to a high-support family: every 1:1 session is
   `Closed` for the whole of fall 2026** while 3:1/4:1/5:1 remain open. **The top-support tier sells
   out by mid-August** — so for the family with the highest needs, the answer in August is "not this
   year", and saying so is more useful than a price.

### K3. ⭐ CWELCC — a camp-subsidy route the grid does not know about, and it is NOT a York quirk
Kayla's Children Centre's **licensed-daycare** status pulls its camp inside the **Canada-Wide Early
Learning and Child Care** fee cap. Quoted first-party: *"**Fees covered as part of the CWELCC
subsidy system for students under 6.**"* Effect on the published 2026 table: **$585 against $3,312
for the same five-week session — 82% off, roughly $2,700 per child per summer.**

**This is a general mechanism.** Any disability camp run by a **CWELCC-enrolled licensed child-care
operator** can carry the capped rate for ages 2–5. **Nobody on this sweep named it**, and it should
be checked against **every carried and candidate camp with a licensed-daycare operator, in York and
in the other eleven areas.** It is the largest single dollar figure this verification surfaced and
it is a mechanism, not a programme — which is exactly the kind of thing a per-row sweep cannot see.

### K4. The camp absences are strong and their method survives scrutiny
**Y387** correctly puts **19 mainstream York camps that merely DECLARE accommodation** out of scope.
The reasoning is the brief's own test 4 applied to a directory taxonomy: **the Ontario Camps
Association `supports` field is self-declared ACCOMMODATION, not eligibility** — and ranking by
`supports`-node count *"would have ranked the two real finds LAST."* **The eligibility prose is the
filter, and a taxonomy is not eligibility prose.** Y390 (no Easter Seals camp in York), Y391 (DANI
runs no camp, and `dani.org` is squatted — I re-measured it today, §B) and Y392 (no Camp Awakening,
Extend-A-Family, Silent Voice or Bob Rumball camp in York) each carry a named method.
⚠ **One domain trap recorded so the next sweep does not repeat it: `ontariocamps.ca` is the WRONG
domain** for the Ontario Camps Association — it refuses curl (000), r.jina.ai (422) and WebFetch
(ECONNREFUSED). **The live directory is `ontariocampsassociation.ca`.** A finder who probed the
first and stopped would have recorded **a false absence for the entire camp axis.**

---

## L. Two late resolutions

### ⭐ L1. Y302 Variety — the York catchment IS first-party, and a keyword search for "York" would never have found it
Earlier in this file (E9) I recorded Variety's York catchment as resting on a registry record,
because `varietyontario.ca`'s homepage does not name York Region. **The programs page settles it
first-party.** Variety's own page states its programmes run at partner facilities across
**"Toronto, Vaughan, Markham, and London"**, with future development in *"Toronto, Vaughan, Markham,
Beeton, Peel, and London"*.

**Vaughan and Markham are both York Region municipalities.** So the operator's own estate establishes
a York presence at two named municipalities — **and it does so without ever using the words "York
Region".** A keyword scan of that page for *"York"* returns nothing.

**This is the dossier's own method rule firing at a new site**: *"when a register lists ENTITIES and
you need COVERAGE, a place-name grep cannot answer the coverage question."* Here it is not a
register but an operator's page, and the same failure applies — **the coverage is expressed in
municipal names one level below the region's name.** *"I searched for York and found nothing"* is
exactly the shape of silent failure this project keeps paying for, and it would have fired here.

⚠ **A live illustration of the same trap, worth recording because it happened to a tool inside this
run:** the extraction I used returned the sentence *"Vaughan and Markham are mentioned, but these
are not York Region municipalities."* **That is wrong — both are in York Region.** A summarising
layer got the geography backwards on the exact fact in question. **Read the quoted source text, not
the summary of it**, whenever geography is the thing being decided.

**Revised verdict: Y302 → SHIP**, with catchment **first-party** (Vaughan and Markham partner
facilities) and currency **first-party** (© 2026 + a 2026 Impact Report). **The row must still say
plainly that the flagship is a 76,000 sq ft Scarborough facility a York family travels to** — a
partner-facility programme in Vaughan is a different offer from the Variety Toronto building, and
conflating them over-promises. **No eligibility gate, no age band and no fee is published anywhere I
loaded** — only *"all children regardless of ability"*, which is a positioning line, not an
eligibility gate. **Fees and ages → PHONE.**

### L2. Y274 Huntington Society — contacts recovered, currency still open
The Resource Centre for **Toronto and York Region** is real and staffed: **Rozalia ("Rozi")
Andrejas, MSW, RSW, Resource Centre Director**, **905-787-1645**, toll-free **1-877-573-7011**,
**randrejas@huntingtonsociety.ca**; national office 1-800-998-7398 / info@huntingtonsociety.ca;
Monday–Friday 09:00–17:00 excluding statutory holidays. **The 905 area code is consistent with a
Toronto-and-York centre rather than a national desk.**
**A named current director with a working direct email is a strong entity-and-contact leg**, and the
register carried none of it. **It is not yet a dated currency leg** — that needs
`huntingtonsociety.ca/family-services-team-list/`, which I did not load.
⚠ My guessed path `huntingtonsociety.ca/living-with-huntington-disease/family-services/` **404s** —
recorded so it is not guessed again. The real paths are `/family-services-program/`,
`/family-services-team-list/` and `/get-support/`.
**Verdict: NV-HOLD on currency, with the contacts upgraded.** One page-load closes it at build.
