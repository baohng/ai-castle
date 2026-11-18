import json

from anthropic import Anthropic
from dotenv import load_dotenv
from extractor import Invoice, extract_parsed
from pydantic import ValidationError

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


def extract(invoice_text, max_retries=2):
    messages = [{"role": "user", "content": prompt + invoice_text}]
    for attempt in range(max_retries + 1):
        r = client.messages.create(
            model="claude-haiku-5-5",
            max_tokens=2000,
            messages=messages,
            output_config={"effort": "low"},
        )
        if r.stop_reason in ("refusal", "max_tokens"):
            return None, attempt
        raw = "".join(b.text for b in r.content if b.type == "text")
        try:
            return Invoice(**json.loads(raw)), attempt
        except (json.JSONDecodeError, ValidationError) as e:
            print(f"    Lần {attempt}: {e}")
            messages.append({"role": "assistant", "content": r.content})
            messages.append(
                {
                    "role": "user",
                    "content": f"JSON chưa hợp lệ:\n{e}\nChỉ trả lại JSON đã sửa.",
                }
            )
    return None, attempt


SO_LAN = 3


print(json.dumps(Invoice.model_json_schema(), indent=2, ensure_ascii=True))
for i, text in enumerate(invoices):
    invoice, _ = extract_parsed(text)
    print(f"\nHD{i + 1}:", invoice)

# for i, text in enumerate(invoices):
#     dem = {"lan_0": 0, "retry": 0, "that_bai": 0}
#     for _ in range(SO_LAN):
#         invoice, attempt = extract_parsed(text)
#         if invoice is None:
#             dem["that_bai"] += 1
#         elif attempt == 0:
#             dem["lan_0"] += 1
#         else:
#             dem["retry"] += 1
#         if i == 2 and invoice is not None:
#             print(" HD3 date =", invoice.date)
#     print(f"Hoa don {i + 1}: {dem}")
