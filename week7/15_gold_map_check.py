"""Week 7, step 9: map every gold label to the web pages and compare section sizes."""

from gold_map import map_gold
from html_page import read_html
from questions import QUESTIONS
from records import DOCS, read_markdown


def section_len(text: str, gold_id: str) -> int:
    """Number of characters in the section that `gold_id` points to."""
    return len(text.split("\n## ")[int(gold_id.split("#")[1])])


gold = sorted({g for q in QUESTIONS for g in q["gold"]})
moved = 0
for g in gold:
    new_id = map_gold(g)
    doc_id = g.split("#")[0]
    n_old = section_len(read_markdown(DOCS / doc_id).text, g)
    n_new = section_len(read_html(doc_id).text, new_id)
    moved += new_id != g
    mark = "MOVED" if new_id != g else ""
    print(f"{n_new / n_old:5.2f} {n_old:6} -> {n_new:6}  {g} -> #{new_id.split('#')[1]} {mark}")

print(len(gold), "gold labels,", moved, "moved")
