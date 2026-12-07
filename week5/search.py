import json
from pathlib import Path

from vec import embed, cosine

CHUNKS_FILE = Path(__file__).parent.parent / "data" / "chunks.json"
CHUNKS = json.loads(CHUNKS_FILE.read_text(encoding="utf-8"))

def score_all(question: str) -> list[tuple[float, int]]:
    """Cosine score of the question against every chunk, as (score, index) pairs."""
    q = embed([question], "query")[0]
    return [(cosine(q, c["vector"]), i) for i, c in enumerate(CHUNKS)]

def search(question: str, k: int = 5) -> list[tuple[float, dict]]:
    """Return the top-k chunks for the question."""
    scored = score_all(question)
    scored.sort(reverse=True)
    return [(score, CHUNKS[i]) for score, i in scored[:k]]

