# York W0P2 — modality 02 (211 / community index) — CORRECTIONS to rows Antonio ALREADY carries
Finder 02. No files under `data/` were edited. Each item names the row, the defect, the evidence, and the proposed change.

---

## C1. `loc_findhelp_211_central` — EXTEND catchment to York Region (settles York's `community_info_211` cell)

**Row today:** `data/local_resources.csv` → `loc_findhelp_211_central`, "Findhelp Information Services / 211 Central Region". Its `serves_municipalities` / geography field is scoped to **Toronto**, and its description opens *"Toronto's 211 service"*.

**Defect:** the row's own scope is narrower than the service's published catchment. York Region caregivers who dial 2-1-1 reach this same contact centre and this same database, but Antonio would not surface the row for them.

**Evidence — the platform's own stated catchment, quoted, verified by me live 2026-08-19:**
> "211 Central Serving Toronto and Durham, Peel and York Regions"

Source: `https://211central.ca/` site banner — **LOADED-OK** (HTTP 200, curl with browser UA; text extracted from the served HTML, present in the masthead on every page).

Corroborating, independently:
- Every York-located record in this sweep is served **from this same instance** at `https://211central.ca/record/<id>/` — e.g. `https://211central.ca/record/69802638/` (York Hills Centre, 402 Bloomington Rd, Aurora L4G 0L9). There is **no separate York 211 hostname or operator**; see the hunt record's platform section for the probes of `211york.ca` / `yorkregion.cioc.ca` etc.
- Operator/brand split already recorded on the row is unchanged: **Findhelp Information Services** is the operator, **"211 Central"** is the service brand.

**The row already anticipates this change**, in its own notes field:
> "CATCHMENT IS BROADER THAN THIS ROW: 211 Central also serves Durham, Peel and York — extend serves_municipalities when those areas' retro passes disposition their community_info_211 cells, rather than authoring duplicates."

**Proposed change (per the brief — EXTEND, do not duplicate):**
1. Add York Region and its nine local municipalities to `serves_municipalities`: **Aurora · East Gwillimbury · Georgina · King · Markham · Newmarket · Richmond Hill · Vaughan · Whitchurch-Stouffville** (plus the regional entry "York Region").
2. Reword the description's opening so it is not Toronto-specific — e.g. *"the 211 service for Toronto, Durham, Peel and York"* rather than *"Toronto's 211 service"*.
3. **Keep the Toronto-only qualifier on the crisis-dispatch sentence.** The row currently says it "is also the dispatch line for the Toronto Community Crisis Service." That is a **Toronto-only** function and must NOT be extended to York — York's crisis routing is the **YSSN Crisis Response Network**, which Antonio already carries as a separate row. Extending the catchment without fencing this sentence would create a wrong answer for a York caregiver.
4. Bump `last_verified_date` to 2026-08-19.

**Disposition:** CORRECTION (extend existing row). **Confidence: high.**

---

## C2. `Your Support Services Network (YSSN)` — the row is scoped to Passport only; YSSN is also York's Developmental Services Access body AND the surviving respiteservices.com host

**Row today:** inventory carries *"Your Support Services Network (YSSN) — Passport Program"*.

**Defect:** understates the org. Two additional current functions are documented and family-facing.

**Evidence:**

(a) **Surviving respiteservices.com host for York.** The brief flagged this as a known cross-area fact to settle. `https://respiteservices.com/` — **LOADED-OK**. The page states the owner-host wind-down:
> "The Geneva Centre in Toronto…has made the difficult decision to end their role as owner and host of this site."
> "effective April 1, 2025, this site no longer operational"
and directs users to their local host:
> "contact the host agency from your area involved with this site to see what support is available"

The page's host-agency list names **York**, and the named York contact is **Your Support Services Network — Developmental Services Access Department, `Dsaccess@yssn.ca`**.
⚠ Note the precise shape of this fact: what survives in York is **YSSN's own respite access function**, reached through YSSN's Developmental Services Access Department. The respiteservices.com *site* is down for everyone including York; it is the York *host agency* that survives. The row should say that, not "respiteservices.com works in York."

(b) **Developmental Services Access.** The department name published on the closure page (`Developmental Services Access Department`) is a distinct intake function from Passport administration.

**Proposed change:** broaden the YSSN row's description and `service_types` to cover (i) Passport administration, (ii) Developmental Services Access / respite access intake incl. the `Dsaccess@yssn.ca` route, and (iii) its role operating DSO Central East Region (already recorded on the DSO row — cross-reference the two rather than duplicating).

**Disposition:** CORRECTION (depth on an existing row). **Confidence: high** for the respiteservices host fact; **medium** on the exact current department naming until YSSN's own site is loaded — see the hunt record.

---

*(Further corrections appended below as the sweep proceeds.)*
