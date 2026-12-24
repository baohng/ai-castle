"""Week 7, step 11: Markdown chunks vs HTML chunks, question by question."""

from pathlib import Path

import pandas as pd

RESULTS = Path(__file__).parent / "results"
md = pd.read_csv(RESULTS / "blocks.csv")
html = pd.read_csv(RESULTS / "html.csv")
assert (md["question"] == html["question"]).all(), "rows are not in the same order"

df = md[["question"]].copy()
for col in ["rank", "recall", "page_rank"]:
    df[f"md_{col}"] = md[col]
    df[f"html_{col}"] = html[col]
print(df.to_string())

better = (html["rank"] < md["rank"]).sum()
worse = (html["rank"] > md["rank"]).sum()
print("rank: better", better, "| worse", worse, "| same", len(df) - better - worse)