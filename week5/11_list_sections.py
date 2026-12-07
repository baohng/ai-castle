import sys

from docs import load_chunks

word = sys.argv[1]
for c in load_chunks():
    if word in c["path"]:
        first_line = c["text"].splitlines()[0]
        print(f"{c['path']}#{c['section']}  {first_line}")