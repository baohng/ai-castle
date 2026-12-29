"""Compare stored chunks with fresh chunks: what to embed, keep and delete (Week 7)."""

import hashlib


def text_hash(text: str) -> str:
    """Fingerprint of the text. Same text -> same hash, on any day and any machine."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def make_plan(old: dict[str, str], new: dict[str, str]) -> dict[str, set[str]]:
    """old and new map key -> hash. Every key lands in exactly one group."""
    both = old.keys() & new.keys()
    return {
        "new": new.keys() - old.keys(),
        "changed": {k for k in both if old[k] != new[k]},
        "same": {k for k in both if old[k] == new[k]},
        "deleted": old.keys() - new.keys(),
    }