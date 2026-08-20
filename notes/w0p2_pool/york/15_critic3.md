# York W0P2 — THIRD FRESH ADVERSARIAL CRITIC (deciding convergence test)

STATUS: **COMPLETE** (2026-08-19, ~21:19–21:45). Written early, re-saved during the run.
Every disk-state claim below carries the timestamp of its LAST re-check, per the staleness rule —
which fired on me live: commit `58bf2e0` (21:22:25) and the finder-14 roll-up (`3b6fd06`/21:25 saves)
changed four files I had already read. Everything cited was re-checked at or after **21:31**.

---

## 1. VERDICT

**NOT CONVERGED — 4 genuinely new, evidence-complete, shippable finds** against the ≤2 bar:

1. **York Regional Police — Vulnerable Person Registry** (F3-1). Antonio SHIPS the exact analogue
   for Halton (`prog_hrps_vulnerable_person_registry`); York's was named twice in the sweep as a
   one-line lead and never worked.
2. **York Regional Police — Project Lifesaver** (F3-2). In Halton this program is a VERIFIED
   ABSENCE recorded inside our carried row; in York it is live, with an application portal.
3. **Vaughan Fire and Rescue Service — Vulnerable Persons Registry** (F3-3). A SECOND, municipal
   registry, which the City's own page says is "**separate from York Regional Police's registry**".
   Named nowhere in the sweep (grep across the whole pool directory, 21:32: zero hits).
4. **Vision Loss Rehabilitation Canada — Newmarket office** (F3-4). Critic #2's N4 states
   affirmatively that no York-located VLRO/CNIB office exists. One exists, in Newmarket, with all
   nine municipalities in its published Area Served — this is simultaneously a new find and a
   refutation of a prior critic's claim.

Provenance honesty: F3-1/F3-2 were surfaced as unworked one-line leads (Y269 rationale; 14_sub_a's
cross-axis list); F3-4 sat in finder 02's unworked "leads with an index record" tail and was then
affirmatively negated by critic #2. F3-3 was named by nobody. Under the strictest reading (never
named anywhere) the count is 1; under the precedent both prior critics used (Routes CC, DSAYR,
Project SEARCH were all lead-completions or grep-adjacent), the count is **4**. Either way the
misses are again SYSTEMATIC, from two nameable axes (§5), one of which — the sibling-area analogue
check — is mechanical and was never run.

Also material regardless of the count: **one of critic #2's open items is now SETTLED IN THE
REGISTRY'S FAVOUR (Sutton dental, C3-1)**, **one of critic #2's axis conclusions is refuted (N4,
C3-4)**, and **finder 14's family carries two pool-absence claims that were false on disk when
written (C3-2), plus the orchestrator's annotation on `13_critic2.md` asserts a fold into
`00_corrections.md` that has still not landed (C3-6)**.

---

## 2. CORRECTIONS

### C3-1 ⭐ SUTTON DENTAL SETTLED — the Region's own children's oral-health publication names Sutton
### as a children's clinic location. Critic #2's C2-1 "contradicted by silence" framing is broken.
**Critic #2's claim (C2-1, upheld by the consolidated register):** the children's 0–17 stream at the
Sutton clinic *"is asserted by the 211 registry and contradicted by silence on both of the Region's
own pages"*; *"the phone item is OPEN, not confirmatory."*
**What I established (2026-08-19 ~21:26):** `york.ca/media/97741/download` — **"ORAL HEALTH FOR
BABIES AND CHILDREN"**, York Region Public Health, document code **26-PH2-060** (the Region's
`26-` prefix = 2026 print code), 4 pp, fetched with a browser UA and extracted with pypdf. Its
"WHERE TO GET HELP" section, verbatim:
> *"If you cannot afford to take your child to the dentist, make a screening appointment for your
> child at a York Region Public Health dental clinic. **Clinic locations include Markham,
> Newmarket, Richmond Hill, Sutton and Vaughan.** Your child may qualify … through the Healthy
> Smiles Ontario (HSO) program … they are 17 years of age or under."*
That is the Region itself, in a CHILDREN'S dental document, naming **Sutton** among the five clinics
where a child 0–17 gets screened. The silence was on two WEB pages; the corroboration lives in the
`/media/<id>/download` space — **the exact blind spot critic #2 himself named in S2-4 and then did
not apply to his own resolution.** I also re-read both web pages he used: `dental-care-clinics-
children` and `dental-screening` (both LOADED-OK 21:26) still list only four clinics — so york.ca's
web estate remains internally inconsistent, which is the Region's defect to report, not a reason to
withhold the row.
**Verdict:** Y078 now has a first-party leg under the in-population claim. The registry (record
92990103, "Children and Youth Dental 0–17", updated 2025-11-24) was right. Build the five-clinic
row with Sutton included for children 0–17; downgrade the phone item from "open question" to
"optional confirm of appointment availability at The Link" (Access York 1-877-464-9675 x74388).

### C3-2 ⭐ FINDER 14 / SUB-AGENT B carries TWO pool-absence claims that were FALSE ON DISK when
### written — Kayla's Children Centre and Reena are both already in the register
**The claims (still on disk at 21:31):** `14_sub_b_n3.md` N3-6 — Kayla's *"appears nowhere in the
inventory and … **nowhere in the pool**"*; extract record 25 — *"ALREADY_CARRIED: no — absent from
the inventory **and** from the pool"*; N3-3 — *"Reena appears nowhere in the York inventory and (per
critic 2's name-presence grep) nowhere in the pool. **The operator AND the camp are both new.**"*
**The disk (checked 21:20, re-checked 21:31, CSV at 353 rows both times):**
- **Y094 "Kayla's Children Centre (Vaughan/Thornhill)"** — modality 02, double-discovered (211
  record 69803131 + the OAP Provider List), full contact, RE-MARKED SHIP→NEEDS-VERIFICATION in the
  29-row currency pass. It sat in the fold-in batch Y076–Y133, on disk **before critic #2's read**
  (his CSV was 283 rows) and hours before sub-agent B wrote.
- **Y209 / Y210 / Y230 (Reena)** — modality 06/07; Y209 is a **SHIP** with quoted respite gates
  (7–17, 18+), the fee-for-service statement, and named contacts.
**Root cause, and it is the sweep's recurring shape in a NEW variant:** sub-agent B did not grep the
pool; it **cited critic #2's grep** ("per critic 2's own name-presence grep"). Critic #2's grep list
was a list of greps he ran — not a certificate that later agents can inherit. **A grep citation is
not a grep.** (Why critic #2's own "Kayla/Zareinu" test missed Y094 is unrecoverable — likely the
compound pattern or a file-scope miss; either way Y094 was on disk at his read time too.)
**Build instruction:** MERGE, do not duplicate — N3-6's five dated first-party artefacts are
**exactly the "ONE first-party dated signal" Y094's re-mark demands**, so Y094 upgrades to SHIP with
the fee schedule/respite-apartment depth attached; N3-3's camp facts attach to Y209. Note finder
02's Y082 (Participation House Markham, re-marked) likewise gains its first-party signal from
finder 14's N1-4 sitemap lastmods — same merge-not-duplicate instruction.
**Sub-agent B's own extract (record 3) says Reena IS carried in `data/`** — so the finder-14 family
currently asserts both that Reena is carried and that it is new. Strike the N3-3/N3-6 absence
sentences before consolidation.

### C3-3 ⭐ `loc_reena` — the carried row Toronto-scopes a VAUGHAN-headquartered provider whose own
### handbook says "Toronto and York Region"; and Y209's already_carried field is wrong
**Carried row (`data/local_resources.csv`, read 21:21):** `loc_reena`, `serves_municipalities` =
**Toronto**, summary *"It serves **Toronto residents** from a hub just north of the city"* — while
`address` = **927 Clark Avenue West, Thornhill, ON L4J 8G6** (Vaughan, inside York Region) and the
notes say "catchment GTA-wide". The pool's own evidence (Y209, from Reena's Family Handbook):
catchment *"Toronto and York Region"*, programs published in Vaughan, Markham, Richmond Hill,
Thornhill. **A geography-matched retrieval for a York family misses the region's largest Jewish
developmental-services provider, whose buildings are IN York** — the C-10-1 / Viamonde failure
shape, on a bigger org, with the added absurdity that the org's HQ municipality is one we serve.
**Also:** Y209's `already_carried` = *"no — finder 02's UNVERIFIED list mentions 'Reena (York
presence)' only"* — **false**; `loc_reena` predates the sweep. The Hamilton lesson ("the carried row
refutes the correction") has a consolidation-side variant: **the carried row refutes the pool's
already_carried column.** Whoever builds Y209 must extend/annotate `loc_reena` (a §4A gate — it is
a reclassifying catchment edit), not author a duplicate.
**Bonus fact for the same edit, from finder 14:** the ASAC guide places a March-of-Dimes attendant-
service allocation inside Reena's **Lou Fruitman Residence, 919 Clark Ave W** (extract record 3) —
the interaction attaches to this row.

### C3-4 ⭐ CRITIC #2's N4 IS REFUTED — Vision Loss Rehabilitation Canada has a Newmarket office
### serving all nine York municipalities
**Critic #2's claim (N5 §"Checked by me and not zero, but thin"):** *"**N4. Adult vision-loss
rehabilitation.** No York-located CNIB/VLRO office found (Toronto 1929 Bayview serves the region…).
The adult side is a routing row on the provincial register, not a York row."*
**Refuted (21:34):** see F3-4. VLRC's **own locations page** lists **"Newmarket: 1091 Gorham St,
Suite 202, Newmarket ON, L3Y 8X7"**, and centralhealthline 130378 (updated **2026-05-27**) publishes
Area Served = **all nine York municipalities by name**. Finder 02's unworked leads list even said
"Vision Loss Rehabilitation Canada (5)" — five index records. The lesson is critic #2's own S2-6 in
reverse: he closed an axis on a null search where the registry + the operator's own site both carry
the positive.

### C3-5 `prog_york_home_repair_program` — I tried to break the positive absence and could not;
### two NEW legs added; and the row's $5,000 figure was superseded in NOVEMBER 2014
**Absence attack (both null, methods named):**
- **Leg 5 — the funder-network taxonomy:** `centralhealthline.ca/listServices.aspx?id=10905&region=
  YorkRegion` ("Home Maintenance and Repair — York Region", LOADED-OK 21:27) lists Mr. Fix Senior,
  the nine-municipality Snow Removal Assistance Network, CANES, CHATS, Snow Angels, Tarion — **and
  no York Region home-repair grant program.** The registry network that carries nine windrow records
  region-wide carries nothing for this program.
- **Leg 6 — the Region's statutory housing report:** the **Housing Solutions 2022 Progress Report
  and 2023 Action Plan** (yorkpublishing.escribemeetings.com DocumentId=40695, 18 pp, pypdf) contains
  **zero occurrences of "home repair"**; its only repair programs are OPHI/COCHI community-housing
  capital streams. A live homeowner grant under the housing plan is nowhere in its own annual
  accounting.
- **No termination date found by me either.** The phone item stands. (I did not re-drive the four
  existing legs.)
**The NEW row defect, first-party:** `york.ca/media/62766/download` — **"15 Update on the York
Region Home Repair Program"**, Council-adopted **April 21, 2016** (9 pp, pypdf; this is one of the 5
Solr results critic #1 listed and nobody read). Verbatim: the November 2014 update *"raised the
single-grant limit **from $5,000 to $7,500**, and introduced a life-time maximum of **$15,000**"*;
2015 activity: 54 grants, $282,897 of a $300,000 annual budget; income limit $77,269; home value
limit $424,175, indexed annually. **Our row says "up to $5,000" — a figure that has been wrong since
2014 even on the most generous reading that the program still runs.** This also converts critic #2's
granthub observation (third-party) into first-party fact. **Amend the phone script:** not just "does
it still run and what is the URL" but "is the single-grant cap still $7,500 / lifetime $15,000, and
what are the current indexed thresholds."

### C3-6 ⭐ THE ORCHESTRATOR'S ANNOTATION ON `13_critic2.md` ASSERTS A FOLD THAT HAS NOT LANDED —
### the stale-claim pattern, in the OPPOSITE direction
**The annotation (in `13_critic2.md`, top):** finder 12's substantive content — *"the three
divergent tax-deferral eligibility formulations, the Sept-30/by-law finding, the Whitchurch-
Stouffville 55–64 partial-deferral stream, the East Gwillimbury water/wastewater deferral — is real
and **is folded into `00_corrections.md`**."*
**The disk (grep for `A-0399`, `C-12`, `finder 12` in `00_corrections.md`: 0 hits at 21:21, 21:31
AND a final check at 21:36):** none of it is there. Worse, the consolidated register's property-tax entry still
carries the instruction C-12-1 explicitly supersedes — *"scope the date to the municipalities where
it is verified, **or drop the date**"* — when C-12-1's finding is *"**Do not simply delete Sept 30 —
that would be a second error**"* (8 of 9 towns publish it; the anchor is Regional By-Law
A-0399-2004-026; Georgina publishes none).
**Why this matters more than a bookkeeping slip:** every prior stale-claim instance asserted absence
of something that existed. This one asserts **presence of something that does not** — and it sits in
exactly the place a build agent will look to decide whether it must read `00_corrections_12_axes.md`
itself. A builder trusting the annotation applies "drop the date" and never sees the by-law finding.
**Fix:** either fold C-12-1..8 into the register (superseding the property-tax paragraph in place)
or amend the annotation to say the content lives ONLY in `00_corrections_12_axes.md`.
**On the substance I audited it:** C-12-1's supersession is RIGHT — critic #2's C2-2 and finder 12's
nine-town table agree, and the carried row's blanket DTC formulation is contradicted by four towns'
receipt-based/conjunctive prose. Nothing to correct in the C-12 content itself.

### C3-7 The 29-row registry-currency re-marking — AUDITED BOTH DIRECTIONS, and it holds
(One of my assigned press-points.) Mechanical scan of all 353 rows, 21:20:
- **35 rows** carry the re-mark text, not 29 — the extra six are later fold-ins (04/07/10/11
  batches) where the consolidator applied the rule prospectively. Cosmetic, but the summary's "29"
  should not be read as the complete set.
- **Wrong demotions: none that harm.** Two re-marked rows already carry a first-party-ish signal in
  their currency cell (Y081's SEAC-roster seat — rep "TBD"; Y101's Oak Valley sitemap lastmods).
  Both were deliberately left demoted per the stated policy ("upgrading them is build work"), which
  I judge correct — Y101 is the strongest upgrade candidate at build.
- **Missed demotions: ONE by the rule's own letter.** **Y079 (Ontario Health atHome — Markham and
  Newmarket branches)** is still SHIP on currency that is a directory record **last updated
  2025-09-02** — registry-only AND older than the six-month trust window, which is worse evidence
  than several rows that were demoted. Substantive risk is low (a Crown agency's branch offices),
  but the rule was applied by evidence-class everywhere else; apply it here or state the exemption.
- Y203/Y205/Y224/Y284/Y285 all carry genuine first-party legs alongside registry dates — correctly
  left SHIP.
- **Finder 14's Tony Wong Place find (55+→30+ between guide editions) is the strongest possible
  vindication of the rule** — recorded here so the re-marking is never relitigated.

### C3-8 CONFIRMATIONS from adversarial re-checking (no defect — do not re-litigate)
- **Kinark contamination beyond Y080: CLEAN, re-verified.** No carried row routes to the
  discontinued SLP/OT/Psychological Assessment services: `loc_kinark_central_east` (Simcoe-scoped)
  names only children's MH + OAP Foundational Family Services; `loc_ysan` names Kinark only as a
  member. One residual flag: pool **Y132** lists Kinark among York's five RESPITE routes — respite
  is not among the discontinued services ("all other Kinark sites and programs remain operational"),
  but the build should attach the 2026-02-18 notice to whatever Y132 becomes.
- **The francophone two-part answer (C-CRIT-1 → C-10-1):** logic re-audited against the register;
  internally consistent; not re-driven in e-Laws (two agents have, in-browser). Nothing new.
- **Finder 14's N1 ASAC enumeration:** spot-audited — the 2021-vs-2026 diff discipline, the
  geography-labelled full read, and the M-postal catch on York U/Seneca (against critic #2's own
  lead) are sound. The orchestrator's 21:22 self-refutation of its ASAC headline (`loc_cilt` already
  carries the gate) is CORRECT — I re-read `loc_cilt` myself; the four DEPTH items stand.
- **Georgina Island ODSP-ES: STILL OPEN.** My leg: `georginaisland.com/community-services/
  human-resources/` (LOADED-OK) — no mention of Ontario Works, ODSP or ES delivery. No public
  instrument names the site's status in either direction. Remains phone/FOI (CGIFN 705-437-1337).
  Two critics + me = three nulls by different methods; do not let a fourth agent re-open it without
  a new source class.

---

## 3. NEW SHIPPABLE FINDS

### F3-1 ⭐ York Regional Police — Vulnerable Person Registry
- **What it is:** a free police registry holding descriptors, conditions, de-escalation approaches,
  attractions and a photo of a vulnerable person, so YRP officers respond informed.
- **Who runs it:** York Regional Police (regional police service).
- **Catchment, quoted (yrp.ca):** the person must *"reside, work, go to school or regularly visit
  York Region"* — **wider than residency**, the catchment shape the critic brief warns a
  municipality list cannot express (and the same shape as our carried Halton row).
- **Disability hook, quoted from the page:** *"A vulnerable person may include someone with a
  cognitive, developmental or physical disability, or a medical condition that affects their
  behaviour, mobility or communication."*
- **Ages:** all ages; renewal is age-differentiated (below).
- **Cost:** not stated on the page (Halton's analogue is free; do NOT assert — one-line confirm).
- **How to apply:** online — `event.yrp.ca/VPR/authorizationform.aspx`; caregiver/parent/guardian
  completes it where applicable. An identity card is available by request via vpr@yrp.ca.
- **The operational trap, published:** **under 16: renew ANNUALLY on the birthdate; 16+: every two
  years on the birthdate**, with email reminders — a lapsed registration fails silently, exactly the
  fact our Halton row leads with.
- **URLs:** parent `yrp.ca/reports-and-services/registration-services` — LOADED-OK (21:24; lists
  all seven registration services) · child `…/registration-services/vulnerable-person-registry` —
  LOADED-OK (21:25) · portal `event.yrp.ca/VPR/authorizationform.aspx` — referenced, not loaded.
  ⚠ Old path `yrp.ca/en/community/vulnerable-person-registry.asp` still circulates (Vaughan's own
  fire page links it) — store the new path.
- **Contact:** 1-866-876-5423 ext. 6877 · vpr@yrp.ca.
- **Currency:** © 2026 yrp.ca footer; live portal; a YSSN/CTNSY co-hosted "YRP: Responding to
  Vulnerable Persons" family session (Feb 2025) as third-party corroboration of active operation.
- **Six tests:** entity ✓ (police service; corroborated by YCDSB's transition page, YSSN, CTNSY,
  Alzheimer Society York) · URLs ✓ parent+child · catchment ✓ quoted · in-population ✓ quoted ·
  contact ✓ · currency ✓ (first-party live portal + dated third-party event). **Gap: fee not
  stated → one-line phone confirm.**
- **Why the sweep missed it:** named in Y269's rationale ("BOTH NEW … directly relevant to a family
  whose child wanders") and again in 14_sub_a's cross-axis leads — and never routed. **Antonio
  ships `prog_hrps_vulnerable_person_registry` for Halton; the analogue was one grep of our own
  data away** — the second time this exact miss shape has occurred (Project SEARCH was the first).

### F3-2 ⭐ York Regional Police — Project Lifesaver
- **What it is:** a radio-frequency locating program — the person wears a wristband transmitter
  (signal every second, 24/7); if they go missing, YRP Search and Rescue tracks the signal.
- **Who runs it:** York Regional Police.
- **Catchment:** page: *"reside in York Region"*; the program description YRP publishes elsewhere
  (and the registry record) adds *"participants who frequent York Region on a regular basis"* —
  carry the page's narrower wording, note the divergence.
- **Disability hook, quoted (yrp.ca):** *"Be living with a cognitive, physical, intellectual or
  developmental disability, or other condition which may place them at an increased risk of
  wandering."* Registry adds Alzheimer's/ASD framing and the gates: monitored by a caregiver, not
  in unescorted activities that increase risk, does not drive.
- **Ages:** none published (autism + dementia populations; in-scope 0–65).
- **Cost:** registry says **"set fees"** with no amount → PHONE (equipment/battery costs are the
  operative family fact).
- **How to apply:** `event.yrp.ca/PLS/authorizationform` (online authorization form).
- **URLs:** parent `yrp.ca/reports-and-services/registration-services` — LOADED-OK · child
  `…/registration-services/project-lifesaver` — LOADED-OK (21:25) · registry
  `centralhealthline.ca/displayService.aspx?id=218771` — LOADED-OK, **"Last Updated: December 16,
  2025"**, address 47 Don Hillock Dr, Aurora L4G 0S7.
- **Contact:** 1-866-876-5423 ext. 6668 · projectlifesaver@yrp.ca · TTY 1-800-668-0398.
- **Six tests:** entity ✓ · URLs ✓ · catchment ✓ · in-population ✓ quoted · contact ✓ · currency ✓
  (first-party © 2026 + live form + registry 2025-12-16). **Gap: the fee amount → PHONE.**
- **Why it matters doubly:** our Halton VPR row records **Project Lifesaver Halton as VERIFIED
  ABSENT** ("this registry is what a family should be pointed to instead"). York has the live
  program. A cross-area answer that treats Lifesaver as dead everywhere is wrong in York — and only
  this row prevents it.

### F3-3 ⭐ Vaughan Fire and Rescue Service — Vulnerable Persons Registry (municipal, SEPARATE from YRP's)
- **What it is:** VFRS's own registry so fire crews know, before arrival, that someone at an address
  needs special assistance in an emergency.
- **Who runs it:** Vaughan Fire and Rescue Service (City of Vaughan — lower tier).
- **Catchment:** City of Vaughan residents (*"offers special assistance to residents"*).
- **Disability hook, quoted (vaughan.ca, loaded via r.jina.ai 21:33, page served 2026-08-19):**
  *"Vaughan Fire and Rescue Service (VFRS) offers special assistance to **residents with a
  disability** when an emergency occurs."*
- **The load-bearing sentence, quoted:** *"**Please note: the City's registry is separate from York
  Regional Police's registry.**"* — a Vaughan family must register **twice** for full coverage
  (fire + police). That two-registry fact exists nowhere in the pool and is precisely the multi-hop
  answer the product exists to give.
- **The operational trap, published:** *"update this information annually as **the list is retained
  for a period of one year from the date received**"* — an unrenewed entry silently disappears.
- **Ages / cost:** none stated; form collects name/DOB/reason/contacts (cost almost certainly nil;
  do not assert).
- **How to apply:** on-page form (Step 1 "Individuals requiring special assistance…"), live.
- **URLs:** `vaughan.ca/residential/vaughan-fire-and-rescue/annual-reports/vulnerable-persons-registry`
  — **LOADED-OK via r.jina.ai** (198,800 B incl. mega-nav; the C-12-8 route, reconfirmed — Akamai
  still 403s curl) · parent `vaughan.ca/residential/vaughan-fire-and-rescue` — in the same nav,
  live. ⚠ The page's "Additional Resources" links YRP's **old .asp** VPR URL.
- **Contact:** 905-832-8506 · VFRS Joint Operations Centre, 2800 Rutherford Rd, Vaughan L4K 2N9.
- **Six tests:** entity ✓ (City service; cross-referenced by its own link to YRP) · URLs ✓ ·
  catchment ✓ · in-population ✓ quoted · contact ✓ · currency ✓ (live form, page served
  2026-08-19, annual-retention rule current). **Evidence-complete.**
- **Why the sweep missed it:** the fire-service axis was never opened in any municipality (pool-wide
  grep for fire content: only parking-by-law contexts). Sub-agent A's Vaughan sweep was
  recreation/transit/waste-shaped; "emergency services" belonged to no modality.

### F3-4 ⭐ Vision Loss Rehabilitation Canada — Newmarket office (adult + children's vision-loss
### rehabilitation, all nine municipalities)
- **What it is:** the vision-loss rehabilitation healthcare provider (the clinical arm spun out of
  CNIB) — low-vision aids training, daily-living skills, indoor navigation, falls prevention, and
  **early-intervention services for children with vision loss and their families**.
- **Who runs it:** Vision Loss Rehabilitation Canada (national not-for-profit healthcare org).
- **Catchment, quoted (centralhealthline 130378):** Area Served = *"Aurora, East Gwillimbury,
  Georgina, King, Markham, Newmarket, Richmond Hill, Vaughan, and Whitchurch-Stouffville"* — the
  nine municipalities, enumerated.
- **Disability hook, quoted:** *"People who have low vision"*; services listed include early
  intervention for children.
- **Ages:** all ages (children's early intervention named; no upper gate → 0–65 in-population).
- **Cost:** **"Fees: Free."**
- **How to apply:** *"Call or visit website * accepts community and medical referrals."*
- **URLs:** `visionlossrehab.ca/en/locations` — LOADED-OK (21:34; **"Newmarket: 1091 Gorham St,
  Suite 202, Newmarket ON, L3Y 8X7"** on the operator's own page) ·
  `centralhealthline.ca/displayservice.aspx?id=130378` — LOADED-OK, **"Last Updated: May 27, 2026"**.
- **Contact:** 905-898-6413 · 1-844-887-8572 · info@vlrehab.ca · 1091 Gorham St, Suite 202,
  Newmarket L3Y 8X7 · Mon–Fri 8:30–4:30 by appointment.
- **Six tests:** entity ✓ (own site + registry + 211ontario sibling record) · URLs ✓ parent+child ·
  catchment ✓ quoted, complete · in-population ✓ quoted · contact ✓ · currency ✓ (registry
  2026-05-27 + the operator's own current locations page). **Evidence-complete.**
- **Fills:** the adult half of the vision-loss cell (children's Tri-Regional BLV is Y147), which
  critic #2 explicitly closed as "no York office — routing row only." It is a York office.

### Leads surfaced, NOT counted (worked below the bar deliberately)
- **YRP Remote Care Monitoring** — the third disability-relevant service on the same registration
  page: GPS locating pendant + 24/7 monitoring, YRP × Toronto Grace Health Centre. Gate quoted:
  **"60 years of age or older"**, OHIP, stable housing, no cardiac implant; **intake is by referral
  from YRP members only** — no family-facing application. In-population only for the 60–64 sliver;
  record as routing knowledge attached to F3-1, not a row.
- **Richmond Hill Fire** — programs page LOADED-OK: **no** vulnerable-persons registry; nearest is
  a "Seniors' Home Safety Check" (55+, no disability hook → out). Establishes within-region
  divergence on the fire axis (Vaughan yes, Richmond Hill no); the other seven are unswept (§5).

---

## 4. STRUCTURAL CRITICISMS

**S3-1 ⭐ The sibling-area analogue check is mechanical, twice-proven, and still unrun.** Project
SEARCH (critic #2: "the analogue was one grep of our own data away" — Halton ships it) and now the
Vulnerable Person Registry (Halton ships `prog_hrps_vulnerable_person_registry`; York's was a
one-line lead nobody worked) are the same miss: **a category Antonio already ships in a sibling
area, absent in the area under sweep, discoverable by grepping our own `data/` for the sibling
areas' rows and asking "where is this area's analogue?"** That is a 20-minute scripted pass over
~30 carried categories, not a research modality. Run it as a standing convergence gate for every
retro sweep (and for Hamilton/Peel/Simcoe *now* — does any of them lack a VPR row where its police
service runs one?).

**S3-2 One-page-deep misses: the parent of a cited child URL was never loaded.** Y269's rationale
carried the two YRP child URLs; 14_sub_a re-flagged them; nobody loaded the PARENT
(`registration-services`), which lists **seven** registration services — two shippable, one
marginal, in one fetch. Same shape inside finder 02: "Vision Loss Rehabilitation Canada (5)" sat in
the unworked leads tail while a critic closed the axis as empty. **Rule: a lead named with a URL is
not disposed until its parent page has been enumerated** — cheaper than any modality that would
rediscover it.

**S3-3 ⭐ The stale-claim pattern has two NEW instances and a new inverse — and the root cause is
now identifiable: agents citing other agents' disk-state instead of re-deriving it.** Instances this
wave: (a) sub-agent B's two "nowhere in the pool" claims, inherited from a citation of critic #2's
grep (C3-2); (b) the orchestrator's annotation asserting finder 12's content "is folded into
00_corrections.md" when it is not (C3-6) — the first PRESENCE-asserting stale claim, which is worse,
because it tells readers they may skip the source file. The existing rule ("re-check immediately
before filing, timestamp it") covers only the agent's OWN claims. **Extend it: any inherited
disk-state claim — another agent's grep, count, fold status, or 'already carried' — must be
re-derived against disk before being repeated.** A grep citation is not a grep; an annotation is not
a fold. (I re-checked every disk claim in this file at 21:31–21:36 for the same reason; the
finder-14 hunt record I had drafted a criticism of — "no tool count" — was completed at 21:25 and
the criticism is NOT filed. The rule works in both directions.)

**S3-4 The 29-row re-marking is sound but its count is already folklore.** 35 rows carry the marker
(later fold-ins applied it prospectively); the summary says 29; Y079 escapes it while worse-dated
than several demoted rows (C3-7). State the rule as evidence-CLASS-based ("registry-date-only ⇒
NEEDS-VERIFICATION, no exceptions, count irrelevant") or the next consolidator will reconcile
numbers instead of evidence.

**S3-5 What the sweep did right (calibration).** The `/media/` probe rule (S2-4) is the single
highest-yield method note in the York record — it settled Sutton dental (C3-1) and produced the 2016
home-repair clause (C3-5) on its first two serious uses; r.jina.ai-vs-Akamai (C-12-8) held for the
Vaughan fire page; the finder-14 ASAC work is the strongest single-source enumeration of the sweep;
and the consolidation's merge discipline meant every stale absence I caught was catchable by grep.

---

## 5. ZERO-COVERAGE AXES

**Named and still open:**
- **Z1. Lower-tier fire/emergency-service vulnerable-occupant registries and "emergency planning for
  special needs" pages — 7 of 9 municipalities unswept.** Proven live (Vaughan YES — F3-3; Richmond
  Hill NO — divergence confirmed). Sweep instruction: each fire service's site section + the
  "emergency planning" child pages (Vaughan's is `…/emergency-planning/special-needs`); expect the
  windrow pattern (every shape represented).
- **Z2. The sibling-area analogue pass (S3-1)** — not a web axis but the highest-yield unrun sweep;
  ~30 carried categories × this area.

**Closed by me (with method):**
- **Police registration services** — the yrp.ca parent enumerates all seven (VPR · Project Lifesaver
  · Child Car Seat Clinics · Remote Care Monitoring · Security Camera Registry · Bike Registration ·
  Verified Alarm Response). Two shippable (F3-1/2), one marginal lead (Remote Care Monitoring),
  four out of scope on their face. Nothing further behind that door.
- **Adult vision-loss rehabilitation (critic #2's N4)** — closed in the OPPOSITE direction: a York
  office exists (F3-4). Nothing further found behind it (VLRC has one York office; CNIB's community
  side remains Toronto-based — one optional confirm at build).
- **Georgina Island ODSP-ES** — not closed, third null recorded (C3-8); phone-shaped.

Beyond Z1/Z2 I found no further nameable category: I tested fire (live), police (closed), utility/
energy (LEAP — generic low-income, no disability hook: out by standing rule), vision (closed),
and re-checked the checklist cells against the register (all dispositioned or carried). But with
four finds landing this wave from two axes, the honest statement is that **convergence should next
be tested only after Z1 and Z2 are swept** — both are bounded, cheap, and enumerable, unlike the
open-ended modalities already spent.

---

## 6. WHERE I HUNTED (everything, including nulls)

**Pool / repo (grep + read):** 00_critic_brief · 00_inventory_york · 00_finder_brief · 09_critic
(full) · 13_critic2 (full, incl. annotation) · york_pool_summary · 00_corrections.md (read 21:19;
re-grepped 21:21, 21:31, 21:36 after commit 58bf2e0) · 00_corrections_12_axes.md (full) ·
00_corrections_14_axes.md (full) · 14_axes_n1n3.md (full) · 14_axes_n1n3_extract.md (full + re-read
of 21:25 additions) · 14_axes_n1n3_hunt.md (21:11 state + 21:25 completion) · 14_sub_a_n2.md (full)
· 14_sub_b_n3.md (21:17 state + the 21:21/21:22 completion via git diff; stale-claim lines
re-verified on disk 21:31). Pool CSV: full 353-row parse ×2 (21:20, 21:31); name-presence scan
(Reena · DANI · Deafblind · Kayla · Zareinu · Participation House · Vulnerable Person · Lifesaver ·
Victoria House · Botsford · Safehaven · March of Dimes · Kinark · fire · L'Arche · Autism Unplugged
· Family Support Network · Good Neighbour · 360); full-row reads Y082 · Y092 · Y094 · Y132 · Y209 ·
Y269; mechanical currency audit of all SHIP + all re-marked rows (C3-7). `data/`: loc_reena ·
loc_kinark_central_east · loc_ysan · loc_cilt · prog_hrps_vulnerable_person_registry (full rows).
git: log on 00_corrections.md and data/; full diff of 58bf2e0; HEAD re-checked 21:31 (1424de9).

**WebFetch (loaded):** yrp.ca/reports-and-services/registration-services · …/vulnerable-person-
registry · …/project-lifesaver · …/remote-care-monitoring · centralhealthline 218771 (Lifesaver,
2025-12-16) · centralhealthline 130378 (VLRC Newmarket, 2026-05-27) · centralhealthline
listServices 10905 York (home-repair taxonomy — NULL for the program) · visionlossrehab.ca/en/
locations · york.ca/health/dental/dental-care-clinics-children (4 clinics, no Sutton) ·
york.ca/health/dental/dental-screening (4 clinics, no Sutton) · richmondhill.ca fire-programs
(no registry — null) · georginaisland.com/community-services/human-resources/ (no OW/ODSP — null).
**Failed:** yrp.ca/en/reports-and-services/vulnerable-persons.aspx guess — 404 (the live tree drops
`/en/` and `.aspx`).

**Bash/curl + pypdf:** york.ca/media/97741 (26-PH2-060 children's oral health — the Sutton leg,
C3-1) · york.ca/media/62766 (Apr 2016 Council clause 15 — the $7,500/$15,000 leg, C3-5) ·
yorkpublishing.escribemeetings DocumentId=40695 (Housing Solutions 2022, 18 pp — "home repair"
NULL) · r.jina.ai → vaughan.ca fire VPR (198,800 B, full content — C-12-8 route reconfirmed).

**WebSearch (7, "Ontario" appended):** YRP VPR + Lifesaver (→ the child/parent URLs, the healthline
record, the york.ca/media/58796 VPR pamphlet id) · The Link Sutton dental children (→ the york.ca
pages) · site:york.ca Sutton dental (→ media/97741) · York home repair 2023/2024 discontinued
(→ media/62766, granthub corroboration) · Housing Solutions progress reports (→ eSCRIBE ids) ·
Georgina Island OW/ODSP-ES (→ GIFN HR page; still no public delivery-site list — NULL) · fire
departments vulnerable/special-needs registry (→ Vaughan fire VPR; RH null) · VLRC York office
(→ Newmarket, 130378). Search budget nowhere near the ceiling — this sweep is converged on its own
legs, not truncated.

**Not attempted (stated so a truncated hunt is distinguishable from a converged one):** no phone
lane; no e-Laws re-drive; no browser pane (r.jina.ai and curl covered every blocked host I hit);
Wayback CDX untested (not needed; its earlier outage status unknown); the Housing Solutions 2021
report (2022's null sufficed); the seven remaining fire services (named as Z1 instead — bounded
work for a finder, not a critic); Markham/Aurora/King fire pages beyond Richmond Hill.

## 7. TOOL-CALL COUNT
**~46 tool calls**: 13 Read · 14 Bash (incl. curl/pypdf legs) · 2 ToolSearch · 11 WebFetch ·
7 WebSearch · 2 Write on this file. ~85 minutes.
