### 2026-11-09 -- Week 1, Day 1, Session 1
- Done: Read AI engineer ch.1 ( ~1/4 chapter, page 12)
  Understand what is masked language model, autoregresive model
  Understand what is supervision, self-supervision and how it scalable and unsupervision
- Undone: Set up environment
- Start next session with: Install Python + Jupyter, get the API Key, calling API for the first time

### 2026-11-10 -- Week 1, Day 2, Session 1
- Done: 
  Set up tool, project environment
  First api call using anthropic and openai sdk
  Printed response from AI models, input token, output token
- Start next session with: Complete remain ch.1, do the day 2 labs

### 2026-11-10 -- Week 1, Day 2, Session 2
- Done:
  Ex1: stop_reason when max_tokens = 10 is max_token; content is an array of object
  Ex2: API is stateless, if not send the history then the model will now know who am I or what I sent previous. Input token increase if I send the history in the next api call
  Ex3: DeepSeek doesn't react to prefill exercise. May will need to try with openai api key or claude api key later
- Start next session with: Write the chatbot, try to complete the AI Engineer ch.1

### 2026-11-11 -- Week 1, Day 3, Session 1
- Done:
  Done with implement the chatbot.py
  Done with system prompt. With no system prompt, model able to generate as many output token that they want. With unclear system prompt, hard to identify what is different. With specific system prompt, the model answer follow the requirement in system prompt
  Move from DeepSeek API to Claude for learning the output format more efficient
- Start next session with: model parameter

### 2026-11-11 -- Week 1, Day 3, Session 2
- Done:
  New model doesn't accept some parameter like temperature, top_p, top_k.
  Working aroung with effort.
  Understand the max_tokens and awareness about it when use (like when max token reached when model thinking, nothing responsed and we still be costed)
- Start next session with: streaming output and reading AI Engineering next chapter

### 2026-11-12 -- Week 1, Day 4, Session 1
- Done:
  Complete the exercise that print out the token when using Vietnamese and when using English
  Compare the token and read why languague used not English will cost more token
- Start next session with: streaming

### 2026-11-14 -- Week 1, Day 5, Session 1
- Done:
  Streaming output
  Handle 2 edge case when the stop_reason is refusal and max_tokens
  Understand the thinking process when using effort
  Assign streaming into the chatbot
- Start next session with: read the AI Engineer book, research on sampling

### 2026-11-15 -- Week 1, Day 6, Session 1
- Done:
  Flow of pipeline: logits -> temperature -> softmax -> cut top-k/top-p -> normoalization -> pick sample
  Understand and implement softmax, temperature, sampling, top-k, top-p without using any library
  Softmax avoid overflowError by minus the max logit befor exp
  top-k will always keep the correct k token, while top-p will bounce follow the certain of the model. The more model assurance, the kept will be minimum while the model consider will keep more.
  Claude API not allow to modify these parameter anymore, but sampling still happened each time call api
- Start next session with: Read the book

### 2026-11-16 -- Week 2, Day 7, Session 1
- Done:
  Read chapter 1, 2 of the AI Engineer book
  Done day 1 of week prompt engineering and structured output with extract JSON by using pure prompt, and orchestrate error
- Start next session with: Validate using Pydatic, auto retry when wrong schema

### 2026-11-17 -- Week 2, Day 8, Session 1
- Done:
  Pydantic will auto convert the type, but only in case the convert not cause losing data
  We can use retry strategies to make the model make the output matches with the schema, but not warranty that the output will match the truth.
- Start next session with: Rebuild structured outputs with messages.parse and compare the error rate between 2 way

### 2026-11-18 -- Week 2, Day 9, Session 1
- Done:
  Compare baselien between (prompt + pydantic + retry) and (messages.parse).
  Structured output create constraint when mode generate token (*constrained decoding*):
    output always match with the schema shape -> we get rid of retry, saving token and cost
  Schema send to API != full class Pydantic, still need to check the 'stop_reason' and keep Pydantic.
  Matching schema different with the truth. Have to recheck and compare the result.
  Variable `_` used for value not be used.
- Start next session with: advanced validation/structured output, few shot and zero shot.

### 2026-11-18 -- Week 2, Day 9, Session 2
- Question: Does adding a few examples to the prompt (few-shot) make the invoice extractor more accurate than zero-shot?
- Done:
  Built a test set (CASES): 10 invoices, each with the correct answer for all 5 fields
  Wrote scoring rules: drop honorifics (Mr., chị), total = after discount/tax (not minus deposit),
    date = invoice date (not due date), missing year -> None, keep invoice number as-is, currency = 3-letter code
  Moved Invoice + extract_parsed() into extractor.py, so there is only one schema
    (module names can't start with a digit; `import` runs the whole file, so keep it definitions only)
  compare(): checks each field against the answer. Strings are case-sensitive ("vnd" != "VND"), Decimal compares by value
  Results (3 runs x 10 cases x 5 fields = 150):
    Zero-shot:                          147/150  (case 8 kept "Mr." every run -> model doesn't know my rule)
    Few-shot, example keys out of order: 127/150  (customer_name = None in almost every case)
    Few-shot, example keys in schema order: 149/150
  Root cause: key order in the examples didn't match the schema, and structured outputs forces schema order.
    Changing only the key order fixed it (127 -> 149).
- Learned:
  Measure on a labeled test set, don't judge by reading a few outputs
  Few-shot, example keys in schema order: 149/150  (case 8 "Mr." fixed 3/3; new random error: case 7 German "Kunde" -> customer_name None, 1/3 runs)
  Change one thing at a time; run several times to tell systematic errors from random ones
  149 vs 147 is not proof yet: the test set is almost saturated, and example 1 was written to fix the "Mr." error
- Start next session with: rename code to English, add 2-3 unseen hard cases (ambiguous date, mixed currencies), re-measure zero-shot vs few-shot

## 2026-11-19 Day 10 — Week 2 Session 1

**Question:** Which prompt change actually makes the extractor more accurate, measured on cases the prompt has never seen?

**Done:**
- Renamed code, labels and log output to English; scoring rules block in English
- Added 3 unseen cases: US invoice with ambiguous date + "Ms." (11), mixed USD/VND with converted total + "Bà" (12), French invoice + "M." (13). Now 13 cases x 5 fields x 3 runs = 195 fields
- Cleaned the log: full case labels, `expected:` instead of `result:`
- Zero-shot 177, few-shot 191, V1 (cleanup) 181, V2 (+ "if unsure, null, don't guess") 173

**Learned:**
- The old 10 cases were saturated; new unseen cases separated the prompts (zero 33/45 vs few-shot 41/45)
- Few-shot generalizes: an example with only "Mr." also removed "Ms.", "Bà", "M."
- A broad prompt rule affects every field: V2 fixed 3 fields but broke 9 (`'$'` instead of `USD`, `invoice_number: None`)
- Look at errors per field against the previous version, not just the total
- A contradictory scoring rule punishes the model for following the prompt. When the rules change, re-check every case

**Start next session with:** fix the date rule (case 7 conflicts), then V2b (date-only rule) and V3.

## 2026-11-20 Day 11 — Week 2 Session 1

**Question:** Can rules written in words match few-shot (191/195), and does a narrow date-only rule avoid V2's side effects?

**Done:**
- Date rule: follow the invoice language's convention (VI/DE/FR day first); English numeric date with both numbers <= 12 -> None; missing year -> None. No answers changed
- V2b (date-only rule, no general "don't guess"): 183. `'$'` and `invoice_number: None` gone -> the general sentence was the cause
- V3 (+ "only the person's name, drop honorifics"): 192. Honorifics 0/12, but company customer (case 5) -> None 3/3
- V3b ("individual or company; drop honorifics for individuals"): 195/195
- Leak check: the date example in the prompt was case 11's date; replaced with `03/07/2026` -> still 65/65
- `extract_parsed()` now defaults to `PROMPT_V3B`

**Learned:**
- 177 -> 195 came from two narrow sentences, each aimed at one field. Both drops (V2, V3) came from wording broader than intended
- The model follows instructions literally: "person's name" silently excluded companies
- Prompt examples must not come from the test set, or the score measures memorization
- A diverse test set catches side effects (the company case from session 4 caught V3)
- Caveat: the prompt was tuned on these 13 cases, so 195/195 is optimistic; real data needs fresh cases

**Start next session with:** Week 3, write a tool loop in plain Python.

## Day 12 (2026-11-20, evening) — Week 3, session 1: tool loop in plain Python

**Question:** When the model "calls a tool", who actually runs the code, and what must the loop do?

**Done:**
- `week3/01_tool_loop.py`: defined `get_invoice` tool; saw response = 1 `tool_use` block (`id`, `name`, `input` already a dict), `stop_reason: tool_use`, no thinking block (adaptive thinking skipped an easy request)
- Wrote `INVOICES` + `get_invoice()`; sent back `r.content` unchanged + `tool_result` with matching `tool_use_id` → `end_turn`, "2.750.000 VND" (2 API calls)
- `week3/02_tool_loop_while.py`: `while` loop with `MAX_CALLS = 5`; "HD-001 + HD-002" → 2 parallel `tool_use` blocks in call 1, `end_turn` in call 2, correct 4.250.000 VND
- Forgot `ensure_ascii=False` once → `\u` escapes in tool result (model still read it, but more tokens, unreadable log)

**Learned:**
- The model never runs code; it returns a structured request. My code does the work and decides permissions.
- `stop_reason` drives the loop: `tool_use` → continue, anything else → stop. Always keep a max-calls brake.
- One `tool_result` per `tool_use`, all in one `user` message; append the assistant turn unchanged.
- The model did the sum itself — for money, prefer computing in code.

**Start next session with:** ask for `HD-999` (not found, try `is_error: true`); add `convert_currency` to force sequential tool calls.

## Day 13 — 2026-11-23 (Week 3, session 1)
**Question:** When a tool fails, or a later call depends on an earlier result, does the loop still work?
**Done:**
- `week3/03_tool_error.py`: HD-999 → tool returned `"null"`, model inferred "not found" (2 calls)
- Tool raises `ValueError`, loop catches it and sends `is_error: true` with the message (2 calls, same answer)
- Added `convert_currency` + `TOOLS` dict dispatch; "HD-002 in USD?" → get_invoice → convert_currency → 110 USD (3 calls)
**Learned:**
- The model only sees `tool_result`, never my `print` output; report errors explicitly
- Parallel when calls are independent, sequential when one needs another's output; each extra round = one more API call
- Same `while` loop handles both; new tool = function + schema + one dict entry
**Start next session with:** `tool_choice` (auto / any / named) and `strict: true`; optional warm-up: ask for JPY (not in enum)

## Day 13b — 2026-11-23 (Week 3, session 2)
**Question:** What do we gain and lose by forcing tool calls (`tool_choice`) or forcing valid input (`strict`)?
**Done:**
- `week3/04_tool_choice.py`: JPY warm-up → model respected `enum` without strict (2 calls, no made-up rate)
- `any` on every turn: "Xin chào" → `<UNKNOWN>` then missing `invoice_number` → TypeError crash; HD-002 → loops to MAX_CALLS, no answer
- `strict: true` + `additionalProperties: false`: 0/5 bad inputs (was 1/2), still `<UNKNOWN>`
- Named tool on every turn: model added `convert_currency` in parallel, still no answer
- Force only the first call: HD-002 → 3 calls, 110 USD; "Xin chào" → 2 calls, thinking block, model apologized for the placeholder call
**Learned:**
- `tool_choice` applies to every request it's sent with → in a loop, force only the first call
- Forced with nothing to do → placeholder calls; never force write tools
- `strict` guarantees shape, not meaning; named tool = "must call", not "only call"
- Loop gaps for Week 4: only catches ValueError; silent when MAX_CALLS is hit
**Start next session with:** find the SDK tool runner in docs, rewrite get_invoice + convert_currency with it, compare against 3 baseline questions

## Day 14 — 2026-11-25 (Week 3, session 4)
- Question: What does the SDK tool runner do for me, and what does it hide?
- Done: `week3/05_tool_runner.py` with `@beta_tool`; matched all 3 baselines (3/2/1 calls, 110 USD); `week3/COMPARISON.md`
- Learned: runner validates input + catches all exceptions (fixes my TypeError hole); no default `max_iterations`; silent empty answer when the limit is hit; print the schema to see what the model reads
- Start next session with: Week 4 session 1 — Streamlit chat skeleton (no tools): `st.chat_input`, history in `st.session_state`, streaming

## Day 14b — 2026-11-25 (Week 4, session 1, steps 0–3 of 4)
- Question: Where does a web chat keep its history between sends, and how do we stream the reply?
- Done: streamlit 1.67.0; `week4/01_chat_echo.py` (plain list vs `st.session_state`); `week4/02_chat_claude.py` (Claude, full history each call)
- Learned: Streamlit reruns the whole file on every interaction; `st.session_state` is per browser session (lost on reload, not a DB); the bot's "memory" is just the `messages` list I resend (sending 1 → 3 → 1 after reload)
- Start next session with: step 4 — streaming with `st.write_stream` (copy 02 → `03_chat_stream.py`)

## Day 15 – 2026-11-26 (Week 4, session 1)
- Question: how do we make the reply appear gradually?
- Learned generators: `yield`, lazy, single-use (`list(gen)` twice -> `[]`).
- `03_stream_fake.py`: `st.write_stream` returns the joined `str`; code below it waits until the stream ends.
- `04_chat_stream.py`: `client.messages.stream(...)` + `st.write_stream(stream.text_stream)`; reply lengths 71 and 15, history still `sending 1 -> 3`, Claude remembers the name.
- Predictions: me 12.5/16.
- Next: session 2, add tools to the chatbot.

## Day 17 – 2026-11-27 (Week 4, session 2: tools in the chat page)
- Question: what changes in history and streaming once the chatbot has tools?
- Two lists: `api_messages` (full blocks, sent to API) vs `chat_log` (text, drawn on page).
  HD-002 adds 6 API messages but 2 on screen; API grows by 2 x calls, screen by 2.
- Tools without a loop: stop_reason `tool_use`, empty bubble, next message -> 400
  (`tool_use` without `tool_result`), whole session broken.
- `text_stream` is text only: tool-only turn -> `write_stream` returns ''. Blocks come from `get_final_message()`.
- Loop results: HD-002 110 USD (3 calls), HD-001 60 USD (3 calls, kept USD context), HD-999 2 calls with is_error.
- `st.status` shows tool runs, but boxes vanish on rerun: anything not in `chat_log` is not redrawn.
- Predictions: me 13/18.
- Next: store tool info in `chat_log` so boxes survive reruns; then session 3 (error handling).

## Day 18 — Sat 28/11/2026 (Week 4, session 3: error handling)

**Done:** tool boxes kept in `chat_log` (`09`); error handling with fault drills (`10_chat_errors.py`, `tools.py`).

| Drill | Before | After |
| --- | --- | --- |
| API fails mid-loop | Traceback; next "Xin chào" → model continues old HD-002 task | Short error, API log rolled back to 0 |
| Out of `MAX_CALLS` | Empty bubble | Warning, log rolled back |
| Tool raises `TypeError` | Every later question → 400 | Error box, model retries once, answers |
| `max_tokens` too small | Empty bubble | Warning (only `thinking`, no text) |

**Learned:**
- Silent failure > loud failure in danger: leftover `tool_result` made the model answer an old question.
- Rollback: `checkpoint = len(api_messages)` before appending the question → `del api_messages[checkpoint:]`.
- Rollback only fixes caught errors → `run_tools()` must catch every exception.
- Bug: `checkpoint` inside the loop — caught because caption showed 3, not 0.

**Next:** reset drill constants; handle empty reply; session 4 = token & cost logging.

## Day 19 — 2026-11-30 (Week 4, session 4: tokens, cost, effort)

- Built: per-question token/cost caption (`week4/usage.py`, saved in `chat_log`), effort benchmark script (`week4/11_effort_compare.py`), app now runs `effort="low"`.
- Numbers: "Xin chào" ≈ 553 in / ~100 out ≈ $0.00011; HD-002 → USD 3 calls ≈ $0.00037. ~544 input tokens per call are tool schemas. Input ≈ 2/3 of cost.
- Effort (3 questions × 3 levels × 2 runs): same accuracy (6/6 correct 83.33%), high +12% cost and more variance → chose low.
- Learned: every output token is paid again as input in later calls; rollback clears the history, not the bill; one run is not enough to compare configs.
- Next: session 4b — add 1–2 real tools (SQLite / live exchange rate) + fix small gaps.

## Day 20 — 2026-12-01 (Week 4, session 4b day 1: real database, real failures)

- Question: When tools hit real systems (DB, network), what breaks that a fake dict never breaks, and how does the chatbot handle it?
- Built: closed gaps (empty answer → warning; `thinking_of()`; `except Exception` → rollback + `raise`); `week4/db_setup.py` → `invoices.db` (4 invoices); read-only `query()` (`mode=ro`); `get_invoice` + new `list_invoices` on SQLite; `assert` that TOOLS and TOOL_SCHEMAS names match at import.

| Drill | Before | After |
| --- | --- | --- |
| Bug in my code mid-loop (`CRASH_ON_CALL = 1`) | Log ends with `tool_result`; "Xin chào" → model converts HD-002 to USD (2 calls, $0.000297) | Rollback; "Xin chào" sends 1 message, 553 in |
| DB file missing | `connect` silently creates a 0-byte file; `no such table` | `mode=ro`: no file created; `DELETE` blocked, count still 4 |
| Schema name ≠ `TOOLS` key | `KeyError` only when the model calls the tool | `AssertionError` at import |
| SQL typo (`1 = 1AND`) | `unrecognized token` only via the model | Caught by calling the tool directly |

- Numbers: `list_invoices` schema = +157 input tokens on every call ("Xin chào" 553 → 710). November listing: 2 calls, $0.000291, 3 invoices (model summed 5,230,000 itself). "Anh An": `'Anh An'` → 0, `'An'` → 0, model asks for the full name, 3 calls, $0.000536.
- Learned: real systems fail at the edges (file path, tool names, SQL text, values the model fills in); silent failures (empty file, 0 rows) are the dangerous ones; read-only enforced by the DB beats "my code only SELECTs"; test tools directly before letting the model call them; the model passes the user's words, not DB values; anything sent to the model (even exception names) can reach the user.
- Predictions: me ~26/37, Claude ~31/37.
- Next: partial name match returning candidates; live exchange rate (Frankfurter) with timeout.

## Day 20 — evening (Week 4, 4b, step 1f: name matching)

**Built:** `list_invoices` partial name match (`LIKE '%' || ? || '%'`); new `customer_name`
description (drop honorifics, check names, ask on duplicates); HD-005 Trần Quốc An for a duplicate test.

**Numbers** — "Anh An có mấy hóa đơn?"
| Setup | Calls | Result | Cost |
|---|---|---|---|
| Exact match | 3 | asked for full name | $0.000536 |
| Partial + new description | 2 | 2 invoices | $0.000251 |
| + second "An" | 2 | split by customer, asked which | $0.000320 |

Direct: 'an' → 2 (case-insensitive, ASCII only), 'van' → 0 (accents matter), 'n' → 4 (over-match).

**Learned**
- Fix both ends: tool accepts user wording, description tells the model what to pass
- Right on the first call is cheaper, even with a longer schema
- Loose matching trades "not found" for "wrong match"; duplicate handling is the model's choice, not code

**Predictions:** me 12/14, Claude 14/14 · **Next:** real exchange rates + timeout

## Day 21 — 2026-12-02 (Week 4, session 4b part 2: real exchange rates)

**Question:** When a tool calls the network, what can break that a fake dict never does, and how should the chatbot handle it?

### Built
- `week4/12_rate_probe.py`: probe for Frankfurter (`/v2/rate/usd/vnd`), timed with `time.perf_counter()`, now with `raise_for_status()`.
- `week4/tools.py`: `fetch_rate()` (httpx, `RATE_TIMEOUT = 5.0`, catches `httpx.HTTPError`, prints the real error, raises `ValueError("Exchange rate service is unavailable right now") from e`); `convert_currency` uses live rates, checks `SUPPORTED_CURRENCIES` before any network call, returns `amount` (rounded to 2), `rate_vnd`, `rate_date`; `FIXED_RATES` switch for tests; `run_tools` prints `tool done in X s`.
- `week4/11_effort_compare.py`: sets `tools.FIXED_RATES = {"USD": 25000, "EUR": 27500}`; `EFFORTS = ["low"]`.

### Drills
| Drill | What happened |
| --- | --- |
| timeout 0.001 s | `httpx.ConnectTimeout` (wraps `httpcore.ConnectTimeout`), fails in ~0.03 s inside the app |
| wrong host `.devv` | `httpx.ConnectError` (Errno 8), total 0.098 s, faster than a success |
| currency `abc` | 422 + error dict, **no exception** (silent) |
| + `raise_for_status()` | `httpx.HTTPStatusError`, message contains the URL |
| `JPY` | `ValueError: Unsupported currency`, no network call |
| timeout in app | model gave no USD number, no error names/URL, said "try again later", still gave 2,750,000 VND; 3 calls, $0.000397 |

### Numbers
- USD/VND moved 25,896 → 25,920 → 25,934 → 25,935 in one day (date stayed 2026-12-02). EUR/VND 28,267.
- HD-002: 106.04 USD live vs 110 hard-coded (−3.5%); EUR 97.29 vs 100 (−2.7%).
- Tool latency: get_invoice 0.002 s, convert_currency 0.243 s (~120×).
- App HD-002 → USD: 3 calls, 2,758 in / 244 out, $0.000398. Error tool_result 25 tokens vs 50 on success.
- Fixed rates, low: greet $0.000159 (779 in), usd $0.000404, compare $0.000555 (+53% / +30% / +12% vs 30/11). Compare: 154.55 EUR 2/2, but **83.3%** instead of 83.33%.

### Learned
- httpx wraps lower-level errors; one `except httpx.HTTPError` covers timeout, connect error and HTTP status errors.
- 4xx/5xx are not exceptions unless you call `raise_for_status()`.
- httpx timeouts are per phase (connect/read/write), not a total cap. `httpx.get` builds a new client each call (~30 ms).
- Send the model a message good enough to advise the user correctly, without internal details. Real error goes to the terminal.
- `from tools import X; X = ...` only rebinds my own name; `tools.X = ...` changes the module.
- Live data: fix it in tests, check the real path separately. Model-computed numbers vary in precision → grade with tolerance or compute in code.

### Predictions
Me 38/45, Claude 40/45. Most of my misses were answering in the wrong form (own range, hedged answers).

### Next
Session 5: repo cleanup (.gitignore, uv.lock, .python-version), app folder + system prompt + better tool error messages, client timeout/max_retries, deploy, README, make public → Milestone 3.

## Day 23 — 2026-12-04 (FDE mock 1 + Week 5, session 1: embeddings with Voyage)

### Built
- Morning: FDE mock discovery #1 → `fde/mock-1.md` (inbound invoices, accounting lead "chị Hạnh"). ~10/14.
- Afternoon: `week5/vec.py` (`embed`, `length`, `cosine` by hand), `01_embed_one.py`, `02_cosine.py`, `03_similarity_table.py`, `04_query_vs_document.py`.

### Numbers
- voyage-4-lite: 1024 dims, normalized (length ≈ 1 → dot ≈ cosine). First values ~±0.03.
- Tokens: "Hóa đơn HD-002 của anh Nguyễn Văn An" = 12; 7 short sentences = 45. The input_type prefix is NOT billed (7 tokens in both query and document mode).
- Almost deterministic: 2 runs identical in step 1, differed at the 8th decimal in step 2 → store vectors, never compare with `==`.
- Document mode, unrelated baseline ~0.50–0.52.
  - with/without diacritics 0.882 (top)
  - same template, other person 0.824 > same person, other words 0.787
  - question vs statement about An 0.604
  - 'van' vs An / Binh: 0.640 / 0.629
- Query mode: every score drops 0.19–0.48, but ranking gets fixed: off-topic falls below other invoices. Gap An − weather 0.028 → 0.263; 'van' An − Binh 0.011 → 0.066.
- Free tier without payment method: 3 RPM / 10K TPM → RateLimitError on the 4th call.

### Bugs caught by known answers
- `length(a) + length(b)` instead of `*` → cosine(a, a) = 0.5; cosine(a, b) = 0.26 looked plausible.
- `for score, i, i in pairs` → wrong labels; impossible "S6 | S6" gave it away. Loop variables survive after the loop.

### Learned
- Test a new metric on cases with a known answer first.
- Cosine scores are relative: compare ranks and gaps, not raw values; the baseline moves with model and input_type.
- Questions → `query`, corpus → `document`.
- Embeddings capture sentence shape more than identity. Names/IDs need keyword or SQL search → hybrid (week 6). Embeddings do NOT fix the 'van' case.
- Mock: ask the backbone questions (time per step, data format, numeric success, budget/deadline) before writing the brief.

### Predictions
Me 12.5/19, Claude 13/19.

### Next
Week 5 session 2: a few hundred passages, batch embedding under the rate limit, save vectors to file, `search(q, k)` with hand-written cosine, 5–10 questions with known answers, pandas basics.

## Day 24 — 2026-12-07 (Week 5, session 2: brute-force search over Streamlit docs)

**Built**
- Corpus switch: Vietnamese e-invoice decrees (123/2020 + 70/2025 expired 2026-07-01, replaced by 254/2026) → Streamlit docs (`streamlit/docs`, Apache-2.0, commit af1f79c). Cloned into `data/` (git-ignored).
- `week5/docs.py`: load 132 pages (concepts, deploy, get-started), strip front matter, split on `## ` → 589 chunks.
- `08_embed_chunks.py`: one Voyage batch → `data/chunks.json` (with a guard against re-embedding).
- `search.py`: `score_all()` + `search(q, k)` with hand-written cosine; `10_rank_table.py` with pandas.
- `questions.py`: 8 fixed questions (7 with gold `path#section`, 1 with no answer); `12_eval.py` with an assert that every gold id exists.
- `13_timing.py`: network vs compute.

**Numbers**
- 1,052,046 chars → 999,765 after front matter; 589 chunks (largest 28,580 chars, smallest 20, 34 under 200).
- Embedding the corpus: 222,912 tokens (~$0.0045), 4.3 s, 14.5 MB JSON.
- Per query: 416 ms embed call + 53 ms cosine over 589 chunks (~9 s extrapolated to 100k chunks).
- hit@5 7/7, hit@1 1/7, MRR 0.49. "Keep a variable between reruns": the page that literally answers it ranked #19.
- No-answer question top score 0.320 > lowest answerable question 0.319 → a cosine threshold cannot say "I don't know".

**Learned**
- Define the gold answers before measuring; several chunks can be correct; freeze the exact question text (a typo moved every score by ~0.012 and reordered close ranks).
- Vocabulary mismatch: users ask in their words, docs answer in theirs; chunks that repeat the query's words outrank the chunk that actually answers.
- Retrieval always returns k results; "not found" has to be decided later by the model.
- Check that live data (laws, docs) is still current before building on it.

**Predictions**: me 19/20, Claude 8/19.

**Python / tools**: `Path.rglob`, `split(sep, maxsplit)`, `enumerate(start=1)`, `json.dumps/loads`, `SystemExit`, `sys.argv`; pandas `DataFrame`, `sort_values`, `reset_index`, `head`, boolean filters, `notna().sum()`; `git clone --depth 1`, `printf >>` for files without a trailing newline.

**Next**: Week 5 session 3 — Postgres + pgvector, load `chunks.json`, rerun the same 8 questions, compare ranks, time and storage.

## Day 25 — 2026-12-08 (Week 5, session 3: Postgres + pgvector)

**Built**
- `chunks` table: id (= position in chunks.json), path, section, title, text, `embedding vector(1024)`, UNIQUE (path, section).
- `16_pg_load.py`: load 589 rows from chunks.json (no re-embedding) with `executemany`; `Vector(...)` wrapper because `register_vector` only adapts `Vector` and numpy arrays.
- `pg_search.py`: `nearest(q, k)` → (1 - cosine distance, id), same shape as `score_all`.
- `17`/`18`: compare Postgres vs hand-written cosine with ONE shared query vector; `19`: timing; `20`: dot vs cosine.

**Numbers**
- Load: 0.06 s for 589 rows (pipeline mode). Second load → UniqueViolation on chunks_pkey, rolled back, still 589.
- Storage: heap 584 kB + TOAST 3472 kB + indexes 112 kB = 4168 kB vs 14.5 MB JSON. Vector = 4100 bytes (float32, not compressed); text compressed 1698 → 1140 bytes.
- Same results: 8/8 questions, 40/40 positions identical; max score diff 6.4e-7 (float32). hit@5 7/7, hit@1 1/7, MRR 0.49 — unchanged.
- Time (same q, avg of 20): Python cosine 30.8 ms, nearest() with new connection 5.9 ms, query on open connection 1.07 ms. Voyage call ~416 ms dominates.
- EXPLAIN ANALYZE: Seq Scan 589 rows + top-N heapsort. Fresh connection 10.6 ms → warm 4.0 ms → query vector materialized once 2.6 ms (buffer hits 4400 → 2048 ≈ 589 × 4 TOAST reads saved).
- dot vs cosine: 2.4x faster, same ranks; max |length − 1| = 1.4e-7.

**Learned**
- Without an index pgvector is exact brute force: same ranks as my own code. Quality comes from embeddings and chunking, not from the database.
- Compare by rank, not by `==` on scores (float32).
- Connection setup costs more than the query; reuse connections.
- A query vector taken from a subquery stays a TOAST pointer and is re-read for every row.
- Read EXPLAIN ANALYZE on the second run in the same session.
- dot = cosine only because Voyage vectors are normalized — check after changing models.

**Predictions**: me 21/26, Claude 19/26.

**Python / tools**: transactions with `with psycopg.connect()`, cursor + `executemany`, nested tuple unpacking, `lambda` / passing functions; pandas `1 / col`, `fillna`; psql `\d`, heredoc, `pg_*_size`, `pg_column_size`, TOAST, `EXPLAIN (ANALYZE, BUFFERS)`.

**Next**: Week 5 session 4 — notebook explaining embeddings with my own examples → close Week 5.

## Day 26 — 2026-12-09 (Week 5, session 4: notebook — Week 5 closed)

**Built**
- `week5/embedding_explained.ipynb`: 7 sections, each = one evidence cell + one conclusion (vector shape → 7×7 similarity matrix → query vs document → 589 real chunks → 8-question eval in both modes → Postgres + `%timeit` → what I would tell a client). No corpus re-embedding (~20 Voyage calls, ~250 tokens per Run All).

**Numbers**
- 7 Vietnamese words → 7 Voyage tokens. Mean |x| = 0.025 vs 1/√1024 = 0.031 (bell shape); 505/1024 negative.
- 7×7 matrix reproduced 2026-12-04 to 3 decimals (0.882; 0.824 > 0.787). A real question about An (0.604) scores below 'van' (0.640).
- New experiment, 8 questions: query mode hit@5 7/7, hit@1 1/7, MRR 0.49; document mode 3/7, 0/7, 0.17 — no error, higher scores, ~3× worse ranking.
- Postgres top-5 = Python top-5, max diff 6.2e-7; 4168 kB vs 14.5 MB; Python 12.7 ms, `nearest()` with new connection 6.4 ms.

**Learned**
- One question is not evidence: reruns showed document mode as harmless (2→3, 19→25); the full set showed MRR 0.49 → 0.17.
- `input_type` is configuration, like the model name: report it with every number, check it first in someone else's system.
- Stored vectors + a near-deterministic model make a notebook reproducible days later.
- Client answers: short answer + a number first, then the clarifying questions.

**Predictions**: me 16/18, Claude 14/18.

**Python / tools**: nested list comprehension, list of dicts → DataFrame, `.rank()`, `.isin()`, `display()`, `sorted()` vs `.sort()`, `groupby().agg(name=("col", "func"))` (`count` skips NaN); Jupyter `%timeit -n -r`.

**Next**: light session — add 12 questions (8 → 20) with gold answers written before running search; then Week 6 (chunking, BM25, hybrid).

## Day 27 — 2026-12-10 (Week 6, session 0: test set 8 → 20)

**Built**
- `week5/questions.py`: 12 new questions appended (old 8 untouched), each with a `group` key: A vocabulary mismatch (3), B exact names (3), C no answer (2), D Vietnamese (2), E free (2).
- `week5/21_check_questions.py`: counts questions/groups and lists gold ids missing from the corpus (no Voyage call).

**Numbers**
- 20 questions: 16 with gold, 4 without. 18 new gold ids (32 total), 0 missing, 0 old lines changed, 0 searches run before gold was fixed.
- All 4 no-answer questions also have no answer in `api-reference` (checked with grep), so they stay no-answer in Week 6.
- ~10 minutes per question (reading docs + deciding).

**Learned**
- Mentioning a name is not answering: S3, `st.download_button`, "Anthropic" appear in chunks that can't do the job — traps for BM25 and embeddings.
- Gold depends on the corpus: adding `api-reference` means re-checking group B gold.
- E2/D2 are the same question in English and Vietnamese with the same gold → rank difference = cost of asking in Vietnamese.
- E1 was meant to need two chunks, but one 16,894-char chunk answers both parts — chunk size hides the design.

**Next**: Week 6 session 1 — baseline recall@5 + MRR on 20 questions (query mode), split by group, compare E2 vs D2.

## Day 27 (2) — 2026-12-10 (Week 6, session 1: baseline on 20 questions)

**Built**
- `week6/01_embed_questions.py`: 20 question vectors embedded once (query mode) → `data/question_vectors.json`.
- `week6/metrics.py` (`first_rank`, `recall_at_k`, `reciprocal_rank`), checked on a toy example in `02_metrics_check.py`.
- `week6/dense.py` (`QVECS`, `chunk_id`, `dense_top`) + `03_baseline.py` → `week6/results/baseline.csv`, the Week 6 baseline.
- `week6/04_misses.py`: top-5, full rank and chunk size for questions that missed.

**Numbers** (voyage-4-lite, query mode, 589 `## ` chunks, brute-force dot)
- 20 questions: 186 tokens; vector file 455,363 bytes (~22 bytes per number).
- 16 answerable: hit@5 13/16, recall@5 0.583, MRR 0.589. Old 7 questions: same ranks as Week 5, MRR 0.488.
- recall / MRR by group: base 0.714 / 0.488, A 0.444 / 0.667, B 0.667 / 0.667, D 0.500 / 1.000, E 0.250 / 0.500.
- E2 vs D2 (English vs Vietnamese): both rank 1, recall 0.5, top_score 0.681 vs 0.682.
- No-answer top_score: TypeScript 0.526 (above 11/16 answerable), weather 0.250 (lowest).
- Misses: "chatting" gold rank 7 (ranks 1–2 = same page, other sections); `st.download_button` rank 99 (gold 11,564 chars; rank 1 = 30-char title-only chunk); big CSV ranks 9 and 12 (gold 16,894 and 28,580 chars; top-5 all ≤ 2,722).

**Learned**
- A typo in the toy gold (`horse_key`) gave plausible numbers and no error; known answers caught it.
- MRR 0.49 → 0.589 with no system change: the test set changed. Only compare numbers on the same set.
- recall@5 shows what hit@5 hides (0.583 vs 0.81): multi-gold questions often find one of two.
- In all 3 misses the gold chunk is longer than the chunks that won: big chunks get diluted, tiny title-only chunks can win.
- Second, stronger evidence: no cosine threshold for "I don't know".

**Predictions**: me 21/23, Claude 17/23.

**Python / tools**: dict comprehension, set intersection `&`, `df.to_string()`, `agg` `"size"` vs `"count"`, `to_csv` (NaN → empty cell), `list.index()`.

**Next**: Week 6 session 2 — new chunking (fixed-size by characters; sentences with overlap; title prefix), re-embed the corpus, compare with `baseline.csv`. Watch the big-CSV and download_button questions.

## Day 28 — 2026-12-14 (Week 6, session 2: new chunking strategies)

**Built**
- `week6/chunkers.py`: rule-B `labels()`, `section_spans()`, `fixed_chunks()` (1,000 chars), `sentence_spans()` (regex), `pack()` (whole sentences, 200-char overlap), `sentence_chunks()`.
- `metrics.py`: `first_rank_multi`, `recall_at_k_multi`, `reciprocal_rank_multi` (chunks carry a list of labels; `assert` rejects plain strings).
- `09_embed.py <corpus>` (batches of 1,000, document mode), `10_eval.py <corpus>` → `results/fixed.csv`, `results/sentences.csv`; `14_inspect.py` for top-5 + first gold rank.
- Toy checks with known answers: `05_labels_check`, `07_multi_check`, `12_pack_check`; regression `08_regression` (16/16 identical, 0.583 / 0.589).

**Numbers** (voyage-4-lite, saved question vectors, 16 answerable)
- `##` baseline: 589 chunks, hit@5 13/16, hit@1 7/16, recall@5 0.583, MRR 0.589.
- Fixed 1,000: 1,067 chunks, 223,840 tokens (+0.4%), 25.4 MB; hit@5 14/16, hit@1 11/16, recall@5 0.635, MRR 0.755. download_button rank 99 → 1; hide errors 3 → miss.
- Sentences + 200 overlap: 1,276 chunks, 255,940 tokens (+14%), 30.4 MB; hit@5 11/16, recall@5 0.510, MRR 0.594.
- Same "Download data" table row: 1,000-char chunk rank 1 (0.469), 7,015-char chunk rank 102 (0.348), 11,564-char section rank 99.

**Learned**
- Fix the scoring rule before seeing results; rule B guarantees every gold section has at least one labelled chunk.
- Changing the ruler needs a regression check on old data first.
- Longer chunks dilute meaning, now measured on identical text.
- No chunk size fits all: short gold favours heading cuts, long gold favours fixed windows. Regex sentence splitting breaks on markdown tables.
- Gains for fixed chunks sit on long-gold questions → part may be easier scoring; add page-level scoring.

**Predictions**: me 44/50, Claude 42/50 (I got the direction of sentences+overlap right; Claude didn't).

**Python / tools**: `re` (`compile`, `finditer`, lookbehind), `range` with step, batching, set comprehension, `|=`, `assert not isinstance`, tuple comparison, two-index `while`, functions as values, `sys.argv` with `int()`.

**Next**: Week 6 session 3 — title-prefixed `##` chunks, page-level scoring column (4-row table), then BM25 + `api-reference`.

## Day 29 — 2026-12-15 (Week 6, session 3: title prefix + page-level scoring)

**Built**
- `chunkers.py`: `titled_chunks()` — same cuts as `split_section`, page title + blank line in front of every chunk.
- `09_embed.py titled` → `data/titled_chunks.json`; `10_eval.py titled` → `results/titled.csv`.
- `15_titled_one_page.py` (check text before embedding); `16_page_level.py` (4 corpora × section- and page-level scoring).

**Numbers** (voyage-4-lite, saved question vectors, 16 answerable)
- Titled: 589 chunks, 226,122 tokens (+3,210, +1.4%, ~5.5 tokens per title).
- Section level: hit@5 15/16, recall@5 0.740, MRR 0.655 (baseline 0.583 / 0.589; fixed 0.635 / 0.755).
- hide errors 3 → 1, chatting miss → 5, big CSV miss → 5; download_button still misses.
- Page level (recall / MRR): titled 1.000 / 0.830, fixed 0.875 / 0.802, baseline 0.854 / 0.734, sentences 0.688 / 0.672.

**Learned**
- Cheap context (the page title) beat re-chunking, and the gain is clean: same labels as baseline.
- The scoring ruler can flip rankings: fixed wins MRR by section, titled wins by page. Section vs page is a product question.
- Chunk #0 now repeats the title when `# ` equals the title; decided to keep it before seeing results.
- 1.000 recall on 16 questions is fragile: one flip = 0.94.

**Predictions**: me 10/11, Claude 11/11 (my recall guess 0.70 was closer than Claude's 0.60).

**Python / tools**: generator expression inside `sorted()`; reusing old metric functions on a new ruler by changing what goes in (`path` instead of `path#section`).

**Next**: Week 6 session 4 — BM25 on the titled corpus (+ `api-reference`, recheck group B gold). Can keyword search rescue `st.download_button`?

## Day 30 — 2026-12-16 (Week 6, session 4 part 1: BM25 by hand)

**Built**
- `week6/bm25.py`: `tokenize()` (lowercase, `\w+`) and `build_index()` (per-doc `Counter`, IDF, avg length)
- `week6/17_tokenize_check.py`, `week6/18_index_check.py`: known-answer checks on toy strings and the real titled corpus

**Numbers**
- Toy A/B/C for "streamlit download_button": A 5.66 > C 3.13 > B 0.43; C at average length would score 6.24
- Gold `dashboards.md#6`: 1,237 words, `download_button` x2 (regression match)
- Titled corpus: 589 chunks, avg 244.2 words; IDF `streamlit` 0.22, `download_button` 4.37

**Learned**
- IDF belongs to the word, not the chunk; a common word repeated 6 times still scores ~0.4
- BM25 only matches exact tokens: "save a CSV" scores 0, and `download` != `download_button`
- `Counter.update(set(tokens))` counts documents, not occurrences

**Predictions**: me 11/11, Claude 10/11

**Next**: Step 3b `score_all()` (regression: gold chunk ≈ 2.70 for "download_button"), then run 16 questions on titled, then inspect misses

## Day 31 — 2026-12-17 (Week 6, session 4 part 2: BM25 scoring and evaluation)

**Built**
- `week6/bm25.py`: `score_all()` (one BM25 score per chunk, K1 = 1.5, B = 0.75) and `explain()` (points per query word for one chunk)
- `week6/19_score_check.py`: toy + regression check (gold chunk = 2.70)
- `week6/20_bm25_eval.py`: BM25 on the titled corpus, 20 questions, section- and page-level scoring → `results/bm25.csv`
- `week6/21_bm25_inspect.py`: top-5 + gold with per-word points

**Numbers**
- Toy: 0.481 / 0.936 / 0.481; gold `dashboards.md#6` for "download_button" = 2.70; only 7 of 589 chunks score > 0
- BM25 by section: hit@5 7/16, recall@5 0.375, MRR 0.365 (dense titled 15/16, 0.740, 0.655)
- BM25 by page: hit@5 8/16, recall@5 0.438, MRR 0.427 (dense titled 16/16, 1.000, 0.830)
- Better than dense on 2 questions only: requirement.txt 4 → 2, cache_data vs cache_resource 2 → 1; ttl 1 → 3 (recall still 1.0)
- download_button: gold rank 6 (7.89), 0.12 below rank 5; ranks 3 and 5 contain no `download_button` and win on "what" + "used"
- top_score: weather 0.00, but Anthropic 12.46 and TypeScript 11.93 (no answer) > download_button 8.74

**Learned**
- BM25 is a hard filter: a chunk without the word gets exactly 0. Strong on exact names, blind to paraphrase and Vietnamese.
- Without stopwords, filler words in the question ("what", "used") score as much as the keyword.
- BM25 matches chunks that *use* `ttl` in code, not the chunk that *explains* it.
- Score 0 means "nothing matched", but BM25 scores grow with query length, so still no threshold.

**Predictions**: me 15/15 today (26/26 for the whole session), Claude 14/15 (24/26; overrated BM25: guessed 11/16 by page, got 8)

**Python / tools**: `continue`; `sorted(range(n), key=lambda i: scores[i], reverse=True)` to rank indices; multi-line import in parentheses

**Next**: session 5 — hybrid (dense titled + BM25, rank fusion) + the week's output table. Do not tune K1/B/stopwords on these 16 questions.

## Day 32 — 2026-12-18 (Week 6, session 5: hybrid search + week output) — Week 6 closed

**Built**
- `week6/hybrid.py`: `rrf()` (Reciprocal Rank Fusion, k = 60), `dense_ranking()` (all 589 chunks), `bm25_ranking()` (only chunks with score > 0)
- `week6/22_rrf_check.py`: 4-chunk toy with a known answer (A > C > D > B)
- `week6/23_hybrid_eval.py`: hybrid on 20 questions, section- and page-level → `results/hybrid.csv`
- `week6/24_hybrid_inspect.py`: top-5 + gold with rank on each side and RRF score
- `week6/16_page_level.py`: adds BM25 + hybrid rows → `results/week6_summary.csv` (week output)

**Numbers**
- Rules fixed before running: k = 60, equal weights, dense ranks all 589, BM25 ranks only score > 0, K1/B unchanged
- Hybrid by section: hit@5 12/16, recall@5 0.573, MRR 0.552 (dense titled 15/16, 0.740, 0.655; baseline 0.583 / 0.589)
- Hybrid by page: hit@5 13/16, recall@5 0.760, MRR 0.653 (dense titled 16/16, 1.000, 0.830)
- BM25 gives score > 0 to 460–579 of 589 chunks for every English question (weather 0, S3 5)
- Lost: hide errors 1 → miss (gold BM25 rank 530: `showErrorDetails` is one token), chatting 5 → miss, D2 1 → miss
- Gained: big CSV 5 → 2, requirement 4 → 3, cache 2 → 1
- Best of week 6: dense + page title (0.740 section, 1.000 page)

**Learned**
- RRF rewards agreement: a chunk ranked 1st on one side only (1/61) loses to any chunk in the top ~60 of both
- Fusing a strong retriever with a noisy one at equal weight drags the strong one down
- Fix the fusion rules before seeing results; a bad result is still clean evidence
- The tokenizer decides what BM25 can match (camelCase stays one token)

**Predictions**: me 12/16 (+3/3 check questions), Claude 9/16 (overrated BM25 again)

**Python / tools**: `dict.get(key, default)` to accumulate, `x if cond else y`

**Next**: mock FDE #2, then quiz on weeks 5–6, then milestone 4. FastAPI `/search` still pending (before week 9).

## Day 33 — 2026-12-19 (Mock FDE #2: two stakeholders, "just turn on hybrid")

**Drill**
- Claude played two stakeholders at NLS (HR/payroll SaaS): head of support (wants a customer-facing chatbot "before Tết") and engineering lead (intern prototype wrong on 4/10 test questions; "can you just turn on hybrid search?")
- 7 interview rounds → one-page problem brief → graded against a hidden 14-item checklist

**Score**: 7/14 (mock #1: ~10/14, one stakeholder)
- Data/technical items 5/5: doc format (screenshots hold the steps), how users type (error codes like E-1042, no diacritics, different words than the docs), freshness (release every 2 weeks, ~15% outdated, no owner), prototype + test set (4/10 wrong, 50 questions with the senior agent)
- Found a hidden source: a shared Google Sheet of ~300 "fix tips", which contradicted "everything is in the help center"
- Business items 2/9: no volume, no time per step, no numeric success metric, no budget, deadline not questioned, never asked who "Khoa" is, the stakeholders' disagreement (customers vs. support agents first) not followed up or written down

**Hidden facts I missed**
- 1,800 tickets/month (~60% answerable from docs), 3,500 in January; 12 min per ticket, 6–7 min of it searching
- Real deadline is the January peak, not Tết; budget ~$500/month; Khoa is the CEO and approves both
- Tickets and the Sheet contain personal data; two enterprise contracts forbid sending employee data to third parties

**Learned**
- A vague answer ("takes forever", "before Tết", "ask Khoa") is a cue to ask for the number or the role
- Don't promise time or rule out data before understanding the problem
- Write the stakeholders' disagreement into the brief and ask who decides
- Label every brief line [said] / [assumed] / [missing] while interviewing; 4 details in my brief were not what the client said
- Answer pattern: short answer + my own number (hybrid 0.740 → 0.573) + one question

**Next**: quiz on weeks 5–6 → milestone 4 → week 7

## Day 34 — 2026-12-21 (Week 5–6 review quiz)

**Built:** Nothing in the repo. Took a 14-question review quiz (10 multiple choice + 4 written) on a Claude artifact page that saved answers; Claude graded it and wrote feedback back to the page.

**Numbers:** 9/18 — multiple choice 5/10, written 4/8 (1/2 on each).
- Solid: input_type mismatch is a silent bug (MRR 0.49 → 0.17); normalized vectors make dot = cosine; no vector index = exact brute force; rule B labels; RRF threshold (a ≤ 61).
- Missed: pgvector `<=>` returns cosine *distance* (0.0085), not similarity; TOAST holds the 4,100-byte vectors (uncompressed), not the text; recall@k vs reciprocal rank; title-prefix numbers (+1.4% tokens, recall 0.583 → 0.740); `\w` includes `_` (download_button stays one token, E-1042 splits).
- Written answers: right direction, zero numbers, and no follow-up questions on the two client questions.

**Drills:** recall vs RR follow-up checks — first two attempts gave both metrics the same value; after the "lost keys" example + interactive widget, the final conceptual check was 2/2.

**Learned:**
- recall@k = gold found ÷ number of gold (ignores rank); RR = 1 ÷ rank of the first gold (ignores how many gold); precision@k = gold found ÷ k. They move independently.
- `<=>` is a distance: smaller = closer, which is why the SQL sorts ascending.
- With a client, direction + rough size + one follow-up question beats an exact number I can't recall.

**Next:** Milestone 4 (Week 5–6 review), then Week 7, opening with a 10-minute refresh of the four weak topics.

## Day 34 (2) — 2026-12-21 (Milestone 4 + Week 7, session 1 part 1: metadata and a common record)

**Built**
- Milestone 4 review (6/22 modules, on schedule; Week 5–6 predictions 87% vs Claude 75%).
- Short review of the 4 weak quiz topics (no code).
- `week7/meta.py`: `last_updated(page_path)` via `subprocess.run` on a partial clone of the docs history.
- `week7/records.py`: `Record` dataclass (doc_id, format, url, title, page, updated, text) + `read_markdown(path)`.
- `week7/01_dates.py`, `week7/02_records.py` (sanity checks).

**Numbers**
- Shallow clone (`--depth 1`): `git rev-list --count HEAD` = 1, so every page got the same date (2026-11-18).
- Partial clone `--filter=blob:none --no-checkout`: 4.8 MB (full repo ~398 MB). Dates for 132 pages in 1.1 s, 0 missing, 14 distinct dates (2025-09-18 → 2026-11-18); caching.md = 2026-11-14.
- Two commits touch 67/132 pages: 2025-09-18 (34, front-matter descriptions only) and 2026-10-26 (33, real content fixes).
- Records: 132, 999,765 chars (matches Week 5), 132 unique URLs; typo `fromat` → TypeError "Did you mean 'format'?".

**Learned**
- Metadata can exist and still be meaningless (shallow clone → one date for everything, no error).
- A git date means "file last touched", not "content last changed".
- Ids based on section order (`#3`) break when a section is inserted → use heading-based ids for re-indexing.
- TOAST: compress first; if still over ~2 KB, move out (long text is both compressed and toasted; vectors are not compressible).
- recall@k (÷ gold count) vs RR (1 ÷ first gold rank) vs precision@k (÷ k): reordering the top-k only changes RR.

**Predictions**
- Me 8/11 (missed: shallow-clone dates, `#3` stability, distinct dates 30 vs 14). Claude 5/9.

**Next**
- Step 5: block-aware Markdown chunking (never split tables or code blocks), title + heading prefix.
- Step 6: embed + score 16 questions; does it keep recall@5 0.740?

## Day 35 — 2026-12-22 (Week 7, session 1 part 2: block-aware Markdown chunking)

**Built**
- `week7/md_blocks.py`: `split_blocks` (text / code / table, never cut in half).
- `week7/block_chunker.py`: `glue_headings`, `pack_blocks`, `block_chunks(record)` (title + section heading prefix, url and updated carried along).
- `week7/03`–`07`: toy checks, corpus checks, embedding, `07_eval.py <corpus>` (section + page scoring, true rank in the whole corpus).

**Numbers**
- 4,936 blocks (617 code, 24 tables); 78 blocks over 1,000 chars.
- 1,295 chunks, median 755 chars, 232,758 tokens (+2.9% vs titled), 30.9 MB.
- By section: hit@5 15/16, recall@5 0.760, MRR 0.776 (titled 0.740 / 0.655).
- By page: 16/16, recall@5 0.969, MRR 0.841 (titled 1.000 / 0.830).
- st.download_button still missed: gold at rank 99, inside a 7,065-char table chunk.

**Learned**
- Each check catches one kind of bug: a wrong branch order split 617 code blocks into 1,727 pieces and the "no lost characters" check still passed.
- Small chunks raise the rank of the first answer, but chunks from the same section compete for top-5 slots (3.8 distinct sections on average).
- Never cutting a table is not enough: long tables should be split by row with the header repeated.
- +0.02 recall on 16 questions is less than one question: "kept", not "improved".

**Predictions**
- Me 15/17. Claude 8/8 (only predicted from step 3b on).

**Next**
- Week 7, session 2: HTML into the same Record. Optional marked variant: split long tables by row.

## Day 36 — 2026-12-23 (Week 7, session 2 part 1: HTML into the same Record)

**Built**
- `week7/09_download_html.py`: download 132 docs pages once, safe to re-run.
- `week7/html_page.py`: `load_article`, `load_body` (noise removed), `read_html` -> `Record`.
- `week7/html_to_md.py`: `to_markdown` rewrites the tag tree into Markdown-like text.
- `week7/08`, `10`–`13`: checks on one page, a toy page and the whole corpus.

**Numbers**
- 132/132 pages, 0 failed, 0 redirected, 25.1 MB, 125 s.
- "The article that holds the h1" works on 132/132 pages.
- 901,288 chars (Markdown: 999,765); 637/637 code blocks, 26/26 tables; same URL 132, same title 124.

**Learned**
- The server sends no last-modified header, so `updated = None`: unknown beats wrong.
- Cleaning needs two checks: is noise left, and was real content removed? The first rule deleted 5,886 chars of real text on 11 index pages; only the max value showed it.
- `find` returns only the first match, silently. Count tags after parsing.
- The website is newer than my pinned Markdown: inserted sections shift ids (`multithreading.md#3` is now `#4`).

**Predictions**
- Me 19/24. Claude 15/21.

**Next**
- Step 5: compare sections with Markdown, map gold labels by heading text.
- Step 6: chunk, embed, score the 16 questions against `blocks` (0.760 / 0.776).

## Day 37 — 2026-12-24 (Week 7, session 2 part 2: HTML vs Markdown on the 16 questions)

**Built**
- `week7/headings.py`, `week7/gold_map.py`: map gold labels by heading text, with asserts.
- `week7/14`–`17`: heading diff, gold map check, HTML embedding, per-question comparison.
- `week7/07_eval.py`: maps gold labels when the corpus is `html`.

**Numbers**
- Same heading list on 123/132 pages; 589 sections in Markdown, 598 in HTML.
- 26 gold labels, 1 moved (`multithreading.md#3` -> `#4`).
- 1,227 chunks, 43 over 1,000 chars, 212,871 tokens (-8.5% vs blocks), 29.2 MB.
- By section: hit@5 14/16, recall@5 0.573, MRR 0.740 (blocks 0.760 / 0.776).
- By page: 16/16, recall@5 0.906, MRR 0.783 (blocks 0.969 / 0.841).
- recall@8 is equal for both (0.781): answers slipped from rank 3-5 to 6-8.

**Learned**
- I imported `map_gold` but never called it. Totals did not change; only one row was wrong (rank 33 instead of 8).
- Counting tables and code blocks does not prove that no content was lost: alt text of 146 images is gone.
- `st.download_button` went from rank 99 to 125 although its table chunk shrank by 63%: padding was not the problem.
- File paths are not stable ids either: docs moved pages from `app-design/` to `design/`, URLs stayed the same.

**Predictions**
- Me 10/14. Claude 9/14.

**Next**
- Week 7, session 3: PDF with tables into the same Record. Choose the PDF source first.
- Optional marked variant: keep image alt text in `to_markdown`.

## Day 38 — 2026-12-27 (Week 7, session 3: PDF with tables into the same Record)

**Built**
- `week7/pdf_page.py`, `pdf_text.py`, `pdf_records.py`: one PDF page -> one Record with a page number.
- `week7/pdf_questions.py`: 5 questions, answers fixed before parsing.
- `week7/18`–`25`: page inspection, table list, PDF vs HTML check, loss check, font styles, embedding, scoring.

**Numbers**
- Source: PostgreSQL 18.7 manual, 76 pages (chapter 8, appendix K), pinned by SHA-256.
- 28 tables + 9 continued parts = 37; 238/238 rows match the HTML version.
- 76 records, 189,543 chars, no letter or digit lost.
- 262 chunks, 9 over 1,000 chars, 48,877 tokens, 6.2 MB.
- Ranks among 1,557 chunks (PDF + Streamlit): 1, 1, 4, 29 -> hit@5 3/4.
- The question without an answer scored 0.460, above an answerable one (0.421).

**Learned**
- A PDF stores characters with positions. Tables, paragraphs and headings are guesses.
- The 3 "different" rows were zero-width spaces in the HTML, not PDF errors.
- Perfect parsing is not enough: `timetz` ranks 29. Its chunk is a continued table without caption or section name.
- The page number in the file (187) is not the printed one (148).
- The PDF creation date gives the edition, not when a section changed.

**Predictions**
- Me 26/29. Claude 26/29.

**Next**
- Week 7, session 4: metadata columns in Postgres and filters in search.
- Optional marked variant: carry section names and table captions across pages.

## Day 39 — 2026-12-28 (Week 7, session 4: metadata filters in Postgres)

**Built**
- `week7/26_pg_create.py`, `27_pg_load.py`: table `doc_chunks` with format, page and updated. Safe to reload.
- `week7/doc_search.py`: `search()` with filters for format, date and folder.
- `week7/28`–`30`, `filter_eval_set.py`: filter demo, regression, scoring of four filter settings.

**Numbers**
- 2,784 chunks: 1,295 md, 1,227 html (no date), 262 pdf. Load time 0.23-0.26 s.
- Postgres and Python return the same top 5 on 20/20 questions, for md and html.
- 16 Streamlit questions, hit@5 / recall@5 / MRR:
  - no filter: 14 / 0.510 / 0.719
  - right format: 15 / 0.760 / 0.776
  - date, keep unknown: 14 / 0.510 / 0.719
  - date, drop unknown: 12 / 0.573 / 0.677 (3 questions lost)
- 4 PDF questions: 3/4 with every setting.

**Learned**
- Filtering before top-k sees the whole table; filtering after sees only 5 chunks.
- NULL fails both `>=` and `<`, without any error.
- `a AND b OR c` means `(a AND b) OR c`. Without parentheses, 1,227 html chunks leaked in.
- Two copies of the same page (md and html) push other answers out of the top 5.
- An old date does not mean old content: one bulk commit only changed descriptions.

**Predictions**
- Me 22/25. Claude 12/17.

**Next**
- Week 7, session 5: incremental re-index, one source per page, one `ingest` command.
- Check why PDF MRR went from 0.563 to 0.438. Save the PDF question vectors first.


## Day 40 — 2026-12-29 (Week 7, session 5 part 1: incremental re-index)

**Built**
- `week7/chunk_key.py`, `sync_plan.py`: stable keys (url | heading | n), sha256 hashes, and a plan with four groups.
- `week7/live_store.py`, `live_sync.py`, `md_source.py`: table `live_chunks`, upsert, delete, and a stop when a run would delete more than 20%.
- `week7/31`–`35`: key check, toy check, dry run on the new docs, seed, sync.

**Numbers**
- Docs 2026-11-18 -> 2026-12-24: new 129, changed 163, same 1,126, deleted 6.
- Embedded 292 of 1,418 chunks (20.6%), 58,700 tokens, 5.1 s. Second run: 0 embedded, 2.0 s.
- Control (old docs vs stored chunks): 0 changes.
- Chunks to embed by key design: url + heading 292, url + section number 329, file path in key 677, whole page 898, everything 1,418.

**Learned**
- The key says where a chunk lives. The hash says if it changed.
- Python's `hash()` gives a new value for a string in every run. Use sha256.
- Upsert never deletes. Removed sections need their own delete step.
- A wrong folder looks like "all pages were removed", with no error.
- For a small store, incremental re-indexing saves almost no money.

**Predictions**
- Me 18/22. Claude 2/6.

**Next**
- Week 7, session 5 part 2: refresh metadata for all rows, one source per page, PDF, one `ingest` command.
- Score the 16 questions again on the new docs.

