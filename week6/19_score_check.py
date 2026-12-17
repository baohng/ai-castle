"""Check score_all() on a toy with known answer, then on the real gold chunk."""
import json

from bm25 import build_index, tokenize, score_all

toy = [
    "Streamlit apps rerun on every change",
    "Use st.download_button to save a file",
    "Streamlit caches data with st.cache_data",
]

index = build_index([tokenize(t) for t in toy])
for text, s in zip(toy, score_all(index, "streamlit download_button")):
    print(f"{s:.3f} {text}")

chunks = json.loads(open("data/titled_chunks.json").read())
index = build_index([tokenize(c["text"]) for c in chunks])
scores = score_all(index, "download_button")
gold = next(i for i, c in enumerate(chunks)
            if c["path"].endswith("dashboards.md") and c["sections"] == [6])
print("gold score:", round(scores[gold], 2))
print("chunks with score > 0:", sum(s > 0 for s in scores), "of", len(scores))


