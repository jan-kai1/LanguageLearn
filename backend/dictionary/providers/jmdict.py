"""JMdict lookup (ja). Loads the parsed JSON once and queries in memory."""

import json
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent.parent.parent / "data" / "jmdict.json"

_entries: dict[str, list[dict]] | None = None


def _load() -> dict[str, list[dict]]:
    global _entries
    if _entries is None:
        if not DATA_PATH.exists():
            raise FileNotFoundError(
                f"{DATA_PATH} not found. Run scripts/parse_jmdict.py to generate it "
                "(requires data/JMdict_e.gz — see the Setup Sequence in CLAUDE.md)."
            )
        with open(DATA_PATH, encoding="utf-8") as f:
            _entries = json.load(f)
    return _entries


def lookup(word: str) -> dict | None:
    """Look up a Japanese word in JMdict. Returns None if not found."""
    entries = _load().get(word)
    if not entries:
        return None

    pos_tags: list[str] = []
    definitions: list[str] = []
    for entry in entries:
        for sense in entry["senses"]:
            for pos in sense["pos"]:
                if pos not in pos_tags:
                    pos_tags.append(pos)
            for gloss in sense["glosses"]:
                if gloss not in definitions:
                    definitions.append(gloss)

    reading = entries[0]["readings"][0] if entries[0]["readings"] else word

    return {
        "word": word,
        "reading": reading,
        "pos": ", ".join(pos_tags),
        "definitions": definitions,
        "examples": [],
        "source": "jmdict",
    }
