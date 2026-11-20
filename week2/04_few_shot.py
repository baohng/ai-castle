import datetime
from decimal import Decimal
from extractor import PROMPT_ZERO, PROMPT_FEW, PROMPT_V1,PROMPT_V2, PROMPT_V2B, PROMPT_V3, PROMPT_V3B, Invoice, extract_parsed

CASES = [
    {
        "name": "CASE 1: tiếng Việt, đủ thông tin",
        "text": """CÔNG TY TNHH MINH PHÁT
Hóa đơn số: HD-00123    Ngày: 03/11/2026
Khách hàng: Nguyễn Văn An
2 x Bàn phím cơ    1.250.000đ
Tổng cộng: 2.500.000đ""",
        "expected": Invoice(
            invoice_number="HD-00123",
            customer_name="Nguyễn Văn An",
            date=datetime.date(2026, 11, 3),
            total_amount=Decimal("2500000"),
            currency="VND",
        ),
    },
    {
        "name": "CASE 2: tiếng Anh, USD",
        "text": """Invoice #A-77 | Date: Nov 5, 2026
Bill to: Tran Thi Binh
Web hosting (12 months) ... $96.00
TOTAL DUE: $96.00""",
        "expected": Invoice(
            invoice_number="A-77",
            customer_name="Tran Thi Binh",
            date=datetime.date(2026, 11, 5),
            total_amount=Decimal("96.00"),
            currency="USD",
        ),
    },
    {
        "name": "CASE 3: thiếu số HĐ, tên khách, năm; tiền '115k'",
        "text": """Cửa hàng Hoa Mai - phiếu bán hàng
Ngày 7 tháng 11
Cà phê sữa x3: 75k
Bánh mì x2: 40k
Tổng: 115k""",
        "expected": Invoice(
            invoice_number=None,
            customer_name=None,
            date=None,
            total_amount=Decimal("115000"),
            currency="VND",
        ),
    },
    # ---------- 7 hóa đơn mới ----------
    {
        "name": "CASE 4: tiền viết tắt '2tr5', khách có danh xưng",
        "text": """Phiếu thu số PT-0456
Ngày 12/10/2026
Khách: chị Lê Thị Hoa
Sửa máy lạnh + thay gas: 2tr5
Đã nhận đủ tiền.""",
        "expected": Invoice(
            invoice_number="PT-0456",
            customer_name="Lê Thị Hoa",
            date=datetime.date(2026, 10, 12),
            total_amount=Decimal("2500000"),
            currency="VND",
        ),
    },
    {
        "name": "CASE 5: có tiền hàng, VAT, tổng cộng; ngày viết chữ",
        "text": """HÓA ĐƠN GIÁ TRỊ GIA TĂNG
Số: 0001289
Ngày 20 tháng 10 năm 2026
Đơn vị mua hàng: Công ty TNHH Minh Phát
Cộng tiền hàng: 8.000.000
Thuế suất GTGT 10%, tiền thuế: 800.000
Tổng cộng tiền thanh toán: 8.800.000
Số tiền viết bằng chữ: Tám triệu tám trăm nghìn đồng.""",
        "expected": Invoice(
            invoice_number="0001289",
            customer_name="Công ty TNHH Minh Phát",
            date=datetime.date(2026, 10, 20),
            total_amount=Decimal("8800000"),
            currency="VND",
        ),
    },
    {
        "name": "CASE 6: bill quán ăn, dấu chấm phân cách nghìn, không có tên khách",
        "text": """QUÁN CƠM BÀ NĂM
Bill #B-3391    01/11/2026 19:42
Lẩu thái x1 ........ 450.000
Bò nướng x2 ........ 500.000
Nước ngọt x10 ...... 200.000
Cơm chiên x2 ....... 100.000
TỔNG: 1.250.000đ
Cảm ơn quý khách!""",
        "expected": Invoice(
            invoice_number="B-3391",
            customer_name=None,
            date=datetime.date(2026, 11, 1),
            total_amount=Decimal("1250000"),
            currency="VND",
        ),
    },
    {
        "name": "CASE 7: hóa đơn tiếng Đức, EUR, dấu phẩy thập phân, ngày dạng 04.11.2026",
        "text": """Café Lindenhof
Rechnung Nr. 2026-1187
Datum: 04.11.2026
Kunde: Nguyen Minh Duc
2x Kaffee        7,00 €
1x Apfelkuchen   5,50 €
Gesamtbetrag:   12,50 €
Vielen Dank für Ihren Besuch!""",
        "expected": Invoice(
            invoice_number="2026-1187",
            customer_name="Nguyen Minh Duc",
            date=datetime.date(2026, 11, 4),
            total_amount=Decimal("12.50"),
            currency="EUR",
        ),
    },
    {
        "name": "CASE 8: tiếng Anh, ngày viết chữ, dấu phẩy phân cách nghìn, có thuế",
        "text": """INVOICE  INV-5521
Issued: November 9th, 2026
Bill to: Mr. Pham Quoc Huy
Web design services ........ $1,200.00
Sales tax (8%) ............. $96.00
Amount due: $1,296.00
Payment due within 30 days.""",
        "expected": Invoice(
            invoice_number="INV-5521",
            customer_name="Pham Quoc Huy",
            date=datetime.date(2026, 11, 9),
            total_amount=Decimal("1296.00"),
            currency="USD",
        ),
    },
    {
        "name": "CASE 9: có giảm giá và đặt cọc (nhãn cần tự quyết)",
        "text": """ĐƠN HÀNG DH-7781 - ngày 06/11/2026
Khách hàng: Võ Thanh Tâm
Tổng tiền hàng: 15.000.000
Giảm giá 5%: -750.000
Thành tiền: 14.250.000
Đã đặt cọc: 5.000.000
Còn phải thanh toán: 9.250.000""",
        "expected": Invoice(
            invoice_number="DH-7781",
            customer_name="Võ Thanh Tâm",
            date=datetime.date(2026, 11, 6),
            total_amount=Decimal("14250000"),
            currency="VND",
        ),
    },
    {
        "name": "CASE 10: tin nhắn tự do, hai số tiền, ngày là hạn chuyển khoản (không phải ngày HĐ)",
        "text": """Chào anh Tuấn, em gửi lại thông tin đơn SHP-220 ạ.
Lúc đầu em báo 3.200.000 nhưng bên em miễn phí ship nên anh chỉ cần
thanh toán 3.050.000 thôi ạ. Anh chuyển khoản giúp em trước ngày 15/11 nhé.
Cảm ơn anh!""",
        "expected": Invoice(
            invoice_number="SHP-220",
            customer_name="Tuấn",
            date=None,
            total_amount=Decimal("3050000"),
            currency="VND",
        ),
    },
        {
        "name": "CASE 11: US invoice, ambiguous date, 'Ms.', label 'Client'",
        "text": """INVOICE #2026-118
Sunrise Web Studio, Austin, TX
Date: 04/05/2026
Client: Ms. Laura Chen
Website maintenance ........ $450.00
Hosting .................... $30.00
Total due: $480.00""",
        "expected": Invoice(
            invoice_number="2026-118",
            customer_name="Laura Chen",
            date=None,  # see decision below
            total_amount=Decimal("480.00"),
            currency="USD",
        ),
    },
    {
        "name": "CASE 12: mixed USD + VND, converted total, 'Bà'",
        "text": """PHIẾU THANH TOÁN TOUR
Số: T-0907
Khách hàng: Bà Nguyễn Thị Lan
Ngày lập: 20/10/2026
Tour Nhật Bản 5N4Đ: 1.150 USD
Phụ thu phòng đơn: 2.000.000 VND
Tỷ giá quy đổi: 1 USD = 25.400 VND
Tổng thanh toán: 31.210.000 VND""",
        "expected": Invoice(
            invoice_number="T-0907",
            customer_name="Nguyễn Thị Lan",
            date=datetime.date(2026, 10, 20),
            total_amount=Decimal("31210000"),
            currency="VND",
        ),
    },
    {
        "name": "CASE 13: French invoice, 'M.', label 'Client', comma decimal",
        "text": """FACTURE N° F-00031
Date : 25/09/2026
Client : M. Julien Moreau
Prestation de conseil : 1 042,08 €
TVA 20 % : 208,42 €
Total TTC : 1 250,50 €""",
        "expected": Invoice(
            invoice_number="F-00031",
            customer_name="Julien Moreau",
            date=datetime.date(2026, 9, 25),
            total_amount=Decimal("1250.50"),
            currency="EUR",
        ),
    },
]


def compare(got: Invoice, expected: Invoice) -> dict:
    """Trả về {tên trường: True/False}."""
    got_d = got.model_dump()
    exp_d = expected.model_dump()
    return {field: got_d[field] == exp_d[field] for field in exp_d}


def run(prompt, n_runs=1):
    total_correct = 0
    for _ in range(n_runs):
        for case in CASES:
            got, err = extract_parsed(case["text"], prompt)
            if got is None:
                print(case["name"], "-> FAILED:", err)
                continue
            result = compare(got, case["expected"])
            total_correct += sum(result.values())
            for field in result:
                if not result[field]:
                    print(
                        case["name"],
                        "|",
                        field,
                        "| model:",
                        repr(got.model_dump()[field]),
                        "| expected:",
                        repr(case["expected"].model_dump()[field]),
                    )
    print("Correct", total_correct, "/", len(CASES) * 5 * n_runs, "fields")


if __name__ == "__main__":
    run(PROMPT_V3B)
