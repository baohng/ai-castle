"""The 20 answerable questions (16 Streamlit, 4 PDF) and the rule for a right chunk."""

import json
from pathlib import Path

from gold_map import map_gold
from pdf_questions import PDF_QUESTIONS
from questions import QUESTIONS
from vec import embed

DATA = Path(__file__).parent.parent / "data"


def streamlit_items():
    vecs = json.loads((DATA / "question_vectors.json").read_text(encoding="utf-8"))
    items = []
    for item in QUESTIONS:
        if not item["gold"]:
            continue
        keys = {("md", g): g for g in item["gold"]}
        keys.update({("html", map_gold(g)): g for g in item["gold"]})
        items.append({"q": item["q"], "vec": vecs[item["q"]], "keys": keys, "n_gold": len(item["gold"])})
    return items


def pdf_items():
    items = [item for item in PDF_QUESTIONS if item["answer"]]
    vecs = embed([item["q"] for item in items], "query")
    return [{**item, "vec": v, "n_gold": 1} for item, v in zip(items, vecs)]


def matched(r, item):
    """The gold id that chunk r answers, or None."""
    if "pages" in item:
        is_right = r["page"] in item["pages"] and item["answer"] in r["text"]
        return "pdf answer" if is_right else None
    return item["keys"].get((r["format"], f"{r['path']}#{r['section']}"))