# Provincial/National Disability Funder Register (Ontario)

**Built:** 2026-08-17. **Purpose:** stop the next five area-onboarding sessions from re-sweeping
funding aggregators — a measured experiment found this modality to be the WORST-precision
research mode tried (33 candidates surfaced, only 4 shippable; the other 29 were service clubs,
fraternal orders and hospital foundations that raise money institutionally with no family-facing
application route). This register does that sweep ONCE, province/nation-wide, so it never has to
be repeated per municipality. Local-chapter funds (a single city's Lions Club, a regional hospital
foundation, a municipal recreation fee-assistance program) stay OUT of this register and belong to
per-area onboarding instead.

## The inclusion test

A body earns a place here ONLY if:
1. There is an application route a **family** uses — grants that flow only to organisations are
   OUT (see Exclusions).
2. It serves **Ontario** (national or provincial reach). A single-city chapter is out of scope.
3. It's in-population: a person in Ontario aged 65 or under with a disability, plus their family
   caregiver.
4. The eligibility gate was read as **prose, not title** — several of the most-cited disability
   charities in Canada gate on a specific disability *type* (physical only, one diagnosis only)
   despite generic-sounding names, and several stop at age 18 exactly when families need them
   most (the "18+ cliff").

For each included funder: what it pays for, dollar cap, the eligibility gate verbatim, age limits,
income test, how a family applies, deadlines, a live URL, a verifiable contact, and dated evidence
it's operating now.

---

## Already carried in Layer 1 — do not re-add

These charity/funder rows already exist in `data/programs.csv` (jurisdiction `federal` /
`provincial_on`). Their eligibility gates are already captured there; this register does not
duplicate them.

| program_id | Name | Gate already recorded |
|---|---|---|
| `prog_easterseals_on_equipment` | Easter Seals Ontario Equipment Funding | Physical disability only, ages 0–18 |
| `prog_pc_childrens_charity` | President's Choice Children's Charity | Physical or developmental, ages 0–17, household income ≤$70k |
| `prog_jennifer_ashleigh` | Jennifer Ashleigh Children's Charity | Any disability/serious illness, ages 0–21, funder of last resort |
| `prog_variety_ontario` | Variety Ontario | Physical or developmental, ages 0–18, income-tested |
| `prog_shine_foundation` | Shine Foundation | Severe physical disability, ages 0–18, experience not cash |
| `prog_access2` | Access 2 Card | Any permanent disability, no age limit, functional (support-person) test |
| `prog_march_break_reimbursement` | Autism Ontario March Break Reimbursement Fund | Autism only, ages 0–17, random draw |

---

## Included funders — new to this project

| Funder | Program | Pays for | Cap | Diagnosis gate | Ages | Income test |
|---|---|---|---|---|---|---|
| Ontario Federation for Cerebral Palsy | Life Enriching Activity Fund (LEAF) | Activities, recreation, hobby supplies, travel | ~$300–500/yr (sources disagree — see gaps) | Cerebral palsy only | No published limit | None found |
| Ontario Federation for Cerebral Palsy | Assistive Devices Funding Program (ADFP) | Assistive devices/equipment | 25% of cost, max $2,000 / 2 yrs | Cerebral palsy only | No published limit | None found |
| Autism Ontario | One-to-One Summer Support Worker Reimbursement Fund | Support worker for a summer camp/program/outing | $600/child/yr | Autism spectrum disorder | 0 – 18th birthday | None (random draw, not income) |
| The War Amps | Child Amputee (CHAMP) Program | Artificial limbs | Amount by need | Congenital or acquired limb loss | Under 18 | None found |
| The War Amps | Adult Amputee Program | Artificial limbs | Amount by need | Limb loss | 18+ | None found |
| ALS Canada | Equipment Program | Loan equipment (mobility, bedroom, bathroom); rental cost-share for stairlifts | Loan: no cap. Stairlift: cost-share, income-linked via CRA NOA | ALS diagnosis | No published limit | Income-linked (NOA) for cost-share only, not loan |
| MS Canada | Quality of Life Program (Equipment Grants) | Mobility equipment, safety aids, assistive tech | $1,000/person/calendar yr | MS or "allied disease" | No published limit | Income considered |
| Muscular Dystrophy Canada | Equipment Program | Access, bathroom, bed, breathing, mobility equipment; repairs | ~$2,640/item (secondary source; unconfirmed on muscle.ca directly) | Any neuromuscular disorder (not MD-only) | No published limit | None found |
| A Child's Voice Foundation | Kids Life Line | Medical equipment/supplies, limited in-home nursing/therapy, medical travel, parking, uncovered meds/dental, specialized furniture | Not published | Any illness/disability; funder of last resort ("when all other resources have been exhausted") | Not published (branded "Kids" — likely capped, unconfirmed) | Not published |
| Lions Foundation of Canada Dog Guides | Multiple streams (Canine Vision, Hearing, Autism Assistance, Service, Seizure Response, Diabetes Alert, Facility Support) | Trained service dog, no cost to family | N/A (in-kind) | Varies by stream | 14+ (Vision/Service/Seizure/Diabetes), 16+ (Hearing), 3–12 (Autism Assistance) | None found |
| March of Dimes Canada | Tech for Impact Fund | Mobile devices, laptops, adaptive tech aids | Program-level $50,000 total pool (not a per-family cap found) | Any disability | Not published | Not published — **PAUSED, not accepting applications as of this research (2026-08)** |

### Operational detail blocks

**Ontario Federation for Cerebral Palsy (OFCP)** — overview: https://www.ofcp.ca/ · funding: https://www.ofcp.ca/funding · membership: https://www.ofcp.ca/membership
Contact: 1-877-244-9686 (Ontario) / 416-244-9686 · info@ofcp.ca · 26 Meteor Drive, Etobicoke ON M9W 1A4.
Membership: "Lifetime Membership" ($10 initial fee reported for group members; individual fee not
confirmed) is required to apply for LEAF/ADFP; open to "all people with cerebral palsy" resident in
Ontario. LEAF opens Feb 9 2026 for that cycle; ADFP opens Feb 23 2026 — both are annual intake
windows, not always-open. No age ceiling found in either program's published eligibility, which
means — unusually for this landscape — OFCP does NOT show the 18+ cliff.

**Autism Ontario — One-to-One Summer Support Worker Reimbursement Fund** — overview/apply:
https://www.autismontario.com/camp and https://www.autismontario.com/campapply · FAQ:
https://www.autismontario.com/CampFAQ. Reimburses up to $600/child (up to 18th birthday) for a
one-to-one worker accompanying the child to a July–August camp/program/outing. Random-draw
allocation among eligible applicants, same mechanic as the already-tracked March Break fund — this
is the sister program, same funder, different season. Applications open ~May each year (2026 cycle
opened May 2026, confirmed via Service Coordination Support and Autism Ontario's own posting).

**The War Amps — CHAMP + Adult Amputee Program** — overview: https://www.waramps.ca/ · CHAMP:
https://www.waramps.ca/ways-we-help/child-amputees/ · Adult: https://www.waramps.ca/ways-we-help/adult-amputees/
Contact: CHAMP 1-800-267-4023 / champ@waramps.ca · Adult 1-877-622-2472 / info@waramps.ca. National
charity, no Ontario-specific chapter needed — one national enrolment covers Ontario families. This
is the one clean example found of a charity that spans the whole 0–65 population without an 18+
cliff: CHAMP covers under-18 amputees, the Adult Amputee Program covers 18+, both feeding the same
organisation and the same "top up what provincial/private insurance doesn't cover" mechanic. Also
does individual-case advocacy on funding denials.

**ALS Canada — Equipment Program** — overview: https://als.ca/get-support/get-equipment/ ·
program PDF: https://als.ca/wp-content/uploads/2024/05/Equipment-program-overview-2025.pdf ·
contact: equipment@als.ca. Requires registration with ALS Canada (Ontario residents register
directly, no separate provincial chapter) and a treating OT/PT/RN to complete the request form —
this is a clinician-mediated application, not a pure self-serve family form, but the family/patient
initiates it. Loan equipment (wheelchairs, hospital beds, ceiling lifts, bathroom aids) has no
stated income test; the stairlift rental cost-share is income-linked via the client's CRA Notice of
Assessment. Delivery/pickup ($100–400) covered by ALS Canada. Evidence current: 2025-dated program
overview PDF live as of this research.

**MS Canada — Quality of Life Program** — overview: https://mscanada.ca/quality-of-life-equipment-program ·
instructions PDF: https://mscanada.ca/sites/default/files/documents/2023-04/Quality%20of%20Life%20Grant%20Instructions.pdf
Up to $1,000/person/calendar year toward mobility equipment, safety aids, and assistive technology.
Requires (1) confirmed MS or "allied disease" diagnosis from a health care professional, (2) a
health-care-professional needs assessment, and (3) income is considered (exact thresholds not
published — PHONE-FIRST for the cutoff). New/used equipment and cooling products need both the
online application and a Health Care Professional Assessment Form; repairs need only the Quality of
Life form.

**Muscular Dystrophy Canada — Equipment Program** — overview: https://muscle.ca/services-support/personal-support-program/equipment-program/
(blocks direct fetch — use `https://r.jina.ai/https://muscle.ca/...`) · contact: 1-800-567-2873 ext.
1201 (equipment team, Josée Bray) / registration@muscle.ca / application@muscle.ca. Must first
register as an MDC client (no cost/criteria found for registration itself). Covers the full range
of neuromuscular disorders, not just muscular dystrophy — this is broader than the org's name
implies. Equipment must cost ≥$200; requires two vendor quotes and a signed prescription;
**pre-approval required, MDC does not reimburse after purchase.** No stated age limit or income
test. The $2,640/item cap is sourced from a third-party mobility-equipment vendor's funding-guide
PDF (`hmemobility.com`), not confirmed on muscle.ca directly — treat as approximate.

**A Child's Voice Foundation — Kids Life Line** — overview: https://www.acvf.ca/kids-life-line ·
contact page: https://www.acvf.ca/contact · national office: 1225 The Queensway E, Unit 35,
Mississauga ON. Registered charity #887549285RR0001. Funder of last resort — "when all other
resources have been exhausted and there is nowhere else to turn." Pays for medical
equipment/supplies, limited in-home nursing/therapy, medical-appointment transport, parking,
uncovered medication/dental, specialized furniture. No published age limit, dollar cap, or formal
application process on the public site — this is a SHIP-THIN entry; a family would need to contact
the org directly to learn the actual intake mechanics.

**Lions Foundation of Canada Dog Guides** — overview: https://www.dogguides.com/ · get a dog guide:
https://www.dogguides.com/get-a-dog-guide/ · FAQ: https://dogguides.com/faq.html. In-kind benefit
(a trained service dog, no cost to the family) across 7 streams with different age floors: Canine
Vision, Service, Seizure Response, Diabetes Alert (14+), Hearing (16+), Autism Assistance (ages
3–12 only — this one DOES have an upper age cliff), Facility Support (professional agencies, not
individuals — that stream is out of scope here). As of this research, most individual-facing
streams show "applications only being accepted for Facility Support" — read this as a capacity
note dated to this research pass, not a permanent policy; do not write it into any row as a
closure.

**March of Dimes Canada — Tech for Impact Fund** — overview: https://www.marchofdimes.ca/en-ca/programs/atech/tfg ·
contact: Jamie Suderman, Program Manager, communityprograms@marchofdimes.ca. Financial assistance
for mobile devices, laptops, and adaptive technology aids for people with disabilities (any type
per the program description — broader than March of Dimes' historically physical-disability
framing). **As of this research, the program is explicitly paused and not accepting applications**;
March of Dimes' own materials describe an intended relaunch that has not yet been confirmed. Do not
route a family here until reopening is confirmed.

---

## The exclusion list

| Body / program | Reason excluded |
|---|---|
| Canadian Tire Jumpstart — Individual Child Grant | No disability hook — general income-based (LICO) sport registration/equipment fund for any child 4–18; low-income is fine per our rule only WITH a disability hook, and this program has none in its published eligibility |
| Canadian Tire Jumpstart — Community Development Grants (disability stream, ages 4–25) | Org-only — organizations apply for program funding, not families directly |
| KidSport Ontario | No disability hook (income-based sport-fee assistance for any child); equipment needs are merely *referred* to a partner agency, not funded directly by KidSport itself |
| Make-A-Wish Canada (merged with Children's Wish Foundation, Oct 2019) | Wrong population gate — requires a **life-threatening critical illness currently in the life-threatening stage**, ages 3–17; explicitly states autism, ADHD, speech/language delay, learning disabilities, and global developmental delay do NOT on their own meet criteria |
| Ontario Trillium Foundation | Org-only grants (municipalities, First Nations, nonprofits); no individual/family application path found in any stream, including the Family Innovations Stream (which funds organizations serving families, not families directly) |
| Rick Hansen Foundation (incl. RBC Barrier Buster Grants) | Org/municipality-only accessibility-retrofit grants; no individual-family stream found |
| Rotary Clubs (Ontario and national) | No unified provincial or national individual/family fund; funding exists only at the district/local-club level with no consistent province-wide application point — stays a per-area concern |
| CNIB White Cane Access Program | **Does not serve Ontario** — confirmed available only in BC, Manitoba, and the Atlantic region as of this research; Ontario residents are directed to the provincial ADP instead |
| Spinal Cord Injury Ontario | Navigation/service organization, not itself a funder — it helps families access the existing government ADP, which is already tracked (`prog_adp`); no independent family-facing fund of its own found |
| Down Syndrome Association of Ontario (provincial body) | The provincial umbrella org has no province-wide family fund; financial-assistance programs exist only at local chapters (Hamilton, Simcoe County, Halton, etc.) — those stay per-area |
| Holland Bloorview Family Support Fund | Institution-specific — restricted to families already receiving care at Holland Bloorview (a single Toronto hospital), not open province-wide. (Its published Funding & Financial Supports Guide was used as a LEAD source for this register, per instructions, not copied as a list.) |
| Autism Speaks Canada | Defunct — the organization ceased Canadian operations January 31, 2025; no successor picked up its funding role |
| March of Dimes Canada — historic "ADP" branding in search results | Not a separate charitable fund — March of Dimes is a **delivery partner** for the government Assistive Devices Program and the Home and Vehicle Modification Program (both already tracked, `prog_adp` and `prog_hvmp`); no distinct MoD-branded cash grant beyond Tech for Impact (included above, but paused) |

---

## WHAT I COULD NOT SETTLE

- **OFCP LEAF's actual annual cap** — one source (a general web search) says up to $500/yr; the
  org's own funding page (direct fetch) says up to $300/application. Did not resolve which is
  current; a future user should phone OFCP (1-877-244-9686) before quoting a figure.
- **OFCP membership cost and any age floor** — the $10 fee reference was for "group members," not
  confirmed for an individual/family applicant; no age floor was found published for Lifetime or
  Individual Membership, but this was not independently confirmed by phone.
- **A Child's Voice Foundation's actual age ceiling, dollar cap, and application mechanics** — the
  public Kids Life Line page names what it funds and its "last resort" gate but not the practical
  intake process, deadlines, or whether "Kids" implies an 18-and-under cliff. Needs a direct call.
- **Whether Lions Foundation Dog Guides' near-total application freeze (all streams but Facility
  Support) is a temporary capacity/waitlist state or a longer-term policy shift.** Recorded as
  dated fact only, not written into any confidence rating as a permanent closure.
- **March of Dimes Tech for Impact Fund's reopening timeline** — described elsewhere as expected
  "early 2025," which had already passed without a confirmed relaunch as of this research
  (2026-08). Genuinely unresolved whether it will return.
- **Muscular Dystrophy Canada's per-item cap** — the $2,640 figure comes from a third-party vendor
  PDF, not muscle.ca directly (which 403s on direct fetch); not independently confirmed.
- **Exact income-test thresholds** for MS Canada's Quality of Life Program and ALS Canada's
  stairlift cost-share — both say income is "considered" or CRA NOA is required, but neither
  publishes the cutoff formula.
- **A structural gap, not a specific fact**: no province-wide charitable top-up for Assistive
  Devices Program (ADP) co-pays was found for adults 18–65 with a physical disability that is
  neither cerebral palsy (OFCP) nor a neuromuscular disease (ALS/MS/MD Canada). Easter Seals
  Ontario and Variety Ontario both stop at 18; March of Dimes' own charitable stream (Tech for
  Impact) is paused. If this gap is real rather than a research miss, it's a genuine finding about
  the landscape, not just an unresolved fact — but confirming "genuinely does not exist" versus
  "exists but wasn't surfaced by search" was not possible within this pass.
