"""Markdown docs -> chunks with keys (Week 7)."""

from block_chunker import block_chunks
from chunk_key import add_keys
from records import FOLDERS, read_markdown


def build_md(root):
    """All pages under root -> chunks with keys. No embedding here."""
    chunks = []
    for folder in FOLDERS:
        for path in sorted((root / folder).rglob("*.md")):
            chunks += block_chunks(read_markdown(path, root))
    return add_keys(chunks)