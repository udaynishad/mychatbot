
import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# Load local environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Chatbot-by-Annu",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Chatbot -by Annu(12th)")
st.caption("Your personal AI assistant powered by Google Gemini")

# Read API key from Streamlit Cloud or local .env
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    api_key = os.getenv("GEMINI_API_KEY")

# Check API key
if not api_key:
    st.error("API Key not found! Please configure GEMINI_API_KEY.")
    st.stop()

# Create Gemini client
client = genai.Client(api_key=api_key)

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
        with st.spinner("AI is thinking..."):
            try:
                # Send conversation history to Gemini
                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=[
                        {
                            "role": "user" if msg["role"] == "user" else "model",
                            "parts": [{"text": msg["content"]}]
                        }
                        for msg in st.session_state.messages
                    ]
                )

                answer = response.text or "Sorry, no response received."

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Something went wrong: {e}")

# Sidebar
with st.sidebar:
    st.title("🤖 MyChat AI")
    st.write("Your AI assistant")

    if st.button("➕ New Chat"):
        st.session_state.messages = []
        st.rerun()

    st.caption("Powered by Google Gemini")
