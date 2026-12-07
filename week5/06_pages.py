from docs import load_pages

pages = load_pages()
print(f"{len(pages)} pages")
print(f"{sum(len(p["body"]) for p in pages):,} characters in bodies")
print(sum(p["body"].count("\n## ") for p in pages), "'## ' headings")
for p in pages[:3]:
    print(p["title"], "|", p["path"])