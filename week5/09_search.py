import time

from search import search

QUESTION = "How do I keep a variable between reruns?"

start = time.perf_counter()
results = search(QUESTION)
print(f"search took {time.perf_counter() - start:.2f} s")
for score, c in results:
    print(f"{score:.3f}  {c['path']} #{c['section']}  {c['text'][:60]!r}")