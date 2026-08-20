# Finder 14 (York axes N1/N2/N3) — CORRECTIONS REGISTER

Each item is diffed against the row **as it stands in `data/`**, with the carried field quoted.
Rows read from `data/local_resources.csv` and `data/programs.csv` on **2026-08-19 ~21:15**.
⚠ Per the sweep's own "timestamp the diff" rule (earned twice on this run), these diffs are true
as of that read; re-read before acting if time has passed.
**Nothing under `data/` was edited by me.**

---

## N1-C1 ⭐ `loc_cilt` / the York March-of-Dimes toll-free number — THREE SOURCES, TWO NUMBERS, AND THE CURRENT GUIDE CONTRADICTS ITSELF → PHONE

**Status of the critic's instruction.** `13_critic2.md` F2-3 flagged: "toll-free appears as
1-800-537-0315 on 131079 and 1-800-567-0315 on 131080 — **take the number from marchofdimes.ca,
not from either record**." That instruction is not sufficient, because the conflict is not a
registry transcription error.

**What I established from first-party sources (2026-08-19):**

| Source | Block | Number |
|---|---|---|
| CILT **ASAC Application Guide, revised 2026-06** (first-party, current) | MoD **Attendant Outreach — York Region and South Simcoe** | **1-800-537-0315** |
| CILT ASAC Application Guide, revised 2026-06 | MoD **York Region Program** (supportive housing) | **1-800-567-0315** |
| CILT ASAC Application Guide, revised 2026-06 | MoD **Vaughan Congregate Care Program** | **1-800-537-0315** |
| CILT ASAC Application Guide, revised **2021-02** (mirror on marchofdimes.ca) | **every** MoD block | **1-800-567-0315** |
| **marchofdimes.ca/en-ca/programs/acsh/attendantcare** (MoD's own site, current) | regional contact list, "**York Region:**" | **1-800-567-0315** |

**Reading:** `567` is what MoD publishes about itself and what the 2021 guide used throughout;
`537` appears **only** in the 2026 guide, in two of its three MoD-York blocks. The most likely
explanation is a digit transposition introduced during the 2026 revision — **but CILT's guide is
the document the family is actually handed**, so a family may well dial 537.
**Action: PHONE both numbers before build.** Do not silently pick one. If 567 is correct, this is
worth reporting to CILT — it is a live wrong-number in the current application guide for the door
Antonio's own `loc_cilt` row sends every York family through.
**Logged to `notes/phone_ledger.md`, area: york.**

---

## N1-C2 ⭐ "Marshall Supportive Housing" is NOT a March of Dimes building — the critic's framing would send a family to the wrong landlord

**The critic's wording (13_critic2.md F2-3(b)):** "**Marshall Supportive Housing** — Attendant
Services Program (Richmond Hill)… Accessible apartments with **24-hour** personal care."
This reads as an MoD-owned supportive-housing site, and the name "Marshall Supportive Housing"
does not appear in CILT's guide at all — the guide calls it simply "**1. Richmond Hill — 25
Marshall Street**", a *site* under "MARCH OF DIMES CANADA - YORK REGION PROGRAM".

**What I established, first-party:** `marchofdimes.ca/en-ca/programs/acsh/nphl` — MoD's own
**Non-Profit Housing Corporation** page — enumerates its **entire owned portfolio**: Bishop
Alexander Carter House (Sudbury), Jason's House (Hamilton), Jean and Howard Caine Apartments
(Oakville), Standing Oaks (Sarnia), Wade Hampton House (Sudbury). **No York site.** (Page is
current; it links a 2024-2025 NPHC Annual Report.)

**Consequence:** at 25 Marshall St, 65 Founders Way and 919 Clark Ave W, **MoD delivers the
attendant service; it is not the landlord.** And the 2026 guide says the rent side runs elsewhere —
quoted: "**Rent subsidies may be available through an application for Rent-Geared-to-Income (RGI)
housing for York region.**"
**Build instruction:** these are **two applications** — ASAC for the attendant service, York Region
RGI for the rent — and `prog_york_housing_subsidy` is already carried, so this is a **program
interaction**, not a new program. Do not write "apply to March of Dimes for the apartment."
**UNVERIFIED-AGAINST-ROW:** no `data/` row for these sites exists yet, so this corrects a *candidate*
and a *critic's resolution*, not a carried field.

---

## N1-C3 ⭐ `loc_participation_house_toronto` — a live NAME-COLLISION trap; the carried row gives a reader no way to know a second, different "Participation House" runs York

**Carried row (`data/local_resources.csv`, read 2026-08-19 ~21:15):**
- `name`: "**Participation House Toronto**"
- `serves_municipalities`: "**Toronto**"
- `address`: "**1 Burnview Crescent, Toronto, ON M1H 1B4**"
- `parent_org`: "Participation House Toronto Parent Association (PHTPA)"
- `notes` (quoted): "⚠ **DO NOT STORE** participationhousetoronto.org, phtpa.ca, www.phtpa.ca or participationhousetoronto.ca — all DNS FAIL. **THIS ORG HAS NO LIVE WEBSITE OF ITS OWN**…"

**The problem:** **Participation House Markham** is a *different registered charity*
(**#118848738 RR0001**), in a different city, with a **live and actively maintained website**
(`participationhouse.net`, sitemap lastmods through **2026-06-26**), a different intake, and a
different service mix. Both organisations appear in CILT's 2026-06 ASAC guide, in different
geographic sections. The carried row's emphatic "THIS ORG HAS NO LIVE WEBSITE OF ITS OWN" is
correct **for the Toronto body** and is exactly the sentence that would make a future agent
dismiss `participationhouse.net` as a mis-hit.

**Correction to apply:** add a `⚑ SIBLING-NAME WARNING` to `loc_participation_house_toronto`'s
notes — the same shape the row `loc_bob_rumball_toronto` already uses for its Milton sibling,
except that here the two are **not** the same organisation, which makes the warning more
important, not less. Suggested wording:
> ⚑ NAME COLLISION, NOT A SIBLING SITE: **Participation House Markham** (charity #118848738 RR0001,
> `participationhouse.net`, 379 Church St Suite 402, Markham L6B 0T1, 905-294-1008) is a **separate
> organisation** serving **York Region**, with 3 group homes and 4 assisted-living buildings. It is
> NOT this body and does not share its intake. Do not merge, and do not apply this row's
> "no live website" note to it.

---

## N1-C4 St. Luke's Lodge — CILT's current guide and the operator's own page disagree on BOTH municipality and postal code

- **CILT ASAC guide, revised 2026-06 (quoted):** "3. St. Luke's Lodge — **49 Green Lane, Markham, ON L3T 5W4** (Bayview Ave.& John St.)"
- **Participation House Markham's own contact page (quoted, lastmod 2026-05-28):** "**St. Luke's Lodge — 205-49 Green Lane, Thornhill, Ontario L3T 7M9** — 905-731-0792"
- **CILT ASAC guide, revised 2021-02 (quoted):** "3. St. Luke's Lodge — **49 Green Lane, Thornhill, L3T 7M9**"

So CILT **changed** the municipality and postal code between 2021 and 2026, moving *away* from what
the operator itself still publishes. Street number and cross-streets agree throughout; this is one
building. Thornhill straddles the Markham/Vaughan boundary, so "Markham" and "Thornhill" can both
be defensible — **the postal codes cannot both be right.**
**Per the critic's own S2-6 tie rule** (when a registry/third party and the operator's own estate
disagree on a fact, ship the conflict and flag it — neither resolves the other), and noting that
here the *third party is CILT, the referral authority*: **ship the operator's address as primary
(205-49 Green Lane, Thornhill L3T 7M9, 905-731-0792) with CILT's variant noted.** Low stakes —
a family phones the site — but it is a cheap PHONE confirm if anyone is already calling PHM.
**UNVERIFIED-AGAINST-ROW:** no carried row for this site.

---

## N1-C5 ⭐ `loc_cilt` — the stored FETCHABILITY note is now partly WRONG, and it is the kind of note that stops future agents from trying

**Carried `notes` field, quoted verbatim:**
> "⚠ FETCHABILITY, DO NOT RE-DERIVE: cilt.ca defeats curl, WebFetch **AND r.jina.ai** (Cloudflare
> 403 on the root and on every child path, confirmed three ways 2026-08-19). It is bot-blocking,
> NOT a dead site… NEVER record cilt.ca as dead; verify via dfontario.ca + Toronto Central
> Healthline, **or grant a browser extension cilt.ca**. That is why the stored URLs are dfontario.ca
> and the healthline records, not the org's own domain."

**What I established 2026-08-19 (~21:05):** the curl / WebFetch / r.jina.ai half is **exactly
right** and I re-confirmed all three (curl+browser-UA 403 on the guide PDF; r.jina.ai returns
**HTTP 200 with a 482-byte Cloudflare "Performing security verification" body** — a blocked fetch
wearing a 200). **But "grant a browser extension" understates what works:** the **ordinary browser
pane cleared the challenge with no grant and no extension** — `navigate` → **wait ~6 s** → the
Cloudflare JS challenge auto-passes and the real page renders. I then read the ASAC page, extracted
its links, and pulled the current guide.

**Corrections to apply to `loc_cilt`:**
1. **Amend the fetchability note** to: "cilt.ca defeats curl, WebFetch and r.jina.ai (r.jina.ai
   returns a 200 carrying a Cloudflare interstitial — treat as BLOCKED, not thin). **The browser
   pane clears it: navigate, wait ~6 s for the JS challenge, then read.** PDFs on cilt.ca download
   rather than render and cannot be inflated in-page (sandbox CSP breaks `DecompressionStream`);
   transfer them out as base64 and parse with `pypdf`."
2. **`intake_url` is currently** `https://www.torontocentralhealthline.ca/displayservice.aspx?id=166582`
   (a third-party registry record). A **first-party, stable, dated** alternative now exists and is
   independently corroborated: `https://cilt.ca/programs-and-services/asac/asac-application-and-guide/`
   — **which Participation House Markham's own live page cites as the place to apply.** Recommend
   promoting it to `intake_url` (or adding it), keeping the healthline record as the fallback for
   agents that cannot drive a browser. **Note the guide URL itself is version-stamped and will
   move**: today it is `…/wp-content/uploads/2026/07/ASAC-Application-Guide-2026-06.pdf`. Store the
   **page**, not the PDF.
3. **`plain_language_summary` is accurate but incomplete in the way that created this axis.** It
   says, quoted: "*one application covers every attendant-service agency in both regions, so you do
   not apply to each agency separately*" — and then **names no agency**. A family reading it learns
   the door exists and nothing about what is behind it. The York answer is short enough to state:
   **two organisations, March of Dimes Canada and Participation House Markham, nine sites/programs**;
   in-your-own-home care exists (MoD Outreach, region-wide, **capped at 90 hrs/month**) and is a
   different thing from the eight building-tied options. Recommend adding it once the delivery rows
   are built.
4. **A new, quotable, first-party operational fact for the ASAC/attendant answer**, absent from the
   row and from the 2021 guide: "**The monthly maximum number of Attendant Outreach Service hours
   available is 90 (Approximately 3 hours daily).**" Also: "**Outreach cannot provide service on an
   on-call basis**", hours **6 am–midnight**, and — quoted — attendant services explicitly exclude
   "**respite care**", "**supervision**", nursing, PT and OT. That exclusion list is load-bearing:
   families routinely arrive at ASAC looking for respite, and ASAC is not it.

---

## N1-C6 The `prog_york_housing_subsidy` ↔ attendant-supportive-housing interaction is unwritten

The 2026-06 guide attaches the **same sentence** to every York supportive-housing and shared-living
block, quoted: "**Rent subsidies may be available through an application for Rent-Geared-to-Income
(RGI) housing for York region.**" The 2021 guide instead said flatly "Rent subsidies are available."
**The claim got weaker and the route got explicit.** Antonio already carries
`prog_york_housing_subsidy` (Subsidized Housing, rent-geared-to-income — York Region). Recommend a
`program_interactions` entry: *being accepted for attendant services at a York supportive-housing
site does not carry a rent subsidy with it; RGI is a separate York Region application, and the two
waitlists are independent.* This is exactly the multi-hop fact the product exists to make.

---

## Items for `notes/phone_ledger.md` (area: york) — appended there, listed here for the register
1. **MoD York toll-free: 1-800-537-0315 vs 1-800-567-0315** (N1-C1). Dial both; record which answers as March of Dimes York Region.
2. **MoD York Region Supportive Housing — Thornhill, 919 Clark Ave W, L4J 8C1** — new in the 2026 guide, no operator page, no registry record found. Confirm it is open and taking ASAC referrals. 905-773-7758 ext. 6216.
3. **Tony Wong Place age band** — the guide moved from 55+ (2021) to **30+** (2026). Confirm with PHM (905-513-9660) that 30+ is current, since it changes who is eligible by 25 years.
4. **St. Luke's Lodge address/postal** — L3T 5W4 (CILT) vs L3T 7M9 (operator) (N1-C4). 905-731-0792.
5. **PHM Adult Day Services community access** — "as well as community members **where space allows**". Is there capacity for non-residents now, and is there a fee? postmaster@participationhouse.net / 905-294-0944.
6. **York University–Seneca College Attendant Care Program** — present in the 2021 guide, **absent from the 2026 guide**. Folded, moved, or discontinued? ASAC ext. 225 / asac.info@cilt.ca. (Out of scope for York Region either way — see N1-6 — but a clean answer prevents the next sweep re-finding it.)

---

# AXIS N2 CORRECTIONS (from sub-agent A; I read its file back and verified the quotes against it)

## N2-C1 ⭐ `yorkworks.ca` — a dead employment service linked from EVERY live YRDSB page, returning HTTP 200
**What it was:** "Operated by the York Region District School Board, yorkworks has served the
Sutton, Stouffville and surrounding areas… for over 20 years" — a board-run Employment Ontario
service with two offices.
**Its own front page, quoted:** "**** IMPORTANT NOTICE **** It is with great sadness that we must
inform you we will be **closing our offices permanently, effective March 31, 2021**."
**Why it is a correction and not just a null:** `https://www.yorkworks.ca/` returns **HTTP 200,
44 KB** and renders as a working employment service. It appears in the **footer of every current
YRDSB page** — all 12 the sub-agent fetched, including the **2026** Transitions Hub, the Work
Experience Program page and the Adulthood page. A caregiver following the board's own footer link
in 2026 lands on a service that shut in 2021. (Two further tells: last blog post 2017-11-29; a
placeholder "Toll-Free: **1-888-888-8888**" in the header.)
**Action:** never carry yorkworks as live; if any Antonio row or prose ever points at
`yorkworks.ca`, remove it. **UNVERIFIED-AGAINST-ROW:** I grepped `data/` and found no yorkworks
reference, so nothing is carried wrong today — this is a guard, not a repair.
**The residue is NOT a row source:** its closure notice publishes YRDSB's municipality-by-
municipality Employment Ontario referral list (RNC, Job Skills, ACCES, JVS, 360 Kids, VPI, YMCA,
COSTI, Thornhill Hub…). Those are **generic EO providers with no disability hook** = routing
knowledge, not rows, per the brief's scope rule — **and the phone numbers are 2021-vintage.**

## N2-C2 ⭐ `ldayr.org` — the sweep's standing casino-domain warning, now with a source publishing it
The Learning Disabilities Association of York Region's domain **`ldayr.org` returns HTTP 200
serving a casino page** (the sweep's standing example that HTTP 200 is not liveness). **YRDSB's
live Community Supports page still publishes `info@ldayr.org`**, with 905-884-7933 and 9040 Leslie
St Suite 208, Richmond Hill L4B 3M4.
**Two distinct facts for whoever holds the LD cell:** (a) the domain is compromised/parked — never
store it, and never treat its 200 as evidence of anything; (b) **a live school board is publishing
it as a referral**, which is worth knowing when judging how families actually reach (or fail to
reach) that association. ⚠ Cross-area note: the Simcoe ledger carries **LDAYS (Learning
Disabilities Association of York-Simcoe)** with a working `ldays.org` and a Richmond Hill address —
reconcile the two bodies before building either; they may be the same organisation post-merger.

## N2-C3 Project SEARCH — a navigation gap inside YRDSB's own site (not a data error, but a real finding)
**METHOD (sub-agent A):** grep of raw HTML across 16 YRDSB pages. **Project SEARCH is absent from
the board's entire Special Education / Transitions Hub tree** — the "Adulthood" page names only the
Work Experience Program and PEAK. The board runs Project SEARCH, publicises it in its newsroom, and
does not mention it on the pages a transition-planning family is told to read. **This is exactly why
the sweep missed it, and it is worth carrying as a fact about how York families find things** — the
board's newsroom and its service tree are not the same index.

## N2-C4 ⚠ A wrong number that is live on March of Dimes' own page
MoDC's Project SEARCH material still publishes **705-561-0761**, which is its **SUDBURY** Project
SEARCH contact. **Do not use it for York**, and do not let it into a row. (Recorded because a
plausible-looking, first-party, on-topic phone number is the hardest kind of wrong fact to catch.)

## N2-C5 Cross-axis leads surfaced on N2 — handed on, NOT worked to the bar
Found on YRDSB's live Community Supports page (`https://www2.yrdsb.ca/community/community-supports`,
LOADED-OK, 197 KB, one long page of category tables) and on YCDSB's Secondary Transition page, and
**none of them are in `00_inventory_york.md`**: York Regional Police **Vulnerable Person Registry**
and **Project Lifesaver** · **MentorAbility** · **Down Syndrome Association of York Region**
(416-410-3696) · **Family Support Network** (314 Botsford St, Newmarket) · **Autism Unplugged
Learning Centre** (Keswick) · **Good Neighbour Project** · **L'Arche Daybreak** (Richmond Hill) ·
**Reena** (927 Clark Ave W, Thornhill — *note the proximity to 919 Clark Ave W in N1-C2/record 3*) ·
**DeafBlind Ontario Services** · **Base4Success @ 360Kids**.
**Whoever holds the agency/provider axis should sweep that one page** — it is a single high-yield
index nobody enumerated. ⚠ Also recorded so nobody re-hunts it: **STEAR** (YRDSB × Oak Valley
Health skilled-trades co-op) is **OUT-OF-SCOPE — no disability hook in its eligibility prose**; it
is open to Grades 11–12 generally.

---

# AXIS N3 CORRECTIONS (from sub-agent B; I read its file back and verified the quotes against it)

## N3-C1 ⭐ `loc_kerrys_place` and the carried Reena row — camp/respite offers are missing, and the pool's whole camp picture was operator-filtered
**The measured fact that justifies re-opening this:** Community Living Toronto's MyCommunityHub
agency record carries postal **M5R 2S7**, so **any operator-postal filter puts Shadow Lake in
Toronto** — and **36 of the 91 York-facility programmes (40%) have an out-of-York operator.**
Every prior modality filtered on operator. **The `camp_subsidy` and `respite_provider` checklist
cells were therefore assessed against a systematically incomplete camp set.**
**Action:** attach Kerry's Place's York camp/respite offer to `loc_kerrys_place` as depth, and
record against the carried Reena row that **Camp Reena exists only on MyCommunityHub — Reena's own
57-page sitemap publishes no camp page at all.** **UNVERIFIED-AGAINST-ROW** for the specific fields:
I did not diff `loc_kerrys_place`'s stored notes.

## N3-C2 ⭐ MyCommunityHub UNDER-STATES Shadow Lake's price by 2.4× — a platform-vs-operator divergence that would misinform a family
Shadow Lake's own site publishes a **six-tier** 2026 summer support ladder (**1:1 $5,500 → 8:1
$2,250**). **MyCommunityHub lists only the 8:1 tier.** A family pricing an overnight respite week
off the platform would budget **$2,250** for a child who actually needs 1:1 and costs **$5,500**.
**Rule to carry:** for any camp, **the operator's fee page beats the booking platform**, and where
Antonio cites a camp price it must say which support ratio it is for. Converse case on the same
operator: **the PA Day Camp ($75/day, ages 5+, 2026 dates Jan 30 / Jun 5 / Jun 26) exists ONLY on
the operator site and not on the platform.** Neither source is complete alone.

## N3-C3 ⚠ Do not tell a family a Shadow Lake subsidy exists — the two sources contradict, and both are wrong in a different way
Shadow Lake's own fee page, quoted: "**Financial assistance through Shadow Lake is not available at
this time**", and it routes families to the **Choices that Can Change Lives Fund**. **That fund's
own page says it is paused until October 2026 — while Shadow Lake still advertises a September 30
deadline.** So the camp advertises a deadline for a fund that is not open.
**Action:** ship the negative ("no subsidy through the camp at this time"), name the fund as a
watch-item with its stated pause, and **do not publish the Sept 30 date** as if actionable.
⚠ Also carry the **scheduling** fact, which matters more than price to a high-support family:
**every 1:1 session is `Closed` for the whole of fall 2026** while 3:1/4:1/5:1 remain open — the
top-support tier sells out by mid-August.

## N3-C4 ⭐ CWELCC is a camp-subsidy route the `camp_subsidy` cell does not know about
Kayla's Children Centre's daycare licence pulls its camp inside the **Canada-Wide Early Learning
and Child Care** fee cap. Quoted first-party: "**Fees covered as part of the CWELCC subsidy system
for students under 6.**" Effect on the published 2026 table: **$585 vs $3,312** for the same
five-week session — **82% off, ~$2,700 per child per summer.**
**This is a general mechanism, not a KCC quirk:** any disability camp run by a CWELCC-enrolled
licensed child-care operator can carry the capped rate for ages 2–5. **Nobody on this sweep named
it.** Recommend it be checked against every carried and candidate camp with a licensed-daycare
operator, in York and in the other eleven areas. **UNVERIFIED-AGAINST-ROW** — this is a new
mechanism, not a correction to a stored field.

## N3-C5 ⚠ `dani.org` returns HTTP 200 serving a TRAVEL BLOG — the third "200 is not liveness" case on this sweep
The live domain is **`dani-toronto.com`**. Alongside **`ldayr.org`** (200, casino page — still
published by YRDSB) and **`yorkworks.ca`** (200, closed 2021-03-31 — still in every YRDSB footer),
that is **three dead-or-hijacked domains returning 200 in one area sweep**. **The standing rule
should be strengthened from a caution to a procedure: for any org whose only evidence is a domain,
read the page content before recording the domain at all.**
Related, and cheap to get wrong: **`ontariocamps.ca` is the WRONG DOMAIN** for the Ontario Camps
Association — it refuses curl (000), r.jina.ai (422) and WebFetch (ECONNREFUSED). **The live
directory is `ontariocampsassociation.ca`.** A finder who probed the first and stopped would have
recorded a false absence for the entire camp axis.

## N3-C6 The Ontario Camps Association `supports` taxonomy is self-declared ACCOMMODATION, not eligibility
Ranking OCA records by `supports`-node count would have ranked **the two real finds LAST**. Nineteen
mainstream York camps declare accommodation nodes and are **not** disability programs; Shadow Lake
and Kayla's are. **The brief's test 4 applies to directory taxonomies exactly as it applies to
titles: the eligibility prose is the filter.**
Also: **five OCA records matched a York place-name but resolved outside York, and one is slugged
"Richmond Hill" for a Vaughan address. Only the street address is reliable** — the M/L postal rule,
generalised beyond postal codes to slugs and place-name fields.
