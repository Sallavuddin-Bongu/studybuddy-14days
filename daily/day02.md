# Day 2 – Working with LLMs

## 1. Environment Setup
- Created a Python virtual environment (`.venv`).
- Installed `google-genai` and `python-dotenv`.
- Created `.env` to store the Gemini API key securely.
- Created `.env.example` and `.gitignore`.

## 2. LLM Setup
- Used the Google Gemini API.
- Model: `gemini-3.5-flash-lite`.
- Created `studybuddy/llm.py` to initialize the Gemini client.

## 3. System Message Experiment
Asked the same question: "Explain Artificial Intelligence in simple words."

Tested three personalities:
1. Patient teacher – step-by-step explanation.
2. Strict examiner – formal, exam-oriented explanation.
3. Cricket friend – explanation using cricket examples.

## 4. Temperature Experiment
- Tried to use Gemini 2.5 Flash, but it was unavailable to my API access.
- Gemini 3.5 Flash-Lite does not support custom temperature settings.
- Temperature 0 vs 1 comparison could not be completed with this model.

## 5. Learning Outcome
Learned how system messages change an LLM's response style and how API model availability and settings affect experiments.