
import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

st.title("MyChat AI 🤖")

if not api_key:
    st.error("API Key not found! Check your .env file.")
else:
    client = genai.Client(api_key=api_key)

    question = st.text_input("Ask something:")

    if st.button("Send"):
        if question:
            with st.spinner("AI is thinking..."):
                try:
                    response = client.models.generate_content(
                        model="gemini-3.8-flash",
                        contents=question
                    )
                    st.write(response.text)

                except Exception as e:
                    st.error(f"Error: {e}")
