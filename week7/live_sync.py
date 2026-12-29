"""Bring one source in live_chunks up to date. Embed only what changed (Week 7)."""

from live_store import save
from sync_plan import make_plan, text_hash
from vec import embed

MAX_DELETE = 0.2  # refuse to delete more than 20% of a source in one run


def sync(conn, chunks, fmt):
    fresh = {c["key"]: c for c in chunks}
    stored = dict(conn.execute("SELECT key, hash FROM live_chunks WHERE format = %s", (fmt,)).fetchall())
    plan = make_plan(stored, {key: text_hash(c["text"]) for key, c in fresh.items()})

    if len(plan["deleted"]) > MAX_DELETE * len(stored):
        raise SystemExit(f"STOP: would delete {len(plan['deleted'])} of {len(stored)} chunks. Wrong folder?")

    todo = [fresh[key] for key in sorted(plan["new"] | plan["changed"])]
    if todo:
        vectors = embed([c["text"] for c in todo], "document")
        for c, v in zip(todo, vectors):
            c["vector"] = v
            c["updated"] = None  # unknown for now, step 6 fills it in
        save(conn, todo, fmt)
    conn.execute("DELETE FROM live_chunks WHERE key = ANY(%s)", (list(plan["deleted"]),))
    return plan