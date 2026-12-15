import json
import sys  # NEW
from pathlib import Path

from chunkers import fixed_chunks, sentence_chunks, titled_chunks  # CHANGED: add titled_chunks
from docs import load_pages
from vec import embed

CHUNKERS = {"fixed": fixed_chunks, "sentences": sentence_chunks, "titled": titled_chunks}  # CHANGED
CORPUS = sys.argv[1]  # NEW: "fixed" or "sentences"
OUT = Path(__file__).parent.parent / "data" / f"{CORPUS}_chunks.json"  # CHANGED
BATCH = 1000  # Voyage accepts at most 1,000 texts per request

chunks = []
for page in load_pages():
    chunks += CHUNKERS[CORPUS](page)  # CHANGED
empty = [c for c in chunks if not c["text"].strip()]
chunks = [c for c in chunks if c["text"].strip()]
print(f"{len(chunks)} chunks, {len(empty)} empty dropped")

for i in range(0, len(chunks), BATCH):
    batch = chunks[i:i + BATCH]
    vectors = embed([c["text"] for c in batch], "document")
    for c, v in zip(batch, vectors):
        c["vector"] = v

OUT.write_text(json.dumps(chunks), encoding="utf-8")
print(f"saved -> {OUT.relative_to(Path.cwd())}, {OUT.stat().st_size:,} bytes")