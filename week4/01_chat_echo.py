import streamlit as st

print("--- script runs from the top")

st.title("Invoice assistant")

if "messages" not in st.session_state:
    print("     create a new empty hostory")
    st.session_state.messages = []

messages = st.session_state.messages

for message in messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask about an invoice"):
    messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    reply = f"Echo: {prompt}"
    messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)

st.caption(f"messages in memory: {len(messages)}")