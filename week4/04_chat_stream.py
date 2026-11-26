import streamlit as st
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()

print("--- script runs from the top")

st.title("Invoice assistance")

if "messages" not in st.session_state:
    print("     (creating a new empty messages)")
    st.session_state.messages = []

messages = st.session_state.messages

for message in messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


if prompt := st.chat_input("Ask your assistant about invoice"):
    messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    print(f"    sending {len(messages)} to Claude")
    with st.chat_message("assistant"):
        with client.messages.stream(
            model= "claude-haiku-5-5",
            max_tokens= 2000,
            messages= messages
        ) as stream:
            reply = st.write_stream(stream.text_stream)
    print(f"reply has {len(reply)} characters")
    messages.append({"role": "assistant", "content": reply})
    
st.caption(f"messages in memory: {len(messages)}")

