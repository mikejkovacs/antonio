#!/usr/bin/env python3
"""
build_projected_ontario_names.py — build the SIDE fixture that lets us measure locale-name
collisions at FULL Ontario coverage before we onboard the areas that would cause them
(`notes/spec_ontario_expansion_prereqs.md` §5.2 / risk R4).

It writes `scripts/fixtures/projected_ontario_crosswalk.csv` — a PROJECTION of what
`data/geography_crosswalk.csv` would contain at 47 service areas. **It is deliberately NOT
in `data/`**: nothing here renders into a served artifact, and adding rows to `data/`
would change the bytes every user reads. The only consumer is
`scripts/measure_locale_collisions.py`.

SOURCES (all fetched live; re-run to refresh, and re-record the dates in
`notes/ontario_wave_manifest.md`):
  MCCSS   ontario.ca/page/service-system-managers-child-care-and-early-years-programs
          — the authoritative list of the 47 service system managers (37 CMSM + 10 DSSAB)
            and the municipalities each one serves.
  MMAH    data.ontario.ca dataset `municipalities` — the 444 municipalities with their
          municipal status (single/lower/upper tier) and geographic area (county/district).
  MMAH    data.ontario.ca dataset `municipal-restructuring-activity-summary-table` — the
          amalgamation record since 1997, which is where FORMER municipality names come from.
  StatCan table 98-10-0002-01 (2021 Census, population and dwelling counts by census
          subdivision) — populations.

WHY MMAH IS THE NAME AUTHORITY AND MCCSS IS THE ASSIGNMENT AUTHORITY. The MCCSS page's own
municipality lists carry pre-amalgamation names (Haileybury, New Liskeard, Michipicoten,
Dymond) and a handful of typos ("Smith Falls", "Fort Francis", "North Algona-Wilbeforce").
So municipality NAMES and their tiering come from MMAH, and the municipality -> service
system manager ASSIGNMENT comes from MCCSS, joined through MMAH's geographic area. Two
geographic areas are split between two SSMs and are declared below.

WHAT THIS PROJECTION IS NOT. The former-municipality aliases here are amalgamation-record
names only. The six areas we have actually onboarded carry hand-curated neighbourhood and
former-village aliases too (Bramalea, Churchill Meadows, Jackson's Point — 26 of them for
Toronto alone), which no province-wide dataset publishes. The projection therefore
UNDERSTATES the token population of the 41 un-onboarded areas, and every collision count
derived from it is a LOWER BOUND.
"""
import argparse
import csv
import io
import json
import re
import sys
import unicodedata
import urllib.request
import zipfile
from collections import defaultdict
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "scripts" / "fixtures" / "projected_ontario_crosswalk.csv"
CACHE = ROOT / "scripts" / "fixtures" / ".source_cache"

MCCSS_URL = "https://www.ontario.ca/page/service-system-managers-child-care-and-early-years-programs"
MMAH_MUNIS_URL = ("https://data.ontario.ca/dataset/62e83cbc-0731-4d66-abdc-2f2b31bcd76c/resource/"
                  "6783a586-6b05-4a73-9663-e60a6963c91e/download/municipalities_-_en_2026-0526.csv")
MMAH_RESTRUCTURING_URL = ("https://data.ontario.ca/dataset/bf2d2076-409c-4e50-b085-da7a039695c4/resource/"
                          "389bb315-fe73-45a8-8e82-7ab880c1d737/download/"
                          "municipal_restructuring_activity_summary_table_.csv")
STATCAN_URL = "https://www150.statcan.gc.ca/n1/tbl/csv/98100002-eng.zip"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/120 Safari/537.36"}

TYPES = ["City", "Town", "Township", "Village", "Municipality", "County",
         "United Counties", "Regional Municipality", "District Municipality"]

# The two geographic areas that are SPLIT between two service system managers. Everywhere
# else, one geographic area maps to exactly one SSM.
SPLIT_AREAS = {
    "Algoma": ("District of Sault Ste. Marie Social Services Administration Board",
               {"Sault Ste. Marie", "Prince"},
               "Algoma District Services Administration Board"),
    "Sudbury": ("City of Greater Sudbury", {"Greater Sudbury"},
                "Manitoulin-Sudbury District Services Board"),
}
# MCCSS lists Toronto by its five pre-1998 boroughs, so name-voting finds nothing; and bare
# "Hamilton" ties, because County of Northumberland contains a Township of Hamilton.
AREA_SSM_OVERRIDE = {"Toronto": "City of Toronto", "Hamilton": "City of Hamilton"}

# MMAH municipality name -> StatCan census-subdivision name, where the two disagree.
CSD_ALIAS = {
    "tarbutt": "tarbutt and tarbutt additional",
    "the nation municipality": "the nation",
    "prince edward": "prince edward county",
    "mattice val cate": "mattice val cote",   # this row ships double-encoded in the MMAH export
}
# (municipality, geographic area) -> census-division code, for a bare name two CSDs share.
CD_DISAMBIG = {("Hamilton", "Hamilton"): "25", ("Hamilton", "Northumberland"): "14"}

# The AREA short name and slug for each of the 47. The slug is the slice filename and the
# locale matcher's value, so it is a naming DECISION, not something to derive from a legal
# name like "District of Timiskaming Social Services Administration Board".
AREA_NAMES = {
    "City of Toronto": ("Toronto", "toronto"),
    "City of Hamilton": ("Hamilton", "hamilton"),
    "Regional Municipality of Peel": ("Peel", "peel"),
    "Regional Municipality of Halton": ("Halton", "halton"),
    "Regional Municipality of York": ("York", "york"),
    "County of Simcoe": ("Simcoe", "simcoe"),
    "City of Ottawa": ("Ottawa", "ottawa"),
    "Regional Municipality of Durham": ("Durham", "durham"),
    "Regional Municipality of Waterloo": ("Waterloo", "waterloo"),
    "City of London": ("London", "london"),
    "Regional Municipality of Niagara": ("Niagara", "niagara"),
    "City of Windsor": ("Windsor", "windsor"),
    "County of Wellington": ("Wellington", "wellington"),
    "City of Greater Sudbury": ("Greater Sudbury", "greater_sudbury"),
    "City of Kingston": ("Kingston", "kingston"),
    "The City of Peterborough": ("Peterborough", "peterborough"),
    "City of Brantford": ("Brantford", "brantford"),
    "County of Hastings": ("Hastings", "hastings"),
    "Thunder Bay District Social Services Administration Board": ("Thunder Bay", "thunder_bay"),
    "County of Lambton": ("Lambton", "lambton"),
    "County of Oxford": ("Oxford", "oxford"),
    "Norfolk County": ("Norfolk", "norfolk"),
    "City of Cornwall": ("Cornwall", "cornwall"),
    "County of Renfrew": ("Renfrew", "renfrew"),
    "United Counties of Leeds & Grenville": ("Leeds and Grenville", "leeds_grenville"),
    "Municipality of Chatham-Kent": ("Chatham-Kent", "chatham_kent"),
    "County of Grey": ("Grey", "grey"),
    "City of Kawartha Lakes": ("Kawartha Lakes", "kawartha_lakes"),
    "United Counties of Prescott & Russell": ("Prescott and Russell", "prescott_russell"),
    "City of St. Thomas": ("St. Thomas", "st_thomas"),
    "County of Northumberland": ("Northumberland", "northumberland"),
    "City of Stratford": ("Stratford", "stratford"),
    "District of Nipissing Social Services Administration Board": ("Nipissing", "nipissing"),
    "County of Lanark": ("Lanark", "lanark"),
    "District of Sault Ste. Marie Social Services Administration Board": ("Sault Ste. Marie", "sault_ste_marie"),
    "District of Cochrane Social Services Administration Board": ("Cochrane", "cochrane"),
    "County of Bruce": ("Bruce", "bruce"),
    "County of Lennox & Addington": ("Lennox and Addington", "lennox_addington"),
    "District Municipality of Muskoka": ("Muskoka", "muskoka"),
    "County of Dufferin": ("Dufferin", "dufferin"),
    "County of Huron": ("Huron", "huron"),
    "District of Parry Sound Social Services Administration Board": ("Parry Sound", "parry_sound"),
    "Kenora District Services Board": ("Kenora", "kenora"),
    "Algoma District Services Administration Board": ("Algoma", "algoma"),
    "District of Timiskaming Social Services Administration Board": ("Timiskaming", "timiskaming"),
    "Manitoulin-Sudbury District Services Board": ("Manitoulin-Sudbury", "manitoulin_sudbury"),
    "Rainy River District Social Services Administration Board": ("Rainy River", "rainy_river"),
}

DSSAB_TOKENS = ("Services Administration Board", "Services Board")

# The restructuring record's Party Municipalities column is not exclusively place names: it
# also names the upper-tier bodies that were dissolved ("Hamilton-Wentworth, Region") and
# describes partial transfers ("westerly half of Nanticoke"). Neither is something a family
# writes as where they live, so neither becomes a locale token.
def IS_A_PLACE_NAME(name: str) -> bool:
    low = fold(name)   # folded, so quoting ("Westerly 'half' of Nanticoke") can't hide a token
    if re.search(r"\b(region|regional municipality|county|united counties|district)\b", low):
        return False
    return not re.search(r"\b(half|part|portion|remainder|balance)\s+of\b", low)


# Amalgamation survivors that were LATER RENAMED. The restructuring table records
# amalgamations and annexations but not name changes, so a chain like
# "Smith, Twp; Ennismore, Twp" -> "Smith-Ennismore" dead-ends at a name no municipality
# holds today, and every former name hanging off it is silently lost. One declared entry
# per survivor, each verified against the MMAH municipality list — folded keys on both sides.
RENAMED_AFTER_AMALGAMATION = {
    "bathurst burgess sherbrooke": "tay valley",
    "campbellford seymour": "trent hills",
    "campbellford seymour percy hastings": "trent hills",
    "cavan millbrook north monaghan": "cavan monaghan",
    "galway cavendish and harvey": "trent lakes",
    "georgian highlands": "meaford",
    "sherborne stanhope mcclintock livingstone lawrence and nightingale": "algonquin highlands",
    "smith ennismore": "selwyn",
    "townships of stafford and pembroke": "laurentian valley",
}


# The six service areas Layer 1 already covers.
COVERED_SLUGS = ("hamilton", "toronto", "peel", "halton", "york", "simcoe")


# ───────────────────────────── helpers ─────────────────────────────

def fold(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace("’", "'").replace("&", "and").replace("\xa0", " ")
    s = re.sub(r"[‐-―\-/]+", " ", s)
    s = re.sub(r"[^a-z0-9 ]", "", s.lower())
    return re.sub(r"\s+", " ", s).strip()


def strip_type(name):
    n = unescape(re.sub(r"<[^>]+>", "", name)).replace("\xa0", " ").strip()
    m = re.match(r"^(.*),\s*(.+?)\s+of$", n)
    if m:
        return m.group(1).strip(), m.group(2).strip()
    for t in sorted(TYPES, key=len, reverse=True):
        if n.startswith(t + " of "):
            return n[len(t) + 4:].strip(), t
    return n, ""


def fetch(url, name, binary=False):
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / name
    if not path.exists():
        sys.stderr.write(f"  fetching {url}\n")
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=120) as r:
            path.write_bytes(r.read())
    return path.read_bytes() if binary else path.read_text(encoding="utf-8-sig", errors="replace")


# ───────────────────────────── sources ─────────────────────────────

def load_mccss():
    """[{ssm, type, listed:[...]}] straight off the ontario.ca page."""
    html = fetch(MCCSS_URL, "mccss.html")
    out = []
    for b in re.split(r'<li class="column margin-top-16-!">', html)[1:]:
        m = re.search(r"<h4>(.*?)</h4>", b, re.S)
        if not m:
            continue
        name = unescape(re.sub(r"<[^>]+>", "", m.group(1))).replace("\xa0", " ").strip()
        mu = re.search(r'<ul class="margin-left-24-!">(.*?)</ul>', b, re.S)
        listed = []
        if mu:
            for li in re.findall(r"<li>(.*?)</li>", mu.group(1), re.S):
                s = unescape(re.sub(r"<[^>]+>", "", li)).replace("\xa0", " ")
                s = re.sub(r"\s+", " ", s).strip()
                if s:
                    listed.append(s)
        out.append({"ssm": name, "listed": listed,
                    "type": "DSSAB" if any(t in name for t in DSSAB_TOKENS) else "CMSM"})
    if len(out) != 47:
        raise SystemExit(f"MCCSS page yielded {len(out)} service system managers, expected 47 — "
                         f"the page layout changed; re-read it before trusting anything downstream.")
    return out


def load_munis():
    """The 444, with status and geographic area."""
    text = fetch(MMAH_MUNIS_URL, "on_munis.csv")
    out = []
    for r in csv.DictReader(io.StringIO(text)):
        raw = r["Municipality"]
        try:                       # a few rows in the MMAH export are double-encoded UTF-8
            raw = raw.encode("latin-1").decode("utf-8")
        except (UnicodeEncodeError, UnicodeDecodeError):
            pass
        bare, typ = strip_type(raw)
        out.append({"name": bare, "designation": typ,
                    "status": r["Municipal status"].strip(),
                    "geo_area": r["Geographic area"].strip()})
    if len(out) != 444:
        sys.stderr.write(f"  NOTE: MMAH list has {len(out)} municipalities (was 444 on 2026-08-12)\n")
    return out


def load_csd_populations():
    """folded census-subdivision name -> [{cd, pop}], Ontario only."""
    blob = fetch(STATCAN_URL, "statcan_98100002.zip", binary=True)
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        name = next(n for n in z.namelist() if n.endswith(".csv") and "MetaData" not in n)
        text = z.read(name).decode("utf-8-sig")
    col = "Population and dwelling counts (13): Population, 2021 [1]"
    by_name = defaultdict(list)
    for r in csv.DictReader(io.StringIO(text)):
        if not r["DGUID"].startswith("2021A00053"):
            continue
        rec = {"name": r["GEO"], "cd": r["DGUID"][-7:][2:4], "pop": int(r[col] or 0)}
        by_name[fold(r["GEO"])].append(rec)
        # Bilingual census names use a SPACED slash ("Greater Sudbury / Grand Sudbury").
        # An unspaced slash is a compound name (Guelph/Eramosa) and must not be split.
        if " / " in r["GEO"]:
            for part in r["GEO"].split(" / "):
                by_name[fold(part)].append(rec)
    return by_name


def load_former_names(current_folded, area_of_folded, status_of_folded=None):
    """(current municipality folded, geographic area) -> sorted former names, from the
    amalgamation record. The geographic area is part of the key because two current
    municipalities share the folded name "hamilton" — the single-tier City and a township
    in Northumberland — and attaching the City's former names (Ancaster, Dundas, Stoney
    Creek…) to BOTH would manufacture collisions that do not exist.

    `status_of_folded` (folded name -> {municipal status}) is what breaks that same tie
    when the restructuring row's own Geographic Area is a name the province has since
    retired — "Hamilton-Wentworth (former)" matches neither surviving Hamilton. The
    amalgamation row states the survivor's NEW MUNICIPAL STATUS, and the City is single-tier
    while the township is lower-tier, so the status settles it. Without this the 2001
    Hamilton amalgamation resolved to nothing and Ancaster, Dundas, Stoney Creek,
    Flamborough and Glanbrook were silently dropped — five names families actually write."""
    text = fetch(MMAH_RESTRUCTURING_URL, "on_restructuring.csv")
    suffix = re.compile(r",?\s*(City|Town|Township|Twp|Village|Vlg|Municipality|Muni|County|"
                        r"United Counties|Regional Municipality|District Municipality|Borough)\.?$", re.I)
    prefix = re.compile(r"^(The\s+)?(City|Town|Township|Village|Municipality|County|United Counties|"
                        r"Regional Municipality|District Municipality|Borough)\s+of\s+", re.I)

    def strip_designation(s):
        s = re.sub(r"\(.*?\)", "", s).strip().strip(".")
        return suffix.sub("", prefix.sub("", s).strip()).strip()

    rows = sorted(csv.DictReader(io.StringIO(text)), key=lambda r: r["Effective Date"])
    edges, edge_area, edge_status, display = {}, {}, {}, {}
    for r in rows:
        kind = r["Type of Restructuring"]
        if "malgam" not in kind and "Incorporation" not in kind:
            continue
        # the New Municipal Name cell can carry gazette/amending notes on their own lines
        lines = [ln for ln in r["New Municipal Name"].split("\n")
                 if ln.strip() and "amending order" not in ln.lower()]
        if not lines:
            continue
        new = strip_designation(re.split(r"\(", lines[-1])[0])
        if not new or new.lower() == "no change":
            continue
        nk = fold(new)
        parties = [p for p in re.split(r";", r["Party Municipalities"]) if p.strip()]
        if len(parties) == 1 and "/" in r["Party Municipalities"]:
            parties = r["Party Municipalities"].split("/")
        for p in parties:
            pk = fold(strip_designation(p))
            if pk and pk != nk:
                edges[pk] = nk
                edge_area[pk] = r["Geographic Area"].strip()
                edge_status[pk] = r["New Municipal Status"].strip()
                # Keep the province's own capitalisation. The matcher folds case anyway, but
                # this column is also read by humans and rendered into the served slice, and
                # "ancaster" in a file of proper nouns reads as a data error.
                display.setdefault(pk, strip_designation(p).strip())

    def resolve(k):
        seen = set()
        while k not in current_folded and k not in seen:
            seen.add(k)
            if k in RENAMED_AFTER_AMALGAMATION:
                k = RENAMED_AFTER_AMALGAMATION[k]
            elif k in edges:
                k = edges[k]
            else:
                break
        if k in current_folded:
            return k
        # a multi-party name that never became a municipality on its own ("west perth
        # municipality of west perth") still usually CONTAINS the survivor's name — and the
        # containment runs the other way just as often ("the nation" -> "the nation
        # municipality", "norfolk" -> "norfolk county"), so test both directions.
        hits = [c for c in current_folded if (c in k or k in c) and len(c) > 5]
        return max(hits, key=len) if hits else None

    aliases, dropped = defaultdict(set), []
    for former, target in edges.items():
        if former in current_folded:
            continue               # the name survived; it is not a former name
        t = resolve(target)
        if not t:
            dropped.append(former)
            continue
        # pick the geographic area: the restructuring row's own, when it is one of the
        # areas that folded name exists in; otherwise the only one.
        candidate_areas = area_of_folded.get(t, set())
        area = edge_area.get(former, "")
        if area not in candidate_areas and len(candidate_areas) > 1 and status_of_folded:
            # The row's own geographic area is retired ("Hamilton-Wentworth (former)"), so
            # fall back to the survivor's declared new status — see the docstring.
            want = edge_status.get(former, "").lower().replace("-", " ")
            by_status = {a for a in candidate_areas
                         if want and want in status_of_folded.get((t, a), "").lower()}
            if len(by_status) == 1:
                area = next(iter(by_status))
        if area not in candidate_areas:
            area = next(iter(candidate_areas)) if len(candidate_areas) == 1 else None
        if area is None:
            dropped.append(former)
            continue
        if not IS_A_PLACE_NAME(display.get(former, former)):
            dropped.append(former)
            continue
        aliases[(t, area)].add(display.get(former, former))
    return aliases, dropped


# ───────────────────────────── assembly ─────────────────────────────

def build():
    mccss = load_mccss()
    munis = load_munis()
    pops = load_csd_populations()

    # 1. population per municipality
    cd_of_area, votes = {}, defaultdict(lambda: defaultdict(int))
    for m in munis:
        if m["status"] == "Upper Tier":
            continue
        c = pops.get(CSD_ALIAS.get(fold(m["name"]), fold(m["name"])), [])
        if len(c) == 1:
            votes[m["geo_area"]][c[0]["cd"]] += 1
    for a, v in votes.items():
        cd_of_area[a] = max(v, key=v.get)

    for m in munis:
        m["population_2021"] = None
        if m["status"] == "Upper Tier":
            continue      # a container; its lower tiers carry the population
        cands = pops.get(CSD_ALIAS.get(fold(m["name"]), fold(m["name"])), [])
        fixed = CD_DISAMBIG.get((m["name"], m["geo_area"]))
        if fixed:
            cands = [c for c in cands if c["cd"] == fixed]
        if len(cands) > 1 and cd_of_area.get(m["geo_area"]):
            cands = [c for c in cands if c["cd"] == cd_of_area[m["geo_area"]]] or cands
        if len(cands) == 1:
            m["population_2021"] = cands[0]["pop"]
        else:
            sys.stderr.write(f"  NO POPULATION: {m['name']} ({m['geo_area']})\n")

    # 2. municipality -> service system manager, via the geographic area
    listed_in = defaultdict(set)
    for s in mccss:
        for raw in s["listed"]:
            listed_in[fold(strip_type(raw)[0])].add(s["ssm"])
    area_ssm = {}
    for area in sorted({m["geo_area"] for m in munis}):
        if area in SPLIT_AREAS:
            continue
        if area in AREA_SSM_OVERRIDE:
            area_ssm[area] = AREA_SSM_OVERRIDE[area]
            continue
        hits = defaultdict(int)
        for m in munis:
            if m["geo_area"] == area:
                for s in listed_in.get(fold(m["name"]), ()):
                    hits[s] += 1
        if not hits:
            raise SystemExit(f"geographic area {area!r} matched no service system manager")
        area_ssm[area] = max(hits, key=hits.get)
    for m in munis:
        if m["geo_area"] in SPLIT_AREAS:
            a, names, b = SPLIT_AREAS[m["geo_area"]]
            m["ssm"] = a if m["name"] in names else b
        else:
            m["ssm"] = area_ssm[m["geo_area"]]
        m["area_short"], m["area_slug"] = AREA_NAMES[m["ssm"]]

    # 3. former names
    current = {fold(m["name"]) for m in munis}
    area_of_folded = defaultdict(set)
    status_of_folded = {}
    by_key = {}
    for m in munis:
        area_of_folded[fold(m["name"])].add(m["geo_area"])
        status_of_folded[(fold(m["name"]), m["geo_area"])] = m["status"]
        by_key[(fold(m["name"]), m["geo_area"])] = m
    aliases, dropped = load_former_names(current, area_of_folded, status_of_folded)
    for key, names in aliases.items():
        if key in by_key:
            by_key[key]["former_municipalities"] = sorted(names)
            # The UNMERGED amalgamation-record names, kept separately because the live
            # merge below folds in hand-curated aliases for the six covered areas. The
            # spine (data/geography_crosswalk.csv) is built from THIS column: it is the
            # published record, and nothing in it was typed by hand.
            by_key[key]["former_municipalities_mmah"] = sorted(names)
        else:
            dropped.extend(names)

    # The six areas we have actually onboarded carry hand-curated neighbourhood and
    # former-village aliases the province publishes nowhere (Bramalea, Churchill Meadows,
    # Jackson's Point). Fold the REAL crosswalk in for those, so the "today" arm of the
    # measurement is the live token set and not a thinner projection of it.
    live_crosswalk = ROOT / "data" / "geography_crosswalk.csv"
    merged = 0
    with live_crosswalk.open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            for m in munis:
                if (fold(m["name"]) != fold(r["municipality"])
                        or m["area_slug"] not in COVERED_SLUGS):
                    continue
                extra = [a.strip() for a in (r["former_municipalities"] or "").split("|") if a.strip()]
                if extra:
                    m["former_municipalities"] = sorted(set(m.get("former_municipalities", [])) | set(extra))
                    merged += len(extra)
    sys.stderr.write(f"  merged {merged} curated aliases from data/geography_crosswalk.csv\n")
    sys.stderr.write(f"  former names resolved: {sum(len(v) for v in aliases.values())} "
                     f"onto {len(aliases)} municipalities; {len(dropped)} unresolved and dropped\n")

    # The formal upper-tier NAME for each lower-tier municipality ("County of Northumberland"),
    # built from the upper-tier rows in the same snapshot rather than from the bare geographic
    # area — the crosswalk's `upper_tier` column carries the legal name, not the county label.
    upper = {m["geo_area"]: m for m in munis if m["status"] == "Upper Tier"}
    for m in munis:
        u = upper.get(m["geo_area"]) if m["status"] == "Lower Tier" else None
        m["upper_tier"] = f"{u['designation']} of {u['name']}" if u else ""

    return mccss, munis


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh", action="store_true", help="ignore the local source cache")
    args = ap.parse_args()
    if args.refresh and CACHE.exists():
        for p in CACHE.iterdir():
            p.unlink()

    mccss, munis = build()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["municipality", "designation", "municipal_status", "geographic_area",
                    "upper_tier", "service_system_manager", "ssm_type", "area_short",
                    "area_slug", "population_2021", "former_municipalities",
                    "former_municipalities_mmah"])
        types = {s["ssm"]: s["type"] for s in mccss}
        for m in sorted(munis, key=lambda m: (m["area_slug"], m["name"])):
            w.writerow([m["name"], m["designation"], m["status"], m["geo_area"],
                        m["upper_tier"], m["ssm"],
                        types[m["ssm"]], m["area_short"], m["area_slug"],
                        m["population_2021"] if m["population_2021"] is not None else "",
                        "|".join(m.get("former_municipalities", [])),
                        "|".join(m.get("former_municipalities_mmah", []))])

    areas = defaultdict(int)
    for m in munis:
        areas[m["area_slug"]] += m["population_2021"] or 0
    sys.stderr.write(
        f"\nWrote {OUT.relative_to(ROOT)} — {len(munis)} municipalities, {len(areas)} service areas, "
        f"{sum(len(m.get('former_municipalities', [])) for m in munis)} former names, "
        f"{sum(areas.values()):,} people.\n")


if __name__ == "__main__":
    main()
