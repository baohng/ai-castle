"""Week 7, step 2: download the docs pages once and keep them on disk."""

import time
from pathlib import Path

import httpx

from records import DOCS, FOLDERS, read_markdown

HTML = Path(__file__).parent.parent / "data" / "streamlit-html"

files = [f for folder in FOLDERS for f in sorted((DOCS / folder).rglob("*.md"))]
moved, failed, modified = [], [], set()
start = time.perf_counter()

with httpx.Client(timeout=20, follow_redirects=True) as client:
    for i, f in enumerate(files, start=1):
        record = read_markdown(f)
        out = (HTML / record.doc_id).with_suffix(".html")
        if out.exists():
            continue                       # already on disk: do not download again
        r = client.get(record.url)
        if r.status_code != 200:
            failed.append((r.status_code, record.url))
        else:
            if str(r.url) != record.url:
                moved.append((record.url, str(r.url)))
            modified.add(r.headers.get("last-modified"))
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(r.text, encoding="utf-8")
        time.sleep(0.5)                    # be polite to the server
        if i % 20 == 0:
            print(i, "/", len(files))

saved = list(HTML.rglob("*.html"))
print(f"saved {len(saved)}/{len(files)} pages, {sum(p.stat().st_size for p in saved) / 1e6:.1f} MB, "
      f"{time.perf_counter() - start:.0f} s")
print("failed:", failed)
print("moved:", moved)
print("distinct last-modified:", len(modified), sorted(map(str, modified))[:3])