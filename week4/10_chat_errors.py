from tools import TOOL_SCHEMAS, run_tools
from usage import summarize
import streamlit as st
from dotenv import load_dotenv
from anthropic import Anthropic, APIError

load_dotenv()
client = Anthropic()

MAX_CALLS = 5
FAIL_ON_CALL = 0
MAX_TOKENS = 2000
CRASH_ON_CALL = 0
EFFORT = "low"

print("--- script runs from the top")
st.title("Chat with Claude")

if "api_messages" not in st.session_state:
    print("     (creating new empty lists)")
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
                model = "claude-no-such-model" if calls == FAIL_ON_CALL else "claude-haiku-5-5"
                print(f"    call {calls}: sending {len(api_messages)} to Claude")                
                with client.messages.stream(
                    model = model,
                    max_tokens = MAX_TOKENS,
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
                print(f"    saved blocks: {[b.type for b in final.content]}")
                print(f"    stop_reason: {final.stop_reason}")
                print(f"    usage: {final.usage}")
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
                if calls == CRASH_ON_CALL:
                    raise RuntimeError("drill: bug in our code")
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
            print(f"    unexpected error, rolling back")
            del api_messages[checkpoint:]
            raise
        if not texts:
            texts = [("No answer this time. Please ask again")]
            st.warning(texts[0])
        cost_line = summarize(usages)
        st.caption(cost_line)

    chat_log.append({"role": "assistant", "text": "\n\n".join(texts), "boxes": boxes, "cost": cost_line})
    print(f"  total calls: {calls}")

st.caption(f"{len(api_messages)} API messages, {len(chat_log)} on screen")
