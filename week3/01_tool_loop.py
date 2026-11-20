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

messsages = [{"role": "user", "content":"Hóa đơn HD-002 tổng bao nhiêu tiền?"}]

r = client.messages.create(
    model = 'claude-haiku-5-5',
    max_tokens = 2000,
    tools = [GET_INVOICE_TOOL],
    messages = messsages
)

print("stop_reason: ", r.stop_reason)
for block in r.content:
    print(f"---", block.type)
    print(f"{block}")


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

# find the tool_use block in the response
for block in r.content:
    if block.type == "tool_use":
        tool_block = block

result = get_invoice(tool_block.input["invoice_number"])
print(f"tool result", result)

# Append-only: the model's turn exactly as received, then our tool result
messsages.append({"role": "assistant", "content": r.content})
messsages.append({"role": "user", "content": [{
    "type": "tool_result",
    "tool_use_id": tool_block.id,
    "content": result
}]})

r2 = client.messages.create(
    model= 'claude-haiku-5-5',
    max_tokens= 2000,
    tools=[GET_INVOICE_TOOL],
    messages=messsages,
)

print("stop_reason", r2.stop_reason)
for block in r2.content:
    print("---", block.type)
    print(block)