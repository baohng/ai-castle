"""Run BM25 on the titled corpus for all 20 questions; score by section and by page."""
import json
from pathlib import Path

import pandas as pd

from bm25 import build_index, score_all, tokenize
from metrics import (first_rank, first_rank_multi, recall_at_k, recall_at_k_multi,
                     reciprocal_rank, reciprocal_rank_multi)
from questions import QUESTIONS

K = 5
RESULTS = Path(__file__).parent / "results"
FILE = Path(__file__).parent.parent / "data" / "titled_chunks.json"
CHUNKS = json.loads(FILE.read_text(encoding="utf-8"))
INDEX = build_index([tokenize(c["text"]) for c in CHUNKS])


def bm25_top(question: str, k: int = K) -> list[tuple[float, int]]:
    scored = [(s, i) for i, s in enumerate(score_all(INDEX, question))]
    scored.sort(reverse=True)
    return scored[:k]


rows = []
for item in QUESTIONS:
    top = bm25_top(item["q"])
    gold = item["gold"]
    sec_found = [[f"{CHUNKS[i]['path']}#{s}" for s in CHUNKS[i]["sections"]] for _, i in top]
    page_found = [CHUNKS[i]["path"] for _, i in top]
    page_gold = sorted({g.split("#")[0] for g in gold})
    rows.append({
        "group": item.get("group", "base"),
        "question": item["q"][:35],
        "n_gold": len(gold),
        "rank": first_rank_multi(sec_found, gold) if gold else None,
        "recall@5": recall_at_k_multi(sec_found, gold, K) if gold else None,
        "rr": reciprocal_rank_multi(sec_found, gold) if gold else None,
        "page_rank": first_rank(page_found, page_gold) if gold else None,
        "page_recall": recall_at_k(page_found, page_gold, K) if gold else None,
        "page_rr": reciprocal_rank(page_found, page_gold) if gold else None,
        "top_score": round(top[0][0], 2),
    })

df = pd.DataFrame(rows)
df.to_csv(RESULTS / "bm25.csv", index=False)

dense = pd.read_csv(RESULTS / "titled.csv")
assert (df["question"] == dense["question"]).all(), "rows are not in the same order"
df["dense_rank"] = dense["rank"]
print(df[["group", "question", "rank", "dense_rank", "page_rank", "top_score"]].to_string())

ans = df[df["n_gold"] > 0]
print(f"bm25 by section  hit@5 {ans['rank'].notna().sum()}/{len(ans)}  "
      f"recall@5 {ans['recall@5'].mean():.3f}  MRR {ans['rr'].mean():.3f}")
print(f"bm25 by page     hit@5 {ans['page_rank'].notna().sum()}/{len(ans)}  "
      f"recall@5 {ans['page_recall'].mean():.3f}  MRR {ans['page_rr'].mean():.3f}")