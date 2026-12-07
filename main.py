import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

# Load secrets from the local .env file
load_dotenv()

st.set_page_config(
    page_title="My First LLM App",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 My First LLM Application")
st.caption("A simple AI assistant powered by Google Gemini.")

api_key = os.getenv("GEMINI_API_KEY")
model_name = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

if not api_key:
    st.error("Gemini API key not found. Add GEMINI_API_KEY to your .env file.")
    st.info("Open .env.example, copy it to .env, and add your key.")
    st.stop()

client = genai.Client(api_key=api_key)

# Keep the conversation visible while the app is open
if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("About")
    st.write("This app sends your prompt to a hosted Gemini model and displays its response.")
    st.write(f"**Model:** `{model_name}`")
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()

# Display earlier messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask me anything...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Gemini is thinking..."):
            try:
                # Send the user's prompt to Gemini
                response = client.models.generate_content(
                    model=model_name,
                    contents=prompt
                )
                answer = response.text or "The model returned an empty response."
                st.markdown(answer)
                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )
            except Exception as error:
                st.error(f"Could not get a response: {error}")
                st.caption("Check your API key, model availability, internet connection, and API quota.")
