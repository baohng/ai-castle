"""List the '## ' headings of one page, in order (Week 7)."""


def headings(text: str) -> list[str]:
    """Item i is the heading of section i. Section 0 (before the first '## ') has none."""
    parts = text.split("\n## ")
    return [""] + [part.split("\n")[0].strip() for part in parts[1:]]