"""One-time: parse data/cedict_ts.u8 (raw CC-CEDICT) into data/cedict.json.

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

LINE_RE = re.compile(r"^(\S+)\s+(\S+)\s+\[([^\]]+)\]\s+/(.+)/\s*$")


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


if __name__ == "__main__":
    main()
