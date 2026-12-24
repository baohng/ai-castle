"""Week 7, step 8: do the web pages have the same '## ' headings as the pinned Markdown?"""

from headings import headings
from html_page import read_html
from records import DOCS, FOLDERS, read_markdown

files = [f for folder in FOLDERS for f in sorted((DOCS / folder).rglob("*.md"))]
same = n_md = n_html = 0

for f in files:
    md = read_markdown(f)
    old = headings(md.text)
    new = headings(read_html(md.doc_id).text)
    n_md += len(old)
    n_html += len(new)
    if old == new:
        same += 1
        continue
    print(md.doc_id)
    print("   only in Markdown:", [h for h in old if h not in new])
    print("   only in HTML:    ", [h for h in new if h not in old])

print("same headings:", same, "of", len(files), "pages")
print("sections: Markdown", n_md, "| HTML", n_html)
