"""Postgres search must rank exactly like the Python version."""

import json
from pathlib import Path

from doc_search import connect, search
from gold_map import map_gold
from metrics import recall_at_k, reciprocal_rank
from questions import QUESTIONS
from vec import dot

K = 5
DATA = Path(__file__).parent.parent / "data"
QVECS = json.loads((DATA / "question_vectors.json").read_text(encoding="utf-8"))
FIRST_ID = "SELECT min(id) AS first_id FROM doc_chunks WHERE format = %s"


def python_top(q_vec, chunks):
    """Positions of the K best chunks, computed without Postgres."""
    order = sorted(range(len(chunks)), key=lambda i: dot(q_vec, chunks[i]["vector"]), reverse=True)
    return order[:K]


with connect() as conn:
    for fmt, name in (("md", "blocks"), ("html", "html")):
        chunks = json.loads((DATA / f"{name}_chunks.json").read_text(encoding="utf-8"))
        first_id = conn.execute(FIRST_ID, (fmt,)).fetchone()["first_id"]
        same, recalls, rrs = 0, [], []
        for item in QUESTIONS:
            q_vec = QVECS[item["q"]]
            found = search(conn, q_vec, K, fmt=fmt)
            same += [r["id"] - first_id for r in found] == python_top(q_vec, chunks)
            if not item["gold"]:
                continue
            gold = [map_gold(g) for g in item["gold"]] if fmt == "html" else item["gold"]
            secs = [f"{r['path']}#{r['section']}" for r in found]
            recalls.append(recall_at_k(secs, gold, K))
            rrs.append(reciprocal_rank(secs, gold))
        print(f"{fmt:<4}  same top-5: {same}/{len(QUESTIONS)}  "
              f"recall@5 {sum(recalls) / len(recalls):.3f}  MRR {sum(rrs) / len(rrs):.3f}")