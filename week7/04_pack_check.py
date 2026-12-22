"""Week 7, step 5: check glue_headings and pack_blocks on blocks with known lengths."""

from block_chunker import glue_headings, pack_blocks

BLOCKS = [("text", "a" * 60), ("text", "### Next"), ("text", "b" * 70),
          ("table", "t" * 150), ("text", "c" * 20)]

for chunk in pack_blocks(glue_headings(BLOCKS), size=100):
    print(len(chunk), repr(chunk[:12]))

