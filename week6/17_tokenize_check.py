"""Check tokenize() on strings with known answers before using it on the corpus."""
import json

from bm25 import tokenize

SAMPLES = [
    "st.download_button",
    "How do I let users save a CSV file?",
    "Tại sao tôi nên dùng Streamlit?",
    "@st.cache_data(ttl=3600)",
    "| Download data | Export button | `st.download_button` |",
]

for s in SAMPLES:
    print(repr(s), "->", tokenize(s))

# Regression check against the numbers counted earlier: 1,237 words, download_button x2
chunks = json.loads(open("data/titled_chunks.json").read())
gold = next(c for c in chunks if c["path"].endswith("dashboards.md") and c["sections"] == [6])
words = tokenize(gold["text"])
print("gold words:", len(words), "| download_button:", words.count("download_button"))

