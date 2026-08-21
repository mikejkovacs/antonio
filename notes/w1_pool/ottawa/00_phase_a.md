# Ottawa — Phase A geography

STATUS: in progress (router sweep done; sourcing in flight)

## Ontario Health atHome — router result (done first, 43 probes)

**Ottawa is ONE home-care region: Champlain. No split found.**

**⚠ CORRECTION TO THE SHARED BRIEF (trap 1 tooling):** the router does **not** accept a
3-character FSA. `?postalCode=K1S` returns `HTTP/2 404` with `content-length: 0` — a
zero-body 404, which is exactly the trap-5 shape (looks like "no region", is actually a
malformed request). It requires a **full 6-character postal code**; `K1S5B6` and `K1S 5B6`
both return 200 with JSON. It also validates against a real postal-code table, not just the
FSA prefix: `K1S9Z9`, `K1C1A1`, `K2T1A1`, `K4B1A1` all 404 as non-existent codes while
`K1S5B6`, `K1C1T1` return 200. So a 404 from this endpoint means "bad/unknown postal code",
NOT "no region".

Exact JSON returned for every valid Ottawa probe (identical byte-for-byte):

```json
{"name":"Champlain","map":"","site":"https://ontariohealthathome.ca/region/champlain"}
```

