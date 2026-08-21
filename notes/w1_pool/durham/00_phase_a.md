# Durham — Phase A geography

STATUS: IN PROGRESS (written early, re-saved as work proceeds)

## Method note that changes trap 1 (measured this session)

The Ontario Health atHome router `hccss-prod-func.azurewebsites.net/api/FindMyRegion`
**requires a full six-character postal code.** A bare FSA returns `HTTP/2 404` with
`content-length: 0` — a zero-byte body that reads exactly like a dead endpoint (trap 5's
fourth variant, arriving on the trap-1 tool).

**Second, larger correction: the router is SUFFIX-SENSITIVE, not FSA-level.** Measured on
Durham's rural FSAs — inside a single FSA the answer changes with the last three characters:

```
L0K1A0 => Central East              L0K1B0 => North Simcoe Muskoka
L0K1W0 => Central East              L0K1E0 => North Simcoe Muskoka
L0K2B0 => Central East              L0K1G0 => North Simcoe Muskoka
L0C1A0 => Central East              L0C1H0 => Central
L0E1T0 => Central East              L0E1E0 => Central
```

So "run one FSA per municipality" is not enough for any rural L0* FSA: one arbitrary suffix
inside L0K would have put Beaverton in North Simcoe Muskoka. Use a REAL postal code taken
from a page you loaded.

(sections below filled in as work proceeds)
