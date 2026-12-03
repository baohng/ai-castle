import streamlit as st
from anthropic import Anthropic, APIError
from dotenv import load_dotenv
from tools import TOOL_SCHEMAS, run_tools
from usage import summarize

load_dotenv()
client = Anthropic(timeout=20.0, max_retries=1)

MODEL = "claude-haiku-5-5"
MAX_CALLS = 5
MAX_TOKENS = 2000
EFFORT = "low"
SYSTEM = """You are an invoice assistant for a small shop. You can look up invoices and convert invoice amounts from VND to USD or EUR.

- Only help with invoices and converting invoice amounts. For anything else, say briefly what you can help with.
- Take every invoice detail, amount and exchange rate from the tools. Never guess them.
- When you convert an amount, state the exchange rate and its date.
- If a tool fails, say in plain words what is unavailable and suggest trying again later. Do not mention error names or technical details.
- Answer briefly, in the user's language."""

st.title("Invoice assistant")

if "api_messages" not in st.session_state:
    st.session_state.api_messages = []
    st.session_state.chat_log = []
api_messages = st.session_state.api_messages
chat_log = st.session_state.chat_log

for entry in st.session_state.chat_log:
    with st.chat_message(entry["role"]):
        for box in entry.get("boxes", []):
            with st.status(box["label"], state=box["state"], expanded=False):
                st.write(box["results"])
        st.markdown(entry["text"])
        if "cost" in entry:
            st.caption(entry["cost"])

if prompt := st.chat_input("Type a message"):
    checkpoint = len(api_messages)
    api_messages.append({"role": "user", "content": prompt})
    chat_log.append({"role": "user", "text": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    texts = []
    boxes = []
    calls = 0
    usages = []
    with st.chat_message("assistant"):
        try:
            while calls < MAX_CALLS:
                calls += 1
                with client.messages.stream(
                    model = MODEL,
                    max_tokens = MAX_TOKENS,
                    system = SYSTEM,
                    tools = TOOL_SCHEMAS,
                    messages = api_messages,
                    output_config = {
                        "effort": EFFORT
                    },
                ) as stream:
                    st.write_stream(stream.text_stream)
                    final = stream.get_final_message()

                api_messages.append({"role": "assistant", "content": final.content})
                texts += [b.text for b in final.content if b.type == "text"]
                usages.append(final.usage)
                if final.stop_reason == "end_turn":
                    break
                if final.stop_reason != "tool_use":
                    print(f"    unusual stop: {final.stop_reason}")
                    del api_messages[checkpoint:]
                    texts.append(f"(The answer stopped early: {final.stop_reason}. Please try again.)")
                    st.warning(texts[-1])
                    break

                names = [b.name for b in final.content if b.type == "tool_use"]
                with st.status(f"Running {', '.join(names)}") as status:
                    results = run_tools(final.content)
                    st.write(results)
                    failed = any(r["is_error"] for r in results)
                    if failed:
                        status.update(state= "error")
                boxes.append({
                    "label": f"Running {', '.join(names)}",
                    "results": results,
                    "state": "error" if failed else "complete"
                })
                api_messages.append({"role": "user", "content": results})
            else:
                print(f"    hit MAX_CALLS ({MAX_CALLS})")
                del api_messages[checkpoint:]
                texts = ["Sorry, this question needed too many steps. Please try a simpler question."]
                st.warning(texts[0])
        except APIError as e:
            print(f"    API error: {e!r}")
            del api_messages[checkpoint:]
            texts = ["Sorry, something went wrong. Please send your question again."]
            st.error(texts[0])
        except Exception:
            del api_messages[checkpoint:]
            raise
        if not texts:
            texts = [("No answer this time. Please ask again")]
            st.warning(texts[0])
        cost_line = summarize(usages)
        st.caption(cost_line)

    chat_log.append({"role": "assistant", "text": "\n\n".join(texts), "boxes": boxes, "cost": cost_line})