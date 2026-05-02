# LLM-Based Password Analyzer

This project is a Streamlit app that analyzes password strength using a simple rule-based checker plus an OpenAI-powered LLM evaluation.

![Streamlit interface screenshot](Streamlit%20Interface.png)

## What it does

- Provides a rule-based password strength score (Weak, Medium, Strong)
- Sends the password to OpenAI's chat completion API for an LLM-based analysis and improvement suggestions
- Displays results in an interactive Streamlit UI

## Files

- `app.py` - Streamlit application entry point
- `main_logic.py` - Core password analysis orchestration
- `rule_based.py` - Password rule-based strength checker
- `llm_model.py` - OpenAI API integration and LLM prompt handling
- `requirements.txt` - Python dependencies for the project

## Dependencies

This project uses OpenAI APIs.

Required packages:

- `openai`
- `streamlit`
- `python-dotenv`

## Setup

1. Create and activate a Python virtual environment:

```bash
python -m venv .venv
.venv\\Scripts\\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root with your OpenAI API key:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

## Run the app

```bash
streamlit run app.py
```

Then open the local URL shown by Streamlit in your browser.

## Notes

- The LLM evaluation uses `gpt-4o-mini` by default in `llm_model.py`.
- If you want to change the model, update the `model` parameter in `evaluate_password_llm`.
- The project is designed for local use and does not include Hugging Face model dependencies.
