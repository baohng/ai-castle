"""Week 7, step 3: real last-updated date for every page (as of the pinned commit)."""

import time
from collections import Counter

from docs import load_pages
from meta import last_updated

pages = load_pages()
start = time.perf_counter()
dates = {p["path"]: last_updated(p["path"])  for p in pages}
print(f"{len(dates)} pages, {time.perf_counter() - start:.1f} s")

print("caching:", dates["develop/concepts/architecture/caching.md"])
print("None:", sum(d is None for d in dates.values()))

values = sorted(d for d in dates.values() if d)
print("distinct dates:", len(set(values)))
print("oldest:", values[0], " newest:", values[-1])
print("by year:", dict(sorted(Counter(d[:4] for d in values).items())))
