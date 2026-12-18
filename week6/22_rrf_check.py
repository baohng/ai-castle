"""Check rrf() on the 4-chunk toy from step 1 (answer known: A > C > D > B)."""
from hybrid import rrf

NAMES = ["A", "B", "C", "D"]
dense = [0, 1, 2, 3]    # A, B, C, D
bm25 = [2, 0, 3]        # C, A, D

for score, i in rrf([dense, bm25]):
    print(NAMES[i], round(score, 5))

print("dense only:", [NAMES[i] for _, i in rrf([dense])])