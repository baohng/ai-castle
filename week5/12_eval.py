import pandas as pd
from questions import QUESTIONS
from search import CHUNKS, search

K = 5

chunk_ids = {f"{c["path"]}#{c["section"]}" for c in CHUNKS}
for item in QUESTIONS:
    for g in item["gold"]:
        assert g in chunk_ids, f"gold answer not in the corpus: {g}"

rows = []
for item in QUESTIONS:
    results = search(item["q"], K)
    found = [f"{c["path"]}#{c["section"]}" for _, c in results]
    rank = None
    for r, key in enumerate(found, start=1):
        if key in item["gold"] and rank is None:
            rank = r
    rows.append({"question": item["q"][:40], "has_gold": bool(item["gold"]), "rank": rank, "top_score": results[0][0]})

df = pd.DataFrame(rows)
print(df)
answerable = df[df["has_gold"]]
hits = answerable["rank"].notna().sum()
print(f"hit@{K}: {hits}/{len(answerable)}")
