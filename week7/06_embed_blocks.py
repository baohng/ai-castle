"""Week 7, step 6: embed the block chunks (document mode) and save them."""

import json
from pathlib import Path

from block_chunker import block_chunks
from records import DOCS, FOLDERS, read_markdown
from vec import embed

OUT = Path(__file__).parent.parent / "data" / "blocks_chunks.json"
BATCH = 1000  # Voyage accepts at most 1,000 texts per request

files = [f for folder in FOLDERS for f in sorted((DOCS / folder).rglob("*.md"))]
chunks = [c for f in files for c in block_chunks(read_markdown(f))]

for i in range(0, len(chunks), BATCH):
    batch = chunks[i:i + BATCH]
    vectors = embed([c["text"] for c in batch], "document")
    for c, v in zip(batch, vectors):
        c["vector"] = v

OUT.write_text(json.dumps(chunks), encoding="utf-8")
print(f"saved {len(chunks)} chunks, {OUT.stat().st_size / 1e6:.1f} MB")


