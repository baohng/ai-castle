from tools import TOOL_SCHEMAS, run_tools
import streamlit as st
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()

MAX_CALLS = 5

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

if prompt := st.chat_input("Type a message"):
    api_messages.append({"role": "user", "content": prompt})
    chat_log.append({"role": "user", "text": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    texts = []
    boxes = []
    calls = 0
    with st.chat_message("assistant"):
        while calls < MAX_CALLS:
            calls += 1
            print(f"    call {calls}: sending {len(api_messages)} to Claude")
            with client.messages.stream(
                model = 'claude-haiku-5-5',
                max_tokens = 2000,
                tools = TOOL_SCHEMAS,
                messages = api_messages
            ) as stream:
                reply = st.write_stream(stream.text_stream)
                final = stream.get_final_message()

            api_messages.append({"role": "assistant", "content": final.content})
            texts += [b.text for b in final.content if b.type == "text"]
            print(f"    saved blocks: {[b.type for b in final.content]}")
            print(f"    stop_reason: {final.stop_reason}")
            if final.stop_reason != "tool_use":
                break

            names = [b.name for b in final.content if b.type == "tool_use"]
            with st.status(f"Running {', '.join(names)}") as status:
                results = run_tools(final.content)
                st.write(results)
                if any(r["is_error"] for r in results):
                    status.update(state= "error")
            boxes.append({
                "label": f"Running {', '.join(names)}",
                "results": results,
                "state": "error" if any(r["is_error"] for r in results) else "complete"
            })
            api_messages.append({"role": "user", "content": results})
    chat_log.append({"role": "assistant", "text": "\n\n".join(texts), "boxes": boxes})
    print(f"  total calls: {calls}")

st.caption(f"{len(api_messages)} API messages, {len(chat_log)} on screen")
