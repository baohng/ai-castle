import voyageai
from dotenv import load_dotenv

load_dotenv()
vo = voyageai.Client()

result = vo.embed(
    ["Hóa đơn HD-002 của anh Nguyễn Văn An"],
    model = "voyage-4-lite",
    input_type = "document"
)

vector = result.embeddings[0]
print("vector length: ", len(vector))
print("first 5 numbers: ", vector[:5])
print("total_token: ", result.total_tokens)
