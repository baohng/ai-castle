import psycopg
from pgvector import Vector
from pgvector.psycopg import register_vector

NEAREST = """
SELECT id, embedding <=> %s as distance
FROM chunks
ORDER BY distance
LIMIT %s
"""

def nearest(q: list[float], k: int = 5) -> list[tuple[float, int]]:
    """(cosine score, chunk id) of the k chunks nearest to query vector q."""
    with psycopg.connect("dbname=ai_castle") as conn:
        register_vector(conn)
        rows = conn.execute(NEAREST, (Vector(q), k)).fetchall()
    return [(1 - distance, i) for i, distance in rows]


