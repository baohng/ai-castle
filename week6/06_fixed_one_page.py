from chunkers import fixed_chunks, section_spans
from docs import DOCS, read_page, split_section

page = read_page(DOCS / "develop/concepts/configuration/options.md")
spans = section_spans(page["body"])
print(f"body: {len(page['body'])} chars, {len(spans)} spans, "
      f"split_section: {len(split_section(page))} sections")

for i, (s, e) in enumerate(spans):
    print(f"  #{i} [{s}, {e})  {e - s} chars")

for c in fixed_chunks(page):
    print(f"chunk [{c['start']}, {c['end']})  {c['end'] - c['start']} chars -> {c['sections']}")