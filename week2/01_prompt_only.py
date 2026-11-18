import json

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic()

invoices = [
    """CÔNG TY TNHH MINH PHÁT
Hóa đơn số: HD-00123    Ngày: 03/11/2026
Khách hàng: Nguyễn Văn An
2 x Bàn phím cơ    1.250.000đ
Tổng cộng: 2.500.000đ""",
    """Invoice #A-77 | Date: Nov 5, 2026
Bill to: Tran Thi Binh
Web hosting (12 months) ... $96.00
TOTAL DUE: $96.00""",
    """Cửa hàng Hoa Mai - phiếu bán hàng
Ngày 7 tháng 11
Cà phê sữa x3: 75k
Bánh mì x2: 40k
Tổng: 115k""",
]

prompt = """Trích thông tin hóa đơn dưới đây thành JSON với các trường:
invoice_number, date, customer_name, total_amount, currency.
Chỉ trả về đúng một object JSON, không markdown, không giải thích. Ouput nên như thế này {"field":"data"}
Hóa đơn:
"""

ok = 0
for inv in invoices:
    r = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt + inv}],
        output_config={"effort": "low"},
    )
    text = "".join(b.text for b in r.content if b.type == "text")
    try:
        data = json.loads(text)
        ok += 1
        print("OK:", data["total_amount"], type(data["total_amount"]))
    except json.JSONDecodeError as e:
        print("LỖI:", e)
print(f"{ok}/{len(invoices)} parse được")
