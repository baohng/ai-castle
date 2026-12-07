import json
import time
from pathlib import Path

from docs import load_chunks
from vec import embed

OUT = Path(__file__).parent.parent / "data" / "chunks.json"
if OUT.exists():
    raise SystemExit(f"{OUT.name} already exists - delete it to embed again")

chunks = load_chunks()
start = time.perf_counter()
vectors = embed([c["text"] for c in chunks], "document")
print(f"embed tool {time.perf_counter() - start:.1f} s")

for c, v in zip(chunks, vectors):
    c["vector"] = v
OUT.write_text(json.dumps(chunks), encoding="utf-8")
print(f"saved {len(chunks)} chunks to {OUT.name}, {OUT.stat().st_size / 1e6:.1f} MB")


