"""The live table: one row per chunk, found by its key (Week 7)."""

import psycopg
from pgvector import Vector
from pgvector.psycopg import register_vector

from sync_plan import text_hash

CREATE = """
CREATE TABLE IF NOT EXISTS live_chunks (
    key       text PRIMARY KEY,
    hash      text    NOT NULL,
    format    text    NOT NULL,
    path      text    NOT NULL,
    section   integer NOT NULL,
    page      integer,
    updated   date,
    title     text    NOT NULL,
    heading   text    NOT NULL,
    url       text    NOT NULL,
    text      text    NOT NULL,
    embedding vector(1024) NOT NULL
)
"""

UPSERT = """
INSERT INTO live_chunks
    (key, hash, format, path, section, page, updated, title, heading, url, text, embedding)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
ON CONFLICT (key) DO UPDATE SET
    hash = EXCLUDED.hash, path = EXCLUDED.path, section = EXCLUDED.section,
    page = EXCLUDED.page, updated = EXCLUDED.updated, title = EXCLUDED.title,
    text = EXCLUDED.text, embedding = EXCLUDED.embedding
"""


def connect():
    conn = psycopg.connect("dbname=ai_castle")
    register_vector(conn)
    return conn


def save(conn, chunks, fmt):
    """Insert new keys, overwrite existing ones. Every chunk needs key and vector."""
    rows = [(c["key"], text_hash(c["text"]), fmt, c["path"], c["sections"][0], c.get("page"),
             c["updated"], c["title"], c["heading"], c["url"], c["text"], Vector(c["vector"]))
            for c in chunks]
    with conn.cursor() as cur:
        cur.executemany(UPSERT, rows)   