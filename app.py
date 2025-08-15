import streamlit as st
import os
import httpx
from openai import OpenAI

# Page setup
st.set_page_config(page_title="AI Chat", page_icon="🤖")
st.title("Chat with Local OpenAI")

# API key input
api_key = st.sidebar.text_input("OpenAI API Key", type="password")
use_proxy = st.sidebar.checkbox("Use HTTP Proxy?")
proxy_url = st.sidebar.text_input("Proxy URL (e.g. http://host:port)", value="") if use_proxy else ""

# Client init
client = None
if api_key:
    try:
        if use_proxy and proxy_url:
            http_client = httpx.Client(proxies=proxy_url)
            client = OpenAI(api_key=api_key, http_client=http_client)
        else:
            client = OpenAI(api_key=api_key)
    except Exception as e:
        st.error(f"Failed to initialize OpenAI client: {e}")

# Message history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display history
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# Chat input & streaming
if prompt := st.chat_input("Type your message..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    if not client:
        st.error("API key (and proxy if needed) required.")
        st.stop()

    with st.chat_message("assistant"):
        try:
            response_stream = client.chat.completions.create(
                model="gpt-4o",
                messages=st.session_state.messages,
                stream=True
            )
            answer = st.write_stream(response_stream)
            st.session_state.messages.append({"role": "assistant", "content": answer})
        except Exception as e:
            st.error(f"Error: {e}")
