"""Toy pages with a known answer for make_plan()."""

from sync_plan import make_plan, text_hash

OLD = {
    "Intro": "Caching stores results.",
    "Minimal example": "Use st.cache_data.",
    "Basic usage": "Set ttl to expire.",
    "Advanced usage": "Cache a model.",
}
NEW = {
    "Intro": "Caching stores results.",
    "Install": "Run pip install streamlit.",
    "Minimal example": "Use  st.cache_data.",
    "Advanced topics": "Cache a model.",
    "Basic usage": "Set ttl to expire.",
}


def hashes(page):
    return {key: text_hash(text) for key, text in page.items()}


def show(title, plan):
    print(f"\n{title}")
    for group, keys in plan.items():
        print(f"  {group:<8} {len(keys)}  {sorted(keys)}")
    print(f"  to embed: {len(plan['new']) + len(plan['changed'])}")


first = make_plan(hashes(OLD), hashes(NEW))
show("run 1: OLD -> NEW", first)
show("run 2: NEW -> NEW", make_plan(hashes(NEW), hashes(NEW)))

assert len(first["new"]) + len(first["changed"]) + len(first["same"]) == len(NEW)
assert len(first["deleted"]) + len(first["changed"]) + len(first["same"]) == len(OLD)
print("\nno key lost")