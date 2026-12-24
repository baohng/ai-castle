"""Translate gold labels from the pinned Markdown to the web pages (Week 7)."""

from headings import headings
from html_page import read_html
from records import DOCS, read_markdown


def map_gold(gold_id: str) -> str:
    """'page.md#3' in Markdown -> the section with the same heading in HTML."""
    doc_id, number = gold_id.split("#")
    old = headings(read_markdown(DOCS / doc_id).text)
    new = headings(read_html(doc_id).text)
    heading = old[int(number)]
    assert old.count(heading) == 1, f"{gold_id}: {heading!r} repeats in Markdown"
    assert new.count(heading) == 1, f"{gold_id}: {heading!r} found {new.count(heading)}x in HTML"
    return f"{doc_id}#{new.index(heading)}"
