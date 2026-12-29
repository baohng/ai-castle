"""Create live_chunks and fill it with the old Markdown chunks. Safe to run again."""

import json
from pathlib import Path

from chunk_key import add_keys
from live_store import CREATE, connect, save

DATA = Path(__file__).parent.parent / "data"
chunks = add_keys(json.loads((DATA / "blocks_chunks.json").read_text(encoding="utf-8")))

with connect() as conn:
    conn.execute(CREATE)
    save(conn, chunks, "md")
    rows = conn.execute("SELECT count(*) FROM live_chunks").fetchone()[0]

print(f"sent {len(chunks)} chunks, table has {rows} rows")