"""Score four filter settings, and list the questions each one loses."""

from doc_search import connect, search
from filter_eval_set import matched, pdf_items, streamlit_items

SINCE = "2026-10-01"
GROUPS = [("Streamlit", "md", streamlit_items()), ("PDF", "pdf", pdf_items())]

with connect() as conn:
    for group, fmt, items in GROUPS:
        cases = {
            "no filter": {},
            "right format": {"fmt": fmt},
            "date, keep unknown": {"since": SINCE},
            "date, drop unknown": {"since": SINCE, "keep_unknown": False},
        }
        print(f"\n{group} ({len(items)} questions)")
        base = set()
        for name, filters in cases.items():
            hits, recall, rr = set(), 0, 0
            for item in items:
                gold = [matched(r, item) for r in search(conn, item["vec"], **filters)]
                found = [g for g in gold if g]
                if found:
                    hits.add(item["q"])
                    recall += len(set(found)) / item["n_gold"]
                    rr += 1 / (gold.index(found[0]) + 1)
            n = len(items)
            print(f"  {name:<20} hit@5 {len(hits):>2}/{n}  recall@5 {recall / n:.3f}  MRR {rr / n:.3f}")
            if name == "no filter":
                base = hits
            for q in sorted(base - hits):
                print(f"      lost:   {q[:60]}")
            for q in sorted(hits - base):
                print(f"      gained: {q[:60]}")