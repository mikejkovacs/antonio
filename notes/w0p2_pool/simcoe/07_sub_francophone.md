# FINDER 07 / SUB-AGENT B — FRANCOPHONE AXIS — County of Simcoe

STATUS: IN PROGRESS (written early, re-saved as work proceeds)

## Baseline: what the project already carries (checked BEFORE hunting)
Grepped `data/local_resources.csv`, `data/programs.csv`, `data/geography_crosswalk.csv` for
`francoph | français | francais | french-language | la clé | penetanguishene | waypoint | huronie`.

- `loc_csviamonde_specialed` — Conseil scolaire Viamonde – Éducation spécialisée — **serves_municipalities = Hamilton** ONLY
- `loc_cscmonavenir_specialed` — CSC MonAvenir – Éducation spécialisée — **serves_municipalities = Hamilton** ONLY
- No other francophone-specific row anywhere in Layer 1. **Zero francophone Simcoe coverage today.**
- (`loc_karis` lists all 16 Simcoe municipalities but is not a francophone service.)

---

# ⚠️ CATCHMENT CORRECTION (answers the finder's sub-question)

**BOTH French-language school boards have Simcoe County in territory, with named schools and addresses.
The `serves_municipalities = Hamilton` value on BOTH existing rows is WRONG — badly under-scoped.**

### CSC MonAvenir (French **Catholic**) — Simcoe schools (from the board's own `ecole` post-type index)
Enumerated via `https://cscmonavenir.ca/wp-json/wp/v2/ecole?per_page=100` (LOADED-OK, 62 schools returned):

| School | Municipality |
|---|---|
| École secondaire catholique **Nouvelle-Alliance** (family hub) | **Barrie** |
| École élémentaire catholique **Frère-André** | **Barrie** |
| École élémentaire catholique **Samuel-de-Champlain** | **Orillia** |
| École élémentaire catholique **Notre-Dame-de-la-Huronie** | **Collingwood** |
| École élémentaire catholique **Saint-Louis** | **Penetanguishene** |
| École élémentaire catholique **Sainte-Croix** | **Tiny** (Lafontaine) |
| École élémentaire catholique **Marguerite-Bourgeois** | **Borden** (CFB Borden, Essa Twp) |

Corroborated independently in the board's own special-education annual report (see below), which lists
**Simcoe** as one of its coordinated-service-planning "zones de prestation", served by the
Réseau de traitement des enfants de Simcoe-York, 165 Ferris Lane, Barrie ON L4M 2Y1, 705-719-4795.

### Conseil scolaire Viamonde (French **public**) — Simcoe schools
Enumerated from `https://csviamonde.ca/sitemap/pages/sitemap.xml` (LOADED-OK) then each school fiche loaded:

| School | Address | Grades |
|---|---|---|
| **École secondaire Le Caron** | 22, rue John, **Penetanguishene** ON L9M 1N8 · 705 549-3202 · lecaron@csviamonde.ca | 7–12 |
| **École secondaire Roméo-Dallaire** | 736, chemin Essa, **Barrie** ON L4N 9E9 · 705 792-2341 · romeodallaire@csviamonde.ca | 7–12 |

(Viamonde elementary schools in Simcoe still being enumerated — see hunt record.)

**Recommended correction:** both board rows' `serves_municipalities` must add at minimum
Barrie · Orillia · Penetanguishene · Tiny · Collingwood · Essa (Borden) — and in practice the whole county,
since both boards are single-board-per-region for French-language education (there is no other
French Catholic or French public board covering Simcoe). Their real territories span roughly
Windsor→Peterborough (Viamonde) and Niagara→Peterborough incl. Simcoe (MonAvenir).

---

## CANDIDATES

(populated below — see final version)

---

## HUNT RECORD

(populated below — see final version)
