import re  # NEW
from docs import split_section  # NEW

def titled_chunks(page: dict) -> list[dict]:  # NEW
    """Same cuts as the '## ' baseline, but every chunk starts with the page title."""
    chunks = []
    for part in split_section(page):
        chunks.append({"path": page["path"], "title": page["title"],
                       "sections": [part["section"]],
                       "text": f"{page['title']}\n\n{part['text']}"})
    return chunks

SENTENCE_END = re.compile(r"(?<=[.!?])\s+|\n\s*\n")  # NEW: after . ! ? + spaces, or a blank line

def labels(start: int, end: int, spans: list[tuple[int,int]]) -> list[int]:
    """Rule B: chunk [start, end) carries section i if they overlap
    by at least half of the shorter of the two."""
    found = []
    for i, (s, e) in enumerate(spans):
        overlap = min(end, e) - max(start, s) # negative = no overlap
        if overlap >= min(end - start, e - s) / 2:
            found.append(i)
    return found

SIZE = 1000

def section_spans(body: str) -> list[tuple[int,int]]:
    """(start, end) of each '## ' section, cut exactly like split_section."""
    spans = []
    pos = 0
    for part in body.split("\n## "):
        spans.append((pos, pos + len(part)))
        pos += len(part) + len("\n## ")
    return spans

def fixed_chunks(page: dict, size: int = SIZE) -> list[dict]:
    """Cut the body every `size` characters, ignoring headings."""
    body = page["body"]
    spans = section_spans(body)
    chunks = []
    for start in range(0, len(body), size):
        end = min(start + size, len(body))
        chunks.append({"path": page["path"], "title": page["title"],
                        "start": start, "end": end,
                        "sections": labels(start, end, spans),
                        "text": body[start:end]})
    return chunks

def sentence_spans(body: str) -> list[tuple[int, int]]:  # NEW
    """(start, end) of each sentence. Each sentence keeps its trailing spaces,
    so the spans cover the whole body with no gaps."""
    cuts = [m.end() for m in SENTENCE_END.finditer(body)]
    starts = [0] + cuts
    ends = cuts + [len(body)]
    return [(s, e) for s, e in zip(starts, ends) if e > s]


OVERLAP = 200  # NEW


def pack(sents: list[tuple[int, int]], size: int = SIZE,
         overlap: int = OVERLAP) -> list[tuple[int, int]]:  # NEW
    """Group whole sentences into (start, end) chunks of at most `size` chars.
    Each next chunk repeats the last sentences of the previous one, up to `overlap` chars.
    A single sentence longer than `size` becomes its own chunk."""
    out = []
    i = 0  # first sentence of the current chunk
    while i < len(sents):
        j = i  # last sentence of the current chunk
        while j + 1 < len(sents) and sents[j + 1][1] - sents[i][0] <= size:
            j += 1
        out.append((sents[i][0], sents[j][1]))
        if j + 1 == len(sents):
            break
        nxt = j + 1  # first sentence of the next chunk
        while nxt - 1 > i and sents[j][1] - sents[nxt - 1][0] <= overlap:
            nxt -= 1
        i = nxt
    return out


def sentence_chunks(page: dict, size: int = SIZE, overlap: int = OVERLAP) -> list[dict]:  # NEW
    """Whole-sentence chunks with overlap, labelled with rule B."""
    body = page["body"]
    spans = section_spans(body)
    chunks = []
    for start, end in pack(sentence_spans(body), size, overlap):
        chunks.append({"path": page["path"], "title": page["title"],
                       "start": start, "end": end,
                       "sections": labels(start, end, spans),
                       "text": body[start:end]})
    return chunks