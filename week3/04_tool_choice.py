from dotenv import load_dotenv
from anthropic import Anthropic
import json

load_dotenv()
client = Anthropic()

#Step 1: describe the tool to the model (no real code behind it yet)
GET_INVOICE_TOOL = {
    "name": "get_invoice",
    "description": "Look up an invoice by its invoice number, "
                    "Returns customer name, issue date, total amount and currency,",
    "strict": True,
    "input_schema": {
        "type": "object",
        "properties": {
            "invoice_number": {
                "type": "string",
                "description": "Invoice number exactly as written, e.g. HD-002",
            },
        },
        "required": ["invoice_number"],
        "additionalProperties": False
    },
}

CONVERT_CURRENCY_TOOL = {
    "name": "convert_currency",
    "description": "Convert an amount in VND to another currency using the company's fixed exchange rates.",
    "strict": True,
    "input_schema": {
        "type": "object",
        "properties": {
            "amount_vnd": {
                "type": "number",
                "description": "Amount in VND"
            },
            "to_currency": {
                "type": "string",
                "enum": ["USD", "EUR"]
            }
        },
        "required": ["amount_vnd", "to_currency"],
        "additionalProperties": False
    }
}

# Step 2: the "employee" - real data and real function
INVOICES = {
    "HD-001": {"customer_name": "Nguyễn Văn An", "date": "2026-11-03",
               "total_amount": 1500000, "currency": "VND"},
    "HD-002": {"customer_name": "Trần Thị Bích", "date": "2026-11-12",
               "total_amount": 2750000, "currency": "VND"},
}

VND_PER_UNIT = {"USD": 25000, "EUR": 27500}

def convert_currency(amount_vnd, to_currency):
    rate = VND_PER_UNIT.get(to_currency)
    if rate is None:
        raise ValueError(f"Unsupported currency: {to_currency}")
    return json.dumps({"amount": round(amount_vnd/rate, 2), "currency": to_currency})

def get_invoice(invoice_number):
    invoice = INVOICES.get(invoice_number)
    if invoice is None:
        raise ValueError(f"No invoice found for invoice {invoice_number}")
    return json.dumps(invoice, ensure_ascii=False)

TOOLS = {
    "get_invoice": get_invoice,
    "convert_currency": convert_currency
}

TOOL_CHOICE = {
    "type": "tool",
    "name": "get_invoice"
}

MAX_CALLS = 5
QUESTION = "Xin chào"
messsages = [{"role": "user", "content": QUESTION}]

calls = 0
while calls < MAX_CALLS:
    calls += 1
    r = client.messages.create(
        model = 'claude-haiku-5-5',
        max_tokens = 2000,
        tools = [GET_INVOICE_TOOL, CONVERT_CURRENCY_TOOL],
        # tool_choice = TOOL_CHOICE,
        tool_choice = TOOL_CHOICE if calls == 1 else {"type": "auto"},
        messages = messsages
    )
    print(f"[call {calls}] stop reason: {r.stop_reason} | blocks: {[b.type for b in r.content]}")
    messsages.append({"role": "assistant", "content": r.content})

    if r.stop_reason != "tool_use":
        break

    tool_results = []
    for block in r.content:
        if block.type == "tool_use":
            try:
                content = TOOLS[block.name](**block.input)
                is_error = False
            except ValueError as e:
                is_error = True
                content = str(e)
            print(f"    model asks: {block.name}({block.input})")
            print(f"    tool returns: {content} | is_error: {is_error}")
            tool_results.append({"type": "tool_result",
                                    "tool_use_id": block.id,
                                    "content": content,
                                    "is_error": is_error})
    messsages.append({"role": "user", "content": tool_results})

for block in r.content:
    if block.type == "text":
        print("answer:", block.text)

print("total API calls:", calls)
