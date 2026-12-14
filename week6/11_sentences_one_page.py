from statistics import median

from chunkers import sentence_spans
from docs import DOCS, read_page

page = read_page(DOCS / "develop/concepts/configuration/options.md")
body = page["body"]
spans = sentence_spans(body)
lengths = [e - s for s, e in spans]

print(f"{len(spans)} sentences, median {median(lengths)} chars, longest {max(lengths)}")
print(f"sum of lengths: {sum(lengths)}, body: {len(body)}")
for s, e in spans[:6]:
    print(f"[{s}, {e}) {body[s:e]!r}")