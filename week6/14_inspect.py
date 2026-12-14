import json
import sys
from pathlib import Path

from dense import QVECS
from questions import QUESTIONS
from vec import dot

CORPUS, N = sys.argv[1], int(sys.argv[2])  # e.g. sentences 11
KEY = sys.argv[3] if len(sys.argv) > 3 else ""  # optional word to look for
FILE = Path(__file__).parent.parent / "data" / f"{CORPUS}_chunks.json"
CHUNKS = json.loads(FILE.read_text(encoding="utf-8"))

item = QUESTIONS[N]
gold = set(item["gold"])


def is_gold(c: dict) -> bool:
    return bool({f"{c['path']}#{s}" for s in c["sections"]} & gold)


def show(r: int, score: float, c: dict) -> None:
    mark = "GOLD" if is_gold(c) else "    "
    has = f"has '{KEY}'" if KEY and KEY in c["text"] else ""
    print(f"{r:>4} {score:.3f} {mark} {c['path'].split('/')[-1]} "
          f"[{c['start']}, {c['end']}) {c['sections']} {has}")


scored = sorted(((dot(QVECS[item["q"]], c["vector"]), i) for i, c in enumerate(CHUNKS)),
                reverse=True)
print(f"{item['q']}  gold: {sorted(gold)}")
for r, (score, i) in enumerate(scored[:5], start=1):
    show(r, score, CHUNKS[i])
for r, (score, i) in enumerate(scored, start=1):
    if is_gold(CHUNKS[i]):
        print("first gold:")
        show(r, score, CHUNKS[i])
        break