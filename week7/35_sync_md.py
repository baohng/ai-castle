"""Sync the Markdown docs into live_chunks. Optional argument: another docs folder."""

import sys
import time
from pathlib import Path

from live_store import connect
from live_sync import sync
from md_source import build_md

NEW_DOCS = Path(__file__).parent.parent / "data" / "streamlit-docs-new" / "content"
root = Path(sys.argv[1]) if len(sys.argv) > 1 else NEW_DOCS

start = time.perf_counter()
with connect() as conn:
    plan = sync(conn, build_md(root), "md")
    rows = conn.execute("SELECT count(*) FROM live_chunks").fetchone()[0]

print("  ".join(f"{group} {len(keys)}" for group, keys in plan.items()))
print(f"table has {rows} rows, {time.perf_counter() - start:.1f} s")