"""Metadata helpers for the Week 7 ingest pipeline."""

import subprocess
from pathlib import Path

HISTORY = Path(__file__).parent.parent / "data" / "streamlit-docs-history"
PINNED = "af1f79c"

def last_updated(page_path: str) -> str | None:
    """Date (YYYY-MM-DD) of the last commit touching this page, as of PINNED."""
    result = subprocess.run(
        ["git", "-C", str(HISTORY), "log", "-1", "--format=%cs", PINNED, "--", "content/" + page_path],
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout.strip() or None
