"""Week 7, step 5: check split_blocks on a toy page."""
from collections import Counter

from md_blocks import split_blocks
from records import DOCS, FOLDERS, read_markdown

TOY = """## Caching

Use st.cache_data for data.
It returns a copy.

| Command | Use for |
| --- | --- |
| st.cache_data | data |

```python
x = 1

y = 2
```
"""

for kind, block in split_blocks(TOY):
    print(f"{kind:<6}{block!r}")

assert [kind for kind, _ in split_blocks(TOY)] == ["text", "text", "table", "code"]

files = [f for folder in FOLDERS for f in sorted((DOCS / folder).rglob("*.md"))]
counts, too_long, fences = Counter(), Counter(), 0
for r in map(read_markdown, files):
    blocks = split_blocks(r.text)
    joined = "".join(block for _, block in blocks)
    assert "".join(joined.split()) == "".join(r.text.split()), r.doc_id
    fences += sum(line.strip().startswith("```") for line in r.text.split("\n"))
    for kind, block in blocks:
        counts[kind] += 1
        too_long[kind] += len(block) > 1000

print("blocks:", dict(counts), "| fences / 2:", fences / 2)
print("over 1,000 chars:", dict(too_long))
