import json
import sys  # NEW
from pathlib import Path

import pandas as pd

from dense import QVECS
from metrics import first_rank_multi, recall_at_k_multi, reciprocal_rank_multi
from questions import QUESTIONS
from vec import dot

K = 5
RESULTS = Path(__file__).parent / "results"
CORPUS = sys.argv[1]  # NEW: "fixed" or "sentences"
FILE = Path(__file__).parent.parent / "data" / f"{CORPUS}_chunks.json"  # CHANGED
CHUNKS = json.loads(FILE.read_text(encoding="utf-8"))


def chunk_labels(c: dict) -> list[str]:
    """Old 'path#section' ids this chunk carries under rule B."""
    return [f"{c['path']}#{s}" for s in c["sections"]]


def top_k(q_vec: list[float], k: int = K) -> list[tuple[float, int]]:
    scored = [(dot(q_vec, c["vector"]), i) for i, c in enumerate(CHUNKS)]
    scored.sort(reverse=True)
    return scored[:k]


rows = []
for item in QUESTIONS:
    top = top_k(QVECS[item["q"]])
    found = [chunk_labels(CHUNKS[i]) for _, i in top]
    gold = item["gold"]
    rows.append({
        "group": item.get("group", "base"),
        "question": item["q"][:35],
        "n_gold": len(gold),
        "rank": first_rank_multi(found, gold) if gold else None,
        "recall@5": recall_at_k_multi(found, gold, K) if gold else None,
        "rr": reciprocal_rank_multi(found, gold) if gold else None,
        "top_score": round(top[0][0], 3),
    })

df = pd.DataFrame(rows)
df.to_csv(RESULTS / f"{CORPUS}.csv", index=False)  # CHANGED

base = pd.read_csv(RESULTS / "baseline.csv")
assert (df["question"] == base["question"]).all(), "rows are not in the same order"
df["base_rank"] = base["rank"]
df["base_recall"] = base["recall@5"]
df["base_rr"] = base["rr"]
print(df[["question", "rank", "base_rank", "recall@5", "base_recall", "top_score"]].to_string())

ans = df[df["n_gold"] > 0]
for name, rank, recall, rr in ((CORPUS, "rank", "recall@5", "rr"),  # CHANGED
                               ("baseline", "base_rank", "base_recall", "base_rr")):
    print(f"{name:<9} hit@5 {ans[rank].notna().sum()}/{len(ans)}  "
          f"recall@5 {ans[recall].mean():.3f}  MRR {ans[rr].mean():.3f}")