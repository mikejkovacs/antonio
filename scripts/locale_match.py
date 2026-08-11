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
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARTIFACT = ROOT / "web" / "prompt" / "locale_matcher.json"

_artifact = None
_pattern = None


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


def _token_pattern():
    global _pattern
    if _pattern is None:
        tokens = sorted(_load()["tokens"], key=lambda t: (-len(t), t))
        _pattern = re.compile(r"\b(?:" + "|".join(re.escape(t) for t in tokens) + r")\b")
    return _pattern


def areas_in_text(text: str) -> list:
    """Every covered area named in one piece of text, in canonical slice order."""
    art = _load()
    found = {art["tokens"][m.group(0)] for m in _token_pattern().finditer(normalize(text or ""))}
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
