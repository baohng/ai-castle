"""BM25 keyword search, written by hand."""
import re
import math
from collections import Counter

WORD = re.compile(r"\w+")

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
