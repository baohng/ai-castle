from vec import embed, length, cosine

texts = [
    "Hóa đơn HD-002 của anh Nguyễn Văn An",
    "Thời tiết Hà Nội hôm nay thế nào",
]

a,b = embed(texts, "document")

print("length of a: ", length(a))
print("cosine(a,a):", cosine(a,a))
print("cosine(a,b):", cosine(a,b))