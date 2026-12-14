from statistics import median

from chunkers import fixed_chunks, sentence_chunks
from docs import DOCS, load_pages, read_page

page = read_page(DOCS / "develop/concepts/configuration/options.md")
for c in sentence_chunks(page):
    print(f"[{c['start']}, {c['end']})  {c['end'] - c['start']} chars -> {c['sections']}")

pages = load_pages()
for name, chunker in (("fixed", fixed_chunks), ("sentences", sentence_chunks)):
    chunks = [c for p in pages for c in chunker(p)]
    lengths = [c["end"] - c["start"] for c in chunks]
    print(f"{name:<10} {len(chunks)} chunks, median {median(lengths)}, longest {max(lengths)}, "
          f"over 1000: {sum(n > 1000 for n in lengths)}, total chars {sum(lengths):,}")