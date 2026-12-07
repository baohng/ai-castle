import psycopg
from pgvector.psycopg import register_vector

with psycopg.connect("dbname=ai_castle") as conn:
    register_vector(conn)
    print(conn.execute("SELECT version()").fetchone()[0])
    v = conn.execute("SELECT '[1,2,3]'::vector").fetchone()[0]
    print(type(v), v)