"""Week 7, step 5: chunk all 132 records by blocks and check the result."""

from statistics import median

from block_chunker import SIZE, block_chunks
from questions import QUESTIONS
from records import DOCS, FOLDERS, read_markdown

files = [f for folder in FOLDERS for f in sorted((DOCS / folder).rglob("*.md"))]
chunks = [c for f in files for c in block_chunks(read_markdown(f))]

sizes = [c["body_len"] for c in chunks]
print(len(chunks), "chunks, median", median(sizes), "longest", max(sizes))
print("over", SIZE, ":", sum(s > SIZE for s in sizes))

covered = {f"{c["path"]}#{c["sections"][0]}" for c in chunks}
gold = {g for q in QUESTIONS for g in q["gold"]}
print("sections:", len(covered), "| gold missing:", len(gold - covered))

for c in chunks:
    if c["path"].endswith("app-design/dashboards.md") and "st.download_button" in c["text"]:
        print(c["sections"], c["body_len"], repr(c["text"][:90]))

