# Peel retro sweep — modality 02: 211 / community information index — HUNT RECORD

STATUS: IN PROGRESS

## BROWSER-NEEDED
(none yet)

---

## STEP 1 — PLATFORM IDENTIFICATION AND CAP (done before enumerating, per brief)

**Peel is served by the same instance as Toronto: `211central.ca`.**
Site banner, verbatim: *"211 Central Serving Toronto and Durham, Peel and York Regions"*.
Operating entity: **Findhelp Information Services**.

It is **NOT** a stock OpenCIOC front end. It is a WordPress site running a plugin called
`dataportal` over Findhelp/CIOC data. `?STerms=` is silently ignored.

| thing | value |
|---|---|
| results (paginated, server-rendered HTML) | `GET /wp-content/plugins/dataportal/ajax-results.php?<query>&lang=en&dpid=0&p=<N>` — **20 records/page** |
| taxonomy children | `POST /wp-content/plugins/dataportal/ajax-topics.php` body `id=<topicid>&dpid=0&lang=en` |
| record | `https://211central.ca/record/<id>/` |
| params | `searchTerms`, `searchLocation`, `latitude`, `longitude`, `sa` (`in`=located near / `area`=**serving** this place), `sd` (radius km, `0`=any), `ss`, `topicPath`, `exct` (1 = exact phrase), `age`, `l` |

### THE CAP — RE-MEASURED FOR PEEL, INDEPENDENTLY. IT IS **500**.
`searchTerms=disability`, Mississauga anchor, `sa=in`, `sd=25` → **exactly 500** ⇒ CAPPED.
Confirms the Toronto measurement (500 = 25 pages × 20) on this instance. Not 145.

### The key methodological improvement over the Toronto run: use `sa=area`, `sd=0`
`sa=area` means "agencies whose **service area** covers this point", and it makes the index print an
explicit **`Serving <place>`** string on every row — i.e. **the catchment, in the source's own words,
for free, on every record**. Measured behaviour of `disability` at the Mississauga anchor:

| mode | sd=5 | sd=10 | sd=15 | sd=25 | sd=50 | sd=0 (any) |
|---|---|---|---|---|---|---|
| `sa=in` (located near) | | | 199 | **500 = CAPPED** | | |
| `sa=area` (serving) | 31 | 64 | 92 | 303 | 385 | **393 — uncapped** |

⇒ **`sa=area&sd=0` is both the semantically correct query for a catchment sweep and the one that
stays under the cap.** All enumeration below uses it.

Because `sa=area&sd=0` returns exactly "everything serving THIS point", Peel needs **three anchors**
(an agency serving only Brampton does not cover Mississauga):
- Mississauga (City Hall) `43.5890, -79.6441`
- Brampton (City Hall) `43.6858, -79.7594`
- Caledon (Caledon East) `43.8663, -79.8697`

**Location must be passed as lat+lng.** `searchLocation` alone silently degrades to province-wide
with an easily-missed `"We could not verify the location you entered"` notice.
