"""List every table that pdfplumber finds in the chosen pages."""

import pdfplumber

from pdf_page import PAGES, PDF

total = 0
with pdfplumber.open(PDF, pages=PAGES) as pdf:
    for page in pdf.pages:
        for t in page.extract_tables():
            total += 1
            nones = sum(cell is None for row in t for cell in row)
            header = " | ".join((cell or "").replace("\n", " ") for cell in t[0])
            print(f"p{page.page_number:<5}{len(t):>3} x {len(t[0])}  none={nones:<3} {header[:60]}")

print("pages:", len(PAGES), "tables:", total)