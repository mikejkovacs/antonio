# Peel — CORRECTIONS from modality 02 (211 / community index)

Raised by the EXTRACT COMPLETER, 2026-08-19. Nothing under `data/` was edited.
Each item names what is wrong, the evidence, and the recommended action.

---

## C1. `loc_findhelp_211_central` — EXTEND `serves_municipalities` to Peel. Do NOT author a duplicate.

**Current state:** the row has shipped, Toronto/Durham/York-scoped.
**Evidence (the Peel directory's own record for it, `CDR0286`, Last Full Update 09 Apr 2026):**
Areas Served, verbatim: *"Durham Region ; **Peel Region - Some services provided for residents of Peel** ; Toronto (City of) ; York Region"*, and *"In partnership with United Way Greater Toronto, Information Durham (United Way Durham Region), **Peel Region** and York Region"*.
**Action:** add Mississauga, Brampton and Caledon to `serves_municipalities`.
**⚠ Carry the qualifier verbatim.** The source itself says *"Some services provided for residents of Peel"* — it does not claim full Peel service. Extending without the qualifier would overstate the source.
**Also correct the framing, not just the catchment:** 211 is **not** the disability-specific community-information service for Peel. **Special Needs Information Peel (SNIP)** is — free, phone-staffed, TTY, children through adults, holding eligibility criteria and program costs. See extract records 43 and 45. Answering a Peel caregiver with "call 2-1-1" alone routes them to the shallower of two doors.

---

## C2. Mind Forward Brain Injury Services — the published age floor conflicts between two indexes, and a stale duplicate record is the likely cause.

**The conflict:**
- `211central.ca` record 69807476, **Last Updated 19 Apr 2026**: *"Individuals living with the effects of an acquired brain injury and **18 years or older**…"*
- `peel.cioc.ca` record **MHL0082**, **Last Full Update 19 Mar 2020**: *"Ages: **16 year(s) and up**. Adults and youth 16 years and older, living with the effects of an acquired brain injury * medically stable * residing in the Peel Region or Halton or Dufferin County"*

**Recommended action:** take **18+** as the working figure — the 2026 record beats the 2020 one — but **do not record the conflict as resolved**. A two-year gap decides whether a 16-year-old has a door, and Peel Cheshire Streetsville (extract record 3) and CCS Specialized Transportation (record 14) both serve from 16, so a 16-year-old ABI client is not a hypothetical. One question to Mind Forward settles it.

**Two facts the stale record holds that the current one does not, worth carrying either way:**
- Application, verbatim: *"**Call * no referral required**"* — corroborates and sharpens the own-site finding that self-referral is accepted.
- *"Assisted living beds with 24 hour support in **Oakville, Mississauga and Brampton (5 residential facilities)**"* — matches the five named houses found on the org's own site (Goegan House, Williams House, Britannia, Conover, Windsor Hill).

**Source-quality note for whoever maintains Peel's directory:** MHL0082 is a **six-year-old record filed under the organisation's retired name, "Peel Halton Dufferin Acquired Brain Injury Services"** (alternate names "Mind Forward Brain Injury Services ; PHD ABIS"). It is a live source of exactly this kind of contradiction.

---

## C3. The community index's picture of Caledon Community Services is incomplete — and this is a finding about the SOURCE.

**What the index conveys:** CCS as seniors / transitional-care.
**What CCS's own site publishes:** two disability-specific, explicitly under-65 services —
- Specialized Transportation, verbatim: *"**All Caledon seniors 60+. Persons with a disability 16+.**"*, with a full published fare table ($4 in-Caledon → $30 to Toronto) and *"Escorts ride free."*
- Respite Companionship, verbatim: *"**Available for seniors and adults with disabilities**"*
**Currency:** CCS sitemap `lastmod` — `/health/*` 2026-05-25, transportation pages 2026-07-17, donate pages 2026-08-19.
**Action:** carry both as rows (extract records 14 and 15) and carry the **counter-intuitive routing rule** verbatim: *"**Those requiring mobility aids (wheelchair/walker) must apply to Region of Peel's TransHelp program instead.**"* A caregiver will assume the opposite. Without this we will send wheelchair users to the wrong door.
**Method consequence:** own-site verification is not optional. This is a *named, indexed* organisation the index materially under-describes.

---

## C4. ⚠ THE DISABILITY-SPECIFIC DIRECTORY IS NOT A SUPERSET OF THE GENERAL ONE. **MEASURED.**

`snipeel.ca` `GHID=81` "Deaf & Hard of Hearing" returns **16 records serving Peel** and **does not contain the Canadian Hearing Services / Canadian Hearing Society Mississauga Regional Office** (`MHL0162`) — which `peel.cioc.ca`'s own `Deafness` node (SubjID 561) **does** carry, with a **23 Oct 2025** update date, a real Mississauga office and eligibility prose *"Deaf, deafened, hard of hearing persons of all ages"*.

**The most substantial Deaf-serving agency in Peel is missing from the directory built specifically to list Deaf-serving agencies.**

**Action:** any future area sweep must drive **both** the general and the specialist directory. Querying only the special-needs view under-recalls. This is the same class of failure as the measured Brain-Injury-Society-of-Toronto miss under OR-matched keyword search, and it is the second time in this project a "specialist" surface has proved narrower than the general one. Recommend this goes into `landscape_onboarding_runbook.md`.

---

## C5. Two directory data-quality defects worth recording (they will recur)

1. **`CWL1215` (CMHA Peel Dufferin) prints "Last Full Update: 06 Apr 2028"** — a future date, i.e. a data-entry error. Treat that record's date as unusable rather than as strong currency. Any freshness logic that reads CIOC update dates must guard against future dates.
2. **`browsebysubj.asp?Let=0-9` returns HTTP 500** on `peel.cioc.ca` — a genuine server-side bug, not a block. Letters A–Z work. Any numeric-leading subject terms are unreachable through the browse path; use `bresults.asp?SubjID=` directly if one is ever needed.
3. **The HearingLife chain is indexed three-to-four times under both its retired "ListenUp Canada" name and its current one** — a rename the directory has only half-applied. A dedup pass over any CIOC harvest should expect this shape.

---

## C6. `GHID=95` Crisis Response/Support returns only 4–6 records for a region of ~1.5M. **My read: the node is under-tagged, not the service absent.**

Evidence that the service is not absent: the `peel.cioc.ca` general directory's own `Crisis intervention` node (SubjID 534) returns **36** Peel-serving records and `Crisis services (PDN)` returns **8**; and three substantial crisis services surfaced in this sweep that the `snipeel` crisis node does not list — **CMHA Peel Dufferin 24/7 Crisis Support (905-278-9036 / 1-888-811-2222)**, **EveryMind 24/7 crisis response (416-410-8615)** and **SHIP's Short Stay Crisis Support Program (8 beds × 2 sites)**.
**Action:** do not record a crisis-coverage absence for Peel on the strength of the specialist node's count. Same lesson as C4.
