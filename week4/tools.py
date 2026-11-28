"""Invoice tools for the chatbot (same logic as week3/03_tool_error.py)."""
import json

INVOICES = {
    "HD-001": {"customer_name": "Nguyễn Văn An", "date": "2026-11-03", "total_vnd": 1500000},
    "HD-002": {"customer_name": "Trần Thị Bích", "date": "2026-11-12", "total_vnd": 2750000},
}
VND_PER_UNIT = {"USD": 25000, "EUR": 27500}

BROKEN_TOOL = None

def get_invoice(invoice_id: str) -> dict:
    invoice = INVOICES.get(invoice_id)
    if invoice is None:
        raise ValueError(f"No such invoice: {invoice_id}")
    return {"invoice_id": invoice_id, **invoice}


def convert_currency(amount_vnd: int, to_currency: str) -> dict:
    if to_currency not in VND_PER_UNIT:
        raise ValueError(f"Unsupported currency: {to_currency}")
    return {"amount": amount_vnd / VND_PER_UNIT[to_currency], "currency": to_currency}


TOOLS = {"get_invoice": get_invoice, "convert_currency": convert_currency}

TOOL_SCHEMAS = [
    {
        "name": "get_invoice",
        "description": "Look up an invoice by ID. Returns customer name, date and total in VND.",
        "input_schema": {
            "type": "object",
            "properties": {"invoice_id": {"type": "string", "description": "Invoice ID, e.g. HD-001"}},
            "required": ["invoice_id"],
        },
    },
    {
        "name": "convert_currency",
        "description": "Convert an amount in VND to USD or EUR.",
        "input_schema": {
            "type": "object",
            "properties": {
                "amount_vnd": {"type": "integer", "description": "Amount in VND"},
                "to_currency": {"type": "string", "enum": ["USD", "EUR"]},
            },
            "required": ["amount_vnd", "to_currency"],
        },
    },
]

def run_tools(content):
    """Run every tool_use block in content and return a list of tool_result blocks."""
    results = []
    for block in content:
        if block.type != "tool_use":
            continue
        print(f"    tool running: {block.name} ({block.input})")
        try:
            if block.name == BROKEN_TOOL:
                raise TypeError(f"drill: tool crashed unexpectedly")
            output = json.dumps(TOOLS[block.name](**block.input), ensure_ascii = False)
            is_error = False
        except ValueError as e:
            output = str(e)
            is_error = True
        except Exception as e:
            print(f"    tool crashed: {e!r}")
            output = f"Tool {block.name} failed unexpectedly ({type(e).__name__})"
            is_error = True
        results.append({
            "type": "tool_result",
            "tool_use_id": block.id,
            "content": output,
            "is_error": is_error,
        })
    return results

