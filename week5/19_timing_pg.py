import time
import psycopg

from pgvector import Vector
from pgvector.psycopg import register_vector

from pg_search import NEAREST, nearest
from vec import cosine, embed
from search import CHUNKS

N = 20
q = embed(["How do you keep a variable between reruns?"], "query")[0]

def avg_ms(fn) -> float:
    """Call fn N times, return the average time in milliseconds."""
    start = time.perf_counter()
    for _ in range(N):
        fn()
    return (time.perf_counter() - start) / N * 1000

py_ms = avg_ms(lambda: sorted(((cosine(q, c["vector"]), i) for i, c in enumerate(CHUNKS)), reverse=True)[:5])
pg_ms = avg_ms(lambda: nearest(q, 5))

with psycopg.connect("dbname=ai_castle") as conn:
    register_vector(conn)
    qv = Vector(q)
    query_ms = avg_ms(lambda: conn.execute(NEAREST, (qv, 5)).fetchall())

print(f"python cosine          : {py_ms:7.2f} ms")
print(f"nearest() connect+query: {pg_ms:7.2f} ms")
print(f"query only             : {query_ms:7.2f} ms")
