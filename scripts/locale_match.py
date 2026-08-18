#!/usr/bin/env python3
"""
locale_match.py — the harness's mirror of web/lib/locale.ts.

The golden gate compares a full-context arm against a sharded arm. If the harness picked
slices by different rules than production does, the gate would grade a system nobody
ships. So this module is a deliberate, line-for-line mirror of the runtime matcher, over
the SAME generated table (web/prompt/locale_matcher.json) — and
scripts/check_locale_parity.py runs both implementations over a shared fixture file and
fails on any divergence. Change one, change the other, or CI stops you.

(Mirroring rather than importing is forced by the language boundary: the runtime is
TypeScript on Vercel, the harness is Python. The parity check is what makes the
duplication safe.)

Since session S1 this mirrors three things rather than one: which slices attach, what to
SAY when none can (the recognised-but-unserved and ambiguous cases), and the fuzzy pass
that catches a speech-to-text mangling of a municipality name. The reasoning for each lives
in web/lib/locale.ts — read it there rather than restating it here, so the two cannot drift
in their explanations either.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARTIFACT = ROOT / "web" / "prompt" / "locale_matcher.json"

_artifact = None
_pattern = None
_pool = None


def _load() -> dict:
    global _artifact
    if _artifact is None:
        _artifact = json.loads(ARTIFACT.read_text(encoding="utf-8"))
    return _artifact


def normalize(text: str) -> str:
    """Identical to normalize() in web/lib/locale.ts and build_locale_matcher.py."""
    text = text.replace("’", "").replace("'", "")
    text = re.sub(r"[‐-―\-/]+", " ", text)
    return re.sub(r"\s+", " ", text).strip().lower()


def _all_tokens() -> list:
    """Every matchable token: covered, recognised-but-unserved, and ambiguous alike."""
    a = _load()
    return list(a["tokens"]) + list(a["uncovered_tokens"]) + list(a["excluded_ambiguous"])


def _token_pattern():
    global _pattern
    if _pattern is None:
        tokens = sorted(_all_tokens(), key=lambda t: (-len(t), t))
        _pattern = re.compile(r"\b(?:" + "|".join(re.escape(t) for t in tokens) + r")\b")
    return _pattern


def _in_place_position(norm: str, start: int) -> bool:
    """Is the token at `start` where a place name goes? Either it follows a place cue
    ("in", "near", "we live in"…) or it opens a short bare answer — the same test
    `_best_fuzzy` has always applied, now shared with the exact path."""
    before = norm[:start].split()
    if not before:
        return len(norm.split()) <= BARE_ANSWER_MAX_WORDS
    return _bare(before[-1]) in PLACE_CUES


def tokens_in_text(text: str) -> list:
    """Every token this text names, longest-first, in order of appearance.

    CUE-GATED TOKENS are the exception: a bare name that is also an ordinary word or a common
    personal name ("Maple", "Scott", "Rugby") counts only in a place position. Without this the
    exact path fires on prose — "we tapped the maple trees" was attaching York's slice — and the
    old answer was to delete the name, which cost a Maple family their own local tier to stop
    somebody else's maple syrup. The distinction is easy; we just were not making it."""
    art = _load()
    cue_required = art.get("cue_required", {})
    norm = normalize(text or "")
    out = []
    for m in _token_pattern().finditer(norm):
        tok = m.group(0)
        if tok in cue_required and not _in_place_position(norm, m.start()):
            continue
        out.append(tok)
    return out


def areas_in_text(text: str) -> list:
    """Every covered area named in one piece of text, in canonical slice order."""
    art = _load()
    found = {art["tokens"][t] for t in tokens_in_text(text) if t in art["tokens"]}
    return [s for s in art["area_slugs"] if s in found]


def detect_areas(turns: list) -> list:
    """The slices to attach for a conversation. `turns` = [{"role": "user"|"assistant",
    "content": str}, ...]. A user turn contributes every area it names; an assistant turn
    contributes only when it names exactly one (see web/lib/locale.ts for why)."""
    art = _load()
    found = set()
    for turn in turns:
        areas = areas_in_text(turn.get("content", ""))
        if turn.get("role") == "assistant" and len(areas) != 1:
            continue
        found.update(areas)
    return [s for s in art["area_slugs"] if s in found]


# ── fuzzy matching for voice ────────────────────────────────────────────────────────

def _bare(s: str) -> str:
    """The fuzzy comparison form: letters and digits only. Exact matching uses word
    boundaries so punctuation never reaches it; fuzzy compares raw spans of what the family
    wrote, where a trailing full stop is three percentage points of similarity."""
    return re.sub(r"[^a-z0-9]", "", s)


def _trim(s: str) -> str:
    """The same span with only its outer punctuation removed, for quoting back to the model."""
    return re.sub(r"^[^a-z0-9]+|[^a-z0-9]+$", "", s)


def _edit_distance(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        row = [i] + [0] * len(b)
        for j in range(1, len(b) + 1):
            row[j] = min(prev[j] + 1, row[j - 1] + 1,
                         prev[j - 1] + (0 if a[i - 1] == b[j - 1] else 1))
        prev = row
    return prev[len(b)]


def _similarity(a: str, b: str) -> float:
    """Similarity on the SPACE-STRIPPED forms — the whole trick for speech-to-text."""
    x, y = _bare(a), _bare(b)
    if not x or not y:
        return 0.0
    return 1 - _edit_distance(x, y) / max(len(x), len(y))


def _fuzzy_pool() -> list:
    global _pool
    if _pool is None:
        minimum = _load()["fuzzy"]["min_token_chars"]
        _pool = [t for t in _all_tokens() if len(_bare(t)) >= minimum]
    return _pool


# Words a place name follows — see web/lib/locale.ts PLACE_CUES for why this is the second
# half of the false-attach guard and not decoration.
PLACE_CUES = {"in", "at", "near", "from", "outside", "around", "by", "to", "into", "toward",
              "towards", "live", "lives", "lived", "living", "moved", "moving", "reside",
              "resides", "residing", "of"}
BARE_ANSWER_MAX_WORDS = 3


def _best_fuzzy(text: str):
    """The best near-miss in one piece of text, or None."""
    fuzzy = _load()["fuzzy"]
    words = [w for w in normalize(text).split(" ") if w]
    candidates = _fuzzy_pool()
    best = None

    for n in range(1, fuzzy["max_words"] + 1):
        for i in range(0, len(words) - n + 1):
            in_place_position = ((i > 0 and _bare(words[i - 1]) in PLACE_CUES)
                                 or (i == 0 and len(words) <= BARE_ANSWER_MAX_WORDS))
            if not in_place_position:
                continue
            phrase = " ".join(words[i:i + n])
            wrote = _bare(phrase)
            if len(wrote) < fuzzy["min_token_chars"]:
                continue
            top = second = 0.0
            top_token = ""
            for t in candidates:
                tl = len(_bare(t))
                if abs(tl - len(wrote)) > max(2, round(len(wrote) * 0.25)):
                    continue
                s = _similarity(phrase, t)
                if s > top:
                    second, top, top_token = top, s, t
                elif s > second:
                    second = s
            if top >= fuzzy["propose"] and (best is None or top > best["score"]):
                best = {"token": top_token, "score": top, "runner_up": second,
                        "wrote": _trim(phrase)}
    return best


# ── the signal ──────────────────────────────────────────────────────────────────────

PREAMBLE = "[Location note — from the system, not from the family. "
NO_LOCAL_NAMING = ("No slice is attached for that place, so you hold NO local data for it: "
                   "name no local program, organization, office, phone number or address for "
                   "it, including one you recall from general knowledge. Naming the place to "
                   "ASK about it is right; naming its programs is not. ")

ANSWER_FIRST = ("Answer the federal and provincial question fully FIRST, then ask this in "
                "the same message.]")


def _place_list(tokens: list) -> list:
    places = _load()["places"]
    out = []
    for t in tokens:
        for p in places.get(t, []):
            if p not in out:
                out.append(p)
    return out


def _join(parts: list) -> str:
    if len(parts) <= 1:
        return parts[0] if parts else ""
    return "; ".join(parts[:-1]) + "; or " + parts[-1]


def detect_locale(turns: list) -> dict:
    """{"areas": [...], "signal": str|None} — the mirror of detectLocale()."""
    a = _load()
    areas = detect_areas(turns)
    if areas:
        return {"areas": areas, "signal": None}

    user_turns = [t for t in turns if t.get("role") == "user"]
    for turn in reversed(user_turns):
        named = tokens_in_text(turn.get("content", ""))

        ambiguous = [t for t in named if t in a["excluded_ambiguous"]]
        if ambiguous:
            return {"areas": areas, "signal": (
                PREAMBLE
                + f'"{ambiguous[0]}" names more than one place in Ontario: '
                + f'{_join(_place_list([ambiguous[0]]))}. Ask which one they mean by NAMING '
                + "the places, never by asking which region they are in. "
                + NO_LOCAL_NAMING
                + ANSWER_FIRST)}

        unserved = [t for t in named if t not in a["tokens"]]
        if unserved:
            return {"areas": areas, "signal": (
                PREAMBLE
                + f"they have named {_join(_place_list(unserved))}. That is a real Ontario "
                + "municipality, and you have NO local tier for it — no municipal programs, "
                + "no local organizations, no local geography. Say so plainly, answer the "
                + "federal and provincial layer in full, and route locally by TYPE plus the "
                + "provincial front door. Never invent a local program, office or phone "
                + "number for it.]")}

    last = user_turns[-1].get("content", "") if user_turns else ""
    hit = _best_fuzzy(last)
    if hit:
        named = _join(_place_list([hit["token"]]))
        clear = (hit["score"] >= a["fuzzy"]["attach"]
                 and hit["score"] - hit["runner_up"] >= a["fuzzy"]["runner_up_gap"])
        slug = a["tokens"].get(hit["token"])
        if clear and slug:
            return {"areas": [slug], "signal": None}
        return {"areas": areas, "signal": (
            PREAMBLE
            + f'"{hit["wrote"]}" is not a place name we recognise, but it is close to '
            + f"{named}. This may be a speech-to-text mangling. ASK whether that is what "
            + "they meant — do not assume it. "
            + NO_LOCAL_NAMING
            + ANSWER_FIRST)}

    return {"areas": areas, "signal": None}
