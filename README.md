# 📚 StudyBuddy – AI-Powered Learning Assistant

An AI-powered learning assistant built as part of a 14-Day AI Challenge.

StudyBuddy helps students understand difficult topics, prepare revision notes, generate flashcards, practice quizzes, summarize PDF documents, and interact with an AI study companion.

## 🚀 Project Overview

StudyBuddy uses Large Language Models (LLMs), LangChain, Pydantic, Ollama, and Streamlit to create an interactive learning experience.

## 🛠️ Tech Stack

- Python
- Google Gemini API
- Groq API (tested)
- Ollama
- Qwen 2.5 1.5B
- LangChain
- Pydantic
- Streamlit
- PyPDF

## 📅 14-Day Challenge Progress

### Day 1 – AI Fundamentals

- Learned the differences between AI, ML, DL, and Generative AI.
- Created an AI fundamentals diagram.
- Explored LLM hallucinations.
- Created the GitHub repository.

### Day 2 – Connect to an LLM

- Connected StudyBuddy to the Gemini API.
- Learned about system prompts.
- Implemented different AI personalities:
  - Patient Teacher
  - Strict Examiner
  - Cricket Friend
- Used environment variables to protect API keys.

### Day 3 – Compare LLM Providers

- Tested Groq and Ollama.
- Compared response speed and answer quality.
- Created a reusable LLM wrapper.
- Implemented provider selection.

### Day 4 – LangChain Chains

- Learned LangChain fundamentals.
- Implemented reusable chains:
  - `explain_chain`
  - `revision_chain`
  - `study_chain`
- Tested explanations using different academic topics.

### Day 5 – Structured Outputs

- Learned structured output generation using Pydantic.
- Created Flashcard and FlashcardSet schemas.
- Created QuizQuestion and QuizQuestionSet schemas.
- Generated five flashcards and three multiple-choice questions.
- Implemented JSON response validation.

### Day 6 – PDF Summarization

- Installed and used PyPDF.
- Extracted text from PDF documents.
- Integrated document summarization with the LLM.
- Generated summaries and important takeaways from PDF content.

### Day 7 – Build a Streamlit UI

- Built an interactive Streamlit application.
- Integrated AI-powered topic explanations.
- Added automatic revision points.
- Integrated flashcard generation with expandable cards.
- Added an interactive chat interface.
- Implemented three AI personalities.
- Added chat history and a Clear Chat button.
- Implemented caching to reduce repeated LLM calls.
- Optimized Ollama generation settings.

## ✨ Current Features

| Feature | Description |
|---|---|
| AI Explanation | Explains academic topics |
| Revision Notes | Generates important revision points |
| Flashcards | Creates question-and-answer cards |
| Quiz | Generates multiple-choice questions |
| PDF Summarization | Extracts and summarizes PDF content |
| AI Chat | Interactive study conversation |
| AI Personalities | Three different teaching styles |
| Caching | Reuses results for identical requests |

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
│   ├── day06.md
│   └── day07.md
│
├── data/
│   ├── pdfs/
│   │   └── sample.pdf
│   └── sources.md
│
├── studybuddy/
│   ├── __init__.py
│   ├── llm.py
│   ├── chains.py
│   ├── schemas.py
│   └── pdf_reader.py
│
├── models/
│
├── app.py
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

### 2. Navigate into the project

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
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

For the current Ollama setup:

```env
LLM_PROVIDER=ollama
OLLAMA_MODEL=qwen2.5:1.5b
```

### 7. Install and start Ollama

Download Ollama from:

https://ollama.com/

Pull the model:

```bash
ollama pull qwen2.5:1.5b
```

### 8. Run the Streamlit application

```bash
python -m streamlit run app.py
```

## 📸 Application Screenshot

Add your Day 7 screenshot to the project root as `studybuddy_day07.png`.

Then this Markdown will display it:

![StudyBuddy Day 7 Screenshot](studybuddy_day07.png)

## 🎯 Learning Outcomes

Through this project, I am learning:

- Working with Large Language Models.
- Prompt engineering and AI personalities.
- Connecting different LLM providers.
- Building reusable LangChain workflows.
- Generating structured outputs using Pydantic.
- Extracting and summarizing PDF documents.
- Building interactive AI applications using Streamlit.
- Improving application performance with caching.

## 🔗 Project Links

**GitHub Repository:**  
https://github.com/Sallavuddin-Bongu/studybuddy-14days

---

**Status:** Days 1–7 documented. Continuing the 14-Day AI Challenge.

Built with ❤️ using Python and Generative AI.