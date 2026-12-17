"""Show BM25 top-5 for one question: score, length, points per word, and where the gold lands."""
import json
import sys
from pathlib import Path

from bm25 import build_index, explain, score_all, tokenize
from questions import QUESTIONS

FILE = Path(__file__).parent.parent / "data" / "titled_chunks.json"
CHUNKS = json.loads(FILE.read_text(encoding="utf-8"))
INDEX = build_index([tokenize(c["text"]) for c in CHUNKS])

item = QUESTIONS[int(sys.argv[1])]
q = item["q"]
print(q, "->", tokenize(q))
scores = score_all(INDEX, q)
order = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)


def show(rank, i):
    c = CHUNKS[i]
    cid = f"{c['path'].split('/')[-1]}#{c['sections'][0]}"
    print(f"{rank:>3}  {scores[i]:6.2f}  {INDEX['lens'][i]:>5} words  {cid}  {explain(INDEX, q, i)}")


for rank, i in enumerate(order[:5], start=1):
    show(rank, i)
print("gold:")
for g in item["gold"]:
    i = next(j for j, c in enumerate(CHUNKS) if f"{c['path']}#{c['sections'][0]}" == g)
    show(order.index(i) + 1, i)