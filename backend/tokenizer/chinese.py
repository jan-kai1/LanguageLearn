"""jieba tokenizer for Chinese text."""

from pathlib import Path

import jieba

USERDICT_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "jieba_userdict.txt"

if not USERDICT_PATH.exists():
    raise FileNotFoundError(
        f"{USERDICT_PATH} not found. Run scripts/parse_cedict.py to generate it "
        "(requires data/cedict_ts.u8 — see the Setup Sequence in CLAUDE.md)."
    )
jieba.load_userdict(str(USERDICT_PATH))


def tokenize(text: str) -> list[str]:
    return [token for token in jieba.cut(text) if token.strip()]