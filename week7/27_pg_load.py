"""Load the Markdown, HTML and PDF chunks into doc_chunks. Safe to run again."""

import json
import time
from pathlib import Path

import psycopg
from pgvector import Vector
from pgvector.psycopg import register_vector

DATA = Path(__file__).parent.parent / "data"
SOURCES = {"md": "blocks", "html": "html", "pdf": "pdf"}
INSERT = """
INSERT INTO doc_chunks
    (id, format, path, section, page, updated, title, heading, url, text, embedding)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

rows = []
for fmt, name in SOURCES.items():
    chunks = json.loads((DATA / f"{name}_chunks.json").read_text(encoding="utf-8"))
    for c in chunks:
        assert len(c["sections"]) == 1, f"{c['path']} has {len(c['sections'])} sections"
        rows.append((len(rows), fmt, c["path"], c["sections"][0], c.get("page"), c["updated"],
                     c["title"], c["heading"], c["url"], c["text"], Vector(c["vector"])))

start = time.perf_counter()
with psycopg.connect("dbname=ai_castle") as conn:
    register_vector(conn)
    conn.execute("TRUNCATE doc_chunks")
    with conn.cursor() as cur:
        cur.executemany(INSERT, rows)
print(f"sent {len(rows)} rows in {time.perf_counter() - start:.2f} s")
