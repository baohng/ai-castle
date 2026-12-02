"""Invoice tools for the chatbot (same logic as week3/03_tool_error.py)."""
import json
import sqlite3
import httpx
import time
from pathlib import Path

DB_PATH = Path(__file__).parent / "invoices.db"

RATE_URL = "https://api.frankfurter.dev/v2/rate"
RATE_TIMEOUT = 5.0
FIXED_RATES = None
SUPPORTED_CURRENCIES = {"USD", "EUR"}

BROKEN_TOOL = None

def query(sql: str, params: tuple =()) -> list[dict]:
    """Run one SELECT on the invoice db and return the rows as dicts"""
    conn = sqlite3.connect(f"{DB_PATH.as_uri()}?mode=ro", uri = True)
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute(sql, params).fetchall()
    finally:
        conn.close()
    return [dict(row) for row in rows]

def get_invoice(invoice_id: str) -> dict:
    rows = query("SELECT * FROM invoices WHERE invoice_id = ?", (invoice_id,))
    if not rows:
        raise ValueError(f"No such invoice: {invoice_id}")
    return rows[0]

def list_invoices(customer_name: str | None = None, month: str | None = None) -> dict:
    sql = "SELECT * FROM invoices WHERE 1 = 1"
    params = []
    if customer_name:
        sql += " AND customer_name LIKE '%' || ? || '%'"
        params.append(customer_name)
    if month:
        sql += " AND date LIKE ?"
        params.append(f"{month}-%")
    rows = query(sql + " ORDER BY date", tuple(params))
    return {"count": len(rows), "invoices": rows}

def fetch_rate(currency: str) -> dict:
    """Return how many USD one unit of currency is worth, and the date of that rate"""
    if FIXED_RATES is not None:
        return {"rate": FIXED_RATES[currency], "date": "fixed"}
    url = f"{RATE_URL}/{currency.lower()}/vnd"
    try:
        r = httpx.get(url, timeout = RATE_TIMEOUT)
        r.raise_for_status()
    except httpx.HTTPError as e:
        print(f"    rate fetch failed: ({e!r})")
        raise ValueError(f"Exchange rate service is unavailable right now") from e
    data = r.json()
    return {"rate": data["rate"], "date": data["date"]}


def convert_currency(amount_vnd: int, to_currency: str) -> dict:
    if to_currency not in SUPPORTED_CURRENCIES:
        raise ValueError(f"Unsupported currency: {to_currency}")
    rate = fetch_rate(to_currency)
    return {"amount": round(amount_vnd / rate["rate"], 2), "currency": to_currency, "rate_vnd": rate["rate"], "rate_date": rate["date"]}


TOOLS = {"get_invoice": get_invoice, "list_invoices": list_invoices, "convert_currency": convert_currency}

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
        "name": "list_invoices",
        "description": "List invoices, optionally filtered by customer name and/or month. Returns the count and the invoices sorted by date.",
        "input_schema": {
            "type": "object",
            "properties": {
                "customer_name": {"type": "string", "description": (
                    "Any part of the customer's name, e.g. only the given name. "
                    "Leave out honorifics such as Anh, Chị, Ông, Bà. "
                    "Matching is partial, so check the customer_name of each returned invoice; "
                    "if different customers match, ask the user which one they mean. "
                )},
                "month": {"type": "string", "description": "Month in YYYY-MM format, e.g. 2026-11"},
            },
            "required": [],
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
assert set(TOOLS) == {s["name"] for s in TOOL_SCHEMAS}, "TOOLS and TOOL_SCHEMAS names differ" 

def run_tools(content):
    """Run every tool_use block in content and return a list of tool_result blocks."""
    results = []
    for block in content:
        if block.type != "tool_use":
            continue
        print(f"    tool running: {block.name} ({block.input})")
        start = time.perf_counter()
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
        print(f"    tool done in {time.perf_counter() - start:.3f} s")
        results.append({
            "type": "tool_result",
            "tool_use_id": block.id,
            "content": output,
            "is_error": is_error,
        })
    return results

