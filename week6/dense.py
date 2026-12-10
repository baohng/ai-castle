import json
from pathlib import Path

from search import CHUNKS
from vec import dot

QVEC_FILE = Path(__file__).parent.parent / "data" / "question_vectors.json"
QVECS = json.loads(QVEC_FILE.read_text(encoding="utf-8"))

def chunk_id(c: dict) -> str:
    return f"{c['path']}#{c['section']}"

def dense_top(q_vec: list[float], k: int = 5) -> list[tuple[float, str]]:
    """Top-k (score, chunk_id) by dot product against every chunk."""
    scored = [(dot(q_vec, c['vector']), chunk_id(c)) for c in CHUNKS]
    scored.sort(reverse=True)
    return scored[:k]
