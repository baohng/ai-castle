from pg_search import nearest
from search import CHUNKS
from vec import cosine, embed

QUESTION = "How do I keep a variable between reruns?"
q = embed([QUESTION], "query")[0] # embed ONCE, use for both sides for compare

py = sorted(((cosine(q, c["vector"]), i) for i, c in enumerate(CHUNKS)), reverse=True)
pg = nearest(q, 5)

print("rank py_id   pg_id   py_score    pg_score    diff")
for r, ((s1, i1), (s2, i2)) in enumerate(zip(py, pg), start=1):
    key = f"{CHUNKS[i1]['path']}#{CHUNKS[i1]['section']}"
    print(f"{r:>4}  {i1:>5} {i2:>5} {s1:.7f}    {s2:.7f}    {s1 - s2:+.1e}  {key}")
