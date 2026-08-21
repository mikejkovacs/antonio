# Niagara — Phase A geography

**STATUS: IN PROGRESS** (written early per brief; re-saved as work proceeds)

Area: Regional Municipality of Niagara (CMSM service area), pop. 477,941, 12 lower-tier municipalities.

## Router correction (measured this session)
The Ontario Health atHome postal router requires a FULL SIX-CHARACTER postal code.
A bare FSA returns `HTTP/2 404`, `content-length: 0` — indistinguishable from a dead endpoint.
Verified both directions:
- `GET .../api/FindMyRegion?postalCode=L2N` -> 404, zero-length body
- `GET .../api/FindMyRegion?postalCode=L2N%205V5` -> 200
  `{"name":"Hamilton Niagara Haldimand Brant","map":"","site":"https://ontariohealthathome.ca/region/hamilton-niagara-haldimand-brant"}`
- Control (Burlington, known HNHB): `L7R 2M1` -> HNHB. Control (Mississauga): `L5B 3C2` -> Mississauga Halton.
- Negative controls: `ZZZ 9Z9` and `L2N 9Z9` (valid FSA, invalid LDU) BOTH return an empty body.
  => an invented postal code yields silence, not a wrong answer. Only real codes were used below.

### Router results — ALL TWELVE MUNICIPALITIES (run 2026-08-21)
Every postal code below is a REAL code taken from a first-party page I loaded (municipal office
addresses), except where noted. `HNHB` = the exact JSON
`{"name":"Hamilton Niagara Haldimand Brant","map":"","site":"https://ontariohealthathome.ca/region/hamilton-niagara-haldimand-brant"}`

| municipality | postal code | address it belongs to (source) | router JSON |
|---|---|---|---|
| Fort Erie | L2A 2S6 | Town Hall, 1 Municipal Centre Drive (forterie.ca contact page, 200) | HNHB |
| Grimsby | L3M 1P3 | West Lincoln Memorial Hospital, 169 Main St E (see note) | HNHB |
| Grimsby | L3M 1A1 / L3M 4E8 / L3M 5N9 | (LDU probes across the Grimsby FSA) | HNHB (all three) |
| Lincoln | L0R 1B1 (Beamsville) | Beamsville general delivery FSA/LDU | HNHB |
| Lincoln | L0R 1B8 | "Beamsville, ON L0R 1B8" — lincoln.ca/facilities (200) | HNHB |
| Lincoln | L0R 2C0 (Vineland) | Vineland | HNHB |
| Lincoln | L0R 1S0 (Jordan) | Jordan | HNHB |
| Niagara Falls | L2E 6X5 | City Hall, 4310 Queen Street (niagarafalls.ca, footer) | HNHB |
| Niagara-on-the-Lake | L0S 1T0 | Town Administration Bldg, 1593 Four Mile Creek Rd, Virgil (notl.com) | HNHB |
| Pelham | L0S 1E0 | Town of Pelham, 20 Pelham Town Square, Fonthill (pelham.ca) | HNHB |
| Port Colborne | L3K 3C8 | City Hall, 66 Charlotte St (portcolborne.ca footer, 200) | HNHB |
| St. Catharines | L2R 7C2 | City Hall, 50 Church St (stcatharines.ca contact page, 200) | HNHB |
| St. Catharines | L2N 5V5 | (LDU probe, north St. Catharines FSA) | HNHB |
| Thorold | L2V 4A7 | 3540 Schmon Parkway, PO Box 1044 (thorold.ca, 200) | HNHB |
| Wainfleet | L0S 1V0 | 31940 Highway #3, PO Box 40 (wainfleet.ca, footer) | HNHB |
| Welland | L3B 3X4 | Civic Square, 60 East Main St (welland.ca, 200) | HNHB |
| West Lincoln | L0R 2A0 (Smithville) | 318 Canborough St, Box 400 (westlincoln.ca, 200) | HNHB |
| West Lincoln | L0R 2J0 (Wellandport) | Wellandport | HNHB |

**FINDING: `oh_athome_region` DOES NOT SPLIT IN NIAGARA. All twelve are HNHB.**
This is the negative the brief asked me to test for, and it is a real negative, not an absence
of evidence: the three at-risk municipalities (Grimsby, Lincoln, West Lincoln — the Hamilton
end of the region) were each probed with 2–4 separate real codes and every one returned HNHB.

**Router-table gap worth recording, so nobody re-reads it as a boundary:**
- `L3M 0J5` (Grimsby Town Hall, 160 Livingston Ave — a NEW building) returned an EMPTY body.
- `L3J 1L3` (Lincoln Town Hall, 4800 South Service Rd, Beamsville) returned an EMPTY body, and
  so did every other L3J probe (`L3J 0S4`, `L3J 1P7`, `L3J 2C1`) — the whole L3J FSA is missing
  from the router's table. L3J is a recently-created FSA.
- `L3M 2A2` empty while `L3M 1A1`/`1P3`/`4E8`/`5N9` all answer.
=> The router keys on a table of REAL postal codes and returns an empty body for anything not in
it. **Silence is "code not in table", NOT "no region".** Grimsby and Lincoln are answered by
their older codes, which is why I chased them rather than reporting a split.
