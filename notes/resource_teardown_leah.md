# Teardown — the resource assets Leah B. actually uses

**Status:** analysis doc, written 2026-06-16. Source material: eight static documents Leah B. (caregiver,
mother of Neil, 20, Batten disease — see [`2026-06-15_caregiver_LeahB.md`](user_feedback/2026-06-15_caregiver_LeahB.md))
forwarded after our call. They live in [`user_feedback/leah_resources/`](user_feedback/leah_resources/).
This connects to [`answer_design.md`](answer_design.md), [`positioning.md`](positioning.md), the beta
rollup [`user_feedback/_themes.md`](user_feedback/_themes.md), and — as a format precedent for this kind
of teardown — the LifePlan HQ analysis ([`memory/industry_notes/lifeplan_hq_empowering_ability.md`](memory/industry_notes/lifeplan_hq_empowering_ability.md)).

## What this corpus is and how Leah uses it

These are not a curated set someone designed together. They are the sediment of a decade of navigating:
documents handed to Leah at different moments by a school board, a financial planner, a government
ministry, a research interviewer. She kept them and reached for them across years because each spared
her building a list from scratch. That reuse is the evidence that matters — **these documents work, in
the plain sense that an exhausted parent returned to them instead of starting over.** Better than
nothing is not faint praise here; for most of the families Sophie P. describes, nothing is the baseline.

So the question this teardown asks is not "are these good or bad." It is: *for the job each one is
actually meant to do, how well does it do it — and where does it quietly hand work back to a caregiver
who has none to spare?* The answer is different per asset, and that is the point. A reusable one-page
checklist a parent ticks off over months is the right tool for its job. A 37-page regional directory is
the right reference but the wrong front door. A frozen explainer with three-year-old dollar figures is a
trap dressed as help. Let the evidence decide which is which.

**Method:** read all eight in full (PDFs via PyMuPDF text extraction, the one Word doc via python-docx),
noted source / date / length / audience for each, then applied four lenses — format & structure, what it
does well, where it could do better, positioning & voice — plus a freshness check, anchored to specific
passages. Synthesis and a jobs-to-be-done read follow. Files #5 and #6 are byte-for-byte identical in
text (confirmed by diff; the ~6 KB size difference is non-text metadata), so they are treated as one
asset. Net: **seven distinct assets.**

**One scope note up front:** this is analysis only. Where an asset names a program we may not have
modelled in Layer 1, it is logged in the final section, not chased.

---

## Asset 1 — York Region District School Board, *Transition Resource Document* (June 2024)

- **Source/author:** Work Experience and Transition Program, York Region District School Board (YRDSB).
- **Date:** June 2024; the footer states it is "updated annually," so 2025 and 2026 editions likely exist
  and this copy is already one or two cycles behind.
- **Length / audience:** 37 pages. Explicitly "designed to assist parents and caregivers to understand
  and access community developmental supports and services in York Region" (p.2). A regional directory.

**Format & structure.** A categorized directory: a table of contents with page ranges, then ~16 themed
sections (Developmental Services, Provincially Funded Resources, Financial and Legal, Post-Secondary,
Employment, Day Programs, Residential, Respite, Autism/Behavioural, Recreation, Camps, Bursaries, Health,
Identification, Transportation, Databases, Family Support, Service Dogs, Life Skills). Within a section,
entries are name → one-or-two-line description → address/phone/email. Day Programs (pp.13–19) are further
split by geography (North / South / East / West) — a genuinely thoughtful touch for a region this size.
The College Comparison Chart (pp.8–9) is the structural high point: four colleges across ~15 criteria
(program type, length, cohort size, comprehension level, eligibility, tuition, residence) in a real
comparison table.

**What it does well.**
- **Breadth with a real spine.** The opening flow-chart logic — *under 18 → call YSSN; 18+ → apply at 16
  through DSO* (p.2) — gives the document a backbone before it fans out into the directory. A reader who
  absorbs only page 2 still leaves with the single most important action.
- **The comparison chart is borrow-worthy.** For a parent choosing a post-secondary path, side-by-side
  *comprehension level* ("Grade 3+", "Grades 1–3", "Grades 4–6") and *cohort size* is exactly the
  decision-relevant detail families can't easily assemble themselves (pp.8–9).
- **Age-gating is consistently surfaced.** Nearly every program carries its age band — ACSD "(Up to 18
  yrs)", ODSP Income Support "(18 yrs – 65 yrs)", DSO "apply at 16" (pp.3–5). For a transition document,
  age *is* the navigation key, and it's present throughout.
- **Honest about its own limits.** The footer on every page: "not a complete list… contact YSSN or DSO
  to access a complete list… does not endorse any one program over another." It positions itself as a
  starting map, not the territory.

**Where it could do better.**
- **It is a reference, not a path.** Thirty-seven pages, alphabetical-within-category, no sequencing of
  *what to do first*. The work of turning this into "so what do I do this month" is handed entirely to
  the parent — precisely Sophie P.'s glaze-over moment ([`_themes.md`](user_feedback/_themes.md):
  "awareness precedes navigation"; the witnessed task-list overwhelm). The companion 1-pager (Asset 2)
  exists *because* this document alone overwhelms.
- **Flat priority.** A $500 scholarship, a 24/7 crisis line, and the ODSP application sit at the same
  visual weight. Nothing tells a reader which three things actually matter for *their* situation —
  because a static document cannot know their situation.
- **Density without progressive disclosure.** Day Programs run six pages of near-identical blocks
  (name, address, "Supports Individuals with…", ratio). Comprehensive for a coordinator; punishing for a
  parent who needs the two within 15 minutes of home that take a medically-fragile 20-year-old.
- **Some entries assume prior knowledge.** "Henson Trust/Discretionary Trust… Consult a lawyer" (p.6)
  names the instrument without explaining *why* a family would need one — the ODSP-asset-protection logic
  that makes it matter is exactly the multi-hop reasoning a parent lacks.

**Positioning & voice.** Institutional and careful — a school board that cannot be seen to recommend.
The tone is neutral-helpful, never warm; it informs, it does not accompany. The repeated non-endorsement
footer is responsible but also tells you what this document *won't* do: choose for you. **Antonio should
learn the breadth, the age-gating discipline, and the comparison-table shape — and deliberately differ
on the missing spine: lead with the one next thing for *this* person, then let the directory expand on
request.**

**Freshness.** Dated June 2024 and self-described as annually updated, so this copy is structurally
stale-by-design — a parent reading it in mid-2026 cannot know which phone numbers, ratios, or programs
have since moved. Already visible inside the document: "Home and Community Care Support Services
(Formerly LHIN)" (p.4) — an agency mid-rename, which is exactly the churn Leah named (Ontario Health
atHome's three name changes). It even references "Aspergers Society of Ontario" and "Asperger Syndrome"
(p.22), terminology retired from the DSM over a decade ago. A frozen directory cannot keep up with its
own field.

---

## Asset 2 — *Transition Meeting Summary: Next Steps* (the "NB Next Steps" 1-pager)

- **Source/author:** the same YRDSB transition program; initialled "NB" at the foot, with edit dates
  "updated Oct 2024," "Nov. 29, 2024," and a handwritten-looking "une 2026." Explicitly "Link[ed] to
  Transition Resource Document" — this is the companion front-end to Asset 1.
- **Length / audience:** one page. A meeting worksheet for students/parents/caregivers, filled out *with*
  a school team and taken home.

**Format & structure.** A checkbox worksheet. Fill-in fields at the top (student initials, meeting date,
graduation date), then checkbox clusters grouped by decision: graduation credential, post-secondary goal,
provincial funding supports (with the critical timing baked in — "DSO (18+ yrs - start applying at 16
yrs)", "ODSP (18+ yrs - start applying 17.5 yrs)"), financial/legal, transportation, and an "Other"
catch-all (Photo ID, SIN, bank account, Vulnerable Persons Registry, Project Lifesaver). A key marks
which items are the *parent's* next step. It ends by pointing back to the long document: "full list of
day programs on pages 13–19."

**What it does well.**
- **This is the borrow-worthy asset of the whole corpus.** It is the long directory's antidote: one page,
  scannable, action-shaped, with the highest-leverage facts — *the application ages* — printed right on
  the checkbox. "Start applying at 16," "start applying 17.5" turns abstract awareness into a dated task.
- **Blank lines next to dates** ("start applying at 16 yrs on _____________") invite the parent to commit
  a real date. That tiny act converts a reference into a plan.
- **It owns the relationship to the big document.** It is explicitly the index/worksheet, and hands off
  to the 37-pager for depth. This is progressive disclosure done on paper: the short actionable thing in
  front, the exhaustive reference behind.
- **Co-produced.** It is meant to be filled in *during* a meeting with someone who knows the student —
  the human-in-the-loop that makes a generic checklist specific. (Note the dependency: its value comes
  from the meeting, which most families don't get.)

**Where it could do better.**
- **Mojibake / rendering rot.** The checkboxes render as garbage glyphs ("ꪚ", "⌧") in extraction and
  likely in any non-original viewer — a real fragility of a hand-built Word-to-PDF artifact.
- **Still self-directed once you leave the room.** Off the back of a meeting it's excellent; cold, a
  parent still has to know what "CICE," "OSSC," "Henson Trust," or "DSO/YSSN" mean — the worksheet names
  them but doesn't explain them (that's the long doc's job, two clicks away).
- **No "why this order."** The clusters are logical but not sequenced by urgency; a parent can't tell
  that the DSO clock (apply at 16) is the one thing that, missed, delays everything downstream.

**Positioning & voice.** Functional, terse, worksheet-register. It speaks to a parent mid-meeting, not to
a parent alone at midnight. The "une 2026" scrawl is a small, telling artifact: someone is hand-patching
the date on a living document — evidence both of care and of how fragile static maintenance is.

**Freshness.** The clearest freshness tell in the corpus. The edit-date palimpsest ("updated Oct 2024" /
"Nov. 29, 2024" / "une 2026") shows a human manually stamping currency onto a file. It works, but it is
exactly the maintenance burden a live, verified answer removes ([[layer-one-freshness-commitment]]).

---

## Asset 3 — *Preparing Persons with Developmental Disabilities as they enter Adulthood — Checklist* (April 30, 2023)

*(Files #5 and #6 — identical; treated as one.)*

- **Source/author:** unattributed beyond a liability disclaimer ("The author assumes no responsibility
  for any errors or omission… By using these resources, you assume all risk"). Generic Ontario, not
  region-specific.
- **Date:** "Updated April 30, 2023."
- **Length / audience:** one page. A parent of a teen approaching adulthood, anywhere in Ontario.

**Format & structure.** A linked checklist in four buckets: government documents (Photo ID, SIN, birth
certificate, health card, passport), financial/legal tasks (bank account, DSO at 16, Passport before 18,
ODSP at 17.5, DTC, RDSP, wills/trusts, guardianship), and "Other" (adult health providers, parent
networks, Access 2, Special Olympics). Every line is a live hyperlink to the actual source page.

**What it does well.**
- **Links straight to the source door.** This is the single most Antonio-aligned habit in the corpus:
  each item is a deep link to the real government/application page (ontario.ca/page/ontario-photo-card,
  passportfunding.ca, the CRA DTC page). It doesn't reproduce the government; it routes you to it,
  oriented. That is exactly [`answer_design.md`](answer_design.md)'s "hand off, don't impersonate."
- **The right altitude for its job.** One page, one bucket per life-domain, the same age-timing cues as
  the York worksheet ("DSO – At age 16," "ODSP – At age 17.5"). A parent can hold the whole thing.
- **Sequenced by dependency, lightly.** Government IDs first (you need them for everything), then the
  benefits that depend on them, then quality-of-life. Not labelled as a sequence, but it reads as one.

**Where it could do better.**
- **No "why," only "what."** It lists "Henson Trust," "Guardianship and Substitute Decision Making" as
  checkboxes with no hint of the stakes — yet the guardianship-vs-POA dilemma is the single most painful,
  expensive decision Leah is living (court guardianship ~$10k vs a POA Neil can't grant; see her call
  note). A checkbox flattens a $10,000, emotionally crushing fork into a tick.
- **The disclaimer leads with self-protection.** "You assume all risk and responsibility" is the voice of
  liability, not of a guide by your side — it subtly tells the reader they're on their own.
- **Anonymous = unverifiable.** No author, no "last reviewed against source" beyond a date. A parent
  can't tell whether the April-2023 snapshot still holds.

**Positioning & voice.** Plain, neutral, link-forward. The closest in spirit to how Antonio wants to
route people — but cold and unsigned. **Borrow the deep-linking discipline and the one-page altitude;
differ by adding the *why* behind each item and a verifiable freshness signal.**

**Freshness.** Dated April 2023, so ~3 years old. Links to durable government landing pages (which age
better than phone numbers), but cannot reflect any program change since — e.g. it can't tell a reader
that ODSP rules shifted in 2023 (see Asset 4). The disclaimer effectively outsources freshness risk to
the parent.

---

## Asset 4 — ODSP handout: *Understanding the Ontario Disability Support Program* (Bright Futures / "P4P" handout)

- **Source/author:** the filename is `P4P_ODSP_Handout` (Partners for Planning, in our Layer 1 as
  `loc_partners_for_planning`, likely the distributor), **but the content is authored and branded by
  Graeme Treeby / Bright Futures Ability Network** (`brightfuturesplan.ca`, named on p.1). Worth keeping
  straight: P4P handed it out; Bright Futures wrote it.
- **Date:** undated, but internal figures place it in **2021–2022** (it cites "$1,169… in 2022" and has a
  COVID-19 section referencing CERB) — the oldest asset in the corpus.
- **Length / audience:** 5 pages. A parent trying to understand *how ODSP actually works* — eligibility,
  assets, income, the application.

**Format & structure.** A genuine explainer, not a list. Three parts (Understanding ODSP → Applying →
Tips), with side-bar definition boxes ("What is a cash surrender value?", "What is the DSO?", "What is a
trustee?") and a **worked numerical example** (Sarah earns $700/mo → how the deduction is computed).
This is the most *pedagogical* document in the set.

**What it does well.**
- **It teaches, with a worked example.** The Sarah example (p.2) walks the earnings-deduction math step by
  step. Teaching the *mechanism*, not just the rule, is exactly what lets a family reason about their own
  case — the multi-hop literacy Antonio is built to provide.
- **Definition side-bars are a borrow-worthy pattern.** Pulling "cash surrender value," "trustee," "DSO"
  out into the margin lets the main text flow while still defining jargon in place — progressive
  disclosure within a page.
- **It surfaces the non-obvious, high-value facts.** The DSO→ODSP shortcut ("If you have been accepted
  through the DSO… you do not have to go through this medical evaluation again," p.3) and the
  little-known segregated-fund/$100k and Henson Trust asset exemptions (p.5: "Most people don't know
  about… and can lose out on benefits") are precisely the gap-closing insights families miss. This is the
  document doing real navigational work.
- **Plain, confident register.** "the payor of last resort," "Don't hide anything. Answer honestly. Keep
  copies of everything" (p.5) — direct, practical, the voice of someone who has done this many times.

**Where it could do better — and this is the cautionary asset of the corpus.**
- **It is materially out of date, and a reader cannot tell.** The numbers are frozen at 2021–2022:
  - The **$200/month employment-income exemption** and the entire Sarah worked example (p.2) are wrong as
    written — Ontario raised the ODSP monthly earnings exemption to **$1,000/month in 2023**. A parent
    reasoning from this page today would badly under-estimate what Neil could keep from a part-time job.
  - The **$1,169/month** maximum (pp.1, 5) is a 2022 figure; ODSP rates rose and have been indexed since.
  - A **COVID-19 section** (p.5) on CERB, vaccination-travel reimbursement, and dietary-allowance
    extensions is now an artifact of a closed moment.
  - Small errors compound the staleness signal: "CCP-D" for CPP-D (p.3).
- **The damage isn't that it's old — it's that it's old and *authoritative-looking*.** A confident,
  well-built explainer with stale dollar figures is more dangerous than a vague one, because the reader
  trusts the math. This is the strongest single piece of evidence in the corpus for why a *frozen* PDF
  and a *verified, dated, live* answer are different products, not different formats of the same thing
  ([[layer-one-freshness-commitment]]).

**Positioning & voice.** Warm-practical, the voice of an experienced planner. Notably, it is also soft
marketing — Graeme Treeby / Bright Futures is a paid financial-planning practice, and the handout is a
trust-builder for that practice. That's not a knock (the content is real and useful), but it shapes the
voice: helpful *and* self-interested. **Antonio borrows the teaching instinct, the worked example, the
definition side-bars, and the surfacing of non-obvious exemptions — and differs by keeping the numbers
live and dated, and by having no practice to sell.**

**Freshness.** The worst in the corpus, and the most instructive. See above.

---

## Asset 5 — MCCSS *Passport Program Guidelines for Adults with a Developmental Disability and their Caregivers* (effective April 1, 2023)

- **Source/author:** Ministry of Children, Community and Social Services — the **official, authoritative
  source** for Passport, the program Leah explicitly finds confusing ("who do I call, what do I do").
- **Date:** effective April 1, 2023; ~3 years old at reading, but this is plausibly still the current
  published edition (ministry guidelines update less often than a school-board directory).
- **Length / audience:** 30 pages. The recipient and their Person Managing Funds — i.e. the caregiver
  actually administering the money.

**Format & structure.** A structured policy document built around **a sequence of the reader's own
questions as headings**: "What is the Passport program?", "Can I receive funding?", "How much?", "How do
I get started?", "How do I file a claim?", "What does it cover?", "What's inadmissible?". A real table of
contents, an admissible-expenses catalogue by category (with per-category caps: Technology $3,000,
Person-Directed Planning $2,500, supplies $2,000, admin 10%), a long inadmissible-expenses table
(Appendix B) with a "pre-approval exclusion" column, and a definitions appendix.

**What it does well.**
- **Question-as-heading structure is the best navigational pattern in the corpus.** Organizing 30 pages
  of policy around the literal questions a worried parent would ask ("How do I get paid?", "What does it
  cover?") is exactly the shape of a good answer. A reader scans the contents and lands on *their*
  question. Antonio should steal this wholesale.
- **Concrete numbers, clearly stated.** "$5,500 annual allocation," "maximum… $44,275 per year," the
  per-category caps, the 10% admin rule — specific, checkable, decision-useful.
- **Worked examples for the genuinely confusing part.** Modified Accrual Accounting is the single most
  baffling Passport rule, and the guidelines give two dated worked examples (pay in January for an August
  camp; buy a tablet in March, delivered in April) with little fiscal-year diagrams (pp.27–28). When a
  rule is counter-intuitive, show it happening.
- **The inadmissible-expenses table is honestly useful.** Parents waste real energy guessing what
  Passport covers; a definitive "no" list (groceries, clothing, medical devices, vehicle mods, gaming)
  with the pre-approval-exclusion flag prevents wasted claims.
- **It names the human fallback repeatedly:** "contact your local Passport agency if you are unsure." It
  knows it can't cover every case and routes to a person.

**Where it could do better.**
- **Thirty pages to extract a few personal facts.** For *most* caregivers the operative content is: you
  get at least $5,500, apply through DSO, here's what it covers, file monthly. The other 28 pages are
  reference. A parent must read (or fear they must read) the whole thing to be sure they haven't missed a
  rule that applies to them — the document offloads the filtering.
- **Policy register, not parent register.** "Modified Accrual Accounting," "Transfer Payment Recipient,"
  "Person Managing Funds," "admissible expenditures aligned with… the funding formula" — accurate, but it
  asks the reader to learn the ministry's vocabulary to claim their own money.
- **It states the waitlist reality flatly and without help.** Funding above $5,500 depends on "assessed
  need, priority level and available government resources" (p.5) — i.e. there's a queue — but offers the
  parent no sense of what to expect or do about it. This is the unstructured wait-time ambiguity flagged
  in [`answer_design.md`](answer_design.md)'s F7 items.

**Positioning & voice.** Bureaucratic-but-trying. The question-headings reach toward the reader; the
vocabulary pulls back toward the ministry. It is the source of truth, and reads like one: complete,
careful, impersonal. **Antonio's role against a document like this is clear — be the warm, filtered,
personalized front-end to an authoritative back-end: pull the four facts that apply to *this* family,
state them plainly with a last-verified date, and link to these guidelines for the reader who wants the
full rule.** Don't replace the source; make it usable.

**Freshness.** Best-positioned of the dated documents (official, slow-changing, dollar figures
explicitly tied to a stated effective date), but still a snapshot — a reader can't confirm from the page
whether the $5,500 floor or $44,275 ceiling still holds in 2026. The value of a live answer here is
narrower than for the school-board directory, but non-zero.

---

## Asset 6 — *Transition Info for Parents: Ont. Govt. Supports* (Word doc)

- **Source/author:** unattributed, but regionally specific to York (names the DSO Central East Region
  line and the Newmarket MCCSS/ODSP office) — likely a worker- or parent-made summary.
- **Date:** undated.
- **Length / audience:** ~1.5 pages. A parent who wants the three core government supports explained in
  one breath: DSO, ODSP, Passport.

**Format & structure.** A short, bulleted explainer of exactly three programs, in the right order: **DSO
(the access point) → ODSP (income) → Passport (informed by DSO)**. Each gets a plain-bullet "what it is /
what it covers / when to apply / link / phone." It is the corpus's most *distilled* document.

**What it does well.**
- **Ruthless scoping is its virtue.** Where every other asset fans out, this one picks the three programs
  that matter most at transition and explains only those. For an overwhelmed parent, "here are the three
  things, in order" beats "here are eighty things." This is the anti-overwhelm altitude Sophie P.'s story
  argues for.
- **It encodes the dependency chain correctly.** "Passport — is informed by DSO," "ODSP will require a
  copy of the DSO letter of eligibility, which makes the process much smoother." It teaches the *order of
  operations* — apply to DSO first because it unlocks the other two — which is the highest-value piece of
  reasoning a transition-age family needs, and which the big directory buries.
- **Plain language.** "helps adults with disabilities who are in financial need pay for living expenses,
  such as food and housing (called Income Support)" — defines the jargon term inline, in parent words.

**Where it could do better.**
- **Thin where a couple of facts would help.** Passport: "currently interim funding is received yearly at
  age 18… there is a waitlist for full Passport funding allocation" — true and useful, but no dollar
  figures (the $5,500 floor from Asset 5 would anchor it).
- **No "what's next after these three."** It's an excellent on-ramp but doesn't signal that DTC/RDSP,
  guardianship, day programs etc. exist beyond it — a parent could mistake the three for the whole.
- **Undated and unsigned**, so unverifiable like the other informal pieces.

**Positioning & voice.** The warmest, plainest, most parent-shaped document in the corpus — and not by
accident the shortest. It reads like a knowledgeable person explaining it to one family. **This is the
tonal target: distilled, ordered, plain, dependency-aware. Antonio should sound like this, with the
addition of personalization (which of the three applies, at what amount, by when) and a freshness date.**

---

## Asset 7 — *Participant Resource List* (the research-study debrief — "Caregiver Resource List")

- **Source/author:** **not a transition document at all.** The second page contains a "Debriefing Script"
  ("Thank you for taking the time to share your story with me… you may withdraw from this research
  process at any point… I will send you a copy of our interview transcript") — this is the handout given
  to a parent at the end of a **research interview** about caring for a medically-complex child. The
  resource list is the standard "supports you may want" attachment to a study debrief.
- **Date:** undated.
- **Length / audience:** 2 pages. A just-interviewed parent of a medically-fragile child — heavily
  Toronto/hospital-oriented (SickKids, Holland Bloorview, Ronald McDonald House, Emily's House hospice).

**Format & structure.** A flat alphabetical list of ~30 organizations — name, sometimes a URL or phone,
a one-line descriptor — leaning to crisis lines, hospital navigation, hospice/palliative, and
faith/community supports. Minimal structure beyond rough alphabetization.

**What it does well.**
- **It meets an emotional moment, not a planning one.** Its centre of gravity is crisis and care-of-self
  (Ontario Caregiver Helpline 24/7, Crisis Services Canada, suicide prevention, hospice) — appropriate to
  a parent who has just spent an hour recounting a hard story. Judged against *its* job (debrief support,
  not benefits navigation), the emphasis is right.
- **A few genuinely high-value, hard-to-find pointers:** SickKids Resource Navigation / Social Work
  (resource.navigation@sickkids.ca) and the SickKids PACT (Pediatric Advanced Care Team) are exactly the
  kind of named, phone-numbered front doors a family in Neil's situation needs and rarely gets handed.

**Where it could do better.**
- **As a *navigation* tool it's the weakest in the corpus** — flat, alphabetical, no sequencing, no
  age/eligibility cues, several entries URL-only with no descriptor (CNIB, Chai Lifeline). But that's
  partly a category error: it was never built to be a navigation tool. The lesson is about *fit*, not
  failure — a flat list is fine for "here are places to call if you're struggling tonight" and poor for
  "here's how to claim what you're entitled to."
- **Geography mismatch for Leah.** It's Toronto-centric; Leah is in York Region. A static list can't
  re-localize itself — she'd have kept it for the SickKids and crisis-line entries and discarded the rest.

**Positioning & voice.** The most human-facing of the seven, by necessity — the debrief script itself is
warm and careful ("I acknowledge that your role as a mother to a medically complex and fragile child… is
a demanding one"). It's the only asset that explicitly speaks to the *parent's* wellbeing rather than the
child's paperwork. **Antonio should note that tone — naming the caregiver's load directly and without
performance — even though the list attached to it isn't a navigation model to copy.**

**Freshness.** Undated; a flat org list ages quietly (defunct programs, changed numbers) with no signal.
Lowest stakes of the corpus, since its job is emotional support, not entitlement math.

---

## Cross-cutting synthesis

### The patterns across all seven

1. **There is no single front door — these documents are the front doors, and they don't talk to each
   other.** A parent ends up holding a school-board directory, a planner's ODSP handout, a ministry
   policy PDF, and a research debrief — overlapping, differently scoped, differently dated, none aware of
   the others. The fragmentation Sophie P. and Leah describe is *visible in the corpus itself.* This is
   the strongest corroboration yet of "awareness precedes navigation" and "there's no one place to go for
   everything" ([`_themes.md`](user_feedback/_themes.md)).

2. **The best assets are short and ordered; the most complete asset is the hardest to use.** The
   one-pagers (Assets 2, 3, 6) carry the load; the 37-page directory (Asset 1) is the reference behind
   them. Across the corpus, *usefulness to a tired parent correlates inversely with length* — except
   where length buys a genuine reference function. This is the central answer-design finding, observed in
   the wild rather than asserted: the right artifact for a caregiver is the distilled, sequenced,
   dependency-aware one-pager; the directory is the thing it hands off *to*.

3. **Static = stale, on a spectrum.** Every dated document is a snapshot, but the harm scales with how
   fast the facts move and how authoritative the document looks. School-board directory (annual, churny):
   structurally behind. ODSP handout (2022 figures, confident math): actively misleading. Ministry
   guidelines (official, slow): a tolerable snapshot. The lesson isn't "PDFs are bad" — it's that
   **freshness is a per-fact property, and a frozen artifact can't expose which of its facts has
   decayed.** A live, dated, verified answer's differentiation is sharpest exactly where the numbers move
   (ODSP rates, program names) and narrowest where they don't (durable gov landing pages).

4. **The age/timing cues are the connective tissue everyone gets right.** "Apply to DSO at 16," "ODSP at
   17.5," "Passport before 18" appear in nearly every asset. The corpus agrees that *when* is the
   navigation key at transition. Antonio should treat dated, age-triggered actions as first-class.

5. **The dependency chain (DSO → ODSP/Passport) is the highest-value reasoning, and only the short
   explainers make it legible.** Asset 6 states it cleanly; Asset 4 explains the DSO→ODSP medical
   shortcut; the big directory has it on page 2 then drowns it. The single most useful thing these
   documents teach is *order of operations* — which is precisely multi-hop reasoning, Antonio's core.

### BORROW THIS

- **Question-as-heading structure** (Passport guidelines). Organize an answer around the parent's literal
  questions — "How much will I get?", "How do I claim?" — not the program's internal taxonomy.
- **The one-page action worksheet with dates on the checkbox** (NB Next Steps). Lead surface = short,
  scannable, action-shaped, with the timing baked into each item and a blank to commit a real date.
- **Deep-link to the real source door** (Adulthood Checklist). Route to the actual application page,
  oriented — don't reproduce the government.
- **Worked numerical examples for counter-intuitive rules** (ODSP handout's Sarah; Passport's MAA camp
  example). When a rule is confusing, show it happening with real numbers.
- **Definition side-bars / inline jargon glosses** (ODSP handout). Define "trustee," "DSO," "Income
  Support" in place without breaking the main flow — progressive disclosure within the answer.
- **The comparison table for genuine choices** (College Comparison Chart). When a family must *choose*
  among options, a side-by-side on decision-relevant axes (comprehension level, cohort size, cost) beats
  prose.
- **Ruthless prioritization with the dependency order shown** (Govt Supports for Parents). "Here are the
  ones that matter most, and do DSO first because it unlocks the others." *(The lesson is the ruthless
  lead-with-what-matters-most, not the literal count of three — surface the most important first, then be
  comprehensive after. See `answer_design.md` → "not a rule of three.")*
- **Name the caregiver's load plainly** (research debrief script). Acknowledge the person, once, without
  performance — then get competent. (Matches [[caregiver-warm-nurse-tone]].)

### IMPROVE ON THIS

- **Add the spine the directories lack:** lead with the one next thing *for this person*, then expand on
  request. Don't hand over a flat, equally-weighted list ([`answer_design.md`](answer_design.md):
  progressive disclosure, "lead with the one next thing").
- **Keep the numbers live and dated.** Never ship a confident dollar figure without a last-verified date;
  the ODSP handout is the cautionary tale.
- **Carry the "why," not just the "what."** A checkbox for "guardianship" hides a $10,000 decision; an
  answer should surface the stakes and the fork (guardianship vs POA) the way Leah is actually living it.
- **Personalize the filter.** The Passport guidelines' 30 pages collapse to ~4 facts once you know the
  family; the directory's 37 pages collapse to a handful of nearby, age-appropriate programs. Doing that
  filtering *for* the parent is the whole job.
- **Re-localize automatically.** A Toronto list is noise for a York parent; a live answer keys off where
  the family actually is.
- **Replace manual date-stamping with verification.** The "une 2026" scrawl is a person doing by hand
  what a freshness cadence should do ([[layer-one-freshness-commitment]]).

### The jobs-to-be-done read

Taken together, the corpus reveals which caregiver jobs are **served well today** and which are **left to
the parent** — and the time/cognitive-load job is the one most consistently offloaded.

**Reasonably well-served by static assets:**
- *Knowing a defined set of programs exists* — the directories and checklists do enumerate the field
  (within a region, at a moment). Awareness, at least of the common programs, is partially met.
- *Having a callable list of front doors* — phone numbers and links, the thing Leah valued enough to
  keep.
- *Authoritative reference on a single program's rules* — the Passport guidelines answer "what does it
  cover" definitively.
- *A co-produced action plan* — but only for the lucky family that gets the meeting (Asset 2's value is
  contingent on a school team; Leah's navigator is "luck most families don't get").

**Poorly served — handed back to the caregiver:**
- *Telling me which of these applies to **me**, and what to do **first*** — every asset stops at
  enumeration; none filters or sequences for the individual. This is the glaze-over gap.
- *Saving me time and cognitive load* — the corpus, in aggregate, *adds* load: four overlapping documents
  to reconcile, none current, none localized to my situation. The parent is the integration layer.
- *Reasoning across programs* — the DSO→ODSP→Passport dependency, the asset-protection logic of a Henson
  Trust, the guardianship fork — only fragments appear, never assembled for the family.
- *Trusting that the facts are current* — no asset can prove its own freshness; the parent carries the
  risk.
- *Carrying my situation forward* — each document is a static snapshot; nothing remembers Neil, so every
  new worker, every new year, the parent re-explains from scratch (the handoff-doc job, JTBD E2).

**Implication for Antonio's answer design and positioning.** The corpus validates, from real artifacts a
real parent kept, the bet already forming in [`answer_design.md`](answer_design.md) and
[`positioning.md`](positioning.md): the unmet job is not *more enumeration* — the PDFs already enumerate.
It is **filtering, sequencing, cross-program reasoning, freshness, and continuity** — turning a pile of
current-ish reference into "here is the one next thing that applies to you, why, by when, with the source
and the date." The PDFs are the floor Antonio builds on, not the competition; the competition is the
parent's overloaded working memory doing the integration by hand. Positioning follows directly: not
"another list," but *the thing that reads the lists for you and tells you what's yours* — said in the
plain, ordered, dependency-aware, load-naming voice that Assets 2 and 6 already model and that
[[caregiver-warm-nurse-tone]] specifies.

---

## Layer 1 gaps to research later

> **Update 2026-06-16 — triaged + actioned.** Ran the two-step pass (inclusion rule → research + model).
> Most candidates were already modelled (`prog_enhanced_respite`; the federal student-disability grants
> `prog_csg_disability`/`prog_csg_services`; York municipal transit `prog_york_mobility_on_request`/`prog_york_tap`)
> or excluded by the inclusion rule (hospital parking subsidy; Ceridian Cares; iRide/Routes/Dignity
> private transport). Three genuine gaps were added to full depth, live-verified: **`prog_march_break_reimbursement`**,
> **`prog_bswd`** (Ontario Bursary for Students with Disabilities), and **`prog_york_housing_stability`**.
> The **Building Brighter Futures Fund** was captured as a charity *offering* on `loc_autism_ontario`
> (not a program row — it's donor-funded, outside Layer 1's gov scope; and verification corrected the
> source PDF's "$5k" → actually $500, autistic adults only). The list below is the original pre-action log.

*Analysis only — these are logged, not chased. Programs/resources appearing in Leah's assets that may not
be in Layer 1, or worth confirming. Apply the [[disability-relevance-inclusion-rule]] before any make it
to a row; several are generic and may stay as routing knowledge only.*

- **Enhanced Respite Funding** (Transition Doc p.5) — up to $3,500/yr for medically-fragile/tech-dependent
  children, *on top of* SSAH. Directly relevant to high-needs families like Leah's; confirm we model it.
- **Hospital parking subsidy / SickKids Resource Navigation & Social Work / SickKids PACT** (Caregiver
  Resource List; echoed in Sophie P.'s parking-subsidy story) — hospital-administered supports at the
  edge of current scope, but a recurring concrete missed-benefit. Flag, don't assume in/out.
- **Housing Stability Program & Homelessness Prevention Program** (Transition Doc p.20) — York Region
  rent/utility assistance, the first for existing OW/ODSP recipients (disability hook), the second for
  those not on assistance (likely generic). Check disability relevance.
- **March Break Reimbursement Fund** (Autism Ontario; Transition Doc p.4) — up to $350/child, autism,
  tight application window. Small but autism-specific.
- **Building Brighter Futures Fund & Autism Ontario education scholarships** (Transition Doc pp.28–29) —
  lottery-reimbursement up to $5,000 + several named scholarships; disability-specific.
- **Ceridian Cares grants** ($200–$5,000, Transition Doc p.29) and **Jennifer Ashleigh Children's
  Charity** (income-tested, p.29) — discretionary charitable funds with a disability/medical hook.
- **OSAP Bursary for Students with Disabilities (BSWD) / Canada Student Grant CSG-PDSE** (Transition Doc
  p.30) — post-secondary disability-equipment funding; confirm coverage.
- **York-region accessible transit beyond TAP** — iRide Plus, Routes Connecting Communities, Dignity
  Transportation (Transition Doc pp.33–34); and **Project Lifesaver / Vulnerable Persons Registry** (York
  Regional Police, pp.32–33). Disability-relevant safety/transport; check what's modelled.
- **Provider note (not a gap, a correction-of-record):** the "P4P ODSP handout" is authored by **Graeme
  Treeby / Bright Futures Ability Network** (also appears in the Transition Doc as *Bright Futures* and
  via *Special Needs Planning Group*). If we attribute that handout in Layer 1, attribute it to Bright
  Futures, with P4P as distributor.
