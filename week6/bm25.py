"""BM25 keyword search, written by hand."""
import re
import math
from collections import Counter

WORD = re.compile(r"\w+")

K1 = 1.5     # How fast repeated words saturate
B = 0.75    # how strongly long chunks are penalised

def tokenize(text):
    """Lowercase, then keep runs of letters, digits and underscore."""
    return WORD.findall(text.lower())

def build_index(docs):
    """docs: list of token lists. Compute once, reuse for every query."""
    n = len(docs)
    df = Counter()
    for tokens in docs:
        df.update(set(tokens))
    idf = {w: math.log(1 + (n - k + 0.5) / (k + 0.5)) for w, k in df.items()}
    lens = [len(tokens) for tokens in docs]
    return {
        "tfs": [Counter(tokens) for tokens in docs],
        "idf": idf,
        "lens": lens,
        "avg_len": sum(lens) / n
    }

def score_all(index, query):
    """Return one BM25 score per doc, in the same order as the docs."""
    words = tokenize(query)
    scores = []
    for tf, length in zip(index["tfs"], index["lens"]):
        norm = K1 * (1 - B + B * length / index["avg_len"])
        s = 0.0
        for w in words:
            if w not in tf:
                continue
            s += index["idf"][w] * tf[w] * (K1 + 1) / (tf[w] + norm)
        scores.append(s)
    return scores

def explain(index, query, i):  # NEW
    """Points each query word adds to doc i (only words the doc contains)."""
    tf = index["tfs"][i]
    norm = K1 * (1 - B + B * index["lens"][i] / index["avg_len"])
    return {w: round(index["idf"][w] * tf[w] * (K1 + 1) / (tf[w] + norm), 2)
            for w in tokenize(query) if w in tf}
