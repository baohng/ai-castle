"""Search doc_chunks with metadata filters. Filters run before ranking."""

import psycopg
from pgvector import Vector
from pgvector.psycopg import register_vector
from psycopg.rows import dict_row

SELECT = """
SELECT id, format, path, section, page, updated, heading, text, embedding <=> %s AS distance
FROM doc_chunks
"""


def connect():
    conn = psycopg.connect("dbname=ai_castle", row_factory=dict_row)
    register_vector(conn)
    return conn


def search(conn, q_vec, k=5, fmt=None, since=None, keep_unknown=True, folder=None):
    """The k nearest chunks that pass every filter, as a list of dicts."""
    where = []
    params = [Vector(q_vec)]
    if fmt:
        where.append("format = %s")
        params.append(fmt)
    if since:
        unknown = " OR updated IS NULL" if keep_unknown else ""
        where.append(f"(updated >= %s{unknown})")
        params.append(since)
    if folder:
        where.append("starts_with(path, %s)")
        params.append(folder)

    sql = SELECT
    if where:
        sql += "WHERE " + " AND ".join(where)
    sql += " ORDER BY distance LIMIT %s"
    params.append(k)
    return conn.execute(sql, params).fetchall()