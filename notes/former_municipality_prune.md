# The former-municipality prune — S1 step 2

**Decided 2026-08-14 (owner decision 4), applied 2026-08-17 in session S1.**

## The rule

> Keep a place name only if the place was **its own incorporated municipality** before
> amalgamation. Drop everything else.

That is a checkable fact about Ontario, not a judgement about how well known a name is.
It exists because E0d measured a blind re-derivation of Halton's neighbourhood aliases
recovering **11 of 28** — the class of name that failed is subdivisions, and subdivisions are
not published anywhere, so they will fail every time. What the rule leaves is a lookup.

**Result: 233 live aliases → 46 kept, 187 dropped.**

## What the rule counts as a municipality, and what it does not

The research surfaced one distinction repeatedly and it decides most of the hard cases: a
**police village** was not a municipality. It was a service district inside a township with
a board of trustees and no corporate existence of its own. Ontario abolished the last of
them with the regional restructurings. So Malton, Unionville, Oak Ridges, Hawkestone and
Thornton are all dropped despite being named "village" in ordinary speech — they were never
parties to an amalgamation, they were absorbed by the township they already sat in.

Wikipedia's Mississauga article states the general case plainly for a whole township:
*"none of them (save for the larger enclave communities of Port Credit and Streetsville)
were incorporated."*

Two names are kept on a reading rather than a bare fact, and both are declared here so a
later session can overturn them without re-doing the research:

- **York** (Toronto) — a real former municipality, and the one former-municipality name that
  collides with a live area's *current* name. It stays in the data and the collision is
  settled by `AMBIGUOUS_TOKEN_RESOLUTIONS`, which resolves the token to **York Region**
  (owner decision 2026-08-14). See `scripts/build_locale_matcher.py`.
- **Old Toronto** — a retronym. The municipality was the *City of Toronto* until 1998; "Old
  Toronto" is what people call it now. The place passes the rule; only the wording is
  informal. Kept because it routes to `toronto` and can collide with nothing.

## The decision table

Sources are per municipality. Where a source names the parties to an amalgamation, that
list IS the answer — an amalgamation is between municipalities.

| Municipality | Kept | Dropped | Source |
|---|---|---|---|
| Hamilton | Dundas · Ancaster · Stoney Creek · Flamborough · Glanbrook | — | MMAH restructuring record, 2001-01-01 amalgamation row (machine-derived) |
| Toronto | North York · Scarborough · Etobicoke · East York · York · Old Toronto · Weston · Mimico · New Toronto · Long Branch · Leaside | Willowdale · Downsview · Don Mills · Agincourt · Malvern · Guildwood · Rexdale · The Kingsway · Mount Dennis · Thorncliffe Park · Parkdale · Cabbagetown · Riverdale · North York Centre · Scarborough Town Centre | MMAH record (1998) + [Municipality of Metropolitan Toronto](https://en.wikipedia.org/wiki/Municipality_of_Metropolitan_Toronto) for the 13 members of 1954 and the seven abolished in 1967 |
| Mississauga | Port Credit · Streetsville | Malton *(police village)* · Cooksville · Clarkson · Meadowvale · Erindale · Lakeview · Dixie · Lorne Park · Sheridan · Lisgar · Churchill Meadows | [Mississauga](https://en.wikipedia.org/wiki/Mississauga) |
| Brampton | — | Bramalea · Snelgrove · Heart Lake · Springdale · Mount Pleasant · Castlemore · Huttonville | [Brampton](https://en.wikipedia.org/wiki/Brampton) — 1974 parties were Brampton, Chinguacousy Twp, Toronto Gore Twp |
| Caledon | Bolton · Caledon East | Caledon Village · Inglewood · Alton · Palgrave · Cheltenham · Mayfield West · Mono Mills | [Caledon](https://en.wikipedia.org/wiki/Caledon,_Ontario) — "the villages of Bolton and Caledon East and Albion Township" |
| Oakville | Bronte | Kerr Village · Glen Abbey · Palermo · Sheridan · Clearview · Falgarwood | [Trafalgar Township Historical Society](https://tths.ca/our-history) — "the Township, the Village of Bronte and the Town of Oakville in 1962" |
| Burlington | — | Aldershot · Roseland · Tyandaga · Alton Village · Brant Hills · Headon Forest | [Burlington](https://en.wikipedia.org/wiki/Burlington,_Ontario) — 1958 annexed Nelson Twp and Aldershot, the latter *"formerly a part of East Flamborough Township"* |
| Milton | — | Old Milton · Bronte Meadows · Dempsey · Coates · Beaty · Scott · Harrison · Willmott | [Milton](https://en.wikipedia.org/wiki/Milton,_Ontario) — all post-1980 subdivisions |
| Halton Hills | Georgetown · Acton | Glen Williams · Stewarttown · Limehouse · Norval · Ballinafad | [Halton Hills](https://en.wikipedia.org/wiki/Halton_Hills) — Georgetown, Acton, Esquesing Twp; the rest are *"hamlets and rural clusters"* |
| Vaughan | Woodbridge | Maple · Thornhill · Kleinburg · Concord | [Vaughan](https://en.wikipedia.org/wiki/Vaughan) — "the township merged with the Village of Woodbridge" |
| Markham | Markham Village | Unionville *(police village)* · Thornhill · Milliken · Cornell · Berczy Village · Cathedraltown · Box Grove · Cachet · Buttonville | [Markham Village](https://en.wikipedia.org/wiki/Markham_Village) (incorporated 1873); [Unionville](https://en.wikipedia.org/wiki/Unionville,_Ontario) — a police village abolished with the other nine in York County at the 1971 reorganization |
| Richmond Hill | — | Oak Ridges *(police village)* · Jefferson · Mill Pond · Bayview Hill | [Oak Ridges](https://en.wikipedia.org/wiki/Oak_Ridges,_Ontario) — "a separate police village", "an unincorporated community" |
| King | — | King City · Nobleton · Schomberg · Pottageville · Kettleby · Lloydtown · Ansnorveldt · Laskay · Snowball | [King](https://en.wikipedia.org/wiki/King,_Ontario) — incorporated 1850 as the Township of King; 1971 changed its boundaries, not its parties |
| East Gwillimbury | Holland Landing · Mount Albert · Queensville | Sharon · River Drive Park · Brown Hill · Holt · Ravenshoe | [East Gwillimbury](https://en.wikipedia.org/wiki/East_Gwillimbury) + [The Canadian Encyclopedia](https://www.thecanadianencyclopedia.ca/en/article/east-gwillimbury) — 1971 amalgamated the township with the villages of Holland Landing, Mount Albert and Queensville |
| Georgina | Sutton | Keswick · Sutton West · Pefferlaw · Jackson's Point · Belhaven · Baldwin · Virginia · Port Bolster · Udora · Willow Beach | [Georgina](https://en.wikipedia.org/wiki/Georgina,_Ontario) — "the Village of Sutton, the Township of Georgina, and the Township of North Gwillimbury" |
| Whitchurch-Stouffville | Stouffville | Ballantrae · Musselman's Lake · Gormley | [Stouffville](https://en.wikipedia.org/wiki/Stouffville) — "In 1877, Stouffville became an incorporated village" |
| Clearview | Stayner · Creemore · Sunnidale | New Lowell · Nottawa · Duntroon · Glen Huron · Singhampton · Brentwood · Avening · Dunedin · Maple Valley | [Clearview](https://en.wikipedia.org/wiki/Clearview,_Ontario) — "the Town of Stayner, the Village of Creemore and the Townships of Nottawasaga and Sunnidale" |
| New Tecumseth | Alliston · Beeton · Tottenham · Tecumseth | — | [New Tecumseth](https://en.wikipedia.org/wiki/New_Tecumseth) — all four named with incorporation dates |
| Bradford West Gwillimbury | Bradford | Bond Head · Coulson's Hill · Newton Robinson · Deerhurst · Green Valley | [Bradford West Gwillimbury](https://en.wikipedia.org/wiki/Bradford_West_Gwillimbury) — "the former Town of Bradford … Townships of West Gwillimbury and Tecumseth" |
| Springwater | Elmvale · Hillsdale | Midhurst · Minesing · Phelpston · Anten Mills | [Springwater](https://en.wikipedia.org/wiki/Springwater,_Ontario) — "Flos and Vespra Townships, together with the Villages of Elmvale and Hillsdale" |
| Oro-Medonte | Oro · Medonte | Hawkestone *(police village, incorporated 1922)* · Shanty Bay · Craighurst · Horseshoe Valley · Warminster · Moonstone · Edgar · Crown Hill · Rugby | [Oro-Medonte](https://en.wikipedia.org/wiki/Oro-Medonte) — names Hawkestone as a police village outright |
| Severn | Coldwater | Washago · Westshore · Port Severn · Severn Bridge · Cumberland Beach · Marchmont · Fesserton · Ardtrea | [Severn](https://en.wikipedia.org/wiki/Severn,_Ontario) — "the village of Coldwater with the townships of Matchedash and Orillia" |
| Tay | Victoria Harbour · Port McNicoll | Waubaushene · Waverley | [Tay](https://en.wikipedia.org/wiki/Tay,_Ontario) — "the Villages of Port McNicoll and Victoria Harbour were amalgamated with Tay" |
| Innisfil | Cookstown | Alcona · Lefroy · Stroud · Sandy Cove · Gilford · Belle Ewart · Churchill | [Innisfil](https://en.wikipedia.org/wiki/Innisfil) — "Cookstown … became an incorporated village in 1962" |
| Essa | — | Angus · Thornton *(police village)* · Baxter · Utopia · Ivy · Egbert | [Essa](https://en.wikipedia.org/wiki/Essa,_Ontario) — "Essa and Thornton Police Village were merged" |
| Adjala-Tosorontio | — | Everett · Lisle · Loretto · Hockley · Rosemont · Colgan · Glencairn · Keenansville · Tioga | [Adjala-Tosorontio](https://en.wikipedia.org/wiki/Adjala-Tosorontio) — "merged the townships of Adjala and Tosorontio", no villages |
| Ramara | — | Brechin · Atherley · Uptergrove · Lagoon City · Longford Mills · Sebright · Udney · Washago · Bayshore Village | [Ramara](https://en.wikipedia.org/wiki/Ramara) — "the townships of Rama … and Mara", no villages |
| Tiny | — | Lafontaine · Perkinsfield · Wyevale · Wyebridge · Toanche · Balm Beach | [Tiny](https://en.wikipedia.org/wiki/Tiny,_Ontario) — Tiny separated *from* nothing and absorbed nothing |
| Wasaga Beach | — | Allenwood · Wasaga Sands · Beachwood | [Wasaga Beach](https://en.wikipedia.org/wiki/Wasaga_Beach) — 1974 incorporation annexed beaches from three townships, no municipalities |
| Collingwood | — | Craigleith | Not a party to any amalgamation; a hamlet on the Blue Mountains boundary |
| Newmarket · Aurora · Midland · Penetanguishene | — | *(carried none)* | — |

## What the prune COSTS, measured

Every dropped name is a family who could type it and be recognised yesterday, and cannot
today. The five worth the owner's attention, largest first — all of them the Malton class
the relief valve was written for (a large community that was never its own municipality):

| Dropped name | Where | Roughly |
|---|---|---|
| **Bramalea** | Brampton | Canada's first satellite community; ~100,000 people in the planning district |
| **Keswick** | Georgina | the largest community in Georgina, ~25,000 |
| **Malton** | Mississauga | ~40,000, named in the plan itself as the class example |
| **Aldershot** | Burlington | a named GO station and everyday Burlington place name |
| **King City** | King | the largest settlement in King Township — and King's ONLY reachable form today, because bare "King" is 4 characters and excluded as a risky bare alias. After the prune a King family reaches the York slice only by writing "King Township" or "Township of King" |

**King City WAS re-admitted (owner decision 2026-08-17), before the gate ran.** The other four were
not. The distinction is not how well known the name is — it is whether the rule's own safety net
exists. The prune is survivable because a dropped name almost always sits inside a municipality
whose CURRENT name families also write: a Keswick family says "Georgina", a Malton family says
"Mississauga", an Aldershot family says "Burlington". **King City had no such fallback** — bare
"King" is four characters and excluded as a risky bare alias, so the prune left the Township of
King with no everyday name at all, and a family had to write "King Township" to reach their own
area. Waiting for the log there means waiting while nobody can reach the municipality.

The re-admission lives in `RE_ADMITTED_NAMES` in `scripts/build_locale_matcher.py`, deliberately
NOT in the crosswalk's `former_municipalities` column — that column means "this place was its own
incorporated municipality", and King City was not one. Writing it there would corrupt the rule and
get the name re-pruned by the next person who applies it.

**The other four are NOT re-admitted.** The relief valve is empty at ship by design (plan step 2):
re-admission comes from measured frequency in the no-match log, never from argument — and
the no-match signal shipped in this same session is what makes them measurable. E2's demand
review reads the log.

## What was NOT added

The same research turned up real former municipalities we do not carry: Chinguacousy, Toronto
Gore, Albion, Nelson, Trafalgar, Esquesing, Nassagaweya, North Gwillimbury, Whitchurch, Flos,
Vespra, Matchedash, Mara, Rama, Adjala, Tosorontio, Nottawasaga, Swansea, Forest Hill. They
pass the rule and they are deliberately left out of this session: adding names is not what
S1 was asked for, none of them is a regression against today's behaviour (we never had
them), and each one is new collision surface to measure. They are written down here so an
onboarding session can pick them up cheaply rather than re-derive them.
