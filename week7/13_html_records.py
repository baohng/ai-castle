"""Week 7, step 4c: turn all saved pages into Records and check them."""

from collections import Counter

from html_page import load_body, read_html
from md_blocks import split_blocks
from records import DOCS, FOLDERS, read_markdown

records, tags, blocks = [], Counter(), Counter()
same_url = same_title = 0
for f in [f for folder in FOLDERS for f in sorted((DOCS / folder).rglob("*.md"))]:
    md = read_markdown(f)
    body = load_body(md.doc_id)
    tags.update(tag.name for tag in body.find_all(["pre", "table"]))
    html = read_html(md.doc_id)
    blocks.update(kind for kind, _ in split_blocks(html.text))
    same_url += html.url == md.url
    same_title += html.title == md.title
    records.append(html)

print(len(records), "records,", sum(len(r.text) for r in records), "chars")
print("formats:", Counter(r.format for r in records), "| updated:", Counter(r.updated for r in records))
print("same url:", same_url, "| same title:", same_title)
print("tags in HTML:", dict(tags))
print("blocks after conversion:", dict(blocks))
print(records[-1].url, "|", records[-1].title)
print(records[-1].text[:400])