import json
from anthropic import Anthropic, beta_tool
from typing import Literal
from dotenv import load_dotenv

VND_PER_UNIT = {"USD": 25000, "EUR": 27500}

INVOICES = {
    "HD-001": {"customer_name": "Nguyễn Văn An", "date": "2026-11-03",
               "total_amount": 1500000, "currency": "VND"},
    "HD-002": {"customer_name": "Trần Thị Bích", "date": "2026-11-12",
               "total_amount": 2750000, "currency": "VND"},
}

@beta_tool
def get_invoice(invoice_number: str) -> str:
    """Look up an invoice by its invoice number. Returns customer name, issue date, total amount and currency.

    Args:
        invoice_number: Invoice number exactly as written, e.g. HD-002
    """
    invoice = INVOICES.get(invoice_number)
    if invoice is None:
        raise ValueError(f"No invoice found with number {invoice_number}")
    print(f"    tool running: get_invoice: {invoice_number}")
    return json.dumps(invoice, ensure_ascii = False)

@beta_tool
def convert_currency(amount_vnd: int, to_currency: Literal["USD", "EUR"]) -> str:
    """Convert an amount in VND to another currency using the company's fixed exchange rates.

    Args:
        amount_vnd: Amount in VND
        to_currency: Target currency
    """
    if to_currency not in VND_PER_UNIT:
        raise ValueError(f"Unsupported currency: {to_currency}")
    amount = amount_vnd / VND_PER_UNIT[to_currency]
    print(f"    tool running: convert_currency: {amount_vnd} to {to_currency}")
    return json.dumps({"amount": amount, "currency": to_currency})

load_dotenv()
client = Anthropic()

QUESTIONS = [
    "Hóa đơn HD-002 bằng bao nhiêu USD?",
    "Hóa đơn HD-999 tổng bao nhiêu tiền?",
    "Xin chào",
]

SAFETY_BRAKE = 8


def run(question, **runner_options):
    print(f"\n=== {question} | options: {runner_options}")
    runner = client.beta.messages.tool_runner(
        model="claude-haiku-5-5",
        max_tokens=2000,
        tools=[get_invoice, convert_currency],
        messages=[{"role": "user", "content": question}],
        **runner_options,
    )
    calls = 0
    for message in runner:
        calls += 1
        print(f"[call {calls}] stop reason: {message.stop_reason} | blocks: {[b.type for b in message.content]}")
        if calls >= SAFETY_BRAKE:
            print("  !! our safety brake hit")
            break
    print(f"final text: {repr(''.join(b.text for b in message.content if b.type == 'text'))}")
    print(f"total API calls: {calls}")


run("Hóa đơn HD-002 bằng bao nhiêu USD?", tool_choice={"type": "any"}, max_iterations=5)
run("Hóa đơn HD-002 bằng bao nhiêu USD?", tool_choice={"type": "any"})