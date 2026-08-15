"""fugashi (MeCab) tokenizer for Japanese text."""

from fugashi import Tagger

_tagger: Tagger | None = None


def _get_tagger() -> Tagger:
    global _tagger
    if _tagger is None:
        _tagger = Tagger()
    return _tagger


def tokenize(text: str) -> list[str]:
    return [word.surface for word in _get_tagger()(text) if word.surface.strip()]