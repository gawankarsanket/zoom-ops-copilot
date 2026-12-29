import hmac
import os
import traceback

import streamlit as st
from dotenv import load_dotenv

from ai.orchestrator import ask_copilot

load_dotenv()

st.set_page_config(
    page_title="Zoom Ops Copilot",
    page_icon="🤖",
    layout="centered",
)

APP_PASSWORD = os.getenv("COPILOT_PASSWORD", "")

if not APP_PASSWORD:
    st.error("Application access is not configured. Please contact the administrator.")
    st.stop()

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("🤖 Zoom Ops Copilot")
st.caption("Zoom administration assistant")

if not st.session_state.authenticated:
    st.subheader("Sign in")
    with st.form("login_form"):
        password = st.text_input("Shared access password", type="password")
        submitted = st.form_submit_button("Sign in", type="primary")

    if submitted:
        if hmac.compare_digest(password, APP_PASSWORD):
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("Incorrect password. Please try again.")
    st.stop()

with st.sidebar:
    st.success("Access granted")
    if st.button("Log out", use_container_width=True):
        st.session_state.authenticated = False
        st.session_state.messages = []
        st.rerun()

    st.caption("Each question is currently processed independently. Previous chat messages are displayed for reference but are not sent as conversation context to the Copilot model.")

st.write("Ask about Zoom users, licenses, room inventory or room status.")

suggestions = [
    "How many licensed users do we have?",
    "How many Zoom Room licenses are available?",
    "Show me the offline Zoom Rooms.",
]

with st.expander("Example questions"):
    for question in suggestions:
        st.write(f"• {question}")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask Zoom Ops Copilot...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Checking Zoom..."):
            try:
                answer = ask_copilot(prompt)
                if not answer:
                    answer = "I couldn't generate a response. Please try again."
                st.markdown(answer)
                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )
            except Exception:
                st.error("The request failed. Please try again or contact the administrator.")
                # Keep detailed diagnostics in the server logs, not in the browser.
                print("Zoom Ops Copilot request failed:")
                traceback.print_exc()
