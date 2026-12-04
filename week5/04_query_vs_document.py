from vec import cosine, embed

docs = [
    "Hóa đơn của anh Nguyễn Văn An",     # D0 An, statement
    "Chứng từ thanh toán của ông An",    # D1 An, other words
    "Hóa đơn của chị Trần Thị Bình",     # D2 Binh, same template
    "Thời tiết Hà Nội hôm nay thế nào",  # D3 off-topic
]

questions = ["Anh An có mấy hóa đơn?", "van"]

doc_vectors = embed(docs, "document")
as_doc = embed(questions, "document")
as_query = embed(questions, "query")

for q in range(len(questions)):
    print(f"\n{questions[q]!r}  doc mode | query mode")
    for d in range(len(docs)):
        before = cosine(as_doc[q], doc_vectors[d])
        after = cosine(as_query[q], doc_vectors[d])
        print(f"    D{d}    {before:.3f}  |  {after:.3f}    ({after - before:+.3f})")

