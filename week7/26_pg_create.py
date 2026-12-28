"""Week 7, session 4: one table for all sources, with metadata columns."""

import psycopg

CREATE = """
CREATE TABLE IF NOT EXISTS doc_chunks (
    id        integer PRIMARY KEY,
    format    text    NOT NULL CHECK (format IN ('md', 'html', 'pdf')),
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

with psycopg.connect("dbname=ai_castle") as conn:
    conn.execute(CREATE)
    print("table doc_chunks is ready")