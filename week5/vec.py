import math

import voyageai
from dotenv import load_dotenv

load_dotenv()
vo = voyageai.Client()
MODEL = "voyage-4-lite"

def embed(texts: list[str], kind: str | None) -> list[list[float]]:
    """Return one vector per text. kind is 'query' or "document"."""
    result = vo.embed(texts, model = MODEL, input_type = kind)
    print(f"[embed] {len(texts)} texts, {result.total_tokens} tokens")
    return result.embeddings


def length(v: list[float]) -> float:
    return math.sqrt(sum(x * x for x in v))


def cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a,b))
    return dot / (length(a) * length(b))

def dot(a: list[float], b: list[float]) -> float:
    """Dot product. Equals cosine when both vector have length 1 (Voyage vectors do)."""
    return sum(x * y for x, y in zip(a, b))

