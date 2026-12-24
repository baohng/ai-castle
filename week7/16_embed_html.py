"""Week 7, step 10: chunk the 132 HTML records by blocks, embed them, save them."""

import json
from pathlib import Path

from block_chunker import SIZE, block_chunks
from gold_map import map_gold
from html_page import read_html
from questions import QUESTIONS
from records import DOCS, FOLDERS
from vec import embed

OUT = Path(__file__).parent.parent / "data" / "html_chunks.json"
BATCH = 1000  # Voyage accepts at most 1,000 texts per request

files = [f for folder in FOLDERS for f in sorted((DOCS / folder).rglob("*.md"))]
chunks = [c for f in files for c in block_chunks(read_html(str(f.relative_to(DOCS))))]
print(len(chunks), "chunks,", sum(c["body_len"] > SIZE for c in chunks), "over", SIZE)

covered = {f"{c['path']}#{c['sections'][0]}" for c in chunks}
gold = {map_gold(g) for q in QUESTIONS for g in q["gold"]}
assert gold <= covered, f"gold without a chunk: {gold - covered}"

for i in range(0, len(chunks), BATCH):
    batch = chunks[i:i + BATCH]
    vectors = embed([c["text"] for c in batch], "document")
    for c, v in zip(batch, vectors):
        c["vector"] = v

OUT.write_text(json.dumps(chunks), encoding="utf-8")
print(f"saved {len(chunks)} chunks, {OUT.stat().st_size / 1e6:.1f} MB")
