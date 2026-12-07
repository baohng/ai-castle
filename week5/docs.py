from pathlib import Path

DOCS = Path(__file__).parent.parent / "data" / "streamlit-docs" / "content"
FOLDERS = ["develop/concepts", "deploy", "get-started"]

def read_page(path: Path) -> dict:
    """Split one page into its title and its body (front matter removed)."""
    _, front, body = path.read_text(encoding="utf-8").split("---\n", 2)
    title = ""
    for line in front.splitlines():
        if line.startswith("title:"):
            title = line.split(":", 1)[1].strip()
    return {"path": str(path.relative_to(DOCS)), "title": title, "body": body}

def load_pages() -> list[dict]:
    files = []
    for folder in FOLDERS:
        files += sorted((DOCS / folder).rglob("*.md"))
    return [read_page(f) for f in files]

def split_section(page: dict) -> list[dict]:
    """Cut the page body at every '## ' heading. Chunk 0 is the text before the first one"""
    chunks = []
    for i, part in enumerate(page["body"].split("\n## ")):
        text = part if i == 0 else "## " + part
        chunks.append({"path": page["path"], "title": page["title"], "section": i, "text": text.strip()})
    return chunks

def load_chunks() -> list[dict]:
    chunks = []
    for page in load_pages():
        chunks += split_section(page)
    return chunks

