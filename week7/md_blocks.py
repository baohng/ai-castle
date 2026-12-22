"""Split Markdown into blocks that must never be cut in half (Week 7)."""

from itertools import groupby


def line_kinds(lines: list[str]) -> list[str]:
    """Label every line: 'code', 'table', 'blank' or 'text'."""
    kinds = []
    in_code = False
    for line in lines:
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code
            kinds.append("code")
        elif in_code:
            kinds.append("code")
        elif s.startswith("|"):
            kinds.append("table")
        elif s == "":
            kinds.append("blank")
        else:
            kinds.append("text")
    return kinds

def split_blocks(text: str) -> list[tuple[str, str]]:
    """Markdown text -> list of (kind, block). Blank lines only separate blocks."""
    lines = text.split("\n")
    pairs = zip(line_kinds(lines), lines)
    blocks = []
    for kind, group in groupby(pairs, key = lambda p: p[0]):
        if kind != "blank":
            blocks.append((kind, "\n".join(line for _, line in group)))
    return blocks
