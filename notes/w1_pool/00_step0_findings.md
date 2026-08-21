# W1 — pre-wave findings (step 0 and the local prep), 2026-08-21

Everything here was produced BEFORE the research fan-out, which is the point: five new areas'
rows get authored against a base that has been checked rather than assumed.

---

## 1. The cross-surface check found a real gap on its first run

`validate_data.py`'s new X3 (service-system completeness) fired on **three Simcoe
municipalities with no home-care door**:

> `cross-surface X3: 3 covered municipalities name a oh_athome_region but no
> oh_athome_region-tagged local_resources row serves them (Adjala-Tosorontio, Bradford West
> Gwillimbury, New Tecumseth).`

**Verified from Ontario Health atHome's own postal router**, 2026-08-21 — first-party, and the
same instrument R1 used for Burlington. ⚠ **The router needs a FULL six-character postal code;
a bare FSA returns HTTP 404 with a zero-length body**, which reads exactly like a dead endpoint
and is not one. (R1's record quotes FSAs, which is what sent this session down that path first.)

| postal code | place | router says |
|---|---|---|
| L3Z 2A7 | BWG Town Hall, 100 Dissette St, Bradford | `Central` |
| L9R 1A1 | New Tecumseth Town Hall, 10 Wellington St E, Alliston | `Central` |
| L0M 1J0 | Everett (Adjala-Tosorontio) | `Central` |
| L0G 1W0 | Colgan (Adjala-Tosorontio) | `Central` |
| L0G 1L0 | Loretto (Adjala-Tosorontio) | `Central` |
| L0N 1R0 | Rosemont (Adjala-Tosorontio / Dufferin edge) | `Central West` |
| L0M 1M0 | Lisle (Adjala-Tosorontio / Clearview edge) | `North Simcoe Muskoka` |
| L4M 4T2 · L3V 6H1 · L9X 0M4 | Barrie · Orillia · Wasaga Beach | `North Simcoe Muskoka` |

**Verdict: the crosswalk is RIGHT and the resource catchment UNDER-CLAIMS.** `Central` is the
branch, and `loc_oh_athome_york` ("Ontario Health atHome — Central") is the row that holds it;
it lists York Region's nine municipalities and stops there. A family in Bradford, Alliston or
Everett arranging care for someone who cannot manage at home currently reaches no branch at all.

**Nuance worth carrying rather than flattening:** Adjala-Tosorontio is not uniform. The router
answers by POSTAL CODE, not by municipality, and the township's edges fall into two other
regions. `Central` is right for its populated core (Everett, Colgan, Loretto); Rosemont and
Lisle do not follow it. Write the row to the core and say so, rather than asserting a clean
boundary the province does not have.

**✅ FIXED 2026-08-21 (`268670f`), after the own-site leg the absence bar requires.** Neither
region page enumerates municipalities, so neither confirms nor denies — stated in the row
rather than smoothed over. What corroborates the router is office geography, read the same
day: **Central publishes three offices (Markham, Newmarket, North York) and Newmarket is the
nearest branch office of ANY region to all three municipalities; North Simcoe Muskoka
publishes exactly one, Barrie.**

The row's own 2026-08-20 note had already refused a third-party registry's *"York Region,
South Simcoe County, and parts of North Toronto and Etobicoke"* as 11.5 months old and outside
any trust window. That refusal was right, and this pass supplies precisely the first-party
dated evidence it said was missing.

Reclassifying edit → full gate, which W1's is. **Exact cost, measured rather than estimated:
simcoe 118,436 tokens.**

## 2. ⚠ Hamilton and Simcoe have almost no headroom, and the budgets are now FIXED

The validator's estimate errs high by design (+0/+6%). The EXACT counts, after the south
Simcoe fix, are what the wave must be planned against:

| slice | exact | validator estimate | real headroom to the 120,000 fail |
|---|---:|---:|---:|
| **simcoe** | **118,436** | 119,162 | **1,564** ← the wave's binding constraint |
| hamilton | 113,668 | 117,362 | 6,332 |
| york | 97,047 | 103,865 | 22,953 |
| peel | **86,063** | 91,288 | 33,937 — **exact is BELOW the 90K warn; the amber is an estimator artifact** |
| halton | 52,923 | — | — |
| toronto | 50,926 | — | — |

Core 236,197 (79% of its trigger). Deepest served prefix simcoe 354,633 (89% of the 400,000
fail). Compact **737,120** — which is the plan's number, confirmed, and the reason this wave's
gate cannot have a full arm.

The R1 review fixed the budgets permanently (2026-08-21): the 737K full arm that validated the
last raise **expires at W1**, so no future raise can be validated the way that one was. The
next time a budget binds, the answer is a tier-3 shelf, never another raise-and-gate.

**What that means for W1 concretely.** W1 does not touch Hamilton or Simcoe directly, but it
touches them twice indirectly, and both must be measured rather than assumed:
- **Niagara shares its DSO, Passport agency and home-care region with HAMILTON.**
  `loc_dsohnr`, `loc_passport_hn` and `loc_oh_athome_hnhb` all carry the placeholder token
  `"Niagara"` today and must be extended to the twelve real municipality names. Those three
  rows render into the hamilton slice, so the extension grows it (~120 tokens estimated).
- **The Simcoe home-care fix above adds ~545 tokens to simcoe.**
Both are small. Both must appear in the tracker row with real numbers, not adjectives.

## 3. The `"Niagara"` placeholder token is a live under-claim waiting to happen

`NON_MUNICIPALITY_CATCHMENT_TOKENS` in the validator declares three tokens that are not
municipality names: `Niagara`, `Haldimand`, `Norfolk`. The last two are genuinely out of scope.
**`Niagara` stops being acceptable the moment Niagara is covered** — the token resolves to no
municipality, so `areas_of_serves` would give those bodies no Niagara reach at all, and a
St. Catharines family would not find their own DSO. X3 will fire on all twelve municipalities
the moment `covered` flips, which is the intended forcing function. Replace the token with the
twelve names; do not leave it declared.

## 4. Ajax — the reachability trip S1 predicted, decided

S1 recorded: *"Ajax is four characters. `MIN_BARE_ALIAS_CHARS` will drop bare 'ajax' even once
Durham is covered, leaving 126,666 people reachable only as 'Town of Ajax'. Do not change the
constant."*

**Decided: a declared per-name exemption (`SHORT_MUNICIPALITY_NAMES`), not a constant change,
and NOT cue-gated.** The length heuristic exists for obscure settlement aliases that are
ordinary English words or word fragments — King, Tiny, Tay, Essa — and it is right for those.
Ajax is a Town of 126,666 whose name is a proper noun in every use it has. Cue-gating is the
W0 treatment for ordinary words (Maple, Concord); applying it here would cost an Ajax family
their slice to guard against a football score.

**Measured side effect, and it is an improvement available today:** `ajax` moved from *dropped
as a risky bare form* to *recognised-but-unserved* (risky 26 → 25; recognised 1,323 → 1,324).
Before Durham lands, the system can now say plainly that it does not serve Ajax yet, instead of
behaving as though the family named nowhere.

## 5. The ODSP-ES core encoding is ALREADY DONE — do not redo it

The W1 block lists this as a deferred hazard to carry on this wave's gate. **Checked against
`data/` and the artifacts rather than the note: it shipped in `1498e4e`** ("ODSP-ES delivery
encoding applied … CORE edit"), `prog_odsp_employment` carries it in both `administering_body`
and `plain_language_summary`, `last_verified_date` 2026-08-18, and the phrase appears twice in
the live `alpha_context_core.txt`.

The W1 block's bullet is stale. This is W0's own "a stale *what is left* line is how a session
does the same work twice", happening again — and caught the same way, by checking the data
before starting. Plan corrected at close-out.

## 6. Area-name aliases: the manifest says ONE, not "several"

The W1 block says *"the manifest gives the `area-name aliases to carry` line per area; W1 has
several."* The manifest lists **one**: `Middlesex` → london. Ottawa, Durham, Waterloo and
Niagara are all `—`. Ground truth is the repo; carried as one declared entry in
`build_locale_matcher.AREA_NAME_ALIASES`. (W2's Windsor adds `Essex`.)

## 7. The London lead-in would have told a Strathroy family they live in London

Fixed before Phase A wrote a row — see the `ssm_city` commit. The derived two-tier lead-in
ends with a BRIDGE sentence — *"say 'the Region of Peel, which Mississauga is part of'"* — that
is true for a real two-tier region and false for London/Middlesex. Adelaide-Metcalfe is in
Middlesex County; it is not part of the City of London.
