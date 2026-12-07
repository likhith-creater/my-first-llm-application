# My First LLM Application 🤖

A beginner-friendly chat application built with Python, Streamlit, and Google's Gemini API.

## Features
- Chat-style interface
- Sends user prompts to Gemini
- Displays AI-generated answers
- Keeps conversation visible during the current app session
- Clear conversation button
- API key stored outside the source code

## Project structure
```text
my-first-llm-application/
├── main.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

1. Install Python.
2. Open this folder in VS Code.
3. Create and activate a virtual environment (recommended):

   **Windows**
   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Get a Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey).
6. Copy `.env.example` and rename the copy to `.env`.
7. Put your key in `.env`:
   ```env
   GEMINI_API_KEY=your_real_key_here
   GEMINI_MODEL=gemini-3.8-flash
   ```

8. Run:
   ```bash
   streamlit run main.py
   ```

If the default model is unavailable to your API project, set `GEMINI_MODEL` to a model currently available to your account.

## Security
- Never commit `.env` or share your API key.
- If a key is accidentally pushed to GitHub, revoke it and create a new one.

## Learning outcomes
- What an LLM API does
- How Python sends a prompt to a hosted model
- How to read the generated response
- Basic Streamlit UI and session state
- Environment variables and API-key safety

**LEARN – VISUALIZE – DEVELOP – EXECUTE**
