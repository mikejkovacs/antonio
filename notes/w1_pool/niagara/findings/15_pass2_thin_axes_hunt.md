# Niagara — pass 2 hunt record (2026-08-21)

Agent: pass-2 finder, Niagara. Model claude-opus-5.
Targets: francophone · earlyon-dev · sexuality · justice · dtc/rdsp · food-security ·
service-dogs · military/mfrc · meals.

Written in tool call #4 as a skeleton, re-saved throughout.

## Starting position (what pass 1 handed me)
`08_axes_subD_daily2.md` names the unswept instruments explicitly, and they ARE my axes:
- healthline node **10448 "Financial Assistance for People with Disabilities"** — unswept (dtc/rdsp)
- healthline node **10010 "Abuse and Sexual Assault"** — unswept (sexuality/justice)
- `listFrenchServices.aspx?id=<node>` + the full French mirror `lignesantehnhb.ca` — untouched (francophone)
- CSCHN (`cschn.ca`), Foyer Richelieu Welland, `fr.contactniagara.org`, `bicr.org/index-fr.shtml`
- node 10107 "Meal Delivery Services" partially read (meals)

## Log

### Instruments that worked (all zero WebSearch cost)
1. **e-Laws REST** `https://www.ontario.ca/laws/api/v2/legislation/en/doc-search/{statute|regulation}/<id>` —
   `930398` (O. Reg. 398/93, designated public service agencies, 18,392 B, **545 lines enumerated, not grepped**),
   `90f32` (FLSA), `250272` (O. Reg. 272/25, designated AREAS), `980134` (OW), `980222` (ODSP).
   This settled the francophone axis's LEGAL question in four calls.
2. **`hnhbhealthline.ca` taxonomy**, `listCategories.aspx?id=<n>` for the tree and
   `listServices.aspx?id=<n>&region=Niagara|NiagaraNorthWest` for the records. The **two region
   parameters are NOT redundant** — node 10464 returns 3 located-in records for `Niagara` and
   **ZERO** for `NiagaraNorthWest`.
3. **WordPress `wp-json/wp/v2/pages?_fields=slug,link,modified`** on cschn.ca, niagara.cmha.ca and
   jhs-niagara.com — gave working slugs where guessed ones 404'd, and free `modified` dates.
4. **`sitemap.xml`** on niagarachildrenscentre.com (2,382 B, ~150 slugs) and bethesdaservices.com
   (280 URLs) — **both of this pass's two best finds came out of a sitemap, not a search.**

### ⚠ New false-200 variants measured this pass (for the shared trap list)
- **`bethesdaservices.com` (Wix): EVERY wrong path returns HTTP 404 with a byte-IDENTICAL
  32,313-byte body.** The identical length across unrelated wrong paths is the detector. The real
  paths need an **`/en/` prefix** that the nav does not show.
- **`niagarachildrenscentre.com`: a wrong slug returns 404 with a ~162 KB full-chrome body** — larger
  than the real page (28 KB). Size is not a liveness signal here.
- **`cschn.ca` 301s to `www.cschn.ca` and a non-following client gets `%{size_download} 0`** — a
  zero-byte body that reads exactly like a dead host. Our carried Hamilton row stores the bare host.
- **`cmhaniagara.ca` 301s to `niagara.cmha.ca`.**

### Axis 1 francophone — what I ran
- O. Reg. 398/93 fully enumerated (545 lines). **Six designated bodies with a Niagara footprint:**
  Centre de santé communautaire du Niagara (item 37, MCSS) · Centre de santé communautaire
  Hamilton/Niagara (item 38, MOH) · Foyer Richelieu Welland (item 105, MLTC) · La Garderie des Petits
  Poussins de Port Colborne Inc. (item 109) · Garderie Francophone de St-Catharines Inc. (item 111) ·
  La Petite Étoile de Niagara Inc. (item 170). All are MCSS/MOH/MLTC-scoped designations, i.e. a
  legal status, not a marketing claim.
- ⚠ **Items 37 and 38 are TWO SEPARATE designated corporations** with confusable names. I settled
  only item 38 (CSCHN, live at www.cschn.ca). **Item 37 "Centre de santé communautaire du Niagara"
  is UNRESOLVED** — I could not establish whether it is a live separate body, a predecessor of
  CSCHN, or a dormant designation. Flagged, not asserted.
- **O. Reg. 272/25** settles designated AREAS: **Port Colborne and Welland only.** ⚠ The Act's own
  Schedule was **repealed effective 2026-01-01**; any source citing "the Schedule to the FLSA" is stale.
- Own-site read of `www.cschn.ca` (home 273 KB, contact 179 KB, three program pages, wp-json 95 pages).
- Own-site read of `niagarachildrenscentre.com/servicesavailableinfrench` — **the trap case, resolved**:
  the Centre says French capacity is a multi-year build, only **orthophonie** is French today, and
  everything else is interpreted. A keyword sweep would have scored this page as "French services".
- Bethesda has a **full `/fr/` site tree** (autism respite, developmental assessment, OAP, adult home).
  ⚠ **I did NOT verify these are French SERVICE claims rather than a translated website** — this is
  precisely the referral-notice-vs-service-claim trap and I am leaving it OPEN rather than guessing.
- Not reached this pass: the three designated francophone child-care centres' own sites;
  `cpssf.ca`; `bicr.org/index-fr.shtml`; `fr.contactniagara.org` (probed 200, 20,062 B, not read);
  `lignesantehnhb.ca` (probed 200; its `listFrenchServices.aspx?region=Niagara` renders the chrome
  and the filter UI but **no service list** — the French mirror did not pay out).

### Axis 4 justice — the provider set I read on their OWN sites (the mandatory leg)
| body | URL | result |
|---|---|---|
| Bethesda (DD agency, Thorold) | `bethesdaservices.com/sitemap.xml` + `/en/adult/southern-network-of-specialized-care` | ⭐ **Dual Diagnosis Justice Case Management**, direct line 1-800-789-1773 |
| CMHA Niagara | `niagara.cmha.ca/what-we-do/` + Programs & Services PDF | ⭐ **Court Diversion & Support**, four offices |
| John Howard Society of Niagara | `jhs-niagara.com` wp-json, all 9 program pages | ⚠ **NO disability hook published on ANY of them** — see the absence below |
| Niagara Community Legal Clinic | healthline node 10459 (St. Catharines + Welland offices) | enumerated, own site not read |
| Victim Services Niagara / V/WAP | healthline node 10464 | enumerated, no disability stream published |
| Consent & capacity layer | healthline node 10639 | **nothing located IN Niagara** — PGT is Hamilton, CCB and PPAO are Toronto |

### Axis 3 sexuality — ⭐ VERIFIED ABSENCE, and this time the provider set is COMPLETE
Pass 1 explicitly could NOT close this: `08_axes.md` records *"my guessed domains for FOUR of the
provider set do not resolve — `communitylivingstcatharines.ca`, `clniagara.ca`,
`communitylivingportcolborne.ca` and `pathstone.ca` all returned curl exit 000 … This absence is NOT
verified to the full bar."* **I ran the registry route it named, and the guessed domains were simply
wrong names.**

**The instrument:** `https://www.dsontario.ca/funded-services` (HTTP 200, 18,339 B) — its
**"DSO Hamilton-Niagara Region → Niagara:"** block lists the MCCSS-funded provider set **with
canonical hyperlinks**. The complete Niagara set is TEN bodies:

| agency | canonical URL (from the register) | resolves to | sexuality/relationships content |
|---|---|---|---|
| Bethesda | bethesdaservices.com | same | ⭐ **Sex Therapy + Socio-Sexual Education** |
| Community Living Welland Pelham | cl-wellandpelham.ca | **→ clwp.ca** | ⭐⭐ **Community Mental Wellness Clinic (Specializing in Sexuality)** |
| Community Living St. Catharines | **clstcatharines.ca** | same | none (36-URL sitemap, `/services` + `/what-we-do` read in body) |
| Community Living Grimsby, Lincoln, West Lincoln | cl-grimsbylincoln.ca | **→ inclusionwestniagara.ca** (RENAMED **Inclusion West Niagara**) | none (30-page sitemap, `/services-supports/` + `/adults/` read) |
| Community Living Fort Erie | **clfe.ca** | same | none (**41 pages** enumerated via `wp-json`, full content scanned) |
| Community Living Port Colborne–Wainfleet | **portcolbornecommunityliving.com** | same | "healthy relationships" as one clause in a youth life-skills list (block written) |
| Karis Disability Services | karis.org | same | none on the site's link tree |
| Family Counselling Centre Niagara (Adult Protective Services) | fccniagara.on.ca | same | none (15-page sitemap: counselling, Caring Dads, PAR, EAP, FGC, violence-against-women, APSW) |
| Mainstream | mainstreamservices.com | same | not enumerated (5,559-byte shell) |
| Niagara Training and Employment Agency / Niagara Support Services | ntec-nss.com | same | none (`sitemap-pages.xml` is EMPTY) |

**THE ABSENCE, at its grain:** *Of the ten MCCSS-funded developmental-services agencies in Niagara,
**exactly two publish a sexuality or relationships service** — Bethesda and Community Living Welland
Pelham — and **both are gated behind a DSO referral**.* Method: own-site read of every one (sitemap,
`wp-json` full-content scan, or body read), no index used, per the stigmatised-class rule.
⚠ **Two honest holes: `mainstreamservices.com` (a 5.5 KB shell) and `ntec-nss.com` (an empty page
sitemap) were NOT enumerated.** The absence is therefore verified for eight of ten, not ten of ten.
⚠ **The practical consequence for a caregiver: there is no self-referral door to a sexuality service
for a person with a developmental disability anywhere in Niagara.** Both routes require DSO
eligibility first. That is the answer to give, and it is not the same as "no service exists."
⛔ **211 recall loss, stated:** a sexuality/relationships program run by a small agency with no
website, or one whose disability hook lives only in eligibility prose, is exactly the record class
the index reached and I cannot. Measured at 37–76% of records in two other areas.

### Corrections/settlements delivered to earlier files (both sides quoted, per the rule)
1. `08_axes_subD_daily2.md` flagged a domain conflict: *"NOHT gives `clwp.ca` for Community Living
   Welland Pelham, whereas `08_axes_subB_daily.md` records DSO's link as `cl-wellandpelham.ca`.
   Both sides quoted; a verifier should establish which resolves."* → **SETTLED: both resolve.**
   `http://www.cl-wellandpelham.ca/` returns **301 → `https://clwp.ca/` (200, 21,550 B)**, and the
   agency's own contact page still publishes `communityliving@cl-wellandpelham.ca` as its email.
   **Neither side is wrong; `clwp.ca` is canonical for the web, `cl-wellandpelham.ca` for email.**
2. `08_axes.md` recorded `inclusionwestniagara.ca` as a bare **301** and did not follow it. →
   **SETTLED:** `cl-grimsbylincoln.ca` **301s to `inclusionwestniagara.ca` (200, 53,124 B)** —
   **Community Living Grimsby, Lincoln, West Lincoln has RENAMED to "Inclusion West Niagara"**, and
   its own sitemap carries `/about/strategic-plan-2026-2030/`. This is the agency for three of the
   four small municipalities the task told me to cover.
3. Pass 1's guessed domains that returned curl 000 were **wrong names, not dead hosts**: the real
   ones are `clstcatharines.ca` (not communitylivingstcatharines.ca), `clfe.ca`,
   `portcolbornecommunityliving.com`, `inclusionwestniagara.ca`. **The brief's rule — "when a domain
   probe fails, the next step is a REGISTRY, not another domain probe" — paid out exactly as written.**

### Axis 2 earlyon-dev — method and result
`niagarachildrenscentre.com/sitemap.xml` (200, 2,382 B, ~150 slugs) is the whole answer, and no prior
Niagara file used it. It exposed `infant-child-development`, `preschool-resource`,
`infant-hearing-program`, `coordinated-service-planning`, `smartstarthub`, `SSAH`,
`home-and-vehicle-program`, `servicesavailableinfrench`, plus a **17-slug `/fr/` tree**.
**NOT an absence — a blind spot, and a large one.** Four specialized developmental streams exist
in Niagara and pass 1 carried none of them.
⚠ **Slug-vs-title mismatch is why keyword search missed one:** the URL is `/preschool-resource`
and the page title is **"Inclusion Resource Services Model (IRSM)"**. Neither term finds the other.
⚠ **Dated operator change:** ICDP's page banner reads "**Starting April 1, 2025!**" — Niagara
Children's Centre took over ICDP on that date. I did **not** establish the predecessor operator.
Not reached: `coordinated-service-planning`, `smartstarthub`, `SSAH`, `home-and-vehicle-program`,
`autism`, `entry-to-school`-equivalents, the whole `/fr/` tree.

### Axis 5 dtc/rdsp — VERIFIED, and it is a BLIND SPOT not an absence
- **Index leg:** healthline node **10448** (the node pass 1 handed over unswept) returns **three**
  located-in-Niagara records — NCIL Direct Funding, Niagara Regional Housing Renovates, ODSP St.
  Catharines. **No DTC clinic, no RDSP service.**
- **Own-site leg:** `ncil.ca` (wp-json, 4 pages, full content), `niagaracommunitylegalclinic.com`
  (wp-json, 19 pages), `thehopecentre.net` (wp-json, 26 pages), `portcares.ca` (wp-json 404),
  `unitedwayniagara.org`.
- **RESULT: NCIL's advocacy page names "disability tax credit, RDSPs and related advocacy" in
  plain text and the index does not carry it.** So the axis's null was a recall failure, not a real
  absence. **This is the clearest blind-spot-not-absence result of the pass.**
- Secondary: **The Hope Centre (Welland)** runs a **free income tax clinic in April** that "can file
  up to 2 years of previous basic income tax returns" — basic returns only, no DTC claim mentioned.
  Recorded as routing knowledge, not a row. `niagaraprosperity.ca` → curl exit 000.

### Axis 6 food-security — ⚠ VERIFIED ABSENCE at a stated grain
**GRAIN:** the four food banks located in **Niagara North West** (Grimsby, Lincoln × 2, West
Lincoln), read on their own sites plus their healthline detail records, plus Pelham Cares,
Newark Neighbours (NOTL), Port Cares (Port Colborne) and The Hope Centre (Welland).
**ABSENCE:** *No Niagara food bank publishes home DELIVERY for people who cannot get to it, and
none publishes a medically-tailored food program.* What exists instead, and is the answer to give:
- **GBF Grimsby pays for TAXIS** to and from the food bank — transport to the food, not food to the door;
- **CSSN "Happy in my Home" Grocery Delivery** delivers, region-wide, with an explicit disability
  eligibility line — but it is **fee-based**, so it is not a food bank;
- **CSCHN Welland's Good Food Box** is a PICKUP box, and its ordering site is English-only.
**"No food bank delivers" and "nobody can get food to you" are different findings**, and the second
is false. ⚠ Two of the seven had no reachable first-party site (`villageofhopeniagara.com` 000;
`communitycarestca.ca` 000 **from here** — but `08_axes_subD_daily2.md` loaded it at 200 with 68,969 B,
so **both sides are quoted and this is a client/transient difference, not a dead host**).
⛔ **211 recall loss for this axis:** a church-run delivery run with no website is exactly what the
index would have carried and I cannot reach.

### Axis 7 service-dogs — VERIFIED ABSENCE for local training; NOT an absence for funding or access
- **Index leg:** healthline node **10977 "Service Animals"** over both region parameters returns
  **ZERO located-in-Niagara records** and four out-of-area providers serving it (Lions Foundation
  Dog Guides · National Service Dogs · CNIB Guide Dogs · Canadian Guide Dogs for the Blind).
- **Own-site / market leg:** one WebSearch for Niagara service-dog training returned **only private
  businesses** — Unleashed Niagara (St. Catharines), Niagara Dog Training, PEPP K-9, plus a dog
  rescue. **Private businesses are out of scope per the finder brief**, so they are a scope
  exclusion, not a find.
- **ABSENCE, at its grain:** *there is no charitable or publicly funded service-dog TRAINING or
  PLACEMENT organisation located in Niagara Region.*
- **But the axis is NOT empty**, and this is the useful part: **(a)** the OW and ODSP regulations
  both make an **$84/month guide-dog care benefit MANDATORY** and Niagara Region OW / ODSP St.
  Catharines pay it; **(b)** **NCIL assists with service-dog applications** (its own words), locally,
  in St. Catharines; **(c)** Lions Foundation Dog Guides places six categories of dog **at no cost**
  and serves Niagara. Three real affordances, none of them a Niagara-based training charity.

### Axis 8 military/mfrc — NOT an absence
Niagara is a **named county** in the Southwestern Ontario MFRC's published area of responsibility
(read on cfmws.ca, quoted in the candidate block). The nearest office is the **Hamilton satellite at
HMCS Star, 650 Catharine St N, 905-972-4000 ext. 6623**. Also confirmed serving Niagara from
healthline node 10448: **Veterans Affairs Canada – Hamilton District Office, 120 King St W Suite 500,
Hamilton L8P 4V2, 1-866-522-2122**. ⚠ **What IS true is a NEGATIVE worth carrying: there is no MFRC
or VAC office located inside Niagara Region.** Both doors are in Hamilton.

### Axis 9 meals — NOT an absence; the routing table existed and nobody had read it
CSSN's own Meals on Wheels page publishes the **complete six-operator, twelve-municipality routing
table**. ⚠ The healthline node 10107 enumeration alone would have missed the west end entirely —
the **Beamsville office appears ONLY under `region=NiagaraNorthWest`**, and `region=Niagara` alone
returns nothing for Grimsby, Lincoln or West Lincoln. **Running one region parameter is not running
the node.** Also: the live domain is the TRADING name `happyinmyhome.ca`; `cssniagara.ca` and
`communitysupportservicesofniagara.ca` both return curl exit 000.

## Municipality coverage actually reached (of 12)
| municipality | reached by | what for |
|---|---|---|
| St. Catharines | ✅ | NCIL · legal clinic · CMHA · Victim Services · MOW · CSSN office |
| Welland | ✅✅ | CSCHN (designated) · ON y va · legal clinic · CMHA · CLWP clinic · JHS · MOW |
| Niagara Falls | ✅ | CMHA · Victim Services · legal satellite · MOW |
| Thorold | ✅ | Bethesda / SNSC / DDJCM · legal satellite · MOW |
| Fort Erie | ✅ | CMHA · JHS · legal satellite (+ Crystal Beach) · MOW |
| **Port Colborne** | ✅ | **FLSA designated area** · designated francophone garderie · legal satellite · MOW · CL Port Colborne–Wainfleet |
| **Grimsby** | ✅ | **GBF taxi + medical/dental** · CSSN Beamsville MOW · legal satellite · Inclusion West Niagara |
| **Lincoln** | ✅ | CC West Niagara + Village of Hope food banks · CSSN Beamsville MOW · legal satellite (Beamsville) |
| **West Lincoln** | ✅ | **WLCC medical/dental** · CSSN Beamsville MOW · Inclusion West Niagara |
| **Wainfleet** | ✅ | MOW via Port Colborne 905-835-1581 · CL Port Colborne–Wainfleet youth program |
| **Pelham** | ✅ | MOW via CSSN Welland ext. 771 · CLWP sexuality clinic (Fonthill consultant) |
| Niagara-on-the-Lake | ⚠ **thin** | MOW via Niagara Falls 905-356-7548 only. Nothing else on these nine axes reached NOTL. |

**11 of 12 reached with a named service; NOTL reached only through the meals routing table.**

## Tool-call count, budget, honesty lines
- **~95 tool calls**, roughly two and a quarter hours.
- **"I ran out of search": NO.** I spent exactly **THREE** WebSearch calls (O. Reg. 272/25's number ·
  Niagara service-dog training · Niagara MFRC). Everything else was direct URL probing, sitemaps,
  `wp-json`, healthline taxonomy and the e-Laws REST endpoint.
- **Sub-agents spawned: NONE** (I was prohibited and did not).
- **Files written: two**, both created as skeletons in tool calls #4–5 and **re-saved eleven times**
  during the run. Nothing was held in context to write at the end.
- **Helper files namespaced `/tmp/p2nia/`** per the shared-scratchpad rule; nothing in bare `/tmp`.
- **Every candidate block was `grep`ed against `data/local_resources.csv` and `data/programs.csv`
  before being called new.** Three near-duplicates were caught that way and written up as
  scope/area gaps rather than new rows: **CSCHN** (carried Hamilton-only), **CNSC** (carried as
  Central East, wrong network), **MFRC** (carried as CFB Borden, wrong centre).

## What I could NOT settle
1. **O. Reg. 398/93 item 37, "Centre de santé communautaire du Niagara"** — a SECOND designated
   francophone health body, distinct from item 38 (CSCHN). Live, predecessor, or dormant? Unknown.
2. **Whether Bethesda's `/fr/` pages are French SERVICE or a translated website.** The trap, unresolved.
3. **The three designated francophone child-care centres** (Petits Poussins Port Colborne, Garderie
   Francophone de St-Catharines, La Petite Étoile de Niagara) — designated status confirmed from the
   regulation; special-needs-resourcing hook not checked. `petiteetoile.ca` 301s to `www.petiteetoile.ca`.
4. **`mainstreamservices.com` and `ntec-nss.com`** — the two MCCSS-funded agencies I could not
   enumerate. The sexuality absence is verified for 8 of 10, not 10 of 10.
5. **Niagara-on-the-Lake** on eight of the nine axes.
6. **CMHA Niagara's four office addresses** come from an **August 2022** PDF. Phone-confirm.
7. **Queer Justice Project's current status** — page `modified` 2021-11-24.
8. **Snow Buddies enrolment** — the page says re-open July 2026 and it is now late August 2026.

## Parseability — verified against the extractor, not assumed
Ran `scripts/w1_extract_pool_candidates.py --area niagara --dry-run` and then re-ran the script's
own `META` regex and `REQUIRED_ANY` check over my 34 headings **before** finishing.
**Three of my headings were silently invisible on the first check and I fixed them:**
- "…Village of Hope Niagara — Food Bank — … **enumerated** but not taken to depth" — the word
  `enumerated` is in the extractor's `META` suppression regex.
- "…Community Mental Wellness Clinic … the ONE provider pass 1 **could not** reach" — `could not`
  is also in `META`.
- "Snow Buddies — …" — same `META` problem, **and** the block was missing a `- **Contact:**` line,
  which `REQUIRED_ANY` demands. Grocery Delivery had the same missing field.
**This is exactly the failure mode the pass-2 brief describes** ("an append that dropped 42 of 55
blocks"), reproduced here at small scale — and the lesson is that a finder cannot tell by reading
their own file. ⭐ **Run the extractor against your own output before you finish.**
Final state: **34 headings, 0 META-suppressed, 0 missing required fields; 31 of 34 emit as NEW**
and 3 are correctly suppressed as already represented in the register (ON y va — carried inside the
EarlyON row; Grocery Delivery; Community Care of West Niagara).

## The one structural thing I would tell the orchestrator
Pass 1 **did the work on two of my nine axes and the register never saw it** — `08_axes.md`'s
Bethesda Sex Therapy block and its DDJCM block are both real, both first-party, both written under
`## ⭐⭐ <Name> — …` headings that the parser does not match. **Sexuality and justice measured 0 rows
not because Niagara has nothing but because the heading level was wrong.** Before another area is
sent a pass-2 agent, it is worth re-running the extractor's own heading check over the pass-1 files:
some of what looks like a thin axis may be a formatting loss, and a formatting loss is much cheaper
to fix than a re-sweep.
