from pathlib import Path
import pandas as pd

from dense import dense_top, QVECS
from metrics import first_rank, recall_at_k, reciprocal_rank
from questions import QUESTIONS

K = 5

rows = []
for item in QUESTIONS:
    top = dense_top(QVECS[item["q"]], K)
    found = [cid for _, cid in top]
    gold = item["gold"]
    rows.append({
        "group": item.get("group", "base"),
        "question": item["q"][:35],
        "n_gold": len(gold),
        "rank": first_rank(found, gold) if gold else None,
        "recall@5": recall_at_k(found, gold, K) if gold else None,
        "rr": reciprocal_rank(found, gold) if gold else None,
        "top_score": round(top[0][0], 3)
    })

df = pd.DataFrame(rows)
print(df.to_string())

ans = df[df["n_gold"] > 0]
print(f"answerable: {len(ans)}  hit@5: {ans['rank'].notna().sum()}/{len(ans)}  "
      f"recall@5: {ans['recall@5'].mean():.3f}  MRR: {ans['rr'].mean():.3f}")

by_group = ans.groupby("group").agg(
    n = ("rank", "size"),
    hit = ("rank", "count"),
    recall = ("recall@5", "mean"),
    mrr = ("rr", "mean")
)
print(by_group.round(3))

OUT = Path(__file__).parent / "results" / "baseline.csv"
OUT.parent.mkdir(exist_ok= True)
df.to_csv(OUT, index= False)
print(f"saved {len(df)} rows -> {OUT.relative_to(Path.cwd())}")