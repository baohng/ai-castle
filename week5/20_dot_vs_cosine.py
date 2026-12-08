import time

from search import CHUNKS
from vec import cosine, dot, embed, length

N = 20
q = embed(["How do I keep a variable between reruns?"], "query")[0]

def avg_ms(fn) -> float:
    """Call fn N times, return the average time in milliseconds."""
    start = time.perf_counter()
    for _ in range(N):
        fn()
    return (time.perf_counter() - start) / N * 1000

def top5(score) -> list[tuple[float, int]]:
    """Top-5 (score, id) using the given score function."""
    return sorted(((score(q, c["vector"]), i) for i, c in enumerate(CHUNKS)), reverse=True)[:5]

cos_ms = avg_ms(lambda: top5(cosine))
dot_ms = avg_ms(lambda: top5(dot))
by_cos, by_dot = top5(cosine), top5(dot)

print(f"cosine: {cos_ms:6.2f} ms")
print(f"dot   : {dot_ms:6.2f} ms  ({cos_ms / dot_ms:.1f}x faster)")
print("same ids:", [i for _, i in by_cos] == [i for _, i in by_dot])
print(f"max score diff: {max(abs(s1 - s2) for (s1, _), (s2, _) in zip(by_cos, by_dot)):.1e}")
print(f"max |length - 1| over all chunks: {max(abs(length(c['vector']) - 1) for c in CHUNKS):.1e}")