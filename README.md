# 📚 StudyBuddy – AI-Powered Learning Assistant

**StudyBuddy** is an AI-powered learning assistant designed to help students understand concepts, revise topics, generate flashcards and quizzes, and summarize study materials using Generative AI.

Built with Python, LangChain, Ollama and Streamlit as part of a **14-Day AI Challenge**.

## 🚀 Features

- AI-powered topic explanations
- Multiple AI personalities
- LLM provider integration
- Reusable LangChain chains
- Structured flashcard generation
- Multiple-choice quiz generation
- PDF text extraction and summarization
- Interactive Streamlit application
- Chat history and caching
- PDF and text document loading
- AI-powered study notes summarization

## 🛠️ Technologies Used

- Python
- LangChain
- Ollama
- Gemini API
- Groq API
- Pydantic
- Streamlit
- PyPDF
- LangChain Community
- BeautifulSoup
- Requests
- Git and GitHub

# 📅 14-Day AI Challenge Progress

## Day 1 – AI Fundamentals

- Learned the fundamentals of Artificial Intelligence.
- Understood the differences between AI, Machine Learning, Deep Learning and Generative AI.
- Created a diagram explaining the relationship between AI, ML and DL.
- Experimented with AI hallucinations.
- Created the GitHub repository and initial project documentation.

## Day 2 – Connect to an LLM

- Connected an LLM using the Gemini API.
- Learned how to use API keys securely with environment variables.
- Implemented system prompts.
- Experimented with different AI personalities:
  - Patient Teacher
  - Strict Examiner
  - Cricket Friend
- Created a reusable LLM connection.

## Day 3 – Compare LLM Providers

- Explored different LLM providers.
- Tested Groq and Ollama.
- Compared response speed and output quality.
- Experimented with different models.
- Created a reusable LLM wrapper in `studybuddy/llm.py`.

## Day 4 – LangChain Basics

- Learned how LangChain chains work.
- Implemented reusable prompt templates.
- Created an explanation chain.
- Created a revision chain.
- Combined multiple chains using `RunnablePassthrough`.
- Tested the study chain with different academic topics.

## Day 5 – Structured Outputs

- Learned how to generate structured AI responses.
- Integrated Pydantic models.
- Created flashcard schemas.
- Generated exactly five flashcards for a given topic.
- Created multiple-choice quiz generation.
- Generated three quiz questions with four options each.
- Validated AI-generated JSON responses.

## Day 6 – PDF Summarization

- Learned how to extract text from PDF documents.
- Integrated the PyPDF library.
- Created `studybuddy/pdf_reader.py`.
- Implemented an AI-powered document summarization function.
- Generated summaries containing main topics, important points and key takeaways.
- Tested PDF summarization using Ollama.

## Day 7 – Build a Streamlit Application

- Created an interactive StudyBuddy web application using Streamlit.
- Integrated AI-powered chat functionality.
- Added chat history.
- Implemented topic explanation functionality.
- Integrated flashcard generation.
- Added different AI learning personalities.
- Implemented caching to improve repeated-request performance.
- Created a user-friendly interface for interacting with StudyBuddy.

## Day 8 – Document Loaders and Summarization

- Learned to load PDF, text and web documents using LangChain Community loaders.
- Used `PyPDFLoader` to load PDF documents.
- Used `TextLoader` to load text files.
- Used `WebBaseLoader` to load web pages.
- Extracted and inspected document metadata.
- Compared Stuff and Map-Reduce summarization methods.
- Created a reusable document loader in `studybuddy/loaders.py`.
- Implemented `load_all(folder)` to load PDF and TXT files.
- Added `summarise_chain(documents)` in `studybuddy/chains.py`.
- Integrated the **Summarise my notes** button into the Streamlit application.
- Successfully tested AI-powered summarization of study documents.

# 📂 Project Structure

```text
studybuddy-14days/
│
├── app.py
├── main.py
├── day06_main.py
├── day08_loader_test.py
├── day08_summarization_test.py
├── day08_chain_test.py
│
├── studybuddy/
│   ├── __init__.py
│   ├── llm.py
│   ├── chains.py
│   ├── schemas.py
│   ├── pdf_reader.py
│   └── loaders.py
│
├── data/
│   ├── ai_notes.txt
│   ├── sources.md
│   └── pdfs/
│       └── sample.pdf
│
├── daily/
│   ├── day01.md
│   ├── day02.md
│   ├── day03.md
│   ├── day04.md
│   ├── day05.md
│   ├── day06.md
│   ├── day07.md
│   └── day08.md
│
├── requirements.txt
├── .env.example
└── .gitignore
```

# ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sallavuddin-Bongu/studybuddy-14days.git
cd studybuddy-14days
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file using `.env.example`.

Configure the required API keys or Ollama settings for your selected LLM provider.

**Important:** Never upload your `.env` file or private API keys to GitHub.

### 6. Run the application

```bash
python -m streamlit run app.py
```

# 🎯 Project Goal

The goal of StudyBuddy is to develop a practical AI-powered learning assistant that makes studying easier through Generative AI.

The application aims to help students:

- Understand difficult academic concepts.
- Revise important topics.
- Practice using AI-generated quizzes.
- Learn through flashcards.
- Summarize PDF and text-based study materials.

# 👨‍💻 Developer

**B. Sallavuddin**

GitHub: [Sallavuddin-Bongu](https://github.com/Sallavuddin-Bongu)

**Repository:** [StudyBuddy – 14 Days AI Challenge](https://github.com/Sallavuddin-Bongu/studybuddy-14days)

---

⭐ If you find this project interesting, consider giving the repository a star!

**Progress: 8/14 Days Completed**