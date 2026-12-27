"""Settings shared by the PDF scripts (Week 7)."""

from pathlib import Path

PDF = Path(__file__).parent.parent / "data" / "pdf" / "postgresql-18-A4.pdf"

# Pages in the file, counted from 1: chapter 8 and appendix K.
PAGES = [*range(187, 261), 3119, 3120]

# The same tables as real <table> tags: used as the answer key.
HTML_DIR = Path(__file__).parent.parent / "data" / "pg-html"

PDF_URL = "https://www.postgresql.org/files/documentation/pdf/18/postgresql-18-A4.pdf"