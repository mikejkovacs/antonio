#!/usr/bin/env python3
"""
w1_extract_pool_candidates.py — session W1, 2026-08-21.

Extracts candidate blocks from finder markdown into the 17-column pool-register CSV.

WHY THIS IS A SCRIPT AND NOT AN AGENT. Ottawa's register rebuild was attempted three times by
LLM agents and failed three times — twice to transient API errors, once by finishing silently
incomplete. After all three the file was unchanged at 409 rows and no summary existed. The task
is not a judgement task: the finder brief mandates a FIXED field format
(`- **What it is:** …`, `- **Catchment:** …`), so mapping it into columns is parsing, and
parsing belongs in a script that runs the same way every time and can be re-derived.

WHAT IT DOES NOT DO. It does not decide scope, merge duplicates by judgement, or write a
disposition it cannot justify from the block. Every row it emits carries its source file and
heading in `provenance`, and `proposed_disposition` comes from the finder's own words where the
block states one. **A human or a critic still reads them.** Its job is to make sure nothing the
finders wrote is INVISIBLE — which is exactly what went wrong three times.

    python3 scripts/w1_extract_pool_candidates.py --area ottawa --dry-run
    python3 scripts/w1_extract_pool_candidates.py --area ottawa --append
"""
import argparse
import csv
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COLS = ["cand_id", "name", "kind", "modality", "catchment", "disability_hook", "ages", "cost",
        "route", "urls", "contact", "currency_evidence", "confidence", "already_carried",
        "proposed_disposition", "rationale", "provenance"]

# finder-brief label -> column. The brief fixes these; anything else lands in rationale.
LABELS = {
    "what it is": "rationale", "who runs it": "rationale",
    "which municipality": "catchment", "which municipality/municipalities": "catchment",
    "catchment": "catchment", "disability hook": "disability_hook", "ages": "ages",
    "cost": "cost", "cost / value": "cost", "cost/value": "cost", "value": "cost",
    "how to apply": "route", "route": "route", "urls": "urls", "url": "urls",
    "contact": "contact", "currency evidence": "currency_evidence",
    "confidence": "confidence", "already carried?": "already_carried",
    "already carried": "already_carried", "modality + provenance": "modality",
    "modality": "modality", "new?": "already_carried",
}
# A block is a CANDIDATE only if it carries at least this much of the finder format.
REQUIRED_ANY = {"catchment", "disability_hook", "urls", "contact"}
# A register row whose NAME records a gap, a correction or an unresolved question is not a body.
# Matching a new find against one and concluding "already carried" inverts its meaning: the
# FASD Group of Ottawa was suppressed by O306, "Residual gap — FASD … Ottawa …", a row that
# exists precisely to say no such body had been found. 21 of Ottawa's 451 rows are this shape.
GAP_ROW = re.compile(r'\b(gap|residual|contradiction|absence|unresolved|liveness|correction|'
                     r'site-down|no literal|not in the index)\b', re.I)
META = re.compile(r'\b(correction|corroborat|refut|sub-agent|verified absence|not attempted|'
                  r'could not|the grain|first move|blocks|timestamp|late addition|domain probe|'
                  r'sitemaps|content pages read|client-variation|enumerated|headline measurement|'
                  r'evidence grade|gap-by-gap|three best|dispositions|the rest|named, not|'
                  r'registers named|how the|route in|per-operator|empty results)\b', re.I)


# ⚠ FUNCTION WORDS ONLY. An earlier version also stopped "community", "centre", "services",
# "program", "support", "association" and the area names — and that is what suppressed
# "Durham Community Health Centre", which reduced to the single generic token `health`.
# Rarity weighting in already_present() makes a big stop-list not just unnecessary but harmful:
# a word in half the register already carries almost no weight, whereas STOPPING it discards
# the fact that the candidate contains it at all. Let the data decide what is common.
STOP = {"the", "of", "and", "a", "for", "with", "in", "on", "at", "to", "inc", "ltd"}


def ascii_lower(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def tokens(s):
    """Distinctive words in a name — the ones that make it identifiable.

    ⚠ THIRTEENTH INGEST DEFECT (the Windsor critic, 2026-09-14). `MS Canada — Windsor office`
    reduced to `['canada']` — the two-letter "MS" fell under the length floor — and plain
    containment then found "canada" in "March of Dimes Canada", so a finished, evidenced find
    was suppressed and the dry-run printed a well-formed zero. An UPPERCASE two-letter token in
    the original name is an acronym (MS, CP, DS, OW) and is frequently the entire identifying
    content, so it is kept; everything else keeps the floor of 3.
    """
    low = ascii_lower(s)
    out = [w for w in re.findall(r"[a-z0-9']{3,}", low) if w not in STOP and w not in AREA_STOP]
    acr = [w.lower() for w in re.findall(r"\b[A-Z]{2}\b", s)]
    return acr + out


# Words that identify NOTHING on their own inside an Ontario register: a name whose only
# surviving tokens are these must be matched as a PHRASE, never by containment.
GENERIC = {"canada", "ontario", "windsor", "essex", "county", "region", "regional", "city",
           "town", "township", "services", "service", "community", "centre", "center",
           "association", "society", "program", "programme", "programs", "foundation",
           "office", "windsor-essex", "council", "network", "group", "support", "supports"}


AREA_STOP = set()   # the area's own name — set per run; see set_area_stop()


def set_area_stop(area):
    """Kept as a no-op, deliberately, with the reason attached.

    An earlier version put the AREA NAME in a stop-list, reasoning that 'durham' cannot
    distinguish anything inside Durham's own register. That is true on average and wrong exactly
    where it matters: with `durham` stopped, "Durham Community Health Centre" reduced to
    "Community Health Centre" and matched **Brock** Community Health Centre at 1.00 — two real,
    different organisations whose names differ only by the word that had been removed.

    Rarity weighting already does this job properly and continuously: a word in most rows earns
    almost no weight, but it still COUNTS, so it can still be the thing that separates two
    otherwise identical names. A stop-list is that judgement made once, in advance, for every
    name at once — which is how it deletes the distinguishing word.
    """
    AREA_STOP.clear()


def already_present(name, row_texts):
    """Is this candidate already carried by SOME SINGLE row of the register?

    **A row carries this candidate only if it contains EVERY one of the candidate's
    identifying words.** That is the whole rule. If the candidate has a substantive word no row
    has, no row is this thing.

    ⚠ FOURTH REWRITE, and the previous three were all cleverer and all wrong. The last one
    scored rarity-weighted overlap, and it suppressed "Durham Community Health Centre" against
    "**Brock** Community Health Centre" at 0.90 — because the two names differ by exactly one
    word, that word is a place name, and place names are COMMON in an area's register, so
    rarity weighting scored the only distinguishing token at 0.018 while the three shared
    generic ones carried 0.90 between them.

    That is the lesson worth keeping: **in a register scoped to one area, the word that
    distinguishes two organisations is very often the most common word in the file.** Every
    scheme that weighted words by how unusual they are had this failure built in, and each
    rewrite just moved which pair of names it hit. Plain containment has no opinion about which
    words matter, so it cannot be wrong about which words matter.

    It is strict, and strictness here means duplicates rather than omissions — the trade the
    brief asks for. A duplicate is one row a critic deletes; an omission is a family that never
    hears about a service.
    """
    # FLOOR 3, not 4. At 4, "Autism Dog Services (ADS)" reduced to [autism, services] and was
    # masked by "Autism Spectrum Disorder (ASD) Registry"; "CLL Fee For Service" reduced to the
    # single word [service] and was masked by "Ontario Renovates". Acronyms and short words —
    # `dog`, `ads`, `cll`, `fee` — are frequently the ENTIRE distinguishing content of a name,
    # and a length floor is one more proxy that throws away what identifies the thing.
    t = [w for w in tokens(name) if len(w) >= 2]
    if not t:
        return True
    if all(w in GENERIC for w in t):
        # Bug 13: no token identifies anything — only the whole name can.
        phrase = ascii_lower(re.sub(r"\s+", " ", name)).strip()
        return any(phrase in rt for rt in row_texts)

    def has(w, rt):
        # A short token is matched as a WORD: "ms" is a substring of "programs" and "cp" of
        # "cpp", and substring containment re-suppressed MS Canada the moment the acronym was
        # kept. Longer tokens keep substring containment (plurals, possessives).
        return re.search(r"\b" + re.escape(w) + r"\b", rt) is not None if len(w) <= 3 else w in rt
    return any(all(has(w, rt) for w in t) for rt in row_texts)


CONF_ENUM = ("medium-high", "medium-low", "high", "medium", "low")


def norm_confidence(raw):
    """Map the finder's free-text confidence onto the enum, keeping the qualification.

    Finders write "high — two independent first-party confirmations", which is better than the
    bare word and must not be thrown away; but `low` = does not ship is a GATE, and a gate
    cannot read prose. Returns (enum_value, note_to_preserve_or_None).
    """
    t = re.sub(r'[*_]', '', raw).strip().lower()
    # ⚠ Order matters, and the reversed spellings matter more. Finders write "low-medium" as
    # often as "medium-low"; a plain prefix scan sends "low-medium" to `low`, which is the value
    # that means DOES NOT SHIP. That silently dropped 21 real Ottawa candidates on the first run.
    # A normalisation that can only err should err toward keeping a row in the verification pile.
    for a, bmap in (("low-medium", "medium-low"), ("high-medium", "medium-high")):
        if t.startswith(a):
            return bmap, raw
    for k in CONF_ENUM:
        if t.startswith(k):
            return k, (raw if len(raw) > len(k) + 2 else None)
    if t.startswith("lead"):
        # A lead is not a confidence. It triages as `low`, which does not ship.
        return "low", raw
    return "medium", (raw or None)


def clean_name(head):
    """Trim a finder heading down to the ORGANISATION NAME.

    Rebuilt 2026-08-21 after Durham's pass-2 finder exposed three more failures in it:

    1. **Emoji removal left a double space**, and the "cut at 2+ spaces" tail trim then cut
       THERE — so `1.2 ⭐⭐ CSCHN — Support Services…` became the name `"1.2"`. Nine Niagara
       blocks were reduced to bare section numbers this way. Collapse whitespace AFTER stripping
       emoji, never before.
    2. **Numbered headings** (`1.2 `, `3.7 `, `4. `) are a normal way to write an enumerated
       sweep and were not stripped.
    3. **A generic pre-dash name discards the identifying half.** `Region of Durham — Mobile ID
       and Benefits Access Hubs` cut to `Region of Durham`, which matches half the register, so
       a grep-confirmed-absent find was suppressed as already present. When everything before
       the dash is generic, the name is what comes AFTER it.

    The through-line in all three: this function throws information away, and every bug in it
    has been a case of throwing away the part that identified the thing.
    """
    head = re.sub(r'[⭐⚠✅❌🔴🟡🟢✓✗•⛔🚫❗‼️⭕🔺▶️➡️★☆]', ' ', head)
    head = re.sub(r'\s+', ' ', head).strip()          # collapse AFTER emoji removal (bug 1)
    # Enumerators. Includes LETTER forms — `G. `, `B6. `, `A1.1 ` — which finders use to
    # structure a long sweep and which the numeric-only pattern left glued to the name
    # ("G. Waterloo Region Community Legal Services"). Harmless to matching, since a one-letter
    # token is below the floor, but it produces a register full of names nobody would type.
    # Applied TWICE: `A1.1 ` is a letter enumerator wrapping a numeric one, and a single pass
    # strips `A1.` and leaves the name starting "1 Niagara Regional Native Centre".
    for _ in range(2):
        head = re.sub(r'^(?:P\d+-\d+|PASS\s*\d+|[A-Z]\d{3}\b|[A-Z]\d*(?:\.\d+)*\.|'
                      r'\d+(?:\.\d+)*\.?|\([a-z0-9]+\))\s*[·:.)\]-]*\s*', '', head).strip()
    # LABEL PREFIXES. 44 headings in this wave are written `⭐ CANDIDATE — <name>` or
    # `FINDING 2 — <name>`; the em-dash split then returned the label as the NAME. London's
    # pass-2 finder measured the cost: five real candidates from `08_axes.md` were lost this
    # way, and only 8 of that file's ~40 headings ever reached the register. The label says
    # what the block IS; the name is what comes after it.
    head = re.sub(r'^(?:(?:NEW|EDIT|FIRST|SECOND|THIRD|A|AN|THE)\s+)*'
                  r'(?:CANDIDATE|FINDING|VERIFIED\s+ABSENCE|ABSENCE|LEAD|UPGRADE|RESOLVED)'
                  r'(?:\s+\d+)?\s*[—–:·-]+\s*(?=\S)', '', head, flags=re.I)
    head = re.sub(r'\*+', '', head).strip()

    head = head.lstrip('—–- ').strip()   # the separator left behind by an id prefix
    # Bug 14 (Windsor critic): seven names were cut at an em-dash INSIDE a parenthesis —
    # "(Windsor–Essex — main site)" — so mask parenthesised spans before splitting.
    masked = re.sub(r'\([^)]*\)', lambda m: m.group(0).replace('—', '\x00').replace('–', '\x01'), head)
    parts = [p.replace('\x00', '—').replace('\x01', '–')
             for p in re.split(r'\s+[—–]\s+|\s+-\s+(?=[a-z])', masked)]
    lead = parts[0].strip().rstrip(':,;—–-').strip()
    # Bug 3: if the pre-dash half carries no distinctive word, it cannot identify anything —
    # keep the next segment too rather than suppressing a real find against a generic name.
    if parts[1:] and not [w for w in tokens(lead) if len(w) >= 5]:
        lead = (lead + " — " + parts[1].strip()).strip(' —–-')
    return lead.strip().rstrip(':,;—–-').strip()


# Ordered concept rules, tried in order; first match wins. These REPLACE exact label lookup.
#
# ⚠ THE TENTH AND LARGEST INGEST DEFECT, found by the Niagara critic 2026-08-21. Labels were
# matched by exact string after stripping a trailing parenthetical, and LABELS holds 21 of them.
# The corpus uses **5,483 distinct labels**, and 7,612 of 20,459 label instances — 37% — matched
# nothing. Finders qualify their labels exactly as the brief encourages them to write evidence:
# "catchment, in the source's own words", "disability hook — eligibility, verbatim",
# "which municipalities". Every one of those is the required field, spelt like a person.
#
# The cost was measured on real bodies: Hotel Dieu Shaver, Pathstone Walk-In, Fedcap, SmartStart
# Hub, Niagara Gatekeepers, Work Link and BICR are all fully-written blocks that failed
# REQUIRED_ANY and so were never candidates at all.
#
# Order matters: `disability hook — eligibility, verbatim` must hit the hook rule, not the
# eligibility one.
LABEL_RULES = [
    (r'disability\s*hook|eligibility[, ]*(verbatim|quoted|prose)', "disability_hook"),
    (r'^catchment|^which\s+municipalit|^municipalit|^serves|^service\s*area|^geograph', "catchment"),
    (r'^urls?\b|^links?\b|^web\b|^site\b', "urls"),
    (r'^contact|^phone|^tel\b|^email|^address', "contact"),
    (r'^ages?\b|^age\s*(range|band)', "ages"),
    (r'^cost|^fee|^price|^value\b', "cost"),
    (r'^how\s+to\s+apply|^route\b|^apply\b|^referral|^access\b|^intake', "route"),
    (r'currency|last\s*verified|as\s+of\b|dated', "currency_evidence"),
    (r'^confidence', "confidence"),
    (r'already\s*carried|^new\?|^in\s*`?data|^carried\b', "already_carried"),
    (r'^modality|provenance|^how\s+i\s+found', "modality"),
    (r'^what\s+it\s+is|^who\s+runs|^what\s+the\s+source\s+says|^why\s+it\s+matters|'
     r'^what\s+it\s+adds|^description|^summary|^notes?\b|^quoted\b|^verbatim\b', "rationale"),
]


def map_label(label):
    """Which column does this finder's field label mean? None if it is not a candidate field."""
    t = re.sub(r'\s*\(.*?\)\s*$', '', label.strip().rstrip(':').strip().lower())
    t = re.sub(r'\s+', ' ', t)
    for pat, col in LABEL_RULES:
        if re.search(pat, t):
            return col
    return None


def parse_blocks(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    # ⚠ DEPTH IS 2-4, NOT 3-4. This matched `#{3,4}` until 2026-08-21, and Durham's pass-2
    # finder found what that cost: `08_axes_sub_stigma2.md` is 46 KB of finished, evidenced work
    # on five axes and contributed ZERO rows, because its author wrote every candidate at `##`.
    # The same defect hid ~204 KB across durham, niagara and waterloo — and all of it sat in
    # LATE GAP-CLOSING files, which is the worst possible place to lose findings: the pass whose
    # entire job is catching what earlier passes missed was the pass most likely to be invisible.
    #
    # Widening is safe because depth was never what identified a candidate — REQUIRED_ANY is.
    # A section heading like `## Per axis` carries no `- **Catchment:**` line and is dropped on
    # the fields, exactly as it was before. Depth was a proxy, and a proxy that silently
    # discards work is worse than no filter at all.
    # DEPTH 1-4. `#{2,4}` left a level-1 heading creating no boundary, so a block absorbed
    # everything under the NEXT top-level section: W103, a Woolwich health-centre row, ended up
    # carrying the Community Housing Access Centre's application email and a Sunbeam housing
    # worker's phone number. ANY heading is a boundary — depth was never the question, and every
    # time this script has treated it as one it has been wrong.
    parts = re.split(r'^#{1,4}\s+', text, flags=re.M)[1:]
    for part in parts:
        lines = part.splitlines()
        head = lines[0].strip().strip('*').strip()
        fields = {}
        # ⚠ FIELD VALUES ARE MULTI-LINE, and reading only the label's own line was silently
        # gutting the evidence. Finders write `- **Catchment:**` and then the quoted prose on the
        # lines below, exactly as the brief asks. Measured cost: rows built by this parser were
        # 34-57% EMPTY on catchment / hook / cost / route, against 3-7% for Ottawa's
        # hand-consolidated rows. The critics reported it as "36-53% of the pool unusable on the
        # area's headline field" — the rows existed and the evidence had been thrown away, which
        # is the same defect class as everything else here, one level down.
        cur = None
        for ln in lines[1:]:
            m = re.match(r'^\s*[-*]\s*\*\*(.+?)\*\*:?\s*(.*)$', ln)
            if m:
                cur = map_label(m.group(1))
                if cur:
                    fields.setdefault(cur, []).append(m.group(2).strip())
            elif cur and ln.strip() and not re.match(r'^\s*[-*]\s', ln):
                fields[cur][-1] = (fields[cur][-1] + " " + ln.strip()).strip()
            elif cur and ln.strip():
                fields[cur][-1] = (fields[cur][-1] + " " + ln.strip().lstrip('-* ')).strip()
        for k in fields:
            fields[k] = [re.sub(r'\s+', ' ', v) for v in fields[k]]
        yield head, fields


# ---------------------------------------------------------------- matcher self-test
# The four bugs this script shipped, frozen as probes against a FIXED FIXTURE.
#
# ⚠ The first version of this self-test ran against the LIVE register, and it passed until the
# moment the recovered rows were appended — at which point the confirmed misses were, correctly,
# present, and the test began failing on its own success. A test whose expected answer changes
# when the data changes is measuring the data, not the code. The fixture below reproduces both
# masking traps in eight rows and never moves.
FIXTURE_ROWS = [
    "cheo access team single coordinated door for children's rehab",   # masks "AccessMHA" on
    "cheo extensive needs service integrated coordinated access pathway",  # generic co-occurrence
    "social housing registry of ottawa rent-geared-to-income assistance",  # owns the rare token
    "city of ottawa inclusive recreation fee support and 1:1 staffing",
    "ontario renovates homeowner program city of ottawa delivery",
    "medicalert connect protect ottawa police service",
    "ottawa rotary home parent relief children's respite adult respite",
    "essential health and social supports ehss discretionary benefits",
    "march of dimes canada windsor after stroke group",            # bug 13: a generic token
    "kidney foundation of canada windsor & district chapter",     #   ('canada') masks "MS Canada"
]
# grep-confirmed ABSENT from that fixture — each was suppressed by one of the four bugs.
SELFTEST_MISSING = ["AccessMHA (Regional Coordinated Access)",   # bug 3: flat-blob co-occurrence
                    "City of Ottawa Tenant Support Registry",    # bug 4: rare-token shortcut
                    "Roberts/Smart Centre", "Parents' Lifeline of Eastern Ontario (PLEO)",
                    "Ottawa-Carleton Lifeskills Inc. (OCL)",
                    "MS Canada — Windsor office"]                # bug 13: only generic tokens survive
# present in that fixture — bug 1 re-reported all of these as missing.
SELFTEST_PRESENT = ["City of Ottawa Inclusive Recreation", "Ontario Renovates — Homeowner Program",
                    "MedicAlert Connect Protect", "Ottawa Rotary Home",
                    "Social Housing Registry of Ottawa",
                    "March of Dimes Canada — Windsor After Stroke"]


def selftest():
    bad = []
    for n in SELFTEST_MISSING:
        if already_present(n, FIXTURE_ROWS):
            bad.append(f"SUPPRESSED a candidate absent from the fixture: {n}")
    for n in SELFTEST_PRESENT:
        if not already_present(n, FIXTURE_ROWS):
            bad.append(f"RE-REPORTED a candidate present in the fixture: {n}")
    # bug 14: a dash inside a parenthesis must not cut the name
    probe = clean_name("Windsor Essex Community Health Centre (weCHC — Teen Health site) — programme list")
    if probe != "Windsor Essex Community Health Centre (weCHC — Teen Health site)":
        bad.append(f"TRUNCATED a name at a dash inside parentheses: {probe!r}")
    for line in bad:
        print("  selftest FAIL:", line, file=sys.stderr)
    if bad:
        raise SystemExit(f"matcher self-test failed on {len(bad)} probe(s) — do NOT trust the output")
    print(f"  selftest OK: {len(SELFTEST_MISSING)} absent surfaced, "
          f"{len(SELFTEST_PRESENT)} present suppressed")


# The bite-proof: each historical bug re-introduced, and the self-test must reject it. Run with
# --prove. Recorded honestly — bug 3 (flat blob) in ISOLATION is no longer detectable, because
# the lead-token anchor added for bug 3b already saves AccessMHA whether the register is read
# per-row or flattened. Per-row matching is kept anyway: it is the semantically correct question
# ("is there a row that IS this thing"), and it stops carrying the anchor alone as a single
# point of failure. Claiming this fixture isolates four independent bugs would be the same
# phrasing-vs-behaviour overclaim the golden suite keeps measuring.
def prove():
    orig = already_present
    def strong_of(n):
        return [w for w in tokens(n) if len(w) >= 5] or tokens(n)
    variants = {
        "bug 1 — normalise away program/services/centre before comparing":
            lambda n, rt: (lambda k: bool(k) and any(k in r.replace(" ", "") for r in rt))(
                re.sub(r'[^a-z0-9]+', '', re.sub(
                    r'\b(the|inc|of|and|program|services?|centre|association)\b', ' ', ascii_lower(n)))),
        "bug 2 — keep the whole heading, descriptive tail and all":
            lambda n, rt: orig(n + " a regional coordinated access service centre for ottawa", rt),
        "bug 3b — drop the lead-token anchor":
            lambda n, rt: any(sum(1 for w in strong_of(n) if w in r) >= 2 for r in rt),
        "bug 4 — treat a rare token as decisive":
            lambda n, rt: (any(0 < sum(1 for r in rt if w in r) <= 2
                               for w in strong_of(n) if len(w) >= 6) or orig(n, rt)),
    }
    # Bugs 5-7 are structural, not matcher-scoring, so they are probed against the real
    # register rather than the fixture — each is a one-line assertion about behaviour.
    ok = True
    structural = []
    from pathlib import Path as _P
    # ⚠ FIXTURES, not live data — for the second time. An earlier version of bug 5's probe read
    # the real Ottawa register, and it passed until the FASD row was appended, at which point
    # the row was legitimately present and the probe failed on its own success. That is the
    # identical stateful-test defect already recorded for the matcher self-test, repeated here
    # a few hours later. A probe that reads data the pipeline writes is a probe with an expiry
    # date.
    # O306's real text, verbatim. It contains `fasd`, `ottawa` AND `group` (in "member-group
    # list"), which is exactly why containment matched it and suppressed a genuine find.
    _gap = ("residual gap — fasd, rare disease, tourette ottawa connection site-down, "
            "and ofcp's ottawa member-group list")
    _all = [_gap, "the glebe centre", "some other ottawa body"]
    _bodies = [r for r in _all if not GAP_ROW.search(r)]
    structural.append((
        "bug 5 — a GAP record in the haystack suppresses the very find it records as missing",
        orig("FASD Group of Ottawa", _all) and not orig("FASD Group of Ottawa", _bodies)))
    structural.append((
        "bug 6 — a heading led by a register id is an AMENDMENT, not a new candidate",
        bool(re.match(r'^\s*([A-Z]\d{3})\s*[—–-]\s*\S', "O013 — The Glebe Centre"))))
    structural.append((
        "bug 7 — `##` blocks are parsed (Durham lost 46 KB of work to a `#{3,4}` split)",
        len(list(parse_blocks(_P(__file__).resolve().parent.parent /
                              "notes/w1_pool/durham/findings/08_axes_sub_stigma2.md"))) > 20))
    structural.append((
        "bug 8 — a LABEL prefix (`⭐ CANDIDATE — X`) must not become the name",
        clean_name("⭐ CANDIDATE — Accès Franco-Santé London").lower().startswith("acc")))
    for label, cond in structural:
        print(("  caught: " if cond else "  NOT CAUGHT: ") + label)
        if not cond:
            ok = False
    for label, fn in variants.items():
        globals()["already_present"] = fn
        try:
            selftest()
            print(f"  NOT CAUGHT: {label}", file=sys.stderr)
            ok = False
        except SystemExit:
            print(f"  caught: {label}")
    globals()["already_present"] = orig
    if not ok:
        raise SystemExit("the self-test does not bite on every historical bug")
    print("  all historical bugs rejected by the self-test")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--area", required=False, default="ottawa")
    ap.add_argument("--append", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--refresh", action="store_true",
                    help="re-parse the corpus and back-fill empty fields on EXISTING rows "
                         "(matched by provenance). Never overwrites a non-empty value.")
    ap.add_argument("--reconcile", action="store_true",
                    help="RE-DERIVE the parsed fields on existing rows from today's parser. "
                         "Overwrites, unlike --refresh. Safe only while no human or verifier has "
                         "edited the register.")
    ap.add_argument("--prove", action="store_true",
                    help="re-introduce each historical bug and require the self-test to reject it")
    ap.add_argument("--pool-dir", default="notes/w1_pool",
                    help="the wave's pool directory (W1: notes/w1_pool; W2: notes/w2_pool)")
    a = ap.parse_args()
    if a.prove:
        import io, contextlib
        with contextlib.redirect_stdout(io.StringIO()):
            pass
        prove()
        return 0

    pool = ROOT / a.pool_dir
    fdir = pool / a.area / "findings"
    reg = pool / a.area / f"{a.area}_pool_v2.csv"
    if not reg.exists():
        alt = pool / a.area / f"{a.area}_pool.csv"
        reg = alt if alt.exists() else reg
    # BOOTSTRAP. Ottawa is the only area whose sweeps were ever consolidated; the other four ran
    # their finder passes and produced no register at all. Building the first one here is the
    # right call rather than a fifth delegated consolidation — three attempts at Ottawa's are
    # what proved that job is parsing wearing a judgement costume.
    bootstrap = not reg.exists()
    rows = [] if bootstrap else list(csv.DictReader(reg.open(encoding="utf-8")))
    if bootstrap:
        print(f"{a.area}: NO REGISTER — bootstrapping {reg.name} from {len(list(fdir.glob('*.md')))} finder files")
    # ⚠ MATCH THE NAME FIELD, not the whole row. Including `rationale` and `provenance` in the
    # haystack meant every Durham row mentioned "Durham" somewhere in its prose, so
    # "Durham Community Health Centre" matched **Brock** Community Health Centre on all four
    # words — three shared generic ones plus "durham" picked up out of Brock's rationale. The
    # question this function asks is "is there a row that IS this thing", and a row IS what its
    # NAME says; its rationale is commentary about the area, not an identity claim. `urls` is
    # kept because a shared domain genuinely does identify the same body.
    row_texts = [ascii_lower(r["name"] + " " + r.get("urls", "")) for r in rows
                 if not GAP_ROW.search(r["name"])]
    # IDEMPOTENCE BY CONSTRUCTION, and not by name. Excluding gap rows from the haystack (right,
    # for matching) meant a gap-shaped row could never be recognised as already appended, so it
    # re-appended on EVERY run — a genuine infinite-append loop, caught only because two areas
    # refused to converge. Names are for judging whether two things are the same thing;
    # `provenance` (file :: heading) is an exact identity for a block already extracted.
    extracted = {r.get("provenance", "") for r in rows if r.get("provenance")}
    seen = []
    selftest()   # fixture-based, so it runs for every area and never depends on register state

    set_area_stop(a.area)
    prefix = a.area[0].upper()
    nxt = max((int(r["cand_id"][1:]) for r in rows), default=0) + 1

    if a.reconcile:
        # ⚠ OVERWRITES, and that is the point. Rows extracted under earlier parser versions kept
        # whatever those versions produced, and --refresh deliberately never overwrites — so a
        # row could carry field content from a DIFFERENT block entirely. W103 was the worked
        # example: a Woolwich health-centre row whose `route` and `contact` held the Community
        # Housing Access Centre's application email and a Sunbeam housing worker's direct line,
        # because a level-1 heading created no block boundary in an older parser. Today's parser
        # yields no fields for that block at all.
        #
        # Only the PARSED columns are touched — never name, confidence, rationale or disposition,
        # which carry human and normalisation decisions. And this is only safe while nothing has
        # been hand-edited: run it before verification verdicts are merged back, never after.
        PARSED = ["catchment", "disability_hook", "ages", "cost", "route", "urls", "contact",
                  "currency_evidence", "modality"]
        cur = {}
        for path in sorted(fdir.glob("*.md")):
            for head, f in parse_blocks(path):
                cur[f"{path.name} :: {head[:160]}"] = f
        touched = fields_changed = 0
        for r in rows:
            f = cur.get(r.get("provenance", ""))
            if f is None:
                continue                      # v1-consolidation rows: no block to re-derive from
            changed = False
            for c in PARSED:
                want = " · ".join(f.get(c, []))[:4000].strip()
                if want != (r.get(c) or "").strip():
                    r[c] = want; fields_changed += 1; changed = True
            touched += changed
        with reg.open("w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=COLS, lineterminator="\n")
            w.writeheader(); w.writerows(rows)
        print(f"{a.area}: reconciled {fields_changed} field(s) across {touched} row(s)")
        return 0

    if a.refresh:
        # Back-fill only. A row's existing value is never overwritten — a human or a later pass
        # may have corrected it, and a re-parse must not silently undo that.
        parsed = {}
        for path in sorted(fdir.glob("*.md")):
            for head, f in parse_blocks(path):
                parsed[f"{path.name} :: {head[:160]}"] = f
        filled = 0
        for r in rows:
            f = parsed.get(r.get("provenance", ""))
            if not f:
                continue
            for col, vals in f.items():
                if col in r and not (r[col] or "").strip():
                    v = " · ".join(vals).strip()
                    if v:
                        r[col] = v[:4000]; filled += 1
        with reg.open("w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=COLS, lineterminator="\n")
            w.writeheader(); w.writerows(rows)
        print(f"{a.area}: back-filled {filled} empty field(s) across {len(rows)} rows")
        return 0

    new = []
    # PER-FILE DIAGNOSTICS. Requested by London's pass-2 finder after it measured that
    # `08_axes.md` had ~40 headings and produced 6 rows with nothing surfacing the discrepancy.
    # A file that parses many headings and emits nothing is the signature of every defect this
    # script has had — wrong heading depth, a label prefix eating the name, over-matching. It
    # should be visible without anyone going looking for it.
    diag = []
    for path in sorted(fdir.glob("*.md")):
        n_head = n_new = n_field = 0
        for head, f in parse_blocks(path):
            n_head += 1
            if not (REQUIRED_ANY & set(f)):
                continue
            n_field += 1
            # META must not kill a heading that NAMES something. Fourteen real candidates were
            # being discarded because their heading happened to contain "enumerated",
            # "correction" or "could not" — e.g. "Victim Services of Waterloo Region" and
            # "Niagara Regional Native Centre". A block with a name plus a meta word is a
            # candidate someone annotated; a block that is ONLY a meta word is a section
            # heading. Judge on what is LEFT after the meta words are removed.
            if META.search(head):
                residue = tokens(META.sub(" ", clean_name(head)))
                if len(residue) < 2:
                    continue
            name = clean_name(head)
            # A heading that is only register-id arithmetic ("O020 + O315") is a MERGE NOTE the
            # finder wrote about rows already in the pool, not a new candidate.
            if re.fullmatch(r'[OA-Z]?\d{2,4}(\s*[+&,/]\s*[OA-Z]?\d{2,4})+', name.strip()):
                continue
            prov = f"{path.name} :: {head[:160]}"
            if prov in extracted:
                continue
            if len(name) < 6 or already_present(name, row_texts):
                continue
            extracted.add(prov)
            if already_present(name, seen):
                continue
            seen.append(ascii_lower(name))
            row = {c: "" for c in COLS}
            row["cand_id"] = f"{prefix}{nxt:03d}"
            nxt += 1
            row["name"] = name
            row["kind"] = "resource"
            for col, vals in f.items():
                row[col] = " · ".join(vals)[:4000]
            conf, note = norm_confidence(row["confidence"])
            row["confidence"] = conf
            if note:
                row["rationale"] = (row["rationale"] + f" [finder's confidence note: {note}]").strip()
            row["proposed_disposition"] = "VERIFY-FIRST"
            # `O013 — The Glebe Centre (incl. Abbotsford House)` amends O013; it is not a new
            # body. The enumerator strip removed the id and left a name whose extra words
            # ("Abbotsford", "House") no row contained, so it surfaced as new. Read the id
            # BEFORE it is stripped.
            m_amend = re.match(r'^\s*([A-Z]\d{3})\s*[—–-]\s*\S', head)
            if m_amend:
                row["kind"] = "amendment"
                row["proposed_disposition"] = f"AMEND-{m_amend.group(1)}"
            row["provenance"] = prov
            n_new += 1
            row["rationale"] = ("EXTRACTED MECHANICALLY by w1_extract_pool_candidates.py after "
                                "three failed agent rebuilds left these invisible. " + row["rationale"])[:4000]
            new.append(row)

        diag.append((path.name, n_head, n_field, n_new))

    # A file is SILENT if it has never contributed a single row to the register — not merely if
    # this run added nothing, which is the normal state once a file has been harvested. Measured
    # against provenance, so it survives re-runs. This is the signature every defect in this
    # script has produced: `08_axes.md` held ~40 headings and five real candidates and had put
    # nothing in the register, because a label prefix was eating every name.
    # Read BOTH provenance formats. This script writes `file.md :: heading`, but Ottawa's
    # original 409 rows came from the v1 consolidation and write `file.md § heading; file2.md §
    # …`. Splitting only on " :: " made all seven of Ottawa's pass-1 files look as though they
    # had never contributed, when in fact they are the source of most of the register. A
    # diagnostic that cries wolf on the largest area is worse than no diagnostic.
    contributed = set()
    for r in rows:
        contributed.update(re.findall(r'[\w./-]+\.md', r.get("provenance", "") or ""))
    # Only files with FIELDED blocks. A `*_hunt.md` record legitimately has many headings and
    # no candidate fields; reporting those buried the three Ottawa files that genuinely hold
    # 16, 16 and 6 fielded blocks and have put nothing in the register.
    silent = [d for d in diag if d[2] >= 3 and d[0] not in contributed]
    if silent:
        print(f"  ⚠ {len(silent)} file(s) hold 3+ candidate-shaped blocks and have NEVER "
              f"contributed a row. Either genuinely all-duplicate, or invisible:")
        for name, h, fld, _ in sorted(silent, key=lambda d: -d[2])[:10]:
            print(f"      {h:>4} headings ({fld:>3} with candidate fields)   {name}")
    print(f"{a.area}: register has {len(rows)} rows; extractor found {len(new)} candidate blocks "
          f"not represented in it")
    # ⚠ Print EVERY row. An earlier version showed the first 80 and elided the rest, and that
    # elision twice made a working matcher look broken during verification: a name that HAD
    # surfaced sat past the cut, so grepping the output said "suppressed". A tool that hides
    # part of its answer will eventually be trusted about the part it hid.
    for r in new:
        tag = "" if r["kind"] != "amendment" else f"  [{r['proposed_disposition']}]"
        print(f"   {r['cand_id']}  {r['name'][:70]}{tag}")
    if a.append and new:
        exists = reg.exists()
        with reg.open("a" if exists else "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=COLS, lineterminator="\n")
            if not exists:
                w.writeheader()
            w.writerows(new)
        print(f"\nappended {len(new)} rows to {reg.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
