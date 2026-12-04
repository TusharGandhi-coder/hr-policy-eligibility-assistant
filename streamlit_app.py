import os
import streamlit as st
import requests

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="HR Assistant | AI",
    page_icon="📋",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
    .stApp {
        background: #10141f;
    }

    .block-container {
        max-width: 1050px;
        padding-top: 2rem;
    }

    .main-header {
        font-size: 34px;
        font-weight: 750;
        color: #f1f5f9;
        margin-bottom: 5px;
    }

    .sub-header {
        color: #94a3b8;
        font-size: 15px;
        margin-bottom: 25px;
    }

    .answer-card {
        background: #1b2638;
        border: 1px solid #334155;
        border-radius: 14px;
        padding: 20px;
        margin: 10px 0 15px 0;
        color: #f8fafc;
        line-height: 1.7;
    }

    .source-label {
        color: #94a3b8;
        font-size: 13px;
    }

    section[data-testid="stSidebar"] {
        background: #171e2c;
    }

    div[data-testid="stChatMessage"] {
        border-radius: 12px;
        padding: 10px;
    }

    .disclaimer {
        color: #94a3b8;
        font-size: 12px;
        border-top: 1px solid #334155;
        padding-top: 15px;
        margin-top: 25px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown("## 📋 HR Assistant")
    st.caption("Your AI-powered HR policy guide")

    st.divider()

    st.markdown("### Try asking")

    suggestions = [
        "Who is eligible for vacation benefits?",
        "What are the sick leave rules?",
        "How many vacation days do employees get?",
        "What holidays are provided?"
    ]

    for suggestion in suggestions:
        if st.button(suggestion, use_container_width=True):
            st.session_state.pending_question = suggestion

    st.divider()

    if st.button("🗑️ Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown(
        '<div class="disclaimer">'
        'Based on a sample 2017 employee handbook. '
        'Verify answers against current employer policies '
        'and applicable law. Not legal advice.'
        '</div>',
        unsafe_allow_html=True
    )

# ---------------- MAIN HEADER ----------------

st.markdown(
    '<div class="main-header">HR Policy Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-header">'
    'Ask questions. Understand policies. Find answers faster.'
    '</div>',
    unsafe_allow_html=True
)

# ---------------- WELCOME SCREEN ----------------

if not st.session_state.messages:
    st.markdown("### 👋 How can I help you today?")
    st.write(
        "Ask me about employee benefits, vacation, leave, "
        "holidays and other HR policies."
    )

# ---------------- DISPLAY CHAT HISTORY ----------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        if message["role"] == "assistant":
            st.markdown(
                '<div class="answer-card">',
                unsafe_allow_html=True
            )
            st.markdown(message["content"])
            st.markdown("</div>", unsafe_allow_html=True)

            if message.get("sources"):
                with st.expander("📚 View supporting policy sources"):
                    for i, source in enumerate(message["sources"], 1):
                        st.markdown(f"**Source {i}**")
                        st.caption(source)

        else:
            st.markdown(message["content"])

# ---------------- PROCESS QUESTION ----------------

question = st.chat_input("Ask anything about HR policies...")

if "pending_question" in st.session_state:
    question = st.session_state.pop("pending_question")

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("🔍 Searching policies and preparing your answer..."):

            try:
                response = requests.post(
                    os.getenv("API_URL", "http://127.0.0.1:8000").rstrip("/") + "/ask",
                    json={"question": question},
                    timeout=120
                )

                response.raise_for_status()
                result = response.json()

                answer = result["answer"]
                sources = result.get("sources", [])

                st.markdown(
                    '<div class="answer-card">',
                    unsafe_allow_html=True
                )
                st.markdown(answer)
                st.markdown("</div>", unsafe_allow_html=True)

                with st.expander("📚 View supporting policy sources"):
                    for i, source in enumerate(sources, 1):
                        st.markdown(f"**Source {i}**")
                        st.caption(source)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except requests.exceptions.ConnectionError:
                st.error(
                    "Backend is not running. Start FastAPI first."
                )

            except requests.exceptions.RequestException as e:
                st.error(f"Request error: {e}")

            except Exception as e:
                st.error(f"Something went wrong: {e}")
