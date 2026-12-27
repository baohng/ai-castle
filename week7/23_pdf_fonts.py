"""List every font style in the PDF pages, with one example line each."""

import pdfplumber

from pdf_page import PAGES, PDF

styles = {}
with pdfplumber.open(PDF, pages=PAGES) as pdf:
    for page in pdf.pages:
        for line in page.extract_text_lines():
            first = line["chars"][0]
            key = (round(first["size"], 1), first["fontname"])
            styles.setdefault(key, []).append((page.page_number, line["text"]))

for (size, font), lines in sorted(styles.items(), reverse=True):
    page_number, text = lines[0]
    print(f"{size:>5} {font:<34} {len(lines):>5}  p{page_number}: {text[:45]}")