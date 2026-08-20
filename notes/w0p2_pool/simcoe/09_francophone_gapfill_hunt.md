# FINDER 09 — HUNT RECORD — francophone gap-fill, County of Simcoe

**ran out of search: no** (final count at bottom)

## TARGET (2) — THE FLSA DESIGNATED-PROVIDER LIST — **VERDICT: OBTAINED** ✅

**The list is not a webpage — it is a REGULATION.** `ontario.ca/page/government-services-french`
carries a link labelled *"Read the list"* pointing at **O. Reg. 398/93 — DESIGNATION OF PUBLIC
SERVICE AGENCIES**, made under the French Language Services Act. That is the authoritative,
legally-binding register of designated agencies; there is no separate prose list.

- `https://www.ontario.ca/page/designated-agencies-under-french-language-services-act` — **404** (guessed path)
- `https://www.ontario.ca/page/government-services-french` — **LOADED-OK**, carries the "Read the list" link
- `https://www.ontario.ca/laws/regulation/930398` — **JS-only shell** via curl (e-Laws is a React SPA;
  the raw HTML yields 415 chars of "e-Laws needs JavaScript")
- `https://r.jina.ai/https://www.ontario.ca/laws/regulation/930398` — **LOADED-OK, 64,914 bytes of real
  regulation text.** This is the method that worked. Saved to scratchpad as `reg398_jina.txt`.

**Currency evidence (a dated administrative fact, per the sixth test):** the consolidation's amendment
chain ends **O. Reg. 332/25** and **O. Reg. 181/25** — amended in 2025, i.e. the register is live and
maintained.

### Simcoe-relevant entries in the register — **SIX**

**⚠ I got this wrong on the first pass and am recording the error, because the method matters.** My first
grep was by place name (`simcoe|penetang|midland|barrie|orillia|collingwood|wasaga|innisfil|bradford|
alliston|tiny|huronie|georgian bay|waypoint|muskoka`) and returned three entries, which I wrote down as
"exactly three". **That grep misses any agency whose legal name contains no place name — including the
single most important find on this axis.** I then enumerated all **339 entries** and read them. Correct
method: **enumerate the register, then read it; never grep it by geography.**

**Locally-named, Simcoe-based (the three the place-name grep found):**

| ¶ | Entity | Designation scope, verbatim |
|---|---|---|
| 29 | **Centre d'activités françaises de Penetanguishene** | *"in respect of the programs carried out on behalf of the Ministry of Community and Social Services"* |
| 82 | **Colibri – Centre des femmes francophones du comté de Simcoe** | *"in respect of the programs carried out on behalf of the Ministry of Children, Community and Social Services"* |
| 118.0.1 | **Georgian Bay General Hospital**, also known as **Hôpital général de la baie Georgienne** | *"but only in respect of the **ambulatory care program** and the finance, human resources and telecommunications services carried out on behalf of the Ministry of Health"* |

**Missed by the place-name grep, recovered by enumeration — and two of the three are squarely in-population:**

| ¶ | Entity | Designation scope, verbatim |
|---|---|---|
| 35.0.2 | **Centre de santé communautaire Chigamik Community Health Centre** (Midland) | *"in respect of the following programs carried out on behalf of the Ministry of Health: i. Primary Care Services. ii. Community Outreach, **French Language System Navigation**, Mental Health and Addictions Counselling, Physiotherapy and Nutrition Services. iii. Administration and Management."* |
| 16 | **Autism Society Ontario** (province-wide → reaches Simcoe) | *"in respect of the **Ontario Autism Service Navigation Program** carried out on behalf of the Ministry of Children, Community and Social Services"* |
| 158 | **Ontario Health atHome** (province-wide → reaches Simcoe) | *"**Ontario Health atHome.**"* — **a bare entry with NO qualifier**, unlike ¶118.0.1 and ¶35.0.2, which are both narrowed. The whole organisation is designated. |

### ⚠ TWO FINDINGS THE REGISTER SETTLES THAT PROSE COULD NOT

**(i) ¶29 IS LA CLÉ.** "Centre d'activités françaises de Penetanguishene" is **La Clé d'la Baie's own
legacy legal name.** La Clé's own 50th-anniversary article: the CAF was founded 7 January 1974 at 9 rue
Simcoe, Penetanguishene, and in the mid-1990s merged with ACFO-Huronie and Radio-Huronie to become
**La Clé d'la Baie**. So **La Clé is an FLSA-designated agency for its MCSS/MCCSS programs** — the
designation simply still sits under the old name in the regulation. This is a hard, statutory
corroboration of the La Clé records finder 07 built from the agency's own site, and it is the answer
to "is anything in Penetanguishene designated."
Source: `https://lacle.ca/2024/04/04/caf-50-ans-plus-tard-toujours-unique-le-gout-de-vivre/`

**(ii) WAYPOINT IS *NOT* IN THE REGISTER.** Grep for `waypoint|mental health centre|centre de santé
mentale` over the full 64 KB returns **zero hits.** Finder 07 already flagged that it could not
corroborate Waypoint's French-language designation from Waypoint's own site. **The statutory register
does not corroborate it either.** Waypoint may hold *identified* status (an administrative step toward
designation, not made by regulation) — but **"designated" is not supportable on this evidence and
should not be asserted.** Georgian Bay General Hospital, 15 minutes away in Midland, IS designated —
and only partially, for ambulatory care.

### ⚠ CORRECTION TO FINDER 07's ITEM 4 — `entite4.ca` IS DEAD
Finder 07 recorded Entité 4 as the source to go to, "medium confidence — I did not load entite4.ca
itself." I loaded it. **It is a parked hosting default page.**
- `https://entite4.ca/` / `https://www.entite4.ca/` — **TLS cert mismatch**; the cert's altnames are a
  shared reseller's (`costaleclercdesign.com`, `thamedia.ca`, `world-awaken.com`…), not entite4.ca.
- `http://entite4.ca/` — **200, but the body is the Parallels H-Sphere default server page**
  ("This is the default H-Sphere server page"), 4,054 bytes. DNS A record 198.144.150.45 for both apex
  and www. **This is a dead domain, not a blocked fetch** — the method distinction matters and I
  applied it.
- The successor is **Le Réseau franco-santé du Sud de l'Ontario** (`francosantesud.ca`), which carries a
  region page titled *"Central, Centre-East, North Simcoe Muskoka Region"* — i.e. Entité 4's territory
  has been folded into the southern-Ontario network. `info@entite4.ca` should not be published to a
  family as a live contact without a check.

---

## TARGET (1) — THE FRENCH-LANGUAGE SEARCH PASS — **RUN. Every query below, including the empty ones.**

**14 WebSearch calls, all but two in French syntax, "Ontario" appended to every one.**

| # | Query (verbatim) | Yield |
|---|---|---|
| 1 | `organismes désignés Loi sur les services en français Ontario liste` | **PRODUCTIVE** — established there IS an authoritative list and that ~200–250 agencies are on it; pointed at ontario.ca. Also surfaced rssfe.on.ca (the *Eastern* Ontario network — wrong region, correctly discarded). |
| 2 | `ontario.ca designated agencies French Language Services Act list Simcoe` *(English)* | **PRODUCTIVE** — gave `ontario.ca/page/government-services-french` as the entry point. Also the first mention of **Simcoe Muskoka Family Connexions** claiming FLS compliance (see negatives below). |
| 3 | `entité de planification services de santé en français Simcoe Nord Muskoka` | **PRODUCTIVE** — identified the entity empirically as the brief required. Entité 4, Estelle Duchon, 14845 Yonge St #310 Aurora, (905) 726-8882 — **and** the successor network **Le Réseau franco-santé du Sud de l'Ontario**, whose region page is titled *"Central, Centre-East, North Simcoe Muskoka Region"*. |
| 4 | `Colibri Centre des femmes francophones du comté de Simcoe` | **PRODUCTIVE** — resolved register ¶82 to a real Barrie agency with a live site. |
| 5 | `"Centre d'activités françaises" Penetanguishene organisme` | ★ **THE KEY QUERY** — resolved register ¶29 to **La Clé's own legacy legal name**. Without this the entry reads as an unknown fourth organisation. |
| 6 | `services en français personnes handicapées comté de Simcoe Ontario` | ★ **THE HIGHEST-YIELD QUERY** — surfaced **CSC CHIGAMIK CHC's French-language system navigator** (which no English sweep on any axis reached), La Clé's *Annuaire des services en français*, the **French edition of the County's early-intervention parent guide**, and reseausoutien.org's Simcoe page. |
| 7 | `services de relève répit familial francophone Ontario enfant handicapé` | **EMPTY for Simcoe.** Collapsed onto Quebec (quebec.ca, SPPH, enfant-different.org) and Alberta despite "Ontario". No Simcoe francophone respite service exists in results. |
| 8 | `déficience intellectuelle services francophones Simcoe Penetanguishene Midland Ontario` | **THIN** — returned 211/CIOC result pages and generic DSO routing; the only new thread was a French-language directory surface. No new francophone DS agency. |
| 9 | `troubles du spectre de l'autisme services en français Ontario Baie Georgienne Huronie` | **EMPTY — and it failed in the exact way the brief predicted.** 6 of 9 results were **Quebec** government bodies (INSPQ, CIUSSS Nord-de-l'Île, CSS Région-de-Sherbrooke, CISSS-BSL, MSSS) **even with "Ontario" appended**. The Ontario-side answer came instead from the statutory register (Autism Society Ontario, ¶16). **Recorded as the measured failure mode of French search.** |
| 10 | `CSC MonAvenir plan d'enfance en difficulté CCED comité consultatif associations` | **PRODUCTIVE** — located the CCÉS page and the rename. |
| 11 | `Conseil scolaire Viamonde comité consultatif éducation spécialisée membres associations` | **THIN** — mandate and meeting cadence only; **no membership is published**. |
| 12 | `organisme francophone Huronie Simcoe soutien familles enfants besoins particuliers` | **PRODUCTIVE** — the Coalition's *Francophone Community* page, the CAS's francophone page, La Clé's history, and the French parent guide URL. |
| 13 | `services d'emploi en français Ontario personnes handicapées Barrie Midland francophone` | **EMPTY.** Returned the federal **Opportunities Fund** and **ODSP** — i.e. the provincial/federal programmes themselves, which the brief excludes, with no local francophone delivery agent. **Consistent with the standing SETTLED fact that ODSP-ES routes to Employment Ontario.** No francophone employment-with-disability-stream provider exists for Simcoe on this evidence. |
| 14 | `"services en français" désigné identifié fournisseur santé Simcoe Nord Muskoka francosantesud` | **PRODUCTIVE** — the Radio-Canada item naming the **three-CHC French-language partnership (Chigamik · Barrie · South Georgian Bay)**, and `lignesantesnm.ca` (the French twin of nsmhealthline.ca). |
| 15 | `Waypoint Penetanguishene désignation services en français identifié santé mentale` | **PRODUCTIVE as a NEGATIVE** — surfaced a French Waypoint host that turns out to be decommissioned; no designation claim anywhere. |
| 16 | `"La Clé" Simcoe services santé mentale adultes personnes handicapées répit francophone` | ★ **PRODUCTIVE** — first mention of **"La Navigatrice régionale francophone"** for mental health and addictions. La Clé itself yielded nothing new (finder 07 had already mined it). |
| 17 | `"navigatrice" francophone santé mentale dépendances Simcoe Ontario` | ★ **PRODUCTIVE** — resolved it to **CMHA Simcoe County**, with **Catherine Cloutier, 705-527-8738 poste 1413**. Also surfaced the ONFR profile naming **Anne Gamble** as Chigamik's navigator (name conflict → phone ledger). |

**ran out of search: no.** 17 WebSearch calls against a per-agent-tree ceiling of ~200. **Search was the
specific thing that was skipped, and it is what produced Chigamik, CMHA Simcoe County, the two extra CHCs,
and the La Clé ≡ CAF identification.** Prior finders on this axis spent 1.

### What the French pass reached that an English pass structurally could not
1. **Chigamik's asymmetric catchment rule** — the French-language service area is *wider* than the general one.
2. **CMHA Simcoe County's navigator** — the English programme index links it as "French Services… (continuer la lecture…)" and the destination page is entirely French, at the slug `/8648-2/`. **No keyword URL guess reaches a bare post-id slug.**
3. **The County's French parent guide**, which states French capability for Empower Simcoe ICDP and CLH/SCRCS in one place.
4. **The CCÉS rename** (CCED → CCÉS), which only exists in French.
5. **`Centre d'activités françaises de Penetanguishene` ≡ La Clé** — a French-only historical fact that turns an opaque register entry into a designation for an agency we are already shipping.

### Query families run that returned NOTHING for Simcoe (recorded so they are not re-run)
- *services de relève / répit familial francophone* → Quebec/Alberta
- *troubles du spectre de l'autisme services en français* → 6/9 Quebec results
- *services d'emploi en français + personnes handicapées* → federal/provincial programmes only
- *orthophonie en français* and *intervention précoce en français* were **not run as standalone searches** —
  both were answered directly by the County's French early-intervention guide (RVH is the sole
  speech-and-language delivery agent for Simcoe; the guide states French availability system-wide).
  **Stated so nobody mistakes coverage for a search I ran.**

---

## VERIFIED NEGATIVES AND METHOD NOTES

- **Waypoint is not FLSA-designated.** Register grep = 0 hits over 64,914 bytes; `waypointcentre.ca/fr` = **404** with a healthy English 404 page; `fr.waypoint.hosted.medcreate.com` = **connection failure, curl exit 000** (a stale index entry, not a blocked fetch). Three probes, one statutory. See extract §11.
- **Réseau franco-santé du Sud de l'Ontario no longer publishes a regional designated-provider list.** `francosantesud.ca/en/communities/region-centre-centre-est-simcoe-nord-muskoka/` → **404**, and the 404 page renders the site's *current* nav — About us / News / Projects / Resources — with **no Communities section at all**. The site has been restructured; footer © 2024. So the entity route to a designated-provider list is closed and **the regulation is the only route**. Method: loaded the 404 body rather than trusting the status code.
- **Simcoe Muskoka Family Connexions (the CAS) is NOT in the register**, though its own page says it *"actively offers French Language Services to the Francophone community of Simcoe and Muskoka and is committed to ensuring compliance with the French Language Services Act."* **Offering French services and being designated are different things** — the register grep for `simcoe` returns Colibri only. Not pursued further; recorded so the distinction is not blurred.
- **Neither Barrie CHC nor South Georgian Bay CHC is in the register** (grepped `barrie`, `georgian bay` — only Georgian Bay General Hospital hits). Chigamik is the only designated CHC of the three.
- **A place-name grep of the register is NOT sufficient — measured, and I got it wrong first.** My initial pass grepped for `simcoe|penetang|midland|barrie|…` and reported "exactly three Simcoe entries". **It missed Chigamik entirely**, because ¶35.0.2 reads *"Centre de santé communautaire Chigamik Community Health Centre"* — a legal name containing no place name. Only enumerating all **339 entries** and reading them found it, along with **Autism Society Ontario** (¶16) and **Ontario Health atHome** (¶158), both province-wide and both in-population. **Correct method: enumerate the register, then read; never grep it by geography.**
- **`r.jina.ai` is the working modality for e-Laws.** ontario.ca/laws is a React SPA; curl yields 415 chars of "e-Laws needs JavaScript". The proxy returned the full consolidated text.
- **`cscmonavenir.ca` 403s WebFetch but serves its WordPress REST API to curl** with a browser UA — the same split finder 07 hit on empowersimcoe.ca, resolved without a browser this time.
- **`csviamonde.ca` is not WordPress** (`/wp-json/` → 404 behind an nginx 301). Its sitemap is the route. Its useful special-education document links have **empty `href` attributes** — JS-populated, so those are **JS-only absences, not verified ones**.
- **URL-encoding of French accents matters.** The County's French parent guide 404s at the `interventio%CC%81n` variant and 200s at `intervention…pre%CC%81coce…comte%CC%81`. A single mis-placed combining acute reads exactly like a dead document.

---

## HONEST GAPS I AM LEAVING OPEN
1. **Barrie CHC and South Georgian Bay CHC** — named and corroborated, **sites not loaded**. Lead, not find.
2. **Georgian Bay General Hospital's ambulatory/outpatient list** — designation captured, services not swept.
3. **Catholic Family Services of Simcoe County** and **RVH's ARTT clinic** — surfaced as Community Health Hub tenants, neither pursued. Neither is in `data/`.
4. **CS Viamonde's "Plan annuel 2026-2027"** — JS-gated, unread.
5. **"Identified" (identifié) status is not a public register.** Designation is made by regulation and I obtained it in full. **Identification is an administrative step with no equivalent published list I could find**, which is why the report says Waypoint is *not designated* rather than *not identified*. That distinction is deliberate.
6. **`lignesantesnm.ca`** — the French-language twin of nsmhealthline.ca, surfaced but not swept. A French-language directory of North Simcoe Muskoka health services is a plausible source of further francophone-capable providers.

---

## TOOL/SEARCH COUNT
**Total tool calls: 40.** WebSearch **17** · WebFetch 7 · Bash (curl/python/pypdf/grep/data-diff/writes) 14 ·
Read 3 · Write/Edit 5. **Zero sub-agents spawned**, per the brief. Files written early and re-saved four times.
**ran out of search: no.**
