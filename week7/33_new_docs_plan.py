"""How much of the Markdown store must be embedded again for the new docs?"""

import json
from collections import Counter
from pathlib import Path

from block_chunker import block_chunks
from chunk_key import add_keys
from records import DOCS, FOLDERS, read_markdown
from sync_plan import make_plan, text_hash

DATA = Path(__file__).parent.parent / "data"
NEW_DOCS = DATA / "streamlit-docs-new" / "content"


def build(root):
    """All pages under root -> chunks with keys. No embedding here."""
    chunks = []
    for folder in FOLDERS:
        for path in sorted((root / folder).rglob("*.md")):
            chunks += block_chunks(read_markdown(path, root))
    return add_keys(chunks)


def hashes(chunks):
    return {c["key"]: text_hash(c["text"]) for c in chunks}


def show(title, plan, total):
    embed = plan["new"] | plan["changed"]
    print(f"\n{title}")
    print("  " + "  ".join(f"{group} {len(keys)}" for group, keys in plan.items()))
    print(f"  to embed: {len(embed)} of {total} ({len(embed) / total:.1%})")
    return embed


stored = hashes(add_keys(json.loads((DATA / "blocks_chunks.json").read_text(encoding="utf-8"))))
show("control: stored -> old docs", make_plan(stored, hashes(build(DOCS))), len(stored))

fresh = hashes(build(NEW_DOCS))
embed = show("real: stored -> new docs", make_plan(stored, fresh), len(fresh))

pages = Counter(key.split(" | ")[0] for key in embed)
print(f"\npages with something to embed: {len(pages)}")
for url, n in pages.most_common(5):
    print(f"  {n:>3}  {url}")