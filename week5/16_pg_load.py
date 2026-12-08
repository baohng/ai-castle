import time
import json
from pathlib import Path

import psycopg
from pgvector import Vector
from pgvector.psycopg import register_vector

CHUNKS_FILE = Path(__file__).parent.parent / "data" / "chunks.json"
INSERT = """
INSERT INTO chunks (id, path, section, title, text, embedding)
VALUES (%s, %s, %s, %s, %s, %s)
"""

chunks = json.loads(CHUNKS_FILE.read_text(encoding="utf-8"))
rows = [
    (i, c["path"], c["section"], c["title"], c["text"], Vector(c["vector"])) for i, c in enumerate(chunks)
]

start = time.perf_counter()
with psycopg.connect("dbname=ai_castle") as conn:
    register_vector(conn)
    with conn.cursor() as cur:
        cur.executemany(INSERT, rows)
    count = conn.execute("SELECT count(*) FROM chunks").fetchone()[0]
second = time.perf_counter() - start
print(f"inserted {len(rows)} rows, table has {count}, took {second:.2f} s")
