"""Score the 5 PDF questions, alone and mixed with the Streamlit chunks."""

import json
from pathlib import Path

from pdf_questions import PDF_QUESTIONS
from vec import dot, embed

DATA = Path(__file__).parent.parent / "data"


def load(name):
    return json.loads((DATA / f"{name}_chunks.json").read_text(encoding="utf-8"))


def is_right(c, item):
    """Right page, and the answer is really in the text."""
    return c.get("page") in item["pages"] and item["answer"] in c["text"]


def rank_of(ranked, item):
    """1-based rank of the first right chunk, or None."""
    return next((r for r, c in enumerate(ranked, start=1) if is_right(c, item)), None)


chunks = load("pdf") + load("blocks")
q_vecs = embed([item["q"] for item in PDF_QUESTIONS], "query")

for item, q in zip(PDF_QUESTIONS, q_vecs):
    ranked = sorted(chunks, key=lambda c: dot(q, c["vector"]), reverse=True)
    pdf_only = [c for c in ranked if "page" in c]
    print(f"\n{item['q']}")
    print(f"  rank in PDF: {rank_of(pdf_only, item)}   rank in all {len(chunks)}: {rank_of(ranked, item)}")
    for c in ranked[:3]:
        mark = "GOLD" if is_right(c, item) else ""
        print(f"  {dot(q, c['vector']):.3f}  {c['path'][-32:]:<32}  {c['heading'][:28]:<28} {mark}")