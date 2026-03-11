"""
chatbotapp-12 — LLM Chatbot Application
Model Server: llama.cpp | Model: TheBloke/Mistral-7B-Instruct-v0.1-GGUF
"""

import os
import streamlit as st
from openai import OpenAI

# ── Configuration ────────────────────────────────────────────────────────────
MODEL_SERVER_URL = os.getenv("MODEL_SERVER_URL", "http://localhost:8080/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "TheBloke/Mistral-7B-Instruct-v0.1-GGUF")
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "512"))
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))

SYSTEM_PROMPT = (
    "You are a helpful, friendly AI assistant. "
    "Respond concisely and accurately. "
    "If you don't know something, say so honestly."
)

# ── OpenAI-compatible client (works with llama.cpp, vLLM, OpenAI) ────────────
client = OpenAI(base_url=MODEL_SERVER_URL, api_key="not-required")

# ── Page configuration ────────────────────────────────────────────────────────
st.set_page_config(
    page_title="chatbotapp-12",
    page_icon="🤖",
    layout="centered",
)

st.title("🤖 chatbotapp-12")
st.caption(f"Powered by **{MODEL_NAME}** via **llama.cpp**")

# ── Session state ─────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

# ── Render history ────────────────────────────────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ── Chat input ────────────────────────────────────────────────────────────────
if prompt := st.chat_input("Type your message…"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Build message list for the API call
    api_messages = [{"role": "system", "content": SYSTEM_PROMPT}] + st.session_state.messages

    with st.chat_message("assistant"):
        with st.spinner("Thinking…"):
            try:
                response = client.chat.completions.create(
                    model=MODEL_NAME,
                    messages=api_messages,
                    max_tokens=MAX_TOKENS,
                    temperature=TEMPERATURE,
                    stream=True,
                )
                reply = st.write_stream(
                    chunk.choices[0].delta.content or ""
                    for chunk in response
                    if chunk.choices
                )
            except Exception as exc:
                reply = f"❌ Error contacting model server: {exc}"
                st.error(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Settings")
    st.text(f"Server: {MODEL_SERVER_URL}")
    st.text(f"Model:  {MODEL_NAME}")
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()
