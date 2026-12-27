"""Chunk the PDF records by blocks, embed them, save them."""

import json
from pathlib import Path

from block_chunker import SIZE, block_chunks
from pdf_questions import PDF_QUESTIONS
from pdf_records import read_pdf
from vec import embed

OUT = Path(__file__).parent.parent / "data" / "pdf_chunks.json"

chunks = [{**c, "page": r.page} for r in read_pdf() for c in block_chunks(r)]
print(len(chunks), "chunks,", sum(c["body_len"] > SIZE for c in chunks), "over", SIZE)

for item in PDF_QUESTIONS:
    if item["answer"] is None:
        continue
    holders = [c["body_len"] for c in chunks
               if c["page"] in item["pages"] and item["answer"] in c["text"]]
    assert holders, f"answer without a chunk: {item['answer']}"
    print(f"  {item['answer']:<22} chunk lengths: {holders}")

vectors = embed([c["text"] for c in chunks], "document")
for c, v in zip(chunks, vectors):
    c["vector"] = v

OUT.write_text(json.dumps(chunks), encoding="utf-8")
print(f"saved {len(chunks)} chunks, {OUT.stat().st_size / 1e6:.1f} MB")