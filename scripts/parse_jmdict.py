"""One-time: parse data/JMdict_e.gz (raw JMdict XML) into data/jmdict.json.

JMdict entry structure (simplified):
    <entry>
      <k_ele><keb>kanji form</keb></k_ele>
      <r_ele><reb>kana reading</reb></r_ele>
      <sense>
        <pos>&v1;</pos>
        <gloss>English gloss</gloss>
      </sense>
    </entry>

Entity references like &v1; are declared in JMdict's internal DTD subset, so
the standard library's expat-backed ElementTree parser resolves them without
any extra configuration.
"""

import gzip
import json
import xml.etree.ElementTree as ET
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
SRC_PATH = DATA_DIR / "JMdict_e.gz"
OUT_PATH = DATA_DIR / "jmdict.json"


def parse_entry(entry: ET.Element) -> dict:
    kanji = [k.findtext("keb") for k in entry.findall("k_ele")]
    readings = [r.findtext("reb") for r in entry.findall("r_ele")]

    senses = []
    for sense_el in entry.findall("sense"):
        pos = [p.text for p in sense_el.findall("pos") if p.text]
        glosses = [
            g.text
            for g in sense_el.findall("gloss")
            if g.text and g.get("{http://www.w3.org/XML/1998/namespace}lang") in (None, "eng")
        ]
        if glosses:
            senses.append({"pos": pos, "glosses": glosses})

    return {"kanji": kanji, "readings": readings, "senses": senses}


def main() -> None:
    if not SRC_PATH.exists():
        raise FileNotFoundError(
            f"{SRC_PATH} not found. Download it from "
            "https://www.edrdg.org/wiki/index.php/JMdict-EDICT_Dictionary_Project "
            "before running this script."
        )

    entries_by_word: dict[str, list[dict]] = {}
    entry_count = 0

    with gzip.open(SRC_PATH, "rb") as f:
        for _, elem in ET.iterparse(f, events=("end",)):
            if elem.tag != "entry":
                continue

            parsed = parse_entry(elem)
            entry_count += 1

            for word in [*parsed["kanji"], *parsed["readings"]]:
                if word:
                    entries_by_word.setdefault(word, []).append(parsed)

            elem.clear()

    OUT_PATH.write_text(
        json.dumps(entries_by_word, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Parsed {entry_count} entries for {len(entries_by_word)} words -> {OUT_PATH}")


if __name__ == "__main__":
    main()
