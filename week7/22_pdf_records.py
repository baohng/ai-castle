"""Build the PDF records and check that no character was lost."""

from collections import Counter

import pdfplumber

from pdf_page import PAGES, PDF
from pdf_records import read_pdf
from pdf_text import BOTTOM, TOP


def letters(text):
    """Count letters and digits only: pipes and spaces are ours."""
    return Counter(c for c in text if c.isalnum())


records = read_pdf()
print(records[1].doc_id, records[1].url, records[1].updated)
print("records:", len(records), "chars:", sum(len(r.text) for r in records))
print("urls:", len({r.url for r in records}), "dates:", len({r.updated for r in records}))

short = min(records, key=lambda r: len(r.text))
print("shortest:", short.page, len(short.text))

bad = 0
with pdfplumber.open(PDF, pages=PAGES) as pdf:
    for page, record in zip(pdf.pages, records):
        source = letters("".join(
            c["text"] for c in page.chars
            if TOP <= (c["top"] + c["bottom"]) / 2 < BOTTOM
        ))
        output = letters(record.text)
        lost, extra = source - output, output - source
        if lost or extra:
            bad += 1
            print(f"  p{record.page} lost={dict(lost)} extra={dict(extra)}")
print("pages with a difference:", bad)