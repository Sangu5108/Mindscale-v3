"""
MindGuard AI - Chatbot Page

Conversational mental health support assistant powered by the Gemini API.
"""

import os
from typing import List, Dict

import streamlit as st

SYSTEM_PROMPT = "You are a mental health support assistant."


def _get_gemini_api_key() -> str | None:
    """Fetch the Gemini API key from Streamlit secrets or environment."""
    # Preferred: Streamlit secrets (add GEMINI_API_KEY to .streamlit/secrets.toml)
    key: str | None = None
    try:
        # st.secrets behaves like a dict; use [] to avoid attribute issues on older versions
        key = st.secrets["GEMINI_API_KEY"]  # type: ignore[index]
    except Exception:
        key = None

    if not key:
        key = os.getenv("GEMINI_API_KEY")

    return key


def _ensure_chat_history() -> None:
    """Initialize chat history in session_state."""
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = []  # type: List[Dict[str, str]]


def _append_message(role: str, content: str) -> None:
    """Append a message to the in-memory chat history."""
    _ensure_chat_history()
    st.session_state.chat_messages.append({"role": role, "content": content})


def _build_gemini_client(api_key: str):
    """
    Lazily import and configure the Gemini client.

    This uses google.generativeai, which you can install with:
        pip install google-generativeai
    """
    import google.generativeai as genai  # type: ignore[import-not-found]

    genai.configure(api_key=api_key)
    # Use a supported text model for generateContent
    return genai.GenerativeModel("models/gemini-pro-latest")


def _call_gemini(api_key: str, messages: List[Dict[str, str]]) -> str:
    """
    Call the Gemini API with the current conversation.

    messages is a list of {"role": "user"|"assistant", "content": "..."}.
    """
    client = _build_gemini_client(api_key)

    # Gemini expects a structured list of contents; we keep it simple here.
    # We convert our history into alternating user/assistant turns with a system prompt.
    history_text = []
    history_text.append(f"System: {SYSTEM_PROMPT}")
    for msg in messages:
        prefix = "User" if msg["role"] == "user" else "Assistant"
        history_text.append(f"{prefix}: {msg['content']}")

    prompt = "\n".join(history_text) + "\nAssistant:"

    response = client.generate_content(prompt)
    # google-generativeai returns a response object with text in .text
    return response.text.strip() if hasattr(response, "text") else str(response)


def render():
    """Render the chatbot page."""
    st.markdown("# 💬 Chatbot")
    st.markdown("Talk to your mental wellness assistant.")
    st.markdown("---")

    api_key = _get_gemini_api_key()
    if not api_key:
        st.error(
            "Gemini API key not found.\n\n"
            "Please set `GEMINI_API_KEY` either in `.streamlit/secrets.toml` or as an "
            "environment variable before using the chatbot."
        )
        return

    _ensure_chat_history()

    # Chat UI layout
    chat_container = st.container()

    with chat_container:
        if not st.session_state.chat_messages:
            _append_message(
                "assistant",
                "Hi, I'm your mental health support assistant. "
                "How are you feeling today?",
            )

        for msg in st.session_state.chat_messages:
            if msg["role"] == "assistant":
                st.chat_message("assistant").markdown(msg["content"])
            else:
                st.chat_message("user").markdown(msg["content"])

    user_input = st.chat_input("Type your message here...")

    if user_input:
        # Add user message
        _append_message("user", user_input)
        st.chat_message("user").markdown(user_input)

        # Get assistant response from Gemini
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    reply = _call_gemini(api_key, st.session_state.chat_messages)
                except Exception as e:
                    reply = (
                        "I'm having trouble connecting to the Gemini service right now. "
                        "Please try again in a moment.\n\n"
                        f"Technical details: {e}"
                    )
                st.markdown(reply)
        _append_message("assistant", reply)
