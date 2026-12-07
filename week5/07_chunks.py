from docs import load_pages, split_section

chunks = []
for page in load_pages():
    chunks += split_section(page)

sizes = [len(c["text"]) for c in chunks]
print(f"{len(chunks)} chunks, largest {max(sizes):,}, smallest {min(sizes):,}")

tiny = [c for c in chunks if len(c["text"]) < 200]
print(len(tiny), "chunks under 200 characters")
for c in tiny[:3]:
    print(c["path"], c["section"], repr(c["text"]))
