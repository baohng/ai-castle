"""Why did hybrid miss? Top-5 by RRF plus the gold chunks, with their rank on each side."""
import json
import sys
from pathlib import Path

from bm25 import build_index, tokenize
from dense import QVECS
from hybrid import bm25_ranking, dense_ranking, rrf
from questions import QUESTIONS

FILE = Path(__file__).parent.parent / "data" / "titled_chunks.json"
CHUNKS = json.loads(FILE.read_text(encoding="utf-8"))
INDEX = build_index([tokenize(c["text"]) for c in CHUNKS])

item = QUESTIONS[int(sys.argv[1])]
dense = dense_ranking(QVECS[item["q"]], CHUNKS)
bm25 = bm25_ranking(INDEX, item["q"])
fused = rrf([dense, bm25])
fused_order = [i for _, i in fused]


def cid(i: int) -> str:
    return f"{CHUNKS[i]['path']}#{CHUNKS[i]['sections'][0]}"


def where(i: int) -> str:
    """One line: rank in hybrid, dense, BM25 ('-' if score 0), RRF score, chunk id."""
    f = fused_order.index(i) + 1
    d = dense.index(i) + 1
    b = bm25.index(i) + 1 if i in bm25 else "-"
    return f"hybrid {f:>3}  dense {d:>3}  bm25 {b:>3}  rrf {fused[f - 1][0]:.5f}  {cid(i)}"


print(item["q"], f"(BM25 lets in {len(bm25)} of {len(CHUNKS)})")
print("top-5:")
for _, i in fused[:5]:
    print(" ", where(i))
print("gold:")
for i in range(len(CHUNKS)):
    if cid(i) in item["gold"]:
        print(" ", where(i))