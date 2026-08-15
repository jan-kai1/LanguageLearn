"""Single entry point for dictionary lookups. Routes on language."""

from dictionary.providers import cedict, jmdict


def lookup(word: str, lang: str) -> dict | None:
    if lang == "zh":
        return cedict.lookup(word)
    elif lang == "ja":
        return jmdict.lookup(word)
    else:
        raise ValueError(f"Unsupported language: {lang}")
