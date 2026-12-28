"""One question, four filter settings."""

import json
from pathlib import Path

from doc_search import connect, search

ROOT = Path(__file__).parent.parent
QVECS = json.loads((ROOT / "data" / "question_vectors.json").read_text(encoding="utf-8"))
QUESTION = "How do I keep a variable between reruns?"

CASES = {
    "no filter": {},
    "md only": {"fmt": "md"},
    "since 2026-10-01, keep unknown": {"since": "2026-10-01"},
    "since 2026-10-01, drop unknown": {"since": "2026-10-01", "keep_unknown": False},
}

with connect() as conn:
    for name, filters in CASES.items():
        print(f"\n{name}")
        for r in search(conn, QVECS[QUESTION], **filters):
            print(f"  {1 - r['distance']:.3f}  {r['format']:<4}  {str(r['updated']):<10}  "
                  f"{r['path'][-40:]}#{r['section']}")