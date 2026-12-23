"""Read one saved docs.streamlit.io page (Week 7)."""
import re
from pathlib import Path

from bs4 import BeautifulSoup, Tag
from html_to_md import to_markdown
from records import Record

HTML = Path(__file__).parent.parent / "data" / "streamlit-html"


def load_article(doc_id: str) -> Tag:
    """Return the <article> that holds the page's only <h1>. Fail loudly on any other shape."""
    html = (HTML / doc_id).with_suffix(".html").read_text(encoding="utf-8")
    titles = BeautifulSoup(html, "html.parser").find_all("h1")
    assert len(titles) == 1, f"{doc_id}: {len(titles)} h1"
    article = titles[0].find_parent("article")
    assert article is not None, f"{doc_id}: h1 is outside <article>"
    return article

def load_body(doc_id: str) -> Tag:
    """The article without icons, previous/next links and the forum box."""
    body = load_article(doc_id)
    junk = body.find_all(["i", "svg", "iframe"])
    junk += body.find_all("section", class_=re.compile("^(arrowLinkContainer|psa_Container)"))
    for tag in junk:
        tag.decompose()
    return body

def read_html(doc_id: str) -> Record:
    """One saved HTML page -> one Record, the same shape as read_markdown."""
    body = load_body(doc_id)
    head = body.find_parent("html").head
    return Record(
        doc_id=doc_id,
        format="html",
        url=head.find("link", rel="canonical")["href"],
        title=head.title.get_text().removesuffix(" - Streamlit Docs"),
        page=None,
        updated=None,                      # the site does not say: unknown beats wrong
        text=to_markdown(body),
    )