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

### Simcoe-area entries in the register — **exactly THREE**
Grepped the full text for `simcoe|penetang|midland|barrie|orillia|collingwood|wasaga|innisfil|bradford|alliston|tiny|huronie|georgian bay|waypoint|muskoka`.

| ¶ | Entity | Designation scope, verbatim |
|---|---|---|
| 29 | **Centre d'activités françaises de Penetanguishene** | *"in respect of the programs carried out on behalf of the Ministry of Community and Social Services"* |
| 82 | **Colibri – Centre des femmes francophones du comté de Simcoe** | *"in respect of the programs carried out on behalf of the Ministry of Children, Community and Social Services"* |
| 118.0.1 | **Georgian Bay General Hospital**, also known as **Hôpital général de la baie Georgienne** | *"but only in respect of the **ambulatory care program** and the finance, human resources and telecommunications services carried out on behalf of the Ministry of Health"* |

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

## TARGET (1) — THE FRENCH-LANGUAGE SEARCH PASS

(populating — every query below is recorded, including the empty ones)

---

## TOOL/SEARCH COUNT

(populating)
