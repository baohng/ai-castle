"""Compare every PDF table row with the HTML version of the same manual."""

import pdfplumber
from bs4 import BeautifulSoup

from pdf_page import HTML_DIR, PAGES, PDF


def norm(text):
    """Drop all whitespace: line wraps differ between PDF and HTML."""
    return "".join((text or "").split())


def pdf_rows():
    rows = []
    with pdfplumber.open(PDF, pages=PAGES) as pdf:
        for page in pdf.pages:
            for table in page.extract_tables():
                for row in table[1:]:  # skip the header row
                    rows.append((f"p{page.page_number}", tuple(norm(c) for c in row)))
    return rows


def html_rows():
    rows = []
    for path in sorted(HTML_DIR.glob("*.html")):
        soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
        for tr in soup.select("div.table tbody tr"):
            cells = tuple(norm(td.get_text()) for td in tr.find_all("td"))
            rows.append((path.stem, cells))
    return rows


def show_missing(title, rows, other):
    """Print the rows that have no exact match on the other side."""
    known = {cells for _, cells in other}
    missing = [(where, cells) for where, cells in rows if cells not in known]
    print(f"\n{title}: {len(missing)}")
    for where, cells in missing:
        print(f"  {where}: {cells}")


pdf, html = pdf_rows(), html_rows()
print("pdf rows:", len(pdf), "html rows:", len(html))
show_missing("only in HTML", html, pdf)
show_missing("only in PDF", pdf, html)