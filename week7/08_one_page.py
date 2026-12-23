"""Week 7, step 1: look at the raw HTML of one docs page before parsing it."""

import httpx
from bs4 import BeautifulSoup

from records import DOCS, read_markdown

SENTENCE = "Streamlit runs your script from top to bottom at every user interaction"

record = read_markdown(DOCS / "develop/concepts/architecture/caching.md")
r = httpx.get(record.url, timeout=20, follow_redirects=True)
print(r.status_code, r.url)
print("html chars:", len(r.text), "| markdown chars:", len(record.text))

soup = BeautifulSoup(r.text, "html.parser")
print("sentence in raw HTML:", r.text.count(SENTENCE),
      "| in page text:", soup.get_text().count(SENTENCE))

for tag in ["nav", "main", "article", "h1", "h2", "h3", "h4", "pre", "table", "footer", "script"]:
    print(f"{tag:<8}", len(soup.find_all(tag)))

# NEW: which <article> holds the body, and which headings sit outside it?
print("short phrase in page text:", soup.get_text().count("runs your script from top to bottom"))
for i, art in enumerate(soup.find_all("article")):
    print(f"article {i}: {len(art.get_text())} chars, h2 {len(art.find_all('h2'))}, pre {len(art.find_all('pre'))}")
    print("   starts with:", repr(art.get_text(" ", strip=True)[:120]))
for tag in ["h3", "h4"]:
    for t in soup.find_all(tag):
        if t.find_parent("article") is None:
            print(f"{tag} outside article:", t.get_text(" ", strip=True))