"""Week 7, step 3: does the 'article with the h1' rule hold on every page?"""

import pandas as pd

from html_page import load_article
from records import DOCS, FOLDERS, read_markdown

LEFTOVERS = ["nav", "button", "svg", "script", "style", "footer"]

rows, bad = [], []
for f in [f for folder in FOLDERS for f in sorted((DOCS / folder).rglob("*.md"))]:
    record = read_markdown(f)
    try:
        article = load_article(record.doc_id)
    except AssertionError as e:
        bad.append(str(e))
        continue
    row = {"page": record.doc_id,
           "same_title": article.find("h1").get_text(" ", strip=True) == record.title,
           "ratio": len(article.get_text()) / len(record.text)}
    for tag in LEFTOVERS:
        row[tag] = len(article.find_all(tag))
    rows.append(row)

df = pd.DataFrame(rows).sort_values("ratio")
print(len(df), "pages ok |", len(bad), "bad:", bad)
print("same title:", df["same_title"].sum())
print("text ratio html/markdown: median", round(df["ratio"].median(), 2))
print(pd.concat([df.head(4), df.tail(4)])[["page", "ratio"]].to_string(index=False))
print("pages that still contain:", {tag: int((df[tag] > 0).sum()) for tag in LEFTOVERS})