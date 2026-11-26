import time

import streamlit as st


def fake_reply():
    for word in ["Hello", " there,", " I", " am", " a", " stream."]:
        time.sleep(0.5)
        print(f"  [inside] yielding {word!r}")
        yield word


print("--- script runs from the top")
st.title("Stream demo")

with st.chat_message("assistant"):
    full = st.write_stream(fake_reply())

st.caption(f"returned: {full!r}")
print("returned:", repr(full))