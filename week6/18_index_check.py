import json

from bm25 import build_index, tokenize

toy = [
    "Streamlit apps rerun on every change",
    "Use st.download_button to save a file",
    "Streamlit caches data with st.cache_data",
]
index = build_index([tokenize(t) for t in toy])
print("toy: words", len(index["idf"]), "| avg_len", round(index["avg_len"], 2))
print("toy idf: streamlit", round(index["idf"]["streamlit"], 3),
      "| download_button", round(index["idf"]["download_button"], 3),
      "| night", index["idf"].get("night"))

chunks = json.loads(open("data/titled_chunks.json").read())
index = build_index([tokenize(c["text"]) for c in chunks])
print("real: docs", len(index["lens"]), "| avg_len", round(index["avg_len"], 1))
print("real idf: streamlit", round(index["idf"]["streamlit"], 2),
      "| download_button", round(index["idf"]["download_button"], 2))
