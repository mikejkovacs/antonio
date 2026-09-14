# Niagara batch 1 — EDITs deferred to the merge

Authored rows live in `niagara_batch1_programs.csv` (59) and `niagara_batch1_local_resources.csv` (42).
Everything below is a change to a **row this project already carries**, or a lead that is deliberately
**not** a row. Nothing here was written into `data/`.

---

## A. Catchment extensions — the five systems shared with Hamilton

Per `notes/w1_structural_addenda.md § NIAGARA`, **no Niagara-local door was authored** for DSO,
Passport, home care (HNHB), ACSD or Employment Ontario. `grep -i` confirmed the first three are
already carried and already reach Niagara. The fix in each case is an **extension**, not a row.

### A1 — replace the `Niagara` token with the twelve lower-tier names ⚠ HIGHEST PRIORITY

`scripts/validate_data.py::NON_MUNICIPALITY_CATCHMENT_TOKENS` declares the token with its own
instruction: *"the Niagara REGION as a whole, on bodies whose catchment predates onboarding it
municipality-by-municipality. **Replace with the 12 lower-tier names when Niagara is covered.**"*
All twelve Niagara municipalities now carry `covered = true` in `geography_crosswalk.csv`, and this
batch ships content into all twelve. Until these five rows are rewritten, cross-surface checks **X2
and X3 cannot see any dso_region / oh_athome_region body serving Niagara at all** — the token does
not match a municipality name, so every Niagara municipality reads as unserved.

The exact replacement string (crosswalk spellings, pipe-separated):

```
Fort Erie|Grimsby|Lincoln|Niagara Falls|Niagara-on-the-Lake|Pelham|Port Colborne|St. Catharines|Thorold|Wainfleet|Welland|West Lincoln
```

| row | current `serves_municipalities` | change |
|---|---|---|
| `loc_dsohnr` | `Hamilton\|Niagara\|Haldimand\|Norfolk\|Brant` | expand `Niagara` → the twelve |
| `loc_passport_hn` | `Hamilton\|Niagara\|Haldimand\|Norfolk\|Brant` | expand `Niagara` → the twelve |
| `loc_oh_athome_hnhb` | `Hamilton\|Niagara\|Haldimand\|Norfolk\|Brant\|Burlington` | expand `Niagara` → the twelve |
| `loc_bethesda` | `Hamilton\|Niagara\|Brant\|Haldimand\|Norfolk` | expand `Niagara` → the twelve |
| `loc_mch_autism_program` | `Hamilton\|Burlington\|Brant\|Niagara\|Haldimand\|Norfolk` | expand `Niagara` → the twelve |

`Haldimand`, `Norfolk` and `Brant` stay as declared out-of-scope tokens; only `Niagara` expands.

**Do NOT tag `loc_dsohnr` or `loc_oh_athome_hnhb` with a `service_system_role` as part of this edit
without re-running X2.** Both bodies span areas beyond Niagara, and X2 compares the crosswalk's
partition against the tagged bodies'. My batch tags exactly two rows —
`loc_niagara_region_community_services` (`cmsm`) and `loc_niagara_childrens_centre` (`ctc_name`) —
both uniform across the twelve, so both are X2-safe.

### A2 — `loc_dsohnr`: add the street address, and resolve a house-number conflict

Inclusion West Niagara's own live page publishes the DSO door verbatim:

> *"DSO Hamilton–Niagara: **40 King Street East, Hamilton, ON L8N 1B2**, 1-877-376-4674,
> www.dsontario.ca/agencies/dso-hamilton-niagara"*

⚠ **The carried row already holds `140 King St E, Suite 4, Hamilton, ON L8N 1B2`** — same postal
code, different house number. **Do not overwrite either value on this evidence.** One phone call
settles it; until then the row should carry the number it has, and the discrepancy should be logged.

The reason this matters is not tidiness: for a **West Lincoln or Wainfleet family that address is a
50–75 km trip to their own front door**, and the row currently carries a phone number and
`dsohnr.ca` but no address at all, so nobody can see the distance.

### A3 — `loc_dsohnr`: two direct lines, both real, neither in the row

* **905-297-5604** — Family Counselling Centre Niagara calls this "locally"; our own carried row
  records it as **DSOHNR's Hamilton direct line**. Both are true — one office serves both areas —
  but **a Niagara family should be told it is the Hamilton office, not a Niagara one.**
* **289-477-5305** — circulates as a "Niagara direct" DSO number and appears in the pool, but the
  verifier did **not** find it on Bethesda's page and did not confirm it first-party. **Phone-confirm
  before adding it.**

### A4 — ACSD and Employment Ontario: no door authored, and nothing found to attach

The addendum names **ACSD (Hamilton MCCSS office)** and **Employment Ontario (Fedcap,
"Hamilton-Niagara")** as the fourth and fifth shared systems, existing only in register blocks that
were dropped. **Nothing in batch 1 touches either**, so there is no edit to make and no row was
authored. `prog_acsd` is carried provincially with an empty catchment (always loaded), and
`loc_fedcap_halton` is Halton-scoped. Flagging so the merge does not read the silence as a gap I
missed: it is a gap in the *input*, and it belongs to whoever holds batch 2 or a later pass.

---

## B. Edits to other carried rows

### B1 — `loc_bethesda`: the entire ADULT half of Bethesda is missing

The carried row describes only the **children's / autism (OAP)** stream. Bethesda's Adult Clinical
Services — psychometry, OT, SLP, social work, behaviour consultation, and two named sexuality
services — is absent from Layer 1 entirely. I authored **`prog_bethesda_adult_clinical_services`**
(DSO-gated, 18+, Thorold). The carried body row's `plain_language_summary` and `notes` should be
extended to say the agency also runs adult clinical services, and `administers_programs` should gain
the new program id.

One Niagara-exclusive fact worth putting in the body row too: *"Urgent Mental Health and Wellness
Support — Every Tuesday between 9:00 am–5:00 pm (**currently Niagara only**)."*

### B2 — `loc_cschn_hamilton`: a live closure, and a new Niagara sibling

1. **Cross-area service notice, for whoever owns the Hamilton row:** CSCHN publishes
   *"ANNONCE IMPORTANTE : le site ON y va de **Notre-Dame** sera fermé jusqu'à nouvel ordre"*
   (400 avenue Cumberland, Hamilton). Phrase it as **"closed until further notice as of August
   2026"** so it stays true if it reopens. The Barton site (1320 rue Barton Est) is open, with its
   own summer hours and a Gage Park pop-up.
2. I authored **`loc_cschn_welland`** as a sibling rather than extending the Hamilton row, because
   the Welland site has its own phone, toll-free, fax, hours and named programme set. The carried row
   is named *"— Hamilton"* and carries `serves_municipalities = Hamilton`; **leave it that way.**

### B3 — `prog_cschn_ergotherapie`: ⚠ do NOT extend to Welland without checking

The carried francophone OT row is Hamilton-scoped. CSCHN's service menu lists **Services
d'ergothérapie** and **Services de diététique et nutrition** *without saying which site delivers
them*. This is exactly the per-arm catchment trap. **It is a phone question, not an inference.**

### B4 — the six carried Vulnerable Person Registry rows: reconcile the fee field

I authored **`prog_nrps_vulnerable_person_registry`** against the shape of the six carried rows
(`prog_tps_…`, `prog_hrps_…`, `prog_yrp_…`, `prog_barrie_…`, `prog_brampton_…`,
`prog_mississauga_…`). Niagara's differs in one field and it is the field families act on:
MedicAlert charges **$60 a year, recurring**, with **silent removal on non-renewal**
(*"If a renewal form is not received, the registrant will be removed from the MedicAlert registry."*)
**If any of the six carries a one-off $60 or no fee at all, that is worth checking rather than
assuming the divergence is real.**

### B5 — `prog_hamilton_t911`: no edit; a separate Niagara row is correct

`grep -i "T9-1-1" data/programs.csv` returns exactly one row, Hamilton's, scoped
`local_on / Hamilton / single_tier`. Niagara's service runs through a **different PSAP consortium
with a different responder list** (police, fire, Niagara EMS **and Niagara Parks Police**) and the
Hamilton row carries **no Bell Relay numbers**. `prog_niagara_t911` is authored rather than the
Hamilton row extended. Recording the decision so a later dedupe pass does not "fix" it.

### B6 — `prog_ssah` family: a measured cross-area inequality worth surfacing somewhere

`prog_clh_passport_ssah_fund_mgmt` (Community Living Hamilton) says CLH *"will front the cost of any
eligible purchases… so you're never stuck paying out of pocket."* Niagara Children's Centre publishes
the opposite, verbatim: *"families must pay for the service/equipment upfront and then submit
invoices for reimbursement. The Ministry of Children, Community and Social Services and Niagara
Children Centre **will not pay on behalf of families**."* **A Niagara family without float cannot use
SSAH the way a Hamilton family can.** Carried in `prog_ncc_ssah_fund_management`; flagged here because
it is a fact about the *pair*, and a `program_interactions` row or a cross-reference in the Hamilton
row would make it reachable from either side.

---

## C. Deferred leads — verified enough to name, not authored as rows

These were surfaced by verifiers inside rows I authored and explicitly handed on. None is a row in
this batch; each is a real candidate.

1. **MPAC property-tax exemption for homes built or altered for a person with a disability.**
   Flagged independently by two verifiers, from the Region's page and from Lincoln's:
   *"a property tax exemption for a portion of the assessed value of a residential property that was
   built or modified to accommodate a senior or a person with a disability, who would otherwise need
   to live in a facility where on-site care is provided,"* applied for through **MPAC**; plus
   *"Ten per cent of the assessed value of new homes built to accommodate seniors or persons with
   disabilities will also be exempt from property taxation."* **Provincial, not Niagara-specific, and
   directly relevant to any family doing an accessibility renovation.**
2. **The Keller Fund** — from VOICE's `/Financial-Resources` page: *"funding to help cover the cost of
   hearing aids **NOT covered under the assistive devices program**."* A named top-up over ADP.
3. **Niagara Chapter Native Women** — named first-party as one of the four partners in the Unity Team
   (with FACS Niagara, Fort Erie Friendship Centre and Niagara Regional Native Centre). **Appears in
   no finder file.** A fourth Niagara Indigenous body, unmodelled.
4. **Aboriginal Head Start Program, FENFC**, 748 Buffalo Road, with its own coordinator and parent
   coordinator — an early-years programme with an explicit developmental component at most AHS sites.
5. **Vulnerable Victims and Family Fund** — a named fund the V/WAP worker assesses you for, *"to help
   you take part in the court process."* **0 hits anywhere in `data/`.**
6. **Hotel Dieu Shaver Audiology & Hearing Aid Clinic** — *"No Referral Needed"*, and *"If you purchase
   a hearing aid, your test fee will be fully reimbursed"*, staffed by three audiologists, CASLPO-
   registered, non-profit. A hospital-run alternative to the ~40 commercial hearing vendors in the ADP
   registry, and a family comparing quotes has no idea it exists.
7. **Brain Injury Association of Fort Erie (BIAFE)**, 905-871-7789 — delivers BICR's Rural Services
   group programming jointly, Mondays and Tuesdays, along the Lake Erie shore.
8. **Hospice Niagara** — everywhere in Niagara except Grimsby/Lincoln/West Lincoln is served by it
   rather than by McNally House. Named by the verifier; not in this batch's input.
9. **One Stop Talk** (`onestoptalk.ca`) — the provincial virtual walk-in partner that carries
   Pathstone's coverage into Fort Erie, Grimsby and Lincoln.
10. **The `region=NiagaraNorthWest` blind spot** — a method finding, not a row.
    `hnhbhealthline.ca` splits this area into **six** region parameters (`Hamilton`, `Niagara`,
    `NiagaraNorthWest`, `HaldimandNorfolk`, `Brant`, `Burlington`). **A sweep that queried only
    `region=Niagara` is structurally blind to Grimsby, Lincoln and West Lincoln** — the three
    municipalities this wave was told to press on. Measured on node 10448: the `NiagaraNorthWest`
    query returns a materially larger and different set, and **zero "located-in" records**, which is
    a verified absence at the grain the source covers. Belongs in the runbook, not in `data/`.

---

## D. Phone-ledger items raised by this batch

| item | question |
|---|---|
| NRNC Odrohyageweh "Clear Skies" EarlyON | ⚠ **HIGH PRIORITY.** The agency's guide says *"Drop-in welcome"*; the Region's EarlyON table records it as *"temporarily closed."* Both quoted in `loc_nrnc`. **A family with a three-year-old could drive to NOTL to a closed door.** 905-688-6484. |
| NTEC Regional Respite | The programme email printed on NTEC's own page is `dcope@ntect-nss.com` — an extra "t". Confirm the address; the phone (905-384-3125) is sound. |
| Welland McMaster FHT chronic pain | Is the programme restricted to rostered WMFHT patients? The page does not say, and the comparable FHT states its gate explicitly. 905-704-3660. |
| Person Centered Care of Niagara | Nothing on the site is dated 2026 (footer says © 2017; newest artifact is a Fall 2025 newsletter). Confirm the agency is operating. 289-303-8956. |
| Brock Niagara Penguins | Fees are unpublished after reading `/programs/` and `/about/` in a browser; the 2021 policy manual is Cloudflare-gated. 905-359-6283. |
| Special Olympics Niagara | No phone and no named community coordinator on either community site; confirm the current season before any "runs now" claim. |
| SOS Niagara (After Stroke) | Where and when does the in-person group meet? The directory carries only the name. |
| CSSN Snow Buddies | The page (last updated 22 Jan 2026) says enrolment reopens July 2026; that month has passed and the page has not been refreshed. Is 2026/27 enrolment open? 905-682-3800 ext. 706. |
| McNally House children's programme | `/how-we-help-you/childrens-story-and-craft-time/` has not been updated since Dec 2020. Does it still run? 905-309-4013. |
| Inclusion West Niagara | Is the Skills To Success employment stream age-gated at 16? The register claimed it; neither the healthline record nor the site says so. |
| CASON address | `60 James St., Suite 401, St. Catharines L2R 7E7` is carried from the register with a caveat — the verifier could not find it on the ASH page. Needs a second witness. |
| West Niagara Mental Health Team | The catchment is published **only as an image with an empty `alt` attribute**. Which municipalities? 905-945-2253 x11440. |
| `loc_dsohnr` house number | 40 vs 140 King Street East (see A2). |

---

## E. One URL that could not be matched verbatim to the pool corpus

`https://www.niagarahealth.on.ca/site/hepatitis-c-care` (`loc_niagara_health_hep_c_clinic`). The
finder recorded the path as *"`/site/hepatitis-c-care` present in the Niagara Health sitemap"* and the
verifier read the page's content (it names the clinic's five sites verbatim), but no absolute URL was
written down. The host is confirmed by a sibling page on the same site in the corpus. **Every other
URL in both output files appears verbatim in the pool corpus.**
