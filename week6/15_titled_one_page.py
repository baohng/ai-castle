from chunkers import titled_chunks
from docs import DOCS, read_page, split_section

page = read_page(DOCS / "develop/concepts/app-design/button-behavior-and-examples.md")
old = split_section(page)
new = titled_chunks(page)
print(f"old: {len(old)} chunks, titled: {len(new)} chunks")

for o, n in zip(old[:3], new[:3]):
    print(f"#{n['sections'][0]}  {len(o['text'])} -> {len(n['text'])} chars")
    print(repr(n["text"][:80]))