"""Look inside one PDF page: words, drawn lines, guessed tables."""

from pathlib import Path

import pdfplumber

PDF = Path(__file__).parent.parent / "data" / "pdf" / "postgresql-18-A4.pdf"
PAGE = 188  # page in the file, counted from 1

with pdfplumber.open(PDF) as pdf:
    page = pdf.pages[PAGE - 1]  # the list counts from 0

    words = page.extract_words()
    print("words:", len(words))
    for w in words[:5]:
        print(f"  {w['text']:<12} x0={w['x0']:.1f} top={w['top']:.1f}")

    print("lines:", len(page.lines), "rects:", len(page.rects))

    tables = page.extract_tables()
    print("tables:", len(tables))
    for t in tables:
        print(f"--- {len(t)} rows x {len(t[0])} cols")
        print("first:", t[0])
        print("last: ", t[-1])