from dense import QVECS, dense_top
from metrics import (first_rank, recall_at_k, reciprocal_rank,
                     first_rank_multi, recall_at_k_multi, reciprocal_rank_multi)
from questions import QUESTIONS

K = 5
answerable = [item for item in QUESTIONS if item["gold"]]

same, recalls, rrs = 0, [], []
for item in answerable:
    gold = item["gold"]
    ids = [cid for _, cid in dense_top(QVECS[item["q"]], K)]
    multi = [[cid] for cid in ids]  # each old chunk carries exactly one label: itself
    old = (first_rank(ids, gold), recall_at_k(ids, gold, K), reciprocal_rank(ids, gold))
    new = (first_rank_multi(multi, gold), recall_at_k_multi(multi, gold, K),
           reciprocal_rank_multi(multi, gold))
    same += old == new
    recalls.append(new[1])
    rrs.append(new[2])

print(f"same on {same}/{len(answerable)} questions")
print(f"recall@5: {sum(recalls) / len(recalls):.3f}  MRR: {sum(rrs) / len(rrs):.3f}")