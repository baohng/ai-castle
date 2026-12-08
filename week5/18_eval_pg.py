import pandas as pd
from questions import QUESTIONS
from pg_search import nearest
from search import CHUNKS
from vec import cosine, embed

K = 5

def key(i: int) -> str:
    return f"{CHUNKS[i]['path']}#{CHUNKS[i]['section']}"

rows = []
for item in QUESTIONS:
    q = embed([item['q']], "query")[0]
    py = sorted(((cosine(q, c['vector']), i) for i, c in enumerate(CHUNKS)), reverse=True)[:K]
    pg = nearest(q, K)
    rank = None
    for r, (_, i) in enumerate(pg, start=1):
        if key(i) in item["gold"] and rank is None:
            rank = r
    rows.append({
        "question": item['q'][:40],
        "has_gold": bool(item["gold"]),
        "same_ids": [i for _, i in py] == [i for _, i in pg],
        "max_diff": max(abs(s1 - s2) for (s1, _), (s2, _) in zip(py, pg)),
        "pg_rank": rank,
    })

df = pd.DataFrame(rows)
print(df)
answerable = df[df["has_gold"]]
print(f"same ids: {df['same_ids'].sum()}/{len(df)}")
print(f"hit@{K}: {answerable['pg_rank'].notna().sum()}/{len(answerable)}")
print(f"hit@1: {(answerable['pg_rank'] == 1).sum()}/{len(answerable)}")
print(f"MRR: {(1 / answerable['pg_rank']).fillna(0).mean():.2f}")