# York Region — evidence dossier (W0 Part 2 retro sweep, 2026-08-19)

# ⚑ TERMINAL STATE: **SWEPT, NOT CONVERGED**

**This is a deliberate label, not an unfinished one.** The runbook's exit condition is that a *fresh*
critic surfaces **≤2** evidence-complete new shippable finds. **Three fresh Fable critics ran. None
cleared the bar.**

| pass | verdict | evidence-complete new finds | what it named |
|---|---|---|---|
| critic #1 (`09_critic.md`) | NOT CONVERGED | **3** | axes A1–A7 |
| critic #2 (`13_critic2.md`) | NOT CONVERGED | **3** | axes N1–N3 (+N4/N5 thin) |
| critic #3 (`15_critic3.md`) | NOT CONVERGED | **4** (strictest reading: **1**) | axes Z1–Z2 |

**Every axis a critic named was then swept** — A1–A7 by finders 10/11/12, N1–N3 by finder 14, Z1–Z2 by
finder 16 — and each sweep produced real rows. The curve did not go dry; it went **systematic**.

**Why "not converged" is the honest label and stopping here is the right call.** The misses were never
residual noise — each critic's finds fell out of *nameable, bounded* axes, and the axes kept being
findable because York's local landscape is genuinely larger than the sweep's initial modality set could
reach. But the last two passes changed character: **critic #3's four finds were mostly completions of
leads already sitting unworked in the pool**, and finder 16's Z1 axis converged as a clean negative
(1 found, 8 verified absent). That is what approaching-but-not-reaching convergence looks like, and
calling it "converged" would be a claim the evidence does not support.

**Nothing here is blocked on more sweeping.** The residue is enumerated in §7 and is dominated by
*verification* work, not discovery — which is the build's job, gated separately.

---

**Status: SWEPT, NOT CONVERGED. Pool and corrections complete; row build is a separate gated session.**
Nothing under `data/` was edited by this sweep. This is a research + evidence deliverable; the row
build is a separate, gated session.

Pool: `notes/w0p2_pool/york/` (committed, uncurated, with hunt records).

---

## 0. The headline

| | |
|---|---|
| Modalities run | 6 measured + a named-blind-spot pass + a gap-filler + adversarial critic |
| Agents | 8 finders + declared sub-agents + 1 pool consolidator + 1 Fable critic |
| Municipalities swept | **9 of 9** (six of them by the orchestrator in the browser after finder 01 was killed) |
| Candidate register | **`york_pool.csv` — 394 candidates (Y001–Y394), COMPLETE**: every modality, every axis sweep and all three critics folded in. Toronto's equivalent shipped PARTIAL at 198 |
| Register dispositions | **133 NEEDS-VERIFICATION · 112 SHIP · 65 ABSENCE · 45 DEPTH · 24 OUT-OF-SCOPE · 15 PHONE** |
| Found by 2+ modalities | **75 of 394 (19%)** — independent rediscovery, deliberately preserved rather than deduplicated |
| Flagged `NO-ELIGIBILITY-PROSE` | **65 of 394 (16%)** — the verification queue. Toronto's was 508 of 731 (**70%**) |
| Verified absences | **65** — each with its method named. A verified absence is an answer, not a silence |
| Undispositioned coverage cells at sweep start | **4** — `discretionary_health_benefits` · `public_health_dental` · `residential_care_subsidy` · `oh_athome_branch` |
| Cells now evidenced | see §3 |
| Correction claims adjudicated against the carried rows | see §2 — **the refutation rate matched Hamilton's** |

**York had 25 local entries at sweep start** (15 programs, 10 organisations). The sweep's most valuable
output is not the new rows. It is (a) what was **wrong or unverifiable** in the rows we already ship, and
(b) two whole categories — **respite** and **the Indigenous axis** — where York's answer turns out to be
structurally different from Toronto's.

---

## 1. ⭐ The findings that change an answer

### 1.1 York has a respite route. Toronto does not. And the successor Toronto could not name exists.
The Toronto dossier (§3.2) recorded respiteservices.com's closure on 2025-04-01 with the notice's own
hedge — *"alternative solutions are being explored"* — and could name no successor host.

Read in a browser, the closure page's host table **names York: Your Support Services Network**,
Developmental Services Access, `DSAccess@yssn.ca`. And YSSN's own respite page names the successor:
**Respite Now** (`respite-now.com`), a free matching app operated by **Community Living Trent Highlands**,
whose partner logos include several former respiteservices.com hosts. YSSN staffs it with a named
facilitator (905-898-6455 ext. 2265).

Two consequences. **`respite_provider` is FILLED for York, not absent.** And the province-wide phrasing
needs correcting: *"no successor host as of 2026-08"* is now too strong — a successor platform exists and
is in use in several regions, **and Toronto is still not one of them**, which is the sharper and sadder
fact. ⚠ Flagged for the Toronto row, not edited from here.

### 1.2 Social assistance in York is not all administered by York Region
**The Chippewas of Georgina Island First Nation administers its own Ontario Works** (Administrator Amanda
McCue, 705-437-1581). A general answer that "York Region Community and Health Services administers social
assistance in York" is **wrong for Georgina Island residents**.

This also **re-opens, as a question**, a fact the Toronto critic closed: the MCCSS ODSP Employment Supports
directives are scoped to First Nations delivery sites only. In Toronto that settled the matter. **York
contains a First Nation**, so whether Georgina Island is itself an ODSP-ES delivery site is a live
question — recorded as a question, not asserted as a row.

⚠ **And a catchment barrier that must appear in prose, not just in a geography field:** the island is
served by a ferry running 6:30 a.m.–11:30 p.m., and *"in the winter, the ferry often cannot operate due to
ice buildup on Lake Simcoe."* An answer that books a mainland appointment without naming the ferry is not
a usable answer.

### 1.3 York's dental door is OPEN where Toronto's is CLOSED
From the **York Region Ontario Works Adult Dental Program Handbook, December 2025** (a 15-page
practitioner handbook, reachable only by `curl` + `pypdf`; no family-facing page carries its content):

> *"Low-income residents not receiving social assistance who are ineligible or waiting to be deemed
> eligible for CDCP may apply for coverage through the York Region Ontario Works Adult Dental Program."*

Toronto's equivalent sentence is a closed door — *"can only be granted to persons in receipt of OW or
ODSP"*. **"You must be on OW or ODSP to get municipal dental help" is wrong in York.** ODSP dependent
adults 18+ are covered explicitly.

The handbook also carries the operational layer no public page does: a **60-day deadline** to begin
treatment after the approval letter; **five-year denture replacement** with prior approval to replace
early; lab caps of $250 / $150 / $30; a **no-balance-billing** rule; **CDCP primary, York secondary,
top-up only on codes York covers**; and — directly relevant to our population — **general anaesthetic,
deep sedation and IV sedation are on the not-covered list**, which is often the only way a person with a
developmental disability can receive dental care.

### 1.4 One regional answer would be wrong in at least six of nine municipalities
All nine now have an inclusion/adapted-recreation answer, and they diverge on every axis that matters:
- **Who pays for 1:1 support** — King and Newmarket free; **Vaughan charges the family** (rate unpublished).
- **Notice period** — Aurora two weeks; Georgina May 1 for camps; Markham May 19; King "before you register".
- **Intake renewal** — King annual; Aurora biennial.
- **Membership required** — King **since 2026-01-05** (a genuinely new program), Richmond Hill yes, others no.
- **What the free companion is called** — Aurora **"Mediator Pass"**, Vaughan "Support Person Access",
  Markham and King "external support person", Georgina "caregiver or volunteer". *No caregiver searching
  "support person" finds the word "Mediator."*
- **Recreation fee subsidy** — six municipalities run one; **Whitchurch-Stouffville and Georgina verifiably
  do not** (browser method named), and **Markham's exists but publishes no criteria at all**.

### 1.5 The attendant-services door: what we already say well, and the one thing we miss
**I first wrote this section as the sweep's headline defect — that `loc_cilt` points York families at the
ASAC door without saying who it shuts out. That was wrong, and the row refutes it in its first field.**
`loc_cilt.plain_language_summary` already reads: *"**Read the gate before you invest time:** attendant
services here are for people 16 and older with a permanent physical disability who can direct their own
care… **Despite the words 'Independent Living' in the name, this is not the route for someone whose
disability is only developmental.**"* Its notes carry the title-trap with three independent quotes. It is
one of the better-written rows we ship. (See §2d — this was the fourth refuted correction of the sweep and
the only one filed by the orchestrator.)

**What the axis-14 work genuinely adds is four things, all DEPTH:**
1. **The respite exclusion, by name — the row's one real gap.** The row warns off developmental-only
   *applicants*; it says nothing to a **caregiver seeking respite**, who the guide excludes explicitly:
   *"respite care; short term temporary services; **supervision**; 'care' or taking responsibility for the
   person with a disability."* A caregiver arriving here for respite is the likeliest wrong turn our data
   can currently produce at this door, because the existing warning is about diagnosis, not service sought.
2. **The delivery layer, enumerated first-party — we carry zero of it.** **Exactly two organisations serve
   York**: March of Dimes Canada and Participation House Markham, across **nine sites, all `L`-postal**.
3. **The 90-hour cap and the stay-vs-move distinction.** MoD **Attendant Outreach** keeps you in your own
   home anywhere in York but caps at *"**90** (Approximately 3 hours daily)"*, pre-scheduled, 6 am–midnight,
   no on-call; the other eight give 24-hour on-call care **only if you move into that building**. **The cap
   is NEW in the 2026 guide**, dated by diffing it against a 2021 copy mirrored on March of Dimes' own site.
   The 2021 guide also carried a now-dead Central LHIN URL the 2026 edition drops — never store it.
4. **A phrasing anchor**: the guide states the gate in capitals — *"IF YOU DO NOT MEET THE ABOVE
   ELIGIBILITY REQUIREMENTS YOUR APPLICATION FOR ATTENDANT SERVICES WILL NOT BE ACCEPTED."* Our row's
   warning is gentler; the cost of a wrong application here is a wait, not just a refusal.

### 1.6 An ordering trap that costs money
King Township, quoted: ***"Do not register for the camp that you requested support for until support has
been confirmed by the Township."*** A family that books first can lose the fee. Georgina's B.A.S.E. Camp
has a **five-day application window** (May 27–31). Both are the operational layer that decides whether a
family actually gets the service.

---

## 2. What verification changed — and the refutation rate

Adjudicated in `notes/w0p2_pool/york/00_corrections.md`, **every claim diffed against the row as it
actually stands**. Hamilton measured 5 of 15 correction claims refuted by the carried row itself; York
reproduced that rate.

### 2a. REFUTED — the row already said it, or said it better
- **`prog_york_tap` "inverted eligibility gate"** (finder 05's two-star headline). Our row already carries
  it, **more carefully than the correction states it**: the row says being on OW/ODSP does *not* by itself
  exclude you — it is an anti-double-dip rule. A reader of the finder's framing could get that wrong.
- **`prog_york_tap` sunset date.** Already carried: *"authorized through 2026-12-31"*, with a tracked
  interaction. ⚠ But the sunset is now **~4 months out**, and Toronto's lesson was that *a note in a field
  nobody serves is not a plan*.
- **`prog_york_property_tax_deferral_pwd` "wrong tier".** Already correct in all three places a reader
  would look.
- **`loc_karis` catchment "not landed".** ⚠ **My own error**: I read `data/` at ~15:13 and the fix
  committed at 15:23 (`b9f55f0`). It covers all 33 municipalities. **A row diff is only as current as the
  moment you read it** — see the standing rules.

### 2b. REAL, and the most serious is an unverifiable row
- **⭐ `prog_york_home_repair_program` cannot be pointed at.** All four stored URLs resolve to
  `york.ca/support/housing/`, which names **16 programs, none of them home repair**. The row asserts
  $5,000 accessibility grants that no live URL supports. Finder 05 was right **not** to call it ended —
  every 404 was a *guessed* URL, and Council delegates eligibility changes to the Commissioner, so no
  report trail would exist either way. → confidence downgrade + phone.
- **⭐ The PLAY row contradicts our own dataset.** Its notes say *"Markham, East Gwillimbury, Georgina and
  Whitchurch-Stouffville have no own-municipal program and route here."* **East Gwillimbury has one and we
  ship it** (`prog_east_gwillimbury_fair_eg`); Markham has an unpublished one. Right on two of four.
  Invisible to every finder, because each was checking one row against the world and the contradiction
  lives between two of our rows.
- **The PLAY "sits above" stacking claim** is asserted across five municipal programs and is contradicted
  by Vaughan's own form while Richmond Hill's permits it.
- **A region-wide property-tax deadline** ("Sept 30") is asserted twice but the Region publishes none —
  the date is Richmond Hill's. A deadline is the fact a family cannot recover from if it is wrong.
- **`loc_loft_community_services` routing** says York applications go via The Access Point; LOFT's own site
  sends York to YSSN. ⚠ **Dormant, not live** — the row is Toronto-only today, so the defect arms itself
  only when the catchment is extended. Bind the fix to that edit.
- **`snow_or_yard_assistance` is not absent** — 5 of 9 municipalities run one and we carry none.

### 2d. ⚠ The refutation rate, and who it caught
**Four correction claims on this sweep were refuted by the carried row itself** — TAP's "inverted gate",
the property-tax "wrong tier", finder 08's Catulpa/Passport inversion, and **my own ASAC headline**. Three
were finders correcting the world rather than us; one was the orchestrator, who wrote the standing rule
("diff before you apply") and then filed a headline finding without reading the row.

**That is the useful datum.** The rule is not difficult to follow — it is difficult to *remember to follow
when the finding feels important*, which is exactly when it does the most damage. A defect claim about a
row we ship is the highest-leverage thing a sweep produces and therefore the one that most needs the
cheapest check. Recorded rather than quietly fixed, because a rule its own author broke is stronger
evidence for the rule than four finder examples.

**A related shape, three instances:** structural claims that were *already false when written* because the
author read disk and the disk changed minutes later — critic #1 on the pool CSV, critic #2 on finder 12's
corrections file, and the orchestrator on the Karis catchment fix. The fix is the same and it is cheap:
**timestamp the diff**, and treat any "X is not there" claim older than the last commit as unverified.

### 2c. A correction to a correction
**The francophone lead was refuted.** The task brief carried, from Toronto's V2 pass, that New Leaf is a
*designated French-language developmental-services provider serving York*. It fails on two legs: New
Leaf's *"Parlez-vous français ?"* button opens a hidden popup that **refers French speakers to DSO
Toronto** and is scoped to Toronto; and the independent healthline record (updated 2025-12-16) lists
**Languages: English**.

**Method finding worth carrying to the runbook: a French-language REFERRAL NOTICE on an agency's site
reads, to a keyword sweep, exactly like a French-language SERVICE claim.** Designation is a legal status —
check it against the regulation, never against the presence of French on the page. (New Leaf still ships
on its own merits as an uncarried York DS agency.)

---

## 3. The francophone axis, settled from the regulations

Both instruments read directly in the browser — **e-Laws is a JavaScript application and a fetch of any
regulation returns a shell that looks like a thin page rather than a block.** Finder 06 correctly refused
to call its blocked read an absence.

1. **O. Reg. 272/25 (Designation of Areas)**, Table item 6: **"Regional Municipality of York — City of
   Markham."** Markham is York's **only** FLSA-designated area. Made 2025-11-27, filed 2025-11-28,
   Gazette 2025-12-13. Also established: **O. Reg. 407/94 is revoked** by s. 3, and the FLSA's own Schedule
   was repealed 2026-01-01. Section 2's further amendments come into force **2029-01-01 and do not touch
   item 6** — so this statement is true today and after 2029.
2. **O. Reg. 398/93 (Designation of Public Service Agencies)**, consolidation current to the **e-Laws
   currency date of 2026-08-14**. My first pass scanned it for place names, found three "York" hits —
   two *North York* garderies and *York University*, none in York Region — and concluded no designated
   agency serves York. **The critic broke that, and it is the most instructive error of the sweep.**

   **A place-name scan answers "is any York-NAMED agency designated?" It cannot answer "does any
   designated agency SERVE York?", because a designation names the agency, not its service area.** A
   province-wide or Toronto-named designated body is invisible to that grep by construction. Enumerating
   all **216 schedule items** instead surfaces three designated agencies delivering into York:
   **Ontario Health atHome** (item 158, with **no scoping clause at all** — and it is the very body we
   ship for York's `oh_athome_branch` cell), the **Centre francophone du Grand Toronto** (item 49, scoped
   to four ministries), and **Autism Society Ontario** (item 16, scoped to the Ontario Autism Service
   Navigation Program, delivered locally from its Richmond Hill office).

   What survives: re-run against **agency names** — Blue Hills, New Leaf, Kinark, Kerry's Place, YSSN,
   the three Community Livings, Cedar Centre, Krasman, Reena, Southlake, Mackenzie, Oak Valley — the scan
   returns **zero**. So **no York-headquartered agency is designated** is correct.

   ⚠ One caveat that must survive into any row: CFGT runs York's two French EarlyON sites, but **EarlyON
   is Ministry of Education funded and Education is not in item 49's ministry list** — so the "On y va"
   provision may sit *outside* the designation even though CFGT's MCCSS and MOH services sit inside it.

**Corrected: a francophone caregiver in York has an area right in Markham, no designated agency based in
the region, and three designated agencies serving into it** — plus non-designated local routes (AFRY) and
DSO Central East.

**Method rule earned, and it generalises well beyond francophone work: when a register lists ENTITIES and
you need COVERAGE, a place-name grep cannot answer the coverage question. Enumerate the register and test
each entity's catchment.** "I searched for York and found nothing" is exactly the shape of silent failure
this project keeps paying for.

⚠ **Namesake rule, adopted from finder 06 and confirmed twice more here:** for York Region work, **an `M`
postal code disqualifies the address** (York Region is `L`, Toronto is `M`). It fired on NCFST's "York,
ON" sites and sits in O. Reg. 398/93 twice.

---

## 4. Method findings this sweep produced

1. **The binding constraint was the CONCURRENCY ceiling, not the WebSearch ceiling.** This inverts
   Toronto, where four finders exhausted search. Here **finders 05 and 06 both reported search budget
   NOT exhausted** (~16 searches tree-wide against ~200 for 05) while **five sub-agent spawns were refused**
   with `Concurrent subagent limit reached`, and finder 01 was killed outright. Every gap those finders
   named is a *scope* limit, not truncation. **The wave-scale lesson: at 20 concurrent agents shared across
   several areas, parallelism — not search — is what rations a sweep.**
2. **e-Laws, and JS apps generally, are a browser-lane job.** 68,382 characters in the browser against
   1,681 to a fetch. A fetch-only agent sees a thin page, not an error.
3. **There is no single right text-extraction route.** `townofws.ca` needed `document.body.textContent`
   because its `main` renders a waste-collection promo; `southlake.ca` needed the article-targeting
   extractor because `body.textContent` is all navigation. **Try both before calling a page empty.**
4. **York's eSCRIBE portal 403s WebFetch but returns 200 to `curl` with a browser UA** —
   `yorkpublishing.escribemeetings.com/filestream.ashx?DocumentId=<N>`, and the same for
   `york.ca/media/<id>/download`. That is how the dental handbook was recovered.
5. **A dead link inside a live site is a finding.** East Gwillimbury's camps page links to an Inclusion
   Services page that 302s to a 404. **Disposition PHONE, not ABSENCE** — after a site change a 404 means
   "URL moved" until proven otherwise. ⚠ The Wayback CDX leg was **unavailable** (the Internet Archive
   returned "temporarily offline"), so that absence cannot be dated yet.
6. **Diff rows against each other, not only against the world** — the PLAY contradiction was structurally
   invisible to per-row verification.
7. **⭐ A 200 is not a fetch — and this is now a three-way measured class.** The sweep hit the same failure
   in three different costumes, and any one of them reads as "a thin or empty page" to an agent that only
   checks the status code:
   - **nav-chrome 200** — `r.jina.ai` on `vaughan.ca` returns 200 of navigation menus with the body absent;
   - **squatted 200** — `ldayr.org` returns 200 serving a Turkish casino page, and YRDSB still publishes
     that address to families;
   - **security-challenge 200** — `r.jina.ai` on `cilt.ca` returns **200 of 482 bytes** reading
     *"Performing security verification"*.
   **Rule: a fetch is verified by its BODY, never by its status.** Check for the content you expected, not
   for the absence of an error — and when a 200 body is implausibly short, treat it as a block and reach
   for the browser pane or a registry.

---

## 5. Coverage cells

The four cells York carried undispositioned at sweep start, and the evidence now attached. **Dispositions
are written by the row build, not here** — this records what the sweep established.

| cell | what the sweep established |
|---|---|
| `discretionary_health_benefits` | **PRESENT and now fully sourced.** The OW Adult Dental Program is the anchor (§1.3), and the gap-filler recovered the rest: a full **11-page Funerals and Burials handbook (May 2025)** with every rate, a full **Vision Care Fee Schedule** with caps, and the **Breast Pump Discretionary Benefit**. **The MANDATORY-vs-DISCRETIONARY split that decided Toronto's answer is settled for York in the Region's own words: _"You cannot appeal an eligibility decision for a benefit that is discretionary"_**, with a 30-day internal review. ⚠ Two traps in the funerals benefit worth carrying: signing a contract first **voids** it, and claiming the CPP death benefit **delays or reduces** it. Non-recipients are admitted on an estate test — the same open door as the dental program. |
| `public_health_dental` | **PRESENT on BOTH shapes, and the count was wrong.** A Region-administered **benefit** through Accerta and private practitioners, **and** public-health **clinic sites**. york.ca publishes four addresses while its own prose says five; finder 03 flagged the contradiction and provisionally read northern York as having no clinic. **The fifth is real** — *"Dental Clinics - Sutton", 20849 Dalton Rd, Georgina*, Children and Youth Dental 0–17, **Fees: None**, record updated 2025-11-24. So **five is right, the defect is york.ca's Locations block, and northern York does have a clinic** — the opposite of the tentative reading. Healthy Smiles Ontario covers ≤17 with **ACSD auto-enrolment**. |
| `residential_care_subsidy` | **PRESENT** — **"Housing with Supports", 22 homes, all northern**, found independently by two finders. The Peel sweep's local naming transferred exactly, which is itself the reusable finding: **search the local *name*, not the grid cell's name.** |
| `oh_athome_branch` | **CONFIRMED** — the inventory header "OH atHome: Central" is correct, with one edge flag. ⚠ And the critic added a fact that changes how the row reads: **Ontario Health atHome is a designated public service agency under the French Language Services Act (O. Reg. 398/93 item 158) with _no scoping clause at all_.** |

Also moved: **`respite_provider` filled** (§1.1) · **`snow_or_yard_assistance` is NOT absent** — 5 of 9
municipalities run one and we carry none · **`camp_subsidy` filled** · **`adapted_inclusive_recreation`
filled for all nine municipalities** · **`recreation_fee_subsidy`** settled for the three that lacked a row
(Markham present-but-unpublished; Whitchurch-Stouffville and Georgina verified absences).

---

## 6. The best remaining leads, named rather than dropped

1. **The York hospitals' family-resource guides.** In Toronto a single hospital guide produced three
   shippable benefit rows and was named the highest-yield remaining surface. **Southlake's site is alive**
   (its "unreachable" was a fetch block, not a dead site) and its resource guide, mental-health and
   accessibility trees are unswept; **Mackenzie Health** likewise.
2. **York Region's grant-recipient lists** — a service manager's grant list is itself a program index, and
   this surface was **never swept at all**.
3. **The eSCRIBE agenda calendar**, sampled but not enumerated — named by finder 05 as the highest-yield
   remaining step in its modality.
4. **The non-dental discretionary benefits** (§5).
5. **The fee-for-service agency check list** — Vita, Christian Horizons, Bethesda, Corbrook, ABLE Network,
   Boomerang Health, Friendship Circle — untouched when a sub-agent spawn was refused.
6. **"Up Hub" (uphub.ca) is dead** — Wayback dated it (content to 2021-10-27) and named the owner from an
   archived image path: **YSSN's own OTF-funded navigator**. A funded York agency's ©2026 directory still
   recommends it. **York has no region-wide navigator today**, which is a product-relevant absence.

---

## 7. What is NOT done — the true terminal residue

- **No rows were built and nothing under `data/` was edited.** Verified clean: `git status data/` is
  empty for this sweep. The row build is the next, separately-gated session.
- **No golden gate was run** — a paid stop point requiring owner approval.

### The verification backlog — the largest single item, and it is build work not sweep work
- **~29 candidates were re-marked SHIP → NEEDS-VERIFICATION** because their only currency evidence was a
  third-party registry date. **They were not re-verified.** Each needs one first-party dated signal
  before it ships. The rule came from measurement: a Kinark record cited 30 clinicians at a site that
  closed in March 2026.
- **`NO-ELIGIBILITY-PROSE`-flagged records** are the standing verification queue — a record without
  quoted eligibility prose is a lead, not a row.
- **Candidate Y080 (Kinark) is unshippable as written** — its site list and clinician-count currency leg
  both include the closed Thornhill ABA Centre, and three discontinued services must be removed.

### Named unresolved items
- **The Employment Ontario Service System Manager contract term for York is UNRESOLVED.** Pool row Y187
  names WCG from an eSCRIBE document; finder 16's sub-agent B hit the same document independently and
  **shared the doubt rather than settling it** — the contract term appears expired on its face. Two
  agents, same wall. → phone.
- **The 211central cross-check was not completed.** The standing rule is *one index is not the network*
  (`211central.ca` × `centralhealthline.ca`); the systematic pairwise cross-check across the register was
  never run, and it has already caught two real misses (the Vaughan windrow record, the CHATS disability limb).
- **Georgina Island's ODSP Employment Supports delivery-site status remains OPEN** — three independent
  nulls across two critics and the gap-filler. No public list of the ~102–149 First Nations delivery sites
  names it. Phone/FOI-shaped, not web-shaped. **Do not close it in either direction without a source.**
- **The Sutton dental phone item** survives only as an optional availability confirm (the substantive
  question was settled — §5).
- **The remaining OW discretionary-benefit items**: guide dog, medical transportation and cooling devices
  are **verified absent from publication** (not verified absent outright); the hardship-fund analogue is a
  verified outright absence. Distinguishing those two states is the honest reading and both need a call.

### Named residue from the last critic, deliberately not swept
- **Z1 residue: none** — that axis converged as a clean negative (1 found, 8 verified absent).
- **Z2 residue: `T1-7` playground AAC communication boards** — worked, no positive found, unresolved.
- **Critic #3's own note**: convergence should next be tested only after Z1 and Z2 are swept. **Both now
  are.** A fourth critic was not run — three passes with a consistent, well-characterised failure shape is
  sufficient evidence for the label, and a fourth would have cost ~60 calls to confirm what is already
  documented.

### The best remaining leads, if anyone extends this
The York hospitals' family-resource guides (Southlake is alive and unswept beyond one page; Mackenzie
Health's five OAP stream pages and CBHS tree), the eSCRIBE agenda calendar (sampled, never enumerated —
though finder 16 found a working full-text API for it), and the `york.ca/media/<id>/download` space,
which produced four of the sweep's best documents and which **york.ca's sitemap and Solr index both fail
to cover**.

---

## 8. Timings, cost and the circuit breaker

**Self-reported tool calls, tree-wide** (each agent's own count, its sub-agents included where declared):

| agent | calls |
|---|---:|
| 01 municipal (killed by an API limit; + sub-agent A) | ~40 |
| 02 211 / community index | ~78 |
| 03 CMSM (+ 2 sub-agents) | ~33 |
| 04 provincial → local (tree, 2 sub-agents) | ~186 |
| 05 news + council (52 self / 108 tree) | ~108 |
| 06 agency snowball | ~78 |
| 07 named blind spots | ~78 |
| 08 gap-filler (62 self / 99 tree) | ~99 |
| 09 Fable critic #1 | ~55 |
| 10 axes A1–A2 (+ 2 sub-agents) | ~77 |
| 11 axes A3–A5 (+ 2 sub-agents) | ~70 (est.) |
| 12 axes A6–A7 (+ 1 sub-agent; extract outstanding) | ~70 (est.) |
| pool consolidator (8 modality folds) | ~70 (est.) |
| 13 Fable critic #2 | ~48 |
| 14 axes N1–N3 (tree, 2 sub-agents) | ~121 |
| 15 Fable critic #3 — the deciding test | ~63 |
| 16 axes Z1–Z2 (tree, 2 sub-agents) | ~139 |
| pool consolidator (8 modality folds + final fold) | ~110 |
| orchestrator (browser lane, adjudication, assembly) | ~175 |
| **TOTAL** | **≈1,660** |

**Against the E0c full-area baseline of 2,715: ≈61%.**
**Circuit breaker (~2,400): NOT TRIPPED** — the run finished at **~69%** of it, with headroom deliberately
left rather than spent on a fourth critic.

⚠ **This is the most expensive retro sweep of the wave, and the cost is legible rather than accidental.**
The plan assumed 40–50%; York came in at 61%. The overrun is **entirely the critic loop**: three
adversarial passes and the four axis sweeps they commissioned (finders 10, 11, 12, 14, 16) account for
roughly **600 calls — 36% of the run**. Without them York would have closed at ~1,060 (39%) and would have
missed the ASAC delivery layer, the school-board SEAC agency index, Project SEARCH, the police and fire
registries, the sibling-analogue gaps, and the Kinark contamination. **The critic loop is where this
sweep's value came from, and it is also where its cost went.** Both facts should travel to the next wave
together.

**Comparison, read carefully — the higher number is the better one.** Toronto's ~29% was explicitly
*"partly a BOUND, not an efficiency"*: four finders hit the WebSearch ceiling and named work they never
reached. **York never hit that ceiling** — finder 16's tree used 17 searches, finder 08's used 8 against a
~200 cap. York's 61% is coverage bought deliberately, not truncation avoided by luck.

⚠ **Read the comparison with Toronto carefully, because the higher number is the better one.** Toronto's
~29% was explicitly *"partly a BOUND, not an efficiency"* — four finders hit the WebSearch ceiling and
named work they never reached. **York's ≈43% bought three extra sweeps that Toronto never ran**: a
named-blind-spot pass, a gap-filler, and three axis sweeps commissioned by a critic. The extra ~14
points are coverage, not waste.

### ⭐ The cost finding that inverts Toronto
**The binding constraint on this sweep was the CONCURRENCY ceiling, not the WebSearch ceiling.**

Toronto's dossier warns that its low tool-call count was *partly a bound, not an efficiency* — four
finders hit the 200-call WebSearch ceiling and named work they never reached. **York is the opposite.**
Finder 08 used **zero** WebSearch calls itself and its tree used **8, against a ~200 ceiling**; finders 05
and 06 also reported budget unexhausted. Meanwhile **six sub-agent spawns were refused** with
`Concurrent subagent limit reached`, one finder was killed outright by an API limit, and a **host sleep at
~16:09 killed three more agents mid-response**.

Two consequences worth carrying to the next wave:
1. **A low tool-call count no longer implies truncation.** Here it implies *method* — the gap-filler
   enumerated 87 meetings across 3 years in **three scripted calls** and York's entire 3,292-URL sitemap
   in two, because it found structured endpoints instead of searching. Search-ceiling accounting measures
   the wrong thing when an agent stops searching.
2. **At wave scale, parallelism is what rations a sweep.** With 20 concurrent agents shared across several
   areas, the sixth refused spawn is a real coverage loss. Finder 08's response is the pattern to
   standardise: when a spawn was refused it **executed the sub-agent's scope itself and said so in the
   hunt record**, which is why axes 3 and 6 landed at all.

### Survival
The host sleep is the second measured instance of runbook v1.13's write-early rule paying out. Finder 07
kept 48 KB, the gap-filler kept its grants sub-agent's output, and the consolidator — which had written
nothing — lost everything and restarted. On resume it was switched to **commit one modality at a time**,
which is the fix Toronto's PARTIAL register earned.
