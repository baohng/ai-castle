# Invoice assistant: a Claude chatbot with real tools
 
**Live app:** https://ai-castle-invoice-app.streamlit.app/
 
A Streamlit chat app where Claude (`claude-haiku-5-5`) answers questions about invoices. It looks invoices up in a SQLite database and converts amounts from VND to USD or EUR with live exchange rates. The tool loop is written by hand with the Anthropic Python SDK, without an agent framework.
 
Try:
 
- `Hóa đơn HD-002 bằng bao nhiêu USD?`
- `Anh An có mấy hóa đơn?`
- `Tháng 11/2026 có những hóa đơn nào?`
 
The data is a sample of 5 invoices (`db_setup.py`).
 
## Architecture
 
```
browser ── app.py (Streamlit) ──stream──► Claude API (claude-haiku-5-5, effort "low", 3 tools)
                │
                └── run_tools() ──► get_invoice, list_invoices ──► SQLite invoices.db (read-only)
                                └─► convert_currency ───────────► Frankfurter rate API (5 s timeout)
```
 
| File | Role |
| --- | --- |
| `app.py` | Chat UI, tool loop (max 5 calls per question), error handling, cost caption |
| `tools.py` | The 3 tools, their JSON schemas, and `run_tools()` which turns every `tool_use` block into a `tool_result` |
| `usage.py` | Token and cost per question from `response.usage` |
| `db_setup.py` | Rebuilds `invoices.db` with the sample data |
 
**Two ledgers.** `api_messages` holds exactly what is sent to the API (including `tool_use` and `tool_result` blocks, sent back unchanged). `chat_log` holds what is drawn on the page (text, tool status boxes, cost line). When a question fails, `api_messages` is rolled back to where that question started, so the API history never ends with a `tool_use` that has no `tool_result`.
 
## Failure handling
 
| What breaks | What the user sees | How |
| --- | --- | --- |
| Claude API slow or down | "Sorry, something went wrong. Please send your question again." | `Anthropic(timeout=20.0, max_retries=1)`, then rollback |
| Invoice database missing or broken | Claude says the database is unavailable and suggests trying later | `sqlite3.Error` becomes a user-safe `ValueError`; details go to the server log |
| Exchange rate API slow, down or returning an error | Claude says the rate service is unavailable, still gives the VND amount, does not guess a rate | `httpx` timeout 5 s + `raise_for_status()` |
| Unsupported currency | Rejected before any network call | Checked in `convert_currency` |
| A bug in a tool | A generic "internal error" for that tool; the chat keeps working | Catch-all in `run_tools()`, logged |
| Question needs too many steps | A short warning | `MAX_CALLS = 5`, then rollback |
| Answer cut off (`max_tokens`, `refusal`, …) | A short warning | Any `stop_reason` other than `end_turn` / `tool_use` rolls back |
| Uncaught exception | Generic Streamlit error, no traceback | `.streamlit/config.toml`: `showErrorDetails = "none"` |
 
A `system` prompt keeps the assistant on invoices and currency conversion, asks it to take every amount and rate from the tools, to state the rate and its date, and to explain failures without technical details.
 
## Measurements
 
Claude Haiku 5.5, effort `low`, measured on 2–3 Dec 2026.
 
| Question | Calls | Input / output tokens | Cost |
| --- | --- | --- | --- |
| `Xin chào` | 1 | 963 / 111 | $0.000152 |
| Off-topic request (a poem) → politely declined | 1 | 1,096 / 137 | $0.000178 |
| `HD-002 bằng bao nhiêu USD?` (deployed app) | 3 | 3,406 / 296 (47 thinking) | $0.000489 |
| `HD-002 bằng bao nhiêu?` while the database is unavailable | 2 | 2,595 / 122 | $0.000321 |
 
- **Input is about 2/3 of the cost.** Every call re-sends the tool schemas, the `system` prompt and the whole conversation; the `system` prompt alone adds 184 tokens per call.
- **The number of calls drives cost more than prompt length.** A question that needs 3 calls costs about 3× a greeting.
- **Tool latency:** `get_invoice` ~0.002 s (SQLite), `convert_currency` ~0.24 s (network), about 120× slower.
- **Effort:** on 3 test questions × 2 runs, `low`, `medium` and `high` were equally correct; `high` cost 12% more. The app uses `low`.
 
## Known limitations
 
- Name search is accent-sensitive: `van` does not match `Văn`. Very short names (e.g. `n`) match almost everything, and `%` / `_` typed by a user act as SQL wildcards.
- Claude formats numbers and dates itself (e.g. `83,3%` vs `83,33%`, `12/11/2026` vs `2026-11-12`); tests should check values with a tolerance, not exact text.
- Live exchange rates can change several times a day, so the same question can give a slightly different answer.
- `httpx` timeouts apply per phase (connect, read), so one rate request can take a little over 5 s in the worst case.
- `refusal` and `model_context_window_exceeded` are handled by the generic branch but were not tested on purpose.
- No per-user rate limit. The public app runs on a dedicated API key with a monthly spending limit.
- Total request latency and total session cost are not shown in the UI yet.
 
## Run locally
 
Requires [uv](https://docs.astral.sh/uv/) and an Anthropic API key.
 
```bash
uv sync
echo 'ANTHROPIC_API_KEY=sk-ant-...' > .env
uv run python project1-invoice-chatbot/db_setup.py   # optional: the sample db is committed
uv run streamlit run project1-invoice-chatbot/app.py
```
 
Run the commands from the repository root. Deployment on Streamlit Community Cloud uses `project1-invoice-chatbot/requirements.txt` and the API key from the app's Secrets.
 
Built in week 4 of a self-study roadmap from software engineer to AI engineer; the day-by-day log is in [`LOG.md`](../LOG.md).
 