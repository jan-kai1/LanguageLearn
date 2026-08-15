"""CC-CEDICT lookup (zh). Loads the parsed JSON once and queries in memory."""

import json
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent.parent.parent / "data" / "cedict.json"

_entries: dict[str, list[dict]] | None = None


def _load() -> dict[str, list[dict]]:
    global _entries
    if _entries is None:
        if not DATA_PATH.exists():
            raise FileNotFoundError(
                f"{DATA_PATH} not found. Run scripts/parse_cedict.py to generate it "
                "(requires data/cedict_ts.u8 — see the Setup Sequence in CLAUDE.md)."
            )
        with open(DATA_PATH, encoding="utf-8") as f:
            _entries = json.load(f)
    return _entries


def lookup(word: str) -> dict | None:
    """Look up a Chinese word in CC-CEDICT. Returns None if not found."""
    entries = _load().get(word)
    if not entries:
        return None

    definitions = []
    for entry in entries:
        for definition in entry["definitions"]:
            if definition not in definitions:
                definitions.append(definition)

    return {
        "word": word,
        "reading": entries[0]["pinyin"],
        "pos": "",
        "definitions": definitions,
        "examples": [],
        "source": "cedict",
    }
