# York W0P2 — FINDER 10 (axes A1 + A2) — CORRECTIONS

Standing Rule 1 applied literally: **every claim below is diffed against the row as it stands in
`data/`, with the carried field quoted beside my claim.** Where I could not check, the claim is
marked `UNVERIFIED-AGAINST-ROW`. I did not edit anything under `data/`.

---

## C-10-1 ⭐ `loc_csviamonde_specialed` and `loc_cscmonavenir_specialed` are scoped to Hamilton, but
## both boards' territories include York Region — the rows will mis-answer a York francophone family

**CARRIED ROW, quoted from `data/local_resources.csv`:**
- `loc_csviamonde_specialed` — `serves_municipalities: Hamilton` ·
  `service_system_region: Region-wide (Ontario peninsula / Greater Golden Horseshoe)` ·
  summary: *"CS Viamonde is the French-language public school board whose territory includes
  Hamilton."* · notes: *"REGION-WIDE (Hamilton is within territory, not Hamilton-specific)."*
- `loc_cscmonavenir_specialed` — `serves_municipalities: Hamilton` ·
  `service_system_region: Region-wide (Niagara to Peterborough)` ·
  summary: *"…whose territory includes Hamilton (with a Hamilton satellite office)."* · notes:
  *"REGION-WIDE (Hamilton within territory)."*

**MY CLAIM:** the two rows' own `notes` and `service_system_region` already say the boards are
REGION-WIDE and that Hamilton is *within* the territory rather than the territory — but
`serves_municipalities` says `Hamilton` alone, so any geography-matched retrieval for a York
francophone family will miss them. York is inside "Greater Golden Horseshoe" and inside "Niagara to
Peterborough" on the rows' own words. **This is the sweep's C-CRIT-1 failure mode one level down:**
the critic showed that a *place-name scan* of O. Reg. 398/93 cannot answer "does any designated
agency SERVE York"; the same applies here — the rows answer "is this board Hamilton's board", not
"whose board is this".

**STATUS: FLAGGED, NOT SETTLED BY ME.** I did **not** load either board's York-specific pages —
sub-agent A was assigned CS Viamonde and CSC MonAvenir and its file
(`10_sub_a_boards.md`) is the evidence to read before acting. **Do not widen
`serves_municipalities` on my say-so.** Two further reasons for care:
1. Widening `serves_municipalities` is a **reclassifying edit and a full gate under §4A** — the same
   reason `loc_centre_diverse_learners` carries the note *"the Hamilton half is not carried here
   because widening serves_municipalities is a reclassifying edit and a full gate under §4A."*
   The precedent says: create the York rows, do not silently widen the Hamilton ones.
2. The right fix is probably **new York rows** (`loc_csviamonde_specialed_york` shape or a York
   board family), not an edit to the Hamilton rows — which keeps each row's address, phone and
   satellite-office facts locally true.

---

## C-10-2 ⭐ `ldayr.org` must never be stored — the domain is squatted, and YRDSB still publishes it

**CARRIED ROW:** none — Antonio carries no Learning Disabilities Association row for York.
(The nearest carried row is `loc_centre_diverse_learners`, whose notes already record the identical
hazard for Halton: *"Do NOT cite ldahalton.ca — it 403s and is frozen at 2016 content."*)
`UNVERIFIED-AGAINST-ROW` is not needed: there is no York row to contradict.

**MY CLAIM, with evidence:** `https://ldayr.org/` returns **HTTP 200, 11,338 bytes, of a Turkish
online-casino page** ("Abebet Casino" welcome-bonus copy). It is not the association's site in any
form. The live organisation is **`https://ldays.org/`** — Learning Disabilities Association of
York-Simcoe — HTTP 200, 100,159 bytes, with events dated August 2026.

**⭐ ESCALATION — it is TWO boards, not one.** Sub-agent A's transcription of YCDSB's live SEAC page
(`https://www.ycdsb.ca/programs-services/special-education/special-education-advisory-committee-seac/`,
LOADED-OK, 256,199 bytes) shows the York **Catholic** board hyperlinks its SEAC member "Learning
Disabilities Association of York-Simcoe" to **`http://ldayr.org/`** — the same squatted domain. So
both York English-language school boards currently route families to it. This is no longer a stale
link on one page; it is a pattern, and it is the strongest single argument for shipping an LDAYS row
with the correct URL and the LDAYR alias.

**The consequence for the sweep, not just for us:** YRDSB's own family-facing directory
(`https://www2.yrdsb.ca/community/community-supports`, LOADED-OK) publishes *"The Learning
Disabilities Association of York Region … 9040 Leslie Street, Suite 208, Richmond Hill, ON L4B 3M4 ·
905-884-7933 · 1-866-7053297 · **info@ldayr.org**"*. A caregiver following the school board's own
index reaches a squatted domain. If Antonio ships an LDAYS row it should carry `ldays.org` and the
**LDAYR alias** so old referral lists resolve — exactly the treatment C-CRIT-9 prescribed for
Blue Hills → York Hills.

---

## C-10-3 The critic's lead list needs two scope corrections (VOICE and ABC)

**SOURCE CLAIM, quoted from `09_critic.md` §2 "Leads surfaced but NOT worked to the bar":**
*"Ontario Parents of Visually Impaired Children (OPVIC) and VOICE for Deaf and Hard of Hearing
Children — **both hold current YRDSB SEAC seats**"* and *"Association for Bright Children of Ontario
— York Region North and York Region South — two SEAC seats; **gifted/LD overlap population**."*

**CORRECTION (a) — the seats are allocated, the representatives are vacant.** On the roster page
itself (updated 2026-08-10) the representative field for **OPVIC**, **VOICE** and **Community Living
Georgina** all read **"TBD"**. "Holds a current seat" is right about the organisation's standing and
wrong as a currency signal for the organisation itself. My currency for OPVIC and VOICE therefore
comes from their own sites (© 2026 OPVIC; VOICE Camp 2026 registration), not from the seat.

**CORRECTION (b) — ABC has no LD overlap in its own prose, and its York address is in Peel.**
ABC Ontario's own scope line is *"providing information, advocacy and support to parents of bright
and gifted children and adolescents"* — no disability gate anywhere on the provincial site or the
York chapter page. Under Antonio's disability-relevance inclusion rule that is **out of scope**, not
a "gifted/LD overlap". Separately, both York chapters publish **c/o 4 Simpson Road, Bolton, ON
**L7E** 1G9** — Bolton is in **Caledon, Peel Region**, not York. And the York chapter page's entire
content is *"currently seeking more local volunteers."*

**CORRECTION (c) — VOICE has no York chapter.** Its own Chapters page lists Hamilton/Halton/Niagara/
Peel, London, Saskatchewan, Near North (vacant), Ottawa, Toronto, Thunder Bay (vacant),
Waterloo/Wellington (vacant) — and invites readers to start one. VOICE is a **provincial** body
(Oakville, **L6H** — Halton), not a York-local one.

---

## C-10-4 LDAYS address conflict — the school board's two pages disagree with the organisation

**CARRIED ROW:** none (no York LDA row exists). `UNVERIFIED-AGAINST-ROW` not applicable.

- **Organisation's own site footer (`ldays.org`, every page):** *"9030 Leslie Street, Unit 216,
  Richmond Hill, ON, **L4B 1G2** · Phone: (905) 884-7933 · Toll Free: 1-866-705-3297 · Fax: (905)
  770-9377 · Email: info@ldays.org"*
- **YRDSB SEAC roster:** *"9040 Leslie Street, Unit 208, Richmond Hill, Ontario **L4B 3M4**"*
- **YRDSB community-supports directory:** *"9040 Leslie Street, Suite 208 … L4B 3M4"*

Different street number, different unit, different postal code. **Take the organisation's own site.**
Flagged so a verifier does not "correct" the right address to the board's stale one.

---

## C-10-5 (minor) The critic's F2 currency caveat on DSAYR is superseded

**SOURCE CLAIM, quoted from `09_critic.md` F2:** *"currency ⚠ — the site's news feed is empty; the
SEAC seat is the best currency signal → one phone/email touch before shipping."*

**SUPERSEDED, from the org's own WordPress REST API:** `https://dsayr.ca/wp-json/wp/v2/posts` returns
seven dated posts, most recent **2026-06-06 "21st Annual DSARY Summer Picnic"**, with **2026-02-21**
Winterfest Bowling, **2025-10-26** 21st Annual Buddy Walk and **2025-10-02** AGM and Speaker Night.
The blank front-page tile is a broken Events-Calendar query (`/wp-json/tribe/events/v1/events`
returns total 0), not dormancy. **No phone touch is required to establish currency.** The membership
FEE is still unpublished and remains a phone item — a different question.

**CARRIED ROW:** none for DSAYR. The Halton analogue `loc_halton_down_syndrome` is carried
(*"A parent-led Halton association for people with Down syndrome at every stage of life"*,
`last_verified_date: 2026-08-17`, confidence high) and is the row shape to copy.
