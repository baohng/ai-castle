"""Are the new keys unique, and which headings repeat inside one page?"""

import json
from collections import defaultdict
from pathlib import Path

from chunk_key import add_keys

DATA = Path(__file__).parent.parent / "data"
keys = {}

for name in ["blocks", "html", "pdf"]:
    chunks = add_keys(json.loads((DATA / f"{name}_chunks.json").read_text(encoding="utf-8")))
    keys[name] = {c["key"] for c in chunks}

    sections = defaultdict(set)
    for c in chunks:
        sections[(c["url"], c["heading"])].add(c["sections"][0])
    repeated = [place for place, numbers in sections.items() if len(numbers) > 1]

    print(f"{name:<7} chunks {len(chunks):>5}  unique keys {len(keys[name]):>5}  repeated headings {len(repeated)}")
    for url, heading in repeated[:5]:
        print(f"        {heading!r} in {url}")

print(f"\nkeys in both blocks and html: {len(keys['blocks'] & keys['html'])}")
print("example:", sorted(keys["blocks"])[100])