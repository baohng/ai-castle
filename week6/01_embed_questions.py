import json
from pathlib import Path

from questions import QUESTIONS
from vec import embed

OUT = Path(__file__).parent.parent / "data" / "question_vectors.json"

texts = [item['q'] for item in QUESTIONS]
vectors = embed(texts, "query")
by_question = {q: v for q, v in zip(texts, vectors)} # dict comprehension

OUT.write_text(json.dumps(by_question), encoding="utf-8")
print(f"saved {len(by_question)} vectors, {len(vectors[0])} dims -> {OUT.name}, {OUT.stat().st_size:,}  bytes")
