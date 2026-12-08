import psycopg

CREATE = """
CREATE TABLE IF NOT EXISTS chunks (
    id        integer PRIMARY KEY,
    path      text    NOT NULL,
    section   integer NOT NULL,
    title     text    NOT NULL,
    text      text    NOT NULL,
    embedding vector(1024) NOT NULL,
    UNIQUE (path, section)
)
"""

with psycopg.connect("dbname=ai_castle") as conn:
    conn.execute(CREATE)
    print("table chunks is ready")
