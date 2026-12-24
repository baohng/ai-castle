"""Week 7, step 7: score one corpus on the 16 answerable questions, by section and by page."""

import json
import sys
from pathlib import Path

import pandas as pd

from dense import QVECS
from metrics import first_rank, recall_at_k, reciprocal_rank
from questions import QUESTIONS
from vec import dot
from gold_map import map_gold                  # NEW

K = 5
ROOT = Path(__file__).parent.parent
CORPUS = sys.argv[1]                 # "titled" or "blocks"
CHUNKS = json.loads((ROOT / "data" / f"{CORPUS}_chunks.json").read_text(encoding="utf-8"))

rows = []
for item in QUESTIONS:
    gold = item["gold"]
    if not gold:
        continue
    if CORPUS == "html":                       # NEW
        gold = [map_gold(g) for g in gold]     # NEW
    q_vec = QVECS[item["q"]]
    order = sorted(CHUNKS, key=lambda c: dot(q_vec, c["vector"]), reverse=True)
    secs = [f"{c['path']}#{c['sections'][0]}" for c in order]
    pages = [c["path"] for c in order]
    gold_pages = sorted({g.split("#")[0] for g in gold})
    rows.append({"question": item["q"][:35],
                 "rank": first_rank(secs, gold),          # rank in the whole corpus
                 "recall": recall_at_k(secs, gold, K),
                 "rr": reciprocal_rank(secs[:K], gold),   # 0 when not in the top 5
                 "page_rank": first_rank(pages, gold_pages),
                 "page_recall": recall_at_k(pages, gold_pages, K),
                 "page_rr": reciprocal_rank(pages[:K], gold_pages)})
df = pd.DataFrame(rows)

for old in ("titled", "fixed"):
    ref = pd.read_csv(ROOT / "week6" / "results" / f"{old}.csv")
    ref = ref[ref["n_gold"] > 0].reset_index(drop=True)
    assert (df["question"] == ref["question"]).all(), "rows are not in the same order"
    df[f"{old}_rank"] = ref["rank"]
print(df[["question", "rank", "titled_rank", "fixed_rank", "recall", "page_rank"]].to_string())

for name, p in (("section", ""), ("page", "page_")):
    print(f"{CORPUS} by {name:<8} hit@5 {(df[p + 'rank'] <= K).sum()}/{len(df)}  "
          f"recall@5 {df[p + 'recall'].mean():.3f}  MRR {df[p + 'rr'].mean():.3f}")

out = ROOT / "week7" / "results"
out.mkdir(exist_ok=True)
df.to_csv(out / f"{CORPUS}.csv", index=False)

