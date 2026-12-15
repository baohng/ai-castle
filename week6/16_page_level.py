import json
from pathlib import Path

import pandas as pd

from dense import QVECS
from metrics import first_rank, recall_at_k, reciprocal_rank
from questions import QUESTIONS
from vec import dot

K = 5
DATA = Path(__file__).parent.parent / "data"
RESULTS = Path(__file__).parent / "results"
CORPORA = {"baseline": "chunks.json", "titled": "titled_chunks.json",
           "fixed": "fixed_chunks.json", "sentences": "sentences_chunks.json"}


def page_of(gold_id: str) -> str:
    """'deploy/x.md#3' -> 'deploy/x.md'"""
    return gold_id.split("#")[0]


summary = []
for name, file in CORPORA.items():
    chunks = json.loads((DATA / file).read_text(encoding="utf-8"))
    page = []
    for item in QUESTIONS:
        if not item["gold"]:
            continue
        q_vec = QVECS[item["q"]]
        scored = sorted(((dot(q_vec, c["vector"]), i) for i, c in enumerate(chunks)), reverse=True)
        found = [chunks[i]["path"] for _, i in scored[:K]]  # page of each top-5 chunk
        gold = sorted({page_of(g) for g in item["gold"]})   # NEW: gold pages, no duplicates
        page.append({"rank": first_rank(found, gold),
                     "recall": recall_at_k(found, gold, K),
                     "rr": reciprocal_rank(found, gold)})
    page = pd.DataFrame(page)
    sec = pd.read_csv(RESULTS / f"{name}.csv")
    sec = sec[sec["n_gold"] > 0]
    assert len(page) == len(sec) == 16
    summary.append({"corpus": name, "chunks": len(chunks),
                    "hit_sec": sec["rank"].notna().sum(), "recall_sec": sec["recall@5"].mean(),
                    "mrr_sec": sec["rr"].mean(),
                    "hit_page": page["rank"].notna().sum(), "recall_page": page["recall"].mean(),
                    "mrr_page": page["rr"].mean()})

print(pd.DataFrame(summary).round(3).to_string(index=False))