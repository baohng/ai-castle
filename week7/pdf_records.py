"""Read the chosen PDF pages into the common Record (Week 7)."""

import pdfplumber

from pdf_page import PAGES, PDF, PDF_URL
from pdf_text import page_text
from records import Record


def read_pdf():
    """One PDF page -> one Record."""
    records = []
    with pdfplumber.open(PDF, pages=PAGES) as pdf:
        made = pdf.metadata["CreationDate"]  # like "D:20261109202305Z"
        for page in pdf.pages:
            n = page.page_number
            topic = "Data Types" if n < 3000 else "PostgreSQL Limits"
            records.append(Record(
                doc_id=f"{PDF.name}/p{n}",
                format="pdf",
                url=f"{PDF_URL}#page={n}",
                title=f"PostgreSQL 18: {topic}",
                page=n,
                updated=f"{made[2:6]}-{made[6:8]}-{made[8:10]}",
                text=page_text(page),
            ))
    return records