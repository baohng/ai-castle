"""Turn one PDF page into Markdown-like text, tables included (Week 7)."""

# Measured on all 76 pages: header at 38, content from 74 to 761, footer at 795.
TOP, BOTTOM = 60, 780
# (font, size) -> Markdown mark, read from the output of 23_pdf_fonts.py.
MARKS = {
    ("Helvetica-Bold", 24.9): "# ",
    ("Helvetica-Bold", 20.7): "## ",
    ("Helvetica-Bold", 17.3): "### ",
    ("Helvetica-Bold", 14.4): "#### ",
    ("Times-Bold", 12.0): "##### ",  # table captions
}

# Space between lines: about 3 inside a paragraph, 10 or more between two.
GAP = 7

def table_to_markdown(rows):
    """One line per row, same format as html_to_md.py."""
    lines = []
    for row in rows:
        cells = [" ".join((cell or "").split()) for cell in row]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def text_between(page, top, bottom):
    """One horizontal strip as text, with heading marks and blank lines."""
    def inside(obj):
        return top <= (obj["top"] + obj["bottom"]) / 2 < bottom

    out = []
    last_bottom, last_mark = None, ""
    for line in page.filter(inside).extract_text_lines():
        first = line["chars"][0]
        mark = MARKS.get((first["fontname"], round(first["size"], 1)), "")
        if out and (mark or last_mark or line["top"] - last_bottom > GAP):
            out.append("")  # blank line: a new block starts here
        out.append(mark + line["text"])
        last_bottom, last_mark = line["bottom"], mark
    return "\n".join(out)


def page_text(page):
    """Text above a table, the table, then the text below it."""
    parts = []
    y = TOP
    for table in page.find_tables():
        _, top, _, bottom = table.bbox
        parts.append(text_between(page, y, top))
        parts.append(table_to_markdown(table.extract()))
        y = bottom
    parts.append(text_between(page, y, BOTTOM))
    return "\n\n".join(part for part in parts if part)