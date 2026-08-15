"""One-time: parse data/cedict_ts.u8 (raw CC-CEDICT) into data/cedict.json.

Also emits data/jieba_userdict.txt — multi-character CC-CEDICT words (idioms,
set phrases) given a high frequency so jieba segments them as single tokens
instead of splitting them into shorter sub-words it already knows.

CC-CEDICT line format:
    traditional simplified [pin1 yin1] /definition 1/definition 2/.../

Lines starting with '#' are comments and are skipped.
"""

import json
import re
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
SRC_PATH = DATA_DIR / "cedict_ts.u8"
OUT_PATH = DATA_DIR / "cedict.json"
USERDICT_OUT_PATH = DATA_DIR / "jieba_userdict.txt"

LINE_RE = re.compile(r"^(\S+)\s+(\S+)\s+\[([^\]]+)\]\s+/(.+)/\s*$")

# Words at or above this length are treated as idioms/set phrases worth
# forcing as a single jieba token; jieba's own default dictionary already
# handles 1-2 character words well.
USERDICT_MIN_LENGTH = 3
USERDICT_FREQ = 100000


def parse_line(line: str) -> dict | None:
    match = LINE_RE.match(line.strip())
    if not match:
        return None
    traditional, simplified, pinyin, defs = match.groups()
    definitions = [d.strip() for d in defs.split("/") if d.strip()]
    return {
        "traditional": traditional,
        "simplified": simplified,
        "pinyin": pinyin,
        "definitions": definitions,
    }


def main() -> None:
    if not SRC_PATH.exists():
        raise FileNotFoundError(
            f"{SRC_PATH} not found. Download it from https://cc-cedict.org/wiki/start "
            "before running this script."
        )

    entries_by_word: dict[str, list[dict]] = {}

    with open(SRC_PATH, encoding="utf-8") as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue
            entry = parse_line(line)
            if entry is None:
                continue
            for key in (entry["simplified"], entry["traditional"]):
                entries_by_word.setdefault(key, []).append(entry)

    OUT_PATH.write_text(
        json.dumps(entries_by_word, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Parsed {sum(len(v) for v in entries_by_word.values())} entries "
          f"for {len(entries_by_word)} words -> {OUT_PATH}")

    userdict_words = sorted(w for w in entries_by_word if len(w) >= USERDICT_MIN_LENGTH)
    USERDICT_OUT_PATH.write_text(
        "\n".join(f"{word} {USERDICT_FREQ}" for word in userdict_words) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {len(userdict_words)} words -> {USERDICT_OUT_PATH}")


if __name__ == "__main__":
    main()
