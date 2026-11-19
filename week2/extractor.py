import datetime
from decimal import Decimal

from anthropic import Anthropic
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()
client = Anthropic()

PROMPT_ZERO = """Trích thông tin hóa đơn dưới đây thành JSON với các trường:
invoice_number, date, customer_name, total_amount, currency.
Chỉ trả về đúng một object JSON, không markdown, không giải thích. Output nên như thế này {"field":"data"}
Hóa đơn:
"""

PROMPT_V1 = """
Trích thông tin hóa đơn dưới đây thành JSON với các trường:
invoice_number, date, customer_name, total_amount, currency.
Chỉ trả về đúng một object JSON, không giải thích.
Hóa đơn:
"""

PROMPT_V2 = """
Trích thông tin hóa đơn dưới đây thành JSON với các trường:
invoice_number, date, customer_name, total_amount, currency.
Nếu không chắc chắn về một trường thì để null, không đoán. Với date: hóa đơn tiếng Việt viết theo ngày/tháng/năm; hóa đơn khác mà ngày có thể đọc theo hai cách (ví dụ 04/05/2026) hoặc thiếu năm thì date là null.
Chỉ trả về đúng một object JSON, không giải thích.
Hóa đơn:
"""

PROMPT_FEW = """Trích thông tin hóa đơn dưới đây thành JSON với các trường:
invoice_number, date, customer_name, total_amount, currency.
Chỉ trả về đúng một object JSON, không markdown, không giải thích. Ouput nên như thế này {"field":"data"}

Ví dụ 1
Hóa đơn:
Phiếu xuất kho PX-031 - 02/09/2026
Người nhận: Ms. Hoang Lan Anh
Tổng: 640.000đ
Kết quả: {"invoice_number": "PX-031", "customer_name": "Hoang Lan Anh", "date": "2026-09-02", "total_amount": 640000, "currency": "VND"}

Ví dụ 2
Hóa đơn:
Đơn hàng ĐH-55, ngày 10/08/2026. Khách: anh Bảo
Tổng cộng: 4.000.000. Đã cọc 1.000.000. Hạn thanh toán phần còn lại: 20/08/2026
Kết quả: {"invoice_number": "ĐH-55", "customer_name": "Bảo",  "date": "2026-08-10", "total_amount": 4000000, "currency": "VND"}

Ví dụ 3
Hóa đơn:
Tiệm bánh Hồng - 2 bánh kem 360k - ngày 3/9
Kết quả: {"invoice_number": null, "customer_name": null,  "date": null,"total_amount": 360000, "currency": "VND"}

Hóa đơn:
"""

class Invoice(BaseModel):
    invoice_number: str | None = None
    customer_name: str | None = None
    date: datetime.date | None
    total_amount: Decimal = Field(decimal_places=2)
    currency: str


def extract_parsed(text, prompt=PROMPT_ZERO):
    r = client.messages.parse(
        model="claude-haiku-5-5",
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt + text}],
        output_format=Invoice,
    )
    if r.stop_reason in ("refusal", "max_tokens"):
        return None, r.stop_reason
    return r.parsed_output, None
