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
