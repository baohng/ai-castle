"""Reciprocal Rank Fusion: merge several rankings using ranks only."""
from bm25 import score_all
from vec import dot

RRF_K = 60

def rrf(rankings: list[list[int]], k: int = RRF_K) -> list[tuple[float, int]]:
    """Each ranking lists chunk indices, best first.
    Return (fused score, chunk index), best first."""
    fused = {}
    for ranking in rankings:
        for rank, i in enumerate(ranking, start = 1):
            fused[i] = fused.get(i, 0.0) + 1 / (k + rank)
    return sorted(((s, i) for i, s in fused.items()), reverse = True)

def dense_ranking(q_vec: list[float], chunks: list[dict]) -> list[int]:
    """All chunk indices, best dot product first (rule 2)."""
    scores = [dot(q_vec, c["vector"]) for c in chunks]
    return sorted(range(len(chunks)), key = lambda i: scores[i], reverse = True)

def bm25_ranking(index: dict, question: str) -> list[int]:
    """Only chunk with BM25 score > 0, best first (rule 3)"""
    scores = score_all(index, question)
    hits = [i for i in range(len(scores)) if scores[i] > 0]
    return sorted(hits, key= lambda i: scores[i], reverse = True)