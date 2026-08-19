# PEEL — FINDER 10 — AXES 3, 4, 5 — HUNT RECORD

Run date 2026-08-19. Every web search carries "Ontario".
Written on tool call 3 and re-saved throughout. **LIVE — updated as the run proceeds.**

---

## ★★ VERDICT LINES — one per axis ★★

- **axis 3 (sexuality, relationships and abuse-prevention education for people with DD): IN PROGRESS**
- **axis 4 (local DTC / RDSP application help with a disability hook): IN PROGRESS**
- **axis 5 (food security with a disability hook): SWEPT — 5 evidence-complete new finds
  + 2 corrections + 1 bounded verified absence.**
  New: **Brampton Meals on Wheels** · **Central Registry – Food Support Programs** (the Mississauga-side
  centralised meal-delivery intake, gated on *"physical and financial limitations"*) · **Good Neighbour
  Project GTA – Supplies and Groceries Delivery** · **Sai Dham Food Bank** · **Seva Food Bank Malton
  grocery-delivery stream**. Corrections: **finder 09's "no Peel food program other than VON states a
  disability eligibility gate" is REFUTED four times over** (§C1), and **Langar Seva's carried
  eligibility, catchment and route are all wrong as recorded** (§C2). Absence: **no Peel food bank
  publishes a disability-specific stream beyond the five above** — method §M5.

---

## BROWSER-NEEDED (exact URL + exact question)

1. `https://snipeel.ca/` (any path) — **the host does not resolve or connect over `curl` from this
   run**: `https://snipeel.ca/bresults.asp?...` and `https://snipeel.ca/` both return **exit code 000,
   0 bytes** (connection failure, not a 403 and not a 404). Every other member of the CIOC family
   (`peelfamilyconnect.cioc.ca`) answered the identical query shape on the first try, so this is
   host-specific. **Exact question:** does `snipeel.ca` load in a real browser, and if so, do the
   record IDs the orchestrator cites (`CWL0724`, `CDR1679`, `MHL0083`, `CWL0214`, `MHL0059`) still
   resolve? *Non-blocking* — I reached the same records off-host on the healthlines, which is where
   the richer eligibility prose turned out to live (§C2).

*(further items appended as found)*

---

## ★ AXIS 5 — FOOD SECURITY WITH A DISABILITY HOOK

### The method finding that produced the finds: FOUR NODE NAMES NOBODY HAD DRIVEN

Finder 09 drove three food nodes — **10572 Food Banks**, **10978 Community Food Programs**,
**10719 Community Meals** — and concluded from 181 record slots that only VON states a disability gate.
**It drove the wrong three nodes.** I harvested the **complete 402-node taxonomy** of the healthline
tree (all 27 top-level topics, `listCategories.aspx?id=N`, both instances share ids) and keyword-filtered
the node NAMES. Four food nodes exist that 09 never opened, and **every single one of my new finds came
out of them**:

| node | name | CW records | MH records |
|---:|---|---:|---:|
| **10107** | **Meal Delivery Services** | **18** | **14** |
| **10901** | **Frozen Meals** | 6 | 6 |
| **10933** | **Shopping and Grocery Assistance** | **26** | **23** |
| 10172 | Dietitian Services | 23 | 17 |

**The lesson is finder 09's own lesson, repeated:** its axis-1 breakthrough came from a node literally
called *"Wandering"*. Axis 5's answer sits under *"Meal Delivery Services"* and *"Shopping and Grocery
Assistance"* — because **the disability hook in the food category is almost never on the food, it is on
the DELIVERY.** A food-bank node lists people who hand out groceries at a counter; the disability gate
lives on the node for people who bring it to your door. **Recommend the runbook record "Meal Delivery
Services" and "Shopping and Grocery Assistance" as standing food-axis node names for every area.**

### §M5 — METHOD FOR THE BOUNDED ABSENCE (critic §3.6b: ≥2 vocabularies + ≥1 off-host index)
- **Vocabularies queried (7, not 2):** *Food Banks* (10572) · *Community Food Programs* (10978) ·
  *Community Meals* (10719) · ***Meal Delivery Services* (10107)** · ***Frozen Meals* (10901)** ·
  ***Shopping and Grocery Assistance* (10933)** · *Dietitian Services* (10172/10062).
- **Off-host indexes:** **both healthlines** (`centralwesthealthline.ca` = Brampton/Caledon/Malton;
  `mississaugahaltonhealthline.ca` = Mississauga) — neither is a property of any food bank or of the
  Region. Plus `peelfamilyconnect.cioc.ca` keyword queries.
- **Control that proves the method finds a gate when one exists:** the same sweep recovered **five**
  records whose `Eligibility / Target Population` field names disability in its own words, plus the two
  already carried. The field is populated when it applies — an empty field is evidence, not silence.
- **What the absence therefore covers:** the ~**126 distinct food-bank / community-meal records** across
  both instances state either *"low income"*, *"anyone in need"*, *"people in need of food supplies"* or a
  postal-code gate, with **no disability-specific stream, no medical-diet stream and no delivery-for-
  clients-who-cannot-attend clause**. Named and checked: Knights Table (4 programs), Regeneration
  Outreach (+ Essential Care), Ste Louise Outreach (see §C1 — it is a partial exception), Heart Lake
  Community Food Cupboard, Seva Malton (see find 5 — partial exception), Salvation Army (5 Peel sites),
  Muslim Welfare Centre Mississauga (food bank + MOW — **seniors-only** on the MOW, so OUT), Food Banks
  Mississauga, CCS *The Exchange*, PCHS *Langar on Wheels* (**"Primarily South Asian older adults"** —
  seniors-framed, OUT), Sakeenah Canada, Giving Without Expectations. **Peel's food-bank layer proper is
  generic low-income = routing knowledge, exactly as the standing rule says.**

### §C1 — CORRECTION to finder 09: "no Peel food program other than VON states a disability eligibility gate" is REFUTED
09's claim is quoted in `09_axes_hunt.md` and rests on 4 food nodes × 2 instances. **Six Peel-serving
records state a disability gate in the `Eligibility / Target Population` field**, and 09 saw none of them
because five sit on nodes it did not open and the sixth (Sai Dham) sits on a node it did open but
triaged by name:
1. **Brampton Meals on Wheels** — *"Older adults, **handicapped persons** and convalescents"*.
2. **Good Neighbour Project GTA** — *"Seniors **and persons with disabilities**"*.
3. **Sai Dham Food Bank** — *"For low income families, seniors, older adults, **physically and mentally
   challenged**"* — **and this one was inside 09's own node 10572, listed under a name it triaged past.**
   This is the critic's §1.7 name-triage risk landing on an *exclusion*, measured.
4. **Central Registry – Food Support Programs** — *"Individuals with **physical** and financial
   limitations"*.
5. **Ste Louise Outreach Centre of Peel** — target population enumerates *"**Individuals with emotional
   and/or physical disabilities**"* among ten groups (partial — no stream; see disposition).
6. **Seva Food Bank Malton** — *"Grocery Delivery: **For homebound clients** within catchment areas"*
   (functional gate on a stream, not on the agency).
**What should change:** 09's axis-5 absence line must be narrowed to the food-bank layer as re-stated in
§M5. The axis verdict does not flip — Peel's food banks really are generic — but "only VON" was a
node-coverage artefact, not a fact about Peel.

### §C2 — CORRECTION to the carried Langar Seva record (`CDR1679`, orchestrator §24a): eligibility, catchment and route are all wrong as recorded
Source: `centralwesthealthline.ca/displayService.aspx?id=166572` — LOADED-OK. Three defects, all
row-breaking, in a record the sweep already proposed to carry:
- **Eligibility.** Carried as *"cannot cook due to complex medical issues"*. **The healthline states a
  four-part conjunctive test, verbatim:** *"Services are available to all individuals who are: • unable to
  cook due to a serious health issue **and** • are living at home, **and** • have no support from family,
  **and** • are able to direct their own dietary needs"*. ⚠ **"Able to direct their own dietary needs" is
  the same measured trap clause as Peel Cheshire Homes' "must clearly direct own services"** — it excludes
  anyone who needs substitute decision-making, which is a large part of the DD population. A row that
  omits it is wrong in the way this project has now measured three times.
- **Catchment.** Carried as *"Durham, Peel, Toronto, York and parts of Halton"*. **The healthline names
  municipalities and Durham is not among them:** *"Brampton, Mississauga, Oakville, North York, Toronto,
  Etobicoke, Scarborough, Woodbridge, Markham, Union Ville"*. Peel coverage is Brampton + Mississauga —
  **Caledon is NOT served.**
- **Route.** Carried as *"Registration by phone or Google Form"*. **The healthline states a
  professional-referral gate:** *"A referral from a **registered health practitioner is required**; our
  staff will also conduct a final assessment"*. A family cannot self-refer. That single sentence changes
  the answer we would give.
- Also: the conjunctive *"and"* test resolves the orchestrator's own scope doubt. *"Serious health issue"*
  **plus** *"unable to cook"* **plus** *"no family support"* is a functional-impairment gate, not chronic
  illness alone → **the NEEDS-VERIFICATION hedge can be lifted to SHIP** on the strength of this prose.

### §C3 — minor: Caledon Meals on Wheels hot-meal fee
Carried as **$8**; `centralwesthealthline.ca/displayService.aspx?id=111935` states **"Hot Meal $8.80"**.
Frozen $5–$8 confirmed. Everything else in the carried record (minced form, special diets, self-referral,
Caledon + Orangeville) verified verbatim.

---

*(axes 3 and 4 sections, sources-and-queries ledger, sub-agent declaration, tool count and the
out-of-search line are appended below as the run proceeds)*

## SOURCES AND QUERIES
(appended at end of run)

## SUB-AGENTS
(appended at end of run)

## TOOL-CALL COUNT
(appended at end of run)

## I ran out of search
(appended at end of run)
