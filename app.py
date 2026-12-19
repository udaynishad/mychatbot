
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Chatbot-by-Annu",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Chatbot -by Annu(12th)")
st.caption("Your personal AI assistant powered by OpenRouter")

# Get API key
try:
    api_key = st.secrets["OPENROUTER_API_KEY"]
except Exception:
    api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    st.error("OpenRouter API Key not found!")
    st.stop()

# OpenRouter client
client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)

MODEL = "nvidia/nemotron-3-ultra-550b-a55b:free"

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
question = st.chat_input("Message MyChat AI...")

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            with st.spinner("AI is thinking..."):

                response = client.chat.completions.create(
                    model=MODEL,
                    messages=st.session_state.messages,
                    stream=True
                )

                answer = st.write_stream(
                    chunk.choices[0].delta.content or ""
                    for chunk in response
                )

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as e:
            st.error(f"Something went wrong: {e}")
            st.session_state.messages.pop()

# Sidebar
with st.sidebar:
    st.title("🤖 MyChat AI")
    st.write("Your AI assistant")

    if st.button("➕ New Chat"):
        st.session_state.messages = []
        st.rerun()

    st.caption("Powered by OpenRouter")
