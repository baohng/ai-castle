from metrics import first_rank_multi, recall_at_k_multi, reciprocal_rank_multi

# labels of c1, c0, c2, c3 under rule B (from step 1)
FOUND = [["#1"], ["#0", "#1"], ["#1"], ["#2"]]

for gold in (["#0"], ["#1"], ["#0", "#2"], ["#3"]):
    print(gold, first_rank_multi(FOUND, gold),
          recall_at_k_multi(FOUND, gold), reciprocal_rank_multi(FOUND, gold))

print("top-2 only:", recall_at_k_multi(FOUND, ["#0", "#2"], k=2))

try:
    first_rank_multi(["#0", "#1"], ["#0"])
except AssertionError as e:
    print("caught:", e)
    