"""Week 7, step 4: build one Record per Markdown page and sanity-check them."""

from collections import Counter

from records import DOCS, FOLDERS, Record, read_markdown

files = [f for folder in FOLDERS for f in sorted((DOCS / folder).rglob("*.md"))]
records = [read_markdown(f) for f in files]
print(len(records), "records,", sum(len(r.text) for r in records), "chars")

r = next(r for r in records if r.doc_id.endswith("architecture/caching.md"))
print(r.doc_id, "|", r.title, "|", r.updated, "|", r.url)

print("formats:", Counter(r.format for r in records))
print("unique urls:", len({r.url for r in records}))

try:
    Record(doc_id="x", fromat="md", url="", title="", page=None, updated=None, text="")
except TypeError as e:
    print("typo caught:", e)