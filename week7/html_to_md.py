"""Turn a cleaned HTML page body into Markdown-like text (Week 7)."""

import re

from bs4 import Tag


def one_line(tag: Tag) -> str:
    """Text of a tag, with every run of whitespace turned into one space."""
    return " ".join(tag.get_text().split())


def to_markdown(body: Tag) -> str:
    """Rewrite the tree piece by piece, then read it out as plain text."""
    # 1. code blocks: the language label above the code goes on the ``` line
    for pre in body.find_all("pre"):
        header = pre.find_previous_sibling("div")
        label = one_line(header) if header else ""
        if header:
            header.decompose()
        code = pre.get_text().strip("\n")
        pre.replace_with(f"\n\n```{label}\n{code}\n```\n\n")
    # 2. inline code
    for tag in body.find_all("code"):
        tag.replace_with(f"`{tag.get_text()}`")
    # 3. tables: one line per row
    for table in body.find_all("table"):
        lines = []
        for tr in table.find_all("tr"):
            cells = [one_line(cell) for cell in tr.find_all(["th", "td"])]
            lines.append("| " + " | ".join(cells) + " |")
        table.replace_with("\n\n" + "\n".join(lines) + "\n\n")
    # 4. headings: h2 -> "## "
    for h in body.find_all(re.compile("^h[1-6]$")):
        level = int(h.name[1])
        h.replace_with(f"\n\n{'#' * level} {one_line(h)}\n\n")
    # 5. list items
    for li in body.find_all("li"):
        li.insert(0, "\n- ")
    # 6. every other block ends with a blank line
    for tag in body.find_all(["p", "ul", "ol", "div", "section"]):
        tag.append("\n\n")
    return re.sub(r"\n\s*\n", "\n\n", body.get_text()).strip() + "\n"