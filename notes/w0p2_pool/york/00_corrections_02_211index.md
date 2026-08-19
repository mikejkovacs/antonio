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

**⬆ CONFIDENCE UPGRADED TO HIGH.** The orchestrator's browser pass (`00_orchestrator_browser.md` §B1–B2) loaded YSSN's own site and settled what I could only infer from the closure page. Its facts, copied here so this correction is actionable without cross-reading:
- **Contacts:** DS Access **905-953-8354** / `DSAccess@yssn.ca`; Respite Access Facilitator (Respite Now) **Natalia Annenkova, 905-898-6455 ext. 2265**, `NAnnenkova@yssn.ca`.
- **YSSN's own eligibility prose, quoted:** *"YSSN's respite services helps adults and families caring for a loved one with developmental disabilities get support in their home or out in their community."* Gate: *"Connect with DS Access at 905-953-8354 or email DSAccess@yssn.ca to see if you are eligible."*
- **The successor platform, quoted:** *"Register with Respite Now, a free app that connects people looking for respite with local workers who match their needs. You can choose a worker based on their skills, experience, and availability, then pay them directly."* — i.e. **the spend-side route for Passport / SSAH dollars**, which is why it belongs on the row.
- Source: `https://yssn.ca/coordination-services/peer-and-caregiver/respite-for-families/` — LOADED-OK (browser), 2026-08-19.

⚠ **Precision to preserve in the row:** respiteservices.com is down **for everyone, York included**. What survives is **YSSN's own respite access function**, plus **Respite Now** as the successor platform. Never write "respiteservices.com still works in York."

**Disposition:** CORRECTION (depth on an existing row). **Confidence: high.**

---

## C3. `Kerry's Place Autism Services` — add its current OAP-provider status (depth)

**Addition:** Kerry's Place appears on the **Ontario Autism Program Provider List** with **6 current clinician listings** at York addresses (`https://oapproviderlist.ca/`, full 103-page enumeration by me, 2026-08-19). That is (a) currency evidence stronger than a live page, and (b) actionable for a family holding OAP funding — it tells them Kerry's Place is a provider they can spend it with.

It also serves as the **positive control** for my OAP enumeration: a body we already carry showed up where it should, which is evidence the enumeration and the inventory intersect correctly.

**Proposed change:** add OAP-registered-provider status + that OAP childhood-budget / core-clinical funds can be directed there; bump `last_verified_date`.

**Disposition:** CORRECTION (depth). **Confidence: high.**

---

## C4. `L'Arche` — the carried row is Toronto-scoped; **L'Arche Daybreak is in Richmond Hill**

**Defect:** **L'Arche Daybreak, 11339 Yonge St, Richmond Hill L4S 1L1** is a distinct, long-established York community that a Toronto-scoped row will not surface for a York caregiver.

**Evidence:** `https://211central.ca/record/69802257/` — **LOADED-OK**, **Last Updated On April 14, 2026**. Eligibility: *"Individuals 18 years and older with a developmental disability"*. Fees: ***"Fees through ODSP and Passport Funding through DSO"***. Route: *"By referral by DSO (Developmental Services Ontario); For fee for service day support programs call for information"*. Contact 905-884-3454, Trish Glennon, Executive Director, ext 230.

**Proposed change:** ⚠ **Prefer a distinct `L'Arche Daybreak` row over a catchment extension.** Unlike 211 Central (one service, several regions), L'Arche communities are separately-run entities with their own intake, fees and executive director — extending a catchment would flatten a real difference. Flagging the judgment rather than deciding it.

**Disposition:** CORRECTION or new row — orchestrator's call. **Confidence: high** on the facts.

---

## C5. `DANI` — carried for Toronto; its own record names York

**Evidence:** `https://211central.ca/record/97508451/` — **LOADED-OK**, **Last Updated On March 25, 2026**. `Service Area(s)`: **Durham Region · Greater Toronto Area · Halton Region · Peel Region · York Region**. Address **501 Clark Ave W, Markham L4J 4E5** — physically inside York. Eligibility: *"Neurodiverse adults including but not limited to adults with developmental and intellectual disabilities, autism, cognitive challenges and the greater spectrum; eligibility varies by program, contact for information"*.

**Proposed change:** extend DANI's `serves_municipalities` to York (and note Peel/Halton/Durham for those areas' passes).

**Disposition:** CORRECTION (extend catchment). **Confidence: high.**

---

## C6. `Developmental Services Ontario Central East Region` — CORROBORATED, no defect

Recorded as a **no-defect** finding so the verifier does not spend time re-checking it: **eight** separate York agency records independently name DSO Central East as their intake route in their own `Application Process` prose — Participation House, Community Living Georgina (×2), Karis Disability Services, L'Arche Daybreak, New Leaf, Meta Centre, Community Living York South.

**One small addition worth making:** Community Living Georgina names the actual form — *"must fill out and sign an **Application for Developmental Services and Support (ADSS)** form"*. If the DSO row does not already name the ADSS form, add it; it is the concrete thing a caregiver has to produce.

**Disposition:** DEPTH (optional). **Confidence: high.**
