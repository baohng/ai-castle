import pandas as pd

from search import CHUNKS, score_all

QUESTION = "How do I keep a variable between reruns?"
PAGE = "develop/concepts/architecture/session-state.md"

rows = []
for score, i in score_all(QUESTION):
    c = CHUNKS[i]
    rows.append({"score": score, "path": c["path"], "section": c["section"], "chars": len(c["text"])})

df = pd.DataFrame(rows)
df = df.sort_values("score", ascending=False).reset_index(drop=True)
print(df.head(8))
print(df[df["path"] == PAGE])