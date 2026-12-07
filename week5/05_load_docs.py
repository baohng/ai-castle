from pathlib import Path

DOCS = Path(__file__).parent.parent / "data" / "streamlit-docs" / "content"
FOLDERS = ["develop/concepts", "deploy", "get-started"]

files = []
for folder in FOLDERS:
    files += sorted((DOCS / folder).rglob("*.md"))

print(f"{len(files)} files")
sizes = [len(f.read_text(encoding="utf-8")) for f in files]
print(f"{sum(sizes):,} characters, largest {max(sizes):,}, smallest {min(sizes):,}")
for f in files[:3]:
    print(f.relative_to(DOCS))
