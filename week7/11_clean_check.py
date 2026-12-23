"""Week 7, step 4a: how much noise does load_body remove, and is any left?"""

from collections import Counter
from statistics import median

from html_page import load_article, load_body
from records import DOCS, FOLDERS

NOISE = ["Still have questions?", "Previous:", "arrow_forward", "priority_high"]

removed, before, after = [], Counter(), Counter()
for f in [f for folder in FOLDERS for f in sorted((DOCS / folder).rglob("*.md"))]:
    doc_id = str(f.relative_to(DOCS))
    old, new = load_article(doc_id).get_text(), load_body(doc_id).get_text()
    removed.append((len(old) - len(new), doc_id))
    before.update(word for word in NOISE if word in old)
    after.update(word for word in NOISE if word in new)

print("removed chars per page: median", median(n for n, _ in removed))
print("top 3:", sorted(removed, reverse=True)[:3])
for word in NOISE:
    print(f"{word:<22} pages before {before[word]:>3} | after {after[word]:>3}")

body = load_body("develop/concepts/architecture/caching.md")
print("h3 in caching:", len(body.find_all("h3")))
print("ends with:", repr(body.get_text(" ", strip=True)[-120:]))
