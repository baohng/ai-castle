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
    response = client.messages.create(
        model= "claude-haiku-5-5",
        max_tokens= 2000,
        messages= messages
    )
    reply = "".join(b.text for b in response.content if b.type == "text")

    messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)
    
st.caption(f"messages in memory: {len(messages)}")

