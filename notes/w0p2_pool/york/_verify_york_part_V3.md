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
