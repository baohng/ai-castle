from vec import cosine, embed

texts = [
    "Hóa đơn của anh Nguyễn Văn An",     # S0 original
    "Hoa don cua anh Nguyen Van An",     # S1 no diacritics
    "Anh An có mấy hóa đơn?",            # S2 short name, a question
    "Chứng từ thanh toán của ông An",    # S3 same meaning, different words
    "Hóa đơn của chị Trần Thị Bình",     # S4 same template, other person
    "Thời tiết Hà Nội hôm nay thế nào",  # S5 off-topic
    "van",                               # S6 what the user typed in week 4
]

vectors = embed(texts, "document")

pairs = []
for i in range(len(texts)):
    for j in range(i+1, len(texts)):
        pairs.append((cosine(vectors[i], vectors[j]), i, j))

pairs.sort(reverse=True)
for score, i, j in pairs:
    print(f"{score:.3f} S{i} | S{j}")