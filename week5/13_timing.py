import time

from questions import QUESTIONS
from search import CHUNKS
from vec import cosine, embed

embed_times, score_times = [], []
for item in QUESTIONS:
    t0 = time.perf_counter()
    q = embed([item["q"]], "query")[0]
    t1 = time.perf_counter()
    scores = [cosine(q, c["vector"]) for c in CHUNKS]
    t2 = time.perf_counter()
    embed_times.append(t1 - t0)
    score_times.append(t2 - t1)

print(f"embed : avg {sum(embed_times) / len(embed_times) * 1000:.0f} ms")
print(f"cosine: avg {sum(score_times) / len(score_times) * 1000:.0f} ms for {len(CHUNKS)} chunks")