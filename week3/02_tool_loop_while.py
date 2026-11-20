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
    "input_schema": {
        "type": "object",
        "properties": {
            "invoice_number": {
                "type": "string",
                "description": "Invoice number exactly as written, e.g. HD-002",
            },
        },
        "required": ["invoice_number"],
    },
}

# Step 2: the "employee" - real data and real function
INVOICES = {
    "HD-001": {"customer_name": "Nguyễn Văn An", "date": "2026-11-03",
               "total_amount": 1500000, "currency": "VND"},
    "HD-002": {"customer_name": "Trần Thị Bích", "date": "2026-11-12",
               "total_amount": 2750000, "currency": "VND"},
}

def get_invoice(invoice_number):
    invoice = INVOICES.get(invoice_number)
    if invoice is None:
        print(f"No suck invoice found for {invoice_number}")
    return json.dumps(invoice, ensure_ascii=False)

MAX_CALLS = 5
messsages = [{"role": "user", "content":"Tổng tiền của hóa đơn HD-001 và HD-002 là bao nhiêu?"}]

calls = 0
while calls < MAX_CALLS:
    calls += 1
    r = client.messages.create(
        model = 'claude-haiku-5-5',
        max_tokens = 2000,
        tools = [GET_INVOICE_TOOL],
        messages = messsages
    )
    print(f"[call {calls}] stop reason: {r.stop_reason}")
    messsages.append({"role": "assistant", "content": r.content})

    if r.stop_reason != "tool_use":
        break

    tool_results = []
    for block in r.content:
        if block.type == "tool_use":
            result = get_invoice(block.input["invoice_number"])
            print(f"    model asks: {block.name}({block.input})")
            print(f"    tool returns: {result}")
            tool_results.append({"type": "tool_result",
                                    "tool_use_id": block.id,
                                    "content": result})
    messsages.append({"role": "user", "content": tool_results})

for block in r.content:
    if block.type == "text":
        print("answer:", block.text)

print("total API calls:", calls)
