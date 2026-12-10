from collections import Counter

from questions import QUESTIONS
from search import CHUNKS

chunk_ids = {f"{c["path"]}#{c["section"]}" for c in CHUNKS}
missing = [g for item in QUESTIONS for g in item["gold"] if g not in chunk_ids]
groups = Counter(item.get("group", "base") for item in QUESTIONS)

print(f"questions: {len(QUESTIONS)}, with gold: {sum(bool(i['gold']) for i in QUESTIONS)}")
print(f"groups: {dict(groups)}")
print(f"missing gold: {missing}")