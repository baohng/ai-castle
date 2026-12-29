"""Common record for every source format (Week 7)."""

from dataclasses import dataclass
from pathlib import Path

from meta import last_updated

DOCS = Path(__file__).parent.parent / "data" / "streamlit-docs" / "content"
FOLDERS = ["develop/concepts", "deploy", "get-started"]
SITE = "https://docs.streamlit.io"

@dataclass
class Record:
    doc_id: str
    format: str
    url: str
    title: str
    page: int | None
    updated: str | None
    text: str

def read_markdown(path: Path, root: Path = DOCS) -> Record:
    """One Markdown page -> one Record (front matter -> metadata, body -> text)."""
    _, front, body = path.read_text(encoding="utf-8").split("---\n", 2)
    meta = {}
    for line in front.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            meta[key.strip()] = value.strip()
    doc_id = str(path.relative_to(root))
    return Record(
        doc_id = doc_id,
        format = "md",
        url = SITE + meta["slug"],
        title = meta["title"],
        page = None,
        updated = last_updated(doc_id),
        text = body
    )

