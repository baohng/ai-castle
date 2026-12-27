"""Print the text of one PDF page. Usage: 21_pdf_page_text.py <page>"""

import sys

import pdfplumber

from pdf_page import PDF
from pdf_text import page_text

page_number = int(sys.argv[1])
with pdfplumber.open(PDF, pages=[page_number]) as pdf:
    print(page_text(pdf.pages[0]))