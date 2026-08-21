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
