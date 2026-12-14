def first_rank(found: list[str], gold: list[str]) -> int | None:
    """1-based rank of the first gold id in found, or None if none is there."""
    for r, key in enumerate(found, start=1):
        if key in gold:
            return r
    return None

def recall_at_k(found: list[str], gold: list[str], k: int = 5) -> float:
    """Share of the gold ids that appear in the top-k of found."""
    hits = set(found[:k]) & set(gold) # Set intersection
    return len(hits) / len(gold)

def reciprocal_rank(found: list[str], gold: list[str]) -> float:
    """1 / rank of the first gold id, or 0.0 if none is found."""
    r = first_rank(found, gold)
    return 1 / r if r else 0.0

def first_rank_multi(found: list[list[str]], gold: list[str]) -> int | None:  # NEW
    """Like first_rank, but each found chunk carries a list of labels."""
    for r, chunk_labels in enumerate(found, start=1):
        assert not isinstance(chunk_labels, str), "each found item must be a list of labels"
        if set(chunk_labels) & set(gold):
            return r
    return None


def recall_at_k_multi(found: list[list[str]], gold: list[str], k: int = 5) -> float:  # NEW
    """Share of gold ids carried by at least one top-k chunk (each gold counted once)."""
    hits = set()
    for chunk_labels in found[:k]:
        assert not isinstance(chunk_labels, str), "each found item must be a list of labels"
        hits |= set(chunk_labels) & set(gold)
    return len(hits) / len(gold)


def reciprocal_rank_multi(found: list[list[str]], gold: list[str]) -> float:  # NEW
    r = first_rank_multi(found, gold)
    return 1 / r if r else 0.0

    