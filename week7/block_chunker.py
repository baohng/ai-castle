"""Pack whole Markdown blocks into chunks of about 1,000 characters (Week 7)."""
from md_blocks import split_blocks
from records import Record

SIZE = 1000

def glue_headings(blocks: list[tuple[str, str]]) -> list[str]:
    """Attach every heading to the block right after it."""
    glued = []
    heading = ""
    for kind, block in blocks:
        if kind == "text" and block.startswith("#") and "\n" not in block:
            heading += block + "\n\n"
        else:
            glued.append(heading + block)
            heading = ""
    if heading:
        glued.append(heading.strip())
    return glued

def pack_blocks(blocks: list[str], size: int = SIZE) -> list[str]:
    """Fill each chunk with whole blocks up to `size`. A longer block stands alone."""
    chunks = []
    current = ""
    for block in blocks:
        joined = f"{current}\n\n{block}" if current else block
        if current and len(joined) > size:
            chunks.append(current)  # full: close it, start a new one
            current = block
        else:
            current = joined
    if current:
        chunks.append(current)
    return chunks

def block_chunks(record: Record) -> list[dict]:
    """One record -> chunks that stay inside one '## ' section."""
    chunks = []
    for i, part in enumerate(record.text.split("\n## ")):
        heading, body = "", part
        if i > 0:
            heading, _, body = part.partition("\n")
        prefix = f"{record.title}\n## {heading}" if heading else record.title
        for text in pack_blocks(glue_headings(split_blocks(body))):
            chunks.append({"path": record.doc_id, "title": record.title,
                           "heading": heading, "url": record.url,
                           "updated": record.updated, "sections": [i],
                           "body_len": len(text), "text": f"{prefix}\n\n{text}"})
    return chunks

