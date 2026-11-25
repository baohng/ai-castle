# Hand-written tool loop vs SDK tool runner

Same tools (`get_invoice`, `convert_currency`), same questions, model `claude-haiku-5-5`.

| Question | Hand-written (03) | Tool runner (05) |
| --- | --- | --- |
| HD-002 in USD | 3 API calls, 110 USD | 3 API calls, 110 USD |
| HD-999 | 2 calls, "not found" | 2 calls, "not found" |
| "Xin chào" | 1 call | 1 call |
| `tool_choice: any`, limit 5 | 5 calls, no answer | 5 calls, `''` |
| `tool_choice: any`, no limit set | n/a | did not stop by itself (hit my brake at 8) |

## What the runner does for me
- Generates the schema from type hints + docstring (`Literal` -> `enum`, adds `additionalProperties: false`, no `strict`)
- Dispatches by tool name, loops on `stop_reason`, appends the assistant turn intact (incl. thinking), batches tool results
- Validates input with Pydantic and catches every exception -> `is_error: true` with `repr(e)`; traceback goes to logs only

## What it hides / does not do
- The schema and the tool results are invisible unless I print them (`to_dict()`, `generate_tool_call_response()`)
- `max_iterations` has no default limit
- Hitting the limit ends silently with no final text; the last tool call still ran (seen once)

## Takeaway
Use the runner, but always set `max_iterations` and check the last message's `stop_reason`
(`tool_use` = limit hit) to return a fallback answer.