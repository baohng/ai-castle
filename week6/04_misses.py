from dense import QVECS, chunk_id, dense_top
from metrics import first_rank
from questions import QUESTIONS
from search import CHUNKS

K = 5
BY_ID = {chunk_id(c): c for c in CHUNKS}

for item in QUESTIONS:
    gold = item["gold"]
    ranked = dense_top(QVECS[item["q"]], len(CHUNKS))
    ids = [cid for _, cid in ranked]
    if not gold or first_rank(ids[:K], gold):
        continue

    print(f"\n{item['q']}")
    for score, cid in ranked[:K]:
        print(f"    {score:.3f} {len(BY_ID[cid]['text']):>6,} chars {cid}")
    for g in gold:
        r = ids.index(g) + 1
        print(f"    gold rank {r:>3}    {ranked[r-1][0]:.3f}    {len(BY_ID[g]['text']):>6,} chars   {g}")
