import math
import random

logits = {"đẹp": 2.0, "nóng": 1.2, "lạnh": 0.7, "tím": -0.5}


def softmax(logits):
    m = max(logits.values())
    exps = {}
    for token, score in logits.items():
        exps[token] = math.exp(score - m)
        print(f"{exps[token]} - {math.exp(score - m)}")
    total = sum(exps.values())

    probs = {}
    for token, e in exps.items():
        probs[token] = e / total
    return probs


def apply_temperature(logits, T):
    scaled = {}
    for token, score in logits.items():
        scaled[token] = score / T
        print(f"{scaled[token]} - {score}/{T}")
    return scaled


def sample(probs, n):
    tokens = list(probs.keys())
    weights = list(probs.values())
    return random.choices(tokens, weights=weights, k=n)


def normalize(d):
    total = sum(d.values())
    result = {}
    for token, p in d.items():
        result[token] = p / total
    return result


def top_k(probs, k):
    ranked = sorted(probs.items(), key=lambda item: item[1], reverse=True)
    return normalize(dict(ranked[:k]))


def top_p(probs, p):
    ranked = sorted(probs.items(), key=lambda item: items[1], reverse=True)
    kept = {}
    cumulative = 0
    for token, prob in ranked:
        kept[token] = prob
        cumulative += prob
        if cumulative >= p:
            break
    return normalize(kept)


print(top_k(softmax(apply_temperature(logits, 2.0)), 2))
# for T in [0.2, 1.0, 2.0]:
#     probs = softmax(apply_temperature(logits, T))
#     samples = sample(probs, 1000)
#     print(f"\nT = {T}")
#     for token in logits:
#         print(f"    {token:6} {samples.count(token)}")
