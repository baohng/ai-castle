"""Stable keys for chunks: where a chunk lives, not what it says (Week 7)."""

from collections import Counter


def add_keys(chunks: list[dict]) -> list[dict]:
    """Add key = 'url | heading | n', n = position of the chunk inside that section."""
    seen = Counter()
    for c in chunks:
        place = f"{c['url']} | {c['heading']}"
        seen[place] += 1
        c["key"] = f"{place} | {seen[place]}"
    return chunks