# 📚 StudyBuddy – AI-Powered Learning Assistant

An AI-powered learning assistant built using Python, Large Language Models (LLMs), LangChain, and Pydantic. StudyBuddy helps students understand concepts, create revision notes, generate flashcards, take quizzes, and summarize PDF documents.

This project is being developed as part of a **14-Day AI Challenge**.

## 🚀 Features

- AI-powered topic explanations
- Custom AI personalities using system prompts
- Multiple LLM provider integration
- LLM performance comparison
- LangChain-based processing chains
- Structured outputs using Pydantic
- Automatic flashcard generation
- Multiple-choice quiz generation
- PDF text extraction
- AI-powered PDF summarization

## 📅 14-Day Challenge Progress

| Day | Topic | Status |
|---|---|---|
| Day 1 | AI, ML, DL & GenAI Fundamentals | ✅ Completed |
| Day 2 | Connect to LLM using Gemini API | ✅ Completed |
| Day 3 | Compare LLM Providers – Groq & Ollama | ✅ Completed |
| Day 4 | Build Chains using LangChain | ✅ Completed |
| Day 5 | Structured Outputs using Pydantic | ✅ Completed |
| Day 6 | PDF Document Summarization | ✅ Completed |
| Day 7 | Coming Soon | ⏳ |
| Day 8 | Coming Soon | ⏳ |
| Day 9 | Coming Soon | ⏳ |
| Day 10 | Coming Soon | ⏳ |
| Day 11 | Coming Soon | ⏳ |
| Day 12 | Coming Soon | ⏳ |
| Day 13 | Coming Soon | ⏳ |
| Day 14 | Coming Soon | ⏳ |

## 🛠️ Technologies Used

- Python
- Google Gemini API
- Groq API
- Ollama
- LangChain
- Pydantic
- pypdf
- Git & GitHub

## 📂 Project Structure

```text
studybuddy-14days/
│
├── daily/
│   ├── day01.md
│   ├── day02.md
│   ├── day03.md
│   ├── day04.md
│   ├── day05.md
│   └── day06.md
│
├── data/
│   ├── sources.md
│   └── pdfs/
│       └── sample.pdf
│
├── studybuddy/
│   ├── __init__.py
│   ├── llm.py
│   ├── chains.py
│   ├── schemas.py
│   └── pdf_reader.py
│
├── main.py
├── day06_main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sallavuddin-Bongu/studybuddy-14days.git
```

### 2. Open the project folder

```bash
cd studybuddy-14days
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

Add your API keys and provider settings as required.

**Never upload your `.env` file or API keys to GitHub.**

## ▶️ Run the Project

Run the main StudyBuddy application:

```bash
python main.py
```

Run the Day 6 PDF summarizer:

```bash
python day06_main.py
```

Make sure Ollama is running and the configured model is available when using the Ollama provider.

## 📖 Learning Outcomes

Through this challenge, I am learning:

- Working with different LLM providers.
- Writing effective system prompts.
- Integrating AI APIs into Python applications.
- Building reusable LangChain chains.
- Generating validated structured outputs with Pydantic.
- Extracting text from PDF documents.
- Building AI-powered document summarization workflows.

## 🎯 Project Goal

To build a practical AI-powered learning assistant that helps students learn faster and more effectively through explanations, revision materials, quizzes, and document summarization.

## 🔗 Project Links

**GitHub Repository:**  
https://github.com/Sallavuddin-Bongu/studybuddy-14days

---

*Built with curiosity, consistency, and a passion for learning AI.* 🚀